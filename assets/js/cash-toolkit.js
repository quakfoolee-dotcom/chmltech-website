/* Chmltech Financial Health & Cash Toolkit — V2 (red-team fixes)
   Steps: 0 Start here (business; what to have ready)
          1 Your numbers (last year's income statement and balance sheet)
          2 Cash cycle (DSO, DIO, DPO, cash conversion cycle; targets, cash released, levers and actions)
          3 Ratio health check (eight ratios against general rules of thumb)
          4 13-week cash flow (weekly receipts and payments, running balance, lowest week, minimum cash, operating line)
          5 Cash health plan (summary and actions; emailed report)
   Answers stay in this browser (localStorage, if allowed). The emailed report uses report_kind=cash (report worker V36). */
(function () {
  'use strict';
  var root = document.getElementById('fh');
  if (!root) return;
  var KEY = 'chm_cash_toolkit_v1';
  var SITE = 'https://www.chmltech.com/';
  var STEPS = ['Start here', 'Your numbers', 'Cash cycle', 'Ratio check', '13-week cash flow', 'Cash health plan'];
  var INDS = ['Manufacturing', 'Distribution and wholesale', 'Construction and trades', 'Retail and e-commerce', 'Food and beverage', 'Professional services', 'Technology', 'Health care', 'Other'];
  var SIZES = ['1–9', '10–49', '50–99', '100–499'];
  /* key, label, hint, group, min */
  var FIN = [
    ['rev', 'Revenue (sales)', 'Last 12 months or last year-end', 'is', 0], ['cogs', 'Cost of goods sold', 'Materials, direct labour and production costs', 'is', 0],
    ['opex', 'Operating expenses', 'Selling, admin and overhead, before depreciation and interest', 'is', 0], ['int', 'Interest expense', 'On loans, leases and the operating line', 'is', 0],
    ['cash', 'Cash in the bank', 'At year-end', 'bs', 0], ['ar', 'Accounts receivable', 'What customers owe you', 'bs', 0], ['inv', 'Inventory', 'Materials, work in progress and finished goods', 'bs', 0],
    ['oca', 'Other current assets', 'Prepaid expenses, deposits, tax refunds due', 'bs', 0], ['ap', 'Accounts payable', 'What you owe suppliers', 'bs', 0],
    ['ocl', 'Other current liabilities', 'Accrued wages, taxes owing, the operating line used, loan payments due within a year', 'bs', 0],
    ['debt', 'Total debt', 'All loans and leases, including the current portion and the operating line used', 'bs', 0], ['equity', 'Owners\' equity', 'Share capital plus retained earnings (can be negative)', 'bs', -1]
  ];
  /* id, lever, action, link */
  var LEVERS = [
    ['r1', 'dso', 'Invoice the same day the job ships or is finished', ''], ['r2', 'dso', 'Take deposits or progress billing on large jobs', ''],
    ['r3', 'dso', 'Offer card and EFT payment; send a reminder before the due date', ''], ['r4', 'dso', 'Credit-check new customers and set credit limits', ''],
    ['r5', 'dso', 'Call on the first day an invoice is overdue, not day 30', ''],
    ['i1', 'dio', 'Classify stock A, B, C and set reorder points for A items', 'post/abc-inventory-analysis'], ['i2', 'dio', 'Clear slow movers with no sales in 12 months', ''],
    ['i3', 'dio', 'Order smaller batches more often from key suppliers', ''], ['i4', 'dio', 'Cut work in progress: finish jobs before starting new ones', ''],
    ['p1', 'dpo', 'Pay on the due date, not early', ''], ['p2', 'dpo', 'Ask your top suppliers for 45 to 60 day terms', ''],
    ['p3', 'dpo', 'Consolidate purchases with fewer suppliers to win better terms', ''], ['p4', 'dpo', 'Take early-payment discounts only when they beat your cost of money (2% 10, net 30 is worth about 37% a year)', '']
  ];
  var LEVN = { dso: 'Receivable days (DSO)', dio: 'Inventory days (DIO)', dpo: 'Payable days (DPO)' };
  var CF_IN = [['col', 'Customer collections'], ['oin', 'Other receipts (loans, grants, asset sales)']];
  var CF_OUT = [['sup', 'Suppliers and materials'], ['pay', 'Payroll and remittances'], ['ovh', 'Rent and overhead'], ['loan', 'Loan and lease payments'], ['tax', 'Sales tax (GST/HST, PST, QST)'], ['one', 'One-off items (equipment, tax instalments)']];
  var CF_ROWS = CF_IN.concat(CF_OUT);
  var W = 13;

  var uid = 0;
  function nid() { uid += 1; return 'x' + Date.now().toString(36) + uid; }
  function emptyCf() { var r = {}; CF_ROWS.forEach(function (x) { r[x[0]] = []; for (var i = 0; i < W; i++) r[x[0]].push(''); }); return r; }
  function blank() {
    var f = {}; FIN.forEach(function (x) { f[x[0]] = ''; });
    return { step: 0, done: {}, biz: { name: '', industry: '', size: '' }, fin: f, tgt: { dso: '', dio: '', dpo: '' }, rate: 8, levers: {}, acts: [], cf: { rows: emptyCf(), open: '', buf: '', line: '' } };
  }
  function str(v, n) { return typeof v === 'string' ? v.replace(/[\r\n\t]+/g, ' ').slice(0, n || 200) : ''; }
  function num(v, lo, hi) { if (v === '' || v == null) return ''; v = parseFloat(v); return isFinite(v) && v >= lo && v <= hi ? Math.round(v * 100) / 100 : ''; }
  var MAXM = 1e10;
  function normalize(x) {
    var b = blank();
    if (!x || typeof x !== 'object') return b;
    try {
      var st = parseInt(x.step, 10); b.step = st >= 0 && st < STEPS.length ? st : 0;
      if (x.done && typeof x.done === 'object') Object.keys(x.done).forEach(function (k) { if (/^[0-5]$/.test(k)) b.done[k] = !!x.done[k]; });
      if (x.biz && typeof x.biz === 'object') { b.biz.name = str(x.biz.name, 120); b.biz.industry = INDS.indexOf(x.biz.industry) > -1 ? x.biz.industry : ''; b.biz.size = SIZES.indexOf(x.biz.size) > -1 ? x.biz.size : ''; }
      if (x.fin && typeof x.fin === 'object') FIN.forEach(function (f) { b.fin[f[0]] = num(x.fin[f[0]], f[4] < 0 ? -MAXM : 0, MAXM); });
      if (x.tgt && typeof x.tgt === 'object') ['dso', 'dio', 'dpo'].forEach(function (k) { b.tgt[k] = num(x.tgt[k], 0, 999); });
      var r = num(x.rate, 0, 50); b.rate = r === '' ? 8 : r;
      if (x.levers && typeof x.levers === 'object') LEVERS.forEach(function (l) { if (x.levers[l[0]] === true) b.levers[l[0]] = true; });
      var seen = {};
      if (Array.isArray(x.acts)) b.acts = x.acts.filter(function (a) { return a && /^x[A-Za-z0-9]{1,40}$/.test(a.id) && !seen[a.id] && (seen[a.id] = 1); }).slice(0, 3)
        .map(function (a) { return { id: a.id, text: str(a.text, 160), owner: str(a.owner, 80), due: str(a.due, 40) }; });
      if (x.cf && typeof x.cf === 'object') {
        if (x.cf.rows && typeof x.cf.rows === 'object') CF_ROWS.forEach(function (rw) {
          var a = x.cf.rows[rw[0]]; if (Array.isArray(a)) for (var i = 0; i < W; i++) b.cf.rows[rw[0]][i] = num(a[i], 0, MAXM);
        });
        b.cf.open = num(x.cf.open, -MAXM, MAXM); b.cf.buf = num(x.cf.buf, 0, MAXM); b.cf.line = num(x.cf.line, 0, MAXM);
      }
    } catch (e) { return blank(); }
    return b;
  }
  function load() { try { var j = localStorage.getItem(KEY); return j ? JSON.parse(j) : null; } catch (e) { return null; } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* storage blocked: keep in memory */ } }
  var S = normalize(load());

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function $(sel) { return root.querySelector(sel); }
  function money(x) { var n = Math.round(x); return (n < 0 ? '−$' : '$') + Math.abs(n).toLocaleString('en-CA'); }
  function kmoney(x) { return Math.abs(x) >= 1e6 ? (x < 0 ? '−$' : '$') + (Math.abs(x) / 1e6).toFixed(2) + 'M' : money(x); }
  function pct(x) { return (Math.round(x * 1000) / 10).toFixed(1) + '%'; }
  function d0(x) { return Math.round(x).toLocaleString('en-CA'); }
  function F(k) { return S.fin[k]; }
  function isN(v) { return typeof v === 'number' && isFinite(v); }

  /* ---------- Calculations ---------- */
  function core() {
    var f = S.fin, o = { ok: isN(f.rev) && f.rev > 0 };
    if (!o.ok) return o;
    if (isN(f.cogs)) { o.gp = f.rev - f.cogs; o.gm = o.gp / f.rev; }
    if (isN(f.cogs) && isN(f.opex)) { o.ebitda = o.gp - f.opex; o.em = o.ebitda / f.rev; o.wcost = (f.cogs + f.opex) / 52; }
    if (isN(f.ar)) o.dso = f.ar / f.rev * 365;
    if (isN(f.inv) && isN(f.cogs) && f.cogs > 0) o.dio = f.inv / f.cogs * 365;
    if (isN(f.ap) && isN(f.cogs) && f.cogs > 0) o.dpo = f.ap / f.cogs * 365;
    if (isN(o.dso) && isN(o.dio) && isN(o.dpo)) o.ccc = o.dso + o.dio - o.dpo;
    if (isN(f.ar) && isN(f.inv) && isN(f.ap)) o.owc = f.ar + f.inv - f.ap;
    return o;
  }
  function defT(k, v) { return k === 'dso' ? Math.round(v * 0.85) : k === 'dio' ? Math.round(v * 0.8) : Math.round(v * 1.1); }
  function tgt(k, c) { var v = S.tgt[k]; return v === '' ? (isN(c[k]) ? defT(k, c[k]) : '') : v; }
  function released(c) {
    var f = S.fin, r = { dso: null, dio: null, dpo: null, tot: 0, any: false };
    if (isN(c.dso)) { r.dso = (c.dso - tgt('dso', c)) * f.rev / 365; }
    if (isN(c.dio)) { r.dio = (c.dio - tgt('dio', c)) * f.cogs / 365; }
    if (isN(c.dpo)) { r.dpo = (tgt('dpo', c) - c.dpo) * f.cogs / 365; }
    ['dso', 'dio', 'dpo'].forEach(function (k) { if (r[k] !== null) { r.tot += r[k]; r.any = true; } });
    r.save = r.tot * (S.rate || 0) / 100;
    return r;
  }
  /* id, name, what it shows, value(c) -> number or {t:text, s:status}, good, watch, direction (1 higher is better, -1 lower is better), format */
  var RATIOS = [
    ['cur', 'Current ratio', 'Current assets ÷ current liabilities: can you pay the bills due within a year?', function (c, f) { var ca = sum([f.cash, f.ar, f.inv, f.oca]), cl = sum([f.ap, f.ocl]); return ca === null || cl === null ? null : cl <= 0 ? { t: 'No current liabilities', s: 'g' } : ca / cl; }, 1.5, 1.0, 1, 'x', ['cash', 'ar', 'inv', 'oca', 'ap', 'ocl']],
    ['quick', 'Quick ratio', '(Cash + receivables) ÷ current liabilities: the same test without counting on inventory.', function (c, f) { var q = sum([f.cash, f.ar]), cl = sum([f.ap, f.ocl]); return q === null || cl === null ? null : cl <= 0 ? { t: 'No current liabilities', s: 'g' } : q / cl; }, 1.0, 0.7, 1, 'x', ['cash', 'ar', 'ap', 'ocl']],
    ['gm', 'Gross margin', 'Gross profit ÷ revenue. Varies widely by industry, so compare it with your own past years.', function (c) { return isN(c.gm) ? { v: c.gm, t: pct(c.gm), s: 'i' } : null; }, 0, 0, 1, '%', ['rev', 'cogs']],
    ['em', 'EBITDA margin', 'EBITDA ÷ revenue: operating profit before depreciation, interest and tax.', function (c) { return isN(c.em) ? c.em : null; }, 0.10, 0.05, 1, '%', ['rev', 'cogs', 'opex']],
    ['opgp', 'Operating expenses ÷ gross profit', 'How many cents of each gross profit dollar overhead uses up.', function (c, f) { return isN(c.gp) && isN(f.opex) ? (c.gp <= 0 ? { t: 'No gross profit', s: 'r' } : f.opex / c.gp) : null; }, 0.70, 0.85, -1, '%', ['rev', 'cogs', 'opex']],
    ['dtoe', 'Debt to EBITDA', 'Total debt ÷ EBITDA: years of operating profit to repay all debt.', function (c, f) { return isN(f.debt) && isN(c.ebitda) ? (f.debt === 0 ? { v: 0, t: 'No debt', s: 'g' } : c.ebitda <= 0 ? { t: 'EBITDA is zero or negative', s: 'r' } : f.debt / c.ebitda) : null; }, 2.5, 4.0, -1, 'x', ['debt', 'rev', 'cogs', 'opex']],
    ['de', 'Debt to equity', 'Total debt ÷ owners\' equity: how much of the business is funded by lenders.', function (c, f) { return isN(f.debt) && isN(f.equity) ? (f.equity <= 0 ? { t: 'Negative or zero equity', s: 'r' } : f.debt / f.equity) : null; }, 1.0, 2.0, -1, 'x', ['debt', 'equity']],
    ['icov', 'Interest coverage', 'EBITDA ÷ interest expense: how many times profit covers the interest bill.', function (c, f) { return isN(f.int) && isN(c.ebitda) ? (f.int === 0 ? { t: 'No interest', s: 'g' } : c.ebitda <= 0 ? { t: 'EBITDA is zero or negative', s: 'r' } : c.ebitda / f.int) : null; }, 4.0, 2.0, 1, 'x', ['int', 'rev', 'cogs', 'opex']],
    ['wks', 'Weeks of cash', 'Cash ÷ weekly costs (cost of goods sold plus operating expenses ÷ 52).', function (c, f) { return isN(f.cash) && isN(c.wcost) ? (c.wcost <= 0 ? { t: 'No costs entered', s: 'i' } : f.cash / c.wcost) : null; }, 8, 4, 1, 'w', ['cash', 'rev', 'cogs', 'opex']]
  ];
  var ADV = {
    cur: ['Comfortable short-term cover.', 'Keep a close eye on bills due in the next 90 days; your 13-week forecast is the tool.', 'Bills due within a year exceed current assets. Talk to your accountant and lender now, and use the 13-week forecast weekly.'],
    quick: ['You can meet short-term bills without selling stock.', 'You depend on selling inventory to pay bills. Collect faster and trim stock.', 'Without inventory sales you cannot cover short-term bills. Make collections and the 13-week forecast the priority.'],
    em: ['Healthy operating profit for most SMEs.', 'Thin margin: small shocks hit hard. Review pricing, mix and overhead.', 'Little or no operating profit. Pricing, gross margin and overhead need attention first.'],
    opgp: ['Overhead is in proportion to gross profit.', 'Overhead takes most of the gross profit. Look for costs that grew faster than sales.', 'Overhead takes almost all the gross profit. Cut or freeze costs, or raise prices.'],
    dtoe: ['Debt is modest compared with profit.', 'Many lenders watch this closely around 3×. Avoid new debt until profit grows.', 'Debt is high compared with profit. Plan repayments with your accountant and lender.'],
    de: ['Owners fund most of the business.', 'Lenders fund about as much as owners. Retain profit before borrowing more.', 'Lenders fund much more than owners, or equity is negative. Rebuilding equity comes first.'],
    icov: ['Profit covers interest comfortably.', 'Interest takes a large share of profit. Check your loan covenants.', 'Profit barely covers interest, if at all. Speak to your lender before a covenant test.'],
    wks: ['A good cash cushion.', 'A thin cushion: an operating line or tighter collections would help.', 'Very little cash cover. Run the 13-week forecast every week and confirm your operating line would cover a bad month.']
  };
  function sum(a) { for (var i = 0; i < a.length; i++) if (!isN(a[i])) return null; return a.reduce(function (s, x) { return s + x; }, 0); }
  function rfmt(x, f) { return f === '%' ? pct(x) : f === 'w' ? (x > 999 ? 'over 999 weeks' : (Math.round(x * 10) / 10).toFixed(1) + ' weeks') : (x > 100 ? 'over 100×' : (Math.round(x * 100) / 100).toFixed(2) + '×'); }
  function ratio(r) {
    var c = core(), f = S.fin;
    if (!c.ok && r[8].indexOf('rev') > -1) return { s: 'n', t: 'Needs: revenue above $0' };
    var v = r[3](c, f);
    if (v && typeof v === 'object' && v.s === 'g' && (v.t === 'No interest' || v.t === 'No debt') && isN(c.ebitda) && c.ebitda <= 0) v = { t: v.t, s: 'i' };
    if (v === null || v === undefined) return { s: 'n', t: 'Needs: ' + r[8].filter(function (k) { return !isN(f[k]); }).map(function (k) { return FIN.filter(function (x) { return x[0] === k; })[0][1].toLowerCase(); }).join(', ') };
    if (typeof v === 'object') return { s: v.s, t: v.t };
    if (r[0] === 'wks' && isN(S.cf.line) && S.cf.line > 0) { var wl = (f.cash + S.cf.line) / c.wcost; return { s: v >= r[4] ? 'g' : v >= r[5] ? 'a' : 'r', t: rfmt(v, r[7]) + ' (' + rfmt(wl, 'w').replace(' weeks', '') + ' with your unused line)', v: v }; }
    var s = r[6] > 0 ? (v >= r[4] ? 'g' : v >= r[5] ? 'a' : 'r') : (v <= r[4] ? 'g' : v <= r[5] ? 'a' : 'r');
    return { s: s, t: rfmt(v, r[7]), v: v };
  }
  function band(r) {
    if (r[0] === 'gm') return 'Compare with your industry and last year';
    var f = function (x) { return r[7] === '%' ? Math.round(x * 100) + '%' : r[7] === 'w' ? x + ' weeks' : x + '×'; }, g = function (x) { return r[7] === 'w' ? String(x) : f(x); };
    return r[6] > 0 ? 'Healthy ' + f(r[4]) + ' or more · watch ' + g(r[5]) + '–' + f(r[4]) : 'Healthy ' + f(r[4]) + ' or less · watch ' + g(r[4]) + '–' + f(r[5]);
  }
  var SN = { g: 'Healthy', a: 'Watch', r: 'At risk', i: 'Info', n: 'Not yet' };
  function ratioCounts() { var n = { g: 0, a: 0, r: 0 }; RATIOS.forEach(function (r) { var x = ratio(r); if (n[x.s] !== undefined) n[x.s]++; }); return n; }

  function cfVal(k, i) { var v = S.cf.rows[k][i]; return isN(v) ? v : 0; }
  function cfFilled() { return CF_ROWS.some(function (r) { return S.cf.rows[r[0]].some(isN); }); }
  function openCash() { return isN(S.cf.open) ? S.cf.open : isN(F('cash')) ? F('cash') : 0; }
  function buffer() { if (isN(S.cf.buf)) return S.cf.buf; var c = core(); return isN(c.wcost) ? Math.round(c.wcost) : 0; }
  function cflow() {
    var bal = openCash(), out = [], low = null, lowW = 0, under = [], buf = buffer(), neg = 0;
    for (var i = 0; i < W; i++) {
      var inn = CF_IN.reduce(function (s, r) { return s + cfVal(r[0], i); }, 0), pay = CF_OUT.reduce(function (s, r) { return s + cfVal(r[0], i); }, 0);
      bal += inn - pay; out.push({ inn: inn, pay: pay, net: inn - pay, bal: bal });
      if (low === null || bal < low) { low = bal; lowW = i + 1; }
      if (bal < buf) under.push(i + 1);
      if (bal < 0 && !neg) neg = i + 1;
    }
    var line = isN(S.cf.line) ? S.cf.line : 0;
    return { w: out, low: low, lowW: lowW, neg: neg, under: under, buf: buf, line: line, gap: low < 0 ? Math.max(0, -low - line) : 0, end: bal };
  }
  function actionsList() {
    var a = LEVERS.filter(function (l) { return S.levers[l[0]]; }).map(function (l) { return { t: l[2], lev: l[1] }; });
    S.acts.forEach(function (x) { if (x.text.trim()) a.push({ t: x.text.trim(), owner: x.owner, due: x.due, own: true }); });
    return a;
  }
  function hasReport() { return core().ok || cfFilled(); }

  /* ---------- Views ---------- */
  function render() { try { draw(); } catch (e) { S = blank(); draw(); } }
  function fsel(el) {
    if (!el || !root.contains(el) || el === document.body) return null;
    if (el.id) return '#' + el.id;
    var own = ['data-act', 'data-v', 'data-k', 'data-go', 'data-f', 'data-w', 'data-lv'].filter(function (a) { return el.hasAttribute(a); }).map(function (a) { return '[' + a + '="' + el.getAttribute(a) + '"]'; }).join('');
    if (!own) return null;
    var c = el.parentNode && el.parentNode.closest ? el.parentNode.closest('[data-c]') : null;
    return (c ? '[data-c="' + c.getAttribute('data-c') + '"] ' : '') + el.tagName.toLowerCase() + own;
  }
  function draw() {
    var keep = fsel(document.activeElement);
    $('#fh-steps').innerHTML = STEPS.map(function (n, i) {
      return '<li><button type="button" data-go="' + i + '"' + (S.step === i ? ' aria-current="step"' : '') + (S.done[i] && S.step !== i ? ' class="done"' : '') + '>' + (i + 1) + '. ' + n + '</button></li>';
    }).join('');
    $('#fh-pane').innerHTML = [vStart, vNums, vCycle, vRatios, vFlow, vPlan][S.step]();
    $('#fh-back').hidden = S.step === 0;
    $('#fh-next').hidden = S.step === STEPS.length - 1;
    $('#fh-next').textContent = S.step === 4 ? 'Build my cash health plan →' : 'Next →';
    var rep = document.getElementById('fh-report'); if (rep) rep.hidden = S.step !== STEPS.length - 1 || !hasReport();
    if (keep) { var el = null; try { el = root.querySelector(keep); } catch (e) { el = null; } if (el && el.focus) el.focus(); }
    save();
  }
  function announce(m) { var s = document.getElementById('fh-status'); if (s) { s.textContent = ''; setTimeout(function () { s.textContent = m; }, 30); } }

  function vStart() {
    var b = S.biz;
    return '<h2>Start here</h2><p class="muted">Profit and cash are not the same thing. A growing, profitable business can still run short of cash. Three tools show where your cash is tied up, how healthy the business looks to a lender, and whether the next 13 weeks hold a squeeze.</p>' +
      '<div class="ox-three"><div><b>1. Cash cycle</b><span>Receivable, inventory and payable days, and the cash you would free by improving each one.</span></div>' +
      '<div><b>2. Ratio check</b><span>Eight ratios lenders and owners watch, in plain language, with a healthy, watch or at-risk band.</span></div>' +
      '<div><b>3. 13-week cash flow</b><span>Week-by-week receipts and payments, your lowest week, and whether your operating line covers it.</span></div></div>' +
      '<div class="tk-grid2" style="margin-top:18px">' +
      '<div class="tk-field"><label for="fh-name">Business name</label><input id="fh-name" data-b="name" value="' + esc(b.name) + '" maxlength="120"></div>' +
      '<div class="tk-field"><label for="fh-ind">Industry</label><select id="fh-ind" data-b="industry">' + [''].concat(INDS).map(function (o) { return '<option value="' + esc(o) + '"' + (b.industry === o ? ' selected' : '') + '>' + (o || 'Choose…') + '</option>'; }).join('') + '</select></div>' +
      '<div class="tk-field"><label for="fh-size">Employees</label><select id="fh-size" data-b="size">' + [''].concat(SIZES).map(function (o) { return '<option value="' + o + '"' + (b.size === o ? ' selected' : '') + '>' + (o || 'Choose…') + '</option>'; }).join('') + '</select></div></div>' +
      '<div class="ox-tip"><b>Have ready:</b> last year\'s income statement and balance sheet (or the last 12 months from your accounting software), and a rough idea of the payments due in the next 13 weeks. Typical time: 30 to 45 minutes.</div>';
  }

  function vNums() {
    var c = core();
    var h = '<h2>Your numbers</h2><p class="muted">From your last year-end statements, in dollars. Round to the nearest thousand if you like. Only revenue is required; each tool tells you if it needs more. <a href="post/operating-working-capital-for-smes">Why profit and cash differ</a>.</p>';
    [['is', 'Income statement (a year)'], ['bs', 'Balance sheet (at year-end)']].forEach(function (g) {
      h += '<h3 class="ak-h3">' + g[1] + '</h3><div class="ox-lg">';
      FIN.filter(function (f) { return f[3] === g[0]; }).forEach(function (f) {
        h += '<div class="tk-field"><label for="fh' + f[0] + '">' + f[1] + ' <span class="hint">' + f[2] + '</span></label><input id="fh' + f[0] + '" data-f="' + f[0] + '" type="number" step="any" inputmode="decimal"' + (f[4] < 0 ? '' : ' min="0"') + ' value="' + esc(S.fin[f[0]]) + '"></div>';
      });
      h += '</div>';
    });
    return h + '<div class="ox-res" id="fh-sum">' + sumHtml(c) + '</div>';
  }
  function sumHtml(c) {
    c = c || core();
    if (!c.ok) return '<p class="tk-empty">Enter revenue (more than $0) to start.</p>';
    var small = S.fin.rev < 1000 ? '<p class="ox-err">Revenue is under $1,000. Enter whole dollars, for example 1200000 for $1.2 million.</p>' : '';
    var k = [['Revenue', kmoney(S.fin.rev)], ['Gross margin', isN(c.gm) ? pct(c.gm) : '–'], ['EBITDA', isN(c.ebitda) ? kmoney(c.ebitda) : '–'], ['EBITDA margin', isN(c.em) ? pct(c.em) : '–']];
    return '<div class="ox-kpis">' + k.map(function (x, i) { return '<div' + (i === 2 ? ' class="big"' : '') + '><span>' + x[0] + '</span><b>' + x[1] + '</b></div>'; }).join('') + '</div>' +
      (isN(c.ebitda) && c.ebitda < 0 ? '<p class="ox-err">EBITDA is negative: the business lost money before depreciation and interest.</p>' : '') +
      (isN(S.fin.cogs) && S.fin.cogs > S.fin.rev ? '<p class="ox-err">Cost of goods sold is more than revenue. Check the numbers.</p>' : '') + small;
  }

  function vCycle() {
    var c = core();
    var h = '<h2>Cash cycle: where your cash is tied up</h2><p class="muted">The cash conversion cycle is how many days your own money is tied up between paying suppliers and being paid by customers: receivable days + inventory days − payable days. <a href="post/cash-conversion-cycle-for-smes">The cash conversion cycle explained</a>.</p>';
    if (!c.ok) return h + '<p class="tk-empty">Enter revenue in step 2 first.</p>';
    var rows = [['dso', 'Receivable days (DSO)', 'Receivables ÷ revenue × 365', 'ar', 'post/receivable-days-dso-for-smes'], ['dio', 'Inventory days (DIO)', 'Inventory ÷ cost of goods sold × 365', 'inv', 'post/inventory-days-and-turnover-for-smes'], ['dpo', 'Payable days (DPO)', 'Payables ÷ cost of goods sold × 365', 'ap', 'post/payable-days-dpo-for-smes']];
    h += '<div class="fh-cyc">';
    rows.forEach(function (r) {
      var now = c[r[0]], t = tgt(r[0], c);
      h += '<div class="fh-cy" data-c="' + r[0] + '"><b>' + r[1] + '</b><small>' + r[2] + ' · <a href="' + r[4] + '">read more</a></small>' +
        (isN(now) ? '<div class="fh-now"><span>Now</span><strong>' + d0(now) + ' days</strong></div><div class="tk-field"><label for="fht' + r[0] + '">Target days <span class="hint">' + (r[0] === 'dpo' ? 'higher frees cash' : 'lower frees cash') + '</span></label><input id="fht' + r[0] + '" data-t="' + r[0] + '" type="number" min="0" max="999" step="1" value="' + esc(t) + '" placeholder="' + esc(t) + '"></div><p class="fh-rel" id="fhrel' + r[0] + '">' + relHtml(r[0], released(c)) + '</p>'
          : (r[0] !== 'dso' && isN(S.fin.cogs) && S.fin.cogs === 0 ? '<p class="tk-empty">Not used when cost of goods sold is $0 (for example a service business).</p>' : '<p class="tk-empty">Needs ' + (r[0] === 'dso' ? 'accounts receivable' : r[0] === 'dio' ? 'inventory and cost of goods sold' : 'accounts payable and cost of goods sold') + ' in step 2.</p>')) + '</div>';
    });
    h += '</div><div class="tk-grid2" style="margin-top:14px;align-items:end"><div class="tk-field"><label for="fh-rate">Your cost of money (% a year) <span class="hint">interest on your operating line, or what the cash could earn</span></label><input id="fh-rate" type="number" min="0" max="50" step="0.5" value="' + esc(S.rate) + '"></div><div></div></div>' +
      '<div class="ox-res" id="fh-cres">' + cycRes() + '</div>';
    h += '<h3 class="ak-h3">Pick the actions you will take</h3><div class="fh-levs">';
    ['dso', 'dio', 'dpo'].forEach(function (k) {
      h += '<section class="ak-dept"><h3>' + LEVN[k] + '</h3>';
      LEVERS.filter(function (l) { return l[1] === k; }).forEach(function (l) {
        var on = !!S.levers[l[0]];
        h += '<label class="ak-case' + (on ? ' on' : '') + '" data-c="' + l[0] + '"><input type="checkbox" data-act="lev"' + (on ? ' checked' : '') + '><span><b>' + esc(l[2]) + '</b>' + (l[3] ? '<small><a href="' + l[3] + '">How to do it</a></small>' : '') + '</span></label>';
      });
      h += '</section>';
    });
    h += '</div><h3 class="ak-h3">Your own actions <span class="hint" style="font-weight:400;font-size:14px">(up to three)</span></h3>';
    S.acts.forEach(function (a, i) {
      h += '<div class="fh-act" data-c="' + a.id + '"><div class="tk-field"><label for="fha' + a.id + '">Action ' + (i + 1) + '</label><input id="fha' + a.id + '" data-act="atxt" data-k="text" maxlength="160" value="' + esc(a.text) + '" placeholder="e.g. Move the three largest customers to progress billing"></div>' +
        '<div class="tk-field"><label for="fho' + a.id + '">Owner</label><input id="fho' + a.id + '" data-act="atxt" data-k="owner" maxlength="80" value="' + esc(a.owner) + '"></div>' +
        '<div class="tk-field"><label for="fhd' + a.id + '">Due</label><input id="fhd' + a.id + '" data-act="atxt" data-k="due" maxlength="40" value="' + esc(a.due) + '"></div>' +
        '<button type="button" class="tk-x" data-act="adel" aria-label="Remove action ' + (i + 1) + '">×</button></div>';
    });
    if (S.acts.length < 3) h += '<button type="button" class="ox-addbtn" data-act="aadd">+ Add your own action</button>';
    return h;
  }
  function cycRes() {
    var c = core(), r = released(c);
    if (!r.any) return '<p class="tk-empty">Enter receivables, inventory or payables in step 2 to see your cash cycle.</p>';
    ['dso', 'dio', 'dpo'].forEach(function (k) { var el = document.getElementById('fhrel' + k); if (el) el.innerHTML = relHtml(k, r); });
    var tc = isN(c.ccc) ? tgt('dso', c) + tgt('dio', c) - tgt('dpo', c) : null;
    return (isN(c.ccc) ? '<div class="fh-bar2">' + cccBar('Now', c.dso, c.dio, c.dpo) + cccBar('Target', tgt('dso', c), tgt('dio', c), tgt('dpo', c)) + '</div>' +
      '<p>Cash conversion cycle: <b>' + d0(c.ccc) + ' days</b> now' + (tc !== null ? ', <b>' + d0(tc) + ' days</b> at your targets' : '') + '. Operating working capital (receivables + inventory − payables): <b>' + money(c.owc) + '</b>.</p>' : (isN(S.fin.cogs) && S.fin.cogs === 0 ? '' : '<p>Fill in receivables, inventory and payables for the full cycle.</p>')) +
      '<p>Reaching your targets ' + (r.tot >= 0 ? 'frees about <b class="ox-money">' + money(r.tot) + '</b> of cash' : 'ties up about <b>' + money(-r.tot) + '</b> more cash') + (r.tot > 0 && S.rate ? ', worth about <b>' + money(r.save) + ' a year</b> at ' + S.rate + '%' : '') + (r.tot > 0 ? '. It is a one-time release, not extra profit every year.' : '. Your targets are longer than today, so they would need more cash.') + '</p>';
  }
  function relHtml(k, r) { return r[k] === null || r[k] === undefined ? '' : Math.abs(r[k]) < 0.5 ? 'No change' : (r[k] > 0 ? 'Frees ' : 'Ties up ') + '<b>' + money(Math.abs(r[k])) + '</b>'; }
  function cccBar(lab, a, b, c) {
    var mx = 365, sc = function (x) { return Math.max(0, Math.min(100, x / mx * 100)); };
    return '<div class="fh-bl"><span class="lb">' + lab + '</span><div class="fh-track" role="img" aria-label="' + esc(lab + ': receivable days ' + d0(a) + ', inventory days ' + d0(b) + ', payable days ' + d0(c) + ', cycle ' + d0(a + b - c) + ' days') + '"><i class="s1" style="width:' + sc(b) + '%"></i><i class="s2" style="width:' + sc(a) + '%"></i></div><div class="fh-track pay"><i class="s3" style="width:' + sc(c) + '%"></i></div><small>Inventory ' + d0(b) + ' + receivables ' + d0(a) + ' − payables ' + d0(c) + ' = <b>' + d0(a + b - c) + ' days</b></small></div>';
  }

  function vRatios() {
    var h = '<h2>Ratio check: how the business looks to a lender</h2><p class="muted">Eight ratios from your numbers. The bands are general rules of thumb for small businesses, not industry benchmarks. Your lender\'s covenants and your own trend over several years matter more.</p>';
    if (!core().ok && !isN(F('cash'))) return h + '<p class="tk-empty">Enter your numbers in step 2 first.</p>';
    h += '<div class="fh-rats">';
    RATIOS.forEach(function (r) {
      var x = ratio(r), adv = ADV[r[0]];
      h += '<div class="fh-rat st-' + x.s + '"><div class="fh-rh"><b>' + r[1] + '</b><span class="fh-chip c-' + x.s + '">' + SN[x.s] + '</span></div><div class="fh-rv">' + esc(x.t) + '</div><small>' + esc(r[2]) + '</small><small class="fh-band">' + band(r) + '</small>' +
        (adv && (x.s === 'g' || x.s === 'a' || x.s === 'r') ? '<p>' + adv[{ g: 0, a: 1, r: 2 }[x.s]] + '</p>' : '') + '</div>';
    });
    var n = ratioCounts();
    return h + '</div><p class="ox-sum">Healthy ' + n.g + ' · watch ' + n.a + ' · at risk ' + n.r + '. Bands: healthy, watch, at risk. Gross margin is shown for reference only.</p>';
  }

  function vFlow() {
    var c = core();
    var h = '<h2>13-week cash flow: see the squeeze before it comes</h2><p class="muted">List the cash you expect in and out each week. Use real dates where you know them: payroll days, rent on the 1st, loan payments, the sales tax remittance. Update it every Monday.</p>' +
      '<div class="ox-val fh-cfv"><div class="tk-field"><label for="fh-open">Opening cash ($) <span class="hint">blank = year-end cash</span></label><input id="fh-open" data-cf="open" type="number" step="any" value="' + esc(S.cf.open) + '" placeholder="' + esc(isN(F('cash')) ? F('cash') : 0) + '"></div>' +
      '<div class="tk-field"><label for="fh-buf">Minimum cash you want to keep ($) <span class="hint">blank = one week of costs</span></label><input id="fh-buf" data-cf="buf" type="number" min="0" step="any" value="' + esc(S.cf.buf) + '" placeholder="' + esc(buffer()) + '"></div>' +
      '<div class="tk-field"><label for="fh-line">Unused operating line ($) <span class="hint">credit you can draw</span></label><input id="fh-line" data-cf="line" type="number" min="0" step="any" value="' + esc(S.cf.line) + '"></div></div>' +
      '<div class="fh-fill">' + (c.ok && isN(c.wcost) ? '<button type="button" class="ox-addbtn sm" id="fh-fill">Start from last year\'s numbers</button><span class="muted">Spreads revenue (as collections), cost of goods sold (as suppliers) and operating expenses (as overhead) evenly over 13 weeks, and clears the other rows. Then replace it with what you expect: payroll dates, loan payments, sales tax.</span>' : '<span class="muted">Tip: enter revenue, cost of goods sold and operating expenses in step 2 to get a quick starting point.</span>') + '</div>' +
      '<p class="tk-swipe">Swipe sideways to see all 13 weeks.</p><div class="ox-wwrap"><table class="fh-cft"><thead><tr><th scope="col">Week</th>';
    for (var i = 1; i <= W; i++) h += '<th scope="col">' + i + '</th>';
    h += '<th scope="col">Total</th></tr></thead><tbody>';
    var row = function (r, kind) {
      var s = '<tr data-c="' + r[0] + '" class="' + kind + '"><th scope="row">' + r[1] + '</th>';
      for (var i = 0; i < W; i++) s += '<td><input type="number" min="0" step="any" data-w="' + i + '" value="' + esc(S.cf.rows[r[0]][i]) + '" aria-label="' + esc(r[1] + ', week ' + (i + 1)) + '"></td>';
      return s + '<td class="num" id="fhrt' + r[0] + '">' + kmoney(S.cf.rows[r[0]].reduce(function (a, v) { return a + (isN(v) ? v : 0); }, 0)) + '</td></tr>';
    };
    h += '<tr class="grp"><th scope="rowgroup" colspan="' + (W + 2) + '">Cash in</th></tr>' + CF_IN.map(function (r) { return row(r, 'in'); }).join('') +
      '<tr class="grp"><th scope="rowgroup" colspan="' + (W + 2) + '">Cash out</th></tr>' + CF_OUT.map(function (r) { return row(r, 'out'); }).join('') + '</tbody><tfoot id="fh-cff">' + cfFoot() + '</tfoot></table></div>' +
      '<div class="ox-res" id="fh-cfr">' + cfRes() + '</div>';
    return h;
  }
  function cfFoot() {
    var f = cflow(), s = '<tr><th scope="row">Net cash flow</th>' + f.w.map(function (w) { return '<td class="num' + (w.net < 0 ? ' neg' : '') + '">' + kmoney(w.net) + '</td>'; }).join('') + '<td class="num">' + kmoney(f.w.reduce(function (a, w) { return a + w.net; }, 0)) + '</td></tr>';
    return s + '<tr class="bal"><th scope="row">Closing cash</th>' + f.w.map(function (w) { return '<td class="num' + (w.bal < 0 ? ' neg' : w.bal < f.buf ? ' low' : '') + '">' + kmoney(w.bal) + '</td>'; }).join('') + '<td></td></tr>';
  }
  function cfRes() {
    if (!cfFilled()) return '<p class="tk-empty">Enter at least one week to see your lowest point.</p>';
    var f = cflow(), msg;
    if (f.low < 0) msg = f.gap > 0 ? '<p class="ox-err"><b>Cash goes below zero in week ' + f.neg + '</b> (lowest ' + money(f.low) + ' in week ' + f.lowW + '), and your operating line does not cover it by ' + money(f.gap) + '. Talk to your lender now, and look at collections and the timing of large payments.</p>'
      : '<p><b>Cash goes below zero in week ' + f.neg + '</b> (lowest ' + money(f.low) + ' in week ' + f.lowW + '). Your operating line of ' + money(f.line) + ' covers it, but check the line\'s limit and margin conditions.</p>';
    else if (f.under.length) msg = '<p><b>Lowest point: ' + money(f.low) + ' in week ' + f.lowW + '.</b> Cash is below your minimum of ' + money(f.buf) + ' in ' + f.under.length + ' week' + (f.under.length > 1 ? 's' : '') + ' (week ' + f.under.join(', ') + ').</p>';
    else msg = '<p><b>Lowest point: ' + money(f.low) + ' in week ' + f.lowW + '.</b> Cash stays above your minimum of ' + money(f.buf) + ' for all 13 weeks.</p>';
    return chart(f) + msg + '<p class="muted" style="font-size:13px">Closing cash in week 13: ' + money(f.end) + '. A forecast is only as good as its inputs: update it weekly with what actually came in and went out.</p>';
  }
  function chart(f) {
    var Wd = 560, H = 200, L = 64, R = 10, T = 12, B = 28, pw = Wd - L - R, ph = H - T - B;
    var vals = f.w.map(function (w) { return w.bal; }).concat([0, f.buf]), mx = Math.max.apply(null, vals), mn = Math.min.apply(null, vals);
    if (mx === mn) mx = mn + 1;
    var Y = function (v) { return T + (mx - v) / (mx - mn) * ph; }, bw = pw / W;
    var s = '<div class="tk-mapscroll fh-chart"><svg viewBox="0 0 ' + Wd + ' ' + H + '" role="img" aria-label="' + esc('Closing cash by week: ' + f.w.map(function (w, i) { return 'week ' + (i + 1) + ' ' + money(w.bal); }).join(', ')) + '">';
    [mx, (mx + mn) / 2, mn].forEach(function (v) { s += '<text x="' + (L - 6) + '" y="' + (Y(v) + 4) + '" font-size="11" fill="#3F4A5C" text-anchor="end">' + esc(kmoney(v)) + '</text>'; });
    s += '<line x1="' + L + '" x2="' + (Wd - R) + '" y1="' + Y(0) + '" y2="' + Y(0) + '" stroke="#0B2A5A"/>';
    f.w.forEach(function (w, i) {
      var y0 = Y(0), y1 = Y(w.bal), col = w.bal < 0 ? '#9A2B17' : w.bal < f.buf ? '#C7841F' : '#5E9A1C';
      s += '<rect x="' + (L + i * bw + 3) + '" y="' + Math.min(y0, y1) + '" width="' + (bw - 6) + '" height="' + Math.max(1, Math.abs(y1 - y0)) + '" fill="' + col + '"/><text x="' + (L + i * bw + bw / 2) + '" y="' + (H - 10) + '" font-size="11" fill="#3F4A5C" text-anchor="middle">' + (i + 1) + '</text>';
    });
    if (f.buf > 0) s += '<line x1="' + L + '" x2="' + (Wd - R) + '" y1="' + Y(f.buf) + '" y2="' + Y(f.buf) + '" stroke="#C7841F" stroke-dasharray="5 4"/><text x="' + (Wd - R) + '" y="' + (Y(f.buf) - 4) + '" font-size="11" fill="#7A4E0E" text-anchor="end">Minimum ' + esc(kmoney(f.buf)) + '</text>';
    return s + '</svg></div><ul class="ox-key"><li><i style="background:#5E9A1C"></i>Above minimum</li><li><i style="background:#C7841F"></i>Below minimum</li><li><i style="background:#9A2B17"></i>Below zero</li></ul>';
  }

  function vPlan() {
    if (!hasReport()) return '<h2>Cash health plan</h2><p class="tk-empty">Enter your numbers in step 2, or a 13-week forecast in step 5, first.</p>';
    var b = S.biz, c = core(), r = c.ok ? released(c) : { any: false }, n = ratioCounts(), ac = actionsList();
    var h = '<h2>Your cash health plan</h2><p class="muted">Everything on one page. Go back to any step to change it; it is saved in this browser.</p>' +
      '<div class="tk-sop"><div class="sop-head"><div><div class="ttl">Cash Health Plan</div><div class="co">' + esc(b.name || 'Your business') + (b.industry ? ' · ' + esc(b.industry) : '') + ' · ' + new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long' }) + '</div></div><img src="assets/img/chmltech-logo.png" alt="Chmltech"></div><div class="ox-pb">';
    h += '<div class="sop-sec"><h3>Key numbers</h3>' + (c.ok ? '<p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><tbody>' + [['Revenue', kmoney(S.fin.rev)], ['Gross margin', isN(c.gm) ? pct(c.gm) : '–'], ['EBITDA', isN(c.ebitda) ? kmoney(c.ebitda) + (isN(c.em) ? ' (' + pct(c.em) + ')' : '') : '–'], ['Operating working capital', isN(c.owc) ? kmoney(c.owc) : '–']].map(function (x) { return '<tr><th scope="row">' + x[0] + '</th><td>' + x[1] + '</td></tr>'; }).join('') + '</tbody></table></div>' : '<p class="tk-empty">Not entered.</p>') + '</div>';
    h += '<div class="sop-sec"><h3>Cash cycle</h3>' + (r.any ? '<p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><thead><tr><th scope="col"></th><th scope="col">Now</th><th scope="col">Target</th><th scope="col">Cash</th></tr></thead><tbody>' + ['dso', 'dio', 'dpo'].filter(function (k) { return isN(c[k]); }).map(function (k) { return '<tr><th scope="row">' + LEVN[k] + '</th><td>' + d0(c[k]) + '</td><td>' + d0(tgt(k, c)) + '</td><td>' + (r[k] >= 0 ? '+' : '−') + money(Math.abs(r[k])).replace('−', '') + '</td></tr>'; }).join('') +
      (isN(c.ccc) ? '<tr><th scope="row">Cash conversion cycle</th><td><b>' + d0(c.ccc) + '</b></td><td><b>' + d0(tgt('dso', c) + tgt('dio', c) - tgt('dpo', c)) + '</b></td><td></td></tr>' : '') + '</tbody></table></div><p class="ox-sum">' + (r.tot >= 0 ? 'Frees about <b>' + money(r.tot) + '</b>' + (r.tot > 0 && S.rate ? ', worth ' + money(r.save) + ' a year' : '') : 'Ties up about <b>' + money(-r.tot) + '</b> more') + '.</p>' : '<p class="tk-empty">Not used.</p>') + '</div>';
    h += '<div class="sop-sec"><h3>Ratio check</h3>' + (c.ok || isN(F('cash')) ? '<p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><tbody>' + RATIOS.map(function (rt) { var x = ratio(rt); return '<tr><th scope="row">' + rt[1] + '</th><td>' + esc(x.t) + '</td><td><span class="fh-chip c-' + x.s + '">' + SN[x.s] + '</span></td></tr>'; }).join('') + '</tbody></table></div><p class="ox-sum">Healthy ' + n.g + ' · watch ' + n.a + ' · at risk ' + n.r + '</p>' : '<p class="tk-empty">Not used.</p>') + '</div>';
    var f = cflow();
    h += '<div class="sop-sec"><h3>Next 13 weeks</h3>' + (cfFilled() ? '<p><b>Lowest point: ' + money(f.low) + '</b> in week ' + f.lowW + '.</p><p>' + (f.low < 0 ? (f.gap > 0 ? '<span class="ox-err">Not covered by the operating line: short by ' + money(f.gap) + '.</span>' : 'Covered by the operating line of ' + money(f.line) + '.') : f.under.length ? 'Below your minimum of ' + money(f.buf) + ' in ' + f.under.length + ' week' + (f.under.length > 1 ? 's' : '') + '.' : 'Above your minimum of ' + money(f.buf) + ' every week.') + '</p><p class="muted">Week 13 closing cash: ' + money(f.end) + '</p>' : '<p class="tk-empty">Not used.</p>') + '</div>';
    h += '<div class="sop-sec ox-span"><h3>Actions</h3>' + (ac.length ? '<p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><thead><tr><th scope="col">Action</th><th scope="col">Improves</th><th scope="col">Owner</th><th scope="col">Due</th></tr></thead><tbody>' + ac.map(function (a) { return '<tr><th scope="row">' + esc(a.t) + '</th><td>' + (a.lev ? LEVN[a.lev] : 'Your action') + '</td><td>' + esc(a.owner || 'to be set') + '</td><td>' + esc(a.due || 'to be set') + '</td></tr>'; }).join('') + '</tbody></table></div>' : '<p class="tk-empty">No actions picked yet. Pick them in step 3.</p>') + '</div>';
    h += '<div class="sop-sec ox-span"><h3>The next 90 days</h3><ol class="ox-90"><li><b>Every Monday:</b> update the 13-week forecast with what actually came in and went out, and roll it forward a week.</li><li><b>Days 1–30:</b> start the actions above; ' + (cfFilled() && (f.low < 0 || f.under.length) ? 'talk to your lender about the low point in week ' + f.lowW + ' before it arrives.' : 'agree the operating line you would need in a bad month.') + '</li><li><b>Days 31–90:</b> track receivable, inventory and payable days each month-end; re-run the ratio check with the new numbers at day 90.</li></ol></div>';
    return h + '</div><div class="sop-foot"><span>Made with the Chmltech Financial Health &amp; Cash Toolkit · chmltech.com/financial-health-toolkit</span><span>Review at day 90</span></div></div>';
  }

  /* ---------- Events ---------- */
  function go(n) {
    S.done[S.step] = true; S.step = Math.max(0, Math.min(STEPS.length - 1, n)); render();
    var top = document.getElementById('toolkit'); if (top && top.scrollIntoView) top.scrollIntoView({ behavior: 'smooth', block: 'start' });
    var h = $('#fh-pane h2'); if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
    announce('Step ' + (S.step + 1) + ' of ' + STEPS.length + ': ' + STEPS[S.step]);
  }
  function rowKey(el) { var r = el.closest('[data-c]'); return r ? r.getAttribute('data-c') : null; }
  function hasData() { return !!(S.biz.name || FIN.some(function (f) { return isN(S.fin[f[0]]); }) || cfFilled() || S.acts.length || Object.keys(S.levers).length); }
  var armT = {};
  function arm(btn, label, armed) {
    if (btn.getAttribute('data-sure') === '1') { clearTimeout(armT[btn.id]); btn.textContent = label; btn.removeAttribute('data-sure'); return true; }
    btn.textContent = armed; btn.setAttribute('data-sure', '1');
    armT[btn.id] = setTimeout(function () { btn.textContent = label; btn.removeAttribute('data-sure'); }, 4000);
    return false;
  }
  function fillFromYear() {
    var f = S.fin, wk = function (x) { return Math.round(x / 52 / 100) * 100; };
    CF_ROWS.forEach(function (r) { for (var i = 0; i < W; i++) S.cf.rows[r[0]][i] = ''; });
    for (var i = 0; i < W; i++) { S.cf.rows.col[i] = wk(f.rev); S.cf.rows.sup[i] = wk(f.cogs); S.cf.rows.ovh[i] = wk(f.opex); }
  }
  function refreshCf() {
    var ft = document.getElementById('fh-cff'); if (ft) ft.innerHTML = cfFoot();
    var rs = document.getElementById('fh-cfr'); if (rs) rs.innerHTML = cfRes();
    CF_ROWS.forEach(function (r) { var t = document.getElementById('fhrt' + r[0]); if (t) t.textContent = kmoney(S.cf.rows[r[0]].reduce(function (a, v) { return a + (isN(v) ? v : 0); }, 0)); });
  }
  root.addEventListener('click', function (e) {
    var t = e.target.closest('button'); if (!t) return;
    var a = t.getAttribute('data-act'), k = rowKey(t);
    if (t.hasAttribute('data-go')) return go(+t.getAttribute('data-go'));
    if (t.id === 'fh-next') return go(S.step + 1);
    if (t.id === 'fh-back') return go(S.step - 1);
    if (t.id === 'fh-example') { if (!hasData() || arm(t, 'Try it with an example', 'Click again to replace your answers')) { S = example(); render(); announce('Example loaded'); } return; }
    if (t.id === 'fh-reset') { if (arm(t, 'Start over', 'Click again to clear everything')) { S = blank(); render(); announce('All answers cleared'); } return; }
    if (t.id === 'fh-fill') { if (!cfFilled() || arm(t, 'Start from last year\'s numbers', 'Click again to clear and refill all 13 weeks')) { fillFromYear(); render(); var b = document.getElementById('fh-fill'); if (b) b.focus(); announce('Weeks filled from last year\'s numbers'); } return; }
    if (a === 'aadd' && S.acts.length < 3) { var na = { id: nid(), text: '', owner: '', due: '' }; S.acts.push(na); render(); var f = document.getElementById('fha' + na.id); if (f) f.focus(); announce('Action added'); }
    else if (a === 'adel' && k) { S.acts = S.acts.filter(function (x) { return x.id !== k; }); render(); var ab = $('[data-act="aadd"]'); if (ab) ab.focus(); announce('Action removed'); }
  });
  function bad(t, keep, msg) { t.value = keep; announce(msg); }
  root.addEventListener('change', function (e) {
    var t = e.target, a = t.getAttribute('data-act'), k = rowKey(t);
    if (t.validity && t.validity.badInput) {
      var prev = t.hasAttribute('data-f') ? S.fin[t.getAttribute('data-f')] : t.hasAttribute('data-t') ? S.tgt[t.getAttribute('data-t')] : t.hasAttribute('data-cf') ? S.cf[t.getAttribute('data-cf')] : (t.hasAttribute('data-w') && k && S.cf.rows[k]) ? S.cf.rows[k][+t.getAttribute('data-w')] : t.id === 'fh-rate' ? S.rate : '';
      bad(t, prev, 'Enter digits only, for example 1200000, with no commas or $ sign.'); return;
    }
    if (t.hasAttribute('data-b')) { var bf = t.getAttribute('data-b'); S.biz[bf] = bf === 'name' ? t.value.slice(0, 120) : t.value; save(); return; }
    if (t.hasAttribute('data-f')) {
      var ff = t.getAttribute('data-f'), neg = ff === 'equity', v = num(t.value, neg ? -MAXM : 0, MAXM);
      if (t.value !== '' && v === '') { bad(t, S.fin[ff], 'Enter a number' + (neg ? '' : ' of 0 or more') + '; kept the previous value.'); return; }
      S.fin[ff] = v; save(); var sm = document.getElementById('fh-sum'); if (sm) sm.innerHTML = sumHtml();
      if (ff === 'rev' && isN(v) && v > 0 && v < 1000) announce('Revenue is under $1,000. Enter whole dollars, for example 1200000 for $1.2 million.');
      var c = core(); if (c.ok && isN(c.ebitda)) announce('EBITDA ' + kmoney(c.ebitda)); return;
    }
    if (t.hasAttribute('data-t')) {
      var tk = t.getAttribute('data-t'), tv = num(t.value, 0, 999);
      if (t.value !== '' && tv === '') { bad(t, S.tgt[tk], 'Target days must be 0 to 999.'); return; }
      S.tgt[tk] = tv === '' ? '' : Math.round(tv); if (tv !== '') t.value = S.tgt[tk]; save();
      var cr = document.getElementById('fh-cres'); if (cr) cr.innerHTML = cycRes(); var r = released(core()); announce('Cash ' + (r.tot >= 0 ? 'freed: ' : 'tied up: ') + money(Math.abs(r.tot))); return;
    }
    if (t.id === 'fh-rate') { var rv = num(t.value, 0, 50); if (rv === '') { bad(t, S.rate, 'Cost of money must be 0 to 50%.'); return; } S.rate = rv; save(); var cr2 = document.getElementById('fh-cres'); if (cr2) cr2.innerHTML = cycRes(); return; }
    if (a === 'lev' && k) { if (t.checked) S.levers[k] = true; else delete S.levers[k]; announce(t.checked ? 'Action added to your plan' : 'Action removed from your plan'); var lab = t.closest('.ak-case'); if (lab) lab.classList.toggle('on', t.checked); save(); return; }
    if (t.hasAttribute('data-cf')) {
      var cf = t.getAttribute('data-cf'), cv = num(t.value, cf === 'open' ? -MAXM : 0, MAXM);
      if (t.value !== '' && cv === '') { bad(t, S.cf[cf], 'Enter a number' + (cf === 'open' ? '' : ' of 0 or more') + '.'); return; }
      S.cf[cf] = cv; save(); refreshCf(); return;
    }
    if (t.hasAttribute('data-w') && k && S.cf.rows[k]) {
      var wi = parseInt(t.getAttribute('data-w'), 10), wv = num(t.value, 0, MAXM);
      if (!(wi >= 0 && wi < W)) return;
      if (t.value !== '' && wv === '') { bad(t, S.cf.rows[k][wi], 'Enter 0 or more; payments go in the cash-out rows.'); return; }
      S.cf.rows[k][wi] = wv; save(); refreshCf();
      var fl = cflow(); announce('Lowest point ' + money(fl.low) + ' in week ' + fl.lowW); return;
    }
  });
  root.addEventListener('input', function (e) {
    var t = e.target, a = t.getAttribute('data-act'), k = rowKey(t);
    if (t.getAttribute('data-b') === 'name') { S.biz.name = t.value.slice(0, 120); save(); return; }
    if (a === 'atxt' && k) { var x = S.acts.filter(function (z) { return z.id === k; })[0], f = t.getAttribute('data-k'); if (x && (f === 'text' || f === 'owner' || f === 'due')) { x[f] = t.value.slice(0, { text: 160, owner: 80, due: 40 }[f]); save(); } }
  });

  /* ---------- Example (fictional; the company from the Working capital and Profitability series) ---------- */
  function example() {
    var x = blank();
    x.biz = { name: 'Fraser Precision Fabricators (example)', industry: 'Manufacturing', size: '10–49' };
    x.fin = { rev: 10000000, cogs: 6500000, opex: 2700000, int: 200000, cash: 250000, ar: 1643836, inv: 1602740, oca: 100000, ap: 801370, ocl: 450000, debt: 2800000, equity: 2400000 };
    x.tgt = { dso: 48, dio: 70, dpo: 50 }; x.rate = 8;
    x.levers = { r1: true, r2: true, i1: true, i2: true, p2: true };
    x.acts = [{ id: 'xa1', text: 'Move the three largest customers to progress billing', owner: 'Controller', due: '31 January' }];
    var k = function (a) { return a.map(function (v) { return v * 1000; }); };
    x.cf.rows.col = k([165, 200, 205, 190, 175, 215, 220, 205, 200, 225, 210, 205, 215]);
    x.cf.rows.sup = k([70, 80, 75, 85, 70, 75, 80, 75, 70, 80, 75, 70, 75]);
    x.cf.rows.pay = k([177, 0, 177, 0, 177, 0, 177, 0, 177, 0, 177, 0, 177]);
    x.cf.rows.ovh = k([33, 8, 8, 8, 33, 8, 8, 8, 33, 8, 8, 8, 33]);
    x.cf.rows.loan = k([0, 35, 0, 0, 0, 35, 0, 0, 0, 35, 0, 0, 0]);
    x.cf.rows.tax = k([0, 0, 0, 0, 0, 0, 90, 0, 0, 0, 0, 0, 0]);
    x.cf.rows.one = k([0, 0, 0, 60, 0, 0, 0, 0, 0, 0, 0, 0, 0]);
    x.cf.rows.oin = ['', '', '', '', '', '', '', '', '', '', '', '', ''];
    x.cf.line = 500000; x.cf.buf = 50000;
    x.step = 1; x.done = { 0: true };
    return x;
  }

  /* ---------- Emailed report (main.js sends the form to the report worker with report_kind=cash) ---------- */
  function reportSecs() {
    var secs = [], n = 1, c = core(), r = c.ok ? released(c) : { any: false }, ac = actionsList(), f = cflow();
    secs.push([(n++) + '. Key numbers', c.ok ? ['- Revenue: ' + money(S.fin.rev), isN(c.gm) ? '- Gross margin: ' + pct(c.gm) + ' (' + money(c.gp) + ')' : '', isN(c.ebitda) ? '- EBITDA: ' + money(c.ebitda) + ' (' + pct(c.em) + ' of revenue)' : '', isN(c.owc) ? '- Operating working capital: ' + money(c.owc) : ''].filter(Boolean).join('\n') : 'Not entered.']);
    secs.push([(n++) + '. Cash conversion cycle', r.any ? ['dso', 'dio', 'dpo'].filter(function (k) { return isN(c[k]); }).map(function (k) { return '- ' + LEVN[k] + ': ' + d0(c[k]) + ' days now, target ' + d0(tgt(k, c)) + ' (' + (r[k] >= 0 ? 'frees ' : 'ties up ') + money(Math.abs(r[k])) + ')'; }).join('\n') +
      (isN(c.ccc) ? '\nCash conversion cycle: ' + d0(c.ccc) + ' days now, ' + d0(tgt('dso', c) + tgt('dio', c) - tgt('dpo', c)) + ' days at your targets.' : '') +
      '\nReaching the targets ' + (r.tot >= 0 ? 'frees about ' + money(r.tot) + ' of cash' + (r.tot > 0 && S.rate ? ', worth about ' + money(r.save) + ' a year at ' + S.rate + '%' : '') : 'ties up about ' + money(-r.tot) + ' more cash') + (r.tot > 0 ? '. A one-time release, not extra profit every year.' : '. These targets are longer than today, so they would need more cash.') : 'Not used.']);
    var nn = ratioCounts();
    secs.push([(n++) + '. Ratio check', (c.ok || isN(F('cash'))) ? RATIOS.map(function (rt) { var x = ratio(rt); return '- ' + rt[1] + ': ' + x.t + ' (' + SN[x.s].toLowerCase() + ')' + (ADV[rt[0]] && { g: 1, a: 1, r: 1 }[x.s] ? '. ' + ADV[rt[0]][{ g: 0, a: 1, r: 2 }[x.s]] : ''); }).join('\n') + '\nHealthy ' + nn.g + ', watch ' + nn.a + ', at risk ' + nn.r + '. The bands are general rules of thumb for small businesses, not industry benchmarks.' : 'Not used.']);
    secs.push([(n++) + '. 13-week cash flow', cfFilled() ? 'Opening cash ' + money(openCash()) + '; minimum you want to keep ' + money(f.buf) + '; unused operating line ' + money(f.line) + '.\nLowest point: ' + money(f.low) + ' in week ' + f.lowW + '. ' +
      (f.low < 0 ? (f.gap > 0 ? 'The operating line does not cover it: short by ' + money(f.gap) + '. Talk to your lender now.' : 'The operating line covers it.') : f.under.length ? 'Below your minimum in week ' + f.under.join(', ') + '.' : 'Above your minimum every week.') +
      '\nClosing cash by week: ' + f.w.map(function (w, i) { return (i + 1) + ': ' + kmoney(w.bal); }).join(', ') + '.' : 'Not used.']);
    secs.push([(n++) + '. Actions', ac.length ? ac.map(function (a, i) { return '- ' + a.t + ' (' + (a.lev ? LEVN[a.lev] : 'your action') + ')' + (a.own ? '. Owner: ' + (a.owner || 'to be set') + '. Due: ' + (a.due || 'to be set') : ''); }).join('\n') : 'No actions picked yet.']);
    secs.push([(n++) + '. The next 90 days', '- Every Monday: update the 13-week forecast with what actually came in and went out, and roll it forward a week.\n- Days 1 to 30: start the actions above and talk to your lender early if the forecast shows a low point.\n- Days 31 to 90: track receivable, inventory and payable days each month-end, and re-run the ratio check at day 90.']);
    secs.push([(n++) + '. Further reading', ['- Operating working capital: why a profitable SME can run out of cash ' + SITE + 'post/operating-working-capital-for-smes', '- Receivable days (DSO) ' + SITE + 'post/receivable-days-dso-for-smes',
      '- Inventory days and turnover ' + SITE + 'post/inventory-days-and-turnover-for-smes', '- Payable days (DPO) ' + SITE + 'post/payable-days-dpo-for-smes',
      '- The cash conversion cycle ' + SITE + 'post/cash-conversion-cycle-for-smes', '- Contribution margin and break-even ' + SITE + 'post/contribution-margin-and-break-even-for-smes', '- Find funding and financing ' + SITE + 'funding'].join('\n')]);
    secs.push([(n++) + '. Important', 'This is a planning aid based on the numbers you entered. The ratio bands are general rules of thumb, not industry benchmarks or lender covenants. It is not accounting, tax, legal or financial advice; check decisions with your accountant.']);
    return secs;
  }
  function loadJsPDF() {
    if (window.jspdf) return Promise.resolve(window.jspdf);
    return new Promise(function (ok, no) { var sc = document.createElement('script'); sc.src = 'assets/js/vendor/jspdf.umd.min.js'; sc.onload = function () { window.jspdf ? ok(window.jspdf) : no(); }; sc.onerror = no; document.head.appendChild(sc); });
  }
  function logoData() { var im = document.querySelector('.brand img'); if (!im || !im.naturalWidth) return null; try { var c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight; c.getContext('2d').drawImage(im, 0, 0); return { d: c.toDataURL('image/png'), r: im.naturalWidth / im.naturalHeight }; } catch (e) { return null; } }
  function pdfTxt(x) { return String(x).replace(/→/g, 'to').replace(/[\u2212]/g, '-').replace(/×/g, 'x').replace(/[^\x00-\xff–—‘’“”•…€™]/g, ''); }
  function makePdf() {
    if (!hasReport()) return Promise.reject(new Error('empty'));
    var secs = reportSecs();
    return loadJsPDF().then(function (J) {
      var doc = new J.jsPDF({ unit: 'mm', format: 'a4' }), Wp = 210, M = 18, CW = Wp - 2 * M, y = 0, logo = logoData();
      var NAVY = [11, 42, 90], MUT = [90, 100, 117], LINE = [214, 220, 230], BLUE = [11, 111, 164];
      var who = String((document.getElementById('fh-rname') || {}).value || '').trim(), co = String((document.getElementById('fh-rco') || {}).value || '').trim();
      var date = new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' });
      function col(c) { doc.setTextColor(c[0], c[1], c[2]); }
      function head() { if (logo) doc.addImage(logo.d, 'PNG', M, 9, 12 * logo.r, 12, 'chmllogo', 'FAST'); doc.setFont('helvetica', 'normal'); doc.setFontSize(8.5); col(MUT);
        doc.text('Financial Health & Cash Toolkit  |  Cash Health Plan', Wp - M, 15, { align: 'right' }); doc.text(date, Wp - M, 19, { align: 'right' });
        doc.setDrawColor(NAVY[0], NAVY[1], NAVY[2]); doc.setLineWidth(0.6); doc.line(M, 24, Wp - M, 24); y = 32; }
      function room(h) { if (y + h > 274) { doc.addPage(); head(); } }
      function para(t, o) { o = o || {}; var size = o.size || 9.6, lh = size * 0.47, x = M + (o.ind || 0), w = CW - (o.ind || 0);
        doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal'); var lines = doc.splitTextToSize(pdfTxt(t), w - (o.hang || 0));
        room(lh * lines.length + 1); doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal');
        lines.forEach(function (ln, i) { col(o.color || [40, 48, 62]); doc.text(ln, x + (i && o.hang ? o.hang : 0), y); y += lh; }); }
      head();
      doc.setFillColor(NAVY[0], NAVY[1], NAVY[2]); doc.rect(M, y - 4, CW, 30, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(21); doc.setTextColor(255, 255, 255); doc.text('Your Cash Health Plan', M + 7, y + 7);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(10.5);
      doc.text(pdfTxt('Prepared for ' + ([who, S.biz.name || co].filter(Boolean).join(', ') || 'your business')).slice(0, 95), M + 7, y + 15);
      doc.text(pdfTxt([S.biz.industry, S.biz.size ? S.biz.size + ' employees' : '', date].filter(Boolean).join('  |  ')).slice(0, 95), M + 7, y + 21);
      y += 34;
      secs.forEach(function (sec) {
        room(28); y += 3; doc.setFont('helvetica', 'bold'); doc.setFontSize(13); col(NAVY); doc.text(pdfTxt(sec[0]), M, y);
        doc.setDrawColor(LINE[0], LINE[1], LINE[2]); doc.setLineWidth(0.3); doc.line(M, y + 2, Wp - M, y + 2); y += 8;
        String(sec[1]).split('\n').forEach(function (ln) {
          if (!ln.trim()) { y += 2.5; return; }
          var t = pdfTxt(ln);
          if (/^- /.test(t)) { var uu = /(https?:\/\/\S+)$/.exec(t); para('•  ' + (uu ? t.slice(2, uu.index).replace(/\s+$/, '') : t.slice(2)), { ind: 2, hang: 4 });
            if (uu) { room(6); doc.setFontSize(9); doc.setFont('helvetica', 'bold'); doc.setTextColor(BLUE[0], BLUE[1], BLUE[2]); doc.textWithLink(uu[1].replace('https://', ''), M + 6, y, { url: uu[1] }); y += 4.5; } return; }
          para(t.trim());
        });
        y += 2;
      });
      room(30); y += 4; doc.setFillColor(232, 238, 247); doc.rect(M, y, CW, 20, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(11); col(NAVY); doc.text('Turn the plan into cash', M + 6, y + 8);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(9.5); doc.text('Free 30-minute cash and financing review:  www.chmltech.com/book   |   info@chmltech.com', M + 6, y + 14.5);
      doc.link(M, y, CW, 20, { url: SITE + 'book' });
      var np = doc.getNumberOfPages();
      for (var i = 1; i <= np; i++) { doc.setPage(i); doc.setDrawColor(LINE[0], LINE[1], LINE[2]); doc.setLineWidth(0.3); doc.line(M, 283, Wp - M, 283); doc.setFont('helvetica', 'normal'); doc.setFontSize(8); col(MUT);
        doc.text('Chmltech Ltd.  |  Vancouver, BC  |  www.chmltech.com', M, 288); doc.text('Page ' + i + ' of ' + np, Wp - M, 288, { align: 'right' }); }
      doc.setProperties({ title: 'Your Cash Health Plan — Chmltech', author: 'Chmltech Ltd.', subject: 'Financial Health & Cash Toolkit report' });
      var slug = (S.biz.name || co || 'Report').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^A-Za-z0-9]+/g, '_').replace(/^_|_$/g, '').slice(0, 40) || 'Report';
      return { doc: doc, file: 'Chmltech_Cash_Health_Plan_' + slug + '.pdf' };
    });
  }
  window.ChmlReportText = function () { return hasReport() ? (S.biz.name ? 'Business: ' + S.biz.name + '\n' : '') + (S.biz.size ? 'Employees: ' + S.biz.size + '\n' : '') + '\n' + reportSecs().map(function (x) { return x[0] + '\n' + x[1]; }).join('\n\n') : ''; };
  window.ChmlReportIndustry = function () { return S.biz.industry || ''; };
  window.ChmlReportPdf = function () { return makePdf().then(function (o) { return { blob: o.doc.output('blob'), file: o.file }; }); };
  if (/[?&]fhtest=1/.test(location.search)) window.ChmlFHTest = { pdf: makePdf, text: window.ChmlReportText, core: core, cflow: cflow, ratio: function (id) { return ratio(RATIOS.filter(function (r) { return r[0] === id; })[0]); }, state: function () { return S; } };

  render();
})();
