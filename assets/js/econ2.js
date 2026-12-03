/* Canada SME outlook series Part 2: calculator (source: content/articles/econ/p2.py, written by econ_articles.py). Needs econ.js. */
(function(){
const presets={parts:{us:5,gm:28,s338:20,s232:30,sboth:0,r232:25,nc:10,ab:40},food:{us:2,gm:30,s338:60,s232:0,sboth:0,r232:0,nc:5,ab:50},wood:{us:3,gm:32,s338:0,s232:80,sboth:0,r232:30,nc:5,ab:50}};
function update(){const U=val('us')*1e6,g=val('gm')/100,r=val('r232')/100,nc=val('nc')/100,ab=val('ab')/100;
 let a=val('s338')/100,b=val('s232')/100,c=val('sboth')/100;const tot=a+b+c;if(tot>1){a/=tot;b/=tot;c/=tot;}
 const duty=U*(a*0.5+b*r+c*(0.5+r)+nc*0.10); const cost=duty*ab; const gmNew=(U*g-cost)/U;
 put('o_duty',fmt.money(duty),duty>0?'bad':'good');put('o_rate',fmt.pct(duty/U),'');put('o_ab',fmt.money(cost),cost>0?'bad':'good');put('o_gm',fmt.pct(gmNew),gmNew<g?'bad':'good');}
wireCalc(update,presets);
})();
