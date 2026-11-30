/* Cybersecurity series Part 2: baseline controls self-check (V5.89 draft).
   Yes = 2, Partly = 1, No = 0 for each of the 13 Cyber Centre controls; score = points / 26.
   "Do these first" lists missing or partial controls in priority order (data-p: 1 = first). Nothing leaves the page. */
(function () {
  var box = document.querySelector('.cy2'); if (!box) return;
  var rows = Array.prototype.slice.call(box.querySelectorAll('.cy2-row'));
  var $ = function (id) { return document.getElementById(id); };
  var TIP = {
    1: 'Write a one-page incident plan and print it.', 2: 'Turn on automatic updates everywhere; list devices past end of support.',
    3: 'Check anti-malware is installed and up to date on every device.', 4: 'Change default passwords on routers, printers and cameras.',
    5: 'Turn on multi-factor authentication for email, remote access, banking and admin accounts.', 6: 'Run short phishing and payment-fraud training; agree a call-back rule.',
    7: 'Keep one backup offline or immutable and test a full restore.', 8: 'Encrypt laptops and phones and set up remote wipe.',
    9: 'Use a supported business firewall, VPN with multi-factor, guest Wi-Fi and DMARC on email.', 10: 'List your cloud services and providers and who has admin rights.',
    11: 'Ask your web developer how the site is kept secure and patched.', 12: 'Separate admin accounts; remove leavers the same day.', 13: 'Allow only encrypted, company-owned USB drives.'
  };
  function update() {
    var pts = 0, n = 0, y = 0, p = 0, no = 0, todo = [];
    rows.forEach(function (r) {
      var c = r.querySelector('input:checked'); if (!c) return;
      n++; var v = +c.value; pts += v;
      if (v === 2) y++; else { if (v === 1) p++; else no++; todo.push({ c: +r.dataset.c, p: +r.dataset.p, v: v, t: r.querySelector('.cy2-t').textContent }); }
      r.classList.toggle('ok', v === 2); r.classList.toggle('part', v === 1); r.classList.toggle('gap', v === 0);
    });
    if (!n) return;
    var sc = Math.round(pts / (2 * n) * 100);
    $('cy2-score').textContent = sc + '%';
    var key = rows.filter(function (r) { var c = r.querySelector('input:checked'); return c && c.value === '0' && ['5', '2', '7'].indexOf(r.dataset.c) >= 0; })
      .map(function (r) { return { 5: 'multi-factor', 2: 'updates', 7: 'backups' }[r.dataset.c]; });
    var partKey = rows.some(function (r) { var c = r.querySelector('input:checked'); return c && c.value === '1' && ['5', '2', '7'].indexOf(r.dataset.c) >= 0; });
    $('cy2-scoren').textContent = key.length ? 'Exposed: ' + key.join(', ') + ' missing' : partKey ? 'Close the gaps in multi-factor, updates or backups first' : n < rows.length ? 'Based on ' + n + ' of ' + rows.length + ' answered' :
      sc >= 85 ? 'Strong baseline. Keep testing it.' : sc >= 60 ? 'A good start with clear gaps' : sc >= 35 ? 'Exposed in several areas' : 'Highly exposed';
    $('cy2-yes').textContent = y; $('cy2-part').textContent = p; $('cy2-no').textContent = no;
    todo.sort(function (a, b) { return a.v - b.v || a.p - b.p; });
    $('cy2-next').innerHTML = todo.length ? '<p class="cy2-h"><strong>Do these first</strong></p><ol class="cy2-todo">' + todo.slice(0, 5).map(function (t) {
      return '<li><strong>Control ' + t.c + ', ' + t.t.toLowerCase() + (t.v === 1 ? ' (partly in place)' : '') + ':</strong> ' + TIP[t.c] + '</li>';
    }).join('') + '</ol>' : (n === rows.length ? '<p class="cy2-h"><strong>All 13 in place.</strong> Test them: restore a backup, run a phishing exercise and review admin accounts every quarter.</p>' : '');
  }
  box.addEventListener('change', update);
})();
