/* Canada SME outlook series Part 3: calculator (source: content/articles/econ/p3.py, written by econ_articles.py). Needs econ.js. */
(function(){
const presets={mach:{cost:500,rate:20,tax:11,disc:7},tech:{cost:80,rate:55,tax:11,disc:7},truck:{cost:300,rate:30,tax:27,disc:7}};
function update(){const Cc=val('cost')*1000,r=val('rate')/100,t=val('tax')/100,d=val('disc')/100;
 let ucc=Cc,pvS=0,y1s=0; for(let y=0;y<60;y++){const ded=ucc*r*(y===0?0.5:1);ucc-=ded;const sav=ded*t;if(y===0)y1s=sav;pvS+=sav/Math.pow(1+d,y+1);}
 pvS+=ucc*r*t/(d+r)/Math.pow(1+d,60);
 const y1m=Cc*t, pvM=y1m/(1+d), gain=pvM-pvS;
 put('o_y1m',fmt.money(y1m),'good');put('o_y1s',fmt.money(y1s),'');put('o_pv',fmt.money(gain),gain>0?'good':'');put('o_pct',fmt.pct(gain/Cc),'');}
wireCalc(update,presets);
})();
