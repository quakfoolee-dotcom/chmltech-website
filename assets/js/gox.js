/* Figure 5 of the Chmltech Online Journal paper "How Fast Can You Add Permanganate? CFD of Hot Spots in Graphene Oxide
   Oxidation, from Glassware to Pilot Reactor" (Vol. 106; issue set at integration): the feed and the quench, live.
   Data: the JSON in #gox-data, written by content/journal/figure-scripts/gocfd_figs.py from the solved flows and
   temperature snapshots (content/journal/proc/models/gocfd/fields/*.json) and results.json (summarise.py).
   Views, all animated from load:
   - one per vessel (lab, 10, 100, 1,000 L): top view at the feed depth. The anchor turns; tracers move with the solved
     velocity (absolute frame, from the averaged flow in the anchor's frame); the plume of warmer liquid from the feed
     point is the solved excess field of the reference run, held at the feed point and scaled by the feed rate the slider
     sets. Beside it, the peak mean (batch balance) and the hottest cell (mean + c F) against the feed time of the whole
     charge, for Lakhe's recipe from 10 C or three times the permanganate from 30 C, with the 55 C line.
   - the quench: the 10 L vessel during a two-minute pour of the acid mixture into chilled water, from the CFD snapshots,
     with the peak mean and hottest cell against pour time beside it.
   - compare all: the four vessels side by side, turning at their own speeds (scaled), with the what-if shortest feed and pour (not operating limits).
   The figure cycles through the views until the reader picks one; a picked view stays and keeps animating (cycling
   resumes after a minute without input). Readers who ask for reduced motion get still frames and no cycling.
   Styles: assets/css/gox.css. Anchor speeds are drawn slowed down by the factor shown, the same for every vessel. */
(function () {
  var root = document.getElementById('gox');
  if (!root) return;
  var D = JSON.parse(document.getElementById('gox-data').textContent);
  var fig = root.closest('figure');
  root.hidden = false;
  if (fig) fig.classList.add('j-fig-live-on');
  var $ = function (id) { return document.getElementById(id); };
  var NS = 'http://www.w3.org/2000/svg';
  var ORDER = D.order;
  var state = { view: ORDER[0], scen: 's3', tfeed: {}, tpour: D.quench ? D.quench.tp_default : 2 };
  ORDER.forEach(function (k) { if (D.vessels[k]) state.tfeed[k] = D.vessels[k].t_default; });
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var pinned = !!reduce, idleT = null, lastSwitch = performance.now(), visible = true, raf = null, t0 = performance.now();
  var cv = $('gox-canvas'), ctx = cv.getContext('2d'), W = cv.width, H = cv.height;
  var HOT = [[244, 247, 251], [252, 227, 201], [247, 178, 122], [233, 121, 74], [194, 65, 45], [122, 31, 31]];
  function hot(v) {           // v in 0..1
    var t = Math.max(0, Math.min(1, v)) * (HOT.length - 1), i = Math.min(HOT.length - 2, Math.floor(t)), f = t - i;
    return [0, 1, 2].map(function (k) { return Math.round(HOT[i][k] + f * (HOT[i + 1][k] - HOT[i][k])); });
  }
  function fmtMin(m) { return m < 1 ? Math.round(m * 60) + ' s' : (m < 10 ? m.toFixed(1) + ' min' : (m < 120 ? Math.round(m) + ' min' : (m / 60).toFixed(1) + ' h')); }
  function interp(xs, ys, x) {
    if (x <= xs[0]) return ys[0];
    if (x >= xs[xs.length - 1]) return ys[ys.length - 1];
    for (var i = 0; i < xs.length - 1; i++) if (x <= xs[i + 1]) { var a = (Math.log(x) - Math.log(xs[i])) / (Math.log(xs[i + 1]) - Math.log(xs[i])); return ys[i] + a * (ys[i + 1] - ys[i]); }
  }

  // ---- polar field images (one offscreen canvas per field, in the rotating frame) ------------------------------------
  var IMG = {};
  function polarImage(key, rc, nt, vals, vmax, R) {
    if (IMG[key]) return IMG[key];
    var S = 220, off = document.createElement('canvas'); off.width = off.height = S;
    var o = off.getContext('2d'), im = o.createImageData(S, S), nr = rc.length;
    for (var y = 0; y < S; y++) for (var x = 0; x < S; x++) {
      var dx = (x + 0.5) / S * 2 - 1, dy = 1 - (y + 0.5) / S * 2, r = Math.sqrt(dx * dx + dy * dy) * R;
      var p = 4 * (y * S + x);
      if (r > R || r < rc[0] * 0.6) { im.data[p + 3] = 0; continue; }
      var th = Math.atan2(dy, dx); if (th < 0) th += 2 * Math.PI;
      var j = Math.floor(th / (2 * Math.PI) * nt) % nt, i = 0;
      while (i < nr - 1 && rc[i + 1] < r) i++;
      var v = vals[i][j] / vmax, c = hot(v);
      im.data[p] = c[0]; im.data[p + 1] = c[1]; im.data[p + 2] = c[2]; im.data[p + 3] = v > 0.02 ? Math.round(255 * Math.min(1, 0.35 + v)) : 0;
    }
    o.putImageData(im, 0, 0);
    return (IMG[key] = off);
  }

  // ---- tracers in the horizontal plane (absolute frame) ---------------------------------------------------------------
  var TR = {};
  function vel(F, r, thRot) {          // velocity / tip at radius r (m) and rotating-frame angle
    var rc = F.rc, nr = rc.length, nt = F.nt, i = 0;
    while (i < nr - 2 && rc[i + 1] < r) i++;
    var a = Math.max(0, Math.min(1, (r - rc[i]) / (rc[i + 1] - rc[i])));
    var jf = (thRot / (2 * Math.PI) * nt) % nt; if (jf < 0) jf += nt;
    var j = Math.floor(jf), b = jf - j, j2 = (j + 1) % nt;
    function g(A) { return (1 - a) * ((1 - b) * A[i][j] + b * A[i][j2]) + a * ((1 - b) * A[i + 1][j] + b * A[i + 1][j2]); }
    return [g(F.ur), g(F.ut)];
  }
  function initTracers(key) {
    var F = D.vessels[key] || D.quench, list = [];
    for (var k = 0; k < 70; k++) list.push({ r: F.rshaft * 1.3 + Math.random() * (F.R * 0.97 - F.rshaft * 1.3), th: Math.random() * 2 * Math.PI, trail: [] });
    TR[key] = list;
  }
  function stepTracers(key, dt, ang) {
    var F = D.vessels[key] || D.quench, w = F.omega_draw, tip = w * F.arm1;
    TR[key].forEach(function (p) {
      var u = vel(F, p.r, p.th - ang);
      p.trail.push([p.r, p.th]); if (p.trail.length > 9) p.trail.shift();
      p.r += u[0] * tip * dt; p.th += u[1] * tip * dt / Math.max(p.r, 1e-6);
      if (p.r > F.R * 0.98 || p.r < F.rshaft * 1.1 || Math.random() < 0.004) { p.r = F.rshaft * 1.3 + Math.random() * (F.R * 0.97 - F.rshaft * 1.3); p.th = Math.random() * 2 * Math.PI; p.trail = []; }
    });
  }

  // ---- drawing one vessel (top view) ----------------------------------------------------------------------------------
  function drawVessel(F, key, cx, cy, rad, ang, plume, plumeAmp, label) {
    var s = rad / F.R;
    ctx.save();
    ctx.beginPath(); ctx.arc(cx, cy, rad + 7, 0, 2 * Math.PI); ctx.strokeStyle = '#0B6FA4'; ctx.lineWidth = 2; ctx.stroke();
    ctx.beginPath(); ctx.arc(cx, cy, rad, 0, 2 * Math.PI); ctx.fillStyle = '#F4F7FB'; ctx.fill(); ctx.strokeStyle = '#4A5568'; ctx.lineWidth = 1.2; ctx.stroke();
    if (plume && plumeAmp > 0) {
      // plume held at the feed point: rotate the solved field so that its feed angle sits at the absolute feed angle
      ctx.save(); ctx.translate(cx, cy); ctx.rotate(-(F.feed_abs - plume.feed_rot)); ctx.globalAlpha = Math.min(1, 0.25 + plumeAmp);
      ctx.drawImage(plume.img, -rad, -rad, 2 * rad, 2 * rad); ctx.restore(); ctx.globalAlpha = 1;
    }
    // tracers
    TR[key].forEach(function (p) {
      if (p.trail.length < 2) return;
      ctx.beginPath();
      p.trail.forEach(function (q, i) { var x = cx + q[0] * s * Math.cos(q[1]), y = cy - q[0] * s * Math.sin(q[1]); if (i) ctx.lineTo(x, y); else ctx.moveTo(x, y); });
      ctx.strokeStyle = 'rgba(11,79,138,0.55)'; ctx.lineWidth = 1.4; ctx.stroke();
    });
    // anchor (arms and bar)
    ctx.translate(cx, cy); ctx.rotate(-ang);
    ctx.fillStyle = 'rgba(45,55,72,0.35)'; ctx.fillRect(-F.arm1 * s, -2.5, 2 * F.arm1 * s, 5);
    ctx.fillStyle = '#2D3748';
    ctx.fillRect(F.arm0 * s, -4, (F.arm1 - F.arm0) * s, 8); ctx.fillRect(-F.arm1 * s, -4, (F.arm1 - F.arm0) * s, 8);
    ctx.beginPath(); ctx.arc(0, 0, Math.max(3, F.rshaft * s), 0, 2 * Math.PI); ctx.fill();
    ctx.restore();
    // feed point
    var fx = cx + F.feed_r * s * Math.cos(F.feed_abs), fy = cy - F.feed_r * s * Math.sin(F.feed_abs);
    ctx.beginPath(); ctx.arc(fx, fy, 5, 0, 2 * Math.PI); ctx.fillStyle = '#E07A3A'; ctx.fill();
    if (label) { ctx.fillStyle = '#0B2A5A'; ctx.font = '600 13px Inter, system-ui, sans-serif'; ctx.textAlign = 'center'; ctx.fillText(label, cx, cy + rad + 24); }
  }

  // ---- side chart ----------------------------------------------------------------------------------------------------------
  var svg = $('gox-chart');
  function el(tag, at, txt) { var e = document.createElementNS(NS, tag); for (var k in at) e.setAttribute(k, at[k]); if (txt != null) e.textContent = txt; svg.appendChild(e); return e; }
  function chart(xs, series, xsel, lims, xlab, ylo, yhi) {
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    svg.setAttribute('viewBox', '0 0 440 250');
    var L = 46, R = 430, T = 14, B = 210;
    var lx0 = Math.log(xs[0]), lx1 = Math.log(xs[xs.length - 1]);
    var X = function (x) { return L + (Math.log(x) - lx0) / (lx1 - lx0) * (R - L); }, Y = function (y) { return B - (y - ylo) / (yhi - ylo) * (B - T); };
    el('rect', { x: L, y: T, width: R - L, height: B - T, fill: 'none', stroke: '#CBD5E0' });
    var ys = (yhi - ylo) > 160 ? 50 : 20;
    for (var yv = Math.ceil(ylo / ys) * ys; yv <= yhi; yv += ys) { el('line', { x1: L, x2: R, y1: Y(yv), y2: Y(yv), stroke: '#EDF2F7' }); el('text', { x: L - 6, y: Y(yv) + 4, 'text-anchor': 'end', class: 'gox-ax' }, yv); }
    [0.5, 1, 2, 5, 10, 20, 60, 120, 240].forEach(function (xv) { if (xv < xs[0] || xv > xs[xs.length - 1]) return; el('line', { x1: X(xv), x2: X(xv), y1: B, y2: B + 4, stroke: '#A0AEC0' }); el('text', { x: X(xv), y: B + 16, 'text-anchor': 'middle', class: 'gox-ax' }, xv < 1 ? xv : xv + ''); });
    el('text', { x: (L + R) / 2, y: B + 32, 'text-anchor': 'middle', class: 'gox-ax' }, xlab);
    el('text', { x: 12, y: (T + B) / 2, transform: 'rotate(-90 12 ' + (T + B) / 2 + ')', 'text-anchor': 'middle', class: 'gox-ax' }, 'Peak temperature (°C)');
    // limit labels: a second label close to the first goes under its line, so the two do not overprint (Dec 24 2026)
    lims.forEach(function (l, i) { el('line', { x1: L, x2: R, y1: Y(l.v), y2: Y(l.v), stroke: l.c, 'stroke-dasharray': '5 4', 'stroke-width': 1.4 });
      var below = i > 0 && Math.abs(Y(l.v) - Y(lims[i - 1].v)) < 16;
      el('text', { x: R - 4, y: below ? Y(l.v) + 13 : Y(l.v) - 5, 'text-anchor': 'end', class: 'gox-lg', fill: l.c }, l.t); });
    series.forEach(function (s) {
      var d = ''; xs.forEach(function (x, i) { var y = Math.max(ylo, Math.min(yhi, s.y[i])); d += (i ? 'L' : 'M') + X(x).toFixed(1) + ' ' + Y(y).toFixed(1); });
      el('path', { d: d, fill: 'none', stroke: s.c, 'stroke-width': s.w || 2.2, 'stroke-dasharray': s.dash || 'none' });
    });
    if (xsel != null) {
      el('line', { x1: X(xsel), x2: X(xsel), y1: T, y2: B, stroke: '#0B2A5A', 'stroke-width': 1 });
      series.forEach(function (s) { var y = interp(xs, s.y, xsel); el('circle', { cx: X(xsel), cy: Y(Math.max(ylo, Math.min(yhi, y))), r: 4.5, fill: '#fff', stroke: s.c, 'stroke-width': 2 }); });
    }
    // legend top right on a white panel: the curves start high on the left, where the old legend sat over them (Dec 24 2026)
    var lw = 196, lx = R - lw - 4, ly = T + 16;
    el('rect', { x: lx - 6, y: T + 4, width: lw + 6, height: series.length * 15 + 8, fill: '#fff', 'fill-opacity': 0.92, stroke: '#E2E8F0' });
    series.forEach(function (s) { el('line', { x1: lx, x2: lx + 20, y1: ly - 4, y2: ly - 4, stroke: s.c, 'stroke-width': 2.4, 'stroke-dasharray': s.dash || 'none' }); el('text', { x: lx + 26, y: ly, class: 'gox-lg' }, s.n); ly += 15; });
  }

  // ---- views ---------------------------------------------------------------------------------------------------------------
  var slider = $('gox-slider'), sl = $('gox-sl-lab'), scen = $('gox-scen');
  function setRead(rows) { $('gox-read').innerHTML = rows.map(function (r) { return '<div><b>' + r[0] + '</b><span' + (r[2] ? ' class="' + r[2] + '"' : '') + '>' + r[1] + '</span></div>'; }).join(''); }
  function feedView(k) {
    var F = D.vessels[k], S = F.scen[state.scen], tf = state.tfeed[k];
    var tm = interp(S.t, S.Tmean, tf), tx = interp(S.t, S.Tmax, tf), ex = tx - tm, gpm = S.charge_g / tf;
    $('gox-h').textContent = F.title;
    chart(S.t, [{ y: S.Tmax, c: '#C2412D', n: 'Hottest cell (mean + c·F)' }, { y: S.Tmean, c: '#0B6FA4', n: 'Mean (batch balance)', dash: '6 4' }], tf,
      [{ v: 55, c: '#C2412D', t: '55 °C' }], 'Feed time of the whole charge (min)', S.ylo, S.yhi);
    var txr = Math.round(tx * 10) / 10, ok = txr < 55;
    setRead([['Feed rate', gpm < 10 ? gpm.toFixed(1) + ' g/min' : Math.round(gpm).toLocaleString('en-CA') + ' g/min'], ['Peak mean', tm.toFixed(1) + ' °C'],
      ['Hot-spot excess', ex < 0.1 ? ex.toFixed(2) + ' K' : ex.toFixed(1) + ' K'], ['Hottest cell (what-if)', txr.toFixed(1) + ' °C ' + (ok ? '(below 55 °C)' : '(at or above 55 °C)'), ok ? 'gox-ok' : 'gox-bad']]);
    // feeds of a few minutes or less are outside the checked range of the split (Section 4.5: it failed at 40 s)
    var shortFeed = tf < 3, nt = S.note + (shortFeed ? ' Outside the checked range: feeds shorter than a few minutes are where the hot-spot split failed in the CFD check (Section 4.5), so this hottest-cell value is not reliable.' : '');
    $('gox-note').textContent = nt; $('gox-note').classList.toggle('gox-warn', shortFeed);
  }
  function quenchView() {
    var Q = D.quench, tp = state.tpour;
    var tm = interp(Q.t, Q.Tmean, tp), tx = interp(Q.t, Q.Tmax, tp);
    $('gox-h').textContent = Q.title;
    chart(Q.t, [{ y: Q.Tmax, c: '#C2412D', n: 'Hottest cell (mean + excess)' }, { y: Q.Tmean, c: '#0B6FA4', n: 'Mean (batch balance)', dash: '6 4' }], tp,
      [{ v: 100, c: '#C2412D', t: '100 °C' }, { v: 90, c: '#0B6FA4', t: '90 °C' }], 'Pour time (min)', 0, Q.yhi);
    var ok = tm <= 90 && tx <= 100;
    setRead([['Pour rate', (Q.m_acid / tp).toFixed(Q.m_acid / tp < 10 ? 1 : 0) + ' kg/min'], ['Peak mean', tm.toFixed(0) + ' °C'], ['Hottest cell', tx.toFixed(0) + ' °C', ok ? 'gox-ok' : 'gox-bad'],
      ['Animation', 'CFD, ' + Q.cfd_pour + ' min pour']]);
    $('gox-note').textContent = Q.note;
  }
  function allView() {
    $('gox-h').textContent = 'What-if shortest feed and pour (not operating limits)';
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    svg.setAttribute('viewBox', '0 0 440 300');
    var rows = D.compare, L = 70, R = 320, top = 8, rowH = 62, mx = 0;
    rows.forEach(function (r) { mx = Math.max(mx, r.feed_h || 0, r.feed_b || 0, r.pour || 0); });
    var lx = function (x) { return L + Math.log(Math.max(x, 0.1) / 0.1) / Math.log(mx * 1.2 / 0.1) * (R - L); };
    rows.forEach(function (r, i) {
      var y = top + i * rowH;
      el('text', { x: L - 8, y: y + 20, 'text-anchor': 'end', class: 'gox-lg' }, r.name);
      [['feed_b', '#7FB2D9'], ['feed_h', '#0B6FA4'], ['pour', '#E07A3A']].forEach(function (b, k) {
        var v = r[b[0]], yy = y + k * 19;
        if (b[0] === 'feed_b' && (v == null || v < 0.05)) { el('text', { x: L + 2, y: yy + 10, class: 'gox-bv' }, 'balance: no limit'); return; }
        if (v == null) return;
        el('rect', { x: L, y: yy, width: Math.max(2, lx(v) - L), height: 14, fill: b[1] });
        el('text', { x: lx(v) + 4, y: yy + 12, class: 'gox-bv' }, fmtMin(v));
      });
    });
    var ly = top + rows.length * rowH + 6;
    [['#7FB2D9', 'Feed, batch balance'], ['#0B6FA4', 'Feed, with hot spot'], ['#E07A3A', 'Pour into water']].forEach(function (b, k) {
      el('rect', { x: L, y: ly + k * 20, width: 12, height: 12, fill: b[0] }); el('text', { x: L + 18, y: ly + k * 20 + 11, class: 'gox-lg' }, b[1]);
    });
    el('text', { x: L, y: ly + 3 * 20 + 12, class: 'gox-ax' }, 'Log scale; ' + D.compare_note);
    setRead([]); $('gox-note').textContent = D.compare_text;
  }

  // ---- controls ------------------------------------------------------------------------------------------------------------
  function syncControls() {
    var v = state.view, q = v === 'quench', all = v === 'all';
    $('gox-ctl').style.display = all ? 'none' : '';
    scen.style.display = (q || all) ? 'none' : '';
    if (q) { var Q = D.quench; slider.min = Math.log(Q.t[0]); slider.max = Math.log(Q.t[Q.t.length - 1]); slider.value = Math.log(state.tpour); sl.textContent = 'Pour time: ' + fmtMin(state.tpour); }
    else if (!all) { var S = D.vessels[v].scen[state.scen]; slider.min = Math.log(S.t[0]); slider.max = Math.log(S.t[S.t.length - 1]); slider.value = Math.log(state.tfeed[v]); sl.textContent = 'Feed time: ' + fmtMin(state.tfeed[v]); }
    Array.prototype.forEach.call(root.querySelectorAll('.gox-tab'), function (b) { b.setAttribute('aria-pressed', b.dataset.v === v ? 'true' : 'false'); });
    Array.prototype.forEach.call(scen.querySelectorAll('button'), function (b) { b.setAttribute('aria-pressed', b.dataset.s === state.scen ? 'true' : 'false'); });
  }
  function render() { var v = state.view; if (v === 'quench') quenchView(); else if (v === 'all') allView(); else feedView(v); syncControls(); }
  function pick(v, byUser) {
    state.view = v; lastSwitch = performance.now(); render();
    if (byUser) { pinned = true; clearTimeout(idleT); if (!reduce) idleT = setTimeout(function () { pinned = false; lastSwitch = performance.now(); }, 60000); }
    if (reduce) frame(performance.now());
  }
  Array.prototype.forEach.call(root.querySelectorAll('.gox-tab'), function (b) { b.addEventListener('click', function () { pick(b.dataset.v, true); }); });
  Array.prototype.forEach.call(scen.querySelectorAll('button'), function (b) { b.addEventListener('click', function () { state.scen = b.dataset.s; pick(state.view, true); }); });
  slider.addEventListener('input', function () {
    var x = Math.exp(+slider.value);
    if (state.view === 'quench') state.tpour = x; else if (state.view !== 'all') state.tfeed[state.view] = x;
    pick(state.view, true);
  });

  // ---- animation -----------------------------------------------------------------------------------------------------------
  ORDER.forEach(function (k) { if (D.vessels[k]) initTracers(k); });
  if (D.quench) initTracers('quench');
  var PL = {};
  ORDER.forEach(function (k) { var F = D.vessels[k]; if (F && F.plume) PL[k] = { img: polarImage(k, F.rc, F.nt, F.plume, 1, F.R), feed_rot: F.plume_feed_rot }; });
  var QI = D.quench ? D.quench.frames.map(function (fr, i) { return polarImage('q' + i, D.quench.rc, D.quench.nt, fr, 1, D.quench.R); }) : [];
  var last = performance.now();
  function frame(now) {
    raf = null;
    var dt = Math.min(0.05, (now - last) / 1000); last = now;
    if (!pinned && !reduce && now - lastSwitch > 9000) { var i = ORDER.indexOf(state.view); state.view = ORDER[(i + 1) % ORDER.length]; lastSwitch = now; render(); }
    ctx.clearRect(0, 0, W, H);
    var tt = (now - t0) / 1000, v = state.view;
    if (v === 'all') {
      var ks = ORDER.filter(function (k) { return D.vessels[k]; }), n = ks.length, cw = W / n;
      ks.forEach(function (k, i) {
        var F = D.vessels[k], ang = reduce ? 0 : tt * F.omega_draw;
        if (!reduce) stepTracers(k, dt, ang);
        drawVessel(F, k, cw * (i + 0.5), H * 0.45, Math.min(cw * 0.40, H * 0.30) * F.scale_all, ang, PL[k], 0.6, F.short);
      });
    } else if (v === 'quench') {
      var Q = D.quench, ang = reduce ? 0 : tt * Q.omega_draw, cyc = reduce ? 0.6 : (tt % Q.loop_s) / Q.loop_s, fi = Math.min(QI.length - 1, Math.floor(cyc * QI.length));
      if (!reduce) stepTracers('quench', dt, ang);
      drawVessel(Q, 'quench', W / 2, H / 2 - 6, Math.min(W, H) * 0.40, ang, { img: QI[fi], feed_rot: Q.frame_feed_rot[fi] }, 0.9, null);
      ctx.fillStyle = '#0B2A5A'; ctx.font = '12px Inter, system-ui, sans-serif'; ctx.textAlign = 'left';
      ctx.fillText('t = ' + Q.frame_t[fi].toFixed(0) + ' s of a ' + (Q.cfd_pour * 60).toFixed(0) + ' s pour', 10, 18);
    } else {
      var F = D.vessels[v], ang = reduce ? 0 : tt * F.omega_draw;
      if (!reduce) stepTracers(v, dt, ang);
      var S = F.scen[state.scen], tf = state.tfeed[v], ex = interp(S.t, S.Tmax, tf) - interp(S.t, S.Tmean, tf);
      drawVessel(F, v, W / 2, H / 2 - 6, Math.min(W, H) * 0.40, ang, PL[v], Math.min(1, ex / F.plume_full_K), null);
      ctx.fillStyle = '#4A5568'; ctx.font = '12px Inter, system-ui, sans-serif'; ctx.textAlign = 'left';
      ctx.fillText('Anchor ' + F.rpm + ' rpm, drawn ' + D.slow + '× slower', 10, 18);
    }
    if (!reduce && visible) raf = requestAnimationFrame(frame);
  }
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { visible = es[0].isIntersecting; if (visible && !reduce && !raf) { last = performance.now(); raf = requestAnimationFrame(function (n) { raf = null; frame(n); }); } else if (!visible && raf) { cancelAnimationFrame(raf); raf = null; } }).observe(root);
  }
  render();
  frame(performance.now());
})();
