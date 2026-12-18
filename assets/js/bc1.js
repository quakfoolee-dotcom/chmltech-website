/* Business Central series Part 1: calculator (source: content/articles/bc/p1.py, written by bc_articles.py). Needs econ.js. */
(function(){
const presets={coast:{full:12,tm:18,price:108.5,impl:35,apps:15,sup:25,fx:1.44},harb:{full:15,tm:25,price:149.2,impl:65,apps:15,sup:25,fx:1.44}};
function update(){const n=val('full'),t=val('tm'),p=val('price'),im=val('impl')*1000*val('fx'),ap=val('apps')*1000*val('fx'),su=val('sup')/100*im;
 const lic=n*p*12+t*10.9*12, y1=lic+im+ap, y23=lic+ap+su, tot=y1+2*y23;
 put('o_lic',fmt.money0(lic),'');put('o_y1',fmt.money0(y1),'');put('o_y23',fmt.money0(y23),'');put('o_tot',fmt.money0(tot),'');}
wireCalc(update,presets);
})();
