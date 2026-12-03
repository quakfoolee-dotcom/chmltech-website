/* Canada SME outlook series Part 1: calculator (source: content/articles/econ/p1.py, written by econ_articles.py). Needs econ.js. */
(function(){
const presets={dist:{rev:8,mg:6,en:3,ech:25,debt:1200,rch:1,oc:2.5,px:2.9},rest:{rev:1.5,mg:5,en:5,ech:25,debt:300,rch:1,oc:3,px:2.9},truck:{rev:4,mg:7,en:22,ech:25,debt:1500,rch:1,oc:2.5,px:2.9}};
function update(){const R=val('rev')*1e6,m=val('mg')/100,e=val('en')/100,pe=val('ech')/100,Dt=val('debt')*1000,r=val('rch')/100,oc=val('oc')/100,p=val('px')/100;
 const other=Math.max(0,R*(1-m-e)), dE=R*e*pe, dI=Dt*r, dO=other*oc, need=(dE+dI+dO)/R, gain=R*p, net=gain-dE-dI-dO, newR=R*(1+p), newM=(R*m+net)/newR;
 put('o_en',fmt.money(dE),dE>0?'bad':'good');put('o_int',fmt.money(dI),dI>0?'bad':'');put('o_oc',fmt.money(dO),dO>0?'bad':'');
 put('o_need',need>0?fmt.pct(need):'None','');
 put('o_net',(net>=0?'+':'')+fmt.money(net),net<0?'bad':'good');put('o_mg',fmt.pct(newM),newM<m?'bad':'good');}
wireCalc(update,presets);
})();
