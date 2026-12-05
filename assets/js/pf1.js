/* Profitability series Part 1: calculator (source: content/articles/pf/q1.py, written by pf_articles.py). Needs wc.js. */
(function(){
const presets={mfr:{rev:10,gr:6.4,pr:1,tc:22,cm:58,eb:0.8},dist:{rev:20,gr:8.1,pr:2.5,tc:6,cm:20,eb:1.0}};
function update(){const R=val('rev')*1e6;const g=val('gr')/100,p=val('pr')/100;
 const real=(1+g)/(1+p)-1;put('o_real',fmt.pct(real),real<0?'bad':'');
 const lost=R*val('tc')/100;put('o_lost',fmt.money(lost));const lc=lost*val('cm')/100;put('o_cm',fmt.money(lc));
 const after=val('eb')*1e6-lc;put('o_after',fmt.money(after),after<0?'bad':'good');}
wireCalc(update,presets);
})();
