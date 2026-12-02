/* Reorder Point & Safety Stock Calculator – page UI (V5.101).
   Engine: assets/js/reorder-engine.js (generated from content/tools/reorder/engine.mjs).
   Files never leave the browser. Clarity events: rc_sample, rc_upload, rc_upload_error,
   rc_line_open, rc_whatif, rc_tab_po, rc_tab_abc, rc_copy_po, rc_copy_abc, rc_abc_counts, rc_copy_list, rc_lang_fr, rc_book_call. */
(function () {
  const E = window.ReorderEngine; const root = document.getElementById('rc');
  if (!E || !root) return;
  const SAMPLE_URL = root.dataset.sample;
  const $ = id => document.getElementById(id);
  const ev = (() => { const seen = {}; return (name, once) => { if (once && seen[name]) return; seen[name] = 1; try { window.clarity && window.clarity('event', name); } catch (e) {} }; })();
  const T = {
    fr: { k1: "articles à commander", k2: "valeur des bons de commande", k3: "articles A à risque de rupture", k4: "argent immobilisé en surstock", tlist: "Liste de commande", tpo: "Bons de commande", tabc: "Vue ABC", hstatus: "Statut", hitem: "Article", hcls: "Classe", hpos: "En stock + commandé", hrop: "Point de commande", hqty: "Qté à commander", hval: "Valeur", tap: "Sélectionnez une ligne pour voir pourquoi.", whatif: "Et si…", lt: "Les délais changent", dm: "La demande change", svc: "Niveau de service par classe (%)", svcn: "A / B / C. Plus élevé = plus de stock de sécurité.", reset: "Réinitialiser", upload: "Téléverser un CSV", sample: "Charger l’exemple", all: "Tous", order: "Commander", watch: "À surveiller", overstock: "Surstock", ok: "OK", copy: "Copier le bon", copied: "Copié", lines: "lignes", nopo: "Aucune commande nécessaire.", copyall: "Copier la liste (CSV)", items: "articles", ofval: "de la valeur annuelle", why: "Les explications des lignes sont en anglais.", cuts0: "Seuils ABC (%)", cutsn: "A / B, en part cumulée de la valeur annuelle.",
      xaxis: "% cumulé des articles (classés par valeur annuelle)", yleft: "Part de la valeur", yright: "Part cumulée", pareto: "Courbe 80/20 (Pareto)", figT1: "Les 20 % d’articles les plus importants représentent", figT2: "de la valeur annuelle", cumline: "Part cumulée", cutline: "Seuil A",
      kItems: "articles analysés", itemsH: "Articles", kValue: "de valeur annuelle", kA: "articles de classe A", ofItems: "des articles", ofVal: "de la valeur", kTop20: "valeur des 20 % premiers articles", k8020: "test 80/20", kHalf: "articles pour la moitié de la valeur", kBottom: "valeur de la moitié inférieure", kGini: "coefficient de Gini", kGiniS: "0 = égal, 1 = un seul article",
      hFind: "Constats clés", enNote: "Les constats sont rédigés en anglais.", hConc: "Concentration de la valeur", topItems: "Part des articles", value: "Valeur ($)", pVal: "% de la valeur", lever: "Levier", target: "Objectif", needed: "Articles requis", pItems: "% des articles", lastCls: "Classe du dernier", top: "Top", leverNote: "Levier = part de la valeur ÷ part des articles. 1,0× signifie que tous les articles valent autant.",
      hProfile: "Profil des classes", cls: "Classe", annual: "Valeur annuelle ($)", cumI: "% cumulé articles", cumV: "% cumulé valeur", lowest: "Minimum ($)", median: "Médiane ($)", highest: "Maximum ($)", svc: "Service · cycle", profileNote: "Le minimum des classes A et B est la valeur qu’un article doit atteindre pour y entrer.",
      hSup: "Classes par fournisseur", supplier: "Fournisseur", pTotal: "% du total", fromA: "% de la valeur en A", others: "autres fournisseurs",
      hTail: "Longue traîne", group: "Groupe", under: "Moins de", perYear: "par an", noSales: "Aucune vente sur la période", tailNote: "Les seuils sont cumulatifs (moins de 2 500 $ inclut moins de 500 $).",
      hSens: "Sensibilité aux seuils", cuts: "Seuils", nA: "Nb A", nB: "Nb B", nC: "Nb C", aShare: "Part de valeur A", needA: "Valeur requise pour A ($)", current: "actuel", sensNote: "Même règle que la liste : un article est en A si la part cumulée à son rang ne dépasse pas le seuil A.",
      hCount: "Effort de comptage et valeur", perItem: "Comptages / article / an", perYearH: "Comptages / an", perWeek: "Comptages / semaine", effort: "% de l’effort", ratio: "Effort ÷ valeur", total: "Total", countNote: "Modifiez les fréquences de comptage. Effort ÷ valeur supérieur à 1 : la classe reçoit plus de comptages que sa valeur ne le justifie.",
      copyabc: "Copier le classement ABC (CSV)", nodata: "Chargez un fichier pour voir l’analyse ABC." },
    en: { all: "All", order: "Order now", watch: "Watch", overstock: "Overstock", ok: "OK", copy: "Copy PO", copied: "Copied", lines: "lines", nopo: "No orders needed.", copyall: "Copy list (CSV)", items: "items", ofval: "of annual value", why: "",
      xaxis: "Cumulative % of items (ranked by annual value, highest first)", yleft: "Share of value in band", yright: "Cumulative share of value", pareto: "80/20 (Pareto) plot", figT1: "The top 20% of items account for", figT2: "of annual value", cumline: "Cumulative share", cutline: "A cut-off",
      kItems: "items analysed", itemsH: "Items", kValue: "annual value", kA: "Class A items", ofItems: "of items", ofVal: "of value", kTop20: "of value from the top 20% of items", k8020: "the 80/20 test", kHalf: "items make up half of value", kBottom: "of value from the bottom half", kGini: "Gini coefficient", kGiniS: "0 = equal, 1 = one item",
      hFind: "Key findings", enNote: "", hConc: "How concentrated is value?", topItems: "Top share of items", value: "Value ($)", pVal: "% of value", lever: "Leverage", target: "Value target", needed: "Items needed", pItems: "% of items", lastCls: "Class of last item", top: "Top", leverNote: "Leverage = share of value ÷ share of items. 1.0× would mean every item is worth the same.",
      hProfile: "Class profile", cls: "Class", annual: "Annual value ($)", cumI: "Cum. % items", cumV: "Cum. % value", lowest: "Lowest ($)", median: "Median ($)", highest: "Highest ($)", svc: "Service · cycle", profileNote: "Lowest value for A and B = what an item needs to reach that class. Service level and review cycle are the settings used for the reorder points.",
      hSup: "Classes by supplier", supplier: "Supplier", pTotal: "% of total", fromA: "% of value from A", others: "other suppliers",
      hTail: "Long tail", group: "Group", under: "Under", perYear: "a year", noSales: "No sales in the period", tailNote: "Thresholds are cumulative (under $2,500 includes under $500). Review these items for order-on-demand, clearance or delisting.",
      hSens: "Cut-off sensitivity", cuts: "Cut-offs", nA: "# A", nB: "# B", nC: "# C", aShare: "A share of value", needA: "Value needed for A ($)", current: "current", sensNote: "Same rule as the reorder list: an item is A if the cumulative share at its rank is at or below the A cut-off. Change the cut-offs in the What if… panel.",
      hCount: "Counting effort versus value", perItem: "Counts / item / year", perYearH: "Counts / year", perWeek: "Counts / week", effort: "% of count effort", ratio: "Effort ÷ value", total: "Total", countNote: "Edit the count frequencies (default: A monthly, B quarterly, C twice a year). Effort ÷ value above 1 means a class gets more counting than its value justifies.",
      copyabc: "Copy ABC ranking (CSV)", nodata: "Load a file to see the ABC review." }
  };
  const EN = {}; root.querySelectorAll('[data-i]').forEach(e => EN[e.dataset.i] = e.textContent);
  let lang = 'en', items = [], filter = 'all', open = null, result = null, sampleText = null;
  const t = k => (T[lang] && T[lang][k]) || T.en[k] || EN[k] || k;
  const money = n => '$' + Math.round(n).toLocaleString('en-CA');
  const num = n => Math.round(n).toLocaleString('en-CA');
  const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  function opts() {
    const sv = id => Math.min(0.999, Math.max(0.5, Number($(id).value) / 100 || 0.9));
    const aCut = Math.min(0.99, Math.max(0.3, Number($('rc-cA').value) / 100 || 0.8)), bCut = Math.min(0.999, Math.max(aCut + 0.001, Number($('rc-cB').value) / 100 || 0.95));
    return { leadTimeFactor: Number($('rc-lt').value), demandFactor: Number($('rc-dm').value), aCut, bCut, service: { A: sv('rc-sA'), B: sv('rc-sB'), C: sv('rc-sC') } };
  }
  function say(h, err) { const m = $('rc-msg'); m.innerHTML = h; m.className = 'rc-msg' + (err ? ' err' : ''); m.hidden = false; }
  function load(text, name, isSample) {
    const parsed = E.rowsToItems(E.parseCSV(text));
    if (parsed.missing.length || !parsed.items.length) {
      say(`Could not read <b>${esc(name)}</b>: missing ${esc(parsed.missing.join(', ') || 'item rows')}. See <a href="#rc-format">what the file needs</a>.`, true);
      if (!isSample) ev('rc_upload_error'); return;
    }
    items = parsed.items; open = null; filter = 'all';
    const mapped = Object.entries(parsed.map).map(([k, i]) => `${k} ← “${esc(parsed.header[i])}”`).join(' · ');
    say(`<b>${esc(name)}</b>: ${items.length} items, ${parsed.weekly.length} weeks of sales.${isSample ? ' Fictional sample data.' : ' Your file stays in this browser.'} <details><summary>Columns read</summary><span>${mapped}</span></details>`);
    run();
  }
  function run() {
    $('rc-ltv').textContent = '×' + Number($('rc-lt').value).toFixed(1); $('rc-dmv').textContent = '×' + Number($('rc-dm').value).toFixed(1);
    result = E.analyse(items, opts()); const s = result.summary;
    $('rc-k1').textContent = num(s.toOrder); $('rc-k2').textContent = money(s.poValue); $('rc-k3').textContent = num(s.aAtRisk); $('rc-k4').textContent = money(s.overstockValue);
    drawFilters(); drawList(); drawPO(); drawABC();
  }
  function drawFilters() {
    const c = { all: result.rows.length }; for (const r of result.rows) c[r.status] = (c[r.status] || 0) + 1;
    $('rc-filters').innerHTML = ['all', 'order', 'watch', 'overstock', 'ok'].map(k => `<button type="button" class="rc-chip" data-f="${k}" aria-pressed="${filter === k}">${t(k)} (${c[k] || 0})</button>`).join('') + `<button type="button" class="rc-chip" id="rc-copylist">${t('copyall')}</button>`;
  }
  function drawList() {
    const rows = result.rows.filter(r => filter === 'all' || r.status === filter);
    $('rc-rows').innerHTML = rows.map(r => `<tr class="rc-item" tabindex="0" data-sku="${esc(r.sku)}" aria-expanded="${open === r.sku}">
      <td><span class="rc-st ${r.status}">${t(r.status)}</span></td>
      <td><div class="rc-sku">${esc(r.sku)}</div><div class="rc-desc">${esc(r.description)}</div></td>
      <td class="rc-hide-s rc-cls">${r.cls}</td><td class="rc-n rc-hide-s">${num(r.position)}</td><td class="rc-n rc-hide-s">${num(r.rop)}</td>
      <td class="rc-n"><b>${r.orderQty ? num(r.orderQty) : '–'}</b></td><td class="rc-n rc-hide-s">${r.orderQty ? money(r.orderValue) : ''}</td></tr>` +
      (open === r.sku ? `<tr class="rc-why"><td colspan="7">${esc(r.reason)}<div class="rc-meta">Avg ${r.d.toFixed(1)}/week · variability ${r.sdD.toFixed(1)} · lead time ${r.lt.toFixed(1)} wk · safety stock ${num(r.ss)} · supplier ${esc(r.supplier || '–')}${lang === 'fr' ? ' · ' + T.fr.why : ''}</div></td></tr>` : '')).join('');
  }
  function poText(p) { return [`Purchase order – ${p.supplier}`, ...p.lines.map(r => `${r.sku}\t${r.description}\t${r.orderQty}\t@ ${r.unitCost.toFixed(2)}\t= ${r.orderValue.toFixed(2)}`), `Total\t${p.total.toFixed(2)}`].join('\n'); }
  function drawPO() {
    $('rc-v-po').innerHTML = result.pos.length ? result.pos.map((p, i) => `<div class="rc-po"><h3><span>${esc(p.supplier)}</span><span>${money(p.total)} · ${p.lines.length} ${t('lines')}</span></h3>
      <div class="rc-scroll"><table><thead><tr><th>SKU</th><th>${t('hitem')}</th><th class="rc-n">${t('hqty')}</th><th class="rc-n">${t('hval')}</th></tr></thead><tbody>
      ${p.lines.map(r => `<tr><td class="rc-sku">${esc(r.sku)}</td><td>${esc(r.description)}</td><td class="rc-n">${num(r.orderQty)}</td><td class="rc-n">${money(r.orderValue)}</td></tr>`).join('')}</tbody></table></div>
      <button type="button" class="rc-act" data-po="${i}">${t('copy')}</button></div>`).join('') : `<p class="rc-po">${t('nopo')}</p>`;
  }
  let counts = { A: 12, B: 4, C: 2 }, review = null;
  const pc = x => Math.round(x * 100) + '%', pc1 = x => (Math.round(x * 1000) / 10).toLocaleString('en-CA') + '%';
  const COL = { A: '#0B2A5A', B: '#0B6FA4', C: '#4D7F12' };
  function pareto(rv) {
    const W = 680, H = 300, L = 46, Rm = 46, Tm = 26, Bm = 44, pw = W - L - Rm, ph = H - Tm - Bm, n = rv.bands.length;
    if (!n) return '';
    const maxBand = Math.max(...rv.bands.map(b => b.A + b.B + b.C), 0.0001), stepL = [0.01, 0.02, 0.05, 0.1, 0.2, 0.25].find(q => Math.ceil(maxBand / q - 1e-9) <= 5) || 0.25, nT = Math.ceil(maxBand / stepL - 1e-9), top = nT * stepL;
    const bw = pw / n, yL = v => Tm + ph - v / top * ph, yR = v => Tm + ph - v * ph, x = i => L + i * bw;
    let g = '';
    for (let k = 0; k <= nT; k++) { const v = stepL * k, y = yL(v); g += `<line x1="${L}" x2="${L + pw}" y1="${y}" y2="${y}" stroke="#E6E6E6"/><text x="${L - 6}" y="${y + 4}" text-anchor="end">${pc(v)}</text>`; }
    for (let k = 0; k <= 4; k++) g += `<text x="${L + pw + 6}" y="${yR(k / 4) + 4}">${pc(k / 4)}</text>`;
    rv.bands.forEach((b, i) => { let y0 = Tm + ph; for (const c of ['A', 'B', 'C']) { if (!b[c]) continue; const h = b[c] / top * ph; y0 -= h; g += `<rect x="${x(i) + bw * 0.12}" y="${y0}" width="${bw * 0.76}" height="${h}" fill="${COL[c]}"><title>${b.label} of items, class ${c}: ${pc1(b[c])} of value</title></rect>`; } });
    const step = n > 10 ? 2 : 1;
    rv.bands.forEach((b, i) => { if ((i + 1) % step === 0 || n <= 10) g += `<text x="${x(i) + bw / 2}" y="${Tm + ph + 16}" text-anchor="middle">${b.label}</text>`; });
    const pts = rv.bands.map((b, i) => [x(i) + bw / 2, yR(b.cum)]);
    const ycut = yR(rv.options.aCut);
    g += `<line x1="${L}" x2="${L + pw}" y1="${ycut}" y2="${ycut}" stroke="#7F7F7F" stroke-dasharray="5 4"/><text x="${L + pw - 4}" y="${ycut - 5}" text-anchor="end" class="rc-cut">A cut-off ${pc(rv.options.aCut)}</text>`;
    g += `<polyline points="${pts.map(p => p.join(',')).join(' ')}" fill="none" stroke="#1F3864" stroke-width="2.5"/>`;
    pts.forEach((p, i) => { g += `<circle cx="${p[0]}" cy="${p[1]}" r="3.2" fill="#1F3864"><title>Top ${rv.bands[i].label} of items: ${pc1(rv.bands[i].cum)} of value</title></circle>`; });
    for (const f of [0.2, 0.5]) { const i = Math.round(f * n) - 1; if (i >= 0 && i < n) g += `<text x="${pts[i][0]}" y="${pts[i][1] - 9}" text-anchor="middle" class="rc-lab">${pc(rv.bands[i].cum)}</text>`; }
    g += `<text x="${L + pw / 2}" y="${H - 6}" text-anchor="middle">${t('xaxis')}</text>`;
    g += `<text transform="translate(12 ${Tm + ph / 2}) rotate(-90)" text-anchor="middle">${t('yleft')}</text><text transform="translate(${W - 8} ${Tm + ph / 2}) rotate(90)" text-anchor="middle">${t('yright')}</text>`;
    const t20 = rv.tops.find(q => Math.abs(q.p - 0.2) < 1e-9);
    return `<figure class="rc-fig"><figcaption>${t20 ? `${t('figT1')} ${pc(t20.share)} ${t('figT2')}` : t('pareto')}</figcaption>
      <div class="rc-scroll"><svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${t('pareto')}" class="rc-pareto">${g}</svg></div>
      <div class="rc-legend"><span><i style="background:${COL.A}"></i>Class A</span><span><i style="background:${COL.B}"></i>Class B</span><span><i style="background:${COL.C}"></i>Class C</span><span><i class="ln"></i>${t('cumline')}</span><span><i class="dash"></i>${t('cutline')}</span></div></figure>`;
  }
  const tbl = (head, rows, cls = '') => `<div class="rc-scroll"><table class="rc-rv ${cls}"><thead><tr>${head.map((h, i) => `<th${i ? ' class="rc-n"' : ''}>${h}</th>`).join('')}</tr></thead><tbody>${rows.join('')}</tbody></table></div>`;
  const td = (v, n = true) => `<td${n ? ' class="rc-n"' : ''}>${v}</td>`;
  const chip = c => `<b class="rc-cchip rc-c${c}">${c}</b>`;
  function drawABC() {
    const rv = review = E.abcReview(result, { counts });
    if (!rv.n) { $('rc-v-abc').innerHTML = `<p class="rc-note">${t('nodata')}</p>`; return; }
    const A = rv.classes[0], t20 = rv.tops.find(q => Math.abs(q.p - 0.2) < 1e-9), t50 = rv.targets.find(q => Math.abs(q.t - 0.5) < 1e-9);
    const kpi = (v, l, s) => `<div class="rc-kpi"><b>${v}</b><span>${l}</span>${s ? `<small>${s}</small>` : ''}</div>`;
    const seen = new Set(), tops = rv.tops.filter(q => !seen.has(q.k) && seen.add(q.k));
    let h = `<div class="rc-kpis rc-kpis6">${kpi(num(rv.n), t('kItems'), `${money(rv.total)} ${t('kValue')}`)}${kpi(num(A.count), t('kA'), `${pc(A.pctItems)} ${t('ofItems')}, ${pc(A.pctValue)} ${t('ofVal')}`)}${t20 ? kpi(pc(t20.share), t('kTop20'), t('k8020')) : ''}${t50 ? kpi(num(t50.k), t('kHalf'), `${pc1(t50.pct)} ${t('ofItems')}`) : ''}${kpi(pc1(1 - (rv.bands.length ? rv.bands[Math.round(rv.bands.length / 2) - 1].cum : 0)), t('kBottom'), t('ofVal'))}${kpi(rv.gini.toFixed(2), t('kGini'), t('kGiniS'))}</div>`;
    h += `<h3>${t('hFind')}</h3><ul class="rc-find">${rv.findings.map(f => `<li>${esc(f)}</li>`).join('')}</ul>${lang === 'fr' ? `<p class="rc-note">${t('enNote')}</p>` : ''}`;
    h += `<h3>${t('pareto')}</h3>${pareto(rv)}`;
    h += `<h3>${t('hConc')}</h3><div class="rc-two">` +
      tbl([t('topItems'), t('itemsH'), t('value'), t('pVal'), t('lever')], tops.map(q => `<tr><td>${t('top')} ${pc(q.p)}</td>${td(num(q.k))}${td(money(q.value))}${td(pc1(q.share))}${td(q.leverage.toFixed(1) + '×')}</tr>`)) +
      tbl([t('target'), t('needed'), t('pItems'), t('lastCls')], rv.targets.map(q => `<tr><td>${pc(q.t)} ${t('ofVal')}</td>${td(num(q.k))}${td(pc1(q.pct))}${td(chip(q.cls))}</tr>`)) + `</div><p class="rc-note">${t('leverNote')}</p>`;
    h += `<h3>${t('hProfile')}</h3>` + tbl([t('cls'), t('itemsH'), t('pItems'), t('annual'), t('pVal'), t('cumI'), t('cumV'), t('lowest'), t('median'), t('highest'), t('lever'), t('svc')],
      rv.classes.map(c => `<tr><td>${chip(c.cls)}</td>${td(num(c.count))}${td(pc1(c.pctItems))}${td(money(c.value))}${td(pc1(c.pctValue))}${td(pc1(c.cumItems))}${td(pc1(c.cumValue))}${td(money(c.min))}${td(money(c.median))}${td(money(c.max))}${td(c.leverage.toFixed(1) + '×')}${td(pc1(c.service) + ' · ' + c.reviewWeeks + ' wk')}</tr>`)) +
      `<p class="rc-note">${t('profileNote')}</p>`;
    const sups = rv.suppliers.slice(0, 10), rest = rv.suppliers.slice(10);
    const supRow = g => `<tr><td>${esc(g.supplier)}</td>${td(g.A)}${td(g.B)}${td(g.C)}${td(g.items)}${td(money(g.value))}${td(pc1(g.share))}${td(pc(g.aValueShare))}</tr>`;
    let other = '';
    if (rest.length) { const o = rest.reduce((s, g) => ({ A: s.A + g.A, B: s.B + g.B, C: s.C + g.C, items: s.items + g.items, value: s.value + g.value, aValue: s.aValue + g.aValue }), { A: 0, B: 0, C: 0, items: 0, value: 0, aValue: 0 });
      other = supRow({ supplier: `${rest.length} ${t('others')}`, ...o, share: o.value / (rv.total || 1), aValueShare: o.value > 0 ? o.aValue / o.value : 0 }); }
    h += `<h3>${t('hSup')}</h3>` + tbl([t('supplier'), 'A', 'B', 'C', t('itemsH'), t('annual'), t('pTotal'), t('fromA')], sups.map(supRow).concat(other));
    h += `<h3>${t('hTail')}</h3>` + tbl([t('group'), t('itemsH'), t('pItems'), t('annual'), t('pVal')],
      rv.tail.map(g => `<tr><td>${t('under')} ${money(g.under)} ${t('perYear')}</td>${td(num(g.count))}${td(pc1(g.pctItems))}${td(money(g.value))}${td(pc1(g.share))}</tr>`).concat(`<tr><td>${t('noSales')}</td>${td(num(rv.noSales))}${td(pc1(rv.noSales / rv.n))}${td('–')}${td('–')}</tr>`)) +
      `<p class="rc-note">${t('tailNote')}</p>`;
    h += `<h3>${t('hSens')}</h3>` + tbl([t('cuts'), t('nA'), t('nB'), t('nC'), t('aShare'), t('needA')],
      rv.sensitivity.map(q => `<tr${q.current ? ' class="rc-cur"' : ''}><td>A ${pc(q.a)} / B ${pc(q.b)}${q.current ? ` (${t('current')})` : ''}</td>${td(num(q.nA))}${td(num(q.nB))}${td(num(q.nC))}${td(pc1(q.aShare))}${td(money(q.minA))}</tr>`)) +
      `<p class="rc-note">${t('sensNote')}</p>`;
    h += `<h3>${t('hCount')}</h3>` + tbl([t('cls'), t('itemsH'), t('perItem'), t('perYearH'), t('perWeek'), t('pVal'), t('effort'), t('ratio')],
      rv.counting.map(c => `<tr><td>${chip(c.cls)}</td>${td(num(c.count))}<td class="rc-n"><input type="number" min="0" max="52" step="1" value="${c.perItem}" data-count="${c.cls}" aria-label="${t('perItem')} ${c.cls}"></td>${td(num(c.perYear))}${td((Math.round(c.perWeek * 10) / 10).toLocaleString('en-CA'))}${td(pc1(c.value))}${td(pc1(c.effort))}${td(c.ratio === null ? '–' : c.ratio.toFixed(2) + '×')}</tr>`)
        .concat(`<tr class="rc-tot"><td>${t('total')}</td>${td(num(rv.n))}${td('')}${td(num(rv.countsYear))}${td((Math.round(rv.countsYear / 52 * 10) / 10).toLocaleString('en-CA'))}${td('100%')}${td('100%')}${td('')}</tr>`)) +
      `<p class="rc-note">${t('countNote')}</p>`;
    h += `<div class="rc-btns rc-abc-act"><button type="button" class="rc-act" id="rc-copyabc">${t('copyabc')}</button></div>`;
    $('rc-v-abc').innerHTML = h;
  }
  function abcCSV() {
    const rows = [...result.rows].sort((a, b) => a.rank - b.rank);
    return E.toCSV([['Rank', 'SKU', 'Description', 'Supplier', 'Annual units', 'Unit cost', 'Annual value', 'Share of value', 'Cumulative share', 'Class'],
      ...rows.map(r => [r.rank, r.sku, r.description, r.supplier, Math.round(r.annualUnits), r.unitCost, r.annualValue.toFixed(2), (r.share * 100).toFixed(2) + '%', (r.cumShare * 100).toFixed(2) + '%', r.cls])]);
  }
  async function copy(text, btn) {
    try { await navigator.clipboard.writeText(text); const o = btn.textContent; btn.textContent = t('copied'); setTimeout(() => btn.textContent = o, 1400); }
    catch (e) { say('Copy was blocked by the browser. Select the table and copy it instead.', true); }
  }
  function tab(id) { for (const k of ['list', 'po', 'abc']) { $('rc-t-' + k).setAttribute('aria-selected', k === id); $('rc-v-' + k).hidden = k !== id; } if (id !== 'list') ev('rc_tab_' + id, true); }
  root.addEventListener('click', e => {
    const tr = e.target.closest('tr.rc-item'); if (tr) { open = open === tr.dataset.sku ? null : tr.dataset.sku; drawList(); if (open) ev('rc_line_open', true); return; }
    const f = e.target.closest('[data-f]'); if (f) { filter = f.dataset.f; drawFilters(); drawList(); return; }
    const p = e.target.closest('[data-po]'); if (p) { copy(poText(result.pos[p.dataset.po]), p); ev('rc_copy_po'); return; }
    if (e.target.id === 'rc-copyabc') { copy(abcCSV(), e.target); ev('rc_copy_abc'); return; }
    if (e.target.id === 'rc-copylist') {
      const r = result.rows; ev('rc_copy_list');
      copy(E.toCSV([['Status', 'SKU', 'Description', 'Supplier', 'Class', 'On hand', 'On order', 'Reorder point', 'Order qty', 'Value', 'Reason'], ...r.map(x => [x.status, x.sku, x.description, x.supplier, x.cls, x.onHand, x.onOrder, x.rop, x.orderQty, x.orderValue.toFixed(2), x.reason])]), e.target);
    }
  });
  root.addEventListener('change', e => { const k = e.target.dataset && e.target.dataset.count; if (!k) return; counts = { ...counts, [k]: Math.max(0, Math.min(52, Number(e.target.value) || 0)) }; drawABC(); ev('rc_abc_counts', true); });
  root.addEventListener('keydown', e => { const tr = e.target.closest && e.target.closest('tr.rc-item'); if (tr && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); tr.click(); } });
  for (const k of ['list', 'po', 'abc']) $('rc-t-' + k).addEventListener('click', () => tab(k));
  for (const id of ['rc-lt', 'rc-dm', 'rc-sA', 'rc-sB', 'rc-sC', 'rc-cA', 'rc-cB']) $(id).addEventListener('input', () => { run(); ev('rc_whatif', true); });
  $('rc-reset').addEventListener('click', () => { $('rc-lt').value = 1; $('rc-dm').value = 1; $('rc-sA').value = 98; $('rc-sB').value = 95; $('rc-sC').value = 90; $('rc-cA').value = 80; $('rc-cB').value = 95; run(); });
  async function loadSample(track) {
    try { const inline = document.getElementById('rc-sample-data'); // embedded copy (offline or sandboxed previews)
      sampleText = sampleText || (inline ? inline.textContent.trim() : await (await fetch(SAMPLE_URL)).text()); load(sampleText, 'Northshore Supply sample', true); if (track) ev('rc_sample'); }
    catch (e) { say('The sample file could not be loaded. Please refresh the page.', true); }
  }
  $('rc-sample').addEventListener('click', () => loadSample(true));
  $('rc-file').addEventListener('change', e => {
    const f = e.target.files[0]; if (!f) return;
    if (f.size > 10 * 1024 * 1024) { say('That file is larger than 10 MB. Export fewer columns or items and try again.', true); e.target.value = ''; return; }
    const r = new FileReader(); r.onload = () => { load(String(r.result), f.name, false); ev('rc_upload'); }; r.readAsText(f); e.target.value = '';
  });
  $('rc-lang').addEventListener('click', () => {
    lang = lang === 'en' ? 'fr' : 'en'; root.lang = lang;
    $('rc-lang').textContent = lang === 'en' ? 'Français' : 'English';
    root.querySelectorAll('[data-i]').forEach(e => { const k = e.dataset.i; e.textContent = lang === 'en' ? EN[k] : (T.fr[k] || EN[k]); });
    if (lang === 'fr') ev('rc_lang_fr', true); if (result) run();
  });
  document.querySelectorAll('[data-rc-book]').forEach(a => a.addEventListener('click', () => ev('rc_book_call')));
  loadSample(false);
})();
