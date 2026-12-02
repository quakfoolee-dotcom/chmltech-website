/* Working capital series Part 1: calculator (source: content/articles/wc/p1.py, written by wc_articles.py). Needs wc.js. */
(function(){
const presets={mfr:{rev:10,gm:35,dso:60,dio:90,dpo:45,gr:20},dist:{rev:20,gm:25,dso:45,dio:60,dpo:40,gr:20}};
function update(){const R=val('rev')*1e6,G=val('gm')/100,cogs=R*(1-G);
 const owc=R/365*val('dso')+cogs/365*val('dio')-cogs/365*val('dpo');
 put('o_owc',fmt.money(owc));put('o_pct',fmt.pct(owc/R));put('o_ccc',fmt.days(val('dso')+val('dio')-val('dpo')));
 const g=val('gr')/100;const need=owc*g;const gp=R*G*g;
 if(owc<=0){put('o_grow',g>0?'None: growth releases cash':'–','good');put('o_gp','–','');}
 else{put('o_grow',fmt.money(need),'');put('o_gp',gp>0?fmt.pct0(need/gp):'–',gp>0&&need/gp>0.6?'bad':'');}}
wireCalc(update,presets);
})();
