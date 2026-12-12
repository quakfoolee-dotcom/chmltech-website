/* V5.147 APIs for small businesses: Figure 3 steps through its three layouts on its own (7 s each, with a
   progress bar); a click on a layout stays on it and the tour resumes after a minute without clicks.
   "Compare all" shows the three side by side. Readers who ask for reduced motion get no tour and no moving dots. */
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce) {
    document.querySelectorAll('.prose svg').forEach(function (s) { if (s.pauseAnimations) s.pauseAnimations(); });
  }
  document.querySelectorAll('[data-aa-wire]').forEach(function (f) {
    var tabs = [].slice.call(f.querySelectorAll('.aa-tab'));
    var panels = [].slice.call(f.querySelectorAll('.aa-panel'));
    var bar = f.querySelector('.aa-bar i');
    var keys = panels.map(function (p) { return p.dataset.k; });
    var STEP = 7000, IDLE = 60000, i = 0, t0 = 0, raf = 0, idle = 0, started = false;
    f.classList.add('aa-js');

    function show(k) {
      f.classList.toggle('aa-compare', k === 'all');
      panels.forEach(function (p) { p.classList.toggle('on', p.dataset.k === k); });
      tabs.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.k === k)); });
    }
    function frame(now) {
      if (!t0) t0 = now;
      var p = (now - t0) / STEP;
      if (p >= 1) { i = (i + 1) % keys.length; show(keys[i]); t0 = now; p = 0; }
      if (bar) bar.style.width = (p * 100).toFixed(1) + '%';
      raf = requestAnimationFrame(frame);
    }
    function tour() {
      if (reduce) return;
      f.classList.add('aa-touring'); t0 = 0; show(keys[i]); raf = requestAnimationFrame(frame);
    }
    function stop() {
      started = true; cancelAnimationFrame(raf); f.classList.remove('aa-touring'); clearTimeout(idle);
      idle = setTimeout(function () { var k = f.querySelector('.aa-tab[aria-pressed="true"]'); if (k && k.dataset.k !== 'all') i = keys.indexOf(k.dataset.k); else i = 0; tour(); }, IDLE);
    }
    tabs.forEach(function (b) {
      b.addEventListener('click', function () { stop(); show(b.dataset.k); });
    });
    show(keys[0]);
    if ('IntersectionObserver' in window && !reduce) {
      new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting && !started) { started = true; tour(); } });
      }, { threshold: 0.3 }).observe(f);
    } else { tour(); }
  });
})();
