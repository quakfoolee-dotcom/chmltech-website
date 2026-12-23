/* Part 4 task-fit scorecard. Same rules, points and wording as judge() in content/articles/phys/p4.py. */
(function () {
  "use strict";
  function judge(D, p) {
    var F = D.factors, H = 4, pts = F.map(function (f) { return f.pts[p[f.k]]; });
    var score = pts.reduce(function (a, b) { return a + b; }, 0), weak = pts.indexOf(Math.min.apply(null, pts));
    var zeros = F.filter(function (f, i) { return pts[i] === 0; }).map(function (f) { return f.n.toLowerCase(); });
    function out(w, v, why) { return { pts: pts, score: score, weak: w, v: v, why: why }; }
    if (pts[H] === 0) return out(H, "people", "There are too few hours here to keep any machine, or its owner, in practice. A better fixture may still help the person doing it.");
    if (p.vary === 0) return out(0, "auto", "The part and its place do not change, so there is nothing for a learned model to decide. Use a fixture, a tray or a programmed robot.");
    if (zeros.length) return out(weak, "people", "It scores zero on " + zeros.join(", ") + ", and one zero is enough to stop. " + F[weak].tip);
    if (score >= D.PASS) return out(weak, "ai", "The work varies within limits and nothing rules it out. Work on the weakest factor first. " + F[weak].tip);
    return out(weak, "people", "Nothing rules it out, but " + score + " points is short of " + D.PASS + ". " + F[weak].tip);
  }
  if (typeof module !== "undefined") { module.exports = judge; return; }
  var root = document.getElementById("ph4"); if (!root) return;
  var D = JSON.parse(document.getElementById("ph4-data").textContent), $ = function (i) { return document.getElementById("ph4-" + i); };
  var p = Object.assign({}, D.tasks[1]), task = 1;
  function draw() {
    var r = judge(D, p);
    root.querySelectorAll("[data-task]").forEach(function (b) { b.setAttribute("aria-pressed", String(+b.dataset.task === task)); });
    root.querySelectorAll("[data-f]").forEach(function (row, i) {
      row.classList.toggle("is-weak", i === r.weak); row.querySelector(".ph4-p").textContent = r.pts[i] + " of 2";
      row.querySelectorAll("[data-o]").forEach(function (b) { b.setAttribute("aria-pressed", String(+b.dataset.o === p[row.dataset.f])); });
    });
    root.querySelector(".ph4-res").dataset.v = r.v;
    $("verdict").textContent = D.verdict[r.v]; $("score").textContent = r.score + " of 12"; $("weak").textContent = D.factors[r.weak].n; $("why").textContent = r.why;
  }
  root.addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return;
    if (b.dataset.task) { task = +b.dataset.task; p = Object.assign({}, D.tasks[task]); }
    else { p[b.closest("[data-f]").dataset.f] = +b.dataset.o; task = -1; }
    draw();
  });
  draw();
})();
