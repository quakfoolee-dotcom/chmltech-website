/* Chmltech exam certificate (V5.131).
   One shared script for the practice-exam library (exams/<category>/*.html). Each exam page carries
   <script type="application/json" id="exam-cert-data">{"id": "...", "title": "..."}</script> and loads this
   file (both added by content/gen/exam_cert.py, run from seo_pass.py).

   - Exam mode asks for the learner's name before it starts (the page's own name box where it has one).
   - When results show in Exam mode with 70% or more, a form asks for name and email; the certificate of
     achievement is built as a US Letter PDF (jsPDF) and sent through the chmltech-report worker
     (report_kind=certificate, cert_type=exam, worker V32+), which emails it and records it for the verify page.
     The certificate is issued by email only: no download or print.
   - Below 70%, or in Guided / Instant Feedback mode, the panel says what is needed for a certificate.
   - The exams' older built-in certificates (#chmlCertificate, #certificate) are hidden.
   The certificate-number rules here and in the worker must stay identical. */
(function () {
  'use strict';
  var dataEl = document.getElementById('exam-cert-data');
  if (!dataEl || window.__chmlExamCert) return;
  window.__chmlExamCert = true;
  var EX;
  try { EX = JSON.parse(dataEl.textContent); } catch (e) { return; }
  var REPORT_EP = 'https://chmltech-report.quakfoo-lee.workers.dev/';
  var TS_KEY = '0x4AAAAAAGKoiNXbfnTG_CId';
  var SITE = 'https://www.chmltech.com';
  var PASS = 0.7;
  var NAME_KEY = 'chmltech-exam-name';
  var lastMode = null, panel = null, tsWidget = null, lastRun = 0, pageCorrect = null;

  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function pageName() { try { var v = (0, eval)('typeof learnerName === "string" ? learnerName : ""'); return v || ''; } catch (e) { return ''; } }
  function curMode() { try { /* global lexical binding declared by every exam page */ return typeof mode !== 'undefined' ? mode : lastMode; } catch (e) { return lastMode; } }

  /* ---------- styles (exam pages do not load the site stylesheet) ---------- */
  var css = '' +
    'html body #chmlCertificate,html body #certificate{display:none!important}' +
    '.chx{font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:#0B2A5A;background:#fff;border:1px solid #D9D5CA;border-top:5px solid #0B2A5A;border-radius:10px;padding:26px 28px;margin:28px auto;max-width:860px;box-sizing:border-box;text-align:left;line-height:1.5}' +
    '.chx *{box-sizing:border-box}' +
    '.chx h2{font-family:"Space Grotesk",Inter,Arial,sans-serif;font-size:24px;margin:0 0 6px;color:#0B2A5A;line-height:1.25}' +
    '.chx p{margin:0 0 12px;font-size:15.5px;color:#36405a}' +
    '.chx .chx-eyebrow{font-size:12px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#0B6FA4;margin-bottom:6px}' +
    '.chx .chx-score{display:inline-block;font-weight:700;color:#0B2A5A}' +
    '.chx .chx-fields{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;margin:14px 0}' +
    '.chx label.chx-l{display:block;font-size:13.5px;font-weight:600;margin-bottom:6px;color:#0B2A5A}' +
    '.chx input[type=text],.chx input[type=email]{width:100%;font:inherit;font-size:16px;padding:12px 14px;border:1px solid #C9C4B6;border-radius:8px;background:#fff;color:#0B2A5A}' +
    '.chx input[aria-invalid=true]{border-color:#C0392B}' +
    '.chx .chx-check{display:flex;gap:10px;align-items:flex-start;font-size:14px;color:#36405a;margin:4px 0 10px}' +
    '.chx .chx-check input{width:18px;height:18px;margin-top:2px;accent-color:#0B6FA4;flex:none}' +
    '.chx .chx-note{font-size:13px;color:#5A6475}' +
    '.chx .chx-note a,.chx .chx-links a{color:#0B6FA4;font-weight:600}' +
    '.chx .chx-btn{display:inline-block;background:#0B6FA4;color:#fff;border:1px solid #0B6FA4;border-radius:6px;padding:13px 22px;font:inherit;font-weight:600;font-size:15.5px;cursor:pointer;text-decoration:none}' +
    '.chx .chx-btn.ghost{background:#fff;color:#0B2A5A;border-color:#0B2A5A}' +
    '.chx .chx-btn[disabled]{opacity:.65;cursor:default}' +
    '.chx .chx-status{display:none;border-radius:8px;padding:12px 14px;font-weight:500;font-size:14.5px;margin:12px 0 0}' +
    '.chx .chx-status.ok{display:block;background:#EEF6E2;color:#2F5309;border:1px solid #CFE6AE}' +
    '.chx .chx-status.err{display:block;background:#FDECEC;color:#8A1C1C;border:1px solid #F3C4C4}' +
    '.chx .chx-links{display:flex;flex-wrap:wrap;gap:14px;align-items:center;margin-top:14px}' +
    '.chx .chx-ts{margin:6px 0 10px}.chx .chx-ts:empty{display:none}' +
    '.chx.muted{border-top-color:#C9C4B6}' +
    '.chx-hp{position:absolute;left:-5000px}' +
    '.chx-modal{position:fixed;inset:0;background:rgba(7,28,61,.55);display:none;align-items:center;justify-content:center;z-index:99999;padding:18px}' +
    '.chx-modal.show{display:flex}' +
    '.chx-modal .chx{margin:0;max-width:520px;width:100%}' +
    '@media print{.chx,.chx-modal{display:none!important}}';
  var st = document.createElement('style'); st.id = 'chx-style'; st.textContent = css; document.head.appendChild(st);

  /* Older built-in certificates: keep their functions harmless. */
  window.chmlRenderCertificate = function () {};
  window.chmlHideCertificate = function () {};

  /* Name boxes that the pages already have: say what the name is now used for. */
  function retext(root) {
    var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), n, list = [];
    while ((n = w.nextNode())) if (/Certificate of Completion/i.test(n.nodeValue)) list.push(n);
    list.forEach(function (t) { t.nodeValue = t.nodeValue.replace(/print on your Certificate of Completion/ig, 'appear on your Certificate of Achievement (emailed to you if you score 70% or more)').replace(/Certificate of Completion/ig, 'Certificate of Achievement'); });
  }
  var nativeModal = document.getElementById('chmlNameModal') || document.querySelector('[id*="ameModal"],[class*="name-modal"],[class*="nameModal"]');
  if (nativeModal) retext(nativeModal);
  if (typeof window.chmlOpenNameModal === 'function') {
    var origOpen = window.chmlOpenNameModal;
    window.chmlOpenNameModal = function () { var r = origOpen.apply(this, arguments); if (nativeModal) retext(nativeModal); return r; };
  }

  function learnerName() {
    var n = window.chmlExamLearnerName || '';
    /* names kept by the pages' own name boxes (global lexical bindings) */
    try { var pn = pageName(); if (!n && pn) n = pn; } catch (e) {}
    try { if (!n && typeof examUserName !== 'undefined' && examUserName && examUserName !== 'Anonymous Reader') n = examUserName; } catch (e) {}
    if (!n && nativeModal) { var i = nativeModal.querySelector('input[type=text],input:not([type])'); if (i && i.value.trim()) n = i.value.trim(); }
    if (!n) { var g = document.querySelector('#learnerName,#examName,#nameInput,#candidateName'); if (g && g.value) n = g.value.trim(); }
    return n || store(NAME_KEY) || '';
  }

  /* Our own name box, for exams that have none. */
  var ourModal = null;
  function askName(then) {
    if (!ourModal) {
      ourModal = el('div', 'chx-modal');
      ourModal.setAttribute('role', 'dialog'); ourModal.setAttribute('aria-modal', 'true');
      ourModal.innerHTML = '<div class="chx"><div class="chx-eyebrow">Exam mode</div><h2>Your name for the certificate</h2>' +
        '<p>Enter your full name as it should appear on your Certificate of Achievement. Score 70% or more in Exam mode and we email the certificate to you.</p>' +
        '<label class="chx-l" for="chx-start-name">Full name</label><input type="text" id="chx-start-name" maxlength="80" autocomplete="name">' +
        '<div class="chx-links"><button type="button" class="chx-btn" data-go>Start the exam</button><button type="button" class="chx-btn ghost" data-cancel>Cancel</button></div></div>';
      document.body.appendChild(ourModal);
      ourModal.querySelector('[data-cancel]').onclick = function () { ourModal.classList.remove('show'); };
    }
    var inp = ourModal.querySelector('#chx-start-name');
    inp.value = learnerName();
    ourModal.querySelector('[data-go]').onclick = function () {
      var v = inp.value.trim();
      if (v.length < 2) { inp.setAttribute('aria-invalid', 'true'); inp.focus(); return; }
      window.chmlExamLearnerName = v; store(NAME_KEY, v);
      ourModal.classList.remove('show'); then();
    };
    inp.onkeydown = function (e) { if (e.key === 'Enter') ourModal.querySelector('[data-go]').click(); };
    ourModal.classList.add('show'); setTimeout(function () { inp.focus(); }, 30);
  }

  /* ---------- hooks: mode changes and results ---------- */
  if (typeof window.setMode === 'function') {
    var origSetMode = window.setMode;
    window.setMode = function (m) {
      var self = this, args = arguments;
      hidePanel();
      if (m === 'exam' && !nativeModal && !window.chmlExamLearnerName) {
        askName(function () { lastMode = 'exam'; origSetMode.apply(self, args); });
        return;
      }
      lastMode = m;
      return origSetMode.apply(this, arguments);
    };
  }
  ['showResults', 'submitExam'].forEach(function (fn) {
    if (typeof window[fn] !== 'function') return;
    var orig = window[fn];
    window[fn] = function () {
      /* some exams pass their own count of correct answers: showResults(correct, …) */
      if (fn === 'showResults' && typeof arguments[0] === 'number' && isFinite(arguments[0])) pageCorrect = arguments[0];
      var out = orig.apply(this, arguments);
      setTimeout(onResults, 120);
      return out;
    };
  });
  ['resetExam', 'newExam', 'restart', 'retake', 'startExam'].forEach(function (fn) {
    if (typeof window[fn] !== 'function') return;
    var orig = window[fn];
    window[fn] = function () { hidePanel(); return orig.apply(this, arguments); };
  });

  function num(sel) { var e = document.querySelector(sel); if (!e) return null; var m = (e.textContent || '').match(/\d+/); return m ? parseInt(m[0], 10) : null; }
  function score() {
    try {
      /* exams that draw a random set (activeQuestions or currentQuestions); they pass their own count to showResults */
      var drawn = null;
      try { if (typeof activeQuestions !== 'undefined' && activeQuestions && activeQuestions.length) drawn = activeQuestions; } catch (e) {}
      try { if (!drawn && typeof currentQuestions !== 'undefined' && currentQuestions && currentQuestions.length) drawn = currentQuestions; } catch (e) {}
      if (drawn && typeof answers !== 'undefined' && answers) {
        var n = drawn.length, k = 0;
        if (typeof pageCorrect === 'number') k = pageCorrect;
        else for (var j = 0; j < n; j++) {
          var aj = answers[j], qj = drawn[j];
          if (typeof isCorrect === 'function') { if (isCorrect(j)) k++; }
          else if (aj === null || aj === undefined || !qj) continue;
          else if ('correctShuffled' in qj) { if (aj === qj.correctShuffled) k++; }
          else if (qj.options && qj.options[aj] && qj.options[aj].correct) k++;
        }
        return { correct: Math.min(k, n), total: n };
      }
    } catch (e) { /* try the next way */ }
    try {
      /* global lexical bindings declared by the exam pages */
      if (typeof QUESTIONS !== 'undefined' && typeof answers !== 'undefined' && QUESTIONS && QUESTIONS.length && answers) {
        var c = 0;
        for (var i = 0; i < QUESTIONS.length; i++) { var q = QUESTIONS[i], a = answers[i]; if (a !== null && a !== undefined && q && a === q.correct) c++; }
        return { correct: c, total: QUESTIONS.length };
      }
    } catch (e) { /* fall through to the results text */ }
    var correct = num('#rScore'); if (correct === null) correct = num('#scoreNum');
    var total = num('#rTotal');
    if (!total) { var sb = document.querySelector('.score-big'); var m = sb && sb.textContent.match(/\/\s*(\d+)/); if (m) total = parseInt(m[1], 10); }
    if (!total) total = num('#progTotal');
    return { correct: correct || 0, total: total || 0 };
  }

  function anchor() {
    var r = document.querySelector('#results.show,.results.show,#results,#resultScreen,#result,.results');
    if (r) return r;
    var s = document.querySelector('#rScore,#scoreNum');
    return s ? (s.closest('section') || s.parentNode) : null;
  }
  function hidePanel() { if (panel) panel.hidden = true; }
  function place(node) {
    var a = anchor();
    if (a && a.parentNode) a.parentNode.insertBefore(node, a.nextSibling);
    else (document.querySelector('main') || document.body).appendChild(node);
  }

  function onResults() {
    var now = Date.now(); if (now - lastRun < 800) return; lastRun = now;
    var s = score(); pageCorrect = null; if (!s.total) return;
    var pct = s.correct / s.total, pctR = Math.round(pct * 100);
    var inExam = curMode() === 'exam' || lastMode === 'exam';
    if (panel && panel.parentNode) panel.parentNode.removeChild(panel);
    panel = el('div', 'chx');
    var scoreTxt = '<span class="chx-score">' + pctR + '% (' + s.correct + ' of ' + s.total + ')</span>';
    if (!inExam) {
      panel.className = 'chx muted';
      panel.innerHTML = '<div class="chx-eyebrow">Certificate of Achievement</div><p>You scored ' + scoreTxt + ' in practice mode. To earn a certificate, take the exam in <b>Exam mode</b> and score 70% or more; we email the certificate to you.</p>';
    } else if (pct < PASS) {
      panel.className = 'chx muted';
      panel.innerHTML = '<div class="chx-eyebrow">Certificate of Achievement</div><h2>Almost there</h2><p>You scored ' + scoreTxt + '. A certificate needs 70% or more. Review the explanations, then take the exam again in Exam mode.</p>';
    } else {
      renderPass(s, pctR, scoreTxt);
    }
    place(panel);
  }

  /* ---------- certificate number (same rules as the worker) ---------- */
  function examCode(title) {
    var t = String(title).split(':')[0].replace(/\([^)]*\)/g, ' ');
    return t.split(/[\s\-\/&]+/).filter(function (w) { return w && !/^(for|and|the|of|via|your|a|an|to|in|on|exam|quiz|test|&)$/i.test(w) && !/^\d+q?$/i.test(w); })
      .map(function (w) { return w.charAt(0); }).join('').toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 5) || 'EXM';
  }
  function today() { var d = new Date(); return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); }
  function certId(name, ymd, s) {
    var str = EX.id + '|' + name.toLowerCase().replace(/\s+/g, ' ') + '|' + ymd + '|' + s.correct + '/' + s.total, h = 2166136261;
    for (var i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; }
    return 'CHM-' + examCode(EX.title) + '-' + ymd.slice(2, 4) + '-' + ('000000' + h.toString(36).toUpperCase()).slice(-6);
  }

  function renderPass(s, pctR, scoreTxt) {
    var name = learnerName(), email = store('chmltech-cert-email') || '';
    panel.innerHTML =
      '<div class="chx-eyebrow">Certificate of Achievement</div>' +
      '<h2>Congratulations, you passed</h2>' +
      '<p>You scored ' + scoreTxt + ' in Exam mode. Confirm your name and enter the email address to send your certificate to. We email it to you as a PDF.</p>' +
      '<form novalidate data-chx-form><input class="chx-hp" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">' +
      '<div class="chx-fields"><div><label class="chx-l" for="chx-name">Full name on certificate</label><input type="text" id="chx-name" maxlength="80" autocomplete="name" value="' + esc(name) + '"></div>' +
      '<div><label class="chx-l" for="chx-email">Email address</label><input type="email" id="chx-email" maxlength="254" autocomplete="email" value="' + esc(email) + '"></div></div>' +
      '<label class="chx-check"><input type="checkbox" id="chx-optin"> Also send me occasional Chmltech insights and new free courses (optional). I can unsubscribe at any time.</label>' +
      '<p class="chx-note">We use your email to send your certificate and keep a record of it so it can be verified. Any work or personal email works. See our <a href="' + SITE + '/privacy" target="_blank" rel="noopener">privacy notice</a>.</p>' +
      '<div class="chx-ts"></div>' +
      '<button type="submit" class="chx-btn" data-send>Email me my certificate</button>' +
      '<p class="chx-status" role="status" tabindex="-1"></p>' +
      '<div class="chx-links" data-share hidden><a class="chx-btn ghost" data-li href="#" target="_blank" rel="noopener">Add to LinkedIn</a><a data-verify href="#" target="_blank" rel="noopener">View the verification page</a></div>' +
      '</form>';
    var form = panel.querySelector('form'), nameIn = panel.querySelector('#chx-name'), emailIn = panel.querySelector('#chx-email');
    var btn = panel.querySelector('[data-send]'), status = panel.querySelector('.chx-status'), share = panel.querySelector('[data-share]'), ts = panel.querySelector('.chx-ts');
    var ymd = today();
    tsWidget = null;
    function say(k, m) { status.className = 'chx-status ' + k; status.textContent = m; }
    function ensureTs() {
      return loadScript('https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit', function () { return !!window.turnstile; }).then(function () {
        if (tsWidget === null) tsWidget = window.turnstile.render(ts, { sitekey: TS_KEY, size: 'flexible', theme: 'light' });
      });
    }
    form.addEventListener('focusin', function once() { form.removeEventListener('focusin', once); ensureTs().catch(function () {}); });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.querySelector('[name=botcheck]').checked) return;
      var nm = nameIn.value.trim(), em = emailIn.value.trim(), miss = [];
      nameIn.setAttribute('aria-invalid', nm.length < 2 ? 'true' : 'false');
      emailIn.setAttribute('aria-invalid', em && emailIn.checkValidity() ? 'false' : 'true');
      if (nm.length < 2) miss.push('enter your full name as it should appear');
      if (!em) miss.push('enter your email address'); else if (!emailIn.checkValidity()) miss.push('enter a valid email address');
      if (miss.length) { say('err', 'Please ' + miss.join(' and ') + '.'); (nm.length < 2 ? nameIn : emailIn).focus(); return; }
      store(NAME_KEY, nm); store('chmltech-cert-email', em);
      var id = certId(nm, ymd, s), label = btn.textContent;
      btn.disabled = true; btn.textContent = 'Preparing your certificate…'; say('', '');
      ensureTs().then(function () {
        var tk = window.turnstile.getResponse(tsWidget); if (tk) return tk;
        return new Promise(function (ok, no) {
          var t0 = Date.now(), iv = setInterval(function () {
            var k = window.turnstile.getResponse(tsWidget);
            if (k) { clearInterval(iv); ok(k); } else if (Date.now() - t0 > 20000) { clearInterval(iv); no(new Error('human check')); }
          }, 400);
        });
      }).then(function (token) {
        return buildPdf(nm, id, s, pctR, ymd).then(function (doc) {
          var fd = new FormData();
          fd.append('report_kind', 'certificate'); fd.append('cert_type', 'exam');
          fd.append('name', nm); fd.append('email', em);
          fd.append('newsletter', panel.querySelector('#chx-optin').checked ? 'yes' : 'no');
          fd.append('exam_path', location.pathname); fd.append('exam_id', EX.id);
          fd.append('completed', ymd); fd.append('correct', String(s.correct)); fd.append('total', String(s.total));
          fd.append('cert_id', id); fd.append('cf-turnstile-response', token);
          fd.append('report_pdf', doc.output('blob'), 'Chmltech_Certificate_' + id + '.pdf');
          btn.textContent = 'Sending…';
          return fetch(REPORT_EP, { method: 'POST', body: fd }).then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, j: j }; }); });
        });
      }).then(function (res) {
        if (!(res.ok && res.j.ok)) throw new Error((res.j && res.j.error) || 'send');
        var vUrl = SITE + '/verify-certificate?id=' + encodeURIComponent(id);
        share.querySelector('[data-verify]').href = vUrl;
        share.querySelector('[data-li]').href = 'https://www.linkedin.com/profile/add?' + new URLSearchParams({ startTask: 'CERTIFICATION_NAME', name: EX.title, organizationName: 'Chmltech Ltd.',
          issueYear: ymd.slice(0, 4), issueMonth: String(Number(ymd.slice(5, 7))), certUrl: vUrl, certId: id }).toString();
        share.hidden = false;
        btn.textContent = 'Email it again'; btn.className = 'chx-btn ghost';
        say('ok', 'Done. Your certificate is on its way to ' + em + ' from reports@mail.chmltech.com (check your junk folder if it is not there in a few minutes). If it does not arrive, use Email it again.');
        status.focus();
      }).catch(function (err) {
        var m = String(err && err.message);
        say('err', (m === 'rate' ? 'Too many requests from this connection for now.' : m === 'human check' ? 'The human check did not complete.' : 'Sorry, we could not email your certificate just now.') +
          ' Please try again in a few minutes, or write to info@chmltech.com.');
        btn.textContent = label; status.focus();
      }).then(function () {
        btn.disabled = false;
        if (window.turnstile && tsWidget !== null) try { window.turnstile.reset(tsWidget); } catch (x) {}
      });
    });
  }

  /* ---------- PDF (US Letter, same design as the course certificates) ---------- */
  function loadScript(src, test) {
    if (test()) return Promise.resolve();
    return new Promise(function (ok, no) { var sc = document.createElement('script'); sc.src = src; sc.async = true; sc.onload = function () { test() ? ok() : no(); }; sc.onerror = no; document.head.appendChild(sc); });
  }
  function imgData(src, scale) {
    return new Promise(function (ok, no) {
      var im = new Image();
      im.onload = function () {
        var w = (im.naturalWidth || im.width || 240) * scale, h = (im.naturalHeight || im.height || 66) * scale;
        var c = document.createElement('canvas'); c.width = w; c.height = h; c.getContext('2d').drawImage(im, 0, 0, w, h);
        try { ok({ url: c.toDataURL('image/png'), w: w, h: h }); } catch (e) { no(e); }
      };
      im.onerror = no; im.src = src;
    });
  }
  function nameImage(name) {
    var c = document.createElement('canvas'), x = c.getContext('2d'), f = '600 96px "Space Grotesk", "Noto Sans", "Segoe UI", sans-serif';
    x.font = f; var w = Math.ceil(x.measureText(name).width) + 20;
    c.width = w; c.height = 140; x = c.getContext('2d'); x.font = f; x.fillStyle = '#0B2A5A'; x.textBaseline = 'middle'; x.fillText(name, 10, 72);
    return { url: c.toDataURL('image/png'), w: w, h: 140 };
  }
  function buildPdf(name, id, s, pctR, ymd) {
    return Promise.all([
      loadScript('/assets/js/vendor/jspdf.umd.min.js', function () { return !!window.jspdf; }),
      imgData('/assets/img/chmltech-logo.png', 2).catch(function () { return null; }),
      imgData('/assets/img/signature-quak-foo-lee.svg', 3).catch(function () { return null; })
    ]).then(function (r) {
      var logo = r[1], sig = r[2];
      var doc = new window.jspdf.jsPDF({ orientation: 'landscape', unit: 'mm', format: 'letter', compress: true });
      var W = 279.4, H = 215.9, cx = W / 2, NAVY = [11, 42, 90], GREEN = [141, 198, 63], BLUE = [11, 111, 164], MUTED = [90, 100, 117], LINE = [217, 213, 202];
      var longDate = new Date(ymd + 'T12:00:00').toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' });
      doc.setProperties({ title: 'Chmltech certificate of achievement — ' + EX.title, author: 'Chmltech Ltd.', subject: id, creator: 'chmltech.com' });
      doc.setDrawColor.apply(doc, NAVY); doc.setLineWidth(3.6); doc.rect(16, 16, W - 32, H - 32);
      doc.setDrawColor.apply(doc, GREEN); doc.setLineWidth(0.7); doc.rect(22, 22, W - 44, H - 44);
      if (logo) doc.addImage(logo.url, 'PNG', cx - 18, 28, 36, 36 * logo.h / logo.w, 'logo', 'FAST');
      function text(t, y, size, color, style, opts) { doc.setFont('helvetica', style || 'normal'); doc.setFontSize(size); doc.setTextColor.apply(doc, color); doc.text(t, cx, y, Object.assign({ align: 'center' }, opts || {})); }
      doc.setFont('helvetica', 'bold'); doc.setFontSize(10.5); doc.setTextColor.apply(doc, BLUE);
      var kick = 'CERTIFICATE OF ACHIEVEMENT', cs = 1.6, kw = doc.getTextWidth(kick) + cs * (kick.length - 1);
      doc.text(kick, cx - kw / 2, 64.5, { charSpace: cs });
      text('This certifies that', 73, 12.5, MUTED);
      if (/^[\x20-\x7E\xA0-\xFF]+$/.test(name)) {
        var size = 30; doc.setFont('helvetica', 'bold'); doc.setFontSize(size);
        while (doc.getTextWidth(name) > 190 && size > 18) { size -= 1; doc.setFontSize(size); }
        text(name, 89, size, NAVY, 'bold');
      } else {
        var ni = nameImage(name), nh = 12, nw = Math.min(190, nh * ni.w / ni.h); nh = nw * ni.h / ni.w;
        doc.addImage(ni.url, 'PNG', cx - nw / 2, 90 - nh * 0.8, nw, nh, 'name', 'FAST');
      }
      doc.setDrawColor.apply(doc, LINE); doc.setLineWidth(0.5); doc.line(cx - 80, 94, cx + 80, 94);
      text('has passed the Chmltech exam', 104, 12.5, MUTED);
      doc.setFont('helvetica', 'bold'); doc.setFontSize(17);
      var lines = doc.splitTextToSize(EX.title, 205);
      text(lines, 115, 17, NAVY, 'bold', { lineHeightFactor: 1.25 });
      var after = 115 + (lines.length - 1) * 7.5;
      text('Score ' + pctR + '% (' + s.correct + ' of ' + s.total + ' questions) · Exam mode · pass mark 70%', after + 9, 10.5, MUTED);
      var fy = 170, colX = [cx - 78, cx, cx + 78];
      doc.setDrawColor.apply(doc, NAVY); doc.setLineWidth(0.4); doc.line(cx - 38, fy, cx + 38, fy);
      if (sig) { var sh = 15, sw = Math.min(70, sh * sig.w / sig.h); doc.addImage(sig.url, 'PNG', cx - sw / 2, fy - sh + 1, sw, sh, 'sig', 'FAST'); }
      function col(x, a, b, c2) {
        doc.setFont('helvetica', 'bold'); doc.setFontSize(11.5); doc.setTextColor.apply(doc, NAVY); doc.text(a, x, fy + 5.5, { align: 'center' });
        doc.setFont('helvetica', 'normal'); doc.setFontSize(9); doc.setTextColor.apply(doc, MUTED);
        doc.text(b, x, fy + 10.5, { align: 'center' }); if (c2) doc.text(c2, x, fy + 15, { align: 'center' });
      }
      col(colX[0], longDate, 'Date passed');
      col(colX[1], 'Quak Foo Lee', 'CEO and President', 'Chmltech Ltd.');
      col(colX[2], id, 'Certificate no.', 'Verify: chmltech.com/verify-certificate');
      doc.link(colX[2] - 30, fy + 12, 60, 4.5, { url: SITE + '/verify-certificate?id=' + encodeURIComponent(id) });
      return doc;
    });
  }
})();
