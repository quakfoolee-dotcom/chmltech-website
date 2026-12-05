/* AI Leadership Readiness Scorecard (ai-leadership-scorecard.html) — Draft V3 (2026-12-04): links point to all eleven parts; governance maps to Parts 4 and 10, data and tools to Parts 9 and 11.
   A short wizard for SME owners: 24 scored questions in six areas, each area tied to a part of the AI Leadership series.
   Scoring: each answer gives 0–3 points; "Not sure" scores 0 and is listed as something to find out. Area score =
   points / (3 x questions). Overall = area scores weighted by AREAS[].w.
   Report: same form and report service as the Cyber Readiness Assessment (window.ChmlReportPdf / ChmlReportText),
   sent with report_kind=aileader (needs report worker V30, content/worker/). Only one report tool may load per page. */
(function () {
  'use strict';
  var root = document.getElementById('al'); if (!root) return;
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  var SITE = 'https://www.chmltech.com/';
  var P1 = 'post/ai-is-a-leadership-decision-not-an-it-project', P2 = 'post/one-page-ai-strategy-for-smes', P3 = 'post/budgeting-for-ai-real-cost-and-payback-for-smes',
      P4 = 'post/ai-governance-for-small-businesses', P5 = 'post/leading-your-people-through-ai-change', P6 = 'post/ai-skills-by-role-upskill-hire-or-partner',
      P7 = 'post/managing-a-hybrid-team-of-people-and-ai-agents', P8 = 'post/measuring-ai-kpis-and-the-90-day-review';
  var GOV = 'post/iso-iec-42001-alongside-iso-9001-adding-ai-governance', CHG = 'post/5-change-models-every-ai-data-leader-should-know',
      DATA = 'post/data-strategy-for-ai-building-the-foundation-for-scalable', AUTO = 'post/levels-of-autonomy-and-human-in-the-loop-design-for-ai-agents',
      CYB = 'cyber-readiness-assessment', COURSES = 'courses', TOOLS = 'ai-tools', DA = 'digital-assessment';

  /* ---------- areas: k, name, weight, the series part that covers it ---------- */
  var AREAS = [
    { k: 'st', n: 'Strategy and priorities', w: 20, part: 'Parts 1 and 2' },
    { k: 'gv', n: 'Governance and risk', w: 18, part: 'Parts 4 and 10' },
    { k: 'pp', n: 'People and change', w: 16, part: 'Part 5' },
    { k: 'sk', n: 'Skills and roles', w: 14, part: 'Part 6' },
    { k: 'dt', n: 'Data, processes and tools', w: 14, part: 'Parts 9 and 11' },
    { k: 'ms', n: 'Investment and measurement', w: 18, part: 'Parts 3 and 8' }];
  function area(k) { for (var i = 0; i < AREAS.length; i++) if (AREAS[i].k === k) return AREAS[i]; }

  /* o: [value, label, points]; 'u' = Not sure. act: t title, y why, h how, e effort, l link [href, text] */
  var NS = ['u', 'Not sure', 0];
  var Q = {
    ind: { q: 'Which best describes the business?', o: [['mfg', 'Manufacturing'], ['dist', 'Wholesale and distribution'], ['con', 'Construction and trades'], ['ret', 'Retail and e-commerce'], ['prof', 'Professional services'], ['health', 'Health and care'], ['fin', 'Finance, insurance or real estate'], ['other', 'Something else']], cols: 2 },
    emp: { q: 'How many people work in the business?', o: [['1', '1 to 9'], ['10', '10 to 49'], ['50', '50 to 99'], ['100', '100 to 499']], cols: 2 },
    use: { q: 'How is AI used in the business today?', o: [['none', 'Not at all, as far as I know'], ['ind', 'Some people use AI tools on their own'], ['pilot', 'We are piloting AI in one or two workflows'], ['prod', 'AI is part of several everyday workflows']], cols: 1 },

    s1: { a: 'st', w: 3, q: 'Has leadership named the two or three business priorities AI should support?', hint: 'For example: respond to quotes the same day, cut order errors, collect cash faster.', o: [['yes', 'Yes, written down and shared', 3], ['rough', 'Roughly, not written down', 1], ['no', 'No', 0], NS],
      act: { t: 'Name the two or three business priorities AI should serve', y: 'AI projects that start from a tool rarely change results; ones that start from a priority can be measured.', h: 'Take the priorities from your business plan or budget, make each measurable, and share them with the team before choosing any tool.', e: 'Low', l: [P2, 'Part 2: A one-page AI strategy'] } },
    s2: { a: 'st', w: 3, q: 'Have you chosen specific workflows for AI, ranked on value and feasibility?', o: [['yes', 'Yes, a short ranked list with the first two or three chosen', 3], ['list', 'We have a list of ideas, not ranked', 1], ['no', 'No, people use AI for whatever comes up', 0], NS],
      act: { t: 'Pick two or three use cases with a value and feasibility score', y: 'Too many pilots, or none chosen, is the commonest reason AI drifts in small firms.', h: 'List six to ten candidates, score each 1 to 5 on value and feasibility with the people who do the work, and start with the quick wins.', e: 'Low', l: [P2, 'Part 2: the use-case matrix'] } },
    s3: { a: 'st', w: 2, q: 'Is your AI plan written on one page and shared with staff, including what you will not do yet?', o: [['yes', 'Yes', 3], ['part', 'Partly, or only leadership has seen it', 1], ['no', 'No', 0], NS],
      act: { t: 'Write the one-page AI strategy and share it', y: 'A plan people can read in two minutes aligns the team and stops a stream of new tool requests.', h: 'Seven sections: priorities, use cases with owners, not-yet list, guardrails, budget and payback test, people and skills, measures and review dates.', e: 'Low', l: [P2, 'Part 2: the template'] } },
    s4: { a: 'st', w: 3, q: 'Who leads AI in the business?', o: [['own', 'The owner or CEO sponsors it, with a named owner for each use case', 3], ['mgr', 'A manager leads it informally', 1], ['it', 'Our IT provider or a vendor', 1], ['none', 'Nobody in particular', 0], NS],
      act: { t: 'Take ownership: sponsor AI yourself and name an owner per use case', y: 'About 70% of the effort in AI that pays is changing how work is done, which only management can lead.', h: 'Make the five owner decisions (where, how much, what risk, people, who owns it), and give each use case to the manager of that workflow.', e: 'Low', l: [P1, 'Part 1: the five decisions'] } },

    g1: { a: 'gv', w: 3, q: 'Is there a written rule on which AI tools staff may use, and what data may go into them?', o: [['yes', 'Yes, a short written AI policy', 3], ['verbal', 'Verbal guidance only', 1], ['no', 'No', 0], NS],
      act: { t: 'Write a one-page AI use policy', y: 'Without a rule, customer data, prices and personal information end up in tools that may keep or train on them.', h: 'List approved tools, data that must never go in (personal information, customer pricing, credentials), when a person must check output, and who to ask.', e: 'Low', l: [P4, 'Part 4: write the one-page AI policy'] } },
    g2: { a: 'gv', w: 3, q: 'Do staff use business AI accounts, or personal free accounts?', hint: 'Business plans usually let you control data retention and keep your data out of model training.', o: [['biz', 'Business accounts only, set up by us', 3], ['mix', 'A mix of business and personal', 1], ['pers', 'Mostly personal or free accounts', 0], ['none', 'Nobody uses AI tools yet', 2], NS],
      act: { t: 'Move AI use onto business accounts', y: 'Personal and free accounts sit outside your control: you cannot set data retention, see what was shared or remove access when someone leaves.', h: 'Choose one or two business AI tools, turn on multi-factor sign-in and data controls, and ask staff to stop using personal accounts for work.', e: 'Low', l: [CYB, 'Cyber Readiness Assessment'] } },
    g3: { a: 'gv', w: 3, q: 'Does a person check AI output before it reaches customers or commits the business?', hint: 'Quotes, prices, contract terms, customer replies, payments.', o: [['always', 'Always, and it is a written rule', 3], ['usual', 'Usually, but it is not a rule', 1], ['no', 'Not always', 0], ['na', 'AI does not touch customers or commitments yet', 3], NS],
      act: { t: 'Require a human check before AI output reaches customers', y: 'In Moffatt v. Air Canada (2024) a company was held liable for wrong information its chatbot gave a customer.', h: 'Write the rule into your AI policy: named outputs (quotes, prices, terms, customer replies) need a person to approve them until the use case has a proven record.', e: 'Low', l: [P4, 'Part 4: human checks and the law'] } },
    g4: { a: 'gv', w: 2, q: 'Do you know which AI tools are in use across the business today?', o: [['yes', 'Yes, we keep a list', 3], ['roughly', 'Roughly', 1], ['no', 'No', 0], NS],
      act: { t: 'Take stock of the AI tools already in use', y: 'Most firms find more AI use than they expected, often in free tools and browser add-ons.', h: 'Ask each team which tools they use, for what and with which data; keep the list with your software inventory and review it each quarter.', e: 'Low', l: [P4, 'Part 4: keep a register of AI uses'] } },

    p1: { a: 'pp', w: 3, q: 'Have you told staff what AI means for their jobs?', o: [['yes', 'Yes, clearly, including what will not change', 3], ['some', 'In passing', 1], ['no', 'Not yet', 0], NS],
      act: { t: 'Tell staff plainly what AI will and will not change', y: 'Silence breeds fear and quiet resistance; people hide useful tricks and mistakes.', h: 'In a short team meeting, explain the priorities, the first use cases, what happens to time saved and who will be trained first; repeat it in writing.', e: 'Low', l: [P5, 'Part 5: the jobs conversation'] } },
    p2: { a: 'pp', w: 2, q: 'Do you have AI champions with time set aside to help others?', o: [['yes', 'Yes, named people with time for it', 3], ['inf', 'Some keen people, on their own time', 1], ['no', 'No', 0], NS],
      act: { t: 'Name two or three AI champions and give them time', y: 'Peers who show a working example persuade faster than any memo or vendor demo.', h: 'Pick people from the pilot teams, give them an hour or two a week, and ask them to share one useful example at each team meeting.', e: 'Low', l: [P5, 'Part 5: AI champions'] } },
    p3: { a: 'pp', w: 2, q: 'Do people share AI tips and report AI mistakes openly?', o: [['yes', 'Yes, regularly', 3], ['some', 'Sometimes', 1], ['no', 'Rarely or never', 0], NS],
      act: { t: 'Make it normal to share AI tips and report AI mistakes', y: 'Errors caught early are cheap; errors hidden until a customer finds them are not.', h: 'Add a five-minute AI slot to a regular meeting and thank people who report a mistake; keep a short log of what went wrong and what changed.', e: 'Low', l: [P5, 'Part 5: make mistakes safe to report'] } },
    p4: { a: 'pp', w: 3, q: 'When you add AI to a task, do you redesign the workflow around it?', o: [['yes', 'Yes, we change steps, roles and checks', 3], ['some', 'Sometimes', 1], ['no', 'No, we add the tool to the old process', 0], ['na', 'We have not added AI to any workflow yet', 1], NS],
      act: { t: 'Redesign the workflow, not just add a tool', y: 'Firms that get profit from AI are far more likely to have redesigned workflows around it.', h: 'Map the current steps, decide which AI does, which a person checks and which disappear, and update the procedure and the job descriptions.', e: 'Medium', l: [P2, 'Part 2: from priorities to workflows'] } },

    k1: { a: 'sk', w: 3, q: 'Have staff had basic AI training: good prompts, checking output and the data rules?', o: [['all', 'Yes, everyone who uses AI', 3], ['some', 'Some people', 1], ['no', 'No', 0], NS],
      act: { t: 'Give everyone who uses AI a short practical training', y: 'Most AI errors come from vague requests, unchecked output and data shared by mistake.', h: 'Two hours is enough to start: writing clear requests, checking answers against sources, and your AI policy; use your own documents as examples.', e: 'Low', l: [P6, 'Part 6: AI literacy for everyone'] } },
    k2: { a: 'sk', w: 2, q: 'Can your managers judge where AI fits and whether its output is good enough?', o: [['yes', 'Yes', 3], ['some', 'Some of them', 1], ['no', 'Not yet', 0], NS],
      act: { t: 'Build AI judgement in your managers', y: 'Managers own the workflows AI changes; they need to spot good use cases and weak output.', h: 'Run a half-day session where managers score their own use cases and test a tool on real work from their team.', e: 'Medium', l: [P6, 'Part 6: skills by role'] } },
    k3: { a: 'sk', w: 2, q: 'Do pilot teams get practice time during work hours?', o: [['yes', 'Yes, scheduled', 3], ['inf', 'Informally', 1], ['no', 'No', 0], NS],
      act: { t: 'Schedule practice time for pilot teams', y: 'New tools slow people down before they speed them up; without time, people drop them.', h: 'Give pilot teams an hour a week for the first two months, and protect it from day-to-day firefighting.', e: 'Low', l: [P6, 'Part 6: training plan'] } },
    k4: { a: 'sk', w: 2, q: 'Do you have access to outside AI know-how when you need it?', hint: 'An advisor, an IT provider with AI skills, or a vendor you trust.', o: [['yes', 'Yes', 3], ['some', 'Partly', 1], ['no', 'No', 0], NS],
      act: { t: 'Line up outside AI know-how for the decisions you make rarely', y: 'Choosing tools, integrations and contracts happens rarely; outside experience avoids expensive first-time mistakes.', h: 'Ask your IT provider what AI work they have done for firms like yours, or use an advisor for tool selection and the first pilot.', e: 'Medium', l: [P6, 'Part 6: upskill, hire or partner'] } },

    d1: { a: 'dt', w: 3, q: 'Is your core data (customers, items, prices, jobs) digital and reasonably clean?', o: [['yes', 'Yes, in one main system and mostly clean', 3], ['part', 'Digital, but messy or spread across spreadsheets', 1], ['no', 'Much of it is on paper or in people’s heads', 0], NS],
      act: { t: 'Clean the core data your first use cases depend on', y: 'AI reads your data; messy item, customer or price data turns an AI project into an expensive clean-up.', h: 'Pick the data behind your first use case, fix duplicates and missing fields, and set an owner to keep it clean.', e: 'Medium', l: [DATA, 'Data strategy for AI'] } },
    d2: { a: 'dt', w: 2, q: 'Are the workflows you want to improve written down and done the same way each time?', o: [['yes', 'Yes', 3], ['some', 'Some of them', 1], ['no', 'No, everyone does it their own way', 0], NS],
      act: { t: 'Write down the workflows before adding AI', y: 'AI cannot follow a process that changes with each person; it will automate the inconsistency.', h: 'Map each target workflow on one page with the people who do it, agree the standard steps, then decide where AI fits.', e: 'Medium', l: ['post/essentials-of-effective-process-documentation', 'Effective process documentation'] } },
    d3: { a: 'dt', w: 2, q: 'How do you choose AI tools?', o: [['req', 'Against written requirements, comparing ready-made products first', 3], ['demo', 'From demos or recommendations', 1], ['ad', 'Whatever people find', 0], NS],
      act: { t: 'Choose tools against written requirements, buying before building', y: 'Ready-made tools and vendor partnerships reached deployment about twice as often as internal builds in a 2025 MIT study (its methods have been criticized, so treat it as direction).', h: 'Write five to ten must-haves for the use case (data controls, integrations, French, Canadian hosting if needed), compare two or three products and run a short trial.', e: 'Low', l: [P3, 'Part 3: build, buy or partner'] } },
    d4: { a: 'dt', w: 2, q: 'Are the security basics in place: multi-factor sign-in, admin rights limited, leavers removed?', o: [['yes', 'Yes', 3], ['part', 'Partly', 1], ['no', 'No', 0], NS],
      act: { t: 'Put the security basics in place before connecting AI to your systems', y: 'AI tools connected to email, files and ERP widen what one stolen password can reach.', h: 'Turn on multi-factor sign-in everywhere, limit admin rights and remove leavers the same day; check yourself with the Cyber Readiness Assessment.', e: 'Low', l: [CYB, 'Cyber Readiness Assessment'] } },

    m1: { a: 'ms', w: 3, q: 'Before an AI pilot starts, do you measure today’s baseline?', hint: 'Hours per task, error rate, days to respond or collect.', o: [['yes', 'Yes, always', 3], ['some', 'Sometimes', 1], ['no', 'No', 0], ['na', 'We have not run a pilot yet', 1], NS],
      act: { t: 'Measure a baseline before every pilot', y: 'Without a baseline nobody can say whether the pilot worked, and pilots drift.', h: 'Two weeks before the pilot, record hours, errors and turnaround for the workflow; keep the same measures during the pilot.', e: 'Low', l: [P8, 'Part 8: the KPI card'] } },
    m2: { a: 'ms', w: 3, q: 'Do you set a budget and a payback test for each use case before starting?', o: [['yes', 'Yes, written down', 3], ['budget', 'A budget, but no payback test', 1], ['no', 'No', 0], NS],
      act: { t: 'Set a budget and a payback test for each use case', y: 'The licence is the smallest cost; set-up, training and checking output decide whether AI pays.', h: 'Use the Part 3 calculator: full cost, benefits that turn into money, a target such as a 12-month payback, and a decision date.', e: 'Low', l: [P3, 'Part 3: the calculator'] } },
    m3: { a: 'ms', w: 2, q: 'Do you review AI use cases on a fixed rhythm and decide to stop, fix or scale?', o: [['yes', 'Yes, monthly or quarterly', 3], ['adhoc', 'Now and then', 1], ['no', 'No', 0], NS],
      act: { t: 'Review each use case on a fixed rhythm: stop, fix or scale', y: 'A pilot that never gets a decision costs more and teaches less than one that is stopped early.', h: 'Monthly 30-minute reviews during pilots, quarterly after; the use-case owner brings the measures, leadership makes the call.', e: 'Low', l: [P8, 'Part 8: the 90-day review'] } },
    m4: { a: 'ms', w: 2, q: 'Does someone track what you spend on AI (licences, usage, add-ons)?', o: [['yes', 'Yes, one person keeps track', 3], ['some', 'Partly', 1], ['no', 'No', 0], NS],
      act: { t: 'Give one person the job of tracking AI spending', y: 'AI subscriptions and usage charges spread across cards and departments, and many go unused.', h: 'List every AI subscription and usage bill, who uses it and what for; cancel what is idle and review the list each quarter.', e: 'Low', l: [P3, 'Part 3: the real cost of AI'] } }
  };
  var SCREENS = [
    { n: 'Your business', qs: ['ind', 'emp', 'use'] },
    { n: 'Strategy', qs: ['s1', 's2', 's3', 's4'] },
    { n: 'Governance', qs: ['g1', 'g2', 'g3', 'g4'] },
    { n: 'People', qs: ['p1', 'p2', 'p3', 'p4'] },
    { n: 'Skills', qs: ['k1', 'k2', 'k3', 'k4'] },
    { n: 'Data and tools', qs: ['d1', 'd2', 'd3', 'd4'] },
    { n: 'Measurement', qs: ['m1', 'm2', 'm3', 'm4'] }];

  var ans = {}, idx = 0, RES = null, REP = null;
  var intro = $('#al-intro'), quiz = $('#al-quiz'), result = $('#al-result'), qbox = $('#al-qbox'), next = $('#al-next'), back = $('#al-back');
  function opt(k, v) { var o = Q[k].o; for (var i = 0; i < o.length; i++) if (o[i][0] === v) return o[i]; }

  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-al]'); if (!t) return;
    e.preventDefault(); ans = {}; idx = 0; RES = null; REP = null;
    var f = $('#al-result form'); if (f) { f.reset(); var st = f.querySelector('.form-status'); if (st) st.textContent = ''; }
    intro.hidden = true; result.hidden = true; quiz.hidden = false; show.ready = true; show(); $('#assess').scrollIntoView({ behavior: 'smooth' });
  });

  function show() {
    var s = SCREENS[idx];
    $('#al-steps').innerHTML = SCREENS.map(function (x, i) { return '<li' + (i === idx ? ' aria-current="step"' : '') + ' class="' + (i === idx ? 'on' : i < idx ? 'done' : '') + '">' + (i + 1) + '. ' + x.n + '</li>'; }).join('');
    $('#al-bar').style.width = (idx / SCREENS.length * 100) + '%';
    $('#al-qcount').textContent = 'Step ' + (idx + 1) + ' of ' + SCREENS.length + ': ' + s.n;
    qbox.innerHTML = s.qs.map(function (k) {
      var q = Q[k], sel = ans[k] || '';
      return '<fieldset class="cy-q" data-k="' + k + '"' + (q.hint ? ' aria-describedby="alh-' + k + '"' : '') + '><legend class="cy-qt">' + esc(q.q) + '</legend>' + (q.hint ? '<p class="cy-qh" id="alh-' + k + '">' + esc(q.hint) + '</p>' : '') +
        '<div class="cy-opts cy-cols' + (q.cols || 1) + '">' + q.o.map(function (o) {
          return '<label class="finder-opt cy-opt' + (o[0] === 'u' ? ' cy-unsure' : '') + '"><input type="radio" name="aq_' + k + '" value="' + esc(o[0]) + '"' + (sel === o[0] ? ' checked' : '') + '><span>' + esc(o[1]) + '</span></label>';
        }).join('') + '</div></fieldset>';
    }).join('');
    back.disabled = idx === 0;
    next.textContent = idx === SCREENS.length - 1 ? 'See my results →' : 'Next →';
    update();
    if (show.ready) { var h = $('#al-qcount'); h.tabIndex = -1; h.focus({ preventScroll: true }); }
  }
  function update() {
    var s = SCREENS[idx], left = s.qs.filter(function (k) { return !ans[k]; }).length;
    next.disabled = left > 0;
    $('#al-left').textContent = left ? left + (left === 1 ? ' question' : ' questions') + ' left on this step' : '';
  }
  qbox.addEventListener('change', function (e) { var fs = e.target.closest('.cy-q'); if (!fs) return; ans[fs.dataset.k] = e.target.value; update(); });
  next.addEventListener('click', function () { if (idx < SCREENS.length - 1) { idx++; show(); quiz.scrollIntoView({ behavior: 'smooth', block: 'start' }); } else finish(); });
  back.addEventListener('click', function () { if (idx > 0) { idx--; show(); } });

  /* ---------- scoring ---------- */
  function level(s) {
    return s >= 80 ? { n: 'Leading', c: 'good', d: 'AI is led from the top, governed and measured. Keep reviewing results and scale what passes your tests.' } :
      s >= 60 ? { n: 'Building', c: 'ok', d: 'Good foundations with some gaps. Closing the priorities below will turn pilots into results.' } :
      s >= 40 ? { n: 'Experimenting', c: 'warn', d: 'AI is in use but not yet steered. Without the decisions below, pilots are likely to drift.' } :
      { n: 'Starting', c: 'bad', d: 'AI has little direction yet. The first priorities cost little and set up everything that follows.' };
  }
  function evaluate() {
    var areas = {}, acts = [], unknown = [];
    AREAS.forEach(function (A) { areas[A.k] = { pts: 0, max: 0 }; });
    Object.keys(Q).forEach(function (k) {
      var q = Q[k]; if (!q.a) return; var v = ans[k]; if (!v) return; var o = opt(k, v); if (!o) return;
      var A = areas[q.a]; A.pts += o[2]; A.max += 3;
      if (v === 'u') unknown.push(k);
      if (o[2] < 3) acts.push({ k: k, q: q, unsure: v === 'u', pr: q.w * (3 - o[2]) / 3 + area(q.a).w / 200 + (q.act.e === 'Low' ? 0.2 : 0) });
    });
    var tw = 0, ts = 0;
    AREAS.forEach(function (A) { var x = areas[A.k]; x.score = x.max ? Math.round(x.pts / x.max * 100) : 0; tw += A.w; ts += A.w * x.score; });
    var overall = Math.round(ts / tw);
    acts.sort(function (a, b) { return b.pr - a.pr; });
    return { areas: areas, overall: overall, acts: acts, unknown: unknown, level: level(overall) };
  }
  function plan(R) {
    var out = [[], [], []], quick = R.acts.filter(function (x) { return x.q.act.e === 'Low'; }), rest = R.acts.filter(function (x) { return x.q.act.e !== 'Low'; });
    quick.slice(0, 3).forEach(function (x) { out[0].push(x.q.act.t); });
    quick.slice(3, 6).concat(rest.slice(0, 1)).forEach(function (x) { out[1].push(x.q.act.t); });
    quick.slice(6, 9).concat(rest.slice(1, 3)).forEach(function (x) { out[2].push(x.q.act.t); });
    if (R.unknown.length) out[0].unshift('Find out the ' + (R.unknown.length === 1 ? 'answer' : R.unknown.length + ' answers') + ' you were not sure about');
    out[2].push('Take the scorecard again and compare the scores');
    out.forEach(function (l) { if (!l.length) l.push('Keep what you have in place and review it'); });
    return out;
  }
  function bar(s, c) { return '<span class="cy-meter ' + c + '"><span style="width:' + s + '%"></span></span>'; }
  function cls(s) { return s >= 80 ? 'good' : s >= 60 ? 'ok' : s >= 40 ? 'warn' : 'bad'; }
  function href(l) { return /^post\//.test(l) ? l + '.html' : l + '.html'; }
  function finish() {
    var R = RES = evaluate();
    quiz.hidden = true; result.hidden = false;
    $('#al-score').innerHTML = '<div class="cy-dial ' + R.level.c + '" role="img" aria-label="Overall score ' + R.overall + ' out of 100, ' + R.level.n + '"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="50" class="trk"/><circle cx="60" cy="60" r="50" class="val" stroke-dasharray="' + (R.overall / 100 * 314.16).toFixed(1) + ' 314.16" transform="rotate(-90 60 60)"/></svg><span class="n">' + R.overall + '</span><span class="u">out of 100</span></div>' +
      '<div class="stack" style="gap:8px"><p class="eyebrow">AI leadership readiness</p><h3 class="h-md cy-lvl ' + R.level.c + '">' + R.level.n + '</h3><p>' + esc(R.level.d) + '</p>' +
      (R.unknown.length ? '<p class="cy-unk">You answered &ldquo;Not sure&rdquo; to ' + R.unknown.length + (R.unknown.length === 1 ? ' question' : ' questions') + '. They score zero until you find out.</p>' : '') + '</div>';
    $('#al-areas').innerHTML = '<h3 class="h-md" style="font-size:22px">Score by area</h3><div class="cy-arealist">' + AREAS.map(function (A) {
      var s = R.areas[A.k].score; return '<div class="cy-area"><span class="cy-an">' + esc(A.n) + '<small>AI Leadership series, ' + A.part + '</small></span>' + bar(s, cls(s)) + '<span class="cy-as">' + s + '%</span></div>';
    }).join('') + '</div>';
    var top = R.acts.slice(0, 6);
    $('#al-top').innerHTML = '<h3 class="h-md" style="font-size:22px">Your top priorities</h3>' + (top.length ? '<ol class="cy-acts">' + top.map(function (x) {
      var a = x.q.act;
      return '<li class="cy-act"><div class="cy-acth"><strong>' + esc(x.unsure ? 'Find out first. ' + a.t : a.t) + '</strong><span class="cy-tags"><span>' + esc(area(x.q.a).n) + '</span><span>Effort: ' + a.e + '</span></span></div>' +
        '<p><b>Why:</b> ' + esc(a.y) + '</p><p><b>How:</b> ' + esc(a.h) + '</p><p class="cy-more"><a href="' + href(a.l[0]) + '">' + esc(a.l[1]) + ' →</a></p></li>';
    }).join('') + '</ol>' : '<p>No gaps found in your answers. Keep reviewing each use case and scale what passes your tests.</p>') +
      (R.acts.length > 6 ? '<details class="cy-also"><summary>' + (R.acts.length - 6) + ' more items on your list</summary><ul>' + R.acts.slice(6).map(function (x) { return '<li>' + esc(x.q.act.t) + '</li>'; }).join('') + '</ul></details>' : '');
    var P = plan(R), when = ['Weeks 1 to 2', 'Weeks 3 to 6', 'Months 2 to 3'];
    $('#al-plan').innerHTML = '<h3 class="h-md" style="font-size:22px">Your 90-day plan</h3><div class="cy-plan">' + P.map(function (l, i) {
      return '<div class="cy-pc"><p class="eyebrow">' + when[i] + '</p><ul>' + l.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') + '</ul></div>'; }).join('') + '</div>';
    REP = report();
    result.focus({ preventScroll: true });
    $('#assess').scrollIntoView({ behavior: 'smooth' });
  }

  /* ---------- report text and PDF ---------- */
  function lab(k) { var v = ans[k]; var o = v && opt(k, v); return o ? o[1] : ''; }
  function report() {
    var R = RES, secs = [];
    secs.push(['1. Your business', ['Industry: ' + lab('ind'), 'People: ' + lab('emp'), 'AI use today: ' + lab('use')].join('\n')]);
    secs.push(['2. Your score', 'Overall: ' + R.overall + ' out of 100 (' + R.level.n + ')\n' + R.level.d + '\n\n' + AREAS.map(function (A) { return '- ' + A.n + ': ' + R.areas[A.k].score + '% (' + A.part + ')'; }).join('\n')]);
    secs.push(['3. Your top priorities', R.acts.slice(0, 6).map(function (x, i) { var a = x.q.act; return (i + 1) + '. ' + (x.unsure ? 'Find out first. ' : '') + a.t + ' (' + area(x.q.a).n + '; effort ' + a.e.toLowerCase() + ')\n   Why: ' + a.y + '\n   How: ' + a.h + '\n   ' + SITE + a.l[0]; }).join('\n\n') || 'No gaps found in your answers.']);
    var n = 4;
    if (R.acts.length > 6) secs.push([(n++) + '. Also on your list', R.acts.slice(6).map(function (x) { return '- ' + x.q.act.t; }).join('\n')]);
    if (R.unknown.length) secs.push([(n++) + '. Things to find out', R.unknown.map(function (k) { return '- ' + Q[k].q; }).join('\n')]);
    var P = plan(R), when = ['Weeks 1 to 2', 'Weeks 3 to 6', 'Months 2 to 3'];
    secs.push([(n++) + '. Your 90-day plan', P.map(function (l, i) { return when[i] + ':\n' + l.map(function (t) { return '- ' + t; }).join('\n'); }).join('\n\n')]);
    secs.push([(n++) + '. Further reading', ['- Part 1: AI is a leadership decision, not an IT project ' + SITE + P1, '- Part 2: A one-page AI strategy ' + SITE + P2, '- Part 3: Budgeting for AI ' + SITE + P3, '- Part 4: AI governance ' + SITE + P4, '- Part 5: Leading your people through AI change ' + SITE + P5, '- Part 6: AI skills by role ' + SITE + P6, '- Part 7: Managing people and AI agents ' + SITE + P7, '- Part 8: Measuring AI ' + SITE + P8, '- Cyber Readiness Assessment ' + SITE + CYB, '- AI Tools Landscape ' + SITE + TOOLS].join('\n')]);
    secs.push([(n++) + '. Important', 'This is a self-assessment based on your answers. It is not an audit, a certification or legal advice.']);
    return { secs: secs };
  }
  function loadJsPDF() {
    if (window.jspdf) return Promise.resolve(window.jspdf);
    return new Promise(function (ok, no) { var sc = document.createElement('script'); sc.src = 'assets/js/vendor/jspdf.umd.min.js'; sc.onload = function () { window.jspdf ? ok(window.jspdf) : no(); }; sc.onerror = no; document.head.appendChild(sc); });
  }
  function logoData() { var im = document.querySelector('.brand img'); if (!im || !im.naturalWidth) return null; try { var c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight; c.getContext('2d').drawImage(im, 0, 0); return { d: c.toDataURL('image/png'), r: im.naturalWidth / im.naturalHeight }; } catch (e) { return null; } }
  function pdfTxt(x) { return String(x).replace(/→/g, 'to').replace(/[^\x00-\xff–—‘’“”•…€™]/g, ''); }
  function makePdf() {
    if (!REP) return Promise.reject();
    return loadJsPDF().then(function (J) {
      var doc = new J.jsPDF({ unit: 'mm', format: 'a4' }), W = 210, M = 18, CW = W - 2 * M, y = 0, logo = logoData();
      var NAVY = [11, 42, 90], MUT = [90, 100, 117], LINE = [214, 220, 230], LC = { good: [77, 127, 18], ok: [11, 111, 164], warn: [194, 119, 18], bad: [180, 62, 62] };
      function clean(t) { return String(t || '').replace(/<[^>]*>/g, '').trim(); }
      var who = clean(($('#al-name') || {}).value), co = clean(($('#al-co') || {}).value);
      var date = new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' });
      function col(c) { doc.setTextColor(c[0], c[1], c[2]); }
      function head() { if (logo) doc.addImage(logo.d, 'PNG', M, 9, 12 * logo.r, 12, 'chmllogo', 'FAST'); doc.setFont('helvetica', 'normal'); doc.setFontSize(8.5); col(MUT);
        doc.text('AI Leadership Readiness Scorecard  |  Report', W - M, 15, { align: 'right' }); doc.text(date, W - M, 19, { align: 'right' });
        doc.setDrawColor(NAVY[0], NAVY[1], NAVY[2]); doc.setLineWidth(0.6); doc.line(M, 24, W - M, 24); y = 32; }
      function room(h) { if (y + h > 274) { doc.addPage(); head(); } }
      function para(t, o) { o = o || {}; var size = o.size || 9.6, lh = size * 0.47, x = M + (o.ind || 0), w = CW - (o.ind || 0);
        doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal'); var lines = doc.splitTextToSize(t, w - (o.hang || 0));
        room(lh * lines.length + 1); doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal');
        lines.forEach(function (ln, i) { col(o.color || [40, 48, 62]); doc.text(ln, x + (i && o.hang ? o.hang : 0), y); y += lh; }); }
      head();
      doc.setFillColor(NAVY[0], NAVY[1], NAVY[2]); doc.rect(M, y - 4, CW, 30, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(21); doc.setTextColor(255, 255, 255); doc.text('Your AI Leadership Readiness Report', M + 7, y + 7);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(10.5);
      doc.text(pdfTxt('Prepared for ' + ([who, co].filter(Boolean).join(', ') || 'your business') + '  |  ' + lab('ind')).replace(/\s+,/g, ',').replace(/\s{3,}\|/g, '  |').slice(0, 95), M + 7, y + 15);
      doc.text(pdfTxt('Six areas, from the Chmltech AI Leadership series  |  ' + date), M + 7, y + 21);
      y += 34;
      REP.secs.forEach(function (sec, si) {
        room(si === 1 ? 70 : 28); y += 3; doc.setFont('helvetica', 'bold'); doc.setFontSize(13); col(NAVY); doc.text(pdfTxt(sec[0]), M, y);
        doc.setDrawColor(LINE[0], LINE[1], LINE[2]); doc.setLineWidth(0.3); doc.line(M, y + 2, W - M, y + 2); y += 8;
        if (si === 1) {
          var R = RES, c = LC[R.level.c];
          doc.setFont('helvetica', 'bold'); doc.setFontSize(30); doc.setTextColor(c[0], c[1], c[2]); doc.text(String(R.overall), M, y + 8);
          doc.setFontSize(12); doc.text(R.level.n, M + 22, y + 3); doc.setFont('helvetica', 'normal'); doc.setFontSize(9); col(MUT); doc.text('out of 100, overall readiness', M + 22, y + 8.5); y += 15;
          AREAS.forEach(function (A) { var s = R.areas[A.k].score, cc = LC[cls(s)]; doc.setFontSize(9.4); col([40, 48, 62]); doc.text(A.n, M, y + 3);
            doc.setFillColor(236, 233, 225); doc.rect(M + 58, y, 100, 4, 'F'); doc.setFillColor(cc[0], cc[1], cc[2]); doc.rect(M + 58, y, s, 4, 'F');
            doc.setFont('helvetica', 'bold'); doc.text(s + '%', M + 162, y + 3.4); doc.setFont('helvetica', 'normal'); y += 6.4; });
          y += 2; return;
        }
        String(sec[1]).split('\n').forEach(function (ln) {
          if (!ln.trim()) { y += 2.5; return; }
          var t = pdfTxt(ln), u = /^\s*(https?:\/\/\S+)\s*$/.exec(ln);
          if (u) { room(6); doc.setFontSize(9.6); doc.setFont('helvetica', 'bold'); doc.setTextColor(11, 111, 164); doc.textWithLink('Read more', M + 5, y, { url: u[1] }); y += 4.5; return; }
          if (/^\d+\. /.test(t) && !/^\s/.test(ln)) { room(30); y += 1; para(t, { bold: true, color: NAVY, size: 10, hang: 4 }); return; }
          if (/^(Weeks|Months) /.test(t)) { room(14); para(t, { bold: true, color: NAVY, size: 10 }); return; }
          if (/^- /.test(t)) { var uu = /(https?:\/\/\S+)$/.exec(t); para('•  ' + (uu ? t.slice(2, uu.index).replace(/\s+$/, '') : t.slice(2)), { ind: 2, hang: 4 }); if (uu) { room(6); doc.setFontSize(9); doc.setFont('helvetica', 'bold'); doc.setTextColor(11, 111, 164); doc.textWithLink(uu[1].replace('https://', ''), M + 6, y, { url: uu[1] }); y += 4.5; } return; }
          para(t.trim(), { ind: /^\s{3}/.test(ln) ? 5 : 0 });
        });
        y += 2;
      });
      room(30); y += 4; doc.setFillColor(232, 238, 247); doc.rect(M, y, CW, 20, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(11); col(NAVY); doc.text('Turn the priorities into a plan', M + 6, y + 8);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(9.5); doc.text('Free 30-minute AI leadership review:  www.chmltech.com/book   |   info@chmltech.com', M + 6, y + 14.5);
      doc.link(M, y, CW, 20, { url: SITE + 'book' });
      var np = doc.getNumberOfPages();
      for (var i = 1; i <= np; i++) { doc.setPage(i); doc.setDrawColor(LINE[0], LINE[1], LINE[2]); doc.setLineWidth(0.3); doc.line(M, 283, W - M, 283); doc.setFont('helvetica', 'normal'); doc.setFontSize(8); col(MUT);
        doc.text('Chmltech Ltd.  |  Vancouver, BC  |  www.chmltech.com', M, 288); doc.text('Page ' + i + ' of ' + np, W - M, 288, { align: 'right' }); }
      doc.setProperties({ title: 'Your AI Leadership Readiness Report — Chmltech', author: 'Chmltech Ltd.', subject: 'AI Leadership Readiness Scorecard report' });
      var slug = (co || 'Report').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^A-Za-z0-9]+/g, '_').replace(/^_|_$/g, '').slice(0, 40) || 'Report';
      return { doc: doc, file: 'Chmltech_AI_Leadership_' + slug + '.pdf' };
    });
  }
  window.ChmlReportText = function () { return REP ? REP.secs.map(function (x) { return x[0] + '\n' + x[1]; }).join('\n\n') : ''; };
  window.ChmlReportIndustry = function () { return lab('ind'); };
  window.ChmlReportPdf = function () { return makePdf().then(function (o) { return { blob: o.doc.output('blob'), file: o.file }; }); };
  if (/[?&]altest=1/.test(location.search)) window.ChmlALTest = { Q: Q, setAnswers: function (a) { ans = a; }, finish: finish, res: function () { return RES; }, report: function () { return REP; }, pdf: makePdf };
})();
