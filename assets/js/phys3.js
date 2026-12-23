/* Physical AI series, Part 3: one pick cell under changing conditions (needs three.js r128 as window.THREE).
   The success rate uses the formula and constants of content/articles/phys/p3.py (#ph3-data). An illustration, not data.
   Each attempt is drawn at random with that rate. A miss is shown as a reach beside the part (light, position) or a slip (oil). */
(function () {
  'use strict';
  var fig = document.getElementById('ph3'); if (!fig) return;
  var $ = function (id) { return document.getElementById('ph3-' + id); };
  var D = JSON.parse($('data').textContent), KEYS = ['light', 'oil', 'pos'], N = D.top;
  var stage = $('stage'), cv = stage.querySelector('canvas');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var WORDS = { light: ['As in the demo', 'A little dimmer', 'Dim bay', 'Low sun', 'Glare on the metal'], oil: ['Dry', 'Thin film', 'Light oil', 'Oily', 'Dripping'], pos: ['0 mm', '5 mm', '10 mm', '15 mm', '20 mm'] };
  var S = { t: 'one', light: 0, oil: 0, pos: 0 }, TOUR = [['one', 'demo'], ['one', 'night'], ['varied', 'night'], ['varied', 'demo']], STEP_S = 24;
  var tourOn = !reduce, tourK = 0, tourT = 0, pauseT = 0, log = [];

  function loss(k) { return D.loss[S.t][k] * S[k] / N; }
  function rate() { return KEYS.reduce(function (s, k) { return s * (1 - loss(k)); }, D.base[S.t]); }
  function cause() {                                   /* which condition caused this miss, in proportion to its loss */
    var w = KEYS.map(loss), r = Math.random() * (w[0] + w[1] + w[2]);
    if (w[0] + w[1] + w[2] === 0) return 'pos';
    return r < w[0] ? 'light' : r < w[0] + w[1] ? 'oil' : 'pos';
  }
  function same(c) { return KEYS.every(function (k) { return S[k] === D[c][k]; }); }
  function pct(x, d) { return (100 * x).toFixed(d) + '%'; }

  function say() {
    var worst = KEYS.slice().sort(function (a, b) { return loss(b) - loss(a); })[0], nm = { light: 'the light', oil: 'the oil on the parts', pos: 'the part position' };
    if (KEYS.every(function (k) { return !S[k]; })) return S.t === 'one' ? 'Demo conditions match the simulation, so the robot looks almost perfect. Nothing here warns you about your own floor.' : 'In demo conditions this robot looks slightly worse than the one trained on a single perfect simulation. Move it to your floor before you judge.';
    return (S.t === 'one' ? 'This robot has only met one light, one friction and exact part positions. ' : 'This robot practised with many lights, frictions and positions, so your floor is less of a surprise. ') + 'The largest loss now comes from ' + nm[worst] + (S.t === 'one' ? '.' : '; real data from your site and a tidier pick point would help next.');
  }
  function ui() {
    var p = rate(), c20 = Math.pow(p, 20);
    $('rate').textContent = pct(p, 1); $('miss').textContent = (480 * (1 - p)).toFixed(0); $('20').textContent = c20 < 0.01 ? 'Under 1%' : pct(c20, 0);
    KEYS.forEach(function (k) { var el = $(k); el.value = S[k]; el.setAttribute('aria-valuetext', WORDS[k][S[k]]); $(k + '-o').textContent = WORDS[k][S[k]]; });
    fig.querySelectorAll('[data-t]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-t') === S.t ? 'true' : 'false'); });
    fig.querySelectorAll('[data-c]').forEach(function (b) { b.setAttribute('aria-pressed', same(b.getAttribute('data-c')) ? 'true' : 'false'); });
    var t = say(); if ($('say').textContent !== t) $('say').textContent = t;
  }
  function dots() {
    $('dots').innerHTML = log.map(function (g) { return g ? '<i>✓</i>' : '<i class="x">×</i>'; }).join('');
    var g = log.filter(Boolean).length; $('lastlab').textContent = log.length ? 'Latest picks: ' + g + ' of ' + log.length : 'Latest picks';
  }
  function add(g) { log.push(g); if (log.length > 20) log.shift(); dots(); }
  function chip(t, c) { var e = $('chip'); e.textContent = t; e.className = 'ph3-chip' + (c ? ' ' + c : ''); }

  /* ----- 3D ----- */
  var T = window.THREE, ok = !!T, R = null;
  if (ok) { try { R = new T.WebGLRenderer({ canvas: cv, antialias: true, alpha: true }); } catch (e) { ok = false; } }
  if (!ok) { cv.style.display = 'none'; $('nogl').hidden = false; $('chip').hidden = true; }
  var scene, cam, key, hemi, lampM, arm = {}, parts = [], glare = [], oilM, partM, missRing, Wd = 1, Hd = 1;
  var TOP = 0.8, PW = 0.36, PH = 0.2, PD = 0.3, SX = 0.7, SZ = 0.75, CZ = 1.5, SHY = 1.5, LA = 1.5, LB = 1.45, TOOL = 0.62, BASE = TOP + 0.05;
  function slot(side, i) { return { x: side * 1.05 + ((i % 3) - 1) * SX, z: CZ + (i < 3 ? 0.5 : -0.5) * SZ }; }
  function ph(c, o) { o = o || {}; return new T.MeshPhongMaterial({ color: c, shininess: o.sh || 18, specular: o.sp || 0x222222, transparent: o.op !== undefined, opacity: o.op === undefined ? 1 : o.op, emissive: o.em || 0 }); }
  function mesh(g, m, x, y, z, parent, cast) { var o = new T.Mesh(g, m); o.position.set(x, y, z); o.castShadow = cast !== false; o.receiveShadow = true; (parent || scene).add(o); return o; }
  function bx(w, h, d, x, y, z, m, parent, cast) { return mesh(new T.BoxGeometry(w, h, d), m, x, y + h / 2, z, parent, cast); }
  function cyl(r1, r2, h, x, y, z, m, parent) { return mesh(new T.CylinderGeometry(r1, r2, h, 24), m, x, y, z, parent); }
  var UP, vd;
  function between(o, a, b) { vd.subVectors(b, a); o.position.copy(a).addScaledVector(vd, 0.5); o.scale.y = vd.length(); o.quaternion.setFromUnitVectors(UP, vd.normalize()); }
  function build() {
    UP = new T.Vector3(0, 1, 0); vd = new T.Vector3();
    scene = new T.Scene(); cam = new T.PerspectiveCamera(30, 1, 0.1, 60);
    R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap;
    hemi = new T.HemisphereLight(0xe8f0ff, 0x33415c, 0.75); scene.add(hemi);
    key = new T.DirectionalLight(0xffffff, 0.8); key.position.set(1.5, 7, 4.5); key.target.position.set(0, 0.8, 1.2); key.castShadow = true; key.shadow.mapSize.set(1024, 1024);
    var sc = key.shadow.camera; sc.left = -4; sc.right = 4; sc.top = 4; sc.bottom = -4; sc.near = 0.5; sc.far = 18; key.shadow.bias = -0.002; scene.add(key); scene.add(key.target);
    var floor = mesh(new T.CircleGeometry(9, 64), ph(0x22365a), 0, 0, 0.9, null, false); floor.rotation.x = -Math.PI / 2;
    var steel = ph(0x7f92ad), dark = ph(0x3a4a63), wood = ph(0x55688a), body = ph(0xE8EDF4, { sh: 50, sp: 0x555555 }), joint = ph(0x0B6FA4, { sh: 50, sp: 0x446688 });
    bx(4.6, 0.1, 1.95, 0, TOP - 0.1, CZ, wood);
    [-2.15, 2.15].forEach(function (x) { [0.65, 2.35].forEach(function (z) { bx(0.12, TOP - 0.1, 0.12, x, 0, z, dark); }); });
    /* two trays: a floor plate and four rims */
    [-1, 1].forEach(function (s) {
      var c = s * 1.05, m = ph(s < 0 ? 0x2f4a78 : 0x3f5f2a);
      bx(2.14, 0.05, 1.5, c, TOP, CZ, m);
      bx(2.14, 0.13, 0.04, c, TOP, CZ - 0.75, m); bx(2.14, 0.13, 0.04, c, TOP, CZ + 0.75, m); bx(0.04, 0.13, 1.5, c - 1.05, TOP, CZ, m); bx(0.04, 0.13, 1.5, c + 1.05, TOP, CZ, m);
      for (var i = 0; i < 6; i++) {                    /* taught position, drawn as a thin outline */
        var q = slot(s, i), e = new T.LineSegments(new T.EdgesGeometry(new T.PlaneGeometry(PW + 0.05, PD + 0.05)), new T.LineBasicMaterial({ color: 0xBFD2EA }));
        e.rotation.x = -Math.PI / 2; e.position.set(q.x, BASE + 0.006, q.z); scene.add(e);
      }
    });
    /* frame with the lamp and the camera */
    [-2.42, 2.42].forEach(function (x) { bx(0.09, 3.6, 0.09, x, 0, CZ, steel); }); bx(4.93, 0.09, 0.09, 0, 3.6, CZ, steel);
    bx(0.08, 0.2, 0.08, -1.05, 3.4, CZ, steel); bx(0.34, 0.2, 0.24, -1.05, 3.2, CZ, dark); cyl(0.07, 0.09, 0.1, -1.05, 3.15, CZ, ph(0x0a1220, { sh: 90, sp: 0xffffff }));
    bx(0.08, 0.12, 0.08, 1.5, 3.48, CZ, steel); bx(1.0, 0.09, 0.26, 1.5, 3.39, CZ, dark); lampM = new T.MeshBasicMaterial({ color: 0xffffff }); mesh(new T.BoxGeometry(0.94, 0.03, 0.2), lampM, 1.5, 3.375, CZ, null, false);
    var cone = mesh(new T.ConeGeometry(1.27, 2.2, 4, 1, true), new T.MeshBasicMaterial({ color: 0x8fd0ff, transparent: true, opacity: 0.07, side: T.DoubleSide, depthWrite: false }), -1.05, 2.02, CZ, null, false); cone.rotation.y = Math.PI / 4; cone.receiveShadow = false;
    /* arm */
    cyl(0.42, 0.46, 0.12, 0, 0.06, 0, dark); cyl(0.24, 0.3, 1.1, 0, 0.67, 0, body); cyl(0.3, 0.3, 0.16, 0, 1.2, 0, joint);
    arm.sh = mesh(new T.SphereGeometry(0.27, 24, 18), joint, 0, SHY, 0); cyl(0.2, 0.24, 0.24, 0, 1.36, 0, body);
    arm.up = mesh(new T.CylinderGeometry(0.14, 0.18, 1, 20), body, 0, 0, 0); arm.el = mesh(new T.SphereGeometry(0.2, 24, 18), joint, 0, 0, 0);
    arm.fo = mesh(new T.CylinderGeometry(0.1, 0.13, 1, 20), body, 0, 0, 0); arm.wr = mesh(new T.SphereGeometry(0.145, 20, 16), joint, 0, 0, 0);
    arm.tool = new T.Group(); scene.add(arm.tool);        /* origin at the finger tips, wrist at y = TOOL */
    cyl(0.08, 0.09, 0.22, 0, 0.5, 0, body, arm.tool); bx(0.66, 0.13, 0.17, 0, 0.29, 0, dark, arm.tool);
    arm.f = [-1, 1].map(function (s) { return bx(0.05, 0.31, 0.11, s * 0.25, 0, 0, ph(0xF2A23A), arm.tool); });
    /* parts: blocks with a bored hole, with an oil film and a glare spot */
    partM = ph(0xC3CCD8, { sh: 90, sp: 0xffffff }); oilM = new T.MeshPhongMaterial({ color: 0x2b1d05, transparent: true, opacity: 0, shininess: 120, specular: 0xffcc66, depthWrite: false });
    var tx = (function () { var c = document.createElement('canvas'); c.width = c.height = 64; var g = c.getContext('2d'), r = g.createRadialGradient(32, 32, 0, 32, 32, 32); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(0.25, 'rgba(255,236,190,.75)'); r.addColorStop(1, 'rgba(255,220,150,0)'); g.fillStyle = r; g.fillRect(0, 0, 64, 64); return new T.CanvasTexture(c); })();
    for (var i = 0; i < 6; i++) {
      var g = new T.Group(); scene.add(g);
      bx(PW, PH, PD, 0, -PH / 2, 0, partM, g); var h = mesh(new T.CircleGeometry(0.065, 20), new T.MeshBasicMaterial({ color: 0x27344a }), 0, PH / 2 + 0.003, 0, g, false); h.rotation.x = -Math.PI / 2;
      var o = mesh(new T.CircleGeometry(0.135, 24), oilM, 0.03, PH / 2 + 0.006, 0, g, false); o.rotation.x = -Math.PI / 2;
      var gl = new T.Sprite(new T.SpriteMaterial({ map: tx, transparent: true, opacity: 0, blending: T.AdditiveBlending, depthWrite: false })); gl.scale.set(0.62, 0.62, 1); gl.position.set(-0.08, PH / 2 + 0.05, 0.05); g.add(gl); glare.push(gl);
      parts.push({ g: g, i: i, done: false, jx: 0, jz: 0, jr: 0 });
    }
    missRing = mesh(new T.RingGeometry(0.3, 0.36, 32), new T.MeshBasicMaterial({ color: 0xFF9A6B, side: T.DoubleSide, transparent: true, opacity: 0.95 }), 0, 0, 0, null, false); missRing.rotation.x = -Math.PI / 2; missRing.visible = false;
  }
  var P = { x: 0, y: 1.9, z: 1.7 }, grip = 0.25, yaw = 0;
  var A, B, C;
  function pose() {                                     /* two-link arm: base turns, elbow up, tool always vertical */
    A = A || new T.Vector3(0, SHY, 0); B = B || new T.Vector3(); C = C || new T.Vector3();
    C.set(P.x, P.y + TOOL, P.z);
    var r = Math.hypot(P.x, P.z), h = C.y - SHY, d = Math.min(LA + LB - 0.001, Math.hypot(r, h)), th = Math.atan2(h, r) + Math.acos(Math.max(-1, Math.min(1, (LA * LA + d * d - LB * LB) / (2 * LA * d))));
    var er = LA * Math.cos(th); B.set(er * P.x / r, SHY + LA * Math.sin(th), er * P.z / r);
    between(arm.up, A, B); between(arm.fo, B, C); arm.el.position.copy(B); arm.wr.position.copy(C);
    arm.tool.position.set(P.x, P.y, P.z); arm.tool.rotation.y = yaw; arm.f[0].position.x = -grip; arm.f[1].position.x = grip;
  }
  function look() {                                     /* show the conditions */
    if (!ok) return;
    var l = S.light / N, o = S.oil / N;
    hemi.intensity = 0.62 - 0.2 * l; key.intensity = 0.6 + 0.1 * l; key.color.setRGB(1, 1 - 0.28 * l, 1 - 0.6 * l); key.position.set(1.5 - 7 * l, 7 - 4 * l, 4.5 - 0.8 * l);
    lampM.color.setRGB(1 - 0.6 * l, 1 - 0.62 * l, 1 - 0.65 * l); oilM.opacity = o * 0.85; partM.color.setRGB(0.68 - 0.14 * o, 0.72 - 0.2 * o, 0.77 - 0.32 * o);
    glare.forEach(function (g) { g.material.opacity = l * 0.95; });
    parts.forEach(function (p) { if (!p.done && p !== held && !p.fall) home(p); });
  }
  function home(p) { var q = slot(-1, p.i), e = S.pos / N; p.g.position.set(q.x + p.jx * 0.08 * e, BASE + PH / 2, q.z + p.jz * 0.08 * e); p.g.rotation.y = p.jr * 0.32 * e; }

  /* ----- motion: a list of moves; each has a target, a duration and an action at its end ----- */
  var q = [], cur = null, held = null, k = 0, placed = 0, H = 1.75;
  function move(x, y, z, d, o) { o = o || {}; return { x: x, y: y, z: z, d: d, g: o.g, r: o.r, f: o.f }; }
  function batch() {
    parts.forEach(function (p) { p.done = false; p.fall = 0; var a = Math.random() * 6.283; p.jx = Math.cos(a); p.jz = Math.sin(a); p.jr = Math.random() < 0.5 ? -1 : 1; home(p); }); k = 0; placed = 0; held = null; missRing.visible = false;
  }
  var stale = false;                                    /* a pick decided under old settings: finish it, but do not count or explain it */
  function said(t, c) { if (!stale) chip(t, c); }
  function count(v) { if (!stale) add(v); }
  function plan() {
    stale = false;
    if (k >= 6) { batch(); q.push(move(0, 1.9, 1.7, 0.5, { g: 0.25, r: 0 })); return; }
    var p = parts[k++], pos = p.g.position, good = Math.random() < rate(), why = good ? '' : cause(), y = BASE + 0.02, x = pos.x, z = pos.z, r = p.g.rotation.y;
    missRing.visible = false; chip('Reaching for a part');
    if (good || why === 'oil') {
      q.push(move(x, H, z, 0.8, { g: 0.25, r: r }), move(x, y, z, 0.55, { g: 0.25 }), move(x, y, z, 0.25, { g: PW / 2 + 0.025, f: function () { held = p; said('Lifting the part'); } }));
      if (good) {
        var s = slot(1, placed++);
        q.push(move(x, H, z, 0.5), move(s.x, H, s.z, 0.95, { r: 0 }), move(s.x, y, s.z, 0.5), move(s.x, y, s.z, 0.2, { g: 0.25, f: function () { held = null; p.done = true; p.g.position.y = BASE + PH / 2; count(1); said('Placed', 'is-ok'); } }), move(s.x, H, s.z, 0.4));
      } else q.push(move(x, y + 0.5, z, 0.35, { f: function () { held = null; p.fall = 0.001; miss(p, 'Missed: oily part slipped'); } }), move(x, H, z, 0.35), move(x, H, z, 0.8));
    } else {                                            /* closes on air in the gap between the two rows */
      q.push(move(x, H, CZ, 0.8, { g: 0.25, r: 0 }), move(x, y, CZ, 0.55), move(x, y, CZ, 0.3, { g: 0.03, f: function () { miss(p, why === 'light' ? 'Missed: camera misread the part' : 'Missed: part was not where expected'); } }), move(x, H, CZ, 0.5), move(x, H, CZ, 0.7));
    }
  }
  function miss(p, t) { count(0); said(t, 'is-miss'); missRing.position.set(p.g.position.x, BASE + 0.012, p.g.position.z); missRing.visible = true; }
  function start() {
    cur = q.shift(); if (!cur) { plan(); cur = q.shift(); }
    cur.t = 0; cur.a0 = Math.atan2(P.x, P.z); cur.r0 = Math.hypot(P.x, P.z); cur.y0 = P.y; cur.a1 = Math.atan2(cur.x, cur.z); cur.r1 = Math.hypot(cur.x, cur.z); cur.g0 = grip; cur.w0 = yaw; cur.x0 = P.x; cur.z0 = P.z;
  }
  function step(dt) {
    if (!cur) start();
    cur.t += dt; var u = Math.min(1, cur.t / cur.d), e = u * u * (3 - 2 * u), a = cur.a0 + (cur.a1 - cur.a0) * e, r = cur.r0 + (cur.r1 - cur.r0) * e;
    P.x = r * Math.sin(a); P.z = r * Math.cos(a); P.y = cur.y0 + (cur.y - cur.y0) * e;
    if (cur.g !== undefined) grip = cur.g0 + (cur.g - cur.g0) * e;
    if (cur.r !== undefined) yaw = cur.w0 + (cur.r - cur.w0) * e;
    if (held) { held.g.position.set(P.x, P.y - 0.02 + PH / 2, P.z); held.g.rotation.y = yaw; }
    parts.forEach(function (p) { if (p.fall) { p.fall += dt; p.g.position.y -= 9 * p.fall * dt; if (p.g.position.y <= BASE + PH / 2) { p.g.position.y = BASE + PH / 2; p.fall = 0; } } });
    if (u >= 1) { var f = cur.f; cur = null; if (f) f(); }
  }
  function resize() {
    if (!ok) return; var b = stage.getBoundingClientRect(); Wd = b.width; Hd = b.height; if (!Wd) return;
    R.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); R.setSize(Wd, Hd, false); cam.aspect = Wd / Hd;
    var d = Math.max(8.4, 3.05 / (Math.tan(15 * Math.PI / 180) * cam.aspect)); cam.position.set(0.22 * d, 1.75 + 0.36 * d, 0.95 + 0.9 * d); cam.lookAt(0, 1.72, 0.95); cam.updateProjectionMatrix();
  }
  function render() { if (ok) { pose(); R.render(scene, cam); } }

  /* ----- controls, tour, loop ----- */
  var running = false;
  function changed() {
    log = []; if (running && (cur || q.length)) { stale = true; chip('Finishing the last pick'); }
    if (reduce || !ok) for (var i = 0; i < 20; i++) log.push(Math.random() < rate() ? 1 : 0);   /* no motion: show 20 drawn picks */
    dots(); ui(); look(); if (!running) render();
  }
  function stay() { tourOn = false; pauseT = 0; }
  function go(t, c) { S.t = t; KEYS.forEach(function (x) { S[x] = D[c][x]; }); changed(); }
  fig.querySelectorAll('[data-t]').forEach(function (b) { b.addEventListener('click', function () { stay(); S.t = b.getAttribute('data-t'); changed(); }); });
  fig.querySelectorAll('[data-c]').forEach(function (b) { b.addEventListener('click', function () { stay(); go(S.t, b.getAttribute('data-c')); }); });
  KEYS.forEach(function (x) { $(x).addEventListener('input', function () { stay(); S[x] = +this.value; changed(); }); });
  var last = 0, vis = true;
  function frame(ts) {
    if (!running) return; var dt = Math.max(0, Math.min(0.05, (ts - last) / 1000 || 0)); last = ts;
    if (ok) step(dt);
    if (tourOn) { tourT += dt; if (tourT > STEP_S) { tourT = 0; tourK = (tourK + 1) % TOUR.length; go(TOUR[tourK][0], TOUR[tourK][1]); } }
    else { pauseT += dt; if (pauseT > 60) { tourOn = true; tourT = 0; tourK = 0; go(TOUR[0][0], TOUR[0][1]); } }
    render(); requestAnimationFrame(frame);
  }
  function run(v) { if (reduce || !ok) return; if (v && !running) { running = true; last = performance.now(); requestAnimationFrame(frame); } else if (!v) running = false; }
  if (ok) { build(); batch(); resize(); if (reduce) { held = parts[1]; P = { x: -1.05, y: 1.35, z: CZ + SZ / 2 }; grip = PW / 2 + 0.025; held.g.position.set(P.x, P.y - 0.02 + PH / 2, P.z); chip('Lifting a part'); } }
  changed();
  window.addEventListener('resize', function () { resize(); if (!running) render(); });
  if (ok && !reduce) {
    if ('IntersectionObserver' in window) new IntersectionObserver(function (en) { vis = en[en.length - 1].isIntersecting; run(vis && !document.hidden); }).observe(stage); else run(true);
    document.addEventListener('visibilitychange', function () { run(vis && !document.hidden); });
  }
})();
