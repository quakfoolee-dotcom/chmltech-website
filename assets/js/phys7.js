/* Physical AI Part 7: evidence tracker. All facts come from the JSON written by p7.py. */
(function () {
  var root = document.getElementById("ph7"), src = document.getElementById("ph7-data");
  if (!root || !src) return;
  var data = JSON.parse(src.textContent), type = "all", canada = false, cur = "bmw2";
  var $ = function (k) { return document.getElementById("ph7-" + k); };
  var chips = [].slice.call(root.querySelectorAll(".ph7-chip")), filters = [].slice.call(root.querySelectorAll("[data-f]"));
  var facts = root.querySelector(".ph7-facts"), say = $("say"), link = $("src");
  function match(d) { return (type === "all" || d.type === type) && (!canada || d.ca); }
  function show(id) {
    cur = id;
    var d = data.filter(function (x) { return x.id === id; })[0];
    facts.hidden = !d; facts.style.display = d ? "" : "none";
    chips.forEach(function (c) { c.setAttribute("aria-pressed", String(c.dataset.id === id)); });
    say.textContent = "";
    if (!d) { $("name").textContent = "No match"; $("badge").textContent = ""; say.textContent = "This review has no Canadian case of that type with a source we could open."; return; }
    $("name").textContent = d.name; $("badge").innerHTML = d.badge;
    $("task").textContent = d.task; $("fig").textContent = d.fig; $("date").textContent = d.date; $("nd").textContent = d.nd;
    link.href = d.url; link.textContent = d.src;
    say.appendChild(document.createTextNode((d.end ? "This deployment has ended. " : "") + "Source: ")); say.appendChild(link);
  }
  function apply() {
    var ok = data.filter(match).map(function (d) { return d.id; });
    chips.forEach(function (c) { c.disabled = ok.indexOf(c.dataset.id) < 0; });
    filters.forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.f === type)); });
    $("ca").setAttribute("aria-pressed", String(canada));
    show(ok.indexOf(cur) >= 0 ? cur : ok[0]);
  }
  chips.forEach(function (c) { c.addEventListener("click", function () { show(c.dataset.id); }); });
  filters.forEach(function (b) { b.addEventListener("click", function () { type = b.dataset.f; apply(); }); });
  $("ca").addEventListener("click", function () { canada = !canada; apply(); });
  apply();
})();
