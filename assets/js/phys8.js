/* Physical AI series, Part 8: pre-purchase checklist.
   The verdict is a gate, never a score: any critical item that is not Yes (blank included) holds it at "do not run". */
(function () {
  'use strict';
  var root = document.getElementById('ph8'); if (!root) return;
  var $ = function (id) { return document.getElementById(id); };
  var LABEL = { yes: 'Yes', no: 'Not yet', dk: "Don't know", '': 'Not answered' };
  var items = [].map.call(root.querySelectorAll('.ph8-item'), function (f, i) {
    return { n: i + 1, crit: f.dataset.crit !== '0', to: f.dataset.to, q: f.dataset.q, text: f.querySelector('.ph8-st').textContent, el: f };
  });
  function answer(it) { var c = it.el.querySelector('input:checked'); return c ? c.value : ''; }
  function plural(n, w) { return n + ' ' + w + (n === 1 ? '' : 's'); }
  function list(a) { var n = a.map(function (i) { return i.n; }); return n.length < 2 ? '' + n[0] : n.slice(0, -1).join(', ') + ' and ' + n[n.length - 1]; }
  function judge() {
    var open = items.filter(function (i) { return answer(i) !== 'yes'; });
    var stop = open.filter(function (i) { return i.crit; });
    if (stop.length) return { state: 'stop', open: open, title: 'Do not run it near people yet',
      why: plural(stop.length, 'critical item') + ' still open: ' + (stop.length > 1 ? 'numbers ' : 'number ') + list(stop) + '. Every critical item must be Yes; a blank or a "Don\'t know" counts as open.' };
    if (open.length) return { state: 'close', open: open, title: 'Critical items met. Close the rest before you sign',
      why: 'Still open: number' + (open.length > 1 ? 's ' : ' ') + list(open) + '. The qualified person decides whether the robot may run near people.' };
    return { state: 'ready', open: open, title: 'Ready for the qualified person\'s decision',
      why: 'All ' + items.length + ' items are Yes. This does not certify the robot as safe. Hand over the written evidence for each Yes, and repeat this list after any change.' };
  }
  function groups(r) {
    var asked = r.open;
    return [['Send to the vendor or integrator', 'vendor'], ['Settle these yourself', 'you']].map(function (g) {
      return { h: g[0], a: asked.filter(function (i) { return i.to === g[1]; }) };
    }).filter(function (g) { return g.a.length; });
  }
  function fill(box, r, tag) {
    box.textContent = '';
    groups(r).forEach(function (g) {
      var h = document.createElement(tag), u = document.createElement('ul'); h.textContent = g.h;
      g.a.forEach(function (i) { var l = document.createElement('li'); l.textContent = '(' + i.n + ') ' + i.q; u.appendChild(l); });
      box.appendChild(h); box.appendChild(u);
    });
  }
  function draw() {
    var r = judge(), started = items.some(function (i) { return answer(i); });
    $('ph8-result').dataset.state = r.state;
    if ($('ph8-verdict').textContent !== r.title) $('ph8-verdict').textContent = r.title;
    if (started) $('ph8-why').textContent = r.why; else $('ph8-why').textContent = first;
    if (started) fill($('ph8-qs'), r, 'p'); else $('ph8-qs').textContent = '';
    $('ph8-msg').textContent = '';
  }
  var first = $('ph8-why').textContent;
  root.addEventListener('change', draw);
  $('ph8-reset').addEventListener('click', function () { [].forEach.call(root.querySelectorAll('input:checked'), function (c) { c.checked = false; }); draw(); });
  $('ph8-copy').addEventListener('click', function () {
    var r = judge(), t = groups(r).map(function (g) { return g.h + '\n' + g.a.map(function (i) { return '- ' + i.q; }).join('\n'); }).join('\n\n');
    var msg = function (s) { $('ph8-msg').textContent = s; };
    if (!t) { msg('No open questions.'); return; }
    if (!navigator.clipboard) { msg('Copying is blocked here. Print the checklist instead.'); return; }
    navigator.clipboard.writeText(t).then(function () { msg('Copied.'); }, function () { msg('Copying is blocked here. Print the checklist instead.'); });
  });
  var sheet = document.createElement('div'); sheet.className = 'ph8 ph8-sheet'; document.body.appendChild(sheet);
  function add(p, tag, text, cls) { var e = document.createElement(tag); if (text) e.textContent = text; if (cls) e.className = cls; p.appendChild(e); return e; }
  $('ph8-print').addEventListener('click', function () {
    var r = judge(); sheet.textContent = '';
    add(sheet, 'h1', 'Pre-purchase checklist: a robot that learns');
    add(sheet, 'p', 'Robot: ______________________   Task: ______________________   Date: ______________');
    add(sheet, 'p', r.title, 'v'); add(sheet, 'p', r.why);
    var t = add(add(sheet, 'table'), 'tbody'), h = add(t, 'tr'); ['No.', 'Item', 'Critical', 'Answer'].forEach(function (x) { add(h, 'th', x); });
    items.forEach(function (i) { var w = add(t, 'tr'); add(w, 'td', '' + i.n); add(w, 'td', i.text); add(w, 'td', i.crit ? 'Critical' : ''); add(w, 'td', LABEL[answer(i)]); });
    var q = add(sheet, 'div'); fill(q, r, 'h2');
    add(sheet, 'p', 'General guidance only. A qualified person must do the risk assessment for your site. Source: chmltech.com');
    document.documentElement.classList.add('ph8-printing'); window.print();
  });
  window.addEventListener('afterprint', function () { document.documentElement.classList.remove('ph8-printing'); });
  draw(); window.addEventListener('pageshow', draw);
})();
