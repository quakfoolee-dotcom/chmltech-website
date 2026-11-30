/* Cybersecurity series Part 7: insurance application readiness check (V5.89 draft). Counts ticked controls and lists the gaps. */
(function () {
  var box = document.querySelector('.cy7'); if (!box) return;
  var items = Array.prototype.slice.call(box.querySelectorAll('.cy7-row input'));
  box.addEventListener('change', function () {
    var n = items.filter(function (i) { return i.checked; }).length, gaps = items.filter(function (i) { return !i.checked; });
    document.getElementById('cy7-n').textContent = n + ' of ' + items.length;
    var core = ['mfa_mail', 'mfa_rem', 'bak'].some(function (k) { var i = box.querySelector('input[value="' + k + '"]'); return i && !i.checked; });
    document.getElementById('cy7-l').textContent = core && n ? 'Missing a control most insurers treat as a condition of cover: fix multi-factor and backups first' : n === items.length ? 'Ready: keep the evidence for each answer' : n >= 7 ? 'Close: finish the gaps before you apply or renew' : 'Expect hard questions, exclusions or a higher premium';
    document.getElementById('cy7-next').innerHTML = gaps.length && n ? '<p class="cy2-h"><strong>Still to do:</strong></p><ul class="cy2-todo">' + gaps.map(function (i) { return '<li>' + i.nextElementSibling.firstChild.textContent.trim() + '</li>'; }).join('') + '</ul>' : '';
  });
})();
