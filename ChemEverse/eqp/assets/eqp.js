const capStore={
 memory:new Map(),
 notice(text){
  let msg=$('#save-note')
  if(!msg){msg=document.createElement('small');msg.id='save-note';msg.setAttribute('role','status');$('.capprogress').after(msg)}
  msg.textContent=text
 },
 getItem(k){
  if(this.memory.has(k))return this.memory.get(k)
  try{const val=sessionStorage.getItem('temp-'+k);if(val!==null){this.notice('Some changes are saved only in this tab.');return val}}catch{}
  try{return localStorage.getItem(k)}catch{return null}
 },
 setItem(k,v){
  try{localStorage.setItem(k,v);this.memory.delete(k);try{sessionStorage.removeItem('temp-'+k)}catch{};return}catch{}
  try{sessionStorage.setItem('temp-'+k,v);this.notice('Some changes are saved only in this tab.')}
  catch{this.memory.set(k,v);this.notice('Storage unavailable. Changes last only on this page.')}
 }
}
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
// Display only. All model, plot and limit calculations use the original values.
const nfCache=new Map()
function fixedNumber(value,places) {
  if(!nfCache.has(places)) nfCache.set(places,new Intl.NumberFormat('en-US',{minimumFractionDigits:places,maximumFractionDigits:places,roundingMode:'halfExpand'}))
  return nfCache.get(places).format(value)
}
function reported(value,mode='sig') {
  if(!Number.isFinite(value))return 'Outside model'
  if(Math.abs(value)<1e-10)return '0'
  const v=Number(value.toPrecision(14)),a=Math.abs(v),places={micron:3,whole:0,hundredth:2}[mode]
  if(places!==undefined && a>=10**(-places))return fixedNumber(v,places)
  const n=mode==='uncertainty'?2:3
  return (n===2?twoSF:threeSF).format(v)
}
const twoSF=new Intl.NumberFormat('en-US',{minimumSignificantDigits:2,maximumSignificantDigits:2,roundingMode:'halfExpand'})
const threeSF=new Intl.NumberFormat('en-US',{minimumSignificantDigits:3,maximumSignificantDigits:3,roundingMode:'halfExpand'})
function tickLabels(values,inputs=false){
 const vs=values.map(x=>Number(x.toPrecision(14)))
 const step=Math.abs(vs.at(-1)-vs[0])/(vs.length-1)
 let places=step?Math.max(0,1-Math.floor(Math.log10(Number(step.toPrecision(12))))):0
 if(inputs){places=0;while(places<10 && vs.some(v=>Number(v.toFixed(places))!==v))places++}
 return vs.map(x=>fixedNumber(Math.abs(x)<.5*10**(-places)?0:x,places))
}

const lab=x=>x.label+((x.unit&& !['—','-','1'].includes(x.unit))?' ('+x.unit+')':'');
function math(){if(window.katex)$$('[data-tex]').forEach(e=>{try{katex.render(e.dataset.tex,e,{displayMode:e.classList.contains('math'),throwOnError:false})}catch{e.textContent=e.dataset.tex}})}
math();
const dialog=$('#zoom'), stage=$('.zoomstage'), zoomimg=$('#zoom img');let scale=1;
function zoomFit(){scale=1;zoomimg.style.width='100%';stage.scrollTop=stage.scrollLeft=0}
$$('.imagebtn').forEach(b=>b.onclick=()=>{zoomimg.src=b.querySelector('img').src;zoomimg.alt=b.querySelector('img').alt;dialog.showModal();zoomFit()});
$('#zoomclose')?.addEventListener('click',()=>dialog.close());$('#zoomfit')?.addEventListener('click',zoomFit);
$('#zoomin')?.addEventListener('click',()=>{scale=Math.min(4,scale+.5);zoomimg.style.width=scale*100+'%'});$('#zoomout')?.addEventListener('click',()=>{scale=Math.max(1,scale-.5);zoomimg.style.width=scale*100+'%'});
const data=$('#lesson-data');if(data){const d=JSON.parse(data.textContent), solve=window.EQPMODELS[d.id], inputs=d.inputs, calc=d.calc, x=inputs.find(q=>q.key===d.sweep.x), f=inputs.find(q=>q.key===d.sweep.family), y=calc.find(q=>q.key===d.sweep.y);
const fmt=(v,q=y)=>reported(v,q.report);
let v={},active='a'
const notice=$('.simchange')
function showCase(message=''){
 const edited=inputs.some(q=>v[q.key]!==q[active])
 $$('[data-case]').forEach(b=>b.setAttribute('aria-pressed',String(!edited&&b.dataset.case===active)))
 const txt=[edited?'Edited from Case '+active.toUpperCase()+'. Reset restores that case.':'',message].filter(Boolean).join(' ')
 if(notice.textContent!==txt)notice.textContent=txt
 notice.hidden=!txt
}
function reset(j){
 active=j
 v=Object.fromEntries(inputs.map(q=>[q.key,q[j]]))
 inputs.forEach(q=>{$('#r-'+q.key).value=v[q.key];$('#n-'+q.key).value=v[q.key]})
 showCase()
 draw()
}
function set(q,n){
 const field=$('#n-'+q.key)
 if(!Number.isFinite(n)){
  field.value=v[q.key]
  showCase('Enter a number for '+q.label.toLowerCase()+'. The previous value remains in use.')
  return
 }
 const nearest=Number((q.min+Math.round((n-q.min)/q.step)*q.step).toPrecision(12))
 const applied=Math.max(q.min,Math.min(q.max,nearest))
 v[q.key]=applied
 $('#r-'+q.key).value=field.value=applied
 showCase(n===applied?'':lab(q)+' adjusted to '+applied+'. Use '+q.min+' to '+q.max+' in steps of '+q.step+'.')
 draw()
}
inputs.forEach(q=>{$('#r-'+q.key).oninput=e=>set(q,+e.target.value);$('#n-'+q.key).onchange=e=>set(q,e.target.valueAsNumber)});
$$('[data-case]').forEach(b=>b.onclick=()=>reset(b.dataset.case));$('#reset').onclick=()=>reset(active);
const ticks=(q,n)=>{const steps=Math.round((q.max-q.min)/q.step);return Array.from({length:n},(_,i)=>Number((q.min+Math.round(steps*i/(n-1))*q.step).toFixed(12)))};
// The sweep is monotone in its validity criterion for these three models.
function boundary(z){
 if(d._n===9)return z.S
 if(d._n===11)return z.d*Math.cbrt(.1/z.R)
 if(d._n===15)return z.D+(z.P+z.z)*(z.k+z.b)/z.a
 return Infinity
}
const warnings={
 9:'Pale segments start where contact ends. Past separation the contact force is zero and the margin stays at minus the target.',
 11:'Pale segments show where Re reaches 0.1 or higher. Check the drag law before using those estimates.',
 15:'Pale segments show where available suction head reaches zero or less. The single-phase estimate no longer applies.'
}
function draw(){const a=solve(v);calc.forEach(c=>{let e=$('[data-out="'+c.key+'"]');e.textContent=Number.isFinite(a[c.key])?fmt(a[c.key],c):'Outside model';e.dataset.value=a[c.key];e.classList.toggle('longvalue',e.textContent.length>=9)});
let xx=[...new Set(ticks(x,41))],ff=ticks(f,3),series=ff.map(q=>xx.map(t=>[t,solve({...v,[x.key]:t,[f.key]:q})[y.key]]));let ys=series.flat().map(p=>p[1]).filter(Number.isFinite);ys.push(a[y.key]);let lo=Math.min(...ys),hi=Math.max(...ys);if(hi===lo){lo-=Math.max(1,Math.abs(lo)*.05);hi+=Math.max(1,Math.abs(hi)*.05)}let pad=(hi-lo)*.06;lo-=pad;hi+=pad;
// Match the plot to its container. Preserve every point while reducing tick density on narrow screens.
const W=Math.max(224,Math.min(760,$('#chart').clientWidth)),compact=W<490
const H=compact?258:315,T=39,B=56
const yTick=tickLabels(Array.from({length:5},(_,i)=>lo+(hi-lo)*i/4))
const n=W<380?3:5,xTick=tickLabels(Array.from({length:n},(_,i)=>x.min+(x.max-x.min)*i/(n-1)),true)
const P=13+Math.max(...yTick.map(t=>t.length))*7.5,R=9+xTick.at(-1).length*4
const px=t=>P+(t-x.min)/(x.max-x.min)*(W-P-R),py=t=>T+(hi-t)/(hi-lo)*(H-T-B)
const colors=['#2547ad','#a95012','#0b7373'],dash=['','8 5','3 5']
let s=''
yTick.forEach((label,i)=>{
 const yy=py(lo+(hi-lo)*i/4)
 s+='<path d="M'+P+' '+yy+'H'+(W-R)+'" stroke="#dce3e7"/><text x="'+(P-7)+'" y="'+(yy+4)+'" text-anchor="end">'+label+'</text>'
})
xTick.forEach((label,i)=>{
 const xx=px(x.min+(x.max-x.min)*i/(n-1))
 s+='<path d="M'+xx+' '+T+'V'+(H-B)+'" stroke="#e5e8ea"/><text x="'+xx+'" y="'+(H-B+19)+'" text-anchor="middle">'+label+'</text>'
})
s+=`<path d="M${P} ${T}V${H-B}H${W-R}" stroke="#283d48" fill="none" stroke-width="1.5"/><g font-size="${compact?13:16}" font-weight="600"><text x="${W/2}" y="${H-10}" text-anchor="middle">X · ${esc(lab(x))}</text><text x="${compact?10:P}" y="22">Y · ${esc(lab(y))}</text></g>`
const limits=ff.map(q=>boundary(solve({...v,[f.key]:q})))
const outside=boundary(a)<=v[x.key]+1e-10
const beyond=outside||limits.some(t=>t<=x.max+1e-10)
series.forEach((row,i)=>{
 const end=limits[i]
 const points=row.slice()
 if(end>x.min&&end<x.max&&!xx.includes(end)){
  const q=solve({...v,[x.key]:end,[f.key]:ff[i]})
  points.splice(points.findIndex(p=>p[0]>end),0,[end,q[y.key]])
 }
 function trace(part,faint){
  const path=part.map(([u,w],j)=>(j?'L':'M')+px(u).toFixed(2)+' '+py(w).toFixed(2)).join(' ')
  s+=`<path class="${faint?'trial-line':'family-line'}" d="${path}" stroke="${colors[i]}" stroke-width="${compact?2.4:3}" opacity="${faint ? 0.32 : 1}" stroke-dasharray="${dash[i]}" fill="none"/>`
 }
 trace(points.filter(p=>p[0]<=end),false)
 if(end<x.max)trace(points.filter(p=>p[0]>=end),true)
})
const dot=lab(x)+' = '+v[x.key]+', '+lab(f)+' = '+v[f.key]+', '+lab(y)+' = '+fmt(a[y.key])
const description=lab(y)+' versus '+lab(x)+'. '+['Solid','Dashed','Dotted'].map((style,i)=>style+' line at '+lab(f)+' = '+ff[i]).join('. ')+'. Current setting, '+dot+'. '+(beyond?warnings[d._n]:'')
s+=`<circle cx="${px(v[x.key])}" cy="${py(a[y.key])}" r="5" fill="${outside?'#963700':'#172a37'}" stroke="white" stroke-width="2"><title>${esc(dot)}</title></circle>`
$('#chart').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+esc(description)+'" font-family="Barlow,Arial" font-size="'+(compact?12:14)+'" fill="#344750">'+s+'</svg>'
$('#legend').innerHTML='<b>'+esc(lab(f))+'</b>'+ff.map((q,i)=>`<span style="color:${colors[i]};font-weight:600"><svg aria-hidden="true" viewBox="0 0 32 8"><path d="M0 4H32" stroke="currentColor" stroke-width="3" stroke-dasharray="${dash[i]}"/></svg>${tickLabels(ff,true)[i]}</span>`).join('')+'<span class="point'+(outside?' beyond':'')+'">Current setting '+v[f.key]+'</span>'+(beyond?'<div class="trialnote">'+warnings[d._n]+'</div>':'')
for(const q of inputs){
 const field=$('#n-'+q.key)
 field.style.width=Math.max(5,...[q.min,q.max,v[q.key]].map(n=>String(n).length+1.5))+'ch'
 $('#r-'+q.key).setAttribute('aria-valuetext',v[q.key]+(q.unit==='1'?'':' '+q.unit))
}
const status=$('#simstatus'),equal=n=>Math.abs(n)<=1e-10,below=n=>n< -1e-10
const note=t=>status.textContent=t
const value=k=>fmt(a[k],calc.find(q=>q.key===k))
switch(d._n){
 case 1:note(equal(a.a)?'With no capacity allowance, the two peak flows match and all three lines coincide.':'Adding the allowance twice raises the specified peak from '+value('P')+' to '+value('S')+' m³/h. The second allowance adds '+value('U')+' m³/h.');break
 case 2:note('The liquid adds '+value('D')+' kPa to the gas pressure. '+(equal(a.Z)?'The bottom pressure equals atmospheric pressure.':below(a.Z)?'The bottom pressure remains below atmospheric pressure.':'The bottom pressure exceeds atmospheric pressure.'));break
 case 3:note('The centre moves '+value('D')+' mm under the transverse load. Axial tension changes the tensile stress but does not enter this deflection model.');break
 case 4:case 20:note(equal(a.D)?'Exactly at the inventory requirement. No spare capacity.':below(a.D)?'The usable inventory falls short of the required outage.':'Inventory covers this outage. Confirm the assumed limits.');break
 case 5:if(a.Z>1e-10)note('The local wall remains '+value('Z')+' mm above the comparison thickness. Check the pit separately from general thinning.');else if(a.Z<=1e-10)note('The local projection has no positive margin. Obtain a local damage assessment.');break
 case 6:note('The remaining wall carries a hoop stress of '+value('S')+' MPa, twice the axial stress in this thin-shell model. Check the wall thickness against the diameter.');break
 case 7:if(a.U<1-1e-10)note('The pressure difference falls below the adjusted chart value of '+value('B')+' kPa. The teaching chart cannot establish a pressure rating.');else if(a.U>=1-1e-10)note('Demand reaches or exceeds the adjusted teaching chart. Refer for stability review.');break
 case 8:note('The vertical force contributes '+value('A')+' kN·m and the horizontal force contributes '+value('B')+' kN·m. Add the flange couple with its sign.');break
 case 9:
  if(a.R<=1e-10)note('Contact lost. The joint can leak. The bolt now carries the whole separating load and the contact force is zero. The model cannot say how far the joint opens.')
  else if(below(a.M))note('Contact remains, but the retained clamp is below target.')
  else if(equal(a.M))note('At the clamp target with no reserve.')
  else note('The residual clamp exceeds the target. Bolt strength requires a separate check.')
  break
 case 10:note(equal(a.A-a.B)?'The two saddles share the weight equally.':(a.A>a.B?'The left':'The right')+' saddle carries more weight. Together the two reactions balance the vessel and its contents.');break
 case 11:if(a.R<.1-1e-10)note(equal(a.Z-1)?'The drop arrives exactly as the liquid leaves.':below(a.Z-1)?'The drop needs more time than the liquid spends in the separator.':'The drop reaches the interface within the available time in this ideal model.');else if(a.R>=.1-1e-10)note('Re ≥ 0.1. Check drag corrections before interpreting this ideal ratio. This caution is a teaching threshold.');break
 case 12:
  note((equal(a.Z)?'Both options need the same height.':a.Z>0?'The packed option needs less height.':'The trays need less height.')+' '+(below(a.C)?'The module exceeds the opening by '+reported(-a.C)+' mm.':equal(a.C)?'The module has no spare clearance.':'The opening exceeds the module width by '+value('C')+' mm.'))
  break
 case 13:note('Full withdrawal margin '+fmt(a.C,calc.find(c=>c.key==="C"))+' m. '+(a.C<=1e-10?'No spare axial clearance.':'Check handling and lift space separately.'));break
 case 14:note('The shaft transmits '+value('T')+' N·m of torque. At constant power, halving the speed doubles the torque. '+(v.F===0?'There is no side force, so the bending stress is zero.':'The side force adds bending stress.'));break
 case 15:
  if(a.A<=1e-10)note('Nonpositive available suction head. The single-phase pump estimate is outside its working assumptions.')
  else if(below(a.M))note('Available suction head is below the supplier requirement.')
  else if(equal(a.M))note('Available and required heads are equal. There is no suction reserve.')
  else note('Positive suction margin. Verify the required project allowance and delivered flow.')
  break
 case 16:if(!equal(a.K))note('The pipe would grow by '+value('u')+' mm if free. The support moves '+value('X')+' mm and carries '+value('F')+' N.');else if(equal(a.K))note('The end is free. Force vanishes for all three curves.');break
 case 17:
  note(below(a.Z)||below(a.X)?'Interference in at least one direction.':equal(a.Z)||equal(a.X)?'Zero clearance in at least one direction. The fit has no reserve.':'Both rectangular projections clear. Verify the swept path.')
  break
 case 18:note(equal(a.M)?'The guarded reading is exactly at the limit. Check the acceptance rule.':below(a.M)?'The interval does not establish compliance.':'The lower endpoint clears the limit. Check the record identity.');break
 case 19:note('The comparison starts with '+value('I')+' CAD for the complete scope. Each year adds '+value('A')+' CAD in electricity. Compare only offers that meet the duty.');break
}
}
reset('a');
let chartWidth=$('#chart').clientWidth, chartFrame
function fitChart(){
 cancelAnimationFrame(chartFrame)
 chartFrame=requestAnimationFrame(()=>{
  const next=$('#chart').clientWidth
  if(next>0&&next!==chartWidth){chartWidth=next;draw()}
 })
}
window.addEventListener('resize',fitChart)
document.fonts.ready.then(fitChart)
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
 $('[data-practice]',p).onclick=()=>{const ans=+vs[k].dataset.value;out.textContent=!Number.isFinite(field.valueAsNumber)?'Enter a number.':field.valueAsNumber===Number(vs[k].dataset.reported)?'Correct at the stated reporting precision.':Math.abs(field.valueAsNumber-ans)<=Math.max(1e-8,Math.abs(ans)*.005)?'Correct within the 0.5% tolerance.':'Check the units and avoid rounding intermediate values.'}
 field.oninput=()=>out.textContent=''
 show.onclick=()=>{if(sol.hidden){sol.replaceChildren($('template',vs[k]).content.cloneNode(true));if(window.katex)$$('[data-tex]',sol).forEach(e=>katex.render(e.dataset.tex,e,{throwOnError:false}))}sol.hidden=!sol.hidden;show.textContent=sol.hidden?'Show solution':'Hide solution'}
 $('[data-new]',p).onclick=()=>{vs[k].hidden=true;k=(k+1)%vs.length;vs[k].hidden=false;field.value=out.textContent=sol.textContent='';sol.hidden=true;show.textContent='Show solution'}
})
function grade(done){
 let n=0,total=0
 d.quiz.forEach((q,i)=>{const r=$('input[name=q'+i+']:checked'),ok=r&&+r.value===q.correct;if(r)n++;if(ok)total++
 const f=$('#qf-'+i)
 const verdict=ok?'Correct.':r?'Incorrect.':'Unanswered.'
 f.textContent=done?verdict+' The correct answer is “'+q.choices[q.correct]+'”.\n'+q.why:''
 })
 $('#result').textContent=n+' of '+d.quiz.length+' answered';$('#score').textContent=done?total+' / '+d.quiz.length+' correct · Review the feedback under each question.':''
}
$$('[data-quiz]').forEach(r=>r.onchange=()=>grade(false));$('#grade').onclick=()=>grade(true);$('#retry').onclick=()=>{$$('[data-quiz]').forEach(r=>r.checked=false);grade(false)}
let pyPromise;$$('[data-run]').forEach(b=>b.onclick=async()=>{const j=b.dataset.run,o=$('#pyout-'+j),editor=$('#py-'+j),src=editor.value;$$('[data-run]').forEach(x=>x.disabled=true);delete o.dataset.done;o.textContent='Loading Python runtime…';try{pyPromise??=import('../../py/314.0.8/pyodide.mjs').then(m=>m.loadPyodide({indexURL:new URL('../py/314.0.8/',location.href).href})).catch(err=>{pyPromise=null;throw err});const py=await pyPromise;let txt='';py.setStdout({batched:s=>{txt+=s+'\n'}});const scope=py.runPython("dict(__name__='__main__')")
try{await py.runPythonAsync(src,{globals:scope})}finally{scope.destroy()}
if(src!==editor.value)return;o.textContent=txt||'Completed without output.';o.dataset.done='true'}catch(e){if(src!==editor.value)return;o.textContent=String(e);o.dataset.done='false'}finally{$$('[data-run]').forEach(x=>x.disabled=false)}});
$$('[data-copy]').forEach(b=>b.onclick=async()=>{try{await navigator.clipboard.writeText($('#py-'+b.dataset.copy).value);b.textContent='Copied'}catch{ $('#py-'+b.dataset.copy).select()}});

}
// Use ChemEverse's existing progress records. Preserve entries from other courses.
const slugEQP=s=>s.replace(/^eqp(\d\d)$/,'eqp-$1')
const studyKey='chemeverse:study:v1',doneKey='chemeverse:done:v1'
function stateEQP(){
 const x=JSON.parse(capStore.getItem(studyKey)||'{}')
 if(!x||typeof x!=='object'||Array.isArray(x)||['recent','attempts','bookmarks'].some(k=>x[k]&&!Array.isArray(x[k])))throw Error('Invalid study record')
 return {version:1,recent:[],attempts:[],bookmarks:[],...x}
}
function doneEQP(){
 const a=JSON.parse(capStore.getItem(doneKey)||'[]')
 if(!Array.isArray(a))throw Error('Invalid completion list')
 return new Set(a)
}
if(data){
 const slug=slugEQP(JSON.parse(data.textContent).id),bm=$('#bookmark')
 const update=fn=>{try{let record=stateEQP();fn(record);capStore.setItem(studyKey,JSON.stringify(record))}catch{capStore.notice('Could not update My learning. Check browser storage.')}}
 function showBookmark(){
  try{let saved=stateEQP().bookmarks.includes(slug);bm.setAttribute('aria-pressed',String(saved));bm.textContent=saved?'Bookmarked ✓':'Bookmark'}catch{}
 }
 update(x=>x.recent=[slug,...x.recent.filter(y=>y!==slug)].slice(0,12))
 bm.onclick=()=>{update(x=>x.bookmarks=x.bookmarks.includes(slug)?x.bookmarks.filter(y=>y!==slug):[slug,...x.bookmarks]);showBookmark()}
 showBookmark();window.addEventListener('storage',showBookmark);window.addEventListener('pageshow',showBookmark)
 const questions=JSON.parse(data.textContent).quiz
 $('#grade').addEventListener('click',()=>{
  const answers=questions.map((q,i)=>$('input[name=q'+i+']:checked'))
  if(answers.some(x=>!x))return
  const missed=questions.flatMap((q,i)=>+answers[i].value===q.correct?[]:[i+1])
  update(x=>x.attempts=[{slug,time:Date.now(),right:questions.length-missed.length,total:questions.length,missed},...x.attempts].slice(0,500))
  if(!missed.length&&$('#complete').getAttribute('aria-pressed')==='false')$('#complete').click()
 })
}
if(data){
 const side=$('.trackside'),list=$('.chapters'),here=$('[aria-current="page"]',list),mq=matchMedia('(max-width:900px)')
 function refreshProgress(){
  let count=0,completed=new Set()
  try{completed=doneEQP()}catch{capStore.notice("Could not read My learning progress.")}
  for(const item of $$('[data-lesson]',list)){
   const done=completed.has(slugEQP(item.dataset.lesson))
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
  try{
   const all=doneEQP(),key=slugEQP(here.dataset.lesson)
   if(all.has(key))all.delete(key);else all.add(key)
   capStore.setItem(doneKey,JSON.stringify([...all]))
  }catch{capStore.notice('Could not update My learning progress.')}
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

// A local teaching experiment, separate from the flange assembly model.
function revealComparison(){
 if(['#go-deeper','#numbers'].includes(location.hash)){
  const more=document.getElementById('go-deeper'),target=document.getElementById(location.hash.slice(1))
  if(more && target){more.open=true;requestAnimationFrame(()=>target.scrollIntoView())}
 }
}
addEventListener('hashchange',revealComparison)
addEventListener('load',revealComparison)
const relief=document.getElementById('relief')
if(relief){
 function redrawJoint(){
  const loss=Number(relief.value), total=40-4*loss,mean=10-loss,weak=4-loss,rest=12-loss
  document.querySelectorAll('#numbers .panel').forEach((el,i)=>{
   const im=el.querySelector('img'),loads=i?[weak,rest,rest,rest]:Array(4).fill(mean)
   const note=i?`The top sector retains ${weak} kN. Each of the other three retains ${rest} kN.`:`Each sector retains ${mean} kN.`
   const caption=loads.join(' + ')+` = ${total} kN. `+note
   im.src=im.getAttribute('src').replace(/(-deep-[ab])(-[0-4])?\.svg$/,(_,base)=>base+(loss===3?'':'-'+loss)+'.svg')
   im.alt=(i?'Uneven':'Uniform')+' loading. '+caption
   el.querySelector('.explain').textContent=caption
  })
  document.querySelector('.netload').textContent=`Each joint retains 40 − 4 × ${loss} = ${total} kN. The average is ${mean} kN per sector. The lowest loads are ${mean} kN and ${weak} kN.`+(weak===0?' The top sector has no compression left in this model.':'')
 }
 relief.addEventListener('change',redrawJoint)
 addEventListener('pageshow',redrawJoint)
}

;(()=>{
 const dir=document.getElementById('models')
 if(!dir)return
 function showDirectory(){
  if(location.hash==='#models'){
   dir.open=true
   dir.scrollIntoView({block:'start'})
  }
 }
 showDirectory()
 window.addEventListener('hashchange',showDirectory)
})()

;(()=>{
const root=document.querySelector('#rig')
if(!root)return
const $=k=>root.querySelector('#'+k),n=JSON.parse(document.getElementById('lesson-data').textContent)._n
const cv=$('model3'),ctx=cv.getContext('2d',{willReadFrequently:true}),pi=Math.PI
let which='a',cut=false,planFrom=null,depth=null
const twoPlaces=x=>(Math.abs(x)<1e-10?0:x).toFixed(2)
const host=$('rigdialog')
const modern=![8,13,17].includes(n),records=JSON.parse($('rigdata').textContent)
// Orthographic scene geometry in model coordinates. The common renderer resolves
// visibility per pixel. Cases use the compiled lesson values embedded at build time.
function study(n,q,b,v,alt,fast){
 const {sin,cos,PI,abs,min,max,sqrt}=Math,tau=2*PI,N=fast?22:64
 const faces=[],pins=[],bounds=[],ink=[38,64,84],steel=[152,179,199],pale=[201,218,227],dark=[73,98,116],
       teal=[14,145,148],sea=[32,173,188],blue=[46,90,182],gold=[247,160,58],rust=[202,78,30],red=[193,58,41]
 const fmt=(a,p=3)=>Math.abs(a)<1e-9?'0':Number(a.toPrecision(p)).toLocaleString('en-CA',{maximumFractionDigits:7,minimumSignificantDigits:p})
 const money=a=>'$'+Math.round(a).toLocaleString('en-CA')
 let reading='',msg='',floor=0
 function pin(x,y,z,label,value){pins.push({p:[x,y,z],label,value})}
 function face(pts,c,k=1){faces.push([pts,c,k])}
 function side(a,t,c,k=1){for(let i=0;i<a.length;i++){let j=(i+1)%a.length;face([a[i],a[j],t[j],t[i]],c,k)}}
 function box(x,y,z,w,d,h,c,angle=0){
  let pts=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([i,j])=>[x+(w*i*cos(angle)-d*j*sin(angle))/2,y+(d*j*cos(angle)+w*i*sin(angle))/2,z-h/2])
  let top=pts.map(([x,y])=>[x,y,z+h/2]);face(pts,c);face(top,c);side(pts,top,c)
 }
 // Axial profile with optional annular bore and a longitudinal viewing window.
 function lathe(axis,x,y,z,profile,c,open=false,count=N,phase=0){
  let point=(p,r,t)=>axis===0?[x+p,y+r*cos(t),z+r*sin(t)]:axis===1?[x+r*cos(t),y+p,z+r*sin(t)]:[x+r*cos(t),y+r*sin(t),z+p]
  let a=open?(axis===0?PI*.40:PI*.85):phase,end=open?(axis===0?PI*1.88:PI*1.98):tau+phase
  for(let i=0;i<count;i++){
   let t=a+(end-a)*i/count,u=a+(end-a)*(i+1)/count
   for(let j=0;j<profile.length-1;j++){
    let [l,r]=profile[j],[m,s]=profile[j+1]
    if(!r&&!s)continue
    let poly=[point(l,r,t),point(m,s,t)]
    if(s)poly.push(point(m,s,u))
    if(r)poly.push(point(l,r,u))
    face(poly,c,m<l?.76:1)
    if(open&&(i===0||i===count-1)&&j===1){
     let e=i?u:t
     face(profile.slice(0,4).map(([p,r])=>point(p,r,e)),gold)
    }
   }
  }
 }
 function cyl(axis,x,y,z,r,h,c,hole=0,open=false,count){
  if(r<=0||h<=0)return
  lathe(axis,x,y,z,[[0,hole],[0,r],[h,r],[h,hole],[0,hole]],c,open,count||(r<.13?fast?8:18:N))
 }
 const X=(...p)=>cyl(0,...p),Y=(...p)=>cyl(1,...p),Z=(...p)=>cyl(2,...p)
 function ball(x,y,z,r,c){
  lathe(2,x,y,z,Array.from({length:13},(_,i)=>[-r*cos(i*PI/12),r*sin(i*PI/12)]),c,false,24)
 }
 function arrow(x,y,z,axis,len,c,r=.055){
  let s=Math.sign(len),h=min(3.6*r,abs(len)*.42)
  if(abs(len)>.002)lathe(axis,x,y,z,[[0,0],[0,r],[len-s*h,r],[len-s*h,2.45*r],[len,0]],c,false,16)
 }
 function tank(x,y,r,h,level,closed=false,low=0,maxL=h){
  Z(x,y,0,r+.09,.12,dark)
  Z(x,y,.12,r,h,steel,r-.07,!closed)
  for(let z of [.14,h+.04])Z(x,y,z,r+.05,.084,ink,r-.07,!closed)
  if(low)Z(x,y,.12,r-.08,low,dark)
  if(level>low)Z(x,y,.12+low,r-.08,level-low,teal)
  if(closed)Z(x,y,h+.12,r,.075,pale)
  for(let z of [low,maxL])Z(x,y,.12+z,r+.025,.037,gold,r-.09)
  for(let i=1;i<10;i++)box(x+r+.08,y,.12+h*i/10,.16,.045,.023,ink)
  box(x+r+.17,y,h/2+.12,.04,.056,h,dark)
 }
 function pump(x,y,z,s=1){
  function shaft(a,r,l,c,bore=0){X(x+a*s,y,z,r*s,l*s,c,bore*s)}
  box(x,y,z-.62*s,3.4*s,1.28*s,.14*s,ink)
  for(let i of [-1.04,.81])box(x+i*s,y,z-.44*s,.59*s,.78*s,.27*s,steel)
  shaft(-1.52,.42,1.4,teal)
  for(let i=0;i<9;i++)shaft(-1.43+i*.14,.47,.052,teal)
  shaft(-1.55,.37,.08,ink);shaft(-.14,.14,.84,dark)
  shaft(.03,.245,.42,gold)
  box(x-.82*s,y,z+.42*s,.46*s,.46*s,.21*s,ink)
  shaft(.52,.54,.61,blue);shaft(.48,.58,.085,ink);shaft(1.1,.44,.12,steel)
  shaft(1.18,.225,.42,teal,.15);shaft(1.52,.32,.1,dark,.15)
  Z(x+.82*s,y,z+.36*s,.17*s,.53*s,teal,.1*s);Z(x+.82*s,y,z+.86*s,.28*s,.105*s,dark,.1*s)
  for(let i=0;i<8;i++)X(x+1.2*s,y+.36*s*cos(tau*i/8),z+.36*s*sin(tau*i/8),.052*s,.065*s,ink,0,false,6)
 }
 function vessel(l,r,h,c=steel,cut=false){
  X(-l/2,0,h,r,l,c,r-.055,cut)
  for(let s of [-1,1]){
   let a=s*l/2
   X(a-.066,0,h,r+.06,.132,ink,r-.055,cut);X(a+s*r*.446-.045,0,h,.13,.09,dark)
   lathe(0,a,0,h,Array.from({length:13},(_,i)=>[s*.46*r*sin(i*PI/24),r*cos(i*PI/24)]),pale,cut)
  }
 }
 function saddle(x,h,r,c){
  box(x,0,.075,.6,r*1.94,.15,ink);box(x,0,(h-r+.2)/2,.3,r*1.55,h-r+.2,c)
  for(let s of [-1,1])box(x,s*.77*r,(h-.48*r)/2,.3,.16,h-.48*r,c)
 }
 const L=q.labels
 switch(n){
 case 1:{
  let time=60*v,amount=q.P*v,extra=q.U*v
  if(!alt)tank(2.95,0,.89,2.9,2.22)
  pump(.22,0,.69,.94)
  X(1.73,0,.69,.13,.61,dark);X(2.19,0,.69,.21,.084,teal)
  Z(.99,0,1.5,.117,1.7,teal);X(-2.35,0,3.19,.116,3.41,teal)
  Z(-2.32,0,2.65,.116,.61,teal);arrow(-.14,0,3.19,0,-.83,gold,.12)
  X(-1.72,0,3.19,.2,.4,dark);Y(-1.52,0,3.19,.24,.34,ink);Y(-1.52,.34,3.19,.185,.03,pale)
  tank(-2.32,0,.87,2.32,1.16*amount);Z(-2.32,0,.12+amount*1.16,.789,extra*1.16,gold)
  reading=fmt(time)+' min';pin(-2.32,0,.13+amount*1.16,'With one allowance',fmt(amount)+' m³');pin(.98,0,1.64,'Specified pump rate',L.P+' m³/h')
  msg='The collection vessel represents a volume calculation. A second allowance adds '+fmt(extra)+' m³ in this interval. The plant demand stays at '+L.Q+' m³/h.'
  break}
 case 2:{
  let h=q.H*v,p=q.p+q.r*9.81*h/1000
  tank(0,0,1.42,3.6,h,alt)
  for(let z of [.12,3.42]){
   X(1.34,0,z,.095,.85,dark);Z(2.1,0,z,.076,.33,ink);Y(2.1,-.1,z+.61,.37,.22,dark)
   Y(2.1,.12,z+.61,.312,.03,pale)
   for(let j=0;j<=7;j++){let t=PI*(1.17-j*1.36/7);Y(2.1+.263*cos(t),.15,z+.61+.263*sin(t),.019,.022,ink)}
   let a=PI*(1.17-1.36*((z<1?p:q.p)+30)/210)
   for(let i=0;i<12;i++)ball(2.1+.25*cos(a)*i/12,.16,z+.61+.25*sin(a)*i/12,.022,rust)
  }
  pin(2.1,.14,4.03,'Gas pressure',q.p+' kPa(g)');pin(2.1,.14,.73,'Bottom pressure',fmt(p)+' kPa(g)')
  reading=fmt(h)+' m';msg='The liquid adds '+fmt(p-q.p)+' kPa at the tap. '+(p<0?'The bottom pressure is below atmospheric pressure.':p>0?'The bottom pressure exceeds atmospheric pressure.':'The bottom pressure equals atmospheric pressure.')+' Dial positions show the trend.'
  break}
 case 3:{
  const span=q.L/315,def=q.D*v*150/315,h=q.h/315,w=q.b/315
  let centre=t=>{let a=min(t,1-t);return 1.23-def*a*(3-4*a*a)}
  for(let x of [-span/2,span/2]){
   box(x,0,.1,.76,1.1,.2,ink);box(x,0,.53,.47,.8,.69,steel);Y(x,-.45,1.035,.195,.9,dark)
  }
  const station=t=>[[-1,0],[1,0],[1,h],[-1,h]].map(([s,u])=>[(t-.5)*span,s*w/2,centre(t)+u])
  for(let j=0;j<60;j++)side(station(j/60),station((j+1)/60),teal)
  face(station(0),teal);face(station(1),teal)
  if(alt)for(let x=-span/2;x<span/2-.1;x+=.22)X(x,.16,1.23,.023,.13,rust)
  arrow(0,0,centre(.5)+h+v*1.1,2,-v*1.1,rust,.072)
  for(let s of [-1,1])arrow(s*span/2,0,1.23+h/2,0,s*.64,blue)
  bounds.push([0,0,2.85])
  reading=fmt(q.F*v/1000)+' kN';pin(0,0,centre(.5),'Centre deflection',fmt(q.D*v)+' mm')
  pin(span/2,0,1.23,'Support span',q.L+' mm')
  msg='A transverse load of '+fmt(q.F*v/1000)+' kN acts at midspan. The drawing magnifies deflection 150 times. The vertical force bends the beam. The blue axial load adds '+L.S+' MPa of direct tension.'
  break}
 case 4:case 20:{
  const end=q.C,t=5*v,h=3.15,r=1.42*sqrt(q.V/8),low=n===4?.125:q.b,upper=low+q.u,level=low+q.u*max(0,1-t/end)
  tank(0,0,r,h,level*h,alt,h*low,h*upper)
  X(r-.12,0,.12+h*low,.1,.79,teal,.059);X(r+.55,0,.12+h*low,.195,.09,ink,.059)
  if(n===20){
   // The two rings show the original limit and the revised suction elevation.
   Z(0,0,.115+h*.125,r+.048,.035,blue,r-.09)
   const inlet=.12+h*low
   X(r+.62,0,inlet,.097,.76,teal);Z(r+1.31,0,.49,.097,inlet-.45,teal)
   X(r+1.27,0,.49,.097,.47,teal);X(r+1.61,0,.49,.154,.08,ink)
   X(r+1.74,0,.49,.36,.43,blue);Z(r+1.96,0,.79,.096,.51,teal,.061)
   Z(r+1.96,0,1.23,.164,.085,ink,.06)
   X(r+2.16,0,.49,.131,.38,gold);X(r+2.5,0,.49,.288,.85,teal)
   for(let j=0;j<6;j++)X(r+2.53+j*.14,0,.49,.32,.04,teal)
   box(r+2.51,0,.098,2.03,.89,.196,ink)
   for(let x of [-r-.11,-r-.52])Z(x,0,0,.033,3.75,dark)
   for(let j=0;j<12;j++)X(-r-.51,0,.22+j*.29,.031,.4,ink)
   X(-r-.53,0,3.19,.04,.76,dark)
  }
  reading=fmt(t)+' h'
  pin(.2,.22,.13+level*h,'Usable oil left',fmt(max(0,end-t)*q.F)+' kg')
  pin(r+.61,0,.12+h*low,'Time to lower limit',L.C+' h')
  let gap=(end-q.t)*60
  msg=(t>=end?'The credited draw has ended. ':'The pump still has usable oil. ')+fmt(abs(gap))+' min '+(gap>=0?'beyond':'short of')+' the four-hour target. '+(n===4?'The drawing splits unused volume equally above and below the working band.':'The blue ring marks the original minimum. The model draws the suction nozzle at the minimum level of each case. A real nozzle stays where it is, below the minimum level, so that the pump does not draw in air.')
  break}
 case 5:{
  let t=q.U,deep=q.p*v,top=t*.29,edge=top-deep*.29
  let steps=alt?36:72
  for(let i=0;i<steps;i++){
   let ang=j=>(alt?PI:0)+j*tau/72
   let pt=(j,k)=>{let a=ang(j),r=k===13?2.6/max(abs(cos(a)),abs(sin(a))):k/12*1.17
    return [cos(a)*r,sin(a)*r,top-deep*.29*max(0,1-(r/1.17)**2)**2]}
   for(let k=0;k<13;k++)face([pt(i,k),pt(i+1,k),pt(i+1,k+1),pt(i,k+1)],k<10?rust:steel,.8+.2*k/12)
  }
  const dy=alt?2.6:5.2,cy=alt?-1.3:0
  box(0,cy,.02,5.2,dy,.04,dark)
  for(let a of [-1,1]){
   box(a*2.59,cy,top/2,.02,dy,top,steel)
   box(a*2.603,cy,1.74,.012,dy,.045,gold)
   if(a===-1||!alt){
    box(0,a*2.59,top/2,5.2,.02,top,steel)
    box(0,a*2.603,1.74,5.2,.012,.045,gold)
   }
  }
  if(alt){
   for(let k=0;k<128;k++){
    const x=j=>-2.6+5.2*j/128,z=j=>top-deep*.29*max(0,1-(x(j)/1.17)**2)**2
    face([[x(k),0,0],[x(k+1),0,0],[x(k+1),0,z(k+1)],[x(k),0,z(k)]],steel)
    if(z(k+.5)>1.74)box(x(k+.5),.005,1.74,5.2/128,.012,.035,gold)
   }
  }
  reading=fmt(deep)+' mm';pin(0,0,edge,'At pit centre',fmt(t-deep)+' mm');pin(2.59,-1,top,'Surrounding wall',L.U+' mm')
  msg='The surrounding loss is '+L.D+' mm after '+q.t+' years. The pit leaves '+fmt(abs(t-deep-q.m))+' mm '+(t-deep>=q.m?'above':'below')+' the 6 mm reference. The pit profile is illustrative.'
  break}
 case 6:{
  const loss=q.a*v,t=q.w-loss,r=q.D/570,R=r+t*.048
  Z(0,0,0,R,3.28,steel,r,!alt)
  Z(0,0,3.28,R,.07,teal,r,!alt)
  if(v)Z(0,0,3.35,r+q.w*.048,.08,gold,R,!alt)
  for(let s of [-1,1]){arrow(0,0,1.6,0,s*(r-.05),blue,.08);arrow(0,0,1.6,1,s*(r-.05),blue,.08)}
  reading=fmt(loss)+' mm';pin(0,-R,3.34,'Effective wall',fmt(t)+' mm');pin(-r,0,1.6,'Hoop stress',fmt(q.N/t)+' MPa')
  msg='With '+fmt(loss)+' mm lost at '+q.P+' MPa the closed ends induce '+fmt(q.N/(2*t))+' MPa of axial stress. The amber rim shows the allowance consumed. The wall thickness is enlarged for visibility.'
  break}
 case 7:{
  const l=q.L*2.28,p=q.P*v
  vessel(l+1.26,1.12,1.52,steel,alt)
  for(let x of [-l/2,l/2]){X(x-.08,0,1.52,1.38,.16,teal,1.09,alt);saddle(x,1.52,1.12,dark)}
  for(let x of [-.3*l,0,.3*l]){
   arrow(x,0,2.65+p*.017,2,-p*.017,rust,.07);arrow(x,1.14+p*.017,1.52,1,-p*.017,rust,.07)
  }
  bounds.push([0,0,3.9])
  pin(-l/2,0,2.9,'Unsupported span',q.L+' m');pin(l/2,0,2.9,'Adjusted chart limit',L.B+' kPa')
  reading=fmt(p)+' kPa';msg='The trial demand uses '+fmt(100*p/q.B)+'% of the adjusted chart value. '+(p>q.B?'The trial exceeds the chart value. ':'')+'The arrows show loading. The shell shape does not predict buckling.'
  break}
 case 9:{
  const f=v*30,clamp=q.P-(1-q.C)*f,gap=alt?.85:0
  Z(0,0,2.72,1.67,.18,gold,.96)
  for(let s of [-1,1]){
   let p=2.81+s*(gap+.33)
   Z(0,0,p-.245,2.38,.49,steel,.96)
   Z(0,0,p+(s>0?.245:-1.23),1.14,.985,teal,.96)
   Z(0,0,p+(s>0?.27:-.38),1.27,.11,dark,.96)
   arrow(.1,.82,2.81+s*(gap+1.22),2,s*f*.043,blue,.1)
  }
  for(let i=0;i<10;i++){
   let x=1.91*cos(tau*i/10),y=1.91*sin(tau*i/10),c=i===2?rust:ink
   Z(x,y,1.69-gap,.116,2.24+2*gap,dark)
   for(let s of [-1,1]){
    Z(x,y,2.81+s*(.615+gap)-.04,.251,.08,ink)
    Z(x,y,2.81+s*(.79+gap)-.135,.222,.27,c,0,false,6)
   }
  }
  reading=fmt(f)+' kN';pin(.59,1.82,3.77+gap,'Bolt tension',fmt(q.P+q.C*f)+' kN')
  pin(-1.1,1.2,2.82,'Residual clamp',fmt(clamp)+' kN')
  msg='The opening force is '+fmt(f)+' kN. One highlighted bolt sector carries the stated preload of '+q.P+' kN. '+(clamp>=q.T?'The clamp meets the '+q.T+' kN target.':'Contact remains, but clamp falls short of '+q.T+' kN.')+' The exploded spacing is illustrative.'
  break}
 case 10:{
  const x=6*v-3,left=q.D/2+q.W*(1-v),right=q.D/2+q.W*v
  if(!alt)vessel(7.58,1.13,2.24)
  for(let s of [-1,1]){
   saddle(3*s,2.24,1.13,teal)
   let l=(s<0?left:right)*.028
   arrow(s*3,1.36,2.21-l,2,l,blue,.106)
  }
  arrow(0,0,4.14,2,-.77,ink,.081)
  arrow(x,0,3.38+q.W*.028,2,-q.W*.028,rust,.103)
  if(alt){for(let xx of [-3,3])Z(xx,0,1.1,.091,1.15,teal);X(-3.78,0,2.25,.075,7.56,dark);Z(x,0,2.25,.065,1.16,rust);Z(0,0,2.25,.054,1.16,ink)}
  reading=fmt(v*q.L)+' m from left';pin(-3,1.36,2.21,'Left reaction',fmt(left)+' kN');pin(3,1.36,2.21,'Right reaction',fmt(right)+' kN')
  msg='The amber load acts '+fmt(v*q.L)+' m from the left saddle. The empty vessel acts at midspan. Both blue reactions always sum to '+fmt(q.D+q.W)+' kN.'
  break}
 case 11:{
  const t=q.t*v,u=min(1,t/q.T),h=q.h*7.5,dx=6.6,x=-3.3+dx*v
  box(0,0,.1,7.66,2.88,.2,ink)
  box(0,0,.49,7.4,2.66,.58,teal);box(0,0,.802,7.42,2.67,.045,sea)
  box(0,-1.37,1.88,7.62,.09,3.51,steel)
  for(let s of [-1,1]){
   box(s*3.76,0,1.88,.112,2.8,3.52,steel);X(s*4.16-.42,0,2.6,.23,.84,teal,.14)
   box(3.65*s,.03,3.64,.26,2.87,.1,dark)
   for(let y of [-1.36,1.36])box(3.69*s,y,1.83,.14,.14,3.5,ink)
  }
  if(alt){box(0,1.36,1.88,7.52,.09,3.5,steel);box(0,0,3.67,7.78,2.89,.15,pale)}
  else {for(let i=0;i<24;i++)ball(-3.3+dx*i/23,0,.84+h*max(0,1-i*q.t/(23*q.T)),.045,ink)
   for(let y of [-1.34,1.34])box(0,y,3.64,7.6,.112,.09,dark)}
  ball(x,0,.84+h*(1-u),q.d*.00091,gold)
  reading=fmt(t)+' s';pin(x,0,.84+h*(1-u),'Distance still to fall',fmt(q.h*(1-u)*1000)+' mm')
  pin(3.46,.85,.82,'Time to interface',L.T+' s')
  msg='After '+fmt(t)+' s the drop has fallen '+fmt(q.h*u*1000)+' mm. '+(t>=q.T?'The drop has reached the interface. ':q.t>=q.T?'The drop can reach the interface before the outlet. ':'The available time is too short. ')+'The view magnifies the drop. Horizontal progress represents elapsed time. Contact alone cannot establish coalescence.'
  break}
 case 12:{
  const scale=.54,H=q.H*scale,r=.98,gate=q.b/210,w=q.w/210,travel=(q.C<0?min(v,.375):v)*4-2
  Z(-2.6,0,0,1.09,.2,ink);Z(-2.6,0,.2,r,H,pale,.91,!alt)
  for(let i=0;i<q.n;i++){
   const z=.2+q.a*scale/2+q.s*scale*i
   Z(-2.6,0,z,.908,.082,i%2?teal:blue)
   box(-2.6+(i%2?-.61:.61),0,z-.08,.14,.86,.21,dark)
  }
  for(let z of [.21,H+.18])Z(-2.6,0,z,1.065,.11,dark,.92,!alt)
  for(let s of [-1,1])box(1.85+s*(gate/2+.135),0,1.92,.27,.35,3.84,ink)
  for(let z of [.11,3.72])box(1.85,0,z,gate+.6,.39,.22,dark)
  box(1.85,travel,1.9,w,.63,.31,q.C<0?rust:teal)
  for(let i=0;i<9;i++)box(1.85+w*(i-4)/10,travel,2.09,.1,.58,.08,steel)
  box(1.85,0,.1,gate+1.1,5,.2,pale)
  reading=fmt(v*100)+'% requested';pin(-2.6,0,H+.2,'Tray column',L.H+' m');pin(1.85,0,3.8,'Width margin',L.C+' mm')
  msg='Requested travel '+fmt(v*100)+'%. The frame enlarges the width check. '+q.w+' mm must pass through '+q.b+' mm. '+(q.C<0?(v>=.375?'The module stops at the opening.':'The module will stop at the opening.'):'The module clears in width. Check the full turning route too.')+' The packed option needs '+L.K+' m.'
  break}
 case 14:{
  const len=q.L/180,r=q.d/345,a=tau*q.N*v,h=3.15-len
  tank(0,0,1.95,2.86,0,alt)
  box(0,0,3.06,4.42,.45,.19,dark)
  Z(0,0,3.13,.465,.39,gold);Z(0,0,h-.17,r,3.88-h,steel)
  Z(0,0,3.67,.58,1.17,teal)
  for(let i=0;i<10;i++)Z(0,0,3.75+i*.1,.64,.041,teal)
  Z(0,0,4.83,.5,.16,ink)
  for(let i=0;i<4;i++){
   let t=a+i*PI/2
   box(.79*cos(t),.79*sin(t),h,1.29,.28,.42,i===0?gold:blue,t)
  }
  Z(0,0,h-.31,.3,.62,dark);arrow(-1.74,0,h,0,q.F/600,rust,.086)
  // Each completed turn fills one segment of the counter beside the drive.
  for(let j=0;j<3;j++){
   Z(-1.0+j*.27,.81,3.22,.099,.58,ink)
   Z(-1.0+j*.27,.81,3.8,.113,.07+max(0,min(1,q.N*v-j))*.4,gold)
  }
  box(-.73,.81,3.17,.98,.31,.14,dark);box(-.73,.43,3.13,.14,.86,.09,dark)
  reading=v.toFixed(2)+' s';pin(0,0,3.57,'Shaft torque',L.T+' N·m')
  pin(1.34*cos(a),1.34*sin(a),h,'Revolutions',fmt(q.N*v))
  msg='Each amber indicator records one turn. At '+q.N+' revolutions per second the drive delivers '+fmt(q.P/1000)+' kW. The '+q.F+' N side load acts '+q.L+' mm below the bearing and produces '+fmt(q.M/1000)+' N·m of bending moment.'
  break}
 case 15:{
  const z=4*v-2,Zpump=2.42,head=Zpump+z,flow=sqrt((q.H-12+z)/(q.k+q.b)),A=q.P+z-q.a*flow**2,R=2+.4*flow**2
  tank(2.15,0,1.38,4.72,head-.12,alt)
  pump(-1.88,0,Zpump,1.24)
  box(-1.88,0,.77,4.32,1.77,1.54,steel)
  X(.1,0,Zpump,.145,.47,teal);Z(.49,0,.276,.143,Zpump-.23,teal);X(.49,0,.32,.148,1.75,teal)
  Z(-.86,0,3.51,.136,.94,teal);X(-2.22,0,4.42,.134,1.44,teal,.09)
  for(let x=-3.4;x<3.5;x+=.29)X(x,1.42,Zpump,.018,.17,blue)
  arrow(.36,0,Zpump,0,-.32,gold,.083)
  reading=fmt(z)+' m';pin(2.15,0,head,'Surface above pump',fmt(z)+' m')
  pin(-.88,.38,Zpump,'Suction margin',fmt(A-R)+' m')
  msg='At '+fmt(flow)+' m³/h, available suction head is '+fmt(A)+' m and required head is '+fmt(R)+' m. '+(A<R?'The operating point misses the requirement.':'The calculated head covers the requirement.')+' The dashed line marks the pump axis.'
  break}
 case 16:{
  const t=q.T*v,dx=q.X*v,free=q.u*v,end=1.26+.248*(alt?free:dx),left=1.26-q.L/1560
  box((left+5)/2,0,.071,5-left+.8,1.91,.142,steel)
  box(left,0,1.1,.42,1.7,2.16,ink);X(left,0,1.41,.411,end-left,teal,.286)
  for(let x of [left+.2,end-.14]){X(x,0,1.41,.61,.14,dark,.284);for(let i=0;i<8;i++)X(x-.02,.51*cos(i*tau/8),1.41+.51*sin(i*tau/8),.06,.2,gold,0,false,6)}
  if(!alt){
   box(end+.09,0,1.41,.18,1.43,1.47,dark);box(5,0,1.14,.22,1.7,2.16,ink)
   const steps=fast?84:192
   function helix(i){
    const a=tau*6*i/steps
    return Array.from({length:10},(_,j)=>{
     const t=tau*j/10,r=.41+.076*cos(t)
     return [end+.18+(4.89-end-.18)*i/steps+.076*sin(t),r*cos(a),1.41+r*sin(a)]
    })
   }
   for(let i=0;i<steps;i++)side(helix(i),helix(i+1),gold)
  }
  for(let x of [1.26,1.26+free*.248])box(x,.91,.68,.034,.072,1.15,x===1.26?ink:rust)
  reading=fmt(t)+' K';pin(end,0,2,alt?'Free movement':'Restrained movement',fmt(alt?free:dx)+' mm')
  pin(5,0,1.65,'Support load',fmt(alt?0:q.F*v/1000)+' kN')
  msg='The cold end starts at the dark mark. The orange mark shows free growth of '+fmt(free)+' mm. '+(alt?'Removing the restraint releases the load.':'The pipe takes up the other '+fmt(free-dx)+' mm as elastic shortening.')+' Travel is enlarged for visibility.'
  break}
 case 18:{
  const k=v*2.5,U=k*q.S,low=q.T-U,s=1.55,top=.27+q.T*s-10.75
  // Magnified surface relative to a common cropped datum.
  const base=top-q.T*s,mark=base+q.m*s,y=alt?-1.29:0,d=alt?2.58:5.16
  for(let x of [-1.71,1.71])box(x,y,top/2,3.34,d,top,steel)
  box(0,y,top/2,.12,d,top,ink)
  Y(0,-2.58,top,.148,d,dark);for(let i=0;i<(alt?18:36);i++)Y(0,-2.56+i*.142,top,.159,.039,ink)
  box(0,y+d/2+.011,mark,6.78,.025,.047,gold)
  Z(-1.46,0,top,.52,.08,ink);Z(-1.46,0,top+.08,.49,1.09,teal);Z(-1.46,0,top+1.17,.38,.13,dark)
  for(let j=0;j<5;j++)Z(-1.46,0,top+.68+j*.077,.506,.032,ink)
  box(-1.46,y+d/2+.03,top-U*s/2,.72,.05,max(.01,U*s),low<q.m?red:blue)
  box(-1.46,y+d/2+.06,top-U*s,.95,.07,.035,ink)
  reading='k = '+k.toFixed(2);pin(-1.46,0,top+1.3,'Corrected reading',L.T+' mm')
  pin(-1.46,y+d/2,top-U*s,'Lower endpoint',low.toFixed(2)+' mm')
  msg='The coloured strip represents measurement uncertainty. The lower endpoint lies '+abs(low-q.m).toFixed(2)+' mm '+(low>=q.m?'above':'below')+' the 7.50 mm line. The view enlarges the upper thickness range. Confirm the weld ID against the current map.'
  break}
 case 19:{
  const time=q.n*v,cost=q.I+time*q.A,shift=alt?1.42:0,c=b?teal:gold
  box(0,0,.12,6.5,3.6,.24,ink);box(0,0,.28,6.33,3.4,.08,pale)
  pump(-.55,.69,1.23,1.32)
  for(let x of [-2.71,2.74])for(let y of [-1.47,1.47])Z(x,y,.316,.109,.092,dark,0,false,6)
  let y=-.85-shift
  box(-.3,y,.48+shift,4.97,1.11,.22,c)
  for(let x of [-2,-1.2]){Z(x,y,.58+shift,.264,1.39,steel);Z(x,y,1.89+shift,.31,.16,c)}
  X(-2.3,y,1.56+shift,.077,2.67,dark)
  box(.94,y,1.35+shift,1.43,.88,1.51,c);box(.94,y+.451,1.61+shift,.88,.041,.44,ink)
  for(let j=0;j<3;j++)Y(.64+j*.29,y+.45,1.04+shift,.083,.078,pale)
  X(1.51,.69,1.23,.18,1.3,teal,.12);X(2.66,.69,1.23,.34,.12,gold,.12)
  // Totals accumulate on a fixed 0 to 304 MWh scale shared by both bids.
  const energy=q.P*q.H*time/1000
  box(0,1.81,.23,6.24,.16,.36,ink)
  if(energy)box(-3+3*energy/304,1.82,.44,6*energy/304,.15,.113,sea)
  for(let j=0;j<6;j++)box(-3+1.2*j,1.91,.28,.047,.054,.24,pale)
  reading=time.toFixed(2)+' y';pin(.93,y,2.18+shift,'Excluded supply',money(q.X))
  pin(-1.6,.68,1.88,'Completed cost to date',money(cost))
  msg='The teal bar shows '+fmt(energy)+' MWh on a common 304 MWh scale (North over five years). '+(b?'West':'North')+' draws '+q.P+' kW for the whole skid. Add '+money(q.A)+' per year to '+money(q.I)+' completed purchase cost. The coloured auxiliary rack illustrates scope differences only. Confirm item coverage from the bid.'
  break}
 }
 return {faces,pins,bounds,reading,msg,floor}
}

function draw(fast=false){
 const scale=fast?1:2
 if(cv.width!==720*scale){cv.width=720*scale;cv.height=440*scale}

 let a=+$('orbit').value*pi/180,e=+$('pitch').value*pi/180,v=+$('pull').value/100,b=which==='b',sz=(n===8?97:43)*+$('mag').value/100
 let co=Math.cos(a),si=Math.sin(a),se=Math.sin(e),ce=Math.cos(e),faces=[]
 // Include the far barrier and feet in fit at high elevations and end views.
 const span=n===8?3.35:n===13?5.4:6.9
 const breadth=n===8?1.15:n===13?1.3:3.9
 const extent=Math.abs(si)*span+Math.abs(co)*breadth
 sz=Math.min(sz,180/(se*extent+ce*1.8)*+$('mag').value/100,321/(Math.abs(co)*span+Math.abs(si)*breadth)*+$('mag').value/100)
 $('orbit').setAttribute('aria-valuetext',$('orbit').value+' degrees')
 $('pitch').setAttribute('aria-valuetext',$('pitch').value+' degrees')
 $('mag').setAttribute('aria-valuetext',$('mag').value+' percent')
 $('bearing').textContent=$('orbit').value+'°'
 $('viewangle').textContent=$('pitch').value+'°'
 $('plan').setAttribute('aria-pressed',String(+$('pitch').value===90))
 $('plan').textContent=+$('pitch').value===90?'Return to 3D':'Plan'
 $('model3').setAttribute('aria-label','Drag to rotate. Azimuth '+$('orbit').value+'°, elevation '+$('pitch').value+'°.')

 const pr=([x,y,z])=>{let h=x*si+y*co;return [360+sz*(x*co-y*si),222+sz*(h*se-z*ce),h*ce+z*se]}
 function face(pts,color,shade=1){
  let points=pts.map(pr)
  faces.push([points.reduce((r,q)=>r+q[2],0)/points.length,points,color,shade])
 }
 function cube(x,y,z,X,Y,Z,c){
  const p=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([r,s])=>[x+X*r/2,y+Y*s/2,z-Z/2]),t=p.map(([i,j,k])=>[i,j,k+Z])
  face(t,c,1.16);face(p,c,.65)
  p.forEach((q,i)=>face([q,p[(i+1)%4],t[(i+1)%4],t[i]],c,[.78,1,.88,.72][i]))
 }
 function cyl(x,y,z,r,len,col,vertical=false,open=false,hole=0){
  function pt(t,f,r0=r){return vertical?[x+r0*Math.cos(t),y+r0*Math.sin(t),z+f*len]:[x+f*len,y+r0*Math.cos(t),z+r0*Math.sin(t)]}
  const sides=fast?16:40;for(let i=0;i<sides;i++){
   let t=i*2*pi/sides,u=t+2*pi/sides,mid=(t+u)/2
   if(open&&cut&&(vertical?Math.sin(mid+a)>0:Math.cos(mid)*co*ce+Math.sin(mid)*se>1e-8))continue
   face([pt(t,0),pt(u,0),pt(u,1),pt(t,1)],col,.88+.24*Math.cos(t-1))
   for(let k of [0,1])face([pt(t,k),pt(u,k),pt(u,k,hole),pt(t,k,hole)],col,k?1:.82)
   if(hole)face([pt(t,0,hole),pt(u,0,hole),pt(u,1,hole),pt(t,1,hole)],col,.61)
  }
 }
 let steel=[143,172,190],dark=[56,79,104],warm=[211,116,45],teal=[18,144,139],muted=[207,220,225]
 let tags=[],msg=''
 function segment(p,q,color='#a3b5be',w=1){
  let [x,y]=pr(p),[r,s]=pr(q);ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(r,s);ctx.lineWidth=w;ctx.strokeStyle=color;ctx.stroke()
 }
 ctx.setTransform(scale,0,0,scale,0,0);ctx.fillStyle='#f6fafb';ctx.fillRect(0,0,720,440)
 let base=n===8?-1.7:-1.32
 for(let x=-9;x<=9;x++)segment([x,-5,base],[x,5,base],'#dae5e9')
 for(let y=-5;y<=5;y++)segment([-9,y,base],[9,y,base],'#dae5e9')
 // Quantities remain in the lesson units. Camera coordinates use a fixed
 // orthographic projection so rotating does not introduce perspective error.
 let marks=[]
 if(modern){
  const scene=study(n,records[which],b,v,cut,fast)
  const project=([x,y,z])=>{let h=x*si+y*co;return [x*co-y*si,h*se-z*ce,h*ce+z*se]}
  let minx=Infinity,maxx=-Infinity,miny=Infinity,maxy=-Infinity
  function range(p){
   let t=project(p)
   minx=Math.min(minx,t[0]);maxx=Math.max(maxx,t[0]);miny=Math.min(miny,t[1]);maxy=Math.max(maxy,t[1])
   return t
  }
  for(let pt of scene.bounds)range(pt)
  for(let [poly,col,coef] of scene.faces){
   const t=poly.map(range)
   let [p,q,r]=t
   let i=q[0]-p[0],j=q[1]-p[1],k=q[2]-p[2],u=r[0]-p[0],w=r[1]-p[1],h=r[2]-p[2]
   let nx=j*h-k*w,ny=k*u-i*h,nz=i*w-j*u
   let len=Math.hypot(nx,ny,nz)
   if(len<1e-9||Math.abs(nz)<1e-9)continue
   if(nz<0)len=-len
   nx/=len;ny/=len;nz/=len
   let light=Math.max(0,-nx*.41-ny*.76+nz*.5)
   let shine=Math.pow(Math.max(0,-nx*.28-ny*.48+nz*.829),24)
   let shade=coef*(.63+.5*light+.05*nz)
   faces.push([0,t,col.map(c=>c*shade+shine*39),1])
  }
  let fit=Math.min(599/(maxx-minx),342/(maxy-miny)),zoom=fit*+$('mag').value/100
  const screen=p=>[360+(p[0]-(minx+maxx)/2)*zoom,217+(p[1]-(miny+maxy)/2)*zoom,p[2]*zoom]
  for(let f of faces)f[1]=f[1].map(screen)
  let g=ctx.createLinearGradient(0,0,0,440);g.addColorStop(0,'#f7fafc');g.addColorStop(1,'#e7eff4')
  ctx.fillStyle=g;ctx.fillRect(0,0,720,440)
  let ortho=pt=>screen(project(pt))
  let grid=28/fit
  ctx.beginPath()
  for(let i=-48;i<=48;i++)for(let j of [0,1]){
   let line=t=>ortho([j?i*grid:t,j?t:i*grid,0])
   ctx.moveTo(...line(-48*grid).slice(0,2));ctx.lineTo(...line(48*grid).slice(0,2))
  }
  ctx.strokeStyle='rgba(114,145,164,.17)';ctx.lineWidth=.8;ctx.stroke()
  let center=ortho([0,0,0]);ctx.save();ctx.translate(center[0],center[1]);ctx.scale(zoom*(maxx-minx)*.59,Math.max(9,zoom*(maxx-minx)*.14))
  let shadow=ctx.createRadialGradient(0,0,0,0,0,1)
  shadow.addColorStop(0,'#09273840');shadow.addColorStop(1,'#09273800');ctx.fillStyle=shadow;ctx.fillRect(-1,-1,2,2);ctx.restore()
  marks=scene.pins.map(m=>ortho(m.p))
  const html=scene.pins.map((m,i)=>'<div><b>'+(i+1)+'</b><span>'+m.label+'</span><strong>'+m.value+'</strong></div>').join('')
  if($('pins3').innerHTML!==html)$('pins3').innerHTML=html
  $('reading3').textContent=scene.reading
  $('pull').setAttribute('aria-valuetext',scene.reading)
  msg=scene.msg
 }else if(n===8){
  let l=.1+.01*Math.round(v*90),x=l*2.6
  $('pull').setAttribute('aria-valuetext',l.toFixed(2)+' m')
  cyl(-1,0,-1.65,1,3.25,steel,true,true,.91)
  for(let zz of [-1.62,1.47])cyl(-1,0,zz,1.05,.1,dark,true,true,.91)
  cyl(-.04,0,.26,.3,.12,dark,false,false,.18)
  cyl(0,0,.26,.24,x,teal,false,false,.18)
  cyl(x-.12,0,.26,.43,.12,steel,false,false,.18)
  for(let i=0;i<8;i++)cyl(x-.14,.34*Math.cos(i*pi/4),.26+.34*Math.sin(i*pi/4),.037,.18,dark)
  tags=[[[-1,0,1.6],'Shell'],[[0,0,0],'S'],[[x,0,.26],'F']]
  msg='Horizontal offset '+l.toFixed(2)+' m. At vertical force −4 kN, horizontal force 2 kN and vertical offset 0.10 m, the shell moment is '+(.5-4*l-.2).toFixed(2)+' kN·m. The flange couple is +0.5 kN·m.'
 }else{
  let L=n===17?5:b?5:4,avail=n===17&&b?6.5:5,handling=n===13&&!b?.6:.8,travel=v*L
  $('pull').setAttribute('aria-valuetext',travel.toFixed(2)+' m')
  cyl(-L,0,0,.84,L,steel,false,true,.75)
  for(let k of [-L,-.14])cyl(k,0,0,.94,.14,dark,false,true,.74)
  for(let x of [-L+.6,-.6]){
   cube(x,0,-1.02,.19,1.36,.44,steel);cube(x,0,-1.27,.6,1.7,.10,dark)
   for(let sign of [-1,1]){
    cube(x,.68*sign,-.68,.19,.12,.39,steel)
    for(let dx of [-.19,.19])cyl(x+dx,.7*sign,-1.22,.055,.07,teal,true)
   }
   cyl(x,0,.79,.17,.34,teal,true,false,.10)
   cyl(x,0,1.1,.24,.08,dark,true,false,.10)
  }
  for(let k=0;k<2;k++)for(let i=0;i<(k?12:6);i++){
   let t=i*2*pi/(k?12:6);cyl(-L+travel,(.26+.28*k)*Math.cos(t),(.26+.28*k)*Math.sin(t),.065,L,warm,false,false,.034)
  }
  for(let f of [.01,.27,.53,.78,.98])cyl(-L+travel+f*L,0,0,.68,.06,teal)
  const gap=avail-travel-handling,guard=gap< -1e-10?[202,48,43]:[19,117,95]
  for(let y of [-.86,.86])cube(travel+handling/2,y,-.76,handling,.055,.055,guard)
  cube(travel+handling,0,-.76,.055,1.77,.055,guard)
  cube(travel,0,-.76,.055,1.77,.055,guard)
  for(let i=0;i<12;i++){
   const ang=i*pi/6
   cyl(-.015,.855*Math.cos(ang),.855*Math.sin(ang),.044,.042,steel)
  }
  cube(avail+.09,0,.19,.18,2.5,3.02,[171,83,62])
  if(n===17){
   cyl(-2.7,-3,-1.32,.84,2.4,teal,true,true,.77)
   cyl(-2.7,-3,1.06,.87,.08,steel,true,true)
   cyl(-2.7,-3,-1.30,.075,2.4,dark,true)
   for(let dy of [-.5,.05])cube(-2.7,-3,dy,1.1,.15,.14,steel)
   cyl(-2.7,-3,1.1,.35,.62,dark,true)
   cube(0,-3,-.92,2,1,.73,steel)
   cyl(-.66,-3,-.33,.42,1.05,teal)
   cyl(.38,-3,-.33,.10,.32,dark)
   cyl(.54,-3,-.33,.53,.32,steel)
   cyl(.85,-3,-.33,.19,.4,teal,false,false,.12)
   cyl(.69,-3,.13,.12,.37,dark,true,false,.07)
   cyl(.69,-3,.47,.18,.065,steel,true,false,.07)
   for(let j=0;j<5;j++)cyl(-.53+.17*j,-3,-.33,.45,.044,dark,false,false,.41)
   cube(1.8,2.45,-1.29,10,1,.06,[231,194,121])
   tags.push([[-2.7,-3,1.7],'MX-101'],[[0,-3,0],'P-101'])
  }
  tags.push([[-L+.3,0,.9],'E-101'],[[avail,0,1.7],'Barrier'])
  msg=(gap< -1e-10?'Handling envelope overlaps the barrier. ':Math.abs(gap)<1e-10?'Handling envelope touches the barrier. ':'Handling envelope clear at this position. ')+'Bundle travel '+travel.toFixed(2)+' m of '+L+' m. Remaining space including handling allowance '+twoPlaces(avail-travel-handling)+' m. Full withdrawal margin '+twoPlaces(avail-L-handling)+' m.'+(n===17?' Lift margin '+(b?'+0.60':'−0.10')+' m.':'')
 }
 // Depth at each sample keeps tubes inside the shell at oblique angles.
 const width=cv.width,height=cv.height
 const image=ctx.getImageData(0,0,width,height),pixels=image.data
 if(!depth||depth.length!==width*height)depth=new Float32Array(width*height);depth.fill(-Infinity)
 function tri(a,b,c,r,g,blue){
  const x=scale*a[0],y=scale*a[1],ux=scale*b[0]-x,uy=scale*b[1]-y,vx=scale*c[0]-x,vy=scale*c[1]-y
  const det=ux*vy-uy*vx
  if(Math.abs(det)<1e-8)return
  const x0=Math.max(0,Math.floor(x+Math.min(0,ux,vx))),x1=Math.min(width,Math.ceil(x+Math.max(0,ux,vx)))
  const y0=Math.max(0,Math.floor(y+Math.min(0,uy,vy))),y1=Math.min(height,Math.ceil(y+Math.max(0,uy,vy)))
  const du=vy/det,dv=-uy/det
  for(let j=y0;j<y1;j++){
   let dy=j+.5-y,u=(x0+.5-x)*du-vx*dy/det,v=(x0+.5-x)*dv+ux*dy/det
   for(let i=x0,m=width*j+x0;i<x1;i++,m++,u+=du,v+=dv){
    if(u< -1e-7||v< -1e-7||u+v>1.0000001)continue
    let z=a[2]+u*(b[2]-a[2])+v*(c[2]-a[2])
    if(z<=depth[m])continue
    depth[m]=z
    const j4=m*4
    pixels[j4]=r;pixels[j4+1]=g;pixels[j4+2]=blue;pixels[j4+3]=255
   }
  }
 }
 for(let [,p,c,s] of faces){
  for(let i=2;i<p.length;i++)tri(p[0],p[i-1],p[i],c[0]*s,c[1]*s,c[2]*s)
 }
 ctx.putImageData(image,0,0)
 if(n===8){
  let x=(.1+.01*Math.round(v*90))*2.6
  for(let [end,col] of [[[x,0,-.89],'#bc4f14'],[[x+.58,0,.26],'#2547ad']]){
   let q=[x,0,.26],p=pr(end),o=pr(q);segment(q,end,col,4)
   if(Math.hypot(o[0]-p[0],o[1]-p[1])>8){ctx.save();ctx.translate(...p.slice(0,2));ctx.rotate(Math.atan2(p[1]-o[1],p[0]-o[0]));ctx.fillStyle=col;ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(-14,-7);ctx.lineTo(-14,7);ctx.fill();ctx.restore()}
  }
 }
 const small=cv.clientWidth<510
 ctx.font='bold '+(small?21:16)+'px Arial';ctx.textAlign='center'
 // Pin positions are recomputed in screen space to keep callouts legible.
 if(modern){
  let used=[],r=small?24:15
  ctx.font='bold '+(small?28:18)+'px Arial';ctx.textBaseline='middle'
  marks.forEach(([x,y],i)=>{
   let clamp=(p,u)=>Math.max(r+6,Math.min(u-r-6,p))
   let a=clamp(x+(x>360?1:-1)*2.4*r,720),b=clamp(y+(y>245?1:-1)*2.2*r,440)
   if(used.some(t=>Math.hypot(t[0]-a,t[1]-b)<2.4*r))a=clamp(a+(a<360?1:-1)*4*r,720)
   used.push([a,b]);ctx.beginPath();ctx.moveTo(a,b);ctx.lineTo(x,y)
   for(let [c,w] of [['white',4],['#19364a',1.65]]){ctx.lineWidth=w;ctx.strokeStyle=c;ctx.stroke()}
   for(let [X,Y,R] of [[x,y,r*.22],[a,b,r]]){
    ctx.beginPath();ctx.arc(X,Y,R,0,Math.PI*2)
    ctx.fillStyle=i?'#006e71':'#2248b5';ctx.fill();ctx.strokeStyle='white';ctx.lineWidth=2;ctx.stroke()
   }
   ctx.fillStyle='white';ctx.fillText(String(i+1),a,b+1)
  })
  ctx.textBaseline='alphabetic'
 }else $('reading3').textContent=$('pull').getAttribute('aria-valuetext')
 $('magnification').textContent=$('mag').value+'%'
 let placed=[]
 for(let [pos,s] of tags){
  let [x,y]=pr(pos);let u=Math.max(56,Math.min(664,x)),w=Math.max(22,Math.min(420,y-30))
  while(placed.some(([i,j])=>Math.abs(i-u)<110&&Math.abs(j-w)<32))w+=33
  if(w>425)continue
  placed.push([u,w]);ctx.strokeStyle='#294c63';ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(u,w);ctx.stroke()
  ctx.fillStyle='#19364a';let dx=ctx.measureText(s).width/2+7;ctx.fillRect(u-dx,w-14,2*dx,28);ctx.fillStyle='white';ctx.fillText(s,u,w+5)
 }
 if($('rigreport').textContent!==msg)$('rigreport').textContent=msg;$('section3').setAttribute('aria-pressed',String(cut))
}
function preset(j){which=j;$('pull').value=({1:60,2:100,3:100,4:60,5:100,6:100,7:100,8:j==='a'?22:56,9:j==='a'?80:280/3,10:j==='a'?40:65,11:100,12:39,13:65,14:37,15:j==='a'?100:25,16:100,17:65,18:80,19:100,20:60})[n];root.querySelectorAll('[data-rig]').forEach(el=>el.setAttribute('aria-pressed',String(j===el.dataset.rig)));draw()}
root.querySelectorAll('[data-rig]').forEach(el=>el.onclick=()=>preset(el.dataset.rig))
let next=0,finish=0
function refresh(){
 cancelAnimationFrame(next);clearTimeout(finish)
 next=requestAnimationFrame(()=>draw(true))
 finish=setTimeout(()=>draw(),135)
}
function renderNow(){cancelAnimationFrame(next);clearTimeout(finish);draw()}
for(const el of root.querySelectorAll('input')){
 el.oninput=()=>{if(el.id==='pitch'&&el.value!=='90')planFrom=null;refresh()}
 el.onchange=renderNow
}
$('plan').onclick=()=>{
 if($('pitch').value==='90'){
  $('pitch').value=planFrom?.pitch??23
  $('orbit').value=planFrom?.angle??$('orbit').value
  planFrom=null
 }else{
  planFrom={pitch:$('pitch').value,angle:$('orbit').value}
  $('pitch').value=90;$('orbit').value=0
 }
 renderNow()
}
$('section3').onclick=()=>{cut=!cut;renderNow()}
$('reset3').onclick=()=>{cut=false;planFrom=null;$('orbit').value=-28;$('pitch').value=23;$('mag').value=100;renderNow()}
function rotate(angle){$('orbit').value=(((Math.round(angle)+180)%360+360)%360)-180;refresh()}
let origin=null
cv.onpointerdown=e=>{
 if(origin||e.button!==0)return
 cv.setPointerCapture(e.pointerId);origin={x:e.clientX,angle:+$('orbit').value,id:e.pointerId}
 cv.style.cursor='grabbing'
}
cv.onpointermove=e=>{if(origin&&e.pointerId===origin.id)rotate(origin.angle+(e.clientX-origin.x)*360/Math.max(1,cv.clientWidth))}
function release(e){if(!origin||origin.id!==e.pointerId)return;origin=null;cv.style.cursor='grab';renderNow()}
cv.onpointerup=cv.onpointercancel=cv.onlostpointercapture=release
cv.onkeydown=e=>{
 if(['+','=','-','_'].includes(e.key)){e.preventDefault();$('mag').value=+$('mag').value+('-_'.includes(e.key)?-10:10);renderNow()}
 if(e.key==='ArrowUp'||e.key==='ArrowDown'){e.preventDefault();$('pitch').value=+$('pitch').value+(e.key==='ArrowUp'?5:-5);planFrom=null;renderNow()}

 if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();rotate(+$('orbit').value+(e.key==='ArrowRight'?10:-10))}
}
$('left3').onclick=()=>rotate(+$('orbit').value-15)
$('right3').onclick=()=>rotate(+$('orbit').value+15)
$('fit3').onclick=()=>{$('mag').value=100;renderNow()}
const bigger=$('expand3')

host.onclose=()=>{bigger.textContent='Full view';root.querySelector('.rigslot').appendChild($('rigstage'));renderNow();bigger.focus()}
bigger.onclick=()=>{
 if(host.open){host.close();return}
 host.appendChild($('rigstage'));host.showModal();bigger.textContent='Close full view';renderNow()
}
window.addEventListener('resize',refresh)
preset('a')
})();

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
 motion.textContent=state?'Play animation':'Pause animation'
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
for(const el of fig.querySelectorAll('.afpan')){
 el.onclick=toggle
 el.onkeydown=e=>{if(!e.repeat&&(e.key==="Enter"||e.key===" ")){e.preventDefault();toggle()}}
}
})();
