/* Figure 5 of the Chmltech Online Journal paper on the CFD-derived digital twin of a graphene oxide oxidation reactor
   (Vol. 106; issue set at integration): the virtual plant and the twin, live.
   Data: the JSON in #gtw-data, written by content/journal/figure-scripts/gocfdtwin_figs.py from
   content/journal/proc/models/gocfdtwin/fields/*.json (fields.py) and results.json (summarise.py).
   Views, all animated from load:
   - one per batch: a section through the 100 L reactor, averaged round the vessel (lab frame). Left half: the CFD
     temperature (the truth); right half: the twin's estimate of the same section from one thermocouple (green dot) and
     the jacket. Tracers move with the solved flow in the section (the mean flow in the r-z plane of the flow field in
     use at that moment, sped up for visibility). Beside it: true hottest cell, true hottest of 24 zones, the twin's
     estimate with its 95% band, the thermocouple and the 55 C line, with a playhead.
   - compare all: the six batches side by side, each section and the twin's error, on a common playhead (fraction of
     each batch).
   The figure cycles through the views until the reader picks one; a picked view stays and keeps animating (cycling
   resumes after a minute without input). Readers who ask for reduced motion get the end of the feed, still.
   Styles: assets/css/gtw.css. */
(function () {
  var root = document.getElementById('gtw');
  if (!root) return;
  var D = JSON.parse(document.getElementById('gtw-data').textContent);
  if (!D.order) return;
  var fig = root.closest('figure');
  root.hidden = false;
  if (fig) fig.classList.add('j-fig-live-on');
  var $ = function (id) { return document.getElementById(id); };
  var NS = 'http://www.w3.org/2000/svg';
  var ORDER = D.order.filter(function (k) { return k === 'all' || D.batches[k]; });
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var state = { view: ORDER[0], frac: reduce ? 0.75 : 0 };
  var pinned = !!reduce, idleT = null, visible = true, raf = null, last = performance.now();
  var LOOP = 22;                                 // seconds of animation per batch
  var cv = $('gtw-canvas'), ctx = cv.getContext('2d'), W = cv.width, H = cv.height;
  var HOT = [[244, 247, 251], [252, 227, 201], [247, 178, 122], [233, 121, 74], [194, 65, 45], [122, 31, 31]];
  var COL = { cell: '#C2412D', zone: '#E07A3A', twin: '#0B6FA4', band: 'rgba(10,154,216,0.20)', probe: '#4D7F12', grey: '#8A94A6', navy: '#0B2A5A' };
  function hot(v) {
    var t = Math.max(0, Math.min(1, v)) * (HOT.length - 1), i = Math.min(HOT.length - 2, Math.floor(t)), f = t - i;
    return 'rgb(' + [0, 1, 2].map(function (k) { return Math.round(HOT[i][k] + f * (HOT[i + 1][k] - HOT[i][k])); }).join(',') + ')';
  }
  function lerp(xs, ys, x) {
    if (x <= xs[0]) return ys[0];
    var n = xs.length; if (x >= xs[n - 1]) return ys[n - 1];
    var lo = 0, hi = n - 1;
    while (hi - lo > 1) { var m = (lo + hi) >> 1; if (xs[m] <= x) lo = m; else hi = m; }
    var a = (x - xs[lo]) / (xs[hi] - xs[lo]); return ys[lo] + a * (ys[hi] - ys[lo]);
  }
  function frameAt(ts, frames, t) {             // linear blend of the two nearest frames
    var n = ts.length; if (t <= ts[0]) return frames[0]; if (t >= ts[n - 1]) return frames[n - 1];
    var k = 0; while (k < n - 2 && ts[k + 1] < t) k++;
    var a = (t - ts[k]) / (ts[k + 1] - ts[k]), A = frames[k], B = frames[k + 1];
    return A.map(function (row, i) { return row.map(function (v, j) { return v + a * (B[i][j] - v); }); });
  }
  // per-batch colour scale
  var SCALE = {};
  ORDER.forEach(function (k) {
    var b = D.batches[k]; if (!b) return;
    var lo = 1e9, hi = -1e9;
    [b.truth, b.twin].forEach(function (fr) { fr.forEach(function (f) { f.forEach(function (r) { r.forEach(function (v) { if (v < lo) lo = v; if (v > hi) hi = v; }); }); }); });
    SCALE[k] = [lo, Math.max(hi, lo + 1)];
  });
  function flowAt(b, t) { var key = b.flows[0][1]; b.flows.forEach(function (f) { if (t >= f[0]) key = f[1]; }); return D.flows[key]; }

  // ---- tracers ---------------------------------------------------------------------------------------------------------
  var NP = 150, P = [];
  function spawn(p) { p.r = 0.06 + Math.random() * 0.43; p.z = 0.02 + Math.random() * 0.96; p.age = 0; p.life = 90 + Math.random() * 120; p.side = Math.random() < 0.5 ? -1 : 1; p.hist = [[p.r, p.z]]; }
  for (var i = 0; i < NP; i++) { var p = {}; spawn(p); p.age = Math.random() * p.life; P.push(p); }
  function vel(fl, r, z) {
    var rc = fl.rc, zc = fl.zc, i = 0, k = 0;
    while (i < rc.length - 2 && rc[i + 1] < r) i++;
    while (k < zc.length - 2 && zc[k + 1] < z) k++;
    var a = Math.max(0, Math.min(1, (r - rc[i]) / (rc[i + 1] - rc[i]))), c = Math.max(0, Math.min(1, (z - zc[k]) / (zc[k + 1] - zc[k])));
    function g(f) { return (1 - c) * ((1 - a) * f[k][i] + a * f[k][i + 1]) + c * ((1 - a) * f[k + 1][i] + a * f[k + 1][i + 1]); }
    return [g(fl.ur), g(fl.uz)];
  }
  function stepTracers(fl, dt) {
    var sp = 6.0;                                // vessel diameters per second at the tip speed (sped up for visibility)
    P.forEach(function (p) {
      var v = vel(fl, p.r, p.z), dr = v[0] * sp * dt, dz = v[1] * sp * dt, L = Math.sqrt(dr * dr + dz * dz);
      if (L > 0.012) { dr *= 0.012 / L; dz *= 0.012 / L; }
      p.r += dr; p.z += dz; p.age += 1;
      p.hist.push([p.r, p.z]); if (p.hist.length > 10) p.hist.shift();
      if (p.age > p.life || p.r < 0.05 || p.r > 0.495 || p.z < 0.005 || p.z > 0.995) spawn(p);
    });
  }

  // ---- drawing the section ----------------------------------------------------------------------------------------------
  function section(b, k, t, x0, y0, w, h, small) {
    var tf = frameAt(b.t_truth, b.truth, t), tw = frameAt(b.t_twin, b.twin, t), sc = SCALE[k], re = b.r_edges, ze = b.z_edges;
    var X = function (rr) { return x0 + w / 2 + rr * w; }, Y = function (zz) { return y0 + h - zz * h; };
    [[tf, -1], [tw, 1]].forEach(function (pair) {
      var F = pair[0], s = pair[1];
      for (var iz = 0; iz < F.length; iz++) for (var ir = 0; ir < F[iz].length; ir++) {
        ctx.fillStyle = hot((F[iz][ir] - sc[0]) / (sc[1] - sc[0]));
        var xa = X(s * re[ir]), xb = X(s * re[ir + 1]);
        ctx.fillRect(Math.min(xa, xb), Y(ze[iz + 1]), Math.abs(xb - xa) + 0.6, Y(ze[iz]) - Y(ze[iz + 1]) + 0.6);
      }
    });
    // anchor (dashed: it turns through the section), shaft, wall
    ctx.strokeStyle = 'rgba(45,55,72,0.75)'; ctx.lineWidth = small ? 0.8 : 1.2; ctx.setLineDash([4, 3]);
    [-1, 1].forEach(function (s) {
      ctx.strokeRect(Math.min(X(s * 0.37), X(s * 0.45)), Y(1), Math.abs(X(0.45) - X(0.37)), Y(0.05) - Y(1));
      ctx.strokeRect(Math.min(X(s * 0.05), X(s * 0.45)), Y(0.13), Math.abs(X(0.45) - X(0.05)), Y(0.05) - Y(0.13));
    });
    ctx.setLineDash([]);
    ctx.fillStyle = '#2D3748'; ctx.fillRect(X(-0.05), Y(1) - (small ? 6 : 14), X(0.05) - X(-0.05), Y(0.05) - Y(1) + (small ? 6 : 14));
    ctx.strokeStyle = '#4A5568'; ctx.lineWidth = 1.2; ctx.strokeRect(X(-0.5), Y(1), X(0.5) - X(-0.5), Y(0) - Y(1));
    // probe and feed
    var pr = D.probe;
    ctx.fillStyle = COL.probe; ctx.beginPath(); ctx.arc(X(pr[0]), Y(pr[1]), small ? 3 : 5, 0, 2 * Math.PI); ctx.fill();
    ctx.strokeStyle = COL.probe; ctx.lineWidth = small ? 1.5 : 2.5; ctx.beginPath(); ctx.moveTo(X(pr[0]), Y(pr[1])); ctx.lineTo(X(pr[0]), Y(1) - (small ? 4 : 10)); ctx.stroke();
    if (!small) {
      ctx.fillStyle = COL.zone; ctx.beginPath();
      ctx.moveTo(X(-0.30), Y(1) + 1); ctx.lineTo(X(-0.30) - 6, Y(1) - 10); ctx.lineTo(X(-0.30) + 6, Y(1) - 10); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = COL.zone; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(X(-0.30), Y(1) - 10); ctx.lineTo(X(-0.30), Y(1) - 26); ctx.stroke();
    }
    ctx.fillStyle = COL.navy; ctx.font = (small ? '11px' : '13px') + ' sans-serif'; ctx.textAlign = 'center';
    ctx.fillText('CFD truth', X(-0.25), y0 + h + (small ? 13 : 18)); ctx.fillText('twin', X(0.25), y0 + h + (small ? 13 : 18));
  }
  function tracers(x0, y0, w, h) {
    var X = function (rr) { return x0 + w / 2 + rr * w; }, Y = function (zz) { return y0 + h - zz * h; };
    ctx.lineWidth = 1.3; ctx.lineCap = 'round';
    P.forEach(function (p) {
      var h = p.hist; if (h.length < 2) return;
      for (var i = 1; i < h.length; i++) {
        ctx.strokeStyle = 'rgba(11,42,90,' + (0.05 + 0.5 * i / h.length).toFixed(2) + ')';
        ctx.beginPath(); ctx.moveTo(X(p.side * h[i - 1][0]), Y(h[i - 1][1])); ctx.lineTo(X(p.side * h[i][0]), Y(h[i][1])); ctx.stroke();
      }
    });
  }
  function legendBar(k, x, y, w) {
    var sc = SCALE[k];
    for (var i = 0; i < w; i++) { ctx.fillStyle = hot(i / w); ctx.fillRect(x + i, y, 1.2, 8); }
    ctx.fillStyle = '#4A5568'; ctx.font = '11px sans-serif'; ctx.textAlign = 'left';
    ctx.fillText(sc[0].toFixed(0) + ' °C', x, y + 21); ctx.textAlign = 'right'; ctx.fillText(sc[1].toFixed(0) + ' °C', x + w, y + 21);
  }

  // ---- chart -------------------------------------------------------------------------------------------------------------
  var svg = $('gtw-chart'), CW = 440, CH = 300, m = { l: 40, r: 10, t: 12, b: 100 };
  function el(n, a, txt) { var e = document.createElementNS(NS, n); for (var k in a) e.setAttribute(k, a[k]); if (txt != null) e.textContent = txt; svg.appendChild(e); return e; }
  var playhead = null, chartKey = null, sx, sy;
  function chart(k) {
    while (svg.firstChild) svg.removeChild(svg.firstChild); chartKey = k;
    if (k === 'all') return chartAll();
    var b = D.batches[k], s = b.series, tmax = b.tend / 60, ymax = 0;
    s.cell.forEach(function (v) { if (v > ymax) ymax = v; }); ymax = Math.max(60, Math.ceil((ymax + 5) / 10) * 10);
    sx = function (t) { return m.l + t / tmax * (CW - m.l - m.r); }; sy = function (v) { return CH - m.b - v / ymax * (CH - m.t - m.b); };
    for (var g = 0; g <= ymax; g += (ymax > 80 ? 20 : 10)) { el('line', { x1: m.l, x2: CW - m.r, y1: sy(g), y2: sy(g), stroke: '#E6ECF3' }); el('text', { x: m.l - 5, y: sy(g) + 4, 'text-anchor': 'end', 'class': 'gtw-ax' }, g); }
    for (var tt = 0; tt <= tmax + 1e-6; tt += 10) el('text', { x: sx(tt), y: CH - m.b + 15, 'text-anchor': 'middle', 'class': 'gtw-ax' }, tt);
    el('text', { x: (m.l + CW - m.r) / 2, y: CH - m.b + 29, 'text-anchor': 'middle', 'class': 'gtw-ax' }, 'time (min)');
    el('text', { x: 11, y: (m.t + CH - m.b) / 2, 'text-anchor': 'middle', 'class': 'gtw-ax', transform: 'rotate(-90 11 ' + (m.t + CH - m.b) / 2 + ')' }, '°C');
    el('line', { x1: m.l, x2: CW - m.r, y1: sy(55), y2: sy(55), stroke: COL.grey, 'stroke-dasharray': '4 3' });
    el('text', { x: m.l + 4, y: sy(55) - 4, 'class': 'gtw-ax' }, '55 °C: scoring line, not a limit');
    var t = s.t.map(function (x) { return x / 60; }), up = [], dn = [];
    s.ekf.forEach(function (v, i) { up.push(sx(t[i]) + ',' + sy(v + 1.96 * s.ekf_sd[i])); dn.unshift(sx(t[i]) + ',' + sy(v - 1.96 * s.ekf_sd[i])); });
    el('polygon', { points: up.concat(dn).join(' '), fill: COL.band, stroke: 'none' });
    function line(xs, ys, c, w, dash) { el('polyline', { points: xs.map(function (x, i) { return sx(x) + ',' + sy(ys[i]); }).join(' '), fill: 'none', stroke: c, 'stroke-width': w, 'stroke-dasharray': dash || 'none' }); }
    line(t, s.cell, COL.cell, 1.3); line(b.zone.t.map(function (x) { return x / 60; }), b.zone.v, COL.zone, 2.4);
    line(t, s.ekf, COL.twin, 1.7); line(t, s.probe, COL.probe, 1.2);
    if (b.event != null) el('line', { x1: sx(b.event / 60), x2: sx(b.event / 60), y1: sy(0), y2: sy(ymax), stroke: COL.cell, 'stroke-dasharray': '2 2' });
    var lg = [['true hottest cell', COL.cell], ['true hottest of 24 zones', COL.zone], ['twin estimate, 95% band', COL.twin], ['thermocouple', COL.probe]];
    lg.forEach(function (L, i) { var x = m.l, y = CH - m.b + 46 + i * 15; el('line', { x1: x, x2: x + 16, y1: y - 4, y2: y - 4, stroke: L[1], 'stroke-width': 2.5 }); el('text', { x: x + 21, y: y, 'class': 'gtw-lg' }, L[0]); });
    playhead = el('line', { x1: sx(0), x2: sx(0), y1: sy(0), y2: sy(ymax), stroke: COL.navy, 'stroke-width': 1.2 });
  }
  function chartAll() {
    var ks = ORDER.filter(function (k) { return k !== 'all'; }), cols = ['#0B6FA4', '#4D7F12', '#E07A3A', '#0B2A5A', '#C2412D', '#8A94A6'];
    var emax = 2;
    ks.forEach(function (k) { var b = D.batches[k]; b.series.t.forEach(function (tt, i) { var e = Math.abs(b.series.ekf[i] - lerp(b.zone.t, b.zone.v, tt)); if (tt > 120 && e > emax) emax = e; }); });
    emax = Math.ceil(emax);
    sx = function (f) { return m.l + f * (CW - m.l - m.r); }; sy = function (v) { return (CH - m.b + m.t) / 2 - v / emax * (CH - m.t - m.b) / 2; };
    [-emax, 0, emax].forEach(function (g) { el('line', { x1: m.l, x2: CW - m.r, y1: sy(g), y2: sy(g), stroke: g ? '#E6ECF3' : '#9AA8BA' }); el('text', { x: m.l - 5, y: sy(g) + 4, 'text-anchor': 'end', 'class': 'gtw-ax' }, g); });
    [0, 0.25, 0.5, 0.75, 1].forEach(function (f) { el('text', { x: sx(f), y: CH - m.b + 14, 'text-anchor': 'middle', 'class': 'gtw-ax' }, f); });
    el('text', { x: (m.l + CW - m.r) / 2, y: CH - m.b + 28, 'text-anchor': 'middle', 'class': 'gtw-ax' }, 'fraction of the batch');
    el('text', { x: 11, y: (m.t + CH - m.b) / 2, 'text-anchor': 'middle', 'class': 'gtw-ax', transform: 'rotate(-90 11 ' + (m.t + CH - m.b) / 2 + ')' }, 'twin − truth, hottest zone (K)');
    ks.forEach(function (k, j) {
      var b = D.batches[k], pts = [];
      b.series.t.forEach(function (tt, i) { if (tt >= 120) pts.push(sx(tt / b.tend) + ',' + sy(b.series.ekf[i] - lerp(b.zone.t, b.zone.v, tt))); });
      el('polyline', { points: pts.join(' '), fill: 'none', stroke: cols[j % cols.length], 'stroke-width': 1.5 });
      var x = m.l + (j % 3) * 130, y = CH - 26 + Math.floor(j / 3) * 14;
      el('line', { x1: x, x2: x + 14, y1: y - 4, y2: y - 4, stroke: cols[j % cols.length], 'stroke-width': 2.5 }); el('text', { x: x + 18, y: y, 'class': 'gtw-lg' }, k);
    });
    playhead = el('line', { x1: sx(0), x2: sx(0), y1: m.t, y2: CH - m.b, stroke: COL.navy, 'stroke-width': 1.2 });
  }

  // ---- views ---------------------------------------------------------------------------------------------------------------
  var tabs = $('gtw-tabs');
  ORDER.forEach(function (k) {
    var bt = document.createElement('button'); bt.type = 'button'; bt.className = 'gtw-tab'; bt.dataset.v = k;
    bt.textContent = k === 'all' ? 'Compare all' : D.batches[k].title; bt.setAttribute('aria-pressed', 'false');
    bt.addEventListener('click', function () { pick(k, true); }); tabs.appendChild(bt);
  });
  function pick(k, user) {
    state.view = k; state.frac = reduce ? 0.75 : 0;
    Array.prototype.forEach.call(tabs.children, function (b) { b.setAttribute('aria-pressed', b.dataset.v === k ? 'true' : 'false'); });
    $('gtw-h').textContent = k === 'all' ? 'All six batches: the twin\u2019s error on the hottest zone' : D.batches[k].title;
    $('gtw-note').textContent = k === 'all' ? 'Each batch runs on its own clock (fraction of the batch). Positive: the twin reads high; negative: it misses heat. Small in the thin-slurry batches, several kelvin low in M1 and S1: by the rule set beforehand the claim did not hold. Research estimator, not a safety basis.' : D.batches[k].note;
    chart(k);
    if (user) { pinned = true; clearTimeout(idleT); if (!reduce) idleT = setTimeout(function () { pinned = false; }, 60000); }
    draw();
  }
  function readout(k, t) {
    var b = D.batches[k], s = b.series;
    var z = lerp(b.zone.t, b.zone.v, t), e = lerp(s.t, s.ekf, t), sd = lerp(s.t, s.ekf_sd, t), c = lerp(s.t, s.cell, t), p = lerp(s.t, s.probe, t);
    var ok = Math.abs(e - z) <= 1.96 * sd;
    $('gtw-read').innerHTML = '<div><b>Time</b><span>' + (t / 60).toFixed(1) + ' min</span></div>' +
      '<div><b>True hottest cell</b><span>' + c.toFixed(1) + ' °C</span></div>' +
      '<div><b>True hottest of 24 zones</b><span>' + z.toFixed(1) + ' °C</span></div>' +
      '<div><b>Twin estimate</b><span class="' + (ok ? 'gtw-ok' : 'gtw-bad') + '">' + e.toFixed(1) + ' ± ' + (1.96 * sd).toFixed(1) + ' °C</span></div>' +
      '<div><b>Thermocouple</b><span>' + p.toFixed(1) + ' °C</span></div>' +
      '<div><b>Band covers the truth?</b><span class="' + (ok ? 'gtw-ok' : 'gtw-bad') + '">' + (ok ? 'yes' : 'no') + '</span></div>';
  }
  function draw() {
    ctx.clearRect(0, 0, W, H);
    var k = state.view;
    if (k === 'all') {
      var ks = ORDER.filter(function (x) { return x !== 'all'; });
      ks.forEach(function (kk, j) {
        var b = D.batches[kk], cw = W / 3, ch = H / 2, x0 = (j % 3) * cw + 12, y0 = Math.floor(j / 3) * ch + 22, w = cw - 24, h = ch - 48;
        section(b, kk, state.frac * b.tend, x0, y0, w, h, true);
        ctx.fillStyle = COL.navy; ctx.font = '11.5px sans-serif'; ctx.textAlign = 'left'; ctx.fillText(kk, x0, y0 - 6);
      });
      if (playhead) { playhead.setAttribute('x1', sx(state.frac)); playhead.setAttribute('x2', sx(state.frac)); }
      $('gtw-read').innerHTML = '';
      return;
    }
    var b = D.batches[k], t = state.frac * b.tend, x0 = 30, y0 = 34, w = W - 60, h = Math.min(w, H - 100);
    section(b, k, t, x0, y0, w, h, false);
    tracers(x0, y0, w, h);
    legendBar(k, W - 200, H - 34, 170);
    ctx.fillStyle = COL.navy; ctx.font = '13px sans-serif'; ctx.textAlign = 'left'; ctx.fillText((t / 60).toFixed(1) + ' min', x0, 20);
    var fl = flowAt(b, t); ctx.fillText(Math.round(fl.rpm) + ' rpm', x0, H - 22);
    if (playhead) { playhead.setAttribute('x1', sx(t / 60)); playhead.setAttribute('x2', sx(t / 60)); }
    readout(k, t);
  }
  function tick(now) {
    var dt = Math.min(0.1, (now - last) / 1000); last = now;
    if (visible) {
      state.frac += dt / LOOP;
      if (state.frac >= 1) {
        state.frac = 0;
        if (!pinned) { var i = ORDER.indexOf(state.view); pick(ORDER[(i + 1) % ORDER.length], false); }
      }
      var b = D.batches[state.view]; if (b) stepTracers(flowAt(b, state.frac * b.tend), dt);
      draw();
    }
    raf = requestAnimationFrame(tick);
  }
  if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; }).observe(root);
  pick(ORDER[0], false);
  if (!reduce) raf = requestAnimationFrame(tick);
})();
