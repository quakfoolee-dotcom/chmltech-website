/* Figure 2 of Vol. 106, Issue 27: the site's lattice Boltzmann engine (assets/js/cfd-lbm.js) running live in three of
   the paper's test cases.
   Views: cylinder wake, lid-driven cavity, channel (Poiseuille) flow, and "Compare all" (the three side by side at a
   lower resolution). Each view runs the solver from load and draws the speed or vorticity with tracers carried by the
   computed velocity; the channel view also plots the computed profile against the exact parabola. The validated numbers
   beside the canvas come from the JSON in #l27-data, written by content/journal/figure-scripts/lbm_figs.py from the
   Node runs (content/journal/proc/models/lbm/results.json).
   Cycles through the views on its own until the reader picks one; the chosen view stays and keeps running (automatic
   cycling resumes after a minute without input). Reduced motion: still frames, no cycling. Styles: assets/css/lbm27.css.
   Robustness: every slider range and the fixed Compare-all settings were run for 400 flow passes in Node (cases live_*
   in content/journal/proc/models/lbm/cases.js) and stayed stable; the cylinder's top setting, Re 150, for 1,000 passes
   (Re 160 diverged after about 670, so the slider stops at 150). Even so, each solver is checked after every frame and
   rebuilt with a short note if any speed passes 0.5 or is not a number, the colour map draws non-finite values grey,
   and the next frame is always requested, so an error in one frame cannot stop the figure. */
(function () {
  var root = document.getElementById('l27');
  if (!root || !window.CfdLbm) return;
  var L = window.CfdLbm, D = JSON.parse(document.getElementById('l27-data').textContent);
  var fig = root.closest('figure'); root.hidden = false; if (fig) fig.classList.add('j-fig-live-on');
  var $ = function (id) { return document.getElementById(id); };
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var ORDER = ['cyl', 'cav', 'chan', 'all'], state = { view: 'cyl', field: 'speed', re: { cyl: 100, cav: 400, chan: 10 } };
  var pinned = !!reduce, idleT = null, lastSwitch = performance.now(), visible = true;
  var cv = $('l27-canvas'), ctx = cv.getContext('2d');

  /* ---- solvers ---------------------------------------------------------------------------------------------- */
  /* Compare all runs each case at fixed, tested settings (cylinder d 8 at Re 100, cavity 48 x 48 at Re 400, channel
     H 14 at Re 10), whatever the sliders of the single views are set to */
  var ALL = { cyl: [0.8, 100], cav: [0.75, 400], chan: [0.7, 10] };
  function makeCyl(scale, Re) {
    var d = Math.round(10 * scale), nx = 20 * d, ny = 8 * d, u = 0.1;
    var s = L.create(nx, ny, { nu: u * d / Re, u: u });
    s.setObstacle(L.shape(nx, ny, 'cylinder', { cx: 5 * d, cy: ny / 2 + 0.3, d: d })); s.reset();
    return { kind: 'cyl', sim: s, nx: nx, ny: ny, u: u, d: d, x0: 0, y0: 0, w: nx, h: ny, tr: tracers(70, nx * 0.24, nx * 0.88, 1, ny - 2) };
  }
  function makeCav(scale, Re) {
    var N = Math.round(64 * scale), nx = N + 2, ny = N + 1, U = 0.1;
    var s = L.create(nx, ny, { nu: U * N / Re, u: 0, sponge: 0, lid: U }), m = new Uint8Array(nx * ny);
    for (var y = 0; y < ny; y++) { m[y * nx] = 1; m[nx - 1 + y * nx] = 1; }
    for (var x = 0; x < nx; x++) m[x] = 1;
    s.setObstacle(m); s.reset();
    return { kind: 'cav', sim: s, nx: nx, ny: ny, u: U, x0: 1, y0: 1, w: N, h: N, tr: tracers(90, 1.5, N + 0.5, 1.5, N - 0.5) };
  }
  function makeChan(scale, Re) {
    var H = Math.round(20 * scale), nx = 6 * H, ny = H + 2, nu = 0.1, u = Re * nu / H;
    var s = L.create(nx, ny, { nu: nu, u: u, sponge: 0, outlet: 'pressure', magic: 3 / 16 }), m = new Uint8Array(nx * ny);
    for (var x = 0; x < nx; x++) { m[x] = 1; m[x + (ny - 1) * nx] = 1; }
    s.setObstacle(m); s.reset();
    return { kind: 'chan', sim: s, nx: nx, ny: ny, u: u, H: H, x0: 0, y0: 1, w: nx, h: H, tr: tracers(60, 1, nx * 0.95, 1.5, H + 0.5) };
  }
  function tracers(n, x0, x1, y0, y1) { var a = []; for (var i = 0; i < n; i++) a.push(seed(x0, x1, y0, y1)); return { list: a, box: [x0, x1, y0, y1] }; }
  function seed(x0, x1, y0, y1) { return { x: x0 + Math.random() * (x1 - x0), y: y0 + Math.random() * (y1 - y0), age: Math.random() * 120, trail: [] }; }

  var big = null, small = null, restartNote = 0, restarts = 0;
  function make(kind, scale, Re) { return kind === 'cyl' ? makeCyl(scale, Re) : kind === 'cav' ? makeCav(scale, Re) : makeChan(scale, Re); }
  function build() {
    if (state.view === 'all') { small = ['cyl', 'cav', 'chan'].map(function (k) { return make(k, ALL[k][0], ALL[k][1]); }); big = null; }
    else { big = make(state.view, 1, state.re[state.view]); small = null; }
  }
  function rebuilt(o) {   /* a fresh solver for the same case after a divergence */
    return small ? make(o.kind, ALL[o.kind][0], ALL[o.kind][1]) : make(o.kind, 1, state.re[o.kind]);
  }
  function healthy(o) {   /* every fluid node finite and slower than 0.5 */
    var F = o.sim.fields(), ux = F.ux, uy = F.uy, n = ux.length;
    for (var k = 0; k < n; k++) { var q = ux[k] * ux[k] + uy[k] * uy[k]; if (!(q < 0.25)) return false; }
    return true;
  }

  /* ---- drawing ------------------------------------------------------------------------------------------------ */
  var MAPS = { speed: [[247, 251, 255], [158, 202, 225], [66, 146, 198], [8, 81, 156], [8, 29, 88]],
               vort: [[33, 102, 172], [146, 197, 222], [247, 247, 247], [244, 165, 130], [178, 24, 43]] };
  function cmap(name, t) {
    var c = MAPS[name]; if (!isFinite(t)) return [160, 160, 160];
    t = Math.max(0, Math.min(1, t)) * (c.length - 1);
    var i = Math.min(c.length - 2, Math.floor(t)), f = t - i;
    return [c[i][0] + f * (c[i + 1][0] - c[i][0]), c[i][1] + f * (c[i + 1][1] - c[i][1]), c[i][2] + f * (c[i + 1][2] - c[i][2])];
  }
  var off = document.createElement('canvas'), octx = off.getContext('2d');
  function drawField(o, X, Y, W, H) {
    var F = o.sim.fields(), nx = o.nx, img, w = o.w, h = o.h, field = o.kind === 'chan' ? 'speed' : state.field;
    off.width = w; off.height = h; img = octx.createImageData(w, h);
    var vmax = o.kind === 'chan' ? 1.6 * o.u : (field === 'speed' ? 1.5 * o.u : 0.04 * o.u * 10 / (o.d || 6.4));
    for (var j = 0; j < h; j++) for (var i = 0; i < w; i++) {
      var x = i + o.x0, y = o.y0 + (h - 1 - j), k = x + y * nx, p = 4 * (i + j * w), c;
      if (F.solid[k]) c = [74, 85, 104];
      else if (field === 'speed') c = cmap('speed', Math.sqrt(F.ux[k] * F.ux[k] + F.uy[k] * F.uy[k]) / vmax);
      else {
        var xm = Math.max(0, x - 1), xp = Math.min(nx - 1, x + 1), ym = Math.max(0, y - 1), yp = Math.min(o.ny - 1, y + 1);
        var wz = (F.uy[xp + y * nx] - F.uy[xm + y * nx]) / (xp - xm) - (F.ux[x + yp * nx] - F.ux[x + ym * nx]) / (yp - ym);
        c = cmap('vort', 0.5 + 0.5 * wz / vmax);
      }
      img.data[p] = c[0]; img.data[p + 1] = c[1]; img.data[p + 2] = c[2]; img.data[p + 3] = 255;
    }
    octx.putImageData(img, 0, 0);
    ctx.imageSmoothingEnabled = true; ctx.drawImage(off, X, Y, W, H);
    /* tracers: carried by the computed velocity (bilinear), shown as short streaks */
    var sx = W / w, sy = H / h, T = o.tr, b = T.box;
    ctx.lineWidth = Math.max(1, W / 420); ctx.strokeStyle = 'rgba(255,255,255,0.85)';
    T.list.forEach(function (p, n) {
      var v = vel(o, F, p.x, p.y), ok = v && isFinite(v[0]);
      if (ok) { p.x += v[0] * stepsPerFrame(o); p.y += v[1] * stepsPerFrame(o); }
      p.age++;
      /* a tracer lives long enough to cross the domain about once at the current steps per frame; on the cylinder half
         of the new tracers start at the inlet and half anywhere in the wake box, so the wake always carries some */
      var maxAge = Math.max(160, 1.2 * o.nx / (o.u * stepsPerFrame(o)));
      if (!ok || p.age > maxAge || p.x < 0.5 || p.x > o.nx - 1.5 || p.y < 0.5 || p.y > o.ny - 1.5 || !(F.solid[Math.round(p.x) + Math.round(p.y) * nx] === 0)) {
        T.list[n] = o.kind === 'cav' || (o.kind === 'cyl' && Math.random() < 0.5) ? seed(b[0], b[1], b[2], b[3]) : seed(1, 4, b[2], b[3]); return;
      }
      p.trail.push([p.x, p.y]); if (p.trail.length > 10) p.trail.shift();
      ctx.beginPath();
      p.trail.forEach(function (q, m) { var px = X + (q[0] - o.x0 + 0.5) * sx, py = Y + (h - (q[1] - o.y0) - 0.5) * sy; if (m) ctx.lineTo(px, py); else ctx.moveTo(px, py); });
      ctx.stroke();
    });
  }
  function vel(o, F, x, y) {
    var i = Math.floor(x), j = Math.floor(y), fx = x - i, fy = y - j, nx = o.nx;
    if (i < 0 || j < 0 || i >= nx - 1 || j >= o.ny - 1) return null;
    var k = i + j * nx;
    var bi = function (a) { return (1 - fx) * (1 - fy) * a[k] + fx * (1 - fy) * a[k + 1] + (1 - fx) * fy * a[k + nx] + fx * fy * a[k + nx + 1]; };
    return [bi(F.ux), bi(F.uy)];
  }
  function stepsPerFrame(o) { return o.spf || 8; }

  function drawProfile(o, X, Y, W, H) {   /* computed channel profile against the exact parabola (walls halfway) */
    var F = o.sim.fields(), nx = o.nx, xs = Math.round(0.6 * nx), Hc = o.H, u = [], ub = 0, i;
    for (i = 1; i <= Hc; i++) { u.push(F.ux[xs + i * nx]); ub += F.ux[xs + i * nx]; }
    ub /= Hc;
    var sh = [], sm = 0; for (i = 1; i <= Hc; i++) { var e = (i - (Hc + 1) / 2) / (Hc / 2); sh.push(1 - e * e); sm += 1 - e * e; } sm /= Hc;
    ctx.fillStyle = '#fff'; ctx.fillRect(X, Y, W, H);
    ctx.strokeStyle = '#CBD5E0'; ctx.lineWidth = 1; ctx.strokeRect(X + 0.5, Y + 0.5, W - 1, H - 1);
    var px = function (v) { return X + 8 + (W - 16) * v / 1.6; }, py = function (yy) { return Y + H - 6 - (H - 12) * (yy - 0.5) / Hc; };
    ctx.strokeStyle = '#E07A3A'; ctx.lineWidth = 2; ctx.beginPath();
    for (var s = 0; s <= 60; s++) { var yy = 0.5 + Hc * s / 60, ee = (yy - (Hc + 1) / 2) / (Hc / 2), v = (1 - ee * ee) / sm; s ? ctx.lineTo(px(v), py(yy)) : ctx.moveTo(px(v), py(yy)); }
    ctx.stroke();
    ctx.fillStyle = '#0B6FA4';
    var err = 0, nn = 0;
    for (i = 0; i < Hc; i++) { var vv = u[i] / ub; ctx.beginPath(); ctx.arc(px(vv), py(i + 1), Math.max(2, H / 70), 0, 6.283); ctx.fill(); err += Math.pow(vv - sh[i] / sm, 2); nn += Math.pow(sh[i] / sm, 2); }
    return Math.sqrt(err / nn);
  }

  /* ---- loop ----------------------------------------------------------------------------------------------------- */
  var budget = 9, lastErr = null;
  function advance(o) {   /* returns the solver to keep: o itself, or a rebuilt one if o went unstable */
    var t0 = performance.now(); o.sim.step(o.spf || 8);
    var dt = performance.now() - t0, share = small ? budget / 3 : budget;
    o.spf = Math.max(1, Math.min(40, Math.round((o.spf || 8) * (dt > share ? 0.85 : 1.1))));
    if (healthy(o)) return o;
    restartNote = performance.now(); root.setAttribute('data-restarts', String(++restarts));
    return rebuilt(o);
  }
  function render() {
    var W = cv.width, H = cv.height; ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, W, H);
    try { renderViews(W, H); } finally { keyLine(); }   /* the restart note goes in the key line, off the flow picture */
    readout();
  }
  var keyShown = '';
  function keyLine() {
    var warn = performance.now() - restartNote < 4000;
    var t = warn ? 'Restarted: the solver went unstable at this setting'
      : state.field === 'speed' ? 'Speed (white = still, dark blue = fast)' : 'Vorticity (blue = clockwise, red = anticlockwise)';
    if (t !== keyShown) { var k = $('l27-kname'); k.textContent = t; k.classList.toggle('l27-warn', warn); keyShown = t; }
  }
  function renderViews(W, H) {
    if (big) {
      if (big.kind === 'cav') { var s = Math.min(W, H); drawField(big, (W - s) / 2, 0, s, s); }
      else if (big.kind === 'chan') { var fh = H * 0.42; drawField(big, 0, 0, W, fh); lastErr = drawProfile(big, W * 0.3, fh + 12, W * 0.4, H - fh - 14); }
      else drawField(big, 0, (H - W * big.ny / big.nx) / 2, W, W * big.ny / big.nx);
    } else if (small) {
      var narrow = W < 500, g = 8;
      if (narrow) {
        var hc = W * small[0].ny / small[0].nx, hv = Math.min(W, H - hc - small[2].ny / small[2].nx * W - 2 * g);
        drawField(small[0], 0, 0, W, hc); drawField(small[1], (W - hv) / 2, hc + g, hv, hv);
        drawField(small[2], 0, hc + hv + 2 * g, W, W * small[2].ny / small[2].nx);
      } else {
        var w3 = (W - 2 * g) / 3, top = H * 0.18;
        drawField(small[0], 0, top, w3, w3 * small[0].ny / small[0].nx);
        drawField(small[1], w3 + g, top - w3 * 0.15, w3 * 0.9, w3 * 0.9);
        drawField(small[2], 2 * (w3 + g), top, w3, w3 * small[2].ny / small[2].nx);
      }
    }
  }
  function frame() {
    try {
      if (visible && !document.hidden) {
        if (big) big = advance(big); else if (small) small = small.map(advance);
        render();
        if (!pinned && performance.now() - lastSwitch > 14000) { var i = (ORDER.indexOf(state.view) + 1) % ORDER.length; setView(ORDER[i], false); }
      }
    } catch (e) {
      /* never let one bad frame stop the figure: rebuild the current view and carry on */
      if (window.console) console.warn('lbm27: frame error, view rebuilt', e);
      restartNote = performance.now(); root.setAttribute('data-restarts', String(++restarts)); build();
    } finally {
      if (!reduce) requestAnimationFrame(frame);
    }
  }

  /* ---- controls and readouts ------------------------------------------------------------------------------------- */
  var RANGE = { cyl: [20, 150, 5], cav: [100, 1000, 50], chan: [5, 20, 1] };   /* every value tested, see the header */
  function setView(v, byReader) {
    state.view = v; lastSwitch = performance.now();
    [].forEach.call(root.querySelectorAll('.l27-tab'), function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-v') === v ? 'true' : 'false'); });
    var sl = $('l27-re'), r = RANGE[v];
    $('l27-ctl').hidden = v === 'all';
    $('l27-fields').hidden = v === 'chan' || v === 'all';
    if (r) { sl.min = r[0]; sl.max = r[1]; sl.step = r[2]; sl.value = state.re[v]; }
    resize(); build();
    if (byReader) touch();
    if (reduce) { for (var k = 0; k < 600; k++) { if (big) big.sim.step(10); else small.forEach(function (o) { o.sim.step(10); }); } if (big && !healthy(big)) build(); render(); }
  }
  function touch() { pinned = true; clearTimeout(idleT); if (!reduce) idleT = setTimeout(function () { pinned = false; lastSwitch = performance.now(); }, 60000); }
  function readout() {
    var v = state.view, R = D.results, txt = '';
    var tau = big ? big.sim.params().tau : null;
    $('l27-v-re').textContent = v === 'all' ? '—' : String(state.re[v]);
    $('l27-v-tau').textContent = tau ? tau.toFixed(3) : '—';
    $('l27-v-steps').textContent = big ? big.sim.time.toLocaleString('en-CA') : small[0].sim.time.toLocaleString('en-CA');
    if (v === 'chan' && lastErr !== null && isFinite(lastErr)) txt = 'Profile against the exact parabola: ' + (100 * lastErr).toFixed(2) + '% (RMS) as it runs. It settles close to the parabola at low Reynolds number; towards the top of the range the scheme\u2019s compressibility shows.';
    else txt = D.notes[v];
    $('l27-note').textContent = txt;
    var rows = D.cards[v]; $('l27-cards').innerHTML = '';
    rows.forEach(function (r) { var d = document.createElement('div'); var b = document.createElement('b'); b.textContent = r[0]; var s = document.createElement('span'); s.textContent = r[1]; d.appendChild(b); d.appendChild(s); $('l27-cards').appendChild(d); });
  }
  function resize() {
    var w = Math.max(280, Math.min(760, root.clientWidth - 28));
    cv.width = Math.round(w); cv.height = Math.round(state.view === 'all' ? (w < 500 ? w * 1.55 : w * 0.42) : state.view === 'cav' ? Math.min(w, 420) : state.view === 'chan' ? w * 0.62 : w * 0.42);
  }
  root.querySelectorAll('.l27-tab').forEach(function (b) { b.addEventListener('click', function () { setView(b.getAttribute('data-v'), true); }); });
  root.querySelectorAll('.l27-fld').forEach(function (b) {
    b.addEventListener('click', function () {
      state.field = b.getAttribute('data-f'); touch();
      root.querySelectorAll('.l27-fld').forEach(function (o) { o.setAttribute('aria-pressed', o === b ? 'true' : 'false'); });
      keyLine();
    });
  });
  $('l27-re').addEventListener('change', function () { state.re[state.view] = +this.value; touch(); build(); });
  $('l27-re').addEventListener('input', function () { $('l27-v-re').textContent = this.value; });
  if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; }).observe(root);
  window.addEventListener('resize', function () { var old = cv.width; resize(); if (cv.width !== old) render(); });
  setView('cyl', false);
  if (!reduce) requestAnimationFrame(frame);
})();
