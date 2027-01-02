'use strict';
const $=(s,p=document)=>p.querySelector(s), list=(s,p=document)=>Array.from(p.querySelectorAll(s)), el=id=>document.getElementById(id), say=(id,v)=>el(id).textContent=v;
const id=+document.body.dataset.n,m=labs[id],pad=x=>String(x).padStart(2,'0'),slug=n=>'icv-'+pad(n),link=n=>'../lessons/'+slug(n)+'.html',study='chemeverse:study:v1',dk='chemeverse:done:v1';
const memory=new Map(),sessionKey=k=>'icv:v8:session:'+k;
let storageMode='browser';
function getSaved(k,fallback){
 if(memory.has(k))return memory.get(k);
 try{const v=sessionStorage.getItem(sessionKey(k));if(v!==null){storageMode='tab';return JSON.parse(v)}}catch{}
 try{return JSON.parse(localStorage.getItem(k)??'null')??fallback}catch{return fallback}
}
function persist(k,x){
 memory.set(k,x);const text=JSON.stringify(x);
 try{localStorage.setItem(k,text);try{sessionStorage.removeItem(sessionKey(k))}catch{} return true}catch{}
 try{sessionStorage.setItem(sessionKey(k),text);storageMode='tab';return true}catch{storageMode='page';return false}
}
window.addEventListener('storage',e=>{if(e.key){memory.delete(e.key);refreshProgress()}});window.addEventListener('pageshow',e=>{if(e.persisted){memory.clear();refreshProgress()}});
const record=()=>({version:1,recent:[],bookmarks:[],attempts:[],...getSaved(study,{})}),done=()=>getSaved(dk,[]);
function refreshProgress(){
 const a=done(),savedList=record().bookmarks,n=lessons.filter((t,i)=>a.includes(slug(i+1))).length;
 if(storageMode!=='browser'){let msg=el('saveInfo');if(!msg){msg=document.createElement('small');msg.id='saveInfo';msg.className='storage-info';(id?$('.meta'):$('.count')).append(msg)}msg.textContent=storageMode==='tab'?'Browser storage unavailable. Progress lasts in this tab.':'Storage unavailable. Progress lasts on this page.'}
 list('li[data-code]').forEach(t=>{let b=a.includes(slug(+t.dataset.code.slice(-2)));t.classList.toggle('done',b);if($('small',t))$('small',t).textContent=b?'Complete':''});
 if(!id){say('tally',n?' · '+n+' completed':'');let next=lessons.findIndex((x,i)=>!a.includes(slug(i+1)))+1;say('start',n&&next?'Resume ICV'+pad(next)+' →':'Start ICV01 →');el('start').href=link(next||1);return}
 el('tbar').style.width=n*5+'%';say('tcount',n+'/20');
 let b=record().bookmarks.includes(slug(id));say('save-lesson',b?'Bookmarked':'Bookmark');el('save-lesson').setAttribute('aria-pressed',String(b));say('mark-done',a.includes(slug(id))?'Mark incomplete':'Mark lesson complete');say('done-state',a.includes(slug(id))?'Completed.':'')
}
function flipICV(a,x){return a.includes(x)?a.filter(y=>y!==x):[...a,x]}
const menu=document.createElement('button');menu.textContent='Menu';menu.className='ghost navtoggle';menu.setAttribute('aria-expanded','false');menu.onclick=()=>{let open=$('header').classList.toggle('unfold');menu.setAttribute('aria-expanded',String(open))};$('header .wrap').append(menu);
let theme=getSaved('icv-scheme','');if(theme)document.documentElement.dataset.theme=theme;
el('theme').onclick=()=>{theme=(theme?theme==='dark':matchMedia('(prefers-color-scheme: dark)').matches)?'light':'dark';document.documentElement.dataset.theme=theme;persist('icv-scheme',theme)};
function openSearch(saved=false){
 const q=el('q');q.value='';el('search').setAttribute('aria-label',saved?'My learning':'Search lessons');q.placeholder=saved?'Search bookmarks and completed lessons':'Search ICV lessons…';const a=done(),b=record().bookmarks;
 q.oninput=()=>{const term=q.value.trim().toLowerCase();el('results').innerHTML=lessons.map((u,i)=>{let k=slug(i+1),kept=b.includes(k),passed=a.includes(k);return (!saved||kept||passed)&&[u.id,u.t,u.c,u.s,u.q].join(' ').toLowerCase().includes(term)?'<li><a href="'+link(i+1)+'">'+u.id+' · '+u.t+(passed?' · Complete':'')+(kept?' · Saved':'')+'</a></li>':''}).join('')||'<li>'+(saved?'No matching saved lessons. Bookmark or complete a lesson to see it here.':'No results for this search.')+'</li>'};q.oninput();if(!el('search').open)el('search').showModal();q.focus()
}
el('open-search').onclick=()=>openSearch();$('a[href="#search"]').onclick=e=>{e.preventDefault();openSearch(true)};
document.addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();openSearch()}});
window.addEventListener('pageshow',refreshProgress);refreshProgress();if(location.hash==='#search'||location.hash==='#progress')openSearch(true);
if(id){
const zdlg=el('zoom'),pane=$('div',zdlg);
zdlg.setAttribute('aria-label','Illustration viewer');
pane.className='zoom-pane';
pane.tabIndex=0;
pane.setAttribute('role','region');
pane.setAttribute('aria-label','Enlarged figure. Scroll or swipe to pan.');
const bar=document.createElement('nav');
bar.className='zoom-tools';bar.setAttribute('aria-label','Zoom controls');
bar.innerHTML='<button class="ghost" type="button" id="less" aria-label="Zoom out">−</button><output id="magnification" aria-live="polite"></output><button class="ghost" type="button" id="more" aria-label="Zoom in">+</button><button class="ghost" type="button" id="fit">Fit</button>';
const dismiss=zdlg.querySelector('button');dismiss.onclick=()=>zdlg.close();dismiss.id='closeZoom';bar.append(dismiss);
zdlg.prepend(bar);
const surface=document.createElement('div');surface.className='zoom-surface';pane.append(surface);
let magnification=1;
function magnify(next,initial=false){
 const cx=(pane.scrollLeft+pane.clientWidth/2)/Math.max(1,pane.scrollWidth);
 const cy=(pane.scrollTop+pane.clientHeight/2)/Math.max(1,pane.scrollHeight);
 magnification=Math.max(1,Math.min(4,next));
 surface.style.width=magnification*100+'%';
 el('less').disabled=magnification<=1;el('more').disabled=magnification>=4;
 say('magnification',Math.round(magnification*100)+'%');
 pane.scrollLeft=initial?0:cx*pane.scrollWidth-pane.clientWidth/2;
 pane.scrollTop=initial?0:cy*pane.scrollHeight-pane.clientHeight/2;
}
el('more').onclick=()=>magnify(magnification+.5);
el('less').onclick=()=>magnify(magnification-.5);
el('fit').onclick=()=>magnify(1,true);
function showDiagram(markup){
 surface.innerHTML=markup.replace(/\bid="([^"]+)"/g,'id="viewer-$1"').replace(/url\(#/g,'url(#viewer-').replace(/href="#/g,'href="#viewer-');
 zdlg.showModal();magnify(pane.clientWidth<490?2:1,true);
 pane.focus({preventScroll:true});
}
zdlg.addEventListener('close',()=>{if(!zdlg.open)surface.replaceChildren()});

 for(const chart of list('.inspect')){
  for(const row of list('.datum',chart))row.onclick=()=>{
   list('.datum',chart).forEach(r=>r.setAttribute('aria-pressed',String(r===row)));
   const index=list('.datum',chart).indexOf(row);
   list('.visstate',chart).forEach((panel,i)=>panel.hidden=i!==index);
  };
 }
 for(const button of list('.visimage'))button.onclick=()=>{
    showDiagram(button.innerHTML)
 };
 const menuList=$('.side-toggle'),sidebar=$('.side'),lessonLinks=el('lesson-list');
 const mobileSidebar=matchMedia('(max-width:900px)');
 function showActiveLesson(){
  const pane=mobileSidebar.matches?lessonLinks:sidebar;
  const current=$('a[aria-current="page"]',lessonLinks);
  if(!current||!current.offsetHeight||!pane.clientHeight)return;
  const area=pane.getBoundingClientRect(),item=current.getBoundingClientRect();
  if(item.bottom>area.bottom-pane.clientHeight*0.22||item.top<area.top)
   pane.scrollTop+=item.top-area.top-(pane.clientHeight-item.height)/2;
 }
 menuList.onclick=()=>{
  const expanded=menuList.getAttribute('aria-expanded')!=='true';
  menuList.setAttribute('aria-expanded',String(expanded));
  if(expanded)showActiveLesson();
 };
 mobileSidebar.addEventListener?.('change',showActiveLesson);
 window.addEventListener('resize',showActiveLesson);
 // Module folds above the selected lesson change its offset inside the scroll pane.
 lessonLinks.addEventListener('toggle',e=>{
  if(e.target.open && e.target.contains($('a[aria-current="page"]',lessonLinks)))showActiveLesson();
 },true);
 if(typeof ResizeObserver!=='undefined'){
  const observeMenu=new ResizeObserver(showActiveLesson);
  observeMenu.observe(sidebar);
  observeMenu.observe(lessonLinks);
 }
 showActiveLesson();
 if(document.fonts)document.fonts.ready.then(showActiveLesson);

 el('save-lesson').onclick=()=>{const s=record();s.bookmarks=flipICV(s.bookmarks,slug(id));persist(study,s);refreshProgress()};
 el('mark-done').onclick=()=>{let ok=persist(dk,flipICV(done(),slug(id)));refreshProgress();if(!ok)say('done-state','Page only')};
 if(self===top){const s=record();s.recent=Array.from(new Set([slug(id),...s.recent])).slice(0,12);persist(study,s);refreshProgress()}
 const links=list('#toc a');function active(){let a=links.filter(t=>$(t.hash).getBoundingClientRect().top<170).at(-1)||links[0];if(window.scrollY+innerHeight>=document.documentElement.scrollHeight-5)a=links.at(-1);links.forEach(t=>t.classList.toggle('on',a===t))}
 window.addEventListener('scroll',active,{passive:true});active();
 $('.art').onclick=()=>{showDiagram($('.art').innerHTML)};
const labUI=()=>{
const l=labs[id],A=l.controls,fmt=x=>x==null?'No clearance':Math.abs(x)<1e-12?'0':Math.abs(x)<0.001?x.toExponential(2):Number(x.toPrecision(Number.isInteger(x)?12:4)).toLocaleString('en-US',{maximumFractionDigits:6});
const controls=el('sliders');
const options=a=>a.map((c,i)=>'<option value="'+i+'">'+c+'</option>').join('');
el('vary').innerHTML=options(A.map(c=>c.label));el('observe').innerHTML=options(l.outputs);
controls.innerHTML=A.map((c,i)=>'<div><label for="input'+i+'">'+c.label+'</label><strong></strong><input type="range" min="'+c.min+'" max="'+c.max+'" step="'+c.step+'" value="'+c.start+'" id="input'+i+'"></div>').join('');
const ins=list('input',controls),values=()=>ins.map(x=>+x.value),labels=list('strong',controls);
let timer=null,saved=null,grid=[],pixNow=null;
const original=A.map(c=>c.start);
const makeGrid=(v,k)=>{let c=A[k];return Array.from({length:1+Math.round((c.max-c.min)/c.step)},(_,j)=>{let w=v.slice();w[k]=+(c.min+j*c.step).toFixed(6);return [w[k],...l.model(w).v]})};
function chart(k,h,data,x){
 const xy=data.map(row=>[row[0],row[1+h]]),ys=xy.map(p=>p[1]).filter(y=>y!==null);
 const lo=Math.min(...ys),hi=Math.max(...ys);
 const flat=ys.length&&hi-lo<=1e-11*Math.max(1,Math.abs(hi),Math.abs(lo));
 const mid=(lo+hi)/2, pad=Math.max(1,Math.abs(mid)*0.02);
 const ymin=flat?mid-pad:lo,ymax=flat?mid+pad:hi;
 const X=t=>75+(t-A[k].min)*289/(A[k].max-A[k].min),Y=t=>152-(t-ymin)*128/(ymax-ymin);
 let lines='',p='',off=true;
 for(let j=0;j<3;j++){
 let y=ymin+(ymax-ymin)*j/2,a=A[k].min+(A[k].max-A[k].min)*j/2;
 if(ys.length)lines+='<path d="M75 '+Y(y)+'h289" stroke="var(--rule)"/><text x="68" y="'+(Y(y)+5)+'" text-anchor="end">'+fmt(y)+'</text>';
 lines+='<text x="'+X(a)+'" y="178" text-anchor="middle">'+fmt(a)+'</text>'
 }
 for(let [a,y] of xy){if(y===null){off=true;continue}p+=(off?'M':'L')+X(a)+' '+Y(y)+' ';off=false}
 let b=xy.find(q=>Math.abs(q[0]-x)<.000001)?.[1];
 el('plot').innerHTML='<svg viewBox="0 0 398 190" role="img" aria-label="'+l.outputs[h]+' by '+A[k].label+'">'+lines+'<path fill="none" stroke="var(--line)" stroke-width="3" d="'+p+'"/><path d="M'+X(x)+' 18V154" stroke="var(--muted)" stroke-dasharray="4 3"/>'+(b==null?'':('<circle cx="'+X(x)+'" cy="'+Y(b)+'" r="5" fill="var(--ink)"/>'))+xy.filter(a=>a[1]!=null).map(([a,y])=>'<circle cx="'+X(a)+'" cy="'+Y(y)+'" r="2.5" fill="var(--line)"/>').join('')+'</svg>';
 if(!ys.length)el('plot').innerHTML='<div class="empty-chart" role="status"><b>No finite clearance time</b>Processing capacity must exceed the arrival rate. Changing the outage duration alone cannot clear this queue.</div>';
 say('xcap',A[k].label);say('ycap',l.outputs[h]);say('which',b===null?'No finite clearance here. Missing points have no finite value.':'Selected point · '+fmt(x)+' → '+fmt(b)+(ys.length!==xy.length?' · No point means no finite clearance.':''));
 el('swept').innerHTML='<thead><tr><th>'+A[k].label+'</th><th>'+l.outputs[h]+'</th></tr></thead><tbody>'+xy.map(([a,y])=>'<tr><td>'+fmt(a)+'</td><td>'+fmt(y)+'</td></tr>').join('')+'</tbody>'
}
function images(f){
 pixNow=f;let panel=el('pixels');panel.hidden=false;
 let names=['Reference objects','Raw intensity','Filtered intensity','Threshold','Final labels','Pixel errors'];
 const rgb=['#142138','#72daca','#f1aa65','#849fff','#f38e7d','#88c8fe','#e0c865','#c6a6ed','#a5d878'];
 let sources=['truth','raw','gray','threshold','label','diff'];
 if(!panel.children.length)panel.innerHTML=names.map((s,i)=>'<button class="plane" aria-label="Enlarge '+s+'"><canvas width="120" height="80"></canvas>'+s+'</button>').join('');
 list('canvas',panel).forEach((can,i)=>{let ctx=can.getContext('2d'),img=ctx.createImageData(W,H),d=img.data;
 for(let j=0;j<W*H;j++){let n=f[sources[i]]?.[j],c=i===5?(f.mask[j]?(f.truth[j]?'#70dcc6':'#ffaf61'):(f.truth[j]?'#d8baff':rgb[0])):i===3?n?'#eeeefc':rgb[0]:rgb[n?1+(n-1)%8:0];
 for(let a=0;a<3;a++)d[4*j+a]=i===1||i===2?n:parseInt(c.slice(1+2*a,3+2*a),16);d[j*4+3]=255}
 ctx.putImageData(img,0,0);
 can.parentNode.onclick=()=>{showDiagram('<img style="width:100%;image-rendering:pixelated" src="'+can.toDataURL()+'" alt="'+names[i]+'"><p>'+names[i]+' · 120 × 80 pixels</p>')}
 });
 say('errors','Pixel errors · Green correct foreground '+f.tp+' · Orange extra '+f.fp+' · Violet missed '+f.fn+'. Region colours repeat after eight labels.');
 const h=Array(32).fill(0);f.raw.forEach(x=>h[Math.floor(x/8)]++);let top=Math.max(...h);
 el('hist').innerHTML='<svg viewBox="0 0 360 92" role="img" aria-label="Histogram of raw intensities in bins of eight digital numbers">'+h.map((v,j)=>'<rect x="'+(18+10*j)+'" y="'+(66-58*v/top)+'" width="9" height="'+(58*v/top)+'" fill="var(--line)"><title>'+j*8+'–'+(j*8+7)+' DN · '+v+' pixels</title></rect>').join('')+'<text x="10" y="85">0</text><text x="184" y="85" text-anchor="middle">Raw intensity (DN)</text><text x="320" y="85">255</text></svg>';
 say('histcap','Most populated bin · '+8*h.indexOf(top)+'–'+(8*h.indexOf(top)+7)+' DN · '+top+' pixels');
}
function render(){
 let v=values(),q=l.model(v),k=+el('vary').value,h=+el('observe').value;
 labels.forEach((a,i)=>a.textContent=fmt(v[i]));
 el('metrics').innerHTML=q.v.map((y,i)=>'<div><b>'+fmt(y)+'</b><span>'+l.outputs[i]+'</span>'+(saved?'<small>Saved · '+fmt(saved.v[i])+'</small>':'')+'</div>').join('');
 say('explain',q.t);grid=makeGrid(v,k);chart(k,h,grid,v[k]);
 if(q.f)images(q.f)
}
function stop(){clearInterval(timer);timer=null;say('play','Replay')}
function preset(x){stop();ins.forEach((a,i)=>a.value=String(x[i]));render()}
function advance(){let k=+el('vary').value,c=A[k],a=ins[k];a.value=+a.value>=c.max?c.min:+(+a.value+c.step).toFixed(6);render()}
function clear(){saved=null;say('saved','');say('keep','Save comparison')}
function csv(name,rows){let b=new Blob([rows.map(row=>row.map(x=>x===null?'No clearance':x).join(',')).join('\n')],{type:'text/csv'}),a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name+'.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1500)}
ins.forEach((a,i)=>a.oninput=()=>{stop();el('vary').value=i;render()});
el('observe').onchange=()=>{stop();render()};el('vary').onchange=()=>{stop();render()};
el('standard').onclick=()=>preset(original);el('stress').onclick=()=>preset(l.stress);
el('reset').onclick=()=>{clear();el('vary').value=0;el('observe').value=0;preset(original)};
el('keep').onclick=()=>{if(saved)clear();else{let v=values();saved=l.model(v);say('keep','Clear comparison');say('saved','Saved · '+A.map((c,j)=>c.label+' '+fmt(v[j])).join(' · '))}render()};
el('play').onclick=()=>{if(timer){stop();return}say('play','Pause');timer=setInterval(advance,500);advance()};el('step').onclick=()=>{stop();advance()};
el('csv').onclick=()=>csv('ICV'+pad(id)+'-sweep',[[A[+el('vary').value].label,...l.outputs],...grid]);
if(el('frameCSV'))el('frameCSV').onclick=()=>csv('ICV'+pad(id)+'-pixels',[['x','y','reference','raw','filtered','threshold','component'],...Array.from(pixNow.raw,(x,j)=>[j%W,Math.floor(j/W),pixNow.truth[j],x,pixNow.gray[j],pixNow.threshold[j],pixNow.label[j]])]);
window.addEventListener('pagehide',stop);render()
};labUI()
 let worker,queue={},seq=0;
 list('.codebox').forEach(box=>{
 const py=$('.py',box),xl=$('.xl',box),copy=$('.copy',box),run=$('.execute',box),reset=$('.resetCode',box),out=$('output',box),base=out.textContent;
 const xlNote=document.createElement('p');xlNote.className='excel-result';xlNote.textContent=base;xl.append(xlNote);
 list('.lang',box).forEach((b,i)=>b.onclick=()=>{out.hidden=py.hidden=run.hidden=reset.hidden=!!i;xl.hidden=!i;copy.textContent='Copy';list('.lang',box).forEach(t=>t.setAttribute('aria-pressed',String(t===b)))});
 copy.onclick=async()=>{try{await navigator.clipboard.writeText(py.hidden?$('pre',xl).textContent:py.value);copy.textContent='Copied'}catch{if(!py.hidden)py.select();else{let r=document.createRange();r.selectNodeContents($('pre',xl));getSelection().removeAllRanges();getSelection().addRange(r)}copy.textContent='Selected · copy manually'}};
 reset.onclick=()=>{py.value=py.defaultValue;out.textContent=base};
 py.addEventListener('input',()=>{if(!run.disabled)out.textContent='Code edited. Run to update the result.'});
 run.onclick=()=>{
 if(location.protocol==='file:'){out.textContent='Run the included Python script locally or serve the course folder over HTTP. See START_HERE.md.';return}
 if(!worker){try{worker=new Worker('../icv/assets/python-worker.js',{type:'module'})}catch{out.textContent='Python is unavailable here. Run the script in the student ZIP.';return}worker.onmessage=e=>{let d=e.data;queue[d.id]?.(d)};worker.onerror=()=>{Object.values(queue).forEach(fn=>fn({type:'fail',error:'Python worker unavailable. Use the included offline script.'}));worker?.terminate();worker=null}}
 const j=++seq;run.disabled=true;reset.disabled=true;py.readOnly=true;out.textContent='Loading Python…';const timer=setTimeout(()=>{worker?.terminate();worker=null;Object.values(queue).forEach(fn=>fn({type:'fail',error:'Execution stopped after 60 s. Try again.'}))},60000);
 queue[j]=d=>{if(d.type==='running')out.textContent='';if(d.type==='flood')out.textContent+='Output truncated.\n';if(d.type==='out')out.textContent+=d.text;if(['fail','failed','done'].includes(d.type)){if(d.error||d.type==='failed')out.textContent=(d.error||d.text);else if(!out.textContent.trim())out.textContent='Finished without output. Use print() to display a value.';clearTimeout(timer);run.disabled=false;reset.disabled=false;py.readOnly=false;delete queue[j]}};
 worker.postMessage({id:j,code:py.value})
 }
 });
 const fields=list('#graded fieldset');fields.forEach(t=>t.dataset.msg=$('.response',t).textContent);
 el('graded').onsubmit=e=>{e.preventDefault();let score=0,n=0;
 fields.forEach(t=>{let sel=$(':checked',t),ok=sel&&sel.value===t.dataset.key,p=$('.response',t);if(sel)n++;if(ok)score++;p.hidden=false;p.textContent=sel?(ok?'Correct. ':'Review. ')+t.dataset.msg:'Choose an answer.'});
 say('score',score+' / 5'+(n<5?' · '+(5-n)+' unanswered':''));
 };
 el('graded').onreset=()=>{list('.response').forEach(p=>p.hidden=true);say('score','')};
 el('graded').onchange=e=>{const p=$('.response',e.target.closest('fieldset'));if(p)p.hidden=true;if(el('score').textContent)say('score','Grade again to update your score.')};
}

if(id){
 function openProof(){
  if(location.hash==='#derivation'){
   const proof=el('derivation');
   proof.open=true;
   const position=()=>{if(location.hash==='#derivation'&&proof.open)proof.scrollIntoView({block:'start'})};
   if(document.fonts)document.fonts.ready.then(position);else position();
  }
 }
 window.addEventListener('hashchange',openProof);
 openProof();
 const examples=list('.dcase button');
 examples.forEach((button,i)=>button.onclick=()=>{
   examples.forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j)));
   list('.dout').forEach((p,j)=>p.hidden=i!==j);
 });
}
