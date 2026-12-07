/* Verify a Chmltech course certificate (V5.126) or exam certificate of achievement (V5.131). Looks the number up in the chmltech-report worker
   (GET ?verify=ID, report worker V31+, content/worker/). Shows name, course and date; never the email. */
(function () {
  'use strict';
  var EP = 'https://chmltech-report.quakfoo-lee.workers.dev/';
  var RE = /^CHM-[A-Z0-9]{1,5}-\d{2}-[A-Z0-9]{6}$/;
  var form = document.querySelector('[data-verify-form]'), out = document.querySelector('[data-verify-result]');
  if (!form) return;
  var input = form.querySelector('#vc-id'), btn = form.querySelector('[type="submit"]');
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function longDate(ymd) { return new Date(ymd + 'T12:00:00').toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' }); }
  function show(cls, html) { out.className = 'vc-result ' + cls; out.innerHTML = html; }
  function norm(v) { return String(v || '').trim().toUpperCase().replace(/[‐-―−]/g, '-').replace(/\s+/g, ''); }
  function check(id) {
    if (!RE.test(id)) { show('vc-bad', '<p><strong>That does not look like a Chmltech certificate number.</strong> It should look like CHM-OEE-26-AB12CD: CHM, the course code, the two-digit year and a six-character code.</p>'); return; }
    btn.disabled = true; btn.textContent = 'Checking…'; show('', '');
    fetch(EP + '?verify=' + encodeURIComponent(id))
      .then(function (r) { return r.json().catch(function () { return {}; }); })
      .then(function (j) {
        if (j.ok && j.found) {
          var course = j.course_url ? '<a href="' + esc(j.course_url) + '">' + esc(j.course) + '</a>' : esc(j.course);
          var exam = j.kind === 'exam', sc = j.score || {};
          show('vc-ok', '<p class="vc-badge"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg> Verified: this certificate is genuine</p>' +
            '<dl><dt>Name</dt><dd>' + esc(j.name) + '</dd><dt>Certificate</dt><dd>' + (exam ? 'Certificate of Achievement (practice exam)' : 'Certificate of Completion (free course)') + '</dd>' +
            '<dt>' + (exam ? 'Exam' : 'Course') + '</dt><dd>' + course + '</dd>' +
            (exam && sc.total ? '<dt>Score</dt><dd>' + esc(sc.pct) + '% (' + esc(sc.correct) + ' of ' + esc(sc.total) + '), pass mark 70%</dd>' : '') +
            '<dt>' + (exam ? 'Date passed' : 'Date completed') + '</dt><dd>' + esc(longDate(j.completed)) + '</dd><dt>Certificate no.</dt><dd>' + esc(j.id) + '</dd><dt>Issued by</dt><dd>Chmltech Ltd., Vancouver, BC</dd></dl>');
        } else if (j.ok) {
          show('vc-bad', '<p><strong>No certificate found with the number ' + esc(id) + '.</strong> Check that it is typed exactly as printed. Certificates issued before December 2026 were not recorded; for those, write to <a href="mailto:info@chmltech.com">info@chmltech.com</a>.</p>');
        } else throw new Error('service');
      })
      .catch(function () { show('vc-bad', '<p><strong>Verification is not available right now.</strong> Please try again later, or write to <a href="mailto:info@chmltech.com">info@chmltech.com</a>.</p>'); })
      .then(function () { btn.disabled = false; btn.textContent = 'Verify'; });
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var id = norm(input.value); input.value = id;
    try { history.replaceState(null, '', '?id=' + encodeURIComponent(id)); } catch (x) {}
    check(id);
  });
  var q = norm(new URLSearchParams(location.search).get('id'));
  if (q) { input.value = q; check(q); }
})();
