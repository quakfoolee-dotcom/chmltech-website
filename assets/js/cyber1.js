/* Cybersecurity series Part 1: incident cost calculator (V5.89 draft).
   Same formula as content/articles/cyber_part1_article.py:
     disrupted days d = days x share stopped
     sales lost for good = d x sales/250 x margin x share never recovered
     wages while stopped = d x payroll/250
     customers lost afterwards = sales x churn x margin (one year)
   plus incident response and rebuild, and legal and notification. No libraries; nothing leaves the page. */
(function () {
  var $ = function (id) { return document.getElementById(id); };
  if (!$('c1-rev')) return;
  var money = function (v) { return '$' + Math.round(v).toLocaleString('en-CA'); };
  var short = function (v) { return v >= 1e6 ? '$' + (v / 1e6).toFixed(v >= 1e7 ? 0 : 1) + 'M' : money(v); };
  var NAMES = ['Sales lost for good', 'Wages paid while stopped', 'Incident response and rebuild', 'Legal and notification', 'Customers lost afterwards'];
  var COLS = ['#C27712', '#E0A458', '#B43E3E', '#8794A1', '#0B6FA4'];
  var ids = ['rev', 'gm', 'pay', 'days', 'stop', 'lost', 'help', 'legal', 'churn'];
  function v(k) { return parseFloat($('c1-' + k).value); }
  function calc() {
    var rev = v('rev'), gm = v('gm') / 100, pay = v('pay'), days = v('days'), stop = v('stop') / 100, lost = v('lost') / 100,
        help = v('help'), legal = v('legal'), churn = v('churn') / 100;
    $('c1-rev-o').textContent = short(rev); $('c1-gm-o').textContent = Math.round(gm * 100) + '%'; $('c1-pay-o').textContent = short(pay);
    $('c1-days-o').textContent = days + (days === 1 ? ' day' : ' days'); $('c1-stop-o').textContent = Math.round(stop * 100) + '%';
    $('c1-lost-o').textContent = Math.round(lost * 100) + '%'; $('c1-help-o').textContent = money(help); $('c1-legal-o').textContent = money(legal);
    $('c1-churn-o').textContent = (churn * 100).toFixed(1).replace(/\.0$/, '') + '%';
    var d = days * stop;
    var parts = [d * rev / 250 * gm * lost, d * pay / 250, help, legal, rev * churn * gm];
    var tot = parts.reduce(function (a, b) { return a + b; }, 0);
    $('c1-total').textContent = money(tot);
    $('c1-perday').textContent = money(tot / days);
    var bi = 0; parts.forEach(function (p, i) { if (p > parts[bi]) bi = i; });
    $('c1-big').textContent = NAMES[bi]; $('c1-bign').textContent = money(parts[bi]) + ' (' + Math.round(parts[bi] / tot * 100) + '% of the total)';
    $('c1-share').textContent = rev * gm > 0 ? Math.round(tot / (rev * gm) * 100) + '%' : '–';
    $('c1-bar').innerHTML = parts.map(function (p, i) {
      var w = tot > 0 ? p / tot * 100 : 0;
      return w > 0 ? '<span style="width:' + w.toFixed(2) + '%;background:' + COLS[i] + '" title="' + NAMES[i] + ': ' + money(p) + '"></span>' : '';
    }).join('');
    var it = (help + legal) / tot;
    $('c1-read').textContent = 'The IT and legal bill is ' + Math.round(it * 100) + '% of the total. ' +
      (it < 0.5 ? 'Most of the cost is lost work and lost customers, so anything that shortens recovery pays back fastest.' : 'Outside help is the largest share here; a written response plan and a retainer with an incident response firm can bring it down.');
  }
  ids.forEach(function (k) { $('c1-' + k).addEventListener('input', calc); });
  calc();
})();
