// V5.101 checks for the Reorder Point & Safety Stock Calculator page and its links.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

const read = p => readFileSync(new URL('../' + p, import.meta.url), 'utf8');
const PAGE = 'reorder-point-safety-stock-calculator.html';

test('browser engine is generated from the tested engine source', () => {
  const src = read('content/tools/reorder/engine.mjs').replace(/^export /gm, '');
  assert.ok(read('assets/js/reorder-engine.js').includes(src), 'rerun content/gen/reorder_calc_page.py');
});

test('browser engine reproduces the sample regression', () => {
  const ctx = { window: {} }; vm.createContext(ctx);
  vm.runInContext(read('assets/js/reorder-engine.js'), ctx);
  const E = ctx.window.ReorderEngine;
  const { items } = E.rowsToItems(E.parseCSV(read('assets/downloads/reorder-calculator-sample.csv')));
  const s = E.analyse(items).summary;
  assert.equal(items.length, 20); assert.equal(s.toOrder, 9); assert.equal(s.aAtRisk, 4);
  assert.equal(Math.round(s.poValue), 84482); assert.equal(Math.round(s.overstockValue), 33271);
});

test('page has the tool, disclaimer, scripts and structured data', () => {
  const h = read(PAGE);
  for (const s of ['id="rc"', 'Planning estimates, not orders', 'data-clarity-mask="True"', 'data-rc-book',
                   'assets/js/reorder-engine.js', 'assets/js/reorder-calculator.js', '"SoftwareApplication"', '"FAQPage"',
                   'reorder-calculator-template.csv'])
    assert.ok(h.includes(s), s);
  assert.match(h, /<link rel="canonical" href="https:\/\/www\.chmltech\.com\/reorder-point-safety-stock-calculator">/);
});

test('calculator is linked from the inventory posts, Solutions and the WMS demo page', () => {
  for (const p of ['post/abc-inventory-analysis.html', 'post/setting-safety-stock.html', 'post/abc-analysis-for-manufacturers.html',
                   'post/safety-stock-for-manufacturers.html', 'post/reorder-point-and-eoq-when-to-order-and-how-much.html',
                   'solutions.html', 'wms-demo.html']) {
    const h = read(p);
    assert.equal((h.match(/data-rc-link="1"/g) || []).length, 1, p);
    assert.match(h, /href="(\.\.\/)?reorder-point-safety-stock-calculator"/, p);
  }
});
