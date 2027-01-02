"use strict";
(() => {
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>Array.from(r.querySelectorAll(s));
const fmt=(v,n=7)=>{if(!Number.isFinite(v))return '—';if(v===0)return '0';return Math.abs(v)>=1e5||Math.abs(v)<1e-3?v.toExponential(n-1).replace(/0+e/,'e').replace(/\.e/,'e'):Number(v.toPrecision(n)).toString()};
const html=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const menu=JSON.parse($('#menu-data').textContent);
const store={get(k){try{return localStorage.getItem(k)}catch{return null}},set(k,v){try{localStorage.setItem(k,v)}catch{}}};
const theme=$('#theme');const saved=store.get('chemeverse:theme');if(saved)document.documentElement.dataset.theme=saved;
theme.setAttribute('aria-pressed',String(saved==='dark'));
theme.onclick=()=>{const t=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=t;store.set('chemeverse:theme',t);theme.setAttribute('aria-pressed',String(t==='dark'))};
const search=$('#search-dialog'), searchField=$('#search');
function results(){const v=searchField.value.toLowerCase().trim();$('#search-results').innerHTML=menu.filter(m=>(m.code+' '+m.title).toLowerCase().includes(v)).map(m=>'<li><a href="'+html(m.url)+'">'+html(m.code+' · '+m.title)+'</a></li>').join('')||'<li>No matching lessons.</li>'}
$('#search-open').onclick=()=>{search.showModal();results();searchField.focus()};searchField.oninput=results;
$$('[data-close]').forEach(b=>b.onclick=()=>b.closest('dialog').close());
let zoom=1;function applyZoom(){const s=$('#zoom-figure svg');if(s)s.style.width=(zoom*100)+'%'};$('#zoom-in').onclick=()=>{zoom=Math.min(3,zoom+.5);applyZoom()};$('#zoom-out').onclick=()=>{zoom=Math.max(1,zoom-.5);applyZoom()};$$('.figurebody svg[role=img]').forEach(svg=>{svg.setAttribute('tabindex','0');svg.setAttribute('aria-label',(svg.getAttribute('aria-label')||'Concept illustration')+' · Press Enter to enlarge');let open=()=>{zoom=svg.closest(".process-sheet,.sensitivity") && innerWidth<620 ? Math.min(3,800/innerWidth):1;$('#zoom-figure').replaceChildren(svg.cloneNode(true));$('#image-dialog').showModal();applyZoom();$("#zoom-figure").scrollTo(0,0)};svg.onclick=open;svg.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open()}}});
const qaMode=window.name==='tea-qa'&&window.parent!==window;
// Match the ChemEverse study record without replacing another track's entries.
const studyKey='chemeverse:study:v1',doneKey='chemeverse:done:v1';
const slug=n=>'tea-'+String(n).padStart(2,'0');
function readStudy(){
 const record=JSON.parse(store.get(studyKey)||'{}');
 if(!record||typeof record!=='object'||Array.isArray(record))throw Error('Invalid study record');
 const x={version:1,recent:[],bookmarks:[],attempts:[],...record};
 if(![x.recent,x.bookmarks,x.attempts].every(Array.isArray))throw Error('Invalid study list');
 return x;
}
function readDone(){
 const x=JSON.parse(store.get(doneKey)||'[]');
 if(!Array.isArray(x))throw Error('Invalid completion list');
 return x;
}
function changeStudy(change){
 if(qaMode)return false;
 try{const record=readStudy();change(record);const v=JSON.stringify(record);store.set(studyKey,v);return store.get(studyKey)===v}catch{return false}
}
function getSet(key){
 try{
  const list=qaMode?[]:key==='tea-completed'?readDone():readStudy().bookmarks;
  return new Set(list.filter(x=>typeof x==='string'&&/^tea-(0[1-9]|1[0-9]|20)$/.test(x)).map(x=>Number(x.slice(4))));
 }catch{return new Set()}
}
const completed=getSet('tea-completed'),bookmarks=getSet('tea-bookmarks');
const no=Number(document.body.dataset.lesson);
const done=$('#done'),bookmark=$('#bookmark'),side=$('.side');
function showState(){
 if(side){
  $('#tcount').textContent=completed.size+'/20';
  $('#tbar').style.width=completed.size*5+'%';
  $('.tprog .bar').setAttribute('aria-valuenow',completed.size);
  $$('.side li[data-number]').forEach(li=>{
   const n=+li.dataset.number,ok=completed.has(n),saved=bookmarks.has(n);
   li.classList.toggle('done',ok);li.classList.toggle('bookmarked',saved);
   $('a',li).setAttribute('aria-label',li.textContent+(ok?', completed':'')+(saved?', bookmarked':''));
  });
  done.setAttribute('aria-pressed',completed.has(no));done.textContent=completed.has(no)?'Lesson complete · undo':'Mark lesson complete';
  bookmark.setAttribute('aria-pressed',bookmarks.has(no));bookmark.textContent=bookmarks.has(no)?'Bookmarked':'Bookmark';
 }
 if($('#course-progress')){
  $('#course-progress').textContent=completed.size+' of 20 lessons completed';
  $$('[data-complete]').forEach(v=>v.textContent=completed.has(+v.dataset.complete)?'✓':'');
  const saved=menu.filter((m,i)=>bookmarks.has(i+1));
  $('#saved-panel').innerHTML='<h3>My learning</h3>'+(saved.length?'<ul class="saved-list">'+saved.map(m=>'<li><a href="'+html(m.url)+'">'+html(m.code+' · '+m.title)+'</a></li>').join('')+'</ul>':'<p class="note">Bookmark a lesson to find it here on this device.</p>');
 }
}
function toggle(set,key){
 const id=slug(no),add=!set.has(no);
 const revised=entries=>add?[id,...entries.filter(x=>x!==id)]:entries.filter(x=>x!==id);
 let ok=false;
 if(!qaMode){
  if(key==='tea-bookmarks')ok=changeStudy(x=>x.bookmarks=revised(x.bookmarks));
  else try{
    const v=JSON.stringify(revised(readDone()));
    store.set(doneKey,v);ok=store.get(doneKey)===v;
  }catch{}
 }
 if(add)set.add(no);else set.delete(no);
 showState();return ok
}
if(side&&no)changeStudy(x=>x.recent=[slug(no),...x.recent.filter(v=>v!==slug(no))].slice(0,12));
showState();
if(side){
 done.onclick=()=>{const saved=toggle(completed,'tea-completed');$('#done-state').textContent=saved?(completed.has(no)?'Completed. Saved in this browser.':'Completion removed.'):'Updated for this page only.'};
 bookmark.onclick=()=>{if(!toggle(bookmarks,'tea-bookmarks'))bookmark.title='Updated for this page only.'};
 const list=$('.side-list'),groups=$$('.side-list>details'),cur=$('[aria-current=page]',side),small=matchMedia('(max-width:900px)');
 const key='tea-side-v2';let restored;
 try{if(!qaMode)restored=JSON.parse(sessionStorage.getItem(key))}catch{}
 if(restored)groups.forEach((g,i)=>{g.open=g.classList.contains('here')||!restored.closed.includes(i)});
 function saveNav(){if(qaMode)return;try{sessionStorage.setItem(key,JSON.stringify({top:side.scrollTop,closed:groups.flatMap((g,i)=>g.open?[]:[i])}))}catch{}}
 function reveal(){if(small.matches||!cur)return;
  const a=cur.getBoundingClientRect(),b=side.getBoundingClientRect();
  if(a.top<b.top||a.bottom>b.bottom)side.scrollTop+=a.top-b.top-side.clientHeight/3;
 }
 function layout(){list.open=!small.matches;if(!small.matches){$('.here',side).open=true;requestAnimationFrame(reveal)}}
 layout();small.addEventListener('change',layout);
 if(restored&&!small.matches)side.scrollTop=restored.top;
 document.fonts.ready.then(reveal);
 window.addEventListener('pagehide',saveNav);
 side.addEventListener('click',e=>{if(e.target.closest('a'))saveNav()});
 const outline=$('.toc ol');outline.replaceChildren();
 const links=[];
 function entry(target,label,sub){
  const li=document.createElement('li'),a=document.createElement('a');a.href='#'+target.id;a.textContent=label;
  if(sub)a.className='sub';li.append(a);outline.append(li);links.push([target,a]);
 }
 $$('.part').forEach(sec=>{
  entry(sec,$('h2',sec).textContent.split(' · ')[0],false);
  $$(':scope > h3,:scope > .case-panel > h3,:scope > .comparison > h3',sec).forEach((h,j)=>{
   if(h.closest('.case-panel'))h=h.closest('.case-panel');
   if(!h.id)h.id=sec.id+'-item-'+(j+1);
   entry(h,h.matches('.case-panel')?$('h3',h).textContent:h.textContent,true)
  })
 });
 let active;
 function track(){
  const item=links.filter(([t])=>t.getBoundingClientRect().top<=130).at(-1)||links[0];
  if(item===active)return;
  if(active){active[1].classList.remove('on');active[1].removeAttribute('aria-current')}
  active=item;const a=item[1];a.classList.add('on');a.setAttribute('aria-current','location');
  const el=$('.toc'),r=a.getBoundingClientRect(),box=el.getBoundingClientRect();if(r.top<box.top||r.bottom>box.bottom)el.scrollTop+=r.top-box.top-el.clientHeight/3;
 }
 addEventListener('scroll',track,{passive:true});track();
}
function refreshProgress(){
 if(qaMode)return;
 for(const [set,key] of [[completed,'tea-completed'],[bookmarks,'tea-bookmarks']]){set.clear();getSet(key).forEach(i=>set.add(i))}
 showState()
}
addEventListener('pageshow',refreshProgress);addEventListener('storage',refreshProgress);
// A five-way comparison needs a break inside the list on a phone.
const routeComparisons=[];
function wrapRouteComparison(tex){
 const prefix=String.raw`\operatorname{max}\left(0, `;
 if(!tex.startsWith(prefix))return null;
 const close=String.raw`\right)`;
 const end=tex.lastIndexOf(close);
 // Keep the weighted gain and loss together as two rows on narrow screens.
 const decision=tex.slice(prefix.length,end);
 const loss=decision.indexOf(String.raw`-\left(1-`);
 if(loss>0 && !decision.includes(', ')){
  return String.raw`\begin{gathered}\max\left(0,\begin{aligned}&`+
   decision.slice(0,loss)+String.raw`\\&`+decision.slice(loss)+
   String.raw`\end{aligned}\right)\\`+tex.slice(end+close.length)+String.raw`\end{gathered}`;
 }
 const values=tex.slice(prefix.length,end).split(', ').map(v=>v.replace(/^\\left\((-?\d+(?:\.\d+)?)\\right\)$/,'$1'));
 if(values.length!==4||!values.every(v=>/^-?\d+(?:\.\d+)?$/.test(v)))return null;
 return '\\begin{gathered}\\max\\{0,\\,'+values.slice(0,2).join(',\\,')+',\\\\'+values.slice(2).join(',\\,')+'\\}\\\\'+tex.slice(end+close.length)+'\\end{gathered}';
}
if(window.katex)for(const el of $$('.mathblock .tex.display')){
 const compact=wrapRouteComparison(el.dataset.tex);
 if(compact)routeComparisons.push({el,compact,small:false});
}
function fitRouteComparisons(){
 for(const item of routeComparisons){
  const width=item.el.closest('.mathblock').clientWidth||document.documentElement.clientWidth;
  if(!width||item.small===(width<520))continue;
  item.small=width<520;
  katex.render(item.small?item.compact:item.el.dataset.tex,item.el,{displayMode:true,throwOnError:true,strict:false});
 }
}

function mathFit(){
 fitRouteComparisons();
 const rows=$$('.mathblock').map(box=>[box,$('.katex-display',box)]).filter(([,d])=>d);
 for(const [,d] of rows)d.style.fontSize='';
 const sizes=rows.map(([box,disp])=>{
  const w=box.clientWidth-16;if(w<=0)return 1;
  const longest=Math.max(1,...$$('.katex-html .katex-base,.katex-html .base',disp).map(b=>b.getBoundingClientRect().width));
  return Math.min(1,w/longest*.97)
 });
 rows.forEach(([,d],i)=>{if(sizes[i]<1)d.style.fontSize=sizes[i]+'em'})
}
if($('.lesson')&&window.ResizeObserver){let last=0;new ResizeObserver(entries=>{const w=entries[0].contentRect.width;if(last!==w){last=w;queueFit()}}).observe($('.lesson'))}
if(window.katex){$$('.tex').forEach(el=>{try{katex.render(el.dataset.tex,el,{displayMode:el.classList.contains('display'),throwOnError:true,strict:false})}catch(e){el.classList.add('math-error');el.title=e.message;console.error('Math parse:',e.message)}})}
let pendingFit;
function queueFit(){cancelAnimationFrame(pendingFit);pendingFit=requestAnimationFrame(mathFit)}
// Fit before first paint and on disclosure, even in a throttled background tab.
if($('.mathblock')){
 mathFit();
 document.fonts?.ready.then(mathFit);
 window.addEventListener('resize',queueFit);
 const opened=new MutationObserver(records=>{
  if(records.some(r=>r.target.open && r.target.querySelector('.mathblock')))mathFit();
 });
 $$('details').forEach(d=>opened.observe(d,{attributes:true,attributeFilter:['open']}));
}
$$('.sx-expand').forEach(b=>b.onclick=()=>b.closest('figure').querySelector('.figurebody svg[role=img]').dispatchEvent(new MouseEvent('click')));
if(!$('#model-data'))return;
const d=JSON.parse($('#model-data').textContent);
const model=new Function('v',d.js);
let values=d.a.slice(),ref=null,axis=d.x,metric=d.metric,count=401,overlay=false,chartScale=null,inspectValue=d.a[d.x],mapX=d.guided.x,mapY=d.inputs.findIndex((_,i)=>i!==d.guided.x),mapState=null;
const ax=$('#axis'),met=$('#metric'),res=$('#resolution'),ins=$('#inspect');
function curve(v,x,n){const i=d.inputs[x];return Array.from({length:n},(_,j)=>{const xx=j===n-1?i[3]:i[2]+(i[3]-i[2])*j/(n-1),vv=v.slice();vv[x]=xx;return [xx,model(vv)]})}
// Resolve round-off relative to the plotted quantity, including SI values much smaller than 1.
function same(a,b){return Math.abs(a-b)<=1e-12*Math.max(Math.abs(a),Math.abs(b))}
// A display policy for instructional values, separate from model and export precision.
const shortName=t=>t.slice(0,t.lastIndexOf(' ('));
const unitOf=t=>t.slice(t.lastIndexOf(' (')+2,-1);
const inputName=j=>shortName(d.inputs[j][1]);
const resultName=j=>shortName(d.steps[j][1]);
function inputPlaces(j){
 const [key,label]=d.inputs[j],u=unitOf(label);
 if(no===7&&key==='n')return 2;
 if(u==='fraction'||u==='$/kWh'||u==='t CO₂e/MWh'||u==='CAD/USD'||u==='1')return 3;
 if(u==='kWh/t feed')return 0;
 return 2;
}
function pretty(v,n){
 const s=v.toFixed(n);return +s===0&&v!==0?Number(v.toPrecision(3)).toString():s;
}
function inputText(j,v){
 const n=inputPlaces(j);
 return n===0&&v%1?pretty(v,2):pretty(v,n);
}
function inputStep(j,v){
 const i=d.inputs[j];
 return Math.max(i[2],Math.min(i[3],+v.toFixed(inputPlaces(j))));
}
function pct(v,open=false){
 const t=pretty(100*v,1);
 if(v>0&&v<.001&&100*v<.05)return '<0.1%';
 if((v<1||open)&&t==='100.0')return '>99.9%';
 return t+'%';
}
function probability(j){return (no===2&&(j===2||j===3))||(no===14&&j===5)}
function capacityWarning(v){
 if(no!==13||v[1]<=120*v[3]+1e-9)return '';
 const required=100*v[1]/(160*v[3]);
 return 'Capacity shortfall. At 75% yield the plant can deliver '+pretty(120*v[3],2)+' t/y. To sell '+inputText(1,v[1])+' t/y the plant needs '+(required.toFixed(2)==='75.00'?'more than 75':pretty(required,2))+'% yield. The capital ceiling assumes those sales and is hypothetical until the plant can deliver them.';
}
function priceLabel(n,u){
 // A price is in dollars. Keep model coordinates in thousands on explicitly scaled axes.
 if(!u.startsWith('$/'))return n+' '+u;
 return (n[0]==='-'?'−$'+n.slice(1):'$'+n)+u.slice(1);
}
function inputWithUnits(j,v){
 const u=unitOf(d.inputs[j][1]);
 if(u.startsWith('$/'))return priceLabel(inputText(j,v),u);
 return inputText(j,v)+(u==='fraction'?' ('+pct(v)+')':u==='1'?'':' '+u);
}
function resultText(j,v){
 if((no===4&&j===5&&Math.abs(v)<1e-12)||(no===16&&(j===4||j===5)&&Math.abs(v)<1e-10))return '0';
 const u=unitOf(d.steps[j][1]);
 if(v===0)return '0';
 if(probability(j)&&v>=.9995)return '>0.999';
 if(Math.abs(v)<1e-6)return v.toExponential(2);
 if(u==='$/good part')return v.toPrecision(4);
 if(u==='fraction'&&Math.abs(v)<1&&Math.abs(+v.toFixed(3))===1)return v>0?'<1.000':'>−1.000';
 let n=['times','fraction','1','g/good part','t CO₂e/t','y'].includes(u)?3:u==='1/y'?5:2;
 if(Math.abs(v)<Math.pow(10,1-n))return v.toPrecision(3);
 return pretty(v,n);
}
function amount(j,v){
 const u=unitOf(d.steps[j][1]);
 if(u.startsWith('$/'))return priceLabel(resultText(j,v),u);
 return resultText(j,v)+(u==='fraction'?' (fraction)':u==='1'?'':' '+u);
}
const deps=new Map(d.inputs.map((row,j)=>[row[0],new Set([j])]));
const dependencies=d.steps.map(([k,,,expression])=>{
 const indices=new Set();
 for(const word of expression.match(/[A-Za-z_][A-Za-z_0-9]*/g)||[])for(const i of deps.get(word)||[])indices.add(i);
 deps.set(k,indices);return indices;
});
const favoured={
 1:{vv:'delta',b:'delta',r:'delta'},2:{n:'lots'},5:{h:'net',vv:'net'},
 10:{r:'pv'},11:{p:'gap'},12:{k:'gap'},13:{c:'margin'},15:{p:'value'},
 17:{r:'lic',b:'toll',t:'toll'},18:{b:'slack'},20:{g:'demo',h:'demo'}
};
let previous=null,adjusted=-1,holdRange=null,compareMode=true;
const lab=$('#simulation .lab'), live=$('#live-plot');
const inputTips=[];
const about=document.createElement('details');
about.className='lab-help';about.innerHTML='<summary>How to read changes and rounding</summary><p>Move the horizontal input to select another point on the same curve. Changing another input can move the whole curve, affect only part of it, or change a different result. The hollow ring is the inspector. Move it to explore without changing the operating case.</p><p>Compare keeps the previous setting visible and widens the scale only when needed. Auto-fit redraws the vertical scale around the current curves. An example overlay or saved reference replaces the dashed comparison curve. The CSV contains the operating sweep and any explicit comparisons. Use Save reference to keep a case through several edits.</p><p>Prices per kilogram normally show cents, fractions show three decimals and small costs per part use four significant figures. Extra digits keep small changes visible. These are display conventions for the exercise, not measurement uncertainties. Select a number field to see its stored value. Calculations and CSV data use unrounded model results.</p>';
lab.querySelector('h3 + p').after(about);
live.insertAdjacentHTML('beforebegin','<div class="view-mode"><span>Vertical scale</span><button class="ghost" id="compare-y" aria-pressed="true">Compare</button><button class="ghost" id="auto-y" aria-pressed="false">Auto-fit</button></div>');
live.insertAdjacentHTML('afterend','<div id="effect" aria-live="polite" aria-atomic="true"></div>');
$('#inspect').previousElementSibling.textContent='Inspect the curve without changing the inputs';
$('#inspected').insertAdjacentHTML('afterend','<button class="ghost" id="inspect-current">Return to current point</button>');
const readout=$('#readout');
readout.insertAdjacentHTML('afterend','<details class="lab-help"><summary>View unrounded results</summary><div id="raw-values"></div></details>');
d.inputs.forEach((i,j)=>{
 const row=$('#range-'+j).parentElement;
 const tip=document.createElement('div');tip.className='input-role';row.nextElementSibling.after(tip);inputTips.push(tip);
});
function begin(j){
 previous=values.slice();adjusted=j;
}
function forget(){
 previous=null;adjusted=-1;holdRange=null;
}
function newAxes(){holdRange=null;render()}
function setMode(v){
 compareMode=v;$('#compare-y').setAttribute('aria-pressed',String(v));$('#auto-y').setAttribute('aria-pressed',String(!v));holdRange=null;render()
}
$('#compare-y').onclick=()=>setMode(true);
$('#auto-y').onclick=()=>setMode(false);
$('#inspect-current').onclick=()=>{ins.value=values[axis];updateInspect()};
function tickScale(min,max,stable,x,m){
 const id=x+'/'+m;
 if(stable&&holdRange?.id===id){
  if(min>=holdRange.lo&&max<=holdRange.hi)return holdRange;
  min=Math.min(min,holdRange.min);max=Math.max(max,holdRange.max);
 }
 const pad=same(min,max)?(Math.abs(min)*.1||1):(max-min)*.04;
 const a=min-pad,b=max+pad,raw=(b-a)/5,power=10**Math.floor(Math.log10(raw));
 const step=[1,2,2.5,5,10].find(t=>t*power>=raw*.9999999)*power;
 const li=min>=0?Math.max(0,Math.floor(a/step)):Math.floor(a/step),hi=max<=0&&min<0?Math.min(0,Math.ceil(b/step)):Math.ceil(b/step);
 const count=hi-li;
 const scale={id,min,max,lo:li*step,hi:hi*step,ticks:Array.from({length:count+1},(_,i)=>(li+i)*step)};
 if(stable)holdRange=scale;
 return scale;
}
function tickLabels(ticks){
 for(let digits=3;digits<=12;digits++){
  const a=ticks.map(v=>fmt(v,digits));
  if(new Set(a).size===a.length)return a;
 }
 return ticks.map(String);
}
function changed(v,w){return Math.abs(v-w)>1e-11*Math.max(1e-10,Math.abs(v),Math.abs(w))}
function activeOutput(j){
 const input=d.inputs[j],trial=values.slice(),out=current();
 const vs=[input[2],(input[2]+input[3])/2,input[3],previous?.[j]??values[j]].map(x=>{trial[j]=x;return model(trial)});
 const varying=d.steps.map((s,k)=>dependencies[k].has(j)&&vs.some(z=>changed(z[k],out[k])));
 const wanted=d.steps.findIndex(s=>s[0]===favoured[no]?.[input[0]]);
 if(wanted>=0&&varying[wanted])return wanted;
 if(varying[d.metric])return d.metric;
 return varying.findIndex(Boolean);
}
function changeLabel(k,after,before){
 const delta=after-before;
 if(!changed(after,before))return 'No change';
 const sign=delta>0?'+':'';
 if(unitOf(d.steps[k][1])==='fraction')return sign+pretty(100*delta,2)+' percentage points';
 return sign+amount(k,delta);
}
function unchangedReason(j){
 const key=d.inputs[j][0];
 if(metric!==d.metric)return '';
 if(no===2&&key==='n')return 'The lot rate changes the number of expected releases. It leaves the probability of passing both tests for any one lot unchanged.';
 if(no===5&&['h','vv'].includes(key))return 'The premium compares the installed costs of four dryers and one dryer. Outage hours and lost margin determine how much production the extra trains can protect each year. Compare that annual benefit with the annual capital charge.';
 if(no===10&&key==='r')return 'The discount rate changes the value today of a future cash flow. The amount collected or spent in the operating year stays the same.';
 if(no===11&&key==='p')return 'The required price comes from costs, capital recovery and saleable tonnes. The actual price is compared with that threshold. Follow the annual excess to see whether the offer covers the requirement.';
 if(no===12&&key==='k')return 'Actual coverage divides cash available by debt service. The lender’s minimum sets the target. Adjusting the target changes the cash shortfall while actual coverage stays fixed.';
 if(no===13&&key==='c')return 'The ceiling comes from annual operating surplus and the recovery factor. The proposed investment is compared with that ceiling. A higher quote leaves less money for feed after capital recovery.';
 if(no===15&&key==='p')return 'Abatement cost divides extra production cost by emissions avoided. A carbon value sets the payment for those avoided emissions. It changes the net benefit, while the engineering cost stays fixed.';
 if(no===19&&key==='a'&&axis===0&&Math.min(values[j],previous[j])>=Math.max(values[1],values[2]))return 'Both supply settings cover the call-off rate and the eligible minimum. More supply earns no additional payment. Try a supply rate below '+inputWithUnits(3,Math.max(values[1],values[2]))+' to see where the contract begins to bind.';
 if(no===10&&key==='tax'&&model(values)[2]<=0)return 'Taxable income is zero or negative. This model gives no immediate tax credit for losses. Raise the net price until operating income turns positive and then change the tax rate again.';
 if(no===7&&key==='r'&&values[0]===1)return 'The first unit has zero doublings. Any learning ratio raised to the power zero gives one. Select unit 32 and repeat the price comparison after five doublings.';
 return '';
}
function explain(pts,prior,o){
 const panel=$('#effect'),j=adjusted,has=previous&&j>=0&&changed(values[j],previous[j]);
 const y=resultName(metric),x=inputName(axis),flat=pts.every(p=>!changed(p[1][metric],pts[0][1][metric]));
 const before=has?model(previous):null;
 const name=j>=0?inputName(j):'';
 const relevant=has&&dependencies[metric].has(j);
 const differs=has&&axis!==j&&pts.some((p,i)=>changed(p[1][metric],prior[i][1][metric]));
 let title='',reason='',extra='',suggestion=-1,driver=j;

 if(!has){
  title=flat?'Why is the line flat?':'Try moving '+x.toLowerCase();
  reason=flat?(dependencies[metric].has(axis)?'The current settings keep '+y+' constant throughout the sampled range. A limit or a zero term can mask an effect.':x+' does not enter the calculation of '+y+'. Choose another result to see its effect.'):'The chart already tests every horizontal setting along the curve. The filled marker locates your operating point. Move a different input to compare the two curves.';
  if(flat){driver=axis;suggestion=activeOutput(axis)}
 }else{
  if(j===axis){
   title=flat?'The marker moves along a flat line':'The marker moves along the curve';
   reason='The plot already sweeps '+name+'. You selected another point while keeping the other inputs fixed.';
   if(!relevant)reason+=' This input does not enter '+y+'.';
   else if(!changed(o[metric],before[metric]))reason+=' Both settings give the same result here. Test a different part of the range.';
  }else if(!relevant){
   title=y+' is independent of this input';
   reason=name+' does not enter the calculation of '+y+'. The whole plotted curve stays in place.';
  }else if(differs){
   const offsets=pts.map((p,i)=>p[1][metric]-prior[i][1][metric]);
   const span=offsets.reduce((a,v)=>[Math.min(a[0],v),Math.max(a[1],v)],[Infinity,-Infinity]);
   const shift=span[1]-span[0]<=1e-8*Math.max(1e-10,...span.map(Math.abs));
   title=shift?'The curve shifts '+(offsets[0]>0?'up':'down'):'The slope or shape changes';
   reason=shift?name+' changes the result by the same amount at each sampled '+x.toLowerCase()+' setting.':'The effect of '+name+' depends on where you are along the horizontal axis.';
   if(!changed(o[metric],before[metric]))reason+=' The current point is unchanged, but other parts of the curve move.';
   if(!compareMode)reason+=' Auto-fit can hide this change by rescaling the axis. Choose Compare to see both settings.';
  }else{
   title='The current settings mask this change';
   reason=name+' enters the model, but both settings give the same sampled curve. A capacity limit, a zero multiplier or a competing alternative can keep the result fixed.';
  }
  if(no===1&&d.steps[metric][0]==='cost'){
   if(j>=3)reason='Candidate spend uses candidate dose, candidate price and candidate acceptance only. Reference inputs affect the incumbent cost. Saving equals incumbent spend minus candidate spend.';
   else if(axis===1&&j===0)reason='At a fixed acceptance, more grams per attempt make every price increase more costly. A rise of $1/kg now adds '+(values[0]/(1000*values[2])).toPrecision(4)+' dollars per good part.';
   else if(axis===1&&j===2)reason='Lower acceptance means more attempts per good part. The same price increase then costs more, making the line steeper.';
   else if(axis===0&&j===1)reason='Each gram costs more at a higher price. The spend per good part therefore rises faster with dose.';
   else if(j===axis&&axis<3)reason+=' Candidate spend equals dose × price ÷ (1,000 × acceptance).';
  }
  if(!changed(o[metric],before[metric])||!relevant)suggestion=activeOutput(j);
  if(!differs&&axis!==j)reason=unchangedReason(j)||reason;
  if(!relevant&&j===axis)reason=unchangedReason(j)||reason;
  const valueText=changeLabel(metric,o[metric],before[metric]);
  extra='<div class="effect-numbers"><span>'+html(name)+' · '+html(inputWithUnits(j,previous[j]))+' → '+html(inputWithUnits(j,values[j]))+'</span><strong>'+html(y)+' · '+html(valueText)+'</strong></div>';
 }
 if(suggestion===metric&&(driver===axis||differs))suggestion=-1;
 if(has&&suggestion>=0&&suggestion!==metric&&changed(o[suggestion],before[suggestion])){
  extra+='<div class="effect-numbers"><strong>'+html(resultName(suggestion))+' · '+html(amount(suggestion,before[suggestion]))+' → '+html(amount(suggestion,o[suggestion]))+'</strong></div>';
 }
 if(no===1&&metric===1&&has&&j>=3&&suggestion!==3){
  const amountSaved=o[3];
  extra+='<p class="effect-value">'+html((amountSaved<0?'Candidate costs more by ':amountSaved>0?'Candidate saves ':'Costs match · ')+amount(3,Math.abs(amountSaved)))+'</p>';
 }
 panel.innerHTML='<strong>'+html(title)+'</strong>'+extra+'<p>'+html(reason)+'</p>';
 if(suggestion>=0){
  const b=document.createElement('button');b.type='button';b.className='ghost';b.id='show-related';
  b.textContent='Plot '+resultName(suggestion)+' vs '+inputName(driver);
  b.onclick=()=>{axis=driver;metric=suggestion;ax.value=axis;met.value=metric;inspectValue=values[axis];newAxes();live.setAttribute('tabindex','-1');live.focus({preventScroll:true});live.scrollIntoView({block:'center'})};panel.append(b);
 }
 panel.dataset.state=has?(axis===j?'point':!relevant?'independent':differs?'curve':'masked'):(flat?'flat':'ready');
 inputTips.forEach((tip,i)=>{
  const effect=dependencies[metric].has(i);
  let text=i===axis?'Horizontal input · moves the point':effect?'Used in this result':'Affects other results';
  if(unitOf(d.inputs[i][1])==='fraction')text=pct(values[i])+' · '+text;
  if(has&&i===j)text=title;
  tip.textContent=text;tip.classList.toggle('selected',has&&j===i);
 });
}
function chart(el,sets,x,m,prior=null){
 const isLive=el===live, input=d.inputs[x],low=input[2],high=input[3],xlab=input[1],ylab=d.steps[m][1];
 const currentSet=sets.find(s=>s.label==='Current');
 const compare=prior&&compareMode&&!overlay&&!ref;
 const hasOlder=compare&&adjusted>=0&&changed(previous[adjusted],values[adjusted]);
 const oldCurve=hasOlder&&adjusted!==axis&&prior.some((p,i)=>changed(p[1][m],currentSet.points[i][1][m]));
 const oldPoint=hasOlder&&(oldCurve||adjusted===axis);
 const shown=oldPoint?[{label:'Before',color:4,v:previous,points:prior,ghost:true},...sets]:sets;
 const all=shown.flatMap(s=>s.points.map(v=>v[1][m]));shown.forEach(s=>all.push(model(s.v)[m]));
 const min=all.reduce((a,b)=>Math.min(a,b),Infinity),max=all.reduce((a,b)=>Math.max(a,b),-Infinity);
 const flat=same(min,max),scale=tickScale(min,max,isLive&&compareMode,x,m);
 const {lo,hi,ticks}=scale;
 const W=isLive?460:520,H=isLive?326:296,L=isLive?78:91,R=39,T=17,B=42,gx=x=>L+(x-low)/(high-low)*(W-L-R),gy=y=>H-B-(y-lo)/(hi-lo)*(H-B-T);
 const xt=Array.from({length:5},(_,i)=>low+(high-low)*i/4),yl=tickLabels(ticks),xl=tickLabels(xt);
 const grid=ticks.map((y,i)=>'<path d="M'+L+' '+gy(y)+'H'+(W-R)+'" stroke="'+(y===0?'var(--muted)':'var(--rule)')+'"/><text x="'+(L-8)+'" y="'+(gy(y)+5)+'" text-anchor="end" fill="currentColor" font-size="'+Math.min(17,132/yl[i].length)+'">'+html(yl[i])+'</text>').join('')+xt.map((v,i)=>'<path d="M'+gx(v)+' '+(H-B)+'v6" stroke="currentColor"/><text x="'+gx(v)+'" y="'+(H-B+24)+'" text-anchor="middle" fill="currentColor" font-size="16">'+html(xl[i])+'</text>').join('');
 const colors=['var(--curve-a)','var(--curve-b)','var(--curve-c)','var(--curve-current)','var(--curve-ref)'];
 const paths=shown.map((s,i)=>{
  const c=s.color??i,path=s.points.map((v,j)=>(j?'L':'M')+gx(v[0]).toFixed(2)+' '+gy(v[1][m]).toFixed(2)).join(' ');
  const px=gx(s.v[x]),py=gy(model(s.v)[m]);
  const line=s.ghost&&!oldCurve?'':'<path class="'+(s.ghost?'before-curve':'curve')+'" d="'+path+'" fill="none" stroke="'+colors[c]+'" stroke-width="'+(s.ghost?2.2:2.8)+'" '+(c===1||c===4?'stroke-dasharray="8 5"':c===2?'stroke-dasharray="3 3"':c===3?'stroke-dasharray="10 4 2 4"':'')+'/>';
  return line+(s.ghost?'<rect class="before-point" x="'+(px-5)+'" y="'+(py-5)+'" width="10" height="10" fill="'+colors[c]+'"/>':'<circle cx="'+px+'" cy="'+py+'" r="5" fill="'+colors[c]+'" stroke="var(--paper)" stroke-width="1.5"/>');
 }).join('');
 const legend=shown.map((s,j)=>'<span><i class="swatch" style="height:0;background:none;border-top:3px '+((s.color??j)===0?'solid':(s.color??j)===2?'dotted':'dashed')+' '+colors[s.color??j]+'"></i>'+html(s.ghost&&!oldCurve?'Before · square':s.label)+'</span>').join('');
 const labels=shown.map(s=>'<div class="point-label"><strong>'+html(s.label)+'</strong> '+html(inputWithUnits(x,s.v[x]))+' → '+html(amount(m,model(s.v)[m]))+'</div>').join('');
 if(isLive){
  el.innerHTML='<div class="metric-title">'+html(ylab)+'</div><svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+html(ylab+' versus '+xlab)+'"><title>'+html(ylab+' against '+xlab)+'</title>'+grid+'<path d="M'+L+' '+T+'V'+(H-B)+'H'+(W-R)+'" fill="none" stroke="currentColor" stroke-width="1.5"/>'+paths+'<g id="inspect-marker"><line stroke="currentColor" stroke-dasharray="4 4"/><circle r="8" fill="none" stroke="currentColor" stroke-width="1.8"/></g></svg><div class="xlabel">'+html(xlab)+'</div><div class="legend">'+legend+'</div>'+(overlay||ref?labels:'');
 }else el.innerHTML='<div class="metric-title">Vertical axis · '+html(ylab)+'</div><div class="legend">'+legend+'</div><svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+html(ylab+' versus '+xlab)+'"><title>'+html(ylab+' against '+xlab)+'</title>'+grid+'<path d="M'+L+' '+T+'V'+(H-B)+'H'+(W-R)+'" fill="none" stroke="currentColor" stroke-width="1.5"/>'+paths+(isLive?'<g id="inspect-marker"><line stroke="currentColor" stroke-dasharray="4 4"/><circle r="8" fill="none" stroke="currentColor" stroke-width="1.8"/></g>':'')+'</svg><p class="note" style="text-align:center;margin:0 0 7px">Horizontal axis · '+html(xlab)+'</p>'+labels;
 const groups=[];
 for(const set of sets){
  let g=groups.find(a=>set.points.every((p,j)=>same(p[1][m],a[0].points[j][1][m])));
  if(g)g.push(set);else groups.push([set])
 }
 const notes=groups.filter(g=>g.length>1).map(g=>g.map(t=>t.label).join(', ')+ ' share the same response at every sampled point. Their markers can lie at different settings.');
 if(flat&&!isLive)notes.unshift('The result is constant across this sweep. The scale is expanded for readability.');
 if(notes.length){const info=document.createElement('p');info.className='note sweep-note';info.textContent=notes.join(' ');el.append(info)}
 if(isLive){
 chartScale={gx,gy,L,R,T,B,W,H,low,high};
 const svg=$('svg',el);svg.addEventListener('click',e=>{const p=new DOMPoint(e.clientX,e.clientY).matrixTransform(svg.getScreenCTM().inverse());inspectValue=inputStep(x,low+Math.max(0,Math.min(1,(p.x-L)/(W-L-R)))*(high-low));ins.value=inspectValue;updateInspect()});
 }
}
function current(){const o=model(values);if(!o.every(Number.isFinite))throw Error('Nonfinite model result');return o}
function updateInspect(){const x=d.inputs[axis],v=Number(ins.value),o=values.slice();o[axis]=v;const y=model(o)[metric];$('#inspected').innerHTML='<b>'+html(inputWithUnits(axis,v))+'</b> → <b>'+html(amount(metric,y))+'</b>';if(capacityWarning(o))$('#inspected').append(' Above the sales limit at 75% yield.');
 $('#inspected').dataset.x=v;$('#inspected').dataset.y=y;inspectValue=v;
 if(chartScale){const {gx,gy,T,H,B}=chartScale,g=$('#inspect-marker');if(g){const l=$('line',g),c=$('circle',g);l.setAttribute('x1',gx(v));l.setAttribute('x2',gx(v));l.setAttribute('y1',T);l.setAttribute('y2',H-B);c.setAttribute('cx',gx(v));c.setAttribute('cy',gy(y));}}}
const caseSets=(x,n)=>['a','b','c'].map((k,i)=>({label:'Example '+k.toUpperCase(),color:i,v:d[k],points:curve(d[k],x,n)}));
const mx=$('#map-x'),my=$('#map-y'),miX=$('#map-inspect-x'),miY=$('#map-inspect-y');
mx.value=mapX;my.value=mapY;
function mapValue(k,f){const i=d.inputs[k];return f===1?i[3]:i[2]+f*(i[3]-i[2])}
function mapFraction(k,v){const i=d.inputs[k];return (v-i[2])/(i[3]-i[2])}
function resetMap(){miX.value=Math.round(mapFraction(mapX,values[mapX])*1000);miY.value=Math.round(mapFraction(mapY,values[mapY])*1000)}
function mapInspect(){
 if(!mapState)return;const {L,T,W,H}=mapState,fx=+miX.value/1000,fy=+miY.value/1000,a=mapValue(mapX,fx),b=mapValue(mapY,fy),v=values.slice();v[mapX]=a;v[mapY]=b;const z=model(v)[metric],g=$('#map-marker');g.setAttribute('cx',L+W*fx);g.setAttribute('cy',T+H*(1-fy));
 const box=$('#map-inspected');box.dataset.x=a;box.dataset.y=b;box.dataset.z=z;box.innerHTML='<b>'+html(d.inputs[mapX][1])+': '+html(inputText(mapX,a))+'</b><br><b>'+html(d.inputs[mapY][1])+': '+html(inputText(mapY,b))+'</b><br><b>'+html(d.steps[metric][1])+': '+html(resultText(metric,z))+'</b>';if(capacityWarning(v))box.append(' Above the sales limit at 75% yield.');
}
let lastMap='';function mapRender(){const key=JSON.stringify([mapX,mapY,metric,...values.map((v,i)=>i===mapX||i===mapY?null:v)]);if(lastMap===key){mapInspect();return}lastMap=key;
 const n=31,L=74,T=12,W=412,H=226,z=[];let min=Infinity,max=-Infinity;
 for(let j=0;j<n;j++)for(let i=0;i<n;i++){let v=values.slice();v[mapX]=mapValue(mapX,i/(n-1));v[mapY]=mapValue(mapY,j/(n-1));let y=model(v)[metric];min=Math.min(min,y);max=Math.max(max,y);z.push(y)}
 if(same(min,max))max=min;
 const col=f=>{let a=Math.max(0,Math.min(1,f));const c=[Math.round(231-198*a),Math.round(241-153*a),Math.round(249-96*a)];return 'rgb('+c.join(',')+')'};
 let cells='';const dx=W/(n-1),dy=H/(n-1);
 for(let j=0;j<n;j++)for(let i=0;i<n;i++){let x0=Math.max(0,(i-.5)*dx),x1=Math.min(W,(i+.5)*dx),y0=Math.max(0,(n-1-j-.5)*dy),y1=Math.min(H,(n-1-j+.5)*dy),f=max===min?.5:(z[j*n+i]-min)/(max-min);cells+='<rect x="'+(L+x0)+'" y="'+(T+y0)+'" width="'+(x1-x0+.2)+'" height="'+(y1-y0+.2)+'" fill="'+col(f)+'"/>'}
 let ticks='';for(let i=0;i<5;i++){const f=i/4;ticks+='<text x="'+(L+W*f)+'" y="'+(T+H+21)+'" text-anchor="middle" fill="currentColor">'+html(fmt(mapValue(mapX,f),4))+'</text><text x="'+(L-7)+'" y="'+(T+H*(1-f)+4)+'" text-anchor="end" fill="currentColor">'+html(fmt(mapValue(mapY,f),4))+'</text>'}
 $('#map-fixed').textContent='Fixed: '+d.inputs.map((q,i)=>i===mapX||i===mapY?null:q[1]+' = '+inputText(i,values[i])).filter(Boolean).join('; ');
 $('#map-label-x').textContent='Inspect '+d.inputs[mapX][1];$('#map-label-y').textContent='Inspect '+d.inputs[mapY][1];
 const el=$('#map-plot');el.innerHTML='<div class="metric-title">Vertical coordinate · '+html(d.inputs[mapY][1])+'</div><svg viewBox="0 0 520 268" role="img" aria-label="'+html(d.steps[metric][1]+' response map')+'">'+cells+'<rect x="'+L+'" y="'+T+'" width="'+W+'" height="'+H+'" fill="none" stroke="currentColor"/>'+ticks+'<circle id="map-marker" r="6" fill="none" stroke="#d65717" stroke-width="3"/></svg><p class="note">Horizontal coordinate · '+html(d.inputs[mapX][1])+'</p><div class="metric-title">Colour · '+html(d.steps[metric][1])+'</div><div class="map-gradient"'+(min===max?' style="background:rgb(132,165,201)"':'')+'></div><div class="color-ticks"><span>'+html(resultText(metric,min))+'</span><span>'+html(resultText(metric,(min+max)/2))+'</span><span>'+html(resultText(metric,max))+'</span></div><p class="note">31 × 31 calculated nodes; colours use the nearest grid node. The inspector calculates the exact selected coordinate.</p>';
 if(max===min){$('.color-ticks',el).textContent='Constant across this grid · '+resultText(metric,min)}
 mapState={L,T,W,H};const svg=$('svg',el);svg.addEventListener('click',e=>{let p=new DOMPoint(e.clientX,e.clientY).matrixTransform(svg.getScreenCTM().inverse());miX.value=Math.round(1000*Math.max(0,Math.min(1,(p.x-L)/W)));miY.value=Math.round(1000*Math.max(0,Math.min(1,1-(p.y-T)/H)));mapInspect()});mapInspect();
}
mx.onchange=()=>{mapX=+mx.value;if(mapX===mapY){mapY=d.inputs.findIndex((_,i)=>i!==mapX);my.value=mapY}resetMap();mapRender()};
my.onchange=()=>{mapY=+my.value;if(mapX===mapY){mapX=d.inputs.findIndex((_,i)=>i!==mapY);mx.value=mapX}resetMap();mapRender()};
miX.oninput=miY.oninput=mapInspect;
$('#apply-map').onclick=()=>{let v=values.slice();v[mapX]=mapValue(mapX,+miX.value/1000);v[mapY]=mapValue(mapY,+miY.value/1000);load(v)};
function render(message=''){
 const o=current();const pts=curve(values,axis,count);let sets=[{label:'Current',color:0,v:values,points:pts}];if(overlay)sets=[...caseSets(axis,count),{label:'Current',color:3,v:values,points:pts}];if(ref)sets.push({label:'Saved reference',color:4,v:ref,points:curve(ref,axis,count)});
 const prior=previous?(adjusted===axis?pts:curve(previous,axis,count)):null;
 chart(live,sets,axis,metric,prior);
 explain(pts,prior,o);refreshExperiment(o);
 $('#raw-values').innerHTML=o.map((v,j)=>'<div>'+html(d.steps[j][1])+' · <code>'+html(String(v))+'</code></div>').join('');
 $('#readout').innerHTML=o.map((v,j)=>'<div class="result"><small>'+html(d.steps[j][1])+'</small><strong data-output="'+v+'">'+html(resultText(j,v))+'</strong></div>').join('');
 ins.min=d.inputs[axis][2];ins.max=d.inputs[axis][3];ins.value=Math.max(+ins.min,Math.min(+ins.max,inspectValue));updateInspect();mapRender();
 $('#lab-status').textContent=message||count.toLocaleString('en-US')+' calculated points; the filled circle shows the operating point. '+(ref?'Reference saved.':'Save the current case to compare curves.');
}
function displayControl(j){
 const box=$('#value-'+j),slider=$('#range-'+j);
 box.value=inputText(j,values[j]);slider.value=values[j];
 slider.setAttribute('aria-valuetext',inputWithUnits(j,values[j]));
}
function setInput(j,v,from){
 const i=d.inputs[j];if(!Number.isFinite(v))return;
 if(adjusted!==j||!previous)begin(j);
 values[j]=Math.min(i[3],Math.max(i[2],from==='range'?inputStep(j,v):v));
 if(from!=='number')displayControl(j);
 else{$('#range-'+j).value=values[j];$('#range-'+j).setAttribute('aria-valuetext',inputWithUnits(j,values[j]))}
 if(j===axis)inspectValue=values[j];resetMap();render()
}
d.inputs.forEach((i,j)=>{
 const slider=$('#range-'+j),box=$('#value-'+j);
 displayControl(j);
 slider.addEventListener('pointerdown',()=>begin(j));
 slider.addEventListener('keydown',e=>{
  if(!['ArrowRight','ArrowUp','ArrowLeft','ArrowDown','PageUp','PageDown','Home','End'].includes(e.key))return;
  e.preventDefault();
  if(!e.repeat)begin(j);
  const direction=['ArrowUp','ArrowRight','PageUp'].includes(e.key)?1:-1;
  const inc=(e.key.startsWith('Page')?10:1)*(no===7&&j===0?1:10**(-inputPlaces(j)));
  setInput(j,e.key==='Home'?i[2]:e.key==='End'?i[3]:values[j]+direction*inc,'range');
 });
 slider.oninput=e=>setInput(j,Number(e.target.value),'range');
 box.onfocus=()=>{box.value=String(values[j]);};
 box.oninput=()=>{if(box.value!==''&&box.valueAsNumber>=i[2]&&box.valueAsNumber<=i[3]){
  if(!box.dataset.editing){begin(j);box.dataset.editing='1'}
  setInput(j,box.valueAsNumber,'number')
 }};
 box.onchange=()=>{if(box.value!==''&&Number.isFinite(box.valueAsNumber))setInput(j,box.valueAsNumber,'number');displayControl(j);delete box.dataset.editing};
 box.onblur=()=>{delete box.dataset.editing;displayControl(j)};
});
function load(v){forget();values=v.slice();inspectValue=v[axis];resetMap();d.inputs.forEach((i,j)=>displayControl(j));render()}
$('#load-a').onclick=()=>load(d.a);$('#load-b').onclick=()=>load(d.b);$('#load-c').onclick=()=>load(d.c);$('#load-b-link').onclick=()=>{axis=d.x;metric=d.metric;ax.value=axis;met.value=metric;ref=null;overlay=true;$('#overlay').setAttribute('aria-pressed','true');load(d.c)};
$('#overlay').onclick=()=>{forget();overlay=!overlay;$('#overlay').setAttribute('aria-pressed',String(overlay));render()};
$('#run-guide').onclick=()=>{axis=d.guided.x;metric=d.guided.metric;ax.value=axis;met.value=metric;mapX=axis;mapY=d.inputs.findIndex((_,i)=>i!==mapX);mx.value=mapX;my.value=mapY;overlay=false;ref=null;$('#overlay').setAttribute('aria-pressed','false');load(d.guided.start);$('#lab-status').textContent='Guided inputs loaded. Adjust '+d.inputs[axis][1]+' and read '+d.steps[metric][1]+'.';$('#live-plot').scrollIntoView({behavior:'smooth',block:'center'})};
$$('[data-sx-index]').forEach(link=>link.addEventListener('click',e=>{
 e.preventDefault();
 axis=Number(link.dataset.sxIndex);metric=d.metric;ax.value=axis;met.value=metric;
 const v=d.a.slice(),input=d.inputs[axis];
 v[axis]=input[Number(link.dataset.sxBound)];
 overlay=false;ref=null;$('#overlay').setAttribute('aria-pressed','false');
 mapX=axis;mapY=d.inputs.findIndex((_,i)=>i!==axis);mx.value=mapX;my.value=mapY;
 load(v);
 $('#lab-status').textContent='Case A with '+input[1]+' set to '+inputText(axis,v[axis])+'. '+d.steps[metric][1]+' = '+resultText(metric,model(v)[metric])+'.';
 const target=$('#live-plot');target.setAttribute('tabindex','-1');target.focus({preventScroll:true});target.scrollIntoView({block:'center'});
}));
$('#save-ref').onclick=()=>{forget();ref=values.slice();render('Reference saved from current inputs.')};$('#clear-ref').onclick=()=>{forget();ref=null;render('Reference cleared.')};
ax.onchange=()=>{axis=+ax.value;inspectValue=values[axis];newAxes()};met.onchange=()=>{metric=+met.value;newAxes()};res.onchange=()=>{count=+res.value;render()};ins.oninput=()=>{ins.value=inputStep(axis,+ins.value);updateInspect()};
$('#export').onclick=()=>{const quote=s=>'"'+String(s).replace(/"/g,'""')+'"';let sets=overlay?[...caseSets(axis,count),{label:'Current',v:values,points:curve(values,axis,count)}]:[{label:'Current',v:values,points:curve(values,axis,count)}];if(ref)sets.push({label:'Saved reference',v:ref,points:curve(ref,axis,count)});const rows=[[d.inputs[axis][1],...sets.flatMap(t=>d.steps.map(s=>t.label+' · '+s[1]))]];sets[0].points.forEach((p,j)=>rows.push([p[0],...sets.flatMap(t=>t.points[j][1])]));const url=URL.createObjectURL(new Blob([rows.map(r=>r.map(quote).join(',')).join('\r\n')],{type:'text/csv'}));const link=document.createElement('a');link.href=url;link.download='TEA'+String(no).padStart(2,'0')+'-simulation.csv';link.click();setTimeout(()=>URL.revokeObjectURL(url),4000)};
// Place less frequently used controls after the live experiment.
function arrangeExperiment(){
 const make=(tag,cls,label)=>{const el=document.createElement(tag);el.className=cls;if(label)el.textContent=label;return el};
 const fold=(title,els)=>{
  const block=make('details','study-fold');
  block.append(make('summary','',title),...els);return block
 };
 const bar=$('.toolrow',lab),grid=$('.labgrid',lab),settings=$('.config',grid);
 bar.classList.add('presets');
 for(const k of 'abc'){
  const b=$('#load-'+k);b.textContent=k.toUpperCase()+' · '+b.dataset.name;
 }
 $('#overlay').textContent='Compare A/B/C';
 $('h3',lab).remove();$('p',lab).remove();
 d.inputs.forEach((item,j)=>{
  const slider=$('#range-'+j),row=slider.parentElement,field=$('#value-'+j),name=row.previousElementSibling;
  const range=row.nextElementSibling,tip=inputTips[j],u=unitOf(item[1]);
  name.textContent=inputName(j);
  name.title=item[1]+' · '+range.textContent;
  const value=make('div','slider-value'),suffix=make('span','slider-unit',u==='1'?'':u);
  field.title='Enter a value from '+range.textContent+' '+(u==='1'?'':u);
  value.append(field,suffix);
  row.prepend(name,value);
  range.className='assist-text';tip.classList.add('assist-text');tip.id='role-'+j;
  slider.setAttribute('aria-describedby',tip.id);
 });
 const rangeHelp=make('dl','range-help');
 d.inputs.forEach((item,j)=>rangeHelp.append(make('dt','',inputName(j)),make('dd','',inputWithUnits(j,item[2])+' – '+inputWithUnits(j,item[3]))));
 about.append(rangeHelp);
 const inspect=$('.inspector',grid);$('label',inspect).textContent='Inspect the curve';
 $('#inspect-current').textContent='Return to point';$('#inspect-current').title='Return to the current operating point';
 $('.inspector label',grid).after($('#inspect-current'));
 const refs=make('div','toolrow');refs.append($('#save-ref'),$('#clear-ref'),$('#export'));
 const more=fold('Chart settings, references and CSV',[settings,$('.view-mode',grid),refs,$('#lab-status'),about]);
 const raw=readout.nextElementSibling;
 const full=fold('All results and calculation precision',[readout,raw]);
 const map=$('.map-lab');$('h3',map).remove();
 const advanced=fold('Explore the two-input response map',[map]);advanced.classList.add('more-map');
 const out=make('div','key-results');out.id='key-results';
 const text=make('div','outcome');text.id='outcome';text.setAttribute('role','status');
 const feedback=$('#effect');
 lab.replaceChildren(bar,grid,out,text,feedback,more,full,advanced);
}
function takeaway(o){
 const v=values,dollars=(n)=>'$'+Math.abs(n).toLocaleString('en-CA',{maximumFractionDigits:2,minimumFractionDigits:0});
 const money=(n)=>dollars(1000*n),annual=(n)=>money(n)+' a year';
 const bestRoute=(pairs)=>{
  const top=Math.max(...pairs.map(p=>p[1]));
  const names=pairs.filter(p=>same(p[1],top)).map(p=>p[0]);
  return names.length===1?names[0]+' leads':names.join(' and ')+' tie for first place';
 };
 switch(no){
  case 1:return (same(o[1],o[2])?'Both formulations cost the same per good part.':'The candidate costs '+amount(3,Math.abs(o[3])).replace('/good part','')+(o[3]>0?' less':' more')+' per good part.')+' At this dose and acceptance rate, the two costs match at '+amount(4,o[4])+'.';
  case 2:return 'Expect about '+o[4].toFixed(1)+' releases from '+v[5]+' lots on average. The model gives each lot a '+pct(o[3],true)+' chance of passing both checks.';
  case 3:return 'The new account can buy for '+pretty(12-v[0],2)+' months in year one. The delay costs '+money(o[4])+' in sales at the current net price.';
  case 4:return same(o[0],v[1])?'Orders exactly match saleable capacity.':o[0]<v[1]?'The line falls '+pretty(v[1]-o[0],2)+' t/y short of orders. Improve yield or uptime before taking more orders.':'Orders limit shipments. The line could supply another '+pretty(o[0]-v[1],2)+' t/y if buyers need it.';
  case 5:return Math.abs(o[5])<1e-9?'The avoided losses exactly cover the extra annual capital charge.':(o[5]>0?'Four dryers save ':'Four dryers cost an extra ')+annual(o[5])+' after allowing for avoided outages and capital recovery.';
  case 6:return 'The plant needs '+money(o[4])+' up front. Site services, contingency and owner costs account for '+money(o[4]-o[1])+' of that total.';
  case 7:return 'Experience saves '+money(o[4])+' on repeatable work. Hardware and one-time charges still account for '+money(v[3]+v[4])+'.';
  case 8:return 'Each kilogram of dry feed carries '+dollars(o[5]-o[2])+' of fixed costs on top of '+dollars(o[2])+' of variable costs.';
  case 9:return 'Working capital '+(o[6]>=0?'absorbs ':'releases ')+money(o[6])+'. The plant '+(o[7]<0?'needs another ':'retains ')+money(o[7])+' this year.';
  case 10:return 'After tax, sustaining costs and working capital, the project '+(o[4]<0?'needs ':'generates ')+money(o[4])+' this year.';
  case 11:return 'The plant needs '+amount(7,o[7])+'. '+(same(v[4],o[7])?'The offer covers costs exactly.':(o[8]>0?'The offer leaves a surplus of ':'The offer leaves a gap of ')+annual(o[8])+'.');
  case 12:return o[5]>0?'The plant needs another '+annual(o[5])+' to meet the lender’s coverage target. '+(v[3]<o[3]?'It also falls short of the payment.':'It can make the payment.'):'The plant covers the payment and meets the lender’s coverage target.';
  case 13:if(capacityWarning(v))return capacityWarning(v);return o[2]<0?'The operating margin cannot cover fixed costs, even before capital recovery.':'At the model yield, the investment '+(same(o[2],v[4])?'matches the capital ceiling.':(o[2]<v[4]?'exceeds the ceiling by ':'sits below the ceiling by ')+money(o[2]-v[4])+'.');
  case 14:return 'The model estimates a '+pct(o[5],true)+' chance of a negative project value. Correlation changes the spread of the margin while the assumed mean stays fixed.';
  case 15:return 'Each tonne of product avoids '+pretty(o[2],2)+' t CO₂e. '+(same(v[5]*o[2],o[3])?'The carbon saving exactly offsets the premium.':'The carbon saving leaves a '+(o[5]>=0?'benefit':'shortfall')+' of '+dollars(o[5])+' per tonne of product.');
  case 16:return 'The evidence adds '+money(o[4])+' before costs. '+(Math.abs(o[5])<1e-9?'The pilot breaks even.':'After the fee and delay, the pilot '+(o[5]>0?'adds ':'loses ')+money(o[5])+' in expected value.');
  case 17:return bestRoute([['Ownership',o[0]],['Tolling',o[1]],['Licensing',o[2]],['The joint venture',o[3]],['Stopping',0]])+'. '+(same(o[0],o[4])?'Ownership matches the best annual value.':'Ownership trails the best option by '+annual(o[5])+'.');
  case 18:return 'The team can ship after '+pretty(o[1],2)+' months. '+(o[4]>0?'It needs another '+money(o[4])+' before launch.':'The available funds cover the wait.');
  case 19:return 'The buyer takes '+pretty(o[1],2)+' t. '+(o[3]>0?'The contract covers another '+pretty(o[3],2)+' t at '+pct(v[5])+' of the price.':'The seller has no eligible shortfall to claim.');
  case 20:return bestRoute([['Building',o[2]],['Tolling',o[3]],['The demonstration',o[4]],['Stopping',0]])+'. '+(Math.abs(o[6])<1e-9?'Building matches the best alternative.':'Building '+(o[6]>0?'beats':'trails')+' the best alternative by '+money(o[6])+' in present value.');
 }
}
function refreshExperiment(o){
 for(const k of 'abc')$('#load-'+k).setAttribute('aria-pressed',String(d[k].every((v,j)=>same(values[j],v))));
 const keys=lab.dataset.keyResults.split(',').map(Number);
 if(!keys.includes(metric))keys[0]=metric;
 $('#key-results').innerHTML=keys.map(i=>{
  let name=resultName(i),u=unitOf(d.steps[i][1]),v=resultText(i,o[i]).replace(/^-/,'−');
  if(!v.includes('e')){const parts=v.split('.');parts[0]=parts[0].replace(/\B(?=(\d{3})+(?!\d))/g,',');v=parts.join('.')}
  if(u==='fraction'){v=pct(o[i],probability(i));u=''}
  if(u.startsWith('$/')){v=v.startsWith('−')?'−$'+v.slice(1):'$'+v;u=u.slice(1)}
  if(u==='1')u='';
  if(u.startsWith('/')){name+=' per '+u.slice(1);u=''}
  if(u.startsWith('$k')){v=v.startsWith('−')?'−$'+v.slice(1):'$'+v;u='k'+u.slice(2)}
  return '<div data-result="'+i+'"><strong>'+html(v)+'</strong> <span>'+html(u)+'</span><small>'+html(name)+'</small></div>'
 }).join('');
 $('#outcome').textContent=takeaway(o);
 $('#effect').hidden=$('#effect').dataset.state==='ready';
}


arrangeExperiment();
chart($('#comparison-plot'),caseSets(axis,401),axis,metric);
resetMap();render();
$$('.problem').forEach(p=>{
 const inp=$('input',p),fb=$('.feedback',p);
 inp.addEventListener('input',()=>{fb.textContent=''});
 $('.check-answer',p).onclick=()=>{
  if(!inp.value||!Number.isFinite(inp.valueAsNumber)){fb.textContent='Enter a number only, in the units shown.';return}
  const a=+p.dataset.answer,v=inp.valueAsNumber;
  const correct=a===0?v===0:Math.abs(a-v)<=Math.abs(a)*.005;
  fb.textContent=correct?(a===0?'Correct. The mean equals the lower limit, so the standard margin is zero.':'Correct within 0.5% tolerance.'):'Not yet. Check the conversion, sign and intermediate quantities.';
 };
});
const quiz=$('#quiz');
const quizItems=$$('fieldset',quiz);
function clearMark(f){
 $('.why',f).hidden=true;
 $('.verdict',f).textContent='';
 f.removeAttribute('data-grade');
 $$('label',f).forEach(l=>l.classList.remove('correct','incorrect'));
}
quiz.onsubmit=e=>{
 e.preventDefault();
 let score=0,answered=0;
 for(const f of quizItems){
  clearMark(f);
  const chosen=$('input:checked',f),key=f.dataset.correct;
  const answer=$('input[value="'+key+'"]',f).closest('label');
  const hit=chosen?.value===key;
  if(chosen)answered++;
  if(hit)score++;
  answer.classList.add('correct');
  if(chosen&&!hit)chosen.closest('label').classList.add('incorrect');
  f.dataset.grade=hit?'right':chosen?'wrong':'blank';
  $('.verdict',f).textContent=hit?'Correct':(chosen?'Review your answer':'Unanswered')+' · '+answer.textContent.trim();
  $('.why',f).hidden=false;
 }
 if(!qaMode&&score===quizItems.length&&!completed.has(no))done.click();
 if(answered===quizItems.length)changeStudy(x=>{
  const missed=quizItems.flatMap((q,i)=>q.dataset.grade==='right'?[]:[i+1]);
  x.attempts=[{slug:slug(no),time:Date.now(),right:score,total:quizItems.length,missed},...x.attempts].slice(0,500);
 });
 $('#score').textContent=score+' / '+quizItems.length+' correct · '+answered+' answered';
};
quiz.onchange=e=>{
 const f=e.target.closest('fieldset');
 if(f&&f.dataset.grade){clearMark(f);$('#score').textContent='Select Grade quiz again to update your score.'}
};
quiz.onreset=()=>{
 quizItems.forEach(clearMark);
 $('#score').textContent='';
};
setUpExamples(d,chart,curve,html);
})();
