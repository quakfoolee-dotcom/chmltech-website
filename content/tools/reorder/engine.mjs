// Chmltech Reorder Point & Safety Stock Calculator – engine (site V5.101; source of assets/js/reorder-engine.js)
// Mirrors the Chmltech Inventory ABC & Safety Stock template:
//   ABC: cumulative share of annual value, A <= 80%, B <= 95%, else C
//   Service level by class: A 98%, B 95%, C 90%
//   Safety stock (Method 3): z * sqrt(LT * sd_d^2 + d^2 * sd_LT^2), rounded up
//   Lumpy or slow-moving demand (sd_d > d): Poisson method from the Spare Parts
//     Calculator (smallest n with P(usage in lead time <= n) >= service level)
//     when lead-time demand is 20 units or fewer; otherwise Method 1 average-max
//   Reorder point: d*LT + SS, rounded up

export const DEFAULTS = {
  aCut: 0.80, bCut: 0.95,
  service: { A: 0.98, B: 0.95, C: 0.90 },
  reviewWeeks: { A: 2, B: 4, C: 8 },   // cycle cover added on top of the reorder point
  overstockWeeks: 26,                   // stock beyond ROP + this many weeks of demand = overstock
  leadTimeFactor: 1,                    // what-if: multiply all lead times
  demandFactor: 1,                      // what-if: multiply all demand
};

// Inverse standard normal (Acklam's algorithm), matches Excel NORMSINV to ~1e-9
export function normsinv(p) {
  if (p <= 0 || p >= 1) throw new RangeError('p must be in (0,1)');
  const a = [-3.969683028665376e+01, 2.209460984245205e+02, -2.759285104469687e+02, 1.383577518672690e+02, -3.066479806614716e+01, 2.506628277459239e+00];
  const b = [-5.447609879822406e+01, 1.615858368580409e+02, -1.556989798598866e+02, 6.680131188771972e+01, -1.328068155288572e+01];
  const c = [-7.784894002430293e-03, -3.223964580411365e-01, -2.400758277161838e+00, -2.549732539343734e+00, 4.374664141464968e+00, 2.938163982698783e+00];
  const d = [7.784695709041462e-03, 3.224671290700398e-01, 2.445134137142996e+00, 3.754408661907416e+00];
  const pl = 0.02425, ph = 1 - pl;
  let q, r;
  if (p < pl) { q = Math.sqrt(-2 * Math.log(p)); return (((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5]) / ((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1); }
  if (p > ph) { q = Math.sqrt(-2 * Math.log(1 - p)); return -(((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5]) / ((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1); }
  q = p - 0.5; r = q * q;
  return (((((a[0]*r+a[1])*r+a[2])*r+a[3])*r+a[4])*r+a[5])*q / (((((b[0]*r+b[1])*r+b[2])*r+b[3])*r+b[4])*r+1);
}

const mean = xs => xs.reduce((s, x) => s + x, 0) / xs.length;
const stdev = xs => { if (xs.length < 2) return 0; const m = mean(xs); return Math.sqrt(xs.reduce((s, x) => s + (x - m) ** 2, 0) / (xs.length - 1)); };
const ceil = x => Math.ceil(x - 1e-9);

// Safety stock, Method 3 (demand and lead-time variability). Units: weeks.
export function safetyStockM3(z, d, sdD, lt, sdLT) {
  return Math.max(0, ceil(z * Math.sqrt(lt * sdD ** 2 + d ** 2 * sdLT ** 2)));
}
// Safety stock, Method 1 (average-max), used for lumpy demand.
export function safetyStockM1(d, maxD, lt, maxLT) {
  return Math.max(0, ceil(maxD * maxLT - d * lt));
}

// Poisson reorder point (template's Spare Parts Calculator)
export function poissonROP(lambda, target) {
  let p = Math.exp(-lambda), cdf = p, n = 0;
  while (cdf < target && n < 1000) { n++; p *= lambda / n; cdf += p; }
  return n;
}

// items: [{sku, description, supplier, unitCost, onHand, onOrder, leadTimeWeeks, leadTimeSdWeeks?, packSize?, weekly:[...]}]
export function analyse(items, opts = {}) {
  const o = { ...DEFAULTS, ...opts, service: { ...DEFAULTS.service, ...(opts.service || {}) }, reviewWeeks: { ...DEFAULTS.reviewWeeks, ...(opts.reviewWeeks || {}) } };
  const rows = items.map(it => {
    const weekly = (it.weekly || []).map(Number).filter(Number.isFinite).map(x => x * o.demandFactor);
    const d = weekly.length ? mean(weekly) : 0;
    const sdD = stdev(weekly);
    const maxD = weekly.length ? Math.max(...weekly) : 0;
    const lt = (Number(it.leadTimeWeeks) || 0) * o.leadTimeFactor;
    const sdLT = (it.leadTimeSdWeeks !== undefined && it.leadTimeSdWeeks !== '' ? Number(it.leadTimeSdWeeks) : lt * 0.25) * o.leadTimeFactor;
    const annualUnits = d * 52;
    const unitCost = Number(it.unitCost) || 0;
    return { ...it, weekly, d, sdD, maxD, lt, sdLT, annualUnits, unitCost, annualValue: annualUnits * unitCost,
      onHand: Number(it.onHand) || 0, onOrder: Number(it.onOrder) || 0, packSize: Math.max(1, Number(it.packSize) || 1) };
  });

  // ABC by cumulative share of annual value (ties broken by input order, like the template's RANK+COUNTIF)
  const total = rows.reduce((s, r) => s + r.annualValue, 0) || 1;
  const ranked = rows.map((r, i) => ({ r, i })).sort((x, y) => y.r.annualValue - x.r.annualValue || x.i - y.i);
  let cum = 0;
  ranked.forEach(({ r }, k) => {
    cum += r.annualValue;
    r.rank = k + 1; r.share = r.annualValue / total; r.cumShare = cum / total;
    r.cls = r.cumShare <= o.aCut + 1e-12 ? 'A' : r.cumShare <= o.bCut + 1e-12 ? 'B' : 'C';
  });

  for (const r of rows) {
    r.serviceLevel = o.service[r.cls];
    r.z = normsinv(r.serviceLevel);
    r.lumpy = r.sdD > r.d && r.d > 0;
    if (r.d === 0) { r.method = 'none'; r.ss = 0; }
    else if (r.lumpy && r.d * r.lt <= 20) { r.method = 'POISSON'; r.ropPoisson = poissonROP(r.d * r.lt, r.serviceLevel); r.ss = Math.max(0, ceil(r.ropPoisson - r.d * r.lt)); }
    else if (r.lumpy) { r.method = 'M1'; r.ss = safetyStockM1(r.d, r.maxD, r.lt, r.lt + 2 * r.sdLT); }
    else { r.method = 'M3'; r.ss = safetyStockM3(r.z, r.d, r.sdD, r.lt, r.sdLT); }
    r.rop = r.method === 'POISSON' ? r.ropPoisson : ceil(r.d * r.lt + r.ss);
    r.position = r.onHand + r.onOrder;
    r.orderUpTo = ceil(r.rop + r.d * o.reviewWeeks[r.cls]);

    r.weeksCover = r.d > 0 ? r.onHand / r.d : Infinity;
    const overstockLine = r.rop + r.d * o.overstockWeeks;
    r.overstockUnits = r.d > 0 ? Math.max(0, ceil(r.onHand - overstockLine)) : r.onHand;
    if (r.position <= r.rop) r.status = 'order';
    else if (r.position <= r.rop + r.d * 1) r.status = 'watch';
    else if (r.overstockUnits > 0) r.status = 'overstock';
    else r.status = 'ok';
    const raw = r.status === 'order' ? Math.max(0, r.orderUpTo - r.position) : 0;
    r.orderQty = raw > 0 ? Math.ceil(raw / r.packSize) * r.packSize : 0;
    r.orderValue = r.orderQty * r.unitCost;
    r.overstockValue = r.status === 'overstock' ? r.overstockUnits * r.unitCost : 0;
    r.reason = explain(r, o);
  }

  const pos = {};
  for (const r of rows.filter(r => r.status === 'order' && r.orderQty > 0)) {
    const s = r.supplier || 'Unassigned supplier';
    (pos[s] ||= { supplier: s, lines: [], total: 0 }).lines.push(r);
    pos[s].total += r.orderValue;
  }
  const summary = {
    items: rows.length,
    toOrder: rows.filter(r => r.status === 'order').length,
    watch: rows.filter(r => r.status === 'watch').length,
    overstock: rows.filter(r => r.status === 'overstock').length,
    aAtRisk: rows.filter(r => r.cls === 'A' && r.status === 'order').length,
    poValue: rows.reduce((s, r) => s + (r.status === 'order' ? r.orderValue : 0), 0),
    overstockValue: rows.reduce((s, r) => s + r.overstockValue, 0),
    annualValue: total,
  };
  const order = { order: 0, watch: 1, overstock: 2, ok: 3 };
  rows.sort((x, y) => order[x.status] - order[y.status] || x.rank - y.rank);
  return { rows, pos: Object.values(pos).sort((a, b) => b.total - a.total), summary, options: o };
}

// ABC review (V5.101): the analysis behind the "ABC review" tab, mirroring the ABC Review sheet of the
// Excel analysis: 80/20 bands, concentration, class profile, suppliers, long tail, cut-off sensitivity,
// counting effort versus value and plain-language findings. Uses the same class rule as analyse().
export const REVIEW_DEFAULTS = {
  tops: [0.01, 0.05, 0.10, 0.20, 0.30, 0.50],
  targets: [0.50, 0.80, 0.90, 0.95, 0.99],
  tail: [100, 500, 1000, 2500],
  scenarios: [[0.70, 0.90], [0.75, 0.95], [0.85, 0.95], [0.90, 0.98]],
  counts: { A: 12, B: 4, C: 2 },          // cycle counts per item per year
};

export function abcReview(res, opts = {}) {
  const o = res.options, R = { ...REVIEW_DEFAULTS, ...opts, counts: { ...REVIEW_DEFAULTS.counts, ...(opts.counts || {}) } };
  const rows = [...res.rows].sort((a, b) => a.rank - b.rank);
  const n = rows.length, total = rows.reduce((s, r) => s + r.annualValue, 0), T = total || 1;
  const EPS = 1e-12, cumAt = k => (k <= 0 || !n ? 0 : rows[Math.min(k, n) - 1].cumShare);
  const sumTo = k => rows.slice(0, k).reduce((s, r) => s + r.annualValue, 0);
  const median = v => { if (!v.length) return 0; const s = [...v].sort((a, b) => a - b), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };

  const B = Math.min(20, n), bands = [];
  for (let b = 1; b <= B; b++) {
    const lo = Math.round((b - 1) * n / B), hi = Math.round(b * n / B), part = rows.slice(lo, hi), sh = { A: 0, B: 0, C: 0 };
    for (const r of part) sh[r.cls] += r.annualValue / T;
    bands.push({ label: Math.round(b / B * 100) + '%', from: lo + 1, to: hi, ...sh, cum: cumAt(hi) });
  }
  const tops = R.tops.map(p => { const k = Math.max(1, Math.round(p * n)); const share = sumTo(k) / T; return { p, k, value: sumTo(k), share, leverage: n ? share / (k / n) : 0 }; });
  const targets = R.targets.map(t => { const i = rows.findIndex(r => r.cumShare >= t - EPS); const k = i < 0 ? n : i + 1; return { t, k, pct: n ? k / n : 0, cls: rows[k - 1]?.cls || '' }; });

  let cumN = 0, cumV = 0;
  const classes = ['A', 'B', 'C'].map(c => {
    const v = rows.filter(r => r.cls === c).map(r => r.annualValue), value = v.reduce((s, x) => s + x, 0);
    cumN += v.length; cumV += value;
    return { cls: c, count: v.length, pctItems: n ? v.length / n : 0, value, pctValue: value / T, cumItems: n ? cumN / n : 0, cumValue: cumV / T,
      min: v.length ? Math.min(...v) : 0, median: median(v), max: v.length ? Math.max(...v) : 0, leverage: v.length && n ? (value / T) / (v.length / n) : 0,
      service: o.service[c], reviewWeeks: o.reviewWeeks[c] };
  });

  const sup = {};
  for (const r of rows) {
    const k = (r.supplier || '').trim() || '(no supplier)';
    const g = (sup[k] ||= { supplier: k, A: 0, B: 0, C: 0, items: 0, value: 0, aValue: 0 });
    g[r.cls]++; g.items++; g.value += r.annualValue; if (r.cls === 'A') g.aValue += r.annualValue;
  }
  const suppliers = Object.values(sup).map(g => ({ ...g, share: g.value / T, aItemShare: g.items ? g.A / g.items : 0, aValueShare: g.value > 0 ? g.aValue / g.value : 0 }))
    .sort((a, b) => b.value - a.value || a.supplier.localeCompare(b.supplier));

  const tail = R.tail.map(t => { const g = rows.filter(r => r.annualValue > 0 && r.annualValue < t); return { under: t, count: g.length, pctItems: n ? g.length / n : 0, value: g.reduce((s, r) => s + r.annualValue, 0), share: g.reduce((s, r) => s + r.annualValue, 0) / T }; });
  const noSales = rows.filter(r => r.annualValue <= 0).length;

  const split = (a, b) => { const nA = rows.filter(r => r.cumShare <= a + EPS).length, nAB = rows.filter(r => r.cumShare <= b + EPS).length;
    return { a, b, nA, nB: nAB - nA, nC: n - nAB, aShare: cumAt(nA), minA: nA ? rows[nA - 1].annualValue : 0 }; };
  const scen = [...R.scenarios, [o.aCut, o.bCut]].filter((x, i, arr) => arr.findIndex(y => Math.abs(y[0] - x[0]) < 1e-9 && Math.abs(y[1] - x[1]) < 1e-9) === i)
    .sort((x, y) => x[0] - y[0] || x[1] - y[1]);
  const sensitivity = scen.map(([a, b]) => ({ ...split(a, b), current: Math.abs(a - o.aCut) < 1e-9 && Math.abs(b - o.bCut) < 1e-9 }));

  const countsYear = classes.reduce((s, c) => s + c.count * (R.counts[c.cls] || 0), 0);
  const counting = classes.map(c => { const y = c.count * (R.counts[c.cls] || 0); return { cls: c.cls, count: c.count, perItem: R.counts[c.cls] || 0, perYear: y, perWeek: y / 52, effort: countsYear ? y / countsYear : 0, value: c.pctValue, ratio: c.pctValue > 0 && countsYear ? (y / countsYear) / c.pctValue : null }; });

  const asc = rows.map(r => Math.max(0, r.annualValue)).sort((a, b) => a - b), sAsc = asc.reduce((s, x) => s + x, 0);
  const gini = n > 1 && sAsc > 0 ? asc.reduce((s, x, i) => s + (2 * (i + 1) - n - 1) * x, 0) / (n * sAsc) : 0;

  const P = x => Math.round(x * 100) + '%', P1 = x => (Math.round(x * 1000) / 10) + '%', $ = x => '$' + Math.round(x).toLocaleString('en-CA');
  const t20 = tops.find(t => Math.abs(t.p - 0.2) < 1e-9), t50 = targets.find(t => Math.abs(t.t - 0.5) < 1e-9), [A, Bc, C] = classes;
  const findings = [];
  if (n && total > 0) {
    findings.push(`${A.count} item${A.count === 1 ? '' : 's'} (${P(A.pctItems)} of the list) make up ${P(A.pctValue)} of annual value. These Class A items deserve most of the planning, counting and buying attention.`);
    if (t20) findings.push(`The 80/20 test: the top 20% of items (${t20.k}) account for ${P(t20.share)} of annual value, ${t20.share >= 0.8 ? 'so value is at least as concentrated as the 80/20 rule suggests' : 'so value is more evenly spread than the 80/20 rule suggests'}.`);
    if (t50) findings.push(`${t50.k} item${t50.k === 1 ? '' : 's'} (${P1(t50.pct)}) make up half of annual value. The bottom half of the list makes up ${P1(1 - cumAt(Math.round(n / 2)))}.`);
    if (A.count) findings.push(`An item needs at least ${$(A.min)} a year to be Class A${Bc.count ? ` and ${$(Bc.min)} to be Class B` : ''}. ${C.count ? `Half of the C items are worth less than ${$(C.median)} a year.` : ''}`.trim());
    if (suppliers.length > 1) { const s0 = suppliers[0]; findings.push(`${s0.supplier} is the largest supplier by value (${P(s0.share)} of annual value, ${s0.A} A item${s0.A === 1 ? '' : 's'}): agree lead times and service with them first.`); }
    if (noSales || tail[1]?.count) findings.push(`Long tail: ${noSales} item${noSales === 1 ? '' : 's'} had no sales in the period${tail[1] ? ` and ${tail[1].count} more were worth under ${$(tail[1].under)} a year (${P1(tail[1].share)} of value)` : ''}. Review them for order-on-demand, clearance or delisting.`);
    const lo = sensitivity[0], hi = sensitivity[sensitivity.length - 1];
    if (lo && hi && lo !== hi) findings.push(`Cut-off sensitivity: between an A cut-off of ${P(lo.a)} and ${P(hi.a)} the A list ranges from ${lo.nA} to ${hi.nA} items.`);
    if (countsYear) findings.push(`Counting effort: on the plan below, A items get ${P(counting[0].effort)} of cycle counts for ${P(A.pctValue)} of value (${Math.round(countsYear / 52)} counts a week in total).`);
  }
  return { n, total, bands, tops, targets, classes, suppliers, tail, noSales, sensitivity, counting, countsYear, gini, findings, options: { aCut: o.aCut, bCut: o.bCut } };
}

const f0 = n => Math.round(n).toLocaleString('en-CA');
const f1 = n => (Math.round(n * 10) / 10).toLocaleString('en-CA');

// Plain-language reason for each line. In the MVP an LLM rewrites/expands this
// and answers follow-up questions; the numbers always come from this engine.
export function explain(r, o) {
  const pct = r.share < 0.001 ? '<0.1' : String(Math.round(r.share * 1000) / 10);
  const cls = `Class ${r.cls} (${pct}% of annual value)`;
  const cover = Number.isFinite(r.weeksCover) ? `${f1(r.weeksCover)} weeks of stock on hand` : 'no recent sales';
  const ssWhy = r.method === 'POISSON'
    ? `Sales are slow and irregular, so the reorder point uses the Poisson method: ${f0(r.rop)} units covers ${Math.round(r.serviceLevel * 100)}% of lead-time usage.`
    : r.method === 'M1'
    ? `Demand is lumpy (weekly swings larger than the average), so safety stock uses the average-max method: ${f0(r.ss)} units.`
    : r.method === 'M3'
      ? `Safety stock of ${f0(r.ss)} units covers ${Math.round(r.serviceLevel * 100)}% service with demand and lead-time variation.`
      : 'No sales in the history, so no safety stock is held.';
  switch (r.status) {
    case 'order':
      return `${cls}. Stock on hand plus on order (${f0(r.position)}) is at or below the reorder point of ${f0(r.rop)} (lead-time demand ${f0(r.d * r.lt)} + safety stock). Order ${f0(r.orderQty)} to reach ${f0(r.orderUpTo)}${r.packSize > 1 ? `, rounded to packs of ${r.packSize}` : ''}. ${ssWhy}`;
    case 'watch':
      return `${cls}. ${f0(r.position)} on hand and on order is within one week of demand above the reorder point (${f0(r.rop)}). Likely to need an order next week. ${ssWhy}`;
    case 'overstock':
      return `${cls}. ${cover}: about ${f0(r.overstockUnits)} units ($${f0(r.overstockValue)}) more than ${o.overstockWeeks} weeks beyond the reorder point. Pause orders and consider promoting or returning stock.`;
    default:
      return `${cls}. ${cover}; above the reorder point of ${f0(r.rop)}. No action needed.`;
  }
}

// ---------- CSV helpers ----------
export function parseCSV(text) {
  const rows = []; let row = [], cell = '', q = false;
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (q) { if (ch === '"') { if (text[i + 1] === '"') { cell += '"'; i++; } else q = false; } else cell += ch; }
    else if (ch === '"') q = true;
    else if (ch === ',' || ch === ';' || ch === '\t') { row.push(cell); cell = ''; }
    else if (ch === '\n' || ch === '\r') { if (ch === '\r' && text[i + 1] === '\n') i++; row.push(cell); rows.push(row); row = []; cell = ''; }
    else cell += ch;
  }
  if (cell !== '' || row.length) { row.push(cell); rows.push(row); }
  return rows.filter(r => r.some(c => c.trim() !== ''));
}

const ALIASES = {
  sku: ['sku', 'item', 'item code', 'item #', 'product code', 'part number', 'part #', 'variant sku', 'code', 'article'],
  description: ['description', 'item description', 'product', 'product name', 'name', 'title', 'item name'],
  supplier: ['supplier', 'vendor', 'preferred vendor', 'fournisseur', 'manufacturer'],
  unitCost: ['unit cost', 'cost', 'cost per item', 'avg cost', 'average cost', 'purchase cost', 'coût', 'cout', 'cost price'],
  onHand: ['on hand', 'qty on hand', 'quantity on hand', 'available', 'stock', 'inventory', 'en stock', 'qoh'],
  onOrder: ['on order', 'qty on order', 'incoming', 'on po', 'en commande'],
  leadTimeWeeks: ['lead time (weeks)', 'lead time weeks', 'lead time', 'lt weeks', 'délai', 'delai'],
  leadTimeSdWeeks: ['lead time sd', 'lead time std dev', 'lt sd', 'lead time variability'],
  packSize: ['pack size', 'case pack', 'moq', 'order multiple', 'pack'],
};
const norm = s => String(s || '').toLowerCase().replace(/[_\-]+/g, ' ').replace(/\s+/g, ' ').trim();

// Maps headers to fields; any header like "w1", "week 3", "2026-W05", "sales 2026-10-05" is a weekly sales column.
export function mapColumns(header) {
  const h = header.map(norm); const map = {}; const weekly = [];
  for (const [field, names] of Object.entries(ALIASES)) {
    let idx = h.findIndex(x => names.includes(x));
    if (idx < 0) idx = h.findIndex(x => names.some(n => n.length > 3 && x.startsWith(n)));
    if (idx >= 0 && !Object.values(map).includes(idx)) map[field] = idx;
  }
  h.forEach((x, i) => {
    if (Object.values(map).includes(i)) return;
    if (/^(w|wk|week|semaine|s)\s?\d{1,2}$/.test(x) || /\d{4}\s?w\d{1,2}/.test(x) || /^(sales|qty sold|units sold|ventes)\b/.test(x) || /^\d{4}-\d{2}-\d{2}$/.test(x)) weekly.push(i);
  });
  return { map, weekly };
}

export function rowsToItems(table) {
  const [header, ...body] = table;
  const { map, weekly } = mapColumns(header);
  const missing = ['sku', 'unitCost', 'onHand', 'leadTimeWeeks'].filter(f => map[f] === undefined);
  if (!weekly.length) missing.push('weekly sales columns (e.g. W1…W12)');
  const num = v => { const n = Number(String(v ?? '').replace(/[$,\s]/g, '')); return Number.isFinite(n) ? n : 0; };
  const items = body.map(r => ({
    sku: r[map.sku] ?? '', description: map.description !== undefined ? r[map.description] : '',
    supplier: map.supplier !== undefined ? r[map.supplier] : '',
    unitCost: num(r[map.unitCost]), onHand: num(r[map.onHand]),
    onOrder: map.onOrder !== undefined ? num(r[map.onOrder]) : 0,
    leadTimeWeeks: num(r[map.leadTimeWeeks]),
    leadTimeSdWeeks: map.leadTimeSdWeeks !== undefined && r[map.leadTimeSdWeeks] !== '' ? num(r[map.leadTimeSdWeeks]) : undefined,
    packSize: map.packSize !== undefined ? num(r[map.packSize]) : 1,
    weekly: weekly.map(i => num(r[i])),
  })).filter(it => it.sku);
  return { items, map, weekly, header, missing };
}

export function toCSV(rows) {
  const esc = v => { const s = String(v ?? ''); return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s; };
  return rows.map(r => r.map(esc).join(',')).join('\n');
}
