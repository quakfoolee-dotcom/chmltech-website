/* Part 1 physics check: vortex shedding behind a cylinder at Re = 100 with assets/js/cfd-lbm.js.
   Usage: node strouhal.js [D] [H/D] [L/D] [Re]  -> prints JSON with the Strouhal number and drag/lift coefficients. */
const L = require('../../../assets/js/cfd-lbm.js');
const D = +(process.argv[2] || 20), HD = +(process.argv[3] || 8), LD = +(process.argv[4] || 20), Re = +(process.argv[5] || 100);
const u = 0.06, nx = Math.round(LD * D), ny = Math.round(HD * D), nu = u * D / Re;
const sim = L.create(nx, ny, { nu, u });
sim.setObstacle(L.shape(nx, ny, 'cylinder', { cx: 5 * D, cy: ny / 2 + 0.3, d: D }));
sim.reset();
const T = D / u, tEnd = Math.round((+process.env.TEND || 260) * T), tAvg = Math.round((+process.env.TAVG || 140) * T);
const lift = [], drag = []; const t0 = Date.now();
for (let t = 0; t < tEnd; t += 10) {
  sim.step(10);
  if (sim.time >= tAvg) { const F = sim.force(); lift.push(F.fy); drag.push(F.fx); }
}
const q = 0.5 * u * u * D, cd = drag.reduce((a, b) => a + b, 0) / drag.length / q;
const mean = lift.reduce((a, b) => a + b, 0) / lift.length;
/* shedding frequency: peak of the 16x zero-padded Hann spectrum of the lift (log-parabolic interpolation), see
   spectrum.js. Zero crossings are also reported: they can be fooled by acoustic waves that bounce between the walls. */
const n = lift.length, dt = 10, sp = require('./spectrum.js').stOf(lift, dt, D, u), St = sp.St;
const up = []; for (let i = 1; i < n; i++) if (lift[i - 1] < mean && lift[i] >= mean) up.push((i - 1 + (mean - lift[i - 1]) / (lift[i] - lift[i - 1])) * dt);
const Stz = up.length > 1 ? D / ((up[up.length - 1] - up[0]) / (up.length - 1)) / u : null;
const cl = Math.max(...lift.map(v => Math.abs(v - mean))) / q;
const out = { D, HD, blockage: 1 / HD, LD, Re, u, nu, tau: 3 * nu + 0.5, nx, ny, steps: tEnd, avgFrom: tAvg, samples: n,
  St: cl > 0.03 ? +St.toFixed(4) : null, StSineFit: cl > 0.03 ? +sp.StSineFit.toFixed(4) : null, StZeroCross: Stz && +Stz.toFixed(4), Cd: +cd.toFixed(3), ClAmp: +cl.toFixed(3), seconds: (Date.now() - t0) / 1000 };
console.log(JSON.stringify(out));
require('fs').writeFileSync(require('path').join(__dirname, `lift_D${D}_H${HD}_Re${Re}.json`), JSON.stringify({ dt, lift: lift.map(v => +(v / q).toFixed(5)) }));
