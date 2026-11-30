/* Cybersecurity series Part 4: the red-flag example email (V5.89 draft). The button reveals the answers and highlights
   each flagged phrase with its number. No libraries. */
(function () {
  var btn = document.getElementById('cy4-btn'); if (!btn) return;
  var ans = document.getElementById('cy4-ans'), box = btn.closest('.cy4');
  btn.addEventListener('click', function () {
    var on = ans.hidden; ans.hidden = !on; box.classList.toggle('show', on);
    btn.setAttribute('aria-expanded', on ? 'true' : 'false'); btn.textContent = on ? 'Hide the red flags' : 'Show the red flags';
  });
})();
