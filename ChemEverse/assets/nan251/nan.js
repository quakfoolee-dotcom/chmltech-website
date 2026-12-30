"use strict";
(() => {
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>Array.from(r.querySelectorAll(s));
const fmt=(v,n=7)=>{if(!Number.isFinite(v))return '—';if(v===0)return '0';return Math.abs(v)>=1e5||Math.abs(v)<1e-3?v.toExponential(n-1).replace(/0+e/,'e').replace(/\.e/,'e'):Number(v.toPrecision(n)).toString()};
const html=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const menu=JSON.parse($('#menu-data').textContent);
const store={get(k){try{return localStorage.getItem(k)}catch{return null}},set(k,v){try{localStorage.setItem(k,v)}catch{}}};
const theme=$('#theme');const saved=store.get('chemeverse:theme');if(saved)document.documentElement.dataset.theme=saved;
theme.onclick=()=>{const t=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=t;store.set('chemeverse:theme',t);theme.setAttribute('aria-pressed',String(t==='dark'))};
const search=$('#search-dialog'), searchField=$('#search');
function results(){const v=searchField.value.toLowerCase().trim();$('#search-results').innerHTML=menu.filter(m=>(m.code+' '+m.title).toLowerCase().includes(v)).map(m=>'<li><a href="'+html(m.url)+'">'+html(m.code+' · '+m.title)+'</a></li>').join('')||'<li>No matching lessons.</li>'}
$('#search-open').onclick=()=>{search.showModal();results();searchField.focus()};searchField.oninput=results;
$$('[data-close]').forEach(b=>b.onclick=()=>b.closest('dialog').close());
let zoom=1;function applyZoom(){const s=$('#zoom-figure svg');if(s)s.style.width=(zoom*100)+'%'};$('#zoom-in').onclick=()=>{zoom=Math.min(3,zoom+.5);applyZoom()};$('#zoom-out').onclick=()=>{zoom=Math.max(1,zoom-.5);applyZoom()};$$('.figurebody svg[role=img]').forEach(svg=>{svg.setAttribute('tabindex','0');svg.setAttribute('aria-label',(svg.getAttribute('aria-label')||'Concept illustration')+' · Press Enter to enlarge');let open=()=>{zoom=svg.closest(".process-sheet") && innerWidth<620 ? Math.min(3,800/innerWidth):1;$('#zoom-figure').replaceChildren(svg.cloneNode(true));$('#image-dialog').showModal();applyZoom();$("#zoom-figure").scrollTo(0,0)};svg.onclick=open;svg.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open()}}});
const qaMode=window.name==='nan-qa'&&window.parent!==window;
const studyKey='chemeverse:study:v1',doneKey='chemeverse:done:v1';
const no=Number(document.body.dataset.lesson);
const slug='nan-'+String(no).padStart(2,'0');
function study(){
 const v=JSON.parse(store.get(studyKey)||'{}');
 return {version:1,recent:[],bookmarks:[],attempts:[],...v};
}
function updateStudy(fn){
 if(qaMode||!no)return false;
 try{
  const s=study();fn(s);
  const json=JSON.stringify(s);store.set(studyKey,json);
  return store.get(studyKey)===json
 }catch{return false}
}
if(no)updateStudy(s=>{s.recent=[slug,...s.recent.filter(x=>x!==slug)].slice(0,12)});
function getSet(key){
 try {
  const values=qaMode?[]:key==='nan-completed'?JSON.parse(store.get(doneKey)||'[]'):study().bookmarks;
  return new Set(values.filter(x=>/^nan-(0[1-9]|1[0-9]|20)$/.test(x)).map(x=>Number(x.slice(4))))
 }catch{return new Set()}
}
const completed=getSet('nan-completed'),bookmarks=getSet('nan-bookmarks');
function persist(set,key){
 if(qaMode)return false;
 try{
  const toggleSlug=a=>set.has(no)?[slug,...a.filter(x=>x!==slug)]:a.filter(x=>x!==slug);
  if(key==='nan-bookmarks')return updateStudy(s=>{s.bookmarks=toggleSlug(s.bookmarks)});
  const json=JSON.stringify(toggleSlug(JSON.parse(store.get(doneKey)||'[]')));
  store.set(doneKey,json);return store.get(doneKey)===json;
 }catch{return false}
}
function recordQuiz(form,score){
 const fields=$$('fieldset',form);
 const missed=fields.flatMap((f,i)=>$('input:checked',f)?.value===f.dataset.correct?[]:[i+1]);
 updateStudy(s=>{s.attempts=[{slug,time:Date.now(),total:fields.length,right:score,missed},...s.attempts].slice(0,500)});
 if(!qaMode&&score===fields.length&&!completed.has(no)){
   completed.add(no);persist(completed,'nan-completed');showState();
 }
}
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
 set.has(no)?set.delete(no):set.add(no);
 const saved=persist(set,key);showState();return saved
}
showState();
if(side){
 done.onclick=()=>{const saved=toggle(completed,'nan-completed');$('#done-state').textContent=saved?(completed.has(no)?'Completed. Saved in this browser.':'Completion removed.'):'Updated for this page only.'};
 bookmark.onclick=()=>{if(!toggle(bookmarks,'nan-bookmarks'))bookmark.title='Updated for this page only.'};
 const list=$('.side-list'),groups=$$('.side-list>details'),cur=$('[aria-current=page]',side),small=matchMedia('(max-width:900px)');
 const key='nan-side-v2';let restored;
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
 for(const [set,key] of [[completed,'nan-completed'],[bookmarks,'nan-bookmarks']]){set.clear();getSet(key).forEach(i=>set.add(i))}
 showState()
}
addEventListener('pageshow',refreshProgress);addEventListener('storage',refreshProgress);
function mathFit(){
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
let pendingFit;function queueFit(){cancelAnimationFrame(pendingFit);pendingFit=requestAnimationFrame(mathFit)}queueFit();document.fonts?.ready.then(queueFit);window.addEventListener('resize',queueFit);$$('details').forEach(d=>d.addEventListener('toggle',()=>{if(d.open)queueFit()}));
if(!$('#model-data'))return;
const d=JSON.parse($('#model-data').textContent);
const model=new Function('v',d.js);
let values=d.a.slice(),ref=null,axis=d.x,metric=d.metric,count=401,overlay=false,chartScale=null,inspectValue=d.a[d.x],mapX=d.guided.x,mapY=d.inputs.findIndex((_,i)=>i!==d.guided.x),mapState=null;
const ax=$('#axis'),met=$('#metric'),res=$('#resolution'),ins=$('#inspect');
function curve(v,x,n){const i=d.inputs[x];return Array.from({length:n},(_,j)=>{const xx=j===n-1?i[3]:i[2]+(i[3]-i[2])*j/(n-1),vv=v.slice();vv[x]=xx;return [xx,model(vv)]})}
// Resolve round-off relative to the plotted quantity, including SI values much smaller than 1.
function same(a,b){return Math.abs(a-b)<=1e-12*Math.max(Math.abs(a),Math.abs(b))}
function chart(el,sets,x,m){
 const input=d.inputs[x], low=input[2],high=input[3], xlab=input[1],ylab=d.steps[m][1];
 const all=sets.flatMap(s=>s.points.map(v=>v[1][m]));
 sets.forEach(s=>all.push(model(s.v)[m]));
 let lo=all.reduce((a,b)=>Math.min(a,b),Infinity),hi=all.reduce((a,b)=>Math.max(a,b),-Infinity);
 const flat=same(lo,hi);
 if(flat){const centre=(lo+hi)/2,spread=centre===0?1:Math.abs(centre)*.08;lo=centre-spread;hi=centre+spread}
 else{const spread=(hi-lo)*.07;lo-=spread;hi+=spread}
 const W=520,H=286,L=90,R=31,T=12,B=45, gx=x=>L+(x-low)/(high-low)*(W-L-R),gy=y=>H-B-(y-lo)/(hi-lo)*(H-B-T);
 const ticks=Array.from({length:6},(_,i)=>lo+(hi-lo)*i/5), xt=Array.from({length:5},(_,i)=>low+(high-low)*i/4);
 const grid=ticks.map(y=>'<path d="M'+L+' '+gy(y)+'H'+(W-R)+'" stroke="var(--rule)"/><text x="'+(L-7)+'" y="'+(gy(y)+4)+'" text-anchor="end" fill="currentColor">'+html(fmt(y,4))+'</text>').join('')+xt.map(v=>'<path d="M'+gx(v)+' '+(H-B)+'v6" stroke="currentColor"/><text x="'+gx(v)+'" y="'+(H-B+22)+'" text-anchor="middle" fill="currentColor">'+html(fmt(v,4))+'</text>').join('');
 const colors=['var(--curve-a)','var(--curve-b)','var(--curve-c)','var(--curve-current)','var(--curve-ref)'];
 const paths=sets.map((s,i)=>{const path=s.points.map((v,j)=>(j?'L':'M')+gx(v[0]).toFixed(2)+' '+gy(v[1][m]).toFixed(2)).join(' ');const px=gx(s.v[x]),py=gy(model(s.v)[m]);return '<path class="curve" d="'+path+'" fill="none" stroke="'+colors[s.color??i]+'" stroke-width="2.5" '+((s.color??i)===1?'stroke-dasharray="7 4"':(s.color??i)===2?'stroke-dasharray="3 3"':(s.color??i)>=3?'stroke-dasharray="10 4 2 4"':'')+'/><circle cx="'+px+'" cy="'+py+'" r="5" fill="'+colors[s.color??i]+'" stroke="var(--paper)" stroke-width="2"/>'}).join('');
 el.innerHTML='<div class="metric-title">Vertical axis · '+html(ylab)+'</div><div class="legend">'+sets.map((s,j)=>'<span><i class="swatch" style="height:0;background:none;border-top:3px '+((s.color??j)===0?'solid':(s.color??j)===2?'dotted':'dashed')+' '+colors[s.color??j]+'"></i>'+html(s.label)+'</span>').join('')+'</div><svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+html(ylab+' versus '+xlab)+'"><title>'+html(ylab+' against '+xlab)+'</title>'+grid+'<path d="M'+L+' '+T+'V'+(H-B)+'H'+(W-R)+'" fill="none" stroke="currentColor" stroke-width="1.5"/>'+paths+(el.id==='live-plot'?'<g id="inspect-marker"><line stroke="currentColor" stroke-dasharray="4 4"/><circle r="5" fill="var(--paper)" stroke="currentColor" stroke-width="2"/></g>':'')+'</svg><p class="note" style="text-align:center;margin:0">Horizontal axis · '+html(xlab)+'</p><div class="note">'+sets.map(s=>html(s.label)+': '+html(xlab)+' = '+html(fmt(s.v[x]))+'; '+html(ylab)+' = '+html(fmt(model(s.v)[m]))).join('<br>')+'</div>';
 const groups=[];
 for(const set of sets){
  let g=groups.find(a=>set.points.every((p,j)=>same(p[1][m],a[0].points[j][1][m])));
  if(g)g.push(set);else groups.push([set])
 }
 const notes=groups.filter(g=>g.length>1).map(g=>g.map(t=>t.label).join(', ')+ ' share the same response at every sampled point. Their markers can lie at different settings.');
 if(flat)notes.unshift('This response stays constant across the selected sweep. The vertical range is expanded for readability.');
 if(notes.length){const info=document.createElement('p');info.className='note sweep-note';info.textContent=notes.join(' ');el.append(info)}
 if(el.id==='live-plot'){
 chartScale={gx,gy,L,R,T,B,W,H,low,high};
 const svg=$('svg',el);svg.addEventListener('click',e=>{const p=new DOMPoint(e.clientX,e.clientY).matrixTransform(svg.getScreenCTM().inverse());inspectValue=low+Math.max(0,Math.min(1,(p.x-L)/(W-L-R)))*(high-low);ins.value=inspectValue;updateInspect()});
 }
}
function current(){const o=model(values);if(!o.every(Number.isFinite))throw Error('Nonfinite model result');return o}
function updateInspect(){const x=d.inputs[axis],v=Number(ins.value),o=values.slice();o[axis]=v;const y=model(o)[metric];$('#inspected').innerHTML='<b>'+html(x[1])+': '+html(fmt(v))+'</b><br><b>'+html(d.steps[metric][1])+': '+html(fmt(y))+'</b>';$('#inspected').dataset.x=v;$('#inspected').dataset.y=y;inspectValue=v;
 if(chartScale){const {gx,gy,T,H,B}=chartScale,g=$('#inspect-marker');if(g){const l=$('line',g),c=$('circle',g);l.setAttribute('x1',gx(v));l.setAttribute('x2',gx(v));l.setAttribute('y1',T);l.setAttribute('y2',H-B);c.setAttribute('cx',gx(v));c.setAttribute('cy',gy(y));}}}
const caseSets=(x,n)=>['a','b','c'].map((k,i)=>({label:'Example '+k.toUpperCase(),color:i,v:d[k],points:curve(d[k],x,n)}));
const mx=$('#map-x'),my=$('#map-y'),miX=$('#map-inspect-x'),miY=$('#map-inspect-y');
mx.value=mapX;my.value=mapY;
function mapValue(k,f){const i=d.inputs[k];return f===1?i[3]:i[2]+f*(i[3]-i[2])}
function mapFraction(k,v){const i=d.inputs[k];return (v-i[2])/(i[3]-i[2])}
function resetMap(){miX.value=Math.round(mapFraction(mapX,values[mapX])*1000);miY.value=Math.round(mapFraction(mapY,values[mapY])*1000)}
function mapInspect(){
 if(!mapState)return;const {L,T,W,H}=mapState,fx=+miX.value/1000,fy=+miY.value/1000,a=mapValue(mapX,fx),b=mapValue(mapY,fy),v=values.slice();v[mapX]=a;v[mapY]=b;const z=model(v)[metric],g=$('#map-marker');g.setAttribute('cx',L+W*fx);g.setAttribute('cy',T+H*(1-fy));
 const box=$('#map-inspected');box.dataset.x=a;box.dataset.y=b;box.dataset.z=z;box.innerHTML='<b>'+html(d.inputs[mapX][1])+': '+html(fmt(a))+'</b><br><b>'+html(d.inputs[mapY][1])+': '+html(fmt(b))+'</b><br><b>'+html(d.steps[metric][1])+': '+html(fmt(z))+'</b>';
}
let lastMap='';function mapRender(){const key=JSON.stringify([mapX,mapY,metric,...values.map((v,i)=>i===mapX||i===mapY?null:v)]);if(lastMap===key){mapInspect();return}lastMap=key;
 const n=31,L=74,T=12,W=412,H=226,z=[];let min=Infinity,max=-Infinity;
 for(let j=0;j<n;j++)for(let i=0;i<n;i++){let v=values.slice();v[mapX]=mapValue(mapX,i/(n-1));v[mapY]=mapValue(mapY,j/(n-1));let y=model(v)[metric];min=Math.min(min,y);max=Math.max(max,y);z.push(y)}
 if(same(min,max))max=min;
 const col=f=>{let a=Math.max(0,Math.min(1,f));const c=[Math.round(231-198*a),Math.round(241-153*a),Math.round(249-96*a)];return 'rgb('+c.join(',')+')'};
 let cells='';const dx=W/(n-1),dy=H/(n-1);
 for(let j=0;j<n;j++)for(let i=0;i<n;i++){let x0=Math.max(0,(i-.5)*dx),x1=Math.min(W,(i+.5)*dx),y0=Math.max(0,(n-1-j-.5)*dy),y1=Math.min(H,(n-1-j+.5)*dy),f=max===min?.5:(z[j*n+i]-min)/(max-min);cells+='<rect x="'+(L+x0)+'" y="'+(T+y0)+'" width="'+(x1-x0+.2)+'" height="'+(y1-y0+.2)+'" fill="'+col(f)+'"/>'}
 let ticks='';for(let i=0;i<5;i++){const f=i/4;ticks+='<text x="'+(L+W*f)+'" y="'+(T+H+21)+'" text-anchor="middle" fill="currentColor">'+html(fmt(mapValue(mapX,f),4))+'</text><text x="'+(L-7)+'" y="'+(T+H*(1-f)+4)+'" text-anchor="end" fill="currentColor">'+html(fmt(mapValue(mapY,f),4))+'</text>'}
 $('#map-fixed').textContent='Fixed: '+d.inputs.map((q,i)=>i===mapX||i===mapY?null:q[1]+' = '+fmt(values[i])).filter(Boolean).join('; ');
 $('#map-label-x').textContent='Inspect '+d.inputs[mapX][1];$('#map-label-y').textContent='Inspect '+d.inputs[mapY][1];
 const el=$('#map-plot');el.innerHTML='<div class="metric-title">Vertical coordinate · '+html(d.inputs[mapY][1])+'</div><svg viewBox="0 0 520 268" role="img" aria-label="'+html(d.steps[metric][1]+' response map')+'">'+cells+'<rect x="'+L+'" y="'+T+'" width="'+W+'" height="'+H+'" fill="none" stroke="currentColor"/>'+ticks+'<circle id="map-marker" r="6" fill="none" stroke="#d65717" stroke-width="3"/></svg><p class="note">Horizontal coordinate · '+html(d.inputs[mapX][1])+'</p><div class="metric-title">Color · '+html(d.steps[metric][1])+'</div><div class="map-gradient"'+(min===max?' style="background:rgb(132,165,201)"':'')+'></div><div class="color-ticks"><span>'+html(fmt(min))+'</span><span>'+html(fmt((min+max)/2))+'</span><span>'+html(fmt(max))+'</span></div><p class="note">31 × 31 calculated nodes; colors use the nearest grid node. The inspector calculates the exact selected coordinate.</p>';
 if(max===min){$('.color-ticks',el).textContent='Constant across this grid · '+fmt(min)}
 mapState={L,T,W,H};const svg=$('svg',el);svg.addEventListener('click',e=>{let p=new DOMPoint(e.clientX,e.clientY).matrixTransform(svg.getScreenCTM().inverse());miX.value=Math.round(1000*Math.max(0,Math.min(1,(p.x-L)/W)));miY.value=Math.round(1000*Math.max(0,Math.min(1,1-(p.y-T)/H)));mapInspect()});mapInspect();
}
mx.onchange=()=>{mapX=+mx.value;if(mapX===mapY){mapY=d.inputs.findIndex((_,i)=>i!==mapX);my.value=mapY}resetMap();mapRender()};
my.onchange=()=>{mapY=+my.value;if(mapX===mapY){mapX=d.inputs.findIndex((_,i)=>i!==mapY);mx.value=mapX}resetMap();mapRender()};
miX.oninput=miY.oninput=mapInspect;
$('#apply-map').onclick=()=>{let v=values.slice();v[mapX]=mapValue(mapX,+miX.value/1000);v[mapY]=mapValue(mapY,+miY.value/1000);load(v)};
function render(message=''){
 const o=current();const pts=curve(values,axis,count);let sets=[{label:'Current',color:0,v:values,points:pts}];if(overlay)sets=[...caseSets(axis,count),{label:'Current',color:3,v:values,points:pts}];if(ref)sets.push({label:'Saved reference',color:4,v:ref,points:curve(ref,axis,count)});
 chart($('#live-plot'),sets,axis,metric);
 $('#readout').innerHTML=o.map((v,j)=>'<div class="result"><small>'+html(d.steps[j][1])+'</small><strong data-output="'+v+'">'+html(fmt(v))+'</strong></div>').join('');
 ins.min=d.inputs[axis][2];ins.max=d.inputs[axis][3];ins.value=Math.max(+ins.min,Math.min(+ins.max,inspectValue));updateInspect();mapRender();
 $('#lab-status').textContent=message||count.toLocaleString('en-US')+' calculated points; filled markers show current settings. '+(ref?'Reference saved.':'Save the current case to compare curves.');
}
function setInput(j,v,from){const i=d.inputs[j];if(!Number.isFinite(v))return;v=Math.min(i[3],Math.max(i[2],v));values[j]=v;$('#range-'+j).value=v;if(from!=='number')$('#value-'+j).value=String(v);if(j===axis)inspectValue=v;resetMap();render()}
d.inputs.forEach((i,j)=>{$('#range-'+j).oninput=e=>setInput(j,Number(e.target.value),'range');$('#value-'+j).oninput=e=>{if(e.target.value!==''&&Number(e.target.value)>=i[2]&&Number(e.target.value)<=i[3])setInput(j,Number(e.target.value),'number')};$('#value-'+j).onchange=e=>{if(e.target.value!==''&&Number.isFinite(Number(e.target.value)))setInput(j,Number(e.target.value),'number');e.target.value=String(values[j])}});
function load(v){values=v.slice();inspectValue=v[axis];resetMap();d.inputs.forEach((i,j)=>{$('#range-'+j).value=v[j];$('#value-'+j).value=String(v[j])});render()}
$('#load-a').onclick=()=>load(d.a);$('#load-b').onclick=()=>load(d.b);$('#load-c').onclick=()=>load(d.c);$('#load-b-link').onclick=()=>{axis=d.x;metric=d.metric;ax.value=axis;met.value=metric;ref=null;overlay=true;$('#overlay').setAttribute('aria-pressed','true');load(d.c)};
$('#overlay').onclick=()=>{overlay=!overlay;$('#overlay').setAttribute('aria-pressed',String(overlay));render()};
$('#run-guide').onclick=()=>{axis=d.guided.x;metric=d.guided.metric;ax.value=axis;met.value=metric;mapX=axis;mapY=d.inputs.findIndex((_,i)=>i!==mapX);mx.value=mapX;my.value=mapY;overlay=false;ref=null;$('#overlay').setAttribute('aria-pressed','false');load(d.guided.start);$('#lab-status').textContent='Guided inputs loaded. Adjust '+d.inputs[axis][1]+' and read '+d.steps[metric][1]+'.';$('#live-plot').scrollIntoView({behavior:'smooth',block:'center'})};
$('#save-ref').onclick=()=>{ref=values.slice();render('Reference saved from current inputs.')};$('#clear-ref').onclick=()=>{ref=null;render('Reference cleared.')};
ax.onchange=()=>{axis=+ax.value;inspectValue=values[axis];render()};met.onchange=()=>{metric=+met.value;render()};res.onchange=()=>{count=+res.value;render()};ins.oninput=updateInspect;
$('#export').onclick=()=>{const quote=s=>'"'+String(s).replace(/"/g,'""')+'"';let sets=overlay?[...caseSets(axis,count),{label:'Current',v:values,points:curve(values,axis,count)}]:[{label:'Current',v:values,points:curve(values,axis,count)}];if(ref)sets.push({label:'Saved reference',v:ref,points:curve(ref,axis,count)});const rows=[[d.inputs[axis][1],...sets.flatMap(t=>d.steps.map(s=>t.label+' · '+s[1]))]];sets[0].points.forEach((p,j)=>rows.push([p[0],...sets.flatMap(t=>t.points[j][1])]));const url=URL.createObjectURL(new Blob([rows.map(r=>r.map(quote).join(',')).join('\r\n')],{type:'text/csv'}));const link=document.createElement('a');link.href=url;link.download='NAN'+String(no).padStart(2,'0')+'-simulation.csv';link.click();setTimeout(()=>URL.revokeObjectURL(url),4000)};
chart($('#comparison-plot'),caseSets(axis,401),axis,metric);
resetMap();render();
$$('.problem').forEach(p=>{$('.check-answer',p).onclick=()=>{const inp=$('input',p),fb=$('.feedback',p);if(!inp.value){fb.textContent='Enter a numerical answer with the requested units.';return}const a=+p.dataset.answer,v=+inp.value,ok=Math.abs(a-v)<=Math.max(1e-30,Math.abs(a)*.005);fb.textContent=ok?'Correct within 0.5% tolerance.':'Not yet. Check the conversion, sign and intermediate quantities.'}});
const quiz=$('#quiz');quiz.onsubmit=e=>{e.preventDefault();let score=0,answered=0;$$('fieldset',quiz).forEach(f=>{const chosen=$('input:checked',f);if(chosen)answered++;const c=f.dataset.correct;if(chosen?.value===c)score++;$$('label',f).forEach(l=>{l.classList.remove('correct','incorrect');const v=$('input',l);if(v.value===c)l.classList.add('correct');else if(v.checked)l.classList.add('incorrect')});$('.why',f).hidden=false});recordQuiz(quiz,score);$('#score').textContent=score+' / '+$$('fieldset',quiz).length+' correct · '+answered+' answered'};
quiz.onreset=()=>{$$('.why',quiz).forEach(x=>x.hidden=true);$$('label',quiz).forEach(l=>l.classList.remove('correct','incorrect'));$('#score').textContent=''};
setUpExamples(d,chart,curve,html);
})();
