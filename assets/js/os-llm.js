/* Open-source LLM leaderboard (V5.86). Data: <script id="os-data"> written by content/gen/os_llm_page.py. */
{
const D=JSON.parse(document.getElementById('os-data').textContent);
const B=D.B,M=D.M,TL={};D.tabs.forEach(t=>TL[t[0]]=t[1]);
const $=id=>document.getElementById(id);
const esc=v=>String(v==null?'':v).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const LIC={ok:'Free for commercial use',cond:'Commercial, with conditions',no:'Non-commercial only'};
const SMALLTY=new Set(['embedding','multimodal-embedding','reranker','asr','tts']);
const st={tab:'chat',bench:D.def_bench.chat,sort:'score',dir:0,open:null,limit:20,ch:'mem'};
const hwSel=$('hw'),qzSel=$('qz');
// hardware options
{let g='',h='';D.hw.forEach((x,i)=>{if(x[0]!==g){if(g)h+='</optgroup>';g=x[0];h+='<optgroup label="'+esc(g)+'">'}h+='<option value="'+i+'">'+esc(x[1])+'</option>'});hwSel.innerHTML=h+'</optgroup>';hwSel.value=String(D.def_hw);}
try{const s=localStorage.getItem('os_hw');if(s&&D.hw[+s])hwSel.value=s;const q=localStorage.getItem('os_qz');if(q)qzSel.value=q;}catch(e){}
const HW=()=>D.hw[+hwSel.value][2],QZ=()=>+qzSel.value;
function mem(m,q){q=q||QZ();if(m.p==null&&m.q4==null)return null;const oh=SMALLTY.has(m.ty)?0.4:(m.p!=null&&m.p<2?0.6:1.5);
  let w;if(q===4)w=m.q4!=null?m.q4:m.p*0.6;else if(q===8)w=(m.p!=null?m.p*1.07:m.q4*1.75);else w=(m.p!=null?m.p*2:m.q4*3.3);const g=w+oh;return g<10?Math.round(g*10)/10:Math.round(g);}
const sc=(m,b)=>{for(const s of m.s)if(s[0]===b)return s;return null};
const val=(m,b)=>{const s=sc(m,b);return s?+s[1]:null};
const inTab=t=>M.filter(m=>m.t.includes(t));
function ranked(t,b,f){const hb=B[b]?B[b].hb:true;return inTab(t).filter(m=>val(m,b)!=null&&(!f||f(m))).sort((x,y)=>hb?val(y,b)-val(x,b):val(x,b)-val(y,b));}
function fmt(v,b){if(v==null)return '—';const u=(B[b]||{}).u||'';let n=Math.abs(v)>=100?Math.round(v).toLocaleString('en-CA'):(+v).toFixed(Math.abs(v)>=10?1:2).replace(/\.?0+$/,'');
  if(u==='%')return n+'%';if(u==='x'||/real.?time/i.test(u))return n+'×';return n;}
const fgb=g=>g==null?'—':(g<10?g.toFixed(1):Math.round(g).toLocaleString('en-CA'))+' GB';
const fp=m=>m.p==null?'—':(m.p<1?Math.round(m.p*1000)+'M':(m.p<10?(+m.p.toFixed(1)):Math.round(m.p).toLocaleString('en-CA'))+'B');
const fdl=n=>!n?'—':n>=1e6?(+(n/1e6).toFixed(n>=1e7?0:1))+'M':n>=1e3?Math.round(n/1e3)+'K':String(n);
const fctx=c=>!c?'—':c>=1e6?(c/1048576>=0.95?Math.round(c/1048576*10)/10:(c/1e6).toFixed(1))+'M':Math.round(c/1024)+'K';
const price=m=>m.pin==null?'':'$'+(+m.pin).toFixed(m.pin<1?2:2).replace(/\.00$/,'')+' / $'+(+(m.pout||0)).toFixed(2).replace(/\.00$/,'');
const licChip=m=>'<span class="os-lic '+m.lc+'">'+esc(LIC[m.lc]||m.lc)+'</span>';

/* ---------- Can I run it ---------- */
function run(){
  const H=HW(),q=QZ();try{localStorage.setItem('os_hw',hwSel.value);localStorage.setItem('os_qz',String(q));}catch(e){}
  const fit=M.filter(m=>{const g=mem(m,q);return g!=null&&g<=H});
  $('runsum').innerHTML=fit.length+' of '+M.length+' <span>models fit at '+q+'-bit</span>';
  const fits=m=>{const g=mem(m,q);return g!=null&&g<=H};
  $('runbest').innerHTML=D.tabs.map(t=>{
    const pri=[D.panel_first[t[0]]||D.def_bench[t[0]]].concat(D.panel_bench[t[0]]||[],Object.keys(B).filter(k=>B[k].tab===t[0]).sort((a,b)=>ranked(t[0],b).length-ranked(t[0],a).length));
    let r=null,b=null;for(const k of pri){const c=ranked(t[0],k,fits);if(c.length){r=c[0];b=k;break}}
    let un=false;if(!r){const c=inTab(t[0]).filter(fits).sort((x,y)=>(x.lg-y.lg)||(D.no_bench[t[0]]?y.lk-x.lk:y.dl-x.dl));if(c.length){r=c[0];un=true}}
    const nf=inTab(t[0]).filter(fits).length;
    const how=r?(un?(D.no_bench[t[0]]?'Most liked, no ranking yet':'Most downloaded, no score yet'):'Best on '+B[b].n):'';
    return '<li><button type="button" class="os-bestbtn" data-go="'+t[0]+'|'+(b||'')+'" '+(r?'':'disabled ')+'aria-label="'+esc(t[1]+': '+(r?r.n+'. '+how:'none fits')+'. Show in the explorer')+'"><span class="k">'+esc(t[1])+'<small class="os-nf">'+nf+' fit</small></span>'+
      (r?'<span class="nm" title="'+esc(r.n+'. '+how)+'"><span class="nm1">'+esc(r.n)+'</span>'+(un?'<small class="os-on">'+esc(how)+'</small>':'')+'</span><span class="gb">'+fgb(mem(r,q))+'</span>':'<span class="nm none">None that fits</span><span></span>')+'</button></li>'}).join('');
  cards();
  table();drawChart();
}
function clearOthers(){$('q').value='';['f-lic','f-size','f-dev','f-rg'].forEach(i=>$(i).value='');['f-new','f-ol','f-leg'].forEach(i=>$(i).checked=false);}
$('runbest').addEventListener('click',e=>{const x=e.target.closest('[data-go]');if(!x||x.disabled)return;const p=x.dataset.go.split('|');clearOthers();$('f-fit').checked=true;$('f-sc').checked=!!p[1];setTab(p[0],p[1]||undefined);$('explorer').scrollIntoView({behavior:'smooth'})});
$('runall').addEventListener('click',()=>{clearOthers();$('f-fit').checked=true;$('f-sc').checked=false;st.limit=20;tabs();table();drawChart();$('explorer').scrollIntoView({behavior:'smooth'})});
hwSel.addEventListener('change',run);qzSel.addEventListener('change',run);

/* ---------- Cards ---------- */
function cards(){
  $('cards').innerHTML=D.cards.map(c=>{const [title,desc,t,b,ex]=c;if(!B[b])return '';
    const f=ex==='small'?(m=>m.p!=null&&m.p<=10):null;const r=ranked(t,b,f),top=r.slice(0,3);
    const q=QZ(),p24=r.find(m=>{const g=mem(m,q);return g!=null&&g<=24}),pok=r.find(m=>m.lc==='ok');
    const go=(m,h)=>'<button type="button" class="os-mlink" data-go="'+t+'|'+b+'|'+esc(m.id)+'">'+h+'</button>';
    const pick=(l,m,none)=>'<div><dt>'+l+'</dt><dd>'+(m?go(m,esc(m.n))+' <em>'+fmt(val(m,b),b)+'</em>':none)+'</dd></div>';
    return '<article class="ll-type"><h3>'+esc(title)+'</h3><p class="ll-type-desc">'+esc(desc)+'</p><ol aria-label="Top three on '+esc(B[b].n)+'">'+
      top.map((m,i)=>'<li><b>'+(i+1)+'</b><span>'+go(m,esc(m.n))+'</span><em>'+fmt(val(m,b),b)+'</em></li>').join('')+'</ol>'+
      '<dl class="os-picks">'+pick('Fits a 24 GB GPU at '+q+'-bit',p24,'None of the ranked models')+pick('Free for commercial use',pok,'None of the ranked models')+'</dl>'+
      '<p class="ll-type-src">'+esc(B[b].n)+(B[b].cv?'. '+esc(B[b].cv):'')+'</p>'+
      '<button type="button" class="gr-link" data-go="'+t+'|'+b+'">'+(ex?'See the full ranking':'See all '+r.length+' ranked models')+'</button></article>'}).join('');
}

/* ---------- Explorer ---------- */
function tabs(){
  $('tasks').innerHTML=D.tabs.map(t=>'<button type="button" role="tab" data-tab="'+t[0]+'" aria-selected="'+(t[0]===st.tab)+'" title="'+esc(t[2])+'">'+esc(t[1])+' <span>'+inTab(t[0]).length+'</span></button>').join('');
  const bs=Object.keys(B).filter(k=>B[k].tab===st.tab);
  const cnt=k=>inTab(st.tab).filter(m=>val(m,k)!=null).length;
  bs.sort((a,b)=>(b===D.def_bench[st.tab])-(a===D.def_bench[st.tab])||cnt(b)-cnt(a));
  $('bench').disabled=!bs.length;
  $('bench').innerHTML=!bs.length?'<option value="">No independent benchmark yet</option>':bs.map(k=>'<option value="'+k+'"'+(k===st.bench?' selected':'')+'>'+esc(B[k].n)+' ('+cnt(k)+')</option>').join('');
  const cur=$('f-dev').value;const devs=[...new Set(inTab(st.tab).map(m=>m.d).concat(cur?[cur]:[]))].sort((a,b)=>a.localeCompare(b));
  $('f-dev').innerHTML='<option value="">All developers</option>'+devs.map(d=>'<option'+(d===cur?' selected':'')+'>'+esc(d)+'</option>').join('');
}
function bdesc(){const b=B[st.bench];if(!b){$('bdesc').textContent=D.no_bench[st.tab]||'';$('th-score').textContent='Score';return}
  $('bdesc').innerHTML='<p>'+esc(b.me)+' <strong>'+(b.hb?'Higher is better.':'Lower is better.')+'</strong>'+(b.cv?' '+esc(b.cv):'')+'</p><p class="os-bsrc">Maintained by '+esc(b.mt)+' · '+esc(b.asof)+' · <a href="'+esc(b.url)+'" rel="noopener">Source</a></p>';
  $('th-score').textContent=b.hb?'Score':'Score (lower is better)';}
function filtered(tab,skipOnly){tab=tab||st.tab;
  const q=$('q').value.trim().toLowerCase(),lic=$('f-lic').value,sz=$('f-size').value,dv=$('f-dev').value,rg=$('f-rg').value,
    fit=$('f-fit').checked,ol=$('f-ol').checked,lg=$('f-leg').checked,nw=$('f-new').checked,only=$('f-sc').checked&&!skipOnly&&!nw&&!D.no_bench[tab],H=HW(),b=st.bench;
  let lo=0,hi=1e9;if(sz){const p=sz.split('-');lo=+p[0];hi=p[1]?+p[1]:1e9}
  return inTab(tab).filter(m=>(!q||(m.n+' '+m.d+' '+m.ln+' '+m.r).toLowerCase().includes(q))&&
    (!lic||(lic==='okc'?m.lc!=='no':m.lc===lic))&&(!sz||(m.p!=null&&m.p>=lo&&m.p<hi))&&(!dv||m.d===dv)&&(!rg||m.rg===rg)&&
    (!fit||(mem(m)!=null&&mem(m)<=H))&&(!ol||(m.ol&&!m.olc))&&(!lg||!m.lg)&&(!nw||m.nw)&&(!only||val(m,b)!=null));
}
function sorted(rows){const b=st.bench,hb=B[b]?B[b].hb:true,k=st.sort,d=st.dir;
  const key={n:m=>m.n.toLowerCase(),p:m=>m.p,mem:m=>mem(m),dl:m=>m.dl,rel:m=>m.rel||null,score:m=>val(m,b)}[k];
  const asc=k==='n'||(k==='mem')||(k==='score'&&!hb);const dir=d||(asc?1:-1);
  return rows.slice().sort((x,y)=>{const a=key(x),c=key(y);if(a==null&&c==null)return 0;if(a==null)return 1;if(c==null)return -1;return (a<c?-1:a>c?1:0)*dir||(y.dl-x.dl);});}
function detail(m){
  const facts=[['Developer',m.d+(m.c?' · '+m.c:'')],['Released',m.rel?(m.rq==='repo'?m.rel.slice(0,7)+' (repository date)':m.rel):'—'],['Parameters',fp(m)+(m.a?' total, '+(+m.a)+'B active':'')],['Context',fctx(m.ctx)+(m.ctx?' tokens':'')],
    ['Memory at 4 / 8 / 16-bit',[4,8,16].map(q=>fgb(mem(m,q))).join(' / ')],['4-bit file',m.q4!=null?m.q4+' GB':'—'],
    ['Ollama',m.ol?(m.olc?m.ol+' (cloud only)':m.ol):'Not in the Ollama library'],['Hosted price (per 1M tokens)',m.pin!=null?price(m)+(m.pv?' · '+m.pv:''):'Not listed on OpenRouter'],
    ['Hugging Face likes',(m.lk||0).toLocaleString('en-CA')],['Access',m.g?'Gated: accept terms on Hugging Face':'Open download']];
  if(m.dims)facts.push(['Embedding size',Array.isArray(m.dims)?m.dims.join(', '):m.dims]);if(m.mx)facts.push(['Input limit',m.mx+' tokens']);
  if(m.lang)facts.push(['Languages',Array.isArray(m.lang)?m.lang.join(', '):m.lang]);if(m.rt!=null&&m.rt!=='')facts.push(['Real-time streaming',m.rt===true||m.rt==='yes'?'Yes':'No']);
  if(m.vc!=null&&m.vc!=='')facts.push(['Voice cloning',m.vc===true||m.vc==='yes'?'Yes':'No']);if(m.vid!=null)facts.push(['Video input',m.vid?'Yes':'No']);
  if(m.rs&&m.rs!=='n/a')facts.push(['Reasoning mode',{yes:'Yes',no:'No',hybrid:'Switchable'}[m.rs]||m.rs]);
  const scs=m.s.slice().sort((a,b)=>(B[a[0]].tab===st.tab?0:1)-(B[b[0]].tab===st.tab?0:1));
  return '<div class="os-det"><div class="os-det-grid">'+facts.map(f=>'<div><span>'+esc(f[0])+'</span>'+esc(f[1])+'</div>').join('')+'</div>'+
    (m.nt?'<h4>Good to know</h4><p style="font-size:14px;margin:0">'+esc(m.nt)+'</p>':'')+
    '<h4>Licence: '+esc(m.ln)+'</h4><p style="font-size:14px;margin:0">'+licChip(m)+' '+esc(m.lnote)+(m.lurl?' <a href="'+esc(m.lurl)+'" rel="noopener">Read the licence</a>':'')+'</p>'+
    '<h4>Benchmark results</h4>'+(scs.length?'<ul>'+scs.map(s=>'<li><strong>'+esc(B[s[0]].n)+'</strong>: '+fmt(+s[1],s[0])+(B[s[0]].hb?'':' (lower is better)')+' · '+esc(s[3])+(s[4]?' · '+esc(s[4]):'')+' · <a href="'+esc(s[2]||B[s[0]].url)+'" rel="noopener">source</a></li>').join('')+'</ul>':'<p style="font-size:14px">No maintainer-published result yet.</p>')+
    '<div class="os-links"><a href="https://huggingface.co/'+esc(m.r)+'" rel="noopener">Hugging Face page</a>'+(m.ol&&!m.olc?'<a href="https://ollama.com/library/'+esc(m.ol.split(':')[0])+'" rel="noopener">Ollama library</a>':'')+'</div></div>';
}
function table(){
  const rows=sorted(filtered()),b=st.bench,q=QZ();
  $('th-mem').textContent='Memory, '+q+'\u2011bit';
  const base=filtered(st.tab,true),all=base.length,hid=all-rows.length;
  if(B[b])for(const o of $('bench').options){const k=o.value;o.textContent=B[k].n+' ('+base.filter(m=>val(m,k)!=null).length+' with a result)';}
  $('count').innerHTML=esc(rows.length+(rows.length===1?' model':' models')+' · '+TL[st.tab])+(hid>0?'<span class="os-hid"> · '+hid+(hid===1?' more matches':' more match')+' but '+(hid===1?'has':'have')+' no '+esc(B[st.bench].n)+' result. <button type="button" class="gr-link" id="showall">Show them too</button></span>':'');
  document.querySelectorAll('#tasks [data-tab]').forEach(x=>{const n=filtered(x.dataset.tab,true).length,sp=x.querySelector('span');if(sp)sp.textContent=n;x.title=n+' models match the filters';});
  {const n=['f-lic','f-size','f-dev','f-rg'].filter(i=>$(i).value).length+['f-new','f-fit','f-ol','f-leg'].filter(i=>$(i).checked).length;$('ftoggle').textContent=n?'Filters ('+n+' on)':'Filters';}
  if(st.limit===20&&innerWidth<700)st.limit=10;
  const show=rows.slice(0,st.limit);
  $('tb').innerHTML=show.length?show.map((m,i)=>{const op=st.open===m.id;
    return '<tr class="os-row" tabindex="0" data-id="'+esc(m.id)+'" aria-expanded="'+op+'"><td class="os-rank">'+(i+1)+'</td><td><strong>'+esc(m.n)+'</strong><span class="os-sub os-meta"><span>'+esc(m.d)+(m.rel?' · '+esc(m.rel.slice(0,7)):'')+'</span>'+(m.nw?'<span class="os-tag new">new</span>':'')+(m.lg?'<span class="os-tag old">older</span>':'')+(m.g?'<span class="os-tag">gated</span>':'')+'</span></td>'+
    '<td class="num" data-l="Score">'+fmt(val(m,b),b)+'</td><td class="num" data-l="Parameters">'+fp(m)+(m.a?'<span class="os-sub">'+(+m.a)+'B active</span>':'')+'</td>'+
    '<td data-l="Licence">'+licChip(m)+'<span class="os-sub">'+esc(m.ln)+'</span></td><td class="num" data-l="Memory, '+q+'-bit">'+fgb(mem(m,q))+'</td><td class="num" data-l="Downloads">'+fdl(m.dl)+'</td>'+
    '<td class="os-run-cell" data-l="Run it">'+(m.ol?(m.olc?'<span class="os-dash">Ollama cloud only</span>':'<span class="os-yes">Ollama</span>'):'<span class="os-dash">No Ollama</span>')+(m.pin!=null?'<span>'+price(m)+'</span>':'')+'</td></tr>'+
    (op?'<tr class="os-det"><td colspan="8">'+detail(m)+'</td></tr>':'')}).join(''):(hid>0?'<tr><td colspan="8">None of the '+hid+' matching '+(hid===1?'model has':'models have')+' a result on '+esc(B[st.bench].n)+'. Choose another benchmark in "Rank by", or select "Show them too" above.</td></tr>':'<tr><td colspan="8">No models match these filters. Try clearing a filter.</td></tr>');
  $('more').hidden=rows.length<=st.limit;$('more').textContent='Show '+Math.min(50,rows.length-st.limit)+' more of '+(rows.length-st.limit);
  document.querySelectorAll('.ll-th').forEach(x=>x.setAttribute('aria-sort',x.dataset.sort===st.sort?'descending':'none'));$('sortm').value=st.sort;
}
function setTab(t,b){st.tab=t;st.bench=b||D.def_bench[t]||'';st.open=null;st.limit=20;st.sort=st.bench?'score':'dl';st.dir=0;tabs();bdesc();table();drawChart();}
$('tasks').addEventListener('click',e=>{const x=e.target.closest('[data-tab]');if(x)setTab(x.dataset.tab)});
$('bench').addEventListener('change',()=>{st.bench=$('bench').value;st.sort='score';st.dir=0;bdesc();table();drawChart()});
['q','f-lic','f-size','f-dev','f-rg','f-new','f-fit','f-ol','f-leg','f-sc'].forEach(id=>$(id).addEventListener('input',()=>{st.limit=20;table();if(st.ch!=='lic')drawChart()}));
$('f-clear').addEventListener('click',()=>{['q'].forEach(i=>$(i).value='');['f-lic','f-size','f-dev','f-rg'].forEach(i=>$(i).value='');['f-new','f-fit','f-ol','f-leg'].forEach(i=>$(i).checked=false);$('f-sc').checked=true;table();drawChart()});
$('more').addEventListener('click',()=>{st.limit+=50;table()});
$('count').addEventListener('click',e=>{if(e.target.id==='showall'){$('f-sc').checked=false;st.limit=20;table();drawChart();}});
$('sortm').addEventListener('change',()=>{st.sort=$('sortm').value;st.dir=0;table()});
document.querySelector('.os-table thead').addEventListener('click',e=>{const x=e.target.closest('[data-sort]');if(!x)return;if(st.sort===x.dataset.sort)st.dir=st.dir?-st.dir:1;else{st.sort=x.dataset.sort;st.dir=0}table()});
const tog=tr=>{st.open=st.open===tr.dataset.id?null:tr.dataset.id;table()};
$('tb').addEventListener('click',e=>{if(e.target.closest('a'))return;const tr=e.target.closest('tr.os-row');if(tr)tog(tr)});
$('tb').addEventListener('keydown',e=>{const tr=e.target.closest('tr.os-row');if(tr&&(e.key==='Enter'||e.key===' ')){e.preventDefault();tog(tr)}});
$('cards').addEventListener('click',e=>{const x=e.target.closest('[data-go]');if(!x)return;const p=x.dataset.go.split('|');clearOthers();$('f-fit').checked=false;$('f-sc').checked=true;setTab(p[0],p[1]);if(p[2]){const i=sorted(filtered()).findIndex(m=>m.id===p[2]);st.limit=Math.max(20,i+1);st.open=p[2];table();const tr=document.querySelector('#tb tr[aria-expanded=true]');if(tr){tr.scrollIntoView({behavior:'smooth',block:'center'});tr.focus({preventScroll:true});return}}$('explorer').scrollIntoView({behavior:'smooth'})});
$('morecards').addEventListener('click',()=>{const o=$('cards').classList.toggle('all');$('morecards').setAttribute('aria-expanded',o);$('morecards').textContent=o?'Show fewer jobs':'Show all '+D.cards.length+' jobs';if(!o)$('usecases').scrollIntoView()});$('morecards').textContent='Show all '+D.cards.length+' jobs';
$('ftoggle').addEventListener('click',()=>{const o=$('fbox').classList.toggle('open');$('ftoggle').setAttribute('aria-expanded',o)});

/* ---------- Charts ---------- */
const sv=$('sv');
document.querySelector('.os-chtabs').addEventListener('click',e=>{const x=e.target.closest('[data-ch]');if(!x)return;st.ch=x.dataset.ch;document.querySelectorAll('.os-chtabs .ll-tab').forEach(t=>t.setAttribute('aria-selected',t===x));drawChart()});
function drawChart(){
  const ch=st.ch,b=st.bench,bb=B[b];
  $('fig').hidden=ch==='lic';$('licbars').hidden=ch!=='lic';
  if(ch==='lic'){licBars();return}
  $('ch-title').textContent=ch==='mem'?'What more memory buys.':'Most popular versus best.';
  $('ch-desc').textContent=ch==='mem'?'Each point is a model, placed by its score and the memory it needs at the chosen precision. The line joins the models that no smaller model beats. The shaded band is your selected hardware.':'Each point is a model, placed by its score and its Hugging Face downloads in the last 30 days. Popular is not always best: look for high-scoring models few people have found yet.';
  $('ch-note').textContent=TL[st.tab]+' · ranked by '+(bb?bb.n:'')+' · follows the type, benchmark and filters chosen in the explorer above.';
  $('legend').innerHTML='<li><svg width="12" height="12" aria-hidden="true"><circle cx="6" cy="6" r="5" fill="#5E9E1F"/></svg>Free for commercial use</li><li><svg width="12" height="12" aria-hidden="true"><circle cx="6" cy="6" r="5" fill="#E0A229"/></svg>With conditions</li><li><svg width="12" height="12" aria-hidden="true"><circle cx="6" cy="6" r="5" fill="#C2453B"/></svg>Non-commercial</li>'+(ch==='mem'?'<li><svg width="22" height="12" aria-hidden="true"><path d="M1 10H11V3H21" fill="none" stroke="#0B2A5A" stroke-width="2"/></svg>Best for its size</li>':'');
  const W=sv.clientWidth,Ht=sv.clientHeight;if(!W)return;
  if(!bb){$('ch-note').textContent=TL[st.tab]+' · no independent benchmark to plot. Choose another model type in the explorer above.';$('legend').innerHTML='';sv.innerHTML='<text x="'+W/2+'" y="'+Ht/2+'" text-anchor="middle" font-size="15" fill="#5A6475">No scores to plot for this type.</text>';return}
  const pts=filtered().map(m=>({m,x:ch==='mem'?mem(m):m.dl,y:val(m,b)})).filter(p=>p.x!=null&&p.x>0&&p.y!=null);
  if(!pts.length){sv.innerHTML='<text x="'+W/2+'" y="'+Ht/2+'" text-anchor="middle" font-size="15" fill="#5A6475">No models with a result match these filters.</text>';return}
  const sm=W<560,pl=sm?44:62,pr=sm?14:24,pt=20,pb=sm?40:52;
  let x0=Math.min(...pts.map(p=>p.x)),x1=Math.max(...pts.map(p=>p.x));x0=Math.pow(10,Math.floor(Math.log10(x0)*2)/2);x1=Math.pow(10,Math.ceil(Math.log10(x1)*2)/2);if(x1<=x0)x1=x0*10;
  let y0=Math.min(...pts.map(p=>p.y)),y1=Math.max(...pts.map(p=>p.y));const pad=(y1-y0)*0.08||1;y0-=pad;y1+=pad;
  const X=v=>pl+(Math.log10(v)-Math.log10(x0))/(Math.log10(x1)-Math.log10(x0))*(W-pl-pr);
  const Y=v=>bb.hb?pt+(y1-v)/(y1-y0)*(Ht-pt-pb):pt+(v-y0)/(y1-y0)*(Ht-pt-pb);
  let s='';
  if(ch==='mem'){const H=HW(),hx=Math.min(Math.max(X(H),pl),W-pr);if(H>x0)s+='<rect x="'+pl+'" y="'+pt+'" width="'+(hx-pl)+'" height="'+(Ht-pt-pb)+'" fill="#8DC63F" opacity=".13"/><text x="'+(hx-pl<80?hx+6:hx-6)+'" y="'+(pt+14)+'" text-anchor="'+(hx-pl<80?'start':'end')+'" font-size="12" fill="#4D7F12">fits '+H+' GB</text>';}
  const yt=[];const step=niceStep((y1-y0)/5);for(let v=Math.ceil(y0/step)*step;v<=y1;v+=step)yt.push(+v.toFixed(6));
  yt.forEach(v=>{s+='<line x1="'+pl+'" x2="'+(W-pr)+'" y1="'+Y(v)+'" y2="'+Y(v)+'" stroke="#E4E1D8"/><text x="'+(pl-8)+'" y="'+(Y(v)+4)+'" text-anchor="end" font-size="12" fill="#5A6475">'+fmt(v,b)+'</text>'});
  for(let e=Math.ceil(Math.log10(x0));e<=Math.floor(Math.log10(x1));e++){const v=Math.pow(10,e);const lab=ch==='mem'?(v<1?v+' GB':v.toLocaleString('en-CA')+' GB'):fdl(v);s+='<line x1="'+X(v)+'" x2="'+X(v)+'" y1="'+pt+'" y2="'+(Ht-pb)+'" stroke="#EEEBE4"/><text x="'+X(v)+'" y="'+(Ht-pb+18)+'" text-anchor="middle" font-size="12" fill="#5A6475">'+lab+'</text>'}
  if(!sm)s+='<text x="'+((pl+W-pr)/2)+'" y="'+(Ht-8)+'" text-anchor="middle" font-size="12" fill="#5A6475">'+(ch==='mem'?'Memory needed at '+QZ()+'-bit (log scale)':'Hugging Face downloads, last 30 days (log scale)')+'</text>';
  let fr=[];if(ch==='mem'){const so=pts.slice().sort((a,c)=>a.x-c.x);let best=null;so.forEach(p=>{if(best==null||(bb.hb?p.y>best:p.y<best)){best=p.y;fr.push(p)}});
    s+='<path d="'+fr.map((p,i)=>(i?'H'+X(p.x).toFixed(1)+'V'+Y(p.y).toFixed(1):'M'+X(p.x).toFixed(1)+' '+Y(p.y).toFixed(1))).join('')+'" fill="none" stroke="#0B2A5A" stroke-width="2"/>';}
  const col={ok:'#5E9E1F',cond:'#E0A229',no:'#C2453B'};const frs=new Set(fr);
  pts.forEach(p=>{s+='<circle cx="'+X(p.x).toFixed(1)+'" cy="'+Y(p.y).toFixed(1)+'" r="'+(frs.has(p)?6:5)+'" fill="'+col[p.m.lc]+'" fill-opacity="'+(frs.has(p)||ch==='dl'?0.95:0.55)+'" stroke="#fff" stroke-width="1.2"><title>'+esc(p.m.n+' · '+fmt(p.y,b)+' · '+(ch==='mem'?fgb(p.x):fdl(p.x)+' downloads'))+'</title></circle>'});
  const order=pts.slice().sort((a,c)=>(frs.has(c)-frs.has(a))||(bb.hb?c.y-a.y:a.y-c.y));const placed=[];const maxL=sm?6:16;let nL=0;
  order.forEach(p=>{if(nL>=maxL)return;const cx=X(p.x),cy=Y(p.y),lw=Math.min(p.m.n.length,24)*6.6,left=cx>W*0.62;const lx=left?cx-4-lw:cx+4,ly=cy-10;
    if(lx<pl||lx+lw>W-pr+2||ly<pt+4)return;if(placed.some(q=>lx<q[0]+q[2]&&lx+lw>q[0]&&Math.abs(ly-q[1])<14))return;placed.push([lx,ly,lw]);nL++;
    s+='<text x="'+(left?cx-4:cx+4).toFixed(1)+'" y="'+ly.toFixed(1)+'" text-anchor="'+(left?'end':'start')+'" font-size="12" fill="#0B2A5A" paint-order="stroke" stroke="#fff" stroke-width="3">'+esc(p.m.n.length>24?p.m.n.slice(0,23)+'…':p.m.n)+'</text>'});
  sv.innerHTML=s;
}
function niceStep(r){const p=Math.pow(10,Math.floor(Math.log10(r)));const f=r/p;return (f<1.5?1:f<3?2:f<7?5:10)*p}
function licBars(){
  $('ch-title').textContent='Who allows commercial use.';
  $('ch-desc').textContent='The 20 developers with the most models in the database, across every model type, split by licence. "With conditions" covers user or revenue caps, use policies, attribution rules and regional limits.';
  $('ch-note').textContent='All model types. Bars show model counts.';
  $('legend').innerHTML='<li><svg width="12" height="12" aria-hidden="true"><rect width="12" height="12" fill="#5E9E1F"/></svg>Free for commercial use</li><li><svg width="12" height="12" aria-hidden="true"><rect width="12" height="12" fill="#E0A229"/></svg>With conditions</li><li><svg width="12" height="12" aria-hidden="true"><rect width="12" height="12" fill="#C2453B"/></svg>Non-commercial</li>';
  const by={};M.forEach(m=>{(by[m.d]=by[m.d]||{ok:0,cond:0,no:0,n:0});by[m.d][m.lc]++;by[m.d].n++});
  const top=Object.entries(by).sort((a,b)=>b[1].n-a[1].n||a[0].localeCompare(b[0])).slice(0,20),mx=top[0][1].n;
  $('licbars').innerHTML=top.map(([d,v])=>'<div class="os-lb"><span>'+esc(d)+'</span><span class="bar" style="width:'+(v.n/mx*100).toFixed(1)+'%" role="img" aria-label="'+esc(d+': '+v.ok+' free, '+v.cond+' with conditions, '+v.no+' non-commercial')+'">'+['ok','cond','no'].map(k=>v[k]?'<i class="c-'+k+'" style="width:'+(v[k]/v.n*100).toFixed(1)+'%"></i>':'').join('')+'</span><span class="n">'+v.n+'</span></div>').join('');
}
const ro=new ResizeObserver(()=>{if(st.ch!=='lic')drawChart()});ro.observe(sv);

/* ---------- Benchmark table ---------- */
$('btable').innerHTML=D.tabs.map(t=>{const ks=Object.keys(B).filter(k=>B[k].tab===t[0]);if(!ks.length)return '';
  return '<tr class="os-grp"><th scope="colgroup" colspan="4">'+esc(t[1])+'</th></tr>'+ks.map(k=>{const b=B[k],n=M.filter(m=>val(m,k)!=null).length;
  return '<tr><td data-l="">'+esc(b.n)+'</td><td>'+esc(b.me)+(b.hb?'':' Lower is better.')+(b.cv?' <em>'+esc(b.cv)+'</em>':'')+'</td><td class="num">'+n+'</td><td><a href="'+esc(b.url)+'" rel="noopener">'+esc(b.mt)+'</a><span class="os-sub">'+esc(b.asof)+'</span></td></tr>'}).join('')}).join('');
/* ---------- Jump links: mark the section in view ---------- */
{const L=[...document.querySelectorAll('.os-jump a')],T=L.map(a=>$(a.hash.slice(1)));let tick=0;
const mark=()=>{tick=0;let c=-1;T.forEach((s,i)=>{if(s.getBoundingClientRect().top<200)c=i});L.forEach((a,i)=>{if(i===c){if(!a.hasAttribute('aria-current')){a.setAttribute('aria-current','true');const w=a.parentNode;w.scrollLeft=a.offsetLeft-w.offsetLeft-24}}else a.removeAttribute('aria-current')})};
addEventListener('scroll',()=>{if(!tick)tick=requestAnimationFrame(mark)},{passive:true});mark();}


/* ---------- Phone layout: label each cell with its column heading ---------- */
function labelCells(root){for(const t of (root||document).querySelectorAll('table.os-stack')){const hs=[...t.tHead.rows[0].cells].map(c=>c.textContent.trim());
  for(const r of t.tBodies[0].rows){let i=0;for(const c of r.cells){if(!c.dataset.l)c.dataset.l=hs[i]||'';i+=c.colSpan}}}}
const lo=new MutationObserver(()=>labelCells());lo.observe(document.querySelector('main'),{childList:true,subtree:true});
cards();tabs();bdesc();run();labelCells();
}
