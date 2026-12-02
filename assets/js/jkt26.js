/* Figure 6 of Vol. 106, Issue 26: the three solved jacket sections and their coefficients, live.
   Data: the JSON in #j26-data, written by content/journal/figure-scripts/jacket_figs.py from the solved fields
   (assets/data/cfd/jacket/*.json, export.py) and results.json (summarise.py) of content/journal/proc/models/jacket/.
   Views: each jacket alone, with a choice of field, and "Compare all". Every view is animated from load:
   - plain jacket and half-pipe: the solved cross-section (colour), and below it a side view along the flow through the
     middle of the section, where tracers move at the solved local speed u(y)/u-mean (the profile is read from the field);
   - dimple cell: tracers advected by the solved mid-gap velocity, over the speed or the local-h map;
   - compare all: the two side views and the dimple cell together, with the coefficients of all three.
   Cycles through the views on its own until the reader picks one; the chosen view stays and keeps animating (automatic
   cycling resumes after a minute without input). Readers who ask for reduced motion get still frames and no cycling.
   Styles: assets/css/jkt26.css. */
(function () {
  var root = document.getElementById('j26');
  if (!root) return;
  var D = JSON.parse(document.getElementById('j26-data').textContent);
  var fig = root.closest('figure');
  root.hidden = false;
  if (fig) fig.classList.add('j-fig-live-on');
  var $ = function (id) { return document.getElementById(id); };
  var NS = 'http://www.w3.org/2000/svg';
  var ORDER = ['plain', 'dimple', 'halfpipe', 'all'];
  var NAMES = { plain: 'Plain jacket', dimple: 'Dimple jacket', halfpipe: 'Half-pipe coil' };
  var state = { view: 'plain', field: 'speed' };
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var pinned = !!reduce, idleT = null, lastSwitch = performance.now(), visible = true, raf = null;
  var cv = $('j26-canvas'), ctx = cv.getContext('2d');
  var W = cv.width, H = cv.height;

  var MAPS = {
    Blues: [[247, 251, 255], [198, 219, 239], [107, 174, 214], [33, 113, 181], [8, 48, 107]],
    YlOrRd: [[255, 255, 204], [254, 217, 118], [253, 141, 60], [227, 26, 28], [128, 0, 38]],
    magma: [[0, 0, 4], [81, 18, 124], [183, 55, 121], [252, 137, 97], [252, 253, 191]]
  };
  function cmap(name, t) {
    var c = MAPS[name]; t = Math.max(0, Math.min(1, t)) * (c.length - 1);
    var i = Math.min(c.length - 2, Math.floor(t)), f = t - i;
    return [0, 1, 2].map(function (k) { return Math.round(c[i][k] + f * (c[i + 1][k] - c[i][k])); });
  }
  function rgb(c) { return 'rgb(' + c.join(',') + ')'; }

  var images = {};
  function image(j, fieldName) {
    var key = j + ':' + fieldName;
    if (images[key]) return images[key];
    var d = D.jackets[j], gx = d.grid, F = d.fields[fieldName], nu = gx.nu, nv = gx.nv;
    var off = document.createElement('canvas'); off.width = nu; off.height = nv;
    var o = off.getContext('2d'), im = o.createImageData(nu, nv);
    for (var jv = 0; jv < nv; jv++) for (var iu = 0; iu < nu; iu++) {
      var val = F.data[jv][iu], p = 4 * ((nv - 1 - jv) * nu + iu);
      if (val === null) { im.data[p + 3] = 0; continue; }
      var c = cmap(F.cmap, (val - F.lo) / (F.hi - F.lo));
      im.data[p] = c[0]; im.data[p + 1] = c[1]; im.data[p + 2] = c[2]; im.data[p + 3] = 255;
    }
    o.putImageData(im, 0, 0);
    return (images[key] = off);
  }

  var PROF = {};
  function profile(j, fieldName) {            // values up the middle of a straight section, wall (y = 0) first
    var key = j + ':' + fieldName;
    if (PROF[key]) return PROF[key];
    var d = D.jackets[j], F = d.fields[fieldName].data, iu = Math.floor(d.grid.nu / 2), out = [];
    for (var jv = 0; jv < d.grid.nv; jv++) { var v = F[jv][iu]; if (v !== null) out.push(v); }
    return (PROF[key] = out);
  }

  var STRIP = { plain: [], halfpipe: [] }, P = [];
  function initStrip(j) { STRIP[j] = []; for (var n = 0; n < 70; n++) STRIP[j].push({ s: Math.random(), y: Math.random(), trail: [] }); }
  function stepStrip(j, dt) {
    var pr = profile(j, 'speed'), n = pr.length;
    STRIP[j].forEach(function (p) {
      var k = Math.min(n - 1, Math.max(0, Math.round(p.y * (n - 1))));
      p.trail.push(p.s); if (p.trail.length > 6) p.trail.shift();
      p.s += pr[k] * 0.32 * dt;                 // same time scale in both channels: speed relative to the mean
      if (p.s > 1) { p.s -= 1; p.trail = []; p.y = Math.random(); }
    });
  }
  function sample(F, u, v) {
    var d = D.jackets.dimple.grid, nu = d.nu, nv = d.nv;
    var fu = (u - d.u0) / (d.u1 - d.u0) * (nu - 1), fv = (v - d.v0) / (d.v1 - d.v0) * (nv - 1);
    var i = Math.max(0, Math.min(nu - 2, Math.floor(fu))), k = Math.max(0, Math.min(nv - 2, Math.floor(fv)));
    var a = fu - i, b = fv - k, q = [F[k][i], F[k][i + 1], F[k + 1][i], F[k + 1][i + 1]];
    if (q.some(function (x) { return x === null; })) return null;
    return (1 - a) * (1 - b) * q[0] + a * (1 - b) * q[1] + (1 - a) * b * q[2] + a * b * q[3];
  }
  function spawn(p) {
    var d = D.jackets.dimple.grid;
    for (var n = 0; n < 40; n++) {
      p.u = d.u0 + Math.random() * (d.u1 - d.u0); p.v = d.v0 + Math.random() * (d.v1 - d.v0);
      if (sample(D.jackets.dimple.fields.speed.data, p.u, p.v) !== null) break;
    }
    p.age = 0; p.life = 120 + Math.random() * 160; p.trail = [];
    return p;
  }
  function stepDimple(dt) {
    var d = D.jackets.dimple, g = d.grid, span = g.u1 - g.u0, wid = g.v1 - g.v0, k = D.animScale * dt;
    P.forEach(function (p) {
      var uu = sample(d.uu, p.u, p.v), vv = sample(d.vv, p.u, p.v);
      if (uu === null || vv === null || p.age > p.life) { spawn(p); return; }
      p.trail.push([p.u, p.v]); if (p.trail.length > 7) p.trail.shift();
      p.u += uu * k; p.v += vv * k; p.age++;
      if (p.u > g.u1) { p.u -= span; p.trail = []; }
      if (p.v > g.v1) { p.v -= wid; p.trail = []; } else if (p.v < g.v0) { p.v += wid; p.trail = []; }
    });
  }

  function fit(j, box, ex) {
    var gx = D.jackets[j].grid, w = gx.u1 - gx.u0, h = (gx.v1 - gx.v0) * ex;
    var s = Math.min(box.w / w, box.h / h), ox = box.x + (box.w - w * s) / 2, oy = box.y + (box.h - h * s) / 2 + h * s;
    return { s: s, X: function (u) { return ox + (u - gx.u0) * s; }, Y: function (v) { return oy - (v - gx.v0) * ex * s; } };
  }
  function section(j, fieldName, box) {
    var d = D.jackets[j], gx = d.grid, fr = fit(j, box, d.exaggerate || 1);
    var x0 = fr.X(gx.u0), x1 = fr.X(gx.u1), y0 = fr.Y(gx.v1), y1 = fr.Y(gx.v0);
    ctx.drawImage(image(j, fieldName), x0, y0, x1 - x0, y1 - y0);
    ctx.lineWidth = 1.2; ctx.strokeStyle = '#4A5568';
    if (d.kind === 'rect') ctx.strokeRect(x0, y0, x1 - x0, y1 - y0);
    else {
      var R = gx.u1; ctx.beginPath();
      for (var t = 0; t <= 64; t++) { var a = Math.PI * t / 64, px = fr.X(R * Math.cos(a)), py = fr.Y(R * Math.sin(a)); t ? ctx.lineTo(px, py) : ctx.moveTo(px, py); }
      ctx.stroke();
    }
    ctx.fillStyle = '#0B2A5A'; ctx.fillRect(x0, y1, x1 - x0, 4);
    ctx.strokeStyle = '#0B2A5A'; ctx.setLineDash([4, 4]); ctx.beginPath(); ctx.moveTo((x0 + x1) / 2, y1); ctx.lineTo((x0 + x1) / 2, y0); ctx.stroke(); ctx.setLineDash([]);
  }
  function strip(j, fieldName, box) {
    var pr = profile(j, fieldName), F = D.jackets[j].fields[fieldName], n = pr.length;
    for (var k = 0; k < n; k++) {
      ctx.fillStyle = rgb(cmap(F.cmap, (pr[k] - F.lo) / (F.hi - F.lo)));
      ctx.fillRect(box.x, box.y + box.h - (k + 1) * box.h / n, box.w, box.h / n + 0.6);
    }
    ctx.strokeStyle = '#4A5568'; ctx.lineWidth = 1; ctx.strokeRect(box.x, box.y, box.w, box.h);
    ctx.fillStyle = '#0B2A5A'; ctx.fillRect(box.x, box.y + box.h, box.w, 4);
    ctx.strokeStyle = fieldName === 'speed' ? 'rgba(255,255,255,0.95)' : 'rgba(11,42,90,0.85)'; ctx.lineWidth = 1.8; ctx.lineCap = 'round';
    STRIP[j].forEach(function (p) {
      var yy = box.y + box.h - p.y * box.h, x = box.x + p.s * box.w;
      var xs = p.trail.length ? box.x + p.trail[0] * box.w : x - 2;
      ctx.beginPath(); ctx.moveTo(Math.min(xs, x - 1), yy); ctx.lineTo(x, yy); ctx.stroke();
    });
  }
  function dimple(fieldName, box) {
    var d = D.jackets.dimple, gx = d.grid, fr = fit('dimple', box, 1);
    var x0 = fr.X(gx.u0), x1 = fr.X(gx.u1), y0 = fr.Y(gx.v1), y1 = fr.Y(gx.v0);
    ctx.drawImage(image('dimple', fieldName), x0, y0, x1 - x0, y1 - y0);
    ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, x1 - x0, y1 - y0); ctx.clip();
    ctx.lineWidth = 1; ctx.strokeStyle = '#4A5568';
    d.posts.forEach(function (pp) {
      [-1, 0, 1].forEach(function (sh) {
        ctx.beginPath(); ctx.arc(fr.X(pp[0]), fr.Y(pp[1] + sh * (gx.v1 - gx.v0)), d.post_r * fr.s, 0, 2 * Math.PI);
        ctx.fillStyle = '#fff'; ctx.fill(); ctx.stroke();
      });
    });
    ctx.strokeStyle = fieldName === 'speed' ? 'rgba(11,42,90,0.85)' : 'rgba(255,255,255,0.9)'; ctx.lineWidth = 1.4; ctx.lineCap = 'round';
    P.forEach(function (p) {
      if (p.trail.length < 2) return;
      ctx.beginPath(); ctx.moveTo(fr.X(p.trail[0][0]), fr.Y(p.trail[0][1]));
      for (var n = 1; n < p.trail.length; n++) ctx.lineTo(fr.X(p.trail[n][0]), fr.Y(p.trail[n][1]));
      ctx.lineTo(fr.X(p.u), fr.Y(p.v)); ctx.stroke();
    });
    ctx.restore();
    ctx.strokeStyle = '#4A5568'; ctx.strokeRect(x0, y0, x1 - x0, y1 - y0);
  }
  function label(t, x, y) { ctx.fillStyle = '#2D3748'; ctx.font = '600 22px Inter, system-ui, sans-serif'; ctx.textAlign = 'left'; ctx.fillText(t, x, y); }
  function setKey(F, txt) {
    $('j26-key').style.background = 'linear-gradient(to right,' + MAPS[F.cmap].map(rgb).join(',') + ')';
    $('j26-klo').textContent = F.lo_label; $('j26-khi').textContent = F.hi_label; $('j26-kname').textContent = txt;
  }

  function draw() {
    ctx.clearRect(0, 0, W, H);
    var v = state.view, F;
    if (v === 'all') {
      var cw = (W - 40) / 3;
      label('Plain', 6, 26); label('Half-pipe', 20 + cw, 26); label('Dimple', 34 + 2 * cw, 26);
      strip('plain', 'speed', { x: 6, y: 40, w: cw, h: H - 60 });
      strip('halfpipe', 'speed', { x: 20 + cw, y: 40, w: cw, h: H - 60 });
      dimple('speed', { x: 34 + 2 * cw, y: 40, w: cw, h: H - 56 });
      setKey(D.jackets.plain.fields.speed, 'Speed over the mean speed (dimple: over the superficial speed, on its own scale of 0 to 2). Plain and half-pipe: side views along the flow through the middle of the section, heated vessel wall at the bottom; dimple: the cell seen from outside, flow left to right.');
      return;
    }
    F = D.jackets[v].fields[state.field];
    if (v === 'dimple') {
      dimple(state.field, { x: 10, y: 8, w: W - 20, h: H - 16 });
      setKey(F, F.label + '. ' + D.jackets.dimple.caption + '; tracers follow the solved velocity.');
    } else {
      section(v, state.field, { x: 10, y: 8, w: W - 20, h: H * 0.54 });
      label('Side view along the dashed line, flow left to right', 12, H * 0.54 + 34);
      strip(v, state.field, { x: 10, y: H * 0.54 + 44, w: W - 20, h: H * 0.46 - 56 });
      setKey(F, F.label + '. ' + D.jackets[v].caption + (D.jackets[v].exaggerate > 1 ? ' (gap drawn at ' + D.jackets[v].exaggerate + ' times the scale)' : '') +
             '. Below, tracers move at the solved local speed.');
    }
  }

  function fmt(x, d) { return x.toLocaleString('en-CA', { minimumFractionDigits: d, maximumFractionDigits: d }); }
  function panel() {
    var svg = $('j26-bars');
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    function el(n, a, txt) { var e = document.createElementNS(NS, n); for (var k in a) e.setAttribute(k, a[k]); if (txt != null) e.textContent = txt; svg.appendChild(e); return e; }
    var x0 = 128, x1 = 300, rh = 24, y = 6, max = D.hmax;
    function bar(lab, v, c) {
      el('text', { x: x0 - 6, y: y + 14, 'text-anchor': 'end', 'class': 'j26-bl' }, lab);
      var w = Math.max(1, (x1 - x0) * v / max);
      el('rect', { x: x0, y: y + 3, width: w, height: rh - 9, rx: 2, fill: c });
      el('text', { x: x0 + w + 4, y: y + 14, 'class': 'j26-bv' }, fmt(v, 0)); y += rh;
    }
    var J = D.jackets, three = ['plain', 'dimple', 'halfpipe'];
    if (state.view === 'all') {
      three.forEach(function (j) {
        var b = J[j].bars;
        el('text', { x: 4, y: y + 13, 'class': 'j26-bh' }, NAMES[j]); y += 18;
        bar('CFD', b[0].v, b[0].c); bar('Gnielinski', b[1].v, b[1].c); bar('Insights post', b[b.length - 1].v, b[b.length - 1].c); y += 4;
      });
      $('j26-v-u').textContent = three.map(function (j) { return fmt(J[j].u_cfd, 0); }).join(' / ');
      $('j26-v-q').textContent = three.map(function (j) { return fmt(J[j].q_cfd, 0); }).join(' / ');
      $('j26-v-v').textContent = three.map(function (j) { return fmt(J[j].v, 2); }).join(' / ') + ' m/s';
      $('j26-v-dp').textContent = three.map(function (j) { return fmt(J[j].dp, J[j].dp >= 20 ? 0 : 1); }).join(' / ') + ' Pa/m';
      $('j26-l-u').textContent = 'U, CFD (W/m²K)'; $('j26-l-q').textContent = 'Capacity, CFD (kW)';
      $('j26-note').textContent = 'Readouts in the order plain / dimple / half-pipe. ' + D.note_all;
    } else {
      var d = J[state.view];
      d.bars.forEach(function (r) { bar(r.label, r.v, r.c); });
      $('j26-v-u').textContent = fmt(d.u_cfd, 0) + ' / ' + fmt(d.u_post, 0);
      $('j26-v-q').textContent = fmt(d.q_cfd, 0) + ' / ' + fmt(d.q_post, 0);
      $('j26-v-v').textContent = fmt(d.v, 2) + ' m/s, Re ' + fmt(d.re, 0);
      $('j26-v-dp').textContent = d.dp >= 20 ? fmt(d.dp, 0) + ' Pa/m' : fmt(d.dp, 1) + ' Pa/m';
      $('j26-l-u').textContent = 'U, CFD / post (W/m²K)'; $('j26-l-q').textContent = 'Capacity, CFD / post (kW)';
      $('j26-note').textContent = d.note;
    }
    svg.setAttribute('viewBox', '0 0 340 ' + (y + 6));
  }

  function setView(v, f) {
    state.view = v;
    var fields = v === 'all' ? [] : Object.keys(D.jackets[v].fields);
    state.field = f && fields.indexOf(f) >= 0 ? f : (fields[0] || 'speed');
    Array.prototype.forEach.call(root.querySelectorAll('.j26-tab'), function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-j') === v ? 'true' : 'false'); });
    var fb = $('j26-fields'); fb.innerHTML = '';
    fields.forEach(function (name) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'j26-fld'; b.textContent = D.jackets[v].fields[name].button;
      b.setAttribute('aria-pressed', name === state.field ? 'true' : 'false');
      b.addEventListener('click', function () { pin(); setView(state.view, name); });
      fb.appendChild(b);
    });
    panel(); draw();
  }
  function pin() {
    pinned = true; clearTimeout(idleT);
    if (!reduce) idleT = setTimeout(function () { pinned = false; lastSwitch = performance.now(); }, 60000);
  }
  Array.prototype.forEach.call(root.querySelectorAll('.j26-tab'), function (b) {
    b.addEventListener('click', function () { pin(); setView(b.getAttribute('data-j'), state.field); });
  });

  var last = performance.now();
  function loop(now) {
    raf = null;
    if (!visible) return;
    var dt = Math.min(50, now - last) / 1000; last = now;
    if (!pinned && now - lastSwitch > 7000) { lastSwitch = now; setView(ORDER[(ORDER.indexOf(state.view) + 1) % ORDER.length], 'speed'); }
    if (!reduce) { stepStrip('plain', dt); stepStrip('halfpipe', dt); stepDimple(dt); }
    draw();
    raf = requestAnimationFrame(loop);
  }
  function start() { if (!raf && visible) { last = performance.now(); raf = requestAnimationFrame(loop); } }
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { visible = es[0].isIntersecting && !document.hidden; start(); }, { threshold: 0.05 }).observe(root);
  }
  document.addEventListener('visibilitychange', function () { visible = !document.hidden; start(); });
  initStrip('plain'); initStrip('halfpipe');
  for (var n = 0; n < 220; n++) P.push(spawn({}));
  for (var m = 0; m < 8; m++) { stepStrip('plain', 0.04); stepStrip('halfpipe', 0.04); stepDimple(0.04); }
  setView('plain', 'speed');
  start();
})();
