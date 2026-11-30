/* CFD series Part 2: one solved result drawn four ways (contours, vectors, streamlines, line plot).
   Data: laminar backward-facing step at Re = 800 (Gartling 1990 test case), solved in OpenFOAM v1912 (simpleFoam,
   1,200 x 80 cells), exported to a 401 x 41 node grid by content/cfd/part2/export.py (assets/data/cfd/part2/bfs.json).
   Lengths in channel heights H, velocity in mean inlet velocity U, kinematic pressure in U^2 relative to x = 20 H. */
(function () {
  'use strict';
  var fig = document.getElementById('cfd2');
  if (!fig) return;
  var $ = function (id) { return document.getElementById(id); };
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var D = null;                                   /* the solved field */
  var S = { view: 'contour', q: 'speed', map: 'seq', band: false, log: false, top: 1, dens: 3, len: 'scale', seed: 'all', ns: 24,
            probe: 'v', pos: 0.15, win: 10, st: 3 };
  var XL = -0.8;                                  /* the window starts inside the inlet channel */
  var SPACING = [0.1, 0.15, 0.2, 0.25, 0.35, 0.5, 0.75];

  /* ---------- the field ---------- */
  function dec(b64, sc) {
    var s = atob(b64), n = s.length / 2, out = new Float32Array(n), i, v;
    for (i = 0; i < n; i++) { v = s.charCodeAt(2 * i) | (s.charCodeAt(2 * i + 1) << 8); if (v > 32767) v -= 65536; out[i] = v / sc; }
    return out;
  }
  function inletU(y) { return y > 0 && y < 0.5 ? 24 * y * (0.5 - y) : 0; }
  /* bilinear sample of field arr at (x, y); x < 0 is the inlet channel above the step */
  function samp(arr, x, y) {
    if (y < -0.5 || y > 0.5) return 0;
    if (x < 0) { if (y <= 0) return NaN; if (arr === D.u) return inletU(y); if (arr === D.v) return 0; x = 0; }
    var fx = (x - D.x0) / D.dx, fy = (y - D.y0) / D.dy;
    if (fx > D.nx - 1) fx = D.nx - 1;
    var i = Math.min(D.nx - 2, Math.floor(fx)), j = Math.min(D.ny - 2, Math.max(0, Math.floor(fy))), a = fx - i, b = fy - j, k = j * D.nx + i;
    return (arr[k] * (1 - a) + arr[k + 1] * a) * (1 - b) + (arr[k + D.nx] * (1 - a) + arr[k + D.nx + 1] * a) * b;
  }
  function vel(x, y, o) { o[0] = samp(D.u, x, y); o[1] = samp(D.v, x, y); return o; }

  /* ---------- colour maps ---------- */
  var MAPS = {
    seq: [[68, 1, 84], [72, 40, 120], [62, 74, 137], [49, 104, 142], [38, 130, 142], [31, 158, 137], [53, 183, 121], [109, 205, 89], [180, 222, 44], [253, 231, 37]],
    rain: [[0, 0, 143], [0, 0, 255], [0, 127, 255], [0, 255, 255], [127, 255, 127], [255, 255, 0], [255, 127, 0], [255, 0, 0], [127, 0, 0]],
    div: [[33, 102, 172], [67, 147, 195], [146, 197, 222], [209, 229, 240], [247, 247, 247], [253, 219, 199], [244, 165, 130], [214, 96, 77], [178, 24, 43]]
  };
  var LUT = {};
  Object.keys(MAPS).forEach(function (k) {
    var c = MAPS[k], t = new Uint8Array(256 * 3), i, f, a, m;
    for (i = 0; i < 256; i++) { f = i / 255 * (c.length - 1); a = Math.min(c.length - 2, Math.floor(f)); m = f - a;
      t[3 * i] = c[a][0] + (c[a + 1][0] - c[a][0]) * m; t[3 * i + 1] = c[a][1] + (c[a + 1][1] - c[a][1]) * m; t[3 * i + 2] = c[a][2] + (c[a + 1][2] - c[a][2]) * m; }
    LUT[k] = t;
  });

  /* quantity, range and mapping to 0..1 for the contour view */
  function scale(o) {
    o = o || S;
    var q = o.q, lo, hi, name, fmt;
    if (q === 'speed') { lo = 0; hi = D.smax * o.top; name = 'Speed, in units of U'; }
    else if (q === 'u') { if (o.map === 'div') { hi = D.umax * o.top; lo = -hi; } else { lo = D.umin; hi = D.umin + (D.umax - D.umin) * o.top; } name = 'Axial velocity u (negative = flowing back), in U'; }
    else { lo = D.pmin; hi = D.pmin + (D.pmax - D.pmin) * o.top; name = 'Pressure, in ρU² relative to x = 20 H'; }
    var lg = o.log && q === 'speed', L0 = Math.log(0.002) / Math.LN10;
    return { lo: lo, hi: hi, name: name, log: lg,
      t: function (v) {
        var t;
        if (lg) t = (Math.log(Math.max(v, 0.002)) / Math.LN10 - L0) / (Math.log(hi) / Math.LN10 - L0);
        else t = (v - lo) / (hi - lo);
        t = t < 0 ? 0 : t > 1 ? 1 : t;
        if (o.band) t = Math.min(9, Math.floor(t * 10)) / 9;
        return t;
      } };
  }
  function qval(q, x, y) {
    if (q === 'speed') return Math.hypot(samp(D.u, x, y), samp(D.v, x, y));
    if (q === 'u') return samp(D.u, x, y);
    return samp(D.p, x, y);
  }

  /* ---------- geometry of a drawing ---------- */
  function geo(cv, o) {
    var w = cv.clientWidth || 600, dpr = Math.min(2, window.devicePixelRatio || 1);
    var s = w / (o.win - XL), pad = Math.max(7, Math.round(s * 0.16)), axis = 22, h = Math.round(pad * 2 + o.st * s + axis);
    if (cv.width !== Math.round(w * dpr) || cv.height !== Math.round(h * dpr)) { cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr); }
    cv.style.height = h + 'px';
    return { w: w, h: h, s: s, pad: pad, dpr: dpr, st: o.st, win: o.win,
      px: function (x) { return (x - XL) * s; }, py: function (y) { return pad + (0.5 - y) * o.st * s; },
      ix: function (p) { return p / s + XL; }, iy: function (p) { return 0.5 - (p - pad) / (o.st * s); } };
  }
  function frame(ctx, g) {           /* walls, step block, axis */
    ctx.fillStyle = '#33425A';
    ctx.fillRect(0, 0, g.w, g.pad); ctx.fillRect(0, g.py(-0.5), g.w, g.pad);
    ctx.fillRect(0, g.py(0), g.px(0), g.py(-0.5) - g.py(0));
    ctx.strokeStyle = 'rgba(255,255,255,.12)'; ctx.lineWidth = 1; ctx.beginPath();
    for (var k = -g.h; k < g.w; k += 9) { ctx.moveTo(k, g.py(-0.5) + g.pad); ctx.lineTo(k + g.pad, g.py(-0.5)); ctx.moveTo(k, g.pad); ctx.lineTo(k + g.pad, 0); }
    ctx.stroke();
    ctx.save(); ctx.beginPath(); ctx.rect(0, g.py(0), g.px(0), g.py(-0.5) - g.py(0)); ctx.clip(); ctx.beginPath();
    for (k = -g.h; k < g.px(0) + g.h; k += 9) { ctx.moveTo(k, g.py(-0.5)); ctx.lineTo(k + (g.py(-0.5) - g.py(0)), g.py(0)); }
    ctx.stroke(); ctx.restore();
    ctx.strokeStyle = '#C4CCD8'; ctx.lineWidth = 1.5; ctx.beginPath();
    ctx.moveTo(0, g.py(0.5)); ctx.lineTo(g.w, g.py(0.5));
    ctx.moveTo(0, g.py(0)); ctx.lineTo(g.px(0), g.py(0)); ctx.lineTo(g.px(0), g.py(-0.5)); ctx.lineTo(g.w, g.py(-0.5)); ctx.stroke();
    var ya = g.py(-0.5) + g.pad; ctx.fillStyle = '#A9B5C7'; ctx.font = '600 11px Inter,system-ui,sans-serif'; ctx.textAlign = 'center';
    var stp = g.win > 12 ? 2 : 1;
    for (var x = 0; x <= g.win + 1e-6; x += stp) { var X = g.px(x); ctx.fillRect(X - 0.5, ya, 1, 4); ctx.fillText(x === 0 ? '0' : String(x), Math.min(g.w - 8, X), ya + 15); }
    ctx.textAlign = 'left'; if (g.px(0) > 44) ctx.fillText('x / H', 4, ya + 15);
  }
  function fluidClip(ctx, g) {
    ctx.beginPath(); ctx.rect(0, g.py(0.5), g.px(0), g.py(0) - g.py(0.5)); ctx.rect(g.px(0), g.py(0.5), g.w - g.px(0), g.py(-0.5) - g.py(0.5)); ctx.clip();
  }

  /* ---------- the four views ---------- */
  function drawContour(ctx, g, o, dim) {
    var sc = scale(o), lut = LUT[o.map], W = Math.round(g.w * g.dpr), y0 = Math.floor(g.py(0.5) * g.dpr), y1 = Math.ceil(g.py(-0.5) * g.dpr), H = y1 - y0;
    var img = ctx.createImageData(W, H), d = img.data, i, j, x, y, v, t, k, q = o.q;
    for (j = 0; j < H; j++) {
      y = g.iy((y0 + j + 0.5) / g.dpr);
      for (i = 0; i < W; i++) {
        x = g.ix((i + 0.5) / g.dpr); k = 4 * (j * W + i);
        v = qval(q, x, y);
        if (v !== v) { d[k + 3] = 0; continue; }
        t = Math.round(sc.t(v) * 255) * 3;
        d[k] = lut[t]; d[k + 1] = lut[t + 1]; d[k + 2] = lut[t + 2]; d[k + 3] = 255;
        if (dim) { d[k] = d[k] * 0.45 + 10 * 0.55; d[k + 1] = d[k + 1] * 0.45 + 33 * 0.55; d[k + 2] = d[k + 2] * 0.45 + 71 * 0.55; }
      }
    }
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.putImageData(img, 0, y0); ctx.setTransform(g.dpr, 0, 0, g.dpr, 0, 0);
  }
  function arrowTo(ctx, x1, y1, x2, y2, hl) {
    var dx = x2 - x1, dy = y2 - y1, L = Math.hypot(dx, dy); if (L < 0.6) return;
    var ux = dx / L, uy = dy / L, h = Math.min(hl, L * 0.45), bx = x2 - ux * h, by = y2 - uy * h;
    ctx.moveTo(x1, y1); ctx.lineTo(bx, by);
    ctx.moveTo(x2, y2); ctx.lineTo(bx - uy * h * 0.45, by + ux * h * 0.45); ctx.lineTo(bx + uy * h * 0.45, by - ux * h * 0.45); ctx.closePath();
  }
  function drawVectors(ctx, g, o) {
    var sp = SPACING[6 - o.dens], o2 = [0, 0], x, y, k = sp * 0.95 * g.s / D.smax, n;
    ctx.strokeStyle = '#DDE8F5'; ctx.fillStyle = '#DDE8F5'; ctx.lineWidth = sp < 0.2 ? 1 : 1.3;
    var hl = Math.max(3, Math.min(7, sp * g.s * 0.35));
    for (x = XL + sp / 2; x < o.win; x += sp) {
      var spy = sp / o.st, ny = Math.max(1, Math.round(1 / spy)); spy = 1 / ny;
      for (y = -0.5 + spy / 2; y < 0.5; y += spy) {
        if (x < 0 && y <= 0) continue;
        vel(x, y, o2); n = Math.hypot(o2[0], o2[1]); if (!(n > 1e-4)) continue;
        var f = o.len === 'same' ? sp * 0.8 * g.s / n : k;
        var X = g.px(x), Y = g.py(y), dx = o2[0] * f, dy = -o2[1] * f * o.st;
        if (o.len === 'same') { var L = Math.hypot(dx, dy); dx *= sp * 0.8 * g.s / L; dy *= sp * 0.8 * g.s / L; }
        ctx.beginPath(); arrowTo(ctx, X - dx / 2, Y - dy / 2, X + dx / 2, Y + dy / 2, hl); ctx.stroke(); ctx.fill();
      }
    }
  }
  /* streamlines: RK4 in physical coordinates, unit-speed direction, both ways from each seed, stop on closed loops */
  function trace(x, y, dir) {
    var pts = [[x, y]], h = 0.012, o2 = [0, 0], i, x0 = x, y0 = y, len = 0;
    function f(px, py, out) { vel(px, py, out); var n = Math.hypot(out[0], out[1]); if (!(n > 1e-6)) return false; out[0] = dir * out[0] / n; out[1] = dir * out[1] / n; return true; }
    var a = [0, 0], b = [0, 0], c = [0, 0], d = [0, 0];
    for (i = 0; i < 4000; i++) {
      if (!f(x, y, a) || !f(x + a[0] * h / 2, y + a[1] * h / 2, b) || !f(x + b[0] * h / 2, y + b[1] * h / 2, c) || !f(x + c[0] * h, y + c[1] * h, d)) break;
      x += h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0]); y += h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1]); len += h;
      if (x < XL || x > 20 || y <= -0.5 || y >= 0.5 || (x < 0 && y <= 0)) break;
      pts.push([x, y]);
      if (len > 0.3 && Math.abs(x - x0) < h * 1.2 && Math.abs(y - y0) < h * 1.2) { pts.push([x0, y0]); return { p: pts, loop: true }; }
    }
    return { p: pts, loop: false };
  }
  var lineCache = {};
  function seeds(o) {
    var out = [], n = o.ns, i;
    if (o.seed === 'inlet') { for (i = 0; i < n; i++) out.push([XL + 0.05, 0.5 * (i + 0.5) / n]); return out; }
    /* across the channel: a rake through the lower bubble and the main flow at x = 3 H, and one through the upper-wall bubble at x = 7.5 H */
    var nA = Math.max(3, Math.round(n * 0.7)), nB = Math.max(2, n - nA);
    for (i = 0; i < nA; i++) out.push([3, -0.5 + (i + 0.5) / nA]);
    var top = D.res.upTop || 0.42;
    for (i = 0; i < nB; i++) out.push([7.5, top + (0.5 - top) * (i + 0.5) / nB]);
    return out;
  }
  function getLines(o) {
    var key = o.seed + o.ns;
    if (lineCache[key]) return lineCache[key];
    var L = seeds(o).map(function (sd) {
      var fw = trace(sd[0], sd[1], 1);
      if (fw.loop) return fw.p;
      var bw = trace(sd[0], sd[1], -1);
      return bw.p.reverse().concat(fw.p.slice(1));
    });
    lineCache[key] = L; return L;
  }
  function drawStreams(ctx, g, o) {
    ctx.strokeStyle = 'rgba(200,225,250,.78)'; ctx.lineWidth = 1.2; ctx.lineJoin = 'round';
    getLines(o).forEach(function (p) {
      ctx.beginPath(); ctx.moveTo(g.px(p[0][0]), g.py(p[0][1]));
      for (var i = 1; i < p.length; i += 2) ctx.lineTo(g.px(p[i][0]), g.py(p[i][1]));
      ctx.stroke();
    });
  }
  /* moving tracers: carried by the solved velocity, slowed down so that U crosses one channel height in 1.2 s */
  function Tracers(n, onLines) { this.onLines = !!onLines; this.p = []; for (var i = 0; i < n; i++) this.p.push(this.spawn({}, true)); }
  Tracers.prototype.spawn = function (t, any) {
    var w = S.win;
    if (this.onLines) {
      var L = getLines(S), ln = L[Math.floor(Math.random() * L.length)], k = Math.floor(Math.random() * ln.length);
      t.x = ln[k][0]; t.y = ln[k][1]; t.age = any ? Math.random() * 6 : 0; t.life = 4 + Math.random() * 5; return t;
    }
    do { t.x = XL + Math.random() * (w - XL); t.y = -0.5 + Math.random(); } while (t.x < 0 && t.y <= 0.02);
    t.age = any ? Math.random() * 6 : 0; t.life = 4 + Math.random() * 5; return t;
  };
  Tracers.prototype.step = function (dt) {
    var o2 = [0, 0], k = dt / 1.2, self = this;
    this.p.forEach(function (t) {
      vel(t.x, t.y, o2); t.u = o2[0]; t.v = o2[1];
      t.x += o2[0] * k; t.y += o2[1] * k; t.age += dt;
      if (t.age > t.life || t.x > S.win || t.x < XL || t.y < -0.497 || t.y > 0.497 || (t.x < 0 && t.y <= 0) || t.u !== t.u) self.spawn(t);
    });
  };
  Tracers.prototype.draw = function (ctx, g) {
    ctx.strokeStyle = 'rgba(141,198,63,.95)'; ctx.lineWidth = 2; ctx.lineCap = 'round'; ctx.beginPath();
    this.p.forEach(function (t) {
      if (!(t.u === t.u)) return;
      var X = g.px(t.x), Y = g.py(t.y), dx = t.u * g.s * 0.12, dy = -t.v * g.s * 0.12 * g.st, fade = Math.min(1, t.age * 2, (t.life - t.age) * 2);
      if (fade <= 0) return;
      ctx.moveTo(X - dx - 0.6, Y - dy); ctx.lineTo(X, Y);
    });
    ctx.stroke(); ctx.lineCap = 'butt';
  };

  /* line plot along the probe */
  function probeData(o) {
    var pts = [], i, n = 160;
    if (o.probe === 'v') { var x = o.pos * o.win; for (i = 0; i <= n; i++) { var y = -0.5 + i / n; pts.push([y, samp(D.u, x, y)]); } return { x: x, pts: pts }; }
    var yy = -0.49 + o.pos * 0.98; for (i = 0; i <= n * 2; i++) { var xx = 0.02 + i / (n * 2) * (o.win - 0.02); pts.push([xx, samp(D.u, xx, yy)]); }
    return { y: yy, pts: pts };
  }
  function drawProbe(ctx, g, o) {
    ctx.strokeStyle = '#8DC63F'; ctx.lineWidth = 2.5; ctx.beginPath();
    if (o.probe === 'v') { var X = g.px(o.pos * o.win); ctx.moveTo(X, g.py(0.5)); ctx.lineTo(X, g.py(-0.5)); ctx.stroke(); knob(ctx, X, (g.py(0.5) + g.py(-0.5)) / 2); }
    else { var Y = g.py(-0.49 + o.pos * 0.98); ctx.moveTo(g.px(0), Y); ctx.lineTo(g.w, Y); ctx.stroke(); knob(ctx, g.px(o.win * 0.5), Y); }
  }
  function knob(ctx, x, y) { ctx.fillStyle = '#8DC63F'; ctx.strokeStyle = '#071C3D'; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(x, y, 7, 0, 7); ctx.fill(); ctx.stroke(); }
  function plot(svg, o) {
    var cw = svg.clientWidth || (svg.parentNode && svg.parentNode.clientWidth) || 640;
    var W = cw < 560 ? Math.max(340, Math.round(cw * 1.08)) : 640, H = cw < 560 ? Math.round(W * 0.62) : 220;
    var P = probeData(o), l = 52, r = 14, t = 14, b = 40, s = '', i;
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
    var esc = function (x) { return String(x); };
    function T(x, y, str, a, c, fs, bold) { return '<text x="' + x + '" y="' + y + '" text-anchor="' + (a || 'start') + '" fill="' + (c || '#A9B5C7') + '" font-size="' + (fs || 12) + '"' + (bold ? ' font-weight="600"' : '') + ' font-family="Inter,system-ui,sans-serif">' + esc(str) + '</text>'; }
    var zeros = [];
    for (i = 1; i < P.pts.length; i++) { var a0 = P.pts[i - 1], a1 = P.pts[i]; if ((a0[1] < 0) !== (a1[1] < 0)) zeros.push(a0[0] + (a1[0] - a0[0]) * (-a0[1]) / (a1[1] - a0[1])); }
    if (o.probe === 'v') {   /* height on the vertical axis, u across */
      var ux0 = -0.4, ux1 = 1.6, X = function (u) { return l + (u - ux0) / (ux1 - ux0) * (W - l - r); }, Y = function (y) { return t + (0.5 - y) * (H - t - b); };
      for (i = -2; i <= 8; i += 2) { var u = i / 5; s += '<line x1="' + X(u) + '" y1="' + t + '" x2="' + X(u) + '" y2="' + (H - b) + '" stroke="' + (u === 0 ? '#C4CCD8' : 'rgba(255,255,255,.12)') + '" stroke-width="' + (u === 0 ? 1.2 : 1) + '"/>' + T(X(u), H - b + 16, u.toFixed(1), 'middle'); }
      for (i = -2; i <= 2; i++) { var yy = i / 4; s += '<line x1="' + l + '" y1="' + Y(yy) + '" x2="' + (W - r) + '" y2="' + Y(yy) + '" stroke="rgba(255,255,255,.08)"/>' + T(l - 8, Y(yy) + 4, yy.toFixed(2), 'end'); }
      s += T(X(0.6), H - 6, 'Axial velocity u / U (negative = flowing back)', 'middle', '#C4D3E6', 12, true);
      s += '<text transform="translate(14 ' + (t + (H - t - b) / 2) + ') rotate(-90)" text-anchor="middle" fill="#C4D3E6" font-size="12" font-weight="600" font-family="Inter,system-ui,sans-serif">Height y / H</text>';
      var d = 'M' + P.pts.map(function (p) { return X(p[1]).toFixed(1) + ' ' + Y(p[0]).toFixed(1); }).join('L');
      var fillN = 'M' + X(0) + ' ' + Y(P.pts[0][0]) + 'L' + P.pts.map(function (p) { return X(Math.min(0, p[1])).toFixed(1) + ' ' + Y(p[0]).toFixed(1); }).join('L') + 'Z';
      s += '<path d="' + fillN + '" fill="rgba(95,170,230,.45)"/><path d="' + d + '" fill="none" stroke="#8DC63F" stroke-width="2.4"/>';
      if (P.x <= 0) s += T(X(1.0), t + 14, 'Step face: no flow below y = 0', 'middle', '#E6EEF8', 12);
      zeros.forEach(function (z) { if (P.x > 0 && Math.abs(z) < 0.495) s += '<circle cx="' + X(0) + '" cy="' + Y(z) + '" r="4" fill="#fff"/>' + T(X(0) + 8, Y(z) + 4, 'u = 0 at y = ' + z.toFixed(2), 'start', '#fff', 12); });
    } else {
      var x0 = 0, x1 = o.win, X2 = function (x) { return l + (x - x0) / (x1 - x0) * (W - l - r); }, u0 = -0.4, u1 = 1.6, Y2 = function (u) { return t + (u1 - u) / (u1 - u0) * (H - t - b); };
      for (i = 0; i <= o.win; i += (o.win > 12 ? 2 : 1)) s += '<line x1="' + X2(i) + '" y1="' + t + '" x2="' + X2(i) + '" y2="' + (H - b) + '" stroke="rgba(255,255,255,.08)"/>' + T(X2(i), H - b + 16, i, 'middle');
      for (i = -2; i <= 8; i += 2) { var uu = i / 5; s += '<line x1="' + l + '" y1="' + Y2(uu) + '" x2="' + (W - r) + '" y2="' + Y2(uu) + '" stroke="' + (uu === 0 ? '#C4CCD8' : 'rgba(255,255,255,.12)') + '"/>' + T(l - 8, Y2(uu) + 4, uu.toFixed(1), 'end'); }
      s += T(l + (W - l - r) / 2, H - 6, 'Distance from the step x / H', 'middle', '#C4D3E6', 12, true);
      s += '<text transform="translate(14 ' + (t + (H - t - b) / 2) + ') rotate(-90)" text-anchor="middle" fill="#C4D3E6" font-size="12" font-weight="600" font-family="Inter,system-ui,sans-serif">u / U</text>';
      var d2 = 'M' + P.pts.map(function (p) { return X2(p[0]).toFixed(1) + ' ' + Y2(p[1]).toFixed(1); }).join('L');
      s += '<path d="' + d2 + '" fill="none" stroke="#8DC63F" stroke-width="2.4"/>';
      zeros.forEach(function (z, k) { s += '<circle cx="' + X2(z) + '" cy="' + Y2(0) + '" r="4" fill="#fff"/>' + T(X2(z), Y2(0) + (k % 2 ? 18 : -9), 'x = ' + z.toFixed(2), 'middle', '#fff', 12); });
    }
    svg.innerHTML = s;
    return { P: P, zeros: zeros };
  }

  /* ---------- main drawing ---------- */
  var cv = $('cfd2-cv'), ctx = cv.getContext('2d'), base = document.createElement('canvas'), bctx = base.getContext('2d');
  var cells = Array.prototype.slice.call(fig.querySelectorAll('.cfd2-cell canvas')), cellSvg = fig.querySelector('.cfd2-cell svg');
  var cellBase = cells.map(function () { return document.createElement('canvas'); });
  var tr = null, trAll = null, G = null, GC = [];
  function paintBase(c, b, o) {                 /* everything that does not move, into an offscreen canvas */
    var g = geo(c, o), x = b.getContext('2d');
    b.width = c.width; b.height = c.height;
    x.setTransform(g.dpr, 0, 0, g.dpr, 0, 0); x.fillStyle = '#0A2147'; x.fillRect(0, 0, g.w, g.h);
    if (o.view === 'contour') drawContour(x, g, o);
    else if (o.view === 'line') drawContour(x, g, { q: 'speed', map: 'seq', top: 1, band: false, log: false }, true);
    else if (o.view === 'vector' || o.view === 'stream') {
      x.save(); fluidClip(x, g); x.fillStyle = '#0D2A57'; x.fillRect(0, 0, g.w, g.h);
      if (o.view === 'vector') drawVectors(x, g, o); else drawStreams(x, g, o);
      x.restore();
    }
    frame(x, g);
    return g;
  }
  function blit(c, b, g) { var x = c.getContext('2d'); x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, c.width, c.height); x.drawImage(b, 0, 0); x.setTransform(g.dpr, 0, 0, g.dpr, 0, 0); return x; }
  function colourBar() {
    var c = $('cfd2-cbcv'), w = c.clientWidth || 300; c.width = w; c.height = 12;
    var x = c.getContext('2d'), sc = scale(), lut = LUT[S.map], i, v, t;
    for (i = 0; i < w; i++) {
      if (sc.log) { var L0 = Math.log(0.002) / Math.LN10, L1 = Math.log(sc.hi) / Math.LN10; v = Math.pow(10, L0 + (L1 - L0) * i / (w - 1)); }
      else v = sc.lo + (sc.hi - sc.lo) * i / (w - 1);
      t = Math.round(sc.t(v) * 255) * 3; x.fillStyle = 'rgb(' + lut[t] + ',' + lut[t + 1] + ',' + lut[t + 2] + ')'; x.fillRect(i, 0, 1, 12);
    }
    var f = function (v) { return Math.abs(v) < 0.005 ? '0' : v.toFixed(Math.abs(v) < 0.1 ? 3 : 2); };
    $('cfd2-cblo').textContent = sc.log ? '0.002 (log scale)' : f(sc.lo);
    $('cfd2-cbhi').textContent = f(sc.hi) + (S.top < 1 ? ' and above' : '');
    $('cfd2-cbname').textContent = sc.name;
  }
  function redraw() {
    if (!D) return;
    if (S.view === 'all') {
      var opts = [{ view: 'contour', q: 'speed', map: 'seq', top: 1, band: false, log: false }, { view: 'vector', dens: 3, len: 'scale' }, { view: 'stream', seed: 'all', ns: 24 }];
      GC = cells.map(function (c, i) { var o = Object.assign({}, opts[i], { win: S.win, st: S.st }); return paintBase(c, cellBase[i], o); });
      cells.forEach(function (c, i) { blit(c, cellBase[i], GC[i]); });
      plot(cellSvg, { probe: 'v', pos: 3 / S.win, win: S.win });
      if (!trAll) trAll = new Tracers(140);
      $('cfd2-r4k').textContent = 'Mesh'; $('cfd2-r4').textContent = D.cellsTxt; $('cfd2-r4e').textContent = 'velocity residuals below 10⁻⁸';
    } else {
      G = paintBase(cv, base, S);
      $('cfd2-cbar').hidden = S.view !== 'contour';
      $('cfd2-plot').hidden = S.view !== 'line';
      if (S.view === 'contour') colourBar();
      if (S.view === 'line') readProbe(plot($('cfd2-psvg'), S));
      else { $('cfd2-r4k').textContent = 'Mesh'; $('cfd2-r4').textContent = D.cellsTxt; $('cfd2-r4e').textContent = 'velocity residuals below 10⁻⁸'; }
      if (S.view === 'stream' && (!tr || tr.onLines !== (S.seed === 'inlet'))) tr = new Tracers(220, S.seed === 'inlet');
      cv.classList.toggle('is-probe', S.view === 'line' && S.probe === 'v'); cv.classList.toggle('is-probe-h', S.view === 'line' && S.probe === 'h');
      overlay();
    }
    say();
  }
  function overlay() {
    if (S.view === 'all') {
      cells.forEach(function (c, i) { var x = blit(c, cellBase[i], GC[i]); if (i === 2 && trAll) { x.save(); fluidClip(x, GC[i]); trAll.draw(x, GC[i]); x.restore(); } });
      return;
    }
    var x = blit(cv, base, G);
    if (S.view === 'stream' && tr && !reduce) { x.save(); fluidClip(x, G); tr.draw(x, G); x.restore(); }
    if (S.view === 'line') drawProbe(x, G, S);
  }
  function readProbe(r) {
    $('cfd2-r4k').textContent = 'Probe';
    var P = r.P, vals = P.pts.map(function (p) { return p[1]; }), mn = Math.min.apply(null, vals), mx = Math.max.apply(null, vals);
    if (S.probe === 'v') {
      $('cfd2-pos-o').textContent = 'x = ' + P.x.toFixed(1) + ' H';
      $('cfd2-r4').textContent = 'u ' + mn.toFixed(2) + ' to ' + mx.toFixed(2) + ' U';
      var z = r.zeros.filter(function (q) { return Math.abs(q) < 0.495; });
      $('cfd2-r4e').textContent = P.x <= 0.001 ? 'at the step face' : z.length ? 'flow reverses ' + (z.length > 1 ? 'near both walls' : (z[0] < 0 ? 'below y = ' : 'above y = ') + z[0].toFixed(2) + ' H') : 'no reverse flow on this line';
    } else {
      $('cfd2-pos-o').textContent = 'y = ' + P.y.toFixed(2) + ' H';
      $('cfd2-r4').textContent = r.zeros.length ? r.zeros.length + ' sign change' + (r.zeros.length > 1 ? 's' : '') : 'no sign change';
      $('cfd2-r4e').textContent = r.zeros.length ? 'u = 0 at x = ' + r.zeros.slice(0, 3).map(function (q) { return q.toFixed(2); }).join(', ') + ' H' : 'u ' + mn.toFixed(2) + ' to ' + mx.toFixed(2) + ' U';
    }
  }

  /* ---------- words ---------- */
  function say() {
    var t = '';
    if (S.view === 'contour') {
      if (S.q === 'speed') t = S.log ? 'A log scale spreads out the slow speeds, so both recirculating bubbles stand out. The price: one colour step now means a tenfold change near the bottom of the scale and a small one at the top.'
        : 'Contours colour every point by one number, here the speed. They show at a glance where the flow is fast and where it is slow, but not which way it goes: the slow bubble behind the step looks just like the slow liquid near the walls, although it is flowing backwards.';
      else if (S.q === 'u') t = S.map === 'div' ? 'Axial velocity on a diverging scale: white is zero, red flows downstream and blue flows back towards the step. Now the bubble behind the step and the thin bubble on the upper wall both appear.'
        : 'A signed quantity on a one-way scale: zero is a mid colour, so nothing marks where the flow reverses. For velocity components and temperature differences, use a diverging scale with its centre at zero.';
      else t = 'Pressure is lowest just behind the step and rises downstream by about ' + D.res.prise.toFixed(2) + ' ρU² as the jet spreads and slows. A picture of the speed would not tell you this, and the quantity that matters for a pump or a fan is often the pressure.';
      if (S.map === 'rain') t += ' The rainbow scale draws sharp yellow and cyan bands where nothing special happens in the flow, and readers with colour blindness cannot put its colours in order.';
      if (S.band) t += ' Bands turn the smooth field into levels you can read like a map, but they hide any change inside a band.';
      if (S.top < 1) t += ' The top of the scale is clipped at ' + Math.round(S.top * 100) + '% of the maximum: everything above it is one colour, so the peak disappears and the slow regions show more detail. Pictures compared side by side must share one range.';
    } else if (S.view === 'vector') {
      t = S.len === 'same' ? 'With every arrow the same length, the direction inside the bubbles is easy to see, but the picture no longer tells fast flow from slow.'
        : 'Arrows show direction and, drawn to scale, speed. The reverse flow in the bubbles is there, but its arrows are tiny. Denser arrows clutter the picture; sparser ones step over the thin bubble on the upper wall. On a cut plane of a 3D result, arrows also hide any flow through the plane.';
    } else if (S.view === 'stream') {
      t = S.seed === 'inlet' ? 'Lines started at the inlet never enter the bubbles, because the bubbles are closed loops, and the tracers here ride those same lines. This picture suggests smooth flow everywhere. Where the seeds are placed decides what you see.'
        : 'With seeds across the channel, both recirculating bubbles appear as closed loops, and the tracers creep around them at about a fifth of the inlet speed or less. In a steady result streamlines are the paths the liquid takes. In an unsteady flow they show one instant only.';
    } else if (S.view === 'line') {
      t = S.probe === 'v' ? 'A line plot gives exact numbers along one line: here the axial velocity across the channel at x = ' + (S.pos * S.win).toFixed(1) + ' H. Blue shading is flow going back. It says nothing about the flow anywhere else, so ask where a supplier\'s line was drawn and why.'
        : 'A line along the channel near a wall shows where the flow separates and reattaches: each sign change of u marks one. Move the line away from the wall and the upper bubble vanishes from the plot.';
    } else t = 'The same result four ways. The contour shows where it is fast, the vectors which way it goes, the streamlines the paths and the closed bubbles, and the line plot the exact numbers on one line. A good CFD report uses more than one.';
    if (S.st === 1 && S.view !== 'all') t += ' True shape: the stretched view made the bubbles readable but tilted every arrow and streamline. Always check the axes.';
    $('cfd2-say').textContent = t;
  }

  /* ---------- controls ---------- */
  function press(sel, attr, val) { Array.prototype.forEach.call(fig.querySelectorAll(sel), function (b) { b.setAttribute('aria-pressed', String(b.getAttribute(attr) === String(val))); }); }
  function setView(v) {
    S.view = v; press('[data-view]', 'data-view', v);
    $('cfd2-one').hidden = v === 'all'; $('cfd2-all').hidden = v !== 'all';
    Array.prototype.forEach.call(fig.querySelectorAll('.cfd2-grp'), function (gr) { var f = gr.getAttribute('data-for'); gr.hidden = !(f === 'any' || f === v); });
    redraw();
  }
  function userAct() { tourOn = false; pauseT = 0; idle = 0; }
  fig.addEventListener('pointerdown', function () { idle = 0; }); fig.addEventListener('keydown', function () { idle = 0; });
  Array.prototype.forEach.call(fig.querySelectorAll('[data-view]'), function (b) { b.addEventListener('click', function () { userAct(); setView(b.getAttribute('data-view')); }); });
  function seg(attr, key, after) {
    Array.prototype.forEach.call(fig.querySelectorAll('[' + attr + ']'), function (b) {
      b.addEventListener('click', function () { userAct(); var v = b.getAttribute(attr); S[key] = isNaN(+v) ? v : +v; press('[' + attr + ']', attr, v); if (after) after(); redraw(); });
    });
  }
  seg('data-q', 'q', function () { S.map = S.q === 'u' ? 'div' : 'seq'; press('[data-map]', 'data-map', S.map); $('cfd2-log').disabled = S.q !== 'speed'; if (S.q !== 'speed') { S.log = false; $('cfd2-log').setAttribute('aria-pressed', 'false'); } });
  seg('data-map', 'map'); seg('data-len', 'len'); seg('data-seed', 'seed', function () { tr = null; });
  seg('data-probe', 'probe', function () { S.pos = S.probe === 'v' ? 0.3 : 0.03; $('cfd2-pos').value = Math.round(S.pos * 1000); });
  seg('data-win', 'win', function () { tr = null; trAll = null; });
  seg('data-st', 'st');
  $('cfd2-band').addEventListener('click', function () { userAct(); S.band = !S.band; this.setAttribute('aria-pressed', String(S.band)); redraw(); });
  $('cfd2-log').addEventListener('click', function () { userAct(); S.log = !S.log; this.setAttribute('aria-pressed', String(S.log)); redraw(); });
  $('cfd2-top').addEventListener('input', function () { userAct(); S.top = this.value / 100; $('cfd2-top-o').textContent = this.value + '% of the maximum'; redraw(); });
  $('cfd2-dens').addEventListener('input', function () { userAct(); S.dens = +this.value; $('cfd2-dens-o').textContent = SPACING[6 - S.dens] + ' H'; redraw(); });
  $('cfd2-ns').addEventListener('input', function () { userAct(); S.ns = +this.value; $('cfd2-ns-o').textContent = this.value; redraw(); });
  $('cfd2-pos').addEventListener('input', function () { userAct(); S.pos = this.value / 1000; redraw(); });
  /* drag the probe line on the picture */
  var dragging = false;
  function fromPointer(e) {
    var r = cv.getBoundingClientRect(), px = e.clientX - r.left, py = e.clientY - r.top;
    if (S.probe === 'v') S.pos = Math.max(0, Math.min(1, G.ix(px) / S.win));
    else S.pos = Math.max(0, Math.min(1, (G.iy(py) + 0.49) / 0.98));
    $('cfd2-pos').value = Math.round(S.pos * 1000); redraw();
  }
  cv.addEventListener('pointerdown', function (e) { if (S.view !== 'line' || !G) return; userAct(); dragging = true; cv.setPointerCapture(e.pointerId); fromPointer(e); });
  cv.addEventListener('pointermove', function (e) { if (dragging) fromPointer(e); });
  cv.addEventListener('pointerup', function () { dragging = false; }); cv.addEventListener('pointercancel', function () { dragging = false; });

  /* ---------- the tour and the clock ---------- */
  var TOUR = ['contour', 'vector', 'stream', 'line'], HOLD = 10, tourOn = !reduce, tourT = 0, pauseT = 0, idle = 0, ti = 0;
  var tb = $('cfd2-tour'), tbFill = tb.querySelector('i'), tbText = tb.querySelector('span'), tbLast = '';
  function tourBar() {
    var txt;
    if (reduce) { tb.hidden = true; return; }
    if (tourOn) { tbFill.style.width = (Math.min(1, tourT / HOLD) * 100).toFixed(1) + '%'; txt = 'Touring the four views · next in ' + Math.max(1, Math.ceil(HOLD - tourT)) + ' s · pick a view to stay on it'; }
    else { tbFill.style.width = '0%'; txt = 'Staying on your choice · the tour resumes after a minute without clicks'; }
    if (txt !== tbLast) { tbText.textContent = txt; tbLast = txt; }
  }
  var last = 0, visible = true;
  if ('IntersectionObserver' in window) new IntersectionObserver(function (en) { visible = en[0].isIntersecting; }).observe(fig);
  function tick(t) {
    var dt = Math.max(0, Math.min(0.05, (t - last) / 1000 || 0)); last = t;
    if (D && visible) {
      idle += dt;
      if (tourOn) {
        tourT += dt;
        if (S.view === 'line' && S.probe === 'v') { S.pos = (0.5 + 9 * Math.min(1, tourT / HOLD)) / S.win; $('cfd2-pos').value = Math.round(S.pos * 1000); readProbe(plot($('cfd2-psvg'), S)); say(); }
        if (tourT > HOLD) { tourT = 0; ti = (TOUR.indexOf(S.view) + 1) % TOUR.length; setView(TOUR[ti]); }
      } else { pauseT += dt; if (pauseT > 60 && idle > 60) { tourOn = true; tourT = 0; if (S.view === 'all') setView('contour'); } }
      tourBar();
      if (!reduce) { if (S.view === 'stream' && tr) tr.step(dt); if (S.view === 'all' && trAll) trAll.step(dt); }
      overlay();
    }
    requestAnimationFrame(tick);
  }

  /* ---------- start ---------- */
  var rz = 0, lastW = 0;
  window.addEventListener('resize', function () { clearTimeout(rz); rz = setTimeout(function () { var w = fig.clientWidth; if (w !== lastW) { lastW = w; redraw(); } }, 150); });
  fetch(fig.getAttribute('data-src')).then(function (r) { return r.json(); }).then(function (j) {
    D = { nx: j.nx, ny: j.ny, x0: j.x0, dx: j.dx, y0: j.y0, dy: j.dy, u: dec(j.u, j.scale), v: dec(j.v, j.scale), p: dec(j.p, j.scale), res: j.res };
    var sm = 0, um = 1e9, uM = -1e9, pm = 1e9, pM = -1e9, i;
    for (i = 0; i < D.u.length; i++) { var s = Math.hypot(D.u[i], D.v[i]); if (s > sm) sm = s; if (D.u[i] < um) um = D.u[i]; if (D.u[i] > uM) uM = D.u[i]; if (D.p[i] < pm) pm = D.p[i]; if (D.p[i] > pM) pM = D.p[i]; }
    D.smax = sm; D.umin = um; D.umax = uM; D.pmin = pm; D.pmax = pM;
    /* the thickest point of the upper-wall bubble at x = 7.5 H, so that its rake starts inside it */
    for (var y = 0.5; y > 0; y -= 0.005) if (samp(D.u, 7.5, y - 0.005) > 0) { D.res.upTop = y - 0.004; break; }
    D.res.upTop = Math.max(0.3, (D.res.upTop || 0.42) - 0.02);
    D.res.prise = j.prise || 0.21; D.cellsTxt = (j.cells || 96000).toLocaleString('en-CA') + ' cells';
    $('cfd2-r1').textContent = 'x = ' + j.res.low.toFixed(2) + ' H'; $('cfd2-r2').textContent = j.res.up_s.toFixed(2) + ' to ' + j.res.up_r.toFixed(2) + ' H';
    $('cfd2-r3').textContent = (-um).toFixed(2) + ' U';
    $('cfd2-nojs').hidden = true; lastW = fig.clientWidth;
    setView('contour'); requestAnimationFrame(tick);
  }).catch(function () { $('cfd2-nojs').textContent = 'The solved flow field could not be loaded. The numbers in the article and Table 1 are unaffected.'; });
})();
