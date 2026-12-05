/* Profitability series Part 4: calculator (source: content/articles/pf/q4.py, written by pf_articles.py). Needs wc.js. */
(function(){
const presets={mfr:{rev:10,eb:0.8,own:150,one:100,oth:-50,mul:5.0,cap:350,dw:147,int:150},dist:{rev:20,eb:1.0,own:50,one:120,oth:80,mul:5.0,cap:150,dw:247,int:200}};
function update(){const R=val('rev')*1e6,E=val('eb')*1e6,adjs=(val('own')+val('one')+val('oth'))*1000,A=E+adjs;
 put('o_adj',fmt.money(A),A<0?'bad':'');put('o_m',neg(A/R)+Math.abs(A/R*100).toFixed(2)+'%');const m=val('mul');
 if(A>0){put('o_v',fmt.money(A*m),'');put('o_va',fmt.money(adjs*m),adjs<0?'bad':'');}else{put('o_v','n/a (adjusted EBITDA ≤ 0)','bad');put('o_va','n/a','');}
 const cash=E-(val('cap')+val('dw')+val('int'))*1000;put('o_cash',fmt.money(cash),cash<0?'bad':'good');}
wireCalc(update,presets);
})();
