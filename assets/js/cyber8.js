/* Cybersecurity series Part 8: certification decision guide (V5.89 draft). Simple rules; the contract or customer decides. */
(function () {
  var box = document.querySelector('.cy8'); if (!box) return;
  function a(k) { var c = box.querySelector('input[name="cy8-' + k + '"]:checked'); return c ? c.value : ''; }
  box.addEventListener('change', function () {
    var def = a('def'), us = a('us'), q = a('q'), svc = a('svc'), out = [];
    if (!def || !us || !q || !svc) { document.getElementById('cy8-out').innerHTML = ''; return; }
    if (def === 'y') out.push(['CPCSC, at the level your contracts require', 'Complete the Level 1 self-assessment of the 13 controls before you bid; it must be in place by contract award and recorded in CanadaBuys. Ask the contracting authority whether Level 2 applies to upcoming work.']);
    if (def === 'p') out.push(['Prepare for CPCSC Level 1', 'Put the 13 Level 1 controls in place before you bid; most are covered by the baseline controls.']);
    if (us === 'y') out.push(['CMMC for U.S. defence work', 'Your U.S. customer will set the CMMC level. Canada may accept a valid CMMC certification for CPCSC case by case, after checking its scope.']);
    if (q === 'y' || (q === 's' && def === 'n')) out.push(['CyberSecure Canada', 'Certification against CAN/DGSI 104 gives customers independent proof of the baseline controls; ask whether they accept it.']);
    if (svc === 'y') out.push(['ISO/IEC 27001 or a SOC 2 report, if customers ask', 'Service providers holding customer data are often asked for one of these. Start with the baseline controls; they cover much of the ground.']);
    if (!out.length) out.push(['No certification needed yet', 'Put the baseline controls in place and keep an evidence pack, so you are ready when a customer or contract asks.']);
    out.push(['Always', 'Keep the baseline controls in place and an evidence pack up to date. Certification proves the controls; it does not replace them.']);
    document.getElementById('cy8-out').innerHTML = '<p class="cy2-h"><strong>Suggested path</strong></p><ol class="cy2-todo">' + out.map(function (x) { return '<li><strong>' + x[0] + '.</strong> ' + x[1] + '</li>'; }).join('') + '</ol>';
  });
})();
