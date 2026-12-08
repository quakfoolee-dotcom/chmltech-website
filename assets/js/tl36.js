/* Figure 3 of Vol. 106, Issue 36: live timeline of the cases in "Do AI Systems Speak Their Own Language?".
   Data: the JSON in #t35-data, written by content/journal/ownlang/tl36.py (reference numbers read from the built paper).
   A time cursor sweeps through the cases in date order; each case lights up in its type colour and its card shows what
   happened and how the popular claim grades against the source. Cases still ahead of the cursor are faint.
   The type chips filter the sweep to one type (it keeps playing). Clicking a case (or Enter on it, or the arrow keys)
   shows that case and holds it; play resumes from there after a minute without input. No play or pause buttons.
   Readers who ask for reduced motion get a still figure that changes only when they pick. Styles: assets/css/tl36.css. */
(function () {
  var root = document.getElementById('t35');
  if (!root) return;
  var D = JSON.parse(document.getElementById('t35-data').textContent);
  var fig = root.closest('figure');
  root.hidden = false;
  if (fig) fig.classList.add('j-fig-live-on');
  var $ = function (id) { return document.getElementById(id); };
  var NS = 'http://www.w3.org/2000/svg';
  var svg = $('t35-svg');
  var TYPES = {}; D.types.forEach(function (t) { TYPES[t.id] = t; });
  TYPES[0] = { id: 0, name: 'Field response', c: '#0B2A5A' };
  var ROWY = { 1: 62, 2: 108, 3: 154, 4: 200, 5: 246 };
  var AXY = 284, TOPY = 34;
  var SHORT = ['Interlingua', 'Bob & Alice', 'DroidSpeak', 'Coconut', 'Collusion', 'R1-Zero', 'Gibberlink', 'Claude',
               'Position paper', 'Subliminal', 'o3', 'Interlat', 'Moltbook'];
  var BELOW = { 3: true, 4: true }; // Coconut and Collusion labels sit below their dots
  var RIGHT = { 9: true };          // Subliminal's label sits right of its dot, clear of the dashed line
  function X(t) { return t < 2020 ? 192 + (t - 2016.6) * 66 : 292 + (t - 2024.0) * 197; }
  var EV = D.events.map(function (e, i) { e.i = i; e.x = X(e.t); e.short = SHORT[i]; return e; });

  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var DUR = 5200, HOLD = 2600;
  var st = { filter: 'all', cur: 0, t0: performance.now(), cx: EV[0].x, pinned: !!reduce, endHold: false };
  var idleT = null, raf = null, visible = true;

  function el(name, attrs, parent) {
    var n = document.createElementNS(NS, name);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(n);
    return n;
  }
  function txt(x, y, s, cls, anchor, parent) {
    var n = el('text', { x: x, y: y, 'class': cls, 'text-anchor': anchor || 'start' }, parent);
    n.textContent = s; return n;
  }

  // ---- static parts: rows, axis with a break, ticks -------------------------------------------------------------
  var rowLab = {};
  D.types.forEach(function (t) {
    el('line', { x1: 180, x2: 752, y1: ROWY[t.id], y2: ROWY[t.id], stroke: '#E2E8F0', 'stroke-width': 1 }, svg);
    rowLab[t.id] = txt(8, ROWY[t.id] + 4, t.id + '. ' + t.name, 't35-row', 'start', svg);
  });
  el('line', { x1: 180, x2: 266, y1: AXY, y2: AXY, stroke: '#0B2A5A', 'stroke-width': 1.2 }, svg);
  el('line', { x1: 284, x2: 752, y1: AXY, y2: AXY, stroke: '#0B2A5A', 'stroke-width': 1.2 }, svg);
  [270, 279].forEach(function (b) { el('line', { x1: b - 3, x2: b + 3, y1: AXY + 6, y2: AXY - 6, stroke: '#0B2A5A', 'stroke-width': 1.2 }, svg); });
  [['2017', 2017], ['2024', 2024], ['2025', 2025], ['2026', 2026]].forEach(function (k) {
    var x = X(k[1]);
    el('line', { x1: x, x2: x, y1: AXY, y2: AXY + 5, stroke: '#0B2A5A', 'stroke-width': 1.2 }, svg);
    txt(x, AXY + 19, k[0], 't35-tick', 'middle', svg);
  });

  var cursor = el('line', { x1: EV[0].x, x2: EV[0].x, y1: TOPY - 6, y2: AXY, stroke: '#90CDF4', 'stroke-width': 2.5, opacity: 0.85 }, svg);

  // ---- cases ----------------------------------------------------------------------------------------------------
  var nodes = EV.map(function (e) {
    var g = el('g', {}, svg), c = TYPES[e.type].c, n = { e: e, g: g };
    if (e.type === 0) {               // the position paper: a dashed line across all rows, a diamond on top
      n.line = el('line', { x1: e.x, x2: e.x, y1: TOPY, y2: AXY, stroke: c, 'stroke-width': 1.2, 'stroke-dasharray': '5 4' }, g);
      n.dot = el('path', { d: 'M' + e.x + ' ' + (TOPY - 9) + 'l8 8-8 8-8-8z', 'class': 't35-dot', fill: c, tabindex: 0, role: 'button' }, g);
      n.lab = txt(e.x + 12, TOPY + 3, 'Jul 2025 position paper', 't35-lab', 'start', g);
    } else {
      var y = ROWY[e.type];
      n.ring = el('circle', { cx: e.x, cy: y, r: 9, 'class': 't35-ring', stroke: c }, g); n.ring.style.display = 'none';
      n.dot = el('circle', { cx: e.x, cy: y, r: 6.5, 'class': 't35-dot', fill: '#fff', stroke: c, 'stroke-width': 2, tabindex: 0, role: 'button' }, g);
      n.lab = RIGHT[e.i] ? txt(e.x + 12, y - 9, e.short, 't35-lab', 'start', g) : txt(e.x, BELOW[e.i] ? y + 21 : y - 13, e.short, 't35-lab', 'middle', g);
    }
    n.dot.setAttribute('aria-label', e.date + ': ' + e.title);
    n.dot.addEventListener('click', function () { pick(e.i); });
    n.dot.addEventListener('keydown', function (ev) { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); pick(e.i); } });
    return n;
  });

  function seq() {
    return EV.filter(function (e) { return st.filter === 'all' ? true : String(e.type) === st.filter; })
             .sort(function (a, b) { return a.t - b.t; }).map(function (e) { return e.i; });
  }

  function paint() {
    var cur = EV[st.cur], s = seq();
    nodes.forEach(function (n) {
      var e = n.e, inF = s.indexOf(e.i) >= 0, past = e.t <= cur.t + 1e-6, isCur = e.i === st.cur, c = TYPES[e.type].c;
      var op = !inF ? 0.12 : (past ? 1 : 0.4);
      n.g.style.opacity = op;
      if (e.type === 0) { n.dot.setAttribute('d', 'M' + e.x + ' ' + (TOPY - (isCur ? 11 : 9)) + 'l' + (isCur ? 10 : 8) + ' ' + (isCur ? 10 : 8) + (isCur ? '-10 10-10-10z' : '-8 8-8-8z')); }
      else {
        n.dot.setAttribute('fill', past && inF ? c : '#fff');
        n.dot.setAttribute('r', isCur ? 8.5 : 6.5);
        n.ring.style.display = isCur ? '' : 'none';
      }
      n.lab.style.fontWeight = isCur ? 700 : 400;
    });
    D.types.forEach(function (t) { rowLab[t.id].setAttribute('class', 't35-row' + (st.filter === 'all' || String(t.id) === st.filter ? '' : ' dim')); });
    // card
    var T = TYPES[cur.type];
    $('t35-date').textContent = cur.date;
    var ty = $('t35-type'); ty.textContent = cur.type ? 'Type ' + cur.type + ': ' + T.name : T.name; ty.style.background = T.c;
    $('t35-count').textContent = (s.indexOf(cur.i) + 1) + ' of ' + s.length;
    $('t35-title').textContent = cur.title;
    $('t35-what').textContent = cur.what;
    var g = $('t35-grade'); g.textContent = cur.grade + '.';
    g.className = 't35-grade ' + ({ 'Supported': 'g-s', 'Partly supported': 'g-p', 'Unsupported': 'g-u', 'Misattributed': 'g-m' }[cur.grade] || '');
    $('t35-claimtext').textContent = cur.claim;
    var r = $('t35-refs'); r.innerHTML = '';
    r.appendChild(document.createTextNode('['));
    cur.refs.forEach(function (k, j) {
      if (j) r.appendChild(document.createTextNode(', '));
      var a = document.createElement('a'); a.href = '#ref-' + k; a.textContent = k; r.appendChild(a);
    });
    r.appendChild(document.createTextNode(']'));
  }

  function go(i) { st.cur = i; st.t0 = performance.now(); st.endHold = false; paint(); }
  function pick(i) {
    if (st.filter !== 'all' && String(EV[i].type) !== st.filter) setFilter('all', true);
    st.pinned = true; go(i); hold();
  }
  function hold() {
    clearTimeout(idleT);
    if (!reduce) idleT = setTimeout(function () { st.pinned = false; st.t0 = performance.now(); start(); }, 60000);
  }
  function setFilter(f, quiet) {
    st.filter = f;
    root.querySelectorAll('.t35-chip').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-f') === f ? 'true' : 'false'); });
    if (!quiet) { var s = seq(); go(s[0]); }
  }
  root.querySelectorAll('.t35-chip').forEach(function (b) {
    b.addEventListener('click', function () { setFilter(b.getAttribute('data-f')); if (reduce) paint(); start(); });
  });
  svg.setAttribute('tabindex', '0');
  svg.addEventListener('keydown', function (ev) {
    if (ev.key !== 'ArrowRight' && ev.key !== 'ArrowLeft') return;
    ev.preventDefault();
    var s = seq(), k = s.indexOf(st.cur);
    k = (k + (ev.key === 'ArrowRight' ? 1 : s.length - 1)) % s.length;
    st.pinned = true; go(s[k]); hold();
  });

  function frame(now) {
    raf = null;
    var target = EV[st.cur].x;
    st.cx += (target - st.cx) * (reduce ? 1 : 0.12);
    cursor.setAttribute('x1', st.cx); cursor.setAttribute('x2', st.cx);
    var el2 = now - st.t0, s = seq(), k = s.indexOf(st.cur);
    var last = k === s.length - 1, span = last ? DUR + HOLD : DUR;
    $('t35-bar').style.width = st.pinned ? '0%' : Math.min(100, 100 * el2 / span) + '%';
    if (!st.pinned && el2 >= span) go(s[(k + 1) % s.length]);
    if (visible && (!st.pinned || Math.abs(target - st.cx) > 0.3)) raf = requestAnimationFrame(frame);
  }
  function start() { if (!raf && visible) raf = requestAnimationFrame(frame); }

  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) {
      var was = visible; visible = es[0].isIntersecting && !document.hidden;
      if (visible && !was) st.t0 = performance.now();
      start();
    }, { threshold: 0.1 }).observe(root);
  }
  document.addEventListener('visibilitychange', function () { visible = !document.hidden; if (visible) st.t0 = performance.now(); start(); });
  paint(); start();
})();
