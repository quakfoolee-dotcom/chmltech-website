'use strict';
const $=(s,p=document)=>p.querySelector(s), list=(s,p=document)=>Array.from(p.querySelectorAll(s)), el=id=>document.getElementById(id), say=(id,v)=>el(id).textContent=v;
const id=+document.body.dataset.n,m=M[id],pad=x=>String(x).padStart(2,'0'),slug=n=>'dei-'+pad(n),link=n=>'../lessons/'+slug(n)+'.html',study='chemeverse:study:v1',dk='chemeverse:done:v1';
const memory=new Map(),sessionKey=k=>'dei:v8:session:'+k;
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
 if(!id){say('tally',n?' · '+n+' completed':'');let next=lessons.findIndex((x,i)=>!a.includes(slug(i+1)))+1;say('start',n&&next?'Resume DEI'+pad(next)+' →':'Start DEI01 →');el('start').href=link(next||1);return}
 el('tbar').style.width=n*5+'%';say('tcount',n+'/20');
 let b=record().bookmarks.includes(slug(id));say('save-lesson',b?'Bookmarked':'Bookmark');el('save-lesson').setAttribute('aria-pressed',String(b));say('mark-done',a.includes(slug(id))?'Mark incomplete':'Mark lesson complete');say('done-state',a.includes(slug(id))?'Completed.':'')
}
function flipDEI(a,x){return a.includes(x)?a.filter(y=>y!==x):[...a,x]}
const menu=document.createElement('button');menu.textContent='Menu';menu.className='ghost navtoggle';menu.setAttribute('aria-expanded','false');menu.onclick=()=>{let open=$('header').classList.toggle('unfold');menu.setAttribute('aria-expanded',String(open))};$('header .wrap').append(menu);
let theme=getSaved('dei-scheme','');if(theme)document.documentElement.dataset.theme=theme;
el('theme').onclick=()=>{theme=(theme?theme==='dark':matchMedia('(prefers-color-scheme: dark)').matches)?'light':'dark';document.documentElement.dataset.theme=theme;persist('dei-scheme',theme)};
function openSearch(saved=false){
 const q=el('q');q.value='';el('search').setAttribute('aria-label',saved?'My learning':'Search lessons');q.placeholder=saved?'Search bookmarks and completed lessons':'Search DEI lessons…';const a=done(),b=record().bookmarks;
 q.oninput=()=>{const term=q.value.trim().toLowerCase();el('results').innerHTML=lessons.map((u,i)=>{let k=slug(i+1),kept=b.includes(k),passed=a.includes(k);return (!saved||kept||passed)&&[u.id,u.t,u.c,u.s,u.q].join(' ').toLowerCase().includes(term)?'<li><a href="'+link(i+1)+'">'+u.id+' · '+u.t+(passed?' · Complete':'')+(kept?' · Saved':'')+'</a></li>':''}).join('')||'<li>'+(saved?'No matching saved lessons. Bookmark or complete a lesson to see it here.':'No results for this search.')+'</li>'};q.oninput();if(!el('search').open)el('search').showModal();q.focus()
}
el('open-search').onclick=()=>openSearch();$('a[href="#search"]').onclick=e=>{e.preventDefault();openSearch(true)};
document.addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();openSearch()}});
window.addEventListener('pageshow',refreshProgress);refreshProgress();if(location.hash==='#search'||location.hash==='#progress')openSearch(true);
if(id){
 for(const chart of list('.inspect')){
  for(const row of list('.datum',chart))row.onclick=()=>{
   list('.datum',chart).forEach(r=>r.setAttribute('aria-pressed',String(r===row)));
   const index=list('.datum',chart).indexOf(row);
   list('.visstate',chart).forEach((panel,i)=>panel.hidden=i!==index);
  };
 }
 for(const button of list('.visimage'))button.onclick=()=>{
    $('#zoom div').innerHTML=button.innerHTML;el('zoom').showModal()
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

 el('save-lesson').onclick=()=>{const s=record();s.bookmarks=flipDEI(s.bookmarks,slug(id));persist(study,s);refreshProgress()};
 el('mark-done').onclick=()=>{let ok=persist(dk,flipDEI(done(),slug(id)));refreshProgress();if(!ok)say('done-state','Page only')};
 if(self===top){const s=record();s.recent=Array.from(new Set([slug(id),...s.recent])).slice(0,12);persist(study,s);refreshProgress()}
 const links=list('#toc a');function active(){let a=links.filter(t=>$(t.hash).getBoundingClientRect().top<170).at(-1)||links[0];if(window.scrollY+innerHeight>=document.documentElement.scrollHeight-5)a=links.at(-1);links.forEach(t=>t.classList.toggle('on',a===t))}
 window.addEventListener('scroll',active,{passive:true});active();
 $('.art').onclick=()=>{$('#zoom div').innerHTML=$('.art').innerHTML;el('zoom').showModal()};
 const rows=list('.controls label'),inputs=rows.map(t=>$('input,select',t)),state=()=>inputs.map(x=>Number(x.value)),vary=el('vary'),observe=el('observe');
 const series={1:'Boundary flow · m³/d',5:'Client signal · flag',7:'Queue depth · MB',8:'Envelope sequence',12:'Arrivals per hour',18:'Lag and age · min'};
 let saved=null,savedInputs=null,detailsOpen=false,timer,exportRows,plotRows,exportName;
 const optionList=items=>items.map((v,i)=>'<option value="'+i+'">'+v+'</option>').join('');
 const tab=(head,data)=>'<table class="symbols"><thead><tr>'+head.map(v=>'<th>'+v+'</th>').join('')+'</tr></thead><tbody>'+data.map(row=>'<tr>'+row.map(v=>'<td>'+v+'</td>').join('')+'</tr>').join('')+'</tbody></table>';
 const display=(x,u)=>x==null?'—':num(x,u==='%'?1:Math.abs(x)<1?4:Math.abs(x)<10?3:2);
 const unit=(x,u)=>x==null?'—':display(x,u)+(u==='%'?'%':u?' '+u:'');
 const fmtK=(j,v)=>m.c[j][5]?.[v]??unit(v,m.c[j][4]);
 
 
 const keys=Object.keys(m.calc(...m.p[0])[0]);
 vary.innerHTML=optionList(m.c.map(k=>k[0]));observe.innerHTML=optionList(series[id]?[series[id],...keys]:keys);
 const choose=[0,1,2,2,1,2,3,2,0,0,0,1,0,2,2,3,2,2,2,2];
 function selectPlot(j){observe.value=String(j+(series[id]?1:0))}
 function stop(){clearInterval(timer);timer=null;say('play','Replay')}
 function preset(i,init=false){
 stop();inputs.forEach((el,j)=>el.value=m.p[i][j]);if(init){vary.value=String(({3:0,4:1,6:1,8:1,9:2,10:0,11:0,13:0,14:0,15:1,16:0,19:0,20:3})[id]??0);if(series[id])observe.value='0';else selectPlot(choose[id-1])}render()}
 function sweep(k,b){
 const c=m.c[k],a=state(),i=Math.round((c[2]-c[1])/c[3]);return f(i+1,j=>{let x=+(c[1]+j*c[3]).toFixed(6);let copy=a.slice();copy[k]=x;if(id===12&&k===2&&copy[1]===0)copy[1]=1;return [c[5]?c[5][x]:x,m.calc(...copy)[0][b][0]]})}
 function meaningful(j,control=false){
 if(control && observe.value==='0' && [5,7,18].includes(id) && !(id===18 && j>2))return;
 const val=state(),res=m.calc(...val)[0];
 let candidates=keys.filter(k=>new Set(sweep(j,k).map(x=>x[1])).size>1);
 const selected=keys[+observe.value-(series[id]?1:0)];
 if(!candidates.includes(selected)&&candidates.length)selectPlot(keys.indexOf(candidates.includes(keys[choose[id-1]])?keys[choose[id-1]]:candidates[0]));
 if(!candidates.length&&series[id])observe.value='0'
 }
 function graph(data,heading,xlabel,sel,discrete,suffix='',raw=false){
 const hourTrace=raw&&id===12;
 const countPlot=!raw&&(!suffix||id===5||(id===11&&suffix==='h')||(id===20&&suffix==='h'));
 const categoricalX=typeof data[0]?.[0]==='string';
 const v=data.map(a=>a[1]).filter(Number.isFinite),a=Math.min(0,...v),b=Math.max(0,...v),span=b-a||1,hi=b===a?1:b;
 const W=410,H=240,Y=x=>186-(x-a)*150/span,X=i=>70+(i+.5)*320/data.length;
 const color='var(--line)',tag=(x,y,t,c='var(--muted)',anchor='middle')=>'<text x="'+x+'" y="'+y+'" text-anchor="'+anchor+'" font-size="15" fill="'+c+'">'+t+'</text>';
 let svg='<svg viewBox="0 0 410 240" role="img" aria-label="'+heading+' by '+xlabel+'">';
 const divisions=(countPlot||raw&&[5,8,12].includes(id))?([4,3,2,1].find(z=>(hi-a)%z===0)||1):4;for(let j=0;j<=divisions;j++){const tick=a+(hi-a)*j/divisions,y=Y(tick);svg+='<path d="M70 '+y+'H390" stroke="var(--rule)"/>'+tag(64,y+5,Math.abs(tick)>=10000?num(tick/1000,1)+'k':num(tick,Math.abs(tick)<1?4:2),undefined,'end')}
 const bw=Math.min(66,260/data.length),bars=discrete||countPlot||(raw&&id===5)||(!raw&&[3,4,5,6,8,9,10,11,12,13,16,19,20].includes(id))||data.length<=8;
 data.forEach(([x,v],i)=>{
 let cx=X(i),cy=Y(v??0),highlight=i===sel,fill=highlight||(hourTrace&&v>1)?'var(--hot)':color;
 if(v!==null){
 if(bars)svg+='<rect x="'+(cx-bw/2)+'" y="'+Math.min(cy,Y(0))+'" width="'+bw+'" height="'+Math.max(1,Math.abs(cy-Y(0)))+'" rx="2" fill="'+fill+'"/>';
 else if(raw&&id===7&&i&&v===0&&data[i-1][1]>0){
 const clearance=m.calc(...state())[0]['Time to clear'][0],end=state()[4]+clearance;
 svg+='<path d="M'+X(i-1)+' '+Y(data[i-1][1])+'L'+X(Math.min(end,i))+' '+cy+'H'+cx+'" stroke="'+color+'" stroke-width="3"/>';
 }
 else if(i&&data[i-1][1]!==null)svg+='<path d="M'+X(i-1)+' '+Y(data[i-1][1])+'L'+cx+' '+cy+'" stroke="'+color+'" stroke-width="3"/>';
 if(highlight||(!bars&&(data.length<30||(data[i-1]?.[1]==null&&data[i+1]?.[1]==null))))svg+='<circle cx="'+cx+'" cy="'+cy+'" r="'+(highlight?5:2.8)+'" fill="'+fill+'"/>';
 }else if(data.length<=14||highlight)svg+=tag(cx,175,'×','var(--hot)');
 if((hourTrace? [0,4,11,16,23].includes(i):data.length<7||i%Math.ceil(data.length/5)===0))svg+=tag(cx,207,typeof x==='number'?num(x):String(i+1));
 });
 svg+=tag(230,232,xlabel)+'</svg>';
 let caption=hourTrace?'Orange marks repeated hours. Zero arrivals indicate missing evidence.':sel>=0?'Selected · '+data[sel][0]+' → '+(data[sel][1]==null?'unavailable':unit(data[sel][1],suffix)):'';
 if(raw&&id===5)caption='Each bar is one poll. A sampled high is 1 and a low is 0.';
 if(raw&&id===7)caption='The outage starts at minute 0. The peak at restart drains only if the link carries more than the incoming traffic. Use the calculated duration for recoveries shorter than a minute.';
 if(raw&&id===8)caption='Each position is a receipt. Inspect plot values to see its physical hour and session.';
 if(!raw&&/^(Accepted flag|Resolved|Alias changed|Unit recognised|Accepted|Quality eligible|Previous day|Received by cutoff|Eligible for day|Independent pass|Usable feature|Lab approved|Current and valid|Good source|Can reissue|Owner role|Release flag)$/.test(heading)&&!suffix&&a===0&&hi===1)caption+=' A value of 1 indicates yes and 0 indicates no for a binary test.';
 if(!v.length)caption='No result is available for this sweep. Check the eligibility rules before interpreting the graph.';
 if(v.length!==data.length)caption+=' · × or gaps indicate unavailable results.';
 if(categoricalX&&data.length<=8)caption+='<div class="legendkeys">'+data.map(([v,y],i)=>(i+1)+' '+v).join(' · ')+'</div>';
 if(v.length&&new Set(data.map(x=>x[1])).size===1)caption+=' This result is constant across the displayed settings.';
 el('fig').innerHTML='<strong>'+heading+'</strong>'+svg+'<div class="chartnote">'+caption+'</div>';
 $('.plotnumbers').innerHTML=tab([xlabel,heading],data.map(([x,v],i)=>[raw&&id===8?(i+1)+' · '+x:x,display(v,suffix)]));exportRows=plotRows=[[xlabel,heading],...data.map(([x,v],i)=>[raw&&id===8?(i+1)+' · '+x:x,v])];exportName='plot'
 }
 function render(){
 if(id===12){inputs[2].disabled=inputs[1].value==='0';if(inputs[2].disabled)inputs[2].value='0';vary.options[2].disabled=inputs[2].disabled;if(inputs[2].disabled&&+vary.value===2)vary.value='1'}
 const a=state(),[metrics,message,trace,events]=m.calc(...a);
 rows.forEach((t,j)=>{if(!m.c[j][5])$('output',t).textContent=fmtK(j,a[j])});
 list('.preset').forEach((e,i)=>e.setAttribute('aria-pressed',String(m.p[i].every((x,j)=>x===a[j]))));
 el('stats').innerHTML=Object.entries(metrics).map(([k,[x,u]])=>'<div><strong>'+unit(x,u)+'</strong><small>'+k+'</small></div>').join('');
 say('insight',message);
 let j=+vary.value,k=keys[+observe.value-(trace?1:0)],c=m.c[j];
 if(!k&&trace)graph(trace,series[id],({1:'Boundary',5:'Poll time (s)',7:'Elapsed time (min)',8:'Arrival order',12:'Hour of measurement',18:'Time component'})[id],id===1?a[0]:-1,id!==5&&id!==7,({1:'m³/d',7:'MB',18:'min'})[id]||'',true);
 else graph(sweep(j,k),k+(metrics[k][1]?' ('+metrics[k][1]+')':''),c[0]+(c[4]?' ('+c[4]+')':''),Math.round((a[j]-c[1])/c[3]),!!c[5],metrics[k][1]);
 if(events){
 const data=events.map(([h,t,v,s])=>['H'+pad(h),(t>=1440?'D+1 ':'D ')+pad(Math.floor(t/60)%24)+':'+pad(t%60),v,s]);
 exportRows=[['Hour','Receipt UTC','m³','Status'],...data];exportName='events';el('logrows').innerHTML=tab(exportRows[0],data)}
 detailsOpen=!!$('.saved-inputs')?.open;
 el('comparison').innerHTML=saved?'<h3>Case A and current setting</h3>'+tab(['Measure','Saved A','Current'],keys.map(k=>[k,unit(...saved[k]),unit(...metrics[k])]))+'<details class="saved-inputs"><summary>Compare input settings</summary>'+tab(['Input','Saved A','Current'],m.c.map((c,j)=>[c[0],fmtK(j,savedInputs[j]),fmtK(j,a[j])]))+'</details><button id="clear" class="ghost">Clear comparison</button>':'';
 if(saved&&detailsOpen)$('.saved-inputs').open=true;
 if(saved)el('clear').onclick=()=>{saved=null;render()}
 }
 inputs.forEach((e,j)=>{e.oninput=()=>{stop();vary.value=String(j);meaningful(j,true);render()}});
 vary.onchange=()=>{stop();meaningful(+vary.value);render()};observe.onchange=()=>{stop();render()};
 list('.preset').forEach((b,i)=>b.onclick=()=>preset(i,true));el('reset').onclick=()=>{saved=null;preset(0,true)};
 el('save').onclick=()=>{savedInputs=state();saved=m.calc(...savedInputs)[0];render()};
 function advance(){let j=+vary.value,[name,lo,hi,step]=m.c[j],x=state()[j];inputs[j].value=String(x>=hi?lo:x+step);render()}
 el('step').onclick=()=>{stop();advance()};
 el('play').onclick=()=>{if(timer)return stop();let j=+vary.value;inputs[j].value=m.c[j][1];render();say('play','Pause');timer=setInterval(()=>{advance();if(state()[j]>=m.c[j][2])stop()},Math.max(110,Math.min(700,5000*m.c[j][3]/(m.c[j][2]-m.c[j][1]))))};
 function sendCSV(exportRows,exportName){let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([exportRows.map(row=>row.map(x=>'"'+String(x??'').replaceAll('"','""')+'"').join(',')).join('\r\n')],{type:'text/csv;charset=utf-8'}));a.download='DEI'+pad(id)+'_'+exportName+'.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)};
 el('export').onclick=()=>sendCSV(exportRows,exportName);
 if(el('export-plot'))el('export-plot').onclick=()=>sendCSV(plotRows,'plot');
 preset(0,true);
 let worker,queue={},seq=0;
 list('.codebox').forEach(box=>{
 const py=$('.py',box),xl=$('.xl',box),copy=$('.copy',box),run=$('.execute',box),reset=$('.resetCode',box),out=$('output',box),base=out.textContent;
 list('.lang',box).forEach((b,i)=>b.onclick=()=>{py.hidden=run.hidden=reset.hidden=!!i;xl.hidden=!i;copy.textContent='Copy';list('.lang',box).forEach(t=>t.setAttribute('aria-pressed',String(t===b)))});
 copy.onclick=async()=>{try{await navigator.clipboard.writeText(py.hidden?$('pre',xl).textContent:py.value);copy.textContent='Copied'}catch{if(!py.hidden)py.select();else{let r=document.createRange();r.selectNodeContents($('pre',xl));getSelection().removeAllRanges();getSelection().addRange(r)}copy.textContent='Selected · copy manually'}};
 reset.onclick=()=>{py.value=py.defaultValue;out.textContent=base};
 py.addEventListener('input',()=>{if(!run.disabled)out.textContent='Code edited. Run to update the result.'});
 run.onclick=()=>{
 if(location.protocol==='file:'){out.textContent='Run the included Python script locally or serve the course folder over HTTP. See START_HERE.md.';return}
 if(!worker){try{worker=new Worker('../dei/assets/python-worker.js',{type:'module'})}catch{out.textContent='Python is unavailable here. Run the script in the student ZIP.';return}worker.onmessage=e=>{let d=e.data;queue[d.id]?.(d)};worker.onerror=()=>{Object.values(queue).forEach(fn=>fn({type:'fail',error:'Python worker unavailable. Use the included offline script.'}));worker?.terminate();worker=null}}
 const j=++seq;run.disabled=true;reset.disabled=true;py.readOnly=true;out.textContent='Loading Python…';const timer=setTimeout(()=>{worker?.terminate();worker=null;Object.values(queue).forEach(fn=>fn({type:'fail',error:'Execution stopped after 60 s. Try again.'}))},60000);
 queue[j]=d=>{if(d.type==='running')out.textContent='';if(d.type==='flood')out.textContent+='Output truncated.\n';if(d.type==='out')out.textContent+=d.text;if(['fail','failed','done'].includes(d.type)){if(d.error||d.type==='failed')out.textContent=(d.error||d.text);else if(!out.textContent.trim())out.textContent='Finished without output. Use print() to display a value.';clearTimeout(timer);run.disabled=false;reset.disabled=false;py.readOnly=false;delete queue[j]}};
 worker.postMessage({id:j,code:py.value})
 }
 });
 const sets=JSON.parse(el('practiceData').textContent);
 list('.prob').forEach((p,i)=>{
 let j=0;const [q,u,cases]=sets[i],input=$('input',p),out=$('[role=status]',p);
 function update(){input.value='';out.textContent='';$('.ptext',p).textContent=q.replace('{x}',cases[j][0]);$('details',p).open=false;$('details p',p).textContent=cases[j][2]}
 $('button',p).onclick=()=>{let s=input.value.trim().replace('−','-'),x=Number(s.replaceAll(',',''));out.textContent=!/^[+-]?(?:\d{1,3}(?:,\d{3})+|\d+|\d*\.\d+)(?:\.\d+)?$/.test(s)||!Number.isFinite(x)?'Enter a number.':Math.abs(x-cases[j][1])<1e-7?'Correct.':'Check the units, basis and rounding. See the worked solution.'};
 input.oninput=()=>out.textContent='';$('.ghost',p).onclick=()=>{j=(j+1)%cases.length;update()};update()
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
