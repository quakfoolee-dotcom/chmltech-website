/* CFD series Part 3: the mesh study figure (V5.88).
   Reads the OpenFOAM results in assets/data/cfd/part3/ (one file per mesh plus study.json, written by content/cfd/part3/post.py)
   and draws the solved speed in every cell, the mesh lines, tracers carried by the solved velocity, and the convergence chart.
   Tours the meshes on its own; a click stops the tour, which resumes after a minute without clicks. */
(function () {
  'use strict';
  var fig = document.getElementById('cfd3');
  if (!fig) return;
  var base = fig.getAttribute('data-src') || '../assets/data/cfd/part3/';
  var ORDER = ['u20', 'u40', 'u80', 'u160', 'g40w', 'g40c'];
  var TOUR = ORDER.concat(['all']);
  var SHORT = { u20: '20 × 20', u40: '40 × 40', u80: '80 × 80', u160: '160 × 160', g40w: '40 × 40, fine at walls', g40c: '40 × 40, fine in middle' };
  var TILE = { u20: '20²', u40: '40²', u80: '80²', u160: '160²', g40w: '40² walls', g40c: '40² middle' };
  var M = {}, S = null, cur = 'u20', chart = 'conv', showLines = true;
  var $ = function (id) { return document.getElementById(id); };
  var stage = $('cfd3-stage'), cv = $('cfd3-cv'), grid = $('cfd3-grid'), svg = $('cfd3-svg');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function nf(x, d) { return x.toLocaleString('en-CA', { minimumFractionDigits: d, maximumFractionDigits: d }); }
  function sgn(x, d) { return (x < 0 ? '−' : '+') + nf(Math.abs(x), d); }

  /* ---------- data ---------- */
  function dec(b64, n, scale) {
    var bin = atob(b64), dv = new DataView(new ArrayBuffer(bin.length));
    for (var i = 0; i < bin.length; i++) dv.setUint8(i, bin.charCodeAt(i));
    var out = new Float32Array(n);
    for (var k = 0; k < n; k++) out[k] = dv.getInt16(2 * k, true) / scale;
    return out;
  }
  function prep(d) {
    var nx = d.nx, ny = d.ny, u = dec(d.u, nx * ny, d.scale), v = dec(d.v, nx * ny, d.scale);
    // padded sampling grid: cell centres plus the walls (lid u = 1 on top, no slip elsewhere)
    var X = [0], Y = [0], i, j;
    for (i = 0; i < nx; i++) X.push((d.xs[i] + d.xs[i + 1]) / 2); X.push(1);
    for (j = 0; j < ny; j++) Y.push((d.ys[j] + d.ys[j + 1]) / 2); Y.push(1);
    var W = nx + 2, H = ny + 2, PU = new Float32Array(W * H), PV = new Float32Array(W * H);
    for (j = 0; j < H; j++) for (i = 0; i < W; i++) {
      var k = j * W + i;
      if (j === H - 1) { PU[k] = (i === 0 || i === W - 1) ? 0.5 : 1; PV[k] = 0; }
      else if (j === 0 || i === 0 || i === W - 1) { PU[k] = 0; PV[k] = 0; }
      else { PU[k] = u[(j - 1) * nx + i - 1]; PV[k] = v[(j - 1) * nx + i - 1]; }
    }
    d.U = u; d.V = v; d.X = X; d.Y = Y; d.PU = PU; d.PV = PV; d.W = W; d.H = H;
    return d;
  }
  function find(A, x) { var lo = 0, hi = A.length - 2; while (lo < hi) { var m = (lo + hi + 1) >> 1; if (A[m] <= x) lo = m; else hi = m - 1; } return lo; }
  function sample(d, x, y, out) {
    var i = find(d.X, x), j = find(d.Y, y);
    var tx = (x - d.X[i]) / (d.X[i + 1] - d.X[i]), ty = (y - d.Y[j]) / (d.Y[j + 1] - d.Y[j]);
    var k = j * d.W + i, a = (1 - tx) * (1 - ty), b = tx * (1 - ty), c = (1 - tx) * ty, e = tx * ty;
    out[0] = a * d.PU[k] + b * d.PU[k + 1] + c * d.PU[k + d.W] + e * d.PU[k + d.W + 1];
    out[1] = a * d.PV[k] + b * d.PV[k + 1] + c * d.PV[k + d.W] + e * d.PV[k + d.W + 1];
  }

  /* ---------- colours ---------- */
  var STOPS = [[40, 70, 200], [40, 190, 230], [90, 210, 110], [250, 210, 60], [240, 70, 50]];
  function col(s) {
    var t = Math.max(0, Math.min(1, s / 0.8)) * (STOPS.length - 1), i = Math.min(STOPS.length - 2, Math.floor(t)), f = t - i, a = STOPS[i], b = STOPS[i + 1];
    return 'rgb(' + Math.round(a[0] + (b[0] - a[0]) * f) + ',' + Math.round(a[1] + (b[1] - a[1]) * f) + ',' + Math.round(a[2] + (b[2] - a[2]) * f) + ')';
  }

  /* ---------- one view: a canvas showing one mesh ---------- */
  function View(canvas, nTr, small) {
    this.c = canvas; this.g = canvas.getContext('2d'); this.nTr = nTr; this.small = small;
    this.mesh = null; this.bg = null; this.w = 0; this.h = 0; this.tr = [];
  }
  View.prototype.size = function () {
    var r = this.c.getBoundingClientRect(), dpr = Math.min(window.devicePixelRatio || 1, 2);
    var w = Math.max(1, Math.round(r.width * dpr)), h = Math.max(1, Math.round(r.height * dpr));
    if (w !== this.w || h !== this.h) { this.w = w; this.h = h; this.c.width = w; this.c.height = h; this.bg = null; }
  };
  View.prototype.set = function (d) { if (this.mesh !== d) { this.mesh = d; this.bg = null; this.seed(); } };
  View.prototype.seed = function () {
    this.tr = [];
    for (var n = 0; n < this.nTr; n++) this.tr.push(this.spawn({}));
  };
  View.prototype.spawn = function (p) {
    p.x = 0.02 + Math.random() * 0.96; p.y = 0.02 + Math.random() * 0.96; p.age = 0; p.life = 3 + Math.random() * 5; p.t = [];
    return p;
  };
  View.prototype.paintBg = function () {
    var d = this.mesh, w = this.w, h = this.h, off = document.createElement('canvas');
    off.width = w; off.height = h;
    var g = off.getContext('2d'), i, j;
    for (j = 0; j < d.ny; j++) for (i = 0; i < d.nx; i++) {
      var u = d.U[j * d.nx + i], v = d.V[j * d.nx + i];
      var x0 = Math.floor(d.xs[i] * w), x1 = Math.ceil(d.xs[i + 1] * w), y0 = Math.floor((1 - d.ys[j + 1]) * h), y1 = Math.ceil((1 - d.ys[j]) * h);
      g.fillStyle = col(Math.sqrt(u * u + v * v)); g.fillRect(x0, y0, x1 - x0, y1 - y0);
    }
    if (showLines) {
      var a = d.nx >= 160 ? 0.22 : d.nx >= 80 ? 0.32 : 0.45;
      g.strokeStyle = 'rgba(255,255,255,' + a + ')'; g.lineWidth = 1; g.beginPath();
      for (i = 0; i <= d.nx; i++) { var x = Math.round(d.xs[i] * (w - 1)) + 0.5; g.moveTo(x, 0); g.lineTo(x, h); }
      for (j = 0; j <= d.ny; j++) { var y = Math.round((1 - d.ys[j]) * (h - 1)) + 0.5; g.moveTo(0, y); g.lineTo(w, y); }
      g.stroke();
    }
    this.bg = off;
  };
  var tmp = [0, 0], tmp2 = [0, 0];
  View.prototype.step = function (dt) {
    var d = this.mesh; if (!d) return;
    var SP = 0.45;                                   // display speed: the 1 m/s lid crosses the 1 m cavity in about 2 s
    for (var n = 0; n < this.tr.length; n++) {
      var p = this.tr[n];
      sample(d, p.x, p.y, tmp);
      var mx = p.x + tmp[0] * SP * dt / 2, my = p.y + tmp[1] * SP * dt / 2;
      sample(d, Math.min(0.999, Math.max(0.001, mx)), Math.min(0.999, Math.max(0.001, my)), tmp2);
      p.x += tmp2[0] * SP * dt; p.y += tmp2[1] * SP * dt; p.age += dt;
      p.t.push(p.x, p.y); if (p.t.length > 24) p.t.splice(0, 2);
      if (p.age > p.life || p.x < 0.003 || p.x > 0.997 || p.y < 0.003 || p.y > 0.997) this.spawn(p);
    }
  };
  View.prototype.draw = function () {
    var d = this.mesh; if (!d) return;
    this.size();
    if (!this.bg) this.paintBg();
    var g = this.g, w = this.w, h = this.h, k = Math.min(w, h) / 500;
    g.drawImage(this.bg, 0, 0);
    g.lineCap = 'round'; g.lineWidth = Math.max(1, 1.6 * k);
    for (var n = 0; n < this.tr.length; n++) {
      var t = this.tr[n].t, m = t.length / 2; if (m < 2) continue;
      var fade = Math.min(1, this.tr[n].age / 0.4, (this.tr[n].life - this.tr[n].age) / 0.6);
      g.strokeStyle = 'rgba(255,255,255,' + (0.75 * Math.max(0, fade)).toFixed(3) + ')';
      g.beginPath(); g.moveTo(t[0] * w, (1 - t[1]) * h);
      for (var q = 1; q < m; q++) g.lineTo(t[2 * q] * w, (1 - t[2 * q + 1]) * h);
      g.stroke();
    }
    // the lid
    g.fillStyle = 'rgba(230,238,248,.9)'; g.fillRect(0, 0, w, Math.max(3, 5 * k));
    if (!this.small) {
      g.font = '600 ' + Math.round(13 * k) + 'px Inter,system-ui,sans-serif'; g.textAlign = 'right';
      var lt = 'Lid moves right, 1 m/s  →', lw = g.measureText(lt).width;
      g.fillStyle = 'rgba(6,24,51,.85)'; g.fillRect(w - lw - 22 * k, 10 * k, lw + 14 * k, 20 * k);
      g.fillStyle = '#fff'; g.fillText(lt, w - 15 * k, 25 * k);
      // the vertical centreline and the measured point
      g.setLineDash([6 * k, 5 * k]); g.strokeStyle = 'rgba(255,255,255,.7)'; g.lineWidth = Math.max(1, 1.2 * k);
      g.beginPath(); g.moveTo(w / 2, 34 * k); g.lineTo(w / 2, h); g.stroke(); g.setLineDash([]);
    }
    var py = (1 - d.umin_at) * h;
    g.fillStyle = '#8DC63F'; g.strokeStyle = 'rgba(6,24,51,.9)'; g.lineWidth = Math.max(1.5, 2 * k);
    g.beginPath(); g.arc(w / 2, py, Math.max(3.5, 6 * k), 0, 2 * Math.PI); g.fill(); g.stroke();
    if (!this.small) {
      g.fillStyle = '#fff'; g.textAlign = 'left'; g.font = '600 ' + Math.round(12.5 * k) + 'px Inter,system-ui,sans-serif';
      g.fillText('Strongest backflow ' + nf(Math.abs(d.umin), 3) + ' m/s', w / 2 + 12 * k, py + 4 * k);
    }
  };

  var main = new View(cv, 520, false), tiles = [];

  /* ---------- chart ---------- */
  var CW = 320, CH = 258, L = 48, R = 12, T = 64, B = 40;
  function el(n, a, txt) {
    var e = document.createElementNS('http://www.w3.org/2000/svg', n);
    for (var k in a) e.setAttribute(k, a[k]);
    if (txt != null) e.textContent = txt;
    svg.appendChild(e); return e;
  }
  function drawChart() {
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    if (!S) return;
    if (chart === 'conv') convChart(); else profChart();
  }
  function convChart() {
    var lo = Math.log10(200), hi = Math.log10(50000), y0 = 0.31, y1 = 0.395;
    var X = function (n) { return L + (Math.log10(n) - lo) / (hi - lo) * (CW - L - R); };
    var Y = function (v) { return T + (y1 - v) / (y1 - y0) * (CH - T - B); };
    el('text', { x: 6, y: 13, 'class': 't' }, 'Strongest backflow, m/s');
    [0.32, 0.34, 0.36, 0.38].forEach(function (v) {
      el('line', { x1: L, x2: CW - R, y1: Y(v), y2: Y(v), stroke: 'rgba(255,255,255,.1)' });
      el('text', { x: L - 6, y: Y(v) + 3.5, 'text-anchor': 'end' }, nf(v, 2));
    });
    [400, 1600, 6400, 25600].forEach(function (n) {
      el('line', { x1: X(n), x2: X(n), y1: T, y2: CH - B, stroke: 'rgba(255,255,255,.07)' });
      el('text', { x: X(n), y: CH - B + 14, 'text-anchor': 'middle' }, n.toLocaleString('en-CA'));
    });
    el('text', { x: (L + CW - R) / 2, y: CH - 8, 'text-anchor': 'middle' }, 'Cells (log scale)');
    var ref = Math.abs(S.reference.umin.value), g = S.gci.umin, f = S.meshes.u160, xf = X(f.cells);
    el('line', { x1: L, x2: CW - R, y1: Y(ref), y2: Y(ref), stroke: '#8DC63F', 'stroke-width': 1.4, 'stroke-dasharray': '5 4' });
    el('text', { x: L + 4, y: Y(ref) - 5, fill: '#8DC63F' }, 'Benchmark ' + nf(ref, 4));
    // legend above the plot: the GCI band belongs to the finest-mesh result; the extrapolated value is its own marker
    el('rect', { x: L, y: 21, width: 8, height: 10, fill: 'rgba(250,210,60,.5)', stroke: '#FAD23C', 'stroke-width': 1 });
    el('text', { x: L + 13, y: 30, fill: '#FAD23C' }, '160 × 160 with GCI band: ' + nf(Math.abs(f.umin), 4) + ' ± ' + nf(g.gci_abs, 4));
    el('circle', { cx: L + 4, cy: 41, r: 3.5, fill: 'none', stroke: '#fff', 'stroke-width': 1.6 });
    el('text', { x: L + 13, y: 45 }, 'Extrapolated (Richardson): ' + nf(Math.abs(g.ext), 4));
    var bt = Y(Math.abs(f.umin) + g.gci_abs), bb = Y(Math.abs(f.umin) - g.gci_abs);
    el('rect', { x: xf + 9, width: 9, y: bt, height: Math.max(3, bb - bt), fill: 'rgba(250,210,60,.5)', stroke: '#FAD23C', 'stroke-width': 1 });
    el('line', { x1: xf + 6, x2: xf + 21, y1: Y(Math.abs(f.umin)), y2: Y(Math.abs(f.umin)), stroke: '#FAD23C', 'stroke-width': 1.4 });
    el('circle', { cx: xf + 27, cy: Y(Math.abs(g.ext)), r: 3.5, fill: 'none', stroke: '#fff', 'stroke-width': 1.6 });
    var pts = ['u20', 'u40', 'u80', 'u160'].map(function (n) { return [X(S.meshes[n].cells), Y(Math.abs(S.meshes[n].umin)), n]; });
    el('polyline', { points: pts.map(function (p) { return p[0] + ',' + p[1]; }).join(' '), fill: 'none', stroke: '#9FC6EA', 'stroke-width': 1.6 });
    pts.forEach(function (p) {
      var on = p[2] === cur || cur === 'all';
      el('circle', { cx: p[0], cy: p[1], r: on ? 5.5 : 4, fill: on ? '#fff' : '#9FC6EA', stroke: '#061833', 'stroke-width': 1.5 });
    });
    [['g40w', '#8DC63F', 'Fine at walls'], ['g40c', '#FF7A5C', 'Fine in middle']].forEach(function (q) {
      var m = S.meshes[q[0]], x = X(m.cells), y = Y(Math.abs(m.umin)), on = q[0] === cur || cur === 'all', r = on ? 6.5 : 5;
      el('path', { d: 'M' + x + ',' + (y - r) + 'L' + (x + r) + ',' + y + 'L' + x + ',' + (y + r) + 'L' + (x - r) + ',' + y + 'Z', fill: on ? q[1] : 'none', stroke: q[1], 'stroke-width': 1.8 });
      el('text', q[0] === 'g40w' ? { x: x - 10, y: y + 4, fill: q[1], 'text-anchor': 'end' } : { x: x + 10, y: y + 4, fill: q[1] }, q[2]);
    });
  }
  function profChart() {
    var mesh = cur === 'all' ? null : cur, x0 = -0.45, x1 = 1.0;
    var X = function (u) { return L + (u - x0) / (x1 - x0) * (CW - L - R); };
    var Y = function (y) { return T + (1 - y) * (CH - T - B); };
    el('text', { x: 6, y: 13, 'class': 't' }, 'Height in cavity, m');
    [0, 0.25, 0.5, 0.75, 1].forEach(function (y) {
      el('line', { x1: L, x2: CW - R, y1: Y(y), y2: Y(y), stroke: 'rgba(255,255,255,.08)' });
      el('text', { x: L - 6, y: Y(y) + 3.5, 'text-anchor': 'end' }, nf(y, 2));
    });
    [-0.4, 0, 0.5, 1].forEach(function (u) {
      el('line', { x1: X(u), x2: X(u), y1: T, y2: CH - B, stroke: u === 0 ? 'rgba(255,255,255,.25)' : 'rgba(255,255,255,.07)' });
      el('text', { x: X(u), y: CH - B + 14, 'text-anchor': 'middle' }, nf(u, 1));
    });
    el('text', { x: (L + CW - R) / 2, y: CH - 8, 'text-anchor': 'middle' }, 'Horizontal velocity on the centreline, m/s');
    var list = mesh ? [mesh] : ORDER;
    list.forEach(function (n) {
      var p = S.profiles[n], pts = [X(0) + ',' + Y(0)];
      for (var i = 0; i < p.y.length; i++) pts.push(X(p.u[i]).toFixed(1) + ',' + Y(p.y[i]).toFixed(1));
      pts.push(X(1) + ',' + Y(1));
      var c = n === 'g40w' ? '#8DC63F' : n === 'g40c' ? '#FF7A5C' : '#9FC6EA';
      el('polyline', { points: pts.join(' '), fill: 'none', stroke: mesh ? '#fff' : c, 'stroke-width': mesh ? 2 : 1.2, opacity: mesh ? 1 : 0.8 });
    });
    S.ghia_u.forEach(function (q) { el('rect', { x: X(q[1]) - 3, y: Y(q[0]) - 3, width: 6, height: 6, fill: 'none', stroke: '#FAD23C', 'stroke-width': 1.4 }); });
    var lx = X(0.35), ly1 = Y(0.32), ly2 = Y(0.18);
    el('rect', { x: lx - 2, y: ly1 - 4, width: 8, height: 8, fill: 'none', stroke: '#FAD23C', 'stroke-width': 1.4 });
    el('text', { x: lx + 12, y: ly1 + 4 }, 'Ghia et al. (1982)');
    el('line', { x1: lx - 4, x2: lx + 8, y1: ly2, y2: ly2, stroke: mesh ? '#fff' : '#9FC6EA', 'stroke-width': 2 });
    el('text', { x: lx + 12, y: ly2 + 4 }, mesh ? SHORT[mesh] : 'All six meshes');
  }

  /* ---------- state ---------- */
  function say() {
    if (cur === 'all') {
      $('cfd3-say').textContent = 'All six meshes side by side. Each refinement multiplies the cells by four and roughly quarters the error. ' +
        'The 40 × 40 mesh with small cells at the walls does better than the uniform 40 × 40; the one with small cells in the middle does worse.';
      return;
    }
    var m = S.meshes[cur], e = (Math.abs(m.umin) - Math.abs(S.reference.umin.value)) / Math.abs(S.reference.umin.value) * 100, t;
    var head = SHORT[cur] + ' mesh: ' + m.cells.toLocaleString('en-CA') + ' cells, ' + m.cpu_txt + ' s of CPU time. ';
    if (cur === 'u20') t = 'The vortex is there, but the strongest backward flow on the centreline is ' + nf(Math.abs(m.umin), 3) + ' m/s, ' + nf(Math.abs(e), 1) + '% short of the benchmark.';
    else if (cur === 'u160') t = 'Now ' + nf(Math.abs(e), 2) + '% from the benchmark. Four times the cells of the 80 × 80 mesh cost ' + nf(m.cpu_s / S.meshes.u80.cpu_s, 1) + ' times the CPU time.';
    else if (cur === 'g40w') t = 'Same cell count as the uniform 40 × 40, but the small cells sit in the thin layers along the walls. Error ' + nf(Math.abs(e), 1) + '%, against ' + nf(Math.abs((Math.abs(S.meshes.u40.umin) / Math.abs(S.reference.umin.value) - 1) * 100), 1) + '% uniform.';
    else if (cur === 'g40c') t = 'Same cell count again, but the small cells are in the middle, where little happens, and the walls are coarse. Error ' + nf(Math.abs(e), 1) + '%: worse than spending nothing on grading.';
    else t = 'Strongest backward flow ' + nf(Math.abs(m.umin), 3) + ' m/s, ' + nf(Math.abs(e), 1) + '% short of the benchmark.';
    $('cfd3-say').textContent = head + t;
  }
  function readouts() {
    var n = cur === 'all' ? 'u160' : cur, m = S.meshes[n], e = (Math.abs(m.umin) / Math.abs(S.reference.umin.value) - 1) * 100;
    $('cfd3-n').textContent = m.cells.toLocaleString('en-CA');
    $('cfd3-it').textContent = m.iterations.toLocaleString('en-CA');
    $('cfd3-t').textContent = m.cpu_txt + ' s';
    $('cfd3-u').textContent = nf(Math.abs(m.umin), 3) + ' m/s';
    $('cfd3-e').textContent = sgn(e, Math.abs(e) < 1 ? 2 : 1) + '%';
    $('cfd3-chip').textContent = SHORT[n] + ' · ' + m.cells.toLocaleString('en-CA') + ' cells';
  }
  function buildTiles() {
    ORDER.forEach(function (n) {
      var d = document.createElement('div'); d.className = 'cfd3-tile'; d.setAttribute('role', 'button'); d.tabIndex = 0;
      var m = S.meshes[n], e = (Math.abs(m.umin) / Math.abs(S.reference.umin.value) - 1) * 100;
      d.setAttribute('aria-label', SHORT[n] + ', ' + m.cells + ' cells, ' + nf(Math.abs(e), 1) + ' percent off the benchmark. Open this mesh.');
      var c = document.createElement('canvas'); d.appendChild(c);
      var s = document.createElement('span');
      s.innerHTML = TILE[n] + ' · <b class="' + (Math.abs(e) < 1.5 ? 'ok' : '') + '">' + sgn(e, Math.abs(e) < 1 ? 2 : 1) + '%</b>';
      d.appendChild(s); grid.appendChild(d);
      var v = new View(c, 150, true); v.set(M[n]); tiles.push(v);
      var go = function () { user(); pick(n); };
      d.addEventListener('click', go);
      d.addEventListener('keydown', function (ev) { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); go(); } });
    });
  }
  function pick(n) {
    cur = n;
    fig.querySelectorAll('[data-mesh]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-mesh') === n ? 'true' : 'false'); });
    var all = n === 'all';
    stage.hidden = all; grid.hidden = !all; $('cfd3-for').hidden = !all;
    if (!all) main.set(M[n]);
    readouts(); say(); drawChart();
  }

  /* ---------- tour ---------- */
  var DWELL = 7, tourT = 0, touring = !reduce, idleT = 0, bar = $('cfd3-bar'), tourBox = fig.querySelector('.cfd3-tour');
  function user() { touring = false; idleT = 0; tourBox.classList.add('is-off'); }
  function tourTick(dt) {
    if (!touring) { idleT += dt; if (idleT > 60 && !reduce) { touring = true; tourT = 0; tourBox.classList.remove('is-off'); } return; }
    tourT += dt; bar.style.width = Math.min(100, tourT / DWELL * 100) + '%';
    if (tourT >= DWELL) { tourT = 0; pick(TOUR[(TOUR.indexOf(cur) + 1) % TOUR.length]); }
  }

  /* ---------- loop ---------- */
  var last = 0, visible = true;
  if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; }, { rootMargin: '100px' }).observe(fig);
  function frame(ts) {
    requestAnimationFrame(frame);
    if (!S || !visible || document.hidden) { last = ts; return; }
    var dt = Math.min(0.05, (ts - last) / 1000 || 0); last = ts;
    tourTick(dt);
    if (cur === 'all') tiles.forEach(function (v) { v.step(reduce ? 0 : dt); v.draw(); });
    else { main.step(reduce ? 0 : dt); main.draw(); }
  }

  /* ---------- wiring ---------- */
  fig.querySelectorAll('[data-mesh]').forEach(function (b) { b.addEventListener('click', function () { user(); pick(b.getAttribute('data-mesh')); }); });
  fig.querySelectorAll('[data-chart]').forEach(function (b) {
    b.addEventListener('click', function () {
      user(); chart = b.getAttribute('data-chart');
      fig.querySelectorAll('[data-chart]').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      drawChart();
    });
  });
  $('cfd3-lines').addEventListener('change', function (e) {
    user(); showLines = e.target.checked; main.bg = null; tiles.forEach(function (v) { v.bg = null; });
  });
  window.addEventListener('resize', function () { main.bg = null; tiles.forEach(function (v) { v.bg = null; }); });

  var files = ORDER.map(function (n) { return fetch(base + n + '.json').then(function (r) { return r.json(); }); });
  files.push(fetch(base + 'study.json').then(function (r) { return r.json(); }));
  Promise.all(files).then(function (res) {
    ORDER.forEach(function (n, i) { M[n] = prep(res[i]); });
    S = res[ORDER.length];
    buildTiles(); pick('u20');
    requestAnimationFrame(frame);
  }).catch(function () {
    $('cfd3-say').textContent = 'The solved fields could not be loaded. The tables below give the same results.';
  });
})();
