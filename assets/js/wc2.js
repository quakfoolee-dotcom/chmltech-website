/* Working capital series Part 2: calculator (source: content/articles/wc/p2.py, written by wc_articles.py). Needs wc.js. */
(function(){
const presets={mfr:{rev:10,dso:60,tgt:48,nd:50,cof:8},dist:{rev:20,dso:45,tgt:38,nd:65,cof:8}};
function update(){const R=val('rev')*1e6,day=R/365,d=val('dso'),t=val('tgt');
 put('o_day',fmt.money(day));const rel=(d-t)*day;put('o_rel',fmt.money(rel),rel>0?'good':(rel<0?'bad':''));
 put('o_int',fmt.money(rel*val('cof')/100),rel<0?'bad':'');const bp=d*val('nd')/100;put('o_bp',fmt.days(bp));put('o_add',fmt.days(d-bp));}
wireCalc(update,presets);
})();
