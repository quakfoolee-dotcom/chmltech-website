/* Business Central series Part 6: calculator (source: content/articles/bc/p6.py, written by bc_articles.py). Needs econ.js. */
(function(){
const presets={coast:{u:6,q:15,d:21,t:2,tc:5.1,zr:0,fx:1.44},harb:{u:4,q:8,d:21,t:3,tc:5.1,zr:0,fx:1.44}};
function update(){const u=val('u'),q=val('q'),d=val('d'),t=val('t'),tc=val('tc'),zr=val('zr')/100,fx=val('fx');
 const qs=u*q*d, per=2+t*tc, cr=qs*per*(1-zr), usd=cr*0.01, packs=Math.ceil(cr/25000), pk=packs*200, best=Math.min(usd,pk);
 put('o_q',Math.round(qs).toLocaleString('en-CA'),'');put('o_cr',Math.round(cr).toLocaleString('en-CA'),'');put('o_payg',fmt.money0(usd*fx),'');
 put('o_pack',packs+' pack'+(packs===1?'':'s')+' = '+fmt.money0(pk*fx),'');put('o_best',fmt.money0(best*fx)+' / month',best*fx<500?'good':'');}
wireCalc(update,presets);
})();
