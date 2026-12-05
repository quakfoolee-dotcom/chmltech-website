/* Profitability series Part 3: calculator (source: content/articles/pf/q3.py, written by pf_articles.py). Needs wc.js. */
(function(){
const presets={mfr:{rev:10,cm:58,fx:5.0,chg:10},dist:{rev:20,cm:20,fx:3.0,chg:10}};
function update(){const R=val('rev')*1e6,cm=val('cm')/100,FX=val('fx')*1e6,ch=val('chg')/100;
 const e0=R*cm-FX,e1=R*(1+ch)*cm-FX;put('o_eb0',fmt.money(e0),e0<0?'bad':'');put('o_eb1',fmt.money(e1),e1<0?'bad':(e1>e0?'good':''));
 const dol=e0>0?R*cm/e0:0;
 if(e0>0&&dol<=20){const pc=(e1-e0)/e0;put('o_pc',(pc>=0?'+':'−')+Math.abs(pc*100).toFixed(1)+'%',pc<0?'bad':(pc>0?'good':''));put('o_dol',dol.toFixed(2)+'×','');}
 else if(e0>0){put('o_pc','very large (EBITDA near zero)','');put('o_dol','above 20× (EBITDA near zero)','bad');}
 else{put('o_pc','– (no profit now)','');put('o_dol','– (no profit now)','');}
 put('o_be',fmt.money(FX/cm));}
wireCalc(update,presets);
})();
