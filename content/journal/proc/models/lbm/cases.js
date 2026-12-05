/* Verification and validation runs for Journal Vol. 106, Issue 27 (the browser lattice Boltzmann solver).
   Every case uses the site's engine, assets/js/cfd-lbm.js (D2Q9, TRT), unchanged apart from the options named.
   Usage: node cases.js <case> [<case> ...]   or   node cases.js --list
   Each case writes out/<case>.json. run.py runs the whole list and skips cases already done. */
const fs = require('fs'), path = require('path');
if (process.argv.slice(2).some(a => a.endsWith('_f64'))) process.env.LBM_F64 = '1';   /* 64-bit storage for the precision test */
if (process.argv.slice(2).some(a => a.startsWith('cavold_'))) process.env.LBM_LIDOLD = '1';   /* first lid version, for comparison */
const L = require('./lbm.js');
const { stOf } = require('./spectrum.js');
const OUT = path.join(__dirname, 'out');
fs.mkdirSync(OUT, { recursive: true });
const now = () => process.cpuUsage().user / 1e6;

/* ---- 1. Poiseuille channel: walls are solid rows 0 and ny-1, so the H = ny-2 fluid rows lie between two
          halfway bounce-back walls H lattice units apart. Zou-He velocity inlet, pressure outlet, no sponge.
          Diffusive scaling: tau and Re are held fixed, the inlet speed falls as 1/H. */
function poiseuille(H, { tau = 0.8, Re = 1, magic = 0.25, LH = 8 } = {}) {
  const nu = (tau - 0.5) / 3, u0 = Re * nu / H, nx = LH * H, ny = H + 2;
  const sim = L.create(nx, ny, { nu, u: u0, sponge: 0, outlet: 'pressure', magic });
  const m = new Uint8Array(nx * ny); for (let x = 0; x < nx; x++) { m[x] = 1; m[x + (ny - 1) * nx] = 1; }
  sim.setObstacle(m); sim.reset();
  const t0 = now(), xs = Math.round(0.6 * nx), tDiff = H * H / nu;
  let prev = null, steps = 0, change = 1;
  while (steps < 40 * tDiff) {
    const n = Math.max(200, Math.round(tDiff / 4)); sim.step(n); steps += n;
    const F = sim.fields(), col = []; for (let y = 1; y <= H; y++) col.push(F.ux[xs + y * nx]);
    if (prev) { let d = 0, s = 0; for (let i = 0; i < H; i++) { d = Math.max(d, Math.abs(col[i] - prev[i])); s = Math.max(s, Math.abs(col[i])); } change = d / s; if (change < 1e-9 && steps > 3 * tDiff) { prev = col; break; } }
    prev = col;
  }
  const F = sim.fields(), u = [];
  for (let y = 1; y <= H; y++) u.push(F.ux[xs + y * nx]);
  const ub = u.reduce((a, b) => a + b, 0) / H;
  /* exact profile with the walls halfway: y_w = 0.5 and H + 0.5 in node coordinates, same flow rate.
     On the H nodes the discrete mean of 1.5 ub (1 - eta^2) is not exactly ub, so scale the exact profile to the
     computed discrete flow rate. */
  const eta = (y) => (y - (H + 1) / 2) / (H / 2);
  const shape = []; for (let y = 1; y <= H; y++) shape.push(1 - eta(y) * eta(y));
  const sm = shape.reduce((a, b) => a + b, 0) / H, ex = shape.map(s => s * ub / sm);
  let e2 = 0, s2 = 0, emax = 0; for (let i = 0; i < H; i++) { e2 += (u[i] - ex[i]) ** 2; s2 += ex[i] ** 2; emax = Math.max(emax, Math.abs(u[i] - ex[i])); }
  /* least-squares parabola through the nodal speeds; its zeros are where the scheme puts the walls */
  let S = [0, 0, 0, 0, 0], T = [0, 0, 0];
  for (let i = 0; i < H; i++) { const y = i + 1; let p = 1; for (let k = 0; k < 5; k++) { S[k] += p; if (k < 3) T[k] += p * u[i]; p *= y; } }
  const A = [[S[0], S[1], S[2]], [S[1], S[2], S[3]], [S[2], S[3], S[4]]], c = solve3(A, T);
  const disc = Math.sqrt(c[1] * c[1] - 4 * c[2] * c[0]), r1 = (-c[1] + disc) / (2 * c[2]), r2 = (-c[1] - disc) / (2 * c[2]);
  const width = Math.abs(r1 - r2), wallOffset = (width - H) / 2;      /* + : the effective wall lies outside the halfway point */
  let rmax = 0; for (let k = 0; k < nx * ny; k++) if (!F.solid[k]) rmax = Math.max(rmax, Math.abs(F.rho[k] - 1));
  return { H, tau, Re, magic, nu, u_in: u0, Ma: u0 * Math.sqrt(3) * 1.5, nx, ny, steps, change, ub, l2: Math.sqrt(e2 / s2), linf: emax / Math.max(...ex),
           width, wallOffset, rho_dev_max: rmax, profile: u.map(v => v / ub), exact: ex.map(v => v / ub), cpu: now() - t0, node_updates: steps * nx * ny };
}
function solve3(A, b) {
  const M = A.map((r, i) => [...r, b[i]]);
  for (let i = 0; i < 3; i++) { let p = i; for (let r = i + 1; r < 3; r++) if (Math.abs(M[r][i]) > Math.abs(M[p][i])) p = r; [M[i], M[p]] = [M[p], M[i]];
    for (let r = 0; r < 3; r++) if (r !== i) { const f = M[r][i] / M[i][i]; for (let k = i; k < 4; k++) M[r][k] -= f * M[i][k]; } }
  return [M[0][3] / M[0][0], M[1][3] / M[1][1], M[2][3] / M[2][2]];
}

/* ---- 2. Lid-driven cavity: N x N fluid nodes; left, right and bottom walls are solid nodes, the top is the moving
          lid (opts.lid). Walls lie halfway, so the cavity is N lattice units wide and node i sits at (i - 1/2)/N. */
function cavity(N, Re, { U = 0.1, maxT = 400, tol = 1e-7, minT = 20 } = {}) {
  const nx = N + 2, ny = N + 1, nu = U * N / Re;
  const sim = L.create(nx, ny, { nu, u: 0, sponge: 0, lid: U });
  const m = new Uint8Array(nx * ny);
  for (let y = 0; y < ny; y++) { m[y * nx] = 1; m[nx - 1 + y * nx] = 1; }
  for (let x = 0; x < nx; x++) m[x] = 1;
  sim.setObstacle(m); sim.reset();
  const T = N / U, t0 = now(), chunk = Math.max(500, Math.round(T / 2));
  let prev = null, steps = 0, change = 1, hist = [];
  while (steps < maxT * T) {
    sim.step(chunk); steps += chunk;
    const c = centre(sim, N, U);
    if (!isFinite(c.umin.value)) return { N, Re, U, failed: 'diverged', steps };
    if (prev) { change = Math.abs(c.umin.value - prev.umin.value) + Math.abs(c.vmax.value - prev.vmax.value) + Math.abs(c.vmin.value - prev.vmin.value); hist.push([steps / T, c.umin.value]); if (change < tol * chunk / 1000 && steps > minT * T) break; }
    prev = c;
  }
  const c = centre(sim, N, U), F = sim.fields();
  let rmax = 0; for (let k = 0; k < nx * ny; k++) if (!F.solid[k]) rmax = Math.max(rmax, Math.abs(F.rho[k] - 1));
  /* coarse copy of the field for figures (speed and stream-like view) */
  const S = Math.max(1, Math.round(N / 64)), field = [];
  for (let j = 1; j <= N; j += S) { const row = []; for (let i = 1; i <= N; i += S) { const k = i + j * nx; row.push([+(F.ux[k] / U).toFixed(4), +(F.uy[k] / U).toFixed(4)]); } field.push(row); }
  return { N, Re, U, Ma: U * Math.sqrt(3), precision: process.env.LBM_F64 ? 64 : 32, minT, nu, tau: 3 * nu + 0.5, steps, lidTimes: steps / T, change_last: change, ...c, rho_dev_max: rmax, cpu: now() - t0,
           node_updates: steps * nx * ny, field_stride: S, field };
}
function centre(sim, N, U) {
  const F = sim.fields(), nx = N + 2;
  /* vertical centreline u(y) at x = 1/2 and horizontal centreline v(x) at y = 1/2 (average of the two middle columns/rows
     for even N); coordinates of node i are (i - 1/2)/N */
  const a = Math.floor((N + 1) / 2), b = Math.ceil((N + 1) / 2);
  const uy = [], vx = [];
  for (let j = 1; j <= N; j++) uy.push([(j - 0.5) / N, (F.ux[a + j * nx] + F.ux[b + j * nx]) / 2 / U]);
  for (let i = 1; i <= N; i++) vx.push([(i - 0.5) / N, (F.uy[i + a * nx] + F.uy[i + b * nx]) / 2 / U]);
  return { umin: extremum(uy, -1), vmax: extremum(vx, 1), vmin: extremum(vx, -1), u_centreline: uy.map(p => [+p[0].toFixed(5), +p[1].toFixed(5)]), v_centreline: vx.map(p => [+p[0].toFixed(5), +p[1].toFixed(5)]) };
}
function extremum(pts, sgn) {   /* parabola through the extreme node and its neighbours */
  let k = 0; for (let i = 1; i < pts.length; i++) if (sgn * pts[i][1] > sgn * pts[k][1]) k = i;
  if (k === 0 || k === pts.length - 1) return { value: pts[k][1], at: pts[k][0] };
  const [x0, y0] = pts[k - 1], [x1, y1] = pts[k], [x2, y2] = pts[k + 1], h = x1 - x0;
  const den = y0 - 2 * y1 + y2, d = den === 0 ? 0 : 0.5 * (y0 - y2) / den;
  return { value: y1 - 0.25 * (y0 - y2) * d, at: x1 + d * h };
}

/* ---- 3. Cylinder in a channel with free-slip walls (the set-up of CFD series Part 1): uniform Zou-He inlet 5 D
          upstream, default outlet with sponge. Re 40: steady wake, drag and recirculation length. Re 100: shedding. */
function cylinder(D, HD, Re, { LD = 20, u = 0.06, tEnd = 200, tAvg = 100, lift: keepLift = false } = {}) {
  const nx = Math.round(LD * D), ny = Math.round(HD * D), nu = u * D / Re, cx = 5 * D, cy = ny / 2 + 0.3;
  const sim = L.create(nx, ny, { nu, u });
  sim.setObstacle(L.shape(nx, ny, 'cylinder', { cx, cy, d: D })); sim.reset();
  const T = D / u, end = Math.round(tEnd * T), avg = Math.round(tAvg * T), t0 = now(), lift = [], drag = [];
  for (let t = 0; t < end; t += 10) { sim.step(10); if (sim.time >= avg) { const F = sim.force(); lift.push(F.fy); drag.push(F.fx); } }
  const q = 0.5 * u * u * D, cd = drag.reduce((a, b) => a + b, 0) / drag.length / q;
  const mean = lift.reduce((a, b) => a + b, 0) / lift.length, cl = Math.max(...lift.map(v => Math.abs(v - mean))) / q;
  const dsd = Math.sqrt(drag.reduce((a, b) => a + (b / q - cd) ** 2, 0) / drag.length);
  const out = { D, HD, blockage: 1 / HD, LD, Re, u, nu, tau: 3 * nu + 0.5, nx, ny, steps: end, avgFrom: avg, Cd: cd, ClAmp: cl, Cd_sd: dsd, cpu: now() - t0, node_updates: end * nx * ny };
  if (cl > 0.03) { const sp = stOf(lift, 10, D, u); out.St = sp.St; out.StSineFit = sp.StSineFit; }
  else {
    /* steady wake: recirculation length behind the cylinder, read on the two rows either side of the centre line */
    const F = sim.fields(), y0 = Math.floor(cy), y1 = y0 + 1, w = cy - y0, rear = cx + D / 2;
    const ux = (x) => (1 - w) * F.ux[x + y0 * nx] + w * F.ux[x + y1 * nx];
    let xr = null; for (let x = Math.ceil(rear); x < nx - 1; x++) { if (F.solid[x + y0 * nx] || F.solid[x + y1 * nx]) continue; const a = ux(x), b = ux(x + 1); if (a < 0 && b >= 0) { xr = x + a / (a - b); break; } }
    out.Lw_D = xr === null ? null : (xr - rear) / D;
    /* separation angle: last fluid point on the surface ring where the near-wall tangential velocity is still downstream */
    out.wake_umin = Math.min(...Array.from({ length: Math.round(2 * D) }, (_, i) => ux(Math.ceil(rear) + i)).filter(v => isFinite(v))) / u;
  }
  if (keepLift) out.lift = lift.map(v => +(v / q).toFixed(5));
  /* coarse copy of the final field (every second node), for the figures */
  { const F = sim.fields(), S = 2, ux = [], uy = [], solid = [];
    for (let y = 0; y < ny; y += S) { const a = [], b = [], c = []; for (let x = 0; x < nx; x += S) { const k = x + y * nx; a.push(+(F.ux[k] / u).toFixed(3)); b.push(+(F.uy[k] / u).toFixed(3)); c.push(F.solid[k]); } ux.push(a); uy.push(b); solid.push(c); }
    out.field = { stride: S, cx: cx / S, cy: cy / S, d: D / S, ux, uy, solid }; }
  return out;
}

/* ---- 4. Stability: does the run stay finite for 400 passes of D at inlet speed 0.1 (the live figure's speed)?
          Checked every 50 steps on every node: unstable if any speed |u| exceeds 0.6 or is not a number. */
function stable(D, Re, { u = 0.1, tPass = 400 } = {}) {
  const nx = Math.round(20 * D), ny = Math.round(8 * D), nu = u * D / Re;
  const sim = L.create(nx, ny, { nu, u });
  sim.setObstacle(L.shape(nx, ny, 'cylinder', { cx: 5 * D, cy: ny / 2 + 0.3, d: D })); sim.reset();
  const end = Math.round(tPass * D / u), t0 = now(); let ok = true, umax = 0, at = end;
  for (let t = 0; t < end; t += 50) {
    sim.step(50); const F = sim.fields(); umax = 0;
    umax = maxSpeed(F);
    if (!isFinite(umax) || umax > 0.6) { ok = false; at = sim.time; break; }
  }
  return { D, Re, u, nu, tau: 3 * nu + 0.5, stable: ok, steps: at, umax, cpu: now() - t0 };
}
function maxSpeed(F) {   /* largest |u| over all fluid nodes; Infinity if any value is not finite */
  let m = 0;
  for (let k = 0; k < F.ux.length; k++) { if (F.solid[k]) continue; const s = F.ux[k] * F.ux[k] + F.uy[k] * F.uy[k]; if (!(s < 1e18)) return Infinity; if (s > m) m = s; }
  return Math.sqrt(m);
}

/* ---- 4b. The live figure's own set-ups (assets/js/lbm27.js, built exactly as there), each run for 400 flow passes
           (cylinder D/u, cavity N/U, channel length/u) and checked every 1,000 steps on every node; the live figure
           restarts a solver whose speed passes 0.5, so the same limit is used here. */
function live(kind, a, Re, { passes = 400 } = {}) {
  let sim, nx, ny, T;
  if (kind === 'cyl') {
    const d = a, u = 0.1; nx = 20 * d; ny = 8 * d; T = d / u;
    sim = L.create(nx, ny, { nu: u * d / Re, u }); sim.setObstacle(L.shape(nx, ny, 'cylinder', { cx: 5 * d, cy: ny / 2 + 0.3, d }));
  } else if (kind === 'cav') {
    const N = a, U = 0.1, m = new Uint8Array((N + 2) * (N + 1)); nx = N + 2; ny = N + 1; T = N / U;
    sim = L.create(nx, ny, { nu: U * N / Re, u: 0, sponge: 0, lid: U });
    for (let y = 0; y < ny; y++) { m[y * nx] = 1; m[nx - 1 + y * nx] = 1; } for (let x = 0; x < nx; x++) m[x] = 1; sim.setObstacle(m);
  } else {
    const H = a, nu = 0.1, u = Re * nu / H, m = new Uint8Array(6 * H * (H + 2)); nx = 6 * H; ny = H + 2; T = nx / u;
    sim = L.create(nx, ny, { nu, u, sponge: 0, outlet: 'pressure', magic: 3 / 16 });
    for (let x = 0; x < nx; x++) { m[x] = 1; m[x + (ny - 1) * nx] = 1; } sim.setObstacle(m);
  }
  sim.reset();
  const end = Math.ceil(passes * T), t0 = now(); let ok = true, umax = 0, at = end, peak = 0;
  for (let t = 0; t < end; t += 1000) {
    sim.step(Math.min(1000, end - t)); umax = maxSpeed(sim.fields()); peak = Math.max(peak, umax);
    if (!(umax < 0.5)) { ok = false; at = sim.time; break; }
  }
  return { kind, size: a, Re, passes, stepsPerPass: T, steps: at, passesRun: at / T, stable: ok, umax, peak, tau: sim.params().tau, nx, ny, cpu: now() - t0 };
}

/* ---- 5. Throughput of the engine in Node (million node updates per second), single thread */
function throughput() {
  const res = [];
  for (const [nx, ny] of [[120, 48], [200, 80], [400, 160]]) {
    const D = ny / 8, sim = L.create(nx, ny, { nu: 0.1 * D / 100, u: 0.1 });
    sim.setObstacle(L.shape(nx, ny, 'cylinder', { cx: 5 * D, cy: ny / 2 + 0.3, d: D })); sim.reset(); sim.step(200);
    const t0 = process.hrtime.bigint(), n = Math.round(4e7 / (nx * ny)); sim.step(n);
    const s = Number(process.hrtime.bigint() - t0) / 1e9;
    res.push({ nx, ny, steps: n, seconds: s, mnups: n * nx * ny / s / 1e6, steps_per_s: n / s });
  }
  return { node: process.version, runs: res };
}

const CASES = {};
for (const H of [8, 16, 32]) for (const [tag, mg] of [['m14', 0.25], ['m316', 3 / 16]]) CASES[`pois_H${H}_${tag}`] = () => poiseuille(H, { magic: mg });
for (const H of [8, 16, 32]) CASES[`pois_H${H}_bgk`] = () => poiseuille(H, { magic: (0.8 - 0.5) ** 2 });
for (const tau of [0.55, 0.6, 0.8, 1.0, 1.5]) {
  CASES[`pois_tau${tau}_m14`] = () => poiseuille(16, { tau, magic: 0.25 });
  CASES[`pois_tau${tau}_bgk`] = () => poiseuille(16, { tau, magic: (tau - 0.5) ** 2 });
}
for (const N of [32, 64, 128]) CASES[`cav_Re100_N${N}`] = () => cavity(N, 100);
for (const N of [64, 96, 128]) CASES[`cav_Re1000_N${N}`] = () => cavity(N, 1000, { maxT: 150 });
CASES.cav_Re100_N128_f64 = () => cavity(128, 100, { minT: 100 });
CASES.cav_Re100_N128_minT = () => cavity(128, 100, { minT: 100 });
for (const U of [0.025, 0.05, 0.1, 0.2]) CASES[`mach_U${U}`] = () => cavity(64, 100, { U });
CASES.stab_D10_Re160 = () => stable(10, 160);   // the live figure's cylinder at the top of its slider
/* the live figure: each view at its slider minimum, default and maximum, and Compare all (fixed settings) */
for (const Re of [20, 100]) CASES[`live_cyl_d10_Re${Re}`] = () => live('cyl', 10, Re);
CASES.live_cyl_d10_Re150 = () => live('cyl', 10, 150, { passes: 1000 });   // top of the slider, run 1,000 passes
CASES.long_cyl_d10_Re160 = () => live('cyl', 10, 160, { passes: 1000 });   // the earlier top setting, for the record
for (const Re of [100, 400, 1000]) CASES[`live_cav_N64_Re${Re}`] = () => live('cav', 64, Re);
for (const Re of [5, 10, 20]) CASES[`live_chan_H20_Re${Re}`] = () => live('chan', 20, Re);
CASES.live_all_cyl_d8_Re100 = () => live('cyl', 8, 100);
CASES.live_all_cav_N48_Re400 = () => live('cav', 48, 400);
CASES.live_all_chan_H14_Re10 = () => live('chan', 14, 10);
/* CFD series Part 1's live figure (assets/js/cfd1.js) at the top of its slider, Re 160: the main panel (260 x 100, d 12)
   and the Compare-all panels (208 x 80, d 10), each shape, 400 passes of d at u = 0.1 */
function p1live(kind, nx, ny, d, cx, Re, { passes = 400 } = {}) {
  const u = 0.1, o = { cx, cy: ny / 2 + 0.3, d }, L0 = kind === 'airfoil' ? 3 * d : d;
  if (kind === 'airfoil') { o.d = 3 * d; o.cx = cx + d; o.angle = -8; }
  const sim = L.create(nx, ny, { nu: u * L0 / Re, u }); sim.setObstacle(L.shape(nx, ny, kind, o)); sim.reset();
  const T = d / u, end = Math.ceil(passes * T), t0 = now(); let ok = true, umax = 0, at = end, peak = 0;
  for (let t = 0; t < end; t += 1000) {
    sim.step(Math.min(1000, end - t)); umax = maxSpeed(sim.fields()); peak = Math.max(peak, umax);
    if (!(umax < 0.5)) { ok = false; at = sim.time; break; }
  }
  return { kind, nx, ny, d, Re, passes, steps: at, passesRun: at / T, stable: ok, umax, peak, tau: sim.params().tau, cpu: now() - t0 };
}
for (const k of ['cylinder', 'square', 'plate', 'airfoil']) {
  CASES[`p1live_main_${k}_Re160`] = () => p1live(k, 260, 100, 12, 48, 160);
  CASES[`p1live_all_${k}_Re160`] = () => p1live(k, 208, 80, 10, 40, 160);
}
/* diagnostics for Section 5 and 6.3: the cavity with the first version of the lid, which also gave the lid's momentum to
   the two links pointing into the top corners (env LBM_LIDOLD, see lbm.js), and the wide-channel Re 100 cylinder run on
   to 300 passes */
CASES['cav_Re1000_N64_U0.05'] = () => cavity(64, 1000, { maxT: 150, U: 0.05 });   // compressibility check at Re 1,000
for (const N of [64, 96, 128]) CASES[`cavold_Re1000_N${N}`] = () => cavity(N, 1000, { maxT: 150 });
CASES.cyl_Re100_D12_H16_long = () => cylinder(12, 16, 100, { tEnd: 300, tAvg: 0, lift: true });
CASES.cyl_Re40_D12_H8 = () => cylinder(12, 8, 40, { tEnd: 120, tAvg: 90 });
CASES.cyl_Re40_D16_H8 = () => cylinder(16, 8, 40, { tEnd: 120, tAvg: 90 });
CASES.cyl_Re40_D12_H16 = () => cylinder(12, 16, 40, { tEnd: 120, tAvg: 90 });
CASES.cyl_Re100_D12_H8 = () => cylinder(12, 8, 100, { tEnd: 150, tAvg: 70, lift: true });
CASES.cyl_Re100_D16_H8 = () => cylinder(16, 8, 100, { tEnd: 150, tAvg: 70, lift: true });
CASES.cyl_Re100_D12_H16 = () => cylinder(12, 16, 100, { tEnd: 150, tAvg: 70, lift: true });
for (const D of [6, 8, 10, 12, 16]) for (const Re of [50, 100, 150, 200, 300, 400]) CASES[`stab_D${D}_Re${Re}`] = () => stable(D, Re);
CASES.throughput = throughput;

if (require.main === module) {
  const args = process.argv.slice(2);
  if (args[0] === '--list') { console.log(Object.keys(CASES).join('\n')); process.exit(0); }
  for (const name of args) {
    if (!CASES[name]) { console.error('unknown case ' + name); process.exit(2); }
    const t0 = Date.now(), r = CASES[name]();
    r.case = name; r.wall_s = (Date.now() - t0) / 1000;
    fs.writeFileSync(path.join(OUT, name + '.json'), JSON.stringify(r));
    const brief = Object.fromEntries(Object.entries(r).filter(([k, v]) => typeof v !== 'object'));
    console.log(JSON.stringify(brief));
  }
}
module.exports = { CASES, poiseuille, cavity, cylinder, stable, live };
