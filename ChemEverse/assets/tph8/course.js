'use strict';
(()=>{const $=s=>document.querySelector(s),$$=s=>Array.from(document.querySelectorAll(s));
const studyKey='chemeverse:study:v1',doneKey='chemeverse:done:v1';
const slugOf=k=>'tph-'+k.slice(-2),idOf=k=>'TPH'+k.slice(-2);
const own=k=>typeof k==='string'&&/^tph-(0[1-9]|1[0-9]|20)$/.test(k);
const read=(k,def)=>{try{return JSON.parse(localStorage.getItem(k))??def}catch{return def}};
const list=x=>Array.isArray(x)?x:[];
const getStudy=()=>({version:1,recent:[],bookmarks:[],attempts:[],...read(studyKey,{})});
const state={done:[],bookmarks:[]};
function sync(){
 state.done=list(read(doneKey,[])).filter(own).map(idOf);
 state.bookmarks=list(getStudy().bookmarks).filter(own).map(idOf);
}
function save(){
 try{
  const key=slugOf(id),study=getStudy();
  const merge=(all,selected)=>Array.from(new Set([...list(all).filter(x=>x!==key),...(selected.includes(id)?[key]:[])]));
  localStorage.setItem(doneKey,JSON.stringify(merge(read(doneKey,[]),state.done)));
  study.bookmarks=merge(study.bookmarks,state.bookmarks);
  localStorage.setItem(studyKey,JSON.stringify(study));
 }catch{}
}
function visit(attempt){
 try{
  const key=slugOf(id),study=getStudy();
  study.recent=[key,...list(study.recent).filter(x=>x!==key)].slice(0,12);
  if(attempt)study.attempts=[{slug:key,time:Date.now(),...attempt},...list(study.attempts)].slice(0,200);
  localStorage.setItem(studyKey,JSON.stringify(study));
 }catch{}
}
sync();
function progress(){for(const el of $$('[data-progress]')) el.style.width=(state.done.length/20*100)+'%';for(const el of $$('[data-count]'))el.textContent=state.done.length+(el.closest('.side')?'/20':' of 20 complete');for(const el of $$('[data-lesson]'))el.classList.toggle('complete',state.done.includes(el.dataset.lesson));}
for(const ev of ['pageshow','storage'])addEventListener(ev,()=>{sync();progress();if(document.querySelector('#mark-done'))status()});
progress();const theme=$('#theme');try{document.documentElement.dataset.theme=localStorage.getItem('chemeverse:theme')||'light'}catch{}theme?.addEventListener('click',()=>{const t=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=t;try{localStorage.setItem('chemeverse:theme',t)}catch{}})
for(const m of $$('.math[data-tex]'))try{katex.render(m.dataset.tex,m,{displayMode:m.classList.contains('formula')||!!m.closest('td'),throwOnError:true,strict:false})}catch(e){m.classList.add('math-error');console.error('Equation',m.dataset.tex,e.message)}
const search=$('#course-search');search?.addEventListener('input',()=>{const q=search.value.trim().toLowerCase();$$('.lessonrow').forEach(e=>e.hidden=!e.textContent.toLowerCase().includes(q));$$('.module').forEach(m=>m.hidden=!m.querySelector('.lessonrow:not([hidden])'))});
const menu=$('#mobile-toggle');menu?.addEventListener('click',()=>{const b=$('.side-list').classList.toggle('open');menu.setAttribute('aria-expanded',b)})
const side=$('.side'),here=$('.side .current');if(side&&here&&innerWidth>900)side.scrollTop=Math.max(0,here.offsetTop-side.clientHeight*.45);const art=$('article[data-id]');if(!art)return;
const id=art.dataset.id,m=TPH_MODELS[id],calc=v=>m.solve(v),inp=m.inputs,out=m.outputs,fmt=(n,dp=3)=>{if(!Number.isFinite(n))return 'Outside domain';if(n!==0&&(Math.abs(n)<10**(-dp)/2||Math.abs(n)>=1e7))return n.toExponential(3);return n.toLocaleString('en-CA',{minimumFractionDigits:dp,maximumFractionDigits:dp,useGrouping:true})},unit=u=>u&&u!=='dimensionless'&&u!=='fraction'&&u!=='–'&&u!=='-'?' '+u:'',e=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
visit();
function toggleList(key){const b=state[key].includes(id);state[key]=b?state[key].filter(x=>x!==id):[...state[key],id];save();status();progress()}
function status(){$('#mark-done').textContent=state.done.includes(id)?'Mark as not done':'Mark lesson complete';$('#mark-done').setAttribute('aria-pressed',state.done.includes(id));$('#save-lesson').textContent=state.bookmarks.includes(id)?'Bookmarked ✓':'Bookmark';$('#save-lesson').setAttribute('aria-pressed',state.bookmarks.includes(id))}
$('#mark-done').onclick=()=>toggleList('done');$('#save-lesson').onclick=()=>toggleList('bookmarks');status();
let x=m.cases[0].values.slice(),ref=x.slice(),active=-1,lastCSV='';
let xk=m.compare.x,bk=m.compare.by,yk=m.compare.y;
const color=['#2342c8','#bd510d','#087765','#863797','#536780'],dash=['','10 6','3 5','12 4 3 4','17 6'];
const s=(tag,attrs={},body='')=>'<'+tag+' '+Object.entries(attrs).map(([k,v])=>k+'="'+e(v)+'"').join(' ')+'>'+body+'</'+tag+'>';
const ix=k=>inp.findIndex(a=>a.key===k),iy=k=>out.findIndex(a=>a.key===k);
function valuesFor(k){let a=inp[ix(k)];return k===m.compare.by?m.compare.values.slice().sort((a,b)=>a-b):Array.from({length:5},(_,i)=>a.min+(a.max-a.min)*i/4)}
function nice(n){if(Math.abs(n)>=100000||Math.abs(n)>0&&Math.abs(n)<.0001)return n.toExponential(2);return Number(n.toPrecision(4)).toString()}
function axisTicks(lo,hi){return Array.from({length:5},(_,j)=>lo+(hi-lo)*j/4)}
function selectOptions(){let build=(arr,key)=>arr.map(a=>'<option value="'+e(a.key)+'" '+(key===a.key?'selected':'')+'>'+e(a.label+' ('+a.unit+')')+'</option>').join('');$('#axis-x').innerHTML=build(inp,xk);$('#axis-by').innerHTML=build(inp.filter(a=>a.key!==xk),bk);$('#axis-y').innerHTML=build(out,yk)}
function renderPlot(){
 const ai=ix(xk),bi=ix(bk),yi=iy(yk),a=inp[ai],b=inp[bi],y=out[yi],settings=valuesFor(bk);
 const grid=id==='TPH05'&&xk==='dt'?
 [[1,5,4],[5,30,25],[30,180,30],[180,500,21]].flatMap(([l,h,n])=>Array.from({length:n},(_,j)=>l+(h-l)*j/n)).concat(500):
 Array.from({length:81},(_,j)=>a.min+(a.max-a.min)*j/80);
 let curves=settings.map(v=>grid.map(sample=>{let z=x.slice();z[ai]=sample;z[bi]=v;let r;try{r=calc(z)[yi]}catch{r=NaN}return [z[ai],Number.isFinite(r)?r:null]}));
 let finite=curves.flat().map(p=>p[1]).filter(v=>v!==null);if(!finite.length){$('#graph').innerHTML='<p>No valid curve in selected domain.</p>';return;}
 let lo=Math.min(...finite),hi=Math.max(...finite);const flat=hi-lo<=1e-12*Math.max(1,Math.abs(lo),Math.abs(hi));if(flat){let l=Math.max(Math.abs(lo)*.07,0.01);lo-=l;hi+=l}else{let l=(hi-lo)*.055;lo-=l;hi+=l}
 const W=800,H=440,L=125,R=48,T=32,B=79,pw=W-L-R,ph=H-T-B,px=v=>L+(v-a.min)/(a.max-a.min)*pw,py=v=>T+(hi-v)/(hi-lo)*ph;
 let svg=s('rect',{x:0,y:0,width:W,height:H,rx:8,fill:'#fff'});
 for(const t of axisTicks(lo,hi)){const q=py(t);svg+=s('path',{d:'M'+L+' '+q+'H'+(W-R),stroke:'#dce3e9',fill:'none'})+s('text',{x:L-11,y:q+5,'text-anchor':'end',fill:'#435767','font-size':15},nice(t))}
 for(const t of axisTicks(a.min,a.max)){const q=px(t);svg+=s('path',{d:'M'+q+' '+T+'V'+(H-B),stroke:'#e3e9ef',fill:'none'})+s('text',{x:q,y:H-B+23,'text-anchor':'middle','font-size':15,fill:'#435767'},nice(t))}
 svg+=s('path',{d:'M'+L+' '+T+'V'+(H-B)+'H'+(W-R),stroke:'#435767','stroke-width':1.6,fill:'none'});
 svg+=s('text',{x:(L+W-R)/2,y:H-13,'text-anchor':'middle','font-size':16,'font-weight':600,fill:'#142941'},e(a.label+' ('+a.unit+')'))+s('text',{x:25,y:(T+H-B)/2,transform:'rotate(-90 25 '+((T+H-B)/2)+')','text-anchor':'middle','font-size':16,'font-weight':600,fill:'#142941'},e(y.label+' ('+y.unit+')'));
 curves.forEach((c,i)=>{let d='',prev=false;c.forEach(p=>{if(p[1]===null){prev=false;return}d+=(prev?'L':'M')+px(p[0]).toFixed(2)+' '+py(p[1]).toFixed(2);prev=true});svg+=s('path',{d,fill:'none',stroke:color[i],'stroke-width':active===i?3.8:2.5,'stroke-dasharray':dash[i],opacity:active<0||active===i?1:.15,'vector-effect':'non-scaling-stroke'})});
 $('#graph').innerHTML='<svg role="img" aria-label="'+e(y.label+' against '+a.label+' for five '+b.label+' settings')+'" viewBox="0 0 '+W+' '+H+'" xmlns="http://www.w3.org/2000/svg" style="font-family:Barlow,Arial,sans-serif">'+svg+'</svg>';
 $('#legend').innerHTML=settings.map((v,j)=>'<button type="button" aria-pressed="'+(active===j)+'" class="'+(active>=0&&active!==j?'dim':'')+'" data-curve="'+j+'"><i style="border-color:'+color[j]+';border-top-style:'+(j?'dashed':'solid')+'"></i>'+e(nice(v)+unit(b.unit))+'</button>').join('');
 $$('#legend button').forEach(btn=>btn.onclick=()=>{let j=+btn.dataset.curve;active=active===j?-1:j;renderPlot()});
 $('#chart-note').textContent=(flat?'The response is constant over this sweep. All five curves coincide. ':'')+'Vary '+a.label+' at the five ordered '+b.label+' settings. Other inputs stay at the current simulation values. Select a legend value to emphasize its curve. On small screens, swipe the plot horizontally to read the full-sized axes.';
 lastCSV=[a.label+' ('+a.unit+')',b.label+' ('+b.unit+')',y.label+' ('+y.unit+')'].map(v=>'"'+v.replaceAll('"','""')+'"').join(',')+'\n'+curves.flatMap((c,j)=>c.map(p=>[p[0],settings[j],p[1]??''].join(','))).join('\n')
}
function update(){let result;try{result=calc(x);if(!result.every(Number.isFinite))throw Error('Nonfinite model output')}catch(err){$('#sim-status').textContent='Outside the documented model domain.';$('#outputs').textContent='No valid output at these inputs.';return}
 $('#sim-status').textContent='Calculated at the current values. Results are instructional predictions; consult model assumptions before applying them.';
 if(id==='TPH08'&&result[iy('xe')]>1)$('#sim-status').textContent='The equilibrium coordinate exceeds one. The energy balance extends beyond saturated vapour. Do not interpret this value as a vapour mass fraction or a dryout prediction.';
 $('#outputs').innerHTML=out.map((a,i)=>'<div class="kpi"><span>'+e(a.label+' ('+a.unit+')')+'</span><b>'+e(fmt(result[i],a.dp))+e(unit(a.unit))+'</b></div>').join('');
 let rr=calc(ref);$('#reference-table').innerHTML=out.map((a,i)=>'<tr><td>'+e(a.label+' ('+a.unit+')')+'</td><td class="num">'+fmt(rr[i],a.dp)+'</td><td class="num">'+fmt(result[i],a.dp)+'</td><td class="num">'+fmt(result[i]-rr[i],a.dp)+'</td></tr>').join('');
 renderPlot();}
function load(v){x=v.slice();$$('[data-num]').forEach(el=>el.value=x[+el.dataset.num]);$$('[data-range]').forEach(el=>el.value=x[+el.dataset.range]);update()}
$('#fields').innerHTML=inp.map((a,i)=>'<div class="control"><label>'+e(a.label+' ('+a.unit+')')+'<input aria-label="'+e(a.label+' ('+a.unit+') numeric value')+'" data-num="'+i+'" type="number" min="'+a.min+'" max="'+a.max+'" step="any" value="'+x[i]+'"></label><input aria-label="'+e(a.label+' ('+a.unit+')')+'" data-range="'+i+'" type="range" min="'+a.min+'" max="'+a.max+'" step="'+a.step+'" value="'+x[i]+'"><small>'+e(a.min+' – '+a.max+unit(a.unit))+'</small></div>').join('');
$$('[data-range]').forEach(el=>el.addEventListener('input',()=>{let i=+el.dataset.range;x[i]=+el.value;$('[data-num="'+i+'"]').value=x[i];update()}));
$$('[data-num]').forEach(el=>el.addEventListener('change',()=>{let i=+el.dataset.num,a=inp[i],v=el.valueAsNumber;if(!Number.isFinite(v)||v<a.min||v>a.max){el.value=x[i];$('#sim-status').textContent='Enter a value from '+a.min+' to '+a.max+'.';return}x[i]=v;$('[data-range="'+i+'"]').value=v;update()}));
$$('[data-case]').forEach(el=>el.onclick=()=>{load(m.cases[+el.dataset.case].values);if(!el.closest('#lab'))$('#simulation').scrollIntoView()});
$('#reset').onclick=()=>{ref=m.cases[0].values.slice();xk=m.compare.x;bk=m.compare.by;yk=m.compare.y;active=-1;selectOptions();load(ref)};
$('#save-ref').onclick=()=>{ref=x.slice();update()};$('#restore-ref').onclick=()=>load(ref);
$('#axis-x').onchange=ev=>{xk=ev.target.value;if(xk===bk)bk=inp.find(a=>a.key!==xk).key;active=-1;selectOptions();update()};
$('#axis-by').onchange=ev=>{bk=ev.target.value;active=-1;update()};$('#axis-y').onchange=ev=>{yk=ev.target.value;active=-1;update()};
function download(name,txt){let a=document.createElement('a');let u=URL.createObjectURL(new Blob([txt],{type:'text/csv;charset=utf-8'}));a.href=u;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(u),500)}
$('#export').onclick=()=>download(id+'_sweep.csv',lastCSV);
selectOptions();update();
$$('.problem').forEach((box,j)=>{let p=m.practice[j],v=calc(p.values)[iy(p.target)];box.querySelector('.check').onclick=()=>{let q=box.querySelector('input').valueAsNumber,tol=Math.max(Math.abs(v)*.005,v!==0&&Math.abs(v)<.5*10**(-Math.max(out[iy(p.target)].dp,2))?0:.5*10**(-out[iy(p.target)].dp));box.querySelector('.feedback').textContent=Number.isFinite(q)?Math.abs(q-v)<=tol?'Correct within the stated rounding tolerance.':'Check the units, formula and intermediate values. Use the solution to compare.':'Enter a number.';box.querySelector('.feedback').hidden=false}});
$('#grade').onclick=()=>{let n=0;$$('.qq').forEach((box,i)=>{let v=box.querySelector('input:checked'),ok=v&&+v.value===m.quiz[i].correct;n+=ok?1:0;let f=box.querySelector('.feedback');f.hidden=false;f.className='feedback '+(ok?'right':'wrong');f.textContent=(ok?'Correct. ':'Review. Correct answer: '+m.quiz[i].options[m.quiz[i].correct]+'. ')+m.quiz[i].why});$('#score').textContent=n+' of '+m.quiz.length+' correct';visit({right:n,total:m.quiz.length,missed:$$('.qq').flatMap((q,i)=>q.querySelector('.wrong')?[i+1]:[])});if(n===m.quiz.length&&!state.done.includes(id)){state.done.push(id);save();status();progress()}};
$('#clear').onclick=()=>{$$('.qq input').forEach(el=>el.checked=false);$$('.qq .feedback').forEach(el=>el.hidden=true);$('#score').textContent=''};
function decorate(area){
 const wrap=document.createElement('div'),mirror=document.createElement('div'),lines=document.createElement('div');
 wrap.className='editor';mirror.className='mirror';lines.className='numbers';
 mirror.setAttribute('aria-hidden','true');lines.setAttribute('aria-hidden','true');
 area.before(wrap);wrap.append(lines,mirror,area);area.wrap='off';
 const scroll=()=>{mirror.scrollTop=lines.scrollTop=area.scrollTop;mirror.scrollLeft=area.scrollLeft};
 function paint(){
  const code=area.value;lines.textContent=code.split('\n').map((_,i)=>i+1).join('\n');mirror.replaceChildren();
  const rx=/#.*|'[^'\n]*'|"[^"\n]*"|\b(?:from|import|def|if|return|else|or|and|for|in|not|as|None|True|False)\b|\b\d+(?:\.\d*)?(?:[eE][+-]?\d+)?\b/g;
  let start=0;for(const m of code.matchAll(rx)){mirror.append(code.slice(start,m.index));let tok=document.createElement('span');tok.textContent=m[0];tok.className=m[0][0]==='#'?'comment':/^['"]/.test(m[0])?'literal':/^\d/.test(m[0])?'numeric':'keyword';mirror.append(tok);start=m.index+m[0].length}
  mirror.append(code.slice(start)+'\n');scroll()
 }
 area.addEventListener('scroll',scroll);new ResizeObserver(()=>{mirror.style.width=area.clientWidth+'px';mirror.style.height=lines.style.height=area.clientHeight+'px';scroll()}).observe(area);
 paint();return paint
}
for(const t of $$('.tabs')){let py=t.querySelector('.python'),xl=t.querySelector('.excel'),editor=py.querySelector('textarea'),original=editor.value,output=py.querySelector('pre'),run=t.querySelector('.run'),worker=null,runId=0;const tabs=t.querySelectorAll('[data-tab]');function setTab(a){py.hidden=a!=='python';xl.hidden=a!=='excel';tabs.forEach(b=>{b.classList.toggle('selected',b.dataset.tab===a);b.setAttribute('aria-pressed',b.dataset.tab===a)});run.hidden=a!=='python';reset.hidden=run.hidden}tabs.forEach(b=>b.onclick=()=>setTab(b.dataset.tab));run.onclick=()=>{if(worker){worker.terminate();worker=null;runId++;run.textContent='Run';output.textContent='Stopped.';return}if(location.protocol==='file:'){output.textContent='Start a local HTTP server in the extracted student folder to run Python in the browser, or run the .py file directly.';return}const active=++runId;run.textContent='Stop';output.textContent='Loading Python runtime…';try{worker=new Worker('../assets/tph8/py-worker.js',{type:'module'});worker.onmessage=event=>{if(active!==runId)return;output.textContent=event.data;worker.terminate();worker=null;run.textContent='Run'};worker.onerror=event=>{output.textContent='Python worker error: '+event.message;worker.terminate();worker=null;run.textContent='Run'};worker.postMessage(editor.value)}catch(e){output.textContent=e.message;run.textContent='Run';worker=null}};const reset=t.querySelector('.restore');const refresh=decorate(editor);decorate(xl.querySelector('textarea'));const sync=()=>{refresh();reset.disabled=editor.value===original};editor.addEventListener('input',sync);sync();reset.onclick=()=>{if(worker)run.click();editor.value=original;editor.scrollTop=editor.scrollLeft=0;sync();output.textContent='Original code restored.'};t.querySelector('.copy').onclick=async()=>{const txt=py.hidden?xl.querySelector('textarea').value:editor.value;try{await navigator.clipboard.writeText(txt);t.querySelector('.copy').textContent='Copied'}catch{if(py.hidden){let q=xl.querySelector('textarea');q.hidden=false;q.select()}else editor.select();t.querySelector('.copy').textContent='Select and copy'}setTimeout(()=>t.querySelector('.copy').textContent='Copy',1500)};setTab('python')}
let dialog=$('#viewer'),view=dialog.querySelector('img'),zoom=100;$$('[data-zoom]').forEach(a=>a.onclick=e=>{if(a.tagName==='A')e.preventDefault();view.src=a.getAttribute('href');view.alt=a.dataset.zoom;$('#view-title').textContent=a.dataset.zoom;zoom=100;view.style.width='100%';dialog.showModal()});$('#zoom-in').onclick=()=>{zoom=Math.min(400,zoom+40);view.style.width=zoom+'%'};$('#zoom-out').onclick=()=>{zoom=Math.max(60,zoom-40);view.style.width=zoom+'%'};$('#fit').onclick=()=>{zoom=100;view.style.width='100%'};$('#close-view').onclick=()=>dialog.close();
const sections=$$('.lpart');
sections.forEach(sec=>{let anchor=$('.toc a[href="#'+sec.id+'"]');[...sec.querySelectorAll('.pbody > h3,.casehead h3,.basis')].forEach((h,i)=>{h.id ||=sec.id+'-'+(i+1);let link=document.createElement('a');link.href='#'+h.id;link.textContent=h.matches(".basis")?h.querySelector("h3").textContent:h.textContent;link.className='sub';anchor.after(link);anchor=link})});
try{if(!here)side.scrollTop=Number(sessionStorage.getItem('tphSide'));addEventListener('pagehide',()=>sessionStorage.setItem('tphSide',side.scrollTop))}catch{}
document.addEventListener('scroll',()=>{let i=sections.findLastIndex(el=>el.getBoundingClientRect().top<170);$$('.toc a').forEach(el=>el.classList.toggle('active',i>=0&&el.getAttribute('href')==='#'+sections[i].id))},{passive:true});
})();

/* KaTeX wraps at binary and relational operators. Measure any remaining
   indivisible bases after fonts load and when a disclosure opens. */
(()=>{
 const all=[...document.querySelectorAll('.formula,td .math-inline')];
 function fit(items){
  const visible=items.filter(el=>el.clientWidth);
  for(const el of visible) el.querySelector('.katex')?.style.removeProperty('font-size');
  const sizes=[];
  for(const el of visible){
   const k=el.querySelector('.katex');if(!k)continue;
   const style=getComputedStyle(el),room=el.clientWidth-parseFloat(style.paddingLeft)-parseFloat(style.paddingRight)-3;
   const longest=Math.max(0,...Array.from(k.querySelectorAll('.katex-html>.base'),b=>b.getBoundingClientRect().width));
   if(longest>room&&room>0)sizes.push([k,parseFloat(getComputedStyle(k).fontSize)*room/longest]);
  }
  for(const [k,size] of sizes) k.style.fontSize=size+'px'
 }
 let timer;
 function refresh(){clearTimeout(timer);timer=setTimeout(()=>fit(all),60)}
 fit(all);document.fonts.ready.then(()=>fit(all));window.addEventListener('resize',refresh);
 document.addEventListener('toggle',ev=>{if(ev.target.open)fit([...ev.target.querySelectorAll('.formula,td .math-inline')])},true)
})();
