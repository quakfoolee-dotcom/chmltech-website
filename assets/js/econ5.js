/* Canada SME outlook series Part 5: calculator (source: content/articles/econ/p5.py, written by econ_articles.py). Needs econ.js. */
(function(){
const presets={inv:{hrs:100,rate:40,real:50,run:2000,setup:12000},quote:{hrs:60,rate:75,real:75,run:1500,setup:20000},svc:{hrs:160,rate:35,real:60,run:2500,setup:8000}};
function update(){const h=val('hrs'),r=val('rate'),q=val('real')/100,run=val('run'),su=val('setup');
 const gross=h*r, net=gross*q-run, yr=net*12-su;
 put('o_gross',fmt.money(gross),'');put('o_net',(net>=0?'+':'')+fmt.money(net),net>0?'good':'bad');
 put('o_pay',net>0?(su/net).toFixed(1)+' months':'No payback',net>0&&su/net<=12?'good':'bad');put('o_yr',(yr>0?'+':'')+fmt.money(yr),yr>0?'good':(yr<0?'bad':''));}
wireCalc(update,presets);
})();
