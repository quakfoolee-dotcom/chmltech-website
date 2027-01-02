'use strict';
(()=>{
const $=id=>document.getElementById(id),{base,fields,metrics,solve,lessons,ratio,K}=PEM,g=buildPlant(),units=Object.values(g.units),links=g.links;
const areas=[
 ['Water treatment','RO-101','Compare the water intake with permeate and reject. The DI tank feeds a common pump header. Only the reacted portion splits into hydrogen and oxygen.'],
 ['Electrolysis','EL-201A','Each train receives AC through its own transformer-rectifier. Trace the two DC conductors to the stacks. Roof fans reject conversion heat to air. The purple cooling loop removes stack heat. Follow water into the two packs and trace the separate gas headers.'],
 ['Separation and drying','DR-302','The separator collects bulk moisture. The twin beds finish the gas before the quality station. Recovery combines the hydrogen losses across this area.'],
 ['Compression','K-401','Two parallel packages deliver the finished gas to a common storage header. Each package handles half of the product in this model.'],
 ['Storage and delivery','BK-501A','Watch the bank charge when net output exceeds demand. During a deficit stored product supports delivery until usable inventory runs out.'],
 ['Cooling','HX-601','Cooling water circulates between the train manifold and the cooling station. Compare its flow with raw water intake. Circulation is not water consumption.']
],tabs=['3D plant','Process description','Drawings','Streams','Equipment & lines','Operations','Analysis','Economics','Resources'];
const n=(x,d=2)=>x.toLocaleString('en-CA',{minimumFractionDigits:d,maximumFractionDigits:d}),btn=(a,t,c='')=>`<button data-go="${a}" class="${c}">${t}</button>`,opt=(k,t,b=false)=>`<option value="${k}" ${b?'selected':''}>${t}</option>`,dl=rows=>'<dl>'+rows.map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')+'</dl>',table=(headers,rows)=>'<div class="scroll"><table><thead><tr>'+headers.map(x=>'<th>'+x+'</th>').join('')+'</tr></thead><tbody>'+rows.map(row=>'<tr>'+row.map(x=>'<td>'+x+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>';
const row=(...a)=>'<div class="row">'+a.join('')+'</div>',eid=i=>'E'+String(i+1).padStart(2,'0'),lessonName=i=>eid(i)+' · '+lessons[i][0],fieldVal=(k,x)=>n(x,Math.abs(x/fields[k][5]-Math.round(x/fields[k][5]))>1e-7?3:fields[k][5]===.01||fields[k][5]===.25?2:fields[k][5]<1?1:0)+' '+(k==='trains'&&x===1?'train':fields[k][1]);
let customCase=false,savedCase=null;
let result=solve(base),step=0,tab=0,side='',selected='EL-201A',line='',ex=-1,ref,records=[],running=false,timer,last,frac=0,diagram=1,sheet=true,filter='',unitMode='kg/h',scope='all',chartKey='net',analysis=0,backLab=-1;
const qp=()=>result.week[step],metric=(k,r=result.values)=>n(r[k],metrics[k][2])+' '+metrics[k][1],metricCard=(k,r=result.values,b)=>`<div class="metric"><small>${metrics[k][0]}</small><b>${n(r[k],metrics[k][2])}</b><small>${metrics[k][1]}${b?' · base '+n(b[k],metrics[k][2]):''}</small></div>`,cards=(ks,r,b)=>'<div class="metrics">'+ks.map(k=>metricCard(k,r,b)).join('')+'</div>';
function share(s){return typeof s.share==='string'?('ABCD'.indexOf(s.share)<result.a.trains?1/result.a.trains:0):s.share}
function rate(s,q=qp()){return (s.metric==='transfer'?q.net-q.sold:q[s.metric])*share(s)}
const link=id=>links.find(x=>x.id===id),label=id=>g.units[id]?id+' · '+g.units[id].name:id;
$('nav').innerHTML=tabs.map((t,i)=>btn('tab:'+i,t)).join('');$('area').innerHTML=opt('','Entire plant')+areas.map(([t],i)=>opt(i+1,(i+1)+'00 · '+t)).join('');
$('area').innerHTML+='<optgroup label="Piping close-ups">'+Object.entries(pipeViews).map(([k,[title]])=>opt('joint-'+k,title)).join('')+'</optgroup>';$('pick').innerHTML=opt('','Find equipment')+units.map(u=>opt(u.id,label(u.id))).join('');
$('legend').innerHTML=Object.entries(g.colors).map(([k,c])=>`<span><i class="dot" style="background:#${c.toString(16).padStart(6,'0')}"></i>${k}</span>`).join('');
const view=makeView(g,id=>action((g.units[id]?'unit:':'trace:')+id));
function routeTo(h){
 // One navigation per destination, even when opening an inspector changes tabs.
 if(location.hash!=='#'+h)history.replaceState(null,'',location.pathname+location.search+'#'+h)
}
function closeSide(){$('side').hidden=true;$('side').replaceChildren();side='';document.querySelector('main').classList.remove('expanded')}
function openSide(which,head,body){
 side=which;let el=$('side');el.hidden=false;
 el.innerHTML=`<div class="spread head">${head}${btn('expand','Expand','mobile') }${btn('close','Close')}</div><div id="panel">${body}</div>`;el.scrollTop=0
}
const paths=['plant','process','drawings','streams','equipment','operations','analysis','economics','resources'];
function expandView(on){
 document.body.classList.toggle('enlarged',on);
 const b=$('enlarge');b.setAttribute('aria-pressed',String(on));b.title=on?'Restore 3D view':'Expand 3D view';b.setAttribute('aria-label',b.title)
}
$('enlarge').onclick=()=>expandView(!document.body.classList.contains('enlarged'));
function selectTab(i,keep=false,destination=''){
 if(document.body.classList.contains('enlarged'))expandView(false);
 tab=i;updateClock();if(!keep)closeSide();if(!i)$('page').replaceChildren();$('main').hidden=i!==0;$('page').hidden=!i;
 [...$('nav').children].forEach((b,j)=>b.setAttribute('aria-current',i===j));let b=$('nav').children[i];if(b.offsetLeft<$('nav').scrollLeft||b.offsetLeft+b.offsetWidth>innerWidth)$('nav').scrollLeft=Math.max(0,b.offsetLeft-18);
 if(i){$('page').innerHTML='';renderPage();$('page').scrollTop=0}
 routeTo(destination||(i===3&&sheet?'stream-table':paths[i]))
}
function show(m='all',id='',panel=true,destination=''){
 selectTab(0,false,destination||(m==='all'?'plant':m+'-'+id));view.select(m,id);refresh();
 if(m==='unit'){selected=id;if(panel)inspect(id)}
 if(m==='line'){line=id;if(panel)inspectLine(id)}
}
function unitValue(u,q=qp()){
 let v=u.metric==='store'?bankNow():q[u.metric];if(u.area===2)v*='ABCD'.indexOf(u.id.slice(-1))<result.a.trains?1/result.a.trains:0;
 if(/^K-|^BK-/.test(u.id))v*=.5;return metric(u.metric,{[u.metric]:v})
}
function powerReadout(id){
 const q=qp(),c=id.slice(-1),bus=link('DC'+('ABCD'.indexOf(c)+1)),f=share(bus);
 const ac=f*q.ac,dc=rate(bus,q);
 return dl([['AC input',n(ac,3)+' MW'],['DC to EL-201'+c,n(dc,3)+' MW'],['Heat to air',n((ac-dc)*1000,1)+' kW'],['DC voltage',dc?n(q.v*400,1)+' V':'—'],['Mean train current',n(f?q.current:0,3)+' kA']])
}
function inspect(id){
 let u=g.units[id],a=areas[u.area-1],tr=id.startsWith('TR-'),connections=links.filter(l=>touchesUnit(l,id));
 selected=id;
 openSide('unit','<b>'+id+'</b>',`<div class="key">${u.area}00 · ${a[0]}</div><h2>${u.name}</h2>${tr?row(btn('feeder:'+id,'Rear AC inlet'),btn('trace:'+connections[0].id,'Trace DC pair','primary')):''}<p>${u.desc}</p>
 <div class="call"><small>${metrics[u.metric][0]} · selected unit</small><h2 id="unitVal">${unitValue(u)}</h2></div>
 ${row(btn('unit:'+id,'Locate in 3D'),btn('area:'+u.area,'Area'),btn('all','Entire plant'),btn('pid:'+u.area,'P&ID'))}
 ${tr?'<h3>Package balance · selected interval</h3><div id="powerReadout">'+powerReadout(id)+'</div><p class="sub">One buried supply per package. Switchgear and internal wiring are omitted. Efficiency includes the transformer, converter and fans. Both stacks share the DC voltage.</p>':''}
 <h3>Connections</h3><div class="list">${connections.map(l=>btn('trace:'+l.id,l.id+' · '+l.name)).join('')}</div>
 <h3>Explore</h3>${row(btn('lab:'+Math.max(0,lessons.findIndex(t=>lessons.some(v=>v[3]===id)?t[3]===id:g.units[t[3]].area===u.area)),'Related experiment'),btn('tab:4','Equipment list'))}${resume()}`)
}
function resume(){return backLab<0?'':btn('resume','Resume '+eid(backLab))}
function flowUnits(s){return metrics[s.metric]?.[1]||'kg/h'}
// Quarter-hour dispatch supplies interval-average rates. Integrate completed
// intervals once per case, then only the elapsed fraction of the current one.
const ledger=new WeakMap();
function totals(s){
 let byStream=ledger.get(result);
 if(!byStream){byStream=new Map();ledger.set(result,byStream)}
 if(!byStream.has(s.id)){
  const a=new Float64Array(result.week.length+1);
  for(const q of result.week)a[q.i+1]=a[q.i]+rate(s,q)*PEM.dt;
  byStream.set(s.id,a)
 }
 return byStream.get(s.id)
}
function bankNow(){const q=qp();return q.previous+(q.store-q.previous)*frac}
function readStream(s){
 const q=qp(),v=rate(s),power=s.type==='Power',tank=s.metric==='transfer',sold=s.metric==='sold';
 const water=s.type==='Water'||s.type==='Cooling'||s.metric==='waste';
 const scale=water?1000:1,units=unitMode==='t/h'?.001:unitMode==='kg/s'?1/3600:1;
 const sums=totals(s),amount=sums[step]+v*PEM.dt*frac;
 const active=Math.abs(v)>1e-8,offline=typeof s.share==='string'&&share(s)===0;
 const state=offline?'Offline':tank?(active?(v>0?'Charging':'Discharging'):q.store<1e-7?'Empty':q.store>=result.a.capacity-1e-7?'Full':'Idle'):
  sold&&q.short>1e-6?'Shortfall':active?(q.spill>1e-6&&!sold?'Limited':'Active'):q.held&&!sold?'Hold':'Idle';
 const pressure=s.type!=='Hydrogen'||s.id==='S503'?null:/^(S41|B5|S502)/.test(s.id)?result.a.pressure:25;
 return {state,active,rate:v,unit:flowUnits(s),flow:power?null:v*scale*units,
  target:!power&&!tank&&!sold&&!offline?result.design[s.metric]*share(s)*scale*units:null,
  requested:sold?result.a.demand*units:null,
  liquid:water?v*1000/60:null,cumulative:power?null:amount*scale,
  bank:tank?bankNow()*share(s):null,dc:power?v:null,energy:power?amount:null,
  interval:power?null:v*scale*PEM.dt,week:power?null:sums.at(-1)*scale/1000,
  weekEnergy:power?sums.at(-1):null,name:s.name,from:s.from,to:s.to,service:s.type,
  phase:power?'Electrical':water?'Liquid':'Gas',pressure,
  basis:tank?'Net into bank':s.metric==='loss'?'Combined H₂ losses':s.metric==='water'?'Includes DI losses':s.type==='Hydrogen'?'Dry H₂ equivalent':s.type==='Cooling'?'Circulation':power?'One DC circuit':'Model rate'}
}
function streamFields(){
 return [
  ['state','Live state',''],['flow','Mass flow',unitMode,unitMode==='kg/h'?2:5],
  ['cumulative','Cumulative mass','kg',2],['liquid','Liquid flow','L/min',2],
  ['bank','Bank inventory','kg',2],['dc','DC power','MW',3],['energy','Cumulative energy','MWh',3],
  ['target','On-load target',unitMode,unitMode==='kg/h'?2:5],['requested','Delivery request',unitMode,unitMode==='kg/h'?2:5],
  ['from','From',''],['to','To',''],['service','Service',''],['phase','Phase',''],
  ['pressure','Nominal pressure','bar(a)',1],['basis','Basis',''],
  ['rate','Model rate','',3],['interval','Mass in 15 min','kg',2],
  ['week','Full week mass','t',3],['weekEnergy','Full week energy','MWh',2]
 ]
}
const streamFormat=new Map();
function streamText(data,[key,,,digits]){
 const v=data[key];
 if(v==null)return '—';
 if(digits==null)return v;
 if(!streamFormat.has(digits))streamFormat.set(digits,new Intl.NumberFormat('en-CA',{minimumFractionDigits:digits,maximumFractionDigits:digits}));
 const formatted=streamFormat.get(digits).format(Math.abs(v)<.5*10**(-digits)?0:v);
 return key==='rate'?formatted+' '+data.unit:formatted
}
function streamRows(s){
 const data=readStream(s);
 return streamFields().filter(([key])=>data[key]!=null&&key!=='from'&&key!=='to')
  .map(field=>[field[1]+(field[2]?' · '+field[2]:''),streamText(data,field)])
}
function streamClock(){
 if(step+frac>=672)return 'Sun 24:00';
 const minutes=Math.floor(frac*15)+step*15;
 return weekdays[Math.floor(minutes/1440)]+' '+String(Math.floor(minutes/60)%24).padStart(2,'0')+':'+String(minutes%60).padStart(2,'0')
}
function exportStreams(){
 const list=tab===3?visibleStreams():links,values=list.map(readStream);
 if(!list.length)return;
 csv('streams',[['Stream ID','Units',...list.map(s=>s.id)],['Name','',...list.map(s=>s.name)],
  ['Week clock','',...list.map(()=>streamClock())],['Elapsed','h',...list.map(()=>((step+frac)*PEM.dt).toFixed(7))],
  ...streamFields().map(([key,title,unit])=>[title,unit,...values.map(data=>data[key]??'')]),
  ['Model rate units','',...values.map(data=>data.unit)]])
}
// Edit a case specification, never overwrite an interval's calculated flow.
function adjustable(s){return share(s)>0&&PEM.flowControls(s).length>0}
const massFactor=()=>unitMode==='t/h'?.001:unitMode==='kg/s'?1/3600:1;
const pencil='<svg width="13" height="13" viewBox="0 0 20 20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M3 13 14 2l4 4L7 17l-5 1zM11 5l4 4"/></svg>';
const editor=document.createElement('dialog');
editor.id='flowEditor';editor.setAttribute('aria-labelledby','flowTitle');document.body.append(editor);
function openFlow(s){
 if(!adjustable(s)||editor.open)return;
 const resume=running;
 pause();
 const choices=PEM.flowControls(s),factor=massFactor(),digits=unitMode==='kg/h'?2:5;
 const demand=s.metric==='sold';
 function finish(){
  editor.close();
  if(resume&&!running)$('run').click()
 }
 editor.oncancel=e=>{e.preventDefault();finish()};
 editor.innerHTML=`<form id="flowForm" novalidate>
 <div class="flow-heading"><div><div class="key">Edit mass flow · ${s.id}</div><h2 id="flowTitle">${s.name}</h2></div>
 <button type="button" id="flowClose" aria-label="Close flow editor">×</button></div>
 <div class="flow-body">
 <label for="flowValue">${demand?'Requested delivery':'On-load mass flow'}</label>
 <div class="flow-number"><input id="flowValue" type="text" inputmode="decimal" autocomplete="off" aria-describedby="flowBounds flowError"><b>${unitMode}</b></div>
 <input type="range" id="flowRange" aria-label="Adjust mass flow" step="any">
 <div class="spread" id="flowBounds"><span></span><span></span></div>
 <div id="flowError" role="alert"></div>
 <div class="flow-driver" ${choices.length===1?'hidden':''}><label for="flowDriver">Adjust</label>
 <select id="flowDriver">${choices.map(k=>opt(k,fields[k][0])).join('')}</select></div>
 <p id="flowNote"></p>
 <div id="flowForecast" aria-live="polite"></div>
 <p class="flow-rule">${backLab>=0?'This edit leaves '+eid(backLab)+' and creates a custom case. ':''}Applies to the whole week. Totals recalculate from Monday 00:00. ${resume?'Playback will resume':'The clock stays'} at ${streamClock()}.</p></div>
 <div class="flow-actions"><button type="button" id="flowCancel">Cancel</button><button type="submit" class="primary" id="flowApply">Apply flow</button></div></form>`;
 const input=$('flowValue'),range=$('flowRange'),driver=$('flowDriver'),submit=$('flowApply'),forecast=$('flowForecast');
 let spec,lower,upper,trial,initialText;
 const notes={
  load:'All active trains share the new load. Water recovery stays fixed.',
  rec:'Hydrogen recovery sets finishing losses. Gross hydrogen stays fixed. Zero loss corresponds to 100% recovery.',
  ro:'Train load and hydrogen production stay fixed. RO recovery sets the intake and reject flows.',
  rise:'Coolant temperature rise sets circulation for the same heat duty.',
  demand:'Both delivery streams use the same customer request. Available hydrogen limits delivery.'
 };
 function predict(){
  const raw=input.value.trim(),value=/^(?:\d+|\d{1,3}(?:,\d{3})+)(?:\.\d*)?$|^\.\d+$/.test(raw)?Number(raw.replaceAll(',','')):NaN;
  let error='';
  if(!Number.isFinite(value)||value<0)error='Enter a number in the range shown.';
  else if(value<Math.min(lower,spec.min*factor)-1e-10||value>Math.max(upper,spec.max*factor)+1e-10){
   error='Enter a value within the range shown.';
   if(choices.length>1){
    const alt=choices.find(k=>k!==driver.value),other=PEM.flowSpec(result.a,s,alt);
    if(value>=other.min*factor&&value<=other.max*factor)error='Choose '+fields[alt][0]+' below to reach this flow.'
   }
  }
  input.setAttribute('aria-invalid',!!error);
  $('flowError').textContent=error;
  trial=null;submit.disabled=true;
  if(error){forecast.hidden=true;return}
  range.value=value;
  const unchanged=value===Number(initialText)||value===spec.current*factor;
  // Respect the exact endpoints when the displayed limit has been rounded.
  const target=value===lower?spec.min:value===upper?spec.max:value/factor;
  trial=unchanged?result:spec.apply(Math.min(spec.max,Math.max(spec.min,target)));
  submit.disabled=unchanged;
  const key=driver.value;
  function report(r){
   const q=r.week[step];
   return [r.a[key],q[s.metric]*spec.mass*factor,r.design.net,r.design.power,r.summary.miss]
  }
  const before=report(result),after=report(trial),q=trial.week[step];
  const names=[fields[key][0]+' · '+fields[key][1],'Actual now · '+unitMode,'Net H₂ on load · kg/h','Site power on load · MW','Unmet demand · kg/week'];
  const reason=q.short>1e-6&&demand?'Hydrogen supply limits delivery.':!demand&&(!q.run||q.held||q.spill>1e-6)?q.state+'. Actual flow is below the on-load target.':'';
  forecast.hidden=false;forecast.classList.toggle('shortage',trial.summary.miss>=.005);
  forecast.innerHTML='<table><thead><tr><th>Case</th><th>Current</th><th>Proposed</th></tr></thead><tbody>'+names.map((t,i)=>{
   const d=i===1?digits:2;
   return '<tr><th scope="row">'+t+'</th><td>'+n(before[i],d)+'</td><td>'+n(after[i],d)+'</td></tr>'
  }).join('')+'</tbody></table>'+(reason?'<p class="flow-limit">'+reason+'</p>':'')
 }
 function setup(){
  spec=PEM.flowSpec(result.a,s,driver.value);
  lower=+(spec.min*factor).toFixed(digits);upper=+(spec.max*factor).toFixed(digits);
  range.min=lower;range.max=upper;
  initialText=(spec.current*factor).toFixed(digits);
  $('flowBounds').firstChild.textContent=n(lower,digits)+' '+unitMode;
  $('flowBounds').lastChild.textContent=n(upper,digits)+' '+unitMode;
  $('flowNote').textContent=notes[driver.value];
  if(!input.defaultValue)input.defaultValue=initialText
  predict()
 }
 setup();
 input.oninput=predict;
 range.oninput=()=>{input.value=(+range.value).toFixed(digits);predict()};
 driver.onchange=setup;
 $('flowCancel').onclick=$('flowClose').onclick=finish;
 $('flowForm').onsubmit=e=>{
  e.preventDefault();if(!trial||submit.disabled)return;
  result=trial;backLab=-1;customCase=true;savedCase=null;
  document.querySelectorAll('[data-go=resume]').forEach(b=>b.remove());
  refresh();finish()
 };
 editor.showModal();input.focus({preventScroll:true});input.select()
}
function inspectLine(id){
 let s=link(id);line=id;
 openSide('line','<b>Stream '+id+'</b>',`<div class="key">${s.from} to ${s.to}</div><h2>${s.name}</h2>${s.type==='Power'?'<p>Follow the positive bar to the stacks and the return bar back to the converter. The dots show conventional current. Both rails carry the same circuit current. Count the power once.</p>'+row(btn('feeder:'+s.from,'Rear AC inlet')):''}
 ${row(btn('trace:'+id,'Trace in 3D','primary'),btn('all','Entire plant'),btn('matrix:'+id,'Stream table'))}
 ${adjustable(s)?btn('editFlow:'+s.id,'Edit mass flow','edit-inspector'):s.metric==='transfer'?'<p class="sub">Bank flow follows production minus delivery. Edit S101 or S502 to change it.</p>':''}
 <div id="lineData">${dl(streamRows(s))}</div>
 ${row(...units.filter(u=>touchesUnit(s,u.id)).map(u=>btn('unit:'+u.id,'Locate '+u.id)))}<p class="sub">${s.type==='Power'?'Orange marks the complete selected assembly, including supports. Open the area view to see red positive and blue return bands.':'Pressures are nominal. A dash means no value was assigned. Liquid mass uses 1,000 kg/m³. Bank transfers are signed.'}</p>${resume()}`);
 if(tab===3){$('streamSelect').value=id;highlight()}
}
const streamGroups=[
 ['all','All 36 streams',()=>true],
 ['water','Water treatment',s=>s.type==='Water'||s.metric==='waste'],
 ['gas','Product & oxygen',s=>['gross','o2','net','loss'].includes(s.metric)],
 ['storage','Storage & delivery',s=>['transfer','sold'].includes(s.metric)||s.id.startsWith('S41')],
 ['cooling','Cooling',s=>s.type==='Cooling'],
 ['power','DC circuits',s=>s.type==='Power']
];
function visibleStreams(){
 const accept=streamGroups.find(([key])=>key===scope)[2],term=filter.trim().toLowerCase();
 return links.filter(s=>accept(s)&&[s.id,s.name,s.from,s.to,s.type].join(' ').toLowerCase().includes(term))
}
function renderStreams(pg){
 pg.innerHTML=`<div class="sheet live-sheet">
  <div class="stream-tools">
   <div class="stream-switch">${btn('matrix','Stream table',sheet?'primary':'')+btn('list','Full list',!sheet?'primary':'')}</div>
   <button id="quickFlow" data-go="editFlow">Edit flow</button>
   <select id="streamGroup" aria-label="Stream group">${streamGroups.map(([k,t])=>opt(k,t,k===scope)).join('')}</select>
   <select id="units" aria-label="Mass flow units">${['kg/h','t/h','kg/s'].map(x=>opt(x,x,x===unitMode)).join('')}</select>
   <input id="search" type="search" placeholder="Find tag or service" aria-label="Filter streams">
   <select id="streamSelect" aria-label="Choose stream">${opt('','Select a stream')+links.map(s=>opt(s.id,s.id+' · '+s.name,line===s.id&&side==='line')).join('')}</select>
   ${btn('csv','Current CSV')}
  </div>
  <div class="stream-status"><strong id="streamClock"></strong><span id="bankChange"></span><span id="bankStock"></span><span id="delivered"></span></div>
  <div id="streamTable"></div>
  <div class="stream-help">Select a pencil to edit mass flow or a stream ID to inspect it. Rates average 15 minutes. Negative bank flow means discharge.</div>
 </div>`;
 $('search').value=filter;streamTable()
}
let grid=null;
function highlight(){
 const c=$('streamTable');
 if(!c)return;
 for(const el of c.querySelectorAll('[data-col]'))el.classList.toggle('selected',side==='line'&&el.dataset.col===line);
 const targetStream=side==='line'?link(line):visibleStreams().find(adjustable);
 $('quickFlow').hidden=!targetStream||!adjustable(targetStream);
 if(!$('quickFlow').hidden)$('quickFlow').textContent='Edit '+targetStream.id;
 const target=c.querySelector(sheet?'thead .selected':'tbody .selected'),sc=c.firstElementChild;
 if(!target)return;
 const r=target.getBoundingClientRect(),bounds=sc.getBoundingClientRect();
 if(sheet){
  const frozen=c.querySelector('thead th:nth-child(2)').getBoundingClientRect().right;
  if(r.left<frozen||r.right>bounds.right)sc.scrollLeft+=r.left-frozen-5
 }else{
  const top=c.querySelector('thead').getBoundingClientRect().bottom;
  if(r.top<top||r.bottom>bounds.bottom)sc.scrollTop+=r.top-top
 }
}
function streamTable(){
 const c=$('streamTable');if(!c)return;
 const list=visibleStreams(),old=c.querySelector('.scroll');
 const x=old?.scrollLeft||0,y=old?.scrollTop||0;
 const columns=list.map(readStream);
 const fields=streamFields().filter(([k])=>columns.some(data=>data[k]!=null));
 const head=sheet?'<th scope="col">Stream ID</th><th scope="col">Units</th>'+list.map(s=>
  `<th scope="col" data-col="${s.id}"><button data-go="stream:${s.id}"><b>${s.id}</b><span>${s.name}</span></button></th>`).join(''):
  ['Stream','Name','Live state','Mass · '+unitMode,'Cumulative · kg','Model rate','Energy · MWh','From','To','Service'].map(k=>'<th scope="col">'+k+'</th>').join('');
 const body=sheet?fields.map(([k,title,unit])=>`<tr data-row="${k}"><th scope="row">${title}</th><td>${unit}</td>${list.map(s=>`<td data-col="${s.id}" data-key="${k}"></td>`).join('')}</tr>`).join(''):
  list.map(s=>`<tr data-col="${s.id}"><th scope="row">${btn('stream:'+s.id,s.id)}</th>${['name','state','flow','cumulative','rate','energy','from','to','service'].map(k=>`<td data-key="${k}"></td>`).join('')}</tr>`).join('');
 c.innerHTML=list.length?`<div class="scroll" tabindex="0" role="region" aria-label="Live streams"><table class="${sheet?'matrix':'stream-list'}"><thead><tr>${head}</tr></thead><tbody>${body}</tbody></table></div>`:'<p>No matching streams. Clear the search or choose another group.</p>';
 $('page').querySelector('[data-go="csv"]').disabled=!list.length;
 const defs=new Map([...fields,['name','Name','']].map(f=>[f[0],f]));
 grid=list.map(s=>{
  const host=sheet?c.querySelector('thead [data-col="'+s.id+'"]'):c.querySelector('tr[data-col="'+s.id+'"]');
  const nodes=sheet?c.querySelectorAll('td[data-col="'+s.id+'"]'):host.querySelectorAll('[data-key]');
  return {s,host,cells:Array.from(nodes,el=>{
   let value=el;
   if(el.dataset.key==='flow'&&adjustable(s)){
    el.classList.add('adjustable');
    el.innerHTML=`<button type="button" class="flow-cell" aria-label="Edit ${s.id} mass flow in ${unitMode}" data-go="editFlow:${s.id}" aria-describedby="flow-reading-${s.id}" title="Edit ${s.id} mass flow">${pencil}<span id="flow-reading-${s.id}"></span></button>`;
    value=el.querySelector('button span:last-child')
   }
   return [el,defs.get(el.dataset.key)||[el.dataset.key],value]
  })}
 });
 $('quickFlow').hidden=!list.some(adjustable);
 updateStreams();
 if(list.length){c.firstElementChild.scrollTo(x,y);highlight()}
}
function setText(el,v){if(el.textContent!==v)el.textContent=v}
function updateStreams(){
 const q=qp(),transfer=q.net-q.sold;
 updateClock();
 setText($('bankStock'),'Stored '+n(bankNow(),2)+' kg');
 setText($('bankChange'),Math.abs(transfer)<1e-8?'Bank steady':(transfer>0?'Charging ':'Discharging ')+n(Math.abs(transfer),1)+' kg/h');
 setText($('delivered'),'Delivered '+n(q.sold,1)+' kg/h'+(q.short>1e-6?' · Short '+n(q.short,1)+' kg/h':''));
 // Keep the same table, scroll positions and focused controls during playback.
 for(const {s,host,cells} of grid){
  const data=readStream(s);
  if(host.dataset.state!==data.state)host.dataset.state=data.state;
  for(const [cell,field,value] of cells){
   setText(value,streamText(data,field));
   if(['state','flow','cumulative','liquid','bank','energy','dc'].includes(field[0])){
    const tone=data[field[0]]==null?'':data.state==='Shortfall'?'short':data.state==='Discharging'?'out':data.active?'on':'off';
    if(cell.dataset.tone!==tone)cell.dataset.tone=tone
   }
  }
 }
}
function updateInspector(){
 const data=$('lineData');if(!data||side!=='line')return;
 const rows=streamRows(link(line)),values=data.querySelectorAll('dd');
 if(values.length!==rows.length||data.dataset.units!==unitMode){
  data.innerHTML=dl(rows);data.dataset.units=unitMode
 }else rows.forEach((row,i)=>setText(values[i],row[1]))
}
function control(k,val,preset){
 let [title,unit,def,lo,hi,inc]=fields[k];return `<div class="control"><label class="spread" for="f-${k}"><strong>${title}</strong><output id="out-${k}">${fieldVal(k,val)}</output></label><input id="f-${k}" data-field="${k}" type="range" min="${lo}" max="${hi}" step="${Math.abs((val-lo)/inc-Math.round((val-lo)/inc))>1e-7?'any':inc}" value="${val}"><div class="spread"><small>${fieldVal(k,lo)}</small><small>${fieldVal(k,hi)}</small></div>${preset!=null?row(btn('try','Try '+fieldVal(k,preset),'primary'),btn('baseline','Reset')):''}</div>`
}
function chart(key,arr,idx,title,xStart,xEnd,mode='week',other=null){
 const low=Math.min(...arr,...(other||[])),high=Math.max(...arr,...(other||[])),pad=(high-low)*.09||Math.max(.2,Math.abs(high)*.1),min=low-pad,max=high+pad;
 const X=i=>59+292*i/(arr.length-1),Y=y=>124-(y-min)/(max-min)*106,precision=metrics[key][2],i0=Math.floor(idx),v=arr[i0]+(idx-i0)*(arr[Math.ceil(idx)]-arr[i0]);
 const path=a=>a.map((v,i)=>(i?'L':'M')+X(i).toFixed(1)+','+Y(v).toFixed(2)).join('');
 return `<div class="chart"><div class="spread"><b>${title}</b><b>${n(v,precision)} ${metrics[key][1]}</b></div><svg viewBox="0 0 365 159" role="img" aria-label="${title}. ${xStart} to ${xEnd}. Selected value ${n(v,precision)} ${metrics[key][1]}" data-chart="${mode}">
 ${[high,(high+low)/2,low].filter((z,i)=>!i||low!==high).map(z=>`<path d="M59 ${Y(z)}H351" stroke="#c7d8da"/><text text-anchor="end" x="54" y="${Y(z)+4}">${n(z,Math.abs(z)>999?0:precision)}</text>`).join('')}
 <path d="${path(arr)} L351,125 H59Z" fill="#d9f1ed"/><path d="${path(arr)}" fill="none" stroke="#007770" stroke-width="2.4" stroke-linejoin="round"/>
 ${other?`<path d="${path(other)}" fill="none" stroke="#965314" stroke-width="1.5" stroke-dasharray="5 4"/>`:''}
 <path d="M${X(idx)} 15V125" stroke="#b95010" stroke-dasharray="3 3"/><circle cx="${X(idx)}" cy="${Y(v)}" r="5" fill="#d56418" stroke="white"/><text x="59" y="146">${xStart}</text><text text-anchor="end" x="351" y="146">${xEnd}</text></svg></div>`
}
function trend(key,other=false){
 const stock=key==='store';
 const series=r=>stock?[r.week[0].previous,...r.week.map(t=>t.store)]:r.week.map(t=>t[key]);
 const title=stock?'Inventory · A + B':metrics[key][0];
 return chart(key,series(result),stock?step+frac:step,title,'Mon 00:00',stock?'Sun 24:00':'Sun 23:45',stock?'stock':'week',other?series(ref):null)
}
let curve=[],ticks=[];
function experiment(i,resuming=false){
 if(!lessons[i])return;pause();
 if(!resuming&&customCase){savedCase={result,step,frac};customCase=false}
 ex=backLab=i;let [title,k,preset,id,m1,m2,q,explain,ask,extra]=lessons[i];ref=solve(extra||{});
 if(!resuming){seek(0);result=ref}
 selected=id;selectTab(0,false,'experiment-'+(i+1));view.select('unit',id);
 let [,unit,def,lo,hi,inc]=fields[k],num=Math.round((hi-lo)/inc);
 ticks=Array.from({length:num+1},(_,j)=>+(lo+j*inc).toFixed(5));curve=ticks.map(x=>solve({...result.a,[k]:x}).values[m1]);
 openSide('lab',`<select id="exercise" aria-label="Select experiment">${lessons.map((l,j)=>opt(j,lessonName(j),j===i)).join('')}</select>`,
 `<div class="key">Experiment ${i+1} of 20 · ${['Electrochemistry','Water and heat','Product conditioning','Supply and storage','Cost and impact'][Math.floor(i/4)]}</div><h2>${q}</h2>
 ${row(btn('locate','Locate '+id),btn('context','Area'),btn('labinfo','Inspect'))}
 ${savedCase?'<div class="call">This experiment starts from its own base. Your custom case is saved for this session. '+btn('custom','Return to custom case')+'</div>':''}
 <p>1. Locate ${id} (${g.units[id].name}). Read the two base values below.${extra?' Start with 20 scheduled hours and 280 kg/h demand.':''}</p>
 <p>2. Set ${fields[k][0].toLowerCase()} to <strong>${fieldVal(k,preset)}</strong>. Compare ${metrics[m1][0].toLowerCase()} with ${metrics[m2][0].toLowerCase()}.</p>
 ${control(k,result.a[k],preset)}<div id="response"></div>
 <p>3. ${i>=12&&i<=15?'Select Run or scrub the week. Compare the solid trial line with the dashed base. The dot tracks the clock. The graph combines banks A and B, which each hold half the total. Each case starts half full.':'Move the slider across the range. Follow the orange marker on the calculated response curve.'}</p>
 ${i===3||i>=12&&i<=15?btn("findShort","Find first shortfall"):""}<div id="curve"></div><div id="trialWeek"></div>
 ${i===8?'<p>4. Select Inspect and follow S301 to DR-302. Compare S302 dry product and S303 finishing losses in Streams.</p>':''}
 ${i===7?'<p>4. Rewind to the start of the week. Select Inspect, then Rear AC inlet. Trace the DC pair to the stack. Compare the selected package loss with the chart for the whole plant.</p>':''}<p class="sub">The equipment view shows location. The graphs show calculated changes. Rates in the header follow the selected quarter hour.</p>
 <details><summary>Explain the result</summary><p>${explain}</p><b>${ask}</b><div id="answer"></div></details>
 ${row(btn('record','Record case'),btn('cases','Export CSV'),btn('compare','Compare'))}<small id="saved"></small>
 <div class="row equal">${i?btn('lab:'+(i-1),'Previous'):''}${btn(i===19?'analysis:0':'lab:'+(i+1),i===19?'Review balances':'Next · '+eid(i+1),'primary')}</div>`);
 labUpdate();refresh()
}
const weekdays=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'];
function clockAt(i){
 const m=(i%96)*15;
 return weekdays[Math.floor(i/96)%7]+' '+String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0')
}
function firstShortfall(s){
 const j=s.week.findIndex(q=>q.short>1e-6);
 if(j<0)return 'Demand is met for the entire week.';
 const end=clockAt(j+1);
 return 'First shortfall in the '+clockAt(j)+'–'+(j%96===95?end:end.slice(4))+' interval. Average delivery is '+metric('sold',s.week[j])+'.'
}
function explainTrial(){
 const v=result.values,b=ref.values,a=result.a,fmt=k=>metric(k,v);
 const percent=k=>n(v[k]/b[k]*100,1)+'%',compare=k=>metric(k,b)+' → '+fmt(k);
 const fixed=' at the selected load.';
 switch(ex){
  case 0:return 'AC input is '+percent('ac')+' of base and net output is '+percent('net')+'. Cell voltage is '+compare('v')+'. Below full load, output falls less than power.';
  case 1:return 'DC power stays at '+fmt('dc')+'. Raising voltage reduces the current per train. Here it is '+compare('current')+'.';
  case 2:return 'Each train draws '+fmt('current')+' in both cases. Only '+n(a.far,1)+'% of that charge contributes to hydrogen formation. The gas rates follow the useful charge.';
  case 3:return firstShortfall(result)+' The bank opens with '+n(a.capacity/2,0)+' kg and closes with '+fmt('end')+'.';
  case 4:return 'DI makeup stays at '+fmt('water')+' and net hydrogen at '+fmt('net')+'. The extra intake at lower recovery leaves in S103.';
  case 5:return 'Reaction water uses '+n(v.gross*ratio,1)+' kg/h. DI losses add '+n(v.gross*a.rinse,1)+' kg/h. This liquid outlet is implicit at the stack boundary, separate from RO reject S103 and hydrogen loss S303.';
  case 6:return 'Stack heat remains '+fmt('heat')+'. Doubling the coolant temperature rise halves the circulation needed for that duty.';
  case 7:return 'The four packages reject '+fmt('conversion')+' to air, or '+n(1000*v.conversion/a.trains,1)+' kW each on load. Stack heat is '+fmt('heat')+' and goes to the water loop.';
  case 8:return 'V-301 passes '+fmt('gross')+' of hydrogen to DR-302. The model books combined finishing losses of '+fmt('loss')+' at S303. Only S302 product reaches the compressors, '+n(v.net/2,1)+' kg/h per package.';
  case 9:return 'Finishing draws '+n(v.net*a.dry,1)+' kW'+fixed+' A DC-only meter misses '+n(v.sec-v.dc*1000/v.net,2)+' kWh/kg of conversion and auxiliary demand.';
  case 10:return 'The overall pressure ratio is '+n(a.pressure/25,2)+'. Each stage uses its cube root. The ideal-gas work depends on a fractional power of that ratio, so it does not rise linearly.';
  case 11:return 'The pressure ratio stays at '+n(a.pressure/25,2)+'. Each compressor draws '+n(v.drive/2,1)+' kW on load. Lower efficiency increases the required power for the same duty.';
  case 12:return 'The plant produces '+fmt('production')+' and delivers '+fmt('delivery')+' this week. Opening inventory is '+n(a.capacity/2,0)+' kg and closing inventory is '+fmt('end')+'. '+firstShortfall(result);
  case 13:return 'The bank starts with '+n(a.capacity/2,0)+' kg. '+(a.demand>v.net?'It can cover the '+n(a.demand-v.net,2)+' kg/h deficit for about '+n(a.capacity/2/(a.demand-v.net),2)+' h. ':'Production can cover demand. ')+firstShortfall(result);
  case 14:return 'Overnight demand is '+n((24-a.hours)*a.demand,0)+' kg. Combined inventory (A + B) opens at '+n(ref.a.capacity/2,0)+' kg and closes at '+metric('end',b)+'. The trial total opens at '+n(a.capacity/2,0)+' kg and closes at '+fmt('end')+'. '+firstShortfall(result);
  case 15:return 'Compared with the base, production falls by '+n((b.production-v.production)*1000,1)+' kg and delivery falls by '+n(b.delivery*1000-v.delivery*1000,1)+' kg. The difference is the change in closing stock. '+firstShortfall(result);
  case 16:return 'Each additional $10/MWh adds $'+n(v.sec*10/1000,3)+'/kg at '+fmt('sec')+'. Electricity accounts for '+n(100*v.electric/v.cost,1)+'% of total cost.';
  case 17:return 'The installed basis remains 20,000 kW. The assumed investment is $'+n(.02*a.capex,2)+' million. Current stays at '+fmt('current')+' per train.';
  case 18:return 'Annual production stays at '+fmt('annual')+'. Multiply '+fmt('sec')+' by '+a.carbon+' g CO₂e/kWh and divide by 1,000 to obtain '+fmt('ghg')+'.';
  case 19:return 'Electricity ($'+n(v.electric,3)+'/kg) and water ($'+n(v.feed,3)+'/kg) stay constant. Annual fixed charges are spread over '+fmt('annual')+'.'
 }
}
function labUpdate(){
 if(side!=='lab')return;
 let [,k,preset,id,a,b]=lessons[ex],x=result.a[k],i=Math.round((x-fields[k][3])/fields[k][5]);
 $('response').innerHTML=cards([a,b],result.values,ref.values)+'<small>'+((ex>=12&&ex<=15)?'One week · half-full start':ex>=16?'Repeating-day economics':ex===3?'Net rate on load · shortfall over one week':'Available on-load rate')+'</small>';
 $('curve').innerHTML=chart(a,curve,i,metrics[a][0]+' vs '+fields[k][0].toLowerCase(),fieldVal(k,ticks[0]),fieldVal(k,ticks.at(-1)),'response');
 $('answer').innerHTML=`<p>${explainTrial()}</p>`;
 $('saved').textContent=records.length+' saved in this session';$('out-'+k).textContent=fieldVal(k,x);$('f-'+k).value=x
}
function seek(i){
 i=Math.max(0,Math.min(672,i));step=Math.min(671,Math.floor(i));frac=i-step
}
function pause(){
 running=false;clearInterval(timer);$('run').textContent='Run';
 if(tab===3&&$('streamClock'))updateClock()
}
function updateClock(){
 const t=streamClock();
 if($('kpi-store'))setText($('kpi-store'),n(bankNow(),2)+' kg');
 $('clock').textContent=t;
 if($('streamClock'))setText($('streamClock'),(running?'Running':step+frac>=672?'Complete':'Paused')+' · '+t)
}
function updateInventoryReadouts(full=false){
 if(side==='lab'&&ex>=12&&ex<=15)$('trialWeek').innerHTML=trend('store',true)+'<small>Combined usable inventory · solid trial, dashed base</small>';
 if(tab!==5)return;
 if(full||chartKey==='store')$('live').innerHTML=trend(chartKey)+cards(['store','short','spill','net'],{...qp(),store:bankNow()});
 else setText($('live').querySelector('.metric b'),n(bankNow(),2))
}
function refresh(){
 let q=qp();
 updateClock();
 $('time').value=step+Math.floor(frac);$('state').textContent=q.state;
 $('kpis').innerHTML=`<span class="key">Week 01 · ${q.state}</span>`+['ac','net','sold','store','power'].map(k=>`<span>${metrics[k][0]} <b id="kpi-${k}">${k==='store'?n(bankNow(),2)+' kg':metric(k,q)}</b></span>`).join('');
 view.setRates(rate,result.a.trains);
 if(view.mode==='unit'){let u=g.units[view.key],inactive=u.area===2&&'ABCD'.indexOf(u.id.slice(-1))>=result.a.trains;$('note').innerHTML=(u.metric==='conversion'?u.id+' · Heat loss':label(u.id))+' · <b>'+(inactive?'Unavailable':unitValue(u))+'</b>'}
 updateInventoryReadouts(true);
 if(side==='unit'){$('unitVal').textContent=unitValue(g.units[selected]);if($('powerReadout'))$('powerReadout').innerHTML=powerReadout(selected)}
 if(side==='line')updateInspector();
 if(tab===3)updateStreams();

 if(tab===6&&analysis===0)$('balance').innerHTML=balance();
}
function csv(name,rows){let a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['\ufeff'+rows.map(r=>r.map(v=>'"'+String(v).replaceAll('"','""')+'"').join(',')).join('\r\n')],{type:'text/csv'}));a.download='PEM01_'+name+'.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000)}
function balance(){
 let q=qp(),a=result.a,v=result.values;
 let checks=[['Reaction water','kg/h',q.water*1000-q.gross*a.rinse-q.gross-q.o2],['Feedwater','m³/h',q.raw-q.water-q.waste],['Product','kg/h',q.gross-q.net-q.loss],['Plant mass','kg/h',1000*(q.raw-q.waste)-q.gross*a.rinse-q.o2-q.loss-q.net],
 ['Rectifier','MW',q.ac-q.dc-q.conversion],
 ['Stack · HHV','MW',q.dc-0.0394*q.gross-q.heat],
 ['Coolant duty','MW',q.heat-q.cool*4.18*a.rise/3600],
 ['Compression','kW',q.drive-q.net*q.comp],
 ['Week energy','MWh',v.energy-v.production*v.sec],
 ['Site power','MW',q.power-q.ac-(q.drive+q.net*a.dry+q.raw*2.2+q.cool*.16)/1000],['Delivery','kg/h',a.demand-q.short-q.sold],['Bank step','kg',q.store-q.previous-(q.net-q.sold)/4],['Weekly bank','kg',(v.production-v.delivery)*1000-v.delta]];
 return table(['Balance','Residual','Unit','Check'],checks.map(([t,u,x])=>[t,n(Math.abs(x),7),u,Math.abs(x)<1e-7?'Closed':'Review']))+dl([['DI liquid loss · implicit outlet',n(q.gross*a.rinse,2)+' kg/h'],['Finishing loss · S303',metric('loss',q)],['Opening bank',n(a.capacity/2)+' kg'],['Closing bank',metric('end')],['First-week inventory drift',metric('delta')],['Sustainable daily production',n(v.daily)+' kg/d']])
}

function drawing(){
 const text=(x,y,s,size=15,c='#133b50')=>`<text x="${x}" y="${y}" text-anchor="middle" font-size="${size}" fill="${c}" font-weight="600">${s}</text>`;
 const rule=(x,y,X,Y,c='#00766c',end=true)=>`<path d="M${x} ${y}L${X} ${Y}" fill="none" stroke="${c}" stroke-width="2.2" ${end?'marker-end="url(#arrow)"':''}/>`;
 let out='',H=480;
 if(!diagram){
  for(let i=0;i<6;i++){
   let x=i===5?330:104+i*226,y=i===5?338:160;
   out+=`<g data-go="area:${i+1}"><rect x="${x-96}" y="${y-51}" width="192" height="102" rx="6" fill="#e1f2ef" stroke="#00756f"/>${text(x,y-12,(i+1)+'00')+text(x,y+15,areas[i][0])}</g>`;
   if(i<4)out+=rule(x+96,y,x+130,y);
  }
  out+=rule(330,81,330,107)+text(330,66,'AC input')+rule(385,109,385,37)+text(420,27,'Oxygen')+rule(306,287,306,211)+rule(354,212,354,286)+text(426,258,'Heat')+rule(1008,212,1008,305)+text(1008,330,'Customer')+rule(104,211,104,287)+text(104,310,'Reject');
  out+=text(720,414,'Select an area to open its 3D view.',17)
 }else{
  let area=diagram-1,isPid=area>0,ls=links.filter(s=>!isPid||area===2&&['S105','S210','S211','C601','C602'].includes(s.id)||[s.from,s.to].some(t=>g.units[t]?.area===area));
  let y=0;H=ls.length*(isPid?146:99)+48;
  ls.forEach((s,i)=>{
   y=(isPid?103:68)+i*(isPid?146:99);let c='#'+g.colors[s.type].toString(16).padStart(6,'0');
   for(let [j,t] of [s.from,s.to].entries()){
    let x=j?947:173,u=g.units[t];
    out+=`<g ${u?'data-go="unit:'+t+'"':''}><rect x="${x-148}" y="${y-32}" height="64" width="296" rx="4" fill="${u?'#ecf6f6':'#f5f8f9'}" stroke="#6f8893"/>${text(x,y+(u?-3:5),t,17)}${u?text(x,y+19,u.name,14):''}</g>`
   }
   out+=rule(321,y,798,y,c)+`<g data-go="trace:${s.id}"><rect x="396" y="${y+6}" width="328" height="27" fill="white"/>${text(560,y+25,s.id+' · '+s.name,16,c)}</g>`;
   if(s.type==='Power'){
    out+=text(170,y-41,'Three-phase AC from grade ↓',13,c)+text(560,y-13,'DC supply and return · one circuit',14,c);
   }
   if(isPid&&s.id===[null,'S101','W201','S302','S401','S502','C601'][area]){
    let k=100*area+i+1;
    out+=`<path d="M457 ${y}v-34 M457 ${y-53}H686V${y-16}" stroke="#46637a" stroke-dasharray="5 4" fill="none" stroke-width="1.7"/><circle cx="457" cy="${y-54}" r="23" stroke="#263e50" stroke-width="1.5" fill="white"/>${text(457,y-56,'FT',12)+text(457,y-42,k,12)}<circle cx="569" cy="${y-53}" r="24" stroke="#263e50" fill="white"/>${text(569,y-55,'FIC',12)+text(569,y-41,k,12)}<path d="M670 ${y-11}l32 22v-22l-32 22Z M686 ${y}v-17 M672 ${y-17}q14 -24 28 0Z" stroke="#1b4050" fill="white" stroke-width="2"/>${text(723,y-34,'FV-'+k,13)}`
   }
  })
 }
 return `<h2>Drawings</h2><div class="row"><select id="draw" aria-label="Drawing">${['Block diagram','PFD · Stream connections',...areas.map(([name],i)=>'P&ID · '+(i+1)+'00 '+name)].map((name,i)=>opt(i,name,diagram===i)).join('')}</select>${btn('tab:3','Streams')+btn('print','Print')}</div>
 <p>${!diagram?'Follow the production path and the cooling loop.':diagram===1?'PFD connection sheets • Each row is a process connection. Select a stream to trace it in 3D. Repeated headers represent the same node.':'P&ID learning sheets • Each area has one example loop. Read FT (transmitter), FIC (controller) and FV (valve) together. Dashed lines carry signals. The electrical bus has no fluid valve. Instrument examples are local to this sheet and are not simulated.'}</p>
 <div class="diagram"><svg viewBox="0 0 1120 ${H}" aria-label="Concept drawing"><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#006c66"/></marker></defs>${out}</svg></div>`
}
function renderPage(){
 let v=result.values,a=result.a,h='',pg=$('page');
 if(tab===1)h=`<div class="key">PEM-01 · Commercial reference case</div><h2>Process description</h2>
 <p>Follow deionized water through four proton exchange membrane trains. Trace the hydrogen through finishing and compression to storage, then compare what the plant produces with what the customer receives.</p>
 <p><strong>Reference rating</strong> · Four 5 MW AC rectifier inputs. Site electricity also includes water treatment, cooling, finishing and compression. Trains share a delivery header and two storage banks.</p>
 <p class="call">The equipment is a schematic commercial layout. The values are synthetic teaching assumptions. A full bank can limit production even when electricity is available.</p>
 ${row(btn('drawing:0','Block diagram'),btn('lab:0','Start E01','primary'),btn('tab:5','Operations'))}
 <div class="grid">${areas.map(([t,id,d],i)=>`<article><h3>${i+1}00 · ${t}</h3><button data-go="area:${i+1}" class="pic" aria-label="View ${t} in 3D"><img src="pem/area${i+1}.webp" alt="${t} equipment"></button><p>${d}</p>${row(btn('unit:'+id,'Locate '+id),btn('pid:'+(i+1),'P&ID'),btn('drawing:1','PFD'))}</article>`).join('')}</div>`;
 if(tab===2)h=drawing();
 if(tab===3){renderStreams(pg);return}
 if(tab===4)h=`<div class="key">20 equipment groups · 36 connections</div><h2>Equipment &amp; lines</h2><p>Select an equipment tag for an unobstructed view. Select a line to trace it, including the equipment at its ends.</p>
 <div class="two"><div><h3>Equipment</h3>${table(['Tag','Service','Area'],units.map(u=>[btn('unit:'+u.id,u.id),u.name,u.area*100]))}</div><div><h3>Lines and buses</h3>${table(['Connection','From','To'],links.map(s=>[btn('trace:'+s.id,s.id),s.from,s.to]))}</div></div>`;
 if(tab===5)h=`<div class="key">Dispatch · 672 quarter hours</div><h2>Operations</h2><p>Use Run or drag the week clock. Change a control to recalculate the week from half-full storage. Inactive trains drop out in reverse letter order.</p>
 <div class="two"><section><select id="trend" aria-label="Weekly trend">${['net','sold','store','short','power','spill','raw','gross','cool','o2'].map(k=>opt(k,metrics[k][0],k===chartKey)).join('')}</select><div id="live"></div>
 ${row(btn('step','Advance 1 h'),btn('short','First shortfall'),btn('week','Export week'),btn('tab:6','Check balances'),resume())}<p id="notice" role="status"></p>
 <p class="sub">Each day starts at midnight. Holds occur at the start of the scheduled period. The clock and inventory show the same instant. A and B each hold half of the combined mass. Between quarter hours the model uses the average interval rate. At capacity the model cycles production within the interval. It reports average flows and current with on-load voltage.</p></section>
 <section><h3>Case controls</h3>${['Dispatch','Electrochemistry','Water and heat','Gas finishing','Economics'].map((t,i)=>'<details '+(i===0?'open':'')+'><summary>'+t+'</summary>'+[['trains','load','hours','hold','capacity','demand'],['volts','far','rect'],['ro','rinse','rise'],['rec','dry','pressure','eff'],['price','capex','carbon','days']][i].map(k=>control(k,a[k])).join('')+'</details>').join('')}</section></div>`;
 if(tab===6)h=`<h2>Analysis</h2>${row(...['Balances','Engineering basis','Recorded cases'].map((t,i)=>btn('analysis:'+i,t,analysis===i?'primary':'')),resume())}
 ${analysis===0?`<div class="two"><div><h3>Balance checks</h3><div id="balance">${balance()}</div><p>Checks use unrounded values. Plant mass includes RO reject, DI losses, oxygen, finishing losses and dry product. Stack heat uses hydrogen’s higher heating value (HHV). Weekly energy covers site electricity. Closure verifies numerical consistency within the model assumptions.</p></div><div><h3>On-load design point</h3>${dl(['ac','dc','v','current','gross','net','power','sec','heat','cool','comp','drive'].map(k=>[metrics[k][0],metric(k)]))}<h3>First week</h3>${cards(['production','delivery','miss','cover','cut','energy'])}</div></div>`:analysis===1?basis():`<p>Each saved row retains its own settings. Records last until this page reloads.</p>${records.length?table(['Exercise','Setting','Result 1','Result 2','Case'],records.map(([i,r],j)=>{let [,k,,,u,w]=lessons[i];return [eid(i),fieldVal(k,r.a[k]),metrics[u][0]+' '+metric(u,r.values),metrics[w][0]+' '+metric(w,r.values),btn('restore:'+j,'Restore')]})):'<p>Choose an experiment and select Record case to compare runs here.</p>'}${row(btn('cases','Export cases'),btn('clear','Clear saved cases'))}`}`;
 if(tab===7)h=`<div class="key">Commercial case · constant dollars</div><h2>Hydrogen economics</h2>
 <p>Costs use sustainable production over a repeating day. They exclude the one-time bank fill. Change tariff, capital and operating days under Operations.</p>
 ${cards(['cost','annual','ghg','footprint'])}<div class="two"><section><h3>Cost per net kilogram</h3>
 ${[['Purchased electricity',v.electric],['Capital and fixed O&M',v.fixed],['Raw water',v.feed]].map(([t,x])=>`<div class="spread"><b>${t}</b><span>$${n(x,3)} · ${n(100*x/v.cost,1)}%</span></div><div style="background:#eaf0f2;margin:.45rem 0 1rem"><div style="height:14px;background:#007970;width:${100*x/v.cost}%"></div></div>`).join('')}
 <p class="call">Daily output is limited by production hours, customer demand and usable storage. First-week bank change is ${metric('delta')}.</p>${row(btn('lab:16','Try tariff experiment'),btn('tab:5','Edit case'))}</section>
 <section>${dl([['Capital basis','$'+n(a.capex,0)+'/kW'],['Installed cost','$'+n(a.capex*.02,2)+' million'],['Capital recovery factor',n(100*v.crf,2)+'%'],['Electricity price','$'+a.price+'/MWh'],['Site energy',metric('sec')],['Sustainable output',n(v.daily,1)+' kg/d'],['Operating days',a.days+' d/y'],['Power emissions factor',a.carbon+' g CO₂e/kWh']])}
 <p class="sub">Screening estimate only. Includes annualized capital at 8% over 20 years, 3% fixed maintenance and $1.50/m³ raw water. No oxygen credit, replacement allowance, delivery fleet, tax or construction financing. Emissions cover electricity only.</p></section></div>`;
 if(tab===8)h=`<h2>Resources</h2><div class="row"><a class="btn primary" href="../downloads/pem01/PEM01.xlsx" download>Engineering workbook</a>${btn('inputs','Case inputs CSV')+btn('week','Current week CSV')+btn('csv','Stream data CSV')+btn('analysis:1','Equations and assumptions')}</div><p>Workbook inputs start at the reference case. To reproduce your case, download Case inputs CSV and paste its 20 input values into Inputs B5 to B24. Percentages use the 0–100 scale. The workbook retains the reference experiments. The individual experiments each begin at their stated base.</p>
 <div class="grid">${Array.from({length:5},(_,j)=>`<article><h3>${['Electrochemistry','Water and heat','Product conditioning','Supply and storage','Cost and impact'][j]}</h3><div class="list">${lessons.slice(4*j,4*j+4).map((l,i)=>btn('lab:'+(4*j+i),lessonName(4*j+i))).join('')}</div></article>`).join('')}<article><h3>Public reference points</h3>
 <p><a href="https://www.energy.gov/cmei/fuels/technical-targets-proton-exchange-membrane-electrolysis">US DOE · PEM electrolysis targets</a></p><p><a href="https://www.airliquide.com/sites/airliquide.com/files/2021-01/brief-air-liquidehydrogen-becancour_61f1075935f45.pdf">Bécancour · Industrial scale example</a></p><p class="sub">These references provide context for scale and efficiency. All model inputs are illustrative.</p></article></div><p>PEM-01 V1.0 · Synthetic training model · ${view.renderer} · <a href="pem/THREE-LICENSE.txt">Three.js licence</a></p>`;
 pg.innerHTML='<div class="inner">'+h+'</div>';refresh()
}
function basis(){
 return `<p class="call">Educational screening model. Equipment geometry and instruments illustrate connections. The water pump skid and storage banks show common headers. Internal branches are simplified. The model does not establish operating limits, safe clearances or equipment specifications.</p>
 <div class="two"><section><h3>Electrolysis</h3><p>2 H₂O → 2 H₂ + O₂. Each mole of H₂ needs two moles of electrons. M = 2.01588 kg/kmol and F = 96,485.33212 C/mol.</p>
 <p>The AC boundary is the feeder at each transformer-rectifier. The efficiency includes internal fans. The roof exhaust carries AC minus DC to ambient air. Only stack heat enters the circulating water loop. DC power is counted once for each positive and return pair.</p>
 <p>AC (MW) = 5 × active trains × fractional load. DC = AC × rectifier efficiency. Cell voltage V = rated voltage − 0.24 × (1 − fractional load).</p><p>Gross H₂ (kg/h) = 1,000 × DC × Faradaic efficiency ÷ (${n(K,5)} × V). Current per train (kA) = 1,000 × DC ÷ (400 × V × active trains). Net H₂ = gross × recovery.</p>
 <h3>Water and energy</h3><p>Reaction water = ${n(ratio,5)} kg per kg gross H₂. Oxygen is the difference between reaction water and gross H₂. The W201–W204 rates include DI losses. This liquid leaves at an implicit stack outlet. It does not enter RO reject S103 or gas loss S303. Divide the combined DI demand by water recovery. Density is 1,000 kg/m³.</p>
 <p>Stack heat (MW) = DC − 0.0394 × gross H₂. Circulation (m³/h) = heat × 3,600 ÷ (4.18 × temperature rise). This HHV approximation excludes other cooling users.</p></section>
 <section><h3>Product finishing</h3><p>The product header starts at 25 bar(a). Three ideal-gas stages return to 303.15 K between stages. With k = 1.4, r = discharge pressure ÷ 25 and R = 8.31446 ÷ M, compression (kWh/kg) = 3kRT × [r^((k−1)/(3k)) − 1] ÷ [(k−1) × efficiency × 3,600]. Real-gas corrections are excluded.</p>
 <p>Site kW = rectifier kW + net H₂ × (compression + finishing) + 2.2 × raw m³/h + 0.16 × cooling m³/h. Specific energy uses net product.</p>
 <h3>Dispatch</h3><p>Every 15 minutes, the bank adds (production − delivery) × 0.25 kg when rates are in kg/h. The bank starts half full. Delivery cannot exceed available mass. Full storage reduces production by duty cycling. Idle power is omitted. Pressure and usable mass are independent inputs.</p>
 <p>For h producing hours, net rate Q, demand D and usable mass B, sustainable daily kg = min(hQ, hD + min[B, (24 − h)D]). Annual tonnes = daily kg × days ÷ 1,000.</p></section></div>`
}

function edit(k,x){
 result=solve({...result.a,[k]:x});if($('out-'+k))$('out-'+k).textContent=fieldVal(k,x);labUpdate();refresh()
}
function action(command){
 let [act,key]=command.split(':'),i=Number(key);
 if(act==='tab'){if(i===0)show();else{if(i===2)diagram=1;if(i===6)analysis=0;selectTab(i)}}
 else if(act==='unit'||act==='area'||act==='all')show(act,key||'');
 else if(act==='feeder'){show('unit',key,true,'feeder-'+key);view.cmd('rear')}
 else if(act==='detail'){show('all','',true,key?'joint-'+key:'stacks');view.cmd('detail',key)}
 else if(act==='trace'){show('line',key);if($('flow').getAttribute('aria-pressed')!=='true')view.cmd('flow')}
 else if(act==='lab')experiment(i);
 else if(act==='locate'||act==='context'){if(document.querySelector('main.expanded'))action('expand');let id=lessons[ex][3];view.select(act==='locate'?'unit':'area',act==='locate'?id:g.units[id].area);refresh()}
 else if(act==='labinfo')inspect(lessons[ex][3]);
 else if(act==='close'){closeSide();if(tab===3){$('streamSelect').value='';highlight()}if(!tab)routeTo(['line','unit'].includes(view.mode)?view.mode+'-'+view.key:'plant')}
 else if(act==='custom'&&savedCase){
  pause();({result,step,frac}=savedCase);savedCase=null;customCase=true;backLab=-1;
  scope='all';filter='';sheet=true;selectTab(3);refresh()
 }
 else if(act==='resume')experiment(backLab,true);
 else if(act==='expand'){$('side').querySelector('.mobile').textContent=document.querySelector('main').classList.toggle('expanded')?'Restore':'Expand'}
 else if(act==='pid'||act==='drawing'){diagram=i+(act==='pid'?1:0);selectTab(2)}
 else if(act==='try'||act==='baseline'){let [,k,v]=lessons[ex];edit(k,act==='try'?v:ref.a[k])}
 else if(act==='matrix'||act==='list'){if(key){scope='all';filter=''}sheet=act==='matrix';selectTab(3);if(key){$('streamSelect').value=key;inspectLine(key)}}
 else if(act==='editFlow'){
  const selected=key?link(key):side==='line'?link(line):null;
  const s=selected&&adjustable(selected)?selected:visibleStreams().find(adjustable);
  if(s)openFlow(s)
 }
 else if(act==='stream'){inspectLine(key);$('streamSelect').value=key}
 else if(act==='csv')exportStreams();
 else if(act==='inputs')csv('inputs',[['Parameter','Input','Units'],...Object.entries(fields).map(([k,[name,unit]])=>[name,result.a[k],unit])]);
 else if(act==='week'){let keys=Object.keys(result.design).concat(['previous','store','sold','short','spill']);csv('week',[['Start h','State',...keys.map(k=>k==='previous'?'Opening kg':k==='store'?'Closing kg':metrics[k].slice(0,2).join(' · '))],...result.week.map(q=>[q.i*.25,q.state,...keys.map(k=>q[k])])])}
 else if(act==='record'){records.push([ex,result]);labUpdate()}
 else if(act==='cases')csv('cases',[['Experiment',...Object.values(fields).map(f=>f.slice(0,2).join(' · ')),...Object.keys(metrics).filter(k=>result.values[k]!=null).map(k=>metrics[k].slice(0,2).join(' · '))],...records.map(([i,r])=>[lessonName(i),...Object.keys(fields).map(k=>r.a[k]),...Object.keys(metrics).filter(k=>r.values[k]!=null).map(k=>r.values[k])])]);
 else if(act==='analysis'||act==='compare'){analysis=act==='compare'?2:i;selectTab(6)}
 else if(act==='clear'){records=[];renderPage()}
 else if(act==='restore'){if(customCase){savedCase={result,step,frac};customCase=false}result=records[i][1];experiment(records[i][0],true)}
 else if(act==='print')window.print();
 else if(act==='findShort'){selectTab(5);action('short');$('notice').scrollIntoView({block:'nearest'})}
 else if(act==='short'){pause();let j=result.week.findIndex(q=>q.short>1e-6);$('notice').textContent=firstShortfall(result);if(j>=0){seek(j);chartKey='short';$('trend').value=chartKey;refresh()}}
 else if(act==='step'){pause();seek(step+frac+4);refresh()}
 else {view.cmd(act);if(location.hash.startsWith('#feeder-')&&['fit','front','top','side'].includes(act))routeTo('unit-'+view.key);if((location.hash==='#stacks'||location.hash.startsWith('#joint-'))&&['fit','top','front','side'].includes(act))routeTo('plant')}
}
document.addEventListener('click',e=>{
 let b=e.target.closest('[data-go]');if(b){action(b.dataset.go);return}
 let col=e.target.closest('[data-col]');if(col)return action('stream:'+col.dataset.col);
 let svg=e.target.closest('[data-chart]');if(!svg)return;
 let p=new DOMPoint(e.clientX,e.clientY).matrixTransform(svg.getScreenCTM().inverse()),x=Math.max(0,Math.min(1,(p.x-59)/292));
 if(svg.dataset.chart==='response')edit(lessons[ex][1],ticks[Math.round(x*(ticks.length-1))]);else{pause();seek(svg.dataset.chart==='stock'?Math.round(x*672):Math.round(x*671));refresh()}
});
document.addEventListener('input',e=>{
 let el=e.target;if(el.dataset.field){if(tab===5){customCase=true;savedCase=null;backLab=-1;document.querySelector('#page [data-go=resume]')?.remove();$('notice').textContent=''};edit(el.dataset.field,+el.value)}
 if(el.id==='time'){pause();seek(+el.value);refresh()}
 if(el.id==='search'){filter=el.value;if(side==='line'&&!visibleStreams().some(s=>s.id===line))action('close');streamTable()}
});
document.addEventListener('change',e=>{let {id,value}=e.target;
 if(id==='exercise')experiment(+value);if(id==='draw'){diagram=+value;renderPage()}
 if(id==='area'){if(value.startsWith('joint-'))action('detail:'+value.slice(6));else show(value?'area':'all',value)}if(id==='pick')show(value?'unit':'all',value);
 if(id==='trend'){chartKey=value;refresh()}
 if(id==='units'){unitMode=value;streamTable();updateInspector()}
 if(id==='streamGroup'){scope=value;filter=$('search').value='';if(side==='line')action('close');streamTable()}
 if(id==='streamSelect'){
  if(!value)return action('close');
  if(!visibleStreams().some(s=>s.id===value)){scope=$('streamGroup').value='all';filter=$('search').value='';streamTable()}
  inspectLine(value)
 }
});
$('run').onclick=()=>{
 if(running)return pause();
 if(step+frac>=672)seek(0);
 running=true;$('run').textContent='Pause';last=performance.now();refresh();
 timer=setInterval(()=>{
  const now=performance.now(),prev=step;
  seek(step+frac+(now-last)*+$('speed').value/1000);last=now;
  const end=step+frac>=672;
  if(end)pause();
  if(prev!==step||end)refresh();
  else{
   if(tab===3)updateStreams();else updateClock();
   if(side==='line')updateInspector();
   if(side==='unit'&&g.units[selected].metric==='store')setText($('unitVal'),unitValue(g.units[selected]));
   if(view.mode==='unit'&&g.units[view.key].metric==='store'&&$('note').querySelector('b'))setText($('note').querySelector('b'),unitValue(g.units[view.key]));
   if(tab===5||side==='lab'&&ex>=12&&ex<=15)updateInventoryReadouts()
  }
 },100)
};
$('rewind').onclick=()=>{pause();seek(0);refresh()};$('reset').onclick=()=>{pause();seek(0);if(side==='lab')experiment(ex);else{result=solve();backLab=-1;customCase=false;savedCase=null;document.querySelectorAll('[data-go=resume]').forEach(b=>b.remove());if(tab)renderPage();if(side==='line')inspectLine(line);refresh()}};
$('inspect').onclick=()=>{if(side==='unit'||side==='line')action('close');else if(side==='lab')action('labinfo');else if(view.mode==='line')show('line',view.key);else show('unit',selected)};
$('experiments').onclick=()=>experiment(backLab<0?0:backLab,backLab>=0);
$('fullscreen').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen().catch(()=>{});
for(let x of ['flow','tags','pipes'])$(x).onclick=()=>{view.cmd(x);refresh()};
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!editor.open){if(document.body.classList.contains('enlarged'))expandView(false);else if(side)action('close')}});
function route(){
 if(editor.open)editor.close()
 let h=location.hash.slice(1),id=h.split('-').slice(1).join('-');
 if(/^experiment-\d+$/.test(h)&&lessons[+id-1])experiment(+id-1);
 else if(h.startsWith('feeder-TR-')&&g.units[id])action('feeder:'+id);
 else if(/^area-[1-6]$/.test(h))show('area',id);
 else if(h.startsWith('unit-')&&g.units[id])show('unit',id);
 else if(h.startsWith('line-')&&link(id))action('trace:'+id);
 else if(h.startsWith('joint-')&&Object.hasOwn(pipeViews,id))action('detail:'+id);
 else if(h==='stacks')action('detail');
 else if(h==='streams')action('list');
 else if(h==='stream-table')action('matrix');
 else if(paths.indexOf(h)>0)selectTab(paths.indexOf(h));else show();
 refresh()
}
window.addEventListener('hashchange',route);route()
})();
