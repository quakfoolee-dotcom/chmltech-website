/* Live figure shared by the CFD papers of Vol. 106 (packed bed, hydrogen leak, bubble column, manifold, mixing tee, cyclone).
   Data: the JSON in .gl-data, written by content/journal/figure-scripts/gas_live.py from the solved OpenFOAM fields and
   results.json. Each case holds a scalar field (colour) and a velocity field on a regular grid; short streaks are carried by
   that velocity field, so the fluid is drawn as flow. Views cycle until the reader picks one; a picked view stays and keeps
   animating (cycling resumes after a minute without input). Reduced motion: still frames, no cycling.
   Optional per case: frames (solved instants, base64 bytes, played as a loop), sub (a second section beside the first),
   bars (shares under the section) and trace (a time record with a moving cursor). */
(function () {
  Array.prototype.forEach.call(document.querySelectorAll('.gl'), function (root) {
    var D = JSON.parse(root.querySelector('.gl-data').textContent), fig = root.closest('figure');
    root.hidden = false; if (fig) fig.classList.add('j-fig-live-on');
    var q = function (s) { return root.querySelector(s); }, cv = q('.gl-canvas'), ctx = cv.getContext('2d'), W = cv.width, H = cv.height;
    var tabs = root.querySelectorAll('.gl-tab'), order = D.cases.map(function (c, i) { return i; }).concat(['all']);
    var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    var view = 0, pinned = reduce, idle = null, last = performance.now(), prev = last, visible = true, raf = null, NS = 'http://www.w3.org/2000/svg';
    var P = D.palette;
    function col(t) { t = Math.max(0, Math.min(1, t)) * (P.length - 1); var i = Math.min(P.length - 2, Math.floor(t)), f = t - i; return [0, 1, 2].map(function (k) { return Math.round(P[i][k] + f * (P[i + 1][k] - P[i][k])); }); }
    function paint(c, f) {
      var o = document.createElement('canvas'); o.width = c.nx; o.height = c.ny; var g = o.getContext('2d'), im = g.createImageData(c.nx, c.ny);
      for (var j = 0; j < c.ny; j++) for (var i = 0; i < c.nx; i++) {
        var v = f[j * c.nx + i], p = 4 * (j * c.nx + i), k = v < 0 ? (v === -1 ? [238, 243, 249] : [255, 255, 255]) : col(v / 100);
        im.data[p] = k[0]; im.data[p + 1] = k[1]; im.data[p + 2] = k[2]; im.data[p + 3] = 255;
      }
      g.putImageData(im, 0, 0); return o;
    }
    function prep(c) {
      c.img = paint(c, c.f); c.tr = []; if (c.streaks !== 0) for (var n = 0; n < (c.streaks || D.streaks); n++) c.tr.push(seed(c, true));
      if (c.frames) c.imgs = c.frames.map(function (s) { var b = atob(s), f = new Int16Array(b.length); for (var i = 0; i < b.length; i++) { var v = b.charCodeAt(i); f[i] = v > 200 ? -2 : v; } return paint(c, f); });
      if (c.sub) prep(c.sub);
    }
    D.cases.forEach(prep);
    var clock = 0;
    function frame(c) { if (!c.imgs) return c.img; return c.imgs[Math.floor(clock / D.fdt) % c.imgs.length]; }
    function vel(c, x, y) {                       // bilinear, grid units; null in solids
      var i = Math.floor(x - .5), j = Math.floor(y - .5), a = x - .5 - i, b = y - .5 - j, s = [0, 0], w = 0;
      for (var m = 0; m < 2; m++) for (var n = 0; n < 2; n++) {
        var I = i + n, J = j + m; if (I < 0 || J < 0 || I >= c.nx || J >= c.ny) continue; var k = J * c.nx + I; if (c.f[k] === -2) continue;
        var q_ = (n ? a : 1 - a) * (m ? b : 1 - b); s[0] += q_ * c.u[k]; s[1] += q_ * c.v[k]; w += q_;
      }
      return w > .3 ? [s[0] / w, s[1] / w] : null;
    }
    function seed(c, any) {
      for (var t = 0; t < 40; t++) {
        var s = c.src && Math.random() < c.srcp ? c.src : [0, 0, c.nx, c.ny], x = s[0] + Math.random() * (s[2] - s[0]), y = s[1] + Math.random() * (s[3] - s[1]), v = vel(c, x, y);
        if (v && c.f[Math.floor(y) * c.nx + Math.floor(x)] !== -2 && Math.hypot(v[0], v[1]) > D.vmin) return { x: x, y: y, age: any ? Math.random() * D.life : 0, trail: [] };
      }
      return { x: -9, y: -9, age: D.life, trail: [] };
    }
    function step(c, dt) {
      if (c.sub) step(c.sub, dt);
      c.tr.forEach(function (p, i) {
        p.trail.push([p.x, p.y]); if (p.trail.length > D.trail) p.trail.shift();
        var n = 4, ok = true;
        for (var s = 0; s < n && ok; s++) { var v = vel(c, p.x, p.y); if (!v) { ok = false; break; } p.x += v[0] * D.speed * dt / n; p.y += v[1] * D.speed * dt / n; }
        p.age += dt; var out = p.x < 0 || p.y < 0 || p.x >= c.nx || p.y >= c.ny || c.f[Math.floor(p.y) * c.nx + Math.floor(p.x)] === -2;
        if (!ok || out || p.age > D.life) c.tr[i] = seed(c, false);
      });
    }
    function px() { return Math.max(13, 12.5 * W / Math.max(200, cv.clientWidth || W)); }
    function drawCase(c, b, label) {
      var s = Math.min(b.w / c.nx, b.h / (c.ny * c.asp)), w = c.nx * s, h = c.ny * s * c.asp, ox = b.x + (b.w - w) / 2, oy = b.y + (b.h - h) / 2, X = function (x) { return ox + x * s; }, Y = function (y) { return oy + y * s * c.asp; };
      ctx.save(); ctx.beginPath(); ctx.rect(ox, oy, w, h); ctx.clip(); ctx.imageSmoothingEnabled = !!D.smooth; ctx.drawImage(frame(c), ox, oy, w, h); ctx.lineCap = 'round';
      c.tr.forEach(function (p) {
        if (!p.trail.length) return; var a = Math.min(1, p.age * 3, (D.life - p.age) * 3); if (a <= 0) return;
        if (D.bubbles) { ctx.globalAlpha = a; ctx.beginPath(); ctx.arc(X(p.x), Y(p.y), 2.4 * W / 660, 0, 7); ctx.fillStyle = 'rgba(255,255,255,.95)'; ctx.fill(); ctx.strokeStyle = '#0B6FA4'; ctx.lineWidth = 1; ctx.stroke(); ctx.globalAlpha = 1; return; }
        ctx.strokeStyle = D.ink; ctx.globalAlpha = .75 * a; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(X(p.trail[0][0]), Y(p.trail[0][1])); p.trail.forEach(function (t) { ctx.lineTo(X(t[0]), Y(t[1])); }); ctx.lineTo(X(p.x), Y(p.y)); ctx.stroke(); ctx.globalAlpha = 1;
      });
      ctx.restore();
      (c.lines || []).forEach(function (l) { ctx.strokeStyle = l.c; ctx.lineWidth = l.w; ctx.setLineDash(l.d || []); ctx.beginPath(); l.p.forEach(function (p, i) { i ? ctx.lineTo(X(p[0]), Y(p[1])) : ctx.moveTo(X(p[0]), Y(p[1])); }); ctx.stroke(); }); ctx.setLineDash([]);
      if (label) { ctx.fillStyle = '#0B2A5A'; ctx.textAlign = 'center'; ctx.font = '600 ' + px().toFixed(1) + 'px Inter, sans-serif'; ctx.fillText(c.short, b.x + b.w / 2, oy - 7); ctx.fillStyle = '#4A5568'; ctx.font = px().toFixed(1) + 'px Inter, sans-serif'; ctx.fillText(c.sum, b.x + b.w / 2, oy + h + px() + 3); ctx.textAlign = 'left'; }
    }
    function draw() {
      ctx.clearRect(0, 0, W, H);
      if (view !== 'all') {
        var c = D.cases[view]; if (!c.sub && !c.bars && !c.trace) return drawCase(c, { x: 6, y: 6, w: W - 12, h: H - 12 });
        if (c.sub) { drawCase(c, { x: 6, y: 6, w: W * .36 - 9, h: H - 12 }); drawCase(c.sub, { x: W * .38, y: 40, w: W * .62 - 10, h: H - 90 }); return caps(c.sub.cap, W * .69, H - 22); }
        var sh = (W - 12) / c.nx * c.ny * c.asp; drawCase(c, { x: 6, y: 6, w: W - 12, h: sh }); return c.bars ? bars(c, sh + 6) : trace(c, sh + 6);
      }
      var n = D.cases.length, cols = D.cols, rows = Math.ceil(n / cols), t = px() + 12, bt = px() + 9, bw = W / cols, bh = H / rows;
      D.cases.forEach(function (c, i) { drawCase(c, { x: (i % cols) * bw + 6, y: Math.floor(i / cols) * bh + t, w: bw - 12, h: bh - t - bt }, true); });
    }
    function caps(s, x, y) { ctx.fillStyle = '#4A5568'; ctx.textAlign = 'center'; ctx.font = px().toFixed(1) + 'px Inter, sans-serif'; ctx.fillText(s, x, y); ctx.textAlign = 'left'; }
    function bars(c, top) {                       // one bar per outlet, hanging below it; dashed line = an even share
      var s = (W - 12) / c.nx, P_ = px(), y = top + 12, full = H - y - 2.3 * P_ - 14, k = full / D.barmax;
      c.bars.forEach(function (b) { var X = 6 + b[0] * s; ctx.fillStyle = '#0B6FA4'; ctx.fillRect(X - 19, y, 38, b[1] * k); caps(b[1].toFixed(1) + '%', X, y + b[1] * k + P_ + 3); });
      var e = y + D.even * k; ctx.strokeStyle = '#E07A3A'; ctx.lineWidth = 2; ctx.setLineDash([7, 5]); ctx.beginPath(); ctx.moveTo(6, e); ctx.lineTo(W - 6, e); ctx.stroke(); ctx.setLineDash([]); ctx.fillStyle = '#B45309'; ctx.font = P_.toFixed(1) + 'px Inter, sans-serif'; ctx.textAlign = 'right'; ctx.fillText('dashed: even share', W - 8, H - 6); ctx.textAlign = 'left';
    }
    function trace(c, top) {                      // time record at one point, with a cursor that follows the frames
      var P_ = px(), l = 14 + P_ * 1.9, r_ = W - 12, a = top + P_ * 2.5, b = H - P_ * 2.2, n = c.trace.length, X = function (i) { return l + i / (n - 1) * (r_ - l); }, Y = function (v) { return b - v * (b - a); }, i = Math.floor(clock / D.fdt) % n;
      ctx.font = P_.toFixed(1) + 'px Inter, sans-serif'; ctx.lineWidth = 1; [0, .5, 1].forEach(function (v) { ctx.strokeStyle = '#E6ECF3'; ctx.beginPath(); ctx.moveTo(l, Y(v)); ctx.lineTo(r_, Y(v)); ctx.stroke(); ctx.fillStyle = '#4A5568'; ctx.textAlign = 'right'; ctx.fillText(String(v), l - 6, Y(v) + P_ * .35); });
      ctx.textAlign = 'left'; ctx.fillStyle = '#0B2A5A'; ctx.fillText(D.tracename, l, a - P_ * .8); caps(D.tracex, (l + r_) / 2, H - P_ * .5);
      ctx.strokeStyle = '#9DB4CC'; ctx.lineWidth = 1.5; ctx.beginPath(); c.trace.forEach(function (v, j) { j ? ctx.lineTo(X(j), Y(v)) : ctx.moveTo(X(j), Y(v)); }); ctx.stroke();
      ctx.strokeStyle = '#0B6FA4'; ctx.lineWidth = 2.6; ctx.beginPath(); for (var j = 0; j <= i; j++) j ? ctx.lineTo(X(j), Y(c.trace[j])) : ctx.moveTo(X(j), Y(c.trace[j])); ctx.stroke(); ctx.fillStyle = '#E07A3A'; ctx.beginPath(); ctx.arc(X(i), Y(c.trace[i]), 6, 0, 7); ctx.fill();
    }
    // chart: lines and points from the data, the chosen case ringed
    var svg = q('.gl-chart'), G = D.chart, x0 = 52, x1 = 428, y0 = 206, y1 = 14;
    function el(n, a, t) { var e = document.createElementNS(NS, n); for (var k in a) e.setAttribute(k, a[k]); if (t != null) e.textContent = t; svg.appendChild(e); return e; }
    function sc(v, a, lo, hi) { return a.log ? lo + (Math.log(v / a.min) / Math.log(a.max / a.min)) * (hi - lo) : lo + (v - a.min) / (a.max - a.min) * (hi - lo); }
    function chart() {
      svg.textContent = '';
      G.x.ticks.forEach(function (t) { var X = sc(t, G.x, x0, x1); el('line', { x1: X, x2: X, y1: y0, y2: y1, stroke: '#E6ECF3' }); el('text', { x: X, y: y0 + 16, 'text-anchor': 'middle' }, t); });
      G.y.ticks.forEach(function (t) { var Y = sc(t, G.y, y0, y1); el('line', { x1: x0, x2: x1, y1: Y, y2: Y, stroke: '#E6ECF3' }); el('text', { x: x0 - 7, y: Y + 4, 'text-anchor': 'end' }, t); });
      el('text', { x: (x0 + x1) / 2, y: y0 + 34, 'text-anchor': 'middle' }, G.x.name); el('text', { x: 13, y: (y0 + y1) / 2, 'text-anchor': 'middle', transform: 'rotate(-90 13 ' + (y0 + y1) / 2 + ')' }, G.y.name);
      G.lines.forEach(function (l) { el('polyline', { points: l.p.map(function (p) { return sc(p[0], G.x, x0, x1).toFixed(1) + ',' + sc(p[1], G.y, y0, y1).toFixed(1); }).join(' '), fill: 'none', stroke: l.c, 'stroke-width': 2, 'stroke-dasharray': l.d || 'none' }); });
      G.pts.forEach(function (s) { s.p.forEach(function (p) { var X = sc(p[0], G.x, x0, x1), Y = sc(p[1], G.y, y0, y1); s.ring ? el('rect', { x: X - 9, y: Y - 9, width: 18, height: 18, fill: 'none', stroke: s.c, 'stroke-width': 2 }) : s.sq ? el('rect', { x: X - 4, y: Y - 4, width: 8, height: 8, fill: s.c }) : el('circle', { cx: X, cy: Y, r: 4, fill: s.c }); }); });
      D.cases.forEach(function (c, i) { if (!c.at) return; var X = sc(c.at[0], G.x, x0, x1), Y = sc(c.at[1], G.y, y0, y1), on = view === 'all' || view === i; el('circle', { cx: X, cy: Y, r: on ? 7 : 5, fill: on ? '#E07A3A' : '#fff', stroke: '#E07A3A', 'stroke-width': 2 }); });
      G.legend.forEach(function (l, i) { var X = x0 + 4 + (i % 2) * 190, Y = y0 + 52 + Math.floor(i / 2) * 17; l.k === 'line' ? el('line', { x1: X, x2: X + 18, y1: Y - 4, y2: Y - 4, stroke: l.c, 'stroke-width': 2, 'stroke-dasharray': l.d || 'none' }) : l.k === 'sq' ? el('rect', { x: X + 5, y: Y - 8, width: 8, height: 8, fill: l.c }) : el('circle', { cx: X + 9, cy: Y - 4, r: 5, fill: l.c }); el('text', { x: X + 24, y: Y }, l.t); });
    }
    function side() {
      var c = view === 'all' ? D.all : D.cases[view]; q('.gl-h').textContent = c.title; q('.gl-note').textContent = c.note; var r = q('.gl-read'); r.textContent = '';
      c.read.forEach(function (x) { var d = document.createElement('div'), b = document.createElement('b'), s = document.createElement('span'); b.textContent = x[0]; s.textContent = x[1]; d.appendChild(b); d.appendChild(s); r.appendChild(d); });
      Array.prototype.forEach.call(tabs, function (t) { t.setAttribute('aria-pressed', String(t.dataset.v === String(view))); }); chart(); draw();
    }
    Array.prototype.forEach.call(tabs, function (t) { t.addEventListener('click', function () { view = t.dataset.v === 'all' ? 'all' : +t.dataset.v; pinned = true; clearTimeout(idle); if (!reduce) idle = setTimeout(function () { pinned = false; last = performance.now(); }, 60000); side(); }); });
    function tick(now) {
      raf = null; var dt = Math.min(.05, (now - prev) / 1000); prev = now; clock += dt;
      if (view === 'all') D.cases.forEach(function (c) { step(c, dt); }); else step(D.cases[view], dt);
      if (!pinned && now - last > 7000) { last = now; view = order[(order.indexOf(view) + 1) % order.length]; side(); } else draw();
      if (visible) raf = requestAnimationFrame(tick);
    }
    D.cases.forEach(function (c) { for (var i = 0; i < 20; i++) step(c, .04); });
    side();
    if (!reduce) {
      if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; if (visible && !raf) { prev = performance.now(); raf = requestAnimationFrame(tick); } }).observe(root);
      raf = requestAnimationFrame(tick);
    }
  });
})();
