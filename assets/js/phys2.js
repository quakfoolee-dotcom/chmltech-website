/* Physical AI series, Part 2: "Camera to motion, step by step" (three.js r128 as window.THREE).
   One arm, one fixed camera, two parts, a tray. A job is four rounds of look, plan, move: two to reach the part and two to
   carry it. The first round visits all seven stages slowly; the others run quicker. The small window is the same scene drawn
   from the robot's camera, without the overlays (they are on layer 1). */
(function () {
  'use strict';
  var fig = document.getElementById('ph2');
  if (!fig) return;
  var $ = function (id) { return document.getElementById(id); };
  var ST = JSON.parse($('ph2-data').textContent).stages;
  var box = fig.querySelector('.ph-stagebox'), cv = box.querySelector('canvas'), ask = $('ph2-ask'), eye = $('ph2-eye'), tag = $('ph2-tag'), say = $('ph2-say');
  var sB = [].slice.call(fig.querySelectorAll('[data-s]')), pB = [].slice.call(fig.querySelectorAll('[data-p]'));
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var part = 'bracket', cur = -1, held = false, swap = true, pauseT = 0;

  function show(i) {
    if (i === cur) return;
    cur = i; var s = ST[i];
    $('ph2-in').textContent = s[1]; $('ph2-out').textContent = s[2]; $('ph2-rate').textContent = s[3]; say.textContent = s[4];
    sB.forEach(function (b, k) { b.setAttribute('aria-pressed', k === i); });
    ask.classList.toggle('on', i === 0 || i === 2); eye.classList.toggle('on', i === 1 || i === 2 || i === 6);
  }
  function setPart(p) {
    part = p; ask.textContent = '\u201CPick the ' + p + '\u201D';
    pB.forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-p') === p); });
  }

  /* the job as a list of beats: [stage, round, seconds] */
  var BEATS = [[0, 0, 3.6], [1, 0, 3.6], [2, 0, 3.8], [3, 0, 3.8], [4, 0, 3.8], [5, 0, 3], [6, 0, 3.6]];
  [1, 2, 3].forEach(function (r) { BEATS.push([2, r, .8], [3, r, 1], [5, r, 2.2], [6, r, .9]); });
  var LAST = BEATS.length - 1, bi = 0, bt = 0;
  setPart(part);

  var T = window.THREE, ok = !!T, renderer;
  if (ok) { try { renderer = new T.WebGLRenderer({ canvas: cv, antialias: true }); } catch (e) { ok = false; } }
  if (!ok) { $('ph2-nogl').hidden = false; cv.style.display = eye.style.display = 'none'; }

  var draw = function () {}, resize = function () {}, reset = function () {};
  if (ok) (function () {
    var scene = new T.Scene(), cam = new T.PerspectiveCamera(34, 1.7, .1, 80), rc = new T.PerspectiveCamera(46, 1.35, .1, 30), V = function (x, y, z) { return new T.Vector3(x, y, z); };
    renderer.autoClear = false; renderer.outputEncoding = T.sRGBEncoding; renderer.shadowMap.enabled = true; renderer.shadowMap.type = T.PCFSoftShadowMap;
    scene.background = new T.Color(0x112B54);
    scene.add(new T.HemisphereLight(0xffffff, 0x51698f, .5));
    var sun = new T.DirectionalLight(0xffffff, .55); sun.position.set(3, 9, 5); sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024);
    sun.shadow.camera.left = sun.shadow.camera.bottom = -6; sun.shadow.camera.right = sun.shadow.camera.top = 6; scene.add(sun);
    function M(c, o) { return new T.MeshStandardMaterial(Object.assign({ color: c, roughness: .55, metalness: .1 }, o || {})); }
    function add(g, m, x, y, z, p) { var o = new T.Mesh(g, m); o.position.set(x || 0, y || 0, z || 0); o.castShadow = o.receiveShadow = true; (p || scene).add(o); return o; }
    var B = function (w, h, d) { return new T.BoxGeometry(w, h, d); }, C = function (r, h, r2, n) { return new T.CylinderGeometry(r2 === undefined ? r : r2, r, h, n || 28); };
    var white = M(0xE9EDF2), dark = M(0x33435C), steel = M(0xAEB8C4, { metalness: .5, roughness: .35 }), orange = M(0xE08A1E), blue = M(0x2C7FB8);
    /* bench */
    add(B(8.6, .22, 5.4), M(0x9FAABA), 0, -.11, 0); [[-4, 2.4], [4, 2.4], [-4, -2.4], [4, -2.4]].forEach(function (p) { add(B(.22, 3, .22), dark, p[0], -1.7, p[1]); });
    add(B(3.6, .02, 3.6), M(0x5F7899), 1.35, .01, 0);
    /* tray */
    var tray = V(-1.55, 0, 1.9); add(B(1.5, .06, 1.1), blue, tray.x, .04, tray.z);
    [[0, .55, 1.5, .06], [0, -.55, 1.5, .06], [.75, 0, .06, 1.1], [-.75, 0, .06, 1.1]].forEach(function (p) { add(B(p[2], .24, p[3]), blue, tray.x + p[0], .13, tray.z + p[1]); });
    /* parts */
    var PT = { bracket: { at: V(1.0, 0, 1.0), g: new T.Group(), h: .34, w: .09, off: 0 }, bolt: { at: V(1.75, 0, -.95), g: new T.Group(), h: .22, w: .16, off: Math.PI / 2 } };   /* w: closed finger position; off: part angle against the fingers */
    add(B(.95, .1, .5), orange, 0, .05, 0, PT.bracket.g); add(B(.1, .62, .5), orange, -.0, .36, 0, PT.bracket.g);
    var h = add(C(.24, .18, .24, 6), steel, -.42, .24, 0, PT.bolt.g); h.rotation.z = Math.PI / 2; h = add(C(.12, .8), steel, .05, .24, 0, PT.bolt.g); h.rotation.z = Math.PI / 2;
    Object.keys(PT).forEach(function (k) { scene.add(PT[k].g); });
    [[2.55, .55], [.35, -1.2], [2.6, -.2]].forEach(function (p) { var w = add(new T.TorusGeometry(.17, .07, 10, 24), dark, p[0], .08, p[1]); w.rotation.x = Math.PI / 2; });
    /* camera on a post */
    var EYE = V(3.75, 3.7, -.2), AIM = V(1.0, .1, .1);
    add(C(.09, 3.7), steel, 3.95, 1.85, -.2); add(C(.3, .1), dark, 3.95, .05, -.2);
    var head = new T.Group(); head.position.copy(EYE); head.lookAt(AIM); scene.add(head); add(B(.42, .36, .6), white, 0, 0, -.2, head); var lens = add(C(.13, .2), dark, 0, 0, .18, head); lens.rotation.x = Math.PI / 2;
    rc.position.copy(EYE).add(AIM.clone().sub(EYE).normalize().multiplyScalar(.35)); rc.lookAt(AIM);
    /* computer that runs the model, and the controller at the arm's foot */
    var glowM = M(0x24476F, { emissive: 0x8DC63F, emissiveIntensity: 0 }), glowC = glowM.clone();
    var PC = V(-1.0, .62, -2.0); add(B(1.5, 1.24, .9), dark, PC.x, PC.y, PC.z); var leds = [];
    for (var i = 0; i < 4; i++) leds.push(add(B(1.2, .13, .03), glowM.clone(), PC.x, .27 + i * .25, PC.z + .46));
    var BASE = V(-2.5, 0, 0), CTL = V(-3.65, .35, .55); add(B(.75, .7, .9), dark, CTL.x, CTL.y, CTL.z); var ctl = add(B(.5, .14, .03), glowC, CTL.x, .47, CTL.z + .46);
    /* arm: turn at the base, two links in a vertical plane, gripper always pointing down */
    var SH = 1.55, L1 = 2.35, L2 = 2.25, GR = 1.0, yaw = new T.Group(), up = new T.Group(), fo = new T.Group(), wr = new T.Group(), ringM = M(0x2C7FB8, { emissive: 0x8DC63F, emissiveIntensity: 0 });
    yaw.position.copy(BASE); scene.add(yaw); add(C(.62, .22), dark, 0, .11, 0, yaw); add(C(.46, 1.2, .38), white, 0, .8, 0, yaw);
    up.position.y = SH; yaw.add(up); fo.position.y = L1; up.add(fo); wr.position.y = L2; fo.add(wr);
    function joint(r, w, p) { var a = add(C(r, w), ringM, 0, 0, 0, p); a.rotation.x = Math.PI / 2; a = add(C(r * .72, w + .12), white, 0, 0, 0, p); a.rotation.x = Math.PI / 2; }
    joint(.42, .62, up); joint(.34, .54, fo); joint(.25, .44, wr);
    add(C(.26, L1 - .5, .21), white, 0, L1 / 2, 0, up); add(C(.2, L2 - .4, .15), white, 0, L2 / 2, 0, fo);
    add(C(.13, .4), white, 0, -.35, 0, wr); add(B(.62, .16, .3), dark, 0, -.58, 0, wr);
    var f1 = add(B(.08, .44, .2), steel, 0, -.82, 0, wr), f2 = add(B(.08, .44, .2), steel, 0, -.82, 0, wr);
    function pose(p, grip, w) {
      var dx = p.x - BASE.x, dz = p.z - BASE.z, r = Math.hypot(dx, dz), y = p.y + GR - SH, d = Math.min(Math.hypot(r, y), L1 + L2 - .01);
      yaw.rotation.y = -Math.atan2(dz, dx);
      var a = Math.atan2(y, r) + Math.acos((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d)), b = Math.acos((L1 * L1 + L2 * L2 - d * d) / (2 * L1 * L2));
      up.rotation.z = a - Math.PI / 2; fo.rotation.z = b - Math.PI; wr.rotation.z = -(up.rotation.z + fo.rotation.z);
      f1.position.x = w + grip * (.32 - w); f2.position.x = -f1.position.x;
    }
    /* paths: reach, then carry */
    var HOME = V(-.35, 2.0, .15), PATH = {};
    Object.keys(PT).forEach(function (k) { var o = PT[k]; o.turn = -Math.atan2(o.at.z - BASE.z, o.at.x - BASE.x) + o.off; });   /* parts lie square to the gripper that will take them */
    Object.keys(PT).forEach(function (k) {
      var a = PT[k].at, top = V(a.x, PT[k].h, a.z), dz = k === 'bracket' ? 1 : -1;
      PATH[k] = [new T.CatmullRomCurve3([HOME, V((HOME.x + a.x) / 2 - .1, 2.0, a.z * .55 + .25 * dz), V(a.x - .1, 1.35, a.z), top]),
                 new T.CatmullRomCurve3([top, V(a.x - .15, 1.35, a.z), V((a.x + tray.x) / 2, 1.8, Math.max(a.z, 0) + .5), V(tray.x + .15, 1.4, tray.z), V(tray.x, PT[k].h + .12, tray.z)])];
    });
    var AIR = V(1.75, 3.05, 0), RD = [[0, 0, .55, .85], [0, .55, 1, 1], [1, 0, .5, .8], [1, .5, 1, 1]];   /* path, from, moved to, planned to */
    /* overlays on layer 1: the robot's camera does not see them */
    function L1on(o) { o.layers.set(1); o.castShadow = o.receiveShadow = false; return o; }
    var N = 16, dots = [], dg = new T.SphereGeometry(.065, 14, 10);
    for (i = 0; i < N; i++) dots.push(L1on(add(dg, new T.MeshBasicMaterial({ color: 0xB6E86A, transparent: true, depthTest: false }))));
    dots.forEach(function (d) { d.renderOrder = 5; });
    var cone = (function () {
      var f = V(0, 0, 1), c = [[-1.75, -1.9], [3.0, -1.9], [3.0, 1.9], [-.2, 1.9]].map(function (p) { return V(Math.max(p[0], -.2), .03, p[1]); }), v = [], l = [];
      c.forEach(function (p, i) { var q = c[(i + 1) % 4]; [EYE, p, q].forEach(function (w) { v.push(w.x, w.y, w.z); }); [EYE, p, p, q].forEach(function (w) { l.push(w.x, w.y, w.z); }); });
      var g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3));
      var m = new T.Mesh(g, new T.MeshBasicMaterial({ color: 0xB6E86A, transparent: true, opacity: .13, side: T.DoubleSide, depthWrite: false }));
      var e = new T.BufferGeometry(); e.setAttribute('position', new T.Float32BufferAttribute(l, 3)); var s = new T.LineSegments(e, new T.LineBasicMaterial({ color: 0xB6E86A, transparent: true, opacity: .7 }));
      L1on(m); L1on(s); scene.add(m); scene.add(s); return [m, s];
    })();
    /* cables along the back of the bench, with travelling pulses */
    function cable(p) { p = p.map(function (q) { return V(q[0], .05, q[1]); }); for (var i = 1; i < p.length; i++) { var a = p[i - 1], b = p[i]; add(B(Math.abs(a.x - b.x) + .07, .06, Math.abs(a.z - b.z) + .07), dark, (a.x + b.x) / 2, .03, (a.z + b.z) / 2); } return p; }
    var K1 = cable([[3.95, -.2], [3.95, -2.0], [-.25, -2.0]]), K2 = cable([[-1.75, -2.0], [-3.65, -2.0], [-3.65, .1]]);
    var pulse = [0, 1, 2].map(function () { return L1on(add(new T.SphereGeometry(.11, 12, 10), new T.MeshBasicMaterial({ color: 0xB6E86A }))); });
    function along(p, u) { var len = 0, i, d = []; for (i = 1; i < p.length; i++) { d.push(p[i].distanceTo(p[i - 1])); len += d[i - 1]; } u *= len; for (i = 0; i < d.length - 1 && u > d[i]; i++) u -= d[i]; return p[i].clone().lerp(p[i + 1], Math.min(1, u / d[i])).setY(.13); }
    cam.layers.enable(1);

    var ease = function (u) { return u * u * (3 - 2 * u); }, tip = HOME.clone(), from = HOME.clone(), W = 1, H = 1, iw, ih;
    reset = function () { from.copy(tip); };
    draw = function (st, r, u, clock) {
      var R = RD[r], c = PATH[part][R[0]], k, moving = 0, grip = R[0] ? 0 : 1, q = PT[part], shown;
      /* how much of this round has been moved */
      if (st === 4) moving = .3 * u; else if (st === 5) moving = r ? ease(u) : .3 + .7 * ease(u); else if (st === 6) moving = 1;
      if (r && st === 5) { if (r === 1) grip = u > .93 ? 1 - (u - .93) / .07 : 1; if (r === 3) grip = u > .93 ? (u - .93) / .07 : 0; }
      if (r === 1 && st === 6) grip = 0; if (r === 3 && st === 6) grip = 1;
      if (st === 0) tip.lerpVectors(from, HOME, ease(Math.min(1, u * 1.6)));
      else c.getPoint(R[1] + (R[2] - R[1]) * moving, tip);
      if (r === 3 && st === 6) tip.y += 1.2 * ease(u);
      pose(tip, grip, q.w);
      Object.keys(PT).forEach(function (k) { var o = PT[k]; o.g.position.copy(o.at); o.g.rotation.y = o.turn; o.g.scale.setScalar(st === 0 && !held && !reduce ? Math.min(1, .8 + u * 3) : 1); });
      if (r >= 2) {
        if (r === 3 && st === 6) q.g.position.set(tray.x, .07, tray.z); else q.g.position.set(tip.x, tip.y - q.h + .02, tip.z);
        q.g.rotation.y = yaw.rotation.y + q.off;
      }
      /* overlays */
      shown = st === 3 ? u * 1.25 : st === 4 || st === 5 ? 1 : 0;
      dots.forEach(function (d, i) {
        var s = R[1] + (R[3] - R[1]) * (i + 1) / N, done = s <= R[1] + (R[2] - R[1]) * moving + .001, next = st === 4 && !done && Math.floor(clock * 7) % 5 === i % 5;
        d.visible = shown > (i + .5) / N && !done; c.getPoint(s, d.position); d.scale.setScalar(next ? 1.5 : 1); d.material.opacity = s > R[2] + .001 ? .38 : 1;
      });
      if (st === 6 && u < .45) dots.forEach(function (d, i) { var s = R[1] + (R[3] - R[1]) * (i + 1) / N; if (s > R[2] + .001) { d.visible = true; d.material.opacity = .38 * (1 - u / .45); } });
      var look = st === 1 || st === 6; cone.forEach(function (o) { o.visible = look; }); if (look) { cone[0].material.opacity = .1 + .09 * Math.abs(Math.sin(clock * 2.6)); }
      leds.forEach(function (l, i) { l.material.emissiveIntensity = st === 2 ? .35 + .65 * Math.max(0, Math.sin(clock * 6 - i * 1.3)) : .06; });
      glowC.emissiveIntensity = st === 4 ? .9 : .06; ringM.emissiveIntensity = st === 4 ? .35 + .3 * Math.sin(clock * 16) : st === 5 ? .22 : 0;
      pulse.forEach(function (p, i) {
        var w = (clock * .75 + i / 3) % 1; p.visible = !reduce && (st === 1 || st === 2 || st === 3 || st === 6);
        if (p.visible) p.position.copy(along(st === 3 ? K2 : K1, w));
      });
      /* view */
      var sw = reduce ? 0 : Math.sin(clock * .12) * .1, tall = W / H < 1.2, dist = tall ? 16.4 : 13.4, a = .16 + sw, aim = V(tall ? .1 : -.95, tall ? 2.45 : 1.6, 0);
      cam.position.set(aim.x + Math.sin(a) * dist * .9, aim.y + dist * .42, Math.cos(a) * dist * .9); cam.lookAt(aim); cam.updateMatrixWorld();
      renderer.setScissorTest(false); renderer.setViewport(0, 0, W, H); renderer.clear(); renderer.render(scene, cam);
      var m = tall ? W - iw - 15 : 15, iy = H - (tall ? 15 : 63) - ih; renderer.setScissorTest(true); renderer.setScissor(m, iy, iw, ih); renderer.setViewport(m, iy, iw, ih); renderer.clear(); renderer.render(scene, rc);
      renderer.setScissorTest(false);
      /* one label, next to whatever is working; the two about the path sit in the clear air above it */
      var L = [null, ['Camera', EYE, -.1, .55], ['Computer running the model', PC, 0, 1.0], ['Planned movements', AIR, 0, 0], ['Fast controller', CTL, .1, .75], ['Arm follows the plan', AIR, 0, 0], ['Camera looks again', EYE, -.1, .55]][st];
      if (!L) { tag.textContent = ''; return; }
      if (tag.textContent !== L[0]) tag.textContent = L[0];
      var v = L[1].clone(); v.x += L[2]; v.y += L[3]; v.project(cam); var tw = tag.offsetWidth, th = tag.offsetHeight, x = (v.x + 1) / 2 * W - tw / 2, y = (1 - v.y) / 2 * H - th / 2;
      x = Math.max(8, Math.min(W - tw - 8, x)); if (tall) y = Math.max(y, ih + 44); else if (y < ih + 88) x = Math.max(x, m + iw + 10); y = Math.max(8, Math.min(H - th - 8, y));
      if (tall && L[1] === AIR) { x = (W - tw) / 2; y = H - th - 8; }   /* no clear air on a phone: sit below the bench */
      if (!tall && (L[1] === AIR || L[1] === PC)) { x = Math.max(m + iw + 12, W * .6 - tw / 2); y = 10; }   /* clear strip above the arm */
      tag.style.transform = 'translate(' + x.toFixed(1) + 'px,' + y.toFixed(1) + 'px)';
    };
    resize = function () {
      W = box.clientWidth; H = box.clientHeight; iw = Math.round(Math.max(118, Math.min(210, W * .27))); ih = Math.round(iw / 1.35);
      renderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1)); renderer.setSize(W, H, false); cam.aspect = W / H; cam.updateProjectionMatrix(); eye.style.width = iw + 'px'; eye.style.height = ih + 'px';
    };
  })();

  /* clock */
  var clock = 0, last = 0, raf = 0, on = false;
  function paint() { var b = BEATS[bi]; show(b[0]); draw(b[0], b[1], reduce ? 1 : Math.min(1, bt / b[2]), clock); }
  function frame(t) {
    raf = on ? requestAnimationFrame(frame) : 0;
    var dt = Math.min(.1, (t - last) / 1000 || 0); last = t; clock += dt; bt += dt;
    if (pauseT > 0) { pauseT -= dt; if (pauseT <= 0) { held = false; swap = true; say.removeAttribute('aria-live'); } }
    if (bt >= BEATS[bi][2]) {
      if (held) { bt = 0; if (BEATS[bi][0] === 0) reset(); }
      else { bt = 0; if (bi === LAST) { reset(); bi = 0; if (swap) setPart(part === 'bracket' ? 'bolt' : 'bracket'); } else bi++; }
    }
    paint();
  }
  function start() { if (!on && !reduce) { on = true; last = performance.now(); raf = requestAnimationFrame(frame); } }
  function stop() { on = false; cancelAnimationFrame(raf); }
  function picked() { pauseT = 60; swap = false; say.setAttribute('aria-live', 'polite'); }
  sB.forEach(function (b, i) { b.addEventListener('click', function () { picked(); held = true; reset(); bi = i; bt = 0; paint(); }); });
  pB.forEach(function (b) { b.addEventListener('click', function () { picked(); setPart(b.getAttribute('data-p')); if (!held) { reset(); bi = 0; } bt = 0; paint(); }); });
  resize(); if (reduce) bi = 3; paint();
  window.addEventListener('resize', function () { resize(); paint(); });
  if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { e[0].isIntersecting ? start() : stop(); }, { threshold: .05 }).observe(box); else start();
}());
