/* Cybersecurity series Part 5: multi-factor coverage check (V5.89 draft).
   Each system: passkey/key 3, app or push 2, text code 1, none 0, not used = left out. Weighted by data-w (3 = most critical).
   Score = sum(points x weight) / sum(3 x weight). Nothing leaves the page. */
(function () {
  var box = document.querySelector('.cy5'); if (!box) return;
  var rows = Array.prototype.slice.call(box.querySelectorAll('.cy5-row'));
  var $ = function (id) { return document.getElementById(id); };
  box.addEventListener('change', function () {
    var pts = 0, max = 0, n = 0, none = [], pr = 0, weak = [];
    rows.forEach(function (r) {
      var c = r.querySelector('input:checked'); if (!c) return; n++;
      r.classList.remove('ok', 'part', 'gap');
      if (c.value === 'na') return;
      var v = +c.value, w = +r.dataset.w, t = r.querySelector('.cy5-t').textContent;
      pts += v * w; max += 3 * w;
      if (v === 0) { none.push({ t: t, w: w }); r.classList.add('gap'); } else if (v === 3) { pr++; r.classList.add('ok'); } else { r.classList.add('part'); if (w === 3) weak.push(t); }
    });
    if (!n) return;
    var sc = max ? Math.round(pts / max * 100) : 0;
    if (!max) { $('cy5-score').textContent = '–'; $('cy5-n').textContent = n < rows.length ? 'Based on ' + n + ' of ' + rows.length + ' answered' : 'No systems marked as in use'; $('cy5-none').textContent = 0; $('cy5-pr').textContent = 0; $('cy5-next').innerHTML = ''; return; }
    $('cy5-score').textContent = max ? sc + '%' : '–';
    $('cy5-n').textContent = n < rows.length ? 'Based on ' + n + ' of ' + rows.length + ' answered' : sc >= 85 ? 'Strong coverage' : sc >= 60 ? 'Good, with gaps to close' : 'Important accounts are exposed';
    $('cy5-none').textContent = none.length; $('cy5-pr').textContent = pr;
    none.sort(function (a, b) { return b.w - a.w; });
    var html = '';
    if (none.length) html += '<p class="cy2-h"><strong>Turn on multi-factor first for:</strong></p><ol class="cy2-todo">' + none.map(function (x) { return '<li>' + x.t + '</li>'; }).join('') + '</ol>';
    if (weak.length) html += '<p class="cy2-h" style="margin-top:8px"><strong>Move to passkeys or security keys next:</strong> ' + weak.join('; ') + '.</p>';
    if (!none.length && !weak.length && n === rows.length) html = '<p class="cy2-h"><strong>Well covered.</strong> Check the multi-factor report every quarter and turn off older sign-in methods that skip it.</p>';
    $('cy5-next').innerHTML = html;
  });
})();
