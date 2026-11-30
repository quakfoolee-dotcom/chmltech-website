/* CFD series Part 5: "Can you trust it?" figure. Shows solved OpenFOAM results for the 1.5 in. sch 40 line of the
   equipment sizing series next to the hand calculations. Data: assets/data/cfd/part5/straight.json and bend.json,
   written by content/cfd/part5/post.py from the runs in content/cfd/part5/run/. Nothing here is solved in the browser:
   between the four solved flows the CFD values are interpolated (power law for the pressure drop, linear for the profile). */
(function () {
  'use strict';
  var fig = document.getElementById('cfd5');
  if (!fig) return;
  var $ = function (id) { return document.getElementById(id); };
  var stage = fig.querySelector('.cfd5-stage'), cv = stage.querySelector('canvas'), ctx = cv.getContext('2d');
  var svg = $('cfd5-svg'), inFlow = $('cfd5-flow'), flowW = $('cfd5-flow-w');
  var btns = Array.prototype.slice.call(fig.querySelectorAll('[data-case]'));
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var SRC = fig.getAttribute('data-src') || '../assets/data/cfd/part5/';
  var ST = null, BD = null, mode = 'turb', W = 0, H = 0, DPR = 1, parts = [], bendParts = [], fieldImg = null, visible = true;
  var VMAX = 3.5;            /* colour scale, m/s */
  var RHO = 850, Q_RATED = 6250 / 850 * 1.1, EPS = 0.045e-3;

  function fmt(x, n) { return x.toLocaleString('en-CA', { minimumFractionDigits: n, maximumFractionDigits: n }); }
  function pct(x, n) { n = n == null ? 1 : n; var s = fmt(Math.abs(x), n); return (x > 0.00001 ? '+' : x < -0.00001 ? '−' : '') + s + '%'; }
  function reStr(re) { return (re >= 10000 ? Math.round(re / 100) * 100 : Math.round(re / 10) * 10).toLocaleString('en-CA'); }
  function colebrook(re, eps, d) { var f = 0.02; for (var i = 0; i < 60; i++) { var x = -2 * Math.log(eps / (3.7 * d) + 2.51 / (re * Math.sqrt(f))) / Math.LN10; f = 1 / (x * x); } return f; }
  var STOPS = [[40, 70, 200], [40, 190, 230], [90, 210, 110], [250, 210, 60], [240, 70, 50]];
  function cmap(t) {
    t = Math.max(0, Math.min(1, t)) * (STOPS.length - 1); var i = Math.min(STOPS.length - 2, Math.floor(t)), u = t - i, a = STOPS[i], b = STOPS[i + 1];
    return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u];
  }
  function rgb(c, al) { return 'rgba(' + (c[0] | 0) + ',' + (c[1] | 0) + ',' + (c[2] | 0) + ',' + (al == null ? 1 : al) + ')'; }

  /* ---------------- current straight-pipe case (solved or interpolated) ---------------- */
  var CUR = null;
  function profAt(prof, r) {      /* prof: [[r/R, u/ub], ...] ascending r */
    r = Math.abs(r);
    if (r <= prof[0][0]) return prof[0][1];
    for (var i = 1; i < prof.length; i++) if (r <= prof[i][0]) { var a = prof[i - 1], b = prof[i], t = (r - a[0]) / (b[0] - a[0]); return a[1] + (b[1] - a[1]) * t; }
    var l = prof[prof.length - 1]; return l[1] * Math.max(0, (1 - r) / Math.max(1e-6, 1 - l[0]));   /* last cell to the wall: linear to zero */
  }
  function turbCase(p) {
    var T = ST.turb, fr = p / 100, lo = T[0], hi = T[T.length - 1];
    for (var i = 0; i < T.length - 1; i++) if (fr >= T[i].frac - 1e-9 && fr <= T[i + 1].frac + 1e-9) { lo = T[i]; hi = T[i + 1]; break; }
    var t = hi.frac === lo.frac ? 0 : (fr - lo.frac) / (hi.frac - lo.frac), solved = null;
    T.forEach(function (c) { if (Math.abs(c.frac - fr) < 0.0049) solved = c; });
    var U = ST.turb[2].U * fr, re = ST.turb[2].re * fr, m = Math.log(hi.dp100 / lo.dp100) / Math.log(hi.frac / lo.frac);
    var dp = solved ? solved.dp100 : lo.dp100 * Math.pow(fr / lo.frac, m);
    var hf = colebrook(re, EPS, ST.D), hdp = hf * 100 / ST.D * RHO * U * U / 2 / 1000;
    var prof = lo.profile.map(function (q, k) { return [q[0], q[1] + (hi.profile[k][1] - q[1]) * t]; });
    if (solved) prof = solved.profile;
    return { kind: 'turb', U: U, re: re, dp: dp, hdp: hdp, hf: hf, f: 2 * dp * 1000 / RHO / 100 * ST.D / (U * U), prof: prof, solved: !!solved,
             yplus: solved ? solved.yplus : lo.yplus + (hi.yplus - lo.yplus) * t, mass: 0, q: Q_RATED * fr, p: p };
  }
  function lamCase() {
    var L = ST.lam;
    return { kind: 'lam', U: L.U, re: L.re, dp: L.dp100, hdp: L.exact_G * RHO * 100 / 1000, prof: L.profile, solved: true, umax: L.umax_ratio, mass: L.mass_err_pct, q: Q_RATED };
  }

  /* ---------------- sizing ---------------- */
  function resize() {
    var r = stage.getBoundingClientRect(); DPR = Math.min(2, window.devicePixelRatio || 1);
    W = Math.max(10, r.width); H = Math.max(10, r.height);
    cv.width = Math.round(W * DPR); cv.height = Math.round(H * DPR); ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    seedParts(); if (BD) { buildField(); draw(0); }
  }
  function draw(dt) { if (!ST || !BD || !CUR) return; if (mode === 'bend') drawBend(dt); else if (mode === 'all') drawAll(); else drawStraight(dt); }
  function pipeBox() {
    var mob = W < 560, Rp = mob ? Math.min(H * 0.28, W * 0.3) : Math.min(H * 0.3, W * 0.2);
    return { x0: W * 0.05, x1: W * 0.95, cy: H * (mob ? 0.5 : 0.53), Rp: Rp };
  }
  function seedParts() {
    parts = []; for (var i = 0; i < 150; i++) parts.push({ x: Math.random(), r: (Math.random() * 2 - 1) * 0.97, l: 0.4 + Math.random() * 0.6 });
    bendParts = []; for (var j = 0; j < 170; j++) bendParts.push({ s: -3 + Math.random() * 15.3, a: (Math.random() * 2 - 1) * 0.92 });
  }

  /* ---------------- straight pipe view ---------------- */
  function drawStraight(dt) {
    var c = CUR, B = pipeBox(), x0 = B.x0, x1 = B.x1, cy = B.cy, Rp = B.Rp, wall = Math.max(5, Rp * 0.09);
    ctx.clearRect(0, 0, W, H);
    /* colour field */
    for (var y = Math.floor(cy - Rp); y <= Math.ceil(cy + Rp); y++) {
      var rr = (y + 0.5 - cy) / Rp; if (Math.abs(rr) > 1) continue;
      ctx.fillStyle = rgb(cmap(profAt(c.prof, rr) * c.U / VMAX)); ctx.fillRect(x0, y, x1 - x0, 1.2);
    }
    /* wall */
    ctx.fillStyle = '#7E8FA6'; ctx.fillRect(x0, cy - Rp - wall, x1 - x0, wall); ctx.fillRect(x0, cy + Rp, x1 - x0, wall);
    ctx.fillStyle = 'rgba(255,255,255,.22)'; ctx.fillRect(x0, cy - Rp - wall, x1 - x0, 1.5); ctx.fillRect(x0, cy + Rp + wall - 1.5, x1 - x0, 1.5);
    /* streaks carried at the solved speed (slowed down) */
    var k = (x1 - x0) * 0.055;   /* px per second per m/s */
    ctx.lineCap = 'round';
    parts.forEach(function (p) {
      var u = profAt(c.prof, p.r) * c.U;
      if (!reduce) p.x += u * k * dt / (x1 - x0);
      if (p.x > 1) { p.x -= 1; p.r = (Math.random() * 2 - 1) * 0.97; }
      var X = x0 + p.x * (x1 - x0), Y = cy + p.r * Rp, len = Math.max(2, u * k * 0.18);
      ctx.strokeStyle = 'rgba(255,255,255,' + (0.35 + 0.45 * p.l) + ')'; ctx.lineWidth = 1.6;
      ctx.beginPath(); ctx.moveTo(Math.max(x0, X - len), Y); ctx.lineTo(X, Y); ctx.stroke();
    });
    /* velocity profiles at one station: CFD (solid) and hand calculation (dashed) */
    var xs = x0 + (x1 - x0) * 0.62, Lp = (x1 - x0) * 0.2, n = 1 / Math.sqrt(c.hf || 0.02);
    function hand(r) { r = Math.abs(r); return c.kind === 'lam' ? 2 * (1 - r * r) : (n + 1) * (2 * n + 1) / (2 * n * n) * Math.pow(Math.max(0, 1 - r), 1 / n); }
    ctx.strokeStyle = 'rgba(255,255,255,.55)'; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(xs, cy - Rp); ctx.lineTo(xs, cy + Rp); ctx.stroke();
    function curve(fn, dash, col) {
      ctx.setLineDash(dash); ctx.strokeStyle = col; ctx.lineWidth = 2.2; ctx.beginPath();
      for (var i = 0; i <= 80; i++) { var r = -1 + 2 * i / 80, X = xs + fn(r) * c.U / VMAX * Lp * 1.6, Y = cy + r * Rp; if (i) ctx.lineTo(X, Y); else ctx.moveTo(X, Y); }
      ctx.stroke(); ctx.setLineDash([]);
    }
    curve(hand, [6, 5], '#FAD23C'); curve(function (r) { return profAt(c.prof, r); }, [], '#FFFFFF');
    /* labels */
    ctx.font = '600 13px Inter, system-ui, sans-serif'; ctx.fillStyle = '#E6EEF8'; ctx.textAlign = 'left';
    var mobT = W < 560;
    var t1 = c.kind === 'lam' ? (mobT ? 'Laminar · 60 mPa·s oil' : 'Straight pipe · 60 mPa·s oil · laminar') : (mobT ? 'Turbulent · k-epsilon' : 'Straight pipe · design liquid · turbulent, k-epsilon');
    ctx.fillText(t1, 14, 22);
    ctx.font = '12px Inter, system-ui, sans-serif'; ctx.fillStyle = '#9FB2CC';
    ctx.fillText((mobT ? '' : '1½-in. sch 40, bore 40.9 mm · ') + fmt(c.q, 2) + ' m³/h · mean speed ' + fmt(c.U, 2) + ' m/s', 14, 40);
    ctx.textAlign = 'center'; ctx.fillStyle = '#DCE7F5';
    ctx.fillText('Velocity profile', xs, cy + Rp + wall + 18);
    ctx.textAlign = 'left'; ctx.fillStyle = '#9FB2CC';
    ctx.fillText('Flow →', x0, cy + Rp + wall + 18);
  }

  /* ---------------- bend view ---------------- */
  var BV = null;   /* mapping for the bend: world (x, y in bores) -> screen (X = y, Y = x) */
  function bendMap() {
    var F = BD.field, ex = F.y1 - F.y0, ey = F.x1 - F.x0, mob = W < 560;
    var sc = Math.min((W - 28) / ex, H * (mob ? 0.5 : 0.78) / ey), ox = 14 - F.y0 * sc, oy = (mob ? 56 : 44) - F.x0 * sc;
    return { sc: sc, X: function (x, y) { return ox + y * sc; }, Y: function (x, y) { return oy + x * sc; } };
  }
  function buildField() {
    BV = bendMap(); var F = BD.field, cnv = document.createElement('canvas'); cnv.width = F.ny; cnv.height = F.nx;
    var g = cnv.getContext('2d'), img = g.createImageData(F.ny, F.nx);
    for (var iy = 0; iy < F.ny; iy++) for (var ix = 0; ix < F.nx; ix++) {
      var v = F.v[iy * F.nx + ix], o = (ix * F.ny + iy) * 4;
      if (v < 0) { img.data[o + 3] = 0; continue; }
      var col = cmap(v * BD.U / VMAX); img.data[o] = col[0]; img.data[o + 1] = col[1]; img.data[o + 2] = col[2]; img.data[o + 3] = 255;
    }
    g.putImageData(img, 0, 0); fieldImg = cnv;
  }
  function fieldAt(x, y) {
    var F = BD.field, ix = Math.round((x - F.x0) / (F.x1 - F.x0) * (F.nx - 1)), iy = Math.round((y - F.y0) / (F.y1 - F.y0) * (F.ny - 1));
    if (ix < 0 || iy < 0 || ix >= F.nx || iy >= F.ny) return -1; return F.v[iy * F.nx + ix];
  }
  function bendFrame(s) {   /* s in bores along the centreline; returns centre and the normal towards the bend centre */
    var Rb = BD.Rb / BD.D, Lb = BD.Lbend_D;
    if (s < 0) return { x: s, y: 0, nx: 0, ny: 1, rad: 0 };
    if (s <= Lb) { var t = s / Rb; return { x: Rb * Math.sin(t), y: Rb * (1 - Math.cos(t)), nx: -Math.sin(t), ny: Math.cos(t), rad: Rb }; }
    return { x: Rb, y: Rb + (s - Lb), nx: -1, ny: 0, rad: 0 };
  }
  function drawBend(dt) {
    ctx.clearRect(0, 0, W, H);
    var M = BV, F = BD.field, R = 0.5;
    /* solved speed on the mid-plane */
    ctx.imageSmoothingEnabled = true;
    ctx.drawImage(fieldImg, M.X(F.x0, F.y0), M.Y(F.x0, F.y0), (F.y1 - F.y0) * M.sc, (F.x1 - F.x0) * M.sc);
    /* streaks along lines parallel to the wall, at the solved speed */
    var Rb = BD.Rb / BD.D, Lb = BD.Lbend_D, k = 0.9;   /* bores per second per (u/U) */
    ctx.lineCap = 'round';
    bendParts.forEach(function (p) {
      var f = bendFrame(p.s), x = f.x + p.a * R * f.nx, y = f.y + p.a * R * f.ny, u = Math.max(0, fieldAt(x, y));
      var geo = f.rad ? f.rad / (f.rad - p.a * R) : 1;
      if (!reduce) p.s += u * k * dt * geo;
      if (p.s > Lb + 12) { p.s = -3 - Math.random() * 0.3; p.a = (Math.random() * 2 - 1) * 0.92; }
      var f2 = bendFrame(p.s - Math.max(0.05, u * 0.22) * geo), x2 = f2.x + p.a * R * f2.nx, y2 = f2.y + p.a * R * f2.ny;
      if (p.s < -2.95) return;
      ctx.strokeStyle = 'rgba(255,255,255,.75)'; ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.moveTo(M.X(x2, y2), M.Y(x2, y2)); ctx.lineTo(M.X(x, y), M.Y(x, y)); ctx.stroke();
    });
    /* walls */
    ctx.strokeStyle = '#9FB0C6'; ctx.lineWidth = 2.5; ctx.beginPath();
    [-1, 1].forEach(function (sg) {
      for (var i = 0; i <= 120; i++) {
        var s = -3 + (Lb + 15) * i / 120, f = bendFrame(s), x = f.x + sg * R * f.nx, y = f.y + sg * R * f.ny;
        if (i) ctx.lineTo(M.X(x, y), M.Y(x, y)); else ctx.moveTo(M.X(x, y), M.Y(x, y));
      }
    });
    ctx.stroke();
    /* section marks and cross-sections */
    var mob = W < 560, cr = mob ? Math.min(W * 0.15, H * 0.17) : Math.min(M.sc * 1.25, H * 0.2), base = M.X(0, Rb + 3.2), cyc = M.Y(0, 0) - M.sc * 0.2;
    if (mob) { var topS = M.Y(Rb + 0.5, 0) + M.sc * 0.5 + 24; cr = Math.max(30, Math.min(W * 0.15, (H - topS - 28) / 2)); cyc = topS + cr; base = W * 0.18; }
    var secs = [{ s: Lb, d: BD.sec_exit, t: 'At the bend exit' }, { s: Lb + 5, d: BD.sec_5d, t: '5 bores downstream' }];
    ctx.font = '12px Inter, system-ui, sans-serif';
    secs.forEach(function (sc, i) {
      var f = bendFrame(sc.s);
      ctx.strokeStyle = 'rgba(255,255,255,.9)'; ctx.lineWidth = 1.5; ctx.setLineDash([4, 3]);
      ctx.beginPath(); ctx.moveTo(M.X(f.x + R * 1.25, f.y), M.Y(f.x + R * 1.25, f.y)); ctx.lineTo(M.X(f.x - R * 1.25, f.y), M.Y(f.x - R * 1.25, f.y)); ctx.stroke(); ctx.setLineDash([]);
      ctx.fillStyle = '#E6EEF8'; ctx.textAlign = 'center'; ctx.fillText(i ? 'B' : 'A', M.X(f.x + R * 1.25, f.y), M.Y(f.x + R * 1.25, f.y) + 14);
      var cx = mob ? W * (0.27 + 0.46 * i) : base + i * (cr * 2 + 60), cyy = mob ? cyc : cyc - cr;
      drawSection(sc.d, cx, cyy, cr);
      ctx.fillStyle = '#DCE7F5'; ctx.textAlign = 'center'; ctx.fillText((i ? 'B · ' : 'A · ') + sc.t, cx, cyy + cr + 17);
    });
    ctx.font = '600 13px Inter, system-ui, sans-serif'; ctx.fillStyle = '#E6EEF8'; ctx.textAlign = 'left';
    ctx.fillText(mob ? '90° bend · k-epsilon' : '90° long-radius bend · k-epsilon · ' + BD.cells.toLocaleString('en-CA') + ' cells', 14, 22);
    ctx.font = '12px Inter, system-ui, sans-serif'; ctx.fillStyle = '#9FB2CC';
    if (!mob) ctx.fillText('Colour: solved speed on the mid-plane · arrows in A and B: secondary flow', 14, 40);
  }
  function drawSection(d, cx, cy, r) {
    var n = d.a.length, mx = 0.001, i;
    for (i = 0; i < n; i++) mx = Math.max(mx, Math.hypot(d.ua[i], d.uc[i]));
    for (i = 0; i < n; i++) {      /* 'a' (towards the bend centre) points up the screen, 'c' to the right */
      var X = cx + d.c[i] * r, Y = cy - d.a[i] * r;
      ctx.fillStyle = rgb(cmap(d.ut[i] * BD.U / VMAX)); ctx.fillRect(X - r * 0.055, Y - r * 0.055, r * 0.11, r * 0.11);
    }
    ctx.strokeStyle = '#9FB0C6'; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.stroke();
    ctx.fillStyle = '#9FB2CC'; ctx.textAlign = 'center'; ctx.font = '11px Inter, system-ui, sans-serif';
    ctx.fillText('inner wall', cx, cy - r - 6);
    var G = 7, bins = {};          /* average the in-plane velocity on a 7 x 7 grid so the arrows stay readable */
    for (i = 0; i < n; i++) {
      var gi = Math.min(G - 1, Math.floor((d.c[i] + 1) / 2 * G)), gj = Math.min(G - 1, Math.floor((d.a[i] + 1) / 2 * G)), key = gi + ',' + gj;
      var q = bins[key] || (bins[key] = { c: 0, a: 0, uc: 0, ua: 0, n: 0 }); q.c += d.c[i]; q.a += d.a[i]; q.uc += d.uc[i]; q.ua += d.ua[i]; q.n++;
    }
    var bm = 0.001; Object.keys(bins).forEach(function (k) { var q = bins[k]; bm = Math.max(bm, Math.hypot(q.uc, q.ua) / q.n); });
    Object.keys(bins).forEach(function (k) {
      var q = bins[k], c0 = q.c / q.n, a0 = q.a / q.n, vx = q.uc / q.n / bm, vy = -q.ua / q.n / bm, L = Math.hypot(vx, vy);
      if (L < 0.15 || Math.hypot(c0, a0) > 0.9) return;
      var x0 = cx + c0 * r - vx * r * 0.12, y0 = cy - a0 * r - vy * r * 0.12;
      arrow(x0, y0, x0 + vx * r * 0.24, y0 + vy * r * 0.24);
    });
  }
  function arrow(x0, y0, x1, y1) {   /* the shaft ends at the midpoint of the head's flat base */
    var a = Math.atan2(y1 - y0, x1 - x0), h = 5, w = 3, bx = x1 - h * Math.cos(a), by = y1 - h * Math.sin(a);
    ctx.strokeStyle = 'rgba(255,255,255,.92)'; ctx.fillStyle = 'rgba(255,255,255,.92)'; ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(bx, by); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(bx - w * Math.sin(a), by + w * Math.cos(a)); ctx.lineTo(bx + w * Math.sin(a), by - w * Math.cos(a)); ctx.closePath(); ctx.fill();
  }

  /* ---------------- compare all ---------------- */
  var SHORT = { lam: 'Laminar vs exact', sst: 'Smooth wall, SST vs Colebrook', smooth: 'Smooth wall, k-epsilon vs Colebrook', rough: 'Rough wall, k-epsilon vs Colebrook',
                ito: 'Bend vs Ito (1960)', ren: 'Bend vs Rennels & Hudson', crane: 'Bend vs Crane TP-410' };
  function drawAll() {
    ctx.clearRect(0, 0, W, H);
    var C = ST.checks, mob = W < 560, top = mob ? 40 : 58, bot = mob ? 26 : 40, rowH = Math.min(38, (H - top - bot) / C.length), lab = mob ? 0 : Math.min(330, W * 0.38);
    var gx0 = mob ? 30 : lab + 24, gx1 = W - (mob ? 30 : 24), lim = 20, X = function (v) { return gx0 + (Math.max(-lim, Math.min(lim, v)) + lim) / (2 * lim) * (gx1 - gx0); };
    ctx.font = '600 13px Inter, system-ui, sans-serif'; ctx.fillStyle = '#E6EEF8'; ctx.textAlign = 'left';
    ctx.fillText(mob ? 'CFD against each check' : 'How far each CFD result is from its check', 14, 22);
    if (!mob) { ctx.font = '12px Inter, system-ui, sans-serif'; ctx.fillStyle = '#9FB2CC'; ctx.fillText('Bands: within 1%, within 5%, within 20%', 14, 40); }
    var y0 = top, y1 = top + rowH * C.length;
    [[20, 'rgba(255,255,255,.04)'], [5, 'rgba(141,198,63,.10)'], [1, 'rgba(141,198,63,.22)']].forEach(function (b) { ctx.fillStyle = b[1]; ctx.fillRect(X(-b[0]), y0, X(b[0]) - X(-b[0]), y1 - y0); });
    ctx.strokeStyle = 'rgba(255,255,255,.6)'; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(X(0), y0 - 4); ctx.lineTo(X(0), y1 + 4); ctx.stroke();
    ctx.fillStyle = '#9FB2CC'; ctx.textAlign = 'center'; ctx.font = (mob ? '11px' : '12px') + ' Inter, system-ui, sans-serif';
    [-20, -10, -5, 0, 5, 10, 20].forEach(function (v) { if (mob && (v === -5 || v === 5)) return; ctx.fillText((v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v) + '%', X(v), y1 + 16); });
    C.forEach(function (c, i) {
      var yc = y0 + rowH * (i + 0.5), bh = mob ? 8 : Math.min(14, rowH * 0.36), by = mob ? yc + 6 : yc, good = Math.abs(c.d) <= 5;
      ctx.fillStyle = good ? '#8DC63F' : Math.abs(c.d) <= 10 ? '#FAD23C' : '#FF7A5C';
      var xa = X(Math.min(0, c.d)), xb = X(Math.max(0, c.d)); ctx.fillRect(xa, by - bh / 2, Math.max(2, xb - xa), bh);
      ctx.textAlign = 'left'; ctx.fillStyle = '#fff'; ctx.font = '600 ' + (mob ? 11 : 12) + 'px Inter, system-ui, sans-serif';
      ctx.fillText(pct(c.d, 1), c.d < 0 ? X(0) + 5 : xb + 5, by + 4);
      ctx.font = (mob ? 11 : 12) + 'px Inter, system-ui, sans-serif'; ctx.fillStyle = '#DCE7F5';
      if (mob) { ctx.textAlign = 'left'; ctx.fillText(SHORT[c.k] || c.label, 14, by - bh / 2 - 3); }
      else { ctx.textAlign = 'right'; ctx.fillText(c.label, lab + 12, yc + 4); }
    });
  }

  /* ---------------- chart ---------------- */
  var NS = 'http://www.w3.org/2000/svg';
  function el(n, a, txt) { var e = document.createElementNS(NS, n); for (var k in a) e.setAttribute(k, a[k]); if (txt != null) e.textContent = txt; svg.appendChild(e); return e; }
  function chart() {
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var x0 = 44, x1 = 300, y0 = 22, y1 = 168;
    function axes(xl, yl) {
      el('line', { x1: x0, y1: y1, x2: x1, y2: y1, stroke: '#5E7AA6' }); el('line', { x1: x0, y1: y0, x2: x0, y2: y1, stroke: '#5E7AA6' });
      el('text', { x: (x0 + x1) / 2, y: 195, 'text-anchor': 'middle' }, xl); el('text', { x: 4, y: 12 }, yl);
    }
    if (mode === 'lam' || mode === 'turb') {
      var c = CUR, top = Math.max(c.dp, c.hdp) * 1.12, Y = function (v) { return y1 - v / top * (y1 - y0); }, X = function (m) { return x0 + m / 100 * (x1 - x0); };
      axes('Distance along the pipe, m', 'Pressure lost from the start, kPa');
      [0, 50, 100].forEach(function (m) { el('text', { x: X(m), y: y1 + 13, 'text-anchor': 'middle' }, String(m)); });
      [0, 0.5, 1].forEach(function (q) { var v = top / 1.12 * q; el('text', { x: x0 - 5, y: Y(v) + 3, 'text-anchor': 'end' }, fmt(v, 0)); el('line', { x1: x0, y1: Y(v), x2: x1, y2: Y(v), stroke: 'rgba(255,255,255,.08)' }); });
      el('line', { x1: X(0), y1: Y(0), x2: X(100), y2: Y(c.hdp), stroke: '#FAD23C', 'stroke-width': 2, 'stroke-dasharray': '6 5' });
      el('line', { x1: X(0), y1: Y(0), x2: X(100), y2: Y(c.dp), stroke: '#fff', 'stroke-width': 2.2 });
      el('line', { x1: x0 + 10, y1: y0 + 4, x2: x0 + 26, y2: y0 + 4, stroke: '#fff', 'stroke-width': 2.2 });
      el('text', { x: x0 + 31, y: y0 + 7, fill: '#fff' }, 'CFD ' + fmt(c.dp, 1) + ' kPa');
      el('line', { x1: x0 + 10, y1: y0 + 18, x2: x0 + 26, y2: y0 + 18, stroke: '#FAD23C', 'stroke-width': 2, 'stroke-dasharray': '4 3' });
      el('text', { x: x0 + 31, y: y0 + 21, fill: '#FAD23C' }, (c.kind === 'lam' ? 'Hagen–Poiseuille ' : 'Colebrook ') + fmt(c.hdp, 1) + ' kPa');
    } else if (mode === 'bend') {
      var s = BD.s_D, p = BD.p_kpa, h = BD.hand_kpa, lo = -10, hi = 80, idx = [], i;
      for (i = 0; i < s.length; i++) if (s[i] >= lo && s[i] <= hi) idx.push(i);
      var pmin = Infinity, pmax = -Infinity; idx.forEach(function (k) { pmin = Math.min(pmin, p[k], h[k]); pmax = Math.max(pmax, p[k], h[k]); });
      var pad = (pmax - pmin) * 0.08, Yb = function (v) { return y1 - (v - pmin + pad) / (pmax - pmin + 2 * pad) * (y1 - y0); }, Xb = function (v) { return x0 + (v - lo) / (hi - lo) * (x1 - x0); };
      el('rect', { x: Xb(0), y: y0, width: Xb(BD.Lbend_D) - Xb(0), height: y1 - y0, fill: 'rgba(141,198,63,.18)' });
      el('text', { x: Xb(BD.Lbend_D) + 3, y: y0 + 10, fill: '#8DC63F' }, 'bend');
      axes('Distance along the centreline, bores', 'Pressure above the outlet, kPa');
      [0, 20, 40, 60, 80].forEach(function (v) { el('text', { x: Xb(v), y: y1 + 13, 'text-anchor': 'middle' }, String(v)); });
      [pmin, (pmin + pmax) / 2, pmax].forEach(function (v) { el('text', { x: x0 - 5, y: Yb(v) + 3, 'text-anchor': 'end' }, fmt(v, 1)); });
      var dh = '', dc = ''; idx.forEach(function (k, j) { dh += (j ? 'L' : 'M') + Xb(s[k]).toFixed(1) + ',' + Yb(h[k]).toFixed(1); dc += (j ? 'L' : 'M') + Xb(s[k]).toFixed(1) + ',' + Yb(p[k]).toFixed(1); });
      el('path', { d: dh, fill: 'none', stroke: '#FAD23C', 'stroke-width': 2, 'stroke-dasharray': '6 5' });
      el('path', { d: dc, fill: 'none', stroke: '#fff', 'stroke-width': 2.2 });
      el('text', { x: x1, y: y0 + 4, 'text-anchor': 'end', fill: '#fff' }, 'CFD, section average');
      el('text', { x: x1, y: y0 + 17, 'text-anchor': 'end', fill: '#FAD23C' }, 'Colebrook + Rennels K');
    } else {
      var S = ST.sst_series, Xa = function (v) { return x0 + (Math.log(v) / Math.LN10 + 2) / 3 * (x1 - x0); }, Ya = function (v) { return y1 - (v + 8) / 13 * (y1 - y0); };
      axes('First-cell y+ (log scale)', 'Wall-resolved SST vs Colebrook, %');
      [0.01, 0.1, 1, 10].forEach(function (v) { el('text', { x: Xa(v), y: y1 + 13, 'text-anchor': 'middle' }, String(v)); });
      [-5, 0, 5].forEach(function (v) { el('text', { x: x0 - 5, y: Ya(v) + 3, 'text-anchor': 'end' }, (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v)); el('line', { x1: x0, y1: Ya(v), x2: x1, y2: Ya(v), stroke: v ? 'rgba(255,255,255,.08)' : 'rgba(255,255,255,.4)' }); });
      el('rect', { x: Xa(0.01), y: y0, width: Xa(1) - Xa(0.01), height: y1 - y0, fill: 'rgba(141,198,63,.12)' });
      var d = ''; S.forEach(function (q, j) { d += (j ? 'L' : 'M') + Xa(q.yplus).toFixed(1) + ',' + Ya(q.diff_pct).toFixed(1); });
      el('path', { d: d, fill: 'none', stroke: '#fff', 'stroke-width': 1.5 });
      S.forEach(function (q, k) { el('circle', { cx: Xa(q.yplus), cy: Ya(q.diff_pct), r: 3.5, fill: '#fff' }); var lab = q.yplus > 0.5 || q.diff_pct < 0 ? [7, 4, 'start'] : q.yplus < 0.06 ? [-7, 4, 'end'] : q.diff_pct < 1 ? [0, 16, 'middle'] : [0, -8, 'middle'];
        el('text', { x: Xa(q.yplus) + lab[0], y: Ya(q.diff_pct) + lab[1], fill: '#fff', 'text-anchor': lab[2] }, pct(q.diff_pct, 1)); });
      el('text', { x: Xa(0.01) + 4, y: y0 + 10, fill: '#8DC63F' }, 'y+ below 1');
    }
  }

  /* ---------------- text and cells ---------------- */
  function set(k, l, v) { $('cfd5-k' + k).textContent = l; $('cfd5-v' + k).textContent = v; }
  function update() {
    btns.forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-case') === mode)); });
    flowW.classList.toggle('is-off', mode !== 'turb'); inFlow.disabled = mode !== 'turb';
    var chip = $('cfd5-chip'), say = $('cfd5-say'); chip.classList.remove('is-interp');
    if (mode === 'lam' || mode === 'turb') {
      CUR = mode === 'lam' ? lamCase() : turbCase(parseFloat(inFlow.value));
      var d = (CUR.dp / CUR.hdp - 1) * 100;
      set(1, 'CFD, kPa per 100 m', fmt(CUR.dp, 1)); set(2, mode === 'lam' ? 'Hagen–Poiseuille' : 'Colebrook, 0.045 mm', fmt(CUR.hdp, 1));
      set(3, 'Difference', pct(d, mode === 'lam' ? 2 : 1)); set(4, 'Reynolds number', reStr(CUR.re));
      if (mode === 'lam') set(5, 'Peak / mean speed', fmt(CUR.umax, 3) + ' (exact 2)'); else set(5, 'First-cell y+', fmt(CUR.yplus, 0));
      set(6, 'Mean speed (set)', fmt(CUR.U, 2) + ' m/s');
      chip.textContent = CUR.solved ? 'Solved' : 'Interpolated'; chip.classList.toggle('is-interp', !CUR.solved);
      $('cfd5-flow-o').textContent = fmt(CUR.q, 2) + ' m³/h · ' + Math.round(mode === 'turb' ? CUR.p : 100) + '% of rated';
      say.textContent = mode === 'lam'
        ? 'Laminar check: a 60 mPa·s oil at the rated flow (Re ' + reStr(CUR.re) + ') has an exact answer. The CFD loses ' + fmt(CUR.dp, 1) + ' kPa per 100 m against ' + fmt(CUR.hdp, 1) + ' from Hagen–Poiseuille, ' + pct(d, 2) + ', and the centre moves at ' + fmt(CUR.umax, 3) + ' times the mean speed. The solver solves the equations right.'
        : (CUR.solved ? 'Solved at ' : 'Interpolated between the solved flows at ') + Math.round(CUR.p) + '% of rated: the CFD loses ' + fmt(CUR.dp, 1) + ' kPa per 100 m, Colebrook with 0.045 mm roughness ' + fmt(CUR.hdp, 1) + ' (' + pct(d, 1) + '). The gap is the roughness model, not the solver: with a smooth wall the same CFD is within ' + fmt(Math.abs(ST.smooth.diff_pct), 1) + '% of Colebrook.';
      $('cfd5-scale').textContent = 'Solved speed, 0 to ' + VMAX + ' m/s';
    } else if (mode === 'bend') {
      var dI = BD.diff_ito_pct;
      set(1, 'CFD bend K', fmt(BD.K_total, 2)); set(2, 'Ito (1960)', fmt(BD.K_ito, 2)); set(3, 'Difference', pct(dI, 1));
      set(4, 'Reynolds number', reStr(BD.re)); set(5, 'First-cell y+', fmt(BD.yplus, 0)); set(6, 'Inlet vs outlet flow', pct(BD.mass_err_pct, 2).replace('−0.00', '0.00').replace('+0.00', '0.00'));
      chip.textContent = 'Solved';
      say.textContent = 'The bend loses ' + fmt(BD.K_total, 2) + ' velocity heads (' + fmt(BD.K_lo, 3) + ' to ' + fmt(BD.K_hi, 3) + ' by fitting method). Ito’s measurements give ' + fmt(BD.K_ito, 2) + ', Rennels and Hudson ' + fmt(BD.K_rennels, 2) + ' and Crane ' + fmt(BD.K_crane, 2) + '. The liquid is thrown to the outer wall, a pair of swirls forms (sections A and B), and the pressure gradient takes about ' + fmt(BD.recovery_D, 0) + ' bores to return to the straight-pipe value. Single mesh, rough-wall function: a consistency check, not full validation.';
      $('cfd5-scale').textContent = 'Solved speed, 0 to ' + VMAX + ' m/s';
    } else {
      var C = ST.checks, g = function (k) { return C.filter(function (c) { return c.k === k; })[0].d; };
      set(1, 'Laminar vs exact', pct(g('lam'), 2)); set(2, 'Smooth wall vs Colebrook', pct(g('smooth'), 1)); set(3, 'Rough wall vs Colebrook', pct(g('rough'), 1));
      set(4, 'Bend vs Ito (1960)', pct(g('ito'), 1)); set(5, 'Mesh spread, 12–27 cells', fmt(ST.mesh_spread_pct, 2) + '%'); set(6, 'Bend inlet vs outlet', pct(BD.mass_err_pct, 2).replace('−0.00', '0.00').replace('+0.00', '0.00'));
      chip.textContent = 'Compare all';
      say.textContent = 'Where an exact answer exists the CFD is within ' + fmt(Math.abs(g('lam')), 2) + '%. With a smooth wall it is within a few percent of Colebrook. The rough-wall gap comes mostly from two roughness models that disagree in the transitional region. The bend sits inside the spread of the published methods, which themselves differ by about ' + fmt((BD.K_crane / BD.K_ito - 1) * 100, 0) + '%. The chart shows how the wall-resolved SST answer shifts with the first-cell y+.';
    }
    chart(); draw(0);
  }

  /* ---------------- animation loop and tour ---------------- */
  var last = 0, tourOn = !reduce, tourT = 0, idle = 0, ORDER = ['lam', 'turb', 'bend', 'all'], DWELL = 9, bar = $('cfd5-bar');
  function frame(ts) {
    var dt = last ? Math.min(0.05, (ts - last) / 1000) : 0; last = ts;
    if (ST && BD && visible) {
      draw(dt);
      if (tourOn) {
        tourT += dt; bar.style.width = Math.min(100, tourT / DWELL * 100) + '%';
        if (tourT >= DWELL) { tourT = 0; mode = ORDER[(ORDER.indexOf(mode) + 1) % ORDER.length]; if (mode === 'turb') inFlow.value = 100; update(); }
      } else {
        idle += dt; if (idle > 60 && !reduce) { tourOn = true; tourT = 0; fig.querySelector('.cfd5-tour').classList.remove('is-off'); }
      }
    }
    requestAnimationFrame(frame);
  }
  function user() { tourOn = false; idle = 0; bar.style.width = '0'; fig.querySelector('.cfd5-tour').classList.add('is-off'); }
  btns.forEach(function (b) { b.addEventListener('click', function () { user(); mode = b.getAttribute('data-case'); update(); }); });
  inFlow.addEventListener('input', function () { user(); update(); });
  fig.addEventListener('pointerdown', user);
  if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; }).observe(stage);
  if ('ResizeObserver' in window) new ResizeObserver(resize).observe(stage); else window.addEventListener('resize', resize);
  if (reduce) fig.querySelector('.cfd5-tour').classList.add('is-off');

  Promise.all([fetch(SRC + 'straight.json').then(function (r) { return r.json(); }), fetch(SRC + 'bend.json').then(function (r) { return r.json(); })])
    .then(function (d) {
      ST = d[0]; BD = d[1]; BD.U = ST.turb[2].U; $('cfd5-wait').hidden = true; update(); resize(); requestAnimationFrame(frame);
    })
    .catch(function (err) { if (window.console) console.error('cfd5 figure:', err); var w = $('cfd5-wait'); w.hidden = false; w.textContent = 'The solved results could not be loaded. The article text gives every number.'; });
})();
