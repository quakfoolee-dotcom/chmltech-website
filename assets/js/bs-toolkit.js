/* Chmltech Business Strategy Toolkit — V5 (emailed report: report_kind=strategy, needs report worker V33; Excel download)
   Steps: 0 Business · 1 PESTLE · 2 Five Forces · 3 Competitors · 4 SWOT · 5 TOWS options · 6 Strategy on a Page
   Everything runs in the browser; answers are kept only in this browser (localStorage, if allowed). */
(function () {
  'use strict';
  var root = document.getElementById('tk');
  if (!root) return;
  var KEY = 'chm_bs_toolkit_v1';

  var CATS = [
    { k: 'P', n: 'Political', f: ['CUSMA joint review and US tariffs (steel, aluminum, autos, lumber)', 'Interprovincial trade barriers being reduced', 'Federal and provincial support programs for SMEs'] },
    { k: 'E', n: 'Economic', f: ['Bank of Canada interest-rate path and borrowing costs', 'Canadian dollar against the US dollar', 'Input and material cost inflation'] },
    { k: 'S', n: 'Social', f: ['Skilled-trade gaps and an ageing workforce', 'Lower immigration and temporary foreign worker levels', 'Customers shifting to online research and buying', 'Buy-Canadian preference among customers'] },
    { k: 'T', n: 'Technological', f: ['Competitors adopting AI and automation', 'Falling cost of automation and software', 'Ransomware and other cyber threats'] },
    { k: 'L', n: 'Legal', f: ['Privacy law (PIPEDA, Quebec Law 25 and other provincial acts)', 'Changes to employment standards', 'Product, safety or accessibility regulations'] },
    { k: 'En', n: 'Environmental', f: ['Climate disruption (wildfire, flood, heat)', 'Customer and buyer ESG requests', 'Energy costs and industrial carbon pricing'] }
  ];
  var CHIPS = {
    S: ['Long-standing customer relationships', 'Skilled, experienced team', 'Strong local reputation', 'Custom / made-to-order capability', 'Healthy margins on core products'],
    W: ['Owner does most of the selling', 'Manual quoting and paperwork', 'Thin cash buffer', 'Few documented processes', 'Limited online presence']
  };
  var QS = {
    S: ['Strengths', 'Internal: from your competitor matrix, or add your own'],
    W: ['Weaknesses', 'Internal: from your competitor matrix, or add your own'],
    O: ['Opportunities', 'External: from PESTLE and Five Forces, or add your own'],
    T: ['Threats', 'External: from PESTLE and Five Forces, or add your own']
  };
  var TOWS = {
    SO: ['SO: grow', 'Use strengths to capture opportunities', 'S', 'O', 'Use "{a}" to capture: {b}'],
    WO: ['WO: fix to grow', 'Fix weaknesses so you can capture opportunities', 'W', 'O', 'Fix "{a}" so we can capture: {b}'],
    ST: ['ST: defend', 'Use strengths to protect against threats', 'S', 'T', 'Use "{a}" to protect against: {b}'],
    WT: ['WT: protect', 'Reduce weaknesses that make threats worse', 'W', 'T', 'Reduce "{a}" to limit our exposure to: {b}']
  };
  var STEPS = ['Your business', 'PESTLE scan', 'Five Forces', 'Competitors', 'SWOT', 'TOWS options', 'Strategy on a Page'];
  var FF = [
    { k: 'R', n: 'Rivalry among competitors', q: ['There are many competitors of a similar size', 'Our market is growing slowly or shrinking', 'Customers see little difference between us and competitors'],
      hi: 'Intense rivalry: many similar competitors fighting on price', lo: 'Low rivalry: room to hold or raise prices' },
    { k: 'N', n: 'Threat of new entrants', q: ['A new competitor would need little money or equipment to start', 'No licences, certifications or long relationships are needed', 'New online or overseas sellers are entering our market'],
      hi: 'Easy for new competitors to enter our market', lo: 'High barriers protect us from new competitors' },
    { k: 'B', n: 'Buyer power', q: ['A few customers make up a large share of our sales', 'Customers can easily compare prices and switch', 'Customers could do the work themselves'],
      hi: 'Strong buyer power: customers can push our prices down', lo: 'Weak buyer power: customers have few alternatives' },
    { k: 'Su', n: 'Supplier power', q: ['There are few suppliers for our key inputs', 'Switching suppliers would be costly or slow', 'Key inputs are imported or exposed to tariffs'],
      hi: 'Strong supplier power: key inputs are hard to replace', lo: 'Weak supplier power: room to negotiate better terms' },
    { k: 'Sb', n: 'Threat of substitutes', q: ['Customers could meet the same need in a different way', 'Substitutes are getting cheaper or better', 'Customers have little loyalty to our type of product or service'],
      hi: 'Substitutes could replace what we sell', lo: 'Few substitutes for what we sell' }
  ];
  var CMF = ['Price', 'Quality', 'Delivery speed and reliability', 'Range or customization', 'Service and support', 'Reputation and trust', 'Online presence and ease of ordering'];
  var LETTERS = ['A', 'B', 'C', 'D'];

  var uid = 0;
  function id() { uid += 1; return 'i' + Date.now().toString(36) + uid; }
  function blankFF() { var o = {}; FF.forEach(function (f) { o[f.k] = [0, 0, 0]; }); return o; }
  function blankCM() { return { names: ['', '', '', ''], f: CMF.map(function (t) { return { id: id(), text: t, on: true, imp: 3, you: 0, c: [0, 0, 0, 0] }; }) }; }
  function blank() {
    var p = [];
    CATS.forEach(function (c) { c.f.forEach(function (t) { p.push({ id: id(), cat: c.k, text: t, on: false, imp: 3, lik: 3, ot: '' }); }); });
    return { step: 0, done: {}, biz: { name: '', industry: '', province: 'British Columbia', size: '', goal: '' }, pestle: p, swot: { S: [], W: [], O: [], T: [] }, tows: { SO: [], WO: [], ST: [], WT: [] }, sop: {}, seeded: {}, hidden: {}, ff: blankFF(), cm: blankCM() };
  }
  var S = normalize(load());

  function safeId(v) { return typeof v === 'string' && /^[A-Za-z0-9]{1,40}$/.test(v) ? v : id(); }
  function n15(v, d) { v = parseInt(v, 10); return v >= 1 && v <= 5 ? v : d; }
  function str(v) { return typeof v === 'string' ? v : ''; }
  /* Rebuild saved data on a clean blank state so a damaged or old save can never break the tool. */
  function normalize(x) {
    var b = blank();
    if (!x || typeof x !== 'object') return b;
    try {
      var st = parseInt(x.step, 10); b.step = st >= 0 && st < STEPS.length ? st : 0;
      if (x.done && typeof x.done === 'object') Object.keys(x.done).forEach(function (k) { if (/^[0-6]$/.test(k)) b.done[k] = !!x.done[k]; });
      if (x.biz && typeof x.biz === 'object') Object.keys(b.biz).forEach(function (k) { if (typeof x.biz[k] === 'string') b.biz[k] = x.biz[k]; });
      if (Array.isArray(x.pestle) && x.pestle.length) {
        var cats = CATS.map(function (c) { return c.k; });
        b.pestle = x.pestle.filter(function (f) { return f && typeof f.text === 'string' && f.text.trim() && cats.indexOf(f.cat) > -1; }).map(function (f) {
          return { id: safeId(f.id), cat: f.cat, text: f.text, on: !!f.on, imp: n15(f.imp, 3), lik: n15(f.lik, 3), ot: f.ot === 'O' || f.ot === 'T' ? f.ot : '', custom: !!f.custom };
        });
      }
      if (x.swot && typeof x.swot === 'object') ['S', 'W', 'O', 'T'].forEach(function (q) {
        if (Array.isArray(x.swot[q])) b.swot[q] = x.swot[q].filter(function (it) { return it && str(it.text).trim(); }).map(function (it) {
          var w = parseInt(it.w, 10); return { id: safeId(it.id), pid: it.pid ? safeId(it.pid) : undefined, src: ['PESTLE', 'Five Forces', 'Competitors'].indexOf(it.src) > -1 ? it.src : undefined, text: it.text, w: w >= 1 && w <= 3 ? w : 2, wSet: !!it.wSet };
        });
      });
      if (x.tows && typeof x.tows === 'object') Object.keys(b.tows).forEach(function (k) {
        if (Array.isArray(x.tows[k])) b.tows[k] = x.tows[k].filter(function (o) { return o && typeof o.text === 'string'; }).map(function (o) {
          return { id: safeId(o.id), text: o.text, imp: n15(o.imp, 3), eff: n15(o.eff, 3), pick: !!o.pick, auto: !!o.auto };
        });
      });
      if (x.sop && typeof x.sop === 'object') Object.keys(x.sop).forEach(function (k) { if (/^[A-Za-z0-9]{1,40}$/.test(k) && x.sop[k]) b.sop[k] = { act: str(x.sop[k].act), own: str(x.sop[k].own) }; });
      if (x.ff && typeof x.ff === 'object') FF.forEach(function (f) { if (Array.isArray(x.ff[f.k])) b.ff[f.k] = [0, 1, 2].map(function (i) { var v = parseInt(x.ff[f.k][i], 10); return v >= 1 && v <= 5 ? v : 0; }); });
      if (x.cm && typeof x.cm === 'object') {
        if (Array.isArray(x.cm.names)) b.cm.names = [0, 1, 2, 3].map(function (i) { return str(x.cm.names[i]).slice(0, 60); });
        if (Array.isArray(x.cm.f) && x.cm.f.length) b.cm.f = x.cm.f.filter(function (r) { return r && str(r.text).trim(); }).slice(0, 15).map(function (r) {
          function sv(v) { v = parseInt(v, 10); return v >= 1 && v <= 5 ? v : 0; }
          return { id: safeId(r.id), text: str(r.text).slice(0, 60), on: r.on === undefined ? true : !!r.on, imp: n15(r.imp, 3), you: sv(r.you), c: [0, 1, 2, 3].map(function (i) { return sv((r.c || [])[i]); }), custom: CMF.indexOf(r.text) < 0 };
        });
        if (!b.cm.f.length) b.cm.f = blankCM().f;
      }
      ['seeded', 'hidden'].forEach(function (m) { if (x[m] && typeof x[m] === 'object') Object.keys(x[m]).forEach(function (k) { if (/^[A-Za-z0-9]{1,40}$/.test(k)) b[m][k] = !!x[m][k]; }); });
    } catch (e) { return blank(); }
    return b;
  }
  function load() { try { var j = localStorage.getItem(KEY); return j ? JSON.parse(j) : null; } catch (e) { return null; } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* storage blocked: keep in memory */ } }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function $(sel, el) { return (el || root).querySelector(sel); }
  function opts(n, v) { var h = ''; for (var i = 1; i <= n; i++) h += '<option value="' + i + '"' + (+v === i ? ' selected' : '') + '>' + i + '</option>'; return h; }
  function an(n) { return 'Add ' + (/^[aeiou]/i.test(n) ? 'an ' : 'a ') + n.toLowerCase(); }
  function score(f) { return f.imp * f.lik; }
  function band(f) { return score(f) >= 15 ? 3 : score(f) >= 8 ? 2 : 1; }
  function quad(o) { return o.imp >= 3 ? (o.eff <= 3 ? 'Quick win' : 'Big bet') : (o.eff <= 3 ? 'Fill-in' : 'Avoid'); }
  function sc(s) { return s >= 15 ? 's-hi' : s >= 8 ? 's-md' : 's-lo'; }
  function catName(k) { for (var i = 0; i < CATS.length; i++) if (CATS[i].k === k) return CATS[i].n; return ''; }

  /* ---------- Five Forces and competitor maths ---------- */
  function ffAvg(k) { var v = S.ff[k].filter(function (x) { return x > 0; }); return v.length ? v.reduce(function (a, b) { return a + b; }, 0) / v.length : null; }
  function ffBand(a) { return a == null ? '' : a >= 3.5 ? 'High' : a >= 2.5 ? 'Medium' : 'Low'; }
  function ffAttract() { var v = FF.map(function (f) { return ffAvg(f.k); }); if (v.some(function (x) { return x == null; })) return null; return 6 - v.reduce(function (a, b) { return a + b; }, 0) / v.length; }
  function cmName(i) { return S.cm.names[i] || 'Competitor ' + LETTERS[i]; }
  function cmUsed(i) { return S.cm.f.some(function (r) { return r.on && r.c[i] > 0; }); }
  function cmScore(get) {
    var num = 0, den = 0;
    S.cm.f.forEach(function (r) { var v = get(r); if (r.on && v > 0) { num += r.imp * v; den += r.imp; } });
    return den ? num / den : null;
  }
  function cmGap(r) { var best = Math.max.apply(null, r.c); return r.on && r.you > 0 && best > 0 ? { gap: r.you - best, best: best } : null; }
  function short(x) { return x.replace(/ \(us \d vs best \d\)$/, ''); }
  function fname(r) { return CMF.indexOf(r.text) > -1 ? r.text.toLowerCase() : r.text; }
  function fmt1(x) { return x == null ? '–' : (Math.round(x * 10) / 10).toFixed(1); }

  /* SWOT items that come from earlier steps: PESTLE (O/T), Five Forces (O/T) and the competitor matrix (S/W). */
  function sources(q) {
    var out = [];
    if (q === 'O' || q === 'T') {
      S.pestle.forEach(function (f) { if (f.on && f.ot === q) out.push({ pid: f.id, text: f.text, w: band(f), src: 'PESTLE' }); });
      FF.forEach(function (f) {
        var a = ffAvg(f.k), bd = ffBand(a);
        if (q === 'T' && bd === 'High') out.push({ pid: 'ff' + f.k, text: f.hi, w: a >= 4 ? 3 : 2, src: 'Five Forces' });
        if (q === 'O' && bd === 'Low') out.push({ pid: 'ff' + f.k, text: f.lo, w: 2, src: 'Five Forces' });
      });
    } else {
      S.cm.f.forEach(function (r) {
        var g = cmGap(r); if (!g || r.imp < 3) return;
        if (q === 'S' && g.gap >= 1) out.push({ pid: 'cm' + r.id, text: 'Ahead of competitors on ' + fname(r) + ' (us ' + r.you + ' vs best ' + g.best + ')', w: r.imp >= 4 ? 3 : 2, src: 'Competitors' });
        if (q === 'W' && g.gap <= -1) out.push({ pid: 'cm' + r.id, text: 'Behind competitors on ' + fname(r) + ' (us ' + r.you + ' vs best ' + g.best + ')', w: r.imp >= 4 ? 3 : 2, src: 'Competitors' });
      });
    }
    return out;
  }
  function syncExternal() {
    ['S', 'W', 'O', 'T'].forEach(function (q) {
      var src = sources(q), byPid = {};
      src.forEach(function (x) { byPid[x.pid] = x; });
      var keep = S.swot[q].filter(function (it) { return !it.pid || byPid[it.pid]; });
      src.forEach(function (x) {
        if (!S.hidden[x.pid] && !keep.some(function (it) { return it.pid === x.pid; })) keep.push({ id: id(), pid: x.pid, text: x.text, w: x.w, src: x.src });
      });
      keep.forEach(function (it) { var x = it.pid && byPid[it.pid]; if (x) { it.text = x.text; it.src = x.src; if (!it.wSet) it.w = x.w; } });
      S.swot[q] = keep;
    });
  }
  function ranked(q) { return S.swot[q].slice().sort(function (a, b) { return b.w - a.w; }); }
  function topText(q, n) { return ranked(q).slice(0, n).map(function (x) { return x.text; }); }

  function seedTows() {
    Object.keys(TOWS).forEach(function (k) {
      var t = TOWS[k];
      var a = topText(t[2], 1)[0], b = topText(t[3], 1)[0];
      if (!a || !b) return;
      var txt = t[4].replace('{a}', short(a)).replace('{b}', short(b));
      /* Draft once per box; keep an untouched draft in step with the current top items. */
      if (!S.seeded[k] && !S.tows[k].length) { S.tows[k].push({ id: id(), text: txt, imp: 3, eff: 3, pick: false, auto: true }); S.seeded[k] = true; }
      S.tows[k].forEach(function (o) { if (o.auto) o.text = txt; });
    });
  }
  function allOptions() {
    var o = [];
    Object.keys(TOWS).forEach(function (k) { S.tows[k].forEach(function (x) { if (x.text.trim()) o.push({ k: k, x: x }); }); });
    return o;
  }
  function priorities() {
    var o = allOptions(), p = o.filter(function (r) { return r.x.pick; });
    if (!p.length) p = o.slice().sort(function (a, b) { return (b.x.imp - b.x.eff) - (a.x.imp - a.x.eff) || b.x.imp - a.x.imp; }).slice(0, 3);
    return p.slice(0, 3);
  }

  /* ---------- Render ---------- */
  function fsel(el) {
    if (!el || !root.contains(el) || el === document.body) return null;
    if (el.id) return '#' + el.id;
    var own = ['data-act', 'data-v', 'data-addcat', 'data-addq', 'data-addcm', 'data-k', 'data-go', 'data-cat', 'data-q', 'data-b', 'data-n'].filter(function (a) { return el.hasAttribute(a); })
      .map(function (a) { return '[' + a + '="' + el.getAttribute(a) + '"]'; }).join('');
    if (!own) return null;
    var c = el.parentNode && el.parentNode.closest ? el.parentNode.closest('[data-f],[data-i],[data-o],[data-s],[data-c],[data-ff]') : null, pre = '';
    if (c) { var at = ['data-f', 'data-i', 'data-o', 'data-s', 'data-c', 'data-ff'].filter(function (a) { return c.hasAttribute(a); })[0]; pre = '[' + at + '="' + c.getAttribute(at) + '"] '; }
    return pre + el.tagName.toLowerCase() + own;
  }
  function render() {
    try { draw(); } catch (e) { S = blank(); draw(); }
  }
  function draw() {
    var keep = fsel(document.activeElement);
    var st = $('#tk-steps');
    st.innerHTML = STEPS.map(function (n, i) {
      return '<li><button type="button" data-go="' + i + '"' + (S.step === i ? ' aria-current="step"' : '') + (S.done[i] && S.step !== i ? ' class="done"' : '') + '>' + (i + 1) + '. ' + n + '</button></li>';
    }).join('');
    var pane = $('#tk-pane');
    pane.innerHTML = [vBiz, vPestle, vFive, vComp, vSwot, vTows, vSop][S.step]();
    $('#tk-back').hidden = S.step === 0;
    $('#tk-next').hidden = S.step === STEPS.length - 1;
    var rep = document.getElementById('tk-report'); if (rep) rep.hidden = S.step !== STEPS.length - 1;
    $('#tk-next').textContent = S.step === 5 ? 'Build my Strategy on a Page →' : (S.step === 2 || S.step === 3) ? 'Next (or skip) →' : 'Next →';
    if (keep) { var el = null; try { el = root.querySelector(keep); } catch (e) { el = null; } if (el && el.focus) el.focus(); }
    save();
  }
  function announce(m) { var s = document.getElementById('tk-status'); if (s) { s.textContent = ''; setTimeout(function () { s.textContent = m; }, 30); } }

  function vBiz() {
    var b = S.biz;
    return '<h2>Your business</h2><p class="muted">A few basics so your Strategy on a Page reads like yours. Nothing here is sent anywhere unless you ask for the report by email.</p>' +
      '<div class="tk-grid2">' +
      fld('name', 'Business name', '<input id="b-name" data-b="name" value="' + esc(b.name) + '" placeholder="e.g. Coastline Windows &amp; Doors">') +
      fld('industry', 'Industry', '<select id="b-industry" data-b="industry">' + ['', 'Manufacturing', 'Distribution and wholesale', 'Construction and trades', 'Professional services', 'Retail and e-commerce', 'Food and beverage', 'Technology', 'Health care', 'Other'].map(function (o) { return '<option' + (b.industry === o ? ' selected' : '') + ' value="' + esc(o) + '">' + (o || 'Choose…') + '</option>'; }).join('') + '</select>') +
      fld('province', 'Province or territory', '<select id="b-province" data-b="province">' + ['British Columbia', 'Alberta', 'Saskatchewan', 'Manitoba', 'Ontario', 'Quebec', 'New Brunswick', 'Nova Scotia', 'Prince Edward Island', 'Newfoundland and Labrador', 'Yukon', 'Northwest Territories', 'Nunavut'].map(function (o) { return '<option' + (b.province === o ? ' selected' : '') + '>' + o + '</option>'; }).join('') + '</select>') +
      fld('size', 'Employees', '<select id="b-size" data-b="size">' + ['', '1–9', '10–49', '50–99', '100–499'].map(function (o) { return '<option' + (b.size === o ? ' selected' : '') + ' value="' + o + '">' + (o || 'Choose…') + '</option>'; }).join('') + '</select>') +
      '</div><div class="tk-field" style="margin-top:18px"><label for="b-goal">Where do you want the business to be in three years? <span class="hint">(one or two sentences)</span></label><textarea id="b-goal" data-b="goal" placeholder="e.g. Double revenue to $12M with 30% from Alberta, without adding a second shift.">' + esc(b.goal) + '</textarea></div>';
  }
  function fld(k, l, inner) { return '<div class="tk-field"><label for="b-' + k + '">' + l + '</label>' + inner + '</div>'; }

  function vPestle() {
    var h = '<h2>PESTLE scan: what is changing around you</h2><p class="muted">Tick the forces that matter to your business, rate their impact and likelihood (1 low, 5 high), and mark each as an opportunity or a threat. Suggestions are Canadian; add your own in any category.</p>' +
      '<p class="tk-legend">Score = impact × likelihood (max 25). Forces marked O or T carry into your SWOT.</p><div class="tk-cats">';
    CATS.forEach(function (c) {
      h += '<div class="tk-cat"><h3><span class="L">' + c.k + '</span>' + c.n + '</h3>';
      S.pestle.filter(function (f) { return f.cat === c.k; }).forEach(function (f) {
        h += '<div class="tk-f' + (f.on ? '' : ' off') + '" data-f="' + f.id + '"><input type="checkbox" aria-label="Include: ' + esc(f.text) + '"' + (f.on ? ' checked' : '') + ' data-act="fon"><div class="txt">' + esc(f.text) + (f.custom ? ' <button type="button" class="tk-x" data-act="fdel" aria-label="Remove: ' + esc(f.text) + '">×</button>' : '') + '</div>' +
          '<div class="rate"><label class="visually-hidden" for="i' + f.id + '">Impact</label><select id="i' + f.id + '" data-act="imp" title="Impact">' + opts(5, f.imp) + '</select><span class="muted" style="font-size:12px">impact</span>' +
          '<select data-act="lik" title="Likelihood" aria-label="Likelihood">' + opts(5, f.lik) + '</select><span class="muted" style="font-size:12px">likely</span>' +
          '<span class="tk-ot"><button type="button" class="o" data-act="ot" data-v="O" aria-pressed="' + (f.ot === 'O') + '">O</button><button type="button" class="t" data-act="ot" data-v="T" aria-pressed="' + (f.ot === 'T') + '">T</button></span></div></div>';
      });
      h += '<div class="tk-add"><input data-addcat="' + c.k + '" placeholder="' + an(c.n) + ' force" aria-label="' + an(c.n) + ' force"><button type="button" data-act="fadd" data-cat="' + c.k + '">Add</button></div></div>';
    });
    h += '</div>' + top5();
    return h;
  }
  function top5() {
    var on = S.pestle.filter(function (f) { return f.on; }).sort(function (a, b) { return score(b) - score(a); }).slice(0, 5);
    if (!on.length) return '<div class="tk-top5"><h3>Your top forces</h3><p class="tk-empty">Tick a few forces above to see your ranking.</p></div>';
    return '<div class="tk-top5"><h3>Your top forces</h3><ol>' + on.map(function (f) {
      return '<li><span class="tk-score ' + sc(score(f)) + '">' + score(f) + '</span>' + esc(f.text) + ' <span class="muted" style="font-size:12.5px">(' + catName(f.cat) + ')</span>' + (f.ot ? '<span class="tk-tag ' + (f.ot === 'O' ? 'tag-o">OPPORTUNITY' : 'tag-t">THREAT') + '</span>' : ' <span class="tk-warn" style="display:inline">mark O or T</span>') + '</li>';
    }).join('') + '</ol></div>';
  }

  function ffOpts(v) {
    return [[0, '–'], [1, '1 · not true'], [2, '2'], [3, '3 · partly true'], [4, '4'], [5, '5 · very true']].map(function (o) { return '<option value="' + o[0] + '"' + (v === o[0] ? ' selected' : '') + '>' + o[1] + '</option>'; }).join('');
  }
  function scOpts(v) { var h = '<option value="0"' + (v ? '' : ' selected') + '>–</option>'; for (var i = 1; i <= 5; i++) h += '<option value="' + i + '"' + (v === i ? ' selected' : '') + '>' + i + '</option>'; return h; }
  function attLabel(a) { a = Math.round(a * 10) / 10; return a >= 3.5 ? 'Attractive market' : a >= 2.5 ? 'Moderately attractive market' : 'Tough market'; }
  function bar(label, v, max, cls, note) {
    return '<div class="tk-bar"><span class="bl">' + label + '</span><span class="bt"><span class="bf ' + (cls || '') + '" style="width:' + (v == null ? 0 : Math.round(v / max * 100)) + '%"></span></span><span class="bv">' + fmt1(v) + (note ? ' <small>' + note + '</small>' : '') + '</span></div>';
  }
  function feeds(list, empty) {
    return list.length ? '<ul class="tk-feeds">' + list.map(function (x) { return '<li><span class="tk-tag ' + x.cls + '">' + x.tag + '</span> ' + esc(x.text) + '</li>'; }).join('') + '</ul>' : '<p class="tk-empty">' + empty + '</p>';
  }

  function vFive() {
    var h = '<h2>Five Forces: how tough is your market? <span class="tk-optional">Optional</span></h2><p class="muted">Rate each statement for your main market, from 1 (not true) to 5 (very true). Forces under high pressure become threats in your SWOT; forces under low pressure become opportunities. Short of time? Skip this step.</p><div class="tk-ff">';
    FF.forEach(function (f) {
      var bd = ffBand(ffAvg(f.k));
      h += '<div class="tk-ffc" data-ff="' + f.k + '"><h3>' + f.n + (bd ? '<span class="tk-band b-' + bd.toLowerCase() + '">' + bd + ' pressure</span>' : '') + '</h3>';
      f.q.forEach(function (q, i) { h += '<div class="tk-ffq"><label for="ff' + f.k + i + '">' + esc(q) + '</label><select id="ff' + f.k + i + '" data-act="ff" data-n="' + i + '">' + ffOpts(S.ff[f.k][i]) + '</select></div>'; });
      h += '</div>';
    });
    var att = ffAttract(), list = [];
    FF.forEach(function (f) { var bd = ffBand(ffAvg(f.k)); if (bd === 'High') list.push({ cls: 'tag-t', tag: 'THREAT', text: f.hi }); if (bd === 'Low') list.push({ cls: 'tag-o', tag: 'OPPORTUNITY', text: f.lo }); });
    h += '<div class="tk-ffsum"><h3>Pressure on your business</h3>' + FF.map(function (f) { var a = ffAvg(f.k), bd = ffBand(a); return bar(f.n, a, 5, bd ? 'b-' + bd.toLowerCase() : '', bd); }).join('') +
      '<p class="tk-att">' + (att == null ? 'Rate at least one statement for each of the five forces to see how attractive your market is.' : '<b>' + attLabel(att) + '</b>: ' + fmt1(att) + ' out of 5 (5 = very attractive).') + '</p>' +
      '<h3 style="margin-top:14px">Goes to your SWOT</h3>' + feeds(list, 'Nothing yet. Forces rated high or low pressure appear here.') + '</div></div>';
    return h;
  }

  function vComp() {
    var used = [0, 1, 2, 3];
    var h = '<h2>Competitor matrix: how do you compare? <span class="tk-optional">Optional</span></h2><p class="muted">Name up to four competitors. Score everyone from 1 (poor) to 5 (excellent) on the factors your customers buy on, and set how important each factor is to customers. Where you are clearly ahead or behind on an important factor (importance 3 or more), it becomes a strength or weakness in your SWOT.</p>' +
      '<div class="tk-cmnames">' + used.map(function (i) { return '<div class="tk-field"><label for="cmn' + i + '">Competitor ' + LETTERS[i] + '</label><input id="cmn' + i + '" data-act="cmname" data-n="' + i + '" value="' + esc(S.cm.names[i]) + '" placeholder="Name" maxlength="60"></div>'; }).join('') + '</div>' +
      '<p class="tk-swipe">Swipe sideways to see every competitor.</p><div class="tk-cmwrap"><table class="tk-cm"><thead><tr><th scope="col">Use</th><th scope="col">Factor customers buy on</th><th scope="col">Importance</th><th scope="col">Us</th>' +
      used.map(function (i) { return '<th scope="col">' + esc(cmName(i)) + '</th>'; }).join('') + '<th scope="col">Gap</th></tr></thead><tbody>';
    S.cm.f.forEach(function (r) {
      var g = cmGap(r);
      h += '<tr data-c="' + r.id + '"' + (r.on ? '' : ' class="off"') + '><td><input type="checkbox" data-act="cmon" aria-label="Use: ' + esc(r.text) + '"' + (r.on ? ' checked' : '') + '></td><th scope="row">' + esc(r.text) +
        (r.custom ? ' <button type="button" class="tk-x" data-act="cmdel" aria-label="Remove: ' + esc(r.text) + '">×</button>' : '') + '</th>' +
        '<td><select data-act="cmimp" aria-label="Importance of ' + esc(r.text) + '">' + opts(5, r.imp) + '</select></td>' +
        '<td class="us"><select data-act="cmyou" aria-label="Our score on ' + esc(r.text) + '">' + scOpts(r.you) + '</select></td>' +
        used.map(function (i) { return '<td><select data-act="cmc" data-n="' + i + '" aria-label="' + esc(cmName(i)) + ' score on ' + esc(r.text) + '">' + scOpts(r.c[i]) + '</select></td>'; }).join('') +
        '<td class="gap ' + (g && r.imp >= 3 ? (g.gap >= 1 ? 'g-up' : g.gap <= -1 ? 'g-dn' : '') : '') + '">' + (g ? (g.gap > 0 ? '+' + g.gap : g.gap < 0 ? '\u2212' + (-g.gap) : '0') : '–') + '</td></tr>';
    });
    h += '</tbody></table></div><div class="tk-add"><input data-addcm="1" placeholder="Add a factor" aria-label="Add a factor" maxlength="60"><button type="button" data-act="cmadd">Add</button></div>';
    h += '<p class="tk-limit" id="tk-cmlimit" hidden>Up to 15 factors. Remove one to add another.</p>';
    return h + '<div class="tk-cmsum" id="tk-cmsum">' + cmSum() + '</div>';
  }
  function cov(get) { return S.cm.f.filter(function (r) { return r.on && get(r) > 0; }).length; }
  function cmSum() {
    var n = S.cm.f.filter(function (r) { return r.on; }).length;
    var us = cmScore(function (r) { return r.you; }), rows = [bar('Us', us, 5, 'b-us', us == null ? '' : cov(function (r) { return r.you; }) + ' of ' + n)];
    [0, 1, 2, 3].forEach(function (i) { if (cmUsed(i)) { var g = function (r) { return r.c[i]; }; rows.push(bar(esc(cmName(i)), cmScore(g), 5, '', cov(g) + ' of ' + n)); } });
    var list = sources('S').map(function (x) { return { cls: 'tag-o', tag: 'STRENGTH', text: x.text }; }).concat(sources('W').map(function (x) { return { cls: 'tag-t', tag: 'WEAKNESS', text: x.text }; }));
    return '<div><h3>Weighted score (out of 5)</h3>' + rows.join('') + '<p class="muted" style="font-size:13px;margin-top:6px">Each score is weighted by how important the factor is to customers. "3 of 7" means scored on 3 of the 7 factors in use: compare like with like.</p></div>' +
      '<div><h3>Goes to your SWOT</h3>' + feeds(list, 'Nothing yet. Score yourself and at least one competitor on an important factor.') + '</div>';
  }

  function vSwot() {
    syncExternal();
    var h = '<h2>SWOT: where you stand</h2><p class="muted">Items tagged PESTLE, FIVE FORCES or COMPETITORS came over from the earlier steps. Add anything else you know, and rate how much each item matters (3 = a lot). The top-rated items drive your TOWS options next.</p><div class="tk-swot">';
    ['S', 'W', 'O', 'T'].forEach(function (q) {
      h += '<div class="tk-q q-' + q + '"><h3>' + QS[q][0] + '</h3><p class="sub">' + QS[q][1] + '</p><ul class="tk-items">';
      var items = ranked(q);
      if (!items.length) h += '<li class="tk-empty" style="background:none;border:none">Nothing yet.</li>';
      items.forEach(function (it) {
        h += '<li data-q="' + q + '" data-i="' + it.id + '"><span class="t">' + esc(it.text) + (it.pid ? '<span class="tk-tag tag-p">' + esc(it.src || 'PESTLE').toUpperCase() + '</span>' : '') + '</span><select data-act="w" aria-label="How much it matters: ' + esc(it.text) + '">' +
          [[3, 'matters a lot'], [2, 'matters'], [1, 'minor']].map(function (o) { return '<option value="' + o[0] + '"' + (it.w === o[0] ? ' selected' : '') + '>' + o[1] + '</option>'; }).join('') +
          '</select><button type="button" class="tk-x" data-act="sdel" aria-label="Remove: ' + esc(it.text) + '">×</button></li>';
      });
      h += '</ul><div class="tk-add"><input data-addq="' + q + '" placeholder="' + ({ S: 'Add a strength', W: 'Add a weakness', O: 'Add an opportunity', T: 'Add a threat' })[q] + '" aria-label="Add to ' + QS[q][0] + '"><button type="button" data-act="sadd" data-q="' + q + '">Add</button></div>';
      if (CHIPS[q]) h += '<div class="tk-chips">' + CHIPS[q].filter(function (c) { return !S.swot[q].some(function (x) { return x.text === c; }); }).map(function (c) { return '<button type="button" data-act="chip" data-q="' + q + '">+ ' + esc(c) + '</button>'; }).join('') + '</div>';
      h += '</div>';
    });
    return h + '</div>';
  }

  function vTows() {
    syncExternal(); seedTows();
    var h = '<h2>TOWS: turn your SWOT into strategy options</h2><p class="muted">Each box pairs your top internal factors with your top external ones. We drafted one option per box from your highest-rated items: edit it, add more, rate value and effort, then tick up to three as your priorities.</p><div class="tk-tows">' +
      '<div class="corner"></div><div class="hd">Opportunities<small>' + esc(topText('O', 2).join(' · ') || 'none yet') + '</small></div><div class="hd">Threats<small>' + esc(topText('T', 2).join(' · ') || 'none yet') + '</small></div>';
    ['S', 'W'].forEach(function (i) {
      h += '<div class="hd">' + (i === 'S' ? 'Strengths' : 'Weaknesses') + '<small>' + esc(topText(i, 2).join(' · ') || 'none yet') + '</small></div>';
      ['O', 'T'].forEach(function (e) { h += cell(i + e); });
    });
    h += '</div><div class="tk-mapwrap"><div class="tk-map"><h3>Value vs effort</h3>' + map() + '</div><div class="tk-picks"><h3>Your priorities</h3>' + picks() + '</div></div>';
    return h;
  }
  function pickedCount() { return allOptions().filter(function (r) { return r.x.pick; }).length; }
  function cell(k) {
    var t = TOWS[k], full = pickedCount() >= 3;
    var h = '<div class="tk-cell c-' + k + '"><h4>' + t[0] + '</h4><p class="why">' + t[1] + '</p>' +
      '<p class="pair"><b>' + t[2] + ':</b> ' + esc(topText(t[2], 1)[0] || 'none yet') + '<br><b>' + t[3] + ':</b> ' + esc(topText(t[3], 1)[0] || 'none yet') + '</p>';
    S.tows[k].forEach(function (o, n) {
      var lbl = t[0] + ' option ' + (n + 1);
      h += '<div class="tk-opt' + (o.pick ? ' pick' : '') + '" data-k="' + k + '" data-o="' + o.id + '"><textarea data-act="otext" aria-label="' + esc(lbl) + '">' + esc(o.text) + '</textarea><div class="ctl">' +
        '<label>Value <select data-act="oimp">' + opts(5, o.imp) + '</select></label><label>Effort <select data-act="oeff">' + opts(5, o.eff) + '</select></label>' +
        '<span class="qd">' + quad(o) + '</span>' +
        '<button type="button" class="tk-x" data-act="odel" aria-label="Remove ' + esc(lbl) + '">×</button><label class="pk"><input type="checkbox" data-act="opick"' + (o.pick ? ' checked' : (full ? ' disabled' : '')) + ' aria-label="Make ' + esc(lbl) + ' a priority"> Priority</label></div></div>';
    });
    if (!S.tows[k].length) h += '<p class="tk-empty">Add items to ' + (t[2] === 'S' ? 'Strengths' : 'Weaknesses') + ' and ' + (t[3] === 'O' ? 'Opportunities' : 'Threats') + ' first, or write an option here.</p>';
    return h + '<button type="button" class="tk-link" data-act="oadd" data-k="' + k + '">+ Add an option</button></div>';
  }
  function map() {
    var o = allOptions(), W = 520, H = 320, L = 52, Tp = 14, R = 14, B = 52;
    var pw = W - L - R, ph = H - Tp - B;
    function X(v) { return L + ((v - 0.5) / 5) * pw; }
    function Y(v) { return Tp + ((5.5 - v) / 5) * ph; }
    var s = '<div class="tk-mapscroll"><svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Options plotted by value and effort; the numbered list below gives the same information">' +
      '<rect x="' + X(0.5) + '" y="' + Y(5.5) + '" width="' + (X(3.5) - X(0.5)) + '" height="' + (Y(2.5) - Y(5.5)) + '" fill="#E3F1D0" opacity=".6"/>' +
      '<text x="' + (X(0.5) + 8) + '" y="' + (Y(5.5) + 18) + '" font-size="13" fill="#4D7F12" font-weight="700">Quick wins</text>' +
      '<text x="' + (X(5.5) - 8) + '" y="' + (Y(5.5) + 18) + '" font-size="13" fill="#3F4A5C" text-anchor="end">Big bets</text>' +
      '<text x="' + (X(0.5) + 8) + '" y="' + (Y(0.5) - 10) + '" font-size="13" fill="#3F4A5C">Fill-ins</text>' +
      '<text x="' + (X(5.5) - 8) + '" y="' + (Y(0.5) - 10) + '" font-size="13" fill="#3F4A5C" text-anchor="end">Avoid</text>' +
      '<line x1="' + X(3.5) + '" y1="' + Tp + '" x2="' + X(3.5) + '" y2="' + (H - B) + '" stroke="#B9B4A8" stroke-dasharray="4 4"/>' +
      '<line x1="' + L + '" y1="' + Y(2.5) + '" x2="' + (W - R) + '" y2="' + Y(2.5) + '" stroke="#B9B4A8" stroke-dasharray="4 4"/>' +
      '<line x1="' + L + '" y1="' + (H - B) + '" x2="' + (W - R) + '" y2="' + (H - B) + '" stroke="#0B2A5A"/><line x1="' + L + '" y1="' + Tp + '" x2="' + L + '" y2="' + (H - B) + '" stroke="#0B2A5A"/>';
    for (var i = 1; i <= 5; i++) {
      s += '<text x="' + X(i) + '" y="' + (H - B + 18) + '" font-size="13" fill="#3F4A5C" text-anchor="middle">' + i + '</text>' +
        '<text x="' + (L - 10) + '" y="' + (Y(i) + 4) + '" font-size="13" fill="#3F4A5C" text-anchor="end">' + i + '</text>';
    }
    s += '<text x="' + (L + pw / 2) + '" y="' + (H - 10) + '" font-size="13" fill="#3F4A5C" text-anchor="middle">Effort (1 low, 5 high)</text>' +
      '<text x="16" y="' + (Tp + ph / 2) + '" font-size="13" fill="#3F4A5C" text-anchor="middle" transform="rotate(-90 16 ' + (Tp + ph / 2) + ')">Value (1 low, 5 high)</text>';
    var seen = {}, OFF = [[0, 0], [14, -10], [-14, -10], [14, 10], [-14, 10], [0, -20], [0, 20]];
    o.forEach(function (r, n) {
      var key = r.x.eff + '-' + r.x.imp, k2 = seen[key] = (seen[key] || 0) + 1, off = OFF[(k2 - 1) % OFF.length];
      var x = Math.min(W - R - 12, Math.max(L + 12, X(r.x.eff) + off[0])), y = Math.min(H - B - 12, Math.max(Tp + 12, Y(r.x.imp) + off[1]));
      s += '<g><circle cx="' + x + '" cy="' + y + '" r="11" fill="' + (r.x.pick ? '#0B6FA4' : '#fff') + '" stroke="#0B6FA4" stroke-width="2"/><text x="' + x + '" y="' + (y + 4) + '" font-size="11" font-weight="700" text-anchor="middle" fill="' + (r.x.pick ? '#fff' : '#0B6FA4') + '">' + (n + 1) + '</text><title>' + esc(r.x.text) + '</title></g>';
    });
    s += '</svg></div>';
    if (o.length) s += '<ol class="tk-maplist">' + o.map(function (r) { return '<li>' + esc(r.x.text) + ' <span class="muted">(' + r.k + ' · ' + quad(r.x) + ')</span></li>'; }).join('') + '</ol>';
    return s;
  }
  function picks() {
    var p = allOptions().filter(function (r) { return r.x.pick; });
    var h = '';
    if (!p.length) h = '<p class="tk-empty">None ticked yet. If you skip this, we use the three options with the best value for the effort.</p>';
    else h = '<ol>' + p.map(function (r) { return '<li>' + esc(r.x.text) + '</li>'; }).join('') + '</ol>';
    if (p.length >= 3) h += '<p class="muted" style="font-size:13px;margin-top:6px">Three picked. Untick one to choose another.</p>';
    return h;
  }

  function sopPos() {
    var att = ffAttract(), hi = FF.filter(function (f) { return ffBand(ffAvg(f.k)) === 'High'; }).map(function (f) { return f.n.toLowerCase(); });
    var us = cmScore(function (r) { return r.you; }), best = null, bi = -1;
    [0, 1, 2, 3].forEach(function (i) { var v = cmScore(function (r) { return r.c[i]; }); if (v != null && (best == null || v > best)) { best = v; bi = i; } });
    var h = '';
    if (att != null) h += '<p><b>Market:</b> ' + attLabel(att) + ' (' + fmt1(att) + ' out of 5)' + (hi.length ? '; high pressure from ' + esc(hi.join(', ')) : '') + '</p>';
    if (us != null && best != null) h += '<p><b>Position:</b> weighted score ' + fmt1(us) + ' for us vs ' + fmt1(best) + ' for the best competitor, ' + esc(cmName(bi)) + ' (out of 5)</p>';
    return h ? '<div class="sop-sec sop-posn"><h3>Market and position</h3>' + h + '</div>' : '';
  }
  function vSop() {
    syncExternal();
    var b = S.biz, p = priorities();
    var forces = S.pestle.filter(function (f) { return f.on; }).sort(function (a, c) { return score(c) - score(a); }).slice(0, 5);
    var d = new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long' });
    function li(q) { var t = topText(q, 3); return t.length ? '<ul>' + t.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>' : '<span class="muted">—</span>'; }
    var h = '<h2>Your Strategy on a Page</h2><p class="muted">Add the first 90-day action and an owner for each priority. This is the page you can put on the wall and review every quarter.</p>' +
      '<div class="tk-sop" id="tk-sop"><div class="sop-head"><div><div class="ttl">Strategy on a Page</div><div class="co">' + esc(b.name || 'Your business') + (b.industry ? ' · ' + esc(b.industry) : '') + ' · ' + esc(b.province) + ' · ' + d + '</div></div><img src="assets/img/chmltech-logo.png" alt="Chmltech"></div>' +
      '<div class="sop-goal"><div class="lb">Three-year goal</div><p>' + esc(b.goal || 'Add your three-year goal in step 1.') + '</p></div>' +
      '<div class="sop-body"><div class="sop-sec"><h3>Where we stand</h3><div class="sop-sw"><div class="q-S"><b>Strengths</b>' + li('S') + '</div><div class="q-W"><b>Weaknesses</b>' + li('W') + '</div><div class="q-O"><b>Opportunities</b>' + li('O') + '</div><div class="q-T"><b>Threats</b>' + li('T') + '</div></div></div>' +
      '<div class="sop-sec"><h3>Forces to watch</h3>' + (forces.length ? '<ul class="sop-forces">' + forces.map(function (f) { return '<li><span class="tk-score ' + sc(score(f)) + '">' + score(f) + '</span><span>' + esc(f.text) + (f.ot ? '<span class="tk-tag ' + (f.ot === 'O' ? 'tag-o">O' : 'tag-t">T') + '</span>' : '') + '</span></li>'; }).join('') + '</ul>' : '<p class="muted">Tick forces in the PESTLE scan.</p>') + '</div>' +
      sopPos() + '<div class="sop-sec sop-pri"><h3>Our three strategic priorities</h3>';
    if (!p.length) h += '<p class="muted">Add options in the TOWS step to set your priorities.</p>';
    p.forEach(function (r, n) {
      var v = S.sop[r.x.id] || {};
      h += '<div class="sop-prow" data-s="' + r.x.id + '"><span class="n">' + (n + 1) + '</span><div><div class="st">' + esc(r.x.text) + '</div><div class="ty">' + TOWS[r.k][0] + ' · value ' + r.x.imp + ', effort ' + r.x.eff + '</div></div>' +
        '<div><label class="lb" for="a' + r.x.id + '">First 90-day action</label><input id="a' + r.x.id + '" data-act="sact" value="' + esc(v.act || '') + '" placeholder="e.g. Price and launch one Alberta dealer pilot"></div><div><label class="lb" for="w' + r.x.id + '">Owner</label><input id="w' + r.x.id + '" data-act="sown" value="' + esc(v.own || '') + '" placeholder="Name"></div></div>';
    });
    h += '</div></div><div class="sop-foot"><span>Made with the Chmltech Business Strategy Toolkit · chmltech.com/business-strategy-toolkit</span><span>Review quarterly</span></div></div>' +
      '';
    return h;
  }

  /* ---------- Events ---------- */
  function findF(el) { var r = el.closest('[data-f]'); return r && S.pestle.filter(function (f) { return f.id === r.getAttribute('data-f'); })[0]; }
  function findS(el) { var r = el.closest('[data-i]'); if (!r) return null; var q = r.getAttribute('data-q'); return { q: q, it: S.swot[q].filter(function (x) { return x.id === r.getAttribute('data-i'); })[0] }; }
  /* Update competitor labels in place, so typing a name never rebuilds the pane (keeps focus and the next click). */
  function cmRelabel(n) {
    var th = root.querySelectorAll('.tk-cm thead th')[4 + n]; if (th) th.textContent = cmName(n);
    root.querySelectorAll('[data-act="cmc"][data-n="' + n + '"]').forEach(function (sel) { var r = findC(sel); if (r) sel.setAttribute('aria-label', cmName(n) + ' score on ' + r.text); });
    var sum = document.getElementById('tk-cmsum'); if (sum) sum.innerHTML = cmSum();
  }
  function focusAfter(sel) { var el = null; try { el = root.querySelector(sel); } catch (e) { el = null; } if (el) el.focus(); }
  function findC(el) { var r = el.closest('[data-c]'); return r && S.cm.f.filter(function (x) { return x.id === r.getAttribute('data-c'); })[0]; }
  function findO(el) { var r = el.closest('[data-o]'); if (!r) return null; var k = r.getAttribute('data-k'); return { k: k, o: S.tows[k].filter(function (x) { return x.id === r.getAttribute('data-o'); })[0] }; }
  function go(n) {
    S.done[S.step] = true; S.step = Math.max(0, Math.min(STEPS.length - 1, n)); render();
    var top = document.getElementById('toolkit'); if (top && top.scrollIntoView) top.scrollIntoView({ behavior: 'smooth', block: 'start' });
    var h = $('#tk-pane h2'); if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
    announce('Step ' + (S.step + 1) + ' of ' + STEPS.length + ': ' + STEPS[S.step]);
  }
  function hasData() { return !!(S.biz.name || S.biz.goal || S.pestle.some(function (f) { return f.on; }) || S.swot.S.length || S.swot.W.length || FF.some(function (f) { return ffAvg(f.k) != null; }) || S.cm.f.some(function (r) { return r.you > 0 || r.c.some(function (v) { return v > 0; }); }) || S.cm.names.some(function (n) { return n; }) || S.swot.O.some(function (x) { return !x.pid; }) || S.swot.T.some(function (x) { return !x.pid; }) || Object.keys(S.tows).some(function (k) { return S.tows[k].some(function (o) { return !o.auto; }); })); }
  var armT = {};
  function arm(btn, label, armed) {
    if (btn.getAttribute('data-sure') === '1') { clearTimeout(armT[btn.id]); btn.textContent = label; btn.removeAttribute('data-sure'); return true; }
    btn.textContent = armed; btn.setAttribute('data-sure', '1');
    armT[btn.id] = setTimeout(function () { btn.textContent = label; btn.removeAttribute('data-sure'); }, 4000);
    return false;
  }

  root.addEventListener('click', function (e) {
    var t = e.target.closest('button,[data-act]');
    if (!t) return;
    var a = t.getAttribute('data-act');
    if (t.hasAttribute('data-go')) return go(+t.getAttribute('data-go'));
    if (t.id === 'tk-next') return go(S.step + 1);
    if (t.id === 'tk-back') return go(S.step - 1);
    if (t.id === 'tk-example') { if (!hasData() || arm(t, 'Try it with an example', 'Click again to replace your answers')) { S = example(); render(); announce('Example loaded'); } return; }
    if (t.id === 'tk-reset') { if (arm(t, 'Start over', 'Click again to clear everything')) { S = blank(); render(); announce('All answers cleared'); } return; }
    var f, s, o;
    if (a === 'ot' && (f = findF(t))) { var v = t.getAttribute('data-v'); f.ot = f.ot === v ? '' : v; if (f.ot) f.on = true; delete S.hidden[f.id]; render(); }
    else if (a === 'fdel' && (f = findF(t))) { var fc = f.cat; S.pestle = S.pestle.filter(function (x) { return x !== f; }); render(); focusAfter('[data-addcat="' + fc + '"]'); announce('Removed'); }
    else if (a === 'fadd') { var inp = $('[data-addcat="' + t.getAttribute('data-cat') + '"]'); if (inp.value.trim()) { S.pestle.push({ id: id(), cat: t.getAttribute('data-cat'), text: inp.value.trim(), on: true, imp: 3, lik: 3, ot: '', custom: true }); render(); } }
    else if (a === 'sdel' && (s = findS(t))) { if (s.it.pid) { S.hidden[s.it.pid] = true; } S.swot[s.q] = S.swot[s.q].filter(function (x) { return x !== s.it; }); render(); focusAfter('[data-addq="' + s.q + '"]'); announce('Removed'); }
    else if (a === 'sadd') { var q = t.getAttribute('data-q'), i2 = $('[data-addq="' + q + '"]'); if (i2.value.trim()) { S.swot[q].push({ id: id(), text: i2.value.trim(), w: 2 }); render(); } }
    else if (a === 'chip') { S.swot[t.getAttribute('data-q')].push({ id: id(), text: t.textContent.replace(/^\+\s*/, ''), w: 2 }); render(); }
    else if (a === 'cmdel') { var rw = findC(t); if (rw) { S.cm.f = S.cm.f.filter(function (x) { return x !== rw; }); render(); focusAfter('[data-addcm]'); announce('Removed'); } }
    else if (a === 'cmadd') {
      var ci = $('[data-addcm]');
      if (S.cm.f.length >= 15) { var lm = document.getElementById('tk-cmlimit'); if (lm) lm.hidden = false; announce('Up to 15 factors. Remove one to add another.'); }
      else if (ci.value.trim()) { S.cm.f.push({ id: id(), text: ci.value.trim().slice(0, 60), on: true, imp: 3, you: 0, c: [0, 0, 0, 0], custom: true }); render(); }
    }
    else if (a === 'oadd') { S.tows[t.getAttribute('data-k')].push({ id: id(), text: '', imp: 3, eff: 3, pick: false }); render(); }
    else if (a === 'odel' && (o = findO(t))) { S.tows[o.k] = S.tows[o.k].filter(function (x) { return x !== o.o; }); render(); focusAfter('[data-act="oadd"][data-k="' + o.k + '"]'); announce('Option removed'); }
  });
  root.addEventListener('change', function (e) {
    var t = e.target, a = t.getAttribute('data-act'), f, s, o, rw;
    if (a === 'ff') { var fc = t.closest('[data-ff]'), k = fc && fc.getAttribute('data-ff'); if (k && S.ff[k]) { S.ff[k][+t.getAttribute('data-n')] = n15(t.value, 0); delete S.hidden['ff' + k]; render(); } return; }
    if (a === 'cmname') { S.cm.names[+t.getAttribute('data-n')] = t.value.slice(0, 60); save(); cmRelabel(+t.getAttribute('data-n')); return; }
    if ((a === 'cmon' || a === 'cmimp' || a === 'cmyou' || a === 'cmc') && (rw = findC(t))) {
      if (a === 'cmon') rw.on = t.checked; else if (a === 'cmimp') rw.imp = n15(t.value, 3); else if (a === 'cmyou') rw.you = n15(t.value, 0); else rw.c[+t.getAttribute('data-n')] = n15(t.value, 0);
      delete S.hidden['cm' + rw.id]; render(); return;
    }
    if (t.hasAttribute('data-b')) { S.biz[t.getAttribute('data-b')] = t.value; save(); return; }
    if (a === 'fon' && (f = findF(t))) { f.on = t.checked; delete S.hidden[f.id]; render(); }
    else if ((a === 'imp' || a === 'lik') && (f = findF(t))) { f[a] = n15(t.value, 3); f.on = true; delete S.hidden[f.id]; render(); }
    else if (a === 'w' && (s = findS(t))) { s.it.w = +t.value; s.it.wSet = true; render(); }
    else if ((a === 'oimp' || a === 'oeff') && (o = findO(t))) { o.o[a === 'oimp' ? 'imp' : 'eff'] = +t.value; render(); }
    else if (a === 'opick' && (o = findO(t))) { if (t.checked && pickedCount() >= 3) { t.checked = false; announce('You already have three priorities. Untick one first.'); return; } o.o.pick = t.checked; render(); }
  });
  root.addEventListener('input', function (e) {
    var t = e.target, a = t.getAttribute('data-act'), o, r;
    if (t.hasAttribute('data-b')) { S.biz[t.getAttribute('data-b')] = t.value; save(); }
    else if (a === 'cmname') { S.cm.names[+t.getAttribute('data-n')] = t.value.slice(0, 60); save(); }
    else if (a === 'otext' && (o = findO(t))) { o.o.text = t.value; o.o.auto = false; save(); var m = $('.tk-map'), pk = $('.tk-picks'); if (m) m.innerHTML = '<h3>Value vs effort</h3>' + map(); if (pk) pk.innerHTML = '<h3>Your priorities</h3>' + picks(); }
    else if ((a === 'sact' || a === 'sown') && (r = t.closest('[data-s]'))) { var k = r.getAttribute('data-s'); S.sop[k] = S.sop[k] || {}; S.sop[k][a === 'sact' ? 'act' : 'own'] = t.value; save(); }
  });
  root.addEventListener('keydown', function (e) {
    if (e.key !== 'Enter') return;
    var t = e.target;
    if (t.hasAttribute('data-addcat') || t.hasAttribute('data-addq') || t.hasAttribute('data-addcm')) { e.preventDefault(); var b = t.parentNode.querySelector('button'); if (b) b.click(); }
  });

  /* ---------- Example (fictional) ---------- */
  function example() {
    var x = blank();
    x.biz = { name: 'Coastline Windows & Doors (example)', industry: 'Manufacturing', province: 'British Columbia', size: '10–49', goal: 'Grow from $6M to $10M in revenue by 2029, with a quarter of sales from Alberta dealers, while keeping on-time delivery above 95%.' };
    var set = {
      'CUSMA joint review and US tariffs (steel, aluminum, autos, lumber)': [1, 4, 3, 'T'],
      'Interprovincial trade barriers being reduced': [1, 4, 3, 'O'],
      'Federal and provincial support programs for SMEs': [1, 3, 4, 'O'],
      'Bank of Canada interest-rate path and borrowing costs': [1, 4, 3, 'T'],
      'Input and material cost inflation': [1, 4, 4, 'T'],
      'Skilled-trade gaps and an ageing workforce': [1, 5, 4, 'T'],
      'Lower immigration and temporary foreign worker levels': [1, 3, 4, 'T'],
      'Customers shifting to online research and buying': [1, 3, 5, 'O'],
      'Buy-Canadian preference among customers': [1, 3, 3, 'O'],
      'Competitors adopting AI and automation': [1, 4, 4, 'T'],
      'Falling cost of automation and software': [1, 4, 4, 'O'],
      'Ransomware and other cyber threats': [1, 3, 3, 'T'],
      'Energy costs and industrial carbon pricing': [1, 2, 3, 'T']
    };
    x.pestle.forEach(function (f) { var v = set[f.text]; if (v) { f.on = !!v[0]; f.imp = v[1]; f.lik = v[2]; f.ot = v[3]; } });
    x.pestle.push({ id: id(), cat: 'En', text: 'Stricter BC energy-efficiency rules for windows', on: true, imp: 4, lik: 4, ot: 'O', custom: true });
    x.swot.S = [{ id: id(), text: 'Strong local reputation with builders', w: 3 }, { id: id(), text: 'Custom / made-to-order capability', w: 3 }, { id: id(), text: 'Skilled, experienced team', w: 2 }];
    x.swot.W = [{ id: id(), text: 'Manual quoting and paperwork', w: 3 }, { id: id(), text: 'Owner does most of the selling', w: 3 }];
    x.ff = { R: [4, 3, 4], N: [2, 2, 3], B: [4, 4, 2], Su: [3, 3, 4], Sb: [2, 2, 2] };
    x.cm.names = ['Regional window maker', 'Low-cost importer', 'Big-box home centres', ''];
    var cmv = { 'Price': [4, 3, [4, 3, 5, 0]], 'Quality': [5, 5, [4, 3, 2, 0]], 'Delivery speed and reliability': [4, 3, [4, 4, 3, 0]], 'Range or customization': [4, 5, [3, 2, 1, 0]],
      'Service and support': [3, 4, [3, 3, 2, 0]], 'Reputation and trust': [4, 5, [4, 3, 3, 0]], 'Online presence and ease of ordering': [3, 2, [4, 3, 5, 0]] };
    x.cm.f.forEach(function (r) { var v = cmv[r.text]; if (v) { r.imp = v[0]; r.you = v[1]; r.c = v[2].slice(); } });
    x.step = 5; x.done = { 0: true, 1: true, 2: true, 3: true, 4: true };
    S = x; syncExternal();
    x.tows.SO = [{ id: id(), text: 'Launch a high-efficiency window line for builders, ahead of the new BC energy rules', imp: 5, eff: 3, pick: true }];
    x.tows.WO = [{ id: id(), text: 'Move quoting to a configurator so dealers in Alberta can quote online', imp: 4, eff: 3, pick: true }, { id: id(), text: 'Hire a sales lead so the owner stops being the only seller', imp: 4, eff: 2, pick: false }];
    x.tows.ST = [{ id: id(), text: 'Lock in two-year supply agreements with builders who value our custom work', imp: 4, eff: 2, pick: true }];
    x.tows.WT = [{ id: id(), text: 'Automate glass cutting to cut dependence on hard-to-hire labour', imp: 4, eff: 4, pick: false }];
    x.sop = {};
    x.sop[x.tows.SO[0].id] = { act: 'Test two high-efficiency samples with three builders', own: 'Production manager' };
    x.sop[x.tows.WO[0].id] = { act: 'Shortlist three quoting configurators and run one demo', own: 'Owner' };
    x.sop[x.tows.ST[0].id] = { act: 'Offer two-year terms to the top five builders', own: 'Sales lead' };
    return x;
  }


  /* ---------- Emailed report (main.js sends the form to the report worker with report_kind=strategy) ---------- */
  var SITE = 'https://www.chmltech.com/';
  function reportSecs() {
    syncExternal();
    var b = S.biz, secs = [], n = 1, p = priorities();
    secs.push([(n++) + '. Three-year goal', b.goal || 'Not set yet.']);
    secs.push([(n++) + '. Our three strategic priorities', p.length ? p.map(function (r, i) {
      var v = S.sop[r.x.id] || {};
      return (i + 1) + '. ' + r.x.text + '\n   ' + TOWS[r.k][0] + ', value ' + r.x.imp + ', effort ' + r.x.eff + ' (' + quad(r.x) + ')' +
        '\n   First 90-day action: ' + (v.act || 'to be set') + '\n   Owner: ' + (v.own || 'to be set');
    }).join('\n') : 'No strategy options yet.']);
    var sw = ['S', 'W', 'O', 'T'].map(function (q) { var l = ranked(q); return QS[q][0] + ':\n' + (l.length ? l.map(function (x) { return '- ' + x.text + ' (' + ['', 'minor', 'matters', 'matters a lot'][x.w] + ')'; }).join('\n') : '- none'); });
    secs.push([(n++) + '. Where we stand (SWOT)', sw.join('\n\n')]);
    var on = S.pestle.filter(function (f) { return f.on; }).sort(function (a, c) { return score(c) - score(a); });
    secs.push([(n++) + '. Forces to watch (PESTLE)', on.length ? on.map(function (f) { return '- ' + score(f) + ' of 25: ' + f.text + ' (' + catName(f.cat) + (f.ot ? ', ' + (f.ot === 'O' ? 'opportunity' : 'threat') : '') + ')'; }).join('\n') : 'No forces rated.']);
    var att = ffAttract(), ffl = FF.map(function (f) { var a = ffAvg(f.k); return '- ' + f.n + ': ' + (a == null ? 'not rated' : fmt1(a) + ' out of 5, ' + ffBand(a).toLowerCase() + ' pressure'); });
    if (FF.some(function (f) { return ffAvg(f.k) != null; })) secs.push([(n++) + '. Your market (Five Forces)', ffl.join('\n') + '\n\n' + (att == null ? 'Rate all five forces to see market attractiveness.' : 'Market attractiveness: ' + attLabel(att) + ', ' + fmt1(att) + ' out of 5 (5 = very attractive).')]);
    var usS = cmScore(function (r) { return r.you; });
    if (usS != null) {
      var lines = ['- Us: ' + fmt1(usS) + ' out of 5'];
      [0, 1, 2, 3].forEach(function (i) { if (cmUsed(i)) lines.push('- ' + cmName(i) + ': ' + fmt1(cmScore(function (r) { return r.c[i]; })) + ' out of 5'); });
      var gaps = S.cm.f.map(function (r) { var g = cmGap(r); return g ? '- ' + r.text + ' (importance ' + r.imp + '): us ' + r.you + ' vs best ' + g.best + ', gap ' + (g.gap > 0 ? '+' : '') + g.gap : null; }).filter(Boolean);
      secs.push([(n++) + '. Competitive position', 'Weighted score (by importance to customers):\n' + lines.join('\n') + (gaps.length ? '\n\nBy factor:\n' + gaps.join('\n') : '')]);
    }
    var opts = allOptions();
    secs.push([(n++) + '. All strategy options (TOWS)', opts.length ? opts.map(function (r) { return '- ' + r.k + ': ' + r.x.text + ' (value ' + r.x.imp + ', effort ' + r.x.eff + ', ' + quad(r.x) + (r.x.pick ? ', priority' : '') + ')'; }).join('\n') : 'No options written yet.']);
    secs.push([(n++) + '. Next steps', '- Put this page where your team sees it and review it every quarter.\n- Redo the PESTLE and Five Forces scan once a year, or when something big changes.\n- Free Excel workbook with a quarterly review tab ' + SITE + 'business-strategy-toolkit#contents\n- Find funding for your priorities ' + SITE + 'funding']);
    secs.push([(n++) + '. Important', 'This is a planning aid based on your answers. It is not financial, legal or tax advice.']);
    return secs;
  }
  function hasReport() { return !!(S.biz.goal || allOptions().length || S.pestle.some(function (f) { return f.on; }) || S.swot.S.length || S.swot.W.length); }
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
      var who = String((document.getElementById('tk-rname') || {}).value || '').trim(), co = String((document.getElementById('tk-rco') || {}).value || '').trim();
      var date = new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' });
      function col(c) { doc.setTextColor(c[0], c[1], c[2]); }
      function head() { if (logo) doc.addImage(logo.d, 'PNG', M, 9, 12 * logo.r, 12, 'chmllogo', 'FAST'); doc.setFont('helvetica', 'normal'); doc.setFontSize(8.5); col(MUT);
        doc.text('Business Strategy Toolkit  |  Strategy on a Page', W - M, 15, { align: 'right' }); doc.text(date, W - M, 19, { align: 'right' });
        doc.setDrawColor(NAVY[0], NAVY[1], NAVY[2]); doc.setLineWidth(0.6); doc.line(M, 24, W - M, 24); y = 32; }
      function room(h) { if (y + h > 274) { doc.addPage(); head(); } }
      function para(t, o) { o = o || {}; var size = o.size || 9.6, lh = size * 0.47, x = M + (o.ind || 0), w = CW - (o.ind || 0);
        doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal'); var lines = doc.splitTextToSize(pdfTxt(t), w - (o.hang || 0));
        room(lh * lines.length + 1); doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal');
        lines.forEach(function (ln, i) { col(o.color || [40, 48, 62]); doc.text(ln, x + (i && o.hang ? o.hang : 0), y); y += lh; }); }
      head();
      doc.setFillColor(NAVY[0], NAVY[1], NAVY[2]); doc.rect(M, y - 4, CW, 30, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(21); doc.setTextColor(255, 255, 255); doc.text('Your Strategy on a Page', M + 7, y + 7);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(10.5);
      doc.text(pdfTxt('Prepared for ' + ([who, S.biz.name || co].filter(Boolean).join(', ') || 'your business')).slice(0, 95), M + 7, y + 15);
      doc.text(pdfTxt([S.biz.industry, S.biz.province, date].filter(Boolean).join('  |  ')).slice(0, 95), M + 7, y + 21);
      y += 34;
      secs.forEach(function (sec) {
        room(28); y += 3; doc.setFont('helvetica', 'bold'); doc.setFontSize(13); col(NAVY); doc.text(pdfTxt(sec[0]), M, y);
        doc.setDrawColor(LINE[0], LINE[1], LINE[2]); doc.setLineWidth(0.3); doc.line(M, y + 2, W - M, y + 2); y += 8;
        String(sec[1]).split('\n').forEach(function (ln) {
          if (!ln.trim()) { y += 2.5; return; }
          var t = pdfTxt(ln);
          if (/^\d+\. /.test(t)) { room(22); y += 1; para(t, { bold: true, color: NAVY, size: 10.2, hang: 4 }); return; }
          if (/^(Strengths|Weaknesses|Opportunities|Threats|Weighted score|By factor)/.test(t)) { room(12); para(t, { bold: true, color: NAVY, size: 10 }); return; }
          if (/^- /.test(t)) { var uu = /(https?:\/\/\S+)$/.exec(t); para('•  ' + (uu ? t.slice(2, uu.index).replace(/\s+$/, '') : t.slice(2)), { ind: 2, hang: 4 });
            if (uu) { room(6); doc.setFontSize(9); doc.setFont('helvetica', 'bold'); doc.setTextColor(BLUE[0], BLUE[1], BLUE[2]); doc.textWithLink(uu[1].replace('https://', ''), M + 6, y, { url: uu[1] }); y += 4.5; } return; }
          para(t.trim(), { ind: /^\s{3}/.test(ln) ? 5 : 0 });
        });
        y += 2;
      });
      room(30); y += 4; doc.setFillColor(232, 238, 247); doc.rect(M, y, CW, 20, 'F');
      doc.setFont('helvetica', 'bold'); doc.setFontSize(11); col(NAVY); doc.text('Pressure-test your priorities', M + 6, y + 8);
      doc.setFont('helvetica', 'normal'); doc.setFontSize(9.5); doc.text('Free 30-minute strategy review:  www.chmltech.com/book   |   info@chmltech.com', M + 6, y + 14.5);
      doc.link(M, y, CW, 20, { url: SITE + 'book' });
      var np = doc.getNumberOfPages();
      for (var i = 1; i <= np; i++) { doc.setPage(i); doc.setDrawColor(LINE[0], LINE[1], LINE[2]); doc.setLineWidth(0.3); doc.line(M, 283, W - M, 283); doc.setFont('helvetica', 'normal'); doc.setFontSize(8); col(MUT);
        doc.text('Chmltech Ltd.  |  Vancouver, BC  |  www.chmltech.com', M, 288); doc.text('Page ' + i + ' of ' + np, W - M, 288, { align: 'right' }); }
      doc.setProperties({ title: 'Your Strategy on a Page — Chmltech', author: 'Chmltech Ltd.', subject: 'Business Strategy Toolkit report' });
      var slug = (S.biz.name || co || 'Report').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^A-Za-z0-9]+/g, '_').replace(/^_|_$/g, '').slice(0, 40) || 'Report';
      return { doc: doc, file: 'Chmltech_Strategy_on_a_Page_' + slug + '.pdf' };
    });
  }
  window.ChmlReportText = function () { return hasReport() ? (S.biz.name ? 'Business: ' + S.biz.name + '\n' : '') + (S.biz.size ? 'Employees: ' + S.biz.size + '\n' : '') + 'Province: ' + S.biz.province + '\n\n' + reportSecs().map(function (x) { return x[0] + '\n' + x[1]; }).join('\n\n') : ''; };
  window.ChmlReportIndustry = function () { return S.biz.industry || ''; };
  window.ChmlReportPdf = function () { return makePdf().then(function (o) { return { blob: o.doc.output('blob'), file: o.file }; }); };
  if (/[?&]bstest=1/.test(location.search)) window.ChmlBSTest = { pdf: makePdf, text: window.ChmlReportText };

  document.addEventListener('click', function (e) { var b = e.target.closest('[data-tk-start]'); if (b) { var w = document.getElementById('toolkit'); if (w) w.scrollIntoView({ behavior: 'smooth' }); } });
  render();
})();
