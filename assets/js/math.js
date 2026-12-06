/* Typesets LaTeX equations in articles with KaTeX: \[ ... \] for display equations and \( ... \) inline.
   V5.123: display equations wider than their column (phones) are scaled down to fit, to no less than 55% of their
   size; anything still wider keeps the sideways scroll. Re-fitted when the window is resized or rotated. */
(function () {
  'use strict';
  var MIN = 0.55;
  function fit() {
    var ds = document.querySelectorAll('.katex-display');
    for (var i = 0; i < ds.length; i++) {
      var d = ds[i], k = d.querySelector('.katex');
      if (!k) continue;
      k.style.fontSize = '';                                  // measure at the stylesheet size
      var avail = d.clientWidth, need = k.scrollWidth;
      if (avail > 0 && need > avail + 1) {
        var base = parseFloat(window.getComputedStyle(k).fontSize);
        var r = Math.max(MIN, (avail - 2) / need);
        k.style.fontSize = (base * r).toFixed(2) + 'px';
      }
    }
  }
  function go() {
    if (!window.renderMathInElement) return;
    var el = document.querySelector('article.prose') || document.body;
    window.renderMathInElement(el, { delimiters: [{ left: '\\[', right: '\\]', display: true }, { left: '\\(', right: '\\)', display: false }], throwOnError: false });
    fit();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);   // KaTeX fonts change widths once loaded
    var t;
    window.addEventListener('resize', function () { clearTimeout(t); t = setTimeout(fit, 150); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
})();
