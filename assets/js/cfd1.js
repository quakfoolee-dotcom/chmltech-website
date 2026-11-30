/* CFD series, Part 1, Figure 2: live lattice Boltzmann flow past an object (needs assets/js/cfd-lbm.js as window.CfdLbm).
   Channel 260 x 100 nodes, object 12 nodes across at x = 48 (blockage 12%), inlet speed 0.1 lattice units,
   viscosity set from the Reynolds number: nu = U L / Re, with L the size across the flow (the chord, 3 d, for the airfoil).
   The figure tours the four shapes until the reader picks one. Each tour stop lasts at least TOUR_S seconds and
   TOUR_STEPS solver steps, so the wake has time to develop and the Strouhal readout to appear on slow computers too.
   After a reader's pick the tour resumes only after IDLE_S seconds without clicks. "Compare all" runs four smaller channels (208 x 80, object 10). */
(function () {
  'use strict';
  var fig = document.getElementById('cfd1');
  if (!fig || !window.CfdLbm) return;
  var L = window.CfdLbm, $ = function (id) { return document.getElementById(id); };
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var stage = $('cfd1-stage'), cv = $('cfd1-cv'), grid = $('cfd1-grid'), inRe = $('cfd1-re');
  var shapeBtns = [].slice.call(fig.querySelectorAll('[data-shape]')), viewBtns = [].slice.call(fig.querySelectorAll('[data-view]'));
  var U = 0.1, SHAPES = ['cylinder', 'square', 'plate', 'airfoil'];
  var NAMES = { cylinder: 'Cylinder', square: 'Square bar', plate: 'Flat plate', airfoil: 'Airfoil' };
  var S = { shape: 'cylinder', view: 'speed', re: 100, tour: true, idle: 0, tourT: 0 };
  var TOUR_S = 32, TOUR_STEPS = 15000, IDLE_S = 180, WIN = 8000, START = 4000;

  /* one simulated channel with its own canvas, tracers and running statistics */
  function Panel(canvas, nx, ny, d, cx) {
    this.cv = canvas; this.ctx = canvas.getContext('2d'); this.nx = nx; this.ny = ny; this.d = d; this.cx = cx;
    this.off = document.createElement('canvas'); this.off.width = nx; this.off.height = ny;
    this.octx = this.off.getContext('2d'); this.img = this.octx.createImageData(nx, ny);
    this.sim = L.create(nx, ny, { nu: U * d / S.re, u: U });
    this.trc = []; this.lift = []; this.drag = []; this.tt = []; this.shape = null;
  }
  Panel.prototype.setShape = function (kind) {
    this.shape = kind;
    var o = { cx: this.cx, cy: this.ny / 2 + 0.3, d: this.d };
    if (kind === 'airfoil') { o.d = this.d * 3; o.cx = this.cx + this.d; o.angle = -8; }   /* chord 3 d; Re and Cd on the chord */
    if (kind === 'plate') o.d = this.d;
    this.sim.setObstacle(L.shape(this.nx, this.ny, kind, o)); this.restart();
  };
  Panel.prototype.restart = function () {
    this.sim.setNu(U * (this.shape === 'airfoil' ? this.d * 3 : this.d) / S.re);
    this.sim.reset(); this.trc.length = 0; this.seeded = false; this.lift.length = 0; this.drag.length = 0; this.tt.length = 0;
  };
  Panel.prototype.advance = function (n) {
    this.sim.step(n);
    var F = this.sim.force(); this.lift.push(F.fy); this.drag.push(F.fx); this.tt.push(this.sim.time);
    while (this.tt.length && this.tt[0] < this.sim.time - WIN) { this.lift.shift(); this.drag.shift(); this.tt.shift(); }
    this.moveTracers(n);
  };
  Panel.prototype.vel = function (x, y) {
    var f = this.sim.fields(), nx = this.nx, ny = this.ny;
    if (x < 0 || y < 0 || x > nx - 1.001 || y > ny - 1.001) return null;
    var i = x | 0, j = y | 0, a = x - i, b = y - j, k = i + j * nx;
    if (f.solid[k] && f.solid[k + 1] && f.solid[k + nx] && f.solid[k + nx + 1]) return null;
    var u = (f.ux[k] * (1 - a) + f.ux[k + 1] * a) * (1 - b) + (f.ux[k + nx] * (1 - a) + f.ux[k + nx + 1] * a) * b;
    var v = (f.uy[k] * (1 - a) + f.uy[k + 1] * a) * (1 - b) + (f.uy[k + nx] * (1 - a) + f.uy[k + nx + 1] * a) * b;
    return [u, v];
  };
  Panel.prototype.moveTracers = function (n) {
    /* release tracers at the inlet at the rate that keeps about one per 90 grid points once the channel is full:
       count / transit time, with the transit time = channel length / (inlet speed x steps per frame) */
    if (!this.trc.length && !this.seeded) {          /* fill the channel at the start so there is no front */
      this.seeded = true;
      for (var q = 0; q < this.nx * this.ny / 90; q++) this.trc.push({ x: 1 + Math.random() * (this.nx - 3), y: 1 + Math.random() * (this.ny - 2), h: [] });
    }
    this.acc = (this.acc || 0) + (this.ny / 90) * U * n;
    while (this.acc >= 1) { this.acc -= 1; this.trc.push({ x: 1 + Math.random(), y: 1 + Math.random() * (this.ny - 2), h: [] }); }
    if (this.trc.length > this.nx * this.ny / 45) this.trc.splice(0, this.trc.length - Math.round(this.nx * this.ny / 45));
    for (var i = this.trc.length - 1; i >= 0; i--) {
      var p = this.trc[i], v = this.vel(p.x, p.y);
      if (!v) { this.trc.splice(i, 1); continue; }
      p.h.push(p.x, p.y); if (p.h.length > 16) p.h.splice(0, 2);
      p.x += v[0] * n; p.y += v[1] * n;              /* lattice velocity x steps = nodes moved */
      if (p.x >= this.nx - 1) this.trc.splice(i, 1);
    }
  };
  /* colour maps: speed (blue to red, as the other CFD figures) and vorticity (blue, white, red) */
  var STOPS = [[40, 70, 200], [40, 190, 230], [90, 210, 110], [250, 210, 60], [240, 70, 50]];
  function ramp(t) {
    t = Math.max(0, Math.min(0.9999, t)) * (STOPS.length - 1); var i = t | 0, a = t - i, p = STOPS[i], q = STOPS[i + 1];
    return [p[0] + (q[0] - p[0]) * a, p[1] + (q[1] - p[1]) * a, p[2] + (q[2] - p[2]) * a];
  }
  function diverge(t) {
    t = Math.max(-1, Math.min(1, t));
    return t < 0 ? [255 + (35 - 255) * -t, 255 + (90 - 255) * -t, 255 + (200 - 255) * -t] : [255 + (220 - 255) * t, 255 + (50 - 255) * t, 255 + (45 - 255) * t];
  }
  Panel.prototype.draw = function () {
    var f = this.sim.fields(), nx = this.nx, ny = this.ny, px = this.img.data, vort = S.view === 'vort';
    var vs = 0.25 * U * 12 / this.d;                     /* vorticity scale grows on smaller grids */
    for (var y = 0; y < ny; y++) for (var x = 0; x < nx; x++) {
      var k = x + y * nx, o = 4 * (x + (ny - 1 - y) * nx), c;
      if (f.solid[k]) { px[o] = 214; px[o + 1] = 220; px[o + 2] = 228; px[o + 3] = 255; continue; }
      if (vort) {
        var xp = Math.min(nx - 1, x + 1), xm = Math.max(0, x - 1), yp = Math.min(ny - 1, y + 1), ym = Math.max(0, y - 1);
        var w = (f.uy[xp + y * nx] - f.uy[xm + y * nx]) / (xp - xm) - (f.ux[x + yp * nx] - f.ux[x + ym * nx]) / (yp - ym);
        c = diverge(w / vs * 4);
      } else c = ramp(Math.sqrt(f.ux[k] * f.ux[k] + f.uy[k] * f.uy[k]) / (1.6 * U));
      px[o] = c[0]; px[o + 1] = c[1]; px[o + 2] = c[2]; px[o + 3] = 255;
    }
    this.octx.putImageData(this.img, 0, 0);
    var W = this.cv.width, H = this.cv.height, g = this.ctx, sx = W / nx, sy = H / ny;
    g.imageSmoothingEnabled = true; g.drawImage(this.off, 0, 0, W, H);
    g.lineCap = 'round'; g.lineWidth = Math.max(1, W / 700);
    g.strokeStyle = vort ? 'rgba(20,30,50,.55)' : 'rgba(255,255,255,.72)';
    for (var i = 0; i < this.trc.length; i++) {
      var p = this.trc[i], h = p.h; if (h.length < 4) continue;
      g.beginPath(); g.moveTo(h[0] * sx, H - h[1] * sy);
      for (var j = 2; j < h.length; j += 2) g.lineTo(h[j] * sx, H - h[j + 1] * sy);
      g.lineTo(p.x * sx, H - p.y * sy); g.stroke();
    }
  };
  /* shedding frequency from upward crossings of the mean lift, drag coefficient from the mean drag */
  Panel.prototype.stats = function () {
    /* uses the last WIN solver steps once the flow has run for START steps: about 12 shedding periods of a cylinder */
    var l = this.lift, tt = this.tt, m = 0, i, n = l.length;
    if (n < 20 || this.sim.time < START) return null;
    for (i = 0; i < n; i++) m += l[i]; m /= n;
    var ups = [], amp = 0;
    for (i = 1; i < n; i++) { amp = Math.max(amp, Math.abs(l[i] - m)); if (l[i - 1] < m && l[i] >= m) ups.push(tt[i - 1] + (tt[i] - tt[i - 1]) * (m - l[i - 1]) / (l[i] - l[i - 1])); }
    var dsum = 0; for (i = 0; i < n; i++) dsum += this.drag[i];
    var dref = this.shape === 'airfoil' ? this.d * 3 : this.d, q = 0.5 * U * U * dref, d0 = this.d;
    var cd = dsum / n / q, st = null;
    /* a start-up oscillation that is dying away is not shedding: compare the swing in the two halves of the window */
    var h = Math.floor(n / 2), a1 = 0, a2 = 0;
    for (i = 0; i < n; i++) { var dv = Math.abs(l[i] - m); if (i < h) a1 = Math.max(a1, dv); else a2 = Math.max(a2, dv); }
    var decaying = a2 < 0.6 * a1;
    if (amp / q > 0.03 && ups.length >= 4 && !decaying) {
      var per = [], pm = 0, sd = 0;
      for (i = 1; i < ups.length; i++) { per.push(ups[i] - ups[i - 1]); pm += ups[i] - ups[i - 1]; }
      pm /= per.length; per.forEach(function (p) { sd += (p - pm) * (p - pm); }); sd = Math.sqrt(sd / per.length);
      var stc = d0 / pm / U;                            /* St on the size across the flow, for the plausibility check */
      if (sd / pm < 0.15 && stc > 0.05 && stc < 0.5) st = dref / pm / U;   /* only a regular, plausible oscillation counts */
    }
    return { cd: cd, st: st, shed: st !== null, amp: decaying ? amp / q : a2 / q };
  };

  /* ----- layout: one large panel, or four small ones for "Compare all" ----- */
  var main = new Panel(cv, 260, 100, 12, 48), smalls = [], cells = [];
  SHAPES.forEach(function (k) {
    var wrap = document.createElement('div'); wrap.className = 'cfd1-mini';
    var c = document.createElement('canvas'); c.setAttribute('aria-hidden', 'true');
    var t = document.createElement('span'); t.className = 'cfd1-mini-t'; t.textContent = NAMES[k];
    wrap.appendChild(c); wrap.appendChild(t); grid.appendChild(wrap);
    var p = new Panel(c, 208, 80, 10, 40); p.setShape(k); smalls.push(p); cells.push(t);
  });
  main.setShape('cylinder');
  function sizeCanvas(c) {
    var r = c.getBoundingClientRect(), dpr = Math.min(window.devicePixelRatio || 1, 2);
    var w = Math.max(2, Math.round(r.width * dpr)), h = Math.max(2, Math.round(r.height * dpr));
    if (c.width !== w || c.height !== h) { c.width = w; c.height = h; }
  }
  function resize() { sizeCanvas(cv); smalls.forEach(function (p) { sizeCanvas(p.cv); }); }
  window.addEventListener('resize', resize);

  /* ----- text ----- */
  function fmt(x, d) { return x === null || !isFinite(x) ? '–' : x.toFixed(d); }
  var SAY = {
    start: 'The flow has just been switched on. The wake grows behind the object as slow liquid builds up there.',
    steady: 'Steady wake: two vortices sit behind the object and stay put. Below a Reynolds number of about 47 a cylinder never sheds, however long you wait.',
    shed: 'Vortex shedding: the wake swings from side to side and sheds vortices of alternating spin, the von Kármán vortex street. The shedding frequency is what fatigues thermowells and vibrates heat exchanger tubes.',
    plate: 'A flat plate across the flow sheds hard from its sharp edges. Its drag coefficient is well above the cylinder’s, because the flow cannot follow a sharp edge round.',
    airfoil: 'A streamlined shape at a small angle: the flow follows the surface, the wake is thin and the drag is a fraction of the cylinder’s at the same Reynolds number.',
    all: 'All four objects at the same inlet speed and Reynolds number, side by side, on smaller grids. For the airfoil the Reynolds number is based on its chord, three times the others’ size, so its liquid is three times as viscous.'
  };
  function update(n) {
    var re = S.re; $('cfd1-re-o').textContent = re;
    var air = S.shape === 'airfoil', sizeMm = air ? 30 : 10, w = re * 1.0e-6 / (sizeMm / 1000) * 1000;   /* water at 20 °C, nu = 1.0e-6 m2/s */
    $('cfd1-wl').textContent = S.shape === 'all' ? 'Water past 10\u00a0mm objects' : 'Water past a ' + { cylinder: '10\u00a0mm rod', square: '10\u00a0mm square bar', plate: '10\u00a0mm plate', airfoil: '30\u00a0mm-chord airfoil' }[S.shape];
    $('cfd1-w').textContent = (w < 10 ? w.toFixed(1) : w.toFixed(0)) + ' mm/s';
    $('cfd1-t').textContent = (S.shape === 'all' ? smalls[0].sim.time : main.sim.time).toLocaleString('en-CA');
    var chip = $('cfd1-chip'), key;
    if (S.shape === 'all') {
      smalls.forEach(function (p, i) { var s = p.stats(); cells[i].textContent = NAMES[SHAPES[i]] + (s ? ' · Cd ' + fmt(s.cd, 2) + (s.st ? ' · St ' + fmt(s.st, 3) : '') : ''); });
      $('cfd1-state').textContent = 'Four channels'; $('cfd1-st').textContent = 'see panels'; $('cfd1-cd').textContent = 'see panels';
      chip.textContent = 'Compare all · Re ' + re; key = 'all';
    } else {
      var s = main.stats(), started = main.sim.time > START;
      var st = s && s.shed ? s.st : null;
      $('cfd1-st').textContent = st ? fmt(st, 3) : (started && s && s.amp <= 0.03 ? 'no shedding' : '–');
      $('cfd1-cd').textContent = s ? fmt(s.cd, 2) : '–';
      var state = !started ? 'Starting' : st ? 'Shedding' : s && s.amp > 0.03 ? 'Settling' : 'Steady wake';
      $('cfd1-state').textContent = state;
      chip.textContent = NAMES[S.shape] + ' · ' + (state === 'Shedding' ? 'vortex shedding' : state === 'Steady wake' ? 'steady wake' : 'wake forming');
      key = !started || state === 'Settling' ? 'start' : S.shape === 'plate' && st ? 'plate' : S.shape === 'airfoil' ? 'airfoil' : st ? 'shed' : 'steady';
    }
    $('cfd1-say').textContent = SAY[key];
  }
  function press(btns, attr, val) { btns.forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute(attr) === val ? 'true' : 'false'); }); }
  function setShape(k) {
    S.shape = k; press(shapeBtns, 'data-shape', k);
    var all = k === 'all'; grid.hidden = !all; stage.classList.toggle('is-all', all); cv.style.visibility = all ? 'hidden' : 'visible';
    if (all) smalls.forEach(function (p) { p.restart(); }); else main.setShape(k);
    resize();
  }
  function user() { S.tour = false; S.idle = 0; fig.classList.remove('is-touring'); }
  shapeBtns.forEach(function (b) { b.addEventListener('click', function () { user(); setShape(b.getAttribute('data-shape')); }); });
  viewBtns.forEach(function (b) { b.addEventListener('click', function () {
    user(); S.view = b.getAttribute('data-view'); press(viewBtns, 'data-view', S.view);
    $('cfd1-grad').className = S.view === 'vort' ? 'div' : 'grad';
    $('cfd1-leg').textContent = S.view === 'vort' ? 'Spin: blue clockwise, red anticlockwise' : 'Local speed, still to 1.6 × inlet speed';
  }); });
  inRe.addEventListener('input', function () {
    user(); S.re = parseInt(inRe.value, 10);
    if (S.shape === 'all') smalls.forEach(function (p) { p.restart(); }); else main.restart();
  });
  $('cfd1-restart').addEventListener('click', function () { user(); if (S.shape === 'all') smalls.forEach(function (p) { p.restart(); }); else main.restart(); });

  /* ----- loop: solve as many steps per frame as keeps the page smooth ----- */
  var per = reduce ? 4 : 12, last = performance.now(), visible = true, tick = 0;
  if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; }).observe(fig);
  function frame(now) {
    var dt = Math.min(0.1, (now - last) / 1000); last = now;
    if (visible && !document.hidden) {
      var t0 = performance.now(), n = per;
      if (S.shape === 'all') smalls.forEach(function (p) { p.advance(n); p.draw(); });
      else { main.advance(n); main.draw(); }
      var cost = performance.now() - t0;               /* keep the solver near 10 ms a frame */
      if (cost < 7 && per < 40) per++; else if (cost > 13 && per > 3) per--;
      if (++tick % 10 === 0) update(n);
      if (S.tour) {
        S.tourT += dt;
        var done = Math.min(S.tourT / TOUR_S, main.sim.time / TOUR_STEPS);   /* both a minimum time and a minimum of solver steps */
        fig.style.setProperty('--cfd1-tour', Math.min(1, done));
        if (done >= 1) { S.tourT = 0; var i = SHAPES.indexOf(S.shape); setShape(i < 0 ? 'cylinder' : SHAPES[(i + 1) % 4]); }
      } else if ((S.idle += dt) > IDLE_S) { S.tour = true; S.tourT = 0; fig.classList.add('is-touring'); }
    }
    requestAnimationFrame(frame);
  }
  fig.classList.add('is-touring'); stage.classList.add('is-live');
  resize(); update(per); requestAnimationFrame(frame);
})();
