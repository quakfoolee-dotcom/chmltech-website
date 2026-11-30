/* V5.88 CFD series Part 4: one backward-facing step, six RANS turbulence models (figure #cfd4).
   Fields were solved with OpenFOAM v1912 simpleFoam (content/cfd/part4) and exported to assets/data/cfd/part4/.
   Draws the speed (or eddy viscosity) field, the recirculation bubble (Ux = 0 line), tracers carried by the
   solved velocity, the computed reattachment point and the measured one. Tours the models on its own until the
   reader picks one; resumes after a minute without clicks. */
(function () {
  "use strict";
  var fig = document.getElementById("cfd4");
  if (!fig) return;
  var SRC = fig.getAttribute("data-src") || "../assets/data/cfd/part4/";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var SPD = [[40, 70, 200], [40, 190, 230], [90, 210, 110], [250, 210, 60], [240, 70, 50]];
  var NUT = [[27, 31, 75], [91, 58, 140], [184, 71, 138], [243, 154, 76], [252, 227, 138]];
  var S = null, F = {}, cur = 0, view = "speed", mode = "one", panels = [], visible = true;
  var tourT = 0, TOUR = 7000, idleUntil = 0, IDLE = 60000, last = 0;
  var $ = function (id) { return document.getElementById(id); };

  function pal(P, t) {
    t = Math.max(0, Math.min(1, t)) * (P.length - 1);
    var i = Math.min(P.length - 2, Math.floor(t)), f = t - i, a = P[i], b = P[i + 1];
    return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f];
  }
  function fmt(x, d) { return x.toLocaleString("en-CA", { minimumFractionDigits: d, maximumFractionDigits: d }); }

  /* ---------- field sampling ---------- */
  function sampler(m) {
    var g = S.grid, nx = g.nx, ny = g.ny, dx = (g.x1 - g.x0) / (nx - 1), dy = (g.y1 - g.y0) / (ny - 1), d = F[m.id];
    function at(arr, x, y) {
      var fx = (x - g.x0) / dx, fy = (y - g.y0) / dy;
      if (fx < 0 || fy < 0 || fx > nx - 1 || fy > ny - 1) return 0;
      var i = Math.min(nx - 2, Math.floor(fx)), j = Math.min(ny - 2, Math.floor(fy)), a = fx - i, b = fy - j, k = j * nx + i;
      return ((arr[k] * (1 - a) + arr[k + 1] * a) * (1 - b) + (arr[k + nx] * (1 - a) + arr[k + nx + 1] * a) * b) / 1000;
    }
    return { u: function (x, y) { return at(d.u, x, y); }, v: function (x, y) { return at(d.v, x, y); } };
  }
  function solid(x, y) { return x < 0 && y < 1; }

  /* ---------- one panel: a canvas showing one model ---------- */
  function Panel(canvas, nP) {
    this.c = canvas; this.ctx = canvas.getContext("2d"); this.nP = nP; this.m = null; this.img = null; this.P = [];
  }
  Panel.prototype.range = function () {
    var w = this.c.parentNode.clientWidth || 600;
    return w < 560 ? [-1, 10] : [S.grid.x0, S.grid.x1];
  };
  Panel.prototype.size = function () {
    var r = this.range(), w = Math.max(240, this.c.parentNode.clientWidth || 600), h = Math.round(w * (S.grid.y1 - S.grid.y0) / (r[1] - r[0]));
    var dpr = Math.min(2, window.devicePixelRatio || 1);
    this.W = w; this.H = h; this.x0 = r[0]; this.x1 = r[1];
    this.c.width = Math.round(w * dpr); this.c.height = Math.round(h * dpr);
    this.c.style.height = h + "px"; this.ctx.setTransform(dpr, 0, 0, dpr, 0, 0); this.img = null;
  };
  Panel.prototype.X = function (x) { return (x - this.x0) / (this.x1 - this.x0) * this.W; };
  Panel.prototype.Y = function (y) { return this.H - (y - S.grid.y0) / (S.grid.y1 - S.grid.y0) * this.H; };
  Panel.prototype.set = function (m) {
    if (this.m !== m) { this.m = m; this.smp = sampler(m); this.P = []; this.img = null; }
  };
  Panel.prototype.bake = function () {
    var g = S.grid, d = F[this.m.id], nx = g.nx, ny = g.ny, oc = document.createElement("canvas");
    oc.width = nx; oc.height = ny;
    var cx = oc.getContext("2d"), id = cx.createImageData(nx, ny), px = id.data;
    for (var j = 0; j < ny; j++) for (var i = 0; i < nx; i++) {
      var k = j * nx + i, o = ((ny - 1 - j) * nx + i) * 4, c;
      if (view === "speed") c = pal(SPD, Math.sqrt(d.u[k] * d.u[k] + d.v[k] * d.v[k]) / 1000 / 1.1);
      else c = pal(NUT, Math.pow(10, d.n[k] / 100) / 500);
      px[o] = c[0]; px[o + 1] = c[1]; px[o + 2] = c[2]; px[o + 3] = 255;
    }
    cx.putImageData(id, 0, 0);
    this.img = oc;
    this.bub = contour(d.u, g);
    this.view = view;
  };
  Panel.prototype.spawn = function (p, edge) {
    for (var t = 0; t < 30; t++) {
      var x = edge ? this.x0 + Math.random() * 0.4 : this.x0 + Math.random() * (this.x1 - this.x0);
      var y = S.grid.y0 + Math.random() * (S.grid.y1 - S.grid.y0);
      if (!solid(x, y)) { p.x = x; p.y = y; p.age = 0; p.life = 4 + Math.random() * 8; return; }
    }
    p.x = 1; p.y = 1.5; p.age = 0; p.life = 6;
  };
  Panel.prototype.draw = function (dt) {
    if (!this.m || !F[this.m.id]) return;
    if (!this.img || this.view !== view) this.bake();
    var ctx = this.ctx, W = this.W, H = this.H, g = S.grid, self = this;
    ctx.imageSmoothingEnabled = true;
    var sx = this.X(g.x0), ex = this.X(g.x1);
    ctx.drawImage(this.img, sx, 0, ex - sx, H);
    // step (solid)
    ctx.fillStyle = "#3A4A63"; ctx.fillRect(0, this.Y(1), this.X(0), H - this.Y(1));
    ctx.strokeStyle = "#AEB9CA"; ctx.lineWidth = 1.5; ctx.beginPath();
    ctx.moveTo(0, this.Y(1)); ctx.lineTo(this.X(0), this.Y(1)); ctx.lineTo(this.X(0), H); ctx.stroke();
    // tracers carried by the solved velocity
    var n = reduce ? 0 : this.nP, P = this.P, k = 1.7;
    while (P.length < n) { var q = {}; this.spawn(q, false); P.push(q); }
    ctx.strokeStyle = "rgba(255,255,255,.78)"; ctx.lineWidth = 1.2; ctx.beginPath();
    for (var i = 0; i < P.length; i++) {
      var p = P[i], u = this.smp.u(p.x, p.y), v = this.smp.v(p.x, p.y);
      var x2 = p.x + u * k * dt, y2 = p.y + v * k * dt;
      p.age += dt;
      if (x2 > this.x1 || x2 < this.x0 || y2 < g.y0 || y2 > g.y1 || solid(x2, y2) || p.age > p.life) { this.spawn(p, Math.random() < 0.5); continue; }
      var tl = 0.16 / Math.max(0.05, Math.sqrt(u * u + v * v));
      ctx.moveTo(this.X(x2), this.Y(y2)); ctx.lineTo(this.X(x2 - u * tl), this.Y(y2 - v * tl));
      p.x = x2; p.y = y2;
    }
    ctx.stroke();
    // recirculation bubble: the Ux = 0 line
    ctx.save(); ctx.setLineDash([5, 4]); ctx.strokeStyle = "#fff"; ctx.lineWidth = 1.6; ctx.beginPath();
    this.bub.forEach(function (s) { ctx.moveTo(self.X(s[0]), self.Y(s[1])); ctx.lineTo(self.X(s[2]), self.Y(s[3])); });
    ctx.stroke(); ctx.restore();
    // measured reattachment band and line
    var ms = S.measured, a = this.X(ms.xr - ms.unc), b = this.X(ms.xr + ms.unc);
    ctx.fillStyle = "rgba(141,198,63,.28)"; ctx.fillRect(a, 0, b - a, H);
    ctx.save(); ctx.setLineDash([4, 4]); ctx.strokeStyle = "#8DC63F"; ctx.lineWidth = 1.5; ctx.beginPath();
    ctx.moveTo(this.X(ms.xr), 0); ctx.lineTo(this.X(ms.xr), H); ctx.stroke(); ctx.restore();
    // computed reattachment: triangle on the wall
    var xr = this.X(this.m.xr), ty = H - 2;
    ctx.fillStyle = "#FF9F43"; ctx.strokeStyle = "#06142E"; ctx.lineWidth = 1; ctx.beginPath();
    ctx.moveTo(xr, ty); ctx.lineTo(xr - 7, ty - 12); ctx.lineTo(xr + 7, ty - 12); ctx.closePath(); ctx.fill(); ctx.stroke();
    // labels
    ctx.font = "600 11px Inter,system-ui,sans-serif"; ctx.textBaseline = "top";
    lab(ctx, "Measured " + fmt(ms.xr, 2) + " H", this.X(ms.xr) + 5, 6, "#C9EE97", W);
    ctx.textBaseline = "bottom";
    lab(ctx, this.m.short + " " + fmt(this.m.xr, 2) + " H", xr + 9, ty - 13, "#FFC58A", W);
    ctx.textBaseline = "top";
    lab(ctx, "Step", 4, this.Y(1) + 4, "#DCE7F5", W);
  };
  function lab(ctx, s, x, y, col, W) {
    var w = ctx.measureText(s).width;
    if (x + w > W - 4) x = Math.max(4, x - w - 18);
    ctx.fillStyle = "rgba(6,20,46,.72)"; ctx.fillRect(x - 3, y - (ctx.textBaseline === "bottom" ? 14 : 1), w + 6, 15);
    ctx.fillStyle = col; ctx.fillText(s, x, y);
  }

  /* marching squares for Ux = 0, only in the separated region x > 0, y < 2 */
  function contour(u, g) {
    var nx = g.nx, ny = g.ny, dx = (g.x1 - g.x0) / (nx - 1), dy = (g.y1 - g.y0) / (ny - 1), seg = [];
    function P(i, j, i2, j2) {
      var a = u[j * nx + i], b = u[j2 * nx + i2], t = a / (a - b);
      return [g.x0 + (i + (i2 - i) * t) * dx, g.y0 + (j + (j2 - j) * t) * dy];
    }
    for (var j = 0; j < ny - 1; j++) for (var i = 0; i < nx - 1; i++) {
      var x = g.x0 + i * dx, y = g.y0 + j * dy;
      if (x < 0.02 || y > 2) continue;
      var c = [u[j * nx + i], u[j * nx + i + 1], u[(j + 1) * nx + i + 1], u[(j + 1) * nx + i]], pts = [];
      if ((c[0] < 0) !== (c[1] < 0)) pts.push(P(i, j, i + 1, j));
      if ((c[1] < 0) !== (c[2] < 0)) pts.push(P(i + 1, j, i + 1, j + 1));
      if ((c[2] < 0) !== (c[3] < 0)) pts.push(P(i + 1, j + 1, i, j + 1));
      if ((c[3] < 0) !== (c[0] < 0)) pts.push(P(i, j + 1, i, j));
      if (pts.length >= 2) seg.push([pts[0][0], pts[0][1], pts[1][0], pts[1][1]]);
      if (pts.length === 4) seg.push([pts[2][0], pts[2][1], pts[3][0], pts[3][1]]);
    }
    return seg;
  }

  /* ---------- bar chart of reattachment length ---------- */
  function chart() {
    var svg = $("cfd4-svg"), M = S.models, rowH = 27, top = 26, L = 112, R = 318, xmax = 8;
    var X = function (v) { return L + v / xmax * (R - L); }, h = top + M.length * rowH + 26, s = "";
    svg.setAttribute("viewBox", "0 0 330 " + h);
    s += '<text x="0" y="12">Reattachment length, x<tspan font-size="8" dy="2">r</tspan><tspan dy="-2">/H</tspan></text>';
    var ms = S.measured;
    s += '<rect x="' + X(ms.xr - ms.unc) + '" y="' + (top - 6) + '" width="' + (X(ms.xr + ms.unc) - X(ms.xr - ms.unc)) + '" height="' + (M.length * rowH + 6) + '" fill="rgba(141,198,63,.3)"/>';
    s += '<line x1="' + X(ms.xr) + '" x2="' + X(ms.xr) + '" y1="' + (top - 6) + '" y2="' + (top + M.length * rowH) + '" stroke="#8DC63F" stroke-dasharray="4 3" stroke-width="1.5"/>';
    for (var v = 0; v <= xmax; v += 2) {
      s += '<line x1="' + X(v) + '" x2="' + X(v) + '" y1="' + (top + M.length * rowH) + '" y2="' + (top + M.length * rowH + 4) + '" stroke="#5E7AA6"/>';
      s += '<text x="' + X(v) + '" y="' + (top + M.length * rowH + 16) + '" text-anchor="middle">' + v + '</text>';
    }
    M.forEach(function (m, i) {
      var y = top + i * rowH, on = (mode === "one" && i === cur);
      s += '<text x="' + (L - 8) + '" y="' + (y + 13) + '" text-anchor="end"' + (on ? ' class="v"' : "") + '>' + m.short + '</text>';
      s += '<rect x="' + L + '" y="' + (y + 3) + '" width="' + (X(m.xr) - L) + '" height="14" rx="3" fill="' + (on ? "#FF9F43" : "#4F79B5") + '"/>';
      s += '<text class="v" x="' + (X(m.xr) - 5) + '" y="' + (y + 14) + '" text-anchor="end">' + fmt(m.xr, 2) + '</text>';
    });
    s += '<text x="' + X(ms.xr) + '" y="' + (top - 10) + '" text-anchor="middle" fill="#C9EE97">Measured ' + fmt(ms.xr, 2) + ' ± ' + fmt(ms.unc, 2) + '</text>';
    svg.innerHTML = s;
  }

  /* ---------- state ---------- */
  function cells() {
    if (mode === "all") {
      var lo = S.models.reduce(function (a, b) { return a.xr < b.xr ? a : b; }), hi = S.models.reduce(function (a, b) { return a.xr > b.xr ? a : b; });
      $("cfd4-xr").textContent = fmt(lo.xr, 2) + " to\n" + fmt(hi.xr, 2) + " H";
      $("cfd4-err").textContent = "−" + fmt(Math.abs(lo.xr / S.measured.xr * 100 - 100), 1) + "% to\n" + (hi.xr >= S.measured.xr ? "+" : "−") + fmt(Math.abs(hi.xr / S.measured.xr * 100 - 100), 1) + "%";
      $("cfd4-time").textContent = fmt(S.models.reduce(function (a, b) { return Math.min(a, b.runtime_s); }, 1e9), 0) + " to\n" + fmt(S.models.reduce(function (a, b) { return Math.max(a, b.runtime_s); }, 0), 0) + " s";
      $("cfd4-say").textContent = "All six models side by side: same mesh, same inlet, same solver. Only the turbulence model changes, and the reattachment point moves from " +
        fmt(lo.xr, 2) + " to " + fmt(hi.xr, 2) + " step heights against the measured " + fmt(S.measured.xr, 2) + ".";
      return;
    }
    var m = S.models[cur], d = m.xr / S.measured.xr * 100 - 100;
    $("cfd4-xr").textContent = fmt(m.xr, 2) + " H";
    $("cfd4-err").textContent = (d >= 0 ? "+" : "−") + fmt(Math.abs(d), 1) + "%";
    $("cfd4-time").textContent = fmt(m.runtime_s, 0) + " s";
    $("cfd4-say").textContent = m.say;
  }
  function buttons() {
    [].forEach.call(fig.querySelectorAll("[data-m]"), function (b) {
      var i = +b.getAttribute("data-m"); b.setAttribute("aria-pressed", mode === "one" && i === cur ? "true" : "false");
    });
    $("cfd4-all").setAttribute("aria-pressed", mode === "all" ? "true" : "false");
    [].forEach.call(fig.querySelectorAll("[data-view]"), function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-view") === view ? "true" : "false"); });
  }
  function layout() {
    var one = $("cfd4-one"), grid = $("cfd4-grid");
    one.hidden = mode !== "one"; grid.hidden = mode !== "all";
    if (mode === "one") { panels = [mainP]; mainP.set(S.models[cur]); mainP.size(); $("cfd4-ttl").textContent = S.models[cur].name;
      $("cfd4-span").textContent = "Flow from left to right · " + Math.round(mainP.x1 - mainP.x0) + " step heights shown"; }
    else {
      panels = gridP; gridP.forEach(function (p, i) { p.set(S.models[i]); p.size(); });
    }
    buttons(); chart(); cells();
  }
  function pick(i, byUser) {
    if (byUser) idleUntil = performance.now() + IDLE;
    mode = "one"; cur = i; tourT = 0; layout();
  }

  var mainP, gridP = [];
  function build() {
    var seg = $("cfd4-models");
    S.models.forEach(function (m, i) {
      var b = document.createElement("button"); b.type = "button"; b.className = "cfd4-btn"; b.setAttribute("data-m", i);
      b.textContent = m.short; b.addEventListener("click", function () { pick(i, true); }); seg.appendChild(b);
    });
    var all = document.createElement("button"); all.type = "button"; all.className = "cfd4-btn"; all.id = "cfd4-all"; all.textContent = "Compare all";
    all.addEventListener("click", function () { idleUntil = performance.now() + IDLE; mode = "all"; layout(); });
    seg.appendChild(all);
    [].forEach.call(fig.querySelectorAll("[data-view]"), function (b) {
      b.addEventListener("click", function () { idleUntil = performance.now() + IDLE; view = b.getAttribute("data-view"); buttons(); });
    });
    mainP = new Panel($("cfd4-canvas"), 420);
    var grid = $("cfd4-grid");
    S.models.forEach(function (m) {
      var d = document.createElement("div"); d.className = "cfd4-panel";
      d.innerHTML = '<p class="cfd4-ptitle"><span>' + m.name + '</span><b>x<sub>r</sub>/H ' + fmt(m.xr, 2) + '</b></p><canvas role="img" aria-label="' +
        m.name + ': computed reattachment ' + fmt(m.xr, 2) + ' step heights against the measured ' + fmt(S.measured.xr, 2) + '."></canvas>';
      grid.appendChild(d); gridP.push(new Panel(d.querySelector("canvas"), 150));
    });
    $("cfd4-nojs").hidden = true; $("cfd4-live").hidden = false;
    layout();
    var rt; window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(function () { panels.forEach(function (p) { p.size(); }); }, 120); });
    if ("IntersectionObserver" in window) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; }).observe(fig);
    requestAnimationFrame(loop);
  }
  function loop(t) {
    var dt = Math.min(0.05, last ? (t - last) / 1000 : 0); last = t;
    if (visible) {
      panels.forEach(function (p) { p.draw(dt); });
      var bar = $("cfd4-bar");
      if (t > idleUntil && !reduce) {
        if (mode === "all") { tourT += dt * 1000; if (tourT > TOUR * 1.6) { tourT = 0; mode = "one"; cur = 0; layout(); } }
        else { tourT += dt * 1000; if (tourT > TOUR) { tourT = 0; if (cur === S.models.length - 1) { mode = "all"; layout(); } else { cur++; layout(); } } }
        bar.style.width = Math.min(100, tourT / (mode === "all" ? TOUR * 1.6 : TOUR) * 100) + "%";
      } else bar.style.width = "0%";
    }
    requestAnimationFrame(loop);
  }

  function getJSON(u) { return fetch(u).then(function (r) { if (!r.ok) throw new Error(u); return r.json(); }); }
  getJSON(SRC + "summary.json").then(function (s) {
    S = s;
    return Promise.all(s.models.map(function (m) { return getJSON(SRC + m.id + ".json").then(function (d) { F[m.id] = d; }); }));
  }).then(build).catch(function (e) { if (window.console) console.warn("cfd4: data not loaded", e); });
})();
