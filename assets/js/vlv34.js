/* Figure 3 of Vol. 106, Issue 34: the solved flow through the orifice plate and the globe valve trim, live.
   Data: the JSON in #v34-data, written by content/journal/figure-scripts/valve_figs.py from the resampled solved fields
   (models/valve/fields/*.json, export.py) and results.json (summarise.py) of content/journal/proc/models/valve/.
   Views, all animated from load:
   - each restriction alone: the pressure coefficient (p - p2)/(p1 - p2) of the single-phase run, mirrored about the axis,
     with tracers moving along the solved streamlines at the solved speed and a pulsing ring at the lowest pressure;
   - choking: the trim at full lift as the downstream pressure p2 is lowered step by step at p1 = 500 kPa(a); the vapour
     from the cavitating runs is drawn over the flow, and the matching point moves along the flow curve beside it;
   - compare all: the four restrictions side by side, with their flow coefficients and cavitation indices.
   The figure cycles through the views on its own until the reader picks one; a picked view stays and keeps animating
   (cycling resumes after a minute without input). Readers who ask for reduced motion get still frames and no cycling.
   Styles: assets/css/vlv34.css. */
(function () {
  var root = document.getElementById('v34');
  if (!root) return;
  var D = JSON.parse(document.getElementById('v34-data').textContent);
  var fig = root.closest('figure');
  root.hidden = false;
  if (fig) fig.classList.add('j-fig-live-on');
  var $ = function (id) { return document.getElementById(id); };
  var NS = 'http://www.w3.org/2000/svg';
  var ORDER = ['orifice', 'full', 'half', 'quarter', 'choke', 'all'];
  var state = { view: 'orifice', frame: 0, frameT: 0 };
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var pinned = !!reduce, idleT = null, lastSwitch = performance.now(), visible = true, raf = null;
  var cv = $('v34-canvas'), ctx = cv.getContext('2d');
  var W = cv.width, H = cv.height;
  var CP = [[43, 10, 61], [106, 27, 110], [181, 58, 94], [233, 121, 74], [247, 200, 115], [244, 247, 251], [169, 203, 228], [76, 147, 198], [11, 79, 138]];
  var CP_LO = -1.0, CP_HI = 1.6;
  function cpColor(v) {
    var t = Math.max(0, Math.min(1, (v - CP_LO) / (CP_HI - CP_LO))) * (CP.length - 1);
    var i = Math.min(CP.length - 2, Math.floor(t)), f = t - i;
    return [0, 1, 2].map(function (k) { return Math.round(CP[i][k] + f * (CP[i + 1][k] - CP[i][k])); });
  }

  // ---- offscreen images of the pressure coefficient, mirrored about the axis ------------------------------------------
  var imgs = {};
  function image(key, faded) {
    var k2 = key + (faded ? ':f' : '');
    if (imgs[k2]) return imgs[k2];
    var c = D.cases[key], nx = c.nx, nr = c.nr, h = 2 * nr - 1;
    var off = document.createElement('canvas'); off.width = nx; off.height = h;
    var o = off.getContext('2d'), im = o.createImageData(nx, h);
    for (var j = 0; j < nr; j++) for (var i = 0; i < nx; i++) {
      var v = c.cp[j][i];
      [nr - 1 - j, nr - 1 + j].forEach(function (row) {
        var p = 4 * (row * nx + i);
        if (v === -999) { im.data[p + 3] = 0; return; }
        var col = cpColor(v / 100);
        if (faded) col = col.map(function (q) { return Math.round(q * 0.35 + 255 * 0.65); });
        im.data[p] = col[0]; im.data[p + 1] = col[1]; im.data[p + 2] = col[2]; im.data[p + 3] = 255;
      });
    }
    o.putImageData(im, 0, 0);
    return (imgs[k2] = off);
  }

  // ---- tracers along the solved streamlines ---------------------------------------------------------------------------
  var TR = {};
  function initTracers(key) {
    var c = D.cases[key], list = [];
    c.lines.forEach(function (ln, li) {
      var T = ln[ln.length - 1][2], n = Math.max(2, Math.round(T / 9));
      for (var k = 0; k < n; k++) list.push({ line: li, t: T * (k + Math.random() * 0.8) / n, trail: [] });
    });
    TR[key] = list;
  }
  function posAt(ln, t) {
    var lo = 0, hi = ln.length - 1;
    if (t <= ln[0][2]) return [ln[0][0], ln[0][1]];
    if (t >= ln[hi][2]) return [ln[hi][0], ln[hi][1]];
    while (hi - lo > 1) { var m = (lo + hi) >> 1; if (ln[m][2] <= t) lo = m; else hi = m; }
    var a = (t - ln[lo][2]) / Math.max(1e-9, ln[hi][2] - ln[lo][2]);
    return [ln[lo][0] + a * (ln[hi][0] - ln[lo][0]), ln[lo][1] + a * (ln[hi][1] - ln[lo][1])];
  }
  function stepTracers(key, dt, scale) {
    var c = D.cases[key];
    TR[key].forEach(function (p) {
      var ln = c.lines[p.line], T = ln[ln.length - 1][2];
      p.trail.push(posAt(ln, p.t)); if (p.trail.length > 5) p.trail.shift();
      p.t += dt * D.speed * (scale || 1);
      if (p.t > T) { p.t -= T; p.trail = []; }
    });
  }

  // ---- drawing ---------------------------------------------------------------------------------------------------------
  function frameFor(key, box) {
    var c = D.cases[key], w = c.x1 - c.x0, h = 2 * c.rmax;
    var s = Math.min(box.w / w, box.h / h), ox = box.x + (box.w - w * s) / 2, oy = box.y + box.h / 2;
    return { s: s, X: function (x) { return ox + (x - c.x0) * s; }, Y: function (r) { return oy - r * s; }, w: w * s, h: h * s, ox: ox, oy: oy };
  }
  function drawCase(key, box, opts) {
    opts = opts || {};
    var c = D.cases[key], f = frameFor(key, box);
    ctx.save();
    ctx.beginPath(); ctx.rect(f.ox, f.oy - c.rmax * f.s, f.w, 2 * c.rmax * f.s); ctx.clip();
    ctx.imageSmoothingEnabled = true;
    ctx.drawImage(image(key, opts.faded), f.ox, f.oy - c.rmax * f.s, f.w, 2 * c.rmax * f.s);
    if (opts.vap) {                                           // vapour from a cavitating run
      var cw = f.w / c.nx, ch = c.rmax * f.s / (c.nr - 1);
      opts.vap.forEach(function (q) {
        var a = Math.min(1, q[2] / 100 * 1.6);
        ctx.fillStyle = 'rgba(217,84,30,' + (0.25 + 0.75 * a).toFixed(3) + ')';
        var x = f.ox + q[1] * cw, y = q[0] * ch;
        ctx.fillRect(x - cw / 2, f.oy - y - ch / 2, cw + 0.6, ch + 0.6);
        ctx.fillRect(x - cw / 2, f.oy + y - ch / 2, cw + 0.6, ch + 0.6);
      });
    }
    // walls
    ctx.fillStyle = '#C9D2DE'; ctx.strokeStyle = '#4A5568'; ctx.lineWidth = 1;
    c.solids.forEach(function (poly) {
      [1, -1].forEach(function (sg) {
        ctx.beginPath();
        poly.forEach(function (p, i) { var X = f.X(p[0]), Y = f.Y(sg * p[1]); i ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); });
        ctx.closePath(); ctx.fill(); ctx.stroke();
      });
    });
    // axis
    ctx.strokeStyle = 'rgba(74,85,104,0.6)'; ctx.setLineDash([8, 3, 2, 3]); ctx.beginPath(); ctx.moveTo(f.ox, f.oy); ctx.lineTo(f.ox + f.w, f.oy); ctx.stroke(); ctx.setLineDash([]);
    // tracers
    ctx.lineCap = 'round';
    TR[key].forEach(function (p) {
      var ln = c.lines[p.line], q = posAt(ln, p.t);
      [1, -1].forEach(function (sg) {
        ctx.strokeStyle = opts.faded ? 'rgba(11,42,90,0.75)' : 'rgba(255,255,255,0.95)'; ctx.lineWidth = opts.small ? 1.3 : 1.9;
        ctx.beginPath();
        var t0 = p.trail.length ? p.trail[0] : q;
        ctx.moveTo(f.X(t0[0]), f.Y(sg * t0[1]));
        p.trail.forEach(function (tp) { ctx.lineTo(f.X(tp[0]), f.Y(sg * tp[1])); });
        ctx.lineTo(f.X(q[0]), f.Y(sg * q[1])); ctx.stroke();
      });
    });
    // lowest pressure
    if (!opts.vap) {
      var ph = (performance.now() / 900) % 1, rr = (opts.small ? 4 : 6) + 6 * ph;
      [1, -1].forEach(function (sg) {
        ctx.strokeStyle = 'rgba(224,122,58,' + (1 - ph).toFixed(3) + ')'; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.arc(f.X(c.pmin[0]), f.Y(sg * c.pmin[1]), rr, 0, 2 * Math.PI); ctx.stroke();
        ctx.fillStyle = '#E07A3A'; ctx.beginPath(); ctx.arc(f.X(c.pmin[0]), f.Y(sg * c.pmin[1]), 2.5, 0, 2 * Math.PI); ctx.fill();
      });
    }
    ctx.restore();
    if (opts.label) { ctx.fillStyle = '#0B2A5A'; ctx.font = '600 ' + labelPx().toFixed(1) + 'px Inter, sans-serif'; ctx.fillText(opts.label, box.x + 2, box.y - 4); }
  }

  function draw() {
    ctx.clearRect(0, 0, W, H);
    var v = state.view;
    if (v === 'all') {
      var keys = ['orifice', 'full', 'half', 'quarter'], bw = W / 2, bh = H / 2, top = labelPx() + 6;
      keys.forEach(function (k, i) {
        drawCase(k, { x: (i % 2) * bw + 4, y: Math.floor(i / 2) * bh + top, w: bw - 8, h: bh - top - 6 }, { small: true, label: D.cases[k].shortName || D.cases[k].name });
      });
    } else if (v === 'choke') {
      var fr = D.sweep.frames[state.frame];
      drawCase('full', { x: 4, y: 4, w: W - 8, h: H - 8 }, { faded: true, vap: fr.vap });
    } else {
      drawCase(v, { x: 4, y: 4, w: W - 8, h: H - 8 }, {});
    }
  }

  // canvas text at least about 12 px on screen whatever the canvas is scaled to
  function labelPx() { var r = cv.getBoundingClientRect().width; var k = r ? r / W : 1; return Math.max(12.5, 12 / k); }
  // SVG charts drawn in screen pixels: the viewBox follows the rendered width, so 11 px text stays 11 px on a phone
  function size(svg, h) { var w = Math.round(svg.getBoundingClientRect().width) || 440; w = Math.max(280, w); svg.setAttribute('viewBox', '0 0 ' + w + ' ' + h); return w; }
  function wrap(t, n) { var out = [], line = ''; t.split(' ').forEach(function (wd) { if ((line + ' ' + wd).trim().length > n && line) { out.push(line); line = wd; } else line = (line + ' ' + wd).trim(); }); if (line) out.push(line); return out; }

  // ---- side panel ------------------------------------------------------------------------------------------------------
  function el(tag, attrs, text) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (text !== undefined) {
      // "F{L}" is drawn as F with a subscript L (the symbols of the paper)
      String(text).split(/(\{[^}]*\})/).forEach(function (part) {
        if (!part) return;
        if (part.charAt(0) === '{') { var t = document.createElementNS(NS, 'tspan'); t.setAttribute('baseline-shift', 'sub'); t.setAttribute('font-size', '78%'); t.textContent = part.slice(1, -1); e.appendChild(t); }
        else e.appendChild(document.createTextNode(part));
      });
    }
    return e;
  }
  function chart() {
    var svg = $('v34-chart'); while (svg.firstChild) svg.removeChild(svg.firstChild);
    var S = D.sweep, h = 250, w = size(svg, h), L = 50, R = 12, T = 12, B = 36;
    var xm = 1.0, qm = S.qmax * 1.12;
    var X = function (x) { return L + x / xm * (w - L - R); }, Y = function (q) { return h - B - q / qm * (h - T - B); };
    [0, 0.25, 0.5, 0.75, 1].forEach(function (x) {
      svg.appendChild(el('line', { x1: X(x), x2: X(x), y1: T, y2: h - B, stroke: '#E6ECF3' }));
      svg.appendChild(el('text', { x: X(x), y: h - B + 14, 'text-anchor': 'middle', class: 'v34-ax' }, x.toFixed(2)));
    });
    S.qticks.forEach(function (q) {
      svg.appendChild(el('line', { x1: L, x2: w - R, y1: Y(q), y2: Y(q), stroke: '#E6ECF3' }));
      svg.appendChild(el('text', { x: L - 5, y: Y(q) + 4, 'text-anchor': 'end', class: 'v34-ax' }, q));
    });
    svg.appendChild(el('text', { x: (L + w - R) / 2, y: h - 4, 'text-anchor': 'middle', class: 'v34-ax' }, 'x = (p₁ − p₂) / (p₁ − F{F}·pᵥ)'));
    var yl = el('text', { x: 11, y: (T + h - B) / 2, 'text-anchor': 'middle', class: 'v34-ax', transform: 'rotate(-90 11 ' + (T + h - B) / 2 + ')' }, 'Flow, m³/h');
    svg.appendChild(yl);
    function curve(FL, color, dash, kv, sw) {
      var d = '', n = 60, k = kv || S.kv;
      for (var i = 0; i <= n; i++) { var x = i / n, q = k * Math.sqrt(Math.min(x, FL * FL) * S.dp_ref); d += (i ? 'L' : 'M') + X(x).toFixed(1) + ' ' + Y(q).toFixed(1); }
      svg.appendChild(el('path', { d: d, fill: 'none', stroke: color, 'stroke-width': sw || 2, 'stroke-dasharray': dash || '' }));
    }
    curve(S.FL_cfd, '#0B6FA4', '2 3', S.kv, 1.4); curve(0.9, '#8A94A6', '5 4', S.kv_ll); curve(S.FL_ll, '#0B6FA4', '', S.kv_ll, 2.2);
    S.frames.forEach(function (p, i) {
      svg.appendChild(el('circle', { cx: X(p.x), cy: Y(p.q), r: i === state.frame ? 6 : 3.6, fill: i === state.frame ? '#E07A3A' : '#0B2A5A', stroke: '#fff', 'stroke-width': 1.2 }));
    });
    var lg = [['#0B2A5A', 'CFD, first sweep', ''], ['#0B6FA4', 'IEC, F{L} = ' + S.FL_ll.toFixed(2) + ' (matched runs)', ''], ['#0B6FA4', 'IEC, F{L} = ' + S.FL_cfd.toFixed(2) + ' (first sweep)', '2 3'], ['#8A94A6', 'IEC, F{L} = 0.90 (typical)', '5 4']];
    lg.forEach(function (g, i) {
      var y = h - B - 58 + i * 14, lx = L + (w - L - R) * (w < 380 ? 0.28 : 0.36);   // lower right, below the curve
      if (i === 0) svg.appendChild(el('circle', { cx: lx + 8, cy: y - 3, r: 3.6, fill: g[0] }));
      else svg.appendChild(el('line', { x1: lx, x2: lx + 16, y1: y - 3, y2: y - 3, stroke: g[0], 'stroke-width': 2, 'stroke-dasharray': g[2] }));
      svg.appendChild(el('text', { x: lx + 22, y: y, class: 'v34-lg' }, g[1]));
    });
  }
  function bars() {
    var svg = $('v34-chart'); while (svg.firstChild) svg.removeChild(svg.firstChild);
    var keys = ['orifice', 'full', 'half', 'quarter'], h = 230, w = size(svg, h), L = 108, top = 26, rowH = 48, col = (w - L) / 2, bmax = col - 44;
    svg.appendChild(el('text', { x: L, y: 12, class: 'v34-lg' }, 'Kv (m³/h)'));
    svg.appendChild(el('text', { x: L + col, y: 12, class: 'v34-lg' }, col < 150 ? 'σᵢ' : 'σᵢ, lowest mean pressure'));
    var kmax = Math.max.apply(null, keys.map(function (k) { return D.cases[k].kv; })), smax = Math.max.apply(null, keys.map(function (k) { return D.cases[k].sigma; }));
    keys.forEach(function (k, i) {
      var y = top + i * rowH, c = D.cases[k];
      svg.appendChild(el('text', { x: L - 6, y: y + 14, 'text-anchor': 'end', class: 'v34-ax' }, c.name));
      var bw = bmax * c.kv / kmax; svg.appendChild(el('rect', { x: L, y: y + 4, width: bw, height: 14, fill: '#0B6FA4' }));
      svg.appendChild(el('text', { x: L + bw + 3, y: y + 15, class: 'v34-bv' }, c.kv.toFixed(1)));
      var sw = bmax * c.sigma / smax; svg.appendChild(el('rect', { x: L + col, y: y + 4, width: sw, height: 14, fill: '#E07A3A' }));
      svg.appendChild(el('text', { x: L + col + sw + 3, y: y + 15, class: 'v34-bv' }, c.sigma.toFixed(2)));
    });
  }
  function rich(node, text) {                 // "F{L}" -> F<sub>L</sub> in HTML notes
    node.textContent = '';
    String(text).split(/(\{[^}]*\})/).forEach(function (part) {
      if (!part) return;
      if (part.charAt(0) === '{') { var b = document.createElement('sub'); b.textContent = part.slice(1, -1); node.appendChild(b); }
      else node.appendChild(document.createTextNode(part));
    });
  }
  function panel() {
    var v = state.view, rd = $('v34-read');
    var rows;
    if (v === 'all') { bars(); rows = D.all_rows; rich($('v34-note'), D.note_all); $('v34-h').textContent = 'The four restrictions'; }
    else if (v === 'choke') {
      chart();
      var p = D.sweep.frames[state.frame];
      rows = [['Downstream pressure p₂', p.p2.toFixed(0) + ' kPa(a)'], ['x', p.x.toFixed(2)], ['Flow', p.q.toFixed(1) + ' m³/h'], ['Vapour', p.vapl]];
      rich($('v34-note'), D.sweep.note); $('v34-h').textContent = 'Flow as p₂ falls, p₁ = 500 kPa(a)';
    } else {
      var c = D.cases[v]; svgClear(); rows = c.rows; rich($('v34-note'), c.note); $('v34-h').textContent = c.name;
    }
    rd.innerHTML = '';
    rows.forEach(function (r) { var d = document.createElement('div'); var b = document.createElement('b'); b.textContent = r[0]; var s = document.createElement('span'); s.textContent = r[1]; d.appendChild(b); d.appendChild(s); rd.appendChild(d); });
    $('v34-key').style.display = v === 'choke' ? 'none' : '';
    $('v34-vkey').style.display = v === 'choke' ? '' : 'none';
    $('v34-klo').textContent = v === 'choke' ? 'vapour 0.02' : '−1.0';
    $('v34-khi').textContent = v === 'choke' ? '1' : '1.6';
  }
  function svgClear() {
    var svg = $('v34-chart'); while (svg.firstChild) svg.removeChild(svg.firstChild); var c = D.cases[state.view];
    // where vapour forms by the mean-flow minimum pressure and where the flow chokes, on one pressure drop ratio scale
    var w0 = Math.round(svg.getBoundingClientRect().width) || 440, nch = Math.max(30, Math.floor((Math.max(280, w0) - 24 - 22) / 6.1));
    var lines = c.marks.map(function (m) { return wrap(m.t, nch); }), extra = 0; lines.forEach(function (l) { extra += 20 + 14 * (l.length - 1); });
    var hd = wrap('On the pressure drop ratio x = (p₁ − p₂) / (p₁ − pᵥ):', nch), y = 46 + 14 * (hd.length - 1);
    var w = size(svg, y + 44 + extra + 8), L = 24, Rr = 24, X = function (x) { return L + x * (w - L - Rr); };
    hd.forEach(function (t, j) { svg.appendChild(el('text', { x: L, y: 14 + 14 * j, class: 'v34-lg' }, t)); });
    svg.appendChild(el('line', { x1: X(0), x2: X(1), y1: y, y2: y, stroke: '#9AA8BA', 'stroke-width': 1.5 }));
    [0, 0.25, 0.5, 0.75, 1].forEach(function (x) { svg.appendChild(el('line', { x1: X(x), x2: X(x), y1: y - 4, y2: y + 4, stroke: '#9AA8BA' })); svg.appendChild(el('text', { x: X(x), y: y + 18, 'text-anchor': 'middle', class: 'v34-ax' }, x.toFixed(2))); });
    c.marks.forEach(function (m, i) {
      if (m.lo !== undefined) svg.appendChild(el('rect', { x: X(m.lo), y: y - 6, width: X(m.hi) - X(m.lo), height: 12, fill: m.c, opacity: 0.35 }));
      else svg.appendChild(el('circle', { cx: X(m.x), cy: y, r: 5.5, fill: m.c, stroke: '#fff', 'stroke-width': 1.2 }));
      var yy = y + 44; for (var j = 0; j < i; j++) yy += 20 + 14 * (lines[j].length - 1);
      if (m.lo !== undefined) svg.appendChild(el('rect', { x: L, y: yy - 9, width: 14, height: 10, fill: m.c, opacity: 0.35 }));
      else svg.appendChild(el('circle', { cx: L + 7, cy: yy - 4, r: 5, fill: m.c }));
      lines[i].forEach(function (t, j) { svg.appendChild(el('text', { x: L + 22, y: yy + 14 * j, class: 'v34-lg' }, t)); });
    });
  }
  function setView(v) {
    state.view = v;
    Array.prototype.forEach.call(root.querySelectorAll('.v34-tab'), function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-v') === v ? 'true' : 'false'); });
    panel(); draw();
  }
  function pin() {
    pinned = true; clearTimeout(idleT);
    if (!reduce) idleT = setTimeout(function () { pinned = false; lastSwitch = performance.now(); }, 60000);
  }
  Array.prototype.forEach.call(root.querySelectorAll('.v34-tab'), function (b) {
    b.addEventListener('click', function () { pin(); setView(b.getAttribute('data-v')); });
  });

  var last = performance.now();
  function loop(now) {
    raf = null;
    if (!visible) return;
    var dt = Math.min(50, now - last) / 1000; last = now;
    var dwell = state.view === 'choke' ? 1000 * (D.sweep.frames.length * D.sweep.step + 1) : 7000;
    if (!pinned && now - lastSwitch > dwell) { lastSwitch = now; setView(ORDER[(ORDER.indexOf(state.view) + 1) % ORDER.length]); }
    if (!reduce) {
      ['orifice', 'full', 'half', 'quarter'].forEach(function (k) {
        var sc = (state.view === 'choke' && k === 'full') ? D.sweep.frames[state.frame].q / D.sweep.q_ref : 1;
        stepTracers(k, dt, sc);
      });
      if (state.view === 'choke') {
        state.frameT += dt;
        if (state.frameT > D.sweep.step) { state.frameT = 0; state.frame = (state.frame + 1) % D.sweep.frames.length; panel(); }
      }
    }
    draw();
    raf = requestAnimationFrame(loop);
  }
  function start() { if (!raf && visible) { last = performance.now(); raf = requestAnimationFrame(loop); } }
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { visible = es[0].isIntersecting && !document.hidden; start(); }, { threshold: 0.05 }).observe(root);
  }
  document.addEventListener('visibilitychange', function () { visible = !document.hidden; start(); });
  ['orifice', 'full', 'half', 'quarter'].forEach(initTracers);
  for (var m = 0; m < 6; m++) ['orifice', 'full', 'half', 'quarter'].forEach(function (k) { stepTracers(k, 0.04); });
  setView('orifice');
  var rzT; window.addEventListener('resize', function () { clearTimeout(rzT); rzT = setTimeout(function () { panel(); draw(); }, 150); });
  start();
})();
