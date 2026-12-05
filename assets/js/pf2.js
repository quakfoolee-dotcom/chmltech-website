/* Profitability series Part 2: calculator (source: content/articles/pf/q2.py, written by pf_articles.py). Needs wc.js. */
(function(){
const presets={mfr:{r0:9.4,m0:37,r1:10,m1:35,pr:1},dist:{r0:18.5,m0:25.5,r1:20,m1:25,pr:2.5}};
function sgn(v,cls){return (v>=0?'+':'')+fmt.money(v)}
function update(){const R0=val('r0')*1e6,R1=val('r1')*1e6,m0=val('m0')/100,m1=val('m1')/100,p=val('pr')/100;
 const vol=(R1/(1+p)-R0)*m0,pr=R1-R1/(1+p),g0=R0*m0,g1=R1*m1,rest=(g1-g0)-vol-pr;
 put('o_vol',sgn(vol),vol<0?'bad':'good');put('o_pr',sgn(pr),pr<0?'bad':(pr>0?'good':''));put('o_rest',sgn(rest),rest<0?'bad':(rest>0?'good':''));
 put('o_gp',fmt.money(g0)+' → '+fmt.money(g1));put('o_d',sgn(g1-g0),g1<g0?'bad':'good');}
wireCalc(update,presets);
})();
