/* Chmltech Market & Customer Toolkit — V1 (draft for review)
   Steps: 0 Start here (business; how the four tools fit together)
          1 Customer segments (up to six; weighted attractiveness and ability to win; 2x2 chart; focus segment)
          2 Value proposition (canvas for the focus segment: jobs, pains, gains; offers, pain relievers, gain creators; fit check; one-sentence value proposition)
          3 Pricing check (contribution margin; volume you can lose for a price rise or must gain for a cut; price corridor; scenarios)
          4 Sales funnel (stage counts and conversion; which stage to fix first against your own targets; CAC, LTV and LTV:CAC)
          5 Market plan (one page; actions with owner and due date; KPIs; next 90 days; emailed report)
   Answers stay in this browser (localStorage, if allowed). The emailed report uses report_kind=market. */
(function () {
  'use strict';
  var root = document.getElementById('mk');
  if (!root) return;
  var KEY = 'chm_market_toolkit_v1';
  var SITE = 'https://www.chmltech.com/';
  var STEPS = ['Start here', 'Customer segments', 'Value proposition', 'Pricing check', 'Sales funnel', 'Market plan'];
  var INDS = ['Manufacturing', 'Distribution and wholesale', 'Construction and trades', 'Retail and e-commerce', 'Food and beverage', 'Professional services', 'Technology', 'Health care', 'Other'];
  var SIZES = ['1–9', '10–49', '50–99', '100–499'];
  var MODELS = ['Business to business (B2B)', 'Business to consumer (B2C)', 'Both B2B and B2C'];
  /* key, label, hint, axis (a = attractiveness, b = ability to win) */
  var CRIT = [
    ['sz', 'Size', 'How much the segment buys each year', 'a'], ['gr', 'Growth', 'How fast its spending is growing', 'a'],
    ['mg', 'Margin', 'The margin you can earn there', 'a'], ['cp', 'Competition', '5 = few strong rivals, 1 = crowded', 'a'],
    ['ez', 'Ease to reach and win', 'Can you find, reach and win these buyers?', 'b'], ['ft', 'Fit with your strengths', 'How well your offer fits what they need', 'b']
  ];
  var CA = ['sz', 'gr', 'mg', 'cp'], CB = ['ez', 'ft'];
  var DEFW = { sz: 30, gr: 25, mg: 30, cp: 15, ez: 50, ft: 50 };
  var QN = { f: 'Focus', b: 'Build ability to win', s: 'Serve efficiently', d: 'Deprioritize' };
  var QD = { f: 'Attractive and you can win: put your sales and marketing effort here.', b: 'Attractive, but you are not yet set up to win. Decide what it would take.',
    s: 'You win here, but the segment is less attractive. Serve it at low cost to serve.', d: 'Neither attractive nor easy to win. Do not chase it.' };
  /* list key, title, hint, kind (imp = importance, lp = links to a pain, lg = links to a gain) */
  var VPL = [
    ['jobs', 'Customer jobs', 'What they are trying to get done', ''], ['pains', 'Pains', 'What annoys them, costs them or gets in the way', 'imp'],
    ['gains', 'Gains', 'The outcomes and benefits they want', 'imp'], ['offers', 'Products and services', 'What you offer this segment', ''],
    ['rel', 'Pain relievers', 'How your offer removes or eases a pain', 'lp'], ['cre', 'Gain creators', 'How your offer creates a gain', 'lg']
  ];
  var IMP = { h: 'High', m: 'Medium', l: 'Low' };
  var STG = ['Leads → qualified', 'Qualified → proposal', 'Proposal → won'];
  var STGN = [['leads', 'Leads', 'Enquiries and contacts in the period'], ['qual', 'Qualified', 'Leads that fit and have a real need'], ['prop', 'Proposals or quotes', 'Proposals or quotes sent'], ['won', 'Won', 'New customers won']];
  var FIX = ['Qualify faster: add a short qualifying question to the enquiry form and reply to every enquiry within one working day.',
    'Turn more qualified leads into proposals: a needs call or site visit before quoting, and a standard proposal template that is quick to fill in.',
    'Win more proposals: follow up every quote within two working days, show references from the same segment, and review every loss.'];
  var MAXS = 6, MAXL = 6, MAXA = 5, MAXM = 1e10;
  /* pricing and funnel number fields: [min, max, integer?] */
  var PLIM = { price: [0, 1e9], vc: [0, 1e9], units: [0, 1e10], comp: [0, 1e9], ceil: [0, 1e9] };
  var NLIM = { leads: [0, 1e8, 1], qual: [0, 1e8, 1], prop: [0, 1e8, 1], won: [0, 1e8, 1], deal: [0, 1e9], cycle: [0, 3650, 1], mkt: [0, MAXM], sales: [0, MAXM],
    tq: [0, 100], tp: [0, 100], tw: [0, 100], buy: [0, 1e9], freq: [0, 1000], mg: [0, 100], ret: [0, 99], yrs: [1, 30, 1] };

  var uid = 0;
  function nid() { uid += 1; return 'x' + Date.now().toString(36) + uid; }
  function own(o, k) { return !!o && typeof o === 'object' && Object.prototype.hasOwnProperty.call(o, k) ? o[k] : undefined; }
  function obj(v) { return v && typeof v === 'object' && !Array.isArray(v) ? v : null; }
  function blankSc() { return [{ p: 2, v: '' }, { p: 3, v: '' }, { p: 5, v: '' }, { p: -5, v: '' }]; }
  function blank() {
    var w = {}; Object.keys(DEFW).forEach(function (k) { w[k] = DEFW[k]; });
    var fn = {}; Object.keys(NLIM).forEach(function (k) { fn[k] = ''; }); fn.yrs = 5;
    return { step: 0, done: {}, biz: { name: '', industry: '', size: '', model: '' }, segs: [], w: w, focus: '',
      vp: { jobs: [], pains: [], gains: [], offers: [], rel: [], cre: [], seg: '', who: '', offer: '', ben: '', alt: '' },
      pr: { item: '', price: '', vc: '', units: '', comp: '', ceil: '', sc: blankSc(), pick: '' }, fn: fn, acts: [] };
  }
  function str(v, n) { return typeof v === 'string' ? v.replace(/[\r\n\t]+/g, ' ').slice(0, n || 200) : ''; }
  function num(v, lo, hi, int) { if (v === '' || v == null || typeof v === 'boolean' || typeof v === 'object') return ''; v = parseFloat(v); if (!(isFinite(v) && v >= lo && v <= hi)) return ''; return int ? Math.round(v) : Math.round(v * 100) / 100; }
  function okId(v) { return typeof v === 'string' && /^x[A-Za-z0-9]{1,40}$/.test(v); }
  function idList(a, max, map) {
    var seen = {}, out = [];
    if (!Array.isArray(a)) return out;
    a.forEach(function (it) { if (out.length >= max || !obj(it)) return; var id = own(it, 'id'); if (!okId(id) || own(seen, id)) return; seen[id] = 1; out.push(map(it, id)); });
    return out;
  }
  function normalize(x) {
    var b = blank();
    x = obj(x); if (!x) return b;
    try {
      var st = parseInt(own(x, 'step'), 10); b.step = st >= 0 && st < STEPS.length ? st : 0;
      var dn = obj(own(x, 'done')); if (dn) Object.keys(dn).forEach(function (k) { if (/^[0-5]$/.test(k)) b.done[k] = !!dn[k]; });
      var bz = obj(own(x, 'biz')); if (bz) { b.biz.name = str(own(bz, 'name'), 120); b.biz.industry = INDS.indexOf(own(bz, 'industry')) > -1 ? bz.industry : ''; b.biz.size = SIZES.indexOf(own(bz, 'size')) > -1 ? bz.size : ''; b.biz.model = MODELS.indexOf(own(bz, 'model')) > -1 ? bz.model : ''; }
      b.segs = idList(own(x, 'segs'), MAXS, function (s, id) {
        var r = obj(own(s, 'r')) || {}, o = { id: id, name: str(own(s, 'name'), 80), size: num(own(s, 'size'), 0, 1e12), r: {} };
        CRIT.forEach(function (c) { o.r[c[0]] = num(own(r, c[0]), 1, 5, 1); }); return o;
      });
      var w = obj(own(x, 'w')); if (w) Object.keys(DEFW).forEach(function (k) { var v = num(own(w, k), 0, 100, 1); if (v !== '') b.w[k] = v; });
      var fo = own(x, 'focus'); b.focus = okId(fo) && b.segs.some(function (s) { return s.id === fo; }) ? fo : '';
      var vp = obj(own(x, 'vp'));
      if (vp) {
        ['jobs', 'pains', 'gains', 'offers'].forEach(function (k) {
          b.vp[k] = idList(own(vp, k), MAXL, function (it, id) { var o = { id: id, t: str(own(it, 't'), 140) }; if (k === 'pains' || k === 'gains') o.imp = own(IMP, own(it, 'imp')) && /^[hml]$/.test(it.imp) ? it.imp : 'm'; return o; });
        });
        [['rel', 'pains'], ['cre', 'gains']].forEach(function (p) {
          b.vp[p[0]] = idList(own(vp, p[0]), MAXL, function (it, id) { var ln = own(it, 'link'); return { id: id, t: str(own(it, 't'), 140), link: okId(ln) && b.vp[p[1]].some(function (z) { return z.id === ln; }) ? ln : '' }; });
        });
        b.vp.seg = str(own(vp, 'seg'), 100); b.vp.who = str(own(vp, 'who'), 140); b.vp.offer = str(own(vp, 'offer'), 100); b.vp.ben = str(own(vp, 'ben'), 140); b.vp.alt = str(own(vp, 'alt'), 120);
      }
      var pr = obj(own(x, 'pr'));
      if (pr) {
        b.pr.item = str(own(pr, 'item'), 80);
        Object.keys(PLIM).forEach(function (k) { b.pr[k] = num(own(pr, k), PLIM[k][0], PLIM[k][1]); });
        var sc = own(pr, 'sc');
        if (Array.isArray(sc)) for (var i = 0; i < 4; i++) { var s = obj(sc[i]); if (s) { var pv = num(own(s, 'p'), -50, 50); b.pr.sc[i] = { p: pv === '' ? b.pr.sc[i].p : pv, v: num(own(s, 'v'), -100, 500) }; } }
        var pk = own(pr, 'pick'); b.pr.pick = (typeof pk === 'number' || (typeof pk === 'string' && pk !== '')) && /^[0-3]$/.test(String(pk)) ? +pk : '';
      }
      var fn = obj(own(x, 'fn'));
      if (fn) Object.keys(NLIM).forEach(function (k) { var l = NLIM[k], v = num(own(fn, k), l[0], l[1], l[2]); b.fn[k] = v; });
      if (b.fn.yrs === '') b.fn.yrs = 5;
      b.acts = idList(own(x, 'acts'), MAXA, function (a, id) { return { id: id, text: str(own(a, 'text'), 160), owner: str(own(a, 'owner'), 80), due: str(own(a, 'due'), 40) }; });
    } catch (e) { return blank(); }
    return b;
  }
  function load() { try { var j = localStorage.getItem(KEY); return j ? JSON.parse(j) : null; } catch (e) { return null; } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* storage blocked: keep in memory */ } }
  var S = normalize(load());

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function $(sel) { return root.querySelector(sel); }
  function byId(id) { return document.getElementById(id); }
  function isN(v) { return typeof v === 'number' && isFinite(v); }
  function money(x) { var n = Math.round(x); return (n < 0 ? '−$' : '$') + Math.abs(n).toLocaleString('en-CA'); }
  function money2(x) { var c = Math.round(Math.abs(x) * 100), s = c % 100 === 0 ? (c / 100).toLocaleString('en-CA') : (c / 100).toLocaleString('en-CA', { minimumFractionDigits: 2, maximumFractionDigits: 2 }); return (x < 0 && c > 0 ? '−$' : '$') + s; }
  function kmoney(x) { return Math.abs(x) >= 1e6 ? (x < 0 ? '−$' : '$') + (Math.abs(x) / 1e6).toFixed(2) + 'M' : money(x); }
  function pct(x, d) { d = d === undefined ? 1 : d; var v = x * 100, r = (Math.round(v * Math.pow(10, d)) / Math.pow(10, d)).toFixed(d); return (r.charAt(0) === '-' && +r !== 0 ? '−' + r.slice(1) : r.replace('-', '')) + '%'; }
  function d0(x) { return Math.round(x).toLocaleString('en-CA'); }
  function f2(x) { return (Math.round(x * 100) / 100).toFixed(2); }
  function sgn(x, f) { return (x > 0 ? '+' : x < 0 ? '−' : '') + f(Math.abs(x)); }

  /* ---------- Calculations ---------- */
  function wavg(keys, r) {
    var sw = 0, s = 0; keys.forEach(function (k) { sw += S.w[k]; s += S.w[k] * r[k]; });
    return sw > 0 ? s / sw : keys.reduce(function (t, k) { return t + r[k]; }, 0) / keys.length;
  }
  function quad(A, B) { return A >= 3 ? (B >= 3 ? 'f' : 'b') : (B >= 3 ? 's' : 'd'); }
  function segScore(s) {
    if (!CRIT.every(function (c) { return isN(s.r[c[0]]); })) return null;
    var A = wavg(CA, s.r), B = wavg(CB, s.r);
    return { A: A, B: B, P: A * B, q: quad(A, B) };
  }
  function segName(s, i) { return s.name.trim() || 'Segment ' + (i + 1); }
  function ranked() {
    return S.segs.map(function (s, i) { var sc = segScore(s); return sc ? { s: s, i: i, n: segName(s, i), sc: sc, key: Math.round(sc.P * 1e6) / 1e6 + Math.round(sc.A * 100) / 100 * 1e-9 - (i + 1) * 1e-13 } : null; })
      .filter(Boolean).sort(function (x, y) { return y.key - x.key; });
  }
  function nFocus() { return ranked().filter(function (x) { return x.sc.q === 'f'; }).length; }
  function recos() { var r = ranked(), f = r.filter(function (x) { return x.sc.q === 'f'; }); return f.length ? f.slice(0, 2) : r.slice(0, 1); }
  function focusSeg() {
    if (S.focus) { var m = ranked().filter(function (x) { return x.s.id === S.focus; })[0]; if (m) return m; }
    return recos()[0] || null;
  }
  function vpItem(k, id) { return S.vp[k].filter(function (z) { return z.id === id; })[0]; }
  function vpIdx(k, id) { for (var i = 0; i < S.vp[k].length; i++) if (S.vp[k][i].id === id) return i; return -1; }
  function fit() {
    var top = [], ok = [], gaps = [];
    [['pains', 'rel', 'Pain'], ['gains', 'cre', 'Gain']].forEach(function (p) {
      S.vp[p[0]].forEach(function (it, i) {
        if (it.imp !== 'h' || !it.t.trim()) return;
        var by = S.vp[p[1]].filter(function (r) { return r.link === it.id && r.t.trim(); });
        var o = { k: p[0], lab: p[2] + ' ' + (i + 1), t: it.t.trim(), by: by };
        top.push(o); (by.length ? ok : gaps).push(o);
      });
    });
    return { top: top, ok: ok, gaps: gaps, score: top.length ? ok.length / top.length : null };
  }
  function firstText(a) { for (var i = 0; i < a.length; i++) if (a[i].t.trim()) return a[i].t.trim(); return ''; }
  function vpDefaults() {
    var fs = focusSeg(), hp = S.vp.pains.filter(function (p) { return p.imp === 'h' && p.t.trim(); })[0];
    return { seg: fs ? fs.n : '', who: hp ? hp.t.trim() : firstText(S.vp.pains) || firstText(S.vp.jobs), offer: firstText(S.vp.offers), ben: firstText(S.vp.rel) || firstText(S.vp.cre), alt: '' };
  }
  /* The sentence uses only the words typed in the boxes (the segment falls back to the focus segment); the canvas
     suggestions are shown as grey placeholders and copied in only with "Use the suggestions". */
  function sentence() {
    var p = { seg: S.vp.seg.trim() || vpDefaults().seg, who: S.vp.who.trim(), offer: S.vp.offer.trim(), ben: S.vp.ben.trim(), alt: S.vp.alt.trim() };
    if (!p.who && !p.offer && !p.ben) return '';
    return 'For ' + (p.seg || '[segment]') + ' who ' + (p.who || '[job or pain]') + ', our ' + (p.offer || '[offer]') + ' ' + (p.ben || '[benefit]') + (p.alt ? ', unlike ' + p.alt : '') + '.';
  }
  function vpUsed() { return VPL.some(function (l) { return S.vp[l[0]].some(function (z) { return z.t.trim(); }); }) || !!(S.vp.who || S.vp.offer || S.vp.ben || S.vp.alt); }

  function price() {
    var p = S.pr, o = { ok: isN(p.price) && p.price > 0 && isN(p.vc) };
    if (!o.ok) return o;
    o.c = p.price - p.vc; o.cm = o.c / p.price; o.pos = o.c > 0;
    o.tot = isN(p.units) ? o.c * p.units : null;
    o.sc = p.sc.map(function (x) { return scen(o, x); });
    return o;
  }
  function scen(o, x) {
    var p = S.pr, P2 = p.price * (1 + x.p / 100), c2 = P2 - p.vc, r = { p: x.p, v: x.v, P2: P2, c2: c2, be: null, beU: null, cchg: null, newTot: null, dTot: null };
    if (!o.pos) return r;
    if (c2 > 0) { r.be = o.c / c2 - 1; if (isN(p.units)) r.beU = p.units * r.be; }
    if (isN(x.v)) { r.cchg = c2 * (1 + x.v / 100) / o.c - 1; if (isN(p.units)) { r.newTot = c2 * p.units * (1 + x.v / 100); r.dTot = r.newTot - o.tot; } }
    return r;
  }
  function corridor() {
    var p = S.pr, o = price(); if (!o.ok) return null;
    var c = { floor: p.vc, cur: p.price, comp: isN(p.comp) && p.comp > 0 ? p.comp : null, ceil: isN(p.ceil) && p.ceil > 0 ? p.ceil : null, mid: null };
    if (c.comp !== null && c.ceil !== null && c.ceil > c.comp) c.mid = (c.comp + c.ceil) / 2;
    return c;
  }
  function pickSc() { var o = price(); return o.ok && o.pos && S.pr.pick !== '' ? { i: S.pr.pick, r: o.sc[S.pr.pick] } : null; }

  function funnel() {
    var f = S.fn, o = { ok: isN(f.leads) && f.leads > 0 }, cnt = [f.leads, f.qual, f.prop, f.won];
    o.rates = [0, 1, 2].map(function (i) { return isN(cnt[i]) && cnt[i] > 0 && isN(cnt[i + 1]) ? cnt[i + 1] / cnt[i] : null; });
    o.tg = [f.tq, f.tp, f.tw].map(function (v) { return isN(v) ? v / 100 : null; });
    o.overall = o.ok && isN(f.won) ? f.won / f.leads : null;
    o.warn = [0, 1, 2].filter(function (i) { return isN(cnt[i]) && isN(cnt[i + 1]) && cnt[i + 1] > cnt[i]; }).map(function (i) { return 'There are more ' + STGN[i + 1][1].toLowerCase() + ' than ' + STGN[i][1].toLowerCase() + '. Check the counts.'; });
    /* extra customers if stage i reached its target, the other stages unchanged: leads x the other two rates x target - won
       (equal to won x (target / rate - 1) when won > 0; the product form also works when won is 0) */
    var all3 = o.rates.every(function (r) { return r !== null; });
    o.gain = [0, 1, 2].map(function (i) {
      if (o.tg[i] === null || o.rates[i] === null) return null;
      var g = null;
      if (all3) g = f.leads * (i === 0 ? o.tg[0] : o.rates[0]) * (i === 1 ? o.tg[1] : o.rates[1]) * (i === 2 ? o.tg[2] : o.rates[2]) - f.won;
      else if (o.rates[i] > 0 && isN(f.won)) g = f.won * (o.tg[i] / o.rates[i] - 1);
      return g === null ? null : Math.round(g * 1e9) / 1e9;
    });
    o.fix = -1; o.mode = '';
    if (o.warn.length) o.mode = 'check';
    else {
      var best = 0; o.gain.forEach(function (g, i) { if (g !== null && g > best) { best = g; o.fix = i; } });
      if (o.fix > -1) o.mode = 'target';
      else {
        var lo = null, lr = 0; [0, 1, 2].forEach(function (i) { if (o.tg[i] !== null && o.tg[i] > 0 && o.rates[i] !== null && o.rates[i] < o.tg[i]) { var q = o.rates[i] / o.tg[i]; if (lo === null || q < lr) { lo = i; lr = q; } } });
        if (lo !== null) { o.fix = lo; o.mode = 'below'; }
        else if ([0, 1, 2].some(function (i) { return o.tg[i] !== null && o.rates[i] !== null; })) o.mode = 'ontarget';
        else { lo = null; o.rates.forEach(function (r, i) { if (r !== null && (lo === null || r < o.rates[lo])) lo = i; }); if (lo !== null) { o.fix = lo; o.mode = 'lowest'; } }
      }
    }
    o.extra = o.mode === 'target' ? o.gain[o.fix] : null;
    o.rev = isN(f.won) && isN(f.deal) ? f.won * f.deal : null;
    o.extraRev = o.extra !== null && isN(f.deal) ? o.extra * f.deal : null;
    o.cost = isN(f.mkt) || isN(f.sales) ? (isN(f.mkt) ? f.mkt : 0) + (isN(f.sales) ? f.sales : 0) : null;
    o.cac = o.cost !== null && isN(f.won) && f.won > 0 ? o.cost / f.won : null;
    var pc = price();
    o.buy = isN(f.buy) ? f.buy : isN(f.deal) ? f.deal : null;
    o.m = isN(f.mg) ? f.mg / 100 : pc.ok && pc.pos ? pc.cm : null;
    o.mSrc = isN(f.mg) ? 'own' : o.m !== null ? 'price' : '';
    o.r = isN(f.ret) ? f.ret / 100 : null;
    if (o.buy !== null && isN(f.freq) && o.m !== null && o.r !== null && isN(f.yrs)) {
      o.ym = o.buy * f.freq * o.m;
      o.fac = o.r > 0 ? (1 - Math.pow(o.r, f.yrs)) / (1 - o.r) : 1;
      o.ltv = o.ym * o.fac;
      o.ratio = o.cac !== null && o.cac > 0 ? o.ltv / o.cac : null;
      o.pay = o.cac !== null && o.ym > 0 ? o.cac / (o.ym / 12) : null;
    }
    return o;
  }
  function segUsed() { return ranked().length > 0; }
  function hasReport() { return segUsed() || price().ok || funnel().ok || vpUsed(); }

  /* ---------- Views ---------- */
  function render() { try { draw(); } catch (e) { S = blank(); draw(); } }
  function fsel(el) {
    if (!el || !root.contains(el) || el === document.body) return null;
    if (el.id) return '#' + el.id;
    var a = ['data-act', 'data-l', 'data-s'].filter(function (x) { return el.hasAttribute(x); }).map(function (x) { return '[' + x + '="' + el.getAttribute(x) + '"]'; }).join('');
    return a ? el.tagName.toLowerCase() + a : null;
  }
  function draw() {
    var keep = fsel(document.activeElement);
    $('#mk-steps').innerHTML = STEPS.map(function (n, i) {
      return '<li><button type="button" data-go="' + i + '"' + (S.step === i ? ' aria-current="step"' : '') + (S.done[i] && S.step !== i ? ' class="done"' : '') + '>' + (i + 1) + '. ' + n + '</button></li>';
    }).join('');
    $('#mk-pane').innerHTML = [vStart, vSeg, vVp, vPrice, vFunnel, vPlan][S.step]();
    if (S.step === 3) scOut();
    $('#mk-back').hidden = S.step === 0;
    $('#mk-next').hidden = S.step === STEPS.length - 1;
    $('#mk-next').textContent = S.step === 4 ? 'Build my market plan →' : 'Next →';
    var rep = byId('mk-report'); if (rep) rep.hidden = S.step !== STEPS.length - 1 || !hasReport();
    if (keep) { var el = null; try { el = root.querySelector(keep); } catch (e) { el = null; } if (el && el.focus) el.focus(); }
    save();
  }
  function announce(m) { var s = byId('mk-status'); if (s) { s.textContent = ''; setTimeout(function () { s.textContent = m; }, 30); } }
  function opts(list, cur, empty) { return [''].concat(list).map(function (o) { return '<option value="' + esc(o) + '"' + (cur === o ? ' selected' : '') + '>' + esc(o || empty || 'Choose…') + '</option>'; }).join(''); }
  function nf(id, attr, val, lab, hint, extra) {
    return '<div class="tk-field"><label for="' + id + '">' + lab + (hint ? ' <span class="hint">' + hint + '</span>' : '') + '</label><input id="' + id + '" ' + attr + ' type="number" step="any" inputmode="decimal" value="' + esc(val) + '"' + (extra || '') + '></div>';
  }

  function vStart() {
    var b = S.biz;
    return '<h2>Start here</h2><p class="muted">Most SMEs try to sell to everyone, explain what they do rather than why it matters, price by habit and lose deals they never hear about. Four tools fix that in order: who to focus on, why they should buy from you, what to charge, and where your sales funnel leaks.</p>' +
      '<div class="mk-four"><div><b>1. Customer segments</b><span>Score up to six segments on attractiveness and your ability to win, and pick your focus.</span></div>' +
      '<div><b>2. Value proposition</b><span>Map the focus segment\'s jobs, pains and gains against your offer, and write one clear sentence.</span></div>' +
      '<div><b>3. Pricing check</b><span>See how much volume a price rise can afford to lose, and how much more a discount must sell.</span></div>' +
      '<div><b>4. Sales funnel</b><span>Conversion at each stage, the stage to fix first, customer acquisition cost and lifetime value.</span></div></div>' +
      '<div class="tk-grid2" style="margin-top:18px">' +
      '<div class="tk-field"><label for="mk-name">Business name</label><input id="mk-name" data-b="name" value="' + esc(b.name) + '" maxlength="120" autocomplete="organization"></div>' +
      '<div class="tk-field"><label for="mk-ind">Industry</label><select id="mk-ind" data-b="industry">' + opts(INDS, b.industry) + '</select></div>' +
      '<div class="tk-field"><label for="mk-size">Employees</label><select id="mk-size" data-b="size">' + opts(SIZES, b.size) + '</select></div>' +
      '<div class="tk-field"><label for="mk-model">You sell mainly</label><select id="mk-model" data-b="model">' + opts(MODELS, b.model) + '</select></div></div>' +
      '<div class="ox-tip"><b>Have ready:</b> a list of your main customer groups, last year\'s sales and margin by group if you have them, one typical price and its variable cost, and a year of lead, quote and win counts from your CRM or quote log. Typical time: 45 to 60 minutes. Each tool works on its own, so skip any you do not need.</div>';
  }

  /* ----- 1. Customer segments ----- */
  function vSeg() {
    var h = '<h2>Customer segments: where to focus</h2><p class="muted">A segment is a group of customers with similar needs who buy in a similar way: by industry, size, region or how they buy. Rate each one from 1 (low) to 5 (high). Size, growth, margin and competition make up <b>attractiveness</b>; ease of reaching and winning and fit with your strengths make up your <b>ability to win</b>. <a href="post/revenue-quality-for-smes">Revenue quality and customer concentration</a>. Weighing whole new markets, products or regions to grow into? Use the <a href="corporate-strategy-growth-toolkit">Corporate Strategy &amp; Growth Toolkit</a>.</p>';
    h += '<div class="mk-segs" id="mk-segl">';
    S.segs.forEach(function (s, i) { h += segCard(s, i); });
    h += '</div>';
    if (S.segs.length < MAXS) h += '<button type="button" class="ox-addbtn" data-act="segadd">+ Add a segment</button>';
    else h += '<p class="tk-limit">Six segments is the most this tool compares. Merge similar groups, or remove one to add another.</p>';
    h += '<details class="mk-wts"><summary>Change the weights <span class="hint">(optional)</span></summary><p class="muted" style="font-size:13.5px">How much each rating counts within its score, from 0 to 100. They do not need to add up to 100; each score is a weighted average.</p><div class="mk-wgrid">' +
      CRIT.map(function (c) { return '<div class="tk-field"><label for="mkw' + c[0] + '">' + c[1] + ' <span class="hint">' + (c[3] === 'a' ? 'attractiveness' : 'ability to win') + '</span></label><input id="mkw' + c[0] + '" data-w="' + c[0] + '" type="number" min="0" max="100" step="1" value="' + esc(S.w[c[0]]) + '"></div>'; }).join('') +
      '</div><button type="button" class="tk-link" id="mk-wreset">Reset the weights</button></details>';
    return h + '<div class="ox-res" id="mk-segres">' + segRes() + '</div>';
  }
  function segCard(s, i) {
    var sc = segScore(s);
    return '<div class="mk-seg" data-c="' + s.id + '"><div class="mk-segh"><span class="mk-n">' + (i + 1) + '</span>' +
      '<div class="tk-field mk-segname"><label for="mksn' + s.id + '">Segment ' + (i + 1) + ' name</label><input id="mksn' + s.id + '" data-sf="name" maxlength="80" value="' + esc(s.name) + '" placeholder="e.g. Food and beverage plants"></div>' +
      '<div class="tk-field mk-segsize"><label for="mksz' + s.id + '">Yearly spend ($) <span class="hint">optional</span></label><input id="mksz' + s.id + '" data-sf="size" type="number" min="0" step="any" inputmode="decimal" value="' + esc(s.size) + '"></div>' +
      '<button type="button" class="tk-x" data-act="segdel" aria-label="Remove segment ' + (i + 1) + (s.name ? ': ' + esc(s.name) : '') + '">×</button></div><div class="mk-rates">' +
      CRIT.map(function (c) {
        return '<div class="tk-field"><label for="mkr' + c[0] + s.id + '">' + c[1] + ' <span class="hint">' + c[2] + '</span></label><select id="mkr' + c[0] + s.id + '" data-sf="' + c[0] + '">' +
          '<option value="">Rate…</option>' + [1, 2, 3, 4, 5].map(function (v) { return '<option value="' + v + '"' + (s.r[c[0]] === v ? ' selected' : '') + '>' + v + '</option>'; }).join('') + '</select></div>';
      }).join('') + '</div><p class="mk-segsc" id="mksc' + s.id + '">' + segLine(sc) + '</p></div>';
  }
  function segLine(sc) {
    if (!sc) return '<span class="muted">Rate all six to score this segment.</span>';
    return 'Attractiveness <b>' + f2(sc.A) + '</b> · ability to win <b>' + f2(sc.B) + '</b> · score <b>' + (Math.round(sc.P * 10) / 10).toFixed(1) + '</b> <span class="mk-q q-' + sc.q + '">' + QN[sc.q] + '</span>';
  }
  function segRes() {
    S.segs.forEach(function (s) { var el = byId('mksc' + s.id); if (el) el.innerHTML = segLine(segScore(s)); });
    var r = ranked();
    if (!S.segs.length) return '<p class="tk-empty">Add your first segment to start. Think about the customer groups you sell to now and one or two you would like to win.</p>';
    if (!r.length) return '<p class="tk-empty">Rate all six criteria for at least one segment to see the chart.</p>';
    var rc = recos(), fs = focusSeg(), h = '<div class="tk-mapwrap"><div class="tk-map"><h3>Attractiveness and ability to win</h3>' + segMap(r) + '</div><div class="tk-picks"><h3>Recommended focus</h3>';
    if (rc[0].sc.q === 'f') h += '<ol>' + rc.map(function (x) { return '<li><b>' + esc(x.n) + '</b> <span class="muted">(score ' + (Math.round(x.sc.P * 10) / 10).toFixed(1) + ')</span></li>'; }).join('') + '</ol><p style="font-size:13.5px;margin-top:8px">' + (nFocus() > 2 ? nFocus() + ' segments score 3 or more on attractiveness and ability to win. Lead with the top one and treat the second as your next segment; trying to focus on more at once spreads the sales effort too thin.' : rc.length > 1 ? 'Both score 3 or more on attractiveness and ability to win. Lead with the first; treat the second as your next segment.' : 'It scores 3 or more on attractiveness and ability to win.') + '</p>';
    else h += '<p style="font-size:14px">No segment scores 3 or more on both. <b>' + esc(rc[0].n) + '</b> has the best combined score, but check whether a segment you have not listed would suit you better.</p>';
    h += '<div class="tk-field" style="margin-top:12px"><label for="mk-focus">Your focus segment <span class="hint">used in the next steps</span></label><select id="mk-focus">' +
      '<option value="">Use the recommendation (' + esc(rc[0].n) + ')</option>' + r.map(function (x) { return '<option value="' + x.s.id + '"' + (S.focus === x.s.id ? ' selected' : '') + '>' + esc(x.n) + '</option>'; }).join('') + '</select></div>' +
      (fs ? '<p class="mk-fq">' + esc(QD[fs.sc.q]) + '</p>' : '') + '</div></div>';
    h += '<h3 class="ak-h3">Ranking</h3><p class="tk-swipe">Swipe sideways to see all columns.</p><div class="mk-twrap"><table class="mk-t"><thead><tr><th scope="col">Rank</th><th scope="col">Segment</th><th scope="col">Attractiveness</th><th scope="col">Ability to win</th><th scope="col">Score</th><th scope="col">Where it sits</th><th scope="col">Yearly spend</th></tr></thead><tbody>' +
      r.map(function (x, k) { return '<tr' + (fs && fs.s.id === x.s.id ? ' class="pick"' : '') + '><td>' + (k + 1) + '</td><th scope="row">' + esc(x.n) + '</th><td>' + f2(x.sc.A) + '</td><td>' + f2(x.sc.B) + '</td><td><b>' + (Math.round(x.sc.P * 10) / 10).toFixed(1) + '</b></td><td><span class="mk-q q-' + x.sc.q + '">' + QN[x.sc.q] + '</span></td><td>' + (isN(x.s.size) ? kmoney(x.s.size) : '–') + '</td></tr>'; }).join('') +
      '</tbody></table></div><p class="muted" style="font-size:13px;margin-top:8px">Score = attractiveness × ability to win (1 to 25). The 3.0 lines split the chart into four boxes. Equal scores are ranked by attractiveness, then by the order listed. The ratings are your judgment; ask two or three colleagues to rate on their own first, then agree.</p>';
    return h;
  }
  function segMap(r) {
    var W = 520, H = 330, L = 56, T = 14, R = 14, B = 52, pw = W - L - R, ph = H - T - B;
    function X(v) { return L + (v - 1) / 4 * pw; }
    function Y(v) { return T + (5 - v) / 4 * ph; }
    var s = '<div class="tk-mapscroll"><svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + esc('Segments plotted by ability to win (across) and attractiveness (up): ' + r.map(function (x) { return x.n + ' ' + f2(x.sc.B) + ' and ' + f2(x.sc.A) + ', ' + QN[x.sc.q]; }).join('; ')) + '">' +
      '<rect x="' + X(3) + '" y="' + Y(5) + '" width="' + (X(5) - X(3)) + '" height="' + (Y(3) - Y(5)) + '" fill="#E3F1D0" opacity=".7"/>' +
      '<text x="' + (X(5) - 8) + '" y="' + (Y(5) + 18) + '" font-size="13" fill="#3F6A0E" font-weight="700" text-anchor="end">Focus</text>' +
      '<text x="' + (X(1) + 8) + '" y="' + (Y(5) + 18) + '" font-size="13" fill="#3F4A5C">Build ability to win</text>' +
      '<text x="' + (X(5) - 8) + '" y="' + (Y(1) - 10) + '" font-size="13" fill="#3F4A5C" text-anchor="end">Serve efficiently</text>' +
      '<text x="' + (X(1) + 8) + '" y="' + (Y(1) - 10) + '" font-size="13" fill="#3F4A5C">Deprioritize</text>' +
      '<line x1="' + X(3) + '" y1="' + T + '" x2="' + X(3) + '" y2="' + (H - B) + '" stroke="#B9B4A8" stroke-dasharray="4 4"/><line x1="' + L + '" y1="' + Y(3) + '" x2="' + (W - R) + '" y2="' + Y(3) + '" stroke="#B9B4A8" stroke-dasharray="4 4"/>' +
      '<line x1="' + L + '" y1="' + (H - B) + '" x2="' + (W - R) + '" y2="' + (H - B) + '" stroke="#0B2A5A"/><line x1="' + L + '" y1="' + T + '" x2="' + L + '" y2="' + (H - B) + '" stroke="#0B2A5A"/>';
    for (var i = 1; i <= 5; i++) s += '<text x="' + X(i) + '" y="' + (H - B + 18) + '" font-size="13" fill="#3F4A5C" text-anchor="middle">' + i + '</text><text x="' + (L - 10) + '" y="' + (Y(i) + 4) + '" font-size="13" fill="#3F4A5C" text-anchor="end">' + i + '</text>';
    s += '<text x="' + (L + pw / 2) + '" y="' + (H - 10) + '" font-size="13" fill="#3F4A5C" text-anchor="middle">Ability to win (1 low, 5 high)</text>' +
      '<text x="16" y="' + (T + ph / 2) + '" font-size="13" fill="#3F4A5C" text-anchor="middle" transform="rotate(-90 16 ' + (T + ph / 2) + ')">Attractiveness (1 low, 5 high)</text>';
    var fs = focusSeg(), seen = {}, OFF = [[0, 0], [16, -12], [-16, -12], [16, 12], [-16, 12], [0, -22]];
    S.segs.forEach(function (sg, n) {
      var x = r.filter(function (z) { return z.s.id === sg.id; })[0]; if (!x) return;
      var key = f2(x.sc.A) + '-' + f2(x.sc.B), k2 = seen[key] = (seen[key] || 0) + 1, off = OFF[(k2 - 1) % OFF.length], on = fs && fs.s.id === sg.id;
      var cx = Math.min(W - R - 12, Math.max(L + 12, X(x.sc.B) + off[0])), cy = Math.min(H - B - 12, Math.max(T + 12, Y(x.sc.A) + off[1]));
      s += '<g><circle cx="' + cx + '" cy="' + cy + '" r="12" fill="' + (on ? '#0B6FA4' : '#fff') + '" stroke="#0B6FA4" stroke-width="2"/><text x="' + cx + '" y="' + (cy + 4) + '" font-size="12" font-weight="700" text-anchor="middle" fill="' + (on ? '#fff' : '#0B6FA4') + '">' + (n + 1) + '</text><title>' + esc(x.n) + '</title></g>';
    });
    return s + '</svg></div><ol class="tk-maplist">' + S.segs.map(function (sg, n) { var x = r.filter(function (z) { return z.s.id === sg.id; })[0]; return '<li value="' + (n + 1) + '">' + esc(segName(sg, n)) + (x ? ' <span class="muted">(' + QN[x.sc.q] + ')</span>' : ' <span class="muted">(not rated yet)</span>') + '</li>'; }).join('') + '</ol>';
  }

  /* ----- 2. Value proposition ----- */
  function vVp() {
    var fs = focusSeg();
    var h = '<h2>Value proposition: why they should buy from you</h2><p class="muted">Describe the focus segment first (left), then your offer (right). Mark the pains and gains that matter most as <b>High</b>; the fit check shows which of them your offer addresses. ' +
      (fs ? 'Focus segment: <b>' + esc(fs.n) + '</b>.' : 'Score your segments in step 2 first, or just fill in the canvas for the customers you have in mind.') + '</p>';
    h += '<div class="mk-canvas"><section class="mk-side cust"><h3>Customer profile' + (fs ? ': ' + esc(fs.n) : '') + '</h3>' + VPL.slice(0, 3).map(vpList).join('') + '</section>' +
      '<section class="mk-side offer"><h3>Your offer</h3>' + VPL.slice(3).map(vpList).join('') + '</section></div>';
    h += '<div class="ox-res" id="mk-fit">' + fitRes() + '</div>';
    var d = vpDefaults();
    h += '<h3 class="ak-h3">Your value proposition in one sentence</h3><p class="muted" style="font-size:14px">The grey text in each box is a suggestion taken from the canvas. <button type="button" class="tk-link" id="mk-vfill">Use the suggestions</button> copies them into the empty boxes; then edit the words until the sentence reads well and sounds like you. "Unlike" is optional.</p><div class="mk-sent">' +
      [['seg', 'For (segment)', 100], ['who', 'who (job or pain)', 140], ['offer', 'our (offer)', 100], ['ben', '(benefit)', 140], ['alt', 'unlike (the alternative)', 120]].map(function (f) {
        return '<div class="tk-field"><label for="mkv' + f[0] + '">' + f[1] + '</label><input id="mkv' + f[0] + '" data-vs="' + f[0] + '" maxlength="' + f[2] + '" value="' + esc(S.vp[f[0]]) + '" placeholder="' + esc(d[f[0]] || (f[0] === 'alt' ? 'e.g. doing it in-house, or a named competitor' : '')) + '"></div>';
      }).join('') + '</div><blockquote class="mk-vpq" id="mk-vps">' + sentHtml() + '</blockquote>';
    return h;
  }
  function vpList(l) {
    var k = l[0], a = S.vp[k], h = '<div class="mk-list" data-l="' + k + '"><h4>' + l[1] + ' <span class="hint">' + l[2] + '</span></h4>';
    a.forEach(function (it, i) {
      var lab = l[1].replace(/s$/, '').replace('Products and service', 'Product or service') + ' ' + (i + 1);
      h += '<div class="mk-it" data-c="' + it.id + '"><label class="visually-hidden" for="mkt' + it.id + '">' + esc(lab) + '</label><input id="mkt' + it.id + '" data-lt="' + k + '" maxlength="140" value="' + esc(it.t) + '" placeholder="' + esc(lab) + '">';
      if (l[3] === 'imp') h += '<label class="visually-hidden" for="mki' + it.id + '">Importance of ' + esc(lab.toLowerCase()) + '</label><select id="mki' + it.id + '" data-li="imp">' + ['h', 'm', 'l'].map(function (v) { return '<option value="' + v + '"' + (it.imp === v ? ' selected' : '') + '>' + IMP[v] + '</option>'; }).join('') + '</select>';
      if (l[3] === 'lp' || l[3] === 'lg') h += '<label class="visually-hidden" for="mkk' + it.id + '">' + (l[3] === 'lp' ? 'Which pain it relieves' : 'Which gain it creates') + '</label><select id="mkk' + it.id + '" data-li="link">' + linkOpts(l[3] === 'lp' ? 'pains' : 'gains', it.link) + '</select>';
      h += '<button type="button" class="tk-x" data-act="ldel" aria-label="Remove ' + esc(lab.toLowerCase()) + '">×</button></div>';
    });
    if (!a.length) h += '<p class="tk-empty">None yet.</p>';
    if (a.length < MAXL) h += '<button type="button" class="tk-link" data-act="ladd" data-l="' + k + '">+ Add</button>';
    return h + '</div>';
  }
  function linkOpts(k, cur) {
    var p = k === 'pains' ? 'Pain' : 'Gain';
    return '<option value="">' + (k === 'pains' ? 'Relieves which pain?' : 'Creates which gain?') + '</option>' + S.vp[k].map(function (z, i) { var t = z.t.trim(); return '<option value="' + z.id + '"' + (cur === z.id ? ' selected' : '') + '>' + esc(p + ' ' + (i + 1) + (t ? ': ' + (t.length > 40 ? t.slice(0, 39) + '…' : t) : '')) + '</option>'; }).join('');
  }
  function fitRes() {
    var f = fit();
    if (!f.top.length) return '<p class="tk-empty">Mark at least one pain or gain as High to run the fit check.</p>';
    var h = '<p><b>Fit check: ' + f.ok.length + ' of ' + f.top.length + ' high-importance pains and gains addressed (' + pct(f.score, 0) + ').</b></p><ul class="mk-fitl">' +
      f.top.map(function (o) { return '<li class="' + (o.by.length ? 'ok' : 'gap') + '"><span class="mk-fi" aria-hidden="true">' + (o.by.length ? '✓' : '!') + '</span><span><b>' + esc(o.lab) + ':</b> ' + esc(o.t) + '<small>' + (o.by.length ? 'Addressed by: ' + esc(o.by.map(function (r) { return r.t.trim(); }).join('; ')) : 'Gap: nothing in your offer addresses this yet.') + '</small></span></li>'; }).join('') + '</ul>';
    if (f.gaps.length) h += '<p class="muted" style="font-size:13.5px">Close a gap by adding a pain reliever or gain creator, or by changing the offer. If you cannot, say so honestly in sales conversations and lead with what you do well.</p>';
    return h;
  }
  function sentHtml() { var s = sentence(); return s ? esc(s) : '<span class="muted">Type in the boxes above, or use the suggestions, to build your sentence.</span>'; }
  function refreshVp(full) {
    var fr = byId('mk-fit'); if (fr) fr.innerHTML = fitRes();
    var sv = byId('mk-vps'); if (sv) sv.innerHTML = sentHtml();
    var d = vpDefaults(); ['seg', 'who', 'offer', 'ben'].forEach(function (k) { var el = byId('mkv' + k); if (el) el.placeholder = d[k] || ''; });
    if (full) [['rel', 'pains'], ['cre', 'gains']].forEach(function (p) { S.vp[p[0]].forEach(function (it) { var el = byId('mkk' + it.id); if (el) el.innerHTML = linkOpts(p[1], it.link); }); });
  }

  /* ----- 3. Pricing check ----- */
  function vPrice() {
    var p = S.pr;
    var h = '<h2>Pricing check: price with confidence</h2><p class="muted">Use one product, service or typical order. <b>Variable cost</b> is what each extra unit costs you: materials, purchased goods, freight, commissions, card fees. It does not include rent, salaries or other fixed costs. <a href="post/contribution-margin-and-break-even-for-smes">What a discount really costs</a>.</p>' +
      '<div class="ox-lg mk-pin"><div class="tk-field ox-wide"><label for="mkp-item">Product, service or order <span class="hint">what one unit is</span></label><input id="mkp-item" data-pt="item" maxlength="80" value="' + esc(p.item) + '" placeholder="e.g. Average order, one service call, one unit"></div>' +
      nf('mkp-price', 'data-p="price" min="0"', p.price, 'Current price ($)', 'per unit, before tax') +
      nf('mkp-vc', 'data-p="vc" min="0"', p.vc, 'Variable cost ($)', 'per unit') +
      nf('mkp-units', 'data-p="units" min="0"', p.units, 'Units a year', 'optional, for dollar totals') +
      nf('mkp-comp', 'data-p="comp" min="0"', p.comp, 'Competitor reference price ($)', 'optional: the buyer\'s next best option') +
      nf('mkp-ceil', 'data-p="ceil" min="0"', p.ceil, 'Customer value ceiling ($)', 'optional: what it is worth to the buyer') + '</div>' +
      '<div class="ox-res" id="mk-prres">' + prRes() + '</div>';
    h += '<h3 class="ak-h3">Price change scenarios</h3><p class="muted" style="font-size:14px">Enter a price change (a minus sign for a cut) and, if you can, the volume change you expect. The tool shows the volume that keeps total contribution the same, and what your guess would do to it. Pick the move you plan to make.</p>' +
      '<p class="tk-swipe">Swipe sideways to see all columns.</p><div class="mk-twrap"><table class="mk-t mk-sct"><thead><tr><th scope="col">Plan</th><th scope="col">Price change (%)</th><th scope="col">New price</th><th scope="col">Contribution per unit</th><th scope="col">Volume change that keeps contribution the same</th><th scope="col">Volume change you expect (%)</th><th scope="col">Contribution change at your guess</th></tr></thead><tbody>';
    p.sc.forEach(function (x, i) {
      h += '<tr data-i="' + i + '"><td><input type="radio" name="mk-pick" id="mkpk' + i + '" data-pk="' + i + '"' + (p.pick === i ? ' checked' : '') + ' aria-label="Plan scenario ' + (i + 1) + '"></td>' +
        '<td><input id="mksp' + i + '" data-sp="' + i + '" type="number" min="-50" max="50" step="any" value="' + esc(x.p) + '" aria-label="Price change, scenario ' + (i + 1) + ' (%)"></td>' +
        '<td class="num" id="mkso' + i + 'a"></td><td class="num" id="mkso' + i + 'b"></td><td class="num" id="mkso' + i + 'c"></td>' +
        '<td><input id="mksv' + i + '" data-sv="' + i + '" type="number" min="-100" max="500" step="any" value="' + esc(x.v) + '" aria-label="Volume change you expect, scenario ' + (i + 1) + ' (%)" placeholder="optional"></td><td class="num" id="mkso' + i + 'd"></td></tr>';
    });
    h += '</tbody></table></div><p class="muted" style="font-size:13px;margin-top:8px">Contribution is price minus variable cost. Fixed costs do not change with a small price move, so the change in total contribution is the change in profit. <button type="button" class="tk-link" id="mk-pclear">Clear the plan choice</button></p>';
    return h;
  }
  function prRes() {
    var o = price(), p = S.pr;
    if (!o.ok) return '<p class="tk-empty">Enter a price above $0 and its variable cost to start.</p>';
    if (!o.pos) return '<p class="ox-err"><b>The price is at or below the variable cost.</b> Every unit sold loses money before any fixed costs. Check the numbers, or treat a price rise as urgent.</p>';
    var k = [['Contribution per unit', money2(o.c)], ['Contribution margin', pct(o.cm)], ['Total contribution a year', o.tot !== null ? kmoney(o.tot) : '–'], ['Units a year', isN(p.units) ? d0(p.units) : '–']];
    var h = '<div class="ox-kpis">' + k.map(function (x, i) { return '<div' + (i === 1 ? ' class="big"' : '') + '><span>' + x[0] + '</span><b>' + x[1] + '</b></div>'; }).join('') + '</div>';
    var up = 0.05, dn = 0.05;
    h += '<div class="mk-form"><p><b>Price rise of p:</b> volume you can afford to lose = p ÷ (CM + p). A ' + pct(up, 0) + ' rise at your ' + pct(o.cm) + ' contribution margin can lose up to <b>' + pct(up / (o.cm + up)) + '</b> of volume and still earn the same contribution.</p>' +
      '<p><b>Price cut of d:</b> extra volume you must sell = d ÷ (CM − d). A ' + pct(dn, 0) + (o.cm > dn ? ' cut needs <b>' + pct(dn / (o.cm - dn)) + ' more volume</b> just to stand still.' : ' cut is at least as large as your contribution margin: it wipes out the contribution on every unit, so <b>no extra volume can make up for it</b>.') + '</p></div>';
    h += corridorHtml();
    return h;
  }
  function corridorHtml() {
    var c = corridor(); if (!c) return '';
    var pts = [['Cost floor', c.floor, 'fl'], ['Your price', c.cur, 'cu']];
    if (c.comp !== null) pts.push(['Competitor', c.comp, 'co']);
    if (c.ceil !== null) pts.push(['Value ceiling', c.ceil, 'ce']);
    var lo = Math.min.apply(null, pts.map(function (x) { return x[1]; })), hi = Math.max.apply(null, pts.map(function (x) { return x[1]; }));
    var pad = (hi - lo) * 0.08 || Math.max(1, hi * 0.1); lo = Math.max(0, lo - pad); hi += pad;
    var X = function (v) { return (v - lo) / (hi - lo) * 100; };
    var h = '<h3 class="ak-h3">Price corridor</h3><div class="mk-corr" role="img" aria-label="' + esc(pts.map(function (x) { return x[0] + ' ' + money2(x[1]); }).join(', ')) + '"><div class="mk-cbar">' +
      (c.ceil !== null && c.ceil > c.floor ? '<i class="band" style="left:' + X(c.floor) + '%;width:' + (X(c.ceil) - X(c.floor)) + '%"></i>' : '') +
      pts.map(function (x, i) { return '<span class="mk-mk m-' + x[2] + '" style="left:' + X(x[1]) + '%"><em class="' + (i % 2 ? 'dn' : 'up') + '">' + x[0] + '<b>' + money2(x[1]) + '</b></em></span>'; }).join('') + '</div></div><ul class="mk-cl">';
    if (c.ceil !== null && c.ceil <= c.floor) h += '<li class="ox-err">The value ceiling is at or below your variable cost: either the offer is not worth its cost to this buyer, or the value estimate is too low.</li>';
    else if (c.ceil !== null && c.cur > c.ceil) h += '<li class="ox-err">Your price is <b>' + money2(c.cur - c.ceil) + '</b> (' + pct((c.cur - c.ceil) / c.cur) + ') above the value ceiling you entered. Either the buyer values the offer more than you think, or you are at risk of losing them on price.</li>';
    else if (c.ceil !== null) h += '<li>Your price sits <b>' + pct((c.cur - c.floor) / (c.ceil - c.floor), 0) + '</b> of the way from the cost floor to the value ceiling. Room to the ceiling: <b>' + money2(c.ceil - c.cur) + '</b> (' + pct((c.ceil - c.cur) / c.cur) + ').</li>';
    if (c.comp !== null) h += '<li>You are <b>' + (Math.abs(c.cur - c.comp) < 0.005 ? 'level with' : pct(Math.abs(c.cur - c.comp) / c.comp) + (c.cur > c.comp ? ' above' : ' below')) + '</b> the competitor reference.</li>';
    if (c.comp !== null && c.comp <= c.floor) h += '<li>The competitor reference is at or below your variable cost: you cannot win on price alone here, so compete on the value proposition.</li>';
    if (c.comp !== null && c.ceil !== null && c.ceil <= c.comp && c.ceil > c.floor) h += '<li>The value ceiling is at or below the competitor reference, so there is no halfway point. Check the value estimate: buyers rarely pay a competitor more than the offer is worth to them.</li>';
    if (c.mid !== null) h += '<li>Halfway between the competitor reference and the value ceiling is <b>' + money2(c.mid) + '</b>, ' + (c.cur < c.mid ? pct((c.mid - c.cur) / c.cur) + ' above' : pct((c.cur - c.mid) / c.cur) + ' below') + ' your price. A common rule of thumb is to price between the two, sharing the extra value with the customer. It is a starting point to test, not a rule.</li>';
    if (c.comp === null && c.ceil === null) h += '<li class="muted">Add a competitor reference and a value ceiling to see the full corridor.</li>';
    return h + '</ul>';
  }
  function scOut() {
    var o = price(), p = S.pr;
    for (var i = 0; i < 4; i++) {
      var r = o.ok ? o.sc[i] : null, a = byId('mkso' + i + 'a'), b = byId('mkso' + i + 'b'), c = byId('mkso' + i + 'c'), d = byId('mkso' + i + 'd');
      if (!a) return;
      if (!r) { a.textContent = b.textContent = c.textContent = d.textContent = '–'; continue; }
      a.textContent = money2(r.P2); b.textContent = money2(r.c2);
      c.innerHTML = !o.pos ? '–' : r.be === null ? '<span class="ox-err">No volume is enough</span>' : esc(sgn(r.be, function (v) { return pct(v); }) + (r.beU !== null ? ' (' + sgn(r.beU, d0) + ' units)' : ''));
      d.innerHTML = !o.pos || r.cchg === null ? '<span class="muted">–</span>' : '<span class="' + (r.cchg >= 0 ? 'ox-money' : 'ox-err') + '">' + esc(r.dTot !== null ? sgn(r.dTot, money) + ' a year' : sgn(r.cchg, function (v) { return pct(v); })) + '</span>';
    }
  }

  /* ----- 4. Sales funnel ----- */
  function vFunnel() {
    var f = S.fn;
    var h = '<h2>Sales funnel: where deals leak</h2><p class="muted">Use the same period for every number, usually the last 12 months, from your CRM, quote log or a simple count. <a href="post/understanding-the-power-of-tofu-mofu-and-bofu-in-your-digital-marketing-strategy">The marketing funnel with real numbers</a>.</p>' +
      '<h3 class="ak-h3">Stages</h3><div class="mk-fcnt">' + STGN.map(function (s) { return nf('mkn' + s[0], 'data-n="' + s[0] + '" min="0" step="1"', f[s[0]], s[1], s[2]); }).join('') + '</div>' +
      '<h3 class="ak-h3">Your target conversion at each stage</h3><p class="muted" style="font-size:14px">Set your own targets, from your best year, your best salesperson or a goal you believe in. Leave one blank to skip it. The tool does not assume industry benchmarks.</p><div class="mk-fcnt three">' +
      [['tq', 0], ['tp', 1], ['tw', 2]].map(function (t) { return nf('mkn' + t[0], 'data-n="' + t[0] + '" min="0" max="100"', f[t[0]], STG[t[1]] + ' (%)', 'target'); }).join('') + '</div>' +
      '<h3 class="ak-h3">Deals and costs</h3><div class="mk-fcnt">' +
      nf('mkndeal', 'data-n="deal" min="0"', f.deal, 'Average deal size ($)', 'value of a won deal') + nf('mkncycle', 'data-n="cycle" min="0" step="1"', f.cycle, 'Sales cycle (days)', 'first contact to signed order') +
      nf('mknmkt', 'data-n="mkt" min="0"', f.mkt, 'Marketing cost ($)', 'in the same period: ads, events, website, staff time') + nf('mknsales', 'data-n="sales" min="0"', f.sales, 'Sales cost ($)', 'salaries, commissions, travel for new business') + '</div>' +
      '<h3 class="ak-h3">Customer lifetime value</h3><div class="ox-lg">' +
      nf('mknbuy', 'data-n="buy" min="0"', f.buy, 'Average purchase ($)', 'blank = deal size') + nf('mknfreq', 'data-n="freq" min="0"', f.freq, 'Purchases a year', 'per customer') +
      nf('mknmg', 'data-n="mg" min="0" max="100"', f.mg, 'Margin (%)', 'blank = contribution margin from step 4') + nf('mknret', 'data-n="ret" min="0" max="99"', f.ret, 'Customers kept each year (%)', 'retention') +
      nf('mknyrs', 'data-n="yrs" min="1" max="30" step="1"', f.yrs, 'Years to count', '1 to 30') + '</div>' +
      '<div class="ox-res" id="mk-fnres">' + fnRes() + '</div>';
    return h;
  }
  function fnRes() {
    var o = funnel(), f = S.fn;
    if (!o.ok && o.cac === null && o.ltv === undefined) return '<p class="tk-empty">Enter the number of leads (more than 0) to start.</p>';
    var h = '';
    if (o.ok) {
      var cnt = [f.leads, f.qual, f.prop, f.won], mx = f.leads;
      h += '<div class="mk-fun" role="img" aria-label="' + esc(STGN.map(function (s, i) { return s[1] + ' ' + (isN(cnt[i]) ? d0(cnt[i]) : 'not entered'); }).join(', ')) + '">' + STGN.map(function (s, i) {
        var v = isN(cnt[i]) ? cnt[i] : 0, w = mx > 0 ? Math.max(2, Math.min(100, v / mx * 100)) : 0;
        return '<div class="mk-fr' + (o.fix === i - 1 && i > 0 ? ' fix' : '') + '"><span class="lb">' + s[1] + '</span><span class="bt"><i style="width:' + w + '%"></i></span><b>' + (isN(cnt[i]) ? d0(cnt[i]) : '–') + '</b>' +
          (i > 0 ? '<small>' + (o.rates[i - 1] !== null ? pct(o.rates[i - 1]) : '–') + (o.tg[i - 1] !== null ? ' · target ' + pct(o.tg[i - 1], 0) : '') + '</small>' : '<small></small>') + '</div>';
      }).join('') + '</div>';
      o.warn.forEach(function (w) { h += '<p class="ox-err">' + esc(w) + '</p>'; });
      if (o.overall !== null) h += '<p>Overall, <b>' + pct(o.overall) + '</b> of leads become customers' + (o.rev !== null ? ', worth <b>' + kmoney(o.rev) + '</b> in won deals' : '') + (isN(f.cycle) ? ', after about <b>' + d0(f.cycle) + ' days</b>' : '') + '.</p>';
      if (o.mode === 'target') h += '<div class="mk-fixb"><b>Fix first: ' + STG[o.fix] + '</b> (' + pct(o.rates[o.fix]) + ' now, your target ' + pct(o.tg[o.fix], 0) + '). Reaching it, with the other stages unchanged, adds about <b>' + (Math.round(o.extra * 10) / 10).toLocaleString('en-CA') + ' customers</b> in the same period' + (o.extraRev !== null ? ', or <b>' + kmoney(o.extraRev) + '</b> in won deals' : '') + '. ' + esc(FIX[o.fix]) + '</div>';
      else if (o.mode === 'ontarget') h += '<div class="mk-fixb">Every stage with a target is at or above it. Raise a target, or put the effort into more leads in your focus segment.</div>';
      else if (o.mode === 'below') h += '<div class="mk-fixb"><b>Fix first: ' + STG[o.fix] + '</b> (' + pct(o.rates[o.fix]) + ' now, your target ' + pct(o.tg[o.fix], 0) + '): the stage furthest below its target. Another stage converts at 0% or has no count, so the tool cannot say how many customers one fix adds on its own; work on both. ' + esc(FIX[o.fix]) + '</div>';
      else if (o.mode === 'lowest') h += '<div class="mk-fixb"><b>Biggest drop: ' + STG[o.fix] + '</b> (' + pct(o.rates[o.fix]) + '). Set targets above to see which stage would add the most customers. ' + esc(FIX[o.fix]) + '</div>';
      else if (o.mode === 'check') h += '<div class="mk-fixb">Correct the counts above before choosing a stage to fix: each stage should be no larger than the one before it.</div>';
    }
    var k = [['Customer acquisition cost (CAC)', o.cac !== null ? money(o.cac) : '–', 'marketing + sales cost ÷ new customers'],
      ['Customer lifetime value (LTV)', o.ltv !== undefined ? money(o.ltv) : '–', o.ltv !== undefined ? 'over ' + f.yrs + ' years, ' + (o.mSrc === 'price' ? 'step 4 margin ' : '') + pct(o.m) : 'needs purchase, frequency, margin and retention'],
      ['LTV:CAC', o.ratio !== null && o.ratio !== undefined ? f2(o.ratio) + ' : 1' : '–', 'rule of thumb: 3 : 1 or better'],
      ['CAC payback', o.pay !== null && o.pay !== undefined ? (Math.round(o.pay * 10) / 10).toFixed(1) + ' months' : '–', 'months of margin to earn back CAC']];
    if (o.cost !== null && o.cac === null) h += '<p class="muted" style="font-size:14px">CAC needs at least one new customer won in the same period.</p>';
    h += '<div class="ox-kpis mk-kpis">' + k.map(function (x, i) { return '<div' + (i === 2 ? ' class="big"' : '') + '><span>' + x[0] + '</span><b>' + x[1] + '</b><small>' + x[2] + '</small></div>'; }).join('') + '</div>';
    if (o.ltv !== undefined) h += '<div class="mk-form"><p><b>LTV</b> = purchase × purchases a year × margin × (1 − r<sup>N</sup>) ÷ (1 − r), where r is the share of customers kept each year and N the years counted. Year 1 counts in full; each later year counts only the customers still kept (r, r<sup>2</sup> and so on). ' + money2(o.buy) + ' × ' + (Math.round(f.freq * 100) / 100) + ' × ' + pct(o.m) + ' = <b>' + money(o.ym) + '</b> of margin a year; with ' + pct(o.r, 0) + ' kept each year, a new customer is worth about <b>' + f2(o.fac) + ' years</b> of it over ' + f.yrs + ' year' + (f.yrs === 1 ? '' : 's') + '. Not discounted for the time value of money.</p></div>';
    if (o.ratio !== null && o.ratio !== undefined) h += '<p>' + (o.ratio >= 3 ? 'At <b>' + f2(o.ratio) + ' : 1</b>, each customer earns back what it cost to win several times over.' : o.ratio >= 1 ? 'At <b>' + f2(o.ratio) + ' : 1</b>, customers pay back what they cost to win, but with little room: below the common 3 : 1 rule of thumb. Raise conversion, keep customers longer or cut the cost of winning them.' : '<span class="ox-err">At <b>' + f2(o.ratio) + ' : 1</b>, a new customer earns back less than it cost to win.</span> Fix this before spending more on marketing.') + ' The 3 : 1 figure is a rule of thumb, not a benchmark for your industry.</p>';
    return h;
  }

  /* ----- 5. Market plan ----- */
  function sugs() {
    var fs = focusSeg(), f = fit(), pk = pickSc(), fn = funnel(), a = [];
    if (fs) a.push('Build a list of 40 target accounts in ' + fs.n + ' and book first meetings');
    if (f.gaps.length) a.push('Close the gap: ' + f.gaps[0].t);
    if (pk && pk.r && pk.r.p) a.push('Roll out the ' + Math.abs(pk.r.p) + '% price ' + (pk.r.p > 0 ? 'increase with 30 days\' notice and a sales script' : 'cut only where it wins volume you can serve'));
    if (fn.fix > -1) a.push(['Reply to every enquiry within one working day and qualify it with two questions', 'Hold a needs call or site visit before every quote', 'Follow up every quote within two working days and review every loss'][fn.fix]);
    a.push('Put the value proposition on the website, proposals and sales scripts');
    return a.filter(function (t) { return !S.acts.some(function (x) { return x.text.trim().toLowerCase() === t.toLowerCase(); }); }).map(function (t) { return t.slice(0, 160); });
  }
  function kpis() {
    var fn = funnel(), pc = price(), pk = pickSc(), fs = focusSeg(), k = [];
    if (fn.fix > -1 && fn.rates[fn.fix] !== null) k.push([STG[fn.fix] + ' conversion', pct(fn.rates[fn.fix]), fn.tg[fn.fix] !== null ? pct(fn.tg[fn.fix], 0) : 'set a target']);
    if (isN(S.fn.won)) k.push(['New customers won', d0(S.fn.won), fn.extra !== null ? d0(S.fn.won + fn.extra) : 'track monthly']);
    if (fn.cac !== null) k.push(['Customer acquisition cost', money(fn.cac), 'track monthly']);
    if (fn.ratio !== null && fn.ratio !== undefined) k.push(['LTV:CAC', f2(fn.ratio) + ' : 1', '3 : 1 (rule of thumb)']);
    if (pc.ok && pc.pos) k.push(['Contribution per unit' + (S.pr.item ? ' (' + S.pr.item + ')' : ''), money2(pc.c), pk && pk.r ? money2(pk.r.c2) + ' after the price move' : 'hold or improve']);
    if (fs) k.push(['Share of new customers from ' + fs.n, 'measure it', 'rising each quarter']);
    return k;
  }
  function actions() { return S.acts.filter(function (a) { return a.text.trim(); }); }
  function vPlan() {
    if (!hasReport()) return '<h2>Market plan</h2><p class="tk-empty">Fill in at least one of the four tools first: score a segment, fill in the canvas, enter a price, or enter your funnel counts.</p>';
    var b = S.biz, fs = focusSeg(), r = ranked(), f = fit(), pc = price(), pk = pickSc(), fn = funnel(), c = corridor(), sent = sentence();
    var h = '<h2>Your market plan</h2><p class="muted">Everything on one page. Add three to five actions with an owner and a due date below. Go back to any step to change it; it is saved in this browser.</p>' +
      '<div class="tk-sop"><div class="sop-head"><div><div class="ttl">Market Plan</div><div class="co">' + esc(b.name || 'Your business') + (b.industry ? ' · ' + esc(b.industry) : '') + ' · ' + new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long' }) + '</div></div><img src="assets/img/chmltech-logo.png" alt="Chmltech"></div>';
    h += '<div class="sop-goal"><div class="lb">Value proposition</div><p>' + (sent ? esc(sent) : 'Not written yet. Build it in step 3.') + '</p></div><div class="ox-pb">';
    h += '<div class="sop-sec"><h3>Focus segment</h3>' + (fs ? '<p><b>' + esc(fs.n) + '</b> <span class="mk-q q-' + fs.sc.q + '">' + QN[fs.sc.q] + '</span></p><p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><thead><tr><th scope="col">Segment</th><th scope="col">Attract.</th><th scope="col">Ability</th><th scope="col">Score</th></tr></thead><tbody>' +
      r.map(function (x) { return '<tr><th scope="row">' + esc(x.n) + '</th><td>' + f2(x.sc.A) + '</td><td>' + f2(x.sc.B) + '</td><td>' + (Math.round(x.sc.P * 10) / 10).toFixed(1) + '</td></tr>'; }).join('') + '</tbody></table></div>' : '<p class="tk-empty">No segments scored.</p>') + '</div>';
    h += '<div class="sop-sec"><h3>Value proposition fit</h3>' + (f.top.length ? '<p><b>' + f.ok.length + ' of ' + f.top.length + '</b> high-importance pains and gains addressed (' + pct(f.score, 0) + ').</p>' + (f.gaps.length ? '<p>Gaps: ' + esc(f.gaps.map(function (g) { return g.t; }).join('; ')) + '</p>' : '<p>No gaps among the high-importance items.</p>') : '<p class="tk-empty">No high-importance pains or gains marked.</p>') + '</div>';
    h += '<div class="sop-sec"><h3>Price</h3>' + (pc.ok ? (pc.pos ? '<p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><tbody><tr><th scope="row">' + esc(S.pr.item || 'Current price') + '</th><td>' + money2(S.pr.price) + '</td></tr><tr><th scope="row">Contribution margin</th><td>' + pct(pc.cm) + ' (' + money2(pc.c) + ' a unit)</td></tr>' +
      (c && c.comp !== null ? '<tr><th scope="row">Competitor reference</th><td>' + money2(c.comp) + '</td></tr>' : '') + (c && c.ceil !== null ? '<tr><th scope="row">Value ceiling</th><td>' + money2(c.ceil) + '</td></tr>' : '') +
      '<tr><th scope="row">Price move</th><td>' + (pk && pk.r ? priceMove(pk.r) : 'None chosen yet') + '</td></tr></tbody></table></div>' : '<p class="ox-err">The price is at or below the variable cost.</p>') : '<p class="tk-empty">Not used.</p>') + '</div>';
    h += '<div class="sop-sec"><h3>Sales funnel</h3>' + (fn.ok || fn.cac !== null || fn.ltv !== undefined ? '<p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><tbody>' +
      (fn.ok ? STG.map(function (s, i) { return '<tr><th scope="row">' + s + '</th><td>' + (fn.rates[i] !== null ? pct(fn.rates[i]) : '–') + (fn.tg[i] !== null ? ' (target ' + pct(fn.tg[i], 0) + ')' : '') + '</td></tr>'; }).join('') : '') +
      '<tr><th scope="row">CAC</th><td>' + (fn.cac !== null ? money(fn.cac) : '–') + '</td></tr><tr><th scope="row">LTV</th><td>' + (fn.ltv !== undefined ? money(fn.ltv) : '–') + '</td></tr><tr><th scope="row">LTV:CAC</th><td>' + (fn.ratio !== null && fn.ratio !== undefined ? f2(fn.ratio) + ' : 1' : '–') + '</td></tr></tbody></table></div>' +
      (fn.fix > -1 ? '<p class="ox-sum"><b>Fix first:</b> ' + STG[fn.fix] + (fn.extra !== null ? ' (+' + (Math.round(fn.extra * 10) / 10).toLocaleString('en-CA') + ' customers at target)' : '') + '</p>' : '') : '<p class="tk-empty">Not used.</p>') + '</div>';
    h += '<div class="sop-sec ox-span"><h3>Actions <span class="hint" style="text-transform:none;letter-spacing:0;font-weight:400">(three to five)</span></h3><div id="mk-acts">' + actsHtml() + '</div></div>';
    var kk = kpis();
    h += '<div class="sop-sec ox-span"><h3>KPIs to track</h3>' + (kk.length ? '<p class="ox-stw-note">Swipe sideways to see all columns.</p><div class="ox-stw"><table class="ox-st"><thead><tr><th scope="col">KPI</th><th scope="col">Now</th><th scope="col">Target</th></tr></thead><tbody>' + kk.map(function (x) { return '<tr><th scope="row">' + esc(x[0]) + '</th><td>' + esc(x[1]) + '</td><td>' + esc(x[2]) + '</td></tr>'; }).join('') + '</tbody></table></div>' : '<p class="tk-empty">KPIs appear as you fill in the tools.</p>') + '</div>';
    h += '<div class="sop-sec ox-span"><h3>The next 90 days</h3><ol class="ox-90">' + nextDays().map(function (x) { return '<li><b>' + x[0] + ':</b> ' + esc(x[1]) + '</li>'; }).join('') + '</ol></div>';
    return h + '</div><div class="sop-foot"><span>Made with the Chmltech Market &amp; Customer Toolkit · chmltech.com/market-customer-toolkit</span><span>Review at day 90</span></div></div>';
  }
  function priceMove(r) { return (r.p > 0 ? '+' : r.p < 0 ? '−' : '') + Math.abs(r.p) + '% to ' + money2(r.P2) + (r.be !== null ? (r.p > 0 ? '; can lose up to ' + pct(-r.be) + ' of volume' : r.p < 0 ? '; needs ' + pct(r.be) + ' more volume' : '') : r.p < 0 ? '; no volume is enough' : ''); }
  function nextDays() {
    var fs = focusSeg(), pk = pickSc(), fn = funnel();
    return [['Days 1–30', 'Agree the focus segment and the value proposition with the team' + (fs ? ' (' + fs.n + ')' : '') + ', and put the sentence into the website, proposals and sales scripts. Start the actions above.'],
      ['Days 31–60', (pk && pk.r && pk.r.p > 0 ? 'Give customers notice of the ' + pk.r.p + '% price increase and brief the sales team on how to explain it. ' : 'Test your pricing on new quotes before changing list prices. ') + (fn.fix > -1 ? 'Work on the ' + STG[fn.fix].toLowerCase() + ' stage and count it every week.' : 'Start counting leads, proposals and wins every week.')],
      ['Days 61–90', 'Compare the KPIs with the start, re-score the segments with what you have learned, and update this plan for the next quarter.']];
  }
  function actsHtml() {
    var h = '';
    S.acts.forEach(function (a, i) {
      h += '<div class="fh-act mk-act" data-c="' + a.id + '"><div class="tk-field"><label for="mka' + a.id + '">Action ' + (i + 1) + '</label><input id="mka' + a.id + '" data-a="text" maxlength="160" value="' + esc(a.text) + '" placeholder="e.g. Book site walks with 10 target accounts"></div>' +
        '<div class="tk-field"><label for="mko' + a.id + '">Owner</label><input id="mko' + a.id + '" data-a="owner" maxlength="80" value="' + esc(a.owner) + '"></div>' +
        '<div class="tk-field"><label for="mkd' + a.id + '">Due</label><input id="mkd' + a.id + '" data-a="due" maxlength="40" value="' + esc(a.due) + '"></div>' +
        '<button type="button" class="tk-x" data-act="adel" aria-label="Remove action ' + (i + 1) + '">×</button></div>';
    });
    if (S.acts.length < MAXA) {
      var sg = sugs();
      h += '<button type="button" class="ox-addbtn sm" data-act="aadd">+ Add an action</button>';
      if (sg.length) h += '<div class="ox-sug"><span class="lb">Suggestions:</span>' + sg.map(function (t, i) { return '<button type="button" data-act="sug" data-s="' + i + '">' + esc(t) + '</button>'; }).join('') + '</div>';
    } else h += '<p class="muted" style="font-size:13.5px">Five actions is the most for one plan. Finish one before adding another.</p>';
    var n = actions().length;
    if (n < 3) h += '<p class="mk-anote">' + (n ? 'Add ' + (3 - n) + ' more to reach three.' : 'No actions yet. Add three to five, or click a suggestion.') + '</p>';
    return h;
  }

  /* ---------- Events ---------- */
  function go(n) {
    S.done[S.step] = true; S.step = Math.max(0, Math.min(STEPS.length - 1, n)); render();
    var top = byId('toolkit'); if (top && top.scrollIntoView) top.scrollIntoView({ behavior: 'smooth', block: 'start' });
    var h = $('#mk-pane h2'); if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
    announce('Step ' + (S.step + 1) + ' of ' + STEPS.length + ': ' + STEPS[S.step]);
  }
  function rowKey(el) { var r = el.closest('[data-c]'); return r ? r.getAttribute('data-c') : null; }
  function seg(id) { return S.segs.filter(function (s) { return s.id === id; })[0]; }
  function hasData() { return !!(S.biz.name || S.segs.length || vpUsed() || isN(S.pr.price) || isN(S.pr.vc) || Object.keys(NLIM).some(function (k) { return k !== 'yrs' && isN(S.fn[k]); }) || S.acts.length); }
  var armT = {};
  function arm(btn, label, armed) {
    if (btn.getAttribute('data-sure') === '1') { clearTimeout(armT[btn.id]); btn.textContent = label; btn.removeAttribute('data-sure'); return true; }
    btn.textContent = armed; btn.setAttribute('data-sure', '1');
    armT[btn.id] = setTimeout(function () { btn.textContent = label; btn.removeAttribute('data-sure'); }, 4000);
    return false;
  }
  function refreshSeg() { var el = byId('mk-segres'); if (el) el.innerHTML = segRes(); }
  function refreshPr() { var el = byId('mk-prres'); if (el) el.innerHTML = prRes(); scOut(); }
  function refreshFn() { var el = byId('mk-fnres'); if (el) el.innerHTML = fnRes(); }
  function refreshActs(focusSel) { var el = byId('mk-acts'); if (el) el.innerHTML = actsHtml(); if (focusSel) { var f = root.querySelector(focusSel); if (f) f.focus(); } }
  root.addEventListener('click', function (e) {
    var t = e.target.closest('button'); if (!t) return;
    var a = t.getAttribute('data-act'), k = rowKey(t);
    if (t.hasAttribute('data-go')) return go(+t.getAttribute('data-go'));
    if (t.id === 'mk-next') return go(S.step + 1);
    if (t.id === 'mk-back') return go(S.step - 1);
    if (t.id === 'mk-example') { if (!hasData() || arm(t, 'Try it with an example', 'Click again to replace your answers')) { S = example(); render(); announce('Example loaded'); } return; }
    if (t.id === 'mk-reset') { if (arm(t, 'Start over', 'Click again to clear everything')) { S = blank(); render(); announce('All answers cleared'); } return; }
    if (t.id === 'mk-wreset') { Object.keys(DEFW).forEach(function (w) { S.w[w] = DEFW[w]; var el = byId('mkw' + w); if (el) el.value = DEFW[w]; }); save(); refreshSeg(); announce('Weights reset'); return; }
    if (t.id === 'mk-vfill') { var dd = vpDefaults(), nfill = 0; ['seg', 'who', 'offer', 'ben'].forEach(function (k2) { if (!S.vp[k2].trim() && dd[k2]) { S.vp[k2] = str(dd[k2], { seg: 100, who: 140, offer: 100, ben: 140 }[k2]); var el = byId('mkv' + k2); if (el) el.value = S.vp[k2]; nfill++; } }); save(); refreshVp(false); announce(nfill ? 'Suggestions copied into ' + nfill + ' empty box' + (nfill > 1 ? 'es' : '') + '. Edit them so the sentence reads well.' : 'No empty boxes with a suggestion to fill.'); return; }
    if (t.id === 'mk-pclear') { S.pr.pick = ''; [0, 1, 2, 3].forEach(function (i) { var r = byId('mkpk' + i); if (r) r.checked = false; }); save(); announce('No price move chosen'); return; }
    if (a === 'segadd' && S.segs.length < MAXS) {
      var ns = { id: nid(), name: '', size: '', r: {} }; CRIT.forEach(function (c) { ns.r[c[0]] = ''; }); S.segs.push(ns); render();
      var f = byId('mksn' + ns.id); if (f) f.focus(); announce('Segment ' + S.segs.length + ' added'); return;
    }
    if (a === 'segdel' && k) {
      S.segs = S.segs.filter(function (s) { return s.id !== k; }); if (S.focus === k) S.focus = ''; render();
      var ab = $('[data-act="segadd"]') || $('#mk-segl input'); if (ab) ab.focus(); announce('Segment removed'); return;
    }
    if (a === 'ladd') {
      var l = t.getAttribute('data-l'), def = VPL.filter(function (x) { return x[0] === l; })[0];
      if (!def || S.vp[l].length >= MAXL) return;
      var it = { id: nid(), t: '' }; if (def[3] === 'imp') it.imp = 'm'; if (def[3] === 'lp' || def[3] === 'lg') it.link = '';
      S.vp[l].push(it); render(); var fi = byId('mkt' + it.id); if (fi) fi.focus(); announce('Item added to ' + def[1].toLowerCase()); return;
    }
    if (a === 'ldel' && k) {
      var box = t.closest('[data-l]'), lk = box ? box.getAttribute('data-l') : '';
      if (!own(S.vp, lk) || !Array.isArray(S.vp[lk])) return;
      S.vp[lk] = S.vp[lk].filter(function (z) { return z.id !== k; });
      if (lk === 'pains') S.vp.rel.forEach(function (z) { if (z.link === k) z.link = ''; });
      if (lk === 'gains') S.vp.cre.forEach(function (z) { if (z.link === k) z.link = ''; });
      render(); var ad = root.querySelector('[data-act="ladd"][data-l="' + lk + '"]'); if (ad) ad.focus(); announce('Item removed'); return;
    }
    if ((a === 'aadd' || a === 'sug') && S.acts.length < MAXA) {
      var txt = a === 'sug' ? (sugs()[+t.getAttribute('data-s')] || '') : '';
      var na = { id: nid(), text: txt, owner: '', due: '' }; S.acts.push(na); save();
      refreshActs(a === 'sug' ? '#mko' + na.id : '#mka' + na.id); announce('Action added' + (txt ? ': ' + txt : '')); return;
    }
    if (a === 'adel' && k) { S.acts = S.acts.filter(function (x) { return x.id !== k; }); save(); refreshActs('[data-act="aadd"]'); announce('Action removed'); }
  });
  function bad(t, keep, msg) { t.value = keep === undefined ? '' : keep; announce(msg); }
  function numIn(t, prev, lo, hi, int, msg) {
    if (t.validity && t.validity.badInput) { bad(t, prev, 'Enter digits only, for example 1200, with no commas, spaces or $ sign. Kept the previous value.'); return null; }
    var v = num(t.value, lo, hi, int);
    if (t.value !== '' && v === '') { bad(t, prev, msg); return null; }
    if (v !== '' && String(v) !== t.value) t.value = v;
    return { v: v };
  }
  root.addEventListener('change', function (e) {
    var t = e.target, k = rowKey(t);
    if (t.hasAttribute('data-b')) { var bf = t.getAttribute('data-b'); if (bf === 'name') S.biz.name = str(t.value, 120); else if (bf === 'industry') S.biz.industry = INDS.indexOf(t.value) > -1 ? t.value : ''; else if (bf === 'size') S.biz.size = SIZES.indexOf(t.value) > -1 ? t.value : ''; else if (bf === 'model') S.biz.model = MODELS.indexOf(t.value) > -1 ? t.value : ''; save(); return; }
    if (t.hasAttribute('data-sf') && k) {
      var s = seg(k), sf = t.getAttribute('data-sf'); if (!s) return;
      if (sf === 'name') { s.name = str(t.value, 80); save(); refreshSeg(); return; }
      if (sf === 'size') { var sv = numIn(t, s.size, 0, 1e12, 0, 'Enter a yearly spend of $0 or more; kept the previous value.'); if (!sv) return; s.size = sv.v; save(); refreshSeg(); return; }
      if (CRIT.some(function (c) { return c[0] === sf; })) { s.r[sf] = num(t.value, 1, 5, 1); save(); refreshSeg(); var sc = segScore(s); if (sc) announce(segName(s, S.segs.indexOf(s)) + ': ' + QN[sc.q] + ', score ' + (Math.round(sc.P * 10) / 10).toFixed(1)); }
      return;
    }
    if (t.hasAttribute('data-w')) {
      var wk = t.getAttribute('data-w'); if (!own(DEFW, wk)) return;
      var wv = numIn(t, S.w[wk], 0, 100, 1, 'Weights are whole numbers from 0 to 100; kept the previous value.'); if (!wv) return;
      S.w[wk] = wv.v === '' ? DEFW[wk] : wv.v; t.value = S.w[wk]; save(); refreshSeg(); return;
    }
    if (t.id === 'mk-focus') { var fv = t.value; S.focus = okId(fv) && S.segs.some(function (z) { return z.id === fv; }) ? fv : ''; save(); refreshSeg(); var fs = focusSeg(); announce('Focus segment: ' + (fs ? fs.n : 'none')); var fe = byId('mk-focus'); if (fe) fe.focus(); return; }
    if (t.hasAttribute('data-lt') && k) { var lt = t.getAttribute('data-lt'), it = own(S.vp, lt) && vpItem(lt, k); if (it) { it.t = str(t.value, 140); save(); refreshVp(lt === 'pains' || lt === 'gains'); } return; }
    if (t.hasAttribute('data-li') && k) {
      var box = t.closest('[data-l]'), lk = box ? box.getAttribute('data-l') : '', itm = own(S.vp, lk) && Array.isArray(S.vp[lk]) ? vpItem(lk, k) : null; if (!itm) return;
      if (t.getAttribute('data-li') === 'imp') itm.imp = /^[hml]$/.test(t.value) ? t.value : 'm';
      else { var tg = lk === 'rel' ? 'pains' : 'gains'; itm.link = okId(t.value) && vpItem(tg, t.value) ? t.value : ''; }
      save(); refreshVp(false); var ff = fit(); announce('Fit check: ' + ff.ok.length + ' of ' + ff.top.length + ' addressed'); return;
    }
    if (t.hasAttribute('data-vs')) { var vs = t.getAttribute('data-vs'); if (['seg', 'who', 'offer', 'ben', 'alt'].indexOf(vs) < 0) return; S.vp[vs] = str(t.value, { seg: 100, who: 140, offer: 100, ben: 140, alt: 120 }[vs]); save(); refreshVp(false); return; }
    if (t.hasAttribute('data-pt')) { S.pr.item = str(t.value, 80); save(); return; }
    if (t.hasAttribute('data-p')) {
      var pf = t.getAttribute('data-p'); if (!own(PLIM, pf)) return;
      var pv = numIn(t, S.pr[pf], PLIM[pf][0], PLIM[pf][1], 0, 'Enter an amount of 0 or more; kept the previous value.'); if (!pv) return;
      S.pr[pf] = pv.v; save(); refreshPr(); var o = price(); if (o.ok && o.pos) announce('Contribution margin ' + pct(o.cm)); return;
    }
    if (t.hasAttribute('data-sp') || t.hasAttribute('data-sv')) {
      var isP = t.hasAttribute('data-sp'), si = parseInt(t.getAttribute(isP ? 'data-sp' : 'data-sv'), 10); if (!(si >= 0 && si < 4)) return;
      var cur = S.pr.sc[si], r = numIn(t, isP ? cur.p : cur.v, isP ? -50 : -100, isP ? 50 : 500, 0, isP ? 'Price change must be from −50 to 50 (%); kept the previous value.' : 'Expected volume change must be from −100 to 500 (%); kept the previous value.'); if (!r) return;
      if (isP) { if (r.v === '') { t.value = cur.p; announce('A price change is needed for each row; kept the previous value.'); return; } cur.p = r.v; } else cur.v = r.v;
      save(); refreshPr(); var ps = price(); if (ps.ok && ps.pos && ps.sc[si].be !== null) announce('Scenario ' + (si + 1) + ': volume change that keeps contribution the same ' + sgn(ps.sc[si].be, function (v) { return pct(v); })); return;
    }
    if (t.hasAttribute('data-pk')) { var pi = parseInt(t.getAttribute('data-pk'), 10); if (pi >= 0 && pi < 4) { S.pr.pick = pi; save(); announce('Scenario ' + (pi + 1) + ' added to your plan'); } return; }
    if (t.hasAttribute('data-n')) {
      var nk = t.getAttribute('data-n'); if (!own(NLIM, nk)) return; var L = NLIM[nk];
      var nv = numIn(t, S.fn[nk], L[0], L[1], L[2], 'Enter ' + (L[2] ? 'a whole number' : 'a number') + ' from ' + L[0] + ' to ' + d0(L[1]) + '; kept the previous value.'); if (!nv) return;
      S.fn[nk] = nk === 'yrs' && nv.v === '' ? 5 : nv.v; if (nk === 'yrs') t.value = S.fn.yrs; save(); refreshFn();
      var fo = funnel(); if (fo.mode === 'target') announce('Fix first: ' + STG[fo.fix]); else if (fo.ratio !== null && fo.ratio !== undefined) announce('LTV to CAC ' + f2(fo.ratio) + ' to 1'); return;
    }
  });
  root.addEventListener('input', function (e) {
    var t = e.target, k = rowKey(t);
    if (t.getAttribute('data-b') === 'name') { S.biz.name = str(t.value, 120); save(); return; }
    if (t.getAttribute('data-sf') === 'name' && k) { var s = seg(k); if (s) { s.name = str(t.value, 80); save(); } return; }
    if (t.hasAttribute('data-lt') && k) { var lt = t.getAttribute('data-lt'), it = own(S.vp, lt) && Array.isArray(S.vp[lt]) ? vpItem(lt, k) : null; if (it) { it.t = str(t.value, 140); save(); } return; }
    if (t.hasAttribute('data-vs')) { var vs = t.getAttribute('data-vs'); if (['seg', 'who', 'offer', 'ben', 'alt'].indexOf(vs) > -1) { S.vp[vs] = str(t.value, { seg: 100, who: 140, offer: 100, ben: 140, alt: 120 }[vs]); save(); var sv = byId('mk-vps'); if (sv) sv.innerHTML = sentHtml(); } return; }
    if (t.hasAttribute('data-pt')) { S.pr.item = str(t.value, 80); save(); return; }
    if (t.hasAttribute('data-a') && k) { var x = S.acts.filter(function (z) { return z.id === k; })[0], f = t.getAttribute('data-a'); if (x && (f === 'text' || f === 'owner' || f === 'due')) { x[f] = str(t.value, { text: 160, owner: 80, due: 40 }[f]); save(); } }
  });

  /* ---------- Example (fictional; Pacific Harbour Supply from the Profitability and Working capital series) ---------- */
  function example() {
    var x = blank();
    x.biz = { name: 'Pacific Harbour Supply (example)', industry: 'Distribution and wholesale', size: '10–49', model: 'Business to business (B2B)' };
    var sg = [['Food and beverage processors', 18000000, [4, 4, 4, 3, 3, 4]], ['Construction contractors', 40000000, [5, 3, 2, 2, 4, 3]], ['Sawmills and pulp mills', 25000000, [4, 1, 3, 3, 3, 3]],
      ['Port and marine terminals', 12000000, [3, 4, 4, 4, 2, 3]], ['Municipal and institutional buyers', 15000000, [3, 2, 2, 2, 2, 2]], ['Machine shops and trades (walk-in)', 8000000, [2, 3, 3, 2, 4, 4]]];
    x.segs = sg.map(function (s, i) { var o = { id: 'xs' + (i + 1), name: s[0], size: s[1], r: {} }; CRIT.forEach(function (c, j) { o.r[c[0]] = s[2][j]; }); return o; });
    var L = function (a, extra) { return a.map(function (t, i) { var o = { id: 'x' + extra + (i + 1), t: t[0] }; if (t.length > 1) o[extra === 'r' || extra === 'c' ? 'link' : 'imp'] = t[1]; return o; }); };
    x.vp.jobs = L([['Keep production lines running through every shift'], ['Pass food safety and WorkSafeBC audits'], ['Control maintenance and supplies spending across the plant']], 'j');
    x.vp.pains = L([['A missing spare part stops a line', 'h'], ['Staff waste time on small orders and invoices', 'h'], ['PPE goes missing or runs out', 'm'], ['Proving parts and lubricants are food-grade for audits', 'h']], 'p');
    x.vp.gains = L([['Critical spares always on the shelf', 'h'], ['Usage reports by cost centre for audits and budgets', 'h'], ['Fewer suppliers to manage', 'm']], 'g');
    x.vp.offers = L([['On-site vending machines for PPE and consumables'], ['Vendor-managed inventory: we count and refill weekly'], ['Next-day delivery across the Lower Mainland']], 'o');
    x.vp.rel = L([['Weekly count and refill of critical spares', 'xp1'], ['One consolidated invoice a month', 'xp2'], ['Vending machines issue PPE by employee badge', 'xp3']], 'r');
    x.vp.cre = L([['Min/max levels set with the maintenance lead', 'xg1'], ['Monthly usage report by person and cost centre', 'xg2']], 'c');
    x.vp.seg = 'Lower Mainland food and beverage plants'; x.vp.who = 'lose production when a spare part or PPE runs out';
    x.vp.offer = 'vending and vendor-managed stock program'; x.vp.ben = 'keeps critical spares and PPE on site, counted and refilled every week';
    x.vp.alt = 'online and big-box suppliers that ship only when you remember to order';
    x.pr = { item: 'Average order', price: 500, vc: 400, units: 40000, comp: 490, ceil: 560, sc: [{ p: 2, v: -1 }, { p: 3, v: -3 }, { p: 5, v: -15 }, { p: -5, v: 10 }], pick: 1 };
    x.fn = { leads: 600, qual: 240, prop: 120, won: 36, deal: 24000, cycle: 75, mkt: 78000, sales: 210000, tq: 40, tp: 60, tw: 40, buy: 500, freq: 48, mg: '', ret: 85, yrs: 5 };
    x.acts = [{ id: 'xa1', text: 'Build a list of 40 food and beverage plants and book 10 site walks', owner: 'Sales manager', due: '31 January' },
      { id: 'xa2', text: 'Roll out the 3% price increase with 30 days\' notice and a sales script', owner: 'Owner', due: '1 March' },
      { id: 'xa3', text: 'Follow up every quote within two working days and review every loss monthly', owner: 'Inside sales lead', due: '15 February' },
      { id: 'xa4', text: 'Get food-grade certificates for lubricants and parts into one audit binder', owner: 'Purchasing', due: '28 February' }];
    x.step = 1; x.done = { 0: true };
    return x;
  }

  /* ---------- Emailed report (main.js sends the form to the report worker with report_kind=market) ---------- */
  function reportSecs() {
    var secs = [], n = 1, r = ranked(), fs = focusSeg(), f = fit(), pc = price(), c = corridor(), pk = pickSc(), fn = funnel(), sent = sentence(), ac = actions(), kk = kpis();
    secs.push([(n++) + '. Focus segment', r.length ? (fs ? 'Focus: ' + fs.n + ' (' + QN[fs.sc.q].toLowerCase() + '; attractiveness ' + f2(fs.sc.A) + ', ability to win ' + f2(fs.sc.B) + ').\n' : '') +
      r.map(function (x, i) { return '- ' + (i + 1) + '. ' + x.n + ': attractiveness ' + f2(x.sc.A) + ', ability to win ' + f2(x.sc.B) + ', score ' + (Math.round(x.sc.P * 10) / 10).toFixed(1) + ' (' + QN[x.sc.q].toLowerCase() + ')' + (isN(x.s.size) ? ', yearly spend ' + kmoney(x.s.size) : ''); }).join('\n') +
      '\nScore = attractiveness (size, growth, margin, competition) × ability to win (ease to reach and win, fit with strengths), each rated 1 to 5.' : 'Not used.']);
    secs.push([(n++) + '. Value proposition', vpUsed() ? (sent ? sent + '\n' : '') + (f.top.length ? 'Fit check: ' + f.ok.length + ' of ' + f.top.length + ' high-importance pains and gains addressed.\n' + f.top.map(function (o) { return '- ' + o.t + (o.by.length ? ': addressed by ' + o.by.map(function (z) { return z.t.trim(); }).join('; ') : ': gap, not addressed yet'); }).join('\n') : 'No pains or gains marked High yet.') : 'Not used.']);
    var pt = 'Not used.';
    if (pc.ok && !pc.pos) pt = 'The price (' + money2(S.pr.price) + ') is at or below the variable cost (' + money2(S.pr.vc) + '): every unit loses money before fixed costs.';
    else if (pc.ok) {
      pt = (S.pr.item ? S.pr.item + ': ' : '') + 'price ' + money2(S.pr.price) + ', variable cost ' + money2(S.pr.vc) + ', contribution ' + money2(pc.c) + ' a unit (' + pct(pc.cm) + ' contribution margin)' + (pc.tot !== null ? ', ' + money(pc.tot) + ' a year on ' + d0(S.pr.units) + ' units' : '') + '.\n' +
        'Price rise p: volume you can lose = p / (CM + p). Price cut d: extra volume needed = d / (CM - d).\n' +
        S.pr.sc.map(function (x, i) { var s = pc.sc[i]; return '- ' + (s.p > 0 ? '+' : s.p < 0 ? '-' : '') + Math.abs(s.p) + '%: new price ' + money2(s.P2) + '; ' + (s.be === null ? 'no volume gain is enough' : 'volume change that keeps contribution the same ' + sgn(s.be, function (v) { return pct(v); }).replace('−', '-')) + (s.cchg !== null ? '; at your expected ' + (s.v > 0 ? '+' : '') + s.v + '% volume, contribution ' + (s.dTot !== null ? sgn(s.dTot, money).replace('−', '-') + ' a year' : sgn(s.cchg, function (v) { return pct(v); }).replace('−', '-')) : '') + (S.pr.pick === i ? ' (your plan)' : ''); }).join('\n');
      if (c && (c.comp !== null || c.ceil !== null)) pt += '\nPrice corridor: cost floor ' + money2(c.floor) + (c.comp !== null ? ', competitor reference ' + money2(c.comp) : '') + (c.ceil !== null ? ', customer value ceiling ' + money2(c.ceil) : '') + ', your price ' + money2(c.cur) + '.' + (c.mid !== null ? ' Halfway between the competitor and the value ceiling: ' + money2(c.mid) + ' (a rule of thumb starting point to test).' : '');
    }
    secs.push([(n++) + '. Pricing check', pt]);
    var ft = 'Not used.';
    if (fn.ok || fn.cac !== null || fn.ltv !== undefined) {
      var cnt = [S.fn.leads, S.fn.qual, S.fn.prop, S.fn.won];
      ft = (fn.ok ? 'Funnel: ' + STGN.map(function (s, i) { return s[1].toLowerCase() + ' ' + (isN(cnt[i]) ? d0(cnt[i]) : '-'); }).join(', ') + '.\n' + STG.map(function (s, i) { return '- ' + s.replace('→', 'to') + ': ' + (fn.rates[i] !== null ? pct(fn.rates[i]) : '-') + (fn.tg[i] !== null ? ' (your target ' + pct(fn.tg[i], 0) + ')' : ''); }).join('\n') + '\n' : '') +
        (fn.mode === 'target' ? 'Fix first: ' + STG[fn.fix].replace('→', 'to') + '. Reaching your target adds about ' + (Math.round(fn.extra * 10) / 10) + ' customers' + (fn.extraRev !== null ? ' (' + money(fn.extraRev) + ' in won deals)' : '') + '. ' + FIX[fn.fix] + '\n' : fn.mode === 'below' ? 'Fix first: ' + STG[fn.fix].replace('→', 'to') + ', the stage furthest below its target (another stage converts at 0% or has no count). ' + FIX[fn.fix] + '\n' : fn.mode === 'lowest' ? 'Biggest drop: ' + STG[fn.fix].replace('→', 'to') + '. ' + FIX[fn.fix] + '\n' : fn.mode === 'ontarget' ? 'Every stage with a target is at or above it.\n' : fn.mode === 'check' ? 'Check the counts: a later stage is larger than the one before it.\n' : '') +
        (fn.rev !== null ? 'Won deals: ' + money(fn.rev) + (isN(S.fn.cycle) ? '; sales cycle about ' + d0(S.fn.cycle) + ' days' : '') + '.\n' : '') +
        'Customer acquisition cost (CAC): ' + (fn.cac !== null ? money(fn.cac) + ' (marketing + sales cost ' + money(fn.cost) + ' / ' + d0(S.fn.won) + ' new customers)' : 'not available') + '.\n' +
        'Customer lifetime value (LTV): ' + (fn.ltv !== undefined ? money(fn.ltv) + ' = ' + money2(fn.buy) + ' x ' + (Math.round(S.fn.freq * 100) / 100) + ' purchases a year x ' + pct(fn.m) + ' margin x ' + f2(fn.fac) + ' (retention ' + pct(fn.r, 0) + ' over ' + S.fn.yrs + ' years, year 1 in full, not discounted)' : 'not available') + '.\n' +
        (fn.ratio !== null && fn.ratio !== undefined ? 'LTV:CAC ' + f2(fn.ratio) + ' : 1' + (fn.pay !== null ? '; CAC payback ' + (Math.round(fn.pay * 10) / 10).toFixed(1) + ' months' : '') + '. A common rule of thumb is 3 : 1 or better; it is not a benchmark for your industry.' : '');
    }
    secs.push([(n++) + '. Sales funnel', ft.replace(/\n$/, '')]);
    secs.push([(n++) + '. Actions', ac.length ? ac.map(function (a) { return '- ' + a.text.trim() + '. Owner: ' + (a.owner.trim() || 'to be set') + '. Due: ' + (a.due.trim() || 'to be set'); }).join('\n') : 'No actions added yet.']);
    secs.push([(n++) + '. KPIs to track', kk.length ? kk.map(function (x) { return '- ' + x[0] + ': now ' + x[1] + '; target ' + x[2]; }).join('\n') : 'Not available yet.']);
    secs.push([(n++) + '. The next 90 days', nextDays().map(function (x) { return '- ' + x[0].replace('–', ' to ') + ': ' + x[1]; }).join('\n')]);
    secs.push([(n++) + '. Further reading', ['- TOFU, MOFU and BOFU: the marketing funnel with real numbers ' + SITE + 'post/understanding-the-power-of-tofu-mofu-and-bofu-in-your-digital-marketing-strategy',
      '- How to build and streamline a sales process ' + SITE + 'post/6-essential-steps-to-streamline-and-enhance-your-sales-process',
      '- Contribution margin and what a discount really costs ' + SITE + 'post/contribution-margin-and-break-even-for-smes',
      '- Revenue quality and customer concentration ' + SITE + 'post/revenue-quality-for-smes', '- Business Strategy Toolkit ' + SITE + 'business-strategy-toolkit', '- Corporate Strategy & Growth Toolkit ' + SITE + 'corporate-strategy-growth-toolkit'].join('\n')]);
    secs.push([(n++) + '. Important', 'This is a planning aid based on your ratings and the numbers you entered. Segment scores are your own judgment. The 3 : 1 LTV:CAC figure and the pricing midpoint are rules of thumb, not industry benchmarks. It is not legal, tax or financial advice; check price changes against your contracts and competition law.']);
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
      var who = String((byId('mk-rname') || {}).value || '').trim(), co = String((byId('mk-rco') || {}).value || '').trim();
      var date = new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' });
      function col(c) { doc.setTextColor(c[0], c[1], c[2]); }
      function head() { if (logo) doc.addImage(logo.d, 'PNG', M, 9, 12 * logo.r, 12, 'chmllogo', 'FAST'); doc.setFont('helvetica', 'normal'); doc.setFontSize(8.5); col(MUT);
        doc.text('Market & Customer Toolkit  |  Market Plan', Wp - M, 15, { align: 'right' }); doc.text(date, Wp - M, 19, { align: 'right' });
        doc.setDrawColor(NAVY[0], NAVY[1], NAVY[2]); doc.setLineWidth(0.6); doc.line(M, 24, Wp - M, 24); y = 32; }
      function room(h) { if (y + h > 274) { doc.addPage(); head(); } }
      function para(t, o) { o = o || {}; var size = o.size || 9.6, lh = size * 0.47, x = M + (o.ind || 0), w = CW - (o.ind || 0);
        doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal'); var lines = doc.splitTextToSize(pdfTxt(t), w - (o.hang || 0));
        room(lh * lines.length + 1); doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal');
        lines.forEach(function (ln, i) { col(o.color || [40, 48, 62]); doc.text(ln, x + (i && o.hang ? o.hang : 0), y); y += lh; }); }
      head();
      doc.setFillColor(NAVY[0], NAVY[1], NAVY[2]); doc.rect(M, y - 4, CW, 30, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(21); doc.setTextColor(255, 255, 255); doc.text('Your Market Plan', M + 7, y + 7);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(10.5);
      doc.text(pdfTxt('Prepared for ' + ([who, S.biz.name || co].filter(Boolean).join(', ') || 'your business')).slice(0, 95), M + 7, y + 15);
      doc.text(pdfTxt([S.biz.industry, S.biz.size ? S.biz.size + ' employees' : '', date].filter(Boolean).join('  |  ')).slice(0, 95), M + 7, y + 21);
      y += 34;
      secs.forEach(function (sec) {
        room(28); y += 3; doc.setFont('helvetica', 'bold'); doc.setFontSize(13); col(NAVY); doc.text(pdfTxt(sec[0]), M, y);
        doc.setDrawColor(LINE[0], LINE[1], LINE[2]); doc.setLineWidth(0.3); doc.line(M, y + 2, Wp - M, y + 2); y += 8;
        String(sec[1]).split('\n').forEach(function (ln, li) {
          if (!ln.trim()) { y += 2.5; return; }
          var t = pdfTxt(ln);
          if (/^- /.test(t)) { var uu = /(https?:\/\/\S+)$/.exec(t); if (uu) room(12); para('•  ' + (uu ? t.slice(2, uu.index).replace(/\s+$/, '') : t.slice(2)), { ind: 2, hang: 4 });
            if (uu) { room(6); doc.setFontSize(9); doc.setFont('helvetica', 'bold'); doc.setTextColor(BLUE[0], BLUE[1], BLUE[2]); doc.textWithLink(uu[1].replace('https://', ''), M + 6, y, { url: uu[1] }); y += 4.5; } return; }
          para(t.trim(), { bold: li === 0 && /^(For |Focus: |Fix first)/.test(t) });
        });
        y += 2;
      });
      room(30); y += 4; doc.setFillColor(232, 238, 247); doc.rect(M, y, CW, 20, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(11); col(NAVY); doc.text('Turn the plan into sales', M + 6, y + 8);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(9.5); doc.text('Free 30-minute market and pricing review:  www.chmltech.com/book   |   info@chmltech.com', M + 6, y + 14.5);
      doc.link(M, y, CW, 20, { url: SITE + 'book' });
      var np = doc.getNumberOfPages();
      for (var i = 1; i <= np; i++) { doc.setPage(i); doc.setDrawColor(LINE[0], LINE[1], LINE[2]); doc.setLineWidth(0.3); doc.line(M, 283, Wp - M, 283); doc.setFont('helvetica', 'normal'); doc.setFontSize(8); col(MUT);
        doc.text('Chmltech Ltd.  |  Vancouver, BC  |  www.chmltech.com', M, 288); doc.text('Page ' + i + ' of ' + np, Wp - M, 288, { align: 'right' }); }
      doc.setProperties({ title: 'Your Market Plan — Chmltech', author: 'Chmltech Ltd.', subject: 'Market & Customer Toolkit report' });
      var slug = (S.biz.name || co || 'Report').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^A-Za-z0-9]+/g, '_').replace(/^_|_$/g, '').slice(0, 40) || 'Report';
      return { doc: doc, file: 'Chmltech_Market_Plan_' + slug + '.pdf' };
    });
  }
  window.ChmlReportText = function () { return hasReport() ? (S.biz.name ? 'Business: ' + S.biz.name + '\n' : '') + (S.biz.size ? 'Employees: ' + S.biz.size + '\n' : '') + (S.biz.model ? 'Sells: ' + S.biz.model + '\n' : '') + '\n' + reportSecs().map(function (x) { return x[0] + '\n' + x[1]; }).join('\n\n') : ''; };
  window.ChmlReportIndustry = function () { return S.biz.industry || ''; };
  window.ChmlReportPdf = function () { return makePdf().then(function (o) { return { blob: o.doc.output('blob'), file: o.file }; }); };
  if (/[?&]mktest=1/.test(location.search)) window.ChmlMKTest = { pdf: makePdf, text: window.ChmlReportText, ranked: ranked, focus: focusSeg, fit: fit, sentence: sentence, price: price, funnel: funnel, state: function () { return S; } };

  render();
})();
