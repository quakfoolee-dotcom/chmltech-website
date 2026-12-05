/* Profitability series Part 5: calculator (source: content/articles/pf/q5.py, written by pf_articles.py). Needs wc.js. */
(function(){
const presets={mfr:{rev:10,cm:58,fx:5.0,d:5},dist:{rev:20,cm:20,fx:3.0,d:5}};
function update(){const R=val('rev')*1e6,cm=val('cm')/100,FX=val('fx')*1e6,d=val('d')/100;
 const be=FX/cm;put('o_be',fmt.money(be));const mos=(R-be)/R;
 if(mos>=0)put('o_mos',fmt.pct(mos),'good');else put('o_mos','Below break-even by '+fmt.money(be-R),'bad');
 const e=R*cm-FX;put('o_eb',fmt.money(e),e<0?'bad':'');
 if(d>=cm)put('o_dv','Not possible: discount ≥ contribution margin','bad');else put('o_dv',d>0?fmt.pct(d/(cm-d)):'–',d>0?'bad':'');
 put('o_dl',fmt.money(R*d),d>0?'bad':'');}
wireCalc(update,presets);
})();
