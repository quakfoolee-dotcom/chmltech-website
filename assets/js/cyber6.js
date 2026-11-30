/* Cybersecurity series Part 6: one-page incident response plan builder (V5.89 draft).
   Builds a printable sheet from the fields and prints only that sheet. Nothing is stored or sent. */
(function () {
  var btn = document.getElementById('cy6-print'); if (!btn) return;
  var sheet = document.getElementById('cy6-sheet');
  document.body.appendChild(sheet);   // printed alone: everything else in body is hidden while printing
  function esc(s) { return String(s || '').replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function v(k) { var e = document.getElementById('cy6-' + k); return e && e.value.trim() ? esc(e.value.trim()) : '<span class="blank">&nbsp;</span>'; }
  btn.addEventListener('click', function () {
    var rows = Array.prototype.map.call(document.querySelectorAll('.cy6-f'), function (f) {
      var i = f.querySelector('input'); return '<tr><th>' + esc(f.querySelector('label').textContent) + '</th><td>' + v(i.dataset.k) + '</td></tr>';
    }).join('');
    sheet.innerHTML = '<h2>Cyber incident response plan</h2><p class="sub">Keep printed copies at the office and at home. Review every year. Date: ' + new Date().toLocaleDateString('en-CA') + '</p>' +
      '<table>' + rows + '</table>' +
      '<h3>First steps</h3><ol><li><b>Report</b> anything suspicious to the incident lead at once. No blame.</li><li><b>Isolate</b>: unplug affected devices from the network but leave them switched on. Do not wipe or rebuild them.</li>' +
      '<li><b>Call</b> the IT provider or response firm and the insurer hotline; the bank fraud line if money moved.</li><li><b>Assess</b>: what is affected, is personal information involved, is it still spreading?</li>' +
      '<li><b>Recover</b>: clean rebuild, restore from the offline or immutable copy, reset passwords, check mailbox rules.</li>' +
      '<li><b>Report</b>: Canadian Centre for Cyber Security, local police, Canadian Anti-Fraud Centre; the privacy regulator and affected people if the law requires it.</li>' +
      '<li><b>Learn</b>: short review within two weeks; fix the cause; update this plan.</li></ol>' +
      '<p class="sub">Coordinate by phone if email may be compromised. Any decision on a ransom demand is taken only with legal advice and the insurer.</p>' +
      '<p class="foot">Template from chmltech.com · Cybersecurity series, Part 6</p>';
    document.body.classList.add('cy6-printing');
    window.print();
    setTimeout(function () { document.body.classList.remove('cy6-printing'); }, 500);
  });
  window.addEventListener('afterprint', function () { document.body.classList.remove('cy6-printing'); });
})();
