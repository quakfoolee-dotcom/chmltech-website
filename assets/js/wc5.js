/* Working capital series Part 5: calculator (source: content/articles/wc/p5.py, written by wc_articles.py). Needs wc.js. */
(function(){
const presets={mfr:{rev:10,gm:35,dso:60,dio:90,dpo:45,dsot:48,diot:70,dpot:50,cof:8},
 dist:{rev:20,gm:25,dso:45,dio:60,dpo:40,dsot:38,diot:48,dpot:45,cof:8}};
function bar(y,dio,dso,dpo,max){const W=340,s=W/max,x0=10;let h='';
 h+=`<rect x="${x0}" y="${y}" width="${dio*s}" height="16" fill="#e9a23b"/>`;
 h+=`<rect x="${x0+dio*s}" y="${y}" width="${dso*s}" height="16" fill="#3d6fb6"/>`;
 h+=`<rect x="${x0}" y="${y+19}" width="${dpo*s}" height="10" fill="#c8553d"/>`;
 const a=x0+Math.min(dpo,dio+dso)*s,b=x0+(dio+dso)*s;
 if(b>a)h+=`<rect x="${a}" y="${y+32}" width="${b-a}" height="5" fill="#0e7f78"/>`;
 return h}
function update(){const R=val('rev')*1e6,G=val('gm')/100,cogs=R*(1-G),rd=R/365,cd=cogs/365;
 const c0=val('dso')+val('dio')-val('dpo'),c1=val('dsot')+val('diot')-val('dpot');
 const o0=rd*val('dso')+cd*(val('dio')-val('dpo')),o1=rd*val('dsot')+cd*(val('diot')-val('dpot'));
 put('o_ccc',fmt.int(c0)+' → '+fmt.days(c1));put('o_owc',fmt.money(o0)+' → '+fmt.money(o1));
 const rel=o0-o1;put('o_rel',fmt.money(rel),rel>0?'good':(rel<0?'bad':''));put('o_int',fmt.money(rel*val('cof')/100),rel<0?'bad':'');
 const max=Math.max(val('dio')+val('dso'),val('diot')+val('dsot'),val('dpo'),val('dpot'),1);
 const vz=document.getElementById('o_viz');vz.setAttribute('aria-label','Cycle now '+c0+' days, target '+c1+' days');vz.innerHTML=bar(8,val('dio'),val('dso'),val('dpo'),max)+bar(66,val('diot'),val('dsot'),val('dpot'),max);}
wireCalc(update,presets);
})();
