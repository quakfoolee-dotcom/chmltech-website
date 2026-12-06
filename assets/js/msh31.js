/* Figure 3 of Vol. 106, Issue 31: accuracy against computing time, live.
   Data: the JSON in #m30-data, written by content/journal/figure-scripts/meshcost_figs.py from
   content/journal/proc/models/meshcost/results.json (summarise.py).
   Views: lid-driven cavity, half-pipe jacket, stirred reactor, and "Compare all". Every view animates from load:
   - left, the mesh of the current level (a drawing of the cell counts, not the solved field), with tracers moving in the
     direction of the flow; the levels step from coarse to fine and start again;
   - right, the error (cavity: against the spectral benchmark; jacket and reactor: against the extrapolated value)
     against solver CPU time on log scales, the current level highlighted as it steps;
   - compare all: every case on one chart, the highlight stepping along each curve in turn, with the three meshes.
   The figure cycles through the views on its own until the reader picks one; the chosen view stays and keeps
   animating (cycling resumes after a minute without input). Reduced motion: still frames, no cycling.
   Styles: assets/css/msh31.css. */
(function () {
  var root = document.getElementById('m30');
  if (!root) return;
  var D = JSON.parse(document.getElementById('m30-data').textContent);
  var fig = root.closest('figure');
  root.hidden = false;
  if (fig) fig.classList.add('j-fig-live-on');
  var $ = function (id) { return document.getElementById(id); };
  var NS = 'http://www.w3.org/2000/svg';
  var ORDER = [0, 1, 2, 'all'];
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var state = { view: 0, level: 0 }, pinned = !!reduce, idleT = null, visible = true, raf = null;
  var STEP = 1700, lastStep = performance.now(), toured = 0;
  var cv = $('m30-mesh'), ctx = cv.getContext('2d'), W = cv.width, H = cv.height;
  var NAVY = '#0B2A5A', INK = '#4A5568', GRID = '#9FB3C8', HOT = '#E07A3A';
  function narrow() { return cv.getBoundingClientRect().width < 420; }
  function fpx(px) { var w = cv.getBoundingClientRect().width || W; return Math.max(px, Math.round(11 * W / w)); }

  // ---------------------------------------------------------------- mesh drawings
  function grade(n, ratio) {   // blockMesh simpleGrading ((0.5 0.5 r) (0.5 0.5 1/r)): two halves, each growing r x toward the middle
    var h = n / 2, pts = [0], q = Math.pow(ratio, 1 / Math.max(1, h - 1)), s = 0, w = [], i;
    for (i = 0; i < h; i++) { w.push(Math.pow(q, i)); s += w[i]; }
    var acc = 0;
    for (i = 0; i < h; i++) { acc += w[i] / s * 0.5; pts.push(acc); }
    for (i = h - 2; i >= 0; i--) { acc += w[i] / s * 0.5; pts.push(acc); }
    pts[pts.length - 1] = 1;
    return pts.slice(0, n + 1);
  }
  function uniform(n) { var p = []; for (var i = 0; i <= n; i++) p.push(i / n); return p; }
  function thin(lines, maxN) {    // draw at most maxN lines; return the step used
    var k = Math.max(1, Math.ceil((lines.length - 1) / maxN));
    return { k: k, l: lines.filter(function (_, i) { return i % k === 0 || i === lines.length - 1; }) };
  }
  function label(t, x, y, al, col, sz) {
    ctx.fillStyle = col || INK; ctx.font = fpx(sz || 12) + 'px Inter, system-ui, sans-serif'; ctx.textAlign = al || 'left'; ctx.fillText(t, x, y);
  }
  function squareMesh(x0, y0, s, xs, title, sub) {
    var t = thin(xs, 64);
    ctx.strokeStyle = GRID; ctx.lineWidth = 0.6; ctx.beginPath();
    t.l.forEach(function (p) { ctx.moveTo(x0 + p * s, y0); ctx.lineTo(x0 + p * s, y0 + s); ctx.moveTo(x0, y0 + p * s); ctx.lineTo(x0 + s, y0 + p * s); });
    ctx.stroke();
    ctx.strokeStyle = NAVY; ctx.lineWidth = 1.6; ctx.strokeRect(x0, y0, s, s);
    ctx.strokeStyle = HOT; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x0 + s, y0); ctx.stroke();
    label(title, x0 + s / 2, y0 + s + fpx(16), 'center', NAVY, 12);
    label(sub + (t.k > 1 ? (narrow() ? ' (1 line in ' + t.k + ')' : ' (every ' + t.k + 'th line)') : ''), x0 + s / 2, y0 + s + fpx(16) * 2, 'center', INK, 11);
  }
  var tracers = [];
  function resetTracers(kind) {
    tracers = [];
    for (var i = 0; i < 70; i++) tracers.push({ a: Math.random() * 6.283, r: 0.15 + Math.random() * 0.8, z: Math.random(), life: Math.random() });
  }
  function drawTracers(kind, geo, dt) {
    ctx.fillStyle = 'rgba(11,111,164,0.85)';
    tracers.forEach(function (t) {
      var x, y;
      if (kind === 'cavity') {          // one main vortex, faster near the lid
        t.a += dt * (0.9 + 1.1 * t.r);
        var c = geo.c; x = c.x + Math.cos(t.a) * t.r * geo.s * 0.42; y = c.y + Math.sin(t.a) * t.r * geo.s * 0.40;
      } else if (kind === 'reactor') {  // swirl around the shaft in the sector
        t.a += dt * 0.7 * (1.2 - 0.5 * t.r); var a = (t.a % 1.5708);
        x = geo.cx + Math.cos(a) * geo.R * (0.12 + 0.82 * t.r); y = geo.cy - Math.sin(a) * geo.R * (0.12 + 0.82 * t.r);
      } else {                          // half-pipe cross-section: flow out of the page, drawn as dots that grow and fade
        t.life += dt * 0.6; if (t.life > 1) { t.life = 0; t.a = Math.random() * 3.1416; t.r = Math.sqrt(Math.random()) * 0.92; }
        x = geo.cx + Math.cos(t.a) * geo.R * t.r; y = geo.cy - Math.abs(Math.sin(t.a)) * geo.R * t.r;
        ctx.globalAlpha = Math.sin(t.life * 3.1416); ctx.beginPath(); ctx.arc(x, y, 1.2 + 2.2 * t.life, 0, 6.283); ctx.fill(); ctx.globalAlpha = 1;
        return;
      }
      ctx.beginPath(); ctx.arc(x, y, 2.1, 0, 6.283); ctx.fill();
    });
  }
  function drawCavity(pt, dt, x0, y0, s, small) {
    var n = pt.n;
    if (small) { squareMesh(x0, y0, s, uniform(n), 'Cavity', n + '²'); drawTracers('cavity', { c: { x: x0 + s * 0.53, y: y0 + s * 0.44 }, s: s }, dt); return; }
    squareMesh(x0, y0, s, uniform(n), 'Uniform', n + ' × ' + n);
    squareMesh(x0 + s + 40, y0, s, grade(n, 4), narrow() ? 'Wall-packed' : 'Packed toward the walls', n + ' × ' + n);
    drawTracers('cavity', { c: { x: x0 + s * 0.53, y: y0 + s * 0.44 }, s: s }, dt);
    ctx.save(); ctx.translate(s + 40, 0); drawTracers('cavity', { c: { x: x0 + s * 0.53, y: y0 + s * 0.44 }, s: s }, 0); ctx.restore();
  }
  function drawHalfpipe(pt, dt, cx, cy, R, small) {
    var m = (pt.mesh || '20|40|32').split('|').map(Number), nr = m[2], ny = m[1], first = pt.first;   // lists arrive as strings (see meshcost_figs.py)
    // radial positions packed toward the curved wall (geometric), and rays around the arc
    var rs = [], q = 1.06, s = 0, w = [], i;
    for (i = 0; i < nr; i++) { w.push(Math.pow(q, -i)); s += w[i]; }
    var acc = 0; for (i = 0; i < nr; i++) { acc += w[nr - 1 - i] / s; rs.push(acc); }
    var tr = thin(rs, 26), ta = thin(uniform(ny), 40);
    ctx.strokeStyle = GRID; ctx.lineWidth = 0.6; ctx.beginPath();
    tr.l.forEach(function (r) { ctx.moveTo(cx + R * r, cy); ctx.arc(cx, cy, R * r, 0, Math.PI, true); });
    ta.l.forEach(function (a) { var ang = Math.PI * a; ctx.moveTo(cx + Math.cos(ang) * R * 0.18, cy - Math.sin(ang) * R * 0.18); ctx.lineTo(cx + Math.cos(ang) * R, cy - Math.sin(ang) * R); });
    ctx.stroke();
    ctx.strokeStyle = NAVY; ctx.lineWidth = 1.8; ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI, true); ctx.stroke();
    ctx.strokeStyle = HOT; ctx.lineWidth = 3.5; ctx.beginPath(); ctx.moveTo(cx - R - 8, cy); ctx.lineTo(cx + R + 8, cy); ctx.stroke();
    drawTracers('halfpipe', { cx: cx, cy: cy - 2, R: R }, dt);
    label(small ? 'Jacket' : (narrow() ? 'Half-pipe, vessel wall below' : 'Half-pipe cross-section: vessel wall (orange) below'), cx, cy + fpx(18), 'center', NAVY, 12);
    label((pt.cells / 1000).toFixed(0) + 'k cells' + (small ? '' : ' · first cell ' + (first * 1e6).toFixed(1) + ' µm'), cx, cy + fpx(18) * 2, 'center', INK, 11);
  }
  function drawReactor(pt, dt, cx, cy, R, small) {
    var m = pt.mesh || { nr: 32, nt: 28 }, tr = thin(uniform(m.nr), 26), ta = thin(uniform(m.nt), 30);
    ctx.strokeStyle = GRID; ctx.lineWidth = 0.6; ctx.beginPath();
    tr.l.forEach(function (r) { if (r > 0.04) { ctx.moveTo(cx + R * r, cy); ctx.arc(cx, cy, R * r, 0, -Math.PI / 2, true); } });
    ta.l.forEach(function (a) { var ang = a * Math.PI / 2; ctx.moveTo(cx + Math.cos(ang) * R * 0.04, cy - Math.sin(ang) * R * 0.04); ctx.lineTo(cx + Math.cos(ang) * R, cy - Math.sin(ang) * R); });
    ctx.stroke();
    ctx.strokeStyle = NAVY; ctx.lineWidth = 1.8; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + R, cy); ctx.arc(cx, cy, R, 0, -Math.PI / 2, true); ctx.closePath(); ctx.stroke();
    ctx.strokeStyle = HOT; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(cx + R * 0.05, cy - R * 0.05); ctx.lineTo(cx + R * 0.36, cy - R * 0.25); ctx.stroke();   // one impeller blade
    ctx.lineWidth = 3; ctx.beginPath(); var ab = Math.PI / 4; ctx.moveTo(cx + Math.cos(ab) * R * 0.92, cy - Math.sin(ab) * R * 0.92); ctx.lineTo(cx + Math.cos(ab) * R, cy - Math.sin(ab) * R); ctx.strokeStyle = NAVY; ctx.stroke();
    drawTracers('reactor', { cx: cx, cy: cy, R: R }, dt);
    label(small ? 'Reactor' : (narrow() ? '90° sector, from above' : 'Reactor, top view of the 90° sector solved'), cx + R / 2, cy + fpx(18), 'center', NAVY, 12);
    label((pt.cells / 1000).toFixed(0) + 'k cells', cx + R / 2, cy + fpx(18) * 2, 'center', INK, 11);
  }

  // ---------------------------------------------------------------- chart
  var XT = [[1, '1 s'], [10, '10 s'], [60, '1 min'], [600, '10 min'], [3600, '1 h'], [86400, '1 day']];
  var YT = [0.001, 0.01, 0.1, 1];
  function el(tag, at, parent, txt) {
    var e = document.createElementNS(NS, tag);
    for (var k in at) e.setAttribute(k, at[k]);
    if (txt != null) e.textContent = txt;
    parent.appendChild(e); return e;
  }
  function pct(e) { return e >= 0.1 ? (e * 100).toFixed(0) + '%' : e >= 0.01 ? (e * 100).toFixed(1) + '%' : (e * 100).toFixed(2) + '%'; }
  function cpuTxt(s) { return s < 60 ? s.toFixed(s < 10 ? 1 : 0) + ' s' : s < 3600 ? (s / 60).toFixed(s < 600 ? 1 : 0) + ' min' : (s / 3600).toFixed(1) + ' h'; }
  var chart = $('m30-chart'), hl = null, hlTxt = null;
  function drawChart(series, active) {
    while (chart.firstChild) chart.removeChild(chart.firstChild);
    var x0 = 46, x1 = 350, y0 = 12, y1 = 210, lx0 = Math.log(0.1), lx1 = Math.log(2e5), ly0 = Math.log(0.0005), ly1 = Math.log(1);
    var X = function (s) { return x0 + (Math.log(Math.max(0.1, s)) - lx0) / (lx1 - lx0) * (x1 - x0); };
    var Y = function (e) { return y1 - (Math.log(Math.max(0.0005, e)) - ly0) / (ly1 - ly0) * (y1 - y0); };
    XT.forEach(function (t) { el('line', { x1: X(t[0]), x2: X(t[0]), y1: y0, y2: y1, stroke: '#E6ECF3' }, chart); el('text', { x: X(t[0]), y: y1 + 14, 'class': 'm30-s', 'text-anchor': 'middle' }, chart, t[1]); });
    YT.forEach(function (e) { el('line', { x1: x0, x2: x1, y1: Y(e), y2: Y(e), stroke: '#E6ECF3' }, chart); el('text', { x: x0 - 4, y: Y(e) + 4, 'class': 'm30-s', 'text-anchor': 'end' }, chart, pct(e)); });
    [[0.10, '10%'], [0.01, '1%']].forEach(function (b) { el('line', { x1: x0, x2: x1, y1: Y(b[0]), y2: Y(b[0]), stroke: '#C05621', 'stroke-dasharray': '4 3', 'stroke-width': 1 }, chart); });
    el('line', { x1: x0, x2: x0, y1: y0, y2: y1, stroke: '#9AA8BA' }, chart); el('line', { x1: x0, x2: x1, y1: y1, y2: y1, stroke: '#9AA8BA' }, chart);
    el('text', { x: (x0 + x1) / 2, y: y1 + 30, 'class': 'm30-l', 'text-anchor': 'middle' }, chart, 'Solver CPU time, one core (log scale)');
    series.forEach(function (s, si) {
      var d = s.pts.map(function (p, i) { return (i ? 'L' : 'M') + X(p.cpu).toFixed(1) + ' ' + Y(p.err).toFixed(1); }).join(' ');
      el('path', { d: d, fill: 'none', stroke: s.color, 'stroke-width': 2, 'stroke-dasharray': s.dash || '' }, chart);
      s.pts.forEach(function (p) { el('circle', { cx: X(p.cpu), cy: Y(p.err), r: 3.2, fill: s.color }, chart); });
    });
    // legend below the axis title, two entries per row (end-of-line labels ran off the chart on narrow screens)
    var ly = y1 + 50;
    series.forEach(function (s, si) {
      var col = si % 2, row = Math.floor(si / 2), lx = 8 + col * 176, yy = ly + row * 18;
      el('line', { x1: lx, x2: lx + 18, y1: yy - 4, y2: yy - 4, stroke: s.color, 'stroke-width': 2.4, 'stroke-dasharray': s.dash || '' }, chart);
      el('text', { x: lx + 24, y: yy, 'class': 'm30-s' }, chart, s.short);
    });
    chart.setAttribute('viewBox', '0 0 360 ' + (ly + Math.ceil(series.length / 2) * 18 - 4));
    var a = series[active.s], p = a.pts[active.i];
    hl = el('circle', { cx: X(p.cpu), cy: Y(p.err), r: 7, fill: 'none', stroke: NAVY, 'stroke-width': 2.2 }, chart);
    var tx = X(p.cpu) < (x0 + x1) / 2 ? X(p.cpu) + 11 : X(p.cpu) - 11;
    // white halo so the label stays readable where it crosses a line
    el('text', { x: tx, y: Y(p.err) - 12, 'class': 'm30-v', 'text-anchor': X(p.cpu) < (x0 + x1) / 2 ? 'start' : 'end',
                 stroke: '#fff', 'stroke-width': 4, 'stroke-linejoin': 'round', 'paint-order': 'stroke' }, chart,
       (p.cells >= 1e6 ? (p.cells / 1e6).toFixed(2) + 'M' : (p.cells / 1000).toFixed(p.cells < 10000 ? 1 : 0) + 'k') + ' cells · ' + cpuTxt(p.cpu) + ' · ' + pct(p.err));
  }

  // ---------------------------------------------------------------- views
  function seriesOf(v) { return v === 'all' ? D.all : D.views[v].series; }
  function nLevels(v) { var s = seriesOf(v); return v === 'all' ? s.reduce(function (a, b) { return a + b.pts.length; }, 0) : s[0].pts.length; }
  function activeOf(v, k) {
    if (v !== 'all') return { s: 0, i: k % seriesOf(v)[0].pts.length };
    var s = seriesOf(v), i = k;
    for (var j = 0; j < s.length; j++) { if (i < s[j].pts.length) return { s: j, i: i }; i -= s[j].pts.length; }
    return { s: 0, i: 0 };
  }
  function render(dt) {
    var v = state.view, act = activeOf(v, state.level), ser = seriesOf(v);
    ctx.clearRect(0, 0, W, H);
    if (v === 'all') {
      var lv = function (sid) { var s = D.all.filter(function (x) { return x.case === sid; })[0]; if (!s) return null;
        var j = act.s < D.all.length && D.all[act.s].case === sid ? act.i : s.pts.length - 1; return s.pts[Math.min(j, s.pts.length - 1)]; };
      drawCavity(lv('cavity'), dt, 25, 60, 140, true);
      drawHalfpipe(lv('halfpipe'), dt, 280, 200, 82, true);
      drawReactor(lv('reactor'), dt, 395, 200, 140, true);
      $('m30-cap').textContent = D.allcap;
      $('m30-note').textContent = D.allnote[act.s] || '';
    } else {
      var view = D.views[v], p = ser[0].pts[act.i];
      if (view.kind === 'cavity') {
        var p2 = ser[0].pts[act.i];
        drawCavity(p2, dt, 30, 16, 235, false);
      } else if (view.kind === 'halfpipe') drawHalfpipe(p, dt, W / 2, 262, 215, false);
      else drawReactor(p, dt, W / 2 - 125, 272, 255, false);
      $('m30-cap').textContent = view.cap;
      $('m30-note').textContent = view.notes[act.i] || view.note;
    }
    return act;
  }
  var lastAct = null;
  function frame(dt) {
    var act = render(dt);
    if (!lastAct || lastAct.s !== act.s || lastAct.i !== act.i || lastAct.v !== state.view) {
      var v = state.view, ser = seriesOf(v);
      if (v !== 'all') ser = ser.map(function (s, j) { return s; });
      drawChart(ser, v === 'all' ? act : { s: 0, i: act.i });
      $('m30-h').textContent = v === 'all' ? D.allylabel : D.views[v].ylabel;
      lastAct = { s: act.s, i: act.i, v: v };
    }
  }
  function setView(v) {
    state.view = v; state.level = 0; lastStep = performance.now(); toured = 0; lastAct = null;
    Array.prototype.forEach.call(root.querySelectorAll('.m30-tab'), function (b) {
      var bv = b.getAttribute('data-v'); b.setAttribute('aria-pressed', String(bv) === String(v) ? 'true' : 'false');
    });
    resetTracers(v === 'all' ? 'all' : D.views[v].kind);
    if (reduce) state.level = nLevels(v) - 1;
    frame(0);
  }
  function pin() {
    pinned = true; clearTimeout(idleT);
    if (!reduce) idleT = setTimeout(function () { pinned = false; }, 60000);
  }
  Array.prototype.forEach.call(root.querySelectorAll('.m30-tab'), function (b) {
    b.addEventListener('click', function () { pin(); var v = b.getAttribute('data-v'); setView(v === 'all' ? 'all' : +v); });
  });
  var last = performance.now();
  function loop(now) {
    raf = null;
    if (!visible) return;
    var dt = Math.min(50, now - last) / 1000; last = now;
    if (now - lastStep > STEP) {
      lastStep = now; state.level++;
      if (state.level >= nLevels(state.view)) {
        state.level = 0; toured++;
        if (!pinned && toured >= 1) { setView(ORDER[(ORDER.indexOf(state.view) + 1) % ORDER.length]); raf = requestAnimationFrame(loop); return; }
      }
      lastAct = null;
    }
    frame(dt);
    raf = requestAnimationFrame(loop);
  }
  function start() { if (!raf && visible && !reduce) { last = performance.now(); raf = requestAnimationFrame(loop); } }
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { visible = es[0].isIntersecting && !document.hidden; start(); }, { threshold: 0.05 }).observe(root);
  }
  document.addEventListener('visibilitychange', function () { visible = !document.hidden; start(); });
  window.addEventListener('resize', function () { lastAct = null; frame(0); });
  setView(0);
  start();
})();
