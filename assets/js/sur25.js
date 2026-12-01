/* Figure 2 of Vol. 106, Issue 25: the trained surrogates of the stirred-reactor CFD, live.
   Data: the JSON in #s25-data, written by content/journal/figure-scripts/surrogate_figs.py from the models trained in
   content/journal/proc/models/surrogate/ (Gaussian process: kernel hyperparameters, training inputs, weights and the
   inverse covariance; quadratic response surface coefficients; the five networks' weights; the published baseline).
   Reader picks blade angle, D/T and C/T; the charts show Np and Nq against blade angle for the chosen D/T and C/T, with
   the Gaussian process's 95% band, the training range shaded and the CFD cases nearby. Loops on its own until the reader
   touches a control and resumes after a minute without input. Styles: assets/css/sur25.css. */
(function () {
  var root = document.getElementById('s25');
  if (!root) return;
  var D = JSON.parse(document.getElementById('s25-data').textContent);
  var fig = root.closest('figure');
  root.hidden = false;
  if (fig) fig.classList.add('j-fig-live-on');
  var NS = 'http://www.w3.org/2000/svg';
  var $ = function (id) { return document.getElementById(id); };
  var LO = D.lo, HI = D.hi;
  var state = { angle: 45, d_t: D.base.d_t, c_t: D.base.c_t, mode: 'gp' };
  var auto = true, idleT = null, t0 = performance.now(), raf = null, visible = true, pinned = null;  // pinned: view the reader chose (V5.93)

  function sc(x) { return [(x[0] - LO[0]) / (HI[0] - LO[0]), (x[1] - LO[1]) / (HI[1] - LO[1]), (x[2] - LO[2]) / (HI[2] - LO[2])]; }

  function gp(m, x) {          // scikit-learn GaussianProcessRegressor, constant x RBF + white, normalize_y
    var s = sc(x), n = m.X.length, k = new Array(n), mu = 0;
    for (var i = 0; i < n; i++) {
      var d = 0;
      for (var j = 0; j < 3; j++) { var q = (s[j] - m.X[i][j]) / m.l[j]; d += q * q; }
      k[i] = m.c * Math.exp(-0.5 * d); mu += k[i] * m.alpha[i];
    }
    var v = m.c + m.w;
    for (i = 0; i < n; i++) { var r = 0; for (j = 0; j < n; j++) r += m.Kinv[i][j] * k[j]; v -= k[i] * r; }
    return [mu * m.ys + m.ym, Math.sqrt(Math.max(v, 0)) * m.ys];
  }
  function rs(c, x) {
    var s = sc(x), f = [1, s[0], s[1], s[2], s[0] * s[0], s[0] * s[1], s[0] * s[2], s[1] * s[1], s[1] * s[2], s[2] * s[2]], y = 0;
    for (var i = 0; i < 10; i++) y += c[i] * f[i];
    return y;
  }
  function nn(m, x) {
    var s = sc(x), tot = 0;
    m.nets.forEach(function (net) {
      var a = s;
      for (var L = 0; L < net.W.length; L++) {
        var W = net.W[L], b = net.b[L], o = new Array(b.length);
        for (var j = 0; j < b.length; j++) { var z = b[j]; for (var i = 0; i < a.length; i++) z += a[i] * W[i][j]; o[j] = L < net.W.length - 1 ? Math.tanh(z) : z; }
        a = o;
      }
      tot += a[0];
    });
    return tot / m.nets.length * m.sd + m.mu;
  }
  function base(t, x) {
    if (t === 'Nq') return D.base_nq;
    var th = x[0] * Math.PI / 180, f = Math.pow(2 * th / Math.PI, 0.9) * Math.pow(Math.sin(th), 1.6);
    return D.base_np45 * f / D.base_f45;
  }

  // ---- charts -----------------------------------------------------------------------------------------------------
  var W = 320, H = 220, PL = 46, PR = 12, PT = 14, PB = 36, AX = [20, 90];
  function el(tag, a, p) { var e = document.createElementNS(NS, tag); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  function chart(id, t) {
    var svg = $(id), yr = D.yrange[t], g = {};
    var X = function (v) { return PL + (v - AX[0]) / (AX[1] - AX[0]) * (W - PL - PR); };
    var Y = function (v) { return PT + (1 - (v - yr[0]) / (yr[1] - yr[0])) * (H - PT - PB); };
    el('rect', { x: X(LO[0]), y: PT, width: X(HI[0]) - X(LO[0]), height: H - PT - PB, class: 's25-range' }, svg);
    for (var v = 20; v <= 90; v += 10) {
      el('line', { x1: X(v), x2: X(v), y1: H - PB, y2: H - PB + 4, class: 's25-tick' }, svg);
      el('text', { x: X(v), y: H - PB + 16, class: 's25-tl', 'text-anchor': 'middle' }, svg).textContent = v;
    }
    D.yticks[t].forEach(function (v) {
      el('line', { x1: PL, x2: W - PR, y1: Y(v), y2: Y(v), class: 's25-grid' }, svg);
      el('text', { x: PL - 6, y: Y(v) + 4, class: 's25-tl', 'text-anchor': 'end' }, svg).textContent = v.toFixed(D.ydec[t]);
    });
    el('line', { x1: PL, x2: PL, y1: PT, y2: H - PB, class: 's25-axis' }, svg);
    el('line', { x1: PL, x2: W - PR, y1: H - PB, y2: H - PB, class: 's25-axis' }, svg);
    el('text', { x: (PL + W - PR) / 2, y: H - 4, class: 's25-al', 'text-anchor': 'middle' }, svg).textContent = 'Blade angle (°)';
    el('text', { x: 12, y: (PT + H - PB) / 2, class: 's25-al', 'text-anchor': 'middle', transform: 'rotate(-90 12 ' + (PT + H - PB) / 2 + ')' }, svg).textContent = t === 'Np' ? 'Power number Np' : 'Pumping number Nq';
    el('text', { x: (X(LO[0]) + X(HI[0])) / 2, y: PT + 11, class: 's25-tag', 'text-anchor': 'middle' }, svg).textContent = 'training range';
    g.band = el('path', { class: 's25-band' }, svg);
    g.lines = {};
    ['base', 'rs', 'nn', 'gp'].forEach(function (k) { g.lines[k] = el('path', { class: 's25-line s25-' + k }, svg); });
    g.pts = el('g', {}, svg);
    g.mark = el('circle', { r: 5, class: 's25-mark' }, svg);
    g.X = X; g.Y = Y; g.svg = svg; g.yr = yr; g.t = t;
    return g;
  }
  var C = { Np: chart('s25-np', 'Np'), Nq: chart('s25-nq', 'Nq') };

  function clampY(g, v) { return Math.max(g.yr[0], Math.min(g.yr[1], v)); }
  function draw() {
    var all = state.mode === 'all';
    ['Np', 'Nq'].forEach(function (t) {
      var g = C[t], m = D.models[t], up = '', lo = '', paths = { gp: '', rs: '', nn: '', base: '' };
      for (var a = AX[0]; a <= AX[1] + 1e-9; a += 1) {
        var x = [a, state.d_t, state.c_t], p = gp(m.gp, x), px = g.X(a).toFixed(1);
        up += (a === AX[0] ? 'M' : 'L') + px + ',' + g.Y(clampY(g, p[0] + 2 * p[1])).toFixed(1);
        lo = 'L' + px + ',' + g.Y(clampY(g, p[0] - 2 * p[1])).toFixed(1) + lo;
        paths.gp += (a === AX[0] ? 'M' : 'L') + px + ',' + g.Y(clampY(g, p[0])).toFixed(1);
        if (all) {
          paths.rs += (a === AX[0] ? 'M' : 'L') + px + ',' + g.Y(clampY(g, rs(m.rs, x))).toFixed(1);
          paths.nn += (a === AX[0] ? 'M' : 'L') + px + ',' + g.Y(clampY(g, nn(m.nn, x))).toFixed(1);
          paths.base += (a === AX[0] ? 'M' : 'L') + px + ',' + g.Y(clampY(g, base(t, x))).toFixed(1);
        }
      }
      g.band.setAttribute('d', up + lo.replace(/^L/, 'L') + 'Z');
      for (var k in paths) { g.lines[k].setAttribute('d', paths[k]); g.lines[k].style.display = (k === 'gp' || all) ? '' : 'none'; }
      // CFD cases near the chosen D/T and C/T
      while (g.pts.firstChild) g.pts.removeChild(g.pts.firstChild);
      D.cases.forEach(function (c) {
        var dd = Math.abs(c.d_t - state.d_t) / 0.05, dc = Math.abs(c.c_t - state.c_t) / 0.08, d = Math.sqrt(dd * dd + dc * dc);
        if (d > 1) return;
        var e = el('circle', { cx: g.X(c.angle), cy: g.Y(clampY(g, c[t])), r: 4, class: 's25-pt s25-' + c.set }, g.pts);
        e.style.opacity = (1 - 0.75 * d).toFixed(2);
      });
      var p0 = gp(m.gp, [state.angle, state.d_t, state.c_t]);
      g.mark.setAttribute('cx', g.X(state.angle)); g.mark.setAttribute('cy', g.Y(clampY(g, p0[0])));
      $('s25-v-' + t).textContent = p0[0].toFixed(t === 'Np' ? 2 : 3) + ' ± ' + (2 * p0[1]).toFixed(t === 'Np' ? 2 : 3);
    });
    var x = [state.angle, state.d_t, state.c_t], np_ = gp(D.models.Np.gp, x)[0], Dm = state.d_t * D.T;
    $('s25-v-P').textContent = (np_ * D.rho * Math.pow(D.N, 3) * Math.pow(Dm, 5) / 1000).toFixed(2) + ' kW';
    $('s25-v-D').textContent = Dm.toFixed(2) + ' m';
    var out = [];
    if (x[0] < LO[0] || x[0] > HI[0]) out.push('blade angle');
    if (x[1] < LO[1] || x[1] > HI[1]) out.push('D/T');
    if (x[2] < LO[2] || x[2] > HI[2]) out.push('C/T');
    var note = $('s25-note');
    note.textContent = out.length ? 'Outside the training range in ' + out.join(', ') + ': the prediction is an extrapolation, and the band is the model’s own estimate of its error.' : 'Inside the training range of the ' + D.n_train + ' settled training cases.';
    note.className = 's25-note' + (out.length ? ' s25-out' : '');
    ['angle', 'd_t', 'c_t'].forEach(function (k) {
      var i = $('s25-' + k); if (document.activeElement !== i) i.value = state[k];
      $('s25-o-' + k).textContent = k === 'angle' ? (function (v) { return v.toFixed(v % 1 ? 1 : 0); })(Math.round(state[k] * 2) / 2) + '°' : state[k].toFixed(3);
    });
  }

  // ---- controls ---------------------------------------------------------------------------------------------------
  function touch() {
    auto = false; root.classList.remove('s25-auto');
    clearTimeout(idleT); idleT = setTimeout(function () { auto = true; root.classList.add('s25-auto'); t0 = performance.now(); loop(); }, 60000);
  }
  ['angle', 'd_t', 'c_t'].forEach(function (k) {
    $('s25-' + k).addEventListener('input', function (e) { touch(); state[k] = parseFloat(e.target.value); draw(); });
  });
  [].forEach.call(root.querySelectorAll('.s25-tab'), function (b) {
    b.addEventListener('click', function () {
      // V5.93: choosing a view keeps the sweep running in that view (only the sliders pause it)
      pinned = state.mode = b.getAttribute('data-m');
      [].forEach.call(root.querySelectorAll('.s25-tab'), function (o) { o.setAttribute('aria-pressed', o === b ? 'true' : 'false'); });
      root.classList.toggle('s25-all', state.mode === 'all'); draw();
      if (auto) loop();
    });
  });
  // automatic tour: D/T and C/T trace a slow loop that runs a little outside the training range, the angle sweeps
  function loop() {
    clearTimeout(raf);
    if (!auto || !visible) return;
    var s = (performance.now() - t0) / 1000;
    state.d_t = 0.375 + 0.15 * Math.sin(s * 0.21);
    state.c_t = 0.35 + 0.16 * Math.sin(s * 0.13 + 1.0);
    state.angle = 50 + 32 * Math.sin(s * 0.37);
    var mm = Math.floor(s / 24) % 2; state.mode = pinned || (mm ? 'all' : 'gp');
    [].forEach.call(root.querySelectorAll('.s25-tab'), function (o) { o.setAttribute('aria-pressed', o.getAttribute('data-m') === state.mode ? 'true' : 'false'); });
    root.classList.toggle('s25-all', state.mode === 'all');
    draw();
    raf = setTimeout(function () { requestAnimationFrame(loop); }, 90);
  }
  document.addEventListener('visibilitychange', function () { visible = !document.hidden; if (visible && auto) loop(); });
  root.classList.add('s25-auto');
  draw(); loop();
})();
