const capStore={
 memory:new Map(),
 notice(text){
  const bar=document.querySelector('.capprogress')
  if(!bar)return
  let msg=document.querySelector('#save-note')
  if(!msg){msg=document.createElement('small');msg.id='save-note';msg.setAttribute('role','status');bar.after(msg)}
  msg.textContent=text
 },
 read(k,empty){
  try{
   const result=this.memory.get(k)??JSON.parse(localStorage.getItem(k)??JSON.stringify(empty))
   if(Array.isArray(empty)?!Array.isArray(result):(!result||result.version!==1||!['recent','bookmarks','attempts'].every(key=>Array.isArray(result[key]))))throw Error('Incompatible data')
   return result
  }catch{this.notice('Study data unavailable. Existing records were left unchanged.');return null}
 },
 write(k,v){
  try{localStorage.setItem(k,JSON.stringify(v));this.memory.delete(k)}
  catch{this.memory.set(k,v);this.notice('Storage unavailable. Changes last only on this page.')}
 },
 study(update){
  const key='chemeverse:study:v1',s=this.read(key,{version:1,recent:[],bookmarks:[],attempts:[]})
  if(s&&update){update(s);this.write(key,s)}
  return s
 },
 getItem(k){
  const slug=k.slice(-5).replace('cap','cap-')
  if(k.startsWith('CAP-complete-'))return this.read('chemeverse:done:v1',[])?.includes(slug)?'1':'0'
  return this.study()?.bookmarks.includes(slug)?'yes':'no'
 },
 setItem(k,value){
  const slug=k.slice(-5).replace('cap','cap-')
  if(k.startsWith('CAP-complete-')){
   const key='chemeverse:done:v1',a=this.read(key,[])
   if(a)this.write(key,value==='1'?[...new Set([...a,slug])]:a.filter(x=>x!==slug))
  }else this.study(s=>s.bookmarks=value==='yes'?[...new Set([slug,...s.bookmarks])]:s.bookmarks.filter(x=>x!==slug))
 }
}
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fmt=n=>Math.abs(n)<1e-10?'0':Number(n).toLocaleString('en-US',{maximumSignificantDigits:5});
const lab=x=>x.label+((x.unit&& !['—','-','1'].includes(x.unit))?' ('+x.unit+')':'');
function math(){if(window.katex)$$('[data-tex]').forEach(e=>{try{katex.render(e.dataset.tex,e,{displayMode:e.classList.contains('math'),throwOnError:false})}catch{e.textContent=e.dataset.tex}})}
math();
const dialog=$('#zoom'), stage=$('.zoomstage'), zoomimg=$('#zoom img');let scale=1;
function zoomFit(){scale=1;zoomimg.style.width='100%';stage.scrollTop=stage.scrollLeft=0}
$$('.imagebtn').forEach(b=>b.onclick=()=>{zoomimg.src=b.querySelector('img').src;zoomimg.alt=b.querySelector('img').alt;dialog.showModal();zoomFit()});
$('#zoomclose')?.addEventListener('click',()=>dialog.close());$('#zoomfit')?.addEventListener('click',zoomFit);
$('#zoomin')?.addEventListener('click',()=>{scale=Math.min(4,scale+.5);zoomimg.style.width=scale*100+'%'});$('#zoomout')?.addEventListener('click',()=>{scale=Math.max(1,scale-.5);zoomimg.style.width=scale*100+'%'});
const data=$('#lesson-data');if(data){const d=JSON.parse(data.textContent), solve=window.CAPMODELS[d.id], inputs=d.inputs, calc=d.calc, x=inputs.find(q=>q.key===d.sweep.x), f=inputs.find(q=>q.key===d.sweep.family), y=calc.find(q=>q.key===d.sweep.y);
const currentSlug=d.id.replace('cap','cap-')
capStore.study(s=>s.recent=[...new Set([currentSlug,...s.recent])].slice(0,12))
let v={},active='a';
function reset(j){active=j;v=Object.fromEntries(inputs.map(q=>[q.key,q[j]]));$$('[data-case]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.case===j)));inputs.forEach(q=>{$('#r-'+q.key).value=v[q.key];$('#n-'+q.key).value=v[q.key]});draw()}
function set(q,n){if(!Number.isFinite(n)){ $("#n-"+q.key).value=v[q.key];return;}n=Number((q.min+Math.round((n-q.min)/q.step)*q.step).toPrecision(12));v[q.key]=Math.max(q.min,Math.min(q.max,n));$('#r-'+q.key).value=v[q.key];$('#n-'+q.key).value=v[q.key];draw()}
inputs.forEach(q=>{$('#r-'+q.key).oninput=e=>set(q,+e.target.value);$('#n-'+q.key).onchange=e=>set(q,e.target.valueAsNumber)});
$$('[data-case]').forEach(b=>b.onclick=()=>reset(b.dataset.case));$('#reset').onclick=()=>reset(active);
const ticks=(q,n)=>{const steps=Math.round((q.max-q.min)/q.step);return Array.from({length:n},(_,i)=>Number((q.min+Math.round(steps*i/(n-1))*q.step).toFixed(12)))};
function draw(){const a=solve(v);calc.forEach(c=>{let e=$('[data-out="'+c.key+'"]');e.textContent=Number.isFinite(a[c.key])?fmt(a[c.key]):'Outside model';e.dataset.value=a[c.key]});
let xx=ticks(x,41),ff=ticks(f,3),series=ff.map(q=>xx.map(t=>[t,solve({...v,[x.key]:t,[f.key]:q})[y.key]]));let ys=series.flat().map(p=>p[1]).filter(Number.isFinite);ys.push(a[y.key]);let lo=Math.min(...ys),hi=Math.max(...ys);if(hi===lo){lo-=Math.max(1,Math.abs(lo)*.05);hi+=Math.max(1,Math.abs(hi)*.05)}let pad=(hi-lo)*.06;lo-=pad;hi+=pad;
const W=700,H=365,P=94,R=34,T=45,B=67,px=t=>P+(t-x.min)/(x.max-x.min)*(W-P-R),py=t=>T+(hi-t)/(hi-lo)*(H-T-B),colors=['#2547ad','#b95b19','#147e80'],dash=['','8 5','3 5'];let s='';
for(let i=0;i<5;i++){let z=lo+(hi-lo)*i/4,yy=py(z),t=x.min+(x.max-x.min)*i/4,xx=px(t);s+=`<path d="M${P} ${yy}H${W-R}" stroke="#dce3e7"/><text x="${P-9}" y="${yy+5}" text-anchor="end">${fmt(z)}</text><path d="M${xx} ${T}V${H-B}" stroke="#e5e8ea"/><text x="${xx}" y="${H-B+19}" text-anchor="middle">${fmt(t)}</text>`}
s+=`<path d="M${P} ${T}V${H-B}H${W-R}" stroke="#283d48" fill="none" stroke-width="1.5"/><text x="${(P+W-R)/2}" y="${H-18}" text-anchor="middle" font-size="16" font-weight="600">X · ${esc(lab(x))}</text><text transform="translate(${P} 24)" text-anchor="start" font-size="16" font-weight="600">Y · ${esc(lab(y))}</text>`;
series.forEach((row,i)=>{const p=row.map(([u,w],j)=>(j?'L':'M')+px(u).toFixed(2)+' '+py(w).toFixed(2)).join(' ');s+=`<path class="family-line" d="${p}" stroke="${colors[i]}" stroke-width="3" stroke-dasharray="${dash[i]}" fill="none"/>`});
s+=`<circle cx="${px(v[x.key])}" cy="${py(a[y.key])}" r="6" fill="#172a37" stroke="white" stroke-width="2"><title>Current setting: ${fmt(a[y.key])}</title></circle>`;
$('#chart').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+esc(lab(y)+' versus '+lab(x))+'" font-family="Barlow,Arial" font-size="13" fill="#344750">'+s+'</svg>';
$('#legend').innerHTML=ff.map((q,i)=>`<span style="color:${colors[i]};font-weight:600">${['━','┅','┄'][i]} ${esc(lab(f))} = ${fmt(q)}</span>`).join('')+'<span>● Current setting</span>';
$('#simstatus').textContent=lab(y)+': '+fmt(a[y.key])+' · Case '+active.toUpperCase()+' starting basis (editable).';
}
reset('a');
$$('[data-explore]').forEach(b=>b.onclick=()=>{reset(b.dataset.explore);location.hash='simulation';$('#simulation').scrollIntoView()})
$$('.studio').forEach(s=>{
 const j=s.dataset.studio,py=$('.python',s),xl=$('.excel',s),[a,b]=$$('.tools>button',s),tools=$('.tools div',s),edit=$('textarea',s),nums=$('.editor pre',s),undo=$('[data-undo]',s)
 function tab(x){a.setAttribute('aria-pressed',!x);b.setAttribute('aria-pressed',x);py.hidden=tools.hidden=x;xl.hidden=!x}
 a.onclick=()=>tab(false);b.onclick=()=>tab(true)
 function update(){nums.textContent=edit.value.split('\n').map((_,i)=>i+1).join('\n');nums.scrollTop=edit.scrollTop;undo.disabled=edit.value===edit.defaultValue;$('[data-copy]',s).textContent='Copy'}
 const display=$('#pyout-'+j)
 edit.oninput=()=>{update();delete display.dataset.done;display.textContent='Code changed. Run to update results.'};edit.onscroll=()=>nums.scrollTop=edit.scrollTop;update()
 undo.onclick=()=>{edit.value=edit.defaultValue;edit.scrollTop=edit.scrollLeft=0;update();delete display.dataset.done;display.textContent='Run to calculate each result.'}
})
$$('.practice').forEach(p=>{
 const vs=$$('.variant',p),field=$('input',p),out=$('[aria-live]',p),sol=$('.solution',p),show=$('[data-show]',p);let k=0
 $('[data-practice]',p).onclick=()=>{const ans=+vs[k].dataset.value;out.textContent=!Number.isFinite(field.valueAsNumber)?'Enter a number.':Math.abs(field.valueAsNumber-ans)<=Math.max(1e-8,Math.abs(ans)*.005)?'Correct within the 0.5% tolerance.':'Check the units and avoid rounding intermediate values.'}
 field.oninput=()=>out.textContent=''
 show.onclick=()=>{if(sol.hidden){sol.replaceChildren($('template',vs[k]).content.cloneNode(true));if(window.katex)$$('[data-tex]',sol).forEach(e=>katex.render(e.dataset.tex,e,{throwOnError:false}))}sol.hidden=!sol.hidden;show.textContent=sol.hidden?'Show solution':'Hide solution'}
 $('[data-new]',p).onclick=()=>{vs[k].hidden=true;k=(k+1)%vs.length;vs[k].hidden=false;field.value=out.textContent=sol.textContent='';sol.hidden=true;show.textContent='Show solution'}
})
function grade(done){
 let n=0,total=0
 d.quiz.forEach((q,i)=>{const r=$('input[name=q'+i+']:checked'),ok=r&&+r.value===q.correct;if(r)n++;if(ok)total++
 const f=$('#qf-'+i);f.textContent=done?((ok?'Correct. ':r?'Incorrect. ':'Unanswered. ')+'Answer '+(q.correct+1)+'. '+q.why):''})
 $('#result').textContent=n+' of '+d.quiz.length+' answered';$('#score').textContent=done?total+' / '+d.quiz.length+' correct · Review the feedback under each question.':''
}
$$('[data-quiz]').forEach(r=>r.onchange=()=>grade(false));$('#grade').onclick=()=>{
  grade(true)
  const missed=d.quiz.flatMap((q,i)=>Number($('input[name=q'+i+']:checked')?.value)===q.correct?[]:[i+1])
  capStore.study(s=>s.attempts=[{slug:currentSlug,time:Date.now(),total:d.quiz.length,right:d.quiz.length-missed.length,missed},...s.attempts].slice(0,500))
  if(!missed.length&&$('#complete').getAttribute('aria-pressed')!=='true')$('#complete').click()
 };$('#retry').onclick=()=>{$$('[data-quiz]').forEach(r=>r.checked=false);grade(false)}
let pyPromise;$$('[data-run]').forEach(b=>b.onclick=async()=>{const j=b.dataset.run,o=$('#pyout-'+j),editor=$('#py-'+j),src=editor.value;$$('[data-run]').forEach(x=>x.disabled=true);delete o.dataset.done;o.textContent='Loading Python runtime…';try{pyPromise??=import('../../py/314.0.8/pyodide.mjs').then(m=>m.loadPyodide({indexURL:new URL('../py/314.0.8/',document.baseURI).href})).catch(err=>{pyPromise=null;throw err});const py=await pyPromise;let txt='';py.setStdout({batched:s=>{txt+=s+'\n'}});const scope=py.runPython("dict(__name__='__main__')")
try{await py.runPythonAsync(src,{globals:scope})}finally{scope.destroy()}
if(src!==editor.value)return;o.textContent=txt||'Completed without output.';o.dataset.done='true'}catch(e){if(src!==editor.value)return;o.textContent=String(e);o.dataset.done='false'}finally{$$('[data-run]').forEach(x=>x.disabled=false)}});
$$('[data-copy]').forEach(b=>b.onclick=async()=>{try{await navigator.clipboard.writeText($('#py-'+b.dataset.copy).value);b.textContent='Copied'}catch{ $('#py-'+b.dataset.copy).select()}});

}
if(data){const bookmark=$('#bookmark'),key='cap-bookmark-'+JSON.parse(data.textContent).id;function mark(){const active=capStore.getItem(key)==='yes';bookmark.setAttribute('aria-pressed',String(active));bookmark.textContent=active?'Bookmarked ✓':'Bookmark'}bookmark.onclick=()=>{capStore.setItem(key,capStore.getItem(key)==='yes'?'no':'yes');mark()};mark();window.addEventListener('storage',mark);window.addEventListener('pageshow',mark);}
if(data){
 const side=$('.trackside'),list=$('.chapters'),here=$('[aria-current="page"]',list),mq=matchMedia('(max-width:900px)')
 function refreshProgress(){
  let count=0
  for(const item of $$('[data-lesson]',list)){
   const done=capStore.getItem('CAP-complete-'+item.dataset.lesson)==='1'
   item.classList.toggle('done',done);count+=Number(done)
   item.setAttribute('aria-label',item.title+(done?', completed':''))
  }
  $('.capprogress progress').value=count
  $('.capprogress span').textContent=count+'/20'
  const done=here.classList.contains('done')
  $('#complete').setAttribute('aria-pressed',String(done));$('#complete').textContent=done?'Completed ✓':'Mark complete'
 }
 function revealLesson(){
  if(!list.clientHeight)return
  const r=here.getBoundingClientRect(),box=list.getBoundingClientRect()
  if(r.bottom>box.bottom-10||r.top<box.top)list.scrollTop+=r.top-box.top-(box.height-r.height)/2
 }
 $('#complete').onclick=()=>{
  capStore.setItem('CAP-complete-'+here.dataset.lesson,here.classList.contains('done')?'0':'1')
  refreshProgress()
 }
 window.addEventListener('storage',refreshProgress);window.addEventListener('pageshow',refreshProgress)
 const menu=$('button',side)
 menu.onclick=()=>{
  menu.setAttribute('aria-expanded',String(menu.getAttribute('aria-expanded')!=='true'))
  revealLesson()
 }
 mq.addEventListener('change',()=>{menu.setAttribute('aria-expanded','false');revealLesson()})
 refreshProgress();document.fonts.ready.then(revealLesson)
}
if(data&&window.katex){
 const fit=()=>{
  const blocks=$$('.wbox>div,.math,.givens>span')
  for(const box of blocks){
   const k=$('.katex',box)
   if(k)k.style.zoom=''
   const sub=$('[data-flow]',box)
   if(sub&&sub.dataset.wrapped){katex.render(sub.dataset.tex,sub,{throwOnError:false});delete sub.dataset.wrapped}
  }
  const over=blocks.filter(b=>b.clientWidth&&b.scrollWidth>b.clientWidth+1)
  for(const box of over){
   const sub=$('[data-flow]',box)
   if(sub&&sub.dataset.flow!==sub.dataset.tex){katex.render(sub.dataset.flow,sub,{throwOnError:false});sub.dataset.wrapped='1'}
  }
  const sizes=over.filter(b=>b.scrollWidth>b.clientWidth+1).map(b=>[$('.katex',b),(b.clientWidth-3)/b.scrollWidth])
  for(const [k,z] of sizes)if(k&&z>0)k.style.zoom=z
 }
 let update
 const queue=()=>{cancelAnimationFrame(update);update=requestAnimationFrame(fit)}
 document.fonts.ready.then(queue)
 window.addEventListener('resize',queue)
 document.addEventListener('toggle',queue,true)
 $$('[data-show],[data-new]').forEach(b=>b.addEventListener('click',queue))
}

const plantUnits=[
 ['TK-101',2,2,3,3,4,'Oil feed tank','Check the transfer pump suction route and the space needed to inspect the tank.'],
 ['P-101',6,4,1.4,1.2,1,'Oil transfer pump','Check motor removal along the shaft axis and access to the coupling.'],
 ['MX-101',8,3,2,2,2,'Feed mixer','Trace fresh and recovered methanol to the oil feed. Keep lifting access above the mixer.'],
 ['E-101',11,3,2,2,2,'Feed heater','Check tube withdrawal along the shell axis before allocating neighbouring space.'],
 ['R-101',14,3,3,3,4,'Conversion reactor','Allow overhead access for the drive and a lifting path for internal components.'],
 ['D-101',19,3,2,3,6,'Methanol recovery','Follow the recovered alcohol back to the mixer. Check platform access and any overhead restrictions.'],
 ['TK-102',2,11,3,2,3,'Fresh methanol tank','Separate the purchased feed from the circulation loop when accounting for inventory.'],
 ['TK-202',6,11,3,3,3,'Glycerol collection','Check the coproduct transfer interface independently from ester collection.'],
 ['TK-201',11,11,3,3,3,'Ester collection','Trace only collected ester to the product boundary. Review the loading interface separately.'],
 ['V-101',19,11,3,2,3,'Component separator','Compare the ester, glycerol and residual routes. Leave room for inspection and internal removal.']
]
function drawPlant(angle,plan,selected,pipes,alternative=false){
 const length=alternative?28:24,width=alternative?20:18,mid=width/2
 const X=x=>alternative&&x>=11?x+4:x,Y=y=>alternative&&y>10?y+2:y
 const a=(plan?0:angle)*Math.PI/180,c=Math.cos(a),s=Math.sin(a),t=plan?1:.54,h=Math.sqrt(1-t*t),ink='#233e53',blue='#3157bd',green='#087e78',amber='#b6591a',violet='#7345a1',line='#748e9c'
 const units=plantUnits.map(([tag,x,y,w,l,z,name])=>({tag,x:X(x)+w/2,y:Y(y)+l/2,w,l,z,name}))
 const W=1000,L=length*Math.abs(c)+width*Math.abs(s),H=(length*Math.abs(s)+width*Math.abs(c))*t+4.7*h,k=Math.min(860/L,560/H),height=Math.ceil(H*k)+175
 const p=(x,y,z=0)=>[500+k*((x-length/2)*c-(y-mid)*s),height/2+k*((x-length/2)*s*t+(y-mid)*c*t+(2.1-z)*h)]
 const pair=v=>v.map(n=>n.toFixed(2)).join(','),path=(arr,fill,stroke=ink,w=1.3,more='')=>'<path d="M'+arr.map(pair).join(' L')+(fill==='none'?'':' Z')+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+w+'" '+more+'/>'
 const poly=(arr,f,col,w)=>path(arr.map(v=>p(...v)),f,col,w),bar=(arr,col=ink,w=1.2)=>poly(arr,'none',col,w)
 const oval=([x,y],rx,ry,f,col=ink,w=1)=>'<ellipse cx="'+x+'" cy="'+y+'" rx="'+rx+'" ry="'+ry+'" fill="'+f+'" stroke="'+col+'" stroke-width="'+w+'"/>'
 const disc=(x,y,z,r,f,col=ink,w=1.2)=>oval(p(x,y,z),r*k,r*k*t,f,col,w)
 const text=(x,y,v,size=16,col=ink)=>'<text x="'+x+'" y="'+y+'" text-anchor="middle" font-size="'+size+'" font-weight="600" fill="'+col+'">'+v+'</text>'
 const rect=(x,y,w,l,z,f,st=ink)=>poly([[x,y,z],[x+w,y,z],[x+w,y+l,z],[x,y+l,z]],f,st,1)
 const cylinder=(x,y,z,end,r,f='url(#steel)',top='url(#cap)')=>{
  const [u,v]=p(x,y,end),b=p(x,y,z)[1],R=r*k
  return (plan?'':'<path d="M'+(u-R)+' '+v+' V'+b+' a'+R+' '+R*t+' 0 0 0 '+2*R+' 0 V'+v+'Z" stroke="'+ink+'" stroke-width="1.25" fill="'+f+'"/>')+disc(x,y,end,r,top)
 }
 function tube(arr,col,w=6){
  return bar(arr,ink,w+2.2)+bar(arr,col,w)+bar(arr.map(([x,y,z])=>[x,y,z+.035]),'#e7f3fa',w*.25)
 }
 let svg='<svg xmlns="http://www.w3.org/2000/svg" role="group" aria-label="Case '+(alternative?'B':'A')+' plant with ten selectable equipment tags" viewBox="0 0 1000 '+height+'" font-family="Barlow, Arial, sans-serif" stroke-linejoin="round" stroke-linecap="round"><defs>'
 for(let [id,colors] of [['hmetal',['#9bbac8','#f3fafc','#bdd2dd','#7895a8','#425969']],['motor',['#486aa1','#92b8df','#2c5281','#194779','#112c4e']]])svg+='<linearGradient id="'+id+'" x1="0" y1="0" x2="0" y2="1">'+colors.map((x,i)=>'<stop offset="'+i/4+'" stop-color="'+x+'"/>').join('')+'</linearGradient>'
 for(let [id,colors] of Object.entries({steel:['#73939f','#e9f6fa','#c2d5db','#7999aa','#49677b'],cap:['#fbffff','#dbe9ee','#a4becb'],trim:['#075e65','#60c8be','#0e8e89','#04616c'],shell:['#773d15','#f9c372','#e78839','#9d4a17'],navy:['#1d3471','#83a5ed','#3158bc','#274488']})){
  svg+='<linearGradient id="'+id+'">'+colors.map((x,i)=>'<stop offset="'+(i/(colors.length-1))+'" stop-color="'+x+'"/>').join('')+'</linearGradient>'
 }
 svg+='</defs><rect width="100%" height="100%" fill="#fff"/>'
 svg+=rect(0,0,length,width,0,'#f0f5f7','#617e90')
 for(let i=2;i<length;i+=2)svg+=bar([[i,0],[i,width]],'#cfdde3',.8)
 for(let i=2;i<width;i+=2)svg+=bar([[0,i],[length,i]],'#cfdde3',.8)
 if(alternative)svg+=rect(11,0,2,width,.01,'#fff1d6','#be882b')
 svg+=rect(0,mid-1,length,2,.01,'#fff1d6','#be882b')
 for(let i=0;i<length;i++)svg+=bar([[i+.15,mid,.02],[i+.67,mid,.02]],'#bc8734',1.5)
 for(let i of [1,length-2])svg+=poly([[i,mid-.4],[i+.65,mid],[i,mid+.4]],'#ae7414','none')
 if(alternative){
  for(let i=0;i<width;i++)svg+=bar([[12,i+.15,.02],[12,i+.67,.02]],'#bc8734',1.5)
  svg+=poly([[11.6,1.6],[12,1],[12.4,1.6]],'#ae7414','none')
 }
 if(plan){
  for(let i=0;i<=length;i+=4){let [x,y]=p(i,width);svg+=text(x,y+22,i+' m',15)}
  for(let i=0;i<=width;i+=alternative?4:3){let [x,y]=p(0,i);svg+=text(x-31,y+5,i+' m',15)}
 }
 for(let u of units){
  let on=selected===u.tag
  svg+=rect(u.x-u.w/2,u.y-u.l/2,u.w,u.l,.03,on?'#cddffb':'#d6e1e7',on?blue:'#849eae')
  if(!plan)svg+=oval(p(u.x+.24,u.y+.16,.07),u.w*k*.53,u.l*k*t*.44,'#bcced6','none')
 }
 const pipe=(q,col,w=5)=>{
  const pts=[]
  for(let [x,y,z] of q){
   x=X(x);y=Y(y)
   const prev=pts.at(-1)
   if(alternative&&prev&&((x>13&&prev[0]<11)||(x<11&&prev[0]>13))){
    const [a,b]=x>13?[10.5,13.5]:[13.5,10.5]
    pts.push([a,y,z],[a,y,3.5],[b,y,3.5],[b,y,z])
   }
   pts.push([x,y,z])
  }
  return tube(pts,col,w)
 }
 if(pipes){
  svg+=pipe([[3.5,3.5,.5],[5.35,3.5,.5],[5.35,4.6,.5],[6.7,4.6,.5]],blue)
  svg+=pipe([[6.7,4.6,.5],[6.7,4.6,1.15],[9,4.6,1.15],[9,4,1.15],[12,4,1.15],[15.5,4,1.15],[15.5,4.5,1.15]],blue)
  svg+=pipe([[15.5,4.5,1.2],[20,4.5,1.2]],green,6)
  svg+=pipe([[20,4.5,5.4],[20,1.25,5.4],[20,1.25,2.3],[9,1.25,2.3],[9,4,2.3],[9,4,1.65]],violet)
  for(let x of [4.9,X(19.2)]){
   for(let y of [mid-1.45,mid+1.45])svg+=bar([[x,y,0],[x,y,3.3]],'#557586',4)
   svg+=bar([[x,mid-1.45,3.25],[x,mid+1.45,3.25]],'#537183',4)
  }
  if(alternative)for(const y of [1.25,4,17.8]){
   for(const x of [10.5,13.5])svg+=bar([[x,y,0],[x,y,3.3]],'#557586',4)
   svg+=bar([[10.5,y,3.25],[13.5,y,3.25]],'#537183',4)
  }
  svg+=pipe([[3.5,12,.65],[4.9,12,.65],[4.9,12,3.5],[4.9,6.7,3.5],[4.9,6.7,1.45],[9,6.7,1.45],[9,4,1.45]],violet)
  svg+=pipe([[20,4.5,.55],[19.2,4.5,.55],[19.2,6.65,.55],[19.2,6.65,3.5],[19.2,12,3.5],[19.2,12,1.3],[20.5,12,1.3]],green)
  svg+=pipe([[20.5,12,1.2],[20.5,14.65,1.2],[12.5,14.65,1.2],[12.5,12.5,1.2]],green)
  svg+=pipe([[20.5,12,.6],[20.5,15.8,.6],[7.5,15.8,.6],[7.5,12.5,.6]],amber)
  svg+=pipe([[20.5,12,.7],[23.6,12,.7]],'#7f8e99')
  const arr=(x,y,z,dx,dy,col)=>poly([[x+dx*.32,y+dy*.32,z],[x-dx*.23-dy*.2,y-dy*.23+dx*.2,z],[x-dx*.23+dy*.2,y-dy*.23-dx*.2,z]],col,'white',1)
  for(let args of [[5.3,3.5,.5,1,0,blue],[10.45,4,1.15,1,0,blue],[17.8,4.5,1.2,1,0,green],[14,1.25,2.3,-1,0,violet],[4.9,9,3.5,0,-1,violet],[19.2,9,3.5,0,1,green],[16,14.65,1.2,-1,0,green],[10,15.8,.6,-1,0,amber],[23.4,12,.7,1,0,'#677788']]){
   let [x,y,z,dx,dy,col]=args
   if(alternative&&(x===10.45||x===10)){x=12;z=3.5}else x=X(x)
   svg+=arr(x,y===9?mid:Y(y),z,dx,dy,col)
  }
 }
 function machinery(u){
  let {x,y,w,l,z,tag}=u,r=Math.min(w,l)*.43,code=tag.split('-')[0],str=''
  const ring=(v,r0=r,col='#496778',sw=1.25)=>{
   if(plan)return ''
   const [a,b]=p(x,y,v),R=k*r0
   return '<path d="M'+(a-R)+' '+b+'a'+R+' '+R*t+' 0 0 0 '+2*R+' 0" stroke="'+col+'" stroke-width="'+sw+'" fill="none"/>'
  }
  const railing=(level,radius)=>{
   let pts=[]
   for(let i=0;i<16;i++){let m=i*Math.PI/8,X=x+radius*Math.cos(m),Y=y+radius*Math.sin(m);pts.push([X,Y,level+.34]);str+=bar([[X,Y,level],[X,Y,level+.34]],'#886124',1.35)}
   str+=bar([...pts,pts[0]],'#d88413',2)
  }
  if(code==='P'||code==='E'||code==='V'){
   let rad=code==='P'?.25:code==='E'?.46:.72,span=w*.78,b=code==='P'?.48:code==='E'?1:1.35
   for(let t of [-1,1])str+=bar([[x+t*span*.29,y,.1],[x+t*span*.29,y,b]],'#435e70',rad*k*.9)
   let at=(a)=>[x+span*a,y,b]
   let A=p(...at(-.5)),B=p(...at(.5)),v=Math.atan2(B[1]-A[1],B[0]-A[0])*180/Math.PI,dist=Math.hypot(B[0]-A[0],B[1]-A[1]),rr=rad*k,rx=Math.max(1.4,Math.abs(s)*rr*h)
   if(s<0){[A,B]=[B,A];v+=180}
   str+='<g transform="translate('+A.join(' ')+') rotate('+v+')"><rect width="'+dist+'" height="'+2*rr+'" y="'+(-rr)+'" fill="url(#'+(code==='P'?'motor':'hmetal')+')" stroke="'+ink+'" stroke-width="1.5"/>'
   for(let a of [.1,.17,.83,.9])str+='<path d="M'+dist*a+' '+(-rr)+'v'+2*rr+'" stroke="'+ink+'" stroke-width="2"/>'
   str+=oval([dist,0],rx,rr,'#90acb9')+oval([dist+.5,0],rx*.72,rr*.72,'#bdd1d8')+'</g>'
   if(code==='P'){
    str+=cylinder(x-.35,y,.2,.68,.29,'url(#navy)')
    for(let j=0;j<4;j++)str+=bar([[x+.1+j*.09,y-.16,.62],[x+.1+j*.09,y+.16,.62]],'#a2c0ed',1.8)
   }
   for(let a of [-.25,.25])str+=cylinder(x+span*a,y,b+rad*.75,b+rad+.25,rad*.24)+disc(x+span*a,y,b+rad+.26,rad*.34,'#cad9de')
   return str
  }
  let tank=code==='TK',tower=code==='D',top=z-(tank?.26:tower?.56:.85)
  if(!tank&&!tower)for(let i of [-1,1])for(let j of [-1,1])str+=bar([[x+i*r*.64,y+j*r*.64,.08],[x+i*r*.55,y+j*r*.55,.95]],'#486274',3)
  str+=cylinder(x,y,tank?.12:tower?.2:.66,top,r)
  if(tank){
   str+=ring(.22)+ring(top*.42)+ring(top*.72)+ring(top-.13,r,tag.startsWith('TK-2')?green:blue,5)
   str+=disc(x,y,top+.06,r*.91,'url(#cap)')+cylinder(x,y,top+.08,top+.25,r*.22)
   str+=disc(x+.48*r,y-.35*r,top+.12,r*.13,'#526f84')
  }else{
   if(tower){for(let i=1;i<7;i++)str+=ring(top*i/7,r,'#466779',1.5)
    str+=ring(1.3,r,'#364e61',5)+ring(3.1,r,'#364e61',5)
   }else str+=cylinder(x,y,.86,top-.12,r*1.025,'url(#trim)')+ring(1,r*1.03,'#425d68',2)
   str+=disc(x,y,top+.08,r*.96,'url(#cap)')
   str+=cylinder(x,y,top+.11,top+.29,r*.29)
   if(tower)railing(top+.06,r*1.13)
   else{
    str+=cylinder(x,y,top+.3,z,r*.31,'url(#navy)','#799ecb')
    for(let j=0;j<4;j++)str+=ring(top+.36+.095*j,r*.315,'#234266')
   }
  }
  if(!plan&&(tank||tower)){
   let x0=x+r*s,y0=y+r*c
   for(let dx of [-.14,.14])str+=bar([[x0+c*dx,y0-s*dx,.18],[x0+c*dx,y0-s*dx,top+.12]],'#304e60',1.55)
   for(let ht=.26;ht<top;ht+=.29)str+=bar([[x0-.14*c,y0+.14*s,ht],[x0+.14*c,y0-.14*s,ht]],'#485e6c',1.15)
  }
  return str
 }
 const depth=u=>u.x*s+u.y*c
 for(let u of units.slice().sort((l,r)=>depth(l)-depth(r))){
  svg+='<g data-pick="'+u.tag+'" style="cursor:pointer"><title>'+u.tag+' · '+u.name+'</title>'+machinery(u)+'</g>'
 }
 const order=units.slice().sort((l,r)=>depth(l)-depth(r))
 for(let row=0;row<2;row++){
  const split=Math.abs(s)<.4?(c>0?6:4):5,group=(row?order.slice(split):order.slice(0,split)).sort((l,r)=>p(l.x,l.y)[0]-p(r.x,r.y)[0])
  group.forEach((u,i)=>{
   let sx=plan&&row?(alternative?[163,362,612,836]:[186,432,666,927])[i]:plan?[140,285,430,575,720,865][i]:(i+.5)*1000/group.length,sy=row?height-37:37,end=p(u.x,u.y,row?(u.tag==='V-101'?1.35:.8):u.tag==='E-101'?1.48:u.z),col=selected===u.tag?blue:ink
   const route=[[sx,sy+(row?-20:20)],[sx,sy+(row?-33:33)],end]
   svg+=path(route,'none','white',4)+path(route,'none',col,1.4)+oval(end,4,4,col,'white',1.3)
   svg+='<g data-tag="'+u.tag+'" role="button" aria-label="'+u.tag+' '+u.name+'" tabindex="0" aria-pressed="'+(selected===u.tag)+'"><rect x="'+(sx-60)+'" y="'+(sy-20)+'" width="120" height="40" rx="7" fill="'+(selected===u.tag?blue:'white')+'" stroke="'+col+'" stroke-width="1.7"/>'+text(sx,sy+6,u.tag,19,selected===u.tag?'white':ink)+'</g>'
  })
 }
 return svg+'</svg>'
}
if(typeof document!=='undefined' && document.getElementById('layout3d')){
 const mount=document.getElementById('layout3d'),sel=document.getElementById('equip'),rot=document.getElementById('rotation')
 let chosen='R-101',plan=false,lines=true,zoom=1,alternative=false
 function choosePlan(b){
  alternative=b
  for(const button of document.querySelectorAll('[data-layout]'))button.setAttribute('aria-pressed',String((button.dataset.layout==='b')===b))
  document.getElementById('layoutbasis').textContent=b?'Case B · 28 × 20 m · 560 m² · Main aisle and cross aisle.':'Case A · 24 × 18 m · 432 m² · Single main aisle.'
  refresh()
 }
 for(const button of document.querySelectorAll('[data-layout]'))button.onclick=()=>choosePlan(button.dataset.layout==='b')
 for(const button of document.querySelectorAll('[data-case],[data-af="a"],[data-af="b"]'))button.addEventListener('click',()=>choosePlan((button.dataset.case||button.dataset.af)==='b'))
 sel.innerHTML=plantUnits.map(([id,,,,,,name])=>'<option value="'+id+'">'+id+' · '+name+'</option>').join('')
 function refresh(){
  const [tag,x,y,w,l,z,name,tip]=plantUnits.find(a=>a[0]===chosen)
  sel.value=chosen
  mount.innerHTML=drawPlant(+rot.value,plan,chosen,lines,alternative)
  mount.firstChild.style.width=zoom*100+'%'
  document.getElementById('layoutinfo').innerHTML='<strong>'+tag+' · '+name+'</strong><br>Illustrative envelope · '+w+' × '+l+' × '+z+' m (L × W × H)<br>'+tip
  document.getElementById('angle').textContent=plan?'Plan':rot.value+'°'
  rot.disabled=plan
  for(const [id,on] of [['plan',plan],['routing',lines]])document.getElementById(id).setAttribute('aria-pressed',on)
  document.getElementById('plan').textContent=plan?'3D view':'Plan view'
  document.getElementById('plus').disabled=zoom>=3;document.getElementById('minus').disabled=zoom<=1
 }
 function pick(e){
  const g=e.target.closest('[data-tag],[data-pick]');if(!g)return
  chosen=g.dataset.tag||g.dataset.pick;refresh()
  if(e.type==='keydown')mount.querySelector('[data-tag="'+chosen+'"]').focus({preventScroll:true})
 }
 mount.onclick=pick;mount.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();pick(e)}}
 sel.onchange=()=>{chosen=sel.value;refresh()}
 rot.oninput=refresh
 document.getElementById('plan').onclick=()=>{plan=!plan;refresh()}
 document.getElementById('routing').onclick=()=>{lines=!lines;refresh()}
 document.getElementById('plus').onclick=()=>{zoom+=.5;refresh()}
 document.getElementById('minus').onclick=()=>{zoom-=.5;refresh()}
 document.getElementById('homeview').onclick=()=>{rot.value=14;zoom=1;plan=false;lines=true;chosen='R-101';refresh()}
 refresh()
}

;(()=>{
const fig=document.getElementById('animated-process')
if(!fig)return
const button=k=>fig.querySelector('[data-af="'+k+'"]')
const pan=()=>fig.querySelector('.afcase:not([hidden]) .afpan')
const motion=button('motion'),zoom=button('zoom'),pop=document.createElement('dialog')
pop.className='afpop'
pop.setAttribute('aria-label',fig.querySelector('h3').textContent)
document.body.appendChild(pop)
const anchor=document.createComment('animated process')
fig.before(anchor)
function pause(state){
 fig.classList.toggle('still',state)
 fig.classList.toggle('playnow',!state)
 motion.textContent=state?'Play flow':'Pause flow'
}
const media=matchMedia('(prefers-reduced-motion: reduce)')
pause(media.matches)
media.addEventListener?.('change',e=>pause(e.matches))
motion.onclick=()=>pause(!fig.classList.contains('still'))
if('IntersectionObserver' in window)new IntersectionObserver(entries=>fig.classList.toggle('offscreen',!entries.at(-1).isIntersecting)).observe(fig)
for(const j of ['a','b'])button(j).onclick=()=>{
 const x=pan().scrollLeft
 for(const k of ['a','b']){
  button(k).setAttribute('aria-pressed',String(j===k))
  fig.querySelector('[data-set="'+k+'"]').hidden=k!==j
 }
 pan().scrollLeft=x
}
let scrollY=0
function toggle(){
 if(pop.open){restore();return}
 scrollY=window.scrollY
 const f=pan(),ratio=f.scrollLeft/f.scrollWidth
 pop.append(fig)
 zoom.textContent='Close view'
 pop.showModal()
 f.scrollLeft=f.scrollWidth*ratio
 zoom.focus({preventScroll:true})
}
function restore(){
 if(!pop.contains(fig))return
 const f=pan(),ratio=f.scrollLeft/f.scrollWidth
 if(pop.open)pop.close()
 anchor.after(fig)
 zoom.textContent='Full view'
 f.scrollLeft=f.scrollWidth*ratio
 zoom.focus({preventScroll:true})
 window.scrollTo(0,scrollY)
}
pop.oncancel=event=>{event.preventDefault();restore()}
pop.onclose=()=>{if(!pop.open)restore()}
zoom.onclick=toggle
for(const el of fig.querySelectorAll('.afpan'))el.onclick=toggle
})();

if(!data){
 const refreshCards=()=>document.querySelectorAll('.lessoncard').forEach(card=>{
  const done=capStore.getItem('CAP-complete-'+card.getAttribute('href').split('/').pop().slice(0,-5).replace('-',''))==='1'
  const label=card.querySelector('span')
  label.textContent=label.textContent.slice(0,5)+(done?' ✓':'')
 })
 refreshCards();addEventListener('pageshow',refreshCards);addEventListener('storage',refreshCards)
}
