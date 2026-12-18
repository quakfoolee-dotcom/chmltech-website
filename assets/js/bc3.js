/* Business Central series Part 3: calculator (source: content/articles/bc/p3.py, written by bc_articles.py). Needs econ.js. */
(function(){
const presets={coast:{bank:6,quotes:300,qmin:3,aq:40,amin:15,rate:45},harb:{bank:4,quotes:0,qmin:2,aq:80,amin:12,rate:50}};
function update(){const h=val('bank')+val('quotes')*val('qmin')/60+val('aq')*val('amin')/60, w=val('rate');
 put('o_h',Math.round(h)+' h','');put('o_cad',fmt.money0(h*w),'');put('o_fte',(h/140*100).toFixed(0)+'%','');}
wireCalc(update,presets);
})();
