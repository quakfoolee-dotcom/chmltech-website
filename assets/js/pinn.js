/* Live figure of the Chmltech Online Journal PINN paper (Vol. 106): a physics-informed neural network against a
   conventional solver, on the three tests of the paper.
   Data: the JSON in #pn-data, written by content/journal/figure-scripts/pinn_figs.py from results.json and the run files
   of content/journal/proc/models/pinn/ (summarise.py, runs/*.json, runs/cav_*.npz, cases/re100_n128/field.npz).
   Views, all animated from load:
   - boundary layer: c' = c''/Pe across 0 < x < 1 as Pe steps through 1, 10, 50 and 200; the strip shows the solved
     concentration with tracers carried by the flow; the curves are the exact solution, central differences on 161
     nodes and the PINN (seed 0); the chart gives maximum error against CPU time for every grid and every PINN seed;
   - cavity: the lid-driven cavity at Re 100, OpenFOAM (128 x 128) beside the PINN, both drawn as speed with tracers
     moving in the solved flow; the chart is u on the vertical centreline against Ghia et al. (1982);
   - error: where the PINN differs from OpenFOAM, as the magnitude of the velocity difference, with the mean difference
     near the walls and in the interior for each seed;
   - inverse: the 25 noisy velocity readings from which the Reynolds number is recovered, and how the PINN's estimate
     and the OpenFOAM search converged;
   - compare all: the four tests side by side, with the CPU time of each method.
   The figure cycles through the views on its own until the reader picks one; a picked view stays and keeps animating
   (cycling resumes after a minute without input). Readers who ask for reduced motion get still frames and no cycling.
   Styles: assets/css/pinn.css. */
(function () {
  var root = document.getElementById('pn');
  if (!root) return;
  var D = JSON.parse(document.getElementById('pn-data').textContent);
  var fig = root.closest('figure');
  root.hidden = false;
  if (fig) fig.classList.add('j-fig-live-on');
  var $ = function (id) { return document.getElementById(id); };
  var NS = 'http://www.w3.org/2000/svg';
  var ORDER = ['layer', 'cavity', 'error', 'inverse', 'all'];
  var state = { view: 'layer', t: 0, peIdx: 0, peT: 0 };
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var pinned = !!reduce, idleT = null, lastSwitch = performance.now(), visible = true, raf = null, last = 0;
  var cv = $('pn-canvas'), ctx = cv.getContext('2d'), W = cv.width, H = cv.height;
  var chart = $('pn-chart');
  var BLUE = '#0B6FA4', RED = '#C0392B', GREY = '#4A5568', DARK = '#1A202C', GREEN = '#2F855A', ORANGE = '#D9541E';
  var SEEDC = ['#C0392B', '#D9541E', '#8E44AD'];

  // text sizes that stay readable when the figure is drawn narrow (phones): scale by drawn/displayed width
  function kCanvas() { var w = cv.clientWidth || W; return Math.max(1, W / w); }
  function font(px, bold) { return (bold ? '600 ' : '') + Math.round(px * kCanvas()) + 'px Inter, Arial, sans-serif'; }
  function kSvg() { var w = chart.clientWidth || 440; return Math.max(1, 440 / w); }

  // ---- colour maps ------------------------------------------------------------------------------------------------------
  var SP = [[255, 255, 255], [198, 219, 239], [107, 174, 214], [33, 113, 181], [8, 48, 107]];
  var ER = [[255, 255, 255], [254, 224, 144], [253, 141, 60], [215, 48, 31], [127, 0, 0]];
  function cmap(P, t) {
    t = Math.max(0, Math.min(1, t)) * (P.length - 1);
    var i = Math.min(P.length - 2, Math.floor(t)), f = t - i;
    return [0, 1, 2].map(function (k) { return Math.round(P[i][k] + f * (P[i + 1][k] - P[i][k])); });
  }

  // ---- cavity fields: images and bilinear velocity lookup -----------------------------------------------------------
  var C = D.cav, N = C.n;
  function speed(F) { return F.u.map(function (row, j) { return row.map(function (u, i) { return Math.sqrt(u * u + F.v[j][i] * F.v[j][i]); }); }); }
  var SPD = { foam: speed(C.foam), pinn: speed(C.pinn) };
  var imgs = {};
  function fieldImage(key) {
    if (imgs[key]) return imgs[key];
    var A = key === 'err' ? C.err : SPD[key], P = key === 'err' ? ER : SP, top = key === 'err' ? C.err_max : 1.0;
    var off = document.createElement('canvas'); off.width = N; off.height = N;
    var o = off.getContext('2d'), im = o.createImageData(N, N);
    for (var j = 0; j < N; j++) for (var i = 0; i < N; i++) {
      var col = cmap(P, A[j][i] / top), p = 4 * ((N - 1 - j) * N + i);
      im.data[p] = col[0]; im.data[p + 1] = col[1]; im.data[p + 2] = col[2]; im.data[p + 3] = 255;
    }
    o.putImageData(im, 0, 0);
    return (imgs[key] = off);
  }
  function vel(F, x, y) {
    var gx = Math.max(0, Math.min(N - 1.001, x * (N - 1))), gy = Math.max(0, Math.min(N - 1.001, y * (N - 1)));
    var i = Math.floor(gx), j = Math.floor(gy), a = gx - i, b = gy - j;
    function bl(A) { return (1 - a) * (1 - b) * A[j][i] + a * (1 - b) * A[j][i + 1] + (1 - a) * b * A[j + 1][i] + a * b * A[j + 1][i + 1]; }
    return [bl(F.u), bl(F.v)];
  }
  var TR = {};
  function tracers(key) {
    if (TR[key]) return TR[key];
    var a = [];
    for (var k = 0; k < 140; k++) a.push({ x: 0.03 + 0.94 * Math.random(), y: 0.03 + 0.94 * Math.random(), age: Math.random() * 200, h: [] });
    return (TR[key] = a);
  }
  function stepTracers(key, F, dt) {
    tracers(key).forEach(function (p) {
      var v = vel(F, p.x, p.y);
      p.h.push([p.x, p.y]); if (p.h.length > 9) p.h.shift();
      p.x += v[0] * dt * 0.35; p.y += v[1] * dt * 0.35; p.age += dt * 60;
      if (p.age > 260 || p.x < 0.01 || p.x > 0.99 || p.y < 0.01 || p.y > 0.99) {
        p.x = 0.03 + 0.94 * Math.random(); p.y = 0.03 + 0.94 * Math.random(); p.age = 0; p.h = [];
      }
    });
  }
  function drawCavity(key, F, x0, y0, s, label, imgKey) {
    ctx.imageSmoothingEnabled = true;
    ctx.drawImage(fieldImage(imgKey || key), x0, y0, s, s);
    ctx.strokeStyle = DARK; ctx.lineWidth = 1.2; ctx.strokeRect(x0, y0, s, s);
    ctx.strokeStyle = ORANGE; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x0 + s, y0); ctx.stroke();
    if (F) tracers(key).forEach(function (p) {
      if (p.h.length < 2) return;
      ctx.strokeStyle = 'rgba(26,32,44,0.55)'; ctx.lineWidth = 1.1; ctx.beginPath();
      p.h.forEach(function (q, k) { var X = x0 + q[0] * s, Y = y0 + (1 - q[1]) * s; k ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); });
      ctx.lineTo(x0 + p.x * s, y0 + (1 - p.y) * s); ctx.stroke();
    });
    if (label) { ctx.fillStyle = DARK; ctx.font = font(12, true); ctx.textAlign = 'left'; ctx.fillText(label, x0, y0 - 6 - 3 * (kCanvas() - 1)); }
  }

  // ---- 1D boundary layer ---------------------------------------------------------------------------------------------
  var O = D.oned;
  function exact(x, pe) { return pe < 600 ? (Math.exp(pe * x) - 1) / (Math.exp(pe) - 1) : Math.exp(pe * (x - 1)); }
  var dots = []; for (var k = 0; k < 70; k++) dots.push({ x: Math.random(), y: Math.random() });
  function drawLayer(x0, y0, w, h, pe, compact) {
    var sh = compact ? h * 0.18 : 60, py = y0 + sh + (compact ? 16 : 34), ph = h - sh - (compact ? 30 : 64);
    // strip: concentration with tracers moving with the flow (left to right)
    var n = 120;
    for (var i = 0; i < n; i++) { var c = exact((i + 0.5) / n, pe), col = cmap(SP, c); ctx.fillStyle = 'rgb(' + col + ')'; ctx.fillRect(x0 + i * w / n, y0, w / n + 1, sh); }
    ctx.strokeStyle = DARK; ctx.lineWidth = 1; ctx.strokeRect(x0, y0, w, sh);
    ctx.fillStyle = 'rgba(26,32,44,0.6)';
    dots.forEach(function (d) { ctx.beginPath(); ctx.arc(x0 + d.x * w, y0 + 4 + d.y * (sh - 8), 1.6 * kCanvas(), 0, 7); ctx.fill(); });
    // axes and curves
    ctx.strokeStyle = '#A0AEC0'; ctx.lineWidth = 1; ctx.strokeRect(x0, py, w, ph);
    var X = function (x) { return x0 + x * w; }, Y = function (c) { return py + ph - c * ph; };
    ctx.strokeStyle = DARK; ctx.lineWidth = 2; ctx.beginPath();
    for (var q = 0; q <= 400; q++) { var xx = q / 400; q ? ctx.lineTo(X(xx), Y(exact(xx, pe))) : ctx.moveTo(X(xx), Y(exact(xx, pe))); }
    ctx.stroke();
    var fd = O.fd161[String(pe)];
    ctx.fillStyle = BLUE;
    for (var m = 0; m < fd.length; m += compact ? 4 : 2) { ctx.beginPath(); ctx.arc(X(m / (fd.length - 1)), Y(fd[m]), 2.1 * kCanvas(), 0, 7); ctx.fill(); }
    var pp = O.pinn[String(pe)];
    ctx.strokeStyle = RED; ctx.lineWidth = 2.2; ctx.setLineDash([6, 4]); ctx.beginPath();
    pp.forEach(function (c, k) { var xx = k / (pp.length - 1); k ? ctx.lineTo(X(xx), Y(Math.max(-0.2, Math.min(1.2, c)))) : ctx.moveTo(X(xx), Y(c)); });
    ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = DARK; ctx.font = font(compact ? 11 : 13, true); ctx.textAlign = 'left';
    ctx.fillText('Pe = ' + pe, x0 + 6, py + 16 * kCanvas());
    if (!compact) {
      ctx.font = font(11); ctx.fillStyle = GREY; ctx.textAlign = 'center';
      ctx.fillText('x', x0 + w / 2, py + ph + 16 * kCanvas());
      ctx.textAlign = 'left'; ctx.fillText('concentration and flow →', x0, y0 - 6);
      var ly = py + 34 * kCanvas();
      [[DARK, 'exact', 0], [BLUE, 'central differences, 161 nodes', 1], [RED, 'PINN', 2]].forEach(function (L, k) {
        var yy = ly + k * 16 * kCanvas();
        ctx.fillStyle = L[0]; ctx.fillRect(x0 + 8, yy - 4, 16, 3); ctx.fillStyle = DARK; ctx.font = font(11); ctx.fillText(L[1], x0 + 30, yy);
      });
    }
  }

  // ---- SVG helpers ---------------------------------------------------------------------------------------------------
  function el(tag, at, parent) { var e = document.createElementNS(NS, tag); for (var k in at) e.setAttribute(k, at[k]); (parent || chart).appendChild(e); return e; }
  function txt(x, y, s, cls, anchor, parent) {
    var t = el('text', { x: x, y: y, 'class': cls || 'pn-ax', 'text-anchor': anchor || 'start' }, parent);
    t.textContent = s; t.style.fontSize = (11 * kSvg()) + 'px'; return t;
  }
  function frame(x0, y0, w, h) { el('rect', { x: x0, y: y0, width: w, height: h, fill: 'none', stroke: '#A0AEC0' }); }
  function logTicks(lo, hi) { var a = []; for (var e = Math.ceil(Math.log10(lo)); e <= Math.floor(Math.log10(hi)); e++) a.push(Math.pow(10, e)); return a; }
  function sup(e) { return '10' + String(e).replace(/-/g, '⁻').replace(/\d/g, function (d) { return '⁰¹²³⁴⁵⁶⁷⁸⁹'[d]; }); }

  // chart: max error against CPU time for one Pe
  function chartCost(pe) {
    chart.innerHTML = '';
    var c = O.cost[String(pe)], x0 = 58, y0 = 14, w = 364, h = 196;
    var xs = [1e-5, 1e3], ys = [1e-7, 2];
    var X = function (v) { return x0 + (Math.log10(v) - Math.log10(xs[0])) / (Math.log10(xs[1]) - Math.log10(xs[0])) * w; };
    var Y = function (v) { return y0 + h - (Math.log10(Math.max(v, ys[0])) - Math.log10(ys[0])) / (Math.log10(ys[1]) - Math.log10(ys[0])) * h; };
    frame(x0, y0, w, h);
    logTicks(xs[0], xs[1]).forEach(function (v, k) { if (k % 2) return; el('line', { x1: X(v), x2: X(v), y1: y0 + h, y2: y0 + h + 4, stroke: GREY }); txt(X(v), y0 + h + 16, sup(Math.round(Math.log10(v))), 'pn-ax', 'middle'); });
    logTicks(ys[0], ys[1]).forEach(function (v, k) { if (k % 2) return; el('line', { x1: x0 - 4, x2: x0, y1: Y(v), y2: Y(v), stroke: GREY }); txt(x0 - 6, Y(v) + 4, sup(Math.round(Math.log10(v))), 'pn-ax', 'end'); });
    txt(x0 + w / 2, y0 + h + 32, 'CPU time, s (one core, no GPU)', 'pn-ax', 'middle');
    var t = txt(14, y0 + h / 2, 'maximum error', 'pn-ax', 'middle'); t.setAttribute('transform', 'rotate(-90 14 ' + (y0 + h / 2) + ')');
    var d = c.fd.map(function (p, k) { return (k ? 'L' : 'M') + X(p[0]) + ',' + Y(p[1]); }).join('');
    el('path', { d: d, fill: 'none', stroke: BLUE, 'stroke-width': 2 });
    c.fd.forEach(function (p) { el('circle', { cx: X(p[0]), cy: Y(p[1]), r: 3, fill: BLUE }); });
    c.pinn.forEach(function (p, k) { el('circle', { cx: X(p[0]), cy: Y(p[1]), r: 5, fill: 'none', stroke: SEEDC[k], 'stroke-width': 2 }); });
    txt(X(c.fd[c.fd.length - 1][0]) + 6, Y(c.fd[c.fd.length - 1][1]) + 4, 'FD', 'pn-lg');
    txt(X(c.pinn[0][0]) - 8, Y(Math.min.apply(null, c.pinn.map(function (p) { return p[1]; }))) - 9, 'PINN, 3 seeds', 'pn-lg', 'end');
    txt(x0 + 6, y0 + 14, 'Pe = ' + pe, 'pn-lg');
  }

  // chart: centreline u against y
  function chartCentre() {
    chart.innerHTML = '';
    var x0 = 50, y0 = 12, w = 372, h = 196, X = function (u) { return x0 + (u + 0.3) / 1.3 * w; }, Y = function (y) { return y0 + h - y * h; };
    frame(x0, y0, w, h);
    [-0.2, 0, 0.5, 1].forEach(function (u) { el('line', { x1: X(u), x2: X(u), y1: y0 + h, y2: y0 + h + 4, stroke: GREY }); txt(X(u), y0 + h + 16, String(u), 'pn-ax', 'middle'); });
    [0, 0.5, 1].forEach(function (y) { txt(x0 - 6, Y(y) + 4, String(y), 'pn-ax', 'end'); });
    txt(x0 + w / 2, y0 + h + 32, 'u / U on the vertical centreline', 'pn-ax', 'middle');
    var t = txt(14, y0 + h / 2, 'y / L', 'pn-ax', 'middle'); t.setAttribute('transform', 'rotate(-90 14 ' + (y0 + h / 2) + ')');
    el('line', { x1: X(0), x2: X(0), y1: y0, y2: y0 + h, stroke: '#E2E8F0' });
    var L = C.cl;
    el('path', { d: L.y.map(function (y, k) { return (k ? 'L' : 'M') + X(L.foam[k]) + ',' + Y(y); }).join(''), fill: 'none', stroke: BLUE, 'stroke-width': 2.2 });
    L.pinn.forEach(function (p, s) {
      el('path', { d: L.y.map(function (y, k) { return (k ? 'L' : 'M') + X(p[k]) + ',' + Y(y); }).join(''), fill: 'none', stroke: SEEDC[s], 'stroke-width': 1.6, 'stroke-dasharray': '5 3' });
    });
    C.ghia.forEach(function (g) { el('rect', { x: X(g[1]) - 3.5, y: Y(g[0]) - 3.5, width: 7, height: 7, fill: 'none', stroke: DARK, 'stroke-width': 1.4 }); });
    var lx = X(0.3), ly = y0 + 120;
    [[BLUE, 'OpenFOAM 128 × 128', ''], [RED, 'PINN, 3 seeds', '5 3']].forEach(function (q, k) {
      el('line', { x1: lx, x2: lx + 18, y1: ly + k * 17, y2: ly + k * 17, stroke: q[0], 'stroke-width': 2, 'stroke-dasharray': q[2] }); txt(lx + 24, ly + 4 + k * 17, q[1], 'pn-lg');
    });
    el('rect', { x: lx + 5, y: ly + 34 - 3.5, width: 7, height: 7, fill: 'none', stroke: DARK }); txt(lx + 24, ly + 38, 'Ghia et al. (1982)', 'pn-lg');
  }

  // chart: error near the walls and in the interior, per seed and weighting
  function chartError() {
    chart.innerHTML = '';
    var x0 = 50, y0 = 30, w = 372, h = 176, rows = C.errbars, top = C.errbar_max;
    var Y = function (v) { return y0 + h - v / top * h; };
    frame(x0, y0, w, h);
    [0, top / 2, top].forEach(function (v) { txt(x0 - 6, Y(v) + 4, v.toFixed(2), 'pn-ax', 'end'); });
    var tt = txt(14, y0 + h / 2, 'mean |Δu| / U', 'pn-ax', 'middle'); tt.setAttribute('transform', 'rotate(-90 14 ' + (y0 + h / 2) + ')');
    var bw = w / rows.length;
    rows.forEach(function (r, k) {
      var cx = x0 + bw * (k + 0.5);
      el('rect', { x: cx - 13, y: Y(r.wall), width: 12, height: y0 + h - Y(r.wall), fill: ORANGE });
      el('rect', { x: cx + 1, y: Y(r.interior), width: 12, height: y0 + h - Y(r.interior), fill: BLUE });
      txt(cx, y0 + h + 15, r.label.split(', ')[1], 'pn-ax', 'middle');
    });
    var groups = {}; rows.forEach(function (r, k) { var g = r.label.split(', ')[0]; (groups[g] = groups[g] || []).push(k); });
    Object.keys(groups).forEach(function (g) {
      var ks = groups[g], cx = x0 + bw * ((ks[0] + ks[ks.length - 1]) / 2 + 0.5);
      txt(cx, y0 + h + 31, 'wall weight ' + g.replace('w ', ''), 'pn-ax', 'middle');
    });
    el('rect', { x: x0 + 4, y: 6, width: 10, height: 10, fill: ORANGE }); txt(x0 + 20, 15, 'within 0.1 L of a wall', 'pn-lg');
    el('rect', { x: x0 + 200, y: 6, width: 10, height: 10, fill: BLUE }); txt(x0 + 216, 15, 'interior', 'pn-lg');
  }

  // chart: Reynolds number estimate against progress, revealed over time
  function chartInverse(frac) {
    chart.innerHTML = '';
    var I = D.inv, x0 = 50, y0 = 14, w = 372, h = 190, lo = I.re_lo, hi = I.re_hi;
    var X = function (f) { return x0 + f * w; }, Y = function (r) { return y0 + h - (Math.max(lo, Math.min(hi, r)) - lo) / (hi - lo) * h; };
    frame(x0, y0, w, h);
    [lo, 100, hi].forEach(function (r) { txt(x0 - 6, Y(r) + 4, String(r), 'pn-ax', 'end'); });
    el('line', { x1: x0, x2: x0 + w, y1: Y(100), y2: Y(100), stroke: GREEN, 'stroke-dasharray': '4 3' });
    txt(x0 + w - 4, Y(100) - 5, 'true Re = 100', 'pn-lg', 'end');
    txt(x0, y0 + h + 15, 'start', 'pn-ax', 'start'); txt(x0 + w, y0 + h + 15, 'end', 'pn-ax', 'end');
    txt(x0 + w / 2, y0 + h + 31, 'progress through each method', 'pn-ax', 'middle');
    var t = txt(14, y0 + h / 2, 'estimated Re', 'pn-ax', 'middle'); t.setAttribute('transform', 'rotate(-90 14 ' + (y0 + h / 2) + ')');
    I.pinn.forEach(function (s, k) {
      var pts = s.filter(function (p) { return p[0] <= frac; });
      if (pts.length > 1) el('path', { d: pts.map(function (p, q) { return (q ? 'L' : 'M') + X(p[0]) + ',' + Y(p[1]); }).join(''), fill: 'none', stroke: SEEDC[k], 'stroke-width': 1.8 });
    });
    I.foam.forEach(function (p) { if (p[0] <= frac) el('circle', { cx: X(p[0]), cy: Y(p[1]), r: 4, fill: BLUE }); });
    txt(x0 + 8, y0 + 16, 'PINN: lines, 3 seeds', 'pn-lg'); txt(x0 + 8, y0 + 32, 'OpenFOAM search: dots, one solve each', 'pn-lg');
  }

  // chart: CPU time of each method on each test (log)
  function chartAll() {
    chart.innerHTML = '';
    var rows = D.cost_all, x0 = 150, y0 = 26, w = 270, h = 184, lo = 1e-5, hi = 1e4;
    var X = function (v) { return x0 + (Math.log10(Math.max(v, lo)) - Math.log10(lo)) / (Math.log10(hi) - Math.log10(lo)) * w; };
    frame(x0, y0, w, h);
    [1e-4, 1e-2, 1, 1e2, 1e4].forEach(function (v) { el('line', { x1: X(v), x2: X(v), y1: y0 + h, y2: y0 + h + 4, stroke: GREY }); txt(X(v), y0 + h + 16, sup(Math.round(Math.log10(v))), 'pn-ax', 'middle'); });
    txt(x0 + w / 2, y0 + h + 32, 'CPU time, s', 'pn-ax', 'middle');
    var bh = h / rows.length;
    rows.forEach(function (r, k) {
      var yy = y0 + bh * k + bh / 2;
      txt(x0 - 6, yy - 3, r.test, 'pn-ax', 'end');
      el('rect', { x: x0, y: yy - 9, width: Math.max(3, X(r.conv) - x0), height: 7, fill: BLUE });
      el('rect', { x: x0, y: yy + 1, width: Math.max(1, X(r.pinn) - x0), height: 7, fill: RED });
    });
    el('rect', { x: x0, y: 6, width: 10, height: 8, fill: BLUE }); txt(x0 + 14, 14, 'conventional', 'pn-lg');
    el('rect', { x: x0 + 150, y: 6, width: 10, height: 8, fill: RED }); txt(x0 + 164, 14, 'PINN', 'pn-lg');
  }

  // ---- read-outs and notes -------------------------------------------------------------------------------------------
  function readout(pairs) { $('pn-read').innerHTML = pairs.map(function (p) { return '<div><b>' + p[0] + '</b><span>' + p[1] + '</span></div>'; }).join(''); }
  var TXT = D.text;

  // ---- views ---------------------------------------------------------------------------------------------------------
  var drawnChart = '';
  function setView(v, byUser) {
    state.view = v; state.t = 0;
    [].forEach.call(root.querySelectorAll('.pn-tab'), function (b) { b.setAttribute('aria-pressed', b.dataset.v === v ? 'true' : 'false'); });
    $('pn-h').textContent = TXT[v].h; $('pn-note').textContent = TXT[v].note;
    $('pn-kname').textContent = TXT[v].key;
    $('pn-key').className = 'pn-key' + (v === 'error' ? ' pn-key-err' : '');
    $('pn-khi').textContent = v === 'error' ? (C.err_max).toFixed(2) : (v === 'layer' ? '1' : '1.0');
    drawnChart = '';
    if (v === 'cavity') { chartCentre(); readout(TXT.cavity.read); }
    if (v === 'error') { chartError(); readout(TXT.error.read); }
    if (v === 'all') { chartAll(); readout(TXT.all.read); }
    if (byUser) {
      pinned = true; clearTimeout(idleT);
      if (!reduce) idleT = setTimeout(function () { pinned = false; lastSwitch = performance.now(); }, 60000);
    }
    lastSwitch = performance.now();
    if (reduce) draw(0);
  }
  [].forEach.call(root.querySelectorAll('.pn-tab'), function (b) { b.addEventListener('click', function () { setView(b.dataset.v, true); }); });

  function draw(dt) {
    ctx.clearRect(0, 0, W, H);
    var v = state.view;
    if (v === 'layer') {
      state.peT += dt; if (state.peT > 2.6) { state.peT = 0; state.peIdx = (state.peIdx + 1) % O.pes.length; }
      var pe = O.pes[state.peIdx];
      dots.forEach(function (d) { d.x += dt * 0.12; if (d.x > 1) { d.x -= 1; d.y = Math.random(); } });
      drawLayer(30, 24, W - 60, H - 30, pe, false);
      if (drawnChart !== 'cost' + pe) { chartCost(pe); drawnChart = 'cost' + pe; readout(TXT.layer.read[String(pe)]); }
    } else if (v === 'cavity') {
      stepTracers('foam', C.foam, dt); stepTracers('pinn', C.pinn, dt);
      var s = Math.min((W - 70) / 2, H - 60);
      drawCavity('foam', C.foam, 20, 36, s, 'OpenFOAM, 128 × 128');
      drawCavity('pinn', C.pinn, W - 20 - s, 36, s, 'PINN (seed ' + C.pinn_seed + ')');
    } else if (v === 'error') {
      stepTracers('foam', C.foam, dt);
      var s2 = Math.min(W - 40, H - 60);
      drawCavity('foam', C.foam, (W - s2) / 2, 36, s2, '|PINN − OpenFOAM|, seed ' + C.pinn_seed, 'err');
    } else if (v === 'inverse') {
      stepTracers('foam', C.foam, dt);
      var s3 = Math.min(W - 40, H - 60), x0 = (W - s3) / 2;
      drawCavity('foam', C.foam, x0, 36, s3, '25 noisy readings');
      var ph = (state.t * 2) % (2 * Math.PI);
      D.inv.pts.forEach(function (p) {
        ctx.fillStyle = 'rgba(217,84,30,0.9)'; ctx.beginPath(); ctx.arc(x0 + p[0] * s3, 36 + (1 - p[1]) * s3, (3.5 + 1.5 * Math.sin(ph)) * kCanvas(), 0, 7); ctx.fill();
      });
      var frac = Math.min(1, (state.t % 9) / 7);
      if (Math.abs(frac - (state.lastFrac || -1)) > 0.01 || frac === 1) { chartInverse(frac); state.lastFrac = frac; }
      if (drawnChart !== 'inv') { readout(TXT.inverse.read); drawnChart = 'inv'; }
    } else {
      stepTracers('foam', C.foam, dt); stepTracers('pinn', C.pinn, dt);
      state.peT += dt; if (state.peT > 2.6) { state.peT = 0; state.peIdx = (state.peIdx + 1) % O.pes.length; }
      dots.forEach(function (d) { d.x += dt * 0.12; if (d.x > 1) { d.x -= 1; d.y = Math.random(); } });
      var q = Math.min((W - 70) / 2, (H - 110) / 2), xa = 24, xb = W / 2 + 12, ya = 34, yb = 34 + q + 34;
      drawLayer(xa, ya, q, q, O.pes[state.peIdx], true);
      drawCavity('foam', null, xb, ya, q, 'Difference', 'err');
      drawCavity('foam', C.foam, xa, yb, q, 'OpenFOAM');
      drawCavity('pinn', C.pinn, xb, yb, q, 'PINN');
      ctx.fillStyle = DARK; ctx.font = font(11); ctx.textAlign = 'left';
      var words = TXT.all.canvas.split(' '), lines = [''], lh = 14 * kCanvas();
      words.forEach(function (w) { var s = lines[lines.length - 1] ? lines[lines.length - 1] + ' ' + w : w; if (ctx.measureText(s).width > W - 28 && lines[lines.length - 1]) lines.push(w); else lines[lines.length - 1] = s; });
      lines.forEach(function (s, k) { ctx.fillText(s, 14, H - 10 - (lines.length - 1 - k) * lh); });
    }
    state.t += dt;
  }

  function loop(now) {
    raf = null;
    if (!visible) return;
    var dt = Math.min(0.05, (now - last) / 1000); last = now;
    var dwell = state.view === 'layer' ? 11000 : (state.view === 'inverse' ? 9500 : 7000);
    if (!pinned && now - lastSwitch > dwell) setView(ORDER[(ORDER.indexOf(state.view) + 1) % ORDER.length]);
    draw(dt);
    raf = requestAnimationFrame(loop);
  }
  function start() { if (!raf && visible && !reduce) { last = performance.now(); raf = requestAnimationFrame(loop); } }
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { visible = es[0].isIntersecting && !document.hidden; start(); }, { threshold: 0.05 }).observe(root);
  }
  document.addEventListener('visibilitychange', function () { visible = !document.hidden; start(); });
  window.addEventListener('resize', function () { drawnChart = ''; if (state.view !== 'layer' && state.view !== 'inverse') setView(state.view); });
  setView('layer');
  if (reduce) draw(0); else start();
})();
