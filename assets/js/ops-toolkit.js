/* Chmltech Operations Excellence Toolkit — V2 (draft for review; red-team fixes)
   Steps: 0 Start here (business, how the three tools fit together)
          1 OEE (up to three machines or lines: availability, performance, quality, the losses in hours, value of a target OEE)
          2 Waste walk (the eight wastes scored 0-3 in up to four areas; hot spots and first countermeasures)
          3 5-Why (up to three problems: problem statement, five whys, root cause check, countermeasure with owner and date)
          4 Improvement plan (summary, actions and a 90-day plan; emailed report)
   Answers stay in this browser (localStorage, if allowed). The emailed report uses report_kind=opsex (report worker V35). */
(function () {
  'use strict';
  var root = document.getElementById('ox');
  if (!root) return;
  var KEY = 'chm_ops_toolkit_v1';
  var SITE = 'https://www.chmltech.com/';
  var STEPS = ['Start here', 'OEE', 'Waste walk', '5-Why', 'Improvement plan'];
  var INDS = ['Manufacturing', 'Food and beverage', 'Distribution and wholesale', 'Construction and trades', 'Retail and e-commerce', 'Professional services', 'Health care', 'Other'];
  /* id, name, what to look for (floor), what to look for (office), first countermeasure */
  var WASTES = [
    ['d', 'Defects', 'Scrap, rework, returns, parts that fail inspection', 'Wrong orders, invoice corrections, re-keyed data', 'Find the step where the defect starts and add a simple check or error-proofing there.'],
    ['o', 'Overproduction', 'Making more, or sooner, than the next step needs', 'Reports nobody reads, copies "just in case"', 'Make only what the next step pulls; cut batch sizes.'],
    ['w', 'Waiting', 'People or machines idle for material, a changeover, a repair or an approval', 'Waiting for approvals, signatures, answers or information', 'Stage material before it is needed; set approval limits; balance the work.'],
    ['n', 'Non-utilized talent', 'Operators\' ideas not asked for; skilled people on clerical work', 'Staff not involved in fixing the processes they run', 'Hold a 10-minute daily huddle and act on staff suggestions within a week.'],
    ['t', 'Transportation', 'Moving material, parts or tools further or more often than needed', 'Documents and files passed between people and systems', 'Change the layout or flow; store material at the point of use.'],
    ['i', 'Inventory', 'Excess stock, work in progress and slow movers', 'Full inboxes, backlogs and queues of work', 'Set min/max levels or kanban cards; work first in, first out.'],
    ['m', 'Motion', 'Searching, walking, reaching and bending', 'Searching for files; clicking between screens', 'Run 5S on the area and write standard work for the task.'],
    ['e', 'Extra processing', 'Tighter tolerances or extra finishing the customer does not pay for', 'Double entry, extra approvals, extra steps', 'Remove or combine steps the customer does not value; enter data once.']
  ];
  var LEVEL = ['None', 'Some', 'Often', 'Every day'];
  var SIZES = ['1–9', '10–49', '50–99', '100–499'];

  var uid = 0;
  function nid(p) { uid += 1; return p + Date.now().toString(36) + uid; }
  function newLine() { return { id: nid('l'), name: '', plan: '', down: '', rate: '', total: '', rej: '', margin: '', hcost: '' }; }
  function newProb() { return { id: nid('p'), title: '', where: '', impact: '', whys: ['', '', '', '', ''], fix: '', action: '', owner: '', due: '', measure: '' }; }
  function blank() {
    return { step: 0, done: {}, biz: { name: '', industry: '', size: '' }, lines: [newLine()], val: { mode: 'sell', days: 240, target: '' },
      areas: [{ id: 'a1', name: 'Production' }, { id: 'a2', name: 'Warehouse and shipping' }, { id: 'a3', name: 'Office' }], waste: {}, wnote: {}, probs: [] };
  }
  function str(v, n) { return typeof v === 'string' ? v.replace(/[\r\n\t]+/g, ' ').slice(0, n || 200) : ''; }
  function num(v, lo, hi) { if (v === '' || v == null) return ''; v = parseFloat(v); return isFinite(v) && v >= lo && v <= hi ? Math.round(v * 1000) / 1000 : ''; }
  function has(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }
  var LIM = { plan: [0, 24], down: [0, 24], rate: [0, 1000000], total: [0, 10000000], rej: [0, 10000000], margin: [0, 100000], hcost: [0, 100000] };
  function normalize(x) {
    var b = blank();
    if (!x || typeof x !== 'object') return b;
    try {
      var st = parseInt(x.step, 10); b.step = st >= 0 && st < STEPS.length ? st : 0;
      if (x.done && typeof x.done === 'object') Object.keys(x.done).forEach(function (k) { if (/^[0-4]$/.test(k)) b.done[k] = !!x.done[k]; });
      if (x.biz && typeof x.biz === 'object') { b.biz.name = str(x.biz.name, 120); b.biz.industry = INDS.indexOf(x.biz.industry) > -1 ? x.biz.industry : ''; b.biz.size = SIZES.indexOf(x.biz.size) > -1 ? x.biz.size : ''; }
      var seen = {};
      if (Array.isArray(x.lines)) {
        b.lines = x.lines.filter(function (l) { return l && typeof l === 'object' && /^l[A-Za-z0-9]{1,40}$/.test(l.id) && !seen[l.id] && (seen[l.id] = 1); }).slice(0, 3).map(function (l) {
          var o = { id: l.id, name: str(l.name, 60) }; Object.keys(LIM).forEach(function (f) { o[f] = num(l[f], LIM[f][0], LIM[f][1]); }); return o;
        });
        if (!b.lines.length) b.lines = [newLine()];
      }
      if (x.val && typeof x.val === 'object') { b.val.mode = x.val.mode === 'save' ? 'save' : 'sell'; var d = num(x.val.days, 1, 366); b.val.days = d === '' ? 240 : Math.round(d); b.val.target = num(x.val.target, 1, 99); }
      seen = {};
      if (Array.isArray(x.areas)) {
        var ar = x.areas.filter(function (a) { return a && /^a[A-Za-z0-9]{1,40}$/.test(a.id) && !seen[a.id] && (seen[a.id] = 1); }).slice(0, 4).map(function (a) { return { id: a.id, name: str(a.name, 40) }; });
        if (ar.length) b.areas = ar;
      }
      if (x.waste && typeof x.waste === 'object') Object.keys(x.waste).forEach(function (k) {
        var p = k.split('|'), v = parseInt(x.waste[k], 10);
        if (p.length === 2 && WASTES.some(function (w) { return w[0] === p[0]; }) && b.areas.some(function (a) { return a.id === p[1]; }) && v >= 0 && v <= 3) b.waste[k] = v;
      });
      if (x.wnote && typeof x.wnote === 'object') WASTES.forEach(function (w) { if (typeof x.wnote[w[0]] === 'string') b.wnote[w[0]] = x.wnote[w[0]].slice(0, 160); });
      seen = {};
      if (Array.isArray(x.probs)) b.probs = x.probs.filter(function (p) { return p && /^p[A-Za-z0-9]{1,40}$/.test(p.id) && !seen[p.id] && (seen[p.id] = 1); }).slice(0, 3).map(function (p) {
        var w = Array.isArray(p.whys) ? p.whys : [];
        return { id: p.id, title: str(p.title, 160), where: str(p.where, 120), impact: str(p.impact, 120), whys: [0, 1, 2, 3, 4].map(function (i) { return str(w[i], 200); }),
          fix: p.fix === 'y' || p.fix === 'n' ? p.fix : '', action: str(p.action, 200), owner: str(p.owner, 80), due: str(p.due, 40), measure: str(p.measure, 160) };
      });
    } catch (e) { return blank(); }
    return b;
  }
  function load() { try { var j = localStorage.getItem(KEY); return j ? JSON.parse(j) : null; } catch (e) { return null; } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* storage blocked: keep in memory */ } }
  var S = normalize(load());

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function $(sel) { return root.querySelector(sel); }
  function money(x) { return '$' + Math.round(x).toLocaleString('en-CA'); }
  function pct(x) { return (Math.round(x * 1000) / 10).toFixed(1) + '%'; }
  function h1(x) { return (Math.round(x * 100) / 100).toLocaleString('en-CA'); }
  function lname(l, i) { return l.name || 'Line ' + (i + 1); }
  function aname(a, i) { return a.name || 'Area ' + (i + 1); }

  /* ---------- OEE ---------- */
  function filled(l) { return ['plan', 'down', 'rate', 'total', 'rej'].some(function (f) { return l[f] !== ''; }); }
  function oee(l) {
    /* Returns null if the line is empty, {err} if the numbers do not work, else the results. Times in hours per day. */
    if (!filled(l)) return null;
    if (['plan', 'down', 'rate', 'total', 'rej'].some(function (f) { return l[f] === ''; })) return { err: 'Fill in all five numbers to see the result.' };
    if (!(l.plan > 0)) return { err: 'Planned production time must be more than 0 hours.' };
    if (l.down >= l.plan) return { err: 'Unplanned downtime must be less than planned production time.' };
    if (!(l.rate > 0)) return { err: 'The ideal rate must be more than 0 units an hour.' };
    if (!(l.total > 0)) return { err: 'Total units must be more than 0.' };
    if (l.rej > l.total) return { err: 'Rejects cannot be more than total units.' };
    var run = l.plan - l.down, A = run / l.plan, Praw = l.total / (l.rate * run), P = Math.min(1, Praw), good = l.total - l.rej, Q = good / l.total, O = A * P * Q;
    var sc = Praw > 1 ? run / (l.total / l.rate) : 1, tGood = good / l.rate * sc, tQual = l.rej / l.rate * sc, tSpeed = Math.max(0, run - l.total / l.rate);
    var losses = [['Downtime', l.down, 'availability'], ['Speed', tSpeed, 'performance'], ['Quality', tQual, 'quality']].sort(function (a, b) { return b[1] - a[1]; });
    var tgt = target(O), days = S.val.days || 240, gain = Math.max(0, tgt - O), value = 0, extraUnits = 0, hoursFreed = 0;
    if (S.val.mode === 'save') { hoursFreed = O > 0 ? l.plan * (1 - O / tgt) : 0; hoursFreed = Math.max(0, hoursFreed); value = hoursFreed * days * (l.hcost || 0); }
    else { extraUnits = l.plan * Math.min(l.rate, Praw > 1 ? l.total / run : l.rate) * gain; value = extraUnits * days * (l.margin || 0); }
    return { A: A, P: P, Praw: Praw, Q: Q, O: O, run: run, good: good, tGood: tGood, tQual: tQual, tSpeed: tSpeed, losses: losses, top: losses[0], tgt: tgt, gain: gain, extraUnits: extraUnits, hoursFreed: hoursFreed, value: value,
      need: S.val.mode === 'save' ? (l.hcost === '' ? 'cost' : '') : (l.margin === '' ? 'margin' : '') };
  }
  function target(O) { var t = S.val.target; if (t !== '') return t / 100; return Math.max(O, Math.min(0.85, O + 0.10)); }
  function goodLines() { return S.lines.map(function (l, i) { return { l: l, i: i, r: oee(l) }; }).filter(function (x) { return x.r && !x.r.err; }); }

  /* ---------- Waste ---------- */
  function wv(w, a) { var v = S.waste[w + '|' + a]; return typeof v === 'number' ? v : -1; }
  function wTotal(w) { return S.areas.reduce(function (s, a) { return s + Math.max(0, wv(w, a.id)); }, 0); }
  function aTotal(a) { return WASTES.reduce(function (s, w) { return s + Math.max(0, wv(w[0], a)); }, 0); }
  function scored() { return Object.keys(S.waste).length; }
  function topWastes() { return WASTES.map(function (w, i) { return { w: w, t: wTotal(w[0]), i: i }; }).filter(function (x) { return x.t > 0; }).sort(function (a, b) { return b.t - a.t || a.i - b.i; }).slice(0, 3); }
  function hotSpots() {
    var h = []; WASTES.forEach(function (w) { S.areas.forEach(function (a, ai) { if (wv(w[0], a.id) === 3) h.push(w[1] + ' in ' + aname(a, ai)); }); }); return h;
  }

  /* ---------- 5-Why ---------- */
  function rootCause(p) { for (var i = 4; i >= 0; i--) if (p.whys[i].trim()) return { t: p.whys[i].trim(), n: i + 1 }; return null; }
  function suggestions() {
    var s = [];
    goodLines().forEach(function (x) { var t = x.r.top; if (t[1] > 0.0005) s.push(t[0] === 'Downtime' ? 'Unplanned downtime on ' + lname(x.l, x.i) + ' (' + h1(t[1]) + ' h a day)' : t[0] === 'Speed' ? lname(x.l, x.i) + ' runs below its ideal rate (' + h1(t[1]) + ' h a day lost)' : 'Rejects on ' + lname(x.l, x.i) + ' (' + Math.round(x.l.rej).toLocaleString('en-CA') + ' units a day)'); });
    topWastes().forEach(function (x) {
      var best = null, bv = -1; S.areas.forEach(function (a, ai) { var v = wv(x.w[0], a.id); if (v > bv) { bv = v; best = aname(a, ai); } });
      s.push(x.w[1] + (best ? ' in ' + best : ''));
    });
    var used = S.probs.map(function (p) { return p.title; });
    return s.filter(function (t) { return used.indexOf(t) < 0; }).slice(0, 5);
  }
  function actions() { return S.probs.filter(function (p) { return p.title.trim() || p.action.trim() || rootCause(p); }); }
  function hasReport() { return goodLines().length > 0 || topWastes().length > 0 || S.probs.some(function (p) { return rootCause(p); }); }

  /* ---------- Views ---------- */
  function render() { try { draw(); } catch (e) { S = blank(); draw(); } }
  function fsel(el) {
    if (!el || !root.contains(el) || el === document.body) return null;
    if (el.id) return '#' + el.id;
    var own = ['data-act', 'data-v', 'data-k', 'data-go', 'data-f', 'data-w', 'data-a', 'data-sug'].filter(function (a) { return el.hasAttribute(a); }).map(function (a) { return '[' + a + '="' + el.getAttribute(a) + '"]'; }).join('');
    if (!own) return null;
    var c = el.parentNode && el.parentNode.closest ? el.parentNode.closest('[data-c]') : null;
    return (c ? '[data-c="' + c.getAttribute('data-c') + '"] ' : '') + el.tagName.toLowerCase() + own;
  }
  function draw() {
    var keep = fsel(document.activeElement);
    $('#ox-steps').innerHTML = STEPS.map(function (n, i) {
      return '<li><button type="button" data-go="' + i + '"' + (S.step === i ? ' aria-current="step"' : '') + (S.done[i] && S.step !== i ? ' class="done"' : '') + '>' + (i + 1) + '. ' + n + '</button></li>';
    }).join('');
    $('#ox-pane').innerHTML = [vStart, vOee, vWaste, vWhy, vPlan][S.step]();
    $('#ox-back').hidden = S.step === 0;
    $('#ox-next').hidden = S.step === STEPS.length - 1;
    $('#ox-next').textContent = S.step === 3 ? 'Build my improvement plan →' : 'Next →';
    var rep = document.getElementById('ox-report'); if (rep) rep.hidden = S.step !== STEPS.length - 1 || !hasReport();
    if (keep) { var el = null; try { el = root.querySelector(keep); } catch (e) { el = null; } if (el && el.focus) el.focus(); }
    save();
  }
  function announce(m) { var s = document.getElementById('ox-status'); if (s) { s.textContent = ''; setTimeout(function () { s.textContent = m; }, 30); } }

  function vStart() {
    var b = S.biz;
    return '<h2>Start here</h2><p class="muted">Three tools, used in order. Each one feeds the next, and together they give you a one-page improvement plan.</p>' +
      '<div class="ox-three"><div><b>1. OEE</b><span>For machines and production lines: how much of the planned time makes good product, where the rest goes, and what closing the gap is worth.</span></div>' +
      '<div><b>2. Waste walk</b><span>For any area, office included: walk it, score the eight wastes, and find the hot spots.</span></div>' +
      '<div><b>3. 5-Why</b><span>Take the biggest loss or waste, ask "why?" until you reach a cause you can fix, and set an action with an owner and a date.</span></div></div>' +
      '<p class="muted" style="font-size:13.5px">No machines or lines? Skip OEE and start with the waste walk; it works for warehouses, offices and service work too.</p>' +
      '<div class="tk-grid2" style="margin-top:18px">' +
      '<div class="tk-field"><label for="ox-name">Business name</label><input id="ox-name" data-b="name" value="' + esc(b.name) + '" maxlength="120"></div>' +
      '<div class="tk-field"><label for="ox-ind">Industry</label><select id="ox-ind" data-b="industry">' + [''].concat(INDS).map(function (o) { return '<option value="' + esc(o) + '"' + (b.industry === o ? ' selected' : '') + '>' + (o || 'Choose…') + '</option>'; }).join('') + '</select></div>' +
      '<div class="tk-field"><label for="ox-size">Employees</label><select id="ox-size" data-b="size">' + [''].concat(SIZES).map(function (o) { return '<option value="' + o + '"' + (b.size === o ? ' selected' : '') + '>' + (o || 'Choose…') + '</option>'; }).join('') + '</select></div></div>' +
      '<div class="ox-tip"><b>Before you start:</b> pick one ordinary day. Have the shift log or production report for it, and walk the floor or office with one other person. Typical time: 30 to 45 minutes.</div>';
  }

  var FIELDS = [['name', 'Machine or line name', 'text', 'e.g. Packaging line 1'], ['plan', 'Planned production time (hours a day)', 'number', 'Shift time minus planned breaks and meetings'],
    ['down', 'Unplanned downtime (hours a day)', 'number', 'Breakdowns, changeovers, waiting for material'], ['rate', 'Ideal rate (units an hour)', 'number', 'The best rate the machine is designed for'],
    ['total', 'Total units made (a day)', 'number', 'Good and rejected'], ['rej', 'Rejected or reworked units (a day)', 'number', '']];
  function vOee() {
    var h = '<h2>OEE: where your production hours go</h2><p class="muted">Overall Equipment Effectiveness = availability × performance × quality. Use one typical day for each machine or line (up to three). <a href="post/what-oee-really-measures">How OEE works</a>.</p>' +
      '<div class="ox-val"><div class="tk-field"><label for="ox-mode">How should we value an improvement?</label><select id="ox-mode" data-v="mode"><option value="sell"' + (S.val.mode === 'sell' ? ' selected' : '') + '>I can sell the extra output (value = extra good units × margin)</option><option value="save"' + (S.val.mode === 'save' ? ' selected' : '') + '>Demand is fixed (value = line hours freed × cost that stops)</option></select></div>' +
      '<div class="tk-field"><label for="ox-days">Production days a year</label><input id="ox-days" data-v="days" type="number" min="1" max="366" step="1" value="' + esc(S.val.days) + '"></div>' +
      '<div class="tk-field"><label for="ox-target">Target OEE (%) <span class="hint">(blank = today + 10 points, up to 85%)</span></label><input id="ox-target" data-v="target" type="number" min="1" max="99" step="1" value="' + esc(S.val.target) + '"></div></div>' +
      '<p class="tk-limit" id="ox-valnote" hidden></p><div class="ox-lines">';
    S.lines.forEach(function (l, i) {
      h += '<section class="ox-line" data-c="' + l.id + '" aria-labelledby="oxh' + l.id + '"><div class="ox-lh"><h3 id="oxh' + l.id + '">' + esc(lname(l, i)) + '</h3>' + (S.lines.length > 1 ? '<button type="button" class="tk-x" data-act="ldel" aria-label="Remove ' + esc(lname(l, i)) + '">×</button>' : '') + '</div><div class="ox-lg">';
      FIELDS.forEach(function (f) {
        h += '<div class="tk-field"><label for="ox' + f[0] + l.id + '">' + f[1] + (f[3] && f[0] !== 'name' ? ' <span class="hint">' + f[3] + '</span>' : '') + '</label><input id="ox' + f[0] + l.id + '" data-f="' + f[0] + '"' + (f[2] === 'number' ? ' type="number" min="0" step="any" inputmode="decimal"' : ' maxlength="60" placeholder="' + f[3] + '"') + ' value="' + esc(l[f[0]]) + '"></div>';
      });
      var vf = S.val.mode === 'save' ? ['hcost', 'Cost that stops when the line stops ($ an hour)', 'Overtime or temp labour, energy, consumables. Leave out fixed overhead.'] : ['margin', 'Contribution margin ($ per good unit)', 'Price minus material and direct costs'];
      h += '<div class="tk-field"><label for="ox' + vf[0] + l.id + '">' + vf[1] + ' <span class="hint">' + vf[2] + '</span></label><input id="ox' + vf[0] + l.id + '" data-f="' + vf[0] + '" type="number" min="0" step="any" inputmode="decimal" value="' + esc(l[vf[0]]) + '"></div>';
      h += '</div><div class="ox-res" id="oxr' + l.id + '">' + resHtml(l, i) + '</div></section>';
    });
    h += '</div>' + (S.lines.length < 3 ? '<button type="button" class="ox-addbtn" data-act="ladd">+ Add a machine or line</button>' : '<p class="muted" style="font-size:13px">Three is the most. Remove one to add another.</p>');
    return h + '<p class="muted" style="font-size:12.5px;margin-top:12px">Benchmarks: 85% is often quoted as world class for discrete manufacturing, and small plants often find 40 to 60% when they first measure. Compare a line with itself over time, not with other plants. <a href="post/what-oee-losses-cost">What OEE losses cost</a>.</p>';
  }
  function resHtml(l, i) {
    var r = oee(l);
    if (!r) return '<p class="tk-empty">Enter the numbers for one typical day to see OEE.</p>';
    if (r.err) return '<p class="ox-err">' + esc(r.err) + '</p>';
    var tot = l.plan, seg = [['Good output', r.tGood, '#5E9A1C'], ['Quality loss', r.tQual, '#C7841F'], ['Speed loss', r.tSpeed, '#0B6FA4'], ['Downtime', l.down, '#9A2B17']];
    var bar = '<div class="ox-bar" role="img" aria-label="' + esc('Planned ' + h1(tot) + ' hours: ' + seg.map(function (s) { return s[0] + ' ' + h1(s[1]) + ' h'; }).join(', ')) + '">' +
      seg.map(function (s) { var w = Math.max(0, s[1] / tot * 100); return w > 0.2 ? '<span style="width:' + w.toFixed(2) + '%;background:' + s[2] + '" title="' + s[0] + ': ' + h1(s[1]) + ' h"></span>' : ''; }).join('') + '</div>' +
      '<ul class="ox-key">' + seg.map(function (s) { return '<li><i style="background:' + s[2] + '"></i>' + s[0] + ' <b>' + h1(s[1]) + ' h</b></li>'; }).join('') + '</ul>';
    var lvl = r.O >= 0.85 ? 'High' : r.O >= 0.6 ? 'Typical' : 'Low';
    var v = '';
    if (r.O <= 0) v = '<p>No good output yet, so the value of a target OEE cannot be worked out. Fix the quality loss first.</p>';
    else if (r.gain <= 0.0005) v = '<p>OEE is already at or above the target of ' + pct(r.tgt) + '. Set a higher target above to see the value of more.</p>';
    else if (r.need) v = '<p>Raising OEE to <b>' + pct(r.tgt) + '</b> ' + (S.val.mode === 'save' ? 'frees about <b>' + h1(r.hoursFreed) + ' line hours a day</b>' : 'adds about <b>' + Math.round(r.extraUnits).toLocaleString('en-CA') + ' good units a day</b>') + '. Enter the ' + (r.need === 'cost' ? 'cost that stops when the line stops' : 'contribution margin') + ' to see the dollar value.</p>';
    else v = '<p>Raising OEE to <b>' + pct(r.tgt) + '</b> ' + (S.val.mode === 'save' ? 'frees about ' + h1(r.hoursFreed) + ' line hours a day' : 'adds about ' + Math.round(r.extraUnits).toLocaleString('en-CA') + ' good units a day') + ': roughly <b class="ox-money">' + money(r.value) + ' a year</b> over ' + S.val.days + ' days' + (S.val.mode === 'save' ? ', if you actually cut overtime, a shift or running costs' : '') + '.</p>';
    return '<div class="ox-kpis"><div class="big"><span>OEE</span><b>' + pct(r.O) + '</b><small>' + lvl + '</small></div><div><span>Availability</span><b>' + pct(r.A) + '</b></div><div><span>Performance</span><b>' + pct(r.P) + '</b></div><div><span>Quality</span><b>' + pct(r.Q) + '</b></div></div>' +
      (r.Praw > 1.0005 ? '<p class="ox-err">Total units are more than the ideal rate allows in the run time (' + pct(r.Praw) + '). Check the ideal rate; we used 100% performance.</p>' : '') +
      bar + (r.top[1] > 0.0005 ? '<p><b>Biggest loss: ' + r.top[0].toLowerCase() + '</b> (' + h1(r.top[1]) + ' h a day, which lowers ' + r.top[2] + '). Start your waste walk and 5-Why there.</p>' : '<p>No losses recorded for this day.</p>') + v;
  }

  function vWaste() {
    var h = '<h2>Waste walk: the eight wastes</h2><p class="muted">Walk each area for 20 minutes with a colleague. For each waste, score what you see: <b>0</b> none, <b>1</b> some, <b>2</b> often, <b>3</b> every day. Write one example you saw. <a href="post/how-to-use-lean-methodology-to-eliminate-waste-and-streamline-operations">The eight wastes explained</a>.</p>' +
      '<div class="ox-areas"><span class="lb">Areas you walked:</span>';
    S.areas.forEach(function (a, i) { h += '<span class="ox-area" data-c="' + a.id + '"><input data-act="aname" value="' + esc(a.name) + '" maxlength="40" aria-label="Area ' + (i + 1) + ' name" placeholder="Area ' + (i + 1) + '">' + (S.areas.length > 1 ? '<button type="button" class="tk-x" data-act="adel" aria-label="Remove area ' + esc(aname(a, i)) + '">×</button>' : '') + '</span>'; });
    h += (S.areas.length < 4 ? '<button type="button" class="ox-addbtn sm" data-act="aadd">+ Area</button>' : '') + '</div>';
    h += '<p class="tk-swipe">Swipe sideways to see every area.</p><div class="ox-wwrap"><table class="ox-wt"><thead><tr><th scope="col">Waste and what to look for</th>' + S.areas.map(function (a, i) { return '<th scope="col" id="oxa' + a.id + '">' + esc(aname(a, i)) + '</th>'; }).join('') + '<th scope="col">Total</th><th scope="col">Example you saw</th></tr></thead><tbody>';
    WASTES.forEach(function (w) {
      h += '<tr data-c="' + w[0] + '"><th scope="row"><b>' + w[1] + '</b><small>' + esc(w[2]) + '. Office: ' + esc(w[3].charAt(0).toLowerCase() + w[3].slice(1)) + '.</small></th>';
      S.areas.forEach(function (a, i) {
        var v = wv(w[0], a.id);
        h += '<td class="ox-c l' + v + '"><select data-act="ws" data-a="' + a.id + '" aria-label="' + esc(w[1] + ', ' + aname(a, i)) + '"><option value=""' + (v < 0 ? ' selected' : '') + '>–</option>' + LEVEL.map(function (L, n) { return '<option value="' + n + '"' + (v === n ? ' selected' : '') + '>' + n + ' ' + L + '</option>'; }).join('') + '</select></td>';
      });
      h += '<td class="num" id="oxwt' + w[0] + '">' + wTotal(w[0]) + '</td><td><input data-act="wnote" maxlength="160" value="' + esc(S.wnote[w[0]] || '') + '" aria-label="Example of ' + w[1].toLowerCase() + '"></td></tr>';
    });
    h += '</tbody><tfoot><tr><th scope="row">Area total</th>' + S.areas.map(function (a) { return '<td class="num" id="oxat' + a.id + '">' + aTotal(a.id) + '</td>'; }).join('') + '<td></td><td></td></tr></tfoot></table></div>' +
      '<div class="ox-top" id="ox-wtop">' + wasteTop() + '</div>';
    return h;
  }
  function wasteTop() {
    var t = topWastes();
    if (!t.length) return '<h3>Your top wastes</h3><p class="tk-empty">Score at least one waste to see your top three.</p>';
    var hs = hotSpots();
    return '<h3>Your top wastes</h3><ol>' + t.map(function (x) { return '<li><b>' + x.w[1] + '</b> (score ' + x.t + ')<span>First countermeasure: ' + esc(x.w[4]) + '</span></li>'; }).join('') + '</ol>' +
      (hs.length ? '<p class="muted" style="font-size:13.5px"><b>Every day:</b> ' + esc(hs.join('; ')) + '.</p>' : '');
  }

  function vWhy() {
    var h = '<h2>5-Why: find a cause you can fix</h2><p class="muted">Take one problem at a time (up to three). Describe it with facts, then ask "why?" until the answer is a cause you can act on. It usually takes three to five whys. Look for a process cause, not a person to blame.</p>';
    var sg = suggestions();
    if (S.probs.length < 3) {
      h += '<div class="ox-sug"><span class="lb">' + (sg.length ? 'Start from what you found:' : 'Add a problem:') + '</span>' + sg.map(function (t, i) { return '<button type="button" data-act="padd" data-sug="' + i + '">' + esc(t) + '</button>'; }).join('') + '<button type="button" data-act="padd" data-sug="own">+ My own problem</button></div>';
    }
    if (!S.probs.length) return h + '<p class="tk-empty">No problems yet. Pick one above.</p>';
    S.probs.forEach(function (p, i) {
      var rc = rootCause(p);
      h += '<section class="ox-prob" data-c="' + p.id + '" aria-labelledby="oxp' + p.id + '"><div class="ox-lh"><h3 id="oxp' + p.id + '">Problem ' + (i + 1) + '</h3><button type="button" class="tk-x" data-act="pdel" aria-label="Remove problem ' + (i + 1) + '">×</button></div>' +
        '<div class="tk-field"><label for="oxt' + p.id + '">Problem statement <span class="hint">what happens, with a number</span></label><input id="oxt' + p.id + '" data-act="ptxt" data-k="title" maxlength="160" value="' + esc(p.title) + '" placeholder="e.g. Line 2 stops about 40 minutes a day waiting for material"></div>' +
        '<div class="tk-grid2"><div class="tk-field"><label for="oxw' + p.id + '">Where and when</label><input id="oxw' + p.id + '" data-act="ptxt" data-k="where" maxlength="120" value="' + esc(p.where) + '" placeholder="e.g. Day shift, after the first changeover"></div>' +
        '<div class="tk-field"><label for="oxi' + p.id + '">Impact</label><input id="oxi' + p.id + '" data-act="ptxt" data-k="impact" maxlength="120" value="' + esc(p.impact) + '" placeholder="e.g. 3 hours a week, late orders"></div></div><ol class="ox-whys">';
      p.whys.forEach(function (w, n) {
        var show = n === 0 || p.whys[n - 1].trim() || w.trim();
        h += '<li' + (show ? '' : ' hidden') + '><label for="oxy' + n + p.id + '">Why ' + (n + 1) + '?</label><input id="oxy' + n + p.id + '" data-act="why" data-k="' + n + '" maxlength="200" value="' + esc(w) + '" placeholder="' + (n === 0 ? 'Why does the problem happen?' : 'Why is that?') + '"></li>';
      });
      h += '</ol><div class="ox-rc" id="oxrc' + p.id + '">' + rcHtml(p) + '</div>' +
        '<div class="ox-check"><span>If you fix this root cause, would the problem stop, or at least come back much less often?</span><span class="tk-ot" role="group" aria-label="Would fixing the root cause stop the problem?"><button type="button" class="o" data-act="fix" data-v="y" aria-pressed="' + (p.fix === 'y') + '">Yes</button><button type="button" class="t" data-act="fix" data-v="n" aria-pressed="' + (p.fix === 'n') + '">No</button></span></div>' +
        (p.fix === 'n' ? '<p class="ox-err">Then keep asking why, or check whether there is more than one cause.</p>' : '') +
        '<h4 class="ox-h4">Countermeasure</h4><div class="ox-lg">' +
        '<div class="tk-field ox-wide"><label for="oxa' + p.id + '">Action</label><input id="oxa' + p.id + '" data-act="ptxt" data-k="action" maxlength="200" value="' + esc(p.action) + '" placeholder="What will change in the process"></div>' +
        '<div class="tk-field"><label for="oxo' + p.id + '">Owner</label><input id="oxo' + p.id + '" data-act="ptxt" data-k="owner" maxlength="80" value="' + esc(p.owner) + '" placeholder="Name and role"></div>' +
        '<div class="tk-field"><label for="oxd' + p.id + '">Due</label><input id="oxd' + p.id + '" data-act="ptxt" data-k="due" maxlength="40" value="' + esc(p.due) + '" placeholder="e.g. 15 February"></div>' +
        '<div class="tk-field ox-wide"><label for="oxm' + p.id + '">How we will know it worked</label><input id="oxm' + p.id + '" data-act="ptxt" data-k="measure" maxlength="160" value="' + esc(p.measure) + '" placeholder="e.g. Downtime waiting for material, minutes a day"></div></div></section>';
    });
    return h;
  }
  function rcHtml(p) { var rc = rootCause(p); return rc ? '<b>Root cause (why ' + rc.n + '):</b> ' + esc(rc.t) + (rc.n < 3 ? '<span class="muted"> Two whys are often too few; try asking again.</span>' : '') : '<span class="muted">The last answer becomes the root cause.</span>'; }

  function vPlan() {
    if (!hasReport()) return '<h2>Improvement plan</h2><p class="tk-empty">Use at least one tool first: OEE for a line, a waste walk score, or a 5-Why with a root cause.</p>';
    var b = S.biz, gl = goodLines(), tw = topWastes(), ac = actions();
    var h = '<h2>Your operations improvement plan</h2><p class="muted">Everything you found on one page. Go back to any step to change it; it is saved in this browser.</p>' +
      '<div class="tk-sop"><div class="sop-head"><div><div class="ttl">Operations Improvement Plan</div><div class="co">' + esc(b.name || 'Your business') + (b.industry ? ' · ' + esc(b.industry) : '') + ' · ' + new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long' }) + '</div></div><img src="assets/img/chmltech-logo.png" alt="Chmltech"></div><div class="ox-pb">';
    h += '<div class="sop-sec"><h3>OEE</h3>' + (gl.length ? '<p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><thead><tr><th scope="col">Line</th><th scope="col">OEE</th><th scope="col">A · P · Q</th><th scope="col">Biggest loss</th><th scope="col">At target</th></tr></thead><tbody>' + gl.map(function (x) {
      var r = x.r; return '<tr><th scope="row">' + esc(lname(x.l, x.i)) + '</th><td><b>' + pct(r.O) + '</b></td><td>' + pct(r.A) + ' · ' + pct(r.P) + ' · ' + pct(r.Q) + '</td><td>' + (r.top[1] > 0.0005 ? r.top[0] + ', ' + h1(r.top[1]) + ' h/day' : 'None') + '</td><td>' + (r.O <= 0 ? 'Fix quality first' : r.gain <= 0.0005 ? 'At target' : pct(r.tgt) + (r.need ? '' : ': ' + money(r.value) + '/yr')) + '</td></tr>';
    }).join('') + '</tbody></table></div>' + (gl.length > 1 && gl.every(function (x) { return !x.r.need; }) ? '<p class="ox-sum">All lines at target: about <b>' + money(gl.reduce(function (s, x) { return s + x.r.value; }, 0)) + ' a year</b>.</p>' : '') : '<p class="tk-empty">Not used.</p>') + '</div>';
    h += '<div class="sop-sec"><h3>Top wastes</h3>' + (tw.length ? '<ol class="ox-ol">' + tw.map(function (x) { return '<li><b>' + x.w[1] + '</b> (' + x.t + ')' + (S.wnote[x.w[0]] ? ': ' + esc(S.wnote[x.w[0]]) : '') + '<span>' + esc(x.w[4]) + '</span></li>'; }).join('') + '</ol>' : '<p class="tk-empty">Not used.</p>') + '</div>';
    h += '<div class="sop-sec ox-span"><h3>Root causes and actions</h3>' + (ac.length ? '<p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><thead><tr><th scope="col">Problem</th><th scope="col">Root cause</th><th scope="col">Action</th><th scope="col">Owner</th><th scope="col">Due</th><th scope="col">Measure</th></tr></thead><tbody>' + ac.map(function (p) {
      var rc = rootCause(p); return '<tr><th scope="row">' + esc(p.title || '(no statement)') + '</th><td>' + (rc ? esc(rc.t) : '<span class="muted">not found yet</span>') + (p.fix === 'n' ? ' <span class="tk-tag tag-t">CHECK</span>' : '') + '</td><td>' + esc(p.action || 'to be set') + '</td><td>' + esc(p.owner || 'to be set') + '</td><td>' + esc(p.due || 'to be set') + '</td><td>' + esc(p.measure || 'to be set') + '</td></tr>';
    }).join('') + '</tbody></table></div>' : '<p class="tk-empty">No 5-Why problems yet. Add one in step 4 to turn findings into actions.</p>') + '</div>';
    h += '<div class="sop-sec ox-span"><h3>The next 90 days</h3><ol class="ox-90"><li><b>Days 1–30, fix:</b> start the actions above. Hold a 10-minute daily huddle at a board that shows yesterday\'s OEE or waste count.</li><li><b>Days 31–60, hold the gain:</b> write the new way as standard work, run 5S where motion or searching scored high, and train the team.</li><li><b>Days 61–90, check:</b> measure OEE again for the same day type, repeat the waste walk, and pick the next problem.</li></ol></div>';
    return h + '</div><div class="sop-foot"><span>Made with the Chmltech Operations Excellence Toolkit · chmltech.com/operations-excellence-toolkit</span><span>Review at day 90</span></div></div>';
  }

  /* ---------- Events ---------- */
  function go(n) {
    S.done[S.step] = true; S.step = Math.max(0, Math.min(STEPS.length - 1, n)); render();
    var top = document.getElementById('toolkit'); if (top && top.scrollIntoView) top.scrollIntoView({ behavior: 'smooth', block: 'start' });
    var h = $('#ox-pane h2'); if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
    announce('Step ' + (S.step + 1) + ' of ' + STEPS.length + ': ' + STEPS[S.step]);
  }
  function rowKey(el) { var r = el.closest('[data-c]'); return r ? r.getAttribute('data-c') : null; }
  function byKey(arr, k) { for (var i = 0; i < arr.length; i++) if (arr[i].id === k) return arr[i]; return null; }
  function hasData() { return !!(S.biz.name || goodLines().length || scored() || S.probs.length || S.lines.some(filled)); }
  var armT = {};
  function arm(btn, label, armed) {
    if (btn.getAttribute('data-sure') === '1') { clearTimeout(armT[btn.id]); btn.textContent = label; btn.removeAttribute('data-sure'); return true; }
    btn.textContent = armed; btn.setAttribute('data-sure', '1');
    armT[btn.id] = setTimeout(function () { btn.textContent = label; btn.removeAttribute('data-sure'); }, 4000);
    return false;
  }
  function refreshLine(k) { var i = -1; S.lines.forEach(function (l, n) { if (l.id === k) i = n; }); var el = document.getElementById('oxr' + k); if (el && i > -1) el.innerHTML = resHtml(S.lines[i], i); }
  function refreshAllLines() { S.lines.forEach(function (l) { refreshLine(l.id); }); }
  function refreshWaste(w, a) {
    var t = document.getElementById('oxwt' + w); if (t) t.textContent = wTotal(w);
    var at = document.getElementById('oxat' + a); if (at) at.textContent = aTotal(a);
    var tp = document.getElementById('ox-wtop'); if (tp) tp.innerHTML = wasteTop();
  }
  root.addEventListener('click', function (e) {
    var t = e.target.closest('button'); if (!t) return;
    var a = t.getAttribute('data-act'), k = rowKey(t);
    if (t.hasAttribute('data-go')) return go(+t.getAttribute('data-go'));
    if (t.id === 'ox-next') return go(S.step + 1);
    if (t.id === 'ox-back') return go(S.step - 1);
    if (t.id === 'ox-example') { if (!hasData() || arm(t, 'Try it with an example', 'Click again to replace your answers')) { S = example(); render(); announce('Example loaded'); } return; }
    if (t.id === 'ox-reset') { if (arm(t, 'Start over', 'Click again to clear everything')) { S = blank(); render(); announce('All answers cleared'); } return; }
    if (a === 'ladd' && S.lines.length < 3) { var nl = newLine(); S.lines.push(nl); render(); var f = document.getElementById('oxname' + nl.id); if (f) f.focus(); announce('Line added'); }
    else if (a === 'ldel' && k) { S.lines = S.lines.filter(function (l) { return l.id !== k; }); if (!S.lines.length) S.lines = [newLine()]; render(); var ab = $('[data-act="ladd"]') || $('#ox-mode'); if (ab) ab.focus(); announce('Line removed'); }
    else if (a === 'aadd' && S.areas.length < 4) { var na = { id: nid('a'), name: '' }; S.areas.push(na); render(); var ai = $('[data-c="' + na.id + '"] input'); if (ai) ai.focus(); announce('Area added'); }
    else if (a === 'adel' && k) { S.areas = S.areas.filter(function (x) { return x.id !== k; }); Object.keys(S.waste).forEach(function (wk) { if (wk.split('|')[1] === k) delete S.waste[wk]; }); render(); var fa = $('.ox-area input'); if (fa) fa.focus(); announce('Area removed'); }
    else if (a === 'padd' && S.probs.length < 3) {
      var sv = t.getAttribute('data-sug'), sg = suggestions(), p = newProb();
      if (sv !== 'own' && sg[+sv]) p.title = sg[+sv];
      S.probs.push(p); render(); var pi = document.getElementById(p.title ? 'oxy0' + p.id : 'oxt' + p.id); if (pi) pi.focus(); announce('Problem ' + S.probs.length + ' added');
    }
    else if (a === 'pdel' && k) { S.probs = S.probs.filter(function (p) { return p.id !== k; }); render(); var fb = $('[data-act="padd"]') || $('#ox-pane h2'); if (fb) fb.focus(); announce('Problem removed'); }
    else if (a === 'fix' && k) { var pp = byKey(S.probs, k); if (pp) { var v = t.getAttribute('data-v'); pp.fix = pp.fix === v ? '' : v; render(); } }
  });
  function setNum(t, l, f) {
    var raw = t.value, v = num(raw, LIM[f][0], LIM[f][1]);
    if (raw !== '' && v === '') { t.value = l[f]; announce('That number is out of range; kept ' + (l[f] === '' ? 'blank' : l[f]) + '.'); return; }
    l[f] = v;
  }
  root.addEventListener('change', function (e) {
    var t = e.target, a = t.getAttribute('data-act'), k = rowKey(t);
    if (t.hasAttribute('data-b')) { var f = t.getAttribute('data-b'); S.biz[f] = f === 'name' ? t.value.slice(0, 120) : t.value; save(); return; }
    if (t.hasAttribute('data-v')) {
      var vf = t.getAttribute('data-v'), note = document.getElementById('ox-valnote');
      if (vf === 'mode') { S.val.mode = t.value === 'save' ? 'save' : 'sell'; render(); return; }
      if (vf === 'days') { var d = num(t.value, 1, 366); if (d !== '') d = Math.round(d); if (d === '') { t.value = S.val.days; if (note) { note.textContent = 'Production days must be 1 to 366; kept ' + S.val.days + '.'; note.hidden = false; } } else { S.val.days = d; if (note) note.hidden = true; } }
      if (vf === 'target') { var tg = num(t.value, 1, 99); if (t.value !== '' && tg === '') { t.value = S.val.target; if (note) { note.textContent = 'Target OEE must be 1 to 99%.'; note.hidden = false; } } else { S.val.target = tg; if (note) note.hidden = true; } }
      save(); refreshAllLines(); return;
    }
    if (t.hasAttribute('data-f') && k) {
      var l = byKey(S.lines, k), ff = t.getAttribute('data-f'); if (!l) return;
      if (ff === 'name') { l.name = t.value.slice(0, 60); var hh = document.getElementById('oxh' + k); if (hh) hh.textContent = lname(l, S.lines.indexOf(l)); var lx = root.querySelector('[data-c="' + k + '"] [data-act="ldel"]'); if (lx) lx.setAttribute('aria-label', 'Remove ' + lname(l, S.lines.indexOf(l))); }
      else setNum(t, l, ff);
      save(); refreshLine(k); var rr = oee(l); if (rr && !rr.err) announce(lname(l, S.lines.indexOf(l)) + ': OEE ' + pct(rr.O)); else if (rr && rr.err) announce(rr.err); return;
    }
    if (a === 'ws') {
      var ar = t.getAttribute('data-a'), key = k + '|' + ar;
      if (t.value === '') delete S.waste[key]; else S.waste[key] = Math.max(0, Math.min(3, parseInt(t.value, 10) || 0));
      var td = t.closest('td'); if (td) td.className = 'ox-c l' + wv(k, ar);
      save(); refreshWaste(k, ar); var tw = topWastes(); announce(tw.length ? 'Top waste: ' + tw[0].w[1] + ', score ' + tw[0].t : 'No waste scored above 0'); return;
    }
    if (a === 'aname' && k) { var ao = byKey(S.areas, k); if (ao) { ao.name = t.value.slice(0, 40); save(); var th = document.getElementById('oxa' + k); if (th) th.textContent = aname(ao, S.areas.indexOf(ao)); var ax = t.parentNode.querySelector('[data-act="adel"]'); if (ax) ax.setAttribute('aria-label', 'Remove area ' + aname(ao, S.areas.indexOf(ao))); WASTES.forEach(function (w) { var sel = root.querySelector('tr[data-c="' + w[0] + '"] select[data-a="' + k + '"]'); if (sel) sel.setAttribute('aria-label', w[1] + ', ' + aname(ao, S.areas.indexOf(ao))); }); var tp = document.getElementById('ox-wtop'); if (tp) tp.innerHTML = wasteTop(); } return; }
  });
  root.addEventListener('input', function (e) {
    var t = e.target, a = t.getAttribute('data-act'), k = rowKey(t);
    if (t.getAttribute('data-b') === 'name') { S.biz.name = t.value.slice(0, 120); save(); return; }
    if (a === 'wnote' && k) { S.wnote[k] = t.value.slice(0, 160); save(); return; }
    var p = k ? byKey(S.probs, k) : null; if (!p) return;
    if (a === 'ptxt') { var f = t.getAttribute('data-k'); if (has(p, f) && f !== 'whys' && f !== 'id' && f !== 'fix') { p[f] = t.value.slice(0, { title: 160, where: 120, impact: 120, action: 200, owner: 80, due: 40, measure: 160 }[f] || 120); save(); } return; }
    if (a === 'why') {
      var n = parseInt(t.getAttribute('data-k'), 10); if (!(n >= 0 && n <= 4)) return;
      p.whys[n] = t.value.slice(0, 200); save();
      var lis = root.querySelectorAll('[data-c="' + k + '"] .ox-whys li');
      for (var i = 0; i < lis.length; i++) lis[i].hidden = !(i === 0 || p.whys[i - 1].trim() || p.whys[i].trim());
      var rc = document.getElementById('oxrc' + k); if (rc) rc.innerHTML = rcHtml(p);
    }
  });
  root.addEventListener('keydown', function (e) {
    if (e.key !== 'Enter') return;
    var t = e.target; if (t.getAttribute('data-act') === 'why') { e.preventDefault(); var n = parseInt(t.getAttribute('data-k'), 10), nx = t.closest('.ox-whys').querySelectorAll('input')[n + 1]; if (nx && !nx.closest('li').hidden) nx.focus(); }
  });

  /* ---------- Example (fictional) ---------- */
  function example() {
    var x = blank();
    x.biz = { name: 'Coastline Windows & Doors (example)', industry: 'Manufacturing', size: '10–49' };
    x.lines = [
      { id: 'lx1', name: 'Insulated glass line', plan: 7.5, down: 1.6, rate: 40, total: 205, rej: 9, margin: 22, hcost: 210 },
      { id: 'lx2', name: 'Vinyl frame welder', plan: 7.5, down: 0.6, rate: 12, total: 70, rej: 2, margin: 35, hcost: 160 }
    ];
    x.val = { mode: 'sell', days: 240, target: '' };
    var sc = { d: [2, 1, 2], o: [1, 0, 1], w: [3, 2, 2], n: [1, 1, 2], t: [2, 3, 0], i: [2, 3, 1], m: [3, 2, 1], e: [1, 0, 3] };
    Object.keys(sc).forEach(function (w) { sc[w].forEach(function (v, i) { x.waste[w + '|' + x.areas[i].id] = v; }); });
    x.wnote = { w: 'Glass line waits for cut glass most mornings', i: 'Three weeks of hardware on the floor', m: 'Hunting for hardware kits at the welder', e: 'Orders keyed into the quote tool and again into the ERP' };
    x.probs = [
      { id: 'px1', title: 'Insulated glass line stops about 40 minutes a day waiting for cut glass', where: 'Day shift, mostly before 10 a.m.', impact: 'About 3 hours a week; late orders on Fridays',
        whys: ['The line runs out of cut glass.', 'Cutting runs large batches by glass thickness, not in the line\'s order.', 'The cutting schedule is set once a day from the order list.', 'No one owns matching cutting to the glass line\'s sequence.', ''],
        fix: 'y', action: 'Cut in the glass line\'s order in 2-hour batches; keep a 1-hour buffer rack with kanban cards', owner: 'Production lead', due: '15 February', measure: 'Minutes a day waiting for glass; glass line OEE' },
      { id: 'px2', title: 'Welder operators search for hardware kits several times a shift', where: 'Frame welding, both shifts', impact: 'About 25 minutes a shift',
        whys: ['Kits are not complete when the job starts.', 'Hardware is picked from three places.', 'There is no point-of-use storage and the bins are not labelled.', '', ''],
        fix: 'y', action: '5S the hardware area; point-of-use bins with min/max labels at the welder', owner: 'Shift supervisor', due: '31 January', measure: 'Minutes searching per shift, sampled over 5 days' }
    ];
    x.step = 1; x.done = { 0: true };
    return x;
  }

  /* ---------- Emailed report (main.js sends the form to the report worker with report_kind=opsex) ---------- */
  function reportSecs() {
    var secs = [], n = 1, gl = goodLines(), tw = topWastes(), ac = actions();
    secs.push([(n++) + '. OEE results', gl.length ? gl.map(function (x, i) {
      var r = x.r, l = x.l;
      return (i + 1) + '. ' + lname(l, x.i) + '\n   OEE ' + pct(r.O) + ' (availability ' + pct(r.A) + ', performance ' + pct(r.P) + ', quality ' + pct(r.Q) + ')' +
        '\n   Planned ' + h1(l.plan) + ' h a day: good output ' + h1(r.tGood) + ' h, downtime ' + h1(l.down) + ' h, speed loss ' + h1(r.tSpeed) + ' h, quality loss ' + h1(r.tQual) + ' h' +
        '\n   ' + (r.top[1] > 0.0005 ? 'Biggest loss: ' + r.top[0].toLowerCase() + ' (' + h1(r.top[1]) + ' h a day)' : 'No losses recorded for this day.') +
        '\n   ' + (r.O <= 0 ? 'No good output yet: fix the quality loss first.' : r.gain <= 0.0005 ? 'Already at or above the target OEE of ' + pct(r.tgt) + '.' : 'At a target OEE of ' + pct(r.tgt) + ': ' + (S.val.mode === 'save' ? 'about ' + h1(r.hoursFreed) + ' line hours freed a day' : 'about ' + Math.round(r.extraUnits).toLocaleString('en-CA') + ' more good units a day') + (r.need ? '' : ', roughly ' + money(r.value) + ' a year over ' + S.val.days + ' days') + '.');
    }).join('\n\n') + (gl.length > 1 && gl.every(function (x) { return !x.r.need; }) ? '\n\nAll lines at target: about ' + money(gl.reduce(function (s, x) { return s + x.r.value; }, 0)) + ' a year. An estimate from the numbers you entered, not a forecast.' : '') : 'Not used.']);
    var areaTxt = S.areas.map(function (a, i) { return aname(a, i) + ' ' + aTotal(a.id); }).join(', ');
    secs.push([(n++) + '. Waste walk', topWastes().length ? 'Areas walked (total score): ' + areaTxt + '.\n' + (tw.length ? tw.map(function (x) { return '- ' + x.w[1] + ' (score ' + x.t + ')' + (S.wnote[x.w[0]] ? ': ' + S.wnote[x.w[0]] : '') + '. First countermeasure: ' + x.w[4]; }).join('\n') : '- No waste scored above 0.') +
      (hotSpots().length ? '\nScored "every day": ' + hotSpots().join('; ') + '.' : '') : 'Not used.']);
    secs.push([(n++) + '. Root causes and actions', ac.length ? ac.map(function (p, i) {
      var rc = rootCause(p);
      return (i + 1) + '. ' + (p.title || '(no problem statement)') + (p.where || p.impact ? '\n   ' + [p.where, p.impact].filter(Boolean).join(' | ') : '') +
        '\n   Whys:\n' + p.whys.map(function (w, j) { return w.trim() ? '     - Why ' + (j + 1) + ': ' + w.trim() : ''; }).filter(Boolean).join('\n') +
        '\n   Root cause: ' + (rc ? rc.t : 'not found yet') + (p.fix === 'n' ? ' (fixing it may not stop the problem: keep asking why)' : '') +
        '\n   Action: ' + (p.action || 'to be set') + '\n   Owner: ' + (p.owner || 'to be set') + '   Due: ' + (p.due || 'to be set') + '\n   Measure: ' + (p.measure || 'to be set');
    }).join('\n\n') : 'No 5-Why problems yet.']);
    secs.push([(n++) + '. The next 90 days', '- Days 1 to 30, fix: start the actions above and hold a 10-minute daily huddle at a board showing yesterday\'s OEE or waste count.\n- Days 31 to 60, hold the gain: write the new way as standard work, run 5S where motion or searching scored high, and train the team.\n- Days 61 to 90, check: measure OEE again for the same day type, repeat the waste walk, and pick the next problem.']);
    secs.push([(n++) + '. Further reading', ['- What OEE really measures ' + SITE + 'post/what-oee-really-measures', '- What OEE losses cost ' + SITE + 'post/what-oee-losses-cost',
      '- Does the OEE project pay back? ' + SITE + 'post/oee-project-payback', '- Lean: the eight wastes and a value stream map ' + SITE + 'post/how-to-use-lean-methodology-to-eliminate-waste-and-streamline-operations',
      '- How to run a kaizen event ' + SITE + 'post/perform-kaizen-event', '- Find funding for improvement projects ' + SITE + 'funding'].join('\n')]);
    secs.push([(n++) + '. Important', 'This is a planning aid based on your answers. OEE values and dollar figures are estimates from the numbers you entered. It is not engineering, safety or financial advice.']);
    return secs;
  }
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
      var who = String((document.getElementById('ox-rname') || {}).value || '').trim(), co = String((document.getElementById('ox-rco') || {}).value || '').trim();
      var date = new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' });
      function col(c) { doc.setTextColor(c[0], c[1], c[2]); }
      function head() { if (logo) doc.addImage(logo.d, 'PNG', M, 9, 12 * logo.r, 12, 'chmllogo', 'FAST'); doc.setFont('helvetica', 'normal'); doc.setFontSize(8.5); col(MUT);
        doc.text('Operations Excellence Toolkit  |  Operations Improvement Plan', W - M, 15, { align: 'right' }); doc.text(date, W - M, 19, { align: 'right' });
        doc.setDrawColor(NAVY[0], NAVY[1], NAVY[2]); doc.setLineWidth(0.6); doc.line(M, 24, W - M, 24); y = 32; }
      function room(h) { if (y + h > 274) { doc.addPage(); head(); } }
      function para(t, o) { o = o || {}; var size = o.size || 9.6, lh = size * 0.47, x = M + (o.ind || 0), w = CW - (o.ind || 0);
        doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal'); var lines = doc.splitTextToSize(pdfTxt(t), w - (o.hang || 0));
        room(lh * lines.length + 1); doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal');
        lines.forEach(function (ln, i) { col(o.color || [40, 48, 62]); doc.text(ln, x + (i && o.hang ? o.hang : 0), y); y += lh; }); }
      head();
      doc.setFillColor(NAVY[0], NAVY[1], NAVY[2]); doc.rect(M, y - 4, CW, 30, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(21); doc.setTextColor(255, 255, 255); doc.text('Your Operations Improvement Plan', M + 7, y + 7);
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
          if (/^\d+\. /.test(t)) { room(40); y += 1; para(t, { bold: true, color: NAVY, size: 10.2, hang: 4 }); return; }
          if (/^\s+Whys:/.test(ln)) { para(t.trim(), { ind: 5, bold: true }); return; }
          if (/^\s+- /.test(ln)) { para('•  ' + t.trim().slice(2), { ind: 8, hang: 4, size: 9.2 }); return; }
          if (/^- /.test(t)) { var uu = /(https?:\/\/\S+)$/.exec(t); para('•  ' + (uu ? t.slice(2, uu.index).replace(/\s+$/, '') : t.slice(2)), { ind: 2, hang: 4 });
            if (uu) { room(6); doc.setFontSize(9); doc.setFont('helvetica', 'bold'); doc.setTextColor(BLUE[0], BLUE[1], BLUE[2]); doc.textWithLink(uu[1].replace('https://', ''), M + 6, y, { url: uu[1] }); y += 4.5; } return; }
          para(t.trim(), { ind: /^\s{3}/.test(ln) ? 5 : 0 });
        });
        y += 2;
      });
      room(30); y += 4; doc.setFillColor(232, 238, 247); doc.rect(M, y, CW, 20, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(11); col(NAVY); doc.text('Turn the findings into results', M + 6, y + 8);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(9.5); doc.text('Free 30-minute operations review:  www.chmltech.com/book   |   info@chmltech.com', M + 6, y + 14.5);
      doc.link(M, y, CW, 20, { url: SITE + 'book' });
      var np = doc.getNumberOfPages();
      for (var i = 1; i <= np; i++) { doc.setPage(i); doc.setDrawColor(LINE[0], LINE[1], LINE[2]); doc.setLineWidth(0.3); doc.line(M, 283, W - M, 283); doc.setFont('helvetica', 'normal'); doc.setFontSize(8); col(MUT);
        doc.text('Chmltech Ltd.  |  Vancouver, BC  |  www.chmltech.com', M, 288); doc.text('Page ' + i + ' of ' + np, W - M, 288, { align: 'right' }); }
      doc.setProperties({ title: 'Your Operations Improvement Plan — Chmltech', author: 'Chmltech Ltd.', subject: 'Operations Excellence Toolkit report' });
      var slug = (S.biz.name || co || 'Report').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^A-Za-z0-9]+/g, '_').replace(/^_|_$/g, '').slice(0, 40) || 'Report';
      return { doc: doc, file: 'Chmltech_Operations_Improvement_Plan_' + slug + '.pdf' };
    });
  }
  window.ChmlReportText = function () { return hasReport() ? (S.biz.name ? 'Business: ' + S.biz.name + '\n' : '') + (S.biz.size ? 'Employees: ' + S.biz.size + '\n' : '') + 'Value basis: ' + (S.val.mode === 'save' ? 'line hours freed' : 'extra good units sold') + ', ' + S.val.days + ' production days a year\n\n' + reportSecs().map(function (x) { return x[0] + '\n' + x[1]; }).join('\n\n') : ''; };
  window.ChmlReportIndustry = function () { return S.biz.industry || ''; };
  window.ChmlReportPdf = function () { return makePdf().then(function (o) { return { blob: o.doc.output('blob'), file: o.file }; }); };
  if (/[?&]oxtest=1/.test(location.search)) window.ChmlOXTest = { pdf: makePdf, text: window.ChmlReportText, oee: oee, state: function () { return S; } };

  render();
})();
