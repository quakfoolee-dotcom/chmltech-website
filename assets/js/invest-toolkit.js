/* Chmltech Investment Business Case Toolkit — V2 (draft, red-team fixes)
   Steps: 0 Start here (business, project, the decision)
          1 Cash flows and returns (cost, benefits, running costs, salvage, life, discount rate, optional tax: NPV, IRR, paybacks, ROI)
          2 Scenarios and sensitivity (best / likely / worst; tornado of NPV for ±20% on each driver; break-even benefit)
          3 Funding offsets (grant, tax credit, term loan: NPV and payback with and without funding)
          4 Business case plan (summary, risks and mitigations, go/no-go checklist, recommendation, next 90 days; emailed report)
   Answers stay in this browser (localStorage, if allowed). The emailed report uses report_kind=invest. */
(function () {
  'use strict';
  var root = document.getElementById('iv');
  if (!root) return;
  var KEY = 'chm_invest_toolkit_v1';
  var SITE = 'https://www.chmltech.com/';
  var STEPS = ['Start here', 'Cash flows and returns', 'Scenarios and sensitivity', 'Funding offsets', 'Business case plan'];
  var INDS = ['Manufacturing', 'Distribution and wholesale', 'Construction and trades', 'Retail and e-commerce', 'Food and beverage', 'Professional services', 'Technology', 'Health care', 'Other'];
  var SIZES = ['1–9', '10–49', '50–99', '100–499'];
  var TYPES = ['Equipment or machinery', 'Automation or robotics', 'Software or IT system', 'Building or facility upgrade', 'Vehicles or fleet', 'Other'];
  var MAXM = 1e10;
  /* key, label, hint, min, max, integer, group */
  var CF = [
    ['eq', 'Equipment', 'Purchase price, delivered', 0, MAXM, 0, 'c'],
    ['inst', 'Installation and integration', 'Site work, wiring, guarding, programming', 0, MAXM, 0, 'c'],
    ['train', 'Training and start-up', 'Training, trial runs, output lost while starting up', 0, MAXM, 0, 'c'],
    ['oth', 'Other one-time costs', 'Fixtures, permits, contingency', 0, MAXM, 0, 'c'],
    ['sav', 'Yearly savings', 'Labour, scrap and rework, energy, outsourcing you stop paying', 0, MAXM, 0, 'b'],
    ['mar', 'Extra margin from added sales', 'Contribution margin on the extra sales, not the revenue', 0, MAXM, 0, 'b'],
    ['run', 'Yearly running costs', 'Maintenance, service contract, energy, licences, consumables', 0, MAXM, 0, 'b'],
    ['ramp', 'First-year benefit (% of full)', 'New equipment rarely delivers from day one; 100 = full benefit in year 1', 0, 100, 0, 'b'],
    ['salv', 'Salvage value at the end', 'What you could sell it for in the last year', 0, MAXM, 0, 'b'],
    ['life', 'Project life (years)', '1 to 10 years', 1, 10, 1, 'm'],
    ['rate', 'Discount rate (cost of capital, %)', 'Your borrowing rate or the return you expect; 10% is a common rule of thumb', 0, 50, 0, 'm'],
    ['tax', 'Income tax rate (%, optional)', 'Blank = before tax', 0, 60, 0, 'm'],
    ['target', 'Payback you would accept (years, optional)', 'Many SMEs look for 3 to 5 years (a rule of thumb)', 0, 30, 0, 'm']
  ];
  var CFD = { ramp: 100, life: 10, rate: 10 };
  var FD = [
    ['gpct', 'Grant (% of project cost)', '', 0, 100, 0], ['gfix', 'Grant (fixed amount, $)', '', 0, MAXM, 0], ['gcap', 'Grant cap ($, optional)', 'The most the program pays; blank = no cap', 0, MAXM, 0],
    ['cpct', 'Tax credit (% of eligible cost)', 'Use the rate your accountant confirms', 0, 100, 0], ['cbase', 'Eligible cost ($, optional)', 'Blank = the whole project cost', 0, MAXM, 0],
    ['lamt', 'Loan amount ($)', 'Term loan or equipment financing', 0, MAXM, 0], ['lrate', 'Loan interest rate (%)', 'A year', 0, 30, 0], ['lyrs', 'Loan term (years)', '1 to 10, yearly payments', 1, 10, 1]
  ];
  var SCN = [['best', 'Best case'], ['likely', 'Likely case'], ['worst', 'Worst case']];
  var SCD = { best: { b: 110, c: 95, d: 0 }, likely: { b: 100, c: 100, d: 0 }, worst: { b: 75, c: 115, d: 6 } };
  var CHECKS = [
    ['quotes', 'Firm quotes in hand for equipment, installation and training'],
    ['base', 'Today\'s baseline measured for at least four weeks (output, labour hours, scrap)'],
    ['gain', 'Supplier\'s promised gain in writing, tied to an acceptance test'],
    ['loan', 'Financing confirmed in principle with the lender or lessor'],
    ['fund', 'Funding checked, and applications timed before you commit spending'],
    ['acct', 'Accountant has reviewed tax, capital cost allowance (CCA) and how funding affects them'],
    ['owner', 'A named owner and a ramp-up plan (training, spare parts)'],
    ['worst', 'The business can live with the worst case']
  ];
  var RECS = [['', 'Use the suggestion'], ['go', 'Go'], ['cond', 'Go, with conditions'], ['wait', 'Not yet: more work needed'], ['no', 'No go']];
  var RECN = { go: 'Go', cond: 'Go, with conditions', wait: 'Not yet: more work needed', no: 'No go' };

  var uid = 0;
  function nid() { uid += 1; return 'x' + Date.now().toString(36) + uid; }
  function blank() {
    var c = {}; CF.forEach(function (x) { c[x[0]] = CFD[x[0]] !== undefined ? CFD[x[0]] : ''; });
    var f = {}; FD.forEach(function (x) { f[x[0]] = ''; }); f.gmode = 'pct'; f.cref = 'ref';
    return { step: 0, done: {}, biz: { name: '', industry: '', size: '' }, proj: { name: '', type: '', dec: '' }, cf: c, fund: f,
      sc: JSON.parse(JSON.stringify(SCD)), risks: [], checks: {}, rec: '', acts: [] };
  }
  function str(v, n) { return typeof v === 'string' ? v.replace(/[\r\n\t]+/g, ' ').slice(0, n || 200) : ''; }
  function num(v, lo, hi) { if (v === '' || v == null) return ''; v = parseFloat(v); return isFinite(v) && v >= lo && v <= hi ? Math.round(v * 100) / 100 + 0 : ''; }
  function own(o, k) { return o && typeof o === 'object' && Object.prototype.hasOwnProperty.call(o, k); }
  var IDRE = /^x[A-Za-z0-9]{1,40}$/;
  function normalize(x) {
    var b = blank();
    if (!x || typeof x !== 'object' || Array.isArray(x)) return b;
    try {
      var st = parseInt(x.step, 10); b.step = st >= 0 && st < STEPS.length ? st : 0;
      if (own(x, 'done') && typeof x.done === 'object') Object.keys(x.done).forEach(function (k) { if (/^[0-4]$/.test(k)) b.done[k] = !!x.done[k]; });
      if (own(x, 'biz') && typeof x.biz === 'object') { b.biz.name = str(x.biz.name, 120); b.biz.industry = INDS.indexOf(x.biz.industry) > -1 ? x.biz.industry : ''; b.biz.size = SIZES.indexOf(x.biz.size) > -1 ? x.biz.size : ''; }
      if (own(x, 'proj') && typeof x.proj === 'object') { b.proj.name = str(x.proj.name, 120); b.proj.type = TYPES.indexOf(x.proj.type) > -1 ? x.proj.type : ''; b.proj.dec = str(x.proj.dec, 300); }
      if (own(x, 'cf') && typeof x.cf === 'object') CF.forEach(function (f) {
        if (!own(x.cf, f[0])) return;
        var v = num(x.cf[f[0]], f[3], f[4]); if (v !== '' && f[5]) v = Math.round(v);
        b.cf[f[0]] = v === '' && CFD[f[0]] !== undefined ? CFD[f[0]] : v;
      });
      if (own(x, 'fund') && typeof x.fund === 'object') {
        FD.forEach(function (f) { if (own(x.fund, f[0])) { var v = num(x.fund[f[0]], f[3], f[4]); b.fund[f[0]] = v !== '' && f[5] ? Math.round(v) : v; } });
        b.fund.gmode = x.fund.gmode === 'fixed' ? 'fixed' : 'pct'; b.fund.cref = x.fund.cref === 'non' ? 'non' : 'ref';
      }
      if (own(x, 'sc') && typeof x.sc === 'object') SCN.forEach(function (s) {
        var o = x.sc[s[0]]; if (!o || typeof o !== 'object' || !own(x.sc, s[0])) return;
        var bb = num(o.b, 0, 300), cc = num(o.c, 0, 300), dd = num(o.d, 0, 36);
        b.sc[s[0]] = { b: bb === '' ? SCD[s[0]].b : bb, c: cc === '' ? SCD[s[0]].c : cc, d: dd === '' ? SCD[s[0]].d : Math.round(dd) };
      });
      var seen = {};
      if (Array.isArray(x.risks)) b.risks = x.risks.filter(function (a) { return a && typeof a === 'object' && typeof a.id === 'string' && IDRE.test(a.id) && !seen[a.id] && (seen[a.id] = 1); }).slice(0, 6)
        .map(function (a) { return { id: a.id, risk: str(a.risk, 160), mit: str(a.mit, 200), owner: str(a.owner, 80) }; });
      if (own(x, 'checks') && typeof x.checks === 'object') CHECKS.forEach(function (c) { if (own(x.checks, c[0]) && x.checks[c[0]] === true) b.checks[c[0]] = true; });
      b.rec = typeof x.rec === 'string' && RECN[x.rec] && own(RECN, x.rec) ? x.rec : '';
      var seen2 = {};
      if (Array.isArray(x.acts)) b.acts = x.acts.filter(function (a) { return a && typeof a === 'object' && typeof a.id === 'string' && IDRE.test(a.id) && !seen2[a.id] && (seen2[a.id] = 1); }).slice(0, 5)
        .map(function (a) { return { id: a.id, text: str(a.text, 160), owner: str(a.owner, 80), due: str(a.due, 40) }; });
    } catch (e) { return blank(); }
    return b;
  }
  function load() { try { var j = localStorage.getItem(KEY); return j ? JSON.parse(j) : null; } catch (e) { return null; } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* storage blocked: keep in memory */ } }
  var S = normalize(load());

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function $(sel) { return root.querySelector(sel); }
  function money(x) { var n = Math.round(x); if (n === 0) n = 0; return (n < 0 ? '−$' : '$') + Math.abs(n).toLocaleString('en-CA'); }
  function kmoney(x) { return Math.abs(x) >= 1e6 ? (x < 0 ? '−$' : '$') + (Math.abs(x) / 1e6).toFixed(2) + 'M' : money(x); }
  function pct1(x) { return (Math.round(x * 1000) / 10).toFixed(1) + '%'; }
  function isN(v) { return typeof v === 'number' && isFinite(v); }
  function V(k, d) { var v = S.cf[k]; return isN(v) ? v : d; }

  /* ---------- Calculations (mirrored in the Excel workbook) ---------- */
  function cost0() { return V('eq', 0) + V('inst', 0) + V('train', 0) + V('oth', 0); }
  function ok() { return cost0() > 0; }
  function npvOf(cf, r) { var s = 0; for (var t = 0; t < cf.length; t++) s += cf[t] / Math.pow(1 + r, t); return s; }
  function signChanges(cf) { var n = 0, last = 0; cf.forEach(function (v) { var s = v > 0 ? 1 : v < 0 ? -1 : 0; if (s && last && s !== last) n++; if (s) last = s; }); return n; }
  /* IRR: only when the cash flows change sign exactly once (one IRR exists); bisection on NPV between -99% and 1000% */
  function irr(cf) {
    var sc = signChanges(cf);
    if (sc === 0) return cf.some(function (v) { return v < 0; }) ? { s: 'none', t: 'No IRR (no payback in cash)' } : { s: 'nocash', t: 'No IRR (no cash put in)' };
    if (sc > 1) return { s: 'multi', t: 'Not meaningful (cash flows change sign more than once); use NPV' };
    var lo = -0.99, hi = 10, flo = npvOf(cf, lo), fhi = npvOf(cf, hi);
    if (flo * fhi > 0) return fhi * cf[0] < 0 ? { s: 'big', t: 'over 1,000%', v: 10 } : { s: 'none', t: 'No IRR' };
    for (var i = 0; i < 200; i++) { var mid = (lo + hi) / 2, fm = npvOf(cf, mid); if (fm === 0) { lo = hi = mid; break; } if (fm * flo < 0) { hi = mid; } else { lo = mid; flo = fm; } if (hi - lo < 1e-10) break; }
    var v = (lo + hi) / 2;
    return { s: 'ok', v: v, t: pct1(v) };
  }
  /* Payback: first year the cumulative cash reaches zero, interpolated within that year */
  /* V2: the point after which the cumulative cash stays at or above zero (same as the first crossing unless later years go negative again, e.g. loan payments after the project life) */
  function payback(cf) {
    var cum = 0, lastNeg = -1, cums = [];
    for (var t = 0; t < cf.length; t++) { cum += cf[t]; cums.push(cum); if (cum < 0) lastNeg = t; }
    if (lastNeg < 0) return 0;
    if (lastNeg === cf.length - 1) return null;
    return lastNeg + (-cums[lastNeg] / cf[lastNeg + 1]);
  }
  function prof(x, ramp) { return x <= 0 ? 0 : x === 1 ? ramp : 1; }
  /* o: cm (cost ×), bm (benefits ×), d (delay months), sm/mm/rm/vm (savings, margin, running, salvage ×), rr (rate ×) */
  function model(o) {
    o = o || {};
    var cm = isN(o.cm) ? o.cm : 1, bm = isN(o.bm) ? o.bm : 1, d = isN(o.d) ? o.d : 0;
    var cost = cost0() * cm, N = Math.round(V('life', 10)), r = V('rate', 10) / 100 * (isN(o.rr) ? o.rr : 1), T = V('tax', 0) / 100, ramp = V('ramp', 100) / 100;
    var B = (V('sav', 0) * (isN(o.sm) ? o.sm : 1) + V('mar', 0) * (isN(o.mm) ? o.mm : 1)) * bm, run = V('run', 0) * (isN(o.rm) ? o.rm : 1), salv = V('salv', 0) * (isN(o.vm) ? o.vm : 1);
    var k = Math.floor(d / 12), f = (d - 12 * k) / 12;
    var cf = [-cost], rows = [{ t: 0, ben: 0, run: 0, tax: 0, salv: 0, net: -cost }];
    for (var t = 1; t <= N; t++) {
      var ben = B * ((1 - f) * prof(t - k, ramp) + f * prof(t - k - 1, ramp)), pre = ben - run, tx = pre * T, sv = t === N ? salv : 0, net = pre - tx + sv;
      cf.push(net); rows.push({ t: t, ben: ben, run: run, tax: tx, salv: sv, net: net });
    }
    var cum = 0, cumd = 0, disc = cf.map(function (v, i) { return v / Math.pow(1 + r, i); });
    rows.forEach(function (w, i) { cum += cf[i]; cumd += disc[i]; w.cum = cum; w.disc = disc[i]; w.cumd = cumd; });
    var tot = cf.reduce(function (a, v) { return a + v; }, 0);
    return { cost: cost, N: N, r: r, T: T, B: B, cf: cf, rows: rows, npv: npvOf(cf, r), irr: irr(cf), pb: payback(cf), dpb: payback(disc), roi: cost > 0 ? tot / cost : null, tot: tot };
  }
  function scen(k) { var s = S.sc[k]; return model({ bm: s.b / 100, cm: s.c / 100, d: s.d }); }
  var DRV = [['cost', 'Project cost', 'cm', -1], ['sav', 'Yearly savings', 'sm', 1], ['mar', 'Extra margin', 'mm', 1], ['run', 'Running costs', 'rm', -1], ['salv', 'Salvage value', 'vm', 1], ['rate', 'Discount rate', 'rr', -1]];
  function tornado() {
    var base = model().npv;
    return DRV.map(function (d) {
      var lo = {}, hi = {}; lo[d[2]] = 0.8; hi[d[2]] = 1.2;
      var a = model(lo).npv, b = model(hi).npv;
      return { k: d[0], n: d[1], lo: a, hi: b, sw: Math.abs(b - a), base: base };
    }).sort(function (x, y) { return y.sw - x.sw; });
  }
  /* Break-even: yearly benefit (savings + extra margin, at full performance) at which NPV = 0. NPV is linear in benefits. */
  function breakEven() {
    var B = V('sav', 0) + V('mar', 0), n1 = model().npv, n0 = model({ bm: 0 }).npv;
    if (!(B > 0) || n1 === n0) return null;
    var m = -n0 / (n1 - n0);
    return { b: m * B, m: m, B: B };
  }
  function yrs(n) { return n + (n === 1 ? ' year' : ' years'); }
  function fmtPb(p, N) { return p === null ? 'Not within ' + yrs(N) : p === 0 ? 'Immediately' : p < 0.05 ? 'Under 0.1 years' : (Math.round(p * 10) / 10).toFixed(1) + ' years'; }
  function irrS(x) { return x.s === 'ok' || x.s === 'big' ? x.t : x.s === 'multi' ? 'Not meaningful' : x.s === 'nocash' ? 'No IRR (no cash put in)' : 'No IRR'; }
  function fmtRoi(x) { return x === null ? '–' : (Math.round(x * 100)).toLocaleString('en-CA') + '%'; }

  function funding(m) {
    m = m || model();
    var F = S.fund, cost = m.cost, grant = 0;
    if (F.gmode === 'pct' && isN(F.gpct)) grant = cost * F.gpct / 100; else if (F.gmode === 'fixed' && isN(F.gfix)) grant = F.gfix;
    if (isN(F.gcap) && grant > F.gcap) grant = F.gcap;
    if (grant > cost) grant = cost;
    var eb = isN(F.cbase) ? Math.min(F.cbase, cost) : cost, credit = isN(F.cpct) ? eb * F.cpct / 100 : 0;
    var cfG = m.cf.slice(); if (cfG.length > 1) cfG[1] += grant + credit;
    var L = isN(F.lamt) ? F.lamt : 0, lr = isN(F.lrate) ? F.lrate / 100 : 0, n = isN(F.lyrs) ? F.lyrs : 0, loan = L > 0 && n > 0;
    var pmt = !loan ? 0 : lr === 0 ? L / n : L * lr / (1 - Math.pow(1 + lr, -n));
    var sched = [], bal = L;
    if (loan) for (var t = 1; t <= n; t++) { var it = bal * lr, pr = pmt - it; bal -= pr; sched.push({ t: t, pay: pmt, int: it, prin: pr, bal: Math.abs(bal) < 0.005 ? 0 : bal }); }
    var H = Math.max(m.N, loan ? n : 0), cfO = [-cost + (loan ? L : 0)];
    for (var y = 1; y <= H; y++) { var v = y < cfG.length ? cfG[y] : 0; if (loan && y <= n) v += -pmt + sched[y - 1].int * m.T; cfO.push(v); }
    var any = grant > 0 || credit > 0 || loan;
    return { grant: grant, credit: credit, eb: eb, cfG: cfG, npvG: npvOf(cfG, m.r), irrG: irr(cfG), pbG: payback(cfG), dpbG: payback(cfG.map(function (v, i) { return v / Math.pow(1 + m.r, i); })),
      loan: loan, L: L, lr: lr, n: n, pmt: pmt, sched: sched, H: H, cfO: cfO, npvO: npvOf(cfO, m.r), irrO: irr(cfO), pbO: payback(cfO), any: any, totInt: sched.reduce(function (a, s) { return a + s.int; }, 0) };
  }
  function suggest(m, w) {
    m = m || model(); w = w || scen('worst');
    var tg = V('target', null), miss = CHECKS.filter(function (c) { return !S.checks[c[0]]; });
    var rt = Math.round(m.r * 1000) / 10;
    if (m.npv < 0) {
      var fu = funding(m);
      if (fu.grant + fu.credit > 0 && fu.npvG >= 0) return { k: 'wait', why: 'On its own the project does not earn your ' + rt + '% cost of capital (NPV ' + money(m.npv) + '); it only does with the grant and tax credit (NPV ' + money(fu.npvG) + '). Get the funding approved in writing before you commit.' };
      return { k: 'no', why: 'NPV is negative on your numbers: the project does not earn your ' + rt + '% cost of capital.' };
    }
    if (!S.checks.quotes || !S.checks.base) return { k: 'wait', why: 'NPV is positive on your numbers, but ' + (!S.checks.quotes && !S.checks.base ? 'there are no firm quotes yet and today\'s baseline is not measured' : !S.checks.quotes ? 'there are no firm quotes yet' : 'today\'s baseline is not measured') + ', so the numbers are still estimates. Close those checklist items first.' };
    if (isN(tg) && tg > 0 && (m.pb === null || m.pb > tg)) return { k: 'wait', why: 'NPV is positive, but payback (' + fmtPb(m.pb, m.N) + ') is longer than the ' + yrs(tg) + ' you would accept. Rework the price or scope, or decide whether your payback target or the NPV should rule.' };
    if (!miss.length && w.npv >= 0) return { k: 'go', why: 'NPV is positive in the likely and worst cases, and every checklist item is done.' };
    return { k: 'cond', why: 'NPV is positive on your numbers' + (w.npv < 0 ? ', but negative in the worst case' : '') + '. ' + (miss.length ? miss.length + ' checklist item' + (miss.length > 1 ? 's are' : ' is') + ' still open.' : '') };
  }
  function hasReport() { return ok(); }

  /* ---------- Views ---------- */
  function render() { try { draw(); } catch (e) { S = blank(); draw(); } }
  function fsel(el) {
    if (!el || !root.contains(el) || el === document.body) return null;
    if (el.id) return '#' + el.id;
    var own_ = ['data-act', 'data-go', 'data-k'].filter(function (a) { return el.hasAttribute(a); }).map(function (a) { return '[' + a + '="' + el.getAttribute(a) + '"]'; }).join('');
    if (!own_) return null;
    var c = el.parentNode && el.parentNode.closest ? el.parentNode.closest('[data-c]') : null;
    return (c ? '[data-c="' + c.getAttribute('data-c') + '"] ' : '') + el.tagName.toLowerCase() + own_;
  }
  function draw() {
    var keep = fsel(document.activeElement);
    $('#iv-steps').innerHTML = STEPS.map(function (n, i) {
      return '<li><button type="button" data-go="' + i + '"' + (S.step === i ? ' aria-current="step"' : '') + (S.done[i] && S.step !== i ? ' class="done"' : '') + '>' + (i + 1) + '. ' + n + '</button></li>';
    }).join('');
    $('#iv-pane').innerHTML = [vStart, vCash, vScen, vFund, vPlan][S.step]();
    $('#iv-back').hidden = S.step === 0;
    $('#iv-next').hidden = S.step === STEPS.length - 1;
    $('#iv-next').textContent = S.step === 3 ? 'Build my business case →' : 'Next →';
    var rep = document.getElementById('iv-report'); if (rep) rep.hidden = S.step !== STEPS.length - 1 || !hasReport();
    if (keep) { var el = null; try { el = root.querySelector(keep); } catch (e) { el = null; } if (el && el.focus) el.focus(); }
    save();
  }
  function announce(m) { var s = document.getElementById('iv-status'); if (s) { s.textContent = ''; setTimeout(function () { s.textContent = m; }, 30); } }
  function sel(id, attr, list, cur, ph) { return '<select id="' + id + '" ' + attr + '>' + [''].concat(list).map(function (o) { return '<option value="' + esc(o) + '"' + (cur === o ? ' selected' : '') + '>' + esc(o || ph || 'Choose…') + '</option>'; }).join('') + '</select>'; }
  function nfield(f, val, attr, ph) {
    return '<div class="tk-field"><label for="iv-' + f[0] + '">' + f[1] + (f[2] ? ' <span class="hint">' + f[2] + '</span>' : '') + '</label><input id="iv-' + f[0] + '" ' + attr + ' type="number" step="any" inputmode="decimal" min="' + f[3] + '"' + (f[4] < MAXM ? ' max="' + f[4] + '"' : '') + ' value="' + esc(val) + '"' + (ph !== undefined ? ' placeholder="' + esc(ph) + '"' : '') + '></div>';
  }

  function vStart() {
    var b = S.biz, p = S.proj;
    return '<h2>Start here</h2><p class="muted">A business case answers one question: will this investment earn more than it costs, after allowing for the time value of money and for things going wrong? Three tools build the answer, and a fourth puts it on one page for your lender or board.</p>' +
      '<div class="ox-three iv-four"><div><b>1. Cash flows and returns</b><span>Cost, yearly benefits and running costs give NPV, IRR, payback and ROI, with a year-by-year table.</span></div>' +
      '<div><b>2. Scenarios and sensitivity</b><span>Best, likely and worst cases, which assumption moves the answer most, and the break-even benefit.</span></div>' +
      '<div><b>3. Funding offsets</b><span>Grants, tax credits and a term loan: the numbers with and without funding, and your cash after loan payments.</span></div>' +
      '<div><b>4. Business case plan</b><span>The decision, the numbers, risks, a go/no-go checklist and the next 90 days, on one page.</span></div></div>' +
      '<div class="tk-grid2" style="margin-top:18px">' +
      '<div class="tk-field"><label for="iv-name">Business name</label><input id="iv-name" data-b="name" value="' + esc(b.name) + '" maxlength="120"></div>' +
      '<div class="tk-field"><label for="iv-ind">Industry</label>' + sel('iv-ind', 'data-b="industry"', INDS, b.industry) + '</div>' +
      '<div class="tk-field"><label for="iv-size">Employees</label>' + sel('iv-size', 'data-b="size"', SIZES, b.size) + '</div>' +
      '<div class="tk-field"><label for="iv-pname">What are you investing in?</label><input id="iv-pname" data-p="name" value="' + esc(p.name) + '" maxlength="120" placeholder="e.g. Robotic welding cell"></div>' +
      '<div class="tk-field"><label for="iv-ptype">Type of investment</label>' + sel('iv-ptype', 'data-p="type"', TYPES, p.type) + '</div></div>' +
      '<div class="tk-field" style="margin-top:16px"><label for="iv-dec">The decision, in one sentence <span class="hint">What you are asking the owner, board or lender to approve</span></label><textarea id="iv-dec" data-p="dec" maxlength="300" placeholder="e.g. Approve $430,000 for a robotic welding cell to free two welders and add capacity for new work">' + esc(p.dec) + '</textarea></div>' +
      '<div class="ox-tip"><b>Have ready:</b> the supplier\'s quote (equipment, installation, training), what the investment saves or adds each year, the running costs, and your borrowing rate. Typical time: 30 to 45 minutes. All amounts are in today\'s dollars, with no inflation.</div>';
  }

  function vCash() {
    var h = '<h2>Cash flows and returns</h2><p class="muted">Enter what the investment costs once, and what it saves, adds and costs to run each year at full performance. The results update as you type. <a href="post/oee-project-payback">A worked payback example</a>.</p>';
    [['c', 'One-time project cost'], ['b', 'Each year at full performance'], ['m', 'Life, cost of capital and tax']].forEach(function (g) {
      h += '<h3 class="ak-h3">' + g[1] + '</h3><div class="ox-lg">';
      CF.filter(function (f) { return f[6] === g[0]; }).forEach(function (f) {
        var ff = f.slice(); if (f[0] === 'mar') ff[2] = f[2] + ' (<a href="post/contribution-margin-and-break-even-for-smes">what is contribution margin?</a>)';
        h += nfield(ff, S.cf[f[0]], 'data-n="' + f[0] + '"');
      });
      if (g[0] === 'c') h += '<div class="iv-tot" id="iv-tot">' + totHtml() + '</div>';
      h += '</div>';
    });
    h += '<p class="iv-note">Tax is kept simple: the rate is applied to yearly benefits minus running costs. In a year when running costs are larger than the benefits (during start-up or a delay), the tax comes out negative: the toolkit assumes that loss lowers the tax on the rest of your business\'s profit. Depreciation and capital cost allowance (CCA) are left out, as are the tax effects of salvage and funding. CCA, including faster first-year write-offs such as the accelerated investment incentive, lowers your tax in the early years, so leaving it out usually makes the after-tax result look worse than it will be. Leave the rate blank to compare before tax, and ask your accountant for the after-tax figure.</p>';
    return h + '<div class="ox-res" id="iv-res">' + cashRes() + '</div>';
  }
  function totHtml() { return '<span>Total project cost</span><b>' + money(cost0()) + '</b>'; }
  function kpis(m) {
    var tg = V('target', null);
    var k = [['Net present value (NPV)', kmoney(m.npv), 'at ' + Math.round(m.r * 1000) / 10 + '% over ' + yrs(m.N)], ['Internal rate of return (IRR)', irrS(m.irr), m.irr.s === 'ok' ? (m.irr.v >= m.r ? 'above' : 'below') + ' your ' + Math.round(m.r * 1000) / 10 + '%' : m.irr.s === 'multi' ? 'cash flows change sign more than once; use NPV' : m.irr.s === 'none' ? 'the cash never pays back the cost' : ''],
      ['Payback', fmtPb(m.pb, m.N), isN(tg) && tg > 0 ? (m.pb !== null && m.pb <= tg ? 'within' : 'longer than') + ' your ' + yrs(tg) : 'simple, before discounting'], ['Discounted payback', fmtPb(m.dpb, m.N), 'at your discount rate'], ['ROI over the life', fmtRoi(m.roi), 'total net gain ÷ cost, not discounted']];
    return '<div class="ox-kpis iv-kpis">' + k.map(function (x, i) { return '<div' + (i === 0 ? ' class="big' + (m.npv < 0 ? ' iv-neg' : '') + '"' : '') + '><span>' + x[0] + '</span><b>' + esc(x[1]) + '</b><small>' + esc(x[2]) + '</small></div>'; }).join('') + '</div>';
  }
  function cashRes() {
    if (!ok()) return '<p class="tk-empty">Enter the project cost (more than $0) to see the results.</p>';
    var m = model(), B = V('sav', 0) + V('mar', 0);
    var msg = m.npv >= 0 ? '<p><b>The investment earns more than your ' + Math.round(m.r * 1000) / 10 + '% cost of capital</b>: it adds about <b class="ox-money">' + money(m.npv) + '</b> of value in today\'s dollars over ' + yrs(m.N) + '.</p>'
      : '<p class="ox-err"><b>On these numbers the investment does not earn your ' + Math.round(m.r * 1000) / 10 + '% cost of capital</b> (NPV ' + money(m.npv) + '). Look at the scenarios and the break-even benefit in the next step.</p>';
    if (!(B > 0)) msg += '<p class="ox-err">Enter the yearly savings or extra margin the investment brings.</p>';
    else if (V('run', 0) >= B) msg += '<p class="ox-err">Running costs are as large as the benefits: the investment never pays back.</p>';
    if (cost0() < 1000) msg += '<p class="ox-err">The project cost is under $1,000. Enter whole dollars, for example 430000 for $430,000.</p>';
    return kpis(m) + msg + chart(m) + table(m);
  }
  function table(m) {
    var hasT = m.T > 0, cols = ['Year', 'Benefits', 'Running costs'].concat(hasT ? ['Income tax'] : []).concat(['Cost and salvage', 'Net cash flow', 'Cumulative', 'Discounted', 'Cumulative discounted']);
    var h = '<h3 class="ak-h3">Year by year</h3><p class="tk-swipe">Swipe sideways to see all columns.</p><div class="ox-wwrap"><table class="iv-yt"><thead><tr>' + cols.map(function (c) { return '<th scope="col">' + c + '</th>'; }).join('') + '</tr></thead><tbody>';
    m.rows.forEach(function (w) {
      var cs = w.t === 0 ? -m.cost : w.salv;
      h += '<tr><th scope="row">' + w.t + '</th><td>' + money(w.ben) + '</td><td>' + (w.run ? money(-w.run) : '$0') + '</td>' + (hasT ? '<td>' + money(-w.tax) + '</td>' : '') + '<td>' + (cs ? money(cs) : '–') + '</td><td class="b' + (w.net < 0 ? ' neg' : '') + '">' + money(w.net) + '</td><td class="' + (w.cum < 0 ? 'neg' : '') + '">' + money(w.cum) + '</td><td>' + money(w.disc) + '</td><td class="' + (w.cumd < 0 ? 'neg' : '') + '">' + money(w.cumd) + '</td></tr>';
    });
    return h + '</tbody></table></div>';
  }
  function chart(m) {
    var Wd = 560, H = 210, L = 70, R = 12, T = 14, Bm = 30, pw = Wd - L - R, ph = H - T - Bm, n = m.rows.length;
    var vals = m.rows.map(function (w) { return w.cum; }).concat(m.rows.map(function (w) { return w.cumd; }), [0]), mx = Math.max.apply(null, vals), mn = Math.min.apply(null, vals);
    if (mx === mn) mx = mn + 1;
    var Y = function (v) { return T + (mx - v) / (mx - mn) * ph; }, bw = pw / n;
    var s = '<div class="tk-mapscroll iv-chart"><svg viewBox="0 0 ' + Wd + ' ' + H + '" role="img" aria-label="' + esc('Cumulative cash by year: ' + m.rows.map(function (w) { return 'year ' + w.t + ' ' + money(w.cum); }).join(', ')) + '">';
    [mx, (mx + mn) / 2, mn].forEach(function (v) { s += '<text x="' + (L - 6) + '" y="' + (Y(v) + 4) + '" font-size="11" fill="#3F4A5C" text-anchor="end">' + esc(kmoney(v)) + '</text>'; });
    m.rows.forEach(function (w, i) {
      var y0 = Y(0), y1 = Y(w.cum);
      s += '<rect x="' + (L + i * bw + 3) + '" y="' + Math.min(y0, y1) + '" width="' + Math.max(1, bw - 6) + '" height="' + Math.max(1, Math.abs(y1 - y0)) + '" fill="' + (w.cum < 0 ? '#9A2B17' : '#5E9A1C') + '"/><text x="' + (L + i * bw + bw / 2) + '" y="' + (H - 12) + '" font-size="11" fill="#3F4A5C" text-anchor="middle">' + w.t + '</text>';
    });
    s += '<line x1="' + L + '" x2="' + (Wd - R) + '" y1="' + Y(0) + '" y2="' + Y(0) + '" stroke="#0B2A5A"/>';
    s += '<polyline fill="none" stroke="#0B6FA4" stroke-width="2.5" points="' + m.rows.map(function (w, i) { return (L + i * bw + bw / 2).toFixed(1) + ',' + Y(w.cumd).toFixed(1); }).join(' ') + '"/>';
    m.rows.forEach(function (w, i) { s += '<circle cx="' + (L + i * bw + bw / 2).toFixed(1) + '" cy="' + Y(w.cumd).toFixed(1) + '" r="3" fill="#0B6FA4"/>'; });
    s += '<text x="' + (L + pw / 2) + '" y="' + (H - 1) + '" font-size="11" fill="#3F4A5C" text-anchor="middle">Year</text>';
    return s + '</svg></div><ul class="ox-key"><li><i style="background:#9A2B17"></i>Cumulative cash, still paying back</li><li><i style="background:#5E9A1C"></i>Cumulative cash, paid back</li><li><i style="background:#0B6FA4"></i>Cumulative discounted cash (ends at the NPV)</li></ul>';
  }

  function vScen() {
    var h = '<h2>Scenarios and sensitivity</h2><p class="muted">Forecasts are never exactly right. Test the case when benefits come in lower, the cost runs over or start-up is late, and see which assumption moves the answer most. Funding is left out here, so you see the project on its own.</p>';
    if (!ok()) return h + '<p class="tk-empty">Enter the project cost in step 2 first.</p>';
    h += '<div class="iv-scs">';
    SCN.forEach(function (s) {
      var v = S.sc[s[0]];
      h += '<div class="iv-sc iv-' + s[0] + '" data-c="' + s[0] + '"><h3>' + s[1] + '</h3>' +
        '<div class="tk-field"><label for="iv-sc-' + s[0] + '-b">Benefits (% of your estimate)</label><input id="iv-sc-' + s[0] + '-b" data-sc="' + s[0] + '" data-k="b" type="number" min="0" max="300" step="any" value="' + esc(v.b) + '"></div>' +
        '<div class="tk-field"><label for="iv-sc-' + s[0] + '-c">Project cost (% of quote)</label><input id="iv-sc-' + s[0] + '-c" data-sc="' + s[0] + '" data-k="c" type="number" min="0" max="300" step="any" value="' + esc(v.c) + '"></div>' +
        '<div class="tk-field"><label for="iv-sc-' + s[0] + '-d">Delay before benefits start (months)</label><input id="iv-sc-' + s[0] + '-d" data-sc="' + s[0] + '" data-k="d" type="number" min="0" max="36" step="1" value="' + esc(v.d) + '"></div>' +
        '<div class="iv-scr" id="iv-scr-' + s[0] + '">' + scRes(s[0]) + '</div></div>';
    });
    h += '</div><p class="iv-note">A delay pushes the benefits later; running costs and the project life stay as they are. The likely case is your numbers from step 2 unless you change it.</p>';
    h += '<h3 class="ak-h3">Which assumption matters most?</h3><p class="muted" style="font-size:14px">NPV when each driver is 20% lower or higher than your estimate, one at a time. The longest bar is the number to check hardest before you sign.</p><div id="iv-torn">' + tornHtml() + '</div>';
    h += '<h3 class="ak-h3">Break-even benefit</h3><div id="iv-be">' + beHtml() + '</div>';
    return h;
  }
  function scRes(k) {
    var m = scen(k);
    return '<dl><div><dt>NPV</dt><dd class="' + (m.npv < 0 ? 'neg' : 'pos') + '">' + money(m.npv) + '</dd></div><div><dt>IRR</dt><dd>' + esc(irrS(m.irr)) + '</dd></div><div><dt>Payback</dt><dd>' + fmtPb(m.pb, m.N) + '</dd></div><div><dt>Project cost</dt><dd>' + money(m.cost) + '</dd></div></dl>';
  }
  function tornHtml() {
    var tr = tornado(), base = tr.length ? tr[0].base : 0, all = [base];
    tr.forEach(function (x) { all.push(x.lo, x.hi); });
    var mx = Math.max.apply(null, all), mn = Math.min.apply(null, all); if (mx === mn) mx = mn + 1; var pad = (mx - mn) * 0.08; mx += pad; mn -= pad;
    var Wd = 560, L = 120, R = 14, rh = 30, T = 22, H = T + rh * tr.length + 22, pw = Wd - L - R, X = function (v) { return L + (v - mn) / (mx - mn) * pw; };
    var s = '<div class="tk-mapscroll iv-chart"><svg viewBox="0 0 ' + Wd + ' ' + H + '" role="img" aria-label="' + esc('NPV sensitivity, base ' + money(base) + ': ' + tr.map(function (x) { return x.n + ' from ' + money(Math.min(x.lo, x.hi)) + ' to ' + money(Math.max(x.lo, x.hi)); }).join('; ')) + '">';
    s += '<text x="' + X(base) + '" y="12" font-size="11" fill="#0B2A5A" text-anchor="middle">Your case ' + esc(kmoney(base)) + '</text>';
    tr.forEach(function (x, i) {
      var y = T + i * rh, a = Math.min(x.lo, x.hi), b = Math.max(x.lo, x.hi);
      s += '<text x="' + (L - 8) + '" y="' + (y + 17) + '" font-size="12" fill="#1F2A3C" text-anchor="end">' + esc(x.n) + '</text>';
      s += '<rect x="' + X(a) + '" y="' + (y + 5) + '" width="' + Math.max(1, X(base) - X(a)) + '" height="' + (rh - 10) + '" fill="#C7841F"/>';
      s += '<rect x="' + X(base) + '" y="' + (y + 5) + '" width="' + Math.max(1, X(b) - X(base)) + '" height="' + (rh - 10) + '" fill="#0B6FA4"/>';
    });
    s += '<line x1="' + X(base) + '" x2="' + X(base) + '" y1="16" y2="' + (H - 18) + '" stroke="#0B2A5A"/>';
    if (mn < 0 && mx > 0) s += '<line x1="' + X(0) + '" x2="' + X(0) + '" y1="16" y2="' + (H - 18) + '" stroke="#9A2B17" stroke-dasharray="4 3"/><text x="' + X(0) + '" y="' + (H - 4) + '" font-size="11" fill="#9A2B17" text-anchor="middle">NPV $0</text>';
    s += '</svg></div><ul class="ox-key"><li><i style="background:#C7841F"></i>Lower NPV</li><li><i style="background:#0B6FA4"></i>Higher NPV</li></ul>';
    s += '<p class="tk-swipe">Swipe sideways to see all columns.</p><div class="ox-wwrap"><table class="iv-yt iv-tt"><thead><tr><th scope="col">Driver</th><th scope="col">20% worse</th><th scope="col">20% better</th><th scope="col">Swing</th></tr></thead><tbody>' +
      tr.map(function (x) { return '<tr><th scope="row">' + esc(x.n) + '</th><td class="' + (Math.min(x.lo, x.hi) < 0 ? 'neg' : '') + '">' + money(Math.min(x.lo, x.hi)) + '</td><td>' + money(Math.max(x.lo, x.hi)) + '</td><td class="b">' + money(x.sw) + '</td></tr>'; }).join('') + '</tbody></table></div>';
    return s;
  }
  function beHtml() {
    var be = breakEven(), m = model();
    if (!be) return '<p class="tk-empty">Enter yearly savings or extra margin in step 2 to see the break-even benefit.</p>';
    if (be.b <= 0) return '<p>NPV stays positive even with no benefits: the salvage value alone covers the cost and the running costs. Check the salvage value.</p>';
    var drop = 1 - be.m;
    return '<p>NPV is zero at yearly benefits of <b>' + money(be.b) + '</b> at full performance, against your estimate of ' + money(be.B) + ' (' + Math.round(be.m * 100) + '%). ' +
      (drop >= 0 ? 'Benefits can fall <b>' + Math.round(drop * 100) + '%</b> before the investment stops earning your ' + Math.round(m.r * 1000) / 10 + '% cost of capital.' : '<span class="ox-err">Benefits would need to be <b>' + Math.round(-drop * 100) + '%</b> higher than your estimate to earn your cost of capital.</span>') + '</p>';
  }

  function vFund() {
    var F = S.fund, h = '<h2>Funding offsets</h2><p class="muted">Grants, tax credits and a loan change your cash, not the project itself. Enter what you expect, then compare the case with and without them. Use the <a href="funding">Funding Match</a> to find programs that may fit; amounts and eligibility are decided by each program, so treat these as your assumptions until you have approval.</p>';
    if (!ok()) return h + '<p class="tk-empty">Enter the project cost in step 2 first.</p>';
    var f = function (k) { return FD.filter(function (x) { return x[0] === k; })[0]; };
    h += '<h3 class="ak-h3">Grant</h3><div class="ox-lg"><div class="tk-field"><label for="iv-gmode">Grant is</label><select id="iv-gmode" data-fsel="gmode"><option value="pct"' + (F.gmode === 'pct' ? ' selected' : '') + '>A % of the project cost</option><option value="fixed"' + (F.gmode === 'fixed' ? ' selected' : '') + '>A fixed amount</option></select></div>' +
      (F.gmode === 'pct' ? nfield(f('gpct'), F.gpct, 'data-fd="gpct"') : nfield(f('gfix'), F.gfix, 'data-fd="gfix"')) + nfield(f('gcap'), F.gcap, 'data-fd="gcap"') + '</div>';
    h += '<h3 class="ak-h3">Tax credit</h3><div class="ox-lg">' + nfield(f('cpct'), F.cpct, 'data-fd="cpct"') + nfield(f('cbase'), F.cbase, 'data-fd="cbase"', money(cost0()).replace('$', '')) +
      '<div class="tk-field"><label for="iv-cref">Type of credit</label><select id="iv-cref" data-fsel="cref"><option value="ref"' + (F.cref === 'ref' ? ' selected' : '') + '>Refundable (paid even with no tax owing)</option><option value="non"' + (F.cref === 'non' ? ' selected' : '') + '>Non-refundable (only reduces tax you owe)</option></select></div></div>';
    h += '<h3 class="ak-h3">Term loan</h3><div class="ox-lg">' + nfield(f('lamt'), F.lamt, 'data-fd="lamt"') + nfield(f('lrate'), F.lrate, 'data-fd="lrate"') + nfield(f('lyrs'), F.lyrs, 'data-fd="lyrs"') + '</div>';
    h += '<p class="iv-note">Grants and tax credits are counted as cash received in year 1, the usual timing for claims. Their tax treatment is not included. A loan is paid yearly in equal payments; with a tax rate in step 2, loan interest is deducted at that rate. Many programs will not pay for costs you commit before approval, so check before you sign.</p>';
    return h + '<div class="ox-res" id="iv-fres">' + fundRes() + '</div>';
  }
  function fundRes() {
    var m = model(), fu = funding(m), F = S.fund, warn = '';
    if (F.cref === 'non' && fu.credit > 0) warn += '<p class="ox-err">A non-refundable credit only has value if you owe at least ' + money(fu.credit) + ' of income tax' + (m.T > 0 ? '' : ' (you have not entered a tax rate in step 2)') + '; unused credits may carry forward. It is counted here as cash in year 1. Confirm with your accountant.</p>';
    if (fu.grant + fu.credit > m.cost) warn += '<p class="ox-err">The grant and tax credit together (' + money(fu.grant + fu.credit) + ') are more than the project cost. Programs usually limit how much public funding can be combined on one project; check the rules.</p>';
    if (fu.L > 0 && !isN(F.lrate)) warn += '<p class="ox-err">No loan interest rate entered: the loan is treated as interest-free.</p>';
    if (fu.L > m.cost) warn += '<p class="ox-err">The loan is larger than the project cost.</p>';
    if (fu.L > 0 && !(fu.n > 0)) warn += '<p class="ox-err">Enter the loan term to include the loan.</p>';
    if (fu.loan && fu.n > m.N) warn += '<p class="ox-err">The loan runs longer than the project life; payments after year ' + m.N + ' are included with no benefits.</p>';
    if (!fu.any) return warn + '<p class="tk-empty">Enter a grant, a tax credit or a loan to compare.</p>';
    var cols = [['Project alone', m.cf, m.npv, m.irr, m.pb], ['With grant and credit', fu.cfG, fu.npvG, fu.irrG, fu.pbG]];
    if (fu.loan) cols.push(['With the loan: your cash', fu.cfO, fu.npvO, fu.irrO, fu.pbO]);
    var row = function (lab, fn) { return '<tr><th scope="row">' + lab + '</th>' + cols.map(function (c) { return '<td>' + fn(c) + '</td>'; }).join('') + '</tr>'; };
    var h = '<p class="tk-swipe">Swipe sideways to see all columns.</p><div class="ox-wwrap"><table class="iv-yt iv-ft"><thead><tr><th scope="col"></th>' + cols.map(function (c) { return '<th scope="col">' + c[0] + '</th>'; }).join('') + '</tr></thead><tbody>' +
      row('Your cash at the start', function (c) { return money(-c[1][0]); }) +
      row('Grant and credit received', function (c, i) { return c === cols[0] ? '–' : money(fu.grant + fu.credit); }) +
      row('Cash in year 1', function (c) { return '<span class="' + (c[1][1] < 0 ? 'neg' : '') + '">' + money(c[1].length > 1 ? c[1][1] : 0) + '</span>'; }) +
      row('NPV at ' + Math.round(m.r * 1000) / 10 + '%', function (c) { return '<b class="' + (c[2] < 0 ? 'neg' : '') + '">' + money(c[2]) + '</b>'; }) +
      row('IRR', function (c) { return esc(irrS(c[3])); }) +
      row('Payback', function (c) { return fmtPb(c[4], c[1].length - 1); }) + '</tbody></table></div>';
    var parts = [];
    if (fu.grant > 0) parts.push('the grant of <b>' + money(fu.grant) + '</b>' + (isN(F.gcap) && F.gcap > 0 && fu.grant >= F.gcap ? ' (capped)' : ''));
    if (fu.credit > 0) parts.push('the tax credit of <b>' + money(fu.credit) + '</b> (' + (F.cref === 'ref' ? 'refundable' : 'non-refundable') + ', on ' + money(fu.eb) + ')');
    if (parts.length) h += '<p>' + parts.join(' and ').replace(/^t/, 'T') + (parts.length > 1 ? ' add' : ' adds') + ' <b class="ox-money">' + money(fu.npvG - m.npv) + '</b> to the NPV.</p>';
    if (fu.loan) {
      h += '<p>The loan of ' + money(fu.L) + ' at ' + Math.round(fu.lr * 10000) / 100 + '% over ' + yrs(fu.n) + ' costs <b>' + money(fu.pmt) + ' a year</b> (' + money(fu.totInt) + ' of interest in total). Your own cash at the start falls to ' + money(-fu.cfO[0]) + '. ' +
        (fu.cfO.slice(1, fu.n + 1).some(function (v) { return v < 0; }) ? '<span class="ox-err">In at least one year the project does not cover the loan payment: year ' + (fu.cfO.slice(1).findIndex(function (v) { return v < 0; }) + 1) + '.</span>' : 'The project covers the loan payment in every year.') + '</p>' +
        (fu.lr < m.r ? '<p class="iv-note" style="margin-top:6px">The NPV of your cash is higher with the loan because the loan rate is below your ' + Math.round(m.r * 1000) / 10 + '% discount rate. The loan changes who funds the project, not how good the project is; judge the project on its own NPV.</p>' : fu.lr > m.r ? '<p class="iv-note" style="margin-top:6px">The NPV of your cash is lower with the loan because the loan rate is above your ' + Math.round(m.r * 1000) / 10 + '% discount rate. Judge the project on its own NPV, and the loan on its cost.</p>' : '');
      h += '<h3 class="ak-h3">Loan schedule</h3><p class="tk-swipe">Swipe sideways to see all columns.</p><div class="ox-wwrap"><table class="iv-yt"><thead><tr><th scope="col">Year</th><th scope="col">Payment</th><th scope="col">Interest</th><th scope="col">Principal</th><th scope="col">Balance owing</th><th scope="col">Your cash after the payment</th></tr></thead><tbody>' +
        fu.sched.map(function (s) { return '<tr><th scope="row">' + s.t + '</th><td>' + money(s.pay) + '</td><td>' + money(s.int) + '</td><td>' + money(s.prin) + '</td><td>' + money(s.bal) + '</td><td class="b' + (fu.cfO[s.t] < 0 ? ' neg' : '') + '">' + money(fu.cfO[s.t]) + '</td></tr>'; }).join('') + '</tbody></table></div>';
    }
    return warn + h;
  }

  function checklistHtml(m) {
    var tg = V('target', null), w = scen('worst');
    var auto = [['NPV is positive on your numbers', m.npv >= 0], ['NPV is positive in the worst case', w.npv >= 0]];
    if (isN(tg) && tg > 0) auto.push(['Payback within your ' + yrs(tg), m.pb !== null && m.pb <= tg]);
    return '<ul class="iv-auto">' + auto.map(function (a) { return '<li class="' + (a[1] ? 'y' : 'n') + '"><span aria-hidden="true">' + (a[1] ? '✓' : '✗') + '</span> ' + a[0] + ': <b>' + (a[1] ? 'yes' : 'no') + '</b></li>'; }).join('') + '</ul>' +
      '<div class="iv-checks">' + CHECKS.map(function (c) { var on = !!S.checks[c[0]]; return '<label class="ak-case' + (on ? ' on' : '') + '" data-c="' + c[0] + '"><input type="checkbox" data-act="chk"' + (on ? ' checked' : '') + '><span><b>' + esc(c[1]) + '</b></span></label>'; }).join('') + '</div>';
  }
  function vPlan() {
    if (!hasReport()) return '<h2>Business case plan</h2><p class="tk-empty">Enter the project cost in step 2 first.</p>';
    var m = model();
    var h = '<h2>Your business case</h2><p class="muted">Add the risks you see, tick the checklist and make the call. The one-page case below updates as you go and is saved in this browser.</p>';
    h += '<h3 class="ak-h3">Risks and how you will handle them <span class="hint" style="font-weight:400;font-size:14px">(up to six)</span></h3>';
    S.risks.forEach(function (a, i) {
      h += '<div class="iv-risk" data-c="' + a.id + '"><div class="tk-field"><label for="ivr' + a.id + '">Risk ' + (i + 1) + '</label><input id="ivr' + a.id + '" data-act="rtxt" data-k="risk" maxlength="160" value="' + esc(a.risk) + '" placeholder="e.g. Start-up takes longer than planned"></div>' +
        '<div class="tk-field"><label for="ivm' + a.id + '">How you will handle it</label><input id="ivm' + a.id + '" data-act="rtxt" data-k="mit" maxlength="200" value="' + esc(a.mit) + '" placeholder="e.g. Integrator trains two operators; year 1 planned at half the benefit"></div>' +
        '<div class="tk-field"><label for="ivo' + a.id + '">Owner</label><input id="ivo' + a.id + '" data-act="rtxt" data-k="owner" maxlength="80" value="' + esc(a.owner) + '"></div>' +
        '<button type="button" class="tk-x" data-act="rdel" aria-label="Remove risk ' + (i + 1) + '">×</button></div>';
    });
    if (S.risks.length < 6) h += '<button type="button" class="ox-addbtn" data-act="radd">+ Add a risk</button>';
    h += '<h3 class="ak-h3">Go/no-go checklist</h3><div id="iv-chk">' + checklistHtml(m) + '</div>';
    var sg = suggest(m);
    h += '<h3 class="ak-h3">Recommendation</h3><div class="tk-grid2" style="align-items:end"><div class="tk-field"><label for="iv-rec">Your recommendation</label><select id="iv-rec" data-rec="1">' + RECS.map(function (r) { return '<option value="' + r[0] + '"' + (S.rec === r[0] ? ' selected' : '') + '>' + r[1] + '</option>'; }).join('') + '</select></div><p class="iv-sugg" id="iv-sugg">' + suggHtml(sg) + '</p></div>';
    h += '<h3 class="ak-h3">Your actions for the next 90 days <span class="hint" style="font-weight:400;font-size:14px">(up to five)</span></h3>';
    S.acts.forEach(function (a, i) {
      h += '<div class="fh-act iv-act" data-c="' + a.id + '"><div class="tk-field"><label for="iva' + a.id + '">Action ' + (i + 1) + '</label><input id="iva' + a.id + '" data-act="atxt" data-k="text" maxlength="160" value="' + esc(a.text) + '" placeholder="e.g. Meet the bank with this business case"></div>' +
        '<div class="tk-field"><label for="ivw' + a.id + '">Owner</label><input id="ivw' + a.id + '" data-act="atxt" data-k="owner" maxlength="80" value="' + esc(a.owner) + '"></div>' +
        '<div class="tk-field"><label for="ivd' + a.id + '">Due</label><input id="ivd' + a.id + '" data-act="atxt" data-k="due" maxlength="40" value="' + esc(a.due) + '"></div>' +
        '<button type="button" class="tk-x" data-act="adel" aria-label="Remove action ' + (i + 1) + '">×</button></div>';
    });
    if (S.acts.length < 5) h += '<button type="button" class="ox-addbtn" data-act="aadd">+ Add an action</button>';
    return h + '<div id="iv-sop" style="margin-top:26px">' + sopHtml() + '</div>';
  }
  function suggHtml(sg) { return '<b>Suggested: ' + RECN[sg.k] + '.</b> ' + esc(sg.why); }
  function recFinal(sg) { return S.rec ? RECN[S.rec] : RECN[sg.k]; }
  /* V2: when the owner overrides the suggestion, say so next to the reason (the reason belongs to the suggestion) */
  function whyText(sg) { return S.rec && S.rec !== sg.k ? 'Your own call. The toolkit suggested "' + RECN[sg.k] + '": ' + sg.why : sg.why; }
  function tbl(head, rows) { return '<p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st">' + (head ? '<thead><tr>' + head.map(function (x) { return '<th scope="col">' + x + '</th>'; }).join('') + '</tr></thead>' : '') + '<tbody>' + rows.join('') + '</tbody></table></div>'; }
  function sopHtml() {
    var b = S.biz, p = S.proj, m = model(), fu = funding(m), be = breakEven(), tr = tornado(), sg = suggest(m), ws = {};
    SCN.forEach(function (s) { ws[s[0]] = scen(s[0]); });
    var h = '<div class="tk-sop"><div class="sop-head"><div><div class="ttl">Investment Business Case</div><div class="co">' + esc(b.name || 'Your business') + (p.name ? ' · ' + esc(p.name) : '') + ' · ' + new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long' }) + '</div></div><img src="assets/img/chmltech-logo.png" alt="Chmltech"></div>';
    h += '<div class="sop-goal"><div class="lb">The decision</div><p>' + esc(p.dec || ('Invest ' + money(m.cost) + (p.name ? ' in ' + p.name : '') + '.')) + '</p></div><div class="ox-pb">';
    h += '<div class="sop-sec"><h3>The numbers</h3>' + tbl(null, [['Project cost', money(m.cost)], ['Yearly benefit at full performance', money(m.B) + ' less ' + money(V('run', 0)) + ' running costs'], ['NPV at ' + Math.round(m.r * 1000) / 10 + '%, ' + yrs(m.N), money(m.npv)], ['IRR', irrS(m.irr)], ['Payback (discounted)', fmtPb(m.pb, m.N) + ' (' + fmtPb(m.dpb, m.N) + ')'], ['ROI over the life', fmtRoi(m.roi)], ['Break-even yearly benefit', be ? (be.b > 0 ? money(be.b) : 'covered with no benefit') : '–']].map(function (x) { return '<tr><th scope="row">' + x[0] + '</th><td>' + esc(x[1]) + '</td></tr>'; })) +
      (m.T > 0 ? '<p class="ox-sum">After tax at ' + Math.round(m.T * 1000) / 10 + '%, without CCA.</p>' : '<p class="ox-sum">Before tax.</p>') + '</div>';
    h += '<div class="sop-sec"><h3>Scenarios</h3>' + tbl(['', 'NPV', 'IRR', 'Payback'], SCN.map(function (s) { var x = ws[s[0]], v = S.sc[s[0]]; return '<tr><th scope="row">' + s[1] + '<br><small class="muted">' + v.b + '% benefits, ' + v.c + '% cost' + (v.d ? ', ' + v.d + ' mo late' : '') + '</small></th><td' + (x.npv < 0 ? ' class="neg"' : '') + '>' + money(x.npv) + '</td><td>' + esc(irrS(x.irr)) + '</td><td>' + fmtPb(x.pb, x.N) + '</td></tr>'; })) +
      '<p class="ox-sum">Most sensitive: ' + tr.slice(0, 3).map(function (x) { return esc(x.n.toLowerCase()) + ' (±' + kmoney(x.sw / 2) + ')'; }).join(', ') + '.</p></div>';
    h += '<div class="sop-sec"><h3>Funding</h3>' + (fu.any ? tbl(null, [['Grant and tax credit', money(fu.grant + fu.credit)], ['NPV with them', money(fu.npvG)]].concat(fu.loan ? [['Loan', money(fu.L) + ' over ' + yrs(fu.n) + ', ' + money(fu.pmt) + ' a year'], ['Your cash at the start', money(-fu.cfO[0])], ['NPV of your cash, with the loan', money(fu.npvO)], ['Payback of your cash', fmtPb(fu.pbO, fu.H)]] : []).map(function (x) { return '<tr><th scope="row">' + x[0] + '</th><td>' + esc(x[1]) + '</td></tr>'; })) + '<p class="ox-sum">Assumptions until a program approves them.</p>' : '<p class="tk-empty">No funding entered. <a href="funding">Check the Funding Match</a>.</p>') + '</div>';
    var rk = S.risks.filter(function (r) { return r.risk.trim(); });
    h += '<div class="sop-sec"><h3>Recommendation</h3><p class="iv-rec"><b>' + esc(recFinal(sg)) + '</b></p><p style="font-size:14px">' + esc(whyText(sg)) + '</p><ul class="iv-cl">' + CHECKS.map(function (c) { return '<li class="' + (S.checks[c[0]] ? 'y' : 'n') + '"><span aria-hidden="true">' + (S.checks[c[0]] ? '✓' : '○') + '</span> ' + esc(c[1]) + '<span class="visually-hidden">' + (S.checks[c[0]] ? ': done' : ': open') + '</span></li>'; }).join('') + '</ul></div>';
    h += '<div class="sop-sec ox-span"><h3>Risks and mitigations</h3>' + (rk.length ? tbl(['Risk', 'How we will handle it', 'Owner'], rk.map(function (r) { return '<tr><th scope="row">' + esc(r.risk) + '</th><td>' + esc(r.mit || 'to be set') + '</td><td>' + esc(r.owner || 'to be set') + '</td></tr>'; })) : '<p class="tk-empty">No risks entered yet. Add them above.</p>') + '</div>';
    var ac = S.acts.filter(function (a) { return a.text.trim(); });
    h += '<div class="sop-sec ox-span"><h3>The next 90 days</h3>' + (ac.length ? tbl(['Action', 'Owner', 'Due'], ac.map(function (a) { return '<tr><th scope="row">' + esc(a.text) + '</th><td>' + esc(a.owner || 'to be set') + '</td><td>' + esc(a.due || 'to be set') + '</td></tr>'; })) : '') +
      '<ol class="ox-90"><li><b>Days 1–30:</b> get final quotes, measure today\'s baseline, and check funding on the Funding Match before you commit any spending.</li><li><b>Days 31–60:</b> take this case to your lender and accountant, close the open checklist items, and make the go/no-go decision.</li><li><b>Days 61–90:</b> if it is a go, sign with an acceptance test in the contract, plan installation and training, and set up a monthly check of actual benefits against this case.</li></ol></div>';
    return h + '</div><div class="sop-foot"><span>Made with the Chmltech Investment Business Case Toolkit · chmltech.com/investment-business-case-toolkit</span><span>A planning aid, not financial or tax advice</span></div></div>';
  }

  /* ---------- Events ---------- */
  function go(n) {
    S.done[S.step] = true; S.step = Math.max(0, Math.min(STEPS.length - 1, n)); render();
    var top = document.getElementById('toolkit'); if (top && top.scrollIntoView) top.scrollIntoView({ behavior: 'smooth', block: 'start' });
    var h = $('#iv-pane h2'); if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
    announce('Step ' + (S.step + 1) + ' of ' + STEPS.length + ': ' + STEPS[S.step]);
  }
  function rowKey(el) { var r = el.closest('[data-c]'); return r ? r.getAttribute('data-c') : null; }
  function hasData() { return !!(S.biz.name || S.proj.name || S.proj.dec || CF.some(function (f) { return CFD[f[0]] === undefined && isN(S.cf[f[0]]); }) || FD.some(function (f) { return isN(S.fund[f[0]]); }) || S.risks.length || S.acts.length || Object.keys(S.checks).length); }
  var armT = {};
  function arm(btn, label, armed) {
    if (btn.getAttribute('data-sure') === '1') { clearTimeout(armT[btn.id]); btn.textContent = label; btn.removeAttribute('data-sure'); return true; }
    btn.textContent = armed; btn.setAttribute('data-sure', '1');
    armT[btn.id] = setTimeout(function () { btn.textContent = label; btn.removeAttribute('data-sure'); }, 4000);
    return false;
  }
  function refresh() {
    var el;
    if ((el = document.getElementById('iv-tot'))) el.innerHTML = totHtml();
    if ((el = document.getElementById('iv-res'))) el.innerHTML = cashRes();
    SCN.forEach(function (s) { var e = document.getElementById('iv-scr-' + s[0]); if (e) e.innerHTML = scRes(s[0]); });
    if ((el = document.getElementById('iv-torn'))) el.innerHTML = tornHtml();
    if ((el = document.getElementById('iv-be'))) el.innerHTML = beHtml();
    if ((el = document.getElementById('iv-fres'))) el.innerHTML = fundRes();
    refreshPlan();
  }
  function refreshPlan() {
    var el;
    if (S.step !== 4 || !hasReport()) return;
    var m = model();
    if ((el = document.getElementById('iv-sugg'))) el.innerHTML = suggHtml(suggest(m));
    if ((el = document.getElementById('iv-sop'))) el.innerHTML = sopHtml();
  }
  root.addEventListener('click', function (e) {
    var t = e.target.closest('button'); if (!t) return;
    var a = t.getAttribute('data-act'), k = rowKey(t);
    if (t.hasAttribute('data-go')) return go(+t.getAttribute('data-go'));
    if (t.id === 'iv-next') return go(S.step + 1);
    if (t.id === 'iv-back') return go(S.step - 1);
    if (t.id === 'iv-example') { if (!hasData() || arm(t, 'Try it with an example', 'Click again to replace your answers')) { S = example(); render(); announce('Example loaded'); } return; }
    if (t.id === 'iv-reset') { if (arm(t, 'Start over', 'Click again to clear everything')) { S = blank(); render(); announce('All answers cleared'); } return; }
    if (a === 'radd' && S.risks.length < 6) { var nr = { id: nid(), risk: '', mit: '', owner: '' }; S.risks.push(nr); render(); var f = document.getElementById('ivr' + nr.id); if (f) f.focus(); announce('Risk added'); }
    else if (a === 'rdel' && k) { S.risks = S.risks.filter(function (x) { return x.id !== k; }); render(); var rb = $('[data-act="radd"]'); if (rb) rb.focus(); announce('Risk removed'); }
    else if (a === 'aadd' && S.acts.length < 5) { var na = { id: nid(), text: '', owner: '', due: '' }; S.acts.push(na); render(); var g = document.getElementById('iva' + na.id); if (g) g.focus(); announce('Action added'); }
    else if (a === 'adel' && k) { S.acts = S.acts.filter(function (x) { return x.id !== k; }); render(); var ab = $('[data-act="aadd"]'); if (ab) ab.focus(); announce('Action removed'); }
  });
  function bad(t, keep, msg) { t.value = keep; announce(msg); var p = t.closest('.tk-field'); if (p) { var m = p.querySelector('.iv-bad'); if (!m) { m = document.createElement('p'); m.className = 'iv-bad ox-err'; p.appendChild(m); } m.textContent = msg; } }
  function clearBad(t) { var p = t.closest('.tk-field'); var m = p && p.querySelector('.iv-bad'); if (m) m.parentNode.removeChild(m); }
  function spec(list, k) { return list.filter(function (x) { return x[0] === k; })[0]; }
  root.addEventListener('change', function (e) {
    var t = e.target, a = t.getAttribute('data-act'), k = rowKey(t);
    var prevOf = function () { return t.hasAttribute('data-n') ? S.cf[t.getAttribute('data-n')] : t.hasAttribute('data-fd') ? S.fund[t.getAttribute('data-fd')] : t.hasAttribute('data-sc') && S.sc[t.getAttribute('data-sc')] ? S.sc[t.getAttribute('data-sc')][t.getAttribute('data-k')] : ''; };
    if (t.validity && t.validity.badInput) { bad(t, prevOf(), 'Enter digits only, for example 430000, with no commas or $ sign. Kept the previous value.'); return; }
    if (t.hasAttribute('data-b')) { var bf = t.getAttribute('data-b'); S.biz[bf] = bf === 'name' ? str(t.value, 120) : bf === 'industry' ? (INDS.indexOf(t.value) > -1 ? t.value : '') : (SIZES.indexOf(t.value) > -1 ? t.value : ''); save(); return; }
    if (t.hasAttribute('data-p')) { var pf = t.getAttribute('data-p'); S.proj[pf] = pf === 'type' ? (TYPES.indexOf(t.value) > -1 ? t.value : '') : str(t.value, pf === 'dec' ? 300 : 120); save(); return; }
    if (t.hasAttribute('data-n')) {
      var f = spec(CF, t.getAttribute('data-n')); if (!f) return;
      var v = num(t.value, f[3], f[4]);
      if (t.value !== '' && v === '') { bad(t, prevOf(), f[1] + ' must be ' + f[3] + ' to ' + f[4].toLocaleString('en-CA') + '. Kept the previous value.'); return; }
      if (v !== '' && f[5]) { v = Math.round(v); t.value = v; }
      if (v === '' && CFD[f[0]] !== undefined) { v = CFD[f[0]]; t.value = v; announce(f[1] + ' set to the default, ' + v); }
      clearBad(t); S.cf[f[0]] = v; save(); refresh();
      if (ok()) { var m = model(); announce('NPV ' + money(m.npv) + ', payback ' + fmtPb(m.pb, m.N)); }
      return;
    }
    if (t.hasAttribute('data-sc')) {
      var sk = t.getAttribute('data-sc'), sf = t.getAttribute('data-k'), lim = sf === 'd' ? 36 : 300;
      if (!S.sc[sk] || ['b', 'c', 'd'].indexOf(sf) < 0) return;
      var sv = num(t.value, 0, lim);
      if (sv === '') { bad(t, S.sc[sk][sf], (sf === 'd' ? 'Delay must be 0 to 36 months' : 'Enter 0 to 300%') + '. Kept the previous value.'); return; }
      if (sf === 'd') { sv = Math.round(sv); t.value = sv; }
      clearBad(t); S.sc[sk][sf] = sv; save(); refresh(); announce(SCN.filter(function (s) { return s[0] === sk; })[0][1] + ' NPV ' + money(scen(sk).npv)); return;
    }
    if (t.hasAttribute('data-fd')) {
      var g = spec(FD, t.getAttribute('data-fd')); if (!g) return;
      var fv = num(t.value, g[3], g[4]);
      if (t.value !== '' && fv === '') { bad(t, prevOf(), g[1] + ' must be ' + g[3] + ' to ' + g[4].toLocaleString('en-CA') + '. Kept the previous value.'); return; }
      if (fv !== '' && g[5]) { fv = Math.round(fv); t.value = fv; }
      clearBad(t); S.fund[g[0]] = fv; save(); refresh(); var fu = funding(); announce('NPV with funding ' + money(fu.loan ? fu.npvO : fu.npvG)); return;
    }
    if (t.hasAttribute('data-fsel')) {
      var fk = t.getAttribute('data-fsel');
      if (fk === 'gmode') { S.fund.gmode = t.value === 'fixed' ? 'fixed' : 'pct'; render(); }
      else if (fk === 'cref') { S.fund.cref = t.value === 'non' ? 'non' : 'ref'; save(); refresh(); }
      return;
    }
    if (a === 'chk' && k && CHECKS.some(function (c) { return c[0] === k; })) {
      if (t.checked) S.checks[k] = true; else delete S.checks[k];
      var lab = t.closest('.ak-case'); if (lab) lab.classList.toggle('on', t.checked); save(); refreshPlan(); announce(t.checked ? 'Checklist item done' : 'Checklist item open'); return;
    }
    if (t.hasAttribute('data-rec')) { S.rec = RECN[t.value] && own(RECN, t.value) ? t.value : ''; save(); refreshPlan(); return; }
  });
  root.addEventListener('input', function (e) {
    var t = e.target, a = t.getAttribute('data-act'), k = rowKey(t);
    if (t.getAttribute('data-b') === 'name') { S.biz.name = str(t.value, 120); save(); return; }
    if (t.getAttribute('data-p') === 'name' || t.getAttribute('data-p') === 'dec') { var pf = t.getAttribute('data-p'); S.proj[pf] = str(t.value, pf === 'dec' ? 300 : 120); save(); return; }
    var lim = { risk: 160, mit: 200, owner: 80, text: 160, due: 40 }, f = t.getAttribute('data-k');
    if (a === 'rtxt' && k) { var x = S.risks.filter(function (z) { return z.id === k; })[0]; if (x && (f === 'risk' || f === 'mit' || f === 'owner')) { x[f] = str(t.value, lim[f]); save(); schedPlan(); } }
    if (a === 'atxt' && k) { var y = S.acts.filter(function (z) { return z.id === k; })[0]; if (y && (f === 'text' || f === 'owner' || f === 'due')) { y[f] = str(t.value, lim[f]); save(); schedPlan(); } }
  });
  var planT = null;
  function schedPlan() { clearTimeout(planT); planT = setTimeout(function () { var el = document.getElementById('iv-sop'); if (el && S.step === 4 && hasReport()) el.innerHTML = sopHtml(); }, 250); }

  /* ---------- Example (fictional; the company from the Working capital and Profitability series) ---------- */
  function example() {
    var x = blank();
    x.biz = { name: 'Fraser Precision Fabricators (example)', industry: 'Manufacturing', size: '10–49' };
    x.proj = { name: 'Robotic welding cell', type: 'Automation or robotics', dec: 'Approve $430,000 for a robotic welding cell on the bracket and frame line, to move two welders to custom work and add capacity for the new trailer-frame contract.' };
    x.cf = { eq: 350000, inst: 40000, train: 15000, oth: 25000, sav: 120000, mar: 40000, run: 18000, ramp: 50, salv: 30000, life: 10, rate: 10, tax: '', target: 4 };
    x.fund = { gmode: 'pct', gpct: 20, gfix: '', gcap: 75000, cpct: '', cbase: '', cref: 'ref', lamt: 300000, lrate: 8, lyrs: 7 };
    x.risks = [
      { id: 'xr1', risk: 'Weld quality on short-run parts falls below spec', mit: 'Trial our five highest-volume parts at the integrator before the order; acceptance test in the contract', owner: 'Production manager' },
      { id: 'xr2', risk: 'Start-up takes longer than planned', mit: 'Integrator trains two operators; year 1 is planned at half the benefit', owner: 'Plant manager' },
      { id: 'xr3', risk: 'Not enough work for the second shift', mit: 'Load the cell from the confirmed trailer-frame backlog; review volume at month 6', owner: 'Sales manager' }
    ];
    x.checks = { quotes: true, base: true, loan: true };
    x.acts = [
      { id: 'xa1', text: 'Run trial parts at the integrator and agree the acceptance test', owner: 'Production manager', due: '31 January' },
      { id: 'xa2', text: 'Check grant timing on the Funding Match before signing anything', owner: 'Controller', due: '15 January' },
      { id: 'xa3', text: 'Take this business case to the bank', owner: 'Owner', due: '15 February' }
    ];
    x.step = 1; x.done = { 0: true };
    return x;
  }

  /* ---------- Emailed report (main.js sends the form to the report worker with report_kind=invest) ---------- */
  function irrT(x) { return x.t; }
  function reportSecs() {
    var secs = [], n = 1, m = model(), fu = funding(m), be = breakEven(), tr = tornado(), sg = suggest(m), p = S.proj;
    secs.push([(n++) + '. The decision', (p.dec || 'Invest ' + money(m.cost) + (p.name ? ' in ' + p.name : '') + '.') + (p.type ? '\nType of investment: ' + p.type + '.' : '')]);
    secs.push([(n++) + '. The numbers', ['- Project cost: ' + money(m.cost) + ' (equipment ' + money(V('eq', 0)) + ', installation ' + money(V('inst', 0)) + ', training ' + money(V('train', 0)) + ', other ' + money(V('oth', 0)) + ')',
      '- Each year at full performance: savings ' + money(V('sav', 0)) + ', extra margin ' + money(V('mar', 0)) + ', running costs ' + money(V('run', 0)) + (V('ramp', 100) < 100 ? '; year 1 at ' + V('ramp', 100) + '% of the benefit' : ''),
      '- Project life ' + yrs(m.N) + ', salvage ' + money(V('salv', 0)) + ', discount rate ' + Math.round(m.r * 1000) / 10 + '%, ' + (m.T > 0 ? 'income tax ' + Math.round(m.T * 1000) / 10 + '% (no CCA)' : 'before tax'),
      '- NPV: ' + money(m.npv), '- IRR: ' + irrT(m.irr), '- Payback: ' + fmtPb(m.pb, m.N) + '; discounted payback: ' + fmtPb(m.dpb, m.N), '- ROI over the life: ' + fmtRoi(m.roi) + ' (total net gain ÷ cost, not discounted)',
      be ? '- Break-even yearly benefit: ' + (be.b > 0 ? money(be.b) + ' (' + Math.round(be.m * 100) + '% of your estimate)' : 'covered even with no benefit') : ''].filter(Boolean).join('\n') +
      '\nCash flow by year: ' + m.cf.map(function (v, i) { return i + ': ' + kmoney(v); }).join(', ') + '.']);
    secs.push([(n++) + '. Scenarios and sensitivity', SCN.map(function (s) { var x = scen(s[0]), v = S.sc[s[0]]; return '- ' + s[1] + ' (' + v.b + '% benefits, ' + v.c + '% cost, ' + v.d + ' months late): NPV ' + money(x.npv) + ', IRR ' + irrS(x.irr) + ', payback ' + fmtPb(x.pb, x.N); }).join('\n') +
      '\nNPV for each driver 20% worse and better:\n' + tr.map(function (x) { return '- ' + x.n + ': ' + money(Math.min(x.lo, x.hi)) + ' to ' + money(Math.max(x.lo, x.hi)); }).join('\n')]);
    secs.push([(n++) + '. Funding', fu.any ? ['- Grant: ' + money(fu.grant) + '; tax credit: ' + money(fu.credit) + (fu.credit > 0 ? ' (' + (S.fund.cref === 'ref' ? 'refundable' : 'non-refundable: only has value if you owe that much tax') + ')' : ''), '- NPV with grant and credit: ' + money(fu.npvG) + ' (without: ' + money(m.npv) + '); payback ' + fmtPb(fu.pbG, m.N),
      fu.loan ? '- Loan: ' + money(fu.L) + ' at ' + Math.round(fu.lr * 10000) / 100 + '% over ' + yrs(fu.n) + ', ' + money(fu.pmt) + ' a year (' + money(fu.totInt) + ' interest in total)' : '', fu.loan ? '- Your cash at the start: ' + money(-fu.cfO[0]) + '; NPV of your cash with the loan: ' + money(fu.npvO) + '; payback ' + fmtPb(fu.pbO, fu.H) : '',
      fu.loan ? '- Your cash by year after loan payments: ' + fu.cfO.map(function (v, i) { return i + ': ' + kmoney(v); }).join(', ') : ''].filter(Boolean).join('\n') + '\nThese are your assumptions until a program or lender approves them.\n- Find programs that may fit: Funding Match ' + SITE + 'funding' : 'No funding entered.\n- Find programs that may fit: Funding Match ' + SITE + 'funding']);
    var rk = S.risks.filter(function (r) { return r.risk.trim(); });
    secs.push([(n++) + '. Risks and mitigations', rk.length ? rk.map(function (r) { return '- ' + r.risk + '. Handling: ' + (r.mit || 'to be set') + '. Owner: ' + (r.owner || 'to be set'); }).join('\n') : 'No risks entered yet.']);
    secs.push([(n++) + '. Recommendation', 'Recommendation: ' + recFinal(sg) + '.\n' + whyText(sg) + '\nGo/no-go checklist:\n' + CHECKS.map(function (c) { return '- [' + (S.checks[c[0]] ? 'done' : 'open') + '] ' + c[1]; }).join('\n')]);
    var ac = S.acts.filter(function (a) { return a.text.trim(); });
    secs.push([(n++) + '. The next 90 days', (ac.length ? ac.map(function (a) { return '- ' + a.text + '. Owner: ' + (a.owner || 'to be set') + '. Due: ' + (a.due || 'to be set'); }).join('\n') + '\n' : '') +
      '- Days 1 to 30: get final quotes, measure today\'s baseline, and check funding before you commit any spending.\n- Days 31 to 60: take this case to your lender and accountant, close the open checklist items, and decide.\n- Days 61 to 90: if it is a go, sign with an acceptance test, plan installation and training, and track actual benefits monthly against this case.']);
    secs.push([(n++) + '. Further reading', ['- Does the OEE project pay back? ' + SITE + 'post/oee-project-payback', '- Automation ROI for SME warehouses ' + SITE + 'post/automation-roi-for-sme-warehouses-robots-pick-to-light-and-vertical-lifts',
      '- Contribution margin and break-even ' + SITE + 'post/contribution-margin-and-break-even-for-smes', '- Budgeting for AI: real cost and payback ' + SITE + 'post/budgeting-for-ai-real-cost-and-payback-for-smes', '- Corporate Strategy and Growth Toolkit ' + SITE + 'corporate-strategy-growth-toolkit', '- Financial Health and Cash Toolkit ' + SITE + 'financial-health-toolkit'].join('\n')]);
    secs.push([(n++) + '. Important', 'This is a planning aid based on the numbers you entered. Tax is simplified (no capital cost allowance, so after-tax figures are usually understated), and grant, credit and loan figures are your assumptions, not program or lender commitments. It is not accounting, tax, legal or financial advice; check decisions with your accountant and lender.']);
    return secs;
  }
  function loadJsPDF() {
    if (window.jspdf) return Promise.resolve(window.jspdf);
    return new Promise(function (okk, no) { var sc = document.createElement('script'); sc.src = 'assets/js/vendor/jspdf.umd.min.js'; sc.onload = function () { window.jspdf ? okk(window.jspdf) : no(); }; sc.onerror = no; document.head.appendChild(sc); });
  }
  function logoData() { var im = document.querySelector('.brand img'); if (!im || !im.naturalWidth) return null; try { var c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight; c.getContext('2d').drawImage(im, 0, 0); return { d: c.toDataURL('image/png'), r: im.naturalWidth / im.naturalHeight }; } catch (e) { return null; } }
  function pdfTxt(x) { return String(x).replace(/→/g, 'to').replace(/[\u2212]/g, '-').replace(/×/g, 'x').replace(/÷/g, '/').replace(/±/g, '+/-').replace(/[^\x00-\xff–—‘’“”•…€™]/g, ''); }
  function makePdf() {
    if (!hasReport()) return Promise.reject(new Error('empty'));
    var secs = reportSecs(), m = model();
    return loadJsPDF().then(function (J) {
      var doc = new J.jsPDF({ unit: 'mm', format: 'a4' }), Wp = 210, M = 18, CW = Wp - 2 * M, y = 0, logo = logoData();
      var NAVY = [11, 42, 90], MUT = [90, 100, 117], LINE = [214, 220, 230], BLUE = [11, 111, 164];
      var who = String((document.getElementById('iv-rname') || {}).value || '').trim(), co = String((document.getElementById('iv-rco') || {}).value || '').trim();
      var date = new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' });
      function col(c) { doc.setTextColor(c[0], c[1], c[2]); }
      function head() { if (logo) doc.addImage(logo.d, 'PNG', M, 9, 12 * logo.r, 12, 'chmllogo', 'FAST'); doc.setFont('helvetica', 'normal'); doc.setFontSize(8.5); col(MUT);
        doc.text('Investment Business Case Toolkit  |  Business Case', Wp - M, 15, { align: 'right' }); doc.text(date, Wp - M, 19, { align: 'right' });
        doc.setDrawColor(NAVY[0], NAVY[1], NAVY[2]); doc.setLineWidth(0.6); doc.line(M, 24, Wp - M, 24); y = 32; }
      function room(h) { if (y + h > 274) { doc.addPage(); head(); } }
      function para(t, o) { o = o || {}; var size = o.size || 9.6, lh = size * 0.47, x = M + (o.ind || 0), w = CW - (o.ind || 0);
        doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal'); var lines = doc.splitTextToSize(pdfTxt(t), w - (o.hang || 0));
        room(lh * lines.length + 1); doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal');
        lines.forEach(function (ln, i) { col(o.color || [40, 48, 62]); doc.text(ln, x + (i && o.hang ? o.hang : 0), y); y += lh; }); }
      head();
      doc.setFillColor(NAVY[0], NAVY[1], NAVY[2]); doc.rect(M, y - 4, CW, 30, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(21); doc.setTextColor(255, 255, 255); doc.text('Your Investment Business Case', M + 7, y + 7);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(10.5);
      doc.text(pdfTxt('Prepared for ' + ([who, S.biz.name || co].filter(Boolean).join(', ') || 'your business')).slice(0, 95), M + 7, y + 15);
      doc.text(pdfTxt([S.proj.name, S.biz.industry, date].filter(Boolean).join('  |  ')).slice(0, 95), M + 7, y + 21);
      y += 34;
      /* key figures band */
      var kf = [['NPV', kmoney(m.npv)], ['IRR', irrS(m.irr)], ['Payback', fmtPb(m.pb, m.N)], ['Project cost', kmoney(m.cost)]], bw = CW / 4;
      kf.forEach(function (k, i) { doc.setFillColor(243, 248, 252); doc.rect(M + i * bw + (i ? 1 : 0), y, bw - 1, 16, 'F'); doc.setFont('helvetica', 'normal'); doc.setFontSize(8); col(MUT); doc.text(k[0].toUpperCase(), M + i * bw + 4, y + 5.5);
        doc.setFont('helvetica', 'bold'); doc.setFontSize(12.5); col(NAVY); doc.text(pdfTxt(k[1]).slice(0, 22), M + i * bw + 4, y + 12.5); });
      y += 22;
      secs.forEach(function (sec) {
        room(28); y += 3; doc.setFont('helvetica', 'bold'); doc.setFontSize(13); col(NAVY); doc.text(pdfTxt(sec[0]), M, y);
        doc.setDrawColor(LINE[0], LINE[1], LINE[2]); doc.setLineWidth(0.3); doc.line(M, y + 2, Wp - M, y + 2); y += 8;
        String(sec[1]).split('\n').forEach(function (ln) {
          if (!ln.trim()) { y += 2.5; return; }
          var t = pdfTxt(ln);
          if (/^- /.test(t)) { var uu = /(https?:\/\/\S+)$/.exec(t); if (uu) room(12); para('•  ' + (uu ? t.slice(2, uu.index).replace(/\s+$/, '') : t.slice(2)), { ind: 2, hang: 4 });
            if (uu) { room(6); doc.setFontSize(9); doc.setFont('helvetica', 'bold'); doc.setTextColor(BLUE[0], BLUE[1], BLUE[2]); doc.textWithLink(uu[1].replace('https://', ''), M + 6, y, { url: uu[1] }); y += 4.5; } return; }
          para(t.trim());
        });
        y += 2;
      });
      room(30); y += 4; doc.setFillColor(232, 238, 247); doc.rect(M, y, CW, 20, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(11); col(NAVY); doc.text('Make the case to your lender', M + 6, y + 8);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(9.5); doc.text('Free 30-minute business case review:  www.chmltech.com/book   |   info@chmltech.com', M + 6, y + 14.5);
      doc.link(M, y, CW, 20, { url: SITE + 'book' });
      var np = doc.getNumberOfPages();
      for (var i = 1; i <= np; i++) { doc.setPage(i); doc.setDrawColor(LINE[0], LINE[1], LINE[2]); doc.setLineWidth(0.3); doc.line(M, 283, Wp - M, 283); doc.setFont('helvetica', 'normal'); doc.setFontSize(8); col(MUT);
        doc.text('Chmltech Ltd.  |  Vancouver, BC  |  www.chmltech.com', M, 288); doc.text('Page ' + i + ' of ' + np, Wp - M, 288, { align: 'right' }); }
      doc.setProperties({ title: 'Your Investment Business Case — Chmltech', author: 'Chmltech Ltd.', subject: 'Investment Business Case Toolkit report' });
      var slug = (S.biz.name || co || 'Report').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^A-Za-z0-9]+/g, '_').replace(/^_|_$/g, '').slice(0, 40) || 'Report';
      return { doc: doc, file: 'Chmltech_Investment_Business_Case_' + slug + '.pdf' };
    });
  }
  window.ChmlReportText = function () { return hasReport() ? (S.biz.name ? 'Business: ' + S.biz.name + '\n' : '') + (S.proj.name ? 'Investment: ' + S.proj.name + '\n' : '') + (S.biz.size ? 'Employees: ' + S.biz.size + '\n' : '') + '\n' + reportSecs().map(function (x) { return x[0] + '\n' + x[1]; }).join('\n\n') : ''; };
  window.ChmlReportIndustry = function () { return S.biz.industry || ''; };
  window.ChmlReportPdf = function () { return makePdf().then(function (o) { return { blob: o.doc.output('blob'), file: o.file }; }); };
  if (/[?&]ivtest=1/.test(location.search)) window.ChmlIVTest = { pdf: makePdf, text: window.ChmlReportText, model: model, scen: scen, tornado: tornado, breakEven: breakEven, funding: funding, irr: irr, payback: payback, state: function () { return S; } };

  render();
})();
