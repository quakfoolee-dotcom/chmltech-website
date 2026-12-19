/* Business Central series Part 5: calculator (source: content/articles/bc/p5.py, written by bc_articles.py). Needs econ.js. */
(function(){
const presets={po:{ev:60,min:15,rate:55,bh:12,br:150,up:1},ar:{ev:4,min:90,rate:55,bh:6,br:150,up:0.5},mat:{ev:120,min:5,rate:50,bh:8,br:150,up:0.5}};
function update(){const e=val('ev'),m=val('min'),r=val('rate'),bh=val('bh'),br=val('br'),up=val('up');
 const save=e*m/60*r, upk=up*br, net=save-upk, build=bh*br, pay=net>0?build/net:Infinity, y1=12*net-build;
 put('o_save',fmt.money0(save),'');put('o_net',(net>=0?'+':'')+fmt.money0(net),net>=0?'good':'bad');
 put('o_pay',isFinite(pay)?pay.toFixed(1)+' months':'never',isFinite(pay)&&pay<=12?'good':'bad');
 put('o_y1',(y1>=0?'+':'')+fmt.money0(y1),y1>=0?'good':'bad');}
wireCalc(update,presets);
})();
