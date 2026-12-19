/* Business Central series Part 8: calculator (source: content/articles/bc/p8.py, written by bc_articles.py). Needs econ.js. */
(function(){
const presets={coast:{h:180,rate:45,cap:50,run:2209,setup:12000},harb:{h:75,rate:50,cap:50,run:996,setup:11500}};
function update(){const h=val('h'),r=val('rate'),cp=val('cap')/100,run=val('run'),su=val('setup');
 const ben=h*r*cp, net=ben-run, pay=net>0?su/net:Infinity, y1=12*net-su;
 put('o_ben',fmt.money0(ben),'');put('o_net',(net>=0?'+':'')+fmt.money0(net),net>=0?'good':'bad');
 put('o_pay',isFinite(pay)?pay.toFixed(1)+' months':'never',isFinite(pay)&&pay<=12?'good':'bad');
 put('o_y1',(y1>=0?'+':'')+fmt.money0(y1),y1>=0?'good':'bad');
 const be=run/(h*r); put('o_be',isFinite(be)?Math.min(100,be*100).toFixed(0)+'%':'\u2014',be<=cp?'good':'bad');}
wireCalc(update,presets);
})();
