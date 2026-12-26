/* Chmltech Strategic Planning & Execution Toolkit — V2 (draft for review; red-team fixes)
   Steps: 0 Start here (business, period, up to three strategy priorities; can bring them in from the Business Strategy Toolkit)
          1 OKRs (up to 3 objectives, each tagged to a Balanced Scorecard perspective, each with up to 3 key results; quality and balance checks)
          2 KPI tree (a top outcome broken into drivers two levels down; adds or multiplies; effect of each driver; biggest lever)
          3 90-day plan (up to 8 initiatives linked to key results on a 13-week grid; status; risks)
          4 Review rhythm (weekly check-in, monthly KPI review, quarterly OKR review; quarterly scorecard 0 to 1.0)
          5 Execution plan (one page; emailed report)
   Answers stay in this browser (localStorage, if allowed). The emailed report uses report_kind=execplan. */
(function () {
  'use strict';
  var root = document.getElementById('pe');
  if (!root) return;
  var KEY = 'chm_execplan_toolkit_v1', BSKEY = 'chm_bs_toolkit_v1';
  var SITE = 'https://www.chmltech.com/';
  var STEPS = ['Start here', 'OKRs', 'KPI tree', '90-day plan', 'Review rhythm', 'Execution plan'];
  var INDS = ['Manufacturing', 'Distribution and wholesale', 'Construction and trades', 'Retail and e-commerce', 'Food and beverage', 'Professional services', 'Technology', 'Health care', 'Other'];
  var SIZES = ['1–9', '10–49', '50–99', '100–499'];
  var BSC = [['fin', 'Financial'], ['cus', 'Customer'], ['int', 'Internal process'], ['lrn', 'Learning and growth']];
  var BSCN = { fin: 'Financial', cus: 'Customer', int: 'Internal process', lrn: 'Learning and growth' };
  var BSCQ = { fin: 'How do we look to owners and lenders?', cus: 'How do customers see us?', int: 'What must we do well?', lrn: 'How do our people and systems keep improving?' };
  var UNITS = ['$', '#', '%', 'days'];
  var UNITN = { '$': '$ dollars', '#': '# number', '%': '% per cent', days: 'days' };
  var STS = [['ns', 'Not started'], ['ok', 'On track'], ['risk', 'At risk'], ['off', 'Off track'], ['done', 'Done']];
  var STN = { ns: 'Not started', ok: 'On track', risk: 'At risk', off: 'Off track', done: 'Done' };
  var TASKV = ['establish', 'ensure', 'get', 'go', 'finalize', 'launch', 'implement', 'build', 'create', 'hold', 'complete', 'start', 'finish', 'install', 'hire', 'run', 'develop', 'write', 'set', 'roll', 'introduce', 'deploy', 'train', 'update', 'review', 'meet', 'organize', 'attend', 'buy', 'purchase', 'migrate', 'publish', 'send', 'call', 'research', 'plan', 'prepare', 'draft', 'design', 'test', 'pilot', 'define', 'document', 'select', 'choose', 'evaluate', 'conduct', 'do', 'make', 'add', 'move', 'upgrade'];
  /* key, name, default length (min), default when, default who, agenda items [id, text] */
  var MEETS = [
    ['wk', 'Weekly check-in', 30, 'Monday 8:30', 'Leadership team and initiative owners', [['a', 'Each owner: initiative status in one line (on track, at risk, off track)'], ['b', 'Key results that moved this week'], ['c', 'Stuck items: who helps, and by when'], ['d', 'Top three priorities for next week']]],
    ['mo', 'Monthly KPI review', 90, 'First Tuesday of the month', 'Leadership team and controller', [['a', 'KPI tree: actuals against target for each driver'], ['b', 'Key result progress and confidence (0 to 1.0)'], ['c', 'Financial results and cash'], ['d', 'Decide: add, stop or re-scope initiatives'], ['e', 'Customer and team feedback']]],
    ['qt', 'Quarterly OKR review', 240, 'Last week of the quarter', 'Owner and leadership team', [['a', 'Score every key result from 0 to 1.0'], ['b', 'What we learned: what worked and what did not'], ['c', 'Check the strategy priorities still hold'], ['d', 'Set next quarter\'s objectives and key results'], ['e', 'Reset the 90-day plan and owners']]]
  ];
  var W = 13, MAXN = 1e12;

  var uid = 0;
  function nid() { uid += 1; return 'x' + Date.now().toString(36) + uid; }
  function newKr() { return { id: nid(), metric: '', base: '', tgt: '', unit: '#', owner: '', due: '', act: '', score: '' }; }
  function newObj() { return { id: nid(), text: '', bsc: '', pri: 0, krs: [newKr()] }; }
  function leaf(name, unit, sign, cur, tgt) { return { id: nid(), name: name, unit: unit, sign: sign || 'p', cur: cur === undefined ? '' : cur, tgt: tgt === undefined ? '' : tgt }; }
  function node(name, unit, sign, op, kids, cur, tgt) { var n = leaf(name, unit, sign, cur, tgt); n.op = op; n.kids = kids || []; return n; }
  function tplProfit() {
    return { name: 'Operating profit (EBITDA)', unit: '$', dir: 1, op: 'add', kids: [
      node('Gross profit', '$', 'p', 'mul', [leaf('Active accounts', '#'), leaf('Orders per account per year', '#'), leaf('Average order value', '$'), leaf('Gross margin', '%')]),
      node('Operating expenses', '$', 'n', 'add', [leaf('Warehouse and delivery', '$'), leaf('Sales', '$'), leaf('General and administration', '$')])] };
  }
  function tplRevenue() {
    return { name: 'Revenue', unit: '$', dir: 1, op: 'add', kids: [
      node('Revenue from existing customers', '$', 'p', 'mul', [leaf('Existing customers', '#'), leaf('Revenue per existing customer', '$')]),
      node('Revenue from new customers', '$', 'p', 'mul', [leaf('New customers won', '#'), leaf('First-year revenue per new customer', '$')])] };
  }
  function tplCash() {
    return { name: 'Operating working capital', unit: '$', dir: -1, op: 'add', kids: [
      node('Accounts receivable', '$', 'p', 'mul', [leaf('Receivable days (DSO)', 'days'), leaf('Revenue per day', '$')]),
      node('Inventory', '$', 'p', 'mul', [leaf('Inventory days (DIO)', 'days'), leaf('Cost of goods sold per day', '$')]),
      node('Accounts payable', '$', 'n', 'mul', [leaf('Payable days (DPO)', 'days'), leaf('Cost of goods sold per day', '$')])] };
  }
  function tplBlank() { return { name: '', unit: '$', dir: 1, op: 'add', kids: [node('', '$', 'p', 'val', []), node('', '$', 'p', 'val', [])] }; }
  var TPL = { profit: ['Operating profit', tplProfit], revenue: ['Revenue', tplRevenue], cash: ['Working capital (cash)', tplCash], blank: ['Blank', tplBlank] };
  function blankMeets() { var m = {}; MEETS.forEach(function (x) { var it = {}; x[5].forEach(function (i) { it[i[0]] = true; }); m[x[0]] = { on: true, when: x[3], len: x[2], who: x[4], items: it }; }); return m; }
  function blank() {
    return { step: 0, done: {}, biz: { name: '', industry: '', size: '', period: '' }, pri: ['', '', ''], objs: [newObj()], tree: tplProfit(), inits: [], qstart: '', meets: blankMeets(), risks: [] };
  }
  function str(v, n) { return typeof v === 'string' ? v.replace(/[\r\n\t]+/g, ' ').slice(0, n || 200) : ''; }
  function num(v, lo, hi) { if (v === '' || v == null || typeof v === 'boolean') return ''; v = parseFloat(v); return isFinite(v) && v >= lo && v <= hi ? Math.round(v * 10000) / 10000 : ''; }
  function okDate(v) { if (typeof v !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(v)) return false; var p = v.split('-').map(Number), d = new Date(p[0], p[1] - 1, p[2]); return p[0] >= 2000 && p[0] <= 2100 && d.getFullYear() === p[0] && d.getMonth() === p[1] - 1 && d.getDate() === p[2]; }
  function has(o, k) { return o && typeof o === 'object' && Object.prototype.hasOwnProperty.call(o, k); }
  function isN(v) { return typeof v === 'number' && isFinite(v); }
  function pick(v, list, d) { return typeof v === 'string' && list.indexOf(v) > -1 ? v : d; }
  function normalize(x) {
    var b = blank();
    if (!x || typeof x !== 'object' || Array.isArray(x)) return b;
    try {
      var seen = {};
      var okId = function (id) { if (typeof id === 'string' && /^x[A-Za-z0-9]{1,40}$/.test(id) && !has(seen, id)) { seen[id] = 1; return id; } var n = nid(); seen[n] = 1; return n; };
      var st = parseInt(x.step, 10); b.step = st >= 0 && st < STEPS.length ? st : 0;
      if (x.done && typeof x.done === 'object') Object.keys(x.done).forEach(function (k) { if (/^[0-5]$/.test(k)) b.done[k] = !!x.done[k]; });
      if (x.biz && typeof x.biz === 'object') { b.biz.name = str(x.biz.name, 120); b.biz.industry = pick(x.biz.industry, INDS, ''); b.biz.size = pick(x.biz.size, SIZES, ''); b.biz.period = str(x.biz.period, 60); }
      if (Array.isArray(x.pri)) for (var i = 0; i < 3; i++) b.pri[i] = str(x.pri[i], 160);
      if (Array.isArray(x.objs)) {
        b.objs = x.objs.filter(function (o) { return o && typeof o === 'object'; }).slice(0, 3).map(function (o) {
          var p = parseInt(o.pri, 10);
          return { id: okId(o.id), text: str(o.text, 160), bsc: pick(o.bsc, ['fin', 'cus', 'int', 'lrn'], ''), pri: p >= 1 && p <= 3 ? p : 0,
            krs: (Array.isArray(o.krs) ? o.krs : []).filter(function (k) { return k && typeof k === 'object'; }).slice(0, 3).map(function (k) {
              var sc = num(k.score, 0, 1); if (sc !== '') sc = Math.round(sc * 10) / 10;
              return { id: okId(k.id), metric: str(k.metric, 120), base: num(k.base, -MAXN, MAXN), tgt: num(k.tgt, -MAXN, MAXN), unit: pick(k.unit, UNITS, '#'), owner: str(k.owner, 80), due: str(k.due, 40), act: num(k.act, -MAXN, MAXN), score: sc };
            }) };
        });
        if (!b.objs.length) b.objs = [newObj()];
      }
      if (x.tree && typeof x.tree === 'object' && !Array.isArray(x.tree)) {
        var t = x.tree, nl = function (n) { return { id: okId(n.id), name: str(n.name, 80), unit: pick(n.unit, UNITS, '$'), sign: n.sign === 'n' ? 'n' : 'p', cur: num(n.cur, -MAXN, MAXN), tgt: num(n.tgt, -MAXN, MAXN) }; };
        b.tree = { name: str(t.name, 80), unit: pick(t.unit, UNITS, '$'), dir: t.dir === -1 || t.dir === '-1' ? -1 : 1, op: t.op === 'mul' ? 'mul' : 'add',
          kids: (Array.isArray(t.kids) ? t.kids : []).filter(function (n) { return n && typeof n === 'object'; }).slice(0, 4).map(function (n) {
            var o = nl(n); o.op = pick(n.op, ['val', 'add', 'mul'], 'val');
            o.kids = (Array.isArray(n.kids) ? n.kids : []).filter(function (k) { return k && typeof k === 'object'; }).slice(0, 4).map(nl);
            if (!o.kids.length) o.op = 'val';
            return o;
          }) };
      }
      var krIds = {}; b.objs.forEach(function (o) { o.krs.forEach(function (k) { krIds[k.id] = 1; }); });
      if (Array.isArray(x.inits)) b.inits = x.inits.filter(function (a) { return a && typeof a === 'object'; }).slice(0, 8).map(function (a) {
        var s = parseInt(a.s, 10), e = parseInt(a.e, 10); s = s >= 1 && s <= W ? s : 1; e = e >= 1 && e <= W ? e : W; if (e < s) e = s;
        return { id: okId(a.id), name: str(a.name, 140), kr: typeof a.kr === 'string' && has(krIds, a.kr) ? a.kr : '', owner: str(a.owner, 80), s: s, e: e, st: pick(a.st, ['ns', 'ok', 'risk', 'off', 'done'], 'ns') };
      });
      b.qstart = okDate(x.qstart) ? x.qstart : '';
      if (x.meets && typeof x.meets === 'object') MEETS.forEach(function (m) {
        var v = x.meets[m[0]]; if (!has(x.meets, m[0]) || !v || typeof v !== 'object') return;
        var len = num(v.len, 5, 480), it = {};
        if (v.items && typeof v.items === 'object') m[5].forEach(function (i) { if (has(v.items, i[0]) && v.items[i[0]] === true) it[i[0]] = true; });
        b.meets[m[0]] = { on: v.on !== false, when: str(v.when, 60), len: len === '' ? m[2] : Math.round(len), who: str(v.who, 120), items: it };
      });
      if (Array.isArray(x.risks)) b.risks = x.risks.filter(function (r) { return r && typeof r === 'object'; }).slice(0, 3).map(function (r) { return { id: okId(r.id), text: str(r.text, 140), resp: str(r.resp, 160), owner: str(r.owner, 80) }; });
    } catch (e) { return blank(); }
    return b;
  }
  function load() { try { var j = localStorage.getItem(KEY); return j ? JSON.parse(j) : null; } catch (e) { return null; } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* storage blocked: keep in memory */ } }
  var S = normalize(load());

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function $(sel) { return root.querySelector(sel); }
  function money(x) { var a = Math.abs(x), small = a < 1000 && Math.abs(a - Math.round(a)) > 0.004; var n = small ? Math.round(a * 100) / 100 : Math.round(a); return (x < 0 && n !== 0 ? '−$' : '$') + n.toLocaleString('en-CA', small ? { minimumFractionDigits: 2, maximumFractionDigits: 2 } : {}); }
  function nfmt(x, d) { return (x < 0 ? '−' : '') + Math.abs(x).toLocaleString('en-CA', { maximumFractionDigits: d === undefined ? 2 : d }); }
  /* base value: % entries are stored as entered (25 = 25%) and used as fractions */
  function base(v, unit) { return unit === '%' ? v / 100 : v; }
  function fmtB(v, unit) { if (!isN(v)) return '–'; return unit === '$' ? money(v) : unit === '%' ? nfmt(v * 100, 2) + '%' : unit === 'days' ? nfmt(v, 1) + ' days' : nfmt(v, 2); }
  function fmtE(v, unit) { return isN(v) ? fmtB(base(v, unit), unit) : '–'; }
  function fmtD(v, unit) { if (!isN(v)) return '–'; var s = fmtB(Math.abs(v), unit); return (v > 0 ? '+' : v < 0 ? '−' : '') + s.replace('−', ''); }
  function bt(k) { return !isN(k.base) && !isN(k.tgt) ? 'no numbers' : fmtE(k.base, k.unit) + ' → ' + fmtE(k.tgt, k.unit); }
  function sc1(x) { return isN(x) ? x.toFixed(1) : '–'; }
  function sc2(x) { return isN(x) ? (Math.round(x * 100) / 100).toFixed(2) : '–'; }

  /* ---------- OKRs ---------- */
  function krUsed(k) { return !!(k.metric.trim() || isN(k.base) || isN(k.tgt)); }
  function objUsed(o) { return !!(o.text.trim() || o.krs.some(krUsed)); }
  function krList() {
    var a = [];
    S.objs.forEach(function (o, oi) { o.krs.forEach(function (k, ki) { if (krUsed(k)) a.push({ o: o, k: k, oi: oi, ki: ki, code: 'O' + (oi + 1) + ' KR' + (ki + 1) }); }); });
    return a;
  }
  function krById(id) { var r = null; krList().forEach(function (x) { if (x.k.id === id) r = x; }); return r; }
  /* a key result that starts with a task verb ("Launch the portal") is a task, not a result. Leading "to", "we will" and "successfully"
     are skipped; -ing forms count ("Launching"); a verb used as a noun in a measure ("Run rate", "Review score", "Training hours") is not a task. */
  var MEASW = ['rate', 'rates', 'score', 'scores', 'rating', 'time', 'times', 'cost', 'costs', 'count', 'attainment', 'accuracy', 'adherence', 'volume', 'value', 'success', 'pass', 'coverage', 'conversion', 'yield', 'cycle', 'lead', 'response', 'error', 'errors', 'quality', 'size', 'speed', 'hit', 'win', 'abandon', 'answer', 'completion', 'hours', 'days', 'spend', 'budget', 'participation', 'satisfaction', 'level', 'ratio', 'share', 'margin', 'revenue', 'sales', 'variance', 'frequency', 'duration', 'capacity', 'utilization', 'turnover', 'price', 'prices', 'order', 'orders', 'wins'];
  var DBL = { run: 'running', set: 'setting', plan: 'planning' };
  function ing(v) { return DBL[v] || (/[^e]e$/.test(v) ? v.slice(0, -1) + 'ing' : v + 'ing'); }
  var TASKW = TASKV.concat(TASKV.map(ing));
  /* the workbook uses the same steps: lower case; - , : ; . ( ) become spaces; skip a leading "to", then "we will", then "successfully" */
  function taskWord(m) {
    var t = m.replace(/[-,:;.()]/g, ' ').replace(/\s+/g, ' ').trim();
    ['to ', 'we will ', 'successfully '].forEach(function (p) { if (t.slice(0, p.length).toLowerCase() === p) t = t.slice(p.length).trim(); });
    var w = t.split(' '), f = w[0] || '', s2 = (w[1] || '').toLowerCase();
    return f && TASKW.indexOf(f.toLowerCase()) > -1 && MEASW.indexOf(s2) < 0 ? f : '';
  }
  function isTask(m) { return !!taskWord(m); }
  function krCheck(k) {
    var f = [];
    if (!k.metric.trim()) f.push('Name the measure (what you will count).');
    if (!isN(k.base) || !isN(k.tgt)) f.push('Add a baseline and a target number, so anyone can tell whether it was hit.');
    else if (k.base === k.tgt) f.push('The target is the same as the baseline: what should change?');
    if (k.metric.trim() && isTask(k.metric)) f.push('Reads like a task (it starts with "' + taskWord(k.metric) + '"). Write the result it should change, and put the task in the 90-day plan.');
    if (!k.owner.trim() || !k.due.trim()) f.push('Give it one owner and a due date.');
    return { f: f, ok: f.length === 0, n: 5 - f.length };
  }
  function balance() {
    var used = {}, n = 0;
    S.objs.forEach(function (o) { if (objUsed(o) && o.bsc) used[o.bsc] = (used[o.bsc] || 0) + 1; });
    BSC.forEach(function (b) { if (used[b[0]]) n++; });
    var miss = BSC.filter(function (b) { return !used[b[0]]; }).map(function (b) { return b[1].toLowerCase(); });
    var untag = S.objs.filter(function (o) { return objUsed(o) && !o.bsc; }).length;
    return { used: used, n: n, miss: miss, untag: untag, any: S.objs.some(objUsed) };
  }
  function balMsg(b) {
    if (!b.any) return 'Write an objective to see the balance check.';
    var t = 'Your objectives cover ' + b.n + ' of the 4 Balanced Scorecard perspectives.';
    if (b.n === 4) t += ' Well balanced.';
    else if (b.n === 3) t += ' Missing: ' + b.miss.join(', ') + '. Fine for one quarter, but make sure it is not being neglected (a rule of thumb, not a rule).';
    else if (!b.used.fin) t += ' Missing: ' + b.miss.join(', ') + '. Add a financial objective so you can tell whether the plan pays off, and cover the others over the year.';
    else t += ' Missing: ' + b.miss.join(', ') + '. Financial results are lagging measures: customer, process and people objectives are what move them next year.';
    if (b.untag) t += ' ' + b.untag + ' objective' + (b.untag > 1 ? 's have' : ' has') + ' no perspective yet.';
    return t;
  }
  function autoScore(k) { if (!isN(k.base) || !isN(k.tgt) || !isN(k.act) || k.tgt === k.base) return ''; var x = (k.act - k.base) / (k.tgt - k.base); x = Math.max(0, Math.min(1, x)); return Math.round(x * 10 + 1e-9) / 10; }
  function finalScore(k) { return isN(k.score) ? k.score : autoScore(k); }
  function avg(a) { a = a.filter(isN); return a.length ? a.reduce(function (s, x) { return s + x; }, 0) / a.length : ''; }
  function objScore(o) { return avg(o.krs.filter(krUsed).map(finalScore)); }
  function overall() { return avg(S.objs.filter(objUsed).map(objScore)); }
  function band(x) { return !isN(x) ? 'n' : x >= 0.7 - 1e-9 ? 'g' : x >= 0.4 - 1e-9 ? 'a' : 'r'; }
  var BANDN = { g: 'On target', a: 'Progress', r: 'Missed', n: 'Not scored' };

  /* ---------- KPI tree ---------- */
  function sumOp(op, vals, signs) {
    if (op === 'add') { var s = 0; for (var i = 0; i < vals.length; i++) s += signs[i] === 'n' ? -vals[i] : vals[i]; return s; }
    var p = 1; for (var j = 0; j < vals.length; j++) { if (signs[j] === 'n') { if (vals[j] === 0) return null; p /= vals[j]; } else p *= vals[j]; } return p;
  }
  /* which: 'cur' | 'tgt' | {id: true} (that leaf at target, the rest now) */
  function lv(n, which) { var v = which === 'tgt' ? (isN(n.tgt) ? n.tgt : n.cur) : (typeof which === 'object' && which[n.id] && isN(n.tgt)) ? n.tgt : n.cur; return isN(v) ? base(v, n.unit) : null; }
  function nval(n, which) {
    if (n.op === 'add' || n.op === 'mul') {
      var ks = n.kids; if (!ks.length) return null;
      var vals = [], sg = [];
      for (var i = 0; i < ks.length; i++) { var v = lv(ks[i], which); if (v === null) return null; vals.push(v); sg.push(ks[i].sign); }
      return sumOp(n.op, vals, sg);
    }
    return lv(n, which);
  }
  function tval(which) {
    var t = S.tree; if (!t.kids.length) return null;
    var vals = [], sg = [];
    for (var i = 0; i < t.kids.length; i++) { var v = nval(t.kids[i], which); if (v === null) return null; vals.push(v); sg.push(t.kids[i].sign); }
    return sumOp(t.op, vals, sg);
  }
  function leaves() { var a = []; S.tree.kids.forEach(function (n) { if (n.op === 'add' || n.op === 'mul') n.kids.forEach(function (k) { a.push({ n: k, p: n }); }); else a.push({ n: n, p: null }); }); return a; }
  function tree() {
    var now = tval('cur'), tg = tval('tgt'), r = { now: now, tgt: tg, chg: now !== null && tg !== null ? tg - now : null, ok: now !== null, eff: [], best: null, missing: [] };
    leaves().forEach(function (l) { if (!isN(l.n.cur)) r.missing.push(l.n.name || 'a driver with no name'); });
    if (!r.ok) return r;
    leaves().forEach(function (l) {
      if (!isN(l.n.tgt) || !isN(l.n.cur)) return;
      var o = {}; o[l.n.id] = true; var v = tval(o);
      r.eff.push({ n: l.n, p: l.p, d: v === null ? null : v - now });
    });
    r.eff.sort(function (a, b) { return (isN(b.d) ? b.d * S.tree.dir : -Infinity) - (isN(a.d) ? a.d * S.tree.dir : -Infinity); });
    if (r.eff.length && isN(r.eff[0].d) && r.eff[0].d * S.tree.dir > 0) r.best = r.eff[0];
    r.sumEff = r.eff.reduce(function (s, e) { return s + (isN(e.d) ? e.d : 0); }, 0);
    return r;
  }
  var ZTGT = 'A driver you divide by has a target of zero, so the total at all targets cannot be worked out. Change that target.';
  function opSym(op, sign) { return op === 'mul' ? (sign === 'n' ? '÷' : '×') : (sign === 'n' ? '−' : '+'); }
  function formula(name, op, kids) {
    if (!kids.length) return '';
    return (name || 'Top outcome') + ' = ' + kids.map(function (k, i) { var s = opSym(op, k.sign), nm = k.name || 'driver ' + (i + 1); return i === 0 ? (s === '+' || s === '×' ? nm : s + ' ' + nm) : ' ' + s + ' ' + nm; }).join('');
  }
  function treeUsed() { return tree().ok; }

  /* ---------- 90-day plan ---------- */
  function initUsed(a) { return !!a.name.trim(); }
  function wkLabel(i) {
    if (!S.qstart) return '';
    var d = new Date(S.qstart + 'T00:00:00'); if (isNaN(d)) return '';
    d.setDate(d.getDate() + 7 * i); return d.toLocaleDateString('en-CA', { month: 'short', day: 'numeric' });
  }
  function planChecks() {
    var c = [], ins = S.inits.filter(initUsed), kl = krList();
    var noInit = kl.filter(function (x) { return x.k.metric.trim() && !ins.some(function (a) { return a.kr === x.k.id; }); });
    if (noInit.length) c.push('No initiative yet for ' + noInit.map(function (x) { return x.code; }).join(', ') + '. A key result with nothing planned behind it rarely moves.');
    var load = {}; ins.forEach(function (a) { var o = a.owner.trim(); if (o) load[o.toLowerCase()] = { n: ((load[o.toLowerCase()] || {}).n || 0) + 1, name: o }; });
    Object.keys(load).forEach(function (k) { if (load[k].n > 3) c.push(load[k].name + ' owns ' + load[k].n + ' initiatives. More than three at once usually means some stall (rule of thumb).'); });
    var noOwn = ins.filter(function (a) { return !a.owner.trim(); }).length; if (noOwn) c.push(noOwn + ' initiative' + (noOwn > 1 ? 's have' : ' has') + ' no owner.');
    var bad = ins.filter(function (a) { return a.st === 'risk' || a.st === 'off'; }).length; if (bad) c.push(bad + ' initiative' + (bad > 1 ? 's are' : ' is') + ' at risk or off track: put ' + (bad > 1 ? 'them' : 'it') + ' first on the next weekly check-in.');
    return c;
  }
  function hasReport() { return S.objs.some(objUsed) || treeUsed() || S.inits.some(initUsed) || S.pri.some(function (p) { return p.trim(); }); }

  /* ---------- Views ---------- */
  function render() { try { draw(); } catch (e) { S = blank(); draw(); } }
  function fsel(el) {
    if (!el || !root.contains(el) || el === document.body) return null;
    if (el.id) return '#' + el.id;
    var own = ['data-act', 'data-go', 'data-tpl'].filter(function (a) { return el.hasAttribute(a); }).map(function (a) { return '[' + a + '="' + el.getAttribute(a) + '"]'; }).join('');
    if (!own) return null;
    var c = el.parentNode && el.parentNode.closest ? el.parentNode.closest('[data-c]') : null;
    return (c ? '[data-c="' + c.getAttribute('data-c') + '"] ' : '') + el.tagName.toLowerCase() + own;
  }
  function draw() {
    var keep = fsel(document.activeElement);
    $('#pe-steps').innerHTML = STEPS.map(function (n, i) {
      return '<li><button type="button" data-go="' + i + '"' + (S.step === i ? ' aria-current="step"' : '') + (S.done[i] && S.step !== i ? ' class="done"' : '') + '>' + (i + 1) + '. ' + n + '</button></li>';
    }).join('');
    $('#pe-pane').innerHTML = [vStart, vOkr, vTree, vPlan90, vRhythm, vPlan][S.step]();
    $('#pe-back').hidden = S.step === 0;
    $('#pe-next').hidden = S.step === STEPS.length - 1;
    $('#pe-next').textContent = S.step === 4 ? 'Build my execution plan →' : 'Next →';
    var rep = document.getElementById('pe-report'); if (rep) rep.hidden = S.step !== STEPS.length - 1 || !hasReport();
    if (keep) { var el = null; try { el = root.querySelector(keep); } catch (e) { el = null; } if (el && el.focus) el.focus(); }
    save();
  }
  function announce(m) { var s = document.getElementById('pe-status'); if (s) { s.textContent = ''; setTimeout(function () { s.textContent = m; }, 30); } }
  function opts(list, cur, blankLabel) { return (blankLabel !== undefined ? '<option value=""' + (cur === '' ? ' selected' : '') + '>' + esc(blankLabel) + '</option>' : '') + list.map(function (o) { var v = Array.isArray(o) ? o[0] : o, l = Array.isArray(o) ? o[1] : o; return '<option value="' + esc(v) + '"' + (String(cur) === String(v) ? ' selected' : '') + '>' + esc(l) + '</option>'; }).join(''); }
  function bsPriorities() {
    var j = null; try { j = JSON.parse(localStorage.getItem(BSKEY) || 'null'); } catch (e) { j = null; }
    if (!j || typeof j !== 'object' || !j.tows || typeof j.tows !== 'object') return [];
    var o = [];
    ['SO', 'WO', 'ST', 'WT'].forEach(function (k) { if (has(j.tows, k) && Array.isArray(j.tows[k])) j.tows[k].forEach(function (x) { if (x && typeof x.text === 'string' && x.text.trim()) { var imp = parseInt(x.imp, 10), eff = parseInt(x.eff, 10); o.push({ t: str(x.text.trim(), 160), pick: x.pick === true, imp: imp >= 1 && imp <= 5 ? imp : 3, eff: eff >= 1 && eff <= 5 ? eff : 3 }); } }); });
    var p = o.filter(function (r) { return r.pick; });
    if (!p.length) p = o.slice().sort(function (a, b) { return (b.imp - b.eff) - (a.imp - a.eff) || b.imp - a.imp; });
    return p.slice(0, 3).map(function (r) { return r.t; });
  }

  function vStart() {
    var b = S.biz, bp = bsPriorities();
    var h = '<h2>Start here</h2><p class="muted">A strategy only matters if it changes what people do on Monday morning. This toolkit turns your priorities into a few measurable goals, shows which number moves profit most, and sets up a 90-day plan and a meeting rhythm to keep it moving.</p>' +
      '<div class="ox-three"><div><b>1. OKRs</b><span>Up to three objectives, each with up to three measurable key results, checked for quality and balance.</span></div>' +
      '<div><b>2. KPI tree</b><span>Break profit, revenue or cash into the drivers behind it and find your biggest lever.</span></div>' +
      '<div><b>3. 90 days and rhythm</b><span>Initiatives on a 13-week grid, a weekly, monthly and quarterly meeting rhythm, and a review scorecard.</span></div></div>' +
      '<div class="tk-grid2" style="margin-top:18px">' +
      '<div class="tk-field"><label for="pe-name">Business name</label><input id="pe-name" data-b="name" value="' + esc(b.name) + '" maxlength="120"></div>' +
      '<div class="tk-field"><label for="pe-period">Plan period <span class="hint">e.g. Q1 2027 (January to March)</span></label><input id="pe-period" data-b="period" value="' + esc(b.period) + '" maxlength="60"></div>' +
      '<div class="tk-field"><label for="pe-ind">Industry</label><select id="pe-ind" data-b="industry">' + opts(INDS, b.industry, 'Choose…') + '</select></div>' +
      '<div class="tk-field"><label for="pe-size">Employees</label><select id="pe-size" data-b="size">' + opts(SIZES, b.size, 'Choose…') + '</select></div></div>' +
      '<h3 class="ak-h3">Your strategy priorities <span class="hint" style="font-weight:400;font-size:14px">(up to three)</span></h3>' +
      '<p class="muted" style="font-size:14.5px">The two or three things the business must get right this year. No strategy yet? Do the <a href="business-strategy-toolkit">Business Strategy Toolkit</a> first: it ends in a Strategy on a Page with up to three priorities.</p>';
    if (bp.length) h += '<p style="margin:10px 0"><button type="button" class="ox-addbtn sm" id="pe-import">Bring in my ' + bp.length + ' priorit' + (bp.length > 1 ? 'ies' : 'y') + ' from the Business Strategy Toolkit</button></p>';
    h += '<div class="pe-pris">';
    for (var i = 0; i < 3; i++) h += '<div class="tk-field"><label for="pe-pri' + i + '">Priority ' + (i + 1) + '</label><input id="pe-pri' + i + '" data-pri="' + i + '" maxlength="160" value="' + esc(S.pri[i]) + '"' + (i === 0 ? ' placeholder="e.g. Sell more to the customers we already have"' : '') + '></div>';
    return h + '</div><div class="ox-tip"><b>Have ready:</b> your priorities, last year\'s key numbers (revenue, gross margin, operating expenses, customer counts) and who on the team will own what. Best done together with your leadership team. Typical time: 45 to 60 minutes.</div>';
  }

  function vOkr() {
    var h = '<h2>Objectives and key results (OKRs)</h2><p class="muted">An <b>objective</b> says where you want to go, in words that motivate. Its <b>key results</b> are two or three numbers that prove you got there: a measure, where it is now (baseline) and where it should be (target). Tag each objective to a <b>Balanced Scorecard</b> perspective so profit is not the only thing you manage. <a href="post/effective-communication-of-goals-and-performance">Goals, scorecards and a meeting rhythm</a>.</p>';
    S.objs.forEach(function (o, oi) {
      h += '<section class="pe-obj" data-c="' + o.id + '"><div class="pe-oh"><h3>Objective ' + (oi + 1) + '</h3>' + (S.objs.length > 1 ? '<button type="button" class="tk-x" data-act="odel" aria-label="Remove objective ' + (oi + 1) + '">×</button>' : '') + '</div>' +
        '<div class="pe-og"><div class="tk-field pe-wide"><label for="peo' + o.id + '">Objective <span class="hint">qualitative and inspiring, no numbers</span></label><input id="peo' + o.id + '" data-o="text" maxlength="160" value="' + esc(o.text) + '"' + (oi === 0 ? ' placeholder="e.g. Grow profit from the customers we already serve"' : '') + '></div>' +
        '<div class="tk-field"><label for="peb' + o.id + '">Balanced Scorecard perspective</label><select id="peb' + o.id + '" data-o="bsc">' + opts(BSC, o.bsc, 'Choose…') + '</select></div>' +
        '<div class="tk-field"><label for="pep' + o.id + '">Supports priority</label><select id="pep' + o.id + '" data-o="pri">' + opts(S.pri.map(function (p, i) { return [String(i + 1), (i + 1) + '. ' + (p.trim() ? p.trim().slice(0, 50) : '(not written yet)')]; }), o.pri ? String(o.pri) : '', 'None') + '</select></div></div>';
      o.krs.forEach(function (k, ki) {
        var q = krCheck(k);
        h += '<div class="pe-kr" data-c="' + k.id + '"><div class="pe-krh"><b>Key result ' + (oi + 1) + '.' + (ki + 1) + '</b>' + (o.krs.length > 1 ? '<button type="button" class="tk-x" data-act="kdel" aria-label="Remove key result ' + (oi + 1) + '.' + (ki + 1) + '">×</button>' : '') + '</div><div class="pe-krg">' +
          '<div class="tk-field pe-wide"><label for="pem' + k.id + '">Measure</label><input id="pem' + k.id + '" data-k="metric" maxlength="120" value="' + esc(k.metric) + '" placeholder="e.g. Orders per account per year"></div>' +
          '<div class="tk-field"><label for="peu' + k.id + '">Unit</label><select id="peu' + k.id + '" data-k="unit">' + opts(UNITS.map(function (u) { return [u, UNITN[u]]; }), k.unit) + '</select></div>' +
          '<div class="tk-field"><label for="pe0' + k.id + '">Baseline</label><input id="pe0' + k.id + '" data-k="base" type="number" step="any" inputmode="decimal" value="' + esc(k.base) + '"></div>' +
          '<div class="tk-field"><label for="pe1' + k.id + '">Target</label><input id="pe1' + k.id + '" data-k="tgt" type="number" step="any" inputmode="decimal" value="' + esc(k.tgt) + '"></div>' +
          '<div class="tk-field"><label for="pew' + k.id + '">Owner <span class="hint">one person</span></label><input id="pew' + k.id + '" data-k="owner" maxlength="80" value="' + esc(k.owner) + '"></div>' +
          '<div class="tk-field"><label for="ped' + k.id + '">Due</label><input id="ped' + k.id + '" data-k="due" maxlength="40" value="' + esc(k.due) + '" placeholder="e.g. 31 March 2027"></div></div>' +
          '<div class="pe-q" id="peq' + k.id + '">' + qHtml(k, q) + '</div></div>';
      });
      if (o.krs.length < 3) h += '<button type="button" class="ox-addbtn sm" data-act="kadd">+ Add a key result</button>';
      h += '</section>';
    });
    if (S.objs.length < 3) h += '<button type="button" class="ox-addbtn" data-act="oadd">+ Add an objective</button>';
    h += '<div class="ox-res" id="pe-bal">' + balHtml() + '</div>';
    return h;
  }
  function qHtml(k, q) {
    if (!krUsed(k)) return '<span class="muted">Quality check: fill in the measure, baseline and target.</span>';
    q = q || krCheck(k);
    var dirTxt = isN(k.base) && isN(k.tgt) && k.base !== k.tgt ? ' <span class="muted">(' + (k.tgt > k.base ? 'higher' : 'lower') + ' is better: ' + fmtE(k.base, k.unit) + ' → ' + fmtE(k.tgt, k.unit) + ')</span>' : '';
    return q.ok ? '<span class="pe-ok">✓ Passes all five checks: measurable, has a baseline and target, changes something, a result not a task, has an owner and date.</span>' + dirTxt
      : '<span class="pe-warn">' + q.f.length + ' thing' + (q.f.length > 1 ? 's' : '') + ' to fix:</span><ul>' + q.f.map(function (s) { return '<li>' + esc(s) + '</li>'; }).join('') + '</ul>' + dirTxt;
  }
  function balHtml() {
    var b = balance();
    var h = '<h3 class="ak-h3" style="margin-top:0">Balance check</h3><div class="pe-bsc">' + BSC.map(function (x) { var n = b.used[x[0]] || 0; return '<div class="' + (n ? 'on' : '') + '"><b>' + x[1] + '</b><small>' + BSCQ[x[0]] + '</small><span>' + (n ? n + ' objective' + (n > 1 ? 's' : '') : 'None') + '</span></div>'; }).join('') + '</div>';
    var kl = krList(), good = kl.filter(function (x) { return krCheck(x.k).ok; }).length;
    return h + '<p>' + esc(balMsg(b)) + '</p>' + (kl.length ? '<p>Key results passing every quality check: <b>' + good + ' of ' + kl.length + '</b>.</p>' : '');
  }

  function vTree() {
    var t = S.tree;
    var h = '<h2>KPI tree: find your biggest lever</h2><p class="muted">Break one top outcome into the drivers behind it, two levels down, for example gross profit = accounts × orders per account × average order value × gross margin. Enter where each driver is now (the last 12 months) and its target as a <b>12-month run rate</b>: what a full year would look like if this quarter\'s key results held. Use the same terms for a key result and its driver, so the two match. The tree shows how much each change alone would move the top outcome, and which one is your biggest lever. <a href="post/50-must-track-kpis-for-business-success-from-finance-to-product-development">50 business KPIs with formulas</a>.</p>' +
      '<div class="pe-tpl"><span class="lb">Start from a template:</span>' + Object.keys(TPL).map(function (k) { return '<button type="button" class="ox-addbtn sm" data-tpl="' + k + '" id="pe-tpl-' + k + '">' + TPL[k][0] + '</button>'; }).join('') + '</div>' +
      '<div class="pe-tform"><div class="pe-tn pe-ttop"><div class="tk-field pe-wide"><label for="pe-tname">Top outcome</label><input id="pe-tname" data-t="name" maxlength="80" value="' + esc(t.name) + '" placeholder="e.g. Operating profit (EBITDA)"></div>' +
      '<div class="tk-field"><label for="pe-tunit">Unit</label><select id="pe-tunit" data-t="unit">' + opts(UNITS.map(function (u) { return [u, UNITN[u]]; }), t.unit) + '</select></div>' +
      '<div class="tk-field"><label for="pe-tdir">Better is</label><select id="pe-tdir" data-t="dir">' + opts([['1', 'Higher'], ['-1', 'Lower']], String(t.dir)) + '</select></div>' +
      '<div class="tk-field pe-op"><label for="pe-top">Its drivers</label><select id="pe-top" data-t="op">' + opts([['add', 'Add up (+ and −)'], ['mul', 'Multiply (× and ÷)']], t.op) + '</select></div></div>' +
      '<p class="pe-fx" id="pe-fx0">' + esc(formula(t.name, t.op, t.kids)) + '</p>';
    t.kids.forEach(function (n, i) {
      var comp = n.op === 'add' || n.op === 'mul';
      h += '<div class="pe-l1" data-c="' + n.id + '"><div class="pe-tn">' + nodeFields(n, t.op, 'Driver ' + (i + 1), true) +
        '<div class="tk-field pe-op"><label for="pem' + n.id + '">Value</label><select id="pem' + n.id + '" data-n="op">' + opts([['val', 'I enter it'], ['add', 'Adds up its drivers'], ['mul', 'Multiplies its drivers']], n.op) + '</select></div>' +
        (comp ? '<div class="pe-cv"><span>Now</span><b id="pecv' + n.id + '">' + fmtB(nval(n, 'cur'), n.unit) + '</b><span>Target</span><b id="pect' + n.id + '">' + fmtB(nval(n, 'tgt'), n.unit) + '</b></div>' : curTgt(n)) +
        (t.kids.length > 1 ? '<button type="button" class="tk-x" data-act="ndel" aria-label="Remove driver ' + (i + 1) + '">×</button>' : '') + '</div>';
      if (comp) {
        h += '<p class="pe-fx" id="pe-fx' + n.id + '">' + esc(formula(n.name || 'Driver ' + (i + 1), n.op, n.kids)) + '</p><div class="pe-l2s">';
        n.kids.forEach(function (k, j) {
          h += '<div class="pe-l2" data-c="' + k.id + '"><div class="pe-tn">' + nodeFields(k, n.op, 'Driver ' + (i + 1) + '.' + (j + 1), false) + curTgt(k) +
            (n.kids.length > 1 ? '<button type="button" class="tk-x" data-act="ndel" aria-label="Remove driver ' + (i + 1) + '.' + (j + 1) + '">×</button>' : '') + '</div></div>';
        });
        if (n.kids.length < 4) h += '<button type="button" class="ox-addbtn sm" data-act="kidadd">+ Add a driver under ' + esc(n.name || 'driver ' + (i + 1)) + '</button>';
        h += '</div>';
      }
      h += '</div>';
    });
    if (t.kids.length < 4) h += '<button type="button" class="ox-addbtn" data-act="nadd">+ Add a driver</button>';
    h += '</div><div class="ox-res" id="pe-tres">' + treeRes() + '</div>';
    return h;
  }
  function nodeFields(n, pop, lbl, l1) {
    return '<div class="tk-field pe-wide"><label for="pen' + n.id + '">' + lbl + '</label><input id="pen' + n.id + '" data-n="name" maxlength="80" value="' + esc(n.name) + '"></div>' +
      '<div class="tk-field pe-sg"><label for="pes' + n.id + '">Sign</label><select id="pes' + n.id + '" data-n="sign">' + opts([['p', pop === 'mul' ? '× times' : '+ plus'], ['n', pop === 'mul' ? '÷ divided by' : '− minus']], n.sign) + '</select></div>' +
      '<div class="tk-field pe-un"><label for="peu' + n.id + '">Unit</label><select id="peu' + n.id + '" data-n="unit">' + opts(UNITS, n.unit) + '</select></div>';
  }
  function curTgt(n) {
    return '<div class="tk-field pe-nv"><label for="pec' + n.id + '">Now</label><input id="pec' + n.id + '" data-n="cur" type="number" step="any" inputmode="decimal" value="' + esc(n.cur) + '"></div>' +
      '<div class="tk-field pe-nv"><label for="peg' + n.id + '">Target</label><input id="peg' + n.id + '" data-n="tgt" type="number" step="any" inputmode="decimal" value="' + esc(n.tgt) + '"></div>';
  }
  function treeRes() {
    var r = tree(), t = S.tree;
    if (!r.ok) return '<p class="tk-empty">' + (r.missing.length ? 'Enter the current value of ' + esc(r.missing.slice(0, 3).join(', ')) + (r.missing.length > 3 ? ' and ' + (r.missing.length - 3) + ' more' : '') + ' to see the tree.' : 'Add at least one driver to see the tree.') + (S.tree.op === 'mul' || S.tree.kids.some(function (n) { return n.op === 'mul'; }) ? ' A driver you divide by cannot be zero.' : '') + '</p>' + diagram(r);
    var d = r.chg, pc = isN(d) && r.now !== 0 ? d / Math.abs(r.now) : null;
    var h = '<div class="ox-kpis"><div class="big"><span>' + esc(t.name || 'Top outcome') + ' now (last 12 months)</span><b>' + fmtB(r.now, t.unit) + '</b></div><div><span>At all targets (12-month run rate)</span><b>' + fmtB(r.tgt, t.unit) + '</b></div><div><span>Change</span><b>' + fmtD(d, t.unit) + '</b>' + (isN(pc) ? '<small>' + (pc >= 0 ? '+' : '−') + nfmt(Math.abs(pc * 100), 1) + '%</small>' : '') + '</div><div><span>Biggest lever</span><b style="font-size:17px">' + (r.best ? esc(r.best.n.name || 'unnamed driver') : '–') + '</b>' + (r.best ? '<small>' + fmtD(r.best.d, t.unit) + ' alone</small>' : '') + '</div></div>';
    if (!isN(r.tgt)) h += '<p class="pe-warn" role="note">' + ZTGT + '</p>';
    h += diagram(r);
    if (r.eff.length) {
      h += '<h3 class="ak-h3">Effect of each driver on its own</h3><p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><thead><tr><th scope="col">Driver</th><th scope="col">Now</th><th scope="col">Target</th><th scope="col">Effect on ' + esc(t.name || 'top outcome') + '</th></tr></thead><tbody>' +
        r.eff.map(function (e) { return '<tr' + (r.best && e.n.id === r.best.n.id ? ' class="pe-best"' : '') + '><th scope="row">' + esc(e.n.name || 'unnamed driver') + '</th><td>' + fmtE(e.n.cur, e.n.unit) + '</td><td>' + fmtE(e.n.tgt, e.n.unit) + '</td><td>' + (isN(e.d) ? fmtD(e.d, t.unit) : '–') + '</td></tr>'; }).join('') + '</tbody></table></div>';
      var multi = t.op === 'mul' || t.kids.some(function (n) { return n.op === 'mul'; });
      h += '<p class="muted" style="font-size:13.5px">Each effect changes one driver to its target and keeps the rest where they are now. ' + (multi && isN(d) && Math.abs(r.sumEff - d) > 0.5 ? 'Because some drivers multiply, hitting all targets together gives ' + fmtD(d, t.unit) + ', not the ' + fmtD(r.sumEff, t.unit) + ' the separate effects add up to: improvements compound. ' : '') + 'The tree holds everything else fixed; in real life some costs rise with volume, so treat it as a guide to where to focus, not a forecast.</p>';
    } else h += '<p class="tk-empty">Add targets to see each driver\'s effect and your biggest lever.</p>';
    if (r.best) h += '<p class="pe-lever"><b>Your biggest lever: ' + esc(r.best.n.name || 'unnamed driver') + '.</b> Moving it from ' + fmtE(r.best.n.cur, r.best.n.unit) + ' to ' + fmtE(r.best.n.tgt, r.best.n.unit) + ' changes ' + esc(t.name || 'the top outcome') + ' by ' + fmtD(r.best.d, t.unit) + ' on its own. Make sure a key result and at least one initiative push on it.</p>';
    return h;
  }
  function diagram(r) {
    var t = S.tree, best = r.best ? r.best.n.id : '';
    var box = function (n, lvl, pop, val, valT) {
      var cls = 'pe-box l' + lvl + (n.id === best ? ' lever' : '');
      return '<div class="' + cls + '">' + (pop ? '<i class="op" aria-hidden="true">' + opSym(pop, n.sign) + '</i><span class="visually-hidden">' + (pop === 'mul' ? (n.sign === 'n' ? 'divided by ' : 'times ') : (n.sign === 'n' ? 'minus ' : 'plus ')) + '</span>' : '') +
        '<b>' + esc(n.name || 'unnamed') + '</b><span>' + val + (valT !== null && valT !== val ? ' → ' + valT : '') + '</span>' + (n.id === best ? '<em>Biggest lever</em>' : '') + '</div>';
    };
    var h = '<div class="pe-tree" id="pe-tdiag" role="group" aria-label="KPI tree diagram"><ul class="pe-t0"><li>' + box({ id: 'top', name: t.name || 'Top outcome' }, 0, '', fmtB(r.now, t.unit), r.ok ? fmtB(r.tgt, t.unit) : null) + '<ul class="pe-t1">';
    t.kids.forEach(function (n) {
      var comp = n.op === 'add' || n.op === 'mul';
      h += '<li>' + box(n, 1, t.op, comp ? fmtB(nval(n, 'cur'), n.unit) : fmtE(n.cur, n.unit), comp ? fmtB(nval(n, 'tgt'), n.unit) : (isN(n.tgt) ? fmtE(n.tgt, n.unit) : null));
      if (comp && n.kids.length) { h += '<ul class="pe-t2">'; n.kids.forEach(function (k) { h += '<li>' + box(k, 2, n.op, fmtE(k.cur, k.unit), isN(k.tgt) ? fmtE(k.tgt, k.unit) : null) + '</li>'; }); h += '</ul>'; }
      h += '</li>';
    });
    return h + '</ul></li></ul></div>';
  }

  function vPlan90() {
    var kl = krList().filter(function (x) { return x.k.metric.trim(); });
    var h = '<h2>90-day plan</h2><p class="muted">Initiatives are the projects and tasks that move your key results. Keep it to what the team can really do in 13 weeks: up to eight initiatives, each with one owner and a start and end week. Update the status every week. <a href="post/measuring-ai-kpis-and-the-90-day-review">How to run a 90-day review</a>.</p>' +
      '<div class="tk-field" style="max-width:340px"><label for="pe-qstart">Week 1 starts on <span class="hint">optional, shows dates</span></label><input id="pe-qstart" type="date" value="' + esc(S.qstart) + '"></div>';
    S.inits.forEach(function (a, i) {
      h += '<div class="pe-ini" data-c="' + a.id + '"><div class="tk-field pe-wide"><label for="pei' + a.id + '">Initiative ' + (i + 1) + '</label><input id="pei' + a.id + '" data-i="name" maxlength="140" value="' + esc(a.name) + '"' + (i === 0 ? ' placeholder="e.g. Set a minimum order value"' : '') + '></div>' +
        '<div class="tk-field pe-wide"><label for="pek' + a.id + '">Moves key result</label><select id="pek' + a.id + '" data-i="kr">' + opts(kl.map(function (x) { return [x.k.id, x.code + ': ' + x.k.metric.trim().slice(0, 60)]; }), a.kr, kl.length ? 'Choose…' : 'Write key results in step 2 first') + '</select></div>' +
        '<div class="tk-field"><label for="peo' + a.id + '">Owner</label><input id="peo' + a.id + '" data-i="owner" maxlength="80" value="' + esc(a.owner) + '"></div>' +
        '<div class="tk-field pe-wk"><label for="pes' + a.id + '">Start week</label><select id="pes' + a.id + '" data-i="s">' + opts(range(W), String(a.s)) + '</select></div>' +
        '<div class="tk-field pe-wk"><label for="pee' + a.id + '">End week</label><select id="pee' + a.id + '" data-i="e">' + opts(range(W), String(a.e)) + '</select></div>' +
        '<div class="tk-field"><label for="pet' + a.id + '">Status</label><select id="pet' + a.id + '" data-i="st">' + opts(STS, a.st) + '</select></div>' +
        '<button type="button" class="tk-x" data-act="idel" aria-label="Remove initiative ' + (i + 1) + '">×</button></div>';
    });
    if (S.inits.length < 8) h += '<button type="button" class="ox-addbtn" data-act="iadd">+ Add an initiative</button>'; else h += '<p class="tk-empty">Eight initiatives is the limit: finish or drop one before adding more.</p>';
    h += '<div class="ox-res" id="pe-gantt">' + ganttHtml() + '</div>';
    h += '<h3 class="ak-h3">Risks and how you will handle them <span class="hint" style="font-weight:400;font-size:14px">(up to three)</span></h3>';
    S.risks.forEach(function (r, i) {
      h += '<div class="pe-risk" data-c="' + r.id + '"><div class="tk-field"><label for="per' + r.id + '">Risk ' + (i + 1) + '</label><input id="per' + r.id + '" data-r="text" maxlength="140" value="' + esc(r.text) + '"' + (i === 0 ? ' placeholder="e.g. Price changes lose small accounts"' : '') + '></div>' +
        '<div class="tk-field"><label for="pea' + r.id + '">What we will do</label><input id="pea' + r.id + '" data-r="resp" maxlength="160" value="' + esc(r.resp) + '"></div>' +
        '<div class="tk-field"><label for="pew' + r.id + '">Owner</label><input id="pew' + r.id + '" data-r="owner" maxlength="80" value="' + esc(r.owner) + '"></div>' +
        '<button type="button" class="tk-x" data-act="rdel" aria-label="Remove risk ' + (i + 1) + '">×</button></div>';
    });
    if (S.risks.length < 3) h += '<button type="button" class="ox-addbtn sm" data-act="radd">+ Add a risk</button>';
    return h;
  }
  function range(n) { var a = []; for (var i = 1; i <= n; i++) a.push([String(i), String(i)]); return a; }
  function ganttHtml() {
    var ins = S.inits.filter(initUsed);
    if (!ins.length) return '<p class="tk-empty">Add an initiative with a name to see the 13-week plan.</p>';
    var h = '<h3 class="ak-h3" style="margin-top:0">13-week plan</h3><p class="tk-swipe">Swipe sideways to see all 13 weeks.</p><div class="ox-wwrap"><table class="pe-gt"><caption class="visually-hidden">Initiatives by week, coloured by status</caption><thead><tr><th scope="col">Initiative</th>';
    for (var i = 0; i < W; i++) h += '<th scope="col">' + (i + 1) + (S.qstart ? '<small>' + esc(wkLabel(i)) + '</small>' : '') + '</th>';
    h += '</tr></thead><tbody>';
    ins.forEach(function (a) {
      var kr = krById(a.kr);
      h += '<tr><th scope="row"><b>' + esc(a.name) + '</b><small>' + esc((a.owner || 'No owner') + (kr ? ' · ' + kr.code : '')) + ' · ' + STN[a.st] + '<span class="visually-hidden">, weeks ' + a.s + ' to ' + a.e + '</span></small></th>';
      for (var w = 1; w <= W; w++) h += '<td' + (w >= a.s && w <= a.e ? ' class="on s-' + a.st + '"' : '') + '></td>';
      h += '</tr>';
    });
    h += '</tbody></table></div><ul class="ox-key">' + STS.map(function (s) { return '<li><i class="s-' + s[0] + '"></i>' + s[1] + '</li>'; }).join('') + '</ul>';
    var c = planChecks();
    return h + (c.length ? '<ul class="pe-checks">' + c.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>' : '<p class="pe-ok">✓ Every key result has an initiative and every initiative has an owner.</p>');
  }

  function vRhythm() {
    var h = '<h2>Review rhythm and quarterly scorecard</h2><p class="muted">Plans slip when nobody looks at them. Three short, regular meetings keep the plan alive: a weekly check-in on initiatives, a monthly look at the KPIs, and a quarterly review where you score the key results and set the next quarter\'s.</p><div class="pe-meets">';
    MEETS.forEach(function (m) {
      var v = S.meets[m[0]];
      h += '<section class="pe-meet' + (v.on ? '' : ' off') + '" data-c="' + m[0] + '"><label class="pe-mon"><input type="checkbox" id="pem-on-' + m[0] + '" data-m="on"' + (v.on ? ' checked' : '') + '> <b>' + m[1] + '</b></label>' +
        '<div class="tk-field"><label for="pem-when-' + m[0] + '">When</label><input id="pem-when-' + m[0] + '" data-m="when" maxlength="60" value="' + esc(v.when) + '"></div>' +
        '<div class="tk-field"><label for="pem-len-' + m[0] + '">Length (minutes)</label><input id="pem-len-' + m[0] + '" data-m="len" type="number" min="5" max="480" step="5" value="' + esc(v.len) + '"></div>' +
        '<div class="tk-field"><label for="pem-who-' + m[0] + '">Who attends</label><input id="pem-who-' + m[0] + '" data-m="who" maxlength="120" value="' + esc(v.who) + '"></div>' +
        '<fieldset class="pe-items"><legend>What it covers</legend>' + m[5].map(function (it) { return '<label><input type="checkbox" id="pem-it-' + m[0] + it[0] + '" data-mi="' + it[0] + '"' + (v.items[it[0]] ? ' checked' : '') + '> ' + esc(it[1]) + '</label>'; }).join('') + '</fieldset></section>';
    });
    h += '</div><p class="muted" style="font-size:13.5px">Rules of thumb: keep the weekly check-in standing and to time; look at numbers, not slides; end every meeting with owners and dates.</p>';
    h += '<h3 class="ak-h3">Quarterly review scorecard</h3><p class="muted" style="font-size:14.5px">At the end of the quarter, enter where each key result actually landed. The suggested score is the share of the way from baseline to target, from 0 to 1.0. You can override it, for example for a yes-or-no key result. <b>The usual convention: 0.7 is a good score</b> for a stretch goal; 1.0 every time means the targets were too easy; below 0.4 means something went wrong, and the review should find out what.</p>';
    var kl = krList();
    if (!kl.length) return h + '<p class="tk-empty">Write key results in step 2 first.</p>';
    h += '<p class="tk-swipe">Swipe sideways to see all columns.</p><div class="ox-wwrap"><table class="pe-sct"><thead><tr><th scope="col">Key result</th><th scope="col">Baseline → target</th><th scope="col">Actual</th><th scope="col">Suggested</th><th scope="col">Score</th></tr></thead><tbody>';
    kl.forEach(function (x) {
      var k = x.k, a = autoScore(k);
      h += '<tr data-c="' + k.id + '"><th scope="row"><b>' + x.code + '</b> ' + esc(k.metric || '(no measure)') + '</th><td>' + bt(k) + '</td>' +
        '<td><input type="number" step="any" id="pea' + k.id + '" data-s="act" value="' + esc(k.act) + '" aria-label="' + esc('Actual for ' + x.code) + '"></td><td class="num" id="pesa' + k.id + '">' + (a === '' ? '–' : sc1(a)) + '</td>' +
        '<td><select id="pesc' + k.id + '" data-s="score" aria-label="' + esc('Score for ' + x.code) + '">' + opts([['', 'Use suggested']].concat([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map(function (i) { return [(i / 10).toFixed(1), (i / 10).toFixed(1)]; })), isN(k.score) ? k.score.toFixed(1) : '') + '</select></td></tr>';
    });
    h += '</tbody></table></div><div class="ox-res" id="pe-scres">' + scoreRes() + '</div>';
    return h;
  }
  function scoreRes() {
    var objs = S.objs.filter(objUsed), ov = overall();
    if (!isN(ov)) return '<p class="tk-empty">Enter actuals (or pick scores) to see objective and overall scores.</p>';
    var h = '<div class="pe-scs">' + objs.map(function (o) { var s = objScore(o), bd = band(s); return '<div class="st-' + bd + '"><span>Objective ' + (S.objs.indexOf(o) + 1) + (o.bsc ? ' · ' + BSCN[o.bsc] : '') + '</span><b>' + sc2(s) + '</b><small>' + esc(o.text || '(no objective text)') + '</small><em class="fh-chip c-' + bd + '">' + BANDN[bd] + '</em></div>'; }).join('') +
      '<div class="big st-' + band(ov) + '"><span>Overall</span><b>' + sc2(ov) + '</b><small>Average of the objective scores</small><em class="fh-chip c-' + band(ov) + '">' + BANDN[band(ov)] + '</em></div></div>';
    var all = krList().map(function (x) { return finalScore(x.k); }).filter(isN);
    if (all.length > 1 && all.every(function (x) { return x >= 1; })) h += '<p>Every key result scored 1.0: next quarter, set stretchier targets.</p>';
    return h;
  }

  function vPlan() {
    if (!hasReport()) return '<h2>Execution plan</h2><p class="tk-empty">Write your priorities in step 1, your OKRs in step 2, a KPI tree in step 3 or initiatives in step 4 first.</p>';
    var b = S.biz, kl = krList(), r = tree(), ins = S.inits.filter(initUsed), bal = balance(), ov = overall();
    var h = '<h2>Your execution plan</h2><p class="muted">Everything on one page. Go back to any step to change it; it is saved in this browser.</p>' +
      '<div class="tk-sop"><div class="sop-head"><div><div class="ttl">Execution Plan</div><div class="co">' + esc(b.name || 'Your business') + (b.industry ? ' · ' + esc(b.industry) : '') + ' · ' + esc(b.period || new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long' })) + '</div></div><img src="assets/img/chmltech-logo.png" alt="Chmltech"></div><div class="ox-pb">';
    var pr = S.pri.filter(function (p) { return p.trim(); });
    h += '<div class="sop-sec"><h3>Strategy priorities</h3>' + (pr.length ? '<ol class="ox-90">' + pr.map(function (p) { return '<li>' + esc(p) + '</li>'; }).join('') + '</ol>' : '<p class="tk-empty">Not written yet.</p>') + '</div>';
    h += '<div class="sop-sec"><h3>KPI tree</h3>' + (r.ok ? '<p><b>' + esc(S.tree.name || 'Top outcome') + ':</b> ' + fmtB(r.now, S.tree.unit) + ' now (last 12 months), ' + fmtB(r.tgt, S.tree.unit) + ' at all targets (12-month run rate; ' + fmtD(r.chg, S.tree.unit) + ').</p>' + (isN(r.tgt) ? '' : '<p class="muted">' + ZTGT + '</p>') + (r.best ? '<p><b>Biggest lever:</b> ' + esc(r.best.n.name || 'unnamed driver') + ', ' + fmtE(r.best.n.cur, r.best.n.unit) + ' → ' + fmtE(r.best.n.tgt, r.best.n.unit) + ' (' + fmtD(r.best.d, S.tree.unit) + ' alone).</p>' : '') +
      (r.eff.length > 1 ? '<p class="muted">Next: ' + r.eff.slice(1, 3).filter(function (e) { return isN(e.d); }).map(function (e) { return esc(e.n.name || 'unnamed') + ' ' + fmtD(e.d, S.tree.unit); }).join(' · ') + '</p>' : '') : '<p class="tk-empty">Not used.</p>') + '</div>';
    h += '<div class="sop-sec ox-span"><h3>Objectives and key results</h3>' + (S.objs.some(objUsed) ? '<p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><thead><tr><th scope="col">Objective and key result</th><th scope="col">Baseline → target</th><th scope="col">Owner</th><th scope="col">Due</th><th scope="col">Check</th></tr></thead><tbody>' +
      S.objs.filter(objUsed).map(function (o) {
        var oi = S.objs.indexOf(o);
        return '<tr class="pe-orow"><th scope="row" colspan="5">O' + (oi + 1) + '. ' + esc(o.text || '(no objective text)') + ' <span class="pe-tag">' + (o.bsc ? BSCN[o.bsc] : 'No perspective') + '</span>' + (o.pri && S.pri[o.pri - 1].trim() ? ' <span class="muted" style="font-weight:400">· priority ' + o.pri + '</span>' : '') + '</th></tr>' +
          o.krs.filter(krUsed).map(function (k) { var q = krCheck(k); return '<tr><th scope="row" style="font-weight:400">KR' + (o.krs.indexOf(k) + 1) + ' ' + esc(k.metric || '(no measure)') + '</th><td>' + bt(k) + '</td><td>' + esc(k.owner || 'to be set') + '</td><td>' + esc(k.due || 'to be set') + '</td><td>' + (q.ok ? '<span class="fh-chip c-g">OK</span>' : '<span class="fh-chip c-a">' + q.f.length + ' to fix</span>') + '</td></tr>'; }).join('');
      }).join('') + '</tbody></table></div><p class="ox-sum">' + esc(balMsg(bal)) + '</p>' : '<p class="tk-empty">No objectives yet.</p>') + '</div>';
    h += '<div class="sop-sec ox-span"><h3>90-day initiatives</h3>' + (ins.length ? '<p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><thead><tr><th scope="col">Initiative</th><th scope="col">Key result</th><th scope="col">Owner</th><th scope="col">Weeks</th><th scope="col">Status</th></tr></thead><tbody>' +
      ins.map(function (a) { var kr = krById(a.kr); return '<tr><th scope="row">' + esc(a.name) + '</th><td>' + (kr ? kr.code : '–') + '</td><td>' + esc(a.owner || 'to be set') + '</td><td>' + a.s + (a.e !== a.s ? '–' + a.e : '') + (S.qstart ? '<br><small class="muted">' + esc(wkLabel(a.s - 1)) + ' to ' + esc(wkLabel(a.e - 1)) + '</small>' : '') + '</td><td><span class="pe-st s-' + a.st + '">' + STN[a.st] + '</span></td></tr>'; }).join('') + '</tbody></table></div>' : '<p class="tk-empty">No initiatives yet.</p>') + '</div>';
    var on = MEETS.filter(function (m) { return S.meets[m[0]].on; });
    h += '<div class="sop-sec"><h3>Meeting rhythm</h3>' + (on.length ? '<p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><tbody>' + on.map(function (m) { var v = S.meets[m[0]]; return '<tr><th scope="row">' + m[1] + '</th><td>' + esc(v.when || 'to be set') + ' · ' + v.len + ' min<br><small class="muted">' + esc(v.who || 'attendees to be set') + '</small></td></tr>'; }).join('') + '</tbody></table></div>' : '<p class="tk-empty">No meetings set.</p>') + '</div>';
    h += '<div class="sop-sec"><h3>Risks</h3>' + (S.risks.some(function (x) { return x.text.trim(); }) ? '<ul class="pe-rl">' + S.risks.filter(function (x) { return x.text.trim(); }).map(function (x) { return '<li><b>' + esc(x.text) + '</b><span>' + esc(x.resp || 'Response to be set') + ' · ' + esc(x.owner || 'owner to be set') + '</span></li>'; }).join('') + '</ul>' : '<p class="tk-empty">No risks listed.</p>') + '</div>';
    if (isN(ov)) h += '<div class="sop-sec ox-span"><h3>Quarterly review scores</h3><p>' + S.objs.filter(objUsed).map(function (o) { return 'O' + (S.objs.indexOf(o) + 1) + ' <b>' + sc2(objScore(o)) + '</b>'; }).join(' · ') + ' · overall <b>' + sc2(ov) + '</b> <span class="fh-chip c-' + band(ov) + '">' + BANDN[band(ov)] + '</span></p><p class="muted">0.7 is a good score for a stretch goal.</p></div>';
    h += '<div class="sop-sec ox-span"><h3>The next 90 days</h3><ol class="ox-90">' + next90().map(function (x) { return '<li><b>' + esc(x[0]) + ':</b> ' + esc(x[1]) + '</li>'; }).join('') + '</ol></div>';
    return h + '</div><div class="sop-foot"><span>Made with the Chmltech Strategic Planning &amp; Execution Toolkit · chmltech.com/strategic-planning-execution-toolkit</span><span>Review at day 90</span></div></div>';
  }
  function next90() {
    var r = tree(), wk = S.meets.wk, mo = S.meets.mo, qt = S.meets.qt;
    return [['Week 1', 'share the plan with the whole team: the priorities, the OKRs and who owns what. Put the one-page plan where people see it.'],
      ['Every week', (wk.on ? 'the ' + wk.len + '-minute check-in' + (wk.when ? ' (' + wk.when + ')' : '') : 'a short check-in') + ': each owner gives initiative status; fix anything at risk or off track first.'],
      ['Weeks 4 and 9', (mo.on ? 'the monthly KPI review' : 'a KPI review') + ': actuals against target for each driver' + (r.best ? ', starting with ' + (r.best.n.name || 'your biggest lever') : '') + '; add, stop or re-scope initiatives.'],
      ['Week 13', (qt.on ? 'the quarterly OKR review' : 'a quarterly review') + ': score each key result from 0 to 1.0 (0.7 is good), write down what you learned, and set the next quarter\'s OKRs and 90-day plan.']];
  }

  /* ---------- Events ---------- */
  function go(n) {
    S.done[S.step] = true; S.step = Math.max(0, Math.min(STEPS.length - 1, n)); render();
    var top = document.getElementById('toolkit'); if (top && top.scrollIntoView) top.scrollIntoView({ behavior: 'smooth', block: 'start' });
    var h = $('#pe-pane h2'); if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
    announce('Step ' + (S.step + 1) + ' of ' + STEPS.length + ': ' + STEPS[S.step]);
  }
  function rowKey(el) { var r = el.closest('[data-c]'); return r ? r.getAttribute('data-c') : null; }
  function objOf(el) { var o = null, k = null; S.objs.forEach(function (x) { if (el.closest('[data-c="' + x.id + '"]')) o = x; x.krs.forEach(function (y) { if (el.closest('[data-c="' + y.id + '"]')) { k = y; o = x; } }); }); return { o: o, k: k }; }
  function nodeOf(el) { var id = rowKey(el), r = null; S.tree.kids.forEach(function (n) { if (n.id === id) r = { n: n, p: null }; n.kids.forEach(function (k) { if (k.id === id) r = { n: k, p: n }; }); }); return r; }
  function find(list, el) { var id = rowKey(el); return list.filter(function (x) { return x.id === id; })[0] || null; }
  function hasData() { return !!(S.biz.name || S.pri.some(function (p) { return p.trim(); }) || S.objs.some(objUsed) || leaves().some(function (l) { return isN(l.n.cur) || isN(l.n.tgt); }) || S.inits.length || S.risks.length); }
  var armT = {};
  function arm(btn, label, armed) {
    if (btn.getAttribute('data-sure') === '1') { clearTimeout(armT[btn.id]); btn.textContent = label; btn.removeAttribute('data-sure'); return true; }
    btn.textContent = armed; btn.setAttribute('data-sure', '1');
    armT[btn.id] = setTimeout(function () { btn.textContent = label; btn.removeAttribute('data-sure'); }, 4000);
    return false;
  }
  function focusId(id) { var f = document.getElementById(id); if (f) f.focus(); }
  function refreshOkr(k) {
    if (k) { var q = document.getElementById('peq' + k.id); if (q) q.innerHTML = qHtml(k); }
    var b = document.getElementById('pe-bal'); if (b) b.innerHTML = balHtml();
  }
  function refreshTree() {
    var r = document.getElementById('pe-tres'); if (r) r.innerHTML = treeRes();
    S.tree.kids.forEach(function (n) { var a = document.getElementById('pecv' + n.id), b = document.getElementById('pect' + n.id); if (a) a.textContent = fmtB(nval(n, 'cur'), n.unit); if (b) b.textContent = fmtB(nval(n, 'tgt'), n.unit); var f = document.getElementById('pe-fx' + n.id); if (f) f.textContent = formula(n.name || 'Driver ' + (S.tree.kids.indexOf(n) + 1), n.op, n.kids); });
    var f0 = document.getElementById('pe-fx0'); if (f0) f0.textContent = formula(S.tree.name, S.tree.op, S.tree.kids);
  }
  function refreshGantt() { var g = document.getElementById('pe-gantt'); if (g) g.innerHTML = ganttHtml(); }
  function treeHasValues() { return leaves().some(function (l) { return isN(l.n.cur) || isN(l.n.tgt); }) || !!S.tree.name.trim() && S.tree.name !== tplProfit().name; }
  root.addEventListener('click', function (e) {
    var t = e.target.closest('button'); if (!t) return;
    var a = t.getAttribute('data-act'), x;
    if (t.hasAttribute('data-go')) return go(+t.getAttribute('data-go'));
    if (t.id === 'pe-next') return go(S.step + 1);
    if (t.id === 'pe-back') return go(S.step - 1);
    if (t.id === 'pe-example') { if (!hasData() || arm(t, 'Try it with an example', 'Click again to replace your answers')) { S = example(); render(); announce('Example loaded: Pacific Harbour Supply'); } return; }
    if (t.id === 'pe-reset') { if (arm(t, 'Start over', 'Click again to clear everything')) { S = blank(); render(); announce('All answers cleared'); } return; }
    if (t.id === 'pe-import') { var bp = bsPriorities(); if (!S.pri.some(function (p) { return p.trim(); }) || arm(t, t.textContent, 'Click again to replace your priorities')) { for (var i = 0; i < 3; i++) S.pri[i] = bp[i] || ''; render(); focusId('pe-pri0'); announce(bp.length + ' priorities brought in from the Business Strategy Toolkit'); } return; }
    if (t.hasAttribute('data-tpl')) { var tk = t.getAttribute('data-tpl'); if (!has(TPL, tk)) return; if (!treeHasValues() || arm(t, TPL[tk][0], 'Click again to replace your tree')) { S.tree = TPL[tk][1](); render(); focusId('pe-tname'); announce(TPL[tk][0] + ' template loaded'); } return; }
    if (a === 'oadd' && S.objs.length < 3) { var no = newObj(); S.objs.push(no); render(); focusId('peo' + no.id); announce('Objective added'); return; }
    if (a === 'odel' && (x = objOf(t)).o && S.objs.length > 1) { var gone = {}; x.o.krs.forEach(function (k) { gone[k.id] = 1; }); S.inits.forEach(function (i2) { if (gone[i2.kr]) i2.kr = ''; }); S.objs = S.objs.filter(function (o) { return o !== x.o; }); render(); var ab = $('[data-act="oadd"]'); if (ab) ab.focus(); else focusId('peo' + S.objs[0].id); announce('Objective removed'); return; }
    if (a === 'kadd' && (x = objOf(t)).o && x.o.krs.length < 3) { var nk = newKr(); x.o.krs.push(nk); render(); focusId('pem' + nk.id); announce('Key result added'); return; }
    if (a === 'kdel' && (x = objOf(t)).k && x.o.krs.length > 1) { S.inits.forEach(function (i2) { if (i2.kr === x.k.id) i2.kr = ''; }); x.o.krs = x.o.krs.filter(function (k) { return k !== x.k; }); render(); var kb = $('[data-c="' + x.o.id + '"] [data-act="kadd"]'); if (kb) kb.focus(); else focusId('pem' + x.o.krs[x.o.krs.length - 1].id); announce('Key result removed'); return; }
    if (a === 'nadd' && S.tree.kids.length < 4) { var nn = node('', '$', 'p', 'val', []); S.tree.kids.push(nn); render(); focusId('pen' + nn.id); announce('Driver added'); return; }
    if (a === 'kidadd' && (x = nodeOf(t)) && !x.p && x.n.kids.length < 4) { var nl = leaf('', x.n.op === 'mul' ? '#' : '$'); x.n.kids.push(nl); render(); focusId('pen' + nl.id); announce('Driver added'); return; }
    if (a === 'ndel' && (x = nodeOf(t))) {
      if (x.p) { if (x.p.kids.length < 2) return; x.p.kids = x.p.kids.filter(function (k) { return k !== x.n; }); render(); focusId('pen' + x.p.kids[x.p.kids.length - 1].id); }
      else { if (S.tree.kids.length < 2) return; S.tree.kids = S.tree.kids.filter(function (k) { return k !== x.n; }); render(); focusId('pen' + S.tree.kids[S.tree.kids.length - 1].id); }
      announce('Driver removed'); return;
    }
    if (a === 'iadd' && S.inits.length < 8) { var ni = { id: nid(), name: '', kr: '', owner: '', s: 1, e: 4, st: 'ns' }; S.inits.push(ni); render(); focusId('pei' + ni.id); announce('Initiative added'); return; }
    if (a === 'idel' && (x = find(S.inits, t))) { S.inits = S.inits.filter(function (i2) { return i2 !== x; }); render(); var ib = $('[data-act="iadd"]'); if (ib) ib.focus(); announce('Initiative removed'); return; }
    if (a === 'radd' && S.risks.length < 3) { var nr = { id: nid(), text: '', resp: '', owner: '' }; S.risks.push(nr); render(); focusId('per' + nr.id); announce('Risk added'); return; }
    if (a === 'rdel' && (x = find(S.risks, t))) { S.risks = S.risks.filter(function (r) { return r !== x; }); render(); var rb = $('[data-act="radd"]'); if (rb) rb.focus(); announce('Risk removed'); return; }
  });
  function bad(t, keep, msg) { t.value = keep; announce(msg); }
  function rangeMsg(v) { return isFinite(parseFloat(v)) ? 'Use a number between −1,000,000,000,000 and 1,000,000,000,000; kept the previous value.' : 'Enter a number; kept the previous value.'; }
  function fixShown(t, v) { if (v !== '' && parseFloat(t.value) !== v) t.value = String(v); }
  var NUMMSG = 'Enter digits only, for example 1400000, with no commas or $ sign. Kept the previous value.';
  root.addEventListener('change', function (e) {
    var t = e.target, x, v;
    if (t.hasAttribute('data-b')) { var bf = t.getAttribute('data-b'); S.biz[bf] = bf === 'name' ? str(t.value, 120) : bf === 'period' ? str(t.value, 60) : bf === 'industry' ? pick(t.value, INDS, '') : pick(t.value, SIZES, ''); save(); return; }
    if (t.hasAttribute('data-pri')) { var pi = +t.getAttribute('data-pri'); if (pi >= 0 && pi < 3) { S.pri[pi] = str(t.value, 160); save(); } return; }
    if (t.hasAttribute('data-o') && (x = objOf(t)).o) {
      var of = t.getAttribute('data-o');
      if (of === 'text') x.o.text = str(t.value, 160); else if (of === 'bsc') x.o.bsc = pick(t.value, ['fin', 'cus', 'int', 'lrn'], ''); else if (of === 'pri') { var p = parseInt(t.value, 10); x.o.pri = p >= 1 && p <= 3 ? p : 0; }
      save(); refreshOkr(); if (of === 'bsc') announce(balMsg(balance())); return;
    }
    if (t.hasAttribute('data-k') && (x = objOf(t)).k) {
      var kf = t.getAttribute('data-k');
      if (kf === 'base' || kf === 'tgt') {
        if (t.validity && t.validity.badInput) { bad(t, x.k[kf], NUMMSG); return; }
        v = num(t.value, -MAXN, MAXN); if (t.value !== '' && v === '') { bad(t, x.k[kf], rangeMsg(t.value)); return; }
        x.k[kf] = v; fixShown(t, v);
      } else if (kf === 'unit') x.k.unit = pick(t.value, UNITS, '#');
      else x.k[kf] = str(t.value, { metric: 120, owner: 80, due: 40 }[kf] || 80);
      save(); refreshOkr(x.k);
      if (kf === 'base' || kf === 'tgt') { var q = krCheck(x.k); announce(q.ok ? 'Key result passes all checks' : q.f.length + ' things to fix on this key result'); }
      return;
    }
    if (t.hasAttribute('data-t')) {
      var tf = t.getAttribute('data-t');
      if (tf === 'name') { S.tree.name = str(t.value, 80); save(); refreshTree(); return; }
      if (tf === 'unit') S.tree.unit = pick(t.value, UNITS, '$'); else if (tf === 'dir') S.tree.dir = t.value === '-1' ? -1 : 1; else if (tf === 'op') S.tree.op = t.value === 'mul' ? 'mul' : 'add';
      render(); return;
    }
    if (t.hasAttribute('data-n') && (x = nodeOf(t))) {
      var nf = t.getAttribute('data-n');
      if (nf === 'cur' || nf === 'tgt') {
        if (t.validity && t.validity.badInput) { bad(t, x.n[nf], NUMMSG); return; }
        v = num(t.value, -MAXN, MAXN); if (t.value !== '' && v === '') { bad(t, x.n[nf], rangeMsg(t.value)); return; }
        x.n[nf] = v; fixShown(t, v); save(); refreshTree(); var r = tree(); if (r.ok) announce((S.tree.name || 'Top outcome') + ' now ' + fmtB(r.now, S.tree.unit) + ', at targets ' + fmtB(r.tgt, S.tree.unit) + (r.best ? '. Biggest lever: ' + (r.best.n.name || 'unnamed driver') : '')); return;
      }
      if (nf === 'name') { x.n.name = str(t.value, 80); save(); refreshTree(); return; }
      if (nf === 'sign') x.n.sign = t.value === 'n' ? 'n' : 'p';
      else if (nf === 'unit') x.n.unit = pick(t.value, UNITS, '$');
      else if (nf === 'op' && !x.p) { x.n.op = pick(t.value, ['val', 'add', 'mul'], 'val'); if (x.n.op !== 'val' && !x.n.kids.length) x.n.kids = [leaf('', x.n.op === 'mul' ? '#' : '$'), leaf('', x.n.op === 'mul' ? '#' : '$')]; }
      render(); return;
    }
    if (t.id === 'pe-qstart') { S.qstart = okDate(t.value) ? t.value : ''; save(); refreshGantt(); return; }
    if (t.hasAttribute('data-i') && (x = find(S.inits, t))) {
      var inf = t.getAttribute('data-i');
      if (inf === 's' || inf === 'e') {
        var w = parseInt(t.value, 10); if (!(w >= 1 && w <= W)) return; x[inf] = w;
        if (x.e < x.s) { if (inf === 's') x.e = x.s; else x.s = x.e; var o2 = document.getElementById((inf === 's' ? 'pee' : 'pes') + x.id); if (o2) o2.value = String(inf === 's' ? x.e : x.s); announce('End week cannot be before start week: adjusted to weeks ' + x.s + ' to ' + x.e); }
      } else if (inf === 'st') x.st = pick(t.value, ['ns', 'ok', 'risk', 'off', 'done'], 'ns');
      else if (inf === 'kr') x.kr = krById(t.value) ? t.value : '';
      else x[inf] = str(t.value, inf === 'name' ? 140 : 80);
      save(); refreshGantt(); return;
    }
    if (t.hasAttribute('data-r') && (x = find(S.risks, t))) { var rf = t.getAttribute('data-r'); x[rf] = str(t.value, { text: 140, resp: 160, owner: 80 }[rf] || 80); save(); return; }
    if ((t.hasAttribute('data-m') || t.hasAttribute('data-mi')) && (x = rowKey(t)) && has(S.meets, x)) {
      var m = S.meets[x], mf = t.getAttribute('data-m');
      if (t.hasAttribute('data-mi')) { var it = t.getAttribute('data-mi'), def = MEETS.filter(function (z) { return z[0] === x; })[0]; if (def && def[5].some(function (z) { return z[0] === it; })) { if (t.checked) m.items[it] = true; else delete m.items[it]; } save(); return; }
      if (mf === 'on') { m.on = t.checked; var sec = t.closest('.pe-meet'); if (sec) sec.classList.toggle('off', !m.on); announce(m.on ? 'Meeting added to your rhythm' : 'Meeting removed from your rhythm'); }
      else if (mf === 'len') { if (t.validity && t.validity.badInput) { bad(t, m.len, 'Enter minutes as digits, 5 to 480.'); return; } v = num(t.value, 5, 480); if (v === '') { bad(t, m.len, 'Length must be 5 to 480 minutes; kept the previous value.'); return; } m.len = Math.round(v); t.value = m.len; }
      else if (mf === 'when' || mf === 'who') m[mf] = str(t.value, mf === 'when' ? 60 : 120);
      save(); return;
    }
    if (t.hasAttribute('data-s') && (x = objOf(t)).k) {
      if (t.getAttribute('data-s') === 'act') {
        if (t.validity && t.validity.badInput) { bad(t, x.k.act, NUMMSG); return; }
        v = num(t.value, -MAXN, MAXN); if (t.value !== '' && v === '') { bad(t, x.k.act, rangeMsg(t.value)); return; }
        x.k.act = v; fixShown(t, v);
      } else { var sv = num(t.value, 0, 1); x.k.score = sv === '' ? '' : Math.round(sv * 10) / 10; }
      save(); var sa = document.getElementById('pesa' + x.k.id); if (sa) { var au = autoScore(x.k); sa.textContent = au === '' ? '–' : sc1(au); }
      var sr = document.getElementById('pe-scres'); if (sr) sr.innerHTML = scoreRes();
      var fs = finalScore(x.k); announce(isN(fs) ? 'Score ' + sc1(fs) + (isN(overall()) ? '. Overall ' + sc2(overall()) : '') : 'Not scored yet'); return;
    }
  });
  root.addEventListener('input', function (e) {
    var t = e.target, x;
    if (t.getAttribute('data-b') === 'name') { S.biz.name = str(t.value, 120); save(); return; }
    if (t.getAttribute('data-b') === 'period') { S.biz.period = str(t.value, 60); save(); return; }
    if (t.hasAttribute('data-pri')) { var pi = +t.getAttribute('data-pri'); if (pi >= 0 && pi < 3) { S.pri[pi] = str(t.value, 160); save(); } return; }
    if (t.getAttribute('data-o') === 'text' && (x = objOf(t)).o) { x.o.text = str(t.value, 160); save(); refreshOkr(); return; }
    var kf = t.getAttribute('data-k');
    if ((kf === 'metric' || kf === 'owner' || kf === 'due') && (x = objOf(t)).k) { x.k[kf] = str(t.value, { metric: 120, owner: 80, due: 40 }[kf]); save(); refreshOkr(x.k); return; }
    if (t.getAttribute('data-t') === 'name') { S.tree.name = str(t.value, 80); save(); refreshTree(); return; }
    if (t.getAttribute('data-n') === 'name' && (x = nodeOf(t))) { x.n.name = str(t.value, 80); save(); refreshTree(); return; }
    var inf = t.getAttribute('data-i');
    if ((inf === 'name' || inf === 'owner') && (x = find(S.inits, t))) { x[inf] = str(t.value, inf === 'name' ? 140 : 80); save(); refreshGantt(); return; }
    var rf = t.getAttribute('data-r');
    if (rf && (x = find(S.risks, t))) { x[rf] = str(t.value, { text: 140, resp: 160, owner: 80 }[rf] || 80); save(); return; }
    var mf = t.getAttribute('data-m');
    if ((mf === 'when' || mf === 'who') && (x = rowKey(t)) && has(S.meets, x)) { S.meets[x][mf] = str(t.value, mf === 'when' ? 60 : 120); save(); }
  });

  /* ---------- Example (fictional; the distributor from the Working capital and Profitability series and the Market & Customer Toolkit:
     $20M revenue = about 1,400 accounts x 28.6 orders a year (about 40,000 orders) x $500 average order; 25% gross margin; $4.0M opex; EBITDA about $1.0M.
     Tree: now = last 12 months; targets = the 12-month run rate if the Q1 key results hold, so key result and tree targets match.) ---------- */
  function example() {
    var x = blank();
    x.biz = { name: 'Pacific Harbour Supply (example)', industry: 'Distribution and wholesale', size: '10–49', period: 'Q1 2027 (January to March)' };
    x.pri = ['Sell more to the 1,400 accounts we already have', 'Raise margin on small orders and fasteners', 'Free cash tied up in stock and receivables'];
    var K = function (id, metric, unit, b, t, owner, due, act, score) { return { id: id, metric: metric, unit: unit, base: b, tgt: t, owner: owner, due: due, act: act, score: score === undefined ? '' : score }; };
    var D = '31 March 2027';
    x.objs = [
      { id: 'xo1', text: 'Grow profit from the accounts we already serve', bsc: 'fin', pri: 1, krs: [K('xk11', 'Gross margin (Q1)', '%', 25, 25.2, 'Controller', D, 25.14), K('xk12', 'Orders per account per year (Q1 run rate)', '#', 28.6, 29.1, 'Sales manager', D, 28.95), K('xk13', 'Average order value (Q1)', '$', 500, 505, 'Sales manager', D, 503)] },
      { id: 'xo2', text: 'Be the easiest MRO supplier in the Lower Mainland to reorder from', bsc: 'cus', pri: 1, krs: [K('xk21', 'Active accounts (bought in the last 12 months)', '#', 1400, 1415, 'Sales manager', D, 1411), K('xk22', 'On-time, in-full deliveries (Q1)', '%', 92, 95, 'Warehouse manager', D, 94), K('xk23', 'Launch the online reorder portal', '#', '', '', 'Operations manager', D, '', 1)] },
      { id: 'xo3', text: 'Free the cash tied up in stock and receivables', bsc: 'int', pri: 3, krs: [K('xk31', 'Inventory days (DIO) at 31 March', 'days', 60, 55, 'Purchasing lead', D, 56), K('xk32', 'Receivable days (DSO) at 31 March', 'days', 45, 41, 'Controller', D, 43)] }
    ];
    x.tree = tplProfit();
    var g = x.tree.kids[0].kids, o = x.tree.kids[1].kids;
    [[1400, 1415], [28.6, 29.1], [500, 505], [25, 25.2]].forEach(function (v, i) { g[i].cur = v[0]; g[i].tgt = v[1]; });
    [[1400000, 1410000], [1300000, 1320000], [1300000, 1300000]].forEach(function (v, i) { o[i].cur = v[0]; o[i].tgt = v[1]; });
    var I = function (id, name, kr, owner, s, e, st) { return { id: id, name: name, kr: kr, owner: owner, s: s, e: e, st: st }; };
    x.inits = [
      I('xi1', 'Set a $150 minimum order value and a small-order fee', 'xk13', 'Sales manager', 1, 4, 'ok'),
      I('xi2', 'Cross-sell safety and tool lines to the top 200 fastener accounts', 'xk12', 'Inside sales lead', 2, 12, 'ok'),
      I('xi3', 'Pass supplier price increases through within 30 days', 'xk11', 'Controller', 1, 6, 'risk'),
      I('xi4', 'Win-back calls to 150 accounts that stopped ordering', 'xk21', 'Sales manager', 3, 13, 'ns'),
      I('xi5', 'Pick-and-pack checks and a daily late-order huddle', 'xk22', 'Warehouse manager', 1, 8, 'ok'),
      I('xi6', 'Build and launch the online reorder portal', 'xk23', 'Operations manager', 2, 10, 'ok'),
      I('xi7', 'Clear 12-month non-movers and set reorder points for A items', 'xk31', 'Purchasing lead', 1, 13, 'ok'),
      I('xi8', 'Call on day 1 overdue; card and EFT payment on every invoice', 'xk32', 'Controller', 1, 6, 'done')
    ];
    x.qstart = '2027-01-04';
    x.risks = [{ id: 'xr1', text: 'The minimum order value loses small accounts to big-box stores', resp: 'Waive it for the top 50 accounts; review lost accounts every week', owner: 'Sales manager' },
      { id: 'xr2', text: 'Warehouse short-staffed during the spring rush', resp: 'Cross-train two inside sales staff on picking', owner: 'Warehouse manager' },
      { id: 'xr3', text: 'The portal vendor delivers late', resp: 'Fixed go-live date in the contract; weekly vendor call', owner: 'Operations manager' }];
    x.step = 1; x.done = { 0: true };
    return x;
  }

  /* ---------- Emailed report (main.js sends the form to the report worker with report_kind=execplan) ---------- */
  function reportSecs() {
    var secs = [], n = 1, r = tree(), ins = S.inits.filter(initUsed), ov = overall(), U = S.tree.unit;
    var pr = S.pri.filter(function (p) { return p.trim(); });
    secs.push([(n++) + '. Strategy priorities', pr.length ? pr.map(function (p) { return '- ' + p; }).join('\n') : 'Not written yet. The Business Strategy Toolkit helps you set them: ' + SITE + 'business-strategy-toolkit']);
    secs.push([(n++) + '. Objectives and key results' + (S.biz.period ? ': ' + S.biz.period : ''), S.objs.some(objUsed) ? S.objs.filter(objUsed).map(function (o) {
      var oi = S.objs.indexOf(o);
      return 'O' + (oi + 1) + '. ' + (o.text || '(no objective text)') + ' [' + (o.bsc ? BSCN[o.bsc] : 'no perspective') + (o.pri && S.pri[o.pri - 1].trim() ? '; priority ' + o.pri : '') + ']\n' +
        o.krs.filter(krUsed).map(function (k) { var q = krCheck(k); return '- KR' + (o.krs.indexOf(k) + 1) + ': ' + (k.metric || '(no measure)') + ', ' + bt(k).replace(' → ', ' to ') + '. Owner: ' + (k.owner || 'to be set') + '. Due: ' + (k.due || 'to be set') + '.' + (q.ok ? ' Passes all checks.' : ' To fix: ' + q.f.join(' ')); }).join('\n');
    }).join('\n\n') + '\n\n' + balMsg(balance()) : 'No objectives yet.']);
    secs.push([(n++) + '. KPI tree', r.ok ? (S.tree.name || 'Top outcome') + ': ' + fmtB(r.now, U) + ' now (last 12 months), ' + fmtB(r.tgt, U) + ' at all targets (12-month run rate; ' + fmtD(r.chg, U) + ').' + (isN(r.tgt) ? '' : ' ' + ZTGT) + '\n' + formula(S.tree.name, S.tree.op, S.tree.kids) + '\n' +
      S.tree.kids.filter(function (k) { return k.op !== 'val'; }).map(function (k, i) { return formula(k.name || 'Driver', k.op, k.kids); }).join('\n') + '\n' +
      (r.eff.length ? 'Effect of each driver on its own (the rest held where they are now):\n' + r.eff.filter(function (e) { return isN(e.d); }).map(function (e) { return '- ' + (e.n.name || 'unnamed driver') + ': ' + fmtE(e.n.cur, e.n.unit) + ' to ' + fmtE(e.n.tgt, e.n.unit) + ', ' + fmtD(e.d, U); }).join('\n') : 'Add targets to see each driver\'s effect.') +
      (r.best ? '\nBiggest lever: ' + (r.best.n.name || 'unnamed driver') + ' (' + fmtD(r.best.d, U) + ' on its own).' : '') : 'Not used.']);
    secs.push([(n++) + '. 90-day plan', ins.length ? ins.map(function (a) { var kr = krById(a.kr); return '- ' + a.name + (kr ? ' (' + kr.code + ')' : '') + '. Owner: ' + (a.owner || 'to be set') + '. Weeks ' + a.s + (a.e !== a.s ? ' to ' + a.e : '') + (S.qstart ? ' (' + wkLabel(a.s - 1) + ' to ' + wkLabel(a.e - 1) + ')' : '') + '. ' + STN[a.st] + '.'; }).join('\n') +
      (planChecks().length ? '\nChecks: ' + planChecks().join(' ') : '') : 'No initiatives yet.']);
    var rk = S.risks.filter(function (x) { return x.text.trim(); });
    secs.push([(n++) + '. Risks', rk.length ? rk.map(function (x) { return '- ' + x.text + '. Response: ' + (x.resp || 'to be set') + '. Owner: ' + (x.owner || 'to be set') + '.'; }).join('\n') : 'No risks listed.']);
    var on = MEETS.filter(function (m) { return S.meets[m[0]].on; });
    secs.push([(n++) + '. Meeting rhythm', on.length ? on.map(function (m) { var v = S.meets[m[0]]; var its = m[5].filter(function (i) { return v.items[i[0]]; }).map(function (i) { return i[1]; }); return '- ' + m[1] + ': ' + (v.when || 'time to be set') + ', ' + v.len + ' minutes. Who: ' + (v.who || 'to be set') + '.' + (its.length ? ' Covers: ' + its.join('; ') + '.' : ''); }).join('\n') : 'No meetings set.']);
    if (isN(ov)) secs.push([(n++) + '. Quarterly review scores', krList().map(function (x) { var f = finalScore(x.k); return '- ' + x.code + ' ' + (x.k.metric || '') + ': ' + (isN(x.k.act) ? 'actual ' + fmtE(x.k.act, x.k.unit) + ', ' : '') + 'score ' + (isN(f) ? sc1(f) : 'not scored'); }).join('\n') + '\n' +
      S.objs.filter(objUsed).map(function (o) { return 'Objective ' + (S.objs.indexOf(o) + 1) + ': ' + sc2(objScore(o)); }).join('; ') + '. Overall: ' + sc2(ov) + ' (' + BANDN[band(ov)].toLowerCase() + '). Convention: 0.7 is a good score for a stretch goal; 1.0 every time means the targets were too easy.']);
    secs.push([(n++) + '. The next 90 days', next90().map(function (x) { return '- ' + x[0] + ': ' + x[1]; }).join('\n')]);
    secs.push([(n++) + '. Further reading', ['- Communicating goals: scorecards and a meeting rhythm ' + SITE + 'post/effective-communication-of-goals-and-performance', '- 50 business KPIs with formulas and examples ' + SITE + 'post/50-must-track-kpis-for-business-success-from-finance-to-product-development',
      '- Measuring AI: the KPIs that matter and the 90-day review ' + SITE + 'post/measuring-ai-kpis-and-the-90-day-review', '- Business dashboards for small business owners ' + SITE + 'post/boost-performance-with-effective-dashboard-strategies-for-entrepreneurs',
      '- Business Strategy Toolkit ' + SITE + 'business-strategy-toolkit', '- Corporate Strategy & Growth Toolkit ' + SITE + 'corporate-strategy-growth-toolkit', '- Market & Customer Toolkit ' + SITE + 'market-customer-toolkit'].join('\n')]);
    secs.push([(n++) + '. Important', 'This is a planning aid based on your answers. The quality, balance and scoring checks are rules of thumb, and the KPI tree holds all other drivers fixed, so its effects are estimates, not forecasts. It is not legal, financial or tax advice.']);
    return secs;
  }
  function loadJsPDF() {
    if (window.jspdf) return Promise.resolve(window.jspdf);
    return new Promise(function (ok, no) { var sc = document.createElement('script'); sc.src = 'assets/js/vendor/jspdf.umd.min.js'; sc.onload = function () { window.jspdf ? ok(window.jspdf) : no(); }; sc.onerror = no; document.head.appendChild(sc); });
  }
  function logoData() { var im = document.querySelector('.brand img'); if (!im || !im.naturalWidth) return null; try { var c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight; c.getContext('2d').drawImage(im, 0, 0); return { d: c.toDataURL('image/png'), r: im.naturalWidth / im.naturalHeight }; } catch (e) { return null; } }
  function pdfTxt(x) { return String(x).replace(/→/g, 'to').replace(/[\u2212]/g, '-').replace(/×/g, 'x').replace(/÷/g, '/').replace(/✓/g, '').replace(/[^\x00-\xff–—‘’“”•…€™]/g, ''); }
  function makePdf() {
    if (!hasReport()) return Promise.reject(new Error('empty'));
    var secs = reportSecs();
    return loadJsPDF().then(function (J) {
      var doc = new J.jsPDF({ unit: 'mm', format: 'a4' }), Wp = 210, M = 18, CW = Wp - 2 * M, y = 0, logo = logoData();
      var NAVY = [11, 42, 90], MUT = [90, 100, 117], LINE = [214, 220, 230], BLUE = [11, 111, 164];
      var who = String((document.getElementById('pe-rname') || {}).value || '').trim(), co = String((document.getElementById('pe-rco') || {}).value || '').trim();
      var date = new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' });
      function col(c) { doc.setTextColor(c[0], c[1], c[2]); }
      function head() { if (logo) doc.addImage(logo.d, 'PNG', M, 9, 12 * logo.r, 12, 'chmllogo', 'FAST'); doc.setFont('helvetica', 'normal'); doc.setFontSize(8.5); col(MUT);
        doc.text('Strategic Planning & Execution Toolkit  |  Execution Plan', Wp - M, 15, { align: 'right' }); doc.text(date, Wp - M, 19, { align: 'right' });
        doc.setDrawColor(NAVY[0], NAVY[1], NAVY[2]); doc.setLineWidth(0.6); doc.line(M, 24, Wp - M, 24); y = 32; }
      function room(h) { if (y + h > 274) { doc.addPage(); head(); } }
      function para(t, o) { o = o || {}; var size = o.size || 9.4, lh = size * 0.46, x = M + (o.ind || 0), w = CW - (o.ind || 0);
        doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal'); var lines = doc.splitTextToSize(pdfTxt(t), w - (o.hang || 0));
        room(lh * lines.length + 1); doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal');
        lines.forEach(function (ln, i) { col(o.color || [40, 48, 62]); doc.text(ln, x + (i && o.hang ? o.hang : 0), y); y += lh; }); }
      head();
      doc.setFillColor(NAVY[0], NAVY[1], NAVY[2]); doc.rect(M, y - 4, CW, 30, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(21); doc.setTextColor(255, 255, 255); doc.text('Your Execution Plan', M + 7, y + 7);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(10.5);
      doc.text(pdfTxt('Prepared for ' + ([who, S.biz.name || co].filter(Boolean).join(', ') || 'your business')).slice(0, 95), M + 7, y + 15);
      doc.text(pdfTxt([S.biz.period, S.biz.industry, S.biz.size ? S.biz.size + ' employees' : '', date].filter(Boolean).join('  |  ')).slice(0, 100), M + 7, y + 21);
      y += 34;
      secs.forEach(function (sec) {
        room(26); y += 2; doc.setFont('helvetica', 'bold'); doc.setFontSize(12.5); col(NAVY); doc.text(pdfTxt(sec[0]), M, y);
        doc.setDrawColor(LINE[0], LINE[1], LINE[2]); doc.setLineWidth(0.3); doc.line(M, y + 2, Wp - M, y + 2); y += 7.5;
        String(sec[1]).split('\n').forEach(function (ln) {
          if (!ln.trim()) { y += 2; return; }
          var t = pdfTxt(ln);
          if (/^- /.test(t)) { var uu = /(https?:\/\/\S+)$/.exec(t); para('•  ' + (uu ? t.slice(2, uu.index).replace(/\s+$/, '') : t.slice(2)), { ind: 2, hang: 4 });
            if (uu) { room(6); doc.setFontSize(9); doc.setFont('helvetica', 'bold'); doc.setTextColor(BLUE[0], BLUE[1], BLUE[2]); doc.textWithLink(uu[1].replace('https://', ''), M + 6, y, { url: uu[1] }); y += 4.5; } return; }
          para(t.trim(), { bold: /^O\d\. /.test(t) });
        });
        y += 1.5;
      });
      room(30); y += 4; doc.setFillColor(232, 238, 247); doc.rect(M, y, CW, 20, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(11); col(NAVY); doc.text('Make the plan happen', M + 6, y + 8);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(9.5); doc.text('Free 30-minute execution planning review:  www.chmltech.com/book   |   info@chmltech.com', M + 6, y + 14.5);
      doc.link(M, y, CW, 20, { url: SITE + 'book' });
      var np = doc.getNumberOfPages();
      for (var i = 1; i <= np; i++) { doc.setPage(i); doc.setDrawColor(LINE[0], LINE[1], LINE[2]); doc.setLineWidth(0.3); doc.line(M, 283, Wp - M, 283); doc.setFont('helvetica', 'normal'); doc.setFontSize(8); col(MUT);
        doc.text('Chmltech Ltd.  |  Vancouver, BC  |  www.chmltech.com', M, 288); doc.text('Page ' + i + ' of ' + np, Wp - M, 288, { align: 'right' }); }
      doc.setProperties({ title: 'Your Execution Plan — Chmltech', author: 'Chmltech Ltd.', subject: 'Strategic Planning & Execution Toolkit report' });
      var slug = (S.biz.name || co || 'Report').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^A-Za-z0-9]+/g, '_').replace(/^_|_$/g, '').slice(0, 40) || 'Report';
      return { doc: doc, file: 'Chmltech_Execution_Plan_' + slug + '.pdf' };
    });
  }
  window.ChmlReportText = function () { return hasReport() ? (S.biz.name ? 'Business: ' + S.biz.name + '\n' : '') + (S.biz.size ? 'Employees: ' + S.biz.size + '\n' : '') + '\n' + reportSecs().map(function (x) { return x[0] + '\n' + x[1]; }).join('\n\n') : ''; };
  window.ChmlReportIndustry = function () { return S.biz.industry || ''; };
  window.ChmlReportPdf = function () { return makePdf().then(function (o) { return { blob: o.doc.output('blob'), file: o.file }; }); };
  if (/[?&]petest=1/.test(location.search)) window.ChmlPETest = { pdf: makePdf, text: window.ChmlReportText, tree: tree, overall: overall, objScore: function (i) { return objScore(S.objs[i]); }, krCheck: function (oi, ki) { return krCheck(S.objs[oi].krs[ki]); }, balance: balance, autoScore: function (oi, ki) { return autoScore(S.objs[oi].krs[ki]); }, state: function () { return S; } };

  render();
})();
