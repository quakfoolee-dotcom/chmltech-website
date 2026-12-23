/* Physical AI Part 1. (1) Fixed program against learned policy, top view, looping. (2) "Is this Physical AI?" test. */
(function () {
  'use strict';
  var $ = function (i) { return document.getElementById(i); };

  /* ---------- 1. two arms ---------- */
  (function () {
    var root = $('ph1'), cv = $('ph1-c'); if (!root || !cv || !cv.getContext) return;
    var g = cv.getContext('2d'), still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    var NOM = { x: 105, y: 205 }, TRAY = { x: 295, y: 205 }, HOME = { x: 200, y: 160 }, BASE = { x: 200, y: 34 }, L1 = 135, L2 = 125, T = 8.5;
    var CASES = {
      same: { dx: 0, dy: 0, a: 0, f: 'ok', l: 'ok', F: 'Places the part', L: 'Places the part', say: 'The part is where it was taught. Both arms do the job, and the fixed one does it without a camera or a model.' },
      shift: { dx: -6, dy: 52, a: 0, f: 'miss', l: 'ok', F: 'Misses, carries nothing', L: 'Places the part', say: 'The part has slid along the table. The fixed arm closes on air and carries on as if it had worked. The learned policy sees the part and goes to it.' },
      turn: { dx: 0, dy: 0, a: 1.08, f: 'hit', l: 'ok', F: 'Hits the part, stops', L: 'Places the part', say: 'The part is in place but turned. The fixed gripper comes down on top of it and stops. The learned policy turns its wrist to match.' },
      other: { dx: 0, dy: 0, a: 0, round: 1, f: 'hit', l: 'ask', F: 'Hits the part, stops', L: 'Stops, asks for help', say: 'A round part arrives that neither arm has met. The fixed arm collides with it. The learned policy has no training on it, so it stops and asks for a person.' },
      dark: { dx: 0, dy: 0, a: 0, dark: 1, f: 'ok', l: 'ask', F: 'Places the part', L: 'Stops, asks for help', say: 'The light has failed but the part is in place. The fixed arm never needed to see, so it works. The learned policy cannot trust its camera and asks for help.' }
    };
    var KEYS = Object.keys(CASES), cur = 'same', t0 = 0, tour = !still, wake = 0, on = false, raf = 0, W = 0, H = 0;
    var ease = function (u) { u = Math.max(0, Math.min(1, u)); return u * u * (3 - 2 * u); };
    function ik(p) {
      var x = p.x - BASE.x, y = p.y - BASE.y, d = Math.min(Math.hypot(x, y), L1 + L2 - 1), b = Math.atan2(y, x);
      var A = Math.acos((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d)), q1 = b - A;
      return [q1, Math.atan2(y - L1 * Math.sin(q1), x - L1 * Math.cos(q1))];
    }
    function mix(p, q, u) { var a = ik(p), b = ik(q); u = ease(u); return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u]; }
    /* state of one arm at time t: joints, wrist angle, finger opening, where the part is */
    function state(kind, c, t) {
      var lrn = kind === 'l', out = c[kind], part = { x: NOM.x + c.dx, y: NOM.y + c.dy, a: c.a }, aim = lrn ? part : { x: NOM.x, y: NOM.y, a: 0 };
      var t1 = lrn ? 1.6 : 0.5, t2 = t1 + 1.4, t3 = t2 + 0.4, t4 = t3 + 1.7, t5 = t4 + 0.4, t6 = t5 + 1.2;
      var s = { q: ik(HOME), w: 0, o: 27, part: part, held: false, look: lrn && t < t2, res: '' };
      if (out === 'ask') { s.look = true; if (t > 2) s.res = 'ask'; return s; }
      if (t < t1) return s;
      if (t < t2) { s.q = mix(HOME, aim, (t - t1) / 1.4); s.w = aim.a * ease((t - t1) / 1.4); return s; }
      if (out === 'hit') { s.q = ik(aim); s.res = 'hit'; return s; }
      if (t < t3) { s.q = ik(aim); s.w = aim.a; s.o = 27 - 9 * ease((t - t2) / 0.4); return s; }
      if (t < t4) { s.q = mix(aim, TRAY, (t - t3) / 1.7); s.w = aim.a * (1 - ease((t - t3) / 1.7)); s.o = 18; s.held = out === 'ok'; return s; }
      s.o = 18 + 9 * ease((t - t4) / 0.4); s.q = t < t5 ? ik(TRAY) : mix(TRAY, HOME, (t - t5) / 1.2);
      if (out === 'ok') s.part = { x: TRAY.x, y: TRAY.y, a: 0 };
      s.res = out; return s;
    }
    function rr(x, y, w, h, r) { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); }
    function drawPart(p, round) {
      g.save(); g.translate(p.x, p.y); g.rotate(p.a); g.lineWidth = 1.5;
      if (round) { g.fillStyle = '#E3A857'; g.strokeStyle = '#7A4705'; g.beginPath(); g.arc(0, 0, 33, 0, 7); g.fill(); g.stroke(); g.fillStyle = '#3A5278'; g.beginPath(); g.arc(0, 0, 11, 0, 7); g.fill(); g.stroke(); }
      else { g.fillStyle = '#C9D6E6'; g.strokeStyle = '#5A6B84'; rr(-36, -14, 72, 28, 4); g.fill(); g.stroke(); g.fillStyle = '#3A5278'; g.beginPath(); g.arc(22, 0, 5.5, 0, 7); g.fill(); }
      g.restore();
    }
    function link(a, b, w, col) { g.lineCap = 'round'; g.lineWidth = w + 3; g.strokeStyle = '#071B3A'; g.beginPath(); g.moveTo(a.x, a.y); g.lineTo(b.x, b.y); g.stroke(); g.lineWidth = w; g.strokeStyle = col; g.stroke(); g.lineCap = 'butt'; }
    function label(s, x, y, px, col, al, bold) { g.font = (bold ? '600 ' : '') + px + 'px Inter,system-ui,sans-serif'; g.textAlign = al || 'left'; g.fillStyle = col; g.fillText(s, x, y); }
    var RES = { ok: ['Placed', '#8DC63F'], miss: ['Missed: nothing in the tray', '#FF9A8F'], hit: ['Stopped: hit the part', '#FF9A8F'], ask: ['Stopped: asks for help', '#F2B45A'], '': ['Working', '#B4C2D6'] };
    function icon(r, x, y, s) {
      var c = RES[r][1]; g.lineWidth = 2.4; g.strokeStyle = c; g.beginPath(); g.arc(x, y, s, 0, 7); g.stroke(); g.beginPath();
      if (r === 'ok') { g.moveTo(x - s * .45, y); g.lineTo(x - s * .1, y + s * .4); g.lineTo(x + s * .5, y - s * .35); g.stroke(); }
      else if (r === 'ask') label('?', x, y + s * .55, Math.round(s * 1.6), c, 'center', true);
      else if (r) { var k = s * .4; g.moveTo(x - k, y - k); g.lineTo(x + k, y + k); g.moveTo(x + k, y - k); g.lineTo(x - k, y + k); g.stroke(); }
    }
    function cell(x0, y0, w, h, kind, c, t) {
      var s = state(kind, c, t), lrn = kind === 'l', k = Math.min(w / 400, (h - 72) / 310), ox = x0 + (w - 400 * k) / 2;
      label(lrn ? 'Learned policy' : 'Fixed program', x0 + 16, y0 + 25, 16, '#fff', 'left', true);
      icon(s.res, x0 + 24, y0 + h - 20, 9); label(RES[s.res][0], x0 + 42, y0 + h - 15, 14, RES[s.res][1], 'left', true);
      g.save(); g.translate(ox, y0 + 34); g.scale(k, k);
      /* tables */
      [[30, 'Pick'], [220, 'Tray']].forEach(function (b) { g.fillStyle = '#1D3B66'; g.strokeStyle = '#3F628F'; g.lineWidth = 1.5; rr(b[0], 145, 150, 145, 8); g.fill(); g.stroke(); });
      g.setLineDash([5, 4]); g.strokeStyle = '#8FA6C6'; g.lineWidth = 1.5;
      rr(NOM.x - 40, NOM.y - 18, 80, 36, 5); g.stroke(); rr(TRAY.x - 40, TRAY.y - 18, 80, 36, 5); g.stroke(); g.setLineDash([]);
      var J = { x: BASE.x + L1 * Math.cos(s.q[0]), y: BASE.y + L1 * Math.sin(s.q[0]) }, E = { x: J.x + L2 * Math.cos(s.q[1]), y: J.y + L2 * Math.sin(s.q[1]) };
      var p = s.held ? { x: E.x, y: E.y, a: s.w } : s.part;
      if (s.look && E.x - p.x > 62) { g.fillStyle = c.dark ? 'rgba(242,180,90,.10)' : 'rgba(120,190,255,.20)'; g.beginPath(); g.moveTo(E.x, E.y); g.lineTo(p.x - 14, p.y - 34); g.lineTo(p.x - 14, p.y + 34); g.closePath(); g.fill(); }
      drawPart(p, c.round);
      if (c.dark) { g.fillStyle = 'rgba(3,10,26,.62)'; rr(28, 143, 344, 149, 8); g.fill(); }
      if (s.look && t > 0.7) {
        var bad = c.l === 'ask'; g.save(); g.translate(p.x, p.y); g.rotate(p.a); g.strokeStyle = bad ? '#F2B45A' : '#8DC63F'; g.lineWidth = 2.4; if (bad) g.setLineDash([6, 5]);
        rr(-46, bad && !c.dark ? -42 : -23, 92, bad && !c.dark ? 84 : 46, 4); g.stroke(); g.restore(); g.setLineDash([]);
      }
      /* arm */
      g.fillStyle = '#2B4A78'; rr(BASE.x - 34, BASE.y - 24, 68, 48, 8); g.fill();
      var col = lrn ? '#8DC63F' : '#5FB0DF';
      link(BASE, J, 22, col); link(J, E, 16, col);
      g.save(); g.translate(E.x, E.y); g.rotate(s.w);
      g.fillStyle = '#F6F5F1'; g.strokeStyle = '#071B3A'; g.lineWidth = 1.5;
      [-1, 1].forEach(function (d) { rr(-12, d * s.o - 4.5, 24, 9, 2); g.fill(); g.stroke(); });
      g.lineWidth = 5; g.strokeStyle = '#F6F5F1'; g.beginPath(); g.moveTo(0, -s.o + 4); g.lineTo(0, s.o - 4); g.stroke(); g.restore();
      [[BASE, 13], [J, 10], [E, 8]].forEach(function (q) { g.fillStyle = '#F6F5F1'; g.beginPath(); g.arc(q[0].x, q[0].y, q[1], 0, 7); g.fill(); g.fillStyle = '#0B2A5A'; g.beginPath(); g.arc(q[0].x, q[0].y, q[1] * .45, 0, 7); g.fill(); });
      if (lrn) { g.fillStyle = '#0B2A5A'; g.strokeStyle = '#fff'; g.lineWidth = 1.5; rr(E.x + 11, E.y - 8, 20, 15, 3); g.fill(); g.stroke(); g.fillStyle = '#78BEFF'; g.beginPath(); g.arc(E.x + 21, E.y - .5, 4, 0, 7); g.fill(); }
      if (s.res === 'hit') { g.fillStyle = '#0A2144'; g.beginPath(); g.arc(E.x - 50, E.y - 38, 17, 0, 7); g.fill(); icon('hit', E.x - 50, E.y - 38, 13); }
      if (s.res === 'ask') { g.fillStyle = '#0A2144'; g.beginPath(); g.arc(E.x - 46, E.y - 28, 19, 0, 7); g.fill(); icon('ask', E.x - 46, E.y - 28, 15); }
      var fs = Math.max(13, 12.5 / k); label('Pick table', 105, 306, fs, '#B4C2D6', 'center'); label('Tray', 295, 306, fs, '#B4C2D6', 'center');
      g.restore();
    }
    function size() { var r = cv.getBoundingClientRect(), d = Math.min(devicePixelRatio || 1, 2); W = r.width; H = r.height; cv.width = Math.round(W * d); cv.height = Math.round(H * d); g.setTransform(d, 0, 0, d, 0, 0); }
    function draw(t) {
      if (!W) return; g.clearRect(0, 0, W, H); var c = CASES[cur], stack = W < 560; g.strokeStyle = '#2D4F80'; g.lineWidth = 1; g.beginPath();
      if (stack) { cell(0, 0, W, H / 2, 'f', c, t); cell(0, H / 2, W, H / 2, 'l', c, t); g.beginPath(); g.moveTo(0, H / 2); g.lineTo(W, H / 2); }
      else { cell(0, 0, W / 2, H, 'f', c, t); cell(W / 2, 0, W / 2, H, 'l', c, t); g.beginPath(); g.moveTo(W / 2, 0); g.lineTo(W / 2, H); }
      g.strokeStyle = '#2D4F80'; g.lineWidth = 1; g.stroke();
    }
    function pick(k) {
      cur = k; t0 = performance.now(); var c = CASES[k];
      root.querySelectorAll('.ph-btn').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.c === k); });
      $('ph1-say').setAttribute('aria-live', tour ? 'off' : 'polite');
      $('ph1-f').textContent = c.F; $('ph1-l').textContent = c.L; $('ph1-say').textContent = c.say; if (still) draw(7.6);
    }
    function frame(now) {
      if (!on) { raf = 0; return; }
      if (!tour && now > wake) tour = true;
      var t = (now - t0) / 1000; if (t > T) { if (tour) pick(KEYS[(KEYS.indexOf(cur) + 1) % KEYS.length]); else t0 = now; t = 0; }
      draw(t); raf = requestAnimationFrame(frame);
    }
    root.querySelectorAll('.ph-btn').forEach(function (b) { b.addEventListener('click', function () { tour = false; wake = performance.now() + 60000; pick(b.dataset.c); }); });
    size(); pick('same'); draw(still ? 7.6 : 0);
    new ResizeObserver(function () { size(); draw(still ? 7.6 : (performance.now() - t0) / 1000); }).observe(cv);
    var seen = false;
    function go() { var was = on; on = seen && !document.hidden && !still; if (on && !was) t0 = performance.now(); if (on && !raf) raf = requestAnimationFrame(frame); }
    new IntersectionObserver(function (e) { seen = e[e.length - 1].isIntersecting; go(); }, { threshold: .15 }).observe(cv);
    document.addEventListener('visibilitychange', go);
  })();

  /* ---------- 2. the five-question test ---------- */
  (function () {
    var box = $('ph1-test'); if (!box) return;
    function verdict(a) {
      var sense = a[0], act = a[1], learned = a[2], loop = a[3], copes = a[4];
      if (!act) return sense ? ['This is monitoring or a digital twin', 'It watches and informs, and a person acts. Judge it on whether it changes decisions. The robot safety and trial questions in this series do not apply.']
        : ['This is software, possibly an AI agent', 'It works on records and messages, and nothing physical moves. Judge it on accuracy, permissions and who checks its work.'];
      if (!learned) return sense || copes ? ['This is automation with sensors', 'It adjusts within limits someone wrote, for example by using a camera to find the part. This is proven technology. Ask what range of positions and parts it accepts.']
        : ['This is ordinary automation', 'It repeats a written program. That is the right choice when the part and its position stay the same. Ask about changeover time.'];
      if (!sense) return ['The claim does not add up yet', 'A trained model that moves things without measuring them cannot react to anything. Ask the vendor what it senses and when.'];
      if (!loop) return ['Partly Physical AI: it looks once, then moves', 'A trained model plans the movement, but nothing corrects it on the way. Ask what happens if the part slips or shifts after the look.'];
      if (!copes) return ['Physical AI in design, without the benefit', 'It has the full loop but does not handle variation, which is the reason to pay for it. Compare it with a fixed program before going further.'];
      return ['This is Physical AI', 'It has the full loop and copes with change. Ask what it was trained on, how often a person has to help, and for a trial on your own parts.'];
    }
    function read() { var a = []; for (var i = 1; i < 6; i++) { var r = box.querySelector('input[name="ph1-q' + i + '"]:checked'); a.push(r ? r.value === 'y' : null); } return a; }
    var last = '';
    function show() {
      var a = read(), n = a.filter(function (v) { return v === null; }).length;
      var v = n ? ['Answer all five questions', n === 5 ? 'Your verdict appears here. Nothing you enter leaves this page.' : n + (n > 1 ? ' questions' : ' question') + ' to go.'] : verdict(a);
      if (v.join() === last) return; last = v.join(); $('ph1-v').innerHTML = ''; var s = document.createElement('strong'), p = document.createElement('span'); s.textContent = v[0]; p.textContent = v[1]; $('ph1-v').append(s, p);
    }
    box.addEventListener('change', show);
    box.querySelectorAll('.ph1-ex').forEach(function (b) { b.addEventListener('click', function () { b.dataset.a.split('').forEach(function (v, i) { box.querySelector('input[name="ph1-q' + (i + 1) + '"][value="' + v + '"]').checked = true; }); show(); }); });
    show(); window.addEventListener('pageshow', show);
  })();
})();
