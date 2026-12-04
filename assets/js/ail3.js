/* AI Leadership series Part 3: interactive figure (source: content/articles/ail/p3.py, written by ail_articles.py). Needs econ.js. */
(function(){
const P={q:{users:5,lic:40,use:0,setup:5000,train:1350,review:10,hrs:60,real:60,gp:1500,err:0,errc:0,rate:45},o:{users:3,lic:0,use:300,setup:7000,train:540,review:8,hrs:21,real:60,gp:0,err:10,errc:120,rate:45},n:{users:10,lic:40,use:0,setup:0,train:0,review:0,hrs:30,real:20,gp:0,err:0,errc:0,rate:45}};
function update(){const run=val('users')*val('lic')+val('use')+val('review')*val('rate'), one=val('setup')+val('train');
 const ben=val('hrs')*val('rate')*val('real')/100+val('gp')+val('err')*val('errc'), net=ben-run;
 put('o_run',fmt.money0(run),'');put('o_ben',fmt.money0(ben),'');
 put('o_net',(net>0?'+':'')+fmt.money0(net),net>0?'good':'bad');
 put('o_pay',net>0?(one>0?(one/net>36?'Over 3 years':(one/net).toFixed(1)+' months'):'Immediate'):'No payback',net>0&&one/net<=12?'good':'bad');
 put('o_y1',fmt.money0(one+12*run),'');const y3=36*net-one;put('o_y3',(y3>0?'+':'')+fmt.money0(y3),y3>0?'good':(y3<0?'bad':''));}
wireCalc(update,P);
})();
