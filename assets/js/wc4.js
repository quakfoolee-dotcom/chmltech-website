/* Working capital series Part 4: calculator (source: content/articles/wc/p4.py, written by wc_articles.py). Needs wc.js. */
(function(){
const presets={mfr:{cogs:6.5,dpo:45,tgt:50,d:2,dd:10,nn:30,elig:0,cof:8},dist:{cogs:15,dpo:40,tgt:45,d:2,dd:10,nn:30,elig:40,cof:8}};
function update(){const cogs=val('cogs')*1e6,day=cogs/365;
 const rel=(val('tgt')-val('dpo'))*day;put('o_rel',fmt.money(rel),rel>0?'good':(rel<0?'bad':''));
 const d=val('d')/100,D=val('dd'),N=val('nn'),c=val('cof')/100;
 if(N<=D){put('o_ear','–','');put('o_v','Net period must be longer than the discount period','');put('o_net','–','');put('o_cut','–','');return}
 const e=d/(1-d)*365/(N-D);put('o_ear',fmt.pct(e));
 put('o_v',e>c?'Take the discount':'Keep the cash',e>c?'good':'bad');
 const pur=cogs*val('elig')/100;const net=pur*d-pur/365*(N-D)*c;put('o_net',pur>0?fmt.money(net):'–',pur>0?(net>0?'good':'bad'):'');
 put('o_cut',pur>0?fmt.days(pur/365*(N-D)/day)+' shorter':'–');}
wireCalc(update,presets);
})();
