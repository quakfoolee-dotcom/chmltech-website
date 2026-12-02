import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { normsinv, safetyStockM3, safetyStockM1, poissonROP, analyse, parseCSV, rowsToItems, mapColumns } from './engine.mjs';

test('normsinv matches Excel NORMSINV', () => {
  assert.ok(Math.abs(normsinv(0.98) - 2.053748911) < 1e-6);
  assert.ok(Math.abs(normsinv(0.95) - 1.644853627) < 1e-6);
  assert.ok(Math.abs(normsinv(0.90) - 1.281551566) < 1e-6);
});

test('Method 3 safety stock and ROP match the template formula', () => {
  // Template: ROUNDUP(Z*SQRT(LT*sd^2 + d^2*sdLT^2),0); ROP = ROUNDUP(d*LT + SS,0)
  const z = normsinv(0.98);
  const ss = safetyStockM3(z, 100, 20, 4, 1);
  assert.equal(ss, Math.ceil(z * Math.sqrt(4 * 400 + 10000 * 1)));
  assert.equal(ss, 222);
  assert.equal(safetyStockM1(6, 30, 3, 4), 102); // ROUNDUP(MAX(0, 30*4 - 6*3))
});

test('ABC classes use 80% / 95% cumulative cut-offs', () => {
  const mk = (sku, v) => ({ sku, unitCost: 1, onHand: 0, leadTimeWeeks: 1, weekly: [v / 52, v / 52] });
  const { rows } = analyse([mk('a', 700), mk('b', 100), mk('c', 100), mk('d', 50), mk('e', 50)]);
  const cls = Object.fromEntries(rows.map(r => [r.sku, r.cls]));
  assert.deepEqual(cls, { a: 'A', b: 'A', c: 'B', d: 'B', e: 'C' });
});

test('order quantity rounds up to pack size and reaches order-up-to level', () => {
  const { rows } = analyse([{ sku: 'x', unitCost: 10, onHand: 5, onOrder: 0, leadTimeWeeks: 2, leadTimeSdWeeks: 0, packSize: 12, weekly: [10, 10, 10, 10] }]);
  const r = rows[0];
  assert.equal(r.status, 'order');
  assert.equal(r.ss, 0);            // no variability at all
  assert.equal(r.rop, 20);
  assert.equal(r.cls, 'C');         // a single item is 100% cumulative, so class C
  assert.equal(r.orderUpTo, 100);   // C class: ROP + 8 weeks of demand
  assert.equal(r.orderQty, 96);     // 95 rounded up to packs of 12
});

test('lumpy demand falls back to average-max', () => {
  const { rows } = analyse([{ sku: 'l', unitCost: 100, onHand: 0, leadTimeWeeks: 4, leadTimeSdWeeks: 1, weekly: [0, 0, 0, 6, 0, 0, 0, 0] }]);
  assert.equal(rows[0].lumpy, true);
  assert.equal(rows[0].method, 'POISSON');
  assert.equal(poissonROP(4.2, 0.90), 7);  // P(X<=7 | 4.2) = 0.936, P(X<=6) = 0.867
});

test('only lines that need ordering get a quantity', () => {
  const { rows } = analyse([{ sku: 'ok', unitCost: 1, onHand: 1000, leadTimeWeeks: 1, weekly: [10, 12, 9, 11] }]);
  assert.equal(rows[0].orderQty, 0);
});

test('CSV parsing and column mapping handle quotes and common export headers', () => {
  const t = parseCSV('Item,Product Name,Vendor,Avg Cost,Qty on hand,Lead time,Week 1,Week 2\nA1,"Widget, blue",Acme,"$1,200.50",3,2,4,5\n');
  const { items, missing } = rowsToItems(t);
  assert.deepEqual(missing, []);
  assert.equal(items[0].description, 'Widget, blue');
  assert.equal(items[0].unitCost, 1200.5);
  assert.deepEqual(items[0].weekly, [4, 5]);
  assert.deepEqual(mapColumns(['SKU', 'cost', 'W1']).weekly, [2]);
});

test('sample dataset gives a realistic mix of statuses', () => {
  const { items } = rowsToItems(parseCSV(readFileSync(new URL('../../../assets/downloads/reorder-calculator-sample.csv', import.meta.url), 'utf8')));
  const { summary, rows, pos } = analyse(items);
  assert.equal(summary.items, 20);
  assert.ok(summary.toOrder >= 5, `to order ${summary.toOrder}`);
  assert.ok(summary.overstock >= 2, `overstock ${summary.overstock}`);
  assert.ok(summary.watch >= 1, `watch ${summary.watch}`);
  assert.ok(rows.some(r => r.lumpy));
  assert.ok(pos.length >= 2);
  for (const r of rows) assert.ok(r.reason.length > 20);
});

test('ABC review: bands, concentration and class profile add up', async () => {
  const { abcReview } = await import('./engine.mjs');
  const { items } = rowsToItems(parseCSV(readFileSync(new URL('../../../assets/downloads/reorder-calculator-sample.csv', import.meta.url), 'utf8')));
  const res = analyse(items), rv = abcReview(res);
  assert.equal(rv.n, 20); assert.equal(rv.bands.length, 20);
  const bandSum = rv.bands.reduce((s, b) => s + b.A + b.B + b.C, 0);
  assert.ok(Math.abs(bandSum - 1) < 1e-9, 'bands cover all value');
  assert.ok(Math.abs(rv.bands.at(-1).cum - 1) < 1e-9);
  assert.equal(rv.classes.reduce((s, c) => s + c.count, 0), 20);
  assert.ok(Math.abs(rv.classes.at(-1).cumValue - 1) < 1e-9);
  const cur = rv.sensitivity.find(s => s.current);
  assert.equal(cur.nA, rv.classes[0].count); assert.equal(cur.nB, rv.classes[1].count);
  assert.ok(rv.targets[0].k >= 1 && rv.targets.every((t, i, a) => !i || t.k >= a[i - 1].k));
  assert.ok(rv.gini > 0 && rv.gini < 1);
  assert.equal(rv.suppliers.reduce((s, g) => s + g.items, 0), 20);
  assert.ok(rv.findings.length >= 5);
});

test('ABC review: sensitivity uses the same rule as analyse()', async () => {
  const { abcReview } = await import('./engine.mjs');
  const mk = (sku, v) => ({ sku, unitCost: 1, onHand: 0, leadTimeWeeks: 1, weekly: [v / 52, v / 52] });
  const items = [mk('a', 700), mk('b', 100), mk('c', 100), mk('d', 50), mk('e', 50)];
  const rv = abcReview(analyse(items, { aCut: 0.7, bCut: 0.9 }));
  const alt = rv.sensitivity.find(s => s.a === 0.85 && s.b === 0.95);
  const direct = analyse(items, { aCut: 0.85, bCut: 0.95 }).rows;
  assert.equal(alt.nA, direct.filter(r => r.cls === 'A').length);
  assert.equal(alt.nB, direct.filter(r => r.cls === 'B').length);
});
