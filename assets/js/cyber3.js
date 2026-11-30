/* Cybersecurity series Part 3 (V5.89 draft).
   1) Figure 2: an animated replay of a ransomware attack against four copies of a small business's data. It tours the five
      stages on its own (countdown bar); picking a stage stops on it, and the tour resumes after a minute without clicks.
   2) The restore-time calculator: hours = GB x 8000 / (Mbps x share of speed) / 3600 + rebuild hours.
   No libraries. */
(function () {
  'use strict';
  var NAVY = '#0B2A5A', MUT = '#5A6475', GREEN = '#4D7F12', GF = '#E4F1D3', RED = '#B43E3E', RF = '#F8E1E1', OR = '#C27712', PALE = '#E6F0F7', GREY = '#EEF0F3';

  /* ---------------- Figure 2 ---------------- */
  var fig = document.getElementById('cy3');
  if (fig) (function () {
    var svg = document.getElementById('cy3-svg'), cap = document.getElementById('cy3-cap'), chips = fig.querySelector('.cy3-chips'), bar = fig.querySelector('.cy3-bar span');
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    // node states per stage: g = safe, r = lost, o = under attack, x = disconnected (safe), s = shielded
    var STAGES = [
      { n: 'Normal day', live: 'g', nas: 'g', sync: 'g', imm: 'g', off: 'x', atk: 0, flow: 'backup',
        cap: 'The server is backed up every night to a network drive in the office and to an immutable cloud backup, its files are synced to the cloud, and once a week a USB drive is plugged in, filled and taken off site.' },
      { n: 'Attacker gets in', live: 'g', nas: 'g', sync: 'g', imm: 'g', off: 'x', atk: 1, flow: 'in',
        cap: 'An attacker logs in with a password stolen in a phishing email. There is no multi-factor authentication, so nothing stops them. For two weeks they look around quietly and find the backups.' },
      { n: 'Backups attacked', live: 'g', nas: 'r', sync: 'g', imm: 's', off: 'x', atk: 2, flow: 'hunt',
        cap: 'Before encrypting anything, the attacker deletes the network drive backup using the admin password. They try to delete the immutable cloud copy, but it is locked until its retention date. The weekly USB drive is not connected, so they cannot reach it.' },
      { n: 'Encryption', live: 'r', nas: 'r', sync: 'r', imm: 's', off: 'x', atk: 3, flow: 'enc',
        cap: 'The attacker encrypts the server and leaves a ransom note. Within minutes the sync service copies the encrypted files to the cloud over the current versions. Two of the four copies can no longer be relied on.' },
      { n: 'Recovery', live: 'g', nas: 'r', sync: 'r', imm: 'g', off: 'g', atk: 0, flow: 'restore',
        cap: 'The business does not pay. With the attacker locked out and passwords reset, the IT provider restores the server from the immutable cloud copy, and last week’s drive fills a gap. Copies the attacker could not reach or change are the ones that saved the business.' }];
    var NODES = {
      live: { x: 30, y: 120, w: 170, h: 90, t: ['Server and PCs', 'live data'] },
      nas: { x: 320, y: 20, w: 210, h: 64, t: ['Network drive', 'always connected'] },
      sync: { x: 320, y: 108, w: 210, h: 64, t: ['Cloud sync folder', 'copies every change'] },
      imm: { x: 320, y: 196, w: 210, h: 64, t: ['Immutable cloud backup', 'locked for 30 days'] },
      off: { x: 650, y: 196, w: 180, h: 64, t: ['Weekly USB drive', 'disconnected, off site'] } };
    var cur = 0, timer = null, start = 0, DUR = 6500, paused = false, resumeT = null;
    chips.innerHTML = STAGES.map(function (s, i) { return '<button type="button" role="tab" aria-selected="false" data-i="' + i + '">' + (i + 1) + '. ' + s.n + '</button>'; }).join('');
    function col(st) { return st === 'r' ? [RF, RED] : st === 'x' ? [GREY, '#8794A1'] : st === 's' ? [GF, GREEN] : st === 'o' ? ['#FFF6EC', OR] : [GF, GREEN]; }
    function label(st) { return st === 'r' ? 'Lost' : st === 'x' ? 'Offline: out of reach' : st === 's' ? 'Locked: survives' : 'OK'; }
    function node(k, st) {
      var n = NODES[k], c = col(st), o = '';
      o += '<rect x="' + n.x + '" y="' + n.y + '" width="' + n.w + '" height="' + n.h + '" rx="9" fill="' + c[0] + '" stroke="' + c[1] + '" stroke-width="' + (st === 'r' ? 2.2 : 1.4) + '"' + (st === 'x' ? ' stroke-dasharray="6 4"' : '') + ' class="cy3-n"/>';
      var cy = n.y + n.h / 2 - (n.h > 70 ? 14 : 9);
      o += '<text x="' + (n.x + n.w / 2) + '" y="' + cy + '" text-anchor="middle" font-weight="600" fill="' + NAVY + '">' + n.t[0] + '</text>';
      o += '<text x="' + (n.x + n.w / 2) + '" y="' + (cy + 17) + '" text-anchor="middle" font-size="12" fill="' + MUT + '">' + n.t[1] + '</text>';
      o += '<text x="' + (n.x + n.w / 2) + '" y="' + (cy + (n.h > 70 ? 42 : 35)) + '" text-anchor="middle" font-size="12" font-weight="600" fill="' + c[1] + '">' + label(st) + '</text>';
      if (st === 's') o += shield(n.x + 16, n.y + n.h - 26);
      if (st === 'r') o += '<path d="M' + (n.x + 10) + ',' + (n.y + 10) + ' l14,14 M' + (n.x + 24) + ',' + (n.y + 10) + ' l-14,14" stroke="' + RED + '" stroke-width="2.4"/>';
      return o;
    }
    function shield(x, y) { return '<path d="M' + x + ',' + y + ' l9,3 v7 c0,6 -4,9 -9,11 c-5,-2 -9,-5 -9,-11 v-7 z" fill="' + GREEN + '"/><path d="M' + (x - 3.5) + ',' + (y + 11) + ' l2.5,3 l5,-6" stroke="#fff" stroke-width="1.8" fill="none"/>'; }
    function line(x1, y1, x2, y2, c, dash, anim) {
      return '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" stroke="' + c + '" stroke-width="2"' + (dash ? ' stroke-dasharray="' + dash + '"' : '') + ' marker-end="url(#cy3a-' + (c === RED ? 'r' : c === GREEN ? 'g' : 'n') + ')"' + (anim && !reduce ? ' class="cy3-flow"' : '') + '/>';
    }
    function draw(i) {
      var s = STAGES[i], o = '<defs>' + ['r', 'g', 'n'].map(function (k) { var c = k === 'r' ? RED : k === 'g' ? GREEN : MUT; return '<marker id="cy3a-' + k + '" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="' + c + '"/></marker>'; }).join('') + '</defs>';
      var L = NODES.live, rx = L.x + L.w, my = L.y + L.h / 2;
      function path(d, c, dash, anim) { return '<path d="' + d + '" fill="none" stroke="' + c + '" stroke-width="2"' + (dash ? ' stroke-dasharray="' + dash + '"' : '') + ' stroke-linejoin="round" marker-end="url(#cy3a-' + (c === RED ? 'r' : c === GREEN ? 'g' : 'n') + ')"' + (anim && !reduce ? ' class="cy3-flow"' : '') + '/>'; }
      var cx = NODES.nas.x - 4, ny = NODES.nas.y + 32, sy = NODES.sync.y + 32, iy = NODES.imm.y + 32;
      // flows: right-angle lines from the server's right face to each copy's left face (normal day only)
      if (s.flow === 'backup') {
        o += path('M' + rx + ',' + (my - 20) + ' H240 V' + ny + ' H' + cx, MUT, '5 4', true);
        o += path('M' + rx + ',' + my + ' H260 V' + sy + ' H' + cx, MUT, '5 4', true);
        o += path('M' + rx + ',' + (my + 20) + ' H280 V' + iy + ' H' + cx, MUT, '5 4', true);
      }
      if (s.flow !== 'restore') {
        o += '<line x1="' + (NODES.imm.x + NODES.imm.w) + '" y1="240" x2="' + (NODES.off.x - 4) + '" y2="240" stroke="#8794A1" stroke-width="1.6" stroke-dasharray="2 5"/>';
        o += '<text x="' + ((NODES.imm.x + NODES.imm.w + NODES.off.x) / 2) + '" y="256" text-anchor="middle" font-size="11.5" fill="' + MUT + '">plugged in weekly</text>';
      }
      if (s.flow === 'enc') o += path('M' + rx + ',' + my + ' H260 V' + sy + ' H' + cx, RED, '5 4', true);
      if (s.flow === 'restore') {
        // into the server's bottom face, running below it
        o += path('M' + (NODES.imm.x) + ',' + (iy + 10) + ' H' + (L.x + 110) + ' V' + (L.y + L.h + 4), GREEN, '8 5', true);
        o += path('M' + (NODES.off.x + 40) + ',' + (NODES.off.y + NODES.off.h) + ' V300 H' + (L.x + 60) + ' V' + (L.y + L.h + 4), GREEN, '8 5', true);
        o += '<text x="420" y="292" text-anchor="middle" font-size="12" font-weight="600" fill="' + GREEN + '">restore from the copies that survived</text>';
      }
      // attacker: top left above the server; lines run at right angles and enter the left or top face of a box
      if (s.atk) {
        var ax = L.x + L.w / 2, ay = 34;
        o += '<g><circle cx="' + ax + '" cy="' + (ay - 12) + '" r="10" fill="' + RED + '"/><path d="M' + (ax - 16) + ',' + (ay + 16) + ' c0,-15 32,-15 32,0 z" fill="' + RED + '"/></g>';
        o += '<text x="' + (ax - 26) + '" y="' + (ay + 4) + '" text-anchor="end" font-size="12" font-weight="600" fill="' + RED + '">Attacker</text>';
        if (s.atk === 1 || s.atk === 3) {
          o += line(ax, ay + 20, ax, L.y - 4, RED, '6 4', true);
          o += '<text x="' + (ax + 10) + '" y="' + (ay + 52) + '" font-size="12" font-weight="600" fill="' + RED + '">' + (s.atk === 1 ? 'logs in with a stolen password' : 'encrypts') + '</text>';
        }
        if (s.atk === 2) {
          o += path('M' + (ax + 22) + ',' + (ay + 6) + ' H' + cx, RED, '6 4', true);
          o += '<text x="' + ((ax + 22 + cx) / 2) + '" y="' + (ay - 1) + '" text-anchor="middle" font-size="12" font-weight="600" fill="' + RED + '">deletes</text>';
          o += path('M' + (ax + 22) + ',' + (ay + 24) + ' H290 V' + iy + ' H' + cx, RED, '6 4', true);
          o += '<text x="282" y="' + (NODES.sync.y + 26) + '" text-anchor="end" font-size="12" font-weight="600" fill="' + RED + '">tries to</text><text x="282" y="' + (NODES.sync.y + 41) + '" text-anchor="end" font-size="12" font-weight="600" fill="' + RED + '">delete</text>';
          o += '<text x="' + (NODES.imm.x + NODES.imm.w + 10) + '" y="' + (NODES.imm.y + 20) + '" font-size="12" font-weight="600" fill="' + GREEN + '">refused, locked</text>';
        }
      }
      ['live', 'nas', 'sync', 'imm', 'off'].forEach(function (k) { o += node(k, s[k]); });
      if (s.live === 'r') o += '<rect x="' + (L.x + 30) + '" y="' + (L.y + L.h + 10) + '" width="110" height="26" rx="5" fill="' + RED + '"/><text x="' + (L.x + 85) + '" y="' + (L.y + L.h + 28) + '" text-anchor="middle" font-size="12" font-weight="600" fill="#fff">Ransom note</text>';
      var saved = ['nas', 'sync', 'imm', 'off'].filter(function (k) { return s[k] !== 'r'; }).length;
      o += '<text x="830" y="24" text-anchor="end" font-size="12.5" font-weight="600" fill="' + (saved < 4 && s.flow !== 'restore' ? RED : GREEN) + '">Backups usable: ' + saved + ' of 4</text>';
      svg.innerHTML = o;
      cap.textContent = (i + 1) + '. ' + s.n + '. ' + s.cap;
      Array.prototype.forEach.call(chips.children, function (b, j) { b.setAttribute('aria-selected', j === i ? 'true' : 'false'); });
    }
    function go(i) { cur = (i + STAGES.length) % STAGES.length; draw(cur); start = performance.now(); }
    function tick(t) {
      if (!paused) { var f = (t - start) / DUR; if (f >= 1) { go(cur + 1); f = 0; } bar.style.width = (f * 100).toFixed(1) + '%'; }
      timer = requestAnimationFrame(tick);
    }
    chips.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      paused = true; bar.style.width = '0'; go(+b.dataset.i);
      clearTimeout(resumeT); resumeT = setTimeout(function () { paused = false; start = performance.now(); }, 60000);
    });
    go(0);
    if (reduce) { paused = true; bar.parentNode.hidden = true; }
    var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (en) {
      en.forEach(function (x) { if (x.isIntersecting) { if (!timer) { start = performance.now(); timer = requestAnimationFrame(tick); } } else if (timer) { cancelAnimationFrame(timer); timer = null; } });
    }) : null;
    if (io) io.observe(fig); else timer = requestAnimationFrame(tick);
  })();

  /* ---------------- restore-time calculator ---------------- */
  var $ = function (id) { return document.getElementById(id); };
  if (!$('c3-gb')) return;
  function hm(h) { return h < 1 ? Math.round(h * 60) + ' min' : h < 48 ? h.toFixed(h < 10 ? 1 : 0) + ' hours' : (h / 24).toFixed(1) + ' days'; }
  function gb(v) { return v >= 1000 ? (v / 1000).toFixed(v % 1000 ? 1 : 0) + ' TB' : v + ' GB'; }
  function sp(v) { return v >= 1000 ? (+(v / 1000).toFixed(2)) + ' Gbps' : v + ' Mbps'; }
  function calc() {
    var g = +$('c3-gb').value, m = +$('c3-mbps').value, l = +$('c3-local').value, e = +$('c3-eff').value / 100, r = +$('c3-rebuild').value, t = +$('c3-target').value;
    $('c3-gb-o').textContent = gb(g); $('c3-mbps-o').textContent = sp(m); $('c3-local-o').textContent = sp(l); $('c3-eff-o').textContent = Math.round(e * 100) + '%';
    $('c3-rebuild-o').textContent = r + ' hours'; $('c3-target-o').textContent = t < 48 ? t + ' hours' : (t / 24).toFixed(t % 24 ? 1 : 0) + ' days';
    var hc = g * 8000 / (m * e) / 3600 + r, hl = g * 8000 / (l * e) / 3600 + r;
    $('c3-cloud').textContent = hm(hc); $('c3-loc').textContent = hm(hl);
    $('c3-cloudn').textContent = hc <= t ? 'meets your target' : 'misses your target by ' + hm(hc - t);
    $('c3-locn').textContent = hl <= t ? 'meets your target' : 'misses your target by ' + hm(hl - t);
    $('c3-rate').textContent = gb(Math.round(m * e * 3600 / 8000));
    $('c3-read').textContent = hc <= t ? 'A cloud-only restore meets your target at these speeds. Test it to confirm.' :
      hl <= t ? 'A cloud-only restore is too slow for your target; a local immutable copy would meet it. Restore the most important systems first.' :
      'Neither copy meets your target at these speeds. Restore the most important systems first, shorten the rebuild with a written procedure, or ask your provider about faster recovery options.';
  }
  ['gb', 'mbps', 'local', 'eff', 'rebuild', 'target'].forEach(function (k) { $('c3-' + k).addEventListener('input', calc); });
  calc();
})();
