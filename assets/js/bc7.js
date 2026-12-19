/* Business Central series Part 7: calculator (source: content/articles/bc/p7.py, written by bc_articles.py). Needs econ.js. */
(function(){
const presets={coast:{od:60,cpo:12,other:3000,peak:4,users:1},harb:{od:40,cpo:20,other:1500,peak:3,users:1},grow:{od:2500,cpo:12,other:8000,peak:5,users:1}};
function update(){const od=val('od'),cpo=val('cpo'),oth=val('other'),pk=val('peak'),us=val('users');
 const day=od*cpo+oth, per5=day/288, peak5=per5*pk, cap=6000*us, use=peak5/cap;
 put('o_day',Math.round(day).toLocaleString('en-CA'),'');put('o_avg',Math.round(per5).toLocaleString('en-CA'),'');
 put('o_peak',Math.round(peak5).toLocaleString('en-CA'),'');put('o_use',(use*100).toFixed(1)+'%',use<0.25?'good':(use<0.7?'':'bad'));}
wireCalc(update,presets);
})();
