/* CFD series, Part 6 (V5.88): buy, cloud, outsource, build or test. Three-year cost calculator.
   Defaults and presets come from the article (data-model on #cfd6-calc), written by content/cfd/part6/model.py.
   calc() below matches calc() in model.py (checked by content/cfd/part6/check_js.py). No libraries.
   Until the reader touches a control, the figure tours its presets on its own; it resumes a minute after the last touch. */
(function () {
  'use strict';
  var box = document.getElementById('cfd6-calc');
  if (!box) return;
  var M = JSON.parse(box.getAttribute('data-model'));
  var CX = M.cx, YEARS = M.years;
  var ROUTES = [
    { k: 'buy', name: 'Buy a licence', col: '#1F5F8B' },
    { k: 'cloud', name: 'Cloud CFD', col: '#7A5AA6' },
    { k: 'out', name: 'Outsource', col: '#C76A1E' },
    { k: 'build', name: 'Build (open source)', col: '#2E8B57' },
    { k: 'test', name: 'Physical tests only', col: '#8A8F98' }
  ];
  var ADV = ['licence', 'cloudSub', 'coreHr', 'consult', 'test', 'hours'];
  var $ = function (id) { return document.getElementById(id); };

  function calc(p) {
    var c = {}; for (var k in CX[p.cx]) c[k] = CX[p.cx][k];
    ['hours', 'core', 'consult', 'test'].forEach(function (k) { if (p[k] != null) c[k] = p[k]; });
    var n = p.n, r = p.rate, yrs = YEARS, h = c.hours;
    var ym = function (f1) { return f1 + (yrs - 1); };
    var buyF = p.licence * yrs + p.station + p.buyCourse + p.buyLearn * r, buyV = n * h * r * ym(p.buyYr1);
    var clF = p.cloudSub * yrs + p.cloudLearn * r, clV = n * (h * r * ym(p.cloudYr1) + c.core * p.coreHr * yrs);
    var outV = n * yrs * (c.consult + p.review * r);
    var osF = p.station + p.osCourse + (p.osLearn + p.osSetup) * r, osV = n * h * p.osFactor * r * ym(p.osYr1);
    var tV = n * yrs * c.test;
    var res = {
      buy: { fixed: buyF, 'var': buyV, total: buyF + buyV }, cloud: { fixed: clF, 'var': clV, total: clF + clV },
      out: { fixed: 0, 'var': outV, total: outV }, build: { fixed: osF, 'var': osV, total: osF + osV },
      test: { fixed: 0, 'var': tV, total: tV }
    };
    for (var key in res) res[key].per = n > 0 ? res[key].total / (n * yrs) : null;
    return res;
  }
  function breakeven(p, route) {
    for (var n = 1; n <= 60; n++) { var q = Object.assign({}, p, { n: n }), r = calc(q); if (r[route].total <= r.out.total) return n; }
    return null;
  }
  window.CFD6_calc = calc;   // for the model cross-check

  function money(x) {
    var a = Math.abs(x), s = x < 0 ? '−' : '';
    if (a >= 1e6) return s + '$' + (a / 1e6).toFixed(2) + 'M';
    if (a >= 1e4) return s + '$' + Math.round(a / 1e3) + 'K';
    return s + '$' + Math.round(a).toLocaleString('en-CA');
  }
  function num(id) { var v = parseFloat($(id).value); return isFinite(v) ? Math.max(0, v) : 0; }

  var state = Object.assign({}, M.defaults);
  function fillAdv() {   // per-study figures follow the complexity unless the reader has typed their own
    var c = CX[state.cx];
    $('cfd6-cxh').textContent = c.label.replace(/^[^(]*\(/, 'For example: ').replace(/\)$/, '.');
    $('cfd6-consult').value = state.consult != null ? state.consult : c.consult;
    $('cfd6-test').value = state.test != null ? state.test : c.test;
    $('cfd6-hours').value = state.hours != null ? state.hours : c.hours;
    $('cfd6-licence').value = state.licence; $('cfd6-cloudSub').value = state.cloudSub; $('cfd6-coreHr').value = state.coreHr;
  }
  function setInputs() {
    $('cfd6-n').value = state.n; $('cfd6-nr').value = Math.min(24, state.n); $('cfd6-rate').value = state.rate;
    $('cfd6-cx').value = state.cx; fillAdv();
  }
  function read() {
    state.n = Math.round(num('cfd6-n')); state.rate = num('cfd6-rate'); state.cx = $('cfd6-cx').value;
    state.licence = num('cfd6-licence'); state.cloudSub = num('cfd6-cloudSub'); state.coreHr = num('cfd6-coreHr');
    var c = CX[state.cx];
    ['consult', 'test', 'hours'].forEach(function (k) { var v = num('cfd6-' + k); state[k] = v === c[k] ? null : v; });
  }

  var cv = $('cfd6-chart'), ctx = cv.getContext('2d');
  function draw(res) {
    var dpr = window.devicePixelRatio || 1, W = cv.clientWidth, H = W < 520 ? 520 : 300;
    cv.style.height = H + 'px'; cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, W, H); ctx.font = '12px Inter,system-ui,sans-serif';
    var narrow = W < 520, pw = narrow ? W : W * 0.42, ph = narrow ? 230 : H;
    // panel A: bars of three-year cost at the chosen studies a year
    var max = 0; ROUTES.forEach(function (r) { max = Math.max(max, res[r.k].total); }); max = max || 1;
    var lx = 132, bw = pw - lx - 62, top = 28, rowH = (ph - top - 10) / ROUTES.length;
    ctx.fillStyle = '#16324F'; ctx.font = '600 12.5px Inter,system-ui,sans-serif';
    ctx.fillText('Three-year cost at ' + state.n + ' stud' + (state.n === 1 ? 'y' : 'ies') + ' a year', 0, 14);
    ctx.font = '12px Inter,system-ui,sans-serif';
    var best = null; ROUTES.forEach(function (r) { if (r.k !== 'test' && (best == null || res[r.k].total < res[best].total)) best = r.k; });
    ROUTES.forEach(function (r, i) {
      var y = top + i * rowH, bh = Math.min(22, rowH - 8), w = Math.max(2, res[r.k].total / max * bw);
      ctx.fillStyle = '#16324F'; ctx.textAlign = 'right'; ctx.fillText(r.name, lx - 8, y + bh / 2 + 4); ctx.textAlign = 'left';
      ctx.fillStyle = r.col; ctx.globalAlpha = r.k === best ? 1 : 0.75; ctx.fillRect(lx, y, w, bh); ctx.globalAlpha = 1;
      ctx.fillStyle = '#16324F'; ctx.font = (r.k === best ? '600 ' : '') + '12px Inter,system-ui,sans-serif';
      ctx.fillText(money(res[r.k].total), lx + w + 6, y + bh / 2 + 4); ctx.font = '12px Inter,system-ui,sans-serif';
    });
    // panel B: three-year cost against studies a year, 0 to 24
    var bx = narrow ? 0 : pw + 36, by = narrow ? ph + 20 : 0, bW = narrow ? W : W - bx, bH = narrow ? H - by : H;
    var gx = bx + 52, gy = by + 28, gw = bW - 60, gh = bH - 28 - 34, N = 24, curves = {}, cmax = 0;
    ROUTES.forEach(function (r) { curves[r.k] = []; });
    for (var n = 0; n <= N; n++) { var q = calc(Object.assign({}, state, { n: n })); ROUTES.forEach(function (r) { curves[r.k].push(q[r.k].total); if (r.k !== 'test') cmax = Math.max(cmax, q[r.k].total); }); }
    cmax = niceMax(cmax);
    ctx.fillStyle = '#16324F'; ctx.font = '600 12.5px Inter,system-ui,sans-serif'; ctx.fillText('Three-year cost against studies a year', bx, by + 14);
    ctx.font = '11.5px Inter,system-ui,sans-serif'; ctx.strokeStyle = '#E3E8EE'; ctx.lineWidth = 1;
    for (var t = 0; t <= 4; t++) {
      var yy = gy + gh - t / 4 * gh; ctx.beginPath(); ctx.moveTo(gx, yy); ctx.lineTo(gx + gw, yy); ctx.stroke();
      ctx.fillStyle = '#5B6B7C'; ctx.textAlign = 'right'; ctx.fillText(money(cmax * t / 4), gx - 6, yy + 4);
    }
    ctx.textAlign = 'center';
    for (var s = 0; s <= N; s += 6) ctx.fillText(String(s), gx + s / N * gw, gy + gh + 16);
    ctx.fillText('studies a year', gx + gw / 2, gy + gh + 30); ctx.textAlign = 'left';
    ctx.save(); ctx.beginPath(); ctx.rect(gx, gy - 2, gw, gh + 4); ctx.clip();
    ROUTES.forEach(function (r) {
      ctx.strokeStyle = r.col; ctx.lineWidth = r.k === best ? 3 : 2; ctx.setLineDash(r.k === 'test' ? [5, 4] : []);
      ctx.beginPath(); curves[r.k].forEach(function (v, i) { var x = gx + i / N * gw, y = gy + gh - v / cmax * gh; if (i) ctx.lineTo(x, y); else ctx.moveTo(x, y); }); ctx.stroke();
    });
    ctx.restore(); ctx.setLineDash([]);
    if (state.n <= N) { var cx = gx + state.n / N * gw; ctx.strokeStyle = '#16324F'; ctx.setLineDash([3, 3]); ctx.beginPath(); ctx.moveTo(cx, gy); ctx.lineTo(cx, gy + gh); ctx.stroke(); ctx.setLineDash([]); }
  }
  function niceMax(v) { if (v <= 0) return 1; var p = Math.pow(10, Math.floor(Math.log10(v))), m = v / p; return (m <= 1 ? 1 : m <= 2 ? 2 : m <= 2.5 ? 2.5 : m <= 5 ? 5 : 10) * p; }

  function render() {
    var res = calc(state);
    ROUTES.forEach(function (r) {
      $('cfd6-t-' + r.k).textContent = money(res[r.k].total);
      $('cfd6-p-' + r.k).textContent = state.n > 0 ? money(res[r.k].per) + ' a study' : 'no studies';
    });
    var best = null; ROUTES.forEach(function (r) { if (r.k !== 'test' && (best == null || res[r.k].total < res[best].total)) best = r.k; });
    ROUTES.forEach(function (r) { $('cfd6-tile-' + r.k).classList.toggle('key', r.k === best); });
    var be = ['buy', 'cloud', 'build'].map(function (k) {
      var n = breakeven(state, k), nm = { buy: 'buying', cloud: 'cloud CFD', build: 'building' }[k];
      return n == null ? nm + ' never within 60 a year' : nm + ' from ' + n + ' a year';
    });
    $('cfd6-be').textContent = 'Cheaper than outsourcing: ' + be.join('; ') + '.';
    var t = res.test.total, cfdBest = res[best].total;
    $('cfd6-vs').textContent = state.n > 0 ? 'Physical tests alone would cost ' + money(t) + ' (' + (t / Math.max(1, cfdBest)).toFixed(1) + ' times the cheapest CFD route). CFD does not remove the need for every test; see the text.' : '';
    draw(res);
  }

  // presets and the tour
  var presets = M.presets, keys = Object.keys(presets), tourI = 0, tourT = null, idleT = null, touched = false;
  function load(key) {
    state = Object.assign({}, presets[key].inputs); setInputs();
    Array.prototype.forEach.call(box.querySelectorAll('[data-preset]'), function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-preset') === key ? 'true' : 'false'); });
    $('cfd6-note').textContent = presets[key].note; render();
  }
  function tour() { if (touched) return; tourI = (tourI + 1) % keys.length; load(keys[tourI]); bar(); }
  function bar() { var b = $('cfd6-bar'); if (!b) return; b.style.transition = 'none'; b.style.width = '0'; void b.offsetWidth; b.style.transition = 'width 7s linear'; b.style.width = '100%'; }
  function stopTour() {
    touched = true; clearInterval(tourT); var b = $('cfd6-bar'); if (b) { b.style.transition = 'none'; b.style.width = '0'; }
    clearTimeout(idleT); idleT = setTimeout(function () { touched = false; tourT = setInterval(tour, 7000); bar(); }, 60000);
  }
  Array.prototype.forEach.call(box.querySelectorAll('[data-preset]'), function (b) {
    b.addEventListener('click', function () { stopTour(); tourI = keys.indexOf(b.getAttribute('data-preset')); load(b.getAttribute('data-preset')); });
  });
  function unpress() { Array.prototype.forEach.call(box.querySelectorAll('[data-preset]'), function (b) { b.setAttribute('aria-pressed', 'false'); }); $('cfd6-note').textContent = 'Your own figures.'; }
  $('cfd6-nr').addEventListener('input', function () { stopTour(); $('cfd6-n').value = this.value; read(); unpress(); render(); });
  ['cfd6-n', 'cfd6-rate'].concat(ADV.map(function (k) { return 'cfd6-' + k; })).forEach(function (id) {
    $(id).addEventListener('input', function () { stopTour(); read(); $('cfd6-nr').value = Math.min(24, state.n); unpress(); render(); });
  });
  $('cfd6-cx').addEventListener('change', function () { stopTour(); state.consult = state.test = state.hours = null; state.cx = this.value; fillAdv(); read(); unpress(); render(); });
  box.addEventListener('focusin', function (e) { if (e.target.matches('input,select,button')) stopTour(); });
  window.addEventListener('resize', function () { draw(calc(state)); });
  load(keys[0]); bar(); tourT = setInterval(tour, 7000);
})();
