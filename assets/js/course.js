/* Chmltech free course player (V4; one-question exam V4.88; exam unlocks after all lessons V5.83; emailed PDF certificate V5.126; print-safe PDF margins V5.127; US Letter PDF V5.128; certificate by email only V5.129; scenario lab and adoption_value calculator V5.149; ai_automation_payback and erp_weights calculators and AI line in tco V5.160). Lessons are static HTML; labs, exam and progress are driven here. */
(function () {
  'use strict';
  var root = document.querySelector('[data-course]');
  if (!root) return;
  var DATA = JSON.parse(document.getElementById('course-data').textContent);
  var KEY = 'chmltech-course-' + DATA.id;
  var TOTAL = DATA.total_steps;
  var PASS = 0.7;

  /* ---------- progress (browser storage, optional) ---------- */
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { /* storage unavailable: progress lasts for this visit */ } }
  var state = load();
  state.done = state.done || []; state.labs = state.labs || {}; state.exam = state.exam || {};

  var views = Array.prototype.slice.call(root.querySelectorAll('[data-view]'));
  var outlineLinks = Array.prototype.slice.call(document.querySelectorAll('[data-goto]'));

  function el(tag, attrs, html) {
    var e = document.createElement(tag);
    if (attrs) for (var k in attrs) { if (k === 'text') e.textContent = attrs[k]; else e.setAttribute(k, attrs[k]); }
    if (html) e.innerHTML = html;
    return e;
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  /* ---------- exam gate (V5.83) ----------
     The final exam opens only once every lesson is marked complete. Labs are optional. Learners who already
     passed keep access to the exam and certificate. Progress lives in this browser, so this guides learners;
     it is not a secure lock. */
  function missingLessons() { var m = []; for (var i = 1; i <= TOTAL; i++) if (state.done.indexOf(i) === -1) m.push(i); return m; }
  function examUnlocked() { return !!state.exam.passed || missingLessons().length === 0; }
  function lessonTitle(n) {
    var a = document.querySelector('.course-outline [data-goto="step-' + n + '"]');
    return a ? a.textContent.replace(/^\s*\d+\.\s*/, '') : 'Lesson ' + n;
  }
  function refreshGate() {
    var open = examUnlocked(), n = TOTAL - missingLessons().length;
    var note = 'Finish all ' + TOTAL + ' lessons to unlock the final exam (' + n + ' of ' + TOTAL + ' done).';
    Array.prototype.forEach.call(document.querySelectorAll('.course-outline [data-goto="exam"]'), function (a) {
      var tag = a.querySelector('.ol-tag');
      if (tag && !tag.hasAttribute('data-tag')) tag.setAttribute('data-tag', tag.textContent);
      a.classList.toggle('is-locked', !open);
      if (open) { a.removeAttribute('aria-disabled'); a.removeAttribute('title'); if (tag) tag.textContent = tag.getAttribute('data-tag'); }
      else { a.setAttribute('aria-disabled', 'true'); a.setAttribute('title', note); if (tag) tag.textContent = n + '/' + TOTAL; }
      var sr = a.querySelector('.visually-hidden.ol-lock-sr');
      if (!sr) { sr = el('span', { class: 'visually-hidden ol-lock-sr' }); a.appendChild(sr); }
      sr.textContent = open ? '' : ' (locked: ' + note + ')';
    });
    // Other links to the exam (overview button): relabel while locked; lesson "Complete and go to the exam" links are left alone.
    Array.prototype.forEach.call(document.querySelectorAll('a[href="#exam"]:not([data-goto]):not([data-complete]):not([data-continue])'), function (a) {
      if (!a.hasAttribute('data-label')) a.setAttribute('data-label', a.textContent);
      a.textContent = open ? a.getAttribute('data-label') : 'Final exam: unlocks after all ' + TOTAL + ' lessons';
    });
  }

  function refreshProgress() {
    var n = state.done.length, pct = Math.round(100 * n / TOTAL);
    Array.prototype.forEach.call(document.querySelectorAll('[data-progress-bar]'), function (b) { b.style.width = pct + '%'; });
    Array.prototype.forEach.call(document.querySelectorAll('[data-progress-text]'), function (t) { t.textContent = n + ' of ' + TOTAL + ' lessons complete (' + pct + '%)'; });
    outlineLinks.forEach(function (a) {
      var g = a.getAttribute('data-goto'), m = g.match(/^step-(\d+)$/), done = false;
      if (m) done = state.done.indexOf(+m[1]) !== -1;
      else if (g.indexOf('lab-') === 0) done = !!state.labs[g.slice(4)];
      else if (g === 'exam') done = !!state.exam.passed;
      a.classList.toggle('is-done', done);
    });
    refreshGate();
    var cont = document.querySelector('[data-continue]');
    if (cont) {
      var next = 1; while (state.done.indexOf(next) !== -1 && next <= TOTAL) next++;
      if (next > TOTAL) { cont.textContent = state.exam.passed ? 'View your certificate' : 'Take the final exam'; cont.setAttribute('href', state.exam.passed ? '#certificate' : '#exam'); }
      else { cont.textContent = n ? 'Continue: lesson ' + next : 'Start the course'; cont.setAttribute('href', '#step-' + next); }
    }
  }

  /* ---------- routing ---------- */
  function show(id) {
    if (!id || !root.querySelector('[data-view="' + id + '"]')) id = 'overview';
    if (id === 'certificate' && !state.exam.passed) id = 'exam';
    views.forEach(function (v) { v.hidden = v.getAttribute('data-view') !== id; });
    outlineLinks.forEach(function (a) { a.classList.toggle('is-current', a.getAttribute('data-goto') === id); if (a.getAttribute('data-goto') === id) a.setAttribute('aria-current', 'step'); else a.removeAttribute('aria-current'); });
    var view = root.querySelector('[data-view="' + id + '"]');
    if (id.indexOf('lab-') === 0) initLab(id.slice(4), view);
    if (window.ChmFig && DATA.figures) Array.prototype.forEach.call(view.querySelectorAll('.cfig'), function (f) {
      f.setAttribute('data-ready-host', '1');
      window.ChmFig.render(f.querySelector('.fig-host'), DATA.figures[+f.getAttribute('data-fig')]);
    });
    if (id === 'exam') initExam(view);
    if (id === 'certificate') initCert(view);
    var outline = document.querySelector('.course-outline details'); if (outline && window.innerWidth < 1000) outline.open = false;
    var top = root.getBoundingClientRect().top + window.pageYOffset - 90;
    if (window.pageYOffset > top) window.scrollTo(0, top);
    var h = view.querySelector('h2'); if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
  }
  window.addEventListener('hashchange', function () { show(location.hash.slice(1)); });

  /* ---------- lessons: knowledge checks + completion ---------- */
  Array.prototype.forEach.call(root.querySelectorAll('.kcheck'), function (box) {
    var btn = box.querySelector('button'), fb = box.querySelector('.kcheck-feedback');
    var answer = +box.getAttribute('data-answer');
    btn.addEventListener('click', function () {
      var picked = box.querySelector('input:checked');
      if (!picked) { fb.className = 'kcheck-feedback err'; fb.textContent = 'Choose an answer first.'; return; }
      var ok = +picked.value === answer;
      Array.prototype.forEach.call(box.querySelectorAll('label'), function (l, i) { l.classList.toggle('is-right', i === answer); l.classList.toggle('is-wrong', i === +picked.value && !ok); });
      fb.className = 'kcheck-feedback ' + (ok ? 'ok' : 'err');
      fb.innerHTML = '<strong>' + (ok ? 'Correct. ' : 'Not quite. ') + '</strong>' + esc(box.getAttribute('data-why'));
    });
  });
  Array.prototype.forEach.call(root.querySelectorAll('[data-complete]'), function (a) {
    a.addEventListener('click', function () {
      var n = +a.getAttribute('data-complete');
      if (state.done.indexOf(n) === -1) { state.done.push(n); save(); refreshProgress(); }
    });
  });
  var reset = document.querySelector('[data-reset]');
  if (reset) reset.addEventListener('click', function () { state = { done: [], labs: {}, exam: {} }; save(); refreshProgress(); location.hash = '#overview'; });

  /* ---------- labs ---------- */
  var labsInit = {};
  function labConf(id) { for (var i = 0; i < DATA.labs.length; i++) if (DATA.labs[i].id === id) return DATA.labs[i]; return null; }
  function markLab(id) { state.labs[id] = true; save(); refreshProgress(); }
  function initLab(id, view) {
    if (labsInit[id]) return; labsInit[id] = true;
    var L = labConf(id), host = view.querySelector('[data-lab-host]');
    if (L && L.type === 'case') {   // static case study: done once a model answer has been opened
      Array.prototype.forEach.call(view.querySelectorAll('[data-case-answer]'), function (d) { d.addEventListener('toggle', function () { if (d.open) markLab(id); }); });
      return;
    }
    if (!L || !host) return;
    ({ assessment: labAssessment, matrix: labMatrix, classify: labClassify, calc: labCalc, scenario: labScenario })[L.type](L, host);
  }

  function radar(dims, scores) {
    var n = dims.length, cx = 210, cy = 200, R = 140, s = '';
    function pt(i, r) { var a = -Math.PI / 2 + i * 2 * Math.PI / n; return [cx + r * Math.cos(a), cy + r * Math.sin(a)]; }
    for (var lv = 1; lv <= 5; lv++) {
      var ring = []; for (var i = 0; i < n; i++) ring.push(pt(i, R * lv / 5).join(','));
      s += '<polygon points="' + ring.join(' ') + '" fill="none" stroke="#D9D5CA" stroke-width="1"/>';
    }
    var poly = [];
    for (var j = 0; j < n; j++) {
      var p = pt(j, R), q = pt(j, R * scores[j] / 5), lab = pt(j, R + 26);
      s += '<line x1="' + cx + '" y1="' + cy + '" x2="' + p[0] + '" y2="' + p[1] + '" stroke="#D9D5CA"/>';
      poly.push(q.join(','));
      var anchor = Math.abs(lab[0] - cx) < 10 ? 'middle' : (lab[0] > cx ? 'start' : 'end');
      s += '<text x="' + lab[0] + '" y="' + (lab[1] + 4) + '" text-anchor="' + anchor + '" class="radar-label">' + esc(dims[j].name) + '</text>';
    }
    s += '<polygon points="' + poly.join(' ') + '" fill="rgba(11,111,164,.22)" stroke="#0B6FA4" stroke-width="2.5"/>';
    poly.forEach(function (p) { var c = p.split(','); s += '<circle cx="' + c[0] + '" cy="' + c[1] + '" r="4" fill="#0B6FA4"/>'; });
    return '<svg viewBox="-110 0 640 400" role="img" aria-label="Radar chart of your scores">' + s + '</svg>';
  }

  function labAssessment(L, host) {
    var c = L.config, scores = c.dimensions.map(function () { return 3; });
    var form = el('div', { class: 'lab-form' });
    c.dimensions.forEach(function (d, i) {
      var f = el('fieldset', { class: 'lab-field' });
      f.innerHTML = '<legend><strong>' + esc(d.name) + '</strong><span>' + esc(d.question) + '</span></legend>';
      var row = el('div', { class: 'scale-row' });
      c.scale.forEach(function (lbl, k) {
        var id = L.id + '-d' + i + '-' + k;
        row.innerHTML += '<input type="radio" name="' + L.id + '-d' + i + '" id="' + id + '" value="' + (k + 1) + '"' + (k === 2 ? ' checked' : '') + '><label for="' + id + '" title="' + esc(lbl) + '"><b>' + (k + 1) + '</b><span>' + esc(lbl) + '</span></label>';
      });
      f.appendChild(row); form.appendChild(f);
    });
    var out = el('div', { class: 'lab-visual' });
    host.appendChild(form); host.appendChild(out);
    function render() {
      var avg = scores.reduce(function (a, b) { return a + b; }, 0) / scores.length;
      var level = c.scale[Math.min(4, Math.max(0, Math.round(avg) - 1))];
      var low = [], high = [];
      c.dimensions.forEach(function (d, i) { if (scores[i] <= 2) low.push(d); else if (scores[i] >= 4) high.push(d); });
      var html = radar(c.dimensions, scores) +
        '<div class="metric-row"><div class="metric"><span>Average score</span><strong>' + avg.toFixed(1) + ' / 5</strong></div><div class="metric"><span>Overall maturity</span><strong>' + esc(level) + '</strong></div></div>';
      if (low.length) html += '<h4>Priorities to strengthen</h4><ul>' + low.map(function (d) { return '<li><strong>' + esc(d.name) + ':</strong> ' + esc(d.low) + '</li>'; }).join('') + '</ul>';
      if (high.length) html += '<h4>Strengths to build on</h4><ul>' + high.map(function (d) { return '<li><strong>' + esc(d.name) + ':</strong> ' + esc(d.high) + '</li>'; }).join('') + '</ul>';
      if (!low.length && !high.length) html += '<p class="muted">Adjust the scores to reflect your organization honestly; areas scored 1–2 become your priorities.</p>';
      out.innerHTML = html;
    }
    form.addEventListener('change', function (e) {
      var m = e.target.name.match(/-d(\d+)$/); if (!m) return;
      scores[+m[1]] = +e.target.value; render(); markLab(L.id);
    });
    render();
  }

  function labMatrix(L, host) {
    var c = L.config, items = c.items.map(function (it) { return { name: it.name, x: it.x, y: it.y }; });
    var form = el('div', { class: 'lab-form' }), out = el('div', { class: 'lab-visual' });
    host.appendChild(form); host.appendChild(out);
    function sel(val, axis, i) {
      var s = '<select data-i="' + i + '" data-axis="' + axis + '" aria-label="' + esc(axis === 'x' ? c.x : c.y) + ' score">';
      for (var k = 1; k <= 5; k++) s += '<option' + (k === val ? ' selected' : '') + '>' + k + '</option>';
      return s + '</select>';
    }
    function renderForm() {
      var h = '<table class="matrix-table"><thead><tr><th>Item</th><th>' + esc(c.x) + ' (1–5)</th><th>' + esc(c.y) + ' (1–5)</th><th><span class="visually-hidden">Remove</span></th></tr></thead><tbody>';
      items.forEach(function (it, i) {
        h += '<tr><td><input type="text" data-i="' + i + '" data-axis="name" value="' + esc(it.name) + '" aria-label="Item name"></td><td>' + sel(it.x, 'x', i) + '</td><td>' + sel(it.y, 'y', i) + '</td><td><button type="button" class="icon-btn" data-remove="' + i + '" aria-label="Remove ' + esc(it.name) + '">×</button></td></tr>';
      });
      h += '</tbody></table><button type="button" class="btn btn-ghost" data-add>Add an item</button>';
      form.innerHTML = h;
    }
    // Midpoint is 3 on both axes; a 3 counts as low effort (left) and high value (top).
    function quadrant(it) { return (it.y >= 3 ? 'top' : 'bottom') + '_' + (it.x <= 3 ? 'left' : 'right'); }
    function renderPlot() {
      var W = 420, P = 40, s = '<svg viewBox="0 0 ' + (W + 60) + ' ' + (W + 50) + '" role="img" aria-label="Two-by-two matrix of your items">';
      var x0 = P + 20, y0 = 10, S = W - P;
      s += '<rect x="' + x0 + '" y="' + y0 + '" width="' + S + '" height="' + S + '" fill="#fff" stroke="#D9D5CA"/>';
      var hl = c.highlight === undefined ? 'top_left' : c.highlight; // V5.151: quadrant to shade (top_left default), or null for none
      if (hl) s += '<rect x="' + (x0 + (/right/.test(hl) ? S / 2 : 0)) + '" y="' + (y0 + (/bottom/.test(hl) ? S / 2 : 0)) + '" width="' + S / 2 + '" height="' + S / 2 + '" fill="rgba(141,198,63,.12)"/>';
      s += '<line x1="' + (x0 + S / 2) + '" y1="' + y0 + '" x2="' + (x0 + S / 2) + '" y2="' + (y0 + S) + '" stroke="#B9C0CC" stroke-dasharray="4 4"/><line x1="' + x0 + '" y1="' + (y0 + S / 2) + '" x2="' + (x0 + S) + '" y2="' + (y0 + S / 2) + '" stroke="#B9C0CC" stroke-dasharray="4 4"/>';
      var q = c.quadrants;
      s += '<text class="q-label" x="' + (x0 + 10) + '" y="' + (y0 + 22) + '">' + esc(q.top_left) + '</text><text class="q-label" x="' + (x0 + S - 10) + '" y="' + (y0 + 22) + '" text-anchor="end">' + esc(q.top_right) + '</text>';
      s += '<text class="q-label" x="' + (x0 + 10) + '" y="' + (y0 + S - 12) + '">' + esc(q.bottom_left) + '</text><text class="q-label" x="' + (x0 + S - 10) + '" y="' + (y0 + S - 12) + '" text-anchor="end">' + esc(q.bottom_right) + '</text>';
      s += '<text class="axis-label" x="' + (x0 + S / 2) + '" y="' + (y0 + S + 34) + '" text-anchor="middle">' + esc(c.x) + ' → (' + esc(c.x_low) + ' to ' + esc(c.x_high) + ')</text>';
      s += '<text class="axis-label" transform="translate(' + (x0 - 22) + ',' + (y0 + S / 2) + ') rotate(-90)" text-anchor="middle">' + esc(c.y) + ' → (' + esc(c.y_low) + ' to ' + esc(c.y_high) + ')</text>';
      var seen = {};
      items.forEach(function (it, i) {
        var k = it.x + '-' + it.y; seen[k] = (seen[k] || 0) + 1; var off = (seen[k] - 1) * 9;
        var nx = it.x === 3 ? 2.75 : it.x, ny = it.y === 3 ? 3.25 : it.y; // a 3 counts as left and top, so draw it just inside that quadrant (V5.151)
        var px = x0 + (nx - 0.5) / 5 * S + off, py = y0 + S - (ny - 0.5) / 5 * S + off * 0.4;
        s += '<circle cx="' + px + '" cy="' + py + '" r="13" fill="#0B6FA4"/><text x="' + px + '" y="' + (py + 4.5) + '" text-anchor="middle" class="dot-num">' + (i + 1) + '</text>';
      });
      s += '</svg>';
      var groups = { top_left: [], top_right: [], bottom_left: [], bottom_right: [] };
      items.forEach(function (it, i) { groups[quadrant(it)].push((i + 1) + '. ' + esc(it.name)); });
      var lists = ['top_left', 'top_right', 'bottom_left', 'bottom_right'].map(function (k) { return '<div class="q-list"><strong>' + esc(q[k]) + '</strong><span>' + (groups[k].join('<br>') || '—') + '</span></div>'; }).join('');
      out.innerHTML = s + '<div class="q-lists">' + lists + '</div>';
    }
    form.addEventListener('change', function (e) {
      var i = e.target.getAttribute('data-i'), ax = e.target.getAttribute('data-axis'); if (i === null) return;
      items[+i][ax] = ax === 'name' ? e.target.value : +e.target.value; renderPlot(); markLab(L.id);
    });
    form.addEventListener('click', function (e) {
      if (e.target.hasAttribute('data-add')) { items.push({ name: 'New item ' + (items.length + 1), x: 3, y: 3 }); renderForm(); renderPlot(); }
      var r = e.target.getAttribute('data-remove'); if (r !== null) { items.splice(+r, 1); renderForm(); renderPlot(); }
    });
    renderForm(); renderPlot();
  }

  function labClassify(L, host) {
    var c = L.config, picks = {};
    var wrap = el('div', { class: 'classify' });
    c.items.forEach(function (it, i) {
      var row = el('div', { class: 'classify-row' });
      var opts = c.categories.map(function (cat, k) { return '<button type="button" class="chip" data-i="' + i + '" data-k="' + k + '" aria-pressed="false">' + esc(cat) + '</button>'; }).join('');
      row.innerHTML = '<p class="classify-text"><b>' + (i + 1) + '.</b> ' + esc(it.text) + '</p><div class="classify-opts" role="group" aria-label="Category for item ' + (i + 1) + '">' + opts + '</div><p class="classify-why" hidden></p>';
      wrap.appendChild(row);
    });
    var bar = el('div', { class: 'btn-row', style: 'margin-top:20px;align-items:center' });
    bar.innerHTML = '<button type="button" class="btn" data-check>Check my answers</button><button type="button" class="btn btn-ghost" data-retry>Start again</button><span class="lab-score" aria-live="polite"></span>';
    host.appendChild(wrap); host.appendChild(bar);
    wrap.addEventListener('click', function (e) {
      var b = e.target.closest('button[data-k]'); if (!b) return;
      var i = b.getAttribute('data-i'); picks[i] = +b.getAttribute('data-k');
      Array.prototype.forEach.call(wrap.querySelectorAll('button[data-i="' + i + '"]'), function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
    });
    bar.querySelector('[data-check]').addEventListener('click', function () {
      var right = 0;
      c.items.forEach(function (it, i) {
        var row = wrap.children[i], why = row.querySelector('.classify-why'), p = picks[i];
        var ok = p === it.answer; if (ok) right++;
        row.classList.toggle('is-right', ok); row.classList.toggle('is-wrong', p !== undefined && !ok);
        why.hidden = false;
        why.innerHTML = (p === undefined ? '<strong>Not answered.</strong> ' : (ok ? '<strong>Correct.</strong> ' : '<strong>Answer: ' + esc(c.categories[it.answer]) + '.</strong> ')) + esc(it.why);
      });
      bar.querySelector('.lab-score').textContent = 'You got ' + right + ' of ' + c.items.length + ' right.';
      markLab(L.id);
    });
    bar.querySelector('[data-retry]').addEventListener('click', function () {
      picks = {};
      Array.prototype.forEach.call(wrap.children, function (row) { row.classList.remove('is-right', 'is-wrong'); row.querySelector('.classify-why').hidden = true; });
      Array.prototype.forEach.call(wrap.querySelectorAll('button[data-k]'), function (x) { x.setAttribute('aria-pressed', 'false'); });
      bar.querySelector('.lab-score').textContent = '';
    });
  }


  /* ---------- scenario (V5.149): branching decisions with meters and an adoption curve ----------
     config: start, meters[{key,label,unit,start,money,lower_is_better}], nodes{id:{week,title,text,choices[{label,next,fx{},why}]}},
     endings[{min,title,text}] (by final adoption, highest min first), note; optional labels curve_title, curve_start,
     curve_you, curve_ref, outcome_label (V5.151). Meter keys "adoption" and "trust" drive the curve. */
  function labScenario(L, host) {
    var c = L.config, vals, log, cur, picked;
    var form = el('div', { class: 'lab-form scn' }), out = el('div', { class: 'lab-visual scn-side' });
    host.appendChild(form); host.appendChild(out);
    var order = []; (function walk(id) { if (!id || order.indexOf(id) !== -1) return; order.push(id); c.nodes[id].choices.forEach(function (ch) { walk(ch.next); }); })(c.start);
    function reset() { vals = {}; c.meters.forEach(function (m) { vals[m.key] = m.start; }); log = []; cur = c.start; picked = null; render(); }
    function clamp(m, v) { return m.money ? Math.max(0, v) : Math.max(m.floor || 0, Math.min(100, v)); }
    function fmtM(m, v) { return m.money ? money(v) : Math.round(v) + (m.unit === '%' ? '%' : ''); }
    function meters() {
      return '<div class="scn-meters">' + c.meters.map(function (m) {
        var v = vals[m.key], w = m.money ? Math.min(100, v / 400) : v, d = log.length ? log[log.length - 1].fx[m.key] || 0 : 0;
        var tone = m.money ? 'cost' : (v >= 70 ? 'good' : (v >= 45 ? 'mid' : 'bad'));
        var delta = d ? '<em class="' + ((d > 0) !== !!m.lower_is_better ? 'up' : 'down') + '">' + (d > 0 ? '+' : '−') + (m.money ? money(Math.abs(d)) : Math.abs(d)) + '</em>' : '';
        return '<div class="scn-meter tone-' + tone + '"><span>' + esc(m.label) + delta + '</span><strong>' + fmtM(m, v) + (m.money ? '' : (m.unit === '%' ? '' : ' / 100')) + '</strong><i><b style="width:' + w.toFixed(1) + '%"></b></i></div>';
      }).join('') + '</div>';
    }
    // Adoption over 12 weeks after go-live: logistic curve whose ceiling is the adoption score and whose speed rises with trust.
    function curve(final) {
      var A = vals.adoption, T = vals.trust, W = 420, H = 190, x0 = 50, y0 = 14, pw = W - x0 - 26, ph = H - y0 - 30, pts = [], ref = [];
      var k = 0.35 + T / 160, mid = 5.5 - T / 40;
      for (var t = 0; t <= 12; t += 0.25) {
        var s0 = c.curve_from_start ? Math.min(A, c.meters[0].start) : 0; // V5.151: optionally start at the meter's starting value
        var y = s0 + (A - s0) * (1 / (1 + Math.exp(-k * (t - mid))));
        pts.push((x0 + t / 12 * pw).toFixed(1) + ',' + (y0 + ph - y / 100 * ph).toFixed(1));
        var r0 = c.curve_from_start ? c.meters[0].start : 0, r = r0 + (85 - r0) * (1 / (1 + Math.exp(-0.9 * (t - 3))));
        ref.push((x0 + t / 12 * pw).toFixed(1) + ',' + (y0 + ph - r / 100 * ph).toFixed(1));
      }
      var s = '<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + esc(c.curve_title || 'Projected adoption after go-live') + ', over 12 weeks">';
      [0, 25, 50, 75, 100].forEach(function (g) { var y = y0 + ph - g / 100 * ph; s += '<line x1="' + x0 + '" x2="' + (x0 + pw) + '" y1="' + y + '" y2="' + y + '" stroke="#E6E2D8"/><text x="' + (x0 - 6) + '" y="' + (y + 4) + '" text-anchor="end" class="scn-ax">' + g + '%</text>'; });
      [0, 4, 8, 12].forEach(function (w) { var x = x0 + w / 12 * pw; s += '<text x="' + x + '" y="' + (H - 8) + '" text-anchor="middle" class="scn-ax">' + (w ? 'wk ' + w : esc(c.curve_start || 'go-live')) + '</text>'; });
      s += '<polyline points="' + ref.join(' ') + '" fill="none" stroke="#B9C0CC" stroke-width="2" stroke-dasharray="5 5"/>';
      s += '<polyline class="scn-line' + (final ? ' draw' : '') + '" points="' + pts.join(' ') + '" fill="none" stroke="#0B6FA4" stroke-width="3" stroke-linecap="round"/>';
      return s + '</svg><p class="scn-legend"><span><i class="k-you"></i>' + esc(c.curve_you || 'Your projected adoption') + '</span><span><i class="k-ref"></i>' + esc(c.curve_ref || 'A well-led rollout') + '</span></p>';
    }
    function side(final) {
      var h = '<h4 style="margin-top:0">Where you stand</h4>' + meters() + '<h4>' + esc(c.curve_title || 'Projected adoption after go-live') + '</h4>' + curve(final);
      if (log.length) h += '<h4>Your decisions</h4><ol class="scn-log">' + log.map(function (e) { return '<li><b>' + esc(e.week) + ':</b> ' + esc(e.label) + '</li>'; }).join('') + '</ol>';
      out.innerHTML = h;
    }
    function render() {
      if (!cur) return finish();
      var n = c.nodes[cur], step = order.indexOf(cur) + 1, h = '<p class="scn-step">Decision ' + step + ' of ' + order.length + ' · ' + esc(n.week) + '</p><h3 class="scn-title">' + esc(n.title) + '</h3><p class="scn-text">' + esc(n.text) + '</p>';
      h += '<div class="scn-choices" role="group" aria-label="Your options">' + n.choices.map(function (ch, i) {
        var st = picked === null ? '' : (i === picked ? ' is-picked' : ' is-other');
        return '<button type="button" class="scn-choice' + st + '" data-c="' + i + '"' + (picked !== null ? ' disabled' : '') + '><b>' + String.fromCharCode(65 + i) + '</b><span>' + esc(ch.label) + '</span></button>';
      }).join('') + '</div>';
      if (picked !== null) {
        var ch = n.choices[picked];
        h += '<div class="scn-why" role="status"><strong>What happened.</strong> ' + esc(ch.why) + '</div><div class="btn-row" style="margin-top:16px"><button type="button" class="btn" data-next>' + (ch.next ? 'Next decision →' : 'See the outcome →') + '</button></div>';
      }
      form.innerHTML = h; side(false);
    }
    function finish() {
      var A = vals.adoption, E = c.endings.filter(function (e) { return A >= e.min; })[0] || c.endings[c.endings.length - 1];
      form.innerHTML = '<p class="scn-step">' + esc(c.outcome_label || 'Outcome · 12 weeks after go-live') + '</p><h3 class="scn-title">' + esc(E.title) + '</h3><p class="scn-text">' + esc(E.text) + '</p>' +
        '<div class="metric-row">' + c.meters.map(function (m) { return '<div class="metric' + (m.key === 'adoption' ? ' metric-key' : '') + '"><span>' + esc(m.label) + '</span><strong>' + fmtM(m, vals[m.key]) + '</strong></div>'; }).join('') + '</div>' +
        (c.note ? '<p class="lab-note">' + esc(c.note) + '</p>' : '') + '<div class="btn-row" style="margin-top:18px"><button type="button" class="btn btn-ghost" data-restart>Try different choices</button></div>';
      side(true); markLab(L.id);
      var ft = form.querySelector('.scn-title'); if (ft) { ft.setAttribute('tabindex', '-1'); ft.focus({ preventScroll: true }); }
    }
    form.addEventListener('click', function (e) {
      var b = e.target.closest('[data-c]');
      if (b && picked === null) {
        picked = +b.getAttribute('data-c'); var n = c.nodes[cur], ch = n.choices[picked];
        c.meters.forEach(function (m) { vals[m.key] = clamp(m, vals[m.key] + (ch.fx[m.key] || 0)); });
        log.push({ week: n.week, label: ch.label, fx: ch.fx }); render();
        var w = form.querySelector('.scn-why'); if (w) { w.setAttribute('tabindex', '-1'); w.focus({ preventScroll: true }); w.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); }
        return;
      }
      if (e.target.closest('[data-next]')) { cur = c.nodes[cur].choices[picked].next; picked = null; render(); var t = form.querySelector('.scn-title'); if (t) { t.setAttribute('tabindex', '-1'); t.focus({ preventScroll: true }); } return; }
      if (e.target.closest('[data-restart]')) { reset(); var rt = form.querySelector('.scn-title'); if (rt) { rt.setAttribute('tabindex', '-1'); rt.focus({ preventScroll: true }); } }
    });
    reset();
  }

  var CALCS = {
    eng_cross_check: {
      inputs: [['n', 'Values to compare', 2000, 50], ['c', 'Conflicts among them (%)', 3, 0.5, 100], ['tm', 'Minutes per value, by hand', 1.5, 0.1], ['fm', 'Conflicts found by hand (%)', 75, 1, 100], ['fa', 'Conflicts found by the agent (%)', 90, 1, 100], ['ff', 'False flags on correct values (%)', 4, 0.5, 100], ['tf', 'Minutes to check one flag', 5, 0.5], ['s', 'Sample of unflagged values', 200, 10], ['r', 'Cost of one hour (CA$)', 95, 5], ['mc', 'Average cost of one missed conflict (CA$)', 3000, 100]],
      strict: true,
      calc: function (v) {
        var K = v.n * v.c / 100, hitA = K * v.fa / 100, hitM = K * v.fm / 100, fls = (v.n - K) * v.ff / 100, flags = hitA + fls;
        var smp = Math.min(v.s, Math.max(0, v.n - flags)), hM = v.n * v.tm / 60, hA = (flags * v.tf + smp * v.tm) / 60;
        var mM = K - hitM, mA = K - hitA, cM = hM * v.r + mM * v.mc, cA = hA * v.r + mA * v.mc, d = cM - cA, dh = hM - hA;
        function n0(x) { return fmt(Math.round(x), 0); }
        return [['Hours by hand', fmt(hM, 1)], ['Hours with the agent: flags and sample', fmt(hA, 1)],
          ['Hours saved', (dh < 0 ? '−' : '') + fmt(Math.abs(dh), 1)],
          ['Flags to check', n0(flags) + ' (' + n0(hitA) + ' real, ' + n0(fls) + ' false)'],
          ['Conflicts missed by hand', n0(mM) + ' of ' + n0(K)], ['Conflicts missed by the agent', n0(mA) + ' of ' + n0(K)],
          ['Total cost by hand: hours and misses', money(cM)], ['Total cost with the agent: hours and misses', money(cA)],
          ['Result', Math.round(d) === 0 ? 'No difference' : (d > 0 ? 'Agent and engineer cost ' + money(d) + ' less' : 'By hand costs ' + money(-d) + ' less')]];
      }
    },
    agentic_rag_value: {
      inputs: [['q', 'Questions per month', 900, 10], ['u', 'Share sent to the assistant (%)', 70, 1, 100], ['a', 'Useful answers, without a correct "I do not know" (%)', 84.5, 0.5, 100], ['w', 'Wrong answers (%)', 11, 1, 100], ['t0', 'Minutes per question today', 14, 1], ['t1', 'Minutes per question with the assistant, with checking', 5, 1], ['r', 'Cost of one hour of work (CA$)', 42, 1], ['ai', 'AI use per question (CA$)', 0.16, 0.01], ['fix', 'Fixed cost per month: platform and upkeep (CA$)', 1600, 50], ['once', 'One-time cost (CA$)', 28000, 500], ['miss', 'Wrong answers that nobody notices (%)', 0, 1, 100], ['mc', 'Cost of one unnoticed wrong answer (CA$)', 400, 10]],
      check: function (v) { return v.a + v.w > 100 ? 'Useful and wrong answers cannot add up to more than 100%' : ''; }, strict: true,
      calc: function (v) {
        function m(n) { var r = Math.round(n); return (r < 0 ? '−' : '') + money(Math.abs(r)); }
        var n = v.q * v.u / 100, a = v.a / 100, min = n * (a * v.t0 - v.t1), val = min / 60 * v.r, cost = n * v.ai + v.fix;
        var loss = n * v.w / 100 * v.miss / 100 * v.mc, net = val - cost - loss, good = n * a;
        // break-even: a*t0 - t1 = (running cost + loss) per question, in minutes
        var be = n > 0 && v.r > 0 && v.t0 > 0 ? (v.t1 + (cost + loss) / n * 60 / v.r) / v.t0 * 100 : null;
        var pay = v.once <= 0 ? 'No one-time cost to recover' : (net <= 0 ? 'Not at these numbers' : (v.once / net > 120 ? 'More than 10 years' : (v.once / net < 1 ? 'Less than 1 month' : fmt(v.once / net, 0) + ' months')));
        return [['Useful answers per month', fmt(Math.round(good), 0)], ['Hours saved per month', (min < 0 ? '−' : '') + fmt(Math.abs(min / 60), 0)],
          ['Value of those hours', m(val)], ['Running cost per month', m(cost)], ['Cost of unnoticed wrong answers per month', m(loss)],
          ['Running cost per useful answer', good > 0 ? '$' + fmt(cost / good, 2) : 'No useful answers'],
          ['Useful answers needed to break even', be === null ? 'Enter questions, minutes and hourly cost' : (be > 100 ? 'More than 100%: not possible' : fmt(Math.ceil(be), 0) + '%')],
          ['Payback of the one-time cost', pay], ['Net value per month', m(net)]];
      }
    },
    price_volume: {
      inputs: [['p0', 'Current average price per unit (CA$)', 400, 1], ['p1', 'New average price per unit (CA$)', 420, 1], ['c0', 'Variable cost per unit now (CA$)', 240, 1], ['c1', 'Variable cost per unit after the change (CA$)', 240, 1], ['q0', 'Units sold per year now', 3000, 10], ['q1', 'Units you expect to sell after the change', 2850, 10]],
      calc: function (v) {
        function m(n, d) { var r = Math.abs(n), s = d ? 'CA$' + fmt(r, 2) : 'CA$' + fmt(Math.round(r), 0); return (n < 0 && (d ? r >= 0.005 : r >= 0.5) ? '−' : '') + s; }
        function sp(x) { var r = Math.round(x * 1000) / 10; return (r > 0 ? '+' : (r < 0 ? '−' : '')) + fmt(Math.abs(r), 1) + '%'; }
        function unit(p, c) { return m(p - c, 1) + (p > 0 ? ' (' + (p < c ? '−' : '') + fmt(Math.abs((p - c) / p) * 100, 1) + '% of price)' : ' (enter a price)'); }
        var u0 = v.p0 - v.c0, u1 = v.p1 - v.c1, t0 = u0 * v.q0, t1 = u1 * v.q1, d = t1 - t0, be;
        if (v.q0 <= 0) be = 'Enter the units sold now';
        else if (u0 <= 0) be = 'Not useful: today\'s price does not cover the variable cost';
        else if (u1 <= 0) be = 'None: the new price does not cover the variable cost';
        else { var q = t0 / u1; be = fmt(Math.ceil(q - 1e-6), 0) + (Math.ceil(q - 1e-6) === 1 ? ' unit (' : ' units (') + sp(q / v.q0 - 1) + ' from now)'; }
        return [['Price change', v.p0 > 0 ? sp(v.p1 / v.p0 - 1) : 'Enter a current price'],
          ['Contribution per unit now', unit(v.p0, v.c0)],
          ['Contribution per unit after', unit(v.p1, v.c1)],
          ['Break-even volume (same total contribution as now)', be],
          ['Total contribution now', m(t0)],
          ['Total contribution at your expected volume', m(t1)],
          ['Change in yearly profit, if fixed costs do not change', (Math.round(d) > 0 ? '+' : '') + m(d)]];
      }
    },
    strategy_options: {
      inputs: [['ia', 'Option A: investment (CA$)', 400000, 5000], ['ca', 'Option A: extra cash per year if it works (CA$)', 160000, 5000], ['pa', 'Option A: chance of success (%)', 85, 1, 100],
        ['ib', 'Option B: investment (CA$)', 660000, 5000], ['cb', 'Option B: extra cash per year if it works (CA$)', 275000, 5000], ['pb', 'Option B: chance of success (%)', 60, 1, 100],
        ['n', 'Years you count on (both options)', 5, 1, 30], ['r', 'Required yearly return, the discount rate (%)', 12, 0.5, 100]],
      calc: function (v) {
        function m(x) { x = Math.round(x); return (x < 0 ? '−' : '') + money(Math.abs(x)); }
        var r = v.r / 100, F = r > 0 ? (1 - Math.pow(1 + r, -v.n)) / r : v.n;
        function one(I, C, p) { var pv = C * F; return { pay: C > 0 ? fmt(I / C, 1) : 'never', npv: pv - I, w: p / 100 * pv - I, be: pv > 0 ? (I / pv > 1 ? 'over 100%' : fmt(I / pv * 100, 0) + '%') : 'none' }; }
        var a = one(v.ia, v.ca, Math.min(100, v.pa)), b = one(v.ib, v.cb, Math.min(100, v.pb)), d = Math.round(a.w - b.w), best;
        if (Math.round(a.w) <= 0 && Math.round(b.w) <= 0) best = 'Neither: no weighted NPV is above zero';
        else best = d === 0 ? 'Equal on these numbers' : (d > 0 ? 'Option A' : 'Option B') + ', by ' + money(Math.abs(d));
        return [['Payback in years, if the plan works', 'A: ' + a.pay + ' · B: ' + b.pay], ['Option A: NPV if the plan works', m(a.npv)], ['Option B: NPV if the plan works', m(b.npv)],
          ['Option A: chance-weighted NPV', m(a.w)], ['Option B: chance-weighted NPV', m(b.w)],
          ['Lowest chance that breaks even', 'A: ' + a.be + ' · B: ' + b.be], ['Ahead on chance-weighted NPV', best]];
      }
    },
    owner_time_value: {
      inputs: [['h', 'Hours you hand over per week', 20, 1, 100], ['val', 'Value of your best use of one hour (CA$)', 180, 5], ['u', 'Share of the freed time you use well (%)', 60, 5, 100], ['w', 'Working weeks per year', 48, 1, 52], ['cost', 'Added loaded cost of the manager or helper per year (CA$)', 92000, 1000], ['once', 'One-time costs: recruiting, training (CA$)', 10000, 500], ['ramp', 'Ramp-up: months until the handover works fully', 4, 1, 36]],
      calc: function (v) {
        function m(n) { var r = Math.round(n); return (r < 0 ? '−' : '') + money(Math.abs(r)); }
        var full = v.h * v.val * v.w, V = full * v.u / 100, r = v.ramp;
        // value rises evenly from zero over the ramp-up, cost runs from month 1
        var y1 = r <= 12 ? V / 12 * (12 - r / 2) : V * 6 / r;
        var net = V - v.cost, need = v.cost + v.once, pay = null;
        if (need <= 0) pay = 0;
        else if (V > 0) {
          if (r > 0) { var a = V / (24 * r), b = v.cost / 12, t = (b + Math.sqrt(b * b + 4 * a * v.once)) / (2 * a); if (t <= r) pay = t; }
          if (pay === null && net > 0) pay = (v.once + V * r / 24) / (net / 12);
        }
        var be = full > 0 ? v.cost / full * 100 : null;
        return [['Hours used well per week', fmt(v.h * v.u / 100, 1)],
          ['Value of those hours in a full year', m(V)],
          ['Net value in the first 12 months, after ramp-up and one-time costs', m(y1 - need)],
          ['Net value in a full year, once it works', m(net)],
          ['Break-even: share of freed time you must use well', be === null ? 'Needs hours, value and weeks' : (be > 100 ? 'More than 100%: hours and value do not cover the cost' : fmt(be, 0) + '%')],
          ['Has paid for itself after', pay === null ? 'Not at these numbers' : (pay === 0 ? 'No cost to recover' : (pay > 120 ? 'More than 10 years' : 'about ' + fmt(pay, 0) + (Math.round(pay) === 1 ? ' month' : ' months')))]];
      }
    },
    bid_compare: {
      inputs: [['pa', 'Bid A: comparable price (CA$)', 700000, 1000], ['ea', 'Bid A: energy and supplies per year (CA$)', 30000, 500], ['ma', 'Bid A: maintenance and parts per year (CA$)', 42000, 500], ['pb', 'Bid B: comparable price (CA$)', 800000, 1000], ['eb', 'Bid B: energy and supplies per year (CA$)', 19000, 500], ['mb', 'Bid B: maintenance and parts per year (CA$)', 30000, 500], ['n', 'Years you will keep it', 10, 1, 40], ['r', 'Discount rate (% per year)', 8, 0.5, 30]],
      calc: function (v) {
        function m(n) { return (Math.round(n) < 0 ? '−' : '') + money(Math.abs(n)); }
        var r = v.r / 100, f = r > 0 ? (1 - Math.pow(1 + r, -v.n)) / r : v.n;
        var ya = v.ea + v.ma, yb = v.eb + v.mb, la = v.pa + ya * f, lb = v.pb + yb * f;
        var name = v.pb >= v.pa ? 'B' : 'A', extra = Math.abs(v.pb - v.pa), save = name === 'B' ? ya - yb : yb - ya, d = lb - la;
        function late(y) { return fmt(y, 1) + ' years' + (y > v.n ? ' (longer than you will keep it)' : ''); }
        var simple, disc;
        if (extra === 0) { simple = disc = 'No extra price to pay back'; }
        else if (save <= 0) { simple = disc = 'Never: the dearer bid saves nothing per year'; }
        else {
          simple = late(extra / save);
          disc = r === 0 ? simple : (extra * r / save >= 1 ? 'Never at this discount rate' : late(-Math.log(1 - extra * r / save) / Math.log(1 + r)));
        }
        return [['Extra price to buy', extra === 0 ? 'None: same price' : 'Bid ' + name + ' costs ' + m(extra) + ' more'],
          ['Yearly saving with the dearer bid', extra === 0 ? 'Compare the totals below' : m(save)],
          ['Simple payback of the extra price', simple], ['Payback with discounting', disc],
          ['Bid A: life-cycle cost, present value', m(la)], ['Bid B: life-cycle cost, present value', m(lb)],
          ['Lower life-cycle cost', Math.abs(d) < 0.5 ? 'Equal' : (d < 0 ? 'Bid B' : 'Bid A') + ' by ' + m(Math.abs(d))]];
      }
    },
    rca_cost: {
      inputs: [['defects', 'Times the problem happens per week', 150, 1], ['each', 'Cost each time: material, credits, freight (CA$)', 7, 0.5], ['hours', 'Hours per week spent dealing with it', 10, 1], ['rate', 'Cost of one hour of work (CA$)', 38, 1], ['share', 'Share of the problem this cause explains (%)', 75, 1, 100], ['fix', 'Share of that part the fix should remove (%)', 80, 1, 100], ['once', 'One-time cost of the investigation and fix (CA$)', 13800, 100], ['keep', 'Yearly cost to keep the fix working (CA$)', 1500, 100]],
      calc: function (v) {
        var weeks = 50, week = v.defects * v.each + v.hours * v.rate, year = week * weeks;
        var gross = year * Math.min(100, v.share) / 100 * Math.min(100, v.fix) / 100, net = gross - v.keep, left = year - gross;
        var pay = net <= 0 ? 'Not reached' : (v.once <= 0 ? 'Immediate' : fmt(v.once / (net / 12), 1) + ' months');
        return [['Cost of the problem per week', money(week)], ['Cost per year (50 working weeks)', money(year)], ['Yearly saving from the fix', money(gross)], ['Net yearly saving, after upkeep', money(net)], ['Problem cost that remains each year', money(left)], ['Net gain in the first year', money(net - v.once)], ['Payback time', pay]];
      }
    },
    lopa_simple: {
      inputs: [['ief', 'Initiating event frequency (events per year)', 0.1, 0.01], ['ign', 'Probability of ignition (0 to 1)', 0.3, 0.05, 1], ['occ', 'Probability that a person is exposed (0 to 1)', 1, 0.05, 1], ['p1', 'Layer 1, independent alarm and operator: PFD (1 = no credit)', 0.1, 0.01, 1], ['p2', 'Layer 2, overflow line: PFD (1 = no credit)', 0.1, 0.01, 1], ['p3', 'Layer 3, new trip: PFD (1 = no credit)', 1, 0.01, 1], ['ty', 'Target: no more than one event in this many years', 100000, 1000]],
      calc: function (v) {
        // A probability of 0 would claim that a layer never fails, so 0 is counted as 1 (no credit), the cautious choice.
        function sci(x) {
          if (x >= 0.01) return String(+x.toPrecision(2));
          var e = Math.floor(Math.log(x) / Math.LN10 + 1e-9), m = +(x / Math.pow(10, e)).toPrecision(2);
          if (m >= 10) { m = m / 10; e += 1; }
          return m + ' × 10⁻' + String(-e).split('').map(function (d) { return '⁰¹²³⁴⁵⁶⁷⁸⁹'.charAt(+d); }).join('');
        }
        function freq(x) { return sci(x) + ' per year' + (x < 1 ? ' (about once in ' + fmt(1 / x, 0) + ' years)' : ''); }
        var zero = 0;
        function p(x) { if (x <= 0) { zero += 1; return 1; } return x; }
        var mod = p(v.ign) * p(v.occ), lay = p(v.p1) * p(v.p2) * p(v.p3), bad = 'Enter a value above 0';
        var check = zero ? zero + (zero === 1 ? ' probability' : ' probabilities') + ' of 0 counted as 1 (no credit): nothing is perfect' : (v.ief > 1 ? 'More than one demand a year: low-demand SIL bands may not apply' : (v.p1 < 0.1 ? 'Alarm PFD below 0.1: more credit than LOPA normally allows' : 'All inputs used as entered'));
        if (v.ief <= 0 || v.ty <= 0) return [['Input check', v.ief <= 0 ? 'Initiating event frequency must be above 0' : 'Target must be above 0 years'], ['Frequency with no protection layers', v.ief > 0 ? freq(v.ief * mod) : bad], ['Mitigated event frequency', v.ief > 0 ? freq(v.ief * mod * lay) : bad], ['Further risk reduction needed', 'Not calculated'], ['Result against the target', 'Not calculated: ' + bad.toLowerCase()]];
        var f0 = v.ief * mod, f = f0 * lay, t = 1 / v.ty, r = f / t, band;
        var up = Math.ceil(r * 10 - 1e-6) / 10; // risk reduction is rounded up, the cautious direction
        if (r <= 1 + 1e-9) band = 'Target met on these inputs';
        else if (r <= 10 + 1e-9) band = 'Gap remains, below the SIL 1 band';
        else if (r <= 100 + 1e-7) band = 'Gap remains, SIL 1 band';
        else if (r <= 1000 + 1e-6) band = 'Gap remains, SIL 2 band';
        else if (r <= 10000 + 1e-5) band = 'Gap remains, SIL 3 band: rethink the design first';
        else band = 'Gap above the SIL 3 band: change the design';
        var need = r <= 1 + 1e-9;
        return [['Input check', check], ['Frequency with no protection layers', freq(f0)], ['Mitigated event frequency', freq(f)], ['Target frequency', freq(t)], ['Further risk reduction needed', need ? 'None on these inputs' : fmt(up, up % 1 > 1e-9 ? 1 : 0) + ' times'], ['Highest PFD a new layer may have', need ? 'No new layer needed' : sci(Math.floor(1 / r * Math.pow(10, 1 - Math.floor(Math.log(1 / r) / Math.LN10 + 1e-9)) + 1e-6) / Math.pow(10, 1 - Math.floor(Math.log(1 / r) / Math.LN10 + 1e-9)))], ['Result against the target', band]];
      }
    },
    evm_status: {
      inputs: [['pv', 'Planned value, PV: work that should be done by now (CA$)', 85000, 500], ['ev', 'Earned value, EV: work really done (CA$)', 69000, 500], ['ac', 'Actual cost, AC: spent on that work (CA$)', 75000, 500], ['bac', 'Work budget for the whole project, without contingency (CA$)', 220000, 1000], ['res', 'Contingency held (CA$)', 22000, 500]],
      calc: function (v) {
        function m(n) { return (Math.round(n) < 0 ? '−' : '') + money(Math.abs(n)); }
        function flag(x, lo, hi) { var r = Math.round(x * 100) / 100; return fmt(x, 2) + (r < 1 ? lo : (r > 1 ? hi : ' (on plan)')); }
        var sv = v.ev - v.pv, cv = v.ev - v.ac, spi = v.pv > 0 ? v.ev / v.pv : null, cpi = v.ac > 0 ? v.ev / v.ac : null;
        var ok = cpi !== null && cpi > 0 && v.bac > 0, eac = ok ? v.bac / cpi : 0, over = eac - v.bac;
        var need = 'Needs a work budget, earned value and actual cost';
        var left = !ok ? need : (over <= 0 ? 'None' : (v.res > 0 ? m(over) + ' (' + fmt(over / v.res * 100, 0) + '% of it)' : m(over) + ' (none held)'));
        return [['Schedule variance (EV − PV)', m(sv)], ['Cost variance (EV − AC)', m(cv)],
          ['Schedule index, SPI (EV ÷ PV)', spi === null ? 'Needs a planned value' : flag(spi, ' (behind plan)', ' (ahead of plan)')],
          ['Cost index, CPI (EV ÷ AC)', cpi === null ? 'Needs an actual cost' : flag(cpi, ' (over cost)', ' (under cost)')],
          ['Contingency the forecast would use', left],
          ['Forecast if the overrun was one-time (AC + budget − EV)', m(v.ac + Math.max(0, v.bac - v.ev))],
          ['Forecast total at this efficiency, EAC (budget ÷ CPI)', ok ? m(eac) : need]];
      }
    },
    pump_power_npsh: {
      inputs: [['q', 'Rated flow (m³/h)', 13.2, 0.1], ['pd', 'Required discharge pressure (kPa gauge)', 287, 1], ['z', 'Liquid surface above the pump (m)', 1, 0.1], ['fs', 'Suction friction (kPa)', 1, 0.1], ['pv', 'Vapour pressure at the warmest temperature (kPa absolute)', 5.6, 0.1], ['rho', 'Liquid density (kg/m³)', 1040, 10], ['eff', 'Pump efficiency (%)', 50, 1, 100], ['mm', 'Allowance on motor power (%)', 25, 1, 200]],
      calc: function (v) {
        var g = 9.81, hp = [0.5, 0.75, 1, 1.5, 2, 3, 5, 7.5, 10, 15, 20, 25, 30, 40, 50, 60, 75, 100, 125, 150, 200];
        var dp = v.pd - (v.rho * g * v.z / 1000 - v.fs), needs = dp > 0, hyd = needs ? v.q / 3600 * dp : 0;
        var head = v.rho > 0 ? fmt(dp * 1000 / (v.rho * g), 1) + ' m' : 'Enter a density';
        var np = v.rho > 0 ? (101.3 - v.pv - v.fs) * 1000 / (v.rho * g) + v.z : 0;
        var npt = v.rho > 0 ? fmt(np, 1) + ' m' + (np <= 0 ? ' (liquid would boil)' : '') : 'Enter a density';
        var sh = v.eff > 0 ? hyd / (v.eff / 100) : -1, mk = sh * (1 + v.mm / 100), motor = 'Above 200 hp: ask the vendor', i;
        if (!needs) motor = 'No pump head needed';
        else if (v.q <= 0) motor = 'Enter a flow';
        else if (sh < 0) motor = 'Enter an efficiency';
        else for (i = 0; i < hp.length; i++) if (hp[i] * 0.7457 >= mk) { motor = fmt(hp[i], hp[i] === 0.75 ? 2 : (hp[i] % 1 ? 1 : 0)) + ' hp (' + fmt(hp[i] * 0.7457, 1) + ' kW)'; break; }
        return [['Pressure the pump must add', fmt(dp, 0) + ' kPa'], ['Head', head], ['NPSH available', npt], ['Hydraulic power', fmt(hyd, 2) + ' kW'], ['Shaft power', sh < 0 ? 'Enter an efficiency' : fmt(sh, 2) + ' kW'], ['Smallest motor rating', sh < 0 ? 'Enter an efficiency' : fmt(mk, 2) + ' kW'], ['Next standard motor', motor]];
      }
    },
    pick_travel_saving: {
      inputs: [['orders', 'Orders picked per day', 160, 1], ['lines', 'Lines per order', 4, 0.1], ['now', 'Walk per order today (m)', 180, 1], ['after', 'Walk per order after the change (m)', 120, 1], ['speed', 'Walking speed with a cart (m/s)', 1, 0.1], ['other', 'Other time per order: set-up, finding, taking (s)', 175, 1], ['rate', 'Loaded labour cost (CA$ per hour)', 36, 1], ['cost', 'One-time cost of the change (CA$)', 18000, 100]],
      calc: function (v) {
        var ok = v.speed > 0, w1 = ok ? v.now / v.speed : 0, w2 = ok ? v.after / v.speed : 0, t1 = w1 + v.other, t2 = w2 + v.other;
        var h1 = v.orders * t1 / 3600, h2 = v.orders * t2 / 3600, freed = (h1 - h2) * 250, save = freed * v.rate, L = v.orders * v.lines, pay;
        if (!ok) pay = 'Enter a walking speed above 0';
        else if (save <= 0) pay = 'No payback: no saving with these numbers';
        else if (v.cost <= 0) pay = 'Immediately';
        else { var mo = v.cost / save * 12; pay = mo < 24 ? fmt(mo, 1) + ' months' : (mo <= 1200 ? fmt(mo / 12, 1) + ' years' : 'More than 100 years'); }
        return [['Walking share of picking time today', ok && t1 > 0 ? pct(w1 / t1) : 'n/a'], ['Picker-hours per day today', ok ? fmt(h1, 1) : 'n/a'], ['Picker-hours per day after the change', ok ? fmt(h2, 1) : 'n/a'], ['Lines per picker-hour, today → after', ok && h1 > 0 && h2 > 0 ? fmt(L / h1, 1) + ' → ' + fmt(L / h2, 1) : 'n/a'], ['Hours freed per year', ok ? fmt(freed, 0) : 'n/a'], ['Value of those hours per year', ok ? money(save) : 'n/a'], ['Payback', pay]];
      }
    },
    ai_task_value: {
      inputs: [['n', 'Times the task is done per month', 44, 1], ['old', 'Minutes per task, old way', 40, 1], ['draft', 'Minutes to prompt and draft with AI', 8, 1], ['review', 'Minutes to check and correct', 10, 1], ['rework', 'Drafts that need extra rework (%)', 10, 1, 100], ['rmin', 'Minutes per rework', 30, 1], ['rate', 'Loaded labour cost (CA$ per hour)', 48, 1], ['cost', 'Tool cost for this task (CA$ per month)', 60, 5]],
      calc: function (v) {
        var rw = Math.min(100, v.rework) / 100 * v.rmin, withAI = v.draft + v.review + rw, save = v.old - withAI;
        var hours = save * v.n / 60, value = hours * v.rate, net = (value - v.cost) * 12;
        var toolMin = v.n > 0 && v.rate > 0 ? v.cost / v.rate * 60 / v.n : 0, be = v.old - v.draft - rw - toolMin;
        return [['Saving if you count drafting only', fmt(v.old - v.draft, 1) + ' min per task'], ['Total time with AI, including checking and rework', fmt(withAI, 1) + ' min per task'], ['Net time saved', fmt(save, 1) + ' min per task'], ['Net hours saved per month', fmt(hours, 1)], ['Value of that time per month', money(value)], ['Longest check that still breaks even', v.n > 0 && v.rate > 0 ? (be > 0 ? fmt(be, 1) + ' min per task' : 'None: it loses even with no check') : 'Enter tasks and labour cost'], ['Net value per year, after tool cost', money(net)]];
      }
    },
    maint_value: {
      inputs: [['hours', 'Scheduled hours per year', 4000, 10], ['fails', 'Breakdowns per year', 40, 1], ['mttr', 'Active repair time per breakdown (hours)', 2, 0.1], ['wait', 'Waiting time per breakdown (hours)', 3, 0.1], ['dcost', 'Cost of one hour of downtime (CA$)', 600, 10], ['cut', 'Expected reduction in breakdowns (%)', 30, 1, 100], ['once', 'One-time cost of the program (CA$)', 18000, 500], ['yearly', 'Yearly cost of the program (CA$)', 12000, 500]],
      calc: function (v) {
        var per = v.mttr + v.wait, d0 = Math.min(v.hours, v.fails * per), f1 = v.fails * (1 - v.cut / 100), d1 = Math.min(v.hours, f1 * per);
        var up = v.hours - d0, mtbf = v.fails > 0 ? up / v.fails : 0, avail = v.hours > 0;
        var inh = !avail ? 'n/a' : v.fails > 0 ? (mtbf + v.mttr > 0 ? pct(mtbf / (mtbf + v.mttr)) : 'n/a') : (avail ? '100.0%' : 'n/a');
        var saved = (d0 - d1) * v.dcost, net = saved - v.yearly, pay;
        if (net <= 0) pay = 'Not reached: no yearly benefit left to repay the cost';
        else if (v.once <= 0) pay = 'Immediately';
        else pay = fmt(v.once / (net / 12), 1) + ' months';
        return [['MTBF now', !avail ? 'n/a' : v.fails > 0 ? fmt(mtbf, 0) + ' hours' : 'No breakdowns entered'], ['Inherent availability now', inh], ['Operational availability, now → after', avail ? pct(up / v.hours) + ' → ' + pct((v.hours - d1) / v.hours) : 'n/a'], ['Downtime cost now', money(d0 * v.dcost) + ' a year (' + fmt(d0, 0) + ' hours)'], ['Downtime cost avoided', money(saved) + ' a year'], ['Net yearly benefit', money(net)], ['Payback', pay]];
      }
    },
    shift_staffing: {
      inputs: [['target', 'Target output for the shift (units)', 2400, 1], ['std', 'Labour standard (units per person per hour)', 50, 0.1], ['paid', 'Paid hours per person', 8, 0.25, 24], ['lost', 'Paid time not producing (minutes per person)', 60, 1], ['perf', 'Performance allowance (%)', 90, 1, 100], ['present', 'Trained people present', 7, 1], ['wage', 'Average hourly wage (CA$)', 28, 0.25]],
      calc: function (v) {
        var hrs = Math.max(0, v.paid - v.lost / 60), rate = v.std * v.perf / 100, per = hrs * rate;
        var people = Math.floor(v.present), need = per > 0 ? v.target / per : 0, out = people * per, gap = Math.max(0, v.target - out);
        var otH = rate > 0 ? gap / rate : 0, each = people > 0 ? otH / people : 0;
        var straight = Math.min(each, Math.max(0, 8 - v.paid)), dbl = Math.max(0, v.paid + each - Math.max(12, v.paid)), half = Math.max(0, each - straight - dbl);
        var cost = people * v.wage * (straight + 1.5 * half + 2 * dbl), can = per > 0 && people > 0, tooLong = v.paid + each > 12;
        return [
          ['Productive hours per person', fmt(hrs, 2) + ' h'],
          ['Expected output per person', fmt(per, 0) + ' units'],
          ['People needed', per > 0 ? fmt(Math.max(0, Math.ceil(need - 1e-9)), 0) + ' (' + fmt(need, Math.abs(need - Math.ceil(need)) > 0.94 ? 2 : 1) + ' before rounding up)' : 'Enter a standard and productive time'],
          ['Expected output, people present', fmt(out, 0) + ' units'],
          ['Gap to target', gap > 0 ? fmt(gap, 0) + (fmt(gap, 0) === '1' ? ' unit short' : ' units short') : 'No gap'],
          ['Extra pay to close the gap', gap > 0 ? (can ? 'CA' + money(cost) + ' in wages' : 'Cannot be calculated') : 'CA$0'],
          ['Extra time to close the gap', gap > 0 ? (can ? fmt(otH, 1) + ' labour-hours, about ' + (each < 2 ? fmt(each * 60, 0) + ' min' : fmt(each, 1) + ' h') + ' each' + (tooLong ? '. Over a 12-hour day: move people or work instead' : '') : 'Needs people, a standard and a pace above 0') : 'None needed']
        ];
      }
    },
    adoption_value: {
      inputs: [['benefit', 'Yearly benefit in the business case at full adoption (CA$)', 240000, 1000], ['years', 'Years to compare', 3, 1], ['lowlvl', 'Without a planned people side: adoption reached (%)', 60, 1, 100], ['lowramp', 'Without: months to reach that level', 9, 1], ['hilvl', 'With change management: adoption reached (%)', 90, 1, 100], ['hiramp', 'With: months to reach that level', 4, 1], ['cost', 'Cost of the change management effort, incl. internal time (CA$)', 30000, 500]],
      calc: function (v) {
        function got(T, L, R) { L = Math.min(100, L) / 100; var m = v.benefit / 12 * L; if (R <= 0) return m * T; return T <= R ? m * T * T / (2 * R) : m * (R / 2 + T - R); }
        var T = v.years * 12, full = v.benefit * v.years, lo = got(T, v.lowlvl, v.lowramp), hi = got(T, v.hilvl, v.hiramp), gain = hi - lo, pay = Infinity;
        if (v.cost <= 0) pay = 0; else for (var t = 0.25; t <= T; t += 0.25) if (got(t, v.hilvl, v.hiramp) - got(t, v.lowlvl, v.lowramp) >= v.cost) { pay = t; break; }
        return [['Benefit at full adoption over the period', money(full)], ['Realized without a planned people side', money(lo)], ['Realized with change management', money(hi)], ['Lost to slow or partial adoption (without)', money(full - lo)], ['Extra benefit from change management, net of its cost', money(gain - v.cost)], ['Change management pays back (after go-live)', pay === 0 ? 'Immediately' : (isFinite(pay) ? 'in ' + fmt(pay, 1) + ' months' : 'Beyond the period compared')]];
      }
    },
    automation_roi: {
      inputs: [['hours', 'Manual hours per week on this task', 20, 1], ['rate', 'Loaded hourly cost (CA$)', 45, 1], ['pct', 'Share of the work automated (%)', 60, 1], ['build', 'One-time build cost (CA$)', 12000, 100], ['run', 'Monthly running cost (CA$)', 150, 10]],
      calc: function (v) {
        var saved = v.hours * 52 * v.pct / 100, gross = saved * v.rate, net = gross - v.run * 12;
        var payback = net > 0 ? v.build / (net / 12) : Infinity, roi3 = v.build > 0 ? ((net * 3 - v.build) / v.build) * 100 : 0;
        return [['Hours freed per year', fmt(saved, 0)], ['Annual net savings', money(net)], ['Payback period', isFinite(payback) ? fmt(payback, 1) + ' months' : 'Not reached'], ['3-year ROI', fmt(roi3, 0) + '%']];
      }
    },
    oee: {
      inputs: [['planned', 'Planned production time (minutes)', 480, 1], ['down', 'Unplanned downtime (minutes)', 45, 1], ['cycle', 'Ideal cycle time (seconds per unit)', 30, 0.1], ['total', 'Total units produced', 750, 1], ['good', 'Good units (first pass)', 720, 1]],
      calc: function (v) {
        var run = Math.max(0, v.planned - v.down), A = v.planned ? run / v.planned : 0;
        var P = run ? Math.min(1, (v.cycle * v.total / 60) / run) : 0, Q = v.total ? Math.min(1, v.good / v.total) : 0, O = A * P * Q;
        return [['Availability', pct(A)], ['Performance', pct(P)], ['Quality', pct(Q)], ['OEE', pct(O)]];
      }
    },
    evm: {
      inputs: [['bac', 'Budget at completion (CA$)', 120000, 100], ['planned', 'Planned % complete to date', 50, 1], ['actual', 'Actual % complete to date', 40, 1], ['ac', 'Actual cost to date (CA$)', 65000, 100]],
      calc: function (v) {
        var PV = v.bac * v.planned / 100, EV = v.bac * v.actual / 100, CV = EV - v.ac, SV = EV - PV;
        var CPI = v.ac ? EV / v.ac : 0, SPI = PV ? EV / PV : 0, EAC = CPI ? v.bac / CPI : 0;
        return [['Planned value (PV)', money(PV)], ['Earned value (EV)', money(EV)], ['Cost variance (CV)', money(CV)], ['Schedule variance (SV)', money(SV)], ['CPI', fmt(CPI, 2) + (CPI && CPI < 1 ? ' (over budget)' : ' (on/under budget)')], ['SPI', fmt(SPI, 2) + (SPI && SPI < 1 ? ' (behind schedule)' : ' (on/ahead of schedule)')], ['Estimate at completion', money(EAC)]];
      }
    },
    llm_cost: {
      inputs: [['req', 'Requests per working day', 500, 1], ['tin', 'Input tokens per request (prompt + context)', 1500, 10], ['tout', 'Output tokens per request', 400, 10], ['pin', 'Price per million input tokens ($, check your provider)', 3, 0.01], ['pout', 'Price per million output tokens ($, check your provider)', 15, 0.01], ['days', 'Working days per month', 21, 1]],
      calc: function (v) {
        var reqs = v.req * v.days, tin = reqs * v.tin, tout = reqs * v.tout;
        var cost = tin / 1e6 * v.pin + tout / 1e6 * v.pout, per = reqs ? cost / reqs : 0;
        return [['Requests per month', fmt(reqs, 0)], ['Tokens per month', fmt((tin + tout) / 1e6, 1) + ' million'], ['Cost per request', '$' + fmt(per, 4)], ['Estimated monthly cost', cost < 1000 ? '$' + fmt(cost, 2) : money(cost)]];
      }
    },
    sigma: {
      inputs: [['units', 'Units (or transactions) checked', 2000, 1], ['opps', 'Defect opportunities per unit', 4, 1], ['defects', 'Defects found', 46, 1]],
      calc: function (v) {
        var opp = v.units * v.opps, dpmo = opp ? v.defects / opp * 1e6 : 0, dpu = v.units ? v.defects / v.units : 0;
        var y = Math.max(0, 1 - dpmo / 1e6), sig = y >= 1 ? 6 : (y <= 0 ? 0 : Math.min(6, Math.max(0, invNorm(y) + 1.5)));
        return [['Defects per unit (DPU)', fmt(dpu, 3)], ['Yield per opportunity', fmt(y * 100, 2) + '%'], ['DPMO', fmt(dpmo, 0)], ['Process sigma (with 1.5 shift)', fmt(sig, 2)]];
      }
    },
    safety_stock: {
      inputs: [['d', 'Average daily demand (units)', 40, 1], ['sd', 'Standard deviation of daily demand (units)', 12, 0.1], ['lt', 'Supplier lead time (working days)', 10, 1], ['sl', 'Target cycle service level (%)', 95, 0.1], ['days', 'Working days per year', 250, 1], ['s', 'Cost to place one order (CA$)', 60, 1], ['c', 'Unit cost (CA$)', 18, 0.01], ['h', 'Annual holding cost (% of unit cost)', 25, 1]],
      calc: function (v) {
        var p = Math.min(0.9999, Math.max(0.5, v.sl / 100)), z = invNorm(p), ss = z * v.sd * Math.sqrt(v.lt), rop = v.d * v.lt + ss;
        var D = v.d * v.days, H = v.c * v.h / 100, eoq = H > 0 ? Math.sqrt(2 * D * v.s / H) : 0, avg = (eoq / 2 + ss) * v.c;
        return [['Service factor (z)', fmt(z, 3)], ['Safety stock', fmt(Math.ceil(ss), 0) + ' units'], ['Reorder point', fmt(Math.ceil(rop), 0) + ' units'], ['Economic order quantity', fmt(Math.round(eoq), 0) + ' units'], ['Average inventory value', money(avg)]];
      }
    },
    oee_value: {
      inputs: [['now', 'Current OEE (%)', 55, 0.1], ['target', 'Target OEE (%)', 65, 0.1], ['hours', 'Planned production hours per year', 4000, 1], ['rate', 'Ideal rate (units per hour)', 120, 1], ['margin', 'Contribution margin per extra unit sold (CA$)', 2.5, 0.01], ['cost', 'One-time improvement cost (CA$)', 40000, 100]],
      calc: function (v) {
        var gain = Math.max(0, v.target - v.now) / 100, units = gain * v.hours * v.rate, value = units * v.margin;
        var hrs = v.target > 0 ? v.hours * (1 - v.now / v.target) : 0, pay = value > 0 ? v.cost / (value / 12) : Infinity;
        return [['Extra good units per year', fmt(units, 0)], ['Equivalent hours of capacity freed', fmt(hrs, 0)], ['Annual value if the extra units sell', money(value)], ['Payback period', isFinite(pay) ? fmt(pay, 1) + ' months' : 'Not reached']];
      }
    },
    estimate_range: {
      inputs: [['base', 'Base cost estimate (CA$)', 5000000, 1000], ['cls', 'Estimate class (5 = concept, 3 = FEED, 1 = check estimate)', 3, 1], ['cont', 'Contingency carried (% of base)', 15, 0.5]],
      calc: function (v) {
        var R = { 5: [-35, 65], 4: [-22.5, 35], 3: [-15, 20], 2: [-10, 12.5], 1: [-6.5, 9] }, k = Math.min(5, Math.max(1, Math.round(v.cls))), r = R[k];
        var tot = v.base * (1 + v.cont / 100);
        return [['Class used', 'Class ' + k], ['Typical accuracy range', fmt(r[0], 1) + '% to +' + fmt(r[1], 1) + '%'], ['Base estimate + contingency', money(tot)], ['Plausible low', money(v.base * (1 + r[0] / 100))], ['Plausible high', money(v.base * (1 + r[1] / 100))]];
      }
    },
    cyber_downtime: {
      inputs: [['rev', 'Annual revenue (CA$)', 5000000, 1000], ['days', 'Working days per year', 250, 1], ['down', 'Days systems are down', 7, 1], ['lost', 'Share of daily sales lost while down (%)', 60, 1], ['gm', 'Gross margin (%)', 35, 1], ['staff', 'Staff unable to work', 12, 1], ['day', 'Loaded cost per staff day (CA$)', 350, 1], ['rec', 'Response and recovery costs (CA$)', 40000, 100]],
      calc: function (v) {
        var margin = v.days > 0 ? v.rev / v.days * v.down * v.lost / 100 * v.gm / 100 : 0, idle = v.staff * v.day * v.down, tot = margin + idle + v.rec;
        return [['Lost gross margin', money(margin)], ['Cost of staff unable to work', money(idle)], ['Response and recovery', money(v.rec)], ['Total estimated cost', money(tot)], ['Cost per day of downtime', money(v.down > 0 ? tot / v.down : 0)]];
      }
    },
    fraud_controls: {
      inputs: [['chg', 'Bank-detail change requests per year', 24, 1], ['big', 'Payments per year above your approval threshold', 150, 1], ['cbm', 'Minutes per call-back, including the note', 15, 1], ['apm', 'Minutes per second approval', 3, 1], ['rate', 'Loaded staff cost per hour (CA$)', 55, 1], ['inv', 'Typical large invoice you pay (CA$)', 48600, 100]],
      calc: function (v) {
        var cb = v.chg * v.cbm / 60 * v.rate, ap = v.big * v.apm / 60 * v.rate, tot = cb + ap;
        return [['Yearly cost of call-backs', money(cb)], ['Yearly cost of second approvals', money(ap)], ['Total yearly cost of the controls', money(tot)], ['One fraudulent payment of a typical large invoice', money(v.inv)], ['Years of controls paid for by avoiding one loss', tot > 0 ? (v.inv / tot).toFixed(1) : 'n/a']];
      }
    },
    break_even: {
      inputs: [['fixed', 'Fixed costs per month (CA$)', 40000, 100], ['price', 'Average selling price per unit (CA$)', 120, 0.01], ['var', 'Variable cost per unit (CA$)', 72, 0.01], ['target', 'Target profit per month (CA$)', 10000, 100]],
      calc: function (v) {
        var cm = v.price - v.var, ratio = v.price > 0 ? cm / v.price : 0;
        if (cm <= 0) return [['Contribution margin per unit', money(cm)], ['Break-even', 'Not possible: price must exceed variable cost']];
        var be = Math.ceil(v.fixed / cm), tu = Math.ceil((v.fixed + v.target) / cm);
        return [['Contribution margin per unit', money(cm)], ['Contribution margin ratio', fmt(ratio * 100, 1) + '%'], ['Break-even sales per month', fmt(be, 0) + ' units'], ['Break-even revenue per month', money(be * v.price)], ['Units for target profit', fmt(tu, 0) + ' units']];
      }
    },
    capacity_gap: {
      inputs: [['demand', 'Planned demand for the family (units per month)', 15000, 1], ['rate', 'Ideal rate (units per hour)', 60, 1], ['eff', 'Expected OEE or efficiency (%)', 70, 1], ['hours', 'Production hours available per month', 320, 1]],
      calc: function (v) {
        var eff = v.rate * v.eff / 100, need = eff > 0 ? v.demand / eff : 0, util = v.hours > 0 ? need / v.hours * 100 : 0, gap = need - v.hours;
        return [['Hours needed', fmt(need, 0)], ['Load vs available hours', fmt(util, 0) + '%'], [gap > 0 ? 'Shortfall' : 'Spare capacity', fmt(Math.abs(gap), 0) + ' hours'], ['Maximum output with available hours', fmt(v.hours * eff, 0) + ' units']];
      }
    },
    tco: {
      inputs: [['users', 'Number of users', 25, 1], ['sub', 'Subscription per user per month (CA$)', 110, 1], ['impl', 'Implementation partner fees, one-time (CA$)', 60000, 500], ['internal', 'Internal staff time, one-time (CA$)', 25000, 500], ['annual', 'Other annual costs: add-ons, support, integrations (CA$)', 6000, 100], ['ai', 'AI add-ons and usage per year (CA$)', 4000, 100], ['years', 'Years to compare', 5, 1]],
      calc: function (v) {
        var subs = v.users * v.sub * 12, rec = subs + v.annual + v.ai, one = v.impl + v.internal, tot = one + rec * v.years;
        var per = v.users > 0 && v.years > 0 ? tot / (v.users * v.years * 12) : 0;
        return [['One-time costs', money(one)], ['Recurring cost per year', money(rec)], ['Year-1 cost', money(one + rec)], ['Total cost of ownership', money(tot)], ['Cost per user per month over the period', money(per)]];
      }
    },
    erp_weights: {
      inputs: [['fit', 'Weight: fit to must-have scenarios (%)', 35, 1, 100], ['use', 'Weight: usability (%)', 15, 1, 100], ['partner', 'Weight: partner and references (%)', 20, 1, 100], ['cost', 'Weight: five-year total cost (%)', 20, 1, 100], ['tech', 'Weight: technology, integration, security and AI (%)', 10, 1, 100]],
      calc: function (v) {
        // Cedar Ridge scores from content/courses/src/erp_selection.py (lessons 9 and 19): change both together.
        var S = { A: [4, 4, 4, 3, 4], B: [5, 3, 3, 4, 3], C: [3, 4, 3, 5, 3] }, w = [v.fit, v.use, v.partner, v.cost, v.tech], t = w.reduce(function (a, b) { return a + b; }, 0);
        if (t <= 0) return [['Weights entered', '0%'], ['Result', 'Enter at least one weight']];
        var r = {}; Object.keys(S).forEach(function (k) { r[k] = S[k].reduce(function (a, x, i) { return a + x * w[i] / t; }, 0); });
        var top = Object.keys(r).sort(function (a, b) { return r[b] - r[a]; }), lead = Math.abs(r[top[0]] - r[top[1]]) < 0.005 ? 'Tie: ' + top[0] + ' and ' + top[1] : 'System ' + top[0] + ' by ' + fmt(r[top[0]] - r[top[1]], 2);
        return [['Your weights add up to', fmt(t, 0) + '%'], ['System A', fmt(r.A, 2)], ['System B', fmt(r.B, 2)], ['System C', fmt(r.C, 2)], ['Leader', lead]];
      }
    },
    ai_automation_payback: {
      inputs: [['hours', 'Hours per week the task takes today', 12, 0.5], ['pct', 'Share of that work the AI or flow handles (%)', 70, 1, 100], ['review', 'Hours per week people spend checking the output', 2, 0.5], ['rate', 'Loaded hourly cost (CA$)', 38, 1], ['weeks', 'Working weeks per year', 48, 1, 52], ['build', 'One-time setup cost (CA$)', 6000, 100], ['run', 'Monthly cost: licences, usage credits, connectors (CA$)', 250, 10]],
      calc: function (v) {
        var gross = v.hours * v.pct / 100, net = gross - v.review, hrs = net * v.weeks, value = hrs * v.rate, yearly = value - v.run * 12;
        var pay = yearly > 0 ? v.build / (yearly / 12) : Infinity;
        return [['Hours handled per week', fmt(gross, 1)], ['Net hours freed per week after checking', fmt(net, 1)], ['Net hours freed per year', fmt(hrs, 0)], ['Net yearly saving after running costs', money(yearly)], ['Three-year net benefit after setup', money(yearly * 3 - v.build)], ['Payback', v.build <= 0 && yearly > 0 ? 'Immediately' : (isFinite(pay) ? fmt(pay, 1) + ' months' : 'Not reached')]];
      }
    },
    local_ai_cost: {
      inputs: [['users', 'Number of users', 15, 1], ['cloud', 'Cloud AI subscription per user per month (CA$)', 40, 1], ['hw', 'Local AI hardware, one-time (CA$)', 4000, 100], ['setup', 'Setup and tuning hours', 40, 1], ['rate', 'Hourly cost of setup work (CA$)', 90, 1], ['run', 'Power, upkeep and support per month (CA$)', 150, 10], ['years', 'Years to compare', 3, 1]],
      calc: function (v) {
        var months = v.years * 12, cloudTot = v.users * v.cloud * months, one = v.hw + v.setup * v.rate, localTot = one + v.run * months;
        var monthlySave = v.users * v.cloud - v.run, be = monthlySave > 0 ? one / monthlySave : Infinity;
        return [['Cloud subscriptions over the period', money(cloudTot)], ['Local set-up (hardware + setup work)', money(one)], ['Local total over the period', money(localTot)], ['Difference (cloud − local)', money(cloudTot - localTot)], ['Months for local to break even', isFinite(be) ? fmt(be, 1) + ' months' : 'Not reached']];
      }
    },
    search_waste: {
      inputs: [['people', 'Number of people', 12, 1], ['mins', 'Minutes per person per day searching or walking for items', 20, 1], ['days', 'Working days per year', 230, 1], ['rate', 'Loaded hourly cost (CA$)', 40, 1]],
      calc: function (v) {
        var hrs = v.people * v.mins * v.days / 60, cost = hrs * v.rate;
        return [['Hours lost per year', fmt(hrs, 0)], ['Cost per year', money(cost)], ['Equivalent full-time staff', fmt(hrs / (7.5 * v.days || 1), 2)], ['Saving if cut by half', money(cost / 2)]];
      }
    }
  };
  // Inverse standard normal CDF (Acklam's approximation), used by the sigma and safety-stock calculators.
  function invNorm(p) {
    var a = [-39.69683028665376, 220.9460984245205, -275.9285104469687, 138.357751867269, -30.66479806614716, 2.506628277459239],
      b = [-54.47609879822406, 161.5858368580409, -155.6989798598866, 66.80131188771972, -13.28068155288572],
      c = [-0.007784894002430293, -0.3223964580411365, -2.400758277161838, -2.549732539343734, 4.374664141464968, 2.938163982698783],
      d = [0.007784695709041462, 0.3224671290700398, 2.445134137142996, 3.754408661907416], q, r, pl = 0.02425;
    if (p <= 0) return -Infinity; if (p >= 1) return Infinity;
    if (p < pl) { q = Math.sqrt(-2 * Math.log(p)); return (((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1); }
    if (p > 1 - pl) { q = Math.sqrt(-2 * Math.log(1 - p)); return -(((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1); }
    q = p - 0.5; r = q * q;
    return (((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5]) * q / (((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1);
  }
  function fmt(n, d) { return (Math.round(n * Math.pow(10, d)) / Math.pow(10, d)).toLocaleString('en-CA', { minimumFractionDigits: d, maximumFractionDigits: d }); }
  function money(n) { return (n < 0 ? '-$' : '$') + fmt(Math.abs(n), 0); }
  function pct(x) { return fmt(x * 100, 1) + '%'; }

  function labCalc(L, host) {
    var C = CALCS[L.config.calc]; if (!C) return;
    var form = el('div', { class: 'lab-form calc-form' }), out = el('div', { class: 'lab-visual' });
    C.inputs.forEach(function (inp) {
      var id = L.id + '-' + inp[0];
      form.innerHTML += '<div class="field"><label for="' + id + '">' + esc(inp[1]) + '</label><input id="' + id + '" type="number" min="0"' + (inp[4] ? ' max="' + inp[4] + '"' : '') + ' step="' + inp[3] + '" value="' + inp[2] + '" data-k="' + inp[0] + '"></div>';
    });
    host.appendChild(form); host.appendChild(out);
    function render() {
      var v = {}; Array.prototype.forEach.call(form.querySelectorAll('input'), function (i) { var mx = parseFloat(i.getAttribute('max')); v[i.getAttribute('data-k')] = Math.max(0, Math.min(isNaN(mx) ? Infinity : mx, parseFloat(i.value) || 0)); });
      // strict calculators: an empty field or impossible input gives a message, never a result
      var msg = C.strict && Array.prototype.some.call(form.querySelectorAll('input'), function (i) { return i.value.trim() === ''; }) ? 'Fill in every field to see a result' : (C.strict && Array.prototype.some.call(form.querySelectorAll('input'), function (i) { var x = parseFloat(i.value), hi = parseFloat(i.getAttribute('max')); return isNaN(x) || x < 0 || x > hi; }) ? 'Enter a number from 0 to 100 for each percentage, and no negative numbers' : '') || (C.check ? C.check(v) : '');
      if (msg) { out.innerHTML = '<p class="lab-note" role="status">' + esc(msg) + '.</p>'; return; }
      var res = C.calc(v);
      out.innerHTML = '<div class="metric-grid">' + res.map(function (r, i) { return '<div class="metric' + (i === res.length - 1 ? ' metric-key' : '') + '"><span>' + esc(r[0]) + '</span><strong>' + esc(r[1]) + '</strong></div>'; }).join('') + '</div>' +
        (L.config.note ? '<p class="lab-note">' + esc(L.config.note) + '</p>' : '');
    }
    form.addEventListener('input', function () { render(); markLab(L.id); });
    render();
  }

  /* ---------- final exam ---------- */
  var examBuilt = false;
  function shuffle(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function initExam(view) {
    var host = view.querySelector('[data-exam-host]'); if (!host) return;
    if (!examUnlocked()) { examBuilt = false; renderLocked(host); return; }
    if (examBuilt) return; examBuilt = true; buildExam(host);
  }
  // Shown in place of the exam (also for direct links, bookmarks and #certificate) until every lesson is complete.
  function renderLocked(host) {
    var miss = missingLessons(), n = TOTAL - miss.length, pct = Math.round(100 * n / TOTAL), first = miss[0];
    var list = miss.map(function (k) { return '<li><a href="#step-' + k + '">' + k + '. ' + esc(lessonTitle(k)) + '</a></li>'; }).join('');
    host.innerHTML = '<div class="exam-locked" role="status"><div class="exam-locked-head"><span class="exam-lock-ico" aria-hidden="true"></span>' +
      '<div><h3>The final exam unlocks after you finish every lesson</h3><p>' + n + ' of ' + TOTAL + ' lessons complete. ' +
      (miss.length === 1 ? 'One lesson to go.' : miss.length + ' lessons to go.') + ' Mark each lesson complete with its <em>Complete and continue</em> button. Labs are optional.</p></div></div>' +
      '<div class="exam-bar" aria-hidden="true"><span style="width:' + pct + '%"></span></div>' +
      '<h4>Lessons still to complete</h4><ul class="exam-locked-list">' + list + '</ul>' +
      '<div class="btn-row"><a class="btn" href="#step-' + first + '">Continue: lesson ' + first + '</a><a class="btn btn-ghost" href="#overview">Course overview</a></div></div>';
  }
  // One question at a time (V4.88). Next is enabled once an answer is picked; Back lets learners change answers.
  // Right/wrong and explanations are shown only after Submit, as a full review. An unfinished attempt is saved.
  // Question bank: with DATA.exam_draw, each attempt draws the same number of questions from every module (field m),
  // taking questions that were not in the learner's earlier attempts first.
  function pickExam() {
    var all = shuffle(DATA.exam.map(function (_, i) { return i; })), draw = DATA.exam_draw;
    if (!draw || draw >= all.length) return all;
    var seen = state.exam.seen || [], groups = {}, keys, out = [], g = 0;
    all.sort(function (a, b) { return seen.lastIndexOf(a) - seen.lastIndexOf(b); });
    all.forEach(function (i) { var k = DATA.exam[i].m || 1; (groups[k] = groups[k] || []).push(i); });
    keys = Object.keys(groups);
    while (out.length < draw) { var q = groups[keys[g % keys.length]]; if (q.length) out.push(q.shift()); g++; }
    state.exam.seen = seen.concat(out).slice(-DATA.exam.length);
    return shuffle(out);
  }
  function buildExam(host, fresh) {
    var N = DATA.exam_draw ? Math.min(DATA.exam_draw, DATA.exam.length) : DATA.exam.length, run = !fresh && state.exam.run;
    if (!run || !run.order || run.order.length !== N) run = { order: pickExam(), ans: {}, pos: 0 };
    state.exam.run = run; save();
    host.innerHTML = '<div class="exam-runner"><div class="exam-top"><span class="exam-count" aria-live="polite"></span><span class="exam-answered"></span></div>' +
      '<div class="exam-bar" aria-hidden="true"><span></span></div><div class="exam-card"></div>' +
      '<div class="exam-nav"><button type="button" class="btn btn-ghost" data-back>Back</button><button type="button" class="btn" data-next>Next</button></div></div>' +
      '<div class="exam-result" aria-live="polite"></div>';
    var runner = host.querySelector('.exam-runner'), card = host.querySelector('.exam-card'), back = host.querySelector('[data-back]'),
      next = host.querySelector('[data-next]'), result = host.querySelector('.exam-result');
    function answered() { return Object.keys(run.ans).length; }
    function render(focus) {
      var n = run.pos, qi = run.order[n], q = DATA.exam[qi], h = '<div class="exam-q" role="group" aria-labelledby="exq-' + qi + '"><p class="exam-qtext" id="exq-' + qi + '"><b>' + (n + 1) + '.</b> ' + esc(q.q) + '</p>';
      q.opts.forEach(function (o, k) {
        var id = 'ex-' + qi + '-' + k;
        h += '<label for="' + id + '"><input type="radio" name="ex-' + qi + '" id="' + id + '" value="' + k + '"' + (run.ans[qi] === k ? ' checked' : '') + '> ' + esc(o) + '</label>';
      });
      card.innerHTML = h + '</div>';
      host.querySelector('.exam-count').textContent = 'Question ' + (n + 1) + ' of ' + N;
      host.querySelector('.exam-answered').textContent = answered() + ' of ' + N + ' answered';
      host.querySelector('.exam-bar span').style.width = Math.round(100 * answered() / N) + '%';
      back.disabled = n === 0;
      next.textContent = n === N - 1 ? 'Submit exam' : 'Next';
      next.disabled = run.ans[qi] === undefined;
      Array.prototype.forEach.call(card.querySelectorAll('input'), function (inp) {
        inp.addEventListener('change', function () {
          run.ans[qi] = +inp.value; save(); next.disabled = false;
          host.querySelector('.exam-answered').textContent = answered() + ' of ' + N + ' answered';
          host.querySelector('.exam-bar span').style.width = Math.round(100 * answered() / N) + '%';
        });
      });
      if (focus) { card.querySelector('.exam-qtext').setAttribute('tabindex', '-1'); card.querySelector('.exam-qtext').focus({ preventScroll: true });
        var top = runner.getBoundingClientRect().top + window.pageYOffset - 120; if (window.pageYOffset > top) window.scrollTo(0, top); }
    }
    back.addEventListener('click', function () { if (run.pos > 0) { run.pos--; save(); render(true); } });
    next.addEventListener('click', function () {
      if (run.ans[run.order[run.pos]] === undefined) return;
      if (run.pos < N - 1) { run.pos++; save(); render(true); } else submit();
    });
    function submit() {
      var right = 0, rev = '';
      run.order.forEach(function (qi, n) {
        var q = DATA.exam[qi], p = run.ans[qi], ok = p === q.a; if (ok) right++;
        rev += '<div class="exam-q ' + (ok ? 'is-right' : 'is-wrong') + '"><p class="exam-qtext"><b>' + (n + 1) + '.</b> ' + esc(q.q) + '</p>' +
          '<p class="exam-mark">' + (ok ? '✓ Correct' : '✗ Incorrect') + '</p><p class="exam-yours">Your answer: ' + esc(q.opts[p]) + '</p>' +
          (ok ? '' : '<p class="exam-why"><strong>Correct answer: ' + esc(q.opts[q.a]) + '.</strong> ' + esc(q.why) + '</p>') + '</div>';
      });
      var score = right / N, passed = score >= PASS;
      state.exam.best = Math.max(state.exam.best || 0, right); if (passed) { state.exam.passed = true; state.exam.date = state.exam.date || new Date().toISOString().slice(0, 10); }
      delete state.exam.run; save(); refreshProgress();
      runner.hidden = true;
      result.innerHTML = '<div class="exam-score ' + (passed ? 'pass' : 'fail') + '"><strong>' + right + ' / ' + N + ' (' + Math.round(score * 100) + '%)</strong><span>' +
        (passed ? 'You passed. Well done!' : 'The pass mark is ' + Math.round(PASS * 100) + '%. Review the explanations below, then try again.') + '</span>' +
        '<div class="btn-row">' + (passed ? '<a class="btn" href="#certificate">Get your certificate</a>' : '') + '<button type="button" class="btn btn-ghost" data-retake>Retake the exam</button></div></div>' +
        '<h3 class="exam-review-h">Review your answers</h3><div class="exam-review">' + rev + '</div>';
      result.querySelector('[data-retake]').addEventListener('click', function () { buildExam(host, true); window.scrollTo(0, host.getBoundingClientRect().top + window.pageYOffset - 120); });
      window.scrollTo(0, result.getBoundingClientRect().top + window.pageYOffset - 120);
    }
    render(false);
  }

  /* ---------- certificate (V5.126: emailed PDF) ----------
     The learner enters the name for the certificate and an email address. The page builds the certificate
     as a PDF (jsPDF), sends it through the chmltech-report worker (report_kind=certificate), which emails it
     and keeps a record for the verify page. V5.129: the email is the only copy (no Download PDF or Print
     buttons, and the on-screen certificate is a preview that does not print), so every certificate goes to a
     working address; if sending fails the learner is asked to try again. */
  var REPORT_EP = 'https://chmltech-report.quakfoo-lee.workers.dev/';
  var TS_KEY = '0x4AAAAAAGKoiNXbfnTG_CId';
  var SITE = 'https://www.chmltech.com';
  function loadScript(src, test) {
    if (test()) return Promise.resolve();
    return new Promise(function (ok, no) { var sc = document.createElement('script'); sc.src = src; sc.async = true; sc.onload = function () { test() ? ok() : no(); }; sc.onerror = no; document.head.appendChild(sc); });
  }
  function imgData(src, scale) {
    return new Promise(function (ok, no) {
      var im = new Image();
      im.onload = function () {
        var w = (im.naturalWidth || im.width || 240) * scale, h = (im.naturalHeight || im.height || 66) * scale;
        var c = document.createElement('canvas'); c.width = w; c.height = h;
        c.getContext('2d').drawImage(im, 0, 0, w, h);
        try { ok({ url: c.toDataURL('image/png'), w: w, h: h }); } catch (e) { no(e); }
      };
      im.onerror = no; im.src = src;
    });
  }
  // Names outside the PDF's built-in Latin font (for example Chinese, Arabic, Cyrillic) are drawn as an image.
  function nameImage(name) {
    var c = document.createElement('canvas'), x = c.getContext('2d'), f = '600 96px "Space Grotesk", "Noto Sans", "Segoe UI", sans-serif';
    x.font = f; var w = Math.ceil(x.measureText(name).width) + 20;
    c.width = w; c.height = 140; x = c.getContext('2d'); x.font = f; x.fillStyle = '#0B2A5A'; x.textBaseline = 'middle'; x.fillText(name, 10, 72);
    return { url: c.toDataURL('image/png'), w: w, h: 140 };
  }

  function initCert(view) {
    var form = view.querySelector('[data-cert-form]');
    var input = view.querySelector('[data-cert-name]'), nameEl = view.querySelector('[data-cert-out-name]'), dateEl = view.querySelector('[data-cert-date]');
    if (state.exam.name) input.value = state.exam.name;
    var idEl = view.querySelector('[data-cert-id]'), cert = view.querySelector('.certificate');
    var d = state.exam.date ? new Date(state.exam.date + 'T12:00:00') : new Date();
    var ymd = state.exam.date || d.toISOString().slice(0, 10);
    // Course code from the certificate's course title: initials of the main words (before any colon), e.g. LLMBL.
    // The report worker (content/worker/) recomputes the number with the same rules: keep the two in step.
    var titleEl = view.querySelector('.cert-course'), courseTitle = titleEl ? titleEl.textContent.trim() : DATA.id;
    var title = courseTitle.split(':')[0].replace(/\([^)]*\)/g, ' ');
    var code = title.split(/[\s-]+/).filter(function (w) { return w && !/^(for|and|the|of|via|your|a|an|to|in|&)$/i.test(w); })
      .map(function (w) { return w.charAt(0); }).join('').toUpperCase().slice(0, 5) || 'CRS';
    // Certificate number: CHM-<course initials>-<2-digit year>-<6-character check code from course + name + date>.
    function certId(name) {
      var s = DATA.id + '|' + name.toLowerCase().replace(/\s+/g, ' ') + '|' + ymd, h = 2166136261;
      for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; }
      return 'CHM-' + code + '-' + ymd.slice(2, 4) + '-' + ('000000' + h.toString(36).toUpperCase()).slice(-6);
    }
    var longDate = d.toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' });
    dateEl.textContent = longDate;

    // Printing: copy the certificate into a top-level holder so the print stylesheet can hide the rest of the
    // page entirely (one page, not several). Runs for the button and for Ctrl/Cmd+P.
    function preparePrint() {
      if (!cert || location.hash !== '#certificate') return;
      var holder = document.getElementById('cert-print');
      if (!holder) { holder = document.createElement('div'); holder.id = 'cert-print'; document.body.appendChild(holder); }
      holder.innerHTML = ''; holder.appendChild(cert.cloneNode(true));
      document.documentElement.classList.add('cert-printing');
    }
    if (!initCert.bound && !form) {
      window.addEventListener('beforeprint', preparePrint);
      window.addEventListener('afterprint', function () { document.documentElement.classList.remove('cert-printing'); });
      initCert.bound = true;
    }
    // Pages built before V5.126 have no form: keep the old name box + print behaviour.
    if (!form) {
      var printBtn = view.querySelector('[data-print]');
      if (printBtn) printBtn.onclick = function () { preparePrint(); window.print(); };
      input.oninput = function () { var n = input.value.trim(); nameEl.textContent = n || 'Your name'; state.exam.name = n; save(); if (idEl) idEl.textContent = n ? certId(n) : 'CHM-' + code + '-' + ymd.slice(2, 4) + '-······'; };
      input.oninput(); return;
    }

    var emailIn = view.querySelector('[data-cert-email]'), optIn = view.querySelector('[data-cert-optin]');
    var sendBtn = view.querySelector('[data-cert-send]');
    if (cert) cert.classList.add('cert-preview');
    var status = view.querySelector('[data-cert-status]'), share = view.querySelector('[data-cert-share]'), tsBox = view.querySelector('[data-cert-ts]');
    if (state.exam.certEmail && !emailIn.value) emailIn.value = state.exam.certEmail;
    var tsWidget = null;

    function issued() { var c = state.exam.cert; return c && c.name === input.value.trim() ? c : null; }
    function say(kind, msg) { status.className = 'form-status ' + kind; status.textContent = msg; }
    function setShare(id) {
      var vUrl = SITE + '/verify-certificate?id=' + encodeURIComponent(id);
      var li = 'https://www.linkedin.com/profile/add?' + new URLSearchParams({ startTask: 'CERTIFICATION_NAME', name: courseTitle, organizationName: 'Chmltech Ltd.',
        issueYear: ymd.slice(0, 4), issueMonth: String(Number(ymd.slice(5, 7))), certUrl: vUrl, certId: id }).toString();
      share.querySelector('[data-cert-li]').href = li;
      share.querySelector('[data-cert-verify]').href = vUrl;
    }
    function refresh() {
      var name = input.value.trim(), c = issued();
      nameEl.textContent = name || 'Your name'; state.exam.name = name; save();
      if (idEl) idEl.textContent = name ? certId(name) : 'CHM-' + code + '-' + ymd.slice(2, 4) + '-······';
      share.hidden = !(c && c.sent);
      if (c && c.sent) setShare(c.id);
      sendBtn.textContent = c && c.sent ? 'Email it again' : 'Email me my certificate';
      sendBtn.classList.toggle('btn-ghost', !!(c && c.sent));
    }
    input.oninput = function () { refresh(); if (status.className.indexOf('ok') > -1 && !issued()) status.className = 'form-status'; };
    refresh();
    if (issued() && issued().sent) say('ok', 'Your certificate was emailed to ' + (state.exam.certEmail || 'you') + '. Need another copy? Use Email it again.');

    function ensureTurnstile() {
      return loadScript('https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit', function () { return !!window.turnstile; }).then(function () {
        if (tsWidget === null) tsWidget = window.turnstile.render(tsBox, { sitekey: TS_KEY, size: 'flexible', theme: 'light' });
      });
    }
    // Load the human check once the learner starts filling in the form (or straight away if they come back to it).
    form.addEventListener('focusin', function once() { form.removeEventListener('focusin', once); ensureTurnstile().catch(function () {}); });

    function buildPdf(name, id) {
      return Promise.all([
        loadScript('../assets/js/vendor/jspdf.umd.min.js', function () { return !!window.jspdf; }),
        imgData('../assets/img/chmltech-logo.png', 2).catch(function () { return null; }),
        imgData('../assets/img/signature-quak-foo-lee.svg', 3).catch(function () { return null; })
      ]).then(function (r) {
        var logo = r[1], sig = r[2];
        var doc = new window.jspdf.jsPDF({ orientation: 'landscape', unit: 'mm', format: 'letter', compress: true });
        var W = 279.4, H = 215.9, cx = W / 2, NAVY = [11, 42, 90], GREEN = [141, 198, 63], BLUE = [11, 111, 164], MUTED = [90, 100, 117], LINE = [217, 213, 202];
        doc.setProperties({ title: 'Chmltech certificate of completion — ' + courseTitle, author: 'Chmltech Ltd.', subject: id, creator: 'chmltech.com' });
        // V5.128: US Letter page (most learners are in Canada and the US). Frame 16 mm from every edge, so it also
        // prints whole on A4 at actual size (A4 is 18 mm wider but only 6 mm shorter than Letter).
        doc.setDrawColor.apply(doc, NAVY); doc.setLineWidth(3.6); doc.rect(16, 16, W - 32, H - 32);
        doc.setDrawColor.apply(doc, GREEN); doc.setLineWidth(0.7); doc.rect(22, 22, W - 44, H - 44);
        if (logo) doc.addImage(logo.url, 'PNG', cx - 18, 28, 36, 36 * logo.h / logo.w, 'logo', 'FAST');
        function text(t, y, size, color, style, opts) { doc.setFont('helvetica', style || 'normal'); doc.setFontSize(size); doc.setTextColor.apply(doc, color); doc.text(t, cx, y, Object.assign({ align: 'center' }, opts || {})); }
        doc.setFont('helvetica', 'bold'); doc.setFontSize(10.5); doc.setTextColor.apply(doc, BLUE);
        var kick = 'CERTIFICATE OF COMPLETION', cs = 1.6, kw = doc.getTextWidth(kick) + cs * (kick.length - 1);
        doc.text(kick, cx - kw / 2, 64.5, { charSpace: cs });
        text('This certifies that', 73, 12.5, MUTED);
        if (/^[\x20-\x7E\xA0-\xFF]+$/.test(name)) {
          var size = 30; doc.setFont('helvetica', 'bold'); doc.setFontSize(size);
          while (doc.getTextWidth(name) > 190 && size > 18) { size -= 1; doc.setFontSize(size); }
          text(name, 89, size, NAVY, 'bold');
        } else {
          var ni = nameImage(name), nh = 12, nw = Math.min(190, nh * ni.w / ni.h); nh = nw * ni.h / ni.w;
          doc.addImage(ni.url, 'PNG', cx - nw / 2, 90 - nh * 0.8, nw, nh, 'name', 'FAST');
        }
        doc.setDrawColor.apply(doc, LINE); doc.setLineWidth(0.5); doc.line(cx - 80, 94, cx + 80, 94);
        text('has successfully completed the Chmltech course', 104, 12.5, MUTED);
        doc.setFont('helvetica', 'bold'); doc.setFontSize(17);
        var lines = doc.splitTextToSize(courseTitle, 205);
        text(lines, 115, 17, NAVY, 'bold', { lineHeightFactor: 1.25 });
        var after = 115 + (lines.length - 1) * 7.5;
        var meta = view.querySelector('.certificate .muted');
        if (meta) text(meta.textContent.trim(), after + 9, 10.5, MUTED);
        // foot: date | signature | certificate number
        var fy = 170, colX = [cx - 78, cx, cx + 78];
        doc.setDrawColor.apply(doc, NAVY); doc.setLineWidth(0.4); doc.line(cx - 38, fy, cx + 38, fy);
        if (sig) { var sh = 15, sw = Math.min(70, sh * sig.w / sig.h); doc.addImage(sig.url, 'PNG', cx - sw / 2, fy - sh + 1, sw, sh, 'sig', 'FAST'); }
        function col(x, a, b, c2) {
          doc.setFont('helvetica', 'bold'); doc.setFontSize(11.5); doc.setTextColor.apply(doc, NAVY); doc.text(a, x, fy + 5.5, { align: 'center' });
          doc.setFont('helvetica', 'normal'); doc.setFontSize(9); doc.setTextColor.apply(doc, MUTED);
          doc.text(b, x, fy + 10.5, { align: 'center' }); if (c2) doc.text(c2, x, fy + 15, { align: 'center' });
        }
        col(colX[0], longDate, 'Date completed');
        col(colX[1], 'Quak Foo Lee', 'CEO and President', 'Chmltech Ltd.');
        col(colX[2], id, 'Certificate no.', 'Verify: chmltech.com/verify-certificate');
        doc.link(colX[2] - 30, fy + 12, 60, 4.5, { url: SITE + '/verify-certificate?id=' + encodeURIComponent(id) });
        return doc;
      });
    }
    function fileName(id) { return 'Chmltech_Certificate_' + id + '.pdf'; }

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var fd0 = new FormData(form);
      if (fd0.get('botcheck')) return;
      var name = input.value.trim(), email = emailIn.value.trim(), miss = [];
      input.setAttribute('aria-invalid', name.length < 2 ? 'true' : 'false');
      emailIn.setAttribute('aria-invalid', emailIn.checkValidity() && email ? 'false' : 'true');
      if (name.length < 2) miss.push('enter your full name as it should appear');
      if (!email) miss.push('enter your email address'); else if (!emailIn.checkValidity()) miss.push('enter a valid email address');
      if (miss.length) { say('err', 'Please ' + miss.join(' and ') + '.'); (name.length < 2 ? input : emailIn).focus(); return; }

      var id = certId(name), label = sendBtn.textContent;
      state.exam.certEmail = email; save();
      sendBtn.disabled = true; sendBtn.textContent = 'Preparing your certificate…'; say('', '');
      ensureTurnstile().then(function () {
        var token = window.turnstile.getResponse(tsWidget);
        if (token) return token;
        // Wait for the human check to finish (it usually completes on its own within a few seconds).
        return new Promise(function (ok, no) {
          var t0 = Date.now(), iv = setInterval(function () {
            var tk = window.turnstile.getResponse(tsWidget);
            if (tk) { clearInterval(iv); ok(tk); } else if (Date.now() - t0 > 20000) { clearInterval(iv); no(new Error('human check')); }
          }, 400);
        });
      }).then(function (token) {
        return buildPdf(name, id).then(function (doc) {
          var fd = new FormData();
          fd.append('report_kind', 'certificate');
          fd.append('name', name); fd.append('email', email);
          fd.append('newsletter', optIn && optIn.checked ? 'yes' : 'no');
          fd.append('course_path', location.pathname); fd.append('course_id', DATA.id);
          fd.append('completed', ymd); fd.append('cert_id', id);
          fd.append('cf-turnstile-response', token);
          fd.append('report_pdf', doc.output('blob'), fileName(id));
          sendBtn.textContent = 'Sending…';
          return fetch(REPORT_EP, { method: 'POST', body: fd }).then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, j: j }; }); });
        });
      }).then(function (res) {
        if (!(res.ok && res.j.ok)) throw new Error((res.j && res.j.error) || 'send');
        state.exam.cert = { name: name, id: id, sent: true, at: new Date().toISOString() }; save();
        refresh();
        say('ok', 'Done. Your certificate is on its way to ' + email + ' from reports@mail.chmltech.com (check your junk folder if it is not there in a few minutes). If it does not arrive, use Email it again.');
        status.focus();
      }).catch(function (err) {
        // V5.129: no download fallback; the certificate is only issued by email.
        refresh();
        var m = String(err && err.message);
        say('err', (m === 'rate' ? 'Too many requests from this connection for now.' : m === 'human check' ? 'The human check did not complete.' : 'Sorry, we could not email your certificate just now.') +
          ' Please try again in a few minutes, or write to info@chmltech.com.');
        status.focus();
      }).then(function () {
        sendBtn.disabled = false; if (!issued() || !issued().sent) sendBtn.textContent = label;
        if (window.turnstile && tsWidget !== null) try { window.turnstile.reset(tsWidget); } catch (x) {}
      });
    });
  }

  // V5.97: lesson tables can scroll sideways on phones; make them keyboard-focusable regions
  Array.prototype.forEach.call(root.querySelectorAll('[data-view^="step-"] table'), function (t) {
    t.setAttribute('tabindex', '0');
  });
  refreshProgress();
  show(location.hash.slice(1) || 'overview');
  root.classList.add('ready');
})();
