/* Physical AI series, Part 6: three inspection robots in the example plant (three.js r128).
   Metres; x to the right, z towards the viewer. Each robot follows one closed path of waypoints; a waypoint can be a stop.
   Texts, sensors and readings come from content/articles/phys/p6.py (#ph6-data). */
(function () {
  'use strict';
  var fig = document.getElementById('ph6'); if (!fig) return;
  var $ = function (id) { return document.getElementById(id); };
  var D = JSON.parse($('ph6-data').textContent), stage = $('ph6-stage'), cv = $('ph6-cv'), pop = $('ph6-pop');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var CAN = { y: 'Yes', p: 'In part', n: 'No' };
  var S = { r: 0, s: 0 }, tour = !reduce, hold = false, idle = 0;
  var T = window.THREE, ok = !!T, renderer, scene, camera, model, W = 1, H = 1;
  if (ok) { try { renderer = new T.WebGLRenderer({ canvas: cv, antialias: true, alpha: true }); } catch (e) { ok = false; } }
  if (!ok) { $('ph6-nogl').hidden = false; cv.style.display = 'none'; }

  /* ----- paths: [x, y, z, {stop, yaw}] ----- */
  var TX = -8.5, TZ = -3, TR = 2.6, WALL = TZ - TR + 0.03;
  var PATH = [
    { v: 1.7, pts: [[-10.5, 0, 5.2], [-4, 0, 5.2], [-4, 0, 3.7, { s: 0, yaw: Math.PI }], [-2.8, 0, 3.7], [-2.8, 0, 2.2, { s: 1, yaw: Math.PI * 0.75 }], [-2.8, 0, 3.7], [3, 0, 3.7], [3, 0, -0.9], [6, 0, -0.9, { s: 2, yaw: Math.PI }], [7.1, 0, -0.9], [7.1, 0, 2.2, { s: 3, yaw: Math.PI / 2 }], [7.1, 0, 5.2]] },
    { v: 3.6, pts: [[-5.5, 0.52, 5.6], [-5.5, 7, 5.6], [3, 7, -4.4], [3, 5.5, -5.0, { s: 4, yaw: Math.PI }], [3, 7, -4.4], [TX, 7, 2.2], [TX, 0.62, 2.2], [TX, 0.62, -1.8], [TX, 2.7, -3.4, { s: 5, yaw: Math.PI }], [TX, 0.62, -1.8], [TX, 0.62, 2.2], [TX, 7, 2.2], [-5.5, 7, 5.6]] },
    { v: 1.1, pts: [[TX, 0, 2.4], [TX, 0, WALL + 0.42], [TX, 0.42, WALL], [TX, 2.7, WALL, { s: 5 }], [TX, 0.42, WALL], [TX, 0, WALL + 0.42]] }
  ];
  PATH.forEach(function (p) {
    p.d = [0]; for (var i = 1; i <= p.pts.length; i++) { var a = p.pts[i - 1], b = p.pts[i % p.pts.length]; p.d.push(p.d[i - 1] + Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2])); }
    p.len = p.d[p.pts.length]; p.stops = []; p.pts.forEach(function (q, i) { if (q[3]) p.stops.push({ s: q[3].s, d: p.d[i], yaw: q[3].yaw }); });
  });
  function at(p, d) { d = ((d % p.len) + p.len) % p.len; var i = 0; while (i < p.pts.length - 1 && p.d[i + 1] <= d) i++; var a = p.pts[i], b = p.pts[(i + 1) % p.pts.length], u = (d - p.d[i]) / (p.d[i + 1] - p.d[i] || 1); return { x: a[0] + (b[0] - a[0]) * u, y: a[1] + (b[1] - a[1]) * u, z: a[2] + (b[2] - a[2]) * u, dx: b[0] - a[0], dz: b[2] - a[2], i: i, u: u }; }
  /* each stop: target of the sensor, place of the tag, camera distance */
  var LOOK = [{ t: [-4, 1.9, 0.85], g: [-4, 3.7, 0.6], c: 13 }, { t: [-1.6, 0.8, 1.0], g: [-1.4, 2.0, 1.2], c: 11 }, { t: [6, 1.5, -2.5], g: [6, 2.9, -3.2], c: 14 }, { t: [10, 1.5, 2.2], g: [10, 3.2, 2.2], c: 17 }, { t: [3, 4.4, -6.3], g: [5.1, 6.3, -6.6], c: 15 }, { t: [TX, 2.7, -5.55], g: [TX, 5.9, -3], c: 17 }];
  var R = { d: 0, wait: 0, yaw: Math.PI / 2, gait: 0, amp: 0, stop: -1, goal: null };

  /* ----- model helpers ----- */
  function mat(c, op) { return new T.MeshLambertMaterial({ color: c, transparent: !!op, opacity: op || 1, depthWrite: !op, side: op ? T.DoubleSide : T.FrontSide }); }
  function add(geo, m, x, y, z, par) { var o = new T.Mesh(geo, m); o.position.set(x, y, z); (par || model).add(o); return o; }
  function box(w, h, d, x, y, z, m, par) { return add(new T.BoxGeometry(w, h, d), m, x, y, z, par); }     /* y is the centre */
  function rod(a, b, r, m, par, seg) { var va = new T.Vector3(a[0], a[1], a[2]), vb = new T.Vector3(b[0], b[1], b[2]), dv = vb.clone().sub(va), o = new T.Mesh(new T.CylinderGeometry(r, r, dv.length(), seg || 16), m); o.position.copy(va).add(vb).multiplyScalar(0.5); o.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), dv.normalize()); (par || model).add(o); return o; }
  function pipe(pts, r, m) { for (var i = 1; i < pts.length; i++) { rod(pts[i - 1], pts[i], r, m); if (i < pts.length - 1) add(new T.SphereGeometry(r, 14, 10), m, pts[i][0], pts[i][1], pts[i][2]); } }
  function flange(p, dir, r, m) { rod([p[0] - dir[0] * 0.05, p[1] - dir[1] * 0.05, p[2] - dir[2] * 0.05], [p[0] + dir[0] * 0.05, p[1] + dir[1] * 0.05, p[2] + dir[2] * 0.05], r * 1.75, m); }
  var STEEL, PIPE, DARK, FL, bearing, bots = [], routes = [], beam, ringM, legs = [], props = [], wheels = [], tether;

  function plant() {
    STEEL = mat(0xa9b8cb); PIPE = mat(0x7f9cc0); DARK = mat(0x46566f); FL = mat(0xc9d3e0);
    box(27, 0.2, 17.6, 0, -0.11, -0.6, mat(0x26344a));
    /* Tank 1: emptied; the side towards the viewer is see-through, with an opening at floor level */
    var a0 = -0.75, a1 = 1.35, dg = 0.215, glass = mat(0x9cc4ec, 0.16), HT = 5, DH = 1.2;
    var shell = new T.MeshLambertMaterial({ color: 0x9fb0c6, side: T.DoubleSide });
    add(new T.CylinderGeometry(TR, TR, HT, 48, 1, true, a1, Math.PI * 2 - (a1 - a0)), shell, TX, HT / 2, TZ);
    add(new T.CylinderGeometry(TR, TR, HT - DH, 32, 1, true, a0, a1 - a0), glass, TX, DH + (HT - DH) / 2, TZ);
    add(new T.CylinderGeometry(TR, TR, DH, 12, 1, true, a0, -dg - a0), glass, TX, DH / 2, TZ);
    add(new T.CylinderGeometry(TR, TR, DH, 24, 1, true, dg, a1 - dg), glass, TX, DH / 2, TZ);
    add(new T.CylinderGeometry(TR, TR, 0.04, 48), mat(0x5d6f89), TX, 0.0, TZ);
    add(new T.TorusGeometry(TR, 0.06, 8, 60), STEEL, TX, HT, TZ).rotation.x = Math.PI / 2;
    add(new T.CylinderGeometry(0.2, TR, 0.5, 48, 1, true), mat(0x9cc4ec, 0.2), TX, HT + 0.25, TZ);
    var fz = TZ + TR * Math.cos(dg), hw = TR * Math.sin(dg);
    box(0.1, DH + 0.1, 0.24, TX - hw - 0.05, DH / 2 + 0.05, fz, FL); box(0.1, DH + 0.1, 0.24, TX + hw + 0.05, DH / 2 + 0.05, fz, FL); box(hw * 2 + 0.2, 0.1, 0.24, TX, DH + 0.1, fz, FL);
    var cover = box(1.2, 1.2, 0.08, TX + 1.75, 0.6, TZ + 2.55, FL); cover.rotation.set(-0.2, 0.62, 0);
    rod([TX - TR + 0.02, 0.7, TZ], [TX - TR - 0.35, 0.7, TZ], 0.13, PIPE); flange([TX - TR - 0.4, 0.7, TZ], [1, 0, 0], 0.14, mat(0xd9534f));       /* blinded off: isolated */
    /* Tank 2 */
    var X2 = -2.4, Z2 = -3.6, R2 = 2.1, H2 = 4.4;
    add(new T.CylinderGeometry(R2, R2, H2, 48), STEEL, X2, H2 / 2, Z2); add(new T.CylinderGeometry(0.25, R2, 0.35, 48), FL, X2, H2 + 0.175, Z2);
    [1.5, 3].forEach(function (y) { add(new T.TorusGeometry(R2, 0.025, 6, 60), DARK, X2, y, Z2).rotation.x = Math.PI / 2; });
    /* pump row: suction at the back, discharge up, motor to the front */
    var PY = 0.75, HZ = -0.6, HY = 3.0, xs = [-4, -1.6, 0.8];
    pipe([[X2, PY, Z2 + R2 - 0.05], [X2, PY, HZ]], 0.14, PIPE); flange([X2, PY, Z2 + R2 + 0.14], [0, 0, 1], 0.14, FL);
    pipe([[xs[0], PY, HZ], [xs[2], PY, HZ]], 0.14, PIPE); [xs[0], xs[2]].forEach(function (x) { add(new T.SphereGeometry(0.14, 14, 10), PIPE, x, PY, HZ); });
    xs.forEach(function (x, k) {
      pipe([[x, PY, HZ], [x, PY, 0.35]], 0.11, PIPE); flange([x, PY, 0.24], [0, 0, 1], 0.12, FL);
      box(0.85, 0.16, 2.5, x, 0.08, 1.25, DARK);
      rod([x, PY, 0.33], [x, PY, 0.7], 0.38, mat(0x2f78b8), null, 28); box(0.34, 0.4, 0.2, x, 0.3, 0.52, mat(0x2f78b8));
      var b = rod([x, PY, 0.7], [x, PY, 1.18], 0.17, mat(0x8ea3bd), null, 20); if (k === 1) bearing = b; box(0.16, 0.45, 0.16, x, 0.37, 0.95, DARK);
      rod([x, PY, 1.18], [x, PY, 1.45], 0.2, mat(0xf0b429), null, 20);
      rod([x, PY, 1.45], [x, PY, 2.3], 0.33, mat(0x4d8f5a), null, 24); rod([x, PY, 2.3], [x, PY, 2.42], 0.29, DARK, null, 24); box(0.5, 0.32, 0.6, x, 0.32, 1.88, mat(0x3d7348)); box(0.22, 0.16, 0.26, x, PY + 0.38, 1.85, DARK);
      pipe([[x, PY + 0.34, 0.515], [x, HY, 0.515]], 0.1, PIPE); flange([x, PY + 0.5, 0.515], [0, 1, 0], 0.11, FL);
    });
    /* gauge on the first discharge */
    var gz = 0.8; rod([-4, 1.9, 0.6], [-4, 1.9, 0.76], 0.035, FL); rod([-4, 1.9, gz - 0.05], [-4, 1.9, gz + 0.03], 0.24, DARK, null, 28); rod([-4, 1.9, gz + 0.03], [-4, 1.9, gz + 0.045], 0.205, new T.MeshBasicMaterial({ color: 0xf7f7f2 }), null, 28);
    box(0.03, 0.2, 0.01, -3.95, 1.95, gz + 0.055, new T.MeshBasicMaterial({ color: 0xc62828 })).rotation.z = -0.8;
    /* discharge header to the exchanger's channel nozzle */
    pipe([[xs[0], HY, 0.515], [4.4, HY, 0.515], [4.4, HY, -3.2], [4.4, 2.1, -3.2]], 0.13, PIPE); add(new T.SphereGeometry(0.13, 14, 10), PIPE, xs[0], HY, 0.515); flange([4.4, 2.36, -3.2], [0, 1, 0], 0.13, FL);
    [[1.95, 0.515], [4.4, -1.75]].forEach(function (q) { rod([q[0], 0, q[1]], [q[0], HY - 0.12, q[1]], 0.05, DARK); box(0.3, 0.04, 0.3, q[0], 0.02, q[1], DARK); });
    var ex = mat(0xc08a4a), EY = 1.5, EZ = -3.2, k;
    rod([4.95, EY, EZ], [7.8, EY, EZ], 0.68, ex, null, 36); rod([4.0, EY, EZ], [4.85, EY, EZ], 0.68, STEEL, null, 36); rod([4.83, EY, EZ], [4.97, EY, EZ], 0.86, FL, null, 36); rod([3.9, EY, EZ], [4.02, EY, EZ], 0.84, FL, null, 36); rod([7.74, EY, EZ], [7.86, EY, EZ], 0.86, FL, null, 36);
    add(new T.SphereGeometry(0.68, 28, 16), ex, 7.86, EY, EZ).scale.x = 0.45;
    [5.6, 7.1].forEach(function (x) { box(0.22, 0.95, 1.0, x, 0.47, EZ, DARK); });
    /* tube-side return under the channel and shell side, both up to the rack */
    pipe([[4.4, 0.85, EZ], [4.4, 0.4, EZ], [4.4, 0.4, -6.4], [4.4, 4.36, -6.4]], 0.12, PIPE); flange([4.4, 0.7, EZ], [0, 1, 0], 0.12, FL);
    pipe([[7.3, 2.1, EZ], [7.3, 4.36, EZ], [7.3, 4.36, -6.4]], 0.12, PIPE); flange([7.3, 2.36, EZ], [0, 1, 0], 0.12, FL);
    /* pipe rack */
    [-11, -6.2, -0.4, 5.6, 11.4].forEach(function (x) { [-7.75, -5.95].forEach(function (z) { box(0.18, 4.2, 0.18, x, 2.1, z, DARK); }); box(0.2, 0.2, 2.1, x, 4.12, -6.85, DARK); box(0.14, 0.14, 1.8, x, 2.6, -6.85, DARK); });
    var ins = mat(0xd5dbe3); [-7.3, -6.85, -6.4].forEach(function (z, j) { rod([-11.8, 4.36, z], [12.4, 4.36, z], 0.14, j === 2 ? ins : PIPE); [-11.8, 12.4].forEach(function (x) { flange([x, 4.36, z], [1, 0, 0], 0.14, FL); }); });
    [1.2, 2.2, 3.7, 4.9].forEach(function (x) { rod([x - 0.03, 4.36, -6.4], [x + 0.03, 4.36, -6.4], 0.152, DARK); });
    rod([2.75, 4.36, -6.4], [3.25, 4.36, -6.4], 0.155, mat(0x7a4a24), null, 20);          /* jacket open, rust showing */
    pipe([[X2, 4.36, -6.4], [X2, 5.3, -6.4], [X2, 5.3, Z2], [X2, H2 + 0.3, Z2]], 0.11, PIPE);
    /* classified area: hatched floor, posts and a solvent vessel */
    var am = new T.MeshBasicMaterial({ color: 0xF5A032 }), n, x0 = 8, x1 = 12, z0 = 0.1, z1 = 4.3;
    box(4, 0.02, 4.2, 10, 0.02, 2.2, mat(0xF5A032, 0.22));
    for (n = -7; n <= 7; n++) { var xa = 10 + n * 0.5, xb = xa + 4.2, za = z0, zb = z1; if (xa < x0) { za += x0 - xa; xa = x0; } if (xb > x1) { zb -= xb - x1; xb = x1; } if (zb > za + 0.05) rod([xa, 0.03, za], [xb, 0.03, zb], 0.015, am, null, 5); }
    [[x0, z0], [x1, z0], [x0, z1], [x1, z1], [x0, 1.3], [x0, 3.1]].forEach(function (q) { rod([q[0], 0, q[1]], [q[0], 1.05, q[1]], 0.045, am, null, 10); });
    [[x0, z0, x1, z0], [x0, z1, x1, z1], [x1, z0, x1, z1], [x0, z0, x0, 1.3], [x0, 3.1, x0, z1]].forEach(function (q) { rod([q[0], 1.0, q[1]], [q[2], 1.0, q[3]], 0.02, am, null, 6); });
    var sv = mat(0xb7a2dd); add(new T.CylinderGeometry(0.75, 0.75, 1.5, 32), sv, 10.2, 1.35, 2.2); [2.1, 0.6].forEach(function (y) { add(new T.SphereGeometry(0.75, 28, 14), sv, 10.2, y, 2.2).scale.y = 0.42; });
    for (k = 0; k < 3; k++) { var an = k * 2.094 + 0.5, lx = 10.2 + Math.cos(an) * 0.62, lz = 2.2 + Math.sin(an) * 0.62; rod([lx, 0, lz], [lx, 0.8, lz], 0.05, DARK); }
    pipe([[10.2, 2.35, 2.2], [10.2, 3.6, 2.2], [10.2, 3.6, -7.3], [10.2, 4.36, -7.3]], 0.1, PIPE); flange([10.2, 2.55, 2.2], [0, 1, 0], 0.1, FL);
    rod([10.2, 0, -2.6], [10.2, 3.5, -2.6], 0.05, DARK); box(0.3, 0.04, 0.3, 10.2, 0.02, -2.6, DARK);
  }

  function robots() {
    var g, white = mat(0xe8eef5), teal = mat(0x18a999), blk = mat(0x1d2636), amb = mat(0xF5A032), lens = new T.MeshBasicMaterial({ color: 0x5FE3FF }), i;
    /* four-legged robot; forward is +z */
    g = new T.Group();
    box(0.36, 0.2, 1.0, 0, 0.62, 0, white, g); box(0.37, 0.07, 0.7, 0, 0.63, 0, teal, g); box(0.24, 0.14, 0.14, 0, 0.63, 0.56, blk, g);
    rod([0, 0.72, 0.22], [0, 1.02, 0.22], 0.035, blk, g); box(0.24, 0.16, 0.18, 0, 1.08, 0.22, blk, g); [-0.06, 0.06].forEach(function (x) { rod([x, 1.08, 0.31], [x, 1.08, 0.33], 0.04, lens, g); }); box(0.26, 0.1, 0.3, 0, 0.77, -0.24, blk, g);
    [[-1, 1], [1, 1], [-1, -1], [1, -1]].forEach(function (c) {
      var hip = new T.Group(), knee = new T.Group(); hip.position.set(c[0] * 0.25, 0.58, c[1] * 0.36); g.add(hip);
      rod([-0.07, 0, 0], [0.07, 0, 0], 0.085, blk, hip);
      rod([0, 0, 0], [0, -0.33, 0], 0.048, teal, hip); knee.position.y = -0.33; hip.add(knee); add(new T.SphereGeometry(0.055, 12, 10), blk, 0, 0, 0, knee); rod([0, 0, 0], [0, -0.33, 0], 0.032, white, knee); add(new T.SphereGeometry(0.045, 12, 10), blk, 0, -0.33, 0, knee);
      legs.push({ hip: hip, knee: knee, ph: c[0] * c[1] > 0 ? 0 : 0.5 });
    });
    g.scale.setScalar(1.25); model.add(g); bots.push(g);
    var dock = new T.Group(); box(1.1, 0.06, 1.5, -10.5, 0.02, 5.2, blk, dock); box(0.12, 0.9, 1.0, -11.3, 0.45, 5.2, teal, dock); model.add(dock); g.home = dock;
    /* caged drone */
    g = new T.Group(); box(0.2, 0.1, 0.26, 0, 0, 0, white, g); box(0.12, 0.07, 0.05, 0, -0.01, 0.15, blk, g); rod([0, -0.01, 0.17], [0, -0.01, 0.19], 0.028, lens, g);
    [[1, 1], [1, -1], [-1, 1], [-1, -1]].forEach(function (c) {
      var x = c[0] * 0.2, z = c[1] * 0.2; rod([c[0] * 0.07, 0, c[1] * 0.08], [x, 0.02, z], 0.018, blk, g); rod([x, 0, z], [x, 0.07, z], 0.03, blk, g);
      var pr = new T.Group(); pr.position.set(x, 0.085, z); g.add(pr); box(0.26, 0.008, 0.03, 0, 0, 0, teal, pr); pr.dir = c[0] * c[1]; props.push(pr);
      add(new T.CylinderGeometry(0.135, 0.135, 0.004, 24), mat(0xbfeaff, 0.25), x, 0.09, z, g);
    });
    for (i = 0; i < 3; i++) add(new T.TorusGeometry(0.45, 0.011, 6, 40), amb, 0, 0, 0, g).rotation.y = i * Math.PI / 3;
    [[-0.2, 0.403], [0.2, 0.403]].forEach(function (q) { add(new T.TorusGeometry(q[1], 0.011, 6, 40), amb, 0, q[0], 0, g).rotation.x = Math.PI / 2; });
    model.add(g); bots.push(g); var pad = new T.Group(); add(new T.CylinderGeometry(0.75, 0.75, 0.06, 32), blk, -5.5, 0.03, 5.6, pad); add(new T.TorusGeometry(0.6, 0.02, 6, 36), lens, -5.5, 0.07, 5.6, pad).rotation.x = Math.PI / 2; model.add(pad); g.home = pad;
    /* magnetic crawler; wheels rest on y = 0; forward +z */
    g = new T.Group(); box(0.3, 0.14, 0.62, 0, 0.19, 0, white, g); box(0.24, 0.07, 0.36, 0, 0.295, -0.05, teal, g); box(0.12, 0.1, 0.1, 0, 0.3, 0.26, blk, g); rod([0, 0.3, 0.31], [0, 0.3, 0.33], 0.035, lens, g); box(0.16, 0.12, 0.1, 0, 0.06, 0.36, amb, g); box(0.05, 0.05, 0.1, 0, 0.14, 0.34, blk, g);
    [[-1, 1], [1, 1], [-1, -1], [1, -1]].forEach(function (c) { var w = new T.Group(); w.position.set(c[0] * 0.2, 0.12, c[1] * 0.21); g.add(w); rod([-0.045, 0, 0], [0.045, 0, 0], 0.12, blk, w, 24); rod([-0.05, 0, 0], [0.05, 0, 0], 0.05, FL, w, 12); box(0.102, 0.18, 0.025, 0, 0, 0, FL, w); wheels.push(w); });
    model.add(g); bots.push(g);
    var reel = new T.Group(); rod([-6.4, 0.42, 3.2], [-6.0, 0.42, 3.2], 0.3, amb, reel, 28); [-6.42, -5.98].forEach(function (x) { rod([x - 0.02, 0.42, 3.2], [x + 0.02, 0.42, 3.2], 0.42, blk, reel, 28); }); model.add(reel); g.home = reel;
    var tg = new T.BufferGeometry(); tg.setAttribute('position', new T.BufferAttribute(new Float32Array(18), 3)); tether = new T.Line(tg, new T.LineBasicMaterial({ color: 0xFFD27A })); tether.frustumCulled = false; reel.add(tether);
    /* dashed route lines, sensor beam, finding ring */
    [0x2fe0c8, 0xF5A032, 0].forEach(function (c, k) {
      var gr = new T.Group(), p = PATH[k], m = new T.MeshBasicMaterial({ color: c, transparent: true, opacity: 0.75 }), d;
      if (k !== 2) for (d = 0; d < p.len; d += 0.55) { var a = at(p, d), b = at(p, d + 0.28), y = k ? 0 : 0.03; if (a.i === b.i) rod([a.x, a.y + y, a.z], [b.x, b.y + y, b.z], 0.028, m, gr, 6); }
      model.add(gr); routes.push(gr);
    });
    beam = new T.Mesh(new T.CylinderGeometry(0.02, 0.26, 1, 20, 1, true), new T.MeshBasicMaterial({ color: 0x5FE3FF, transparent: true, opacity: 0.28, depthWrite: false, side: T.DoubleSide })); model.add(beam);
    ringM = new T.Mesh(new T.TorusGeometry(0.34, 0.028, 8, 40), new T.MeshBasicMaterial({ color: 0xFF7A3D, depthTest: false, transparent: true })); ringM.renderOrder = 20; model.add(ringM);
  }

  /* ----- robot poses ----- */
  function setLegs() {
    var L = 0.33, hh = 0.535;
    legs.forEach(function (l) {
      var c = ((R.gait / 0.62) + l.ph) % 1, st = 0.155, fz, ly = 0;               /* half a cycle on the ground: the foot moves back exactly as fast as the body moves on */
      if (c < 0.5) fz = st * (1 - 4 * c); else { var u = (c - 0.5) * 2; fz = st * (2 * u - 1); ly = Math.sin(u * Math.PI) * 0.12; }
      fz *= R.amp; ly *= R.amp;
      var dy = hh - ly, d = Math.min(2 * L - 0.002, Math.hypot(fz, dy)), phi = Math.atan2(fz, dy), hf = Math.acos(d / (2 * L)), a = phi - hf, b = phi + hf;
      l.hip.rotation.x = -a; l.knee.rotation.x = -(b - a);                        /* knees point backwards */
    });
  }
  var qA, qB;
  if (ok) {
    qA = new T.Quaternion().setFromEuler(new T.Euler(0, Math.PI, 0));             /* crawler on the floor, nose to the back wall */
    qB = new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(new T.Vector3(-1, 0, 0), new T.Vector3(0, 0, 1), new T.Vector3(0, 1, 0)));   /* on the wall, nose up */
  }
  function pose() {
    var k = S.r, g = bots[k], p = PATH[k], q = at(p, R.d), i;
    bots.forEach(function (b, j) { b.visible = b.home.visible = routes[j].visible = j === k; });
    g.position.set(q.x, q.y, q.z);
    if (k < 2) { g.rotation.y = R.yaw; if (!k) setLegs(); }
    else {
      var u = q.i === 0 || q.i === 5 ? 0 : q.i === 1 ? q.u : q.i === 4 ? 1 - q.u : 1; g.quaternion.copy(qA).slerp(qB, u);
      var go = R.d < p.len / 2 ? R.d : p.len - R.d; wheels.forEach(function (w) { w.rotation.x = go / 0.12; });
      var tail = new T.Vector3(0, 0.2, -0.31).applyQuaternion(g.quaternion).add(g.position), arr = tether.geometry.attributes.position, onW = q.y > 0.3;
      var pts = [[-6.2, 0.14, 3.0], [-7.4, 0.03, 2.95], [TX, 0.03, tail.z < 0.4 ? 0.7 : Math.min(2.7, tail.z + 0.3)], onW ? [TX, 0.05, WALL + 0.6] : [tail.x, tail.y * 0.5, tail.z + 0.15], [tail.x, tail.y, tail.z], [tail.x, tail.y, tail.z]];
      for (i = 0; i < 6; i++) arr.setXYZ(i, pts[i][0], pts[i][1], pts[i][2]); arr.needsUpdate = true;
    }
    var st = R.stop; beam.visible = st >= 0 && k !== 2;
    if (beam.visible) {
      var src = k === 0 ? new T.Vector3(0, 1.08, 0.33) : new T.Vector3(0, 0, 0.19); g.updateMatrixWorld(true); src.applyMatrix4(g.matrix);
      var tg = new T.Vector3().fromArray(k === 0 && st === 3 ? [8.0, 1.5, 2.2] : LOOK[st].t), dv = src.clone().sub(tg);
      beam.scale.set(1, dv.length(), 1); beam.position.copy(src).add(tg).multiplyScalar(0.5); beam.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), dv.normalize());
    }
    var isF = st >= 0 && st === D.find[D.robots[k].id]; ringM.visible = isF; if (isF) { ringM.position.fromArray(k === 2 ? [TX, 3.1, WALL + 0.05] : LOOK[st].t); ringM.scale.setScalar(1 + 0.18 * Math.sin(clock * 4)); ringM.quaternion.copy(camera.quaternion); }
    bearing.material.color.setHex(isF && k === 0 ? 0xFF6A2A : 0x8ea3bd);
  }

  /* ----- labels and panel ----- */
  var tags = D.stops.map(function () { var e = document.createElement('div'); e.className = 'ph6-tag'; e.setAttribute('aria-hidden', 'true'); stage.insertBefore(e, pop); return e; }), v3 = ok ? new T.Vector3() : null;
  function labels() {
    var used = []; if (!pop.hidden) used.push({ x: pop.offsetLeft, y: pop.offsetTop, w: pop.offsetWidth, h: pop.offsetHeight });
    tags.forEach(function (e, i) {
      v3.fromArray(LOOK[i].g).project(camera); var x = (v3.x * 0.5 + 0.5) * W, y = (-v3.y * 0.5 + 0.5) * H, w = e.offsetWidth, h = e.offsetHeight, out = x < 4 || x > W - 4 || y < 4 || y > H - 4;
      e.style.visibility = out ? 'hidden' : ''; if (out) return;
      x = Math.max(4, Math.min(W - w - 4, x - w / 2)); y = Math.max(4, Math.min(H - h - 4, y - h / 2));
      for (var n = 0; n < 4; n++) used.forEach(function (u) { if (x < u.x + u.w + 3 && x + w + 3 > u.x && y < u.y + u.h + 3 && y + h + 3 > u.y) y = u.y + u.h + 5; });
      used.push({ x: x, y: y, w: w, h: h }); e.style.transform = 'translate(' + x.toFixed(1) + 'px,' + y.toFixed(1) + 'px)';
    });
  }
  function ui() {
    var rb = D.robots[S.r], c = rb.s[S.s], f = S.s === D.find[rb.id];
    fig.querySelectorAll('[data-r]').forEach(function (b) { b.setAttribute('aria-pressed', +b.getAttribute('data-r') === S.r ? 'true' : 'false'); });
    fig.querySelectorAll('[data-s]').forEach(function (b) { var i = +b.getAttribute('data-s'); b.setAttribute('aria-pressed', i === S.s ? 'true' : 'false'); b.querySelector('i').textContent = CAN[rb.s[i][0]]; });
    tags.forEach(function (e, i) { var k = rb.s[i][0]; e.style.display = ok ? '' : 'none'; e.className = 'ph6-tag ' + k + (i === S.s ? ' on' : ''); e.innerHTML = (i + 1) + '<span> ' + D.stops[i] + (k === 'n' ? ': skipped' : '') + '</span>'; });
    $('ph6-can').textContent = CAN[c[0]]; $('ph6-sen').textContent = c[1]; $('ph6-val').textContent = c[2]; if ($('ph6-say').textContent !== c[3]) $('ph6-say').textContent = c[3];
    pop.hidden = !(ok && f && R.stop === S.s); pop.querySelector('span').textContent = D.stops[S.s] + ': ' + c[2];
  }
  function start(r) { S.r = r; R.d = 0; R.stop = -1; R.wait = 0.8; R.goal = null; var q = at(PATH[r], 0.1); R.yaw = r === 1 ? Math.PI : Math.atan2(q.dx, q.dz); R.amp = 0; S.s = PATH[r].stops[0].s; ui(); }
  function find(r, s) { return PATH[r].stops.filter(function (x) { return x.s === s; })[0]; }
  function jump(r, s) { var st = find(r, s); S.r = r; S.s = s; R.goal = null; R.stop = -1; R.amp = 0; if (st) { R.d = st.d; if (st.yaw !== undefined) R.yaw = st.yaw; R.stop = s; } else { R.d = 0; R.yaw = r ? Math.PI : Math.PI / 2; } ui(); draw(0); }
  fig.querySelectorAll('[data-r]').forEach(function (b) { b.addEventListener('click', function () { var r = +b.getAttribute('data-r'); tour = false; idle = 0; hold = false; if (reduce || !ok) { jump(r, PATH[r].stops[0].s); return; } start(r); if (!run) draw(0); }); });
  fig.querySelectorAll('[data-s]').forEach(function (b) { b.addEventListener('click', function () {
    var s = +b.getAttribute('data-s'), st = find(S.r, s); tour = false; idle = 0; hold = true; if (reduce || !ok) { jump(S.r, s); return; }
    S.s = s; if (!st) { R.stop = -1; R.goal = null; } else if (R.stop !== s) { R.stop = -1; R.wait = 0; R.goal = st; } ui(); if (!run) draw(0);
  }); });

  /* ----- motion ----- */
  var clock = 0, run = false, yawU = 0.42, pitU = 0.5, cam = { x: 0, y: 1, z: -1, c: 34, yaw: 0.42, pit: 0.5 }, drag = null;
  function step(dt) {
    var p = PATH[S.r], moving = false;
    if (R.goal || !hold) {
      if (R.wait > 0) R.wait -= dt;
      else {
        if (R.stop >= 0) { R.stop = -1; var nx = p.stops.filter(function (x) { return x.d > R.d + 0.01; })[0]; if (nx && !hold) S.s = nx.s; ui(); }
        var goal = R.goal || p.stops.filter(function (x) { return x.d > R.d + 1e-6; })[0], end = goal ? goal.d : p.len; if (R.goal && end < R.d - 1e-6) end += p.len;
        var left = end - R.d, mv = Math.min(p.v * dt * (R.goal ? 2.2 : 1), left * 4 * dt + 0.35 * dt); moving = true;
        if (left <= mv + 1e-4) {
          R.d = end % p.len;
          if (goal) { R.goal = null; R.stop = goal.s; S.s = goal.s; R.wait = hold ? 0 : goal.s === D.find[D.robots[S.r].id] ? 9 : 6; ui(); }
          else start(tour ? (S.r + 1) % 3 : S.r);
        } else { R.d += mv; R.gait += mv / 1.25; }
      }
    }
    p = PATH[S.r]; R.d = R.d % p.len;
    R.amp += ((moving ? 1 : 0) - R.amp) * (1 - Math.exp(-dt * 7));
    var q = at(p, R.d), ty = R.yaw, sd = R.stop >= 0 ? find(S.r, R.stop) : null;
    if (sd && sd.yaw !== undefined) ty = sd.yaw; else if (moving && Math.hypot(q.dx, q.dz) > 0.05) ty = Math.atan2(q.dx, q.dz);
    if (S.r === 1 && q.i >= 5 && q.i <= 10) ty = Math.PI;                         /* at the tank the drone keeps its nose to the wall and backs out */
    var dy = Math.atan2(Math.sin(ty - R.yaw), Math.cos(ty - R.yaw)); R.yaw += dy * (1 - Math.exp(-dt * 6));
    props.forEach(function (pr) { pr.rotation.y += pr.dir * dt * (R.d < 0.02 ? 3 : 38); });
  }
  function want() {
    var asp = W / H, k = Math.max(1, 1.35 / asp), q = at(PATH[S.r], R.d), l = LOOK[S.s];
    if (R.stop >= 0) return { x: (l.t[0] + q.x) / 2, y: (l.t[1] + q.y + 0.6) / 2, z: (l.t[2] + q.z) / 2, c: l.c * k };
    if (hold && !R.goal) return { x: l.t[0], y: l.t[1], z: l.t[2], c: l.c * k };
    if (S.r === 2) return { x: -7.8, y: 1.9, z: -1.4, c: 19 * k };                    /* the crawler is small and stays at Tank 1 */
    var f = asp < 1.2 ? 0.75 : 0.3; return { x: q.x * f, y: 1.3 + q.y * 0.15, z: -1 + q.z * f * 0.4, c: (asp < 1.2 ? 26 : 31) * Math.max(1, 1.15 / asp) };
  }
  function view() { camera.aspect = W / H; camera.updateProjectionMatrix(); camera.position.set(cam.x + cam.c * Math.sin(cam.yaw) * Math.cos(cam.pit), cam.y + cam.c * Math.sin(cam.pit), cam.z + cam.c * Math.cos(cam.yaw) * Math.cos(cam.pit)); camera.lookAt(cam.x, cam.y, cam.z); camera.updateMatrixWorld(true); }
  function draw(dt) {
    if (!ok) return; var w = want(), e = dt ? 1 - Math.exp(-dt * 2.2) : 1, e2 = dt ? 1 - Math.exp(-dt * 8) : 1;
    ['x', 'y', 'z', 'c'].forEach(function (a) { cam[a] += (w[a] - cam[a]) * e; }); cam.yaw += (yawU - cam.yaw) * e2; cam.pit += (pitU - cam.pit) * e2;
    view(); pose(); renderer.render(scene, camera); labels();
  }
  function resize() { var rc = stage.getBoundingClientRect(); W = rc.width; H = rc.height; if (ok) { renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); renderer.setSize(W, H, false); if (!run) draw(0); } }
  cv.addEventListener('pointerdown', function (e) { drag = { x: e.clientX, y: e.clientY, a: yawU, p: pitU }; try { cv.setPointerCapture(e.pointerId); } catch (x) {} });
  cv.addEventListener('pointermove', function (e) { if (!drag) return; idle = 0; yawU = Math.max(-0.7, Math.min(1.3, drag.a - (e.clientX - drag.x) * 0.007)); pitU = Math.max(0.12, Math.min(1.3, drag.p + (e.clientY - drag.y) * 0.005)); if (!run) draw(0); });
  ['pointerup', 'pointercancel'].forEach(function (n) { cv.addEventListener(n, function () { drag = null; }); });
  var last = 0, vis = true;
  function frame(ts) {
    if (!run) return; var dt = Math.max(0, Math.min(0.05, (ts - last) / 1000 || 0)); last = ts; clock += dt;
    if (!tour) { idle += dt; if (idle > 60) { tour = true; hold = false; idle = 0; start((S.r + 1) % 3); } }
    step(dt); draw(dt); requestAnimationFrame(frame);
  }
  function setRun(v) { if (reduce || !ok) return; if (v && !run) { run = true; last = performance.now(); requestAnimationFrame(frame); } else if (!v) run = false; }
  if (ok) {
    scene = new T.Scene(); camera = new T.PerspectiveCamera(30, 1, 0.5, 200); scene.add(new T.HemisphereLight(0xe8f0ff, 0x2a3850, 0.85)); var key = new T.DirectionalLight(0xffffff, 0.65); key.position.set(9, 18, 14); scene.add(key);
    model = new T.Group(); scene.add(model); plant(); robots();
  }
  if (reduce || !ok) { hold = true; jump(0, 1); } else start(0);
  resize(); window.addEventListener('resize', resize);
  fig.ph6 = {                                                                    /* used by the page checks */
    jump: function (r, s) { tour = false; hold = true; idle = 0; jump(r, s); },
    seek: function (r, d) { tour = false; hold = false; S.r = r; R.d = d; R.stop = -1; R.goal = null; R.amp = 1; R.wait = 9; var q = at(PATH[r], d); R.gait = d; if (q.dx || q.dz) R.yaw = Math.atan2(q.dx, q.dz); ui(); draw(0); },
    step: function (t) { for (; t > 0; t -= 0.03) step(0.03); draw(0); return [S.r, S.s, R.stop, R.d]; }
  };
  if (ok && !reduce) {
    if ('IntersectionObserver' in window) new IntersectionObserver(function (en) { vis = en[0].isIntersecting; setRun(vis && !document.hidden); }).observe(stage); else setRun(true);
    document.addEventListener('visibilitychange', function () { setRun(vis && !document.hidden); });
  }
})();
