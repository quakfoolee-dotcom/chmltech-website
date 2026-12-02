/* Working capital series Part 3: calculator (source: content/articles/wc/p3.py, written by wc_articles.py). Needs wc.js. */
(function(){
const presets={mfr:{cogs:6.5,gm:35,dio:90,tgt:70,cr:25},dist:{cogs:15,gm:25,dio:60,tgt:48,cr:25}};
function update(){const cogs=val('cogs')*1e6,G=val('gm')/100,rev=cogs/(1-G),gp=rev-cogs,d=val('dio'),t=val('tgt');
 const inv=cogs/365*d,invt=cogs/365*t;
 put('o_t',(365/d).toFixed(1)+' → '+(365/t).toFixed(1));put('o_inv',fmt.money(inv)+' → '+fmt.money(invt));
 const rel=inv-invt;put('o_rel',fmt.money(rel),rel>0?'good':(rel<0?'bad':''));put('o_cs',fmt.money(rel*val('cr')/100),rel<0?'bad':'');
 put('o_g',(gp/inv).toFixed(2)+' → '+(gp/invt).toFixed(2));}
wireCalc(update,presets);
})();
