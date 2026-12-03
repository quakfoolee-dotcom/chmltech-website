/* Canada SME outlook series Part 6: calculator (source: content/articles/econ/p6.py, written by econ_articles.py). Needs econ.js. */
(function(){
const presets={mfg:{rev:6,gm:32,fx:1500,debt:1000,rch:1,s1:2,s2:8,s3:-10},svc:{rev:2,gm:60,fx:1000,debt:150,rch:1,s1:3,s2:8,s3:-8},ret:{rev:3,gm:38,fx:950,debt:400,rch:1,s1:0,s2:4,s3:-12}};
function update(){const R=val('rev')*1e6,g=val('gm')/100,F=val('fx')*1000,Dt=val('debt')*1000,r=val('rch')/100;
 const prof=x=>R*(1+x)*g-F; const base=prof(0), p1=prof(val('s1')/100), p2=prof(val('s2')/100), p3=prof(val('s3')/100)-Dt*r;
 const cls=v=>v<0?'bad':'good'; const s=v=>fmt.money(v);
 put('o_base',s(base),cls(base));put('o_s1',s(p1),cls(p1));put('o_s2',s(p2),cls(p2));put('o_s3',s(p3),cls(p3));
 const be=base>0&&g>0?base/(R*g):0; put('o_be',base>0?'−'+fmt.pct(be).replace('−',''):'Already below break-even',base>0?'':'bad');}
wireCalc(update,presets);
})();
