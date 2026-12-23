/* Physical AI series, Part 5: one delivery, three machines (needs three.js r128 as window.THREE).
   Numbers and verdicts come from #ph5-data, written by content/articles/phys/p5.py. Every pose is a function of time,
   so a loop always repeats the same safe route. Units are metres; heading a means direction (cos a, sin a) in x, z. */
(function () {
  'use strict';
  var fig = document.getElementById('ph5'); if (!fig) return;
  var $ = function (id) { return document.getElementById(id); };
  var D = JSON.parse($('ph5-data').textContent), MV = ['tote', 'pallet', 'shelf'], MC = ['amr', 'fork', 'hum'], PI = Math.PI;
  var stage = $('ph5-stage'), cv = stage.querySelector('canvas'), T = window.THREE, ok = !!T, renderer = null;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var S = { mv: 'tote', mc: 'amr', all: false }, clock = { amr: 0, fork: 0, hum: 0 };
  var TOUR = [['tote', 'amr'], ['pallet', 'fork'], ['shelf', 'hum'], ['tote', 'all'], ['pallet', 'all'], ['shelf', 'all']], tourOn = !reduce, tourK = 0, tourT = 0, idle = 0;

  /* ----- routes: a list of steps becomes timed segments ----- */
  function plan(start, V, steps) {
    var s = { x: start[0], z: start[1], a: start[2], f: start[3] || 0, d: 0 }, t = 0, seg = [], ev = {};
    function add(dt, fn) { seg.push({ t0: t, t1: t + dt, fn: fn, s0: Object.assign({}, s) }); var e = Object.assign({}, s); fn(e, 1, s); s = e; t += dt; }
    steps.forEach(function (q) {
      var k = q[0];
      if (k === 'to') { var L = Math.hypot(q[1] - s.x, q[2] - s.z), sg = Math.cos(s.a) * (q[1] - s.x) + Math.sin(s.a) * (q[2] - s.z) < 0 ? -1 : 1;
        add(L / V + 0.35, function (e, u, b) { e.x = b.x + (q[1] - b.x) * u; e.z = b.z + (q[2] - b.z) * u; e.d = b.d + sg * L * u; e.mv = 1; }); }
      if (k === 'arc') add(Math.abs(q[5] - q[4]) * q[3] / V + 0.35, function (e, u, b) { var p = q[4] + (q[5] - q[4]) * u; e.x = q[1] + q[3] * Math.cos(p); e.z = q[2] + q[3] * Math.sin(p); e.a = p + 1.5 * PI; e.d = b.d + (q[5] > q[4] ? -1 : 1) * Math.abs(q[5] - q[4]) * q[3] * u; });
      if (k === 'turn') add(Math.abs(q[1] - s.a) / 2.6 + 0.2, function (e, u, b) { e.a = b.a + (q[1] - b.a) * u; e.tw = u * 4; e.mv = 0; });
      if (k === 'fork') add(Math.abs(q[1] - s.f) / 0.7 + 0.2, function (e, u, b) { e.f = b.f + (q[1] - b.f) * u; });
      if (k === 'wait') { if (q[2]) { ev[q[2]] = t; ev[q[2] + '1'] = t + q[1]; } add(q[1], function () {}); }
      if (k === 'mark') ev[q[1]] = t;
    });
    return { T: t, ev: ev, at: function (tt) {
      for (var i = 0; i < seg.length - 1 && seg[i].t1 <= tt; i++) {}
      var g = seg[i], u = Math.max(0, Math.min(1, (tt - g.t0) / Math.max(1e-6, g.t1 - g.t0))), e = Object.assign({}, g.s0, { mv: 0, tw: null, sp: Math.sin(PI * u) }); g.fn(e, u * u * (3 - 2 * u), g.s0); return e; } };
  }
  var VA = 3.0, VF = 2.5, VH = 1.5;                          /* the model's 1.2, 1.0 and 0.6 m/s, shown 2.5 times faster */
  var N = -PI / 2, R = {
    tote: {
      amr: plan([9, 13, PI], VA, [['to', 3.75, 13], ['wait', 1.1, 'g'], ['to', 4.5, 13], ['turn', 0], ['to', 10.8, 13], ['wait', 2.6, 'ped'], ['to', 22.25, 13], ['wait', 1.1, 'r'], ['to', 21.5, 13], ['turn', PI], ['to', 9, 13], ['wait', 0.4]]),
      fork: plan([10, 13, PI, 0.7], VF, [['to', 5.65, 13], ['wait', 3.2, 'no'], ['to', 10, 13], ['wait', 1.2]]),
      hum: plan([9, 13, PI], VH, [['to', 3.6, 13], ['wait', 1.4, 'g'], ['turn', 0], ['to', 22.4, 13], ['wait', 1.4, 'r'], ['turn', PI], ['to', 9, 13], ['wait', 0.4]])
    },
    pallet: {
      amr: plan([10, 8, PI], VA, [['to', 4.2, 8], ['wait', 3.2, 'no'], ['to', 10, 8], ['wait', 1.2]]),
      fork: plan([11, 8, PI, 0], VF, [['to', 4.15, 8], ['mark', 'g'], ['mark', 'g1'], ['fork', 0.18], ['to', 15.5, 8], ['arc', 15.5, 10.5, 2.5, -PI / 2, 0], ['to', 18, 6.2], ['fork', 1.08], ['to', 18, 2.55], ['fork', 0.9], ['mark', 'r'], ['mark', 'r1'], ['to', 18, 6.2], ['fork', 0], ['to', 18, 10.5], ['arc', 15.5, 10.5, 2.5, 0, -PI / 2], ['to', 11, 8], ['wait', 0.4]]),
      hum: plan([8, 8, PI], VH, [['to', 3.68, 8], ['wait', 3.2, 'no'], ['turn', 0], ['to', 8, 8], ['turn', PI], ['wait', 0.6]])
    },
    shelf: {
      amr: plan([3, 7.5, N], VA, [['to', 3, 2.0], ['wait', 3.2, 'no'], ['to', 3, 7.5], ['wait', 1.2]]),
      fork: plan([3, 8.2, N, 0.9], VF, [['to', 3, 3.65], ['wait', 3.2, 'no'], ['to', 3, 8.2], ['wait', 1.2]]),
      hum: plan([3, 1.75, N], VH, [['wait', 0.5], ['wait', 1.4, 'g'], ['to', 3, 2.12], ['turn', 0], ['to', 7, 2.12], ['turn', N], ['wait', 1.4, 'r'], ['turn', -PI], ['to', 3, 2.12], ['turn', N], ['to', 3, 1.75], ['wait', 0.2]])
    }
  };
  var LOAD = {                                               /* where the load starts and ends, and how it leaves */
    tote: { p: [2.85, 0.75, 13], d: [23.15, 0.75, 13], a: 0, pre: -1.2, post: 1.0 },
    pallet: { p: [2.6, 0, 8], d: [18, 0.9, 1.0], a: 0, pre: 0, post: 0 },
    shelf: { p: [3, 1.0, 1.0], d: [7, 0.9, 1.37], a: PI / 2, pre: 0, post: 4.0 }
  };
  var OFF = { amr: [0, 0.75], fork: [1.55, 0], hum: [0.44, 1.05] };
  function loadAt(mv, mc, t, s) {
    var L = LOAD[mv], e = R[mv][mc].ev, TT = R[mv][mc].T, o = { x: L.p[0], y: L.p[1], z: L.p[2], a: L.a, k: 1, held: 0 };
    if (e.g === undefined) return o;
    var h = OFF[mc], ax = s.x + Math.cos(s.a) * h[0], az = s.z + Math.sin(s.a) * h[0], ay = h[1] + (mc === 'fork' ? s.f : 0), u;
    if (t < e.g) { o.k = Math.min(1, t / 0.4); u = Math.min(1, t / Math.max(0.1, Math.min(1.4, e.g))); o.x += L.pre * (1 - u); return o; }
    if (t < e.g1) { u = (t - e.g) / (e.g1 - e.g); u = u * u * (3 - 2 * u); o.x += (ax - o.x) * u; o.z += (az - o.z) * u; o.y += (ay - o.y) * u + (mc === 'hum' ? 0.12 * Math.sin(PI * u) : 0); o.held = 1; return o; }
    if (t < e.r) return { x: ax, y: ay, z: az, a: -s.a, k: 1, held: 1 };
    var q = { x: L.d[0], y: L.d[1], z: L.d[2], a: -s.a, k: 1, held: 0 };
    if (t < e.r1) { u = (t - e.r) / (e.r1 - e.r); u = u * u * (3 - 2 * u); q.x = ax + (q.x - ax) * u; q.z = az + (q.z - az) * u; q.y = ay + (q.y - ay) * u; q.held = 1; return q; }
    q.a = -R[mv][mc].at(e.r).a; if (L.post) q.x += L.post * Math.min(1, (t - e.r1) / (mv === 'shelf' ? 3 : 1.5));
    q.k = Math.max(0, Math.min(1, (TT - t) / 0.4)); return q;
  }
  var PED = [13, 15.2, 10.9], VP = 2.3;
  function pedAt(mv, mc, t) {                                /* crosses only while the robot is standing still for it */
    if (mv !== 'tote' || mc !== 'amr') return { x: PED[0], z: PED[1], a: N, d: 0, mv: 0, sp: 0 };
    var e = R.tote.amr.ev, L = PED[1] - PED[2], a0 = e.ped + 0.3, b0 = e.r + 0.2, u;
    if (t < a0) return { x: 13, z: PED[1], a: N, d: 0, mv: 0, sp: 0 };
    if (t < a0 + L / VP) { u = (t - a0) * VP; return { x: 13, z: PED[1] - u, a: N, d: u, mv: 1, sp: 1 }; }
    if (t < b0) return { x: 13, z: PED[2], a: -N, d: 0, mv: 0, sp: 0 };
    u = Math.min(L, (t - b0) * VP); return { x: 13, z: PED[2] + u, a: u < L ? -N : N, d: u, mv: u < L ? 1 : 0, sp: u < L ? 1 : 0 };
  }

  /* ----- 3D parts ----- */
  if (ok) { try { renderer = new T.WebGLRenderer({ canvas: cv, antialias: true, alpha: true }); } catch (e) { ok = false; } }
  if (!ok) { $('ph5-nogl').hidden = false; cv.style.display = 'none'; }
  var scene, camera, G = {}, load = {}, ring = {}, ped, fenceA, fenceF, up;
  function mat(c, op) { return new T.MeshLambertMaterial({ color: c, transparent: !!op, opacity: op || 1, depthWrite: !op }); }
  function box(p, w, h, d, x, y, z, m) { var o = new T.Mesh(new T.BoxGeometry(w, h, d), m); o.position.set(x, y + h / 2, z); p.add(o); return o; }
  function cyl(p, r, h, x, y, z, m, ax) { var o = new T.Mesh(new T.CylinderGeometry(r, r, h, 18), m); o.position.set(x, y, z); if (ax === 'z') o.rotation.x = PI / 2; p.add(o); return o; }
  function wheel(p, r, w, x, z) { var g = new T.Group(); g.position.set(x, r, z); cyl(g, r, w, 0, 0, 0, mat(0x10151d), 'z'); g.add(new T.Mesh(new T.BoxGeometry(r * 1.3, r * 0.3, w + 0.02), mat(0xaab4c2))); p.add(g); return g; }
  function blob(p, w, d) { var o = new T.Mesh(new T.PlaneGeometry(w, d), new T.MeshBasicMaterial({ color: 0, transparent: true, opacity: 0.3, depthWrite: false })); o.rotation.x = -PI / 2; o.position.y = 0.012; p.add(o); }
  function limb(p, r, m) { var o = new T.Mesh(new T.CylinderGeometry(r, r * 0.88, 1, 10), m); p.add(o); return o; }
  function setLimb(o, a, b) { var v = new T.Vector3(b[0] - a[0], b[1] - a[1], b[2] - a[2]), L = v.length(); o.position.set((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2); o.scale.set(1, L, 1); o.quaternion.setFromUnitVectors(up, v.normalize()); }
  function joint(a, b, l1, l2, bend) {                        /* two-bone joint in the plane of travel; bend chooses the side */
    var dx = b[0] - a[0], dy = b[1] - a[1], dz = b[2] - a[2], d = Math.min(l1 + l2 - 0.001, Math.hypot(dx, dy, dz)), q = (l1 * l1 - l2 * l2 + d * d) / (2 * d), h = Math.sqrt(Math.max(0, l1 * l1 - q * q)), L = Math.hypot(dx, dy) || 1;
    return [a[0] + dx / d * q - dy / L * h * bend, a[1] + dy / d * q + dx / L * h * bend, a[2] + dz / d * q];
  }
  function biped(robot, vest) {
    var g = new T.Group(), skin = mat(robot ? 0xE9EDF3 : 0xD9A77F), dark = mat(robot ? 0x3A4557 : 0x26344d), top = mat(robot ? 0xC9D3E0 : vest), o = { g: g };
    var ball = function (r, m) { var b = new T.Mesh(new T.SphereGeometry(r, 14, 10), m); g.add(b); return b; };
    o.tor = limb(g, 0.17, top); o.tor.geometry = new T.CylinderGeometry(0.2, 0.15, 1, 14); o.hip = ball(0.146, dark); o.head = ball(0.12, skin);
    if (robot) { o.face = new T.Mesh(new T.BoxGeometry(0.05, 0.09, 0.17), mat(0x101722)); g.add(o.face); } else { o.hat = new T.Mesh(new T.SphereGeometry(0.135, 14, 8, 0, PI * 2, 0, PI / 2), mat(0xF7D154)); g.add(o.hat); }
    o.L = [-1, 1].map(function (sd) { return { sd: sd, th: limb(g, 0.075, dark), sh: limb(g, 0.06, robot ? skin : dark), ft: box(g, 0.25, 0.07, 0.11, 0, 0, 0, mat(0x151b26)), ua: limb(g, 0.055, top), fa: limb(g, 0.045, skin), sho: ball(0.075, top), kn: ball(0.07, dark), el: ball(0.055, skin), ha: ball(0.055, dark) }; });
    blob(g, 0.6, 0.6); return o;
  }
  function poseBiped(o, s, hold) {                           /* hold: [forward, height of tote base] in the body frame, or null */
    o.g.position.set(s.x, 0, s.z); o.g.rotation.y = -s.a;
    var reach = hold ? Math.max(0, hold[0] - 0.42) : 0, low = hold ? Math.max(0, 0.95 - hold[1]) : 0, lean = Math.min(0.62, reach * 1.05 + low * 0.45), hy = 0.9 - low * 0.16, amp = 0.24 * (s.mv ? Math.min(1, s.sp * 1.6) : 0);
    var sx = Math.sin(lean) * 0.55 - reach * 0.12, sy = hy + Math.cos(lean) * 0.55, hx = -reach * 0.12, tw = s.tw !== null && s.tw !== undefined;
    o.hip.position.set(hx, hy - 0.05, 0); setLimb(o.tor, [hx, hy, 0], [sx, sy + 0.05, 0]); o.head.position.set(sx + 0.05 + Math.sin(lean) * 0.2, sy + 0.25, 0);
    if (o.face) o.face.position.set(o.head.position.x + 0.1, o.head.position.y, 0); if (o.hat) o.hat.position.set(o.head.position.x, o.head.position.y + 0.03, 0);
    var ph = tw ? s.tw : s.d / 0.48;                          /* one step is 0.48 m, so the standing foot does not slide */
    o.L.forEach(function (l) {
      var p = ((ph + (l.sd > 0 ? 1 : 0)) % 2 + 2) % 2, st = p < 1, fx = st ? 1 - 2 * p : -1 + 2 * (p - 1), lift = st ? 0 : Math.sin(PI * (p - 1)) * (tw ? 0.06 : amp * 0.4);
      var ft = [fx * amp, lift + 0.08, l.sd * 0.1], hp = [hx, hy - 0.03, l.sd * 0.1], kn = joint(hp, ft, 0.45, 0.45, 1);
      setLimb(l.th, hp, kn); setLimb(l.sh, kn, ft); l.kn.position.set(kn[0], kn[1], kn[2]); l.ft.position.set(ft[0] + 0.05, lift + 0.035, ft[2]);
      var sh = [sx, sy - 0.02, l.sd * 0.23], ha = hold ? [hold[0], hold[1] + 0.17, l.sd * 0.335] : [sx - fx * amp * 0.8 + 0.06, sy - 0.62, l.sd * 0.27], el = joint(sh, ha, 0.36, 0.36, -1);
      setLimb(l.ua, sh, el); setLimb(l.fa, el, ha); l.sho.position.set(sh[0], sh[1], sh[2]); l.el.position.set(el[0], el[1], el[2]); l.ha.position.set(ha[0], ha[1], ha[2]);
    });
  }
  function tote(c) { var g = new T.Group(), m = mat(c); box(g, 0.4, 0.03, 0.6, 0, 0, 0, m); [0.285, -0.285].forEach(function (z) { box(g, 0.4, 0.27, 0.03, 0, 0.03, z, m); }); [0.185, -0.185].forEach(function (x) { box(g, 0.03, 0.27, 0.54, x, 0.03, 0, m); });
    [[-0.08, -0.15], [0.08, 0], [-0.06, 0.15]].forEach(function (p) { cyl(g, 0.055, 0.16, p[0], 0.13, p[1], mat(0xC8D1DC)); }); return g; }
  function pallet(c, h) { var g = new T.Group(), w = mat(0xB98A55); [-0.46, 0, 0.46].forEach(function (z) { box(g, 1.2, 0.1, 0.08, 0, 0.02, z, w); box(g, 1.2, 0.02, 0.1, 0, 0, z, w); }); for (var i = 0; i < 6; i++) box(g, 0.15, 0.025, 1.0, -0.525 + i * 0.21, 0.12, 0, w);
    box(g, 1.1, h, 0.92, 0, 0.145, 0, mat(c)); [-0.3, 0.3].forEach(function (x) { box(g, 0.04, h + 0.012, 0.935, x, 0.145, 0, mat(0x22304a)); }); return g; }
  function rollTable(x0, x1, z, top, w) { var g = new T.Group(), m = mat(0x4A5F80), x; [-1, 1].forEach(function (k) { box(g, x1 - x0, 0.1, 0.05, (x0 + x1) / 2, top - 0.11, z + k * w / 2, m); });
    for (x = x0 + 0.1; x < x1; x += 0.16) cyl(g, 0.045, w - 0.05, x, top - 0.045, z, mat(0xB9C4D2), 'z'); for (x = x0 + 0.15; x < x1; x += Math.max(1, x1 - x0 - 0.3)) [-1, 1].forEach(function (k) { box(g, 0.07, top - 0.1, 0.07, x, 0, z + k * w / 2, m); }); scene.add(g); }
  function paint(x0, z0, x1, z1, c, op) { var o = new T.Mesh(new T.PlaneGeometry(x1 - x0, z1 - z0), new T.MeshBasicMaterial({ color: c, transparent: true, opacity: op || 1, depthWrite: false })); o.rotation.x = -PI / 2; o.position.set((x0 + x1) / 2, 0.006, (z0 + z1) / 2); scene.add(o); }
  function fence(g, x0, z0, x1, z1, h) { var L = Math.hypot(x1 - x0, z1 - z0), n = Math.max(1, Math.round(L / 1.7)), i, y = mat(0xF2C230), al = Math.abs(x1 - x0) > 0.01;
    for (i = 0; i <= n; i++) box(g, 0.07, h, 0.07, x0 + (x1 - x0) * i / n, 0, z0 + (z1 - z0) * i / n, y);
    [0.45, h - 0.08].forEach(function (yy) { box(g, al ? L : 0.03, 0.05, al ? 0.03 : L, (x0 + x1) / 2, yy, (z0 + z1) / 2, y); }); }
  function build() {
    var i;
    up = new T.Vector3(0, 1, 0); scene = new T.Scene(); camera = new T.PerspectiveCamera(30, 1, 1, 300);
    scene.add(new T.HemisphereLight(0xf0f5ff, 0x2c3a54, 0.95)); var k = new T.DirectionalLight(0xffffff, 0.6); k.position.set(-8, 20, 14); scene.add(k);
    box(scene, 26, 0.2, 24, 13, -0.2, 12, mat(0x4d5b73)); box(scene, 26, 1.1, 0.15, 13, 0, 0.0, mat(0x3a4a66)); box(scene, 0.15, 1.1, 24, 0, 0, 12, mat(0x3a4a66));
    box(scene, 0.1, 2.6, 2.8, 0.05, 0, 8, mat(0x8194b0));                                     /* dock door behind the pallet */
    [12.05, 13.95].forEach(function (z) { paint(3.6, z - 0.04, 22.4, z + 0.04, 0xE6EEF8, 0.75); });
    for (i = 0; i < 6; i++) paint(12.5, 11.7 + i * 0.46, 13.5, 11.92 + i * 0.46, 0xF2C230, 0.8);
    paint(1.7, 7.2, 3.5, 8.8, 0xF2C230, 0.3);
    rollTable(1.2, 3.2, 13, 0.75, 0.7); rollTable(22.8, 24.8, 13, 0.75, 0.7); rollTable(6.6, 11.4, 1.37, 0.9, 0.62);
    box(scene, 1.5, 1.9, 1.5, 12.0, 0, 1.2, mat(0x6D8FB8)); box(scene, 0.04, 0.5, 0.66, 11.24, 0.88, 1.37, mat(0x16202f));        /* washer at the end of the conveyor */
    box(scene, 2.3, 1.7, 1.3, 1.6, 0, 10.9, mat(0x7C93B5)); box(scene, 1.1, 0.7, 0.04, 1.5, 0.75, 11.56, mat(0x1c2838));          /* machining centre */
    box(scene, 2.3, 1.9, 1.3, 23.9, 0, 10.9, mat(0x8C82C9)); box(scene, 1.2, 1.1, 0.04, 23.9, 0.3, 11.56, mat(0x2b2650));         /* finishing booth */
    var sm = mat(0x8FA3C0); [2.15, 3.85].forEach(function (x) { [0.72, 1.2].forEach(function (z) { box(scene, 0.05, 1.9, 0.05, x, 0, z, sm); }); }); [0.4, 1.0, 1.6].forEach(function (y) { box(scene, 1.7, 0.03, 0.52, 3, y - 0.03, 0.96, sm); });
    [[2.5, 0.4], [3.5, 0.4], [2.5, 1.6], [3.5, 1.6]].forEach(function (q, j) { var t = tote([0x5BA3D9, 0x7FB069][j % 2]); t.scale.set(0.9, 0.9, 0.9); t.rotation.y = PI / 2; t.position.set(q[0], q[1], 0.96); scene.add(t); });
    var um = mat(0x3D78C2), bm = mat(0xE8862A); for (i = 0; i <= 4; i++) [0.5, 1.5].forEach(function (z) { box(scene, 0.09, 3.3, 0.09, 14.4 + i * 2.4, 0, z, um); });
    [0.9, 2.4].forEach(function (y) { [0.5, 1.5].forEach(function (z) { box(scene, 9.6, 0.1, 0.06, 19.2, y - 0.1, z, bm); }); });
    for (i = 0; i < 4; i++) [-0.58, 0.58].forEach(function (dx, j) { [0, 0.9, 2.4].forEach(function (y, l) { var x = 15.6 + i * 2.4 + dx; if (l === 1 && Math.abs(x - 18) < 1.2) return; if ((i + j + l) % 4 === 3) return; var p = pallet([0x8E9FB6, 0x7D90AA, 0xA3937A][(i + l) % 3], 0.2 + 0.1 * ((i * 2 + j + l) % 3)); p.rotation.y = PI / 2; p.position.set(x, y, 1); scene.add(p); }); });
    fenceA = new T.Group(); fence(fenceA, 4.6, 11.8, 21.4, 11.8, 0.95); fence(fenceA, 4.6, 14.2, 21.4, 14.2, 0.95); scene.add(fenceA);
    fenceF = new T.Group(); fence(fenceF, 0.4, 4.3, 9.4, 4.3, 1.1); fence(fenceF, 9.4, 2.3, 9.4, 4.3, 1.1); scene.add(fenceF);
    [[2.2, 14.35, N, 0x3F86E8], [23.9, 14.35, N, 0x8E6CDC]].forEach(function (q) { var b = biped(false, q[3]); scene.add(b.g); crew.push(b.g); poseBiped(b, { x: q[0], z: q[1], a: q[2], d: 0, mv: 0, sp: 0 }, null); });
    ped = biped(false, 0xF58A2C); scene.add(ped.g);
    /* mobile robot with a powered roller deck */
    var a = new T.Group(); blob(a, 1.15, 0.8); box(a, 1.0, 0.22, 0.66, 0, 0.09, 0, mat(0xE6EBF2)); box(a, 1.02, 0.07, 0.68, 0, 0.12, 0, mat(0x2C3A52)); box(a, 0.6, 0.34, 0.42, 0, 0.31, 0, mat(0x2C3A52)); box(a, 0.04, 0.04, 0.5, 0.5, 0.24, 0, new T.MeshBasicMaterial({ color: 0x6EF07A }));
    [-1, 1].forEach(function (q) { box(a, 0.96, 0.1, 0.04, 0, 0.64, q * 0.33, mat(0x4A5F80)); }); for (i = 0; i < 6; i++) cyl(a, 0.045, 0.6, -0.4 + i * 0.16, 0.705, 0, mat(0xB9C4D2), 'z');
    var aw = [wheel(a, 0.1, 0.06, 0, 0.34), wheel(a, 0.1, 0.06, 0, -0.34)]; [-0.4, 0.4].forEach(function (x) { [-0.24, 0.24].forEach(function (z) { aw.push(wheel(a, 0.05, 0.05, x, z)); }); }); scene.add(a); G.amr = { g: a, w: aw, r: [0.1, 0.1, 0.05, 0.05, 0.05, 0.05] };
    /* driverless forklift: forks point forward (+x) */
    var f = new T.Group(), fm = mat(0x2FA6A0); blob(f, 2.0, 1.1); box(f, 1.35, 0.75, 0.85, -0.2, 0.14, 0, fm); box(f, 0.8, 0.45, 0.8, -0.42, 0.89, 0, mat(0x277F7B)); box(f, 0.1, 0.5, 0.5, 0.05, 0.9, 0, mat(0x22304a)); cyl(f, 0.09, 0.12, -0.42, 1.4, 0, mat(0x22304a)); cyl(f, 0.06, 0.09, -0.75, 1.385, 0.25, new T.MeshBasicMaterial({ color: 0xF5A032 }));
    [-0.3, 0.3].forEach(function (z) { box(f, 0.09, 2.1, 0.08, 0.72, 0.1, z, mat(0x3a4557)); }); box(f, 0.07, 0.07, 0.68, 0.72, 2.14, 0, mat(0x3a4557)); box(f, 0.24, 0.12, 0.6, 0.58, 0.14, 0, mat(0x3a4557));
    var fk = new T.Group(); box(fk, 0.05, 0.42, 0.72, 0.8, 0.05, 0, mat(0x1b2433)); [-0.24, 0.24].forEach(function (z) { box(fk, 1.2, 0.04, 0.11, 1.42, 0.05, z, mat(0xF5C542)); }); f.add(fk);
    var fw = [wheel(f, 0.2, 0.12, 0.38, 0.44), wheel(f, 0.2, 0.12, 0.38, -0.44), wheel(f, 0.17, 0.12, -0.65, 0.4), wheel(f, 0.17, 0.12, -0.65, -0.4)]; scene.add(f); G.fork = { g: f, fk: fk, w: fw, r: [0.2, 0.2, 0.17, 0.17] };
    G.hum = biped(true); scene.add(G.hum.g);
    MC.forEach(function (c) { var rr = c === 'fork' ? 1.5 : c === 'amr' ? 0.78 : 0.5, o = new T.Mesh(new T.RingGeometry(rr, rr + 0.12, 40), new T.MeshBasicMaterial({ transparent: true, opacity: 0.9, depthWrite: false })); o.rotation.x = -PI / 2; o.position.y = 0.02; scene.add(o); ring[c] = o; });
    load.tote = tote(0xF58A2C); load.pallet = pallet(0xF58A2C, 0.42); load.shelf = tote(0xF58A2C); MV.forEach(function (m) { scene.add(load[m]); });
  }
  var crew = [];
  function pose(mv, mc, t) {
    var s = R[mv][mc].at(t), L = loadAt(mv, mc, t, s), e = R[mv][mc].ev, g = G[mc], vd = D.v[mv][mc].v, no = e.no !== undefined && t > e.no && t < e.no1;
    MC.forEach(function (c) { G[c].g.visible = c === mc; ring[c].visible = c === mc; }); MV.forEach(function (m) { load[m].visible = m === mv; });
    fenceA.visible = mv === 'tote' && mc === 'hum'; fenceF.visible = mv === 'shelf' && mc === 'hum'; crew.forEach(function (p) { p.visible = !fenceA.visible; });
    var o = load[mv]; o.position.set(L.x, L.y, L.z); o.rotation.y = L.a; o.scale.setScalar(Math.max(0.001, L.k));
    if (mc === 'hum') poseBiped(g, s, L.held ? [(L.x - s.x) * Math.cos(s.a) + (L.z - s.z) * Math.sin(s.a), L.y] : no ? [0.48, 0.45] : null);
    else { g.g.position.set(s.x, 0, s.z); g.g.rotation.y = -s.a; g.w.forEach(function (w, i) { w.rotation.z = -s.d / g.r[i]; }); if (g.fk) g.fk.position.y = s.f; }
    var ctr = mc === 'fork' ? 0.6 : 0, rg = ring[mc];
    rg.position.x = s.x + Math.cos(s.a) * ctr; rg.position.z = s.z + Math.sin(s.a) * ctr; rg.material.color.setHex(vd === 'yes' ? 0x8DC63F : vd === 'if' ? 0xF5A032 : 0xFF6B6B); rg.material.opacity = no ? 0.55 + 0.45 * Math.abs(Math.sin((t - e.no) * 5)) : 0.85;
    poseBiped(ped, pedAt(mv, mc, t), null); return s;
  }

  /* ----- view ----- */
  var Wd = 0, Hd = 0, yaw = 0, pitch = 0.62, foc = {}, drag = null;
  function aim(mv, mc, s, w, h, strip, dt) {
    var asp = w / h, V = strip ? { tote: [13, 12.7, 23, 3.6], pallet: [10.4, 5.4, 21, 7.4], shelf: [6.3, 2.0, 12, 4.6] }[mv] : { tote: [s.x, 12.4, asp < 1.2 ? 8.5 : 11.5, 5], pallet: [0, asp < 1.2 ? 5.4 : 6.3, asp < 1.2 ? 10.5 : 14.5, asp < 1.2 ? 7.5 : 9.2], shelf: [asp < 1.2 ? 5 : 6.1, 2.2, asp < 1.2 ? 8.8 : 10.6, 5] }[mv];
    if (mv === 'shelf' && !strip && mc !== 'hum' && asp >= 1.2) V = [5.6, mc === 'fork' ? 4.6 : 4.2, 14, 9];   /* these two drive up from the front */
    var tx = V[0], W = V[2]; if (strip && asp < 4 && mv === 'tote') { W = 12; tx = s.x; } if (strip && asp < 4 && mv === 'shelf') { W = 10; tx = 5.2; } if (mv === 'pallet' && !strip) tx = Math.max(W / 2 + 0.2, Math.min(21.5 - W / 2, s.x + (s.a > PI + 0.1 ? 0 : -1))); if (mv === 'tote' && W < 20) tx = Math.max(W / 2 + 0.3, Math.min(25.6 - W / 2, tx));
    var key = mc + strip, f = foc[key]; if (!f || f.mv !== mv) f = foc[key] = { mv: mv, x: tx }; f.x += (tx - f.x) * (dt ? 1 - Math.exp(-dt * 3) : 1);
    camera.fov = strip ? 11 : 30; var th = Math.tan(camera.fov * PI / 360), dist = Math.max(W / (2 * th * asp), V[3] / (2 * th));
    camera.aspect = asp; camera.position.set(f.x + dist * Math.cos(pitch) * Math.sin(yaw), 0.7 + dist * Math.sin(pitch), V[1] + dist * Math.cos(pitch) * Math.cos(yaw)); camera.lookAt(f.x, 0.7, V[1]); camera.updateProjectionMatrix();
  }
  var chips = MC.map(function () { var c = document.createElement('span'); c.className = 'ph5-chip'; stage.appendChild(c); return c; });
  function resize() { var r = stage.getBoundingClientRect(); Wd = r.width; Hd = r.height; if (!ok) return; renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); renderer.setSize(Wd, Hd, false); }
  function render(dt) {
    if (!ok || !Wd) return; renderer.setScissorTest(false); renderer.setViewport(0, 0, Wd, Hd); renderer.clear(); renderer.setScissorTest(true);
    (S.all ? MC : [S.mc]).forEach(function (c, i, L) { var h = Hd / L.length, y = Hd - (i + 1) * h, gap = i < L.length - 1 ? 2 : 0, s = pose(S.mv, c, clock[c] % R[S.mv][c].T); aim(S.mv, c, s, Wd, h, L.length > 1, dt); renderer.setViewport(0, y, Wd, h); renderer.setScissor(0, y + gap, Wd, h - gap); renderer.render(scene, camera); });
  }
  var MARK = { yes: '\u2713', 'if': '!', no: '\u2715' }, WORD = { yes: 'Yes', 'if': 'Only if', no: 'No' };
  function f1(x) { return x.toFixed(1); }
  function ui() {
    var m = D.moves[S.mv], all = S.all;
    chips.forEach(function (c, i) { var k = all ? MC[i] : S.mc, v = D.v[S.mv][k].v; c.hidden = !all && i > 0; c.className = 'ph5-chip is-' + v; c.style.top = all ? 'calc(' + ((S.mv === 'shelf' ? i + 1 : i) * 100 / 3) + '% ' + (S.mv === 'shelf' ? '- 38px)' : '+ 10px)') : '10px'; c.style.left = all && S.mv === 'shelf' ? 'auto' : ''; c.style.right = all && S.mv === 'shelf' ? '10px' : ''; c.innerHTML = '<b aria-hidden="true">' + MARK[v] + '</b>' + D.names[k] + ': ' + D.v[S.mv][k].s; });
    $('ph5-cells').hidden = all; $('ph5-cmp').hidden = !all;
    if (!all) {
      var q = D.v[S.mv][S.mc], can = q.v !== 'no';
      $('ph5-can').textContent = WORD[q.v]; $('ph5-n').textContent = can ? m.n : 'None'; $('ph5-t').textContent = can ? f1(q.trip) + ' min' : '-'; $('ph5-m').textContent = can ? Math.round(q.min) + ' min' : '-'; $('ph5-b').textContent = can ? Math.round(q.busy) + '%' : '-';
      $('ph5-p').textContent = Math.round(m.person) + ' min';
    } else $('ph5-cmp').innerHTML = '<tbody><tr><th scope="col">Machine</th><th scope="col">Can it?</th><th scope="col">Minutes a trip</th><th scope="col">Minutes a shift</th></tr>' + MC.map(function (k) { var q = D.v[S.mv][k], can = q.v !== 'no'; return '<tr><th scope="row">' + D.names[k] + '</th><td>' + WORD[q.v] + '</td><td>' + (can ? f1(q.trip) : '-') + '</td><td>' + (can ? Math.round(q.min) : '-') + '</td></tr>'; }).join('') + '<tr><th scope="row">A person today</th><td>Yes</td><td>' + f1(m.ptrip) + '</td><td>' + Math.round(m.person) + '</td></tr></tbody>';
    $('ph5-say').textContent = all ? m.all : D.v[S.mv][S.mc].why;
    fig.querySelectorAll('[data-mv]').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.mv === S.mv ? 'true' : 'false'); });
    fig.querySelectorAll('[data-mc]').forEach(function (b) { b.setAttribute('aria-pressed', (b.dataset.mc === 'all' ? all : !all && b.dataset.mc === S.mc) ? 'true' : 'false'); });
  }
  function still(c) { var r = R[S.mv][c], e = r.ev; return e.no !== undefined ? e.no + 1 : e.g1 + (e.r - e.g1) * 0.35; }
  function reset() { MC.forEach(function (c) { clock[c] = reduce ? still(c) : 0; }); }
  var running = false, last = 0;
  function pick(mv, mc) { S.mv = mv; S.all = mc === 'all'; if (!S.all) S.mc = mc; reset(); ui(); if (!running) render(0); }
  fig.querySelectorAll('.ph-btn').forEach(function (b) { b.addEventListener('click', function () { tourOn = false; idle = 0; pick(b.dataset.mv || S.mv, b.dataset.mc || (S.all ? 'all' : S.mc)); }); });
  cv.addEventListener('pointerdown', function (e) { drag = [e.clientX, e.clientY, yaw, pitch]; try { cv.setPointerCapture(e.pointerId); } catch (x) {} });
  cv.addEventListener('pointermove', function (e) { if (!drag) return; idle = 0; tourOn = false; yaw = Math.max(-0.7, Math.min(0.9, drag[2] - (e.clientX - drag[0]) * 0.006)); pitch = Math.max(0.3, Math.min(1.35, drag[3] + (e.clientY - drag[1]) * 0.005)); if (!running) render(0); });
  ['pointerup', 'pointercancel'].forEach(function (n) { cv.addEventListener(n, function () { drag = null; }); });
  function frame(ts) {
    if (!running) return; var dt = Math.max(0, Math.min(0.05, (ts - last) / 1000 || 0)); last = ts;
    MC.forEach(function (c) { clock[c] += dt; });
    if (tourOn) { tourT += dt; if (tourT > (S.all ? 20 : R[S.mv][S.mc].T)) { tourT = 0; tourK = (tourK + 1) % TOUR.length; pick(TOUR[tourK][0], TOUR[tourK][1]); } }
    else { idle += dt; if (idle > 60) { tourOn = true; tourT = 0; tourK = 0; yaw = 0; pitch = 0.62; pick(TOUR[0][0], TOUR[0][1]); } }
    render(dt); requestAnimationFrame(frame);
  }
  function go(v) { if (v && !running && !reduce && ok) { running = true; last = performance.now(); requestAnimationFrame(frame); } else if (!v) running = false; }
  if (ok) build(); resize(); reset(); ui(); render(0);
  if (window.ResizeObserver) new ResizeObserver(function () { resize(); render(0); }).observe(stage); else window.addEventListener('resize', function () { resize(); render(0); });
  var seen = false, held = false; if (window.IntersectionObserver) new IntersectionObserver(function (en) { seen = en[0].isIntersecting; go(seen && !document.hidden && !held); }, { threshold: 0.05 }).observe(stage); else go(true);
  document.addEventListener('visibilitychange', function () { go(seen && !document.hidden && !held); });
  fig.ph5show = function (mv, mc, t) { held = true; running = false; tourOn = false; foc = {}; pick(mv, mc); MC.forEach(function (c) { clock[c] = t * R[mv][c].T; }); foc = {}; render(0); };   /* freezes one moment, for checks */
})();
