/* Chmltech Digital & AI Adoption Toolkit — V2 (draft for review; red-team fixes)
   Steps: 0 Start (business, readiness check, links to Digital Assessment and AI Leadership Scorecard)
          1 Find use cases (library of 34 SME use cases by department, plus your own)
          2 Score (value, effort, risk, hours saved; value-vs-effort chart; ranking)
          3 Pilot plan (top three pilots: approach, owner, measure, guardrails, 90-day plan)
   Answers stay in this browser (localStorage, if allowed). The emailed report uses report_kind=aiadopt (report worker V34). */
(function () {
  'use strict';
  var root = document.getElementById('ak');
  if (!root) return;
  var KEY = 'chm_ai_adopt_v1';
  var SITE = 'https://www.chmltech.com/';
  var STEPS = ['Start here', 'Find use cases', 'Score them', 'Pilot plan'];
  var DEPTS = [['S', 'Sales and marketing'], ['C', 'Customer service'], ['O', 'Operations and production'], ['F', 'Finance and admin'], ['H', 'People and HR'], ['K', 'Knowledge and analysis']];
  var INDS = ['Manufacturing', 'Distribution and wholesale', 'Construction and trades', 'Professional services', 'Retail and e-commerce', 'Food and beverage', 'Technology', 'Health care', 'Other'];
  var MF = 'Manufacturing', DW = 'Distribution and wholesale', CT = 'Construction and trades', PS = 'Professional services', RE = 'Retail and e-commerce', FB = 'Food and beverage', TE = 'Technology', HC = 'Health care';
  /* id, dept, name, what it does, value, effort, risk, hours/week, industries ('' = all), risk kinds (p = personal info, c = customer-facing, l = legal/financial judgement), measure */
  var LIB = [
    ['s1', 'S', 'Draft quotes and proposals from past jobs', 'Pulls scope, pricing and wording from similar past quotes into a first draft for review.', 4, 3, 2, 5, '', 'l', 'Quote turnaround time (days) and quotes sent per week'],
    ['s2', 'S', 'Write marketing content', 'First drafts of posts, emails, newsletters and product descriptions in your voice.', 3, 1, 2, 3, '', '', 'Hours per week on content; posts published per month'],
    ['s3', 'S', 'Call notes and follow-up emails', 'Turns sales call recordings or notes into CRM notes and a follow-up email.', 4, 2, 3, 4, '', 'pr', 'Same-day follow-ups (%) and CRM notes completed'],
    ['s4', 'S', 'Summarize RFQs and tenders', 'Reads long RFQs or tender documents and lists requirements, deadlines and risks.', 4, 2, 2, 3, MF + '|' + CT + '|' + PS + '|' + TE, '', 'Hours to review a tender; bid/no-bid decided within 2 days'],
    ['s5', 'S', 'Website assistant for product questions', 'Answers visitors\' product and service questions from your own website content.', 3, 3, 4, 3, RE + '|' + DW + '|' + TE + '|' + FB, 'c', 'Questions answered without staff; leads captured'],
    ['s6', 'S', 'Sales forecast from order history', 'Spots trends and seasonality in past orders to forecast the next quarter.', 3, 3, 2, 2, '', '', 'Forecast error (%) against actual sales'],
    ['c1', 'C', 'Draft replies to customer emails', 'Suggests replies to routine customer emails and tickets for staff to check and send.', 4, 2, 3, 6, '', 'pc', 'Average first-reply time; emails handled per person per day'],
    ['c2', 'C', 'Answers from manuals and policies', 'Staff ask questions in plain language and get answers from your manuals, specs and policies.', 4, 3, 2, 4, '', '', 'Time to find an answer; questions escalated to senior staff'],
    ['c3', 'C', 'Order status updates by chat', 'Customers check order and delivery status without calling.', 3, 4, 3, 4, DW + '|' + RE + '|' + MF + '|' + FB, 'pc', '"Where is my order?" calls per week'],
    ['c4', 'C', 'Sort and route incoming emails', 'Reads the shared inbox and routes each email to the right person or queue.', 3, 2, 2, 3, '', 'p', 'Emails mis-routed; time to first touch'],
    ['c5', 'C', 'Find themes in reviews and complaints', 'Groups reviews, complaints and survey comments into themes with counts.', 3, 1, 2, 1, '', '', 'Top three complaint themes tracked monthly'],
    ['o1', 'O', 'Write and update SOPs', 'Turns notes, videos or interviews into clear standard operating procedures and work instructions.', 4, 1, 1, 3, '', '', 'SOPs documented; training time for new staff'],
    ['o2', 'O', 'Demand forecasting for stock', 'Forecasts demand by item to set reorder points and safety stock.', 4, 4, 2, 3, DW + '|' + RE + '|' + MF + '|' + FB, '', 'Stockouts per month and inventory turns'],
    ['o3', 'O', 'Production scheduling suggestions', 'Suggests a schedule from orders, capacity and changeovers for the planner to adjust.', 4, 4, 3, 4, MF + '|' + FB, '', 'On-time delivery (%) and changeover hours'],
    ['o4', 'O', 'Visual quality inspection', 'Cameras and AI flag defects on the line for an inspector to confirm.', 4, 5, 3, 6, MF + '|' + FB, '', 'Defects escaping to customers; inspection hours'],
    ['o5', 'O', 'Predictive maintenance', 'Uses machine data (vibration, temperature, run hours) to warn before a failure.', 4, 5, 2, 3, MF + '|' + FB, '', 'Unplanned downtime hours per month'],
    ['o6', 'O', 'Read supplier documents into your system', 'Extracts data from packing slips, certificates and delivery notes instead of retyping.', 3, 3, 2, 4, MF + '|' + DW + '|' + CT + '|' + FB, '', 'Documents keyed by hand; entry errors'],
    ['o7', 'O', 'Route and delivery planning', 'Plans delivery or service routes around time windows, traffic and vehicle limits.', 3, 3, 2, 4, DW + '|' + CT + '|' + FB + '|' + HC, '', 'Kilometres per stop; on-time arrivals'],
    ['o8', 'O', 'Safety and incident reports', 'Turns field notes into structured incident reports and spots repeat causes.', 3, 2, 2, 2, MF + '|' + CT + '|' + FB + '|' + HC, 'p', 'Reports completed within 24 hours; repeat incidents'],
    ['f1', 'F', 'Invoice capture and matching', 'Reads supplier invoices, matches them to POs and receipts, and flags differences.', 4, 3, 2, 6, '', '', 'Invoices processed per hour; late-payment fees'],
    ['f2', 'F', 'Expense and bank coding suggestions', 'Suggests the account code for transactions and receipts for a bookkeeper to approve.', 3, 2, 3, 3, '', 'l', 'Days to close the month'],
    ['f3', 'F', 'Monthly reporting commentary', 'Drafts the "what changed and why" commentary for the monthly numbers.', 3, 2, 2, 2, '', 'l', 'Days from month-end to management report'],
    ['f4', 'F', 'Collections reminders and cash forecast', 'Prioritizes overdue invoices, drafts reminders and forecasts cash for the next 13 weeks.', 4, 3, 3, 3, '', 'pl', 'Days sales outstanding (DSO)'],
    ['f5', 'F', 'First-pass contract review', 'Highlights unusual terms, missing clauses and deadlines before a person reviews.', 3, 2, 4, 2, '', 'l', 'Contracts reviewed per week; issues caught before signing'],
    ['f6', 'F', 'Grant and funding applications', 'Drafts application sections from your project notes and the program\'s criteria.', 3, 1, 2, 2, '', '', 'Applications submitted per year'],
    ['h1', 'H', 'Job postings and interview guides', 'Drafts job postings, screening questions and structured interview guides.', 3, 1, 3, 2, '', 'p', 'Time to post a role; interview consistency'],
    ['h2', 'H', 'Onboarding and training content', 'Builds onboarding guides, short lessons and quizzes from your SOPs.', 4, 2, 1, 3, '', '', 'Weeks for a new hire to work unassisted'],
    ['h3', 'H', 'Staff policy assistant', 'Answers staff questions about benefits, leave and policies from your handbook.', 3, 3, 3, 2, '', 'p', 'HR questions answered without a person'],
    ['h4', 'H', 'Meeting notes and action items', 'Writes meeting summaries and action lists (with everyone\'s consent to record).', 4, 1, 3, 4, '', 'pr', 'Action items closed on time'],
    ['k1', 'K', 'Market and competitor research', 'Summarizes public information on markets, competitors and customers, with sources to check.', 3, 1, 2, 2, '', '', 'Hours per research brief'],
    ['k2', 'K', 'Search across shared drives', 'One search box over documents scattered across drives, email and folders.', 4, 4, 3, 4, '', 'p', 'Time spent looking for documents'],
    ['k3', 'K', 'Data analysis from spreadsheets', 'Answers questions about your spreadsheets and builds charts and pivot tables.', 4, 2, 2, 3, '', '', 'Hours per monthly analysis'],
    ['k4', 'K', 'English–French translation', 'First-draft translation of customer documents, labels and web pages for a fluent reviewer.', 3, 1, 2, 2, '', 'c', 'Turnaround for translated documents'],
    ['k5', 'K', 'Small internal tools and macros', 'Writes spreadsheet formulas, macros and small scripts for internal tasks.', 3, 2, 3, 2, TE + '|' + PS + '|' + MF, '', 'Manual steps removed from a recurring task']
  ];
  var READY = [
    ['acct', 'We use business accounts for AI tools (with data controls), not free personal accounts'],
    ['policy', 'We have a written AI use policy that staff have read'],
    ['owner', 'One named person owns AI adoption and has time for it'],
    ['data', 'Our key data lives in business systems, not scattered spreadsheets'],
    ['measure', 'We measure the processes we want to improve (time, errors, cost)']
  ];
  var APPROACH = { a: 'Use AI already in software you have', b: 'Add an off-the-shelf AI tool', c: 'Build an integration or custom agent' };

  function byId(id) { for (var i = 0; i < LIB.length; i++) if (LIB[i][0] === id) return LIB[i]; return null; }
  var uid = 0;
  function nid() { uid += 1; return 'u' + Date.now().toString(36) + uid; }
  function blank() { return { step: 0, done: {}, biz: { name: '', industry: '', size: '', rate: 45 }, ready: {}, picks: {}, own: [], plan: {} }; }
  function str(v) { return typeof v === 'string' ? v : ''; }
  function n15(v, d) { v = parseInt(v, 10); return v >= 1 && v <= 5 ? v : d; }
  function hrs(v, d) { v = parseFloat(v); return isFinite(v) && v >= 0 && v <= 400 ? Math.round(v * 10) / 10 : d; }
  function normalize(x) {
    var b = blank();
    if (!x || typeof x !== 'object') return b;
    try {
      var st = parseInt(x.step, 10); b.step = st >= 0 && st < STEPS.length ? st : 0;
      if (x.done && typeof x.done === 'object') Object.keys(x.done).forEach(function (k) { if (/^[0-3]$/.test(k)) b.done[k] = !!x.done[k]; });
      if (x.biz && typeof x.biz === 'object') { b.biz.name = str(x.biz.name).slice(0, 120); b.biz.industry = INDS.indexOf(x.biz.industry) > -1 ? x.biz.industry : ''; b.biz.size = str(x.biz.size).slice(0, 20); var r = parseFloat(x.biz.rate); b.biz.rate = isFinite(r) && r >= 0 && r <= 1000 ? r : 45; }
      if (x.ready && typeof x.ready === 'object') READY.forEach(function (q) { if (x.ready[q[0]] === 'y' || x.ready[q[0]] === 'n') b.ready[q[0]] = x.ready[q[0]]; });
      var seenIds = {};
      if (Array.isArray(x.own)) b.own = x.own.filter(function (o) { if (!o || seenIds[o.id]) return false; seenIds[o.id] = 1; return true; }).filter(function (o) { return o && str(o.name).trim() && /^[A-Za-z0-9]{1,40}$/.test(o.id) && DEPTS.some(function (d) { return d[0] === o.dept; }); }).slice(0, 10)
        .map(function (o) { return { id: o.id, dept: o.dept, name: str(o.name).slice(0, 80) }; });
      var own = function (o, k) { return Object.prototype.hasOwnProperty.call(o, k); };
      if (x.picks && typeof x.picks === 'object') Object.keys(x.picks).forEach(function (k) {
        var p = x.picks[k]; if (!p || k === '__proto__' || (!byId(k) && !b.own.some(function (o) { return o.id === k; }))) return;
        var d = byId(k) || [k, '', '', '', 3, 3, 2, 2];
        b.picks[k] = { v: n15(p.v, d[4]), e: n15(p.e, d[5]), r: n15(p.r, d[6]), h: hrs(p.h, d[7]), pilot: !!p.pilot };
      });
      if (x.plan && typeof x.plan === 'object') Object.keys(x.plan).forEach(function (k) {
        if (!own(b.picks, k) || !x.plan[k]) return;
        b.plan[k] = { owner: str(x.plan[k].owner).slice(0, 80), app: own(APPROACH, x.plan[k].app) ? x.plan[k].app : '' };
        if (typeof x.plan[k].measure === 'string') b.plan[k].measure = x.plan[k].measure.slice(0, 200);
      });
    } catch (e) { return blank(); }
    return b;
  }
  function load() { try { var j = localStorage.getItem(KEY); return j ? JSON.parse(j) : null; } catch (e) { return null; } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* storage blocked: keep in memory */ } }
  var S = normalize(load());

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function $(sel) { return root.querySelector(sel); }
  function opts(n, v) { var h = ''; for (var i = 1; i <= n; i++) h += '<option value="' + i + '"' + (+v === i ? ' selected' : '') + '>' + i + '</option>'; return h; }
  function deptName(k) { for (var i = 0; i < DEPTS.length; i++) if (DEPTS[i][0] === k) return DEPTS[i][1]; return ''; }
  function fits(c) { return !c[8] || !S.biz.industry || c[8].split('|').indexOf(S.biz.industry) > -1; }
  function info(id) {
    var c = byId(id); if (c) return { id: id, dept: c[1], name: c[2], what: c[3], kinds: c[9], measure: c[10] };
    var o = S.own.filter(function (x) { return x.id === id; })[0]; return o ? { id: id, dept: o.dept, name: o.name, what: 'Your own use case.', kinds: '', measure: '' } : null;
  }
  function quad(p) { return p.v >= 3 ? (p.e <= 3 ? 'Quick win' : 'Big bet') : (p.e <= 3 ? 'Fill-in' : 'Avoid'); }
  function annualH(p) { return Math.round(p.h * 46); }
  function money(x) { return '$' + Math.round(x).toLocaleString('en-CA'); }
  function picked() { return Object.keys(S.picks).filter(function (k) { return info(k); }); }
  function rankKey(k) { var p = S.picks[k], q = quad(p); return (q === 'Quick win' ? 3000 : q === 'Big bet' ? 2000 : q === 'Fill-in' ? 1000 : 0) + (p.v - p.e) * 100 - p.r * 10 + Math.min(p.h, 9.9); }
  function ranked() { return picked().sort(function (a, b) { return rankKey(b) - rankKey(a); }); }
  function pilots() {
    /* Your ticked pilots first, then the best use cases with risk 3 or less (and hours saved above 0) fill the remaining places. */
    var mine = ranked().filter(function (k) { return S.picks[k].pilot; });
    return mine.concat(ranked().filter(function (k) { return !S.picks[k].pilot && S.picks[k].r <= 3 && S.picks[k].h > 0; })).slice(0, 3);
  }
  function pilotCount() { return picked().filter(function (k) { return S.picks[k].pilot; }).length; }
  function readyScore() { return READY.filter(function (q) { return S.ready[q[0]] === 'y'; }).length; }
  function guardrails(k) {
    var p = S.picks[k], i = info(k), g = [];
    if (S.ready.acct !== 'y' || /p/.test(i.kinds)) g.push('Use a business AI account with data controls. Do not paste personal or customer information into free public AI tools.');
    if (/c/.test(i.kinds)) g.push('A person checks every message before it reaches a customer for the first 90 days.');
    if (/l/.test(i.kinds)) g.push('AI drafts; a qualified person makes the pricing, legal or financial decision.');
    if (/p/.test(i.kinds)) g.push('Check the privacy rules that apply (PIPEDA, Quebec Law 25 or your provincial act) and tell people when AI is used on their information.');
    if (/r/.test(i.kinds)) g.push('Tell people and get their consent before recording calls or meetings.');
    if (p.r >= 4) g.push('High risk: start with an internal-only trial and a written go/no-go check before wider use.');
    if (S.ready.policy !== 'y') g.push('Write a one-page AI use policy before the pilot starts.');
    g.push('Review outputs weekly and keep a log of errors found.');
    return g;
  }
  function suggestApp(k) { var p = S.picks[k]; return p.e <= 2 ? 'a' : p.e === 3 ? 'b' : 'c'; }

  /* ---------- Views ---------- */
  function render() { try { draw(); } catch (e) { S = blank(); draw(); } }
  function fsel(el) {
    if (!el || !root.contains(el) || el === document.body) return null;
    if (el.id) return '#' + el.id;
    var own = ['data-act', 'data-v', 'data-k', 'data-go', 'data-dept'].filter(function (a) { return el.hasAttribute(a); }).map(function (a) { return '[' + a + '="' + el.getAttribute(a) + '"]'; }).join('');
    if (!own) return null;
    var c = el.parentNode && el.parentNode.closest ? el.parentNode.closest('[data-c]') : null;
    return (c ? '[data-c="' + c.getAttribute('data-c') + '"] ' : '') + el.tagName.toLowerCase() + own;
  }
  function draw() {
    var keep = fsel(document.activeElement);
    $('#ak-steps').innerHTML = STEPS.map(function (n, i) {
      return '<li><button type="button" data-go="' + i + '"' + (S.step === i ? ' aria-current="step"' : '') + (S.done[i] && S.step !== i ? ' class="done"' : '') + '>' + (i + 1) + '. ' + n + '</button></li>';
    }).join('');
    $('#ak-pane').innerHTML = [vStart, vFind, vScore, vPlan][S.step]();
    $('#ak-back').hidden = S.step === 0;
    $('#ak-next').hidden = S.step === STEPS.length - 1;
    $('#ak-next').textContent = S.step === 2 ? 'Build my pilot plan →' : 'Next →';
    var rep = document.getElementById('ak-report'); if (rep) rep.hidden = S.step !== STEPS.length - 1 || !hasReport();
    if (keep) { var el = null; try { el = root.querySelector(keep); } catch (e) { el = null; } if (el && el.focus) el.focus(); }
    save();
  }
  function announce(m) { var s = document.getElementById('ak-status'); if (s) { s.textContent = ''; setTimeout(function () { s.textContent = m; }, 30); } }

  function vStart() {
    var b = S.biz;
    var h = '<h2>Start here</h2><p class="muted">Two free checks show where you stand before you pick AI projects. Do them first if you have not already; then tell us a little about your business.</p>' +
      '<div class="ak-links"><a class="ak-link" href="digital-assessment"><b>Digital Assessment</b><span>Which software and AI tools fit your business, with a 90-day plan. About 10 minutes.</span><em>Open in this tab →</em></a>' +
      '<a class="ak-link" href="ai-leadership-scorecard"><b>AI Leadership Readiness Scorecard</b><span>How ready your leadership, governance, people and data are for AI. About 8 minutes.</span><em>Open in this tab →</em></a></div>' +
      '<p class="muted" style="font-size:13.5px;margin-top:-6px">Your answers here are saved in this browser, so you can come back after either check.</p>' +
      '<div class="tk-grid2" style="margin-top:18px">' +
      '<div class="tk-field"><label for="ak-name">Business name</label><input id="ak-name" data-b="name" value="' + esc(b.name) + '" maxlength="120"></div>' +
      '<div class="tk-field"><label for="ak-ind">Industry</label><select id="ak-ind" data-b="industry">' + [''].concat(INDS).map(function (o) { return '<option value="' + esc(o) + '"' + (b.industry === o ? ' selected' : '') + '>' + (o || 'Choose…') + '</option>'; }).join('') + '</select></div>' +
      '<div class="tk-field"><label for="ak-size">Employees</label><select id="ak-size" data-b="size">' + ['', '1–9', '10–49', '50–99', '100–499'].map(function (o) { return '<option value="' + o + '"' + (b.size === o ? ' selected' : '') + '>' + (o || 'Choose…') + '</option>'; }).join('') + '</select></div>' +
      '<div class="tk-field"><label for="ak-rate">Average hourly cost of staff time ($) <span class="hint">(wage plus benefits; used to estimate value)</span></label><input id="ak-rate" data-b="rate" type="number" min="0" max="1000" step="1" value="' + esc(b.rate) + '"><p class="tk-limit" id="ak-ratenote" hidden>Enter 0 to 1,000 dollars. We used $45.</p></div></div>' +
      '<h3 class="ak-h3">Quick readiness check</h3><p class="muted" style="font-size:14px">Your answers decide the guardrails in your pilot plan.</p><div class="ak-ready">';
    READY.forEach(function (q) {
      h += '<div class="ak-rq"><span>' + q[1] + '</span><span class="tk-ot" role="group" aria-label="' + esc(q[1]) + '"><button type="button" class="o" data-act="ready" data-k="' + q[0] + '" data-v="y" aria-pressed="' + (S.ready[q[0]] === 'y') + '">Yes</button><button type="button" class="t" data-act="ready" data-k="' + q[0] + '" data-v="n" aria-pressed="' + (S.ready[q[0]] === 'n') + '">Not yet</button></span></div>';
    });
    var n = readyScore(), ans = Object.keys(S.ready).length;
    h += '</div><p class="ak-rsum">' + (ans < READY.length ? 'Answer all five to see your result.' : n >= 4 ? '<b>Ready to pilot.</b> ' + n + ' of 5 in place.' : n >= 2 ? '<b>Ready for low-risk pilots.</b> ' + n + ' of 5 in place; your plan adds the missing guardrails.' : '<b>Start with the basics.</b> ' + n + ' of 5 in place; pick internal, low-risk use cases first.') + '</p>';
    return h;
  }

  function vFind() {
    var h = '<h2>Find use cases</h2><p class="muted">Tick the ones that would help your business. Ones marked <span class="tk-tag tag-o">FITS</span> are common in ' + esc(S.biz.industry || 'your industry') + '. Pick as many as you like; you will score them next. Tool names are left out on purpose: see the <a href="ai-tools">AI Tools Landscape</a> for options.</p>' +
      '<p class="ak-count" id="ak-count">' + picked().length + ' picked</p><p class="tk-limit" id="ak-ownlimit" hidden>Up to 10 use cases of your own. Remove one to add another.</p><div class="ak-depts">';
    DEPTS.forEach(function (d) {
      h += '<section class="ak-dept" aria-labelledby="ak-d' + d[0] + '"><h3 id="ak-d' + d[0] + '">' + d[1] + '</h3>';
      LIB.filter(function (c) { return c[1] === d[0]; }).sort(function (a, b) { return (fits(b) ? 1 : 0) - (fits(a) ? 1 : 0); }).forEach(function (c) {
        var on = !!S.picks[c[0]];
        h += '<label class="ak-case' + (on ? ' on' : '') + '" data-c="' + c[0] + '"><input type="checkbox" data-act="pick"' + (on ? ' checked' : '') + '><span><b>' + esc(c[2]) + (c[8] && S.biz.industry && fits(c) ? '<span class="tk-tag tag-o">FITS</span>' : '') + '</b><small>' + esc(c[3]) + '</small></span></label>';
      });
      S.own.filter(function (o) { return o.dept === d[0]; }).forEach(function (o) {
        var on = !!S.picks[o.id];
        h += '<div class="ak-case own' + (on ? ' on' : '') + '" data-c="' + o.id + '"><input type="checkbox" data-act="pick" id="pk' + o.id + '"' + (on ? ' checked' : '') + '><label for="pk' + o.id + '"><b>' + esc(o.name) + '<span class="tk-tag tag-p">YOURS</span></b></label><button type="button" class="tk-x" data-act="owndel" aria-label="Remove: ' + esc(o.name) + '">×</button></div>';
      });
      h += '<div class="tk-add"><input data-addown="' + d[0] + '" maxlength="80" placeholder="Add your own" aria-label="Add your own ' + d[1].toLowerCase() + ' use case"><button type="button" data-act="ownadd" data-dept="' + d[0] + '">Add</button></div></section>';
    });
    return h + '</div>';
  }

  function vScore() {
    var ks = ranked();
    if (!ks.length) return '<h2>Score them</h2><p class="tk-empty">Pick at least one use case in step 2 first.</p>';
    var full = pilotCount() >= 3;
    var h = '<h2>Score them</h2><p class="muted">Each use case starts with typical scores for an SME. Adjust them for your business: <b>value</b> (1 low, 5 high), <b>effort</b> to get it working (data, tools, change), <b>risk</b> if it goes wrong (privacy, customers, money), and <b>hours saved per week</b> across the team. Tick up to three as your pilots, or leave them and we suggest the best three.</p>' +
      '<div class="ak-wrap"><table class="ak-tab"><thead><tr><th scope="col">#</th><th scope="col">Use case</th><th scope="col">Value</th><th scope="col">Effort</th><th scope="col">Risk</th><th scope="col">Hours / week</th><th scope="col">Est. value / year</th><th scope="col">Quadrant</th><th scope="col">Pilot</th></tr></thead><tbody>';
    ks.forEach(function (k, n) {
      var p = S.picks[k], i = info(k), q = quad(p);
      h += '<tr data-c="' + k + '"' + (p.pilot ? ' class="pick"' : '') + '><td>' + (n + 1) + '</td><th scope="row">' + esc(i.name) + '<small>' + esc(deptName(i.dept)) + '</small></th>' +
        '<td><select data-act="v" aria-label="Value: ' + esc(i.name) + '">' + opts(5, p.v) + '</select></td>' +
        '<td><select data-act="e" aria-label="Effort: ' + esc(i.name) + '">' + opts(5, p.e) + '</select></td>' +
        '<td><select data-act="r" aria-label="Risk: ' + esc(i.name) + '"' + (p.r >= 4 ? ' class="hi"' : '') + '>' + opts(5, p.r) + '</select></td>' +
        '<td><input type="number" min="0" max="400" step="0.5" data-act="h" value="' + p.h + '" aria-label="Hours saved per week: ' + esc(i.name) + '"></td>' +
        '<td class="num">' + money(annualH(p) * (S.biz.rate || 0)) + '<small>' + annualH(p) + ' h</small></td>' +
        '<td><span class="ak-q q-' + q.replace(/\W/g, '').toLowerCase() + '">' + q + '</span>' + (p.r >= 4 ? '<span class="tk-tag tag-t">HIGH RISK</span>' : '') + '</td>' +
        '<td><label class="ak-pk"><input type="checkbox" data-act="pilot"' + (p.pilot ? ' checked' : (full ? ' disabled' : '')) + ' aria-label="Make ' + esc(i.name) + ' a pilot"></label></td></tr>';
    });
    h += '</tbody></table></div><p class="muted" id="ak-total" style="font-size:13px;margin-top:8px">' + totalLine() + '</p>' +
      '<div class="tk-mapwrap"><div class="tk-map"><h3>Value vs effort</h3>' + chart(ks) + '</div><div class="tk-picks"><h3>Your pilots</h3>' + pilotList() + '</div></div>';
    return h;
  }
  function totalLine() {
    var tot = picked().reduce(function (a, k) { return a + annualH(S.picks[k]); }, 0);
    return 'Estimated value = hours saved per week × 46 working weeks × your hourly cost (' + money(S.biz.rate || 0) + '). It is a rough guide, not a forecast. All picked use cases together: ' + tot.toLocaleString('en-CA') + ' hours, ' + money(tot * (S.biz.rate || 0)) + ' a year.';
  }
  function chart(ks) {
    var W = 520, H = 320, L = 52, Tp = 14, R = 14, B = 52, pw = W - L - R, ph = H - Tp - B;
    function X(v) { return L + ((v - 0.5) / 5) * pw; } function Y(v) { return Tp + ((5.5 - v) / 5) * ph; }
    var s = '<p class="tk-swipe">Swipe sideways to see the whole chart.</p><div class="tk-mapscroll"><svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Use cases plotted by value and effort; the table above gives the same information">' +
      '<rect x="' + X(0.5) + '" y="' + Y(5.5) + '" width="' + (X(3.5) - X(0.5)) + '" height="' + (Y(2.5) - Y(5.5)) + '" fill="#E3F1D0" opacity=".6"/>' +
      '<text x="' + (X(0.5) + 8) + '" y="' + (Y(5.5) + 18) + '" font-size="13" fill="#3F6A0E" font-weight="700">Quick wins</text><text x="' + (X(5.5) - 8) + '" y="' + (Y(5.5) + 18) + '" font-size="13" fill="#3F4A5C" text-anchor="end">Big bets</text>' +
      '<text x="' + (X(0.5) + 8) + '" y="' + (Y(0.5) - 10) + '" font-size="13" fill="#3F4A5C">Fill-ins</text><text x="' + (X(5.5) - 8) + '" y="' + (Y(0.5) - 10) + '" font-size="13" fill="#3F4A5C" text-anchor="end">Avoid</text>' +
      '<line x1="' + X(3.5) + '" y1="' + Tp + '" x2="' + X(3.5) + '" y2="' + (H - B) + '" stroke="#B9B4A8" stroke-dasharray="4 4"/><line x1="' + L + '" y1="' + Y(2.5) + '" x2="' + (W - R) + '" y2="' + Y(2.5) + '" stroke="#B9B4A8" stroke-dasharray="4 4"/>' +
      '<line x1="' + L + '" y1="' + (H - B) + '" x2="' + (W - R) + '" y2="' + (H - B) + '" stroke="#0B2A5A"/><line x1="' + L + '" y1="' + Tp + '" x2="' + L + '" y2="' + (H - B) + '" stroke="#0B2A5A"/>';
    for (var i = 1; i <= 5; i++) s += '<text x="' + X(i) + '" y="' + (H - B + 18) + '" font-size="13" fill="#3F4A5C" text-anchor="middle">' + i + '</text><text x="' + (L - 10) + '" y="' + (Y(i) + 4) + '" font-size="13" fill="#3F4A5C" text-anchor="end">' + i + '</text>';
    s += '<text x="' + (L + pw / 2) + '" y="' + (H - 10) + '" font-size="13" fill="#3F4A5C" text-anchor="middle">Effort (1 low, 5 high)</text><text x="16" y="' + (Tp + ph / 2) + '" font-size="13" fill="#3F4A5C" text-anchor="middle" transform="rotate(-90 16 ' + (Tp + ph / 2) + ')">Value (1 low, 5 high)</text>';
    var seen = {}, OFF = [[0, 0], [24, 0], [-24, 0], [0, -24], [0, 24], [24, -24], [-24, 24], [24, 24], [-24, -24]];
    ks.forEach(function (k, n) {
      var p = S.picks[k], key = p.e + '-' + p.v, c = seen[key] = (seen[key] || 0) + 1, off = OFF[(c - 1) % OFF.length];
      var x = Math.min(W - R - 12, Math.max(L + 12, X(p.e) + off[0])), y = Math.min(H - B - 12, Math.max(Tp + 12, Y(p.v) + off[1]));
      var stroke = p.r >= 4 ? '#9A2B17' : '#0B6FA4';
      s += '<g><circle cx="' + x + '" cy="' + y + '" r="11" fill="' + (p.pilot ? stroke : '#fff') + '" stroke="' + stroke + '" stroke-width="2"' + (p.r >= 4 ? ' stroke-dasharray="3 2"' : '') + '/><text x="' + x + '" y="' + (y + 4) + '" font-size="11" font-weight="700" text-anchor="middle" fill="' + (p.pilot ? '#fff' : stroke) + '">' + (n + 1) + '</text><title>' + esc(info(k).name) + '</title></g>';
    });
    return s + '</svg></div><p class="muted" style="font-size:12.5px;margin-top:6px">Numbers match the table. Filled = pilot. Red dashed = high risk.</p>';
  }
  function pilotList() {
    var mine = picked().filter(function (k) { return S.picks[k].pilot; });
    var list = pilots();
    var h = mine.length >= 3 ? '' : '<p class="muted" style="font-size:13px">' + (mine.length ? 'Your ticked pilots first, then our suggestions:' : 'None ticked, so we suggest the three best low-to-medium risk use cases:') + '</p>';
    h += list.length ? '<ol>' + list.map(function (k) { return '<li>' + esc(info(k).name) + ' <span class="muted">(' + quad(S.picks[k]) + ')</span></li>'; }).join('') + '</ol>' : '<p class="tk-empty">Nothing suitable yet. High-risk use cases are only used as pilots if you tick them.</p>';
    if (mine.length >= 3) h += '<p class="muted" style="font-size:13px;margin-top:6px">Three picked. Untick one to choose another.</p>';
    return h;
  }

  function vPlan() {
    var list = pilots();
    if (!list.length) return '<h2>Pilot plan</h2><p class="tk-empty">' + (picked().length ? 'All your picks are high risk (4 or 5). Tick one as a pilot in step 3, or lower its risk, to build a plan.' : 'Pick and score use cases first (steps 2 and 3).') + '</p>';
    var b = S.biz, n = readyScore();
    var cnt = ['', 'One pilot', 'Two pilots', 'Three pilots'][list.length];
    var h = '<h2>Your AI pilot plan</h2><p class="muted">' + cnt + ', each with an approach, an owner, how you will measure it and the guardrails your answers call for. Change anything; it is saved in this browser.</p>' +
      '<div class="tk-sop"><div class="sop-head"><div><div class="ttl">AI Pilot Plan</div><div class="co">' + esc(b.name || 'Your business') + (b.industry ? ' · ' + esc(b.industry) : '') + ' · readiness ' + n + ' of 5 · ' + new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long' }) + '</div></div><img src="assets/img/chmltech-logo.png" alt="Chmltech"></div><div class="ak-plans">';
    list.forEach(function (k, idx) {
      var p = S.picks[k], i = info(k), pl = S.plan[k] || {}, app = pl.app || suggestApp(k);
      h += '<div class="ak-plan" data-c="' + k + '"><div class="ak-ph"><span class="n">' + (idx + 1) + '</span><div><b>' + esc(i.name) + '</b><small>' + esc(deptName(i.dept)) + ' · ' + quad(p) + ' · value ' + p.v + ', effort ' + p.e + ', risk ' + p.r + ' · about ' + annualH(p) + ' hours (' + money(annualH(p) * (b.rate || 0)) + ') a year</small></div></div>' +
        '<div class="ak-pg"><div class="tk-field"><label for="app' + k + '">Approach</label><select id="app' + k + '" data-act="app">' + Object.keys(APPROACH).map(function (a) { return '<option value="' + a + '"' + (a === app ? ' selected' : '') + '>' + APPROACH[a] + (a === suggestApp(k) ? ' (suggested)' : '') + '</option>'; }).join('') + '</select></div>' +
        '<div class="tk-field"><label for="own' + k + '">Owner</label><input id="own' + k + '" data-act="owner" maxlength="80" value="' + esc(pl.owner || '') + '" placeholder="Name and role"></div>' +
        '<div class="tk-field ak-wide"><label for="mea' + k + '">How we will measure it</label><input id="mea' + k + '" data-act="measure" maxlength="200" value="' + esc(pl.measure !== undefined ? pl.measure : (i.measure || '')) + '" placeholder="e.g. hours per week, errors, turnaround time"></div></div>' +
        '<div class="ak-g"><b>Guardrails</b><ul>' + guardrails(k).map(function (g) { return '<li>' + esc(g) + '</li>'; }).join('') + '</ul></div></div>';
    });
    h += '</div><div class="ak-90"><b>The 90 days, for each pilot</b><ol><li><b>Weeks 1–2:</b> measure today\'s baseline, choose the tool, set up access and the guardrails.</li><li><b>Weeks 3–8:</b> run the pilot with two or three people; review outputs weekly and log errors.</li><li><b>Weeks 9–12:</b> compare with the baseline and decide: scale, adjust or stop.</li></ol></div>' +
      '<div class="sop-foot"><span>Made with the Chmltech Digital &amp; AI Adoption Toolkit · chmltech.com/digital-ai-adoption-toolkit</span><span>Review at day 90</span></div></div>';
    return h;
  }

  /* ---------- Events ---------- */
  function go(n) {
    S.done[S.step] = true; S.step = Math.max(0, Math.min(STEPS.length - 1, n)); render();
    var top = document.getElementById('toolkit'); if (top && top.scrollIntoView) top.scrollIntoView({ behavior: 'smooth', block: 'start' });
    var h = $('#ak-pane h2'); if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
    announce('Step ' + (S.step + 1) + ' of ' + STEPS.length + ': ' + STEPS[S.step]);
  }
  function rowKey(el) { var r = el.closest('[data-c]'); return r ? r.getAttribute('data-c') : null; }
  function hasData() { return !!(S.biz.name || picked().length || Object.keys(S.ready).length || S.own.length); }
  var armT = {};
  function arm(btn, label, armed) {
    if (btn.getAttribute('data-sure') === '1') { clearTimeout(armT[btn.id]); btn.textContent = label; btn.removeAttribute('data-sure'); return true; }
    btn.textContent = armed; btn.setAttribute('data-sure', '1');
    armT[btn.id] = setTimeout(function () { btn.textContent = label; btn.removeAttribute('data-sure'); }, 4000);
    return false;
  }
  function pickOn(k) { var c = byId(k); S.picks[k] = c ? { v: c[4], e: c[5], r: c[6], h: c[7], pilot: false } : { v: 3, e: 3, r: 2, h: 2, pilot: false }; }
  root.addEventListener('click', function (e) {
    var t = e.target.closest('button'); if (!t) return;
    var a = t.getAttribute('data-act');
    if (t.hasAttribute('data-go')) return go(+t.getAttribute('data-go'));
    if (t.id === 'ak-next') return go(S.step + 1);
    if (t.id === 'ak-back') return go(S.step - 1);
    if (t.id === 'ak-example') { if (!hasData() || arm(t, 'Try it with an example', 'Click again to replace your answers')) { S = example(); render(); announce('Example loaded'); } return; }
    if (t.id === 'ak-reset') { if (arm(t, 'Start over', 'Click again to clear everything')) { S = blank(); render(); announce('All answers cleared'); } return; }
    if (a === 'ready') { var k = t.getAttribute('data-k'), v = t.getAttribute('data-v'); if (S.ready[k] === v) delete S.ready[k]; else S.ready[k] = v; render(); }
    else if (a === 'ownadd') {
      var d = t.getAttribute('data-dept'), inp = $('[data-addown="' + d + '"]');
      if (S.own.length >= 10) { announce('Up to 10 use cases of your own.'); var lm = document.getElementById('ak-ownlimit'); if (lm) lm.hidden = false; return; }
      if (inp && inp.value.trim()) { var id = nid(); S.own.push({ id: id, dept: d, name: inp.value.trim().slice(0, 80) }); pickOn(id); render(); var ni = $('[data-addown="' + d + '"]'); if (ni) ni.focus(); announce('Added and ticked'); }
    }
    else if (a === 'owndel') { var ok = rowKey(t); if (ok) { var dd = (S.own.filter(function (o) { return o.id === ok; })[0] || {}).dept; S.own = S.own.filter(function (o) { return o.id !== ok; }); delete S.picks[ok]; delete S.plan[ok]; render(); var ai = $('[data-addown="' + dd + '"]'); if (ai) ai.focus(); announce('Removed'); } }
  });
  root.addEventListener('change', function (e) {
    var t = e.target, a = t.getAttribute('data-act'), k = rowKey(t);
    if (t.hasAttribute('data-b')) {
      var f = t.getAttribute('data-b');
      /* Text and number fields save without rebuilding the step, so focus and the next click are kept. */
      if (f === 'rate') { var r = parseFloat(t.value); var okR = isFinite(r) && r >= 0 && r <= 1000; S.biz.rate = okR ? r : 45; if (!okR) { t.value = S.biz.rate; announce('Hourly cost must be 0 to 1,000 dollars; using $45.'); var rn = document.getElementById('ak-ratenote'); if (rn) rn.hidden = false; } save(); return; }
      if (f === 'name') { S.biz.name = t.value.slice(0, 120); save(); return; }
      S.biz[f] = t.value; render(); return;
    }
    if (a === 'pick' && k) {
      if (t.checked) pickOn(k); else { delete S.picks[k]; delete S.plan[k]; }
      var lab = t.closest('.ak-case'); if (lab) lab.classList.toggle('on', t.checked);
      var c = document.getElementById('ak-count'); if (c) c.textContent = picked().length + ' picked';
      save(); return;
    }
    if (!k || !S.picks[k]) return;
    if (a === 'v' || a === 'e' || a === 'r') { S.picks[k][a] = n15(t.value, 3); render(); }
    else if (a === 'h') { S.picks[k].h = hrs(t.value, S.picks[k].h); t.value = S.picks[k].h; save(); setTimeout(render, 0); }
    else if (a === 'pilot') { if (t.checked && pilotCount() >= 3) { t.checked = false; announce('You already have three pilots. Untick one first.'); return; } S.picks[k].pilot = t.checked; render(); }
    else if (a === 'app') { S.plan[k] = S.plan[k] || {}; S.plan[k].app = APPROACH[t.value] ? t.value : ''; save(); }
  });
  /* Hours change only the value cells and total, so the step is not rebuilt while the person is typing or tabbing. */
  function refreshHours(k) {
    var row = root.querySelector('tr[data-c="' + k + '"] .num'), p = S.picks[k];
    if (row && p) row.innerHTML = money(annualH(p) * (S.biz.rate || 0)) + '<small>' + annualH(p) + ' h</small>';
    var tot = document.getElementById('ak-total'); if (tot) tot.innerHTML = totalLine();
  }
  root.addEventListener('input', function (e) {
    var t = e.target, a = t.getAttribute('data-act'), k = rowKey(t);
    if (t.hasAttribute('data-b') && t.getAttribute('data-b') === 'name') { S.biz.name = t.value.slice(0, 120); save(); return; }
    if ((a === 'owner' || a === 'measure') && k && S.picks[k]) { S.plan[k] = S.plan[k] || {}; S.plan[k][a] = t.value.slice(0, a === 'owner' ? 80 : 200); save(); }
  });
  root.addEventListener('keydown', function (e) {
    if (e.key !== 'Enter') return;
    var t = e.target; if (t.hasAttribute('data-addown')) { e.preventDefault(); var b = t.parentNode.querySelector('button'); if (b) b.click(); }
  });

  /* ---------- Example (fictional) ---------- */
  function example() {
    var x = blank();
    x.biz = { name: 'Coastline Windows & Doors (example)', industry: 'Manufacturing', size: '10–49', rate: 48 };
    x.ready = { acct: 'n', policy: 'n', owner: 'y', data: 'y', measure: 'n' };
    var set = { s1: [5, 3, 2, 8], s2: [3, 1, 2, 3], c1: [4, 2, 3, 6], o1: [4, 1, 1, 4], o3: [4, 4, 3, 5], o4: [4, 5, 3, 6], o6: [3, 3, 2, 4], f1: [4, 3, 2, 6], f5: [3, 2, 4, 1], h4: [3, 1, 3, 3] };
    Object.keys(set).forEach(function (k) { var v = set[k]; x.picks[k] = { v: v[0], e: v[1], r: v[2], h: v[3], pilot: false }; });
    x.plan.s1 = { owner: 'Sales manager', measure: 'Quote turnaround from 5 days to 2 days', app: 'b' };
    x.step = 2; x.done = { 0: true, 1: true };
    return x;
  }

  /* ---------- Emailed report (main.js sends the form to the report worker with report_kind=aiadopt) ---------- */
  function reportSecs() {
    var secs = [], n = 1, b = S.biz, list = pilots();
    var rs = readyScore();
    secs.push([(n++) + '. Readiness check', rs + ' of 5 in place.\n' + READY.map(function (q) { return '- ' + (S.ready[q[0]] === 'y' ? 'Yes: ' : S.ready[q[0]] === 'n' ? 'Not yet: ' : 'Not answered: ') + q[1]; }).join('\n')]);
    secs.push([(n++) + '. Your AI pilot' + (list.length === 1 ? '' : 's') + ' (' + list.length + ' of 3)', list.length ? list.map(function (k, i) {
      var p = S.picks[k], inf = info(k), pl = S.plan[k] || {};
      return (i + 1) + '. ' + inf.name + '\n   ' + deptName(inf.dept) + ', ' + quad(p) + ', value ' + p.v + ', effort ' + p.e + ', risk ' + p.r + ', about ' + annualH(p) + ' hours (' + money(annualH(p) * (b.rate || 0)) + ') a year' +
        '\n   Approach: ' + APPROACH[pl.app || suggestApp(k)] + '\n   Owner: ' + (pl.owner || 'to be set') + '\n   Measure: ' + ((pl.measure !== undefined ? pl.measure : inf.measure) || 'to be set') +
        '\n   Guardrails:\n' + guardrails(k).map(function (g) { return '     - ' + g; }).join('\n');
    }).join('\n\n') : 'No pilots yet.']);
    secs.push([(n++) + '. The 90 days, for each pilot', '- Weeks 1 to 2: measure the baseline, choose the tool, set up access and guardrails.\n- Weeks 3 to 8: run the pilot with two or three people; review outputs weekly and log errors.\n- Weeks 9 to 12: compare with the baseline and decide: scale, adjust or stop.']);
    var ks = ranked(), tot = ks.reduce(function (a, k) { return a + annualH(S.picks[k]); }, 0);
    secs.push([(n++) + '. All the use cases you scored', ks.length ? ks.map(function (k, i) { var p = S.picks[k]; return '- ' + (i + 1) + '. ' + info(k).name + ': ' + quad(p) + ', value ' + p.v + ', effort ' + p.e + ', risk ' + p.r + ', ' + p.h + ' hours a week'; }).join('\n') +
      '\n\nAll together: about ' + tot.toLocaleString('en-CA') + ' hours (' + money(tot * (b.rate || 0)) + ') a year at ' + money(b.rate || 0) + ' an hour. A rough guide, not a forecast.' : 'None scored.']);
    secs.push([(n++) + '. Further reading and tools', ['- Digital Assessment ' + SITE + 'digital-assessment', '- AI Leadership Readiness Scorecard ' + SITE + 'ai-leadership-scorecard', '- AI Tools Landscape ' + SITE + 'ai-tools',
      '- Budgeting for AI: real cost and payback ' + SITE + 'post/budgeting-for-ai-real-cost-and-payback-for-smes', '- AI governance for small businesses ' + SITE + 'post/ai-governance-for-small-businesses',
      '- Measuring AI: KPIs and the 90-day review ' + SITE + 'post/measuring-ai-kpis-and-the-90-day-review', '- Find funding for your pilots ' + SITE + 'funding'].join('\n')]);
    secs.push([(n++) + '. Important', 'This is a planning aid based on your answers. Hours and dollar values are rough estimates. It is not legal, privacy or financial advice.']);
    return secs;
  }
  function hasReport() { return pilots().length > 0; }
  function loadJsPDF() {
    if (window.jspdf) return Promise.resolve(window.jspdf);
    return new Promise(function (ok, no) { var sc = document.createElement('script'); sc.src = 'assets/js/vendor/jspdf.umd.min.js'; sc.onload = function () { window.jspdf ? ok(window.jspdf) : no(); }; sc.onerror = no; document.head.appendChild(sc); });
  }
  function logoData() { var im = document.querySelector('.brand img'); if (!im || !im.naturalWidth) return null; try { var c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight; c.getContext('2d').drawImage(im, 0, 0); return { d: c.toDataURL('image/png'), r: im.naturalWidth / im.naturalHeight }; } catch (e) { return null; } }
  function pdfTxt(x) { return String(x).replace(/→/g, 'to').replace(/\u2212/g, '-').replace(/[^\x00-\xff–—‘’“”•…€™]/g, ''); }
  function makePdf() {
    if (!hasReport()) return Promise.reject(new Error('empty'));
    var secs = reportSecs();
    return loadJsPDF().then(function (J) {
      var doc = new J.jsPDF({ unit: 'mm', format: 'a4' }), W = 210, M = 18, CW = W - 2 * M, y = 0, logo = logoData();
      var NAVY = [11, 42, 90], MUT = [90, 100, 117], LINE = [214, 220, 230], BLUE = [11, 111, 164];
      var who = String((document.getElementById('ak-rname') || {}).value || '').trim(), co = String((document.getElementById('ak-rco') || {}).value || '').trim();
      var date = new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' });
      function col(c) { doc.setTextColor(c[0], c[1], c[2]); }
      function head() { if (logo) doc.addImage(logo.d, 'PNG', M, 9, 12 * logo.r, 12, 'chmllogo', 'FAST'); doc.setFont('helvetica', 'normal'); doc.setFontSize(8.5); col(MUT);
        doc.text('Digital & AI Adoption Toolkit  |  AI Pilot Plan', W - M, 15, { align: 'right' }); doc.text(date, W - M, 19, { align: 'right' });
        doc.setDrawColor(NAVY[0], NAVY[1], NAVY[2]); doc.setLineWidth(0.6); doc.line(M, 24, W - M, 24); y = 32; }
      function room(h) { if (y + h > 274) { doc.addPage(); head(); } }
      function para(t, o) { o = o || {}; var size = o.size || 9.6, lh = size * 0.47, x = M + (o.ind || 0), w = CW - (o.ind || 0);
        doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal'); var lines = doc.splitTextToSize(pdfTxt(t), w - (o.hang || 0));
        room(lh * lines.length + 1); doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal');
        lines.forEach(function (ln, i) { col(o.color || [40, 48, 62]); doc.text(ln, x + (i && o.hang ? o.hang : 0), y); y += lh; }); }
      head();
      doc.setFillColor(NAVY[0], NAVY[1], NAVY[2]); doc.rect(M, y - 4, CW, 30, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(21); doc.setTextColor(255, 255, 255); doc.text('Your AI Pilot Plan', M + 7, y + 7);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(10.5);
      doc.text(pdfTxt('Prepared for ' + ([who, S.biz.name || co].filter(Boolean).join(', ') || 'your business')).slice(0, 95), M + 7, y + 15);
      doc.text(pdfTxt([S.biz.industry, S.biz.size ? S.biz.size + ' employees' : '', date].filter(Boolean).join('  |  ')).slice(0, 95), M + 7, y + 21);
      y += 34;
      secs.forEach(function (sec) {
        room(28); y += 3; doc.setFont('helvetica', 'bold'); doc.setFontSize(13); col(NAVY); doc.text(pdfTxt(sec[0]), M, y);
        doc.setDrawColor(LINE[0], LINE[1], LINE[2]); doc.setLineWidth(0.3); doc.line(M, y + 2, W - M, y + 2); y += 8;
        String(sec[1]).split('\n').forEach(function (ln) {
          if (!ln.trim()) { y += 2.5; return; }
          var t = pdfTxt(ln);
          if (/^\d+\. /.test(t)) { room(58); y += 1; para(t, { bold: true, color: NAVY, size: 10.2, hang: 4 }); return; }
          if (/^\s+Guardrails:/.test(ln)) { para(t.trim(), { ind: 5, bold: true }); return; }
          if (/^\s+- /.test(ln)) { para('•  ' + t.trim().slice(2), { ind: 8, hang: 4, size: 9.2 }); return; }
          if (/^- /.test(t)) { var uu = /(https?:\/\/\S+)$/.exec(t); para('•  ' + (uu ? t.slice(2, uu.index).replace(/\s+$/, '') : t.slice(2)), { ind: 2, hang: 4 });
            if (uu) { room(6); doc.setFontSize(9); doc.setFont('helvetica', 'bold'); doc.setTextColor(BLUE[0], BLUE[1], BLUE[2]); doc.textWithLink(uu[1].replace('https://', ''), M + 6, y, { url: uu[1] }); y += 4.5; } return; }
          para(t.trim(), { ind: /^\s{3}/.test(ln) ? 5 : 0 });
        });
        y += 2;
      });
      room(30); y += 4; doc.setFillColor(232, 238, 247); doc.rect(M, y, CW, 20, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(11); col(NAVY); doc.text('Turn the pilots into results', M + 6, y + 8);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(9.5); doc.text('Free 30-minute AI adoption review:  www.chmltech.com/book   |   info@chmltech.com', M + 6, y + 14.5);
      doc.link(M, y, CW, 20, { url: SITE + 'book' });
      var np = doc.getNumberOfPages();
      for (var i = 1; i <= np; i++) { doc.setPage(i); doc.setDrawColor(LINE[0], LINE[1], LINE[2]); doc.setLineWidth(0.3); doc.line(M, 283, W - M, 283); doc.setFont('helvetica', 'normal'); doc.setFontSize(8); col(MUT);
        doc.text('Chmltech Ltd.  |  Vancouver, BC  |  www.chmltech.com', M, 288); doc.text('Page ' + i + ' of ' + np, W - M, 288, { align: 'right' }); }
      doc.setProperties({ title: 'Your AI Pilot Plan — Chmltech', author: 'Chmltech Ltd.', subject: 'Digital & AI Adoption Toolkit report' });
      var slug = (S.biz.name || co || 'Report').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^A-Za-z0-9]+/g, '_').replace(/^_|_$/g, '').slice(0, 40) || 'Report';
      return { doc: doc, file: 'Chmltech_AI_Pilot_Plan_' + slug + '.pdf' };
    });
  }
  window.ChmlReportText = function () { return hasReport() ? (S.biz.name ? 'Business: ' + S.biz.name + '\n' : '') + (S.biz.size ? 'Employees: ' + S.biz.size + '\n' : '') + 'Hourly cost used: ' + money(S.biz.rate || 0) + '\n\n' + reportSecs().map(function (x) { return x[0] + '\n' + x[1]; }).join('\n\n') : ''; };
  window.ChmlReportIndustry = function () { return S.biz.industry || ''; };
  window.ChmlReportPdf = function () { return makePdf().then(function (o) { return { blob: o.doc.output('blob'), file: o.file }; }); };
  if (/[?&]aktest=1/.test(location.search)) window.ChmlAKTest = { pdf: makePdf, text: window.ChmlReportText, lib: LIB };

  render();
})();
