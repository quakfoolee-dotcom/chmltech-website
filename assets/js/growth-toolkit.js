/* Chmltech Corporate Strategy & Growth Toolkit — V2 (red-team fixes)
   Steps: 0 Start here (business, growth goal, link to the Business Strategy Toolkit)
          1 Portfolio (up to 8 products, services or customer groups: growth-share matrix and where profit comes from)
          2 Growth options (Ansoff: four boxes, attractiveness and feasibility scores with Ansoff risk weighting, ranking, 2x2 chart)
          3 Export markets (Canadian trade agreements, attractiveness and ease scores, ranking, how to start)
          4 Make, buy or partner (six weighted questions for the chosen growth option)
          5 Growth plan (summary, first three moves with owner and due date, KPIs, next 90 days; emailed report)
   Answers stay in this browser (localStorage, if allowed). The emailed report uses report_kind=growth. */
(function () {
  'use strict';
  var root = document.getElementById('gr');
  if (!root) return;
  var KEY = 'chm_growth_toolkit_v1';
  var SITE = 'https://www.chmltech.com/';
  var STEPS = ['Start here', 'Portfolio', 'Growth options', 'Export markets', 'Make, buy or partner', 'Growth plan'];
  var INDS = ['Manufacturing', 'Distribution and wholesale', 'Construction and trades', 'Retail and e-commerce', 'Food and beverage', 'Professional services', 'Technology', 'Health care', 'Other'];
  var SIZES = ['1–9', '10–49', '50–99', '100–499'];
  var MAXM = 1e10, MAXP = 8, MAXO = 12, MAXK = 8;
  /* Portfolio quadrants: key, BCG name, plain words, what to do, colour */
  var QUAD = {
    star: ['Star', 'Growing and leading', 'Invest to keep the lead: capacity, people and marketing.', '#0B6FA4'],
    cash: ['Cash cow', 'Cash generator: leading in a slow market', 'Protect it and run it for cash; fund the next growth bets from it.', '#5E9A1C'],
    qm: ['Question mark', 'Growing market, small position', 'Decide: invest hard to win a strong position, or step back.', '#B8741A'],
    dog: ['Dog', 'Small position in a slow market', 'Fix the margin, reposition it, or plan an exit.', '#6B7385']
  };
  /* Ansoff boxes: key, name, what it means, risk words, risk weighting (rule of thumb), colour */
  var BOX = {
    pen: ['Market penetration', 'Sell more of what you sell now, to the customers and regions you already serve', 'Lowest risk', 1.00, '#0B6FA4'],
    prod: ['Product development', 'New products or services for the customers you already serve', 'Medium risk', 0.85, '#4D7F12'],
    mkt: ['Market development', 'What you sell now, in new regions, countries or customer groups', 'Medium risk', 0.85, '#8A5208'],
    div: ['Diversification', 'New products for new customers', 'Highest risk', 0.70, '#9A2B17']
  };
  var BOXK = ['pen', 'prod', 'mkt', 'div'];
  var IDEAS = {
    pen: ['Win more customers in your current region with a second sales rep', 'Win back lapsed customers with a targeted offer', 'Sell more to current customers with service plans or bundles', 'Take share from a competitor that is struggling'],
    prod: ['Add a premium or high-efficiency version of your main product', 'Add installation, maintenance or repair services', 'Launch a lower-priced entry line', 'Add a product your customers now buy elsewhere'],
    mkt: ['Sell in another province', 'Export to the United States through dealers or distributors', 'Sell to a new customer type (commercial, institutional or government)', 'Sell online to customers outside your region'],
    div: ['Enter a related industry with a new product', 'Buy a business in a neighbouring industry', 'Offer a new service to a new customer group']
  };
  /* Option scores: key, label, group (a = attractiveness, f = feasibility), words for 1..5 */
  var OSC = [
    ['size', 'Market size', 'a', ['Very small', 'Small', 'Medium', 'Large', 'Very large']],
    ['margin', 'Margin', 'a', ['Very thin', 'Thin', 'Average', 'Good', 'Very good']],
    ['fit', 'Fit with our strengths', 'a', ['Poor', 'Weak', 'Fair', 'Good', 'Excellent']],
    ['invest', 'Investment needed', 'f', ['Very large', 'Large', 'Medium', 'Small', 'Very small']],
    ['capab', 'Capability today', 'f', ['None', 'Little', 'Some', 'Most', 'All of it']],
    ['risk', 'Risk', 'f', ['Very high', 'High', 'Medium', 'Low', 'Very low']]
  ];
  /* Export markets (agreements checked Dec 2026 against the Trade Commissioner Service list of agreements in force):
     key, name, agreement in force, fta (y/n), default distance and time zone, language and culture, rules, tariff risk */
  var MK = [
    ['US', 'United States', 'CUSMA', 'y', 5, 5, 3, 2], ['MX', 'Mexico', 'CUSMA and CPTPP', 'y', 4, 2, 3, 4],
    ['UK', 'United Kingdom', 'CUKTCA, and CPTPP since 1 September 2026', 'y', 3, 5, 3, 4], ['DE', 'Germany', 'CETA', 'y', 3, 3, 2, 4],
    ['FR', 'France', 'CETA', 'y', 3, 2, 2, 4], ['NL', 'Netherlands', 'CETA', 'y', 3, 4, 2, 4], ['IE', 'Ireland', 'CETA', 'y', 3, 5, 2, 4],
    ['JP', 'Japan', 'CPTPP', 'y', 2, 2, 2, 4], ['KR', 'South Korea', 'CKFTA', 'y', 2, 2, 2, 4], ['AU', 'Australia', 'CPTPP', 'y', 2, 5, 3, 4],
    ['VN', 'Vietnam', 'CPTPP', 'y', 2, 2, 2, 4], ['SG', 'Singapore', 'CPTPP', 'y', 2, 5, 4, 5], ['CL', 'Chile', 'Canada–Chile FTA and CPTPP', 'y', 2, 2, 3, 4],
    ['IN', 'India', 'None in force (CEPA talks concluded December 2026; not yet in force)', 'n', 2, 4, 2, 2]
  ];
  var MKC = [
    ['dem', 'Demand for your product', 'a', ['Very low', 'Low', 'Medium', 'High', 'Very high']],
    ['comp', 'Competition', 'a', ['Very intense', 'Intense', 'Moderate', 'Some', 'Light']],
    ['dist', 'Distance and time zone', 'e', ['Very far', 'Far', 'Medium', 'Near', 'Next door']],
    ['lang', 'Language and business culture', 'e', ['Very different', 'Different', 'Somewhat', 'Similar', 'The same']],
    ['reg', 'Rules and certification', 'e', ['Very heavy', 'Heavy', 'Moderate', 'Light', 'Very light']],
    ['tar', 'Tariff and trade risk', 'e', ['Very high', 'High', 'Medium', 'Low', 'Very low']]
  ];
  var FTA_PTS = { y: 5, n: 2 };
  /* Make, buy or partner: key, factor, question, answers [text, points for build, buy, partner] */
  var MBF = [
    ['ctrl', 'Control', 'How much control do you need over quality, know-how and the customer?', [['High', [2, 2, 0]], ['Some', [1, 1, 1]], ['Little', [0, 0, 2]]]],
    ['spd', 'Speed', 'How soon do you need to be selling?', [['Within 6 months', [0, 2, 2]], ['6 to 18 months', [1, 1, 2]], ['No rush', [2, 0, 1]]]],
    ['cap', 'Capability', 'Do you have the skills, equipment and people today?', [['Mostly yes', [2, 0, 1]], ['Partly', [1, 1, 2]], ['No', [0, 2, 2]]]],
    ['cost', 'Cost and cash', 'How much cash can you put in up front?', [['Plenty', [1, 2, 1]], ['Some', [2, 0, 1]], ['Very little', [0, 0, 2]]]],
    ['risk', 'Risk', 'How uncertain is demand for it?', [['Low: demand is proven', [1, 2, 0]], ['Medium', [1, 1, 1]], ['High: not yet proven', [1, 0, 2]]]],
    ['imp', 'Strategic importance', 'How central is it to your future?', [['Core to our future', [2, 1, 0]], ['Important', [1, 1, 1]], ['A side bet', [0, 0, 2]]]]
  ];
  var WN = ['', 'Low', 'Medium', 'High'];
  var ROUTES = [
    ['build', 'Build in-house', 'Hire, train, equip and develop it yourselves. The most control and margin, but the slowest, and you carry all the risk.'],
    ['buy', 'Buy or acquire', 'Buy a business, a product line, a customer list or licence rights outright. The fastest way to scale, but the most cash up front and real integration risk.'],
    ['partner', 'Partner or license', 'Work with a distributor, agent, licensor, contract manufacturer or joint-venture partner. Fast and light on cash; you share margin and control.']
  ];
  var KPIS = [
    ['k1', 'Revenue against the growth target, monthly'], ['k2', 'Gross margin % by product or service'], ['k3', 'Revenue from new products, services or markets'],
    ['k4', 'Share of revenue from outside your home province'], ['k5', 'Number of active dealers, distributors or partners'], ['k6', 'Sales pipeline value and win rate'],
    ['k7', 'Share of revenue from your largest customer'], ['k8', 'Cash conversion cycle (days)']
  ];
  var LINKS = {
    tcs: ['Trade Commissioner Service: step-by-step guide to exporting', 'https://www.tradecommissioner.gc.ca/en/step-by-step-guide-exporting/introduction.html'],
    mytcs: ['Register with the Trade Commissioner Service (My TCS)', 'https://www.tradecommissioner.gc.ca/en/mytcs-registration.html'],
    fta: ['Canada\'s free trade agreements in force', 'https://www.tradecommissioner.gc.ca/en/market-industry-info/free-trade-agreements.html'],
    cx: ['CanExport SMEs funding: how to apply', 'https://www.tradecommissioner.gc.ca/en/our-solutions/funding-financing-international-business/canexport-smes/how-to-apply.html'],
    edc: ['EDC guide to exporting', 'https://www.edc.ca/en/article/guide-to-exporting.html'],
    edcus: ['EDC guide to exporting to the US', 'https://www.edc.ca/en/guide/export-to-us.html'],
    edcc: ['EDC country information', 'https://www.edc.ca/en/country-info.html'],
    uk: ['Exporting to the UK under the TCA and the CPTPP', 'https://www.tradecommissioner.gc.ca/en/market-industry-info/search-country-region/country/canada-united-kingdom-export/tca-cptpp.html']
  };

  var uid = 0;
  function nid(p) { uid += 1; return p + Date.now().toString(36) + uid; }
  function newProd() { return { id: nid('p'), name: '', rev: '', gm: '', growth: '', share: '' }; }
  function newOpt(box, name) { var o = { id: nid('o'), box: box, name: name || '', rev3: '' }; OSC.forEach(function (c) { o[c[0]] = ''; }); return o; }
  function newMkt(key) {
    var p = mk(key), m = { id: nid('m'), key: key, name: '', fta: '', dem: '', comp: '' };
    m.dist = p ? p[4] : ''; m.lang = p ? p[5] : ''; m.reg = p ? p[6] : ''; m.tar = p ? p[7] : '';
    return m;
  }
  function blankMoves() { return [{ text: '', owner: '', due: '' }, { text: '', owner: '', due: '' }, { text: '', owner: '', due: '' }]; }
  function blank() {
    var a = {}, w = {}; MBF.forEach(function (f) { a[f[0]] = ''; w[f[0]] = 2; });
    return { step: 0, done: {}, biz: { name: '', industry: '', size: '', rev: '', target: '', tyear: '' }, cut: { g: 5, s: 1 },
      prods: [newProd()], opts: [], mkts: [], mbp: { opt: '', a: a, w: w }, moves: blankMoves(), kpis: {}, kpiOwn: '' };
  }
  function str(v, n) { return typeof v === 'string' ? v.replace(/[\r\n\t]+/g, ' ').slice(0, n || 200) : ''; }
  function num(v, lo, hi) { if (v === '' || v == null || typeof v === 'boolean') return ''; v = parseFloat(v); return isFinite(v) && v >= lo && v <= hi ? Math.round(v * 100) / 100 + 0 : ''; }
  function sc(v, lo, hi) { if (v === '' || v == null || typeof v === 'boolean') return ''; var n = Number(v); lo = lo == null ? 1 : lo; hi = hi == null ? 5 : hi; return Math.floor(n) === n && n >= lo && n <= hi ? n : ''; }
  function has(o, k) { return o && typeof o === 'object' && Object.prototype.hasOwnProperty.call(o, k); }
  function mk(key) { for (var i = 0; i < MK.length; i++) if (MK[i][0] === key) return MK[i]; return null; }
  /* Starting guess for a preset market's ease field (dist, lang, reg, tar); blank in the workbook also means this guess */
  function mkDef(key, f) { var p = mk(key), i = ['dist', 'lang', 'reg', 'tar'].indexOf(f); return p && i > -1 ? p[4 + i] : ''; }
  var PLIM = { rev: [0, MAXM], gm: [-100, 100], growth: [-50, 100], share: [0.01, 20] };
  function normalize(x) {
    var b = blank();
    if (!x || typeof x !== 'object' || Array.isArray(x)) return b;
    try {
      var st = parseInt(x.step, 10); b.step = st >= 0 && st < STEPS.length ? st : 0;
      if (has(x, 'done') && x.done && typeof x.done === 'object') Object.keys(x.done).forEach(function (k) { if (/^[0-5]$/.test(k)) b.done[k] = !!x.done[k]; });
      if (has(x, 'biz') && x.biz && typeof x.biz === 'object') {
        b.biz.name = str(x.biz.name, 120); b.biz.industry = INDS.indexOf(x.biz.industry) > -1 ? x.biz.industry : ''; b.biz.size = SIZES.indexOf(x.biz.size) > -1 ? x.biz.size : '';
        b.biz.rev = num(x.biz.rev, 0, MAXM); b.biz.target = num(x.biz.target, 0, MAXM); b.biz.tyear = sc(x.biz.tyear, 2000, 2100);
      }
      if (has(x, 'cut') && x.cut && typeof x.cut === 'object') { var g = num(x.cut.g, -50, 100), s = num(x.cut.s, 0.01, 20); b.cut.g = g === '' ? 5 : g; b.cut.s = s === '' ? 1 : s; }
      var seen = {};
      if (Array.isArray(x.prods)) {
        b.prods = x.prods.filter(function (p) { return p && typeof p === 'object' && typeof p.id === 'string' && /^p[A-Za-z0-9]{1,40}$/.test(p.id) && !has(seen, p.id) && (seen[p.id] = 1); }).slice(0, MAXP).map(function (p) {
          var o = { id: p.id, name: str(p.name, 80) }; Object.keys(PLIM).forEach(function (f) { o[f] = num(p[f], PLIM[f][0], PLIM[f][1]); }); return o;
        });
        if (!b.prods.length) b.prods = [newProd()];
      }
      seen = {};
      if (Array.isArray(x.opts)) b.opts = x.opts.filter(function (o) { return o && typeof o === 'object' && typeof o.id === 'string' && /^o[A-Za-z0-9]{1,40}$/.test(o.id) && BOXK.indexOf(o.box) > -1 && !has(seen, o.id) && (seen[o.id] = 1); }).slice(0, MAXO).map(function (o) {
        var n = { id: o.id, box: o.box, name: str(o.name, 120), rev3: num(o.rev3, 0, MAXM) }; OSC.forEach(function (c) { n[c[0]] = sc(o[c[0]]); }); return n;
      });
      seen = {}; var seenK = {};
      if (Array.isArray(x.mkts)) b.mkts = x.mkts.filter(function (m) {
        if (!m || typeof m !== 'object' || typeof m.id !== 'string' || !/^m[A-Za-z0-9]{1,40}$/.test(m.id) || has(seen, m.id)) return false;
        if (m.key !== 'own' && !mk(m.key)) return false;
        if (m.key !== 'own' && has(seenK, m.key)) return false;
        seen[m.id] = 1; if (m.key !== 'own') seenK[m.key] = 1; return true;
      }).slice(0, MAXK).map(function (m) {
        var n = { id: m.id, key: m.key, name: m.key === 'own' ? str(m.name, 60) : '', fta: m.key === 'own' && (m.fta === 'y' || m.fta === 'n') ? m.fta : '' };
        MKC.forEach(function (c) { n[c[0]] = sc(m[c[0]]); if (n[c[0]] === '' && c[2] === 'e' && m.key !== 'own') n[c[0]] = mkDef(m.key, c[0]); }); return n;
      });
      if (has(x, 'mbp') && x.mbp && typeof x.mbp === 'object') {
        b.mbp.opt = typeof x.mbp.opt === 'string' && b.opts.some(function (o) { return o.id === x.mbp.opt; }) ? x.mbp.opt : '';
        MBF.forEach(function (f) {
          if (has(x.mbp, 'a') && x.mbp.a && typeof x.mbp.a === 'object' && has(x.mbp.a, f[0])) b.mbp.a[f[0]] = sc(x.mbp.a[f[0]], 0, 2);
          if (has(x.mbp, 'w') && x.mbp.w && typeof x.mbp.w === 'object' && has(x.mbp.w, f[0])) { var wv = sc(x.mbp.w[f[0]], 1, 3); b.mbp.w[f[0]] = wv === '' ? 2 : wv; }
        });
      }
      if (Array.isArray(x.moves)) for (var i = 0; i < 3; i++) { var mv = x.moves[i]; if (mv && typeof mv === 'object') b.moves[i] = { text: str(mv.text, 160), owner: str(mv.owner, 80), due: str(mv.due, 40) }; }
      if (has(x, 'kpis') && x.kpis && typeof x.kpis === 'object') KPIS.forEach(function (k) { if (has(x.kpis, k[0]) && x.kpis[k[0]] === true) b.kpis[k[0]] = true; });
      b.kpiOwn = str(x.kpiOwn, 120);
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
  function isN(v) { return typeof v === 'number' && isFinite(v); }
  /* Rounding that matches Excel's ROUND(ROUND(x,6),0) for the scores (all scores are 0 or more) */
  function R(x) { return Math.round(Math.round(x * 1e6) / 1e6); }

  /* ---------- Calculations ---------- */
  function quad(p) { if (!isN(p.growth) || !isN(p.share)) return ''; var hg = p.growth >= S.cut.g, hs = p.share >= S.cut.s; return hg ? (hs ? 'star' : 'qm') : (hs ? 'cash' : 'dog'); }
  function port() {
    var rows = S.prods.filter(function (p) { return p.name.trim() && isN(p.rev) && p.rev > 0; }), o = { rows: rows, rev: 0, gp: 0, revG: 0, q: { star: [0, 0, 0], cash: [0, 0, 0], qm: [0, 0, 0], dog: [0, 0, 0] } };
    rows.forEach(function (p) { o.rev += p.rev; if (isN(p.gm)) { o.gp += p.rev * p.gm / 100; o.revG += p.rev; } });
    rows.forEach(function (p) { var k = quad(p); if (k) { o.q[k][0]++; o.q[k][1] += p.rev; if (isN(p.gm)) o.q[k][2] += p.rev * p.gm / 100; } });
    o.gm = o.revG > 0 ? o.gp / o.revG : null;
    var withG = rows.filter(function (p) { return isN(p.gm); }).slice().sort(function (a, b) { return b.rev * b.gm - a.rev * a.gm; });
    o.top = withG.length ? withG[0] : null;
    return o;
  }
  function optReady(o) { return o.name.trim() && OSC.every(function (c) { return isN(o[c[0]]); }); }
  function optScore(o) {
    if (!optReady(o)) return null;
    var a = R((o.size + o.margin + o.fit - 3) / 12 * 100), f = R((o.invest + o.capab + o.risk - 3) / 12 * 100 * BOX[o.box][3]);
    return { a: a, f: f, s: R((a + f) / 2) };
  }
  function ranked() {
    return S.opts.map(function (o, i) { var r = optScore(o); return r ? { o: o, a: r.a, f: r.f, s: r.s, i: i } : null; }).filter(Boolean)
      .sort(function (x, y) { return y.s - x.s || y.a - x.a || x.i - y.i; });
  }
  function oquad(r) { return r.a >= 50 ? (r.f >= 50 ? 'Go first' : 'Build up to it') : (r.f >= 50 ? 'Easy add-on' : 'Park it'); }
  function mname(m) { var p = mk(m.key); return p ? p[1] : (m.name.trim() || ''); }
  function mfta(m) { var p = mk(m.key); return p ? p[3] : m.fta; }
  function magr(m) { var p = mk(m.key); return p ? p[2] : m.fta === 'y' ? 'Yes (you said)' : m.fta === 'n' ? 'None in force (you said)' : ''; }
  function the(n) { return /^(United States|United Kingdom|Netherlands)$/.test(n) ? 'the ' + n : n; }
  var QPL = { star: 'Stars', cash: 'Cash generators (cash cows)', qm: 'Question marks', dog: 'Dogs' };
  function mktScore(m) {
    var f = mfta(m);
    if (!mname(m) || !f || !MKC.every(function (c) { return isN(m[c[0]]); })) return null;
    var a = R((m.dem + m.comp - 2) / 8 * 100), e = R((FTA_PTS[f] + m.dist + m.lang + m.reg + m.tar - 5) / 20 * 100);
    return { a: a, e: e, s: R((a + e) / 2) };
  }
  function mranked() {
    return S.mkts.map(function (m, i) { var r = mktScore(m); return r ? { m: m, a: r.a, e: r.e, s: r.s, i: i } : null; }).filter(Boolean)
      .sort(function (x, y) { return y.s - x.s || y.a - x.a || x.i - y.i; });
  }
  function mbpOpt() {
    if (S.mbp.opt) { var o = S.opts.filter(function (z) { return z.id === S.mbp.opt; })[0]; if (o && o.name.trim()) return o; }
    var r = ranked(); return r.length ? r[0].o : null;
  }
  function mbp() {
    var t = [0, 0, 0], mx = 0, n = 0;
    MBF.forEach(function (f) { var a = S.mbp.a[f[0]], w = S.mbp.w[f[0]]; if (!isN(a)) return; n++; mx += 2 * w; f[3][a][1].forEach(function (p, i) { t[i] += w * p; }); });
    var o = { n: n, t: t, mx: mx, ok: n >= 3 };
    if (!o.ok) return o;
    o.p = t.map(function (v) { return R(v / mx * 100); });
    var best = Math.max(t[0], t[1], t[2]);
    o.w = t[0] === best ? 0 : t[2] === best ? 2 : 1;  /* ties: build, then partner, then buy */
    var rest = t.slice().sort(function (a, b) { return b - a; });
    o.close = (rest[0] - rest[1]) / mx < 0.1;
    o.tie = t[0] === t[1] && t[1] === t[2];  /* all three equal: no clear winner */
    o.why = o.tie ? [] : MBF.map(function (f, k) { return { f: f, k: k, a: S.mbp.a[f[0]], w: S.mbp.w[f[0]] }; }).filter(function (x) { return isN(x.a) && x.f[3][x.a][1][o.w] === 2; })
      .sort(function (x, y) { return y.w - x.w || x.k - y.k; }).slice(0, 3);
    return o;
  }
  function goal() {
    var b = S.biz, p = port(), now = isN(b.rev) && b.rev > 0 ? b.rev : p.rev > 0 ? p.rev : null, yr = new Date().getFullYear(), o = { now: now, yr: yr };
    if (now === null || !isN(b.target) || b.target <= 0 || !isN(b.tyear)) return o;
    o.years = b.tyear - yr; o.gap = b.target - now;
    if (o.years >= 1) o.cagr = Math.pow(b.target / now, 1 / o.years) - 1;
    var r = ranked().slice(0, 3); o.top3 = r.reduce(function (s, x) { return s + (isN(x.o.rev3) ? x.o.rev3 : 0); }, 0); o.n3 = r.length;
    o.cover = o.gap > 0 ? o.top3 / o.gap : null;
    return o;
  }
  var NOWIN = 'No clear winner', NOWIN_D = 'All three routes score the same. Answer the remaining questions, or change how much each one matters, to separate them.';
  function rname(m) { return m.tie ? NOWIN : ROUTES[m.w][1]; }
  function hasReport() { return port().rows.length > 0 || ranked().length > 0 || mranked().length > 0; }

  /* ---------- Views ---------- */
  function render() { try { draw(); } catch (e) { S = blank(); draw(); } }
  function draw() {
    var keepId = document.activeElement && root.contains(document.activeElement) && document.activeElement.id ? document.activeElement.id : null;
    $('#gr-steps').innerHTML = STEPS.map(function (n, i) {
      return '<li><button type="button" data-go="' + i + '"' + (S.step === i ? ' aria-current="step"' : '') + (S.done[i] && S.step !== i ? ' class="done"' : '') + '>' + (i + 1) + '. ' + n + '</button></li>';
    }).join('');
    $('#gr-pane').innerHTML = [vStart, vPort, vOpts, vMkts, vMbp, vPlan][S.step]();
    $('#gr-back').hidden = S.step === 0;
    $('#gr-next').hidden = S.step === STEPS.length - 1;
    $('#gr-next').textContent = S.step === 4 ? 'Build my growth plan →' : 'Next →';
    var rep = document.getElementById('gr-report'); if (rep) rep.hidden = S.step !== STEPS.length - 1 || !hasReport();
    if (keepId) { var el = document.getElementById(keepId); if (el && el.focus) el.focus(); }
    save();
  }
  function announce(m) { var s = document.getElementById('gr-status'); if (s) { s.textContent = ''; setTimeout(function () { s.textContent = m; }, 30); } }
  function opts(list, val, first) { return (first ? '<option value="">' + first + '</option>' : '') + list.map(function (o) { return '<option value="' + esc(o[0]) + '"' + (String(val) === String(o[0]) ? ' selected' : '') + '>' + esc(o[1]) + '</option>'; }).join(''); }
  function scoreSel(id, attr, words, val, label, noBlank) { return '<select id="' + id + '" ' + attr + ' aria-label="' + esc(label) + '">' + opts(words.map(function (w, i) { return [i + 1, (i + 1) + ' · ' + w]; }), val, noBlank ? '' : '–') + '</select>'; }

  function vStart() {
    var b = S.biz;
    return '<h2>Start here</h2><p class="muted">Corporate strategy answers one question: where should the business grow next? Four tools help you look at what you sell now, list and rank your growth options, pick export markets, and decide whether to build, buy or partner. You finish with a one-page growth plan.</p>' +
      '<div class="gr-four"><div><b>1. Portfolio</b><span>Which products and services are stars, cash generators, question marks or dogs, and where your profit comes from.</span></div>' +
      '<div><b>2. Growth options</b><span>Your options in the four Ansoff boxes, scored for attractiveness and feasibility, and ranked.</span></div>' +
      '<div><b>3. Export markets</b><span>Candidate countries scored on demand, trade agreements with Canada, distance, language, rules and tariff risk.</span></div>' +
      '<div><b>4. Make, buy or partner</b><span>Six questions that point to building it yourselves, buying a business, or partnering.</span></div></div>' +
      '<a class="ak-link gr-bslink" href="business-strategy-toolkit"><b>Not done your SWOT yet? Start with the Business Strategy Toolkit</b><span>PESTLE, Five Forces, competitors, SWOT and TOWS show where you stand today. This toolkit builds on it and decides where to grow.</span><em>Open the Business Strategy Toolkit →</em></a>' +
      '<div class="tk-grid2" style="margin-top:18px">' +
      '<div class="tk-field"><label for="gr-name">Business name</label><input id="gr-name" data-b="name" value="' + esc(b.name) + '" maxlength="120"></div>' +
      '<div class="tk-field"><label for="gr-ind">Industry</label><select id="gr-ind" data-b="industry">' + opts(INDS.map(function (o) { return [o, o]; }), b.industry, 'Choose…') + '</select></div>' +
      '<div class="tk-field"><label for="gr-size">Employees</label><select id="gr-size" data-b="size">' + opts(SIZES.map(function (o) { return [o, o]; }), b.size, 'Choose…') + '</select></div></div>' +
      '<h3 class="ak-h3">Your growth goal <span class="tk-optional">Optional</span></h3><p class="muted" style="font-size:14.5px">The plan shows the yearly growth this takes and how much of the gap your top options could fill.</p>' +
      '<div class="ox-lg">' +
      '<div class="tk-field"><label for="gr-rev">Revenue now ($) <span class="hint">Last 12 months; blank = total of your portfolio</span></label><input id="gr-rev" data-g="rev" type="number" min="0" step="any" inputmode="decimal" value="' + esc(b.rev) + '"></div>' +
      '<div class="tk-field"><label for="gr-target">Target revenue ($)</label><input id="gr-target" data-g="target" type="number" min="0" step="any" inputmode="decimal" value="' + esc(b.target) + '"></div>' +
      '<div class="tk-field"><label for="gr-tyear">By the end of (year)</label><input id="gr-tyear" data-g="tyear" type="number" min="2000" max="2100" step="1" inputmode="numeric" value="' + esc(b.tyear) + '"></div></div>' +
      '<div class="ox-res" id="gr-gres">' + goalHtml() + '</div>' +
      '<div class="ox-tip"><b>Have ready:</b> revenue and gross margin for your main products, services or customer groups for the last year, a rough idea of how fast each market is growing, and a list of growth ideas from your team. Typical time: 45 to 60 minutes.</div>';
  }
  function goalHtml() {
    var g = goal();
    if (g.now === null) return '<p class="tk-empty">Enter your revenue now (or your products in step 2) and a target to see the growth it takes.</p>';
    if (!isN(g.years)) return '<p class="tk-empty">Add a target revenue and year to see the yearly growth it takes.</p>';
    if (g.years < 1) return '<p class="ox-err">Pick a target year after ' + g.yr + '.</p>';
    return '<p>Growing from <b>' + kmoney(g.now) + '</b> to <b>' + kmoney(S.biz.target) + '</b> by the end of ' + S.biz.tyear + ' takes <b>' + pct(g.cagr) + ' a year</b> for ' + g.years + ' year' + (g.years > 1 ? 's' : '') + '. ' + (g.gap > 0 ? 'The gap to fill: <b>' + kmoney(g.gap) + '</b> of yearly revenue.' : 'Your target is not above today\'s revenue.') + '</p>';
  }

  function vPort() {
    var h = '<h2>Portfolio: what you sell now</h2><p class="muted">List up to ' + MAXP + ' products, services or customer groups. The growth-share matrix sorts them by how fast their market grows and how big you are compared with your largest rival, then shows where your gross profit really comes from. <a href="post/gross-margin-bridge-for-smes">Gross margin by product, explained</a>.</p>';
    h += '<p class="tk-swipe">Wide table: swipe sideways inside it to see all columns.</p><div class="ox-wwrap"><table class="ox-wt gr-pt"><thead><tr><th scope="col">Product, service or customer group</th><th scope="col">Revenue last year ($)</th><th scope="col">Gross margin %</th><th scope="col">Market growth % a year</th><th scope="col">Your size ÷ largest rival</th><th scope="col">Where it sits</th><th scope="col"><span class="visually-hidden">Remove</span></th></tr></thead><tbody>';
    S.prods.forEach(function (p, i) {
      var n = i + 1;
      h += '<tr data-c="' + p.id + '"><th scope="row"><label class="visually-hidden" for="grpn' + p.id + '">Name of item ' + n + '</label><input id="grpn' + p.id + '" data-p="name" maxlength="80" value="' + esc(p.name) + '" placeholder="e.g. Replacement windows"></th>' +
        '<td><label class="visually-hidden" for="grpr' + p.id + '">Revenue of item ' + n + '</label><input id="grpr' + p.id + '" data-p="rev" type="number" min="0" step="any" inputmode="decimal" value="' + esc(p.rev) + '"></td>' +
        '<td><label class="visually-hidden" for="grpg' + p.id + '">Gross margin % of item ' + n + '</label><input id="grpg' + p.id + '" data-p="gm" type="number" min="-100" max="100" step="any" value="' + esc(p.gm) + '"></td>' +
        '<td><label class="visually-hidden" for="grpw' + p.id + '">Market growth % a year of item ' + n + '</label><input id="grpw' + p.id + '" data-p="growth" type="number" min="-50" max="100" step="any" value="' + esc(p.growth) + '"></td>' +
        '<td><label class="visually-hidden" for="grps' + p.id + '">Your size divided by your largest rival, item ' + n + '</label><input id="grps' + p.id + '" data-p="share" type="number" min="0.01" max="20" step="any" value="' + esc(p.share) + '"></td>' +
        '<td class="gr-qc" id="grpq' + p.id + '">' + qcell(p) + '</td>' +
        '<td><button type="button" class="tk-x" data-act="pdel" aria-label="Remove item ' + n + '">×</button></td></tr>';
    });
    h += '</tbody></table></div>';
    if (S.prods.length < MAXP) h += '<button type="button" class="ox-addbtn" id="gr-padd" data-act="padd">+ Add a product, service or customer group</button>';
    h += '<details class="gr-help"><summary>How to estimate market growth and your size against the largest rival</summary><p><b>Market growth</b> is how fast the whole market for this product is growing a year in your region, not your own sales. Industry associations, Statistics Canada and your suppliers are good sources; a careful guess is fine. <b>Your size ÷ largest rival</b> compares your sales of this product with your biggest competitor\'s in the same market: 0.5 means they are twice your size, 1 means the same size, 2 means you are twice theirs.</p><p><b>Why the lines differ from the classic BCG chart.</b> The original Boston Consulting Group chart drew the high-growth line at 10% and put the bigger share on the left. We use 5% because most Canadian SME markets grow far slower than 10%, so at 10% almost everything lands in the bottom half; change the line if your markets are faster. We put bigger to the right because it reads like any other chart. The four boxes and their names mean the same as on the classic chart: only the left and right are swapped.</p></details>';
    h += '<div class="gr-cuts"><div class="tk-field"><label for="gr-cg">High-growth line: market growth of at least (%) <span class="hint">rule of thumb; the classic BCG chart used 10%, but most SME markets grow slower</span></label><input id="gr-cg" data-cut="g" type="number" min="-50" max="100" step="any" value="' + esc(S.cut.g) + '"></div>' +
      '<div class="tk-field"><label for="gr-cs">Leader line: your size ÷ largest rival of at least <span class="hint">1 = as big as your largest rival</span></label><input id="gr-cs" data-cut="s" type="number" min="0.01" max="20" step="any" value="' + esc(S.cut.s) + '"></div></div>';
    return h + '<div class="ox-res" id="gr-pres">' + portRes() + '</div>';
  }
  function counted(p) { return !!(p.name.trim() && isN(p.rev) && p.rev > 0); }
  function qcell(p) { var k = counted(p) ? quad(p) : ''; return k ? '<span class="gr-q q-' + k + '">' + QUAD[k][0] + '</span>' : '<span class="muted" style="font-size:12.5px">' + (counted(p) ? 'Needs growth and size' : 'Needs a name and revenue') + '</span>'; }
  function portRes() {
    S.prods.forEach(function (p) { var c = document.getElementById('grpq' + p.id); if (c) c.innerHTML = qcell(p); });
    var o = port();
    if (!o.rows.length) return '<p class="tk-empty">Enter a name and revenue (more than $0) for at least one item to see your portfolio.</p>';
    var h = '<div class="ox-kpis"><div class="big"><span>Revenue</span><b>' + kmoney(o.rev) + '</b></div><div><span>Gross profit</span><b>' + (o.revG ? kmoney(o.gp) : '–') + '</b></div><div><span>Gross margin</span><b>' + (o.gm !== null ? pct(o.gm) : '–') + '</b></div><div><span>Items</span><b>' + o.rows.length + '</b></div></div>';
    var cls = o.rows.filter(function (p) { return quad(p); });
    if (cls.length) h += '<div class="gr-mapwrap"><div>' + pchart(o) + '<p class="ox-sum" style="margin-top:6px">Bigger positions are on the right, the reverse of the classic BCG chart; the four boxes mean the same.</p>' + plegend(o) + '</div><div class="gr-qlist">' + ['star', 'cash', 'qm', 'dog'].map(function (k) {
      var it = o.rows.filter(function (p) { return quad(p) === k; });
      return '<div class="gr-qbox"><b><span class="gr-q q-' + k + '">' + QUAD[k][0] + '</span> ' + QUAD[k][1] + '</b><small>' + QUAD[k][2] + '</small>' + (it.length ? '<ul>' + it.map(function (p) { return '<li>' + esc(p.name) + ' · ' + kmoney(p.rev) + '</li>'; }).join('') + '</ul>' : '<small><i>None</i></small>') + '</div>';
    }).join('') + '</div></div>';
    else h += '<p class="tk-empty">Add market growth and your size against the largest rival to place items on the matrix.</p>';
    if (o.revG > 0 && o.gp > 0) {
      var sorted = o.rows.filter(function (p) { return isN(p.gm); }).slice().sort(function (a, b) { return b.rev * b.gm - a.rev * a.gm; });
      h += '<h3 class="ak-h3">Where your profit comes from</h3><div class="gr-gpbars">' + sorted.map(function (p) {
        var gp = p.rev * p.gm / 100, rs = p.rev / o.rev, gs = gp / o.gp;
        return '<div class="tk-bar"><span>' + esc(p.name) + '</span><span class="bt"><i class="bf" style="width:' + Math.max(0, Math.min(100, gs * 100)).toFixed(1) + '%"></i></span><span class="bv">' + pct(gs) + ' <small>of gross profit · ' + pct(rs) + ' of sales</small></span></div>';
      }).join('') + '</div>';
      var t = o.top, ts = t.rev * t.gm / 100 / o.gp, cc = o.q.cash[2] + o.q.star[2];
      h += '<p><b>' + esc(t.name) + '</b> earns ' + pct(ts) + ' of your gross profit.' + (cls.length ? ' Stars and cash generators together earn ' + pct(cc / o.gp) + '.' : '') + (sorted.some(function (p) { return p.gm < 0; }) ? ' <span class="ox-err">At least one item loses money at the gross margin level.</span>' : '') + '</p>';
    } else if (o.revG > 0) h += '<p class="ox-err">Total gross profit is zero or negative; check the gross margins.</p>';
    else h += '<p class="tk-empty">Add gross margin % to see where your profit comes from.</p>';
    return h;
  }
  function pchart(o) {
    var Wd = 520, H = 340, L = 54, Rr = 16, T = 16, B = 46, pw = Wd - L - Rr, ph = H - T - B;
    var lx = function (v) { return Math.log(Math.max(0.1, Math.min(10, v))) / Math.LN10; };
    var X = function (v) { return L + (lx(v) + 1) / 2 * pw; }, Y = function (g) { return T + (30 - Math.max(-10, Math.min(30, g))) / 40 * ph; };
    var cx = X(S.cut.s), cy = Y(S.cut.g), mx = Math.max.apply(null, o.rows.map(function (p) { return p.rev; }));
    var lab = [], items = o.rows.filter(function (p) { return quad(p); });
    var s = '<div class="tk-mapscroll gr-chart"><svg viewBox="0 0 ' + Wd + ' ' + H + '" role="img" aria-label="' + esc('Growth-share matrix: ' + items.map(function (p) { return p.name + ', ' + QUAD[quad(p)][0].toLowerCase() + ', market growth ' + p.growth + '%, size against largest rival ' + p.share; }).join('; ')) + '">';
    s += '<rect x="' + L + '" y="' + T + '" width="' + pw + '" height="' + ph + '" fill="#FCFBF8" stroke="#D9D5CA"/>';
    s += '<line x1="' + cx + '" x2="' + cx + '" y1="' + T + '" y2="' + (T + ph) + '" stroke="#5A6475" stroke-dasharray="4 4"/><line x1="' + L + '" x2="' + (L + pw) + '" y1="' + cy + '" y2="' + cy + '" stroke="#5A6475" stroke-dasharray="4 4"/>';
    [['Question marks', L + 6, T + 14, 'start'], ['Stars', L + pw - 6, T + 14, 'end'], ['Dogs', L + 6, T + ph - 8, 'start'], ['Cash generators', L + pw - 6, T + ph - 8, 'end']].forEach(function (q) { s += '<text x="' + q[1] + '" y="' + q[2] + '" font-size="12" font-weight="700" fill="#3F4A5C" text-anchor="' + q[3] + '">' + q[0] + '</text>'; });
    [0.1, 0.5, 1, 2, 10].forEach(function (v) { s += '<text x="' + X(v) + '" y="' + (T + ph + 15) + '" font-size="11" fill="#3F4A5C" text-anchor="middle">' + v + '×</text>'; });
    [-10, 0, 10, 20, 30].forEach(function (v) { s += '<text x="' + (L - 6) + '" y="' + (Y(v) + 4) + '" font-size="11" fill="#3F4A5C" text-anchor="end">' + v + '%</text>'; });
    s += '<text x="' + (L + pw / 2) + '" y="' + (H - 8) + '" font-size="11.5" fill="#3F4A5C" text-anchor="middle">Your size ÷ largest rival (bigger to the right)</text>';
    s += '<text transform="translate(13 ' + (T + ph / 2) + ') rotate(-90)" font-size="11.5" fill="#3F4A5C" text-anchor="middle">Market growth a year</text>';
    items.slice().sort(function (a, b) { return b.rev - a.rev; }).forEach(function (p) {
      var r = 6 + 20 * Math.sqrt(p.rev / mx), x = X(p.share), y = Y(p.growth), n = o.rows.indexOf(p) + 1;
      s += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r.toFixed(1) + '" fill="' + QUAD[quad(p)][3] + '" fill-opacity=".78" stroke="#fff" stroke-width="1.5"/>';
      lab.push('<text x="' + (x + r + 3).toFixed(1) + '" y="' + (y + 4).toFixed(1) + '" font-size="12" font-weight="700" fill="#0B2A5A">' + n + '</text>');
    });
    return s + lab.join('') + '</svg></div>';
  }
  function plegend(o) { return '<ol class="tk-maplist">' + o.rows.map(function (p) { return '<li>' + esc(p.name) + '</li>'; }).join('') + '</ol>'; }

  function vOpts() {
    var h = '<h2>Growth options: the Ansoff matrix</h2><p class="muted">List the ways you could grow in the four boxes, from lowest to highest risk. Score each one for attractiveness (size, margin, fit) and feasibility (investment, capability, risk). Feasibility is weighted for risk: options further from what you do today are harder than they look. Use the ideas to get started. Not sure which customers to go after or what they will pay? Work it out with the <a href="market-customer-toolkit">Market &amp; Customer Toolkit</a>.</p>';
    h += '<div class="gr-ansoff">';
    BOXK.forEach(function (k) {
      var list = S.opts.filter(function (o) { return o.box === k; });
      h += '<section class="gr-box b-' + k + '" data-box="' + k + '"><h3>' + BOX[k][0] + ' <span class="gr-risk">' + BOX[k][2] + ' · feasibility × ' + BOX[k][3].toFixed(2) + '</span></h3><p class="sub">' + BOX[k][1] + '.</p>';
      list.forEach(function (o) {
        var n = S.opts.indexOf(o) + 1;
        h += '<div class="gr-opt" data-c="' + o.id + '"><div class="gr-oh"><div class="tk-field" style="flex:1"><label for="gron' + o.id + '">Option ' + n + '</label><textarea id="gron' + o.id + '" data-o="name" maxlength="120" rows="2" placeholder="Describe the growth option">' + esc(o.name) + '</textarea></div><button type="button" class="tk-x" data-act="odel" aria-label="Remove option ' + n + '">×</button></div><div class="gr-sc">';
        OSC.forEach(function (c) { h += '<div class="tk-field"><label for="gro' + c[0] + o.id + '">' + c[1] + '</label>' + scoreSel('gro' + c[0] + o.id, 'data-o="' + c[0] + '"', c[3], o[c[0]], c[1] + ', option ' + n).replace(' aria-label="' + esc(c[1] + ', option ' + n) + '"', '') + '</div>'; });
        h += '</div><div class="gr-of"><div class="tk-field"><label for="gror' + o.id + '">Extra yearly revenue by your target year ($) <span class="hint">rough; optional</span></label><input id="gror' + o.id + '" data-o="rev3" type="number" min="0" step="any" inputmode="decimal" value="' + esc(o.rev3) + '"></div><p class="gr-os" id="gros' + o.id + '">' + osHtml(o) + '</p></div></div>';
      });
      if (S.opts.length < MAXO) {
        h += '<div class="tk-chips" aria-label="Ideas for ' + BOX[k][0].toLowerCase() + '">' + IDEAS[k].filter(function (t) { return !S.opts.some(function (o) { return o.name === t; }); }).map(function (t) { return '<button type="button" data-idea="' + esc(t) + '" data-bx="' + k + '">+ ' + esc(t) + '</button>'; }).join('') + '</div>' +
          '<button type="button" class="ox-addbtn sm" id="gr-oadd-' + k + '" data-act="oadd" data-bx="' + k + '" style="margin-top:10px">+ Add your own</button>';
      }
      h += '</section>';
    });
    h += '</div>' + (S.opts.length >= MAXO ? '<p class="tk-limit">You have ' + MAXO + ' options, the most this toolkit holds. Remove one to add another.</p>' : '');
    return h + '<div class="ox-res" id="gr-ores">' + optRes() + '</div>';
  }
  function osHtml(o) { var r = optScore(o); return r ? 'Attractiveness <b>' + r.a + '</b> · feasibility <b>' + r.f + '</b> · score <b>' + r.s + '</b> of 100' : (o.name.trim() ? 'Score all six to rank this option.' : 'Name the option and score all six.'); }
  function optRes() {
    S.opts.forEach(function (o) { var e = document.getElementById('gros' + o.id); if (e) e.innerHTML = osHtml(o); });
    var r = ranked();
    if (!r.length) return '<p class="tk-empty">Name and fully score at least one option to see the ranking.</p>';
    return '<h3 class="ak-h3" style="margin-top:4px">Your options, ranked</h3><div class="gr-mapwrap"><div>' + ochart(r) + '<ul class="ox-key">' + BOXK.map(function (k) { return '<li><i style="background:' + BOX[k][4] + '"></i>' + BOX[k][0] + '</li>'; }).join('') + '</ul></div>' +
      '<div><p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><thead><tr><th scope="col">#</th><th scope="col">Option</th><th scope="col">Score</th><th scope="col">Where</th></tr></thead><tbody>' +
      r.map(function (x, i) { return '<tr><td>' + (i + 1) + '</td><th scope="row">' + esc(x.o.name) + '<small class="gr-sm">' + BOX[x.o.box][0] + ' · attractiveness ' + x.a + ', feasibility ' + x.f + '</small></th><td><b>' + x.s + '</b></td><td>' + oquad(x) + '</td></tr>'; }).join('') + '</tbody></table></div>' +
      '<p class="ox-sum">Score = average of attractiveness and risk-weighted feasibility, each out of 100. The weights are rules of thumb.</p></div></div>';
  }
  function ochart(r) {
    var Wd = 420, H = 340, L = 44, Rr = 12, T = 14, B = 42, pw = Wd - L - Rr, ph = H - T - B;
    var X = function (v) { return L + v / 100 * pw; }, Y = function (v) { return T + (100 - v) / 100 * ph; };
    var s = '<div class="tk-mapscroll gr-chart"><svg viewBox="0 0 ' + Wd + ' ' + H + '" role="img" aria-label="' + esc('Growth options by feasibility and attractiveness: ' + r.map(function (x, i) { return (i + 1) + ' ' + x.o.name + ', feasibility ' + x.f + ', attractiveness ' + x.a + ', ' + oquad(x); }).join('; ')) + '">';
    s += '<rect x="' + X(50) + '" y="' + T + '" width="' + (pw / 2) + '" height="' + (ph / 2) + '" fill="#EEF7E2"/><rect x="' + L + '" y="' + T + '" width="' + pw + '" height="' + ph + '" fill="none" stroke="#D9D5CA"/>';
    s += '<line x1="' + X(50) + '" x2="' + X(50) + '" y1="' + T + '" y2="' + (T + ph) + '" stroke="#5A6475" stroke-dasharray="4 4"/><line x1="' + L + '" x2="' + (L + pw) + '" y1="' + Y(50) + '" y2="' + Y(50) + '" stroke="#5A6475" stroke-dasharray="4 4"/>';
    [['Build up to it', L + 6, T + 14, 'start'], ['Go first', L + pw - 6, T + 14, 'end'], ['Park it', L + 6, T + ph - 8, 'start'], ['Easy add-on', L + pw - 6, T + ph - 8, 'end']].forEach(function (q) { s += '<text x="' + q[1] + '" y="' + q[2] + '" font-size="12" font-weight="700" fill="#3F4A5C" text-anchor="' + q[3] + '">' + q[0] + '</text>'; });
    [0, 50, 100].forEach(function (v) { s += '<text x="' + X(v) + '" y="' + (T + ph + 15) + '" font-size="11" fill="#3F4A5C" text-anchor="middle">' + v + '</text><text x="' + (L - 6) + '" y="' + (Y(v) + 4) + '" font-size="11" fill="#3F4A5C" text-anchor="end">' + v + '</text>'; });
    s += '<text x="' + (L + pw / 2) + '" y="' + (H - 6) + '" font-size="11.5" fill="#3F4A5C" text-anchor="middle">Feasibility, risk-weighted (easier to the right)</text><text transform="translate(12 ' + (T + ph / 2) + ') rotate(-90)" font-size="11.5" fill="#3F4A5C" text-anchor="middle">Attractiveness</text>';
    var used = {};
    r.forEach(function (x, i) {
      var k = x.f + '|' + x.a, off = (used[k] = (used[k] || 0) + 1) - 1, px = X(x.f) + off * 9, py = Y(x.a);
      s += '<circle cx="' + px.toFixed(1) + '" cy="' + py.toFixed(1) + '" r="8" fill="' + BOX[x.o.box][4] + '" stroke="#fff" stroke-width="1.5"/><text x="' + px.toFixed(1) + '" y="' + (py + 4).toFixed(1) + '" font-size="10.5" font-weight="700" fill="#fff" text-anchor="middle">' + (i + 1) + '</text>';
    });
    return s + '</svg></div>';
  }

  function vMkts() {
    var h = '<h2>Export markets: where to sell outside Canada</h2><p class="muted">Pick up to ' + MAXK + ' candidate markets and score them. Attractiveness is demand and competition; ease is whether a trade agreement with Canada is in force, distance and time zone, language, rules and tariff risk. The ease scores start with our general guesses; change them for your product. Skip this step if exporting is not on your list. <a href="post/us-tariffs-2026-what-canadian-smes-need-to-know">US tariffs in 2026: what CUSMA still protects</a>.</p>';
    var chosen = {}; S.mkts.forEach(function (m) { chosen[m.key] = 1; });
    h += '<div class="tk-chips gr-mchips" aria-label="Add a market">' + MK.map(function (p) { return chosen[p[0]] ? '' : '<button type="button" data-mk="' + p[0] + '"' + (S.mkts.length >= MAXK ? ' disabled' : '') + '>+ ' + esc(p[1]) + '</button>'; }).join('') + (S.mkts.length < MAXK ? '<button type="button" id="gr-madd" data-act="madd">+ Another market</button>' : '') + '</div>';
    if (S.mkts.length >= MAXK) h += '<p class="tk-limit">You have ' + MAXK + ' markets, the most this toolkit holds. Remove one to add another.</p>';
    if (!S.mkts.length) h += '<p class="tk-empty">No markets yet. Add one above.</p>';
    else {
      h += '<p class="tk-swipe">Wide table: swipe sideways inside it to see all columns.</p><div class="ox-wwrap"><table class="ox-wt gr-mt"><thead><tr><th scope="col">Market</th><th scope="col">Trade agreement in force with Canada</th>' + MKC.map(function (c) { return '<th scope="col">' + c[1] + '</th>'; }).join('') + '<th scope="col">Score</th><th scope="col"><span class="visually-hidden">Remove</span></th></tr></thead><tbody>';
      S.mkts.forEach(function (m, i) {
        var n = i + 1, p = mk(m.key), nm = mname(m) || 'market ' + n;
        h += '<tr data-c="' + m.id + '"><th scope="row">' + (p ? '<b>' + esc(p[1]) + '</b>' : '<label class="visually-hidden" for="grmn' + m.id + '">Name of market ' + n + '</label><input id="grmn' + m.id + '" data-m="name" maxlength="60" value="' + esc(m.name) + '" placeholder="Country or region">') + '</th>' +
          '<td>' + (p ? esc(p[2]) : '<label class="visually-hidden" for="grmf' + m.id + '">Trade agreement in force for market ' + n + '</label><select id="grmf' + m.id + '" data-m="fta">' + opts([['y', 'Yes'], ['n', 'No']], m.fta, '–') + '</select>') + '</td>';
        MKC.forEach(function (c) { h += '<td>' + scoreSel('grm' + c[0] + m.id, 'data-m="' + c[0] + '"', c[3], m[c[0]], c[1] + ', ' + nm, p && c[2] === 'e') + '</td>'; });
        h += '<td class="num" id="grms' + m.id + '">' + msHtml(m) + '</td><td><button type="button" class="tk-x" data-act="mdel" aria-label="' + esc('Remove ' + nm) + '">×</button></td></tr>';
      });
      h += '</tbody></table></div><p class="muted" style="font-size:13px;margin-top:8px">Agreements checked in December 2026 against the Trade Commissioner Service list. An agreement helps only if your product meets its rules of origin; check yours before you quote a price. CETA has been provisionally applied since 2017. As of December 2026, some US tariffs (for example on steel, aluminum and copper) apply to Canadian goods even when they meet CUSMA rules, and US tariffs have changed often, so tariff risk for the United States starts at "High"; check the current rules for your product.</p>';
    }
    return h + '<div class="ox-res" id="gr-mres">' + mktRes() + '</div>';
  }
  function msHtml(m) { var r = mktScore(m); return r ? r.s + '<small>attract. ' + r.a + ' · ease ' + r.e + '</small>' : '<small>Score demand and competition</small>'; }
  function startLinks(r) {
    var keys = ['tcs', 'mytcs', 'cx', 'edc'];
    if (r.some(function (x) { return x.m.key === 'US'; })) keys.push('edcus');
    if (r.some(function (x) { return x.m.key === 'UK'; })) keys.push('uk');
    keys.push('fta', 'edcc');
    return keys;
  }
  function mktRes() {
    S.mkts.forEach(function (m) { var e = document.getElementById('grms' + m.id); if (e) e.innerHTML = msHtml(m); });
    var r = mranked();
    if (!r.length) return S.mkts.length ? '<p class="tk-empty">Score demand and competition (and the agreement for markets you typed in) to rank your markets.</p>' : '';
    return '<h3 class="ak-h3" style="margin-top:4px">Your markets, ranked</h3><div class="gr-mapwrap"><div class="gr-mbars">' + r.map(function (x, i) {
      return '<div class="tk-bar"><span>' + (i + 1) + '. ' + esc(mname(x.m)) + '</span><span class="bt"><i class="bf b-us" style="width:' + x.s + '%"></i></span><span class="bv">' + x.s + ' <small>attractiveness ' + x.a + ' · ease ' + x.e + '</small></span></div>';
    }).join('') + '<p class="ox-sum">Score = average of attractiveness and ease, each out of 100. Start with one market; a second only once the first is working.</p></div>' +
      '<div class="tk-picks"><h3>How to start in ' + esc(the(mname(r[0].m))) + '</h3><ol>' + startLinks(r).map(function (k) { return '<li><a href="' + LINKS[k][1] + '" target="_blank" rel="noopener">' + esc(LINKS[k][0]) + '</a></li>'; }).join('') + '</ol><p style="font-size:13px;margin-top:8px">The Trade Commissioner Service and EDC are free federal services for Canadian exporters. See also <a href="funding">Funding Match</a> for export funding.</p></div></div>';
  }

  function vMbp() {
    var r = ranked(), o = mbpOpt();
    var h = '<h2>Make, buy or partner</h2><p class="muted">For your chosen growth option, answer six questions and say how much each one matters. The answers point to building it yourselves, buying or acquiring, or partnering or licensing. Rules of thumb, not a substitute for advice on a deal.</p>';
    if (!r.length) return h + '<p class="tk-empty">Name and score at least one growth option in step 3 first.</p>';
    h += '<div class="tk-grid2"><div class="tk-field"><label for="gr-mopt">Growth option to decide on <span class="hint">blank = your top-ranked option</span></label><select id="gr-mopt">' + '<option value="">Top-ranked: ' + esc(r[0].o.name) + '</option>' + r.map(function (x) { return '<option value="' + x.o.id + '"' + (S.mbp.opt === x.o.id ? ' selected' : '') + '>' + esc(x.o.name) + '</option>'; }).join('') + '</select></div><div></div></div>';
    h += '<div class="gr-mbf">';
    MBF.forEach(function (f) {
      h += '<div class="gr-mq"><b>' + f[1] + '</b><p>' + f[2] + '</p><div class="gr-mqr"><div class="tk-field"><label for="gra' + f[0] + '">Answer</label><select id="gra' + f[0] + '" data-mbpa="' + f[0] + '">' + opts(f[3].map(function (a, i) { return [i, a[0]]; }), S.mbp.a[f[0]], 'Choose…') + '</select></div>' +
        '<div class="tk-field"><label for="grw' + f[0] + '">How much it matters</label><select id="grw' + f[0] + '" data-mbpw="' + f[0] + '">' + opts([[1, 'Low'], [2, 'Medium'], [3, 'High']], S.mbp.w[f[0]]) + '</select></div></div></div>';
    });
    h += '</div>';
    return h + '<div class="ox-res" id="gr-bres">' + mbpRes() + '</div>';
  }
  function mbpRes() {
    var m = mbp(), o = mbpOpt();
    if (!m.ok) return '<p class="tk-empty">Answer at least three questions to see a recommendation (' + m.n + ' of 6 so far).</p>';
    var h = '<div class="gr-routes">' + ROUTES.map(function (rt, i) { return '<div class="tk-bar"><span>' + rt[1] + '</span><span class="bt"><i class="bf' + (i === m.w && !m.tie ? ' b-us' : '') + '" style="width:' + m.p[i] + '%"></i></span><span class="bv">' + m.p[i] + '%</span></div>'; }).join('') + '</div>';
    h += '<div class="gr-rec"><p class="lb">Recommendation' + (o ? ' for “' + esc(o.name) + '”' : '') + '</p><p class="rt">' + rname(m) + (m.close && !m.tie ? ' <span class="gr-close">close call</span>' : '') + '</p><p>' + (m.tie ? NOWIN_D : ROUTES[m.w][2]) + '</p>' +
      (m.why.length ? '<p style="margin-top:6px"><b>Why:</b></p><ul>' + m.why.map(function (x) { return '<li>' + x.f[1] + ': ' + esc(x.f[3][x.a][0].toLowerCase()) + ' (' + WN[x.w].toLowerCase() + ' importance)</li>'; }).join('') + '</ul>' : '') +
      (!m.tie && !m.why.length ? '<p class="muted" style="font-size:13.5px">No single answer points strongly to this route; it wins on small margins.</p>' : '') +
      (m.close && !m.tie ? '<p class="muted" style="font-size:13.5px">The top two routes are within 10 points. Talk it through with your team, and consider a small partnership first to test demand.</p>' : '') + '</div>';
    return h + (m.n < 6 ? '<p class="muted" style="font-size:13px">Based on ' + m.n + ' of 6 answers.</p>' : '');
  }

  function vPlan() {
    if (!hasReport()) return '<h2>Growth plan</h2><p class="tk-empty">Add your portfolio in step 2, score a growth option in step 3, or score an export market in step 4 first.</p>';
    var h = '<h2>Your growth plan</h2><p class="muted">Add your first three moves and the numbers you will watch. Everything else comes from the earlier steps; go back to change it. It is saved in this browser.</p>';
    h += '<h3 class="ak-h3">Your first three moves</h3>';
    S.moves.forEach(function (mv, i) {
      h += '<div class="fh-act"><div class="tk-field"><label for="grv' + i + '">Move ' + (i + 1) + '</label><input id="grv' + i + '" data-mv="text" data-i="' + i + '" maxlength="160" value="' + esc(mv.text) + '" placeholder="' + esc(['e.g. Hire a second sales rep for the Fraser Valley', 'e.g. Shortlist two licensing partners and ask for terms', 'e.g. Register with the Trade Commissioner Service'][i]) + '"></div>' +
        '<div class="tk-field"><label for="grvo' + i + '">Owner</label><input id="grvo' + i + '" data-mv="owner" data-i="' + i + '" maxlength="80" value="' + esc(mv.owner) + '"></div>' +
        '<div class="tk-field"><label for="grvd' + i + '">Due</label><input id="grvd' + i + '" data-mv="due" data-i="' + i + '" maxlength="40" value="' + esc(mv.due) + '"></div><span></span></div>';
    });
    h += '<h3 class="ak-h3">KPIs to watch</h3><div class="gr-kpis">' + KPIS.map(function (k) { var on = !!S.kpis[k[0]]; return '<label class="ak-case' + (on ? ' on' : '') + '"><input type="checkbox" id="grk' + k[0] + '" data-kpi="' + k[0] + '"' + (on ? ' checked' : '') + '><span><b>' + esc(k[1]) + '</b></span></label>'; }).join('') + '</div>' +
      '<div class="tk-field" style="margin-top:10px;max-width:560px"><label for="gr-kown">Your own KPI <span class="hint">optional</span></label><input id="gr-kown" maxlength="120" value="' + esc(S.kpiOwn) + '"></div>';
    h += '<a class="ak-link" href="investment-business-case-toolkit" style="margin-top:18px"><b>Test the business case for your chosen option</b><span>NPV, IRR, payback and best and worst cases for "' + esc((mbpOpt() || { name: 'your top option' }).name) + '" before you commit money, with the Investment Business Case Toolkit.</span><em>Open the Investment Business Case Toolkit →</em></a>';
    return h + '<div id="gr-sheet" style="margin-top:26px">' + sheet() + '</div>';
  }
  function kpiList() { var a = KPIS.filter(function (k) { return S.kpis[k[0]]; }).map(function (k) { return k[1]; }); if (S.kpiOwn.trim()) a.push(S.kpiOwn.trim()); return a; }
  function movesList() { return S.moves.filter(function (m) { return m.text.trim(); }); }
  function sheet() {
    var b = S.biz, g = goal(), p = port(), r = ranked(), mr = mranked(), m = mbp(), o = mbpOpt(), mv = movesList(), kp = kpiList();
    var h = '<div class="tk-sop"><div class="sop-head"><div><div class="ttl">Growth Plan</div><div class="co">' + esc(b.name || 'Your business') + (b.industry ? ' · ' + esc(b.industry) : '') + ' · ' + new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long' }) + '</div></div><img src="assets/img/chmltech-logo.png" alt="Chmltech"></div>';
    h += '<div class="sop-goal"><div class="lb">Growth goal</div><p>' + (isN(g.cagr) ? esc(kmoney(g.now) + ' to ' + kmoney(b.target) + ' by the end of ' + b.tyear + ': ' + pct(g.cagr) + ' a year') : 'Not set yet') + '</p>' +
      (isN(g.cagr) && g.gap > 0 && g.n3 && g.top3 > 0 ? '<p class="gr-gap">Your top ' + g.n3 + ' option' + (g.n3 > 1 ? 's' : '') + ' could add ' + kmoney(g.top3) + ' a year: ' + Math.round(g.cover * 100) + '% of the ' + kmoney(g.gap) + ' gap.</p>' : '') + '</div><div class="ox-pb">';
    h += '<div class="sop-sec"><h3>Portfolio</h3>' + (p.rows.length ? '<p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><thead><tr><th scope="col"></th><th scope="col">Items</th><th scope="col">Sales</th><th scope="col">Gross profit</th></tr></thead><tbody>' +
      ['star', 'cash', 'qm', 'dog'].map(function (k) { var q = p.q[k]; return '<tr><th scope="row">' + QPL[k] + '</th><td>' + q[0] + '</td><td>' + (p.rev ? pct(q[1] / p.rev) : '–') + '</td><td>' + (p.gp > 0 ? pct(q[2] / p.gp) : '–') + '</td></tr>'; }).join('') + '</tbody></table></div><p class="ox-sum">' + kmoney(p.rev) + ' of sales' + (p.gm !== null ? ' at ' + pct(p.gm) + ' gross margin' : '') + (p.top && p.gp > 0 ? '. Largest profit source: ' + esc(p.top.name) + '.' : '.') + '</p>' : '<p class="tk-empty">Not used.</p>') + '</div>';
    h += '<div class="sop-sec"><h3>Top growth options</h3>' + (r.length ? '<p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><thead><tr><th scope="col">Option</th><th scope="col">Box</th><th scope="col">Score</th></tr></thead><tbody>' + r.slice(0, 5).map(function (x, i) { return '<tr><th scope="row">' + (i + 1) + '. ' + esc(x.o.name) + '</th><td>' + BOX[x.o.box][0] + '</td><td>' + x.s + '</td></tr>'; }).join('') + '</tbody></table></div>' : '<p class="tk-empty">Not used.</p>') + '</div>';
    h += '<div class="sop-sec"><h3>Chosen path</h3>' + (o ? '<p><b>' + esc(o.name) + '</b><br><span class="muted">' + BOX[o.box][0] + '</span></p>' + (m.ok ? '<p>Route: <b>' + rname(m) + '</b>' + (m.close && !m.tie ? ' (close call)' : '') + (m.why.length ? '. Because of ' + m.why.map(function (x) { return x.f[1].toLowerCase(); }).join(', ') + '.' : '.') + '</p>' : '<p class="tk-empty">Make, buy or partner not answered.</p>') : '<p class="tk-empty">No scored growth option yet.</p>') + '</div>';
    h += '<div class="sop-sec"><h3>Target markets</h3>' + (mr.length ? '<p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><thead><tr><th scope="col">Market</th><th scope="col">Agreement</th><th scope="col">Score</th></tr></thead><tbody>' + mr.slice(0, 3).map(function (x, i) { return '<tr><th scope="row">' + (i + 1) + '. ' + esc(mname(x.m)) + '</th><td>' + esc(magr(x.m)) + '</td><td>' + x.s + '</td></tr>'; }).join('') + '</tbody></table></div>' : '<p class="tk-empty">Not used.</p>') + '</div>';
    h += '<div class="sop-sec ox-span"><h3>First three moves</h3>' + (mv.length ? '<p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><thead><tr><th scope="col">Move</th><th scope="col">Owner</th><th scope="col">Due</th></tr></thead><tbody>' + mv.map(function (x) { return '<tr><th scope="row">' + esc(x.text) + '</th><td>' + esc(x.owner || 'to be set') + '</td><td>' + esc(x.due || 'to be set') + '</td></tr>'; }).join('') + '</tbody></table></div>' : '<p class="tk-empty">Add your first moves above.</p>') + '</div>';
    h += '<div class="sop-sec ox-span"><h3>KPIs to watch</h3>' + (kp.length ? '<ul class="gr-kl">' + kp.map(function (k) { return '<li>' + esc(k) + '</li>'; }).join('') + '</ul>' : '<p class="tk-empty">Pick them above.</p>') + '</div>';
    h += '<div class="sop-sec ox-span"><h3>The next 90 days</h3><ol class="ox-90">' + next90(o, m, mr).map(function (x) { return '<li><b>' + x[0] + ':</b> ' + esc(x[1]) + '</li>'; }).join('') + '</ol></div>';
    return h + '</div><div class="sop-foot"><span>Made with the Chmltech Corporate Strategy &amp; Growth Toolkit · chmltech.com/corporate-strategy-growth-toolkit</span><span>Review at day 90</span></div></div>';
  }
  function next90(o, m, mr) {
    var a = [];
    a.push(['Days 1–30', 'Start the first three moves' + (o ? ' and test demand for "' + o.name + '" with five to ten real customers before committing money' : '') + '.']);
    a.push(['Days 31–60', (m && m.ok && !m.tie ? (m.w === 0 ? 'Plan the people, equipment and cash to build it in-house, in stages.' : m.w === 1 ? 'Draw up a shortlist of businesses or product lines to buy, and get advice on valuation before any offer.' : 'Shortlist two or three partners, ask for references and agree terms for a trial.') : 'Decide whether to build, buy or partner.') + (mr.length ? ' Book a call with a trade commissioner about ' + the(mname(mr[0].m)) + '.' : '')]);
    a.push(['Days 61–90', 'Check the KPIs against the goal, re-score your options with what you learned, and decide go, adjust or stop.']);
    return a;
  }

  /* ---------- Events ---------- */
  function go(n) {
    S.done[S.step] = true; S.step = Math.max(0, Math.min(STEPS.length - 1, n)); render();
    var top = document.getElementById('toolkit'); if (top && top.scrollIntoView) top.scrollIntoView({ behavior: 'smooth', block: 'start' });
    var h = $('#gr-pane h2'); if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
    announce('Step ' + (S.step + 1) + ' of ' + STEPS.length + ': ' + STEPS[S.step]);
  }
  function rowKey(el) { var r = el.closest('[data-c]'); return r ? r.getAttribute('data-c') : null; }
  function byId(list, id) { for (var i = 0; i < list.length; i++) if (list[i].id === id) return list[i]; return null; }
  function hasData() { return !!(S.biz.name || isN(S.biz.rev) || S.prods.some(function (p) { return p.name || isN(p.rev); }) || S.opts.length || S.mkts.length || movesList().length); }
  var armT = {};
  function arm(btn, label, armed) {
    if (btn.getAttribute('data-sure') === '1') { clearTimeout(armT[btn.id]); btn.textContent = label; btn.removeAttribute('data-sure'); return true; }
    btn.textContent = armed; btn.setAttribute('data-sure', '1');
    armT[btn.id] = setTimeout(function () { btn.textContent = label; btn.removeAttribute('data-sure'); }, 4000);
    return false;
  }
  function focusId(id) { var e = document.getElementById(id); if (e) e.focus(); }
  root.addEventListener('click', function (e) {
    var t = e.target.closest('button'); if (!t || !root.contains(t)) return;
    var a = t.getAttribute('data-act'), k = rowKey(t);
    if (t.hasAttribute('data-go')) return go(+t.getAttribute('data-go'));
    if (t.id === 'gr-next') return go(S.step + 1);
    if (t.id === 'gr-back') return go(S.step - 1);
    if (t.id === 'gr-example') { if (!hasData() || arm(t, 'Try it with an example', 'Click again to replace your answers')) { S = example(); render(); announce('Example loaded'); } return; }
    if (t.id === 'gr-reset') { if (arm(t, 'Start over', 'Click again to clear everything')) { S = blank(); render(); announce('All answers cleared'); } return; }
    if (a === 'padd' && S.prods.length < MAXP) { var np = newProd(); S.prods.push(np); render(); focusId('grpn' + np.id); announce('Row added'); return; }
    if (a === 'pdel' && k) { S.prods = S.prods.filter(function (p) { return p.id !== k; }); if (!S.prods.length) S.prods = [newProd()]; render(); focusId(S.prods.length < MAXP ? 'gr-padd' : 'grpn' + S.prods[0].id); announce('Row removed'); return; }
    if (t.hasAttribute('data-idea') && S.opts.length < MAXO) { var bx = t.getAttribute('data-bx'); if (BOXK.indexOf(bx) < 0) return; var no = newOpt(bx, t.getAttribute('data-idea').slice(0, 120)); S.opts.push(no); render(); focusId('grosize' + no.id); announce('Option added to ' + BOX[bx][0] + '. Score it next.'); return; }
    if (a === 'oadd' && S.opts.length < MAXO) { var bx2 = t.getAttribute('data-bx'); if (BOXK.indexOf(bx2) < 0) return; var no2 = newOpt(bx2, ''); S.opts.push(no2); render(); focusId('gron' + no2.id); announce('Option added to ' + BOX[bx2][0]); return; }
    if (a === 'odel' && k) { var od = byId(S.opts, k); S.opts = S.opts.filter(function (o) { return o.id !== k; }); if (S.mbp.opt === k) S.mbp.opt = ''; render(); if (od) focusId(S.opts.length < MAXO ? 'gr-oadd-' + od.box : 'gr-next'); announce('Option removed'); return; }
    if (t.hasAttribute('data-mk') && S.mkts.length < MAXK) { var key = t.getAttribute('data-mk'); if (!mk(key) || S.mkts.some(function (m) { return m.key === key; })) return; var nm = newMkt(key); S.mkts.push(nm); render(); focusId('grmdem' + nm.id); announce(mk(key)[1] + ' added. Score demand and competition.'); return; }
    if (a === 'madd' && S.mkts.length < MAXK) { var nm2 = newMkt('own'); S.mkts.push(nm2); render(); focusId('grmn' + nm2.id); announce('Market added'); return; }
    if (a === 'mdel' && k) { S.mkts = S.mkts.filter(function (m) { return m.id !== k; }); render(); focusId(S.mkts.length < MAXK ? 'gr-madd' : 'gr-next'); announce('Market removed'); return; }
  });
  function bad(t, keep, msg) { t.value = keep; announce(msg); }
  function refreshSheet() { var s = document.getElementById('gr-sheet'); if (s) s.innerHTML = sheet(); }
  root.addEventListener('change', function (e) {
    var t = e.target, k = rowKey(t);
    if (t.validity && t.validity.badInput) {
      var prev = t.hasAttribute('data-g') ? S.biz[t.getAttribute('data-g')] : t.hasAttribute('data-cut') ? S.cut[t.getAttribute('data-cut')] : t.hasAttribute('data-p') && k && byId(S.prods, k) ? byId(S.prods, k)[t.getAttribute('data-p')] : t.hasAttribute('data-o') && k && byId(S.opts, k) ? byId(S.opts, k)[t.getAttribute('data-o')] : '';
      bad(t, prev, 'Enter digits only, for example 1200000, with no commas or $ sign.'); return;
    }
    if (t.hasAttribute('data-b')) { var bf = t.getAttribute('data-b'); if (bf === 'name') S.biz.name = t.value.replace(/[\r\n\t]+/g, ' ').slice(0, 120); else if (bf === 'industry') S.biz.industry = INDS.indexOf(t.value) > -1 ? t.value : ''; else if (bf === 'size') S.biz.size = SIZES.indexOf(t.value) > -1 ? t.value : ''; save(); return; }
    if (t.hasAttribute('data-g')) {
      var gf = t.getAttribute('data-g'), gv = gf === 'tyear' ? sc(t.value === '' ? '' : Number(t.value), 2000, 2100) : num(t.value, 0, MAXM);
      if (t.value !== '' && gv === '') { bad(t, S.biz[gf], gf === 'tyear' ? 'Enter a year from 2000 to 2100.' : 'Enter an amount from 0 to 10 billion dollars, digits only; kept the previous value.'); return; }
      S.biz[gf] = gv; save(); var gr = document.getElementById('gr-gres'); if (gr) gr.innerHTML = goalHtml(); var g = goal(); if (isN(g.cagr)) announce('Growth needed: ' + pct(g.cagr) + ' a year'); return;
    }
    if (t.hasAttribute('data-cut')) {
      var cf = t.getAttribute('data-cut'), cv = cf === 'g' ? num(t.value, -50, 100) : num(t.value, 0.01, 20);
      if (cv === '') { bad(t, S.cut[cf], cf === 'g' ? 'Enter a growth rate from −50 to 100%.' : 'Enter a number from 0.01 to 20.'); return; }
      S.cut[cf] = cv; save(); var pr0 = document.getElementById('gr-pres'); if (pr0) pr0.innerHTML = portRes(); return;
    }
    if (t.hasAttribute('data-p') && k) {
      var p = byId(S.prods, k), pf = t.getAttribute('data-p'); if (!p || !(pf === 'name' || has(PLIM, pf))) return;
      if (pf === 'name') p.name = t.value.replace(/[\r\n\t]+/g, ' ').slice(0, 80);
      else { var pv = num(t.value, PLIM[pf][0], PLIM[pf][1]); if (t.value !== '' && pv === '') { bad(t, p[pf], { rev: 'Revenue must be from 0 to 10 billion dollars, digits only.', gm: 'Gross margin must be from −100 to 100%.', growth: 'Market growth must be from −50 to 100% a year.', share: 'Enter your size ÷ largest rival from 0.01 to 20, for example 0.5.' }[pf]); return; } p[pf] = pv; }
      save(); var pr = document.getElementById('gr-pres'); if (pr) pr.innerHTML = portRes();
      if (pf === 'growth' || pf === 'share') { var q = counted(p) ? quad(p) : ''; if (q) announce((p.name || 'Item') + ': ' + QUAD[q][0]); }
      return;
    }
    if (t.hasAttribute('data-o') && k) {
      var o = byId(S.opts, k), of = t.getAttribute('data-o'); if (!o) return;
      if (of === 'name') o.name = t.value.replace(/[\r\n\t]+/g, ' ').slice(0, 120);
      else if (of === 'rev3') { var rv = num(t.value, 0, MAXM); if (t.value !== '' && rv === '') { bad(t, o.rev3, 'Enter an amount from 0 to 10 billion dollars, digits only.'); return; } o.rev3 = rv; }
      else if (OSC.some(function (c) { return c[0] === of; })) o[of] = sc(t.value === '' ? '' : Number(t.value));
      else return;
      save(); var or = document.getElementById('gr-ores'); if (or) or.innerHTML = optRes();
      var sc0 = optScore(o); if (sc0 && of !== 'name' && of !== 'rev3') announce('Score ' + sc0.s + ' of 100'); return;
    }
    if (t.hasAttribute('data-m') && k) {
      var m = byId(S.mkts, k), mf = t.getAttribute('data-m'); if (!m) return;
      if (mf === 'name' && m.key === 'own') m.name = t.value.replace(/[\r\n\t]+/g, ' ').slice(0, 60);
      else if (mf === 'fta' && m.key === 'own') m.fta = t.value === 'y' || t.value === 'n' ? t.value : '';
      else if (MKC.some(function (c) { return c[0] === mf; })) { m[mf] = sc(t.value === '' ? '' : Number(t.value)); if (m[mf] === '' && m.key !== 'own' && mkDef(m.key, mf) !== '') { m[mf] = mkDef(m.key, mf); t.value = String(m[mf]); } }
      else return;
      save(); var mr = document.getElementById('gr-mres'); if (mr) mr.innerHTML = mktRes();
      var ms = mktScore(m); if (ms && mf !== 'name') announce(mname(m) + ': score ' + ms.s + ' of 100'); return;
    }
    if (t.id === 'gr-mopt') { S.mbp.opt = S.opts.some(function (o2) { return o2.id === t.value; }) ? t.value : ''; save(); var br0 = document.getElementById('gr-bres'); if (br0) br0.innerHTML = mbpRes(); return; }
    if (t.hasAttribute('data-mbpa') || t.hasAttribute('data-mbpw')) {
      var fa = t.getAttribute('data-mbpa'), fw = t.getAttribute('data-mbpw');
      if (fa && has(S.mbp.a, fa)) S.mbp.a[fa] = sc(t.value === '' ? '' : Number(t.value), 0, 2);
      if (fw && has(S.mbp.w, fw)) { var wv = sc(Number(t.value), 1, 3); S.mbp.w[fw] = wv === '' ? 2 : wv; }
      save(); var br = document.getElementById('gr-bres'); if (br) br.innerHTML = mbpRes(); var mm = mbp(); if (mm.ok) announce('Recommendation: ' + rname(mm)); return;
    }
    if (t.hasAttribute('data-kpi')) { var kk = t.getAttribute('data-kpi'); if (!KPIS.some(function (x) { return x[0] === kk; })) return; if (t.checked) S.kpis[kk] = true; else delete S.kpis[kk]; var lab = t.closest('.ak-case'); if (lab) lab.classList.toggle('on', t.checked); save(); refreshSheet(); announce(t.checked ? 'KPI added to your plan' : 'KPI removed from your plan'); return; }
    if (t.hasAttribute('data-mv') || t.id === 'gr-kown') { save(); refreshSheet(); return; }
  });
  root.addEventListener('input', function (e) {
    var t = e.target;
    if (t.getAttribute('data-b') === 'name') { S.biz.name = t.value.replace(/[\r\n\t]+/g, ' ').slice(0, 120); save(); return; }
    if (t.hasAttribute('data-mv')) { var i = parseInt(t.getAttribute('data-i'), 10), f = t.getAttribute('data-mv'); if (i >= 0 && i < 3 && (f === 'text' || f === 'owner' || f === 'due')) { S.moves[i][f] = t.value.replace(/[\r\n\t]+/g, ' ').slice(0, { text: 160, owner: 80, due: 40 }[f]); save(); } return; }
    if (t.id === 'gr-kown') { S.kpiOwn = t.value.replace(/[\r\n\t]+/g, ' ').slice(0, 120); save(); return; }
  });

  /* ---------- Example (fictional; the windows and doors maker used in the other Chmltech toolkits) ---------- */
  function example() {
    var x = blank();
    x.biz = { name: 'Coastline Windows & Doors (example)', industry: 'Manufacturing', size: '10–49', rev: 6000000, target: 10000000, tyear: 2030 };
    x.prods = [
      { id: 'px1', name: 'Vinyl windows for BC home builders', rev: 2700000, gm: 28, growth: 2, share: 1.4 },
      { id: 'px2', name: 'Replacement windows for renovations', rev: 1300000, gm: 34, growth: 7, share: 1.1 },
      { id: 'px3', name: 'Patio and entry doors', rev: 1200000, gm: 24, growth: 3, share: 0.6 },
      { id: 'px4', name: 'Triple-glazed high-efficiency windows', rev: 500000, gm: 38, growth: 15, share: 0.4 },
      { id: 'px5', name: 'Service and repairs', rev: 300000, gm: 45, growth: 4, share: 0.8 }
    ];
    var o = function (id, box, name, v, rev3) { var r = { id: id, box: box, name: name, rev3: rev3 }; OSC.forEach(function (c, i) { r[c[0]] = v[i]; }); return r; };
    x.opts = [
      o('ox1', 'pen', 'Win more Fraser Valley and Vancouver Island builders with a second sales rep', [3, 3, 5, 4, 5, 4], 900000),
      o('ox2', 'prod', 'Launch a full triple-glazed window line ahead of stricter BC energy-efficiency rules', [4, 4, 4, 2, 3, 3], 1500000),
      o('ox3', 'mkt', 'Sell through window dealers in Washington and Oregon (US Pacific Northwest)', [5, 3, 3, 3, 3, 2], 1800000),
      o('ox4', 'mkt', 'Sign window dealers in Calgary and Edmonton', [3, 3, 4, 3, 4, 3], 1000000),
      o('ox5', 'div', 'Offer full window replacement and installation for strata buildings', [3, 3, 2, 3, 2, 2], 700000)
    ];
    var m = function (id, key, dem, comp, d) { var p = mk(key); return { id: id, key: key, name: '', fta: '', dem: dem, comp: comp, dist: d ? d[0] : p[4], lang: d ? d[1] : p[5], reg: d ? d[2] : p[6], tar: d ? d[3] : p[7] }; };
    x.mkts = [m('mx1', 'US', 5, 2), m('mx2', 'MX', 3, 3), m('mx3', 'UK', 3, 2), m('mx4', 'AU', 3, 3)];
    x.mbp = { opt: 'ox2', a: { ctrl: 1, spd: 1, cap: 1, cost: 1, risk: 2, imp: 0 }, w: { ctrl: 2, spd: 3, cap: 3, cost: 2, risk: 2, imp: 1 } };
    x.moves = [
      { text: 'Hire a second sales rep for the Fraser Valley and Vancouver Island', owner: 'Owner', due: '31 March 2027' },
      { text: 'Shortlist two triple-glazed window system makers to license from, and ask for terms', owner: 'Production manager', due: '30 April 2027' },
      { text: 'Register with the Trade Commissioner Service and book a call about Washington and Oregon dealers', owner: 'Owner', due: '31 January 2027' }
    ];
    x.kpis = { k1: true, k2: true, k3: true, k5: true };
    x.step = 1; x.done = { 0: true };
    return x;
  }

  /* ---------- Emailed report (main.js sends the form to the report worker with report_kind=growth) ---------- */
  function reportSecs() {
    var secs = [], n = 1, b = S.biz, g = goal(), p = port(), r = ranked(), mr = mranked(), m = mbp(), o = mbpOpt(), mv = movesList(), kp = kpiList();
    secs.push([(n++) + '. Growth goal', isN(g.cagr) ? 'From ' + money(g.now) + ' to ' + money(b.target) + ' by the end of ' + b.tyear + ': ' + pct(g.cagr) + ' a year for ' + g.years + ' year' + (g.years > 1 ? 's' : '') + '.' +
      (g.gap > 0 ? ' Gap to fill: ' + money(g.gap) + ' of yearly revenue.' + (g.n3 && g.top3 > 0 ? ' Your top ' + g.n3 + ' growth option' + (g.n3 > 1 ? 's' : '') + ' could add about ' + money(g.top3) + ' a year (' + Math.round(g.cover * 100) + '% of the gap).' : '') : '') : 'Not set.']);
    secs.push([(n++) + '. Portfolio', p.rows.length ? p.rows.map(function (x) { var q = quad(x); return '- ' + x.name + ': ' + money(x.rev) + (isN(x.gm) ? ', gross margin ' + x.gm + '%' : '') + (q ? ', ' + QUAD[q][0].toLowerCase() + ' (' + QUAD[q][1].toLowerCase() + ')' : ''); }).join('\n') +
      '\nTotal sales ' + money(p.rev) + (p.gm !== null ? ', gross margin ' + pct(p.gm) : '') + '.' + (p.top && p.gp > 0 ? ' Largest profit source: ' + p.top.name + ' (' + pct(p.top.rev * p.top.gm / 100 / p.gp) + ' of gross profit). Stars and cash generators earn ' + pct((p.q.star[2] + p.q.cash[2]) / p.gp) + ' of gross profit.' : '') +
      '\nLines used: market growth of ' + S.cut.g + '% a year and your size ÷ largest rival of ' + S.cut.s + '.' : 'Not used.']);
    secs.push([(n++) + '. Growth options, ranked', r.length ? r.map(function (x, i) { return '- ' + (i + 1) + '. ' + x.o.name + ': score ' + x.s + ' of 100 (' + BOX[x.o.box][0].toLowerCase() + '; attractiveness ' + x.a + ', feasibility ' + x.f + '; ' + oquad(x).toLowerCase() + ')'; }).join('\n') + '\nFeasibility is weighted for risk: penetration ×1.00, product and market development ×0.85, diversification ×0.70 (rules of thumb).' : 'Not used.']);
    secs.push([(n++) + '. Export markets', mr.length ? mr.map(function (x, i) { return '- ' + (i + 1) + '. ' + mname(x.m) + ': score ' + x.s + ' (attractiveness ' + x.a + ', ease ' + x.e + '; agreement: ' + magr(x.m) + ')'; }).join('\n') + '\nAn agreement helps only if your product meets its rules of origin.' : 'Not used.']);
    secs.push([(n++) + '. Make, buy or partner', o && m.ok ? 'For "' + o.name + '": ' + rname(m).toLowerCase() + (m.close && !m.tie ? ' (a close call)' : '') + '. Build ' + m.p[0] + '%, buy ' + m.p[1] + '%, partner ' + m.p[2] + '%.' + (m.why.length ? '\nWhy: ' + m.why.map(function (x) { return x.f[1].toLowerCase() + ' (' + x.f[3][x.a][0].toLowerCase() + ')'; }).join('; ') + '.' : '') + '\n' + (m.tie ? NOWIN_D : ROUTES[m.w][2]) : 'Not answered.']);
    secs.push([(n++) + '. First three moves', mv.length ? mv.map(function (x) { return '- ' + x.text + '. Owner: ' + (x.owner || 'to be set') + '. Due: ' + (x.due || 'to be set'); }).join('\n') : 'Not set yet.']);
    secs.push([(n++) + '. KPIs to watch', kp.length ? kp.map(function (k) { return '- ' + k; }).join('\n') : 'Not picked yet.']);
    secs.push([(n++) + '. The next 90 days', next90(o, m, mr).map(function (x) { return '- ' + x[0].replace('–', ' to ') + ': ' + x[1]; }).join('\n')]);
    if (mr.length) secs.push([(n++) + '. How to start exporting', startLinks(mr).map(function (k) { return '- ' + LINKS[k][0] + ' ' + LINKS[k][1]; }).join('\n')]);
    secs.push([(n++) + '. Further reading', ['- Business Strategy Toolkit (PESTLE, Five Forces, SWOT) ' + SITE + 'business-strategy-toolkit', '- Investment Business Case Toolkit: test the business case for your top option ' + SITE + 'investment-business-case-toolkit', '- Market & Customer Toolkit: target customers, value proposition and pricing ' + SITE + 'market-customer-toolkit', '- US tariffs in 2026: what CUSMA still protects ' + SITE + 'post/us-tariffs-2026-what-canadian-smes-need-to-know',
      '- Canada SME outlook 2027 ' + SITE + 'post/canada-sme-outlook-2027', '- Gross margin: build a margin bridge ' + SITE + 'post/gross-margin-bridge-for-smes', '- Funding Match ' + SITE + 'funding'].join('\n')]);
    /* drop the tools that were not used, then renumber */
    secs = secs.filter(function (x) { return x[1] !== 'Not used.' && x[1] !== 'Not answered.'; }).map(function (x, i) { return [x[0].replace(/^\d+\./, (i + 1) + '.'), x[1]]; }); n = secs.length + 1;
    secs.push([(n++) + '. Important', 'This is a planning aid based on your own scores and estimates. The quadrant lines, risk weights and market defaults are rules of thumb, and trade agreement details change: check them with the Trade Commissioner Service. It is not legal, tax, investment or financial advice.']);
    return secs;
  }
  function loadJsPDF() {
    if (window.jspdf) return Promise.resolve(window.jspdf);
    return new Promise(function (ok, no) { var sc2 = document.createElement('script'); sc2.src = 'assets/js/vendor/jspdf.umd.min.js'; sc2.onload = function () { window.jspdf ? ok(window.jspdf) : no(); }; sc2.onerror = no; document.head.appendChild(sc2); });
  }
  function logoData() { var im = document.querySelector('.brand img'); if (!im || !im.naturalWidth) return null; try { var c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight; c.getContext('2d').drawImage(im, 0, 0); return { d: c.toDataURL('image/png'), r: im.naturalWidth / im.naturalHeight }; } catch (e) { return null; } }
  function pdfTxt(x) { return String(x).replace(/→/g, 'to').replace(/[\u2212]/g, '-').replace(/×/g, 'x').replace(/÷/g, '/').replace(/[^\x00-\xff–—‘’“”•…€™]/g, ''); }
  function makePdf() {
    if (!hasReport()) return Promise.reject(new Error('empty'));
    var secs = reportSecs();
    return loadJsPDF().then(function (J) {
      var doc = new J.jsPDF({ unit: 'mm', format: 'a4' }), Wp = 210, M = 18, CW = Wp - 2 * M, y = 0, logo = logoData();
      var NAVY = [11, 42, 90], MUT = [90, 100, 117], LINE = [214, 220, 230], BLUE = [11, 111, 164];
      var who = String((document.getElementById('gr-rname') || {}).value || '').trim(), co = String((document.getElementById('gr-rco') || {}).value || '').trim();
      var date = new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' });
      function col(c) { doc.setTextColor(c[0], c[1], c[2]); }
      function head() { if (logo) doc.addImage(logo.d, 'PNG', M, 9, 12 * logo.r, 12, 'chmllogo', 'FAST'); doc.setFont('helvetica', 'normal'); doc.setFontSize(8.5); col(MUT);
        doc.text('Corporate Strategy & Growth Toolkit  |  Growth Plan', Wp - M, 15, { align: 'right' }); doc.text(date, Wp - M, 19, { align: 'right' });
        doc.setDrawColor(NAVY[0], NAVY[1], NAVY[2]); doc.setLineWidth(0.6); doc.line(M, 24, Wp - M, 24); y = 32; }
      function room(h) { if (y + h > 274) { doc.addPage(); head(); } }
      function para(t, o) { o = o || {}; var size = o.size || 9.6, lh = size * 0.47, x = M + (o.ind || 0), w = CW - (o.ind || 0);
        doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal'); var lines = doc.splitTextToSize(pdfTxt(t), w - (o.hang || 0));
        room(lh * lines.length + 1); doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal');
        lines.forEach(function (ln, i) { col(o.color || [40, 48, 62]); doc.text(ln, x + (i && o.hang ? o.hang : 0), y); y += lh; }); }
      head();
      doc.setFillColor(NAVY[0], NAVY[1], NAVY[2]); doc.rect(M, y - 4, CW, 30, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(21); doc.setTextColor(255, 255, 255); doc.text('Your Growth Plan', M + 7, y + 7);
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
            if (uu) { var lt = uu[1].replace('https://', ''); doc.setFontSize(8.6); doc.setFont('helvetica', 'bold'); var lw = doc.splitTextToSize(lt, CW - 8); room(4.2 * lw.length + 1); doc.setFontSize(8.6); doc.setFont('helvetica', 'bold'); doc.setTextColor(BLUE[0], BLUE[1], BLUE[2]); lw.forEach(function (l2) { doc.textWithLink(l2, M + 6, y, { url: uu[1] }); y += 4.2; }); y += 0.6; } return; }
          para(t.trim());
        });
        y += 2;
      });
      room(30); y += 4; doc.setFillColor(232, 238, 247); doc.rect(M, y, CW, 20, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(11); col(NAVY); doc.text('Turn the plan into growth', M + 6, y + 8);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(9.5); doc.text('Free 30-minute growth strategy review:  www.chmltech.com/book   |   info@chmltech.com', M + 6, y + 14.5);
      doc.link(M, y, CW, 20, { url: SITE + 'book' });
      var np = doc.getNumberOfPages();
      for (var i = 1; i <= np; i++) { doc.setPage(i); doc.setDrawColor(LINE[0], LINE[1], LINE[2]); doc.setLineWidth(0.3); doc.line(M, 283, Wp - M, 283); doc.setFont('helvetica', 'normal'); doc.setFontSize(8); col(MUT);
        doc.text('Chmltech Ltd.  |  Vancouver, BC  |  www.chmltech.com', M, 288); doc.text('Page ' + i + ' of ' + np, Wp - M, 288, { align: 'right' }); }
      doc.setProperties({ title: 'Your Growth Plan — Chmltech', author: 'Chmltech Ltd.', subject: 'Corporate Strategy & Growth Toolkit report' });
      var slug = (S.biz.name || co || 'Report').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^A-Za-z0-9]+/g, '_').replace(/^_|_$/g, '').slice(0, 40) || 'Report';
      return { doc: doc, file: 'Chmltech_Growth_Plan_' + slug + '.pdf' };
    });
  }
  window.ChmlReportText = function () { return hasReport() ? (S.biz.name ? 'Business: ' + S.biz.name + '\n' : '') + (S.biz.size ? 'Employees: ' + S.biz.size + '\n' : '') + '\n' + reportSecs().map(function (x) { return x[0] + '\n' + x[1]; }).join('\n\n') : ''; };
  window.ChmlReportIndustry = function () { return S.biz.industry || ''; };
  window.ChmlReportPdf = function () { return makePdf().then(function (o) { return { blob: o.doc.output('blob'), file: o.file }; }); };
  if (/[?&]grtest=1/.test(location.search)) window.ChmlGRTest = { pdf: makePdf, text: window.ChmlReportText, port: port, ranked: ranked, mranked: mranked, mbp: mbp, goal: goal, state: function () { return S; } };

  render();
})();
