const {sqrt,abs,exp,log,floor,PI:pi}=Math;const CALCULATIONS=[[(a,b,c,d,e)=>a**2*b,(a,b,c,d,e)=>a/(b*c),(a,b,c,d,e)=>floor((a-b)*60/c)],[(a,b,c,d,e)=>a-b-c,(a,b,c,d,e)=>a-b-c,(a,b,c,d,e)=>100*(a-b)/a],[(a,b,c,d,e)=>(a-b)/c,(a,b,c,d,e)=>(a-b)/c,(a,b,c,d,e)=>abs(a-b)/2],[(a,b,c,d,e)=>a*sqrt(2*(1-b)),(a,b,c,d,e)=>a*sqrt(b**2+(d/c)**2),(a,b,c,d,e)=>sqrt(a**2/b+c**2)],[(a,b,c,d,e)=>abs(a-floor(a/b+0.5)*b),(a,b,c,d,e)=>1/sqrt(1+(2*pi*a*b)**2),(a,b,c,d,e)=>(a-1)/(2*b)],[(a,b,c,d,e)=>a/sqrt(b),(a,b,c,d,e)=>a-b*c,(a,b,c,d,e)=>(a-b)/sqrt(c**2+d**2)],[(a,b,c,d,e)=>a/b,(a,b,c,d,e)=>a-b-c*d,(a,b,c,d,e)=>(a/c**2+b/d**2)/(1/c**2+1/d**2)],[(a,b,c,d,e)=>a-b,(a,b,c,d,e)=>(a+b-c-d)/2,(a,b,c,d,e)=>(a-b)/c],[(a,b,c,d,e)=>4*a/60000/(pi*(b/1000)**2),(a,b,c,d,e)=>2*a*b/(c*d*e**2),(a,b,c,d,e)=>sqrt((5*a)**2+(2*b)**2+c**2)],[(a,b,c,d,e)=>60000*a/(b*c),(a,b,c,d,e)=>a/b,(a,b,c,d,e)=>50*a/b],[(a,b,c,d,e)=>c*9.81*a*b/60000,(a,b,c,d,e)=>100*a/b,(a,b,c,d,e)=>a*(c/b)**2],[(a,b,c,d,e)=>(a-b)*(1-c)*9.81*d,(a,b,c,d,e)=>2*c/(a+sqrt(a**2+4*b*c)),(a,b,c,d,e)=>a*(1-b)/(1-c)],[(a,b,c,d,e)=>a/b,(a,b,c,d,e)=>a*b/1000/c,(a,b,c,d,e)=>(a-b)/1000/(c-d)],[(a,b,c,d,e)=>a/(b-c),(a,b,c,d,e)=>a*b/1000/c,(a,b,c,d,e)=>log(a/b)/log(c/d)],[(a,b,c,d,e)=>d>0&&e>0&&c>0?4180*a*b/(c*(d===e?d:(d-e)/Math.log1p((d-e)/e))):NaN,(a,b,c,d,e)=>abs(a-b)/sqrt(c**2+d**2),(a,b,c,d,e)=>4.18*a*b-2*c-d],[(a,b,c,d,e)=>a*b/1000/c,(a,b,c,d,e)=>1000*a*b/c,(a,b,c,d,e)=>a/log(b/c)],[(a,b,c,d,e)=>a*b*0.001/c,(a,b,c,d,e)=>-a*b*log(e)/(12*c*d),(a,b,c,d,e)=>100*a/b],[(a,b,c,d,e)=>log(a/b)/c,(a,b,c,d,e)=>-log(b)/a,(a,b,c,d,e)=>log(a/b)/log(c)],[(a,b,c,d,e)=>a*b/(1+(b-1)*a),(a,b,c,d,e)=>100*(a-b)/(c-b),(a,b,c,d,e)=>a*(b-c)/(d-c)],[(a,b,c,d,e)=>log(a/b)/c,(a,b,c,d,e)=>(1/b-1/a)/c,(a,b,c,d,e)=>0.008314*log(a/b)/(1/d-1/c)],[(a,b,c,d,e)=>a/b,(a,b,c,d,e)=>a**2/b,(a,b,c,d,e)=>(a-b)/(a-c)],[(a,b,c,d,e)=>a/b,(a,b,c,d,e)=>a-b,(a,b,c,d,e)=>a*b*(1-exp(-c/d))],[(a,b,c,d,e)=>a-b-c,(a,b,c,d,e)=>a/sqrt(b**2+c**2+d**2),(a,b,c,d,e)=>-a*b/(b+c+d)],[(a,b,c,d,e)=>a/2400*sqrt(18/(100+350*b)),(a,b,c,d,e)=>4.18*a*b*c/(b+4.18*a),(a,b,c,d,e)=>a-2*b-c]];
const $=id=>document.getElementById(id),n=L.n,code=L.course,folder='../downloads/'+code,link='../'+code.toLowerCase()+'.html',values=L.cs.map(c=>c[4]), view=$('page'),tabs=[...document.querySelectorAll('.tabs a')],num=x=>typeof x==='number'?Number(x.toPrecision(5)).toString():'—',E=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const unsaved=new Map()
const noteWarning=()=>Array.from(unsaved.keys()).some(k=>k.startsWith(storeKey+'report'))?'Some notes are in memory only. Download the report before leaving.':''
const get=(key,fallback)=>{if(unsaved.has(key))return unsaved.get(key);try{return JSON.parse(localStorage.getItem('lab:v1:'+key))??fallback}catch{return fallback}},save=(key,v)=>{try{localStorage.setItem('lab:v1:'+key,JSON.stringify(v));unsaved.delete(key)}catch{unsaved.set(key,v);if(!key.includes('report')&&typeof daq!=='undefined')daq.fail()}finally{if(key.includes('report')&&$('noteError'))$('noteError').textContent=noteWarning()}},details=(h,b)=>`<details><summary>${E(h)}</summary>${b}</details>`,table=(heads,rows)=>`<div class="scroll"><table><thead><tr>${heads.map(a=>'<th>'+E(a)+'</th>').join('')}</tr></thead><tbody>${rows.map(row=>'<tr>'+row.map(x=>'<td>'+E(x)+'</td>').join('')+'</tr>').join('')}</tbody></table></div>`
function plot(title,xname,points,compare=true){
if(!points.length)return '<div class="plot">'+E(title)+' · Record a reading to begin.</div>'
let xs=points.map(p=>p[0]),ys=points.flatMap(p=>p.slice(1,compare?3:2)),xmin=Math.min(...xs),xmax=Math.max(...xs),min=Math.min(...ys),max=Math.max(...ys),pad=(max-min)*.12||Math.abs(max)*.06||.1
min-=pad;max+=pad;if(xmax===xmin)xmax=xmin+1
let X=x=>68+345*(x-xmin)/(xmax-xmin),Y=y=>147-127*(y-min)/(max-min),t=(x,y,s,a='middle')=>`<text x="${x}" y="${y}" fill="#46576c" font-size="14" text-anchor="${a}">${E(s)}</text>`,svg=''
for(let i=0;i<=2;i++){let y=min+i*(max-min)/2,x=xmin+i*(xmax-xmin)/2;svg+=`<path d="M68 ${Y(y)}H413" stroke="#dce3f0"/>`+t(62,Y(y)+5,+y.toPrecision(3),'end')+t(X(x),167,+x.toPrecision(4))}
for(let j of compare?[2,1]:[1]){let c=j===2?'#d25a19':'#2342c8';svg+=`<polyline points="${points.map(p=>X(p[0])+','+Y(p[j])).join(' ')}" fill="none" stroke="${c}" stroke-width="2.5" stroke-dasharray="${j===2?'6 4':'none'}"/>`+points.map(p=>`<circle cx="${X(p[0])}" cy="${Y(p[j])}" r="${j===1?3.2:2}" fill="${c}"/>`).join('')}
return `<div class="plot"><b>${E(title)}</b><svg role="img" aria-label="${E(title)}" viewBox="0 0 440 202">${svg+t(239,193,xname)}</svg></div>`}

// Keep the acquisition clock independent of the model's fixed-condition reader.
// A slider can send many input events between samples. Only split a series if
// its final fixed settings differ when the next observation is actually taken.
const liveTrace = (() => {
 let previous = [], changes = new Map()
 function reset(){ previous=[]; changes.clear(); historyPlots.reset() }
 function tune(input, values, index, before, separate, control){
  if(!changes.has(input))changes.set(input,{values,index,before,separate,control})
  if(values[index]===changes.get(input).before)changes.delete(input)
  // A displayed sample may belong to the old settings. Never save it as new.
  if(!live){
   apply()
   $('message').textContent=n===21?'Press Manual sample for the next reading.':'Press Step for the next reading.'
   paintBench()
   return
  }
  $('keep').disabled=true
  $('message').textContent=changes.size?'Settings apply at the next reading.':'Settings unchanged.'
 }
 function apply(){
  if(!changes.size)return !!row
  const split=Array.from(changes.values()).some(c=>c.separate)
  const advance=!!row&&!changes.has($('d0'))
  historyPlots.mark(previous.length+trace.length,changes)
  const delta=new Map(changes);changes.clear()
  if(split){
   if(n===21)pulseTime(0)
   const next=n<=4?Engine.series(n,knobs,seed,recorder,blind()):Engine.make(n,knobs,seed,blind(),n===21?rigMode:undefined)
   if(trace.length){
    previous.push(...trace)
    runNo++;remember('run',runNo)
   }
   reader=next;trace=[];session=[];mc=null;sequence=[]
  }
  daq.edits(delta)
  row=null
  eventLine(split?'Settings changed. Run '+runNo+' uses the new conditions. Earlier readings are in the trace.':'Control updated for run '+runNo+'.')
  return advance
 }
 // The starting preview is plotted but does not consume a measurement slot.
 function atLimit(){
  const limit=n<=4?1800:600
  const prior=n===21?0:previous.length
  const first=prior?previous[0]:trace[0]
  if(prior+trace.length-(first?.acquisition==='Preview'?1:0)<limit)return false
  $('message').textContent=limit+' samples reached. Export the trace, then choose Reset run to continue. Saved readings remain in Notebook.'
  return true
 }
 return {atLimit,pending:()=>changes.size>0,reset,tune,apply,count:()=>previous.length+trace.length,all:()=>previous.concat(trace),
  label:()=>previous.length?'Sample '+(previous.length+trace.length)+' · Run '+runNo+' · ':''}
})()

// Live plots use the acquisition index, independent of the reader's local clock,
// trial number or sweep variable. Keep analysis scoped to the active series.
const historyPlots=(()=>{
 const channels={
  1:['Pressure drop','kPa','Flow','L/min','flow'],
  2:['PI-102 pressure','kPa','Conservative margin','kPa','margin'],
  3:['Indication','kPa','Transmitter output','mA','current'],
  4:['Thermal duty','kW','Expanded uncertainty','kW','expanded'],
  5:['Pressure','kPa','Trailing average','kPa','average'],
  6:['Fill mass','g','Departure from target','g',r=>r.measured-r.target],
  7:['Outlet temperature','°C','Heater load','kW','load'],
  8:['Yield','%','Mixer speed','rpm','rpm'],
  9:['Tap differential','Pa','Darcy friction factor','1','observed'],
  10:['Indicated flow','L/min','Indication error','L/min','error','indicated','reference','Reference'],
  11:['Pump head','m','Apparent efficiency','%','efficiency','head','system','System'],
  12:['Bed pressure drop','Pa','Gas velocity','m/s','velocity','measured','weight','Bed weight / area'],
  13:['Temperature drop','K','Area resistance','m² K/W','resistance'],
  14:['Wall rise','K','Nusselt number','1','nu'],
  15:['Delivered heat','kW','Core − delivered','kW','gap','measured','qh','Core duty'],
  16:['Probe temperature','°C','Excess ratio','1','excess','measured','solid','Solid'],
  17:['Receiver concentration','mol/m³','Equilibrium deficit','mol/m³','deficit'],
  18:['Dissolved oxygen','mg/L','Oxygen deficit','mg/L','deficit','measured','actual','Liquid'],
  19:['Outlet vapour fraction','1','Vapour change','1',r=>r.measured-r.yin,'measured','ystar','Equilibrium'],
  20:['Concentration','mol/L','Conversion','%','conversion'],
  21:['Tracer density','1/min','Elapsed time','min','minutes'],
  22:['Tank B rise','cm','Tank A rise','cm','level1','measured','pole','Single pole'],
  23:['Recorder balance','kg/h','Standardized residual','1','z','measured','imbalance','Raw balance'],
  24:['Delivered duty','kW','Indicated flow','kg/s','flow','measured','nominal','Clean duty','reference','Timed flow']
 }
 const marks=new Map()
 function mark(index,changes){
  const entries=marks.get(index)||new Map()
  for(const [input,{values,index:j,before,control}] of changes){
   const key=input.id
   const original=entries.get(key)?.before??before
   if(original===values[j])entries.delete(key)
   else entries.set(key,{before:original,after:values[j],control})
  }
  if(entries.size)marks.set(index,entries)
  else marks.delete(index)
 }
 function describe(entries){
  return Array.from(entries.values(),({before,after,control})=>{
   const [name,lo,,step,,unit,options]=control
   const label=x=>options?options[Math.round((x-lo)/step)]??x:x
   return name+' '+label(before)+' → '+label(after)+(unit?' '+unit:'')
  }).join(' · ')
 }
 function fmt(v,d=5){
  if(!Number.isFinite(v))return '—'
  const x=Number(v.toPrecision(d))
  return x!==0&&(Math.abs(x)<0.0001||Math.abs(x)>=1e6)?x.toExponential(2):String(x)
 }
 const value=(r,key)=>typeof key==='function'?key(r):r[key]
 const markup=()=>`<section id="history" aria-label="Live charts">
 <div class="historyBar"><h3>Live history</h3><div class="historyOptions" role="group" aria-label="Chart range">
 <button type="button" aria-pressed="true" data-do="whole">All samples</button><button type="button" aria-pressed="false" data-do="recent">Last 60</button></div></div>
 <div id="historyBody"></div></section>`
 function panel(rows,offset,events,title,unit,field,reference,refName){
  const main=rows.map(r=>value(r,field))
  const ref=reference?rows.map(r=>value(r,reference)):[]
  const both=ref.some(Number.isFinite)
  const data=main.concat(ref).filter(Number.isFinite)
  const label=title+(unit==='1'?'':' ('+unit+')')
  const header=`<div class="trendTitle"><b>${E(label)}</b><strong>${fmt(main.at(-1),6)}</strong></div>`
  if(!data.length)return `<div class="trend">${header}<p class="info">${field==='average'?'Waiting for a complete averaging window.':'No valid values for this channel yet.'}</p></div>`
  const lo=Math.min(...data),hi=Math.max(...data)
  const range=hi-lo,pad=Math.max(range*.12,Math.max(Math.abs(lo),Math.abs(hi))*1e-5,1e-12)
  const padding=range?pad:(Math.abs(hi)*.05||.1)
  const low=lo-padding,high=hi+padding
  const size=rows.length
  const X=i=>+(size===1?236:74+324*i/(size-1)).toFixed(2)
  const Y=y=>+(122-100*(y-low)/(high-low)).toFixed(2)
  let svg=''
  for(const v of [low,low+(high-low)/2,high]){
   const y=Y(v)
   svg+=`<path d="M74 ${y}H398" stroke="#dbe5ef"/><text x="67" y="${y+5}" text-anchor="end">${fmt(v,4)}</text>`
  }
  const ticks=Math.min(size,5)
  for(let i=0;i<ticks;i++){
   const j=ticks===1?0:Math.round(i*(size-1)/(ticks-1))
   svg+=`<text x="${X(j)}" y="143" text-anchor="middle">${j+offset+1}</text>`
  }
  svg+='<text x="236" y="163" text-anchor="middle">Sample number</text>'
  for(const [index,entries] of events){
   const x=X(index-offset)
   svg+=`<g data-change="${index+1}"><title>Sample ${index+1} · ${E(describe(entries))}</title><path d="M${x} 16 V122" stroke="#087975" stroke-dasharray="3 3" stroke-width="1.4"/><path d="M${x-4} 10h8l-4 6Z" fill="#087975"/></g>`
  }
  function series(a,colour,dash){
   let d='',move=true,dots=''
   for(let j=0;j<size;j++){
    if(!Number.isFinite(a[j])){move=true;continue}
    const x=X(j),y=Y(a[j])
    d+=(move?'M':'L')+x+' '+y
    if(move||j===size-1||!Number.isFinite(a[j+1])||size<34){
     const last=j===size-1
     dots+=`<circle cx="${x}" cy="${y}" r="${last?4:2.3}" fill="${colour}" stroke="white" stroke-width="${last?1.4:.5}"><title>Sample ${offset+1+j} · ${fmt(a[j],7)}</title></circle>`
    }
    move=false
   }
   return `<path data-series="${dash?'reference':'reading'}" d="${d}" fill="none" stroke="${colour}" stroke-width="2.4" stroke-linejoin="round"${dash?' stroke-dasharray="6 4"':''}/>${dots}`
  }
  if(both)svg+=series(ref,'#c85612',true)
  svg+=series(main,'#2342c8',false)
  const legend=both?`<span class="refLine">${E(refName)}</span>`:''
  return `<div class="trend">${header}<svg viewBox="0 0 424 171" role="img" aria-label="${E(label)} by sample number, ${offset+1} to ${offset+size}">${svg}</svg><div class="traceKey"><span>${E(title)}</span>${legend}</div></div>`
 }
 let recent=false
 function draw(){
  const out=$('historyBody')
  if(!out)return
  // Do not display withheld observations or the other training temperatures.
  const all=liveTrace.all().filter(r=>n===20?['manual','train'].includes(r.series):n!==22||r.series!=='test')
  const offset=recent?Math.max(0,all.length-60):0,rows=all.slice(offset)
  const buttons=document.querySelectorAll('#history [data-do]')
  for(const b of buttons)b.setAttribute('aria-pressed',String((b.dataset.do==='recent')===recent))
  if(!rows.length){out.innerHTML='<p class="info">Take a reading to start the charts.</p>';return}
  const events=Array.from(marks).filter(([i])=>i>=offset&&i<all.length)
  const [t,u,t2,u2,f2,f='measured',ref='theory',name='Model',ref2,name2]=n===21&&rows[0].input==='Step'?['Concentration','mg/L','Elapsed time','min','minutes']:channels[n]
  let note='Each green marker shows the first sample after a control change.'
  if(events.length){
   const [i,entries]=events.at(-1)
   note='Sample '+(i+1)+' · '+describe(entries)
   if(i>0){
    const a=value(all[i-1],f),b=value(all[i],f)
    if(Number.isFinite(a)&&Number.isFinite(b))note+=' · '+t+' '+fmt(a,6)+' → '+fmt(b,6)+(u==='1'?'':' '+u)
   }
  }
  out.innerHTML=`<div class="trendGrid" data-count="${rows.length}" data-total="${all.length}">${panel(rows,offset,events,t,u,f,ref,name)}${panel(rows,offset,events,t2,u2,f2,ref2,name2)}</div><div class="traceNote">${E(note)}</div>`
 }
 return {channel:channels[n],markup,draw,mark,reset(){marks.clear();recent=false},range(last){recent=last;draw()}}
})()

// A single local snapshot commits readings, flags and control changes together.
// Reader time belongs to the model. elapsed_s is active wall time.
function createDAQ(){
 const key='lab:v1:'+storeKey+'daq',legacy='lab:v1:'+storeKey+'samples'
 const intervals=[.5,1,2,5,10],locked=()=>n===24&&blind()
 let damaged=false,auto=true,interval=1,elapsed=0,startTime=null,clock=null,warning='',snapshot=null,changes=[],selection=[],markedOnly=false,selected=[],preview=false
 const now=()=>new Date().toISOString()
 const seconds=()=>+((elapsed+(startTime===null?0:Math.max(0,Date.now()-startTime)))/1000).toFixed(3)
 const fields=a=>Array.from(new Set(a.flatMap(x=>Object.keys(x))))
 const pack=a=>{const keys=fields(a);return [keys,...a.map(x=>keys.map(k=>x[k]))]}
 const unpack=([keys,...rows])=>rows.map(v=>Object.fromEntries(keys.flatMap((k,i)=>v[i]==null?[]:[[k,v[i]]])))
 const marked=r=>!!r.marked
 const eligible=r=>r.settling!==true&&(n!==1||r.acquisition==='Batch'||!r.acquisition||marked(r))
 const tag=()=>locked()||auto
 const ts=r=>r.utc?r.utc.slice(11,23):'—'
 const fail=()=>{warning='Browser storage is unavailable, full or changed in another tab. New data may be in memory only. Export all data before leaving.'}
 try{
  snapshot=localStorage.getItem(key)??null
  if(snapshot){
   const old=JSON.parse(snapshot)
   for(const [keys,...rows] of [old.rows,old.changes])if(!Array.isArray(keys)||rows.some(r=>!Array.isArray(r)||r.length!==keys.length))throw Error('Incomplete snapshot')
   const saved=unpack(old.rows),log=unpack(old.changes)
   if(saved.some(r=>!Number.isInteger(r.run)||!Number.isFinite(r.measured)||typeof r.mode!=='string'))throw Error('Invalid reading')
   logbook=saved;changes=log
   if(intervals.includes(old.interval))interval=old.interval
  }
 }catch{damaged=true;fail()}
 runNo=logbook.reduce((m,r)=>Math.max(m,+r.run||0),runNo)
 // Never replace the event log from a tab with an outdated acquisition snapshot.
 function appendEvent(text){
  const entry={time:new Date().toISOString(),run:runNo,text}
  try{
   if(damaged||(localStorage.getItem(key)??null)!==snapshot)throw Error('Conflict')
   const saved=readBox('events',[])
   if(!Array.isArray(saved))throw Error('Invalid event log')
   events=saved.concat(entry).slice(-250)
   remember('events',events)
  }catch{
   events=events.concat(entry).slice(-250)
   fail()
  }
 }
 function persist(){
  try{
   if(damaged||(localStorage.getItem(key)??null)!==snapshot)throw Error('Conflict')
   const text=JSON.stringify({rows:pack(logbook),changes:pack(changes),interval})
   localStorage.setItem(key,text);snapshot=text;warning=''
   return true
  }catch{fail();return false}
 }
 function describeChange(control,before,after){
  const [label,min,,step,,unit,opts]=control
  const val=x=>opts?opts[Math.round((x-min)/step)]??x:x
  return {parameter:label,previous:val(before),next:val(after),unit:unit||'',utc:now(),elapsed_s:seconds()}
 }
 function append(list){
  for(const e of list)changes.push({run:runNo,mode:modeId,seed,...e})
  persist()
 }
 function edits(map){
  if(!trace.length){selection=[];markedOnly=false}
  if(!map.size)return
  append(Array.from(map.values(),c=>describeChange(c.control,c.before,c.values[c.index])))
 }
 function stamp(r,source){
  r.utc=now();r.elapsed_s=seconds();r.interval_s=source==='Timed'?interval:'';r.marked=false;r.acquisition=source
 }
 function store(rows){
  for(const r of rows)if(!r.utc)stamp(r,'Batch')
  logbook.push(...rows);persist()
 }
 function acquire(initial=false){
  preview=initial
  if(n<=4)row.trial=trace.length
  if(n===1){
   const matrix=Engine.matrix(knobs,seed)
   row.role=!matrix.length?'invalid':matrix.some(z=>z.role==='check'&&z.flow===row.flow)?'check':'train'
  }
  stamp(row,initial?'Preview':locked()?'Challenge':live?'Timed':'Step')
  if(!initial&&tag()){session.push(row);store([row])}
 }
 function toggle(r){
  if(!r||r.settling)return
  if(n===1&&!r.marked&&r.acquisition!=='Batch'){
   if(r.role==='invalid'){eventLine('Resolve the design limits before marking a trial.');return}
   if(logbook.filter(x=>x.run===r.run&&x.marked).length>=12){eventLine('Twelve trials marked. Unmark a trial or reset the run.');return}
  }
  r.marked=!r.marked
  if(!logbook.includes(r)){
   if(!r.utc)stamp(r,'Manual')
   r.marked=true
   if(r.acquisition==='Preview')r.acquisition='Manual'
   session.push(r);store([r])
  }else persist()
  preview=false
  eventLine((r.marked?'Marked':'Unmarked')+' trial '+r.trial+' in run '+r.run+'.')
 }
 function keep(){
  if(!row||$('keep').disabled)return
  toggle(row);paintBench()
 }
 function halt(){
  if(startTime!==null){elapsed+=Math.max(0,Date.now()-startTime);startTime=null}
  if(clock!==null){clearInterval(clock);clock=null}
 }
 function reset(){halt();elapsed=0;preview=false;selection=[];markedOnly=false;filter=0;flags=false;page=0}
 function clockText(){
  if($('elapsed'))$('elapsed').textContent=seconds().toFixed(1)+' s'
 }
 function begin(){
  startTime=Date.now()
  tick()
  if(live){
   timer=setInterval(tick,interval*1000)
   clock=setInterval(clockText,250)
  }
 }
 function controls(){
  return `<section class="logger" aria-label="Data acquisition">
   <div class="daqHead"><label class="daqAuto"><input type="checkbox" id="autoRecord" checked> Auto-record</label>
   <label>Interval <select id="interval">${intervals.map(t=>`<option value="${t}" ${t===interval?'selected':''}>${t} s</option>`).join('')}</select></label>
   <span id="recState"></span><span>Elapsed <b id="elapsed">0 s</b></span><span id="daqCount"></span></div>
   <div id="daqError" role="alert" hidden></div>
   <div id="daqHint"></div></section>`
 }
 function ledger(){
  return `<div class="daqLedger"><div class="row"><b>Live readings</b>${action('Export all CSV','allData')}</div><div id="latest"></div></div>`
 }
 function render(){
  updatePanel()
  const lock=locked()
  $('autoRecord').checked=tag();$('autoRecord').disabled=lock
  $('interval').disabled=lock;$('interval').value=interval
  $('recState').textContent=lock?'Step only':live?(auto?'● Recording':'Live · manual'):'Paused'
  $('recState').className=live&&auto?'recording':''
  clockText()
  $('daqCount').textContent=logbook.length+(warning?' in memory':' saved')+' · '+logbook.filter(marked).length+' marked'
  $('daqError').hidden=!warning;$('daqError').textContent=warning
  $('keep').hidden=false
  $('keep').disabled=!row||liveTrace.pending()
  $('keep').textContent=row?.marked?'Unmark reading':!tag()&&row&&!logbook.includes(row)?'Record reading':'Mark reading'
  $('daqHint').textContent=lock?'Each Step saves one test. Marking it costs no additional test.':
    (preview&&row?.acquisition==='Preview'?'Preview only. ':'')+(auto?(n===21?'Start and Manual sample save readings in this browser. Mark to flag a result.':'Start and Step save readings in this browser. Mark to flag a result.'):'Record reading saves and flags the displayed sample. Batch actions still save automatically.')+
    (n===1?' Mark up to 12 design trials per run.':'')+' Interval sets playback speed. Model time is separate.'
  const list=liveTrace.all().slice(-5).reverse()
  $('latest').innerHTML=list.length?table(['Run','Trial','UTC','Reading','Unit','Status'],list.map(r=>[r.run,r.trial||'—',ts(r),short(value(r),6),n===21?r.unit||unit:unit,r.marked?'★ Marked':logbook.includes(r)?warning?'Memory':'Saved':r.acquisition==='Preview'?'Preview':r.settling?'Settling':'Unsaved'])):'<p class="info">Waiting for the first sample.</p>'
 }
 function bind(){
  $('autoRecord').onchange=()=>{
   if(locked())return render()
   const old=auto;auto=$('autoRecord').checked
   append([describeChange(['Auto-record',0,1,1,1,'',['Off','On']],+old,+auto)])
   render()
  }
  $('interval').onchange=()=>{
   const t=+$('interval').value
   if(locked()||!intervals.includes(t))return render()
   const old=interval;interval=t
   if(live){clearInterval(timer);timer=setInterval(tick,interval*1000)}
   append([describeChange(['Interval',0,10,.5,1,'s'],old,t)])
   render()
  }
 }
 function clear(){
  if(!confirm('Clear all recorded readings, marks and change history for '+L.id+' in this browser? This cannot be undone. Export first. Report notes stay saved.'))return
  const prior=[logbook,changes];logbook=[];changes=[]
  if(!persist()){[logbook,changes]=prior;setPanel(5);return}
  try{localStorage.removeItem(legacy)}catch{}
  events=[];remember('events',events);selection=[];selected=[];markedOnly=false
  fresh();eventLine('Notebook cleared.');setPanel(5)
 }

 const [name,unit,,,,primary='measured']=historyPlots.channel
 const value=r=>r[primary]
 const runs=()=>[...new Set(logbook.map(r=>r.run))].reverse()
 let filter=0,flags=false,page=0
 // Pin historical pages to the same records while the newest page streams.
 let bookLimit=0,bookSize=0,bookChangeCount=0,lastEvent=null
 function progressText(){
  const status=live?(auto?'Recording':'Live · manual'):'Paused'
  const current=row?' · '+(n===21?'AI-601':name)+' '+short(value(row),6)+' '+(n===21?row.unit||unit:unit):''
  return status+' · Run '+runNo+' · Sample '+liveTrace.count()+current+' · '+logbook.length+(warning?' in memory':' saved')
 }
 function panelStatus(i){
  if(!live)return ''
  return `<div class="logger"><div class="daqHead"><strong id="runProgress">${E(progressText())}</strong><button id="pausePanel" data-do="pausePanel">Pause</button></div>
   <div role="alert" id="panelWarning">${E(warning)}</div>
</div>`
 }
 function updatePanel(){
  if($('runProgress')){
   $('runProgress').textContent=progressText()
   $('pausePanel').hidden=!live
   $('panelWarning').textContent=warning
  }
  if($('analysisResults')?.ownerDocument)syncAnalysis()
  if($('bookRows')?.ownerDocument)syncBook()
  if($('reportCount'))$('reportCount').textContent=logbook.length
 }
 function bookPage(){
  const rows=[]
  let count=0
  for(let i=logbook.length-1;i>=0;i--){
   const r=logbook[i]
   if((filter&&filter!==r.run)||(flags&&!marked(r)))continue
   count++
   if(!page||i<bookLimit)rows.push({r,i})
  }
  page=Math.min(page,Math.max(0,Math.ceil(rows.length/60)-1))
  return {count,list:rows.slice(page*60,page*60+60),older:rows.length>(page+1)*60}
 }
 function bookSummary(){
  return `${logbook.length} ${warning?'observations in memory':'saved observations'} · ${logbook.filter(marked).length} marked · ${runs().length} runs`
 }
 function matches(count){
  return `${count} matching observations · ${page?'page '+(page+1)+' · return to the latest readings with Newer':'newest first'}`
 }
 function bookRow({r,i}){
  return `<tr data-entry="${i}"><td>${r.settling?'Settling':action(r.marked?'Unmark':'Mark','flag'+i)}</td>${[r.run,r.trial,short(value(r),6),...(n===21?[r.unit||'1/min',reactorName(r),r.input||'Pulse',short(r.minutes*60,2),...Array.from({length:6},(_,i)=>short(r[(r.reactor==='PFR'?'PFR'+((i+1)*25):'CSTR'+(i+1))+(r.input==='Step'?'_step':'_pulse')+'_mg_L'],6))]:[]),r.utc||'—',r.elapsed_s??'—',r.acquisition||'Legacy'].map(x=>'<td>'+E(x)+'</td>').join('')}</tr>`
 }
 function bookLogs(){
  bookChangeCount=changes.length;lastEvent=events.at(-1)
  return `  <h3>Control changes</h3>Latest 60 of ${changes.length} applied changes
  ${table(['UTC','Run','Parameter','Previous','New','Unit'],changes.slice(-60).reverse().map(c=>[c.utc,c.run,c.parameter,c.previous,c.next,c.unit]))}
  <h3>Event log</h3>${table(['UTC','Run','Event'],events.slice(-40).reverse().map(e=>[e.time,e.run,e.text]))}`
 }
 function syncBook(){
  if(bookChangeCount!==changes.length||lastEvent!==events.at(-1))$('bookLogs').innerHTML=bookLogs()
  if(bookSize===logbook.length)return
  const {count,list,older}=bookPage()
  const selector=$('bookRun')
  for(const r of logbook.slice(bookSize)){
   if(!Array.from(selector.options).some(o=>+o.value===r.run)){
    const option=document.createElement('option')
    option.value=option.textContent=r.run
    selector.insertBefore(option,selector.options[1]||null)
   }
  }
  bookSize=logbook.length
  $('bookSummary').textContent=bookSummary()
  $('bookMatches').textContent=matches(count)
  $('bookOlder').hidden=!older
  const body=$('bookRows')
  // Preserve the actual buttons for retained readings, including keyboard focus.
  if(!list.length||body.firstElementChild?.dataset.entry===String(list[0].i))return
  const first=Number(body.firstElementChild?.dataset.entry??-1)
  body.insertAdjacentHTML('afterbegin',list.filter(x=>x.i>first).map(bookRow).join(''))
  while(body.children.length>list.length)body.lastElementChild.remove()
  const detail=$('bookDetails')
  detail.hidden=false
  const previous=detail.querySelector('.scroll')?.scrollLeft||0
  $('bookMeasurements').innerHTML=readings(list.map(x=>x.r))
  const scroll=detail.querySelector('.scroll')
  if(scroll)scroll.scrollLeft=previous
 }
 function notebook(){
  bookSize=logbook.length
  const {count,list,older}=bookPage()
  return `<p><span id="bookSummary">${bookSummary()}</span>. Stored in this browser for ${E(L.id)}. Export before changing devices or clearing site data.</p>
  ${warning?'<p class="call">'+warning+'</p>':''}<div class="tools">${action('Export all CSV','allData',true)}${action('Export notebook CSV','csv')}${action('Export changes CSV','changes')}${action('Export current trace','trace')}${action('Download report','report')}${action('Clear saved observations','clear')}</div>
  <p class="info">All CSV includes readings and control changes. Use notebook or selection CSV for the Python notebooks. Current trace includes unsaved samples and previews.</p>
  <div class="daqHead"><label>Run <select id="bookRun"><option value="0">All runs</option>${runs().map(x=>`<option ${filter===x?'selected':''}>${x}</option>`).join('')}</select></label><label><input id="bookMarks" type="checkbox" ${flags?'checked':''}> Marked only</label>${action('Apply filter','filterBook')}${page?action('Newer','newer'):''}<button id="bookOlder" data-do="older" ${older?'':'hidden'}>Older</button></div>
  ${n===21?'<p class="info">Ports follow CSTR outlets in order or PFR stations at 25%, 50%, 75% and 100%. The AI-601 reading uses the unit shown. All virtual ports use mg/L. CSV includes both the selected input and its unit comparison.</p>':''}<p id="bookMatches">${matches(count)}</p>
  <div class="scroll"><table><thead><tr><th>Flag</th><th>Run</th><th>Trial</th><th>${n===21?'AI-601':E(name)+' ('+unit+')'}</th>${n===21?'<th>Unit</th><th>Reactor</th><th>Input</th><th>Model (s)</th>'+Array.from({length:6},(_,i)=>'<th>Port '+(i+1)+' (mg/L)</th>').join(''):''}<th>UTC</th><th>Elapsed (s)</th><th>Method</th></tr></thead>
  <tbody id="bookRows">${list.map(bookRow).join('')}</tbody></table></div>
  <details id="bookDetails" ${list.length?'':'hidden'}><summary>Measurement details</summary><div id="bookMeasurements">${list.length?readings(list.map(x=>x.r)):''}</div></details>
  <div id="bookLogs">${bookLogs()}</div>`
 }
 function detail(a){
  const old=[session,trace,knobs,seed,runNo,modeId,mc]
  try{
   const r=a.at(-1)
   if(!r)session=[];if(r){
    if(r.run!==runNo)mc=null
    session=a;trace=a;runNo=r.run;modeId=r.mode;seed=r.seed
    const keys={4:'rise massSetting probeU correlation flowU coverage',5:'source rate amplitude phase tau window noise',6:'target delta reps sigma shift drift',7:'load gain curve intercept noise'}[n]
    if(keys)knobs=keys.split(' ').map(k=>r[k])
   }
   let html=analysis()+(n===21?'':charts())
   if(old[4]!==runNo)html=html.replace(/<button[^>]*data-do="batch"[^>]*>[^<]*<\/button>/g,'')
   return html
  }finally{[session,trace,knobs,seed,runNo,modeId,mc]=old}
 }
 // Keep filters and export controls mounted. Refresh only the applied selection.
 let analysisRun,analysisCount,analysisSamples,appliedRuns
 function syncAnalysis(){
  if(analysisRun!==runNo){setPanel(4);return}
  if(!appliedRuns.includes(runNo)||markedOnly)return
  if(analysisCount===logbook.length&&(selected.length||analysisSamples===liveTrace.count()))return
  const results=$('analysisResults')
  const positions=Array.from(results.querySelectorAll('.scroll'),el=>[el.scrollLeft,el.scrollTop])
  const focus=results.contains(document.activeElement)?document.activeElement.dataset.do:null
  results.innerHTML=analysisResults(appliedRuns)
  results.querySelectorAll('.scroll').forEach((el,i)=>{
   if(positions[i]){el.scrollLeft=positions[i][0];el.scrollTop=positions[i][1]}
  })
  if(focus)results.querySelector(`[data-do="${focus}"]`)?.focus({preventScroll:true})
 }
 function analysisPanel(){
  const ids=runs()
  const active=selection.length?selection:[live||session.length||mc?runNo:ids[0]??runNo]
  if(!ids.includes(runNo))ids.unshift(runNo)
  const controls=`<div class="daqHead">${ids.map(x=>`<label><input type="checkbox" name="compareRun" value="${x}" ${active.includes(x)?'checked':''}> Run ${x}</label>`).join('')}<label><input type="checkbox" id="onlyMarks" ${markedOnly?'checked':''}> Marked only</label>${action('Compare runs','compare',true)}${action('Export selection CSV','selected')}</div>
  <p class="info">Results update automatically for the selected runs. Select one run for detailed analysis or several to compare. Settling scans are excluded. ${n===1?'Mark manual design points for the fit. ':''}Repeated readings may be correlated.</p>`
  appliedRuns=active
  return controls+`<div id="analysisResults">${analysisResults(active)}</div>`
 }
 function analysisResults(active){
  analysisRun=runNo;analysisCount=logbook.length;analysisSamples=liveTrace.count()
  const groups=active.map(id=>logbook.filter(r=>r.run===id&&eligible(r)&&(!markedOnly||marked(r))))
  selected=groups.flat()
  let html=table(['Run','Mode','Count','Mean '+name+' ('+unit+')','Min','Max'],groups.map((a,i)=>{
   const v=a.map(value).filter(Number.isFinite)
   return [active[i],a[0]?.mode||'—',v.length,...(v.length?[v.reduce((s,x)=>s+x,0)/v.length,Math.min(...v),Math.max(...v)].map(x=>short(x,6)):['—','—','—'])]
  }))
  if(n===21){
   html=responseSummary(groups)
  }
  if(groups.length===1)html+=selected.length?detail(selected):active[0]===runNo&&!markedOnly?detail([]):'<p>No matching readings.</p>'
  return html
 }
 function handle(k){
  if(/^flag\d+$/.test(k)){toggle(logbook[+k.slice(4)]);setPanel(5);return true}
  switch(k){
   case 'pausePanel':pause();paintBench();break
   case 'compare':selection=Array.from(document.querySelectorAll('[name="compareRun"]:checked'),e=>+e.value);markedOnly=$('onlyMarks').checked;setPanel(4);break
   case 'filterBook':filter=+$('bookRun').value;flags=$('bookMarks').checked;page=0;setPanel(5);break
   case 'older':if(!page)bookLimit=logbook.length;page++;setPanel(5);break
   case 'newer':page--;setPanel(5);break
   case 'selected':exportData(selected,'selection');break
   case 'changes':exportData(changes,'changes');break
   case 'allData':exportData([...logbook.map(r=>({kind:'reading',...r})),...changes.map(r=>({kind:'change',...r}))],'all_data');break
   case 'clear':clear();break
   default:return false
  }
  return true
 }
 return {appendEvent,panelStatus,focusCurrent(){selection=[];markedOnly=false},acquire,store,keep,reset,halt,begin,controls,ledger,render,bind,notebook,analysisPanel,handle,edits,fail,log:()=>changes}
}

// Shared by the bench, process drawing and instrumentation drawing.
function rigRoute(){
 const k=knobs
 switch(n){
 case 1:return ['Recirculation','Water|TK-101>P-101>FT-101>HV-101>test section>TK-101','Pressure|Upstream H and downstream L>PDT-101','The pressure taps exclude the valve loss.']
 case 2:return ['Static inspection','Evidence|GD-102 + PI-102 + ZS-102 + BD-102>LOG-102','Check the guard, pressure indication, switch and containment separately. No fluid moves and no trip is simulated.']
 case 3:return ['Static pressure','Pressure|HP-103>MV-103>PI-103 + PT-103','Signal|PT-103>4–20 mA>AI-103','Both instruments see the same pressure. The impulse lines carry no continuous flow.']
 case 4:return ['Heated return loop','Water|TK-104>FT-104>TT-104A>EH-104>TT-104B>TK-104','External conditioning restores the inlet temperature. Compare the two probes across the heater.']
 case 5:return ['Signal chain','Pressure|PG-205>PT-205','Signal|PT-205>AF-205>DAQ-205>HMI-205','The analog filter acts before sampling. A zero time constant passes the input through.']
 case 6:return ['Weighed dose','Liquid|TK-206>HV-206>air gap>V-206','Signal|WT-206>HMI-206','Weigh each collected dose independently. The balance is outside the liquid path.']
 case 7:return ['Heater loop','Liquid|TK-207>P-207>EH-207>TT-207>conditioned return>TK-207','Command|HMI-207>EH-207','Read the outlet after the heater.']
 case 8:return ['Batch addition','Dose|TK-208>FT-208>V-208','Measurement|MX-208 mixes the batch>AT-208','The vessel retains the charge for the endpoint measurement.']
 case 9:return ['Test section','Water|TK-301>P-301>FT-301>TS-301>TK-301','Pressure|H and L taps across TS-301>PDT-301','Exclude pump head and return-line losses from the measured span.']
 case 10:return [['','Venturi','Orifice','Rotameter'][k[2]],'Water|TK-302>HV-302>FE-302>V-302','Reference|V-302>WT-302',k[2]===3?'Read the float directly. PDT-302 is bypassed in this configuration.':'Compare the flow inferred from PDT-302 with the mass collected per unit time.']
 case 11:return ['Open transfer','Water|TK-303>P-303>FT-303>HV-303>TK-304>outlet','Shaft|P-303>ST-303','The receiving tank is separate from the suction tank.']
 case 12:return ['Upflow bed','Air|B-305>FT-305>distributor>C-305>F-305>exhaust','Pressure|Lower H and upper L>PDT-305','The pressure span excludes the distributor and outlet filter.']
 case 13:return ['Conduction','Heat|H-401>contact>S-401>contact>E-401','Coolant|HV-401>E-401>return','Compare TT-401A and TT-401B across the test span. Coolant stays on the cold side.']
 case 14:return ['Heated passage','Fluid|HV-402>FT-402>H-402>outlet','Signal|TT-402A + TT-402B>TDI-402','Use the wall and local bulk temperatures at the measurement station.']
 case 15:return [k[4]?'Counterflow':'Parallel flow','Hot|TT-403A>E-403 tube>TT-403B>HV-403','Cold|annulus>TT-403C>line loss>TT-403D>user','The streams '+(k[4]?'enter at opposite ends.':'enter at the same end. The reference drawing shows counterflow.')+' They exchange heat without mixing.']
 case 16:return ['Immersion','Specimen|S-404>V-404','M-404 stirs the bath. Compare TT-404A on the specimen with TT-404B in the bath.']
 case 17:return ['Diffusion','Solute|V-501A>M-501>V-501B','Compare AI-501A and AI-501B. Solute crosses the membrane while the bulk liquids stay separate.']
 case 18:return ['Aeration','Air|inlet valve>FT-502>SP-502>V-502>vent','M-502 disperses bubbles. AI-502 measures dissolved oxygen in the liquid.']
 case 19:return ['Tray contact','Vapour|AI-503A>TR-503>AI-503B','Liquid|upper downcomer>selected tray>outlet downcomer','Locate TR-503 inside C-503. Use AI-503C for the liquid composition.']
 case 20:return ['Closed batch','Utility|E-504>jacket>bath return','M-504 mixes R-504. Read temperature at TT-504 and concentration at AI-504. The utility stays outside the batch.']
 case 21:{
 if(rigMode.pfr)return ['Plug flow','Carrier|TK-601>P-601>FT-601>INJ-601>R-601>AI-601>TK-602','Signal|AX-601 + AI-601>DAQ-601','AX-601 samples the tube without removing liquid. There is no bypass.']
 const closed=!blind()&&Engine.hydraulics(k).qFast===0
 return [blind()?'Pulse response':closed?'No bypass':'Parallel paths','Carrier|TK-601>P-601>FT-601>INJ-601>split','Main|FT-602>FCV-602>V-601>MX-601',closed?'Closed|FT-603 at zero · FCV-603 closed · V-602 isolated from flow':'Bypass|FT-603>FCV-603>V-602>MX-601','Outlet|MX-601>AI-601>TK-602','DAQ-601 logs the detector signal. '+(blind()?'Infer the split from the curve.':'Use Scenario → No bypass to send all flow through the main bank.')]
 }
 case 22:return ['Tank cascade','Liquid|FT-602>TK-602A>resistance>TK-602B>outlet resistance','Compare LT-602A and LT-602B after the inlet step. Account for the delay before interpreting the second response.']
 case 23:return ['Flow split','Feed|FT-603F>SP-603','Branches|SP-603>FT-603A + FT-603B','DAQ-603 receives three separate measurements. The branches do not recombine at the recorder.']
 case 24:return [k[3]===1?'Double pipe':'Plate exchanger','Process|TK-701>P-701>FT-701>'+(k[3]===1?'E-701':'E-702')+'>C-701>V-701>TK-701','Only the selected exchanger receives process flow. Its thermal utility stays separate.']
 }
}
function routeBody(){
 const [title,...paths]=rigRoute(),note=paths.pop()
 const tag=t=>{
 const i=spec.parts.findIndex(p=>p[0]===t)
 return i<0?E(t):'<button type="button" data-find="'+i+'" title="Locate '+E(spec.parts[i][1])+' in 3D">'+E(t)+'</button>'
 }
 return '<summary>Trace paths · '+E(title)+'</summary>'+paths.map(s=>{
 const [name,path]=s.split('|')
 return '<div><b>'+name+'</b> '+path.split('>').map(t=>t.split(' + ').map(tag).join(' + ')).join(' → ')+'</div>'
 }).join('')+'<p>'+E(note)+' Select a boxed tag to inspect it in 3D.</p>'
}
function routeGuide(drawing=false){
 return '<details class="rigRoute">'+(drawing?routeBody():'')+'</details>'
}
function syncRoutes(){
 for(const el of document.querySelectorAll('.rigRoute')){
 const key=[n,blind(),n===21&&rigMode.pfr,n===21&&spec.parts[1][0],...([10,15,21,24].includes(n)?knobs.slice(1):[])].join('/')
 if(el.dataset.state!==key){el.innerHTML=routeBody();el.dataset.state=key}
 }
}

// Preserve the physical domain when varying a worked example's first input.
function exampleRange(lab,i,values,evaluate){
 const [a,...rest]=values
 const records=lab===2&&i===1
 const discrete=records||(lab===2&&i===2)||(lab===5&&i===2)
 const lower=records?rest[0]+rest[1]:1
 const span=lab===21&&i===2?(a-rest[0])/2:Math.abs(a)*.1
 const b=a+(discrete?1:span)
 const points=Array.from({length:9},(_,j)=>{
   const value=discrete?Math.max(lower,a-4)+j:a+span*(j-4)/4
   return [value,evaluate(i,[value,...rest])]
 })
 return {b,points}
}
