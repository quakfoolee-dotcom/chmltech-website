const spec=rigs[n],edu=FMHStudy[n],storeKey='fmh2:'+n+':',readBox=(k,df)=>get(storeKey+k,df),remember=(k,v)=>save(storeKey+k,v)
let scene,selected=0,rendering='3D',knobs=[],reader,scenario=0,seed=301,logbook=readBox('samples',[]),events=readBox('events',[]),session=[],sequence=[],trace=[],row=null,live=false,timer,mc=null,taskIndex=readBox('task',0),modeId='Guided',runNo=readBox('run',0),nonce=0
const short=(v,k=3)=>Number.isFinite(v)?(+v.toFixed(k)).toString():'—'
const initial=()=>spec.controls.map(c=>c[4]),blind=()=>modeId==='Challenge'
const choice=(a,i=0)=>a.map((x,j)=>`<option value="${j}" ${i===j?'selected':''}>${E(x)}</option>`).join('')
const action=(label,key,primary=false)=>`<button data-do="${key}" ${primary?'class="primary"':''}>${label}</button>`
const panes=['3D lab','Schematic','Equipment','Experiments','Analysis','Notebook','Report','Verification','Process Flow','P&ID']
function modeOptions(){return ['Guided','Independent','Challenge'].map(s=>`<option ${s===modeId?'selected':''}>${s}</option>`).join('')}
const benchmark=n===9?'<a href="h301.html" class="btn primary" target="_blank" rel="noopener">Open full H-301 V3.2.1</a>':''
function simulation(){
return `<section class="bench">
<div class="labtitle"><div><b>${L.id} · ${spec.tag} &nbsp; / &nbsp; ${spec.name}</b> ${benchmark}</div><div class="inline"><label>Mode <select id="mod">${modeOptions()}</select></label><label>Scenario <select id="preset"></select></label><label>Seed <input type="number" min="1" max="999999" value="${seed}" id="seed"></label></div></div>
<div class="subtabs">${[0,8,9,1,2,3,4,5,6,7].map(i=>`<button data-pane="${i}">${panes[i]}</button>`).join('')}</div>
<div id="desk" class="desk"><div>
<div class="tools" id="tools">${[['reset','Fit rig'],['front','Front'],['top','Top'],['left','Rotate left'],['right','Rotate right'],['less','−'],['more','+'],['pan','Pan'],['tags','Tags'],['structure','Frame'],['light','Night'],...(n>=5?[['cut','Cutaway'],['explode','Explode']]:[])].map(([k,t])=>`<button data-cam="${k}" aria-label="${k==='more'?'Zoom in':k==='less'?'Zoom out':t}">${t}</button>`).join('')}${action('Expand','expand')}</div>
<div class="stage" id="stage"><canvas aria-hidden="true"></canvas><canvas class="glass" tabindex="0" aria-label="Interactive 3D bench. Drag to orbit. Use left and right arrows to turn, plus and minus to zoom."></canvas><div class="labels"></div><span id="engine"></span></div><div id="schematic" hidden></div>
<p class="info" id="hint">Drag to rotate · Pinch or scroll to zoom · Select a tag to inspect</p>
${routeGuide()}<div id="meters" class="meters"></div>
${daq.controls()}<div class="tools operations"><button class="primary" id="run">Start</button>${action('Step','step')}${action('Reset run','reset')}<button id="keep">Record reading</button><span id="clock" class="pill"></span></div>
${historyPlots.markup()}${daq.ledger()}
<div id="decision"></div><p id="message" role="status"></p>
<div class="inspect"><div class="row"><label for="equipment">Equipment inspector</label><select id="equipment">${choice(spec.parts.map(p=>p[0]+' · '+p[1]))}</select></div><div id="inspection"></div><div class="tools" id="focusButtons"><button data-cam="focus">Focus</button><button data-cam="isolate">Isolate</button>${action('Equipment register','register')}</div></div>
</div><aside class="panel"><h3>Experiment controls</h3><div id="knobs"></div><div class="tools">${action(spec.action,'batch',true)}${action('Defaults','defaults')}</div><div id="planNote"></div><div id="presetNote"></div><details id="tune"><summary>Recorder settings</summary><div id="adjust"></div></details></aside></div>
<div id="below"></div><details class="runCharts" id="runPlots"><summary>Current run plots</summary><div id="runBody"></div></details><div id="workspace" hidden></div></section>`}
function eventLine(msg){
 daq.appendEvent(msg)
 if($('message'))$('message').textContent=msg
}
function data(){
 const [x,y,z,t]=knobs,r=row
 return {running:live,selected,span:n===9?z:null,beta:n===10?y:null,system:r?.system??null,measured:r?.measured??null,flow:n===10?r?.indicated??null:x,dp:n===10?(z===3?null:x*1000):r?.measured??null,meter:n===10?z:1,mass:r?.measured??null,rpm:y,watts:r?.measured??null,head:r?.head??null,velocity:x,diameter:n===9?y:(n===12&&blind() ? 0.7 : y),height:t,fluidized:n===12&&!!r&&x>=Engine.bed(y,z,t).umf}
}
function schematic(){
 let el=$('schematic')
 if(!el.querySelector('img'))el.innerHTML=`<figure><button class="zoom" onclick="enlarge(this)" aria-label="Enlarge equipment layout"><img src="../assets/${L.id}.svg" alt="${spec.name}"></button></figure><div class="tools">${spec.parts.map(([k,title],j)=>`<button data-part="${j}" title="${title}">${k}</button>`).join('')}</div>`
 el.querySelectorAll('[data-part]').forEach((b,j)=>b.setAttribute('aria-pressed',selected===j))
}
function inspectBench(i){
 selected=i;$('equipment').value=i
 let [tag,title,about,check]=spec.parts[i];$('inspection').innerHTML=`<p>${E(about)}</p><p class="muted">${E(check)}</p>`
 scene?.inspect(i);if(rendering==='Schematic')schematic()
}
function setCamera(cmd){
 let active=scene.action(cmd);for(let el of document.querySelectorAll('[data-cam]'))if(el.dataset.cam in active){el.setAttribute('aria-pressed',active[el.dataset.cam]);el.classList.toggle('pressed',active[el.dataset.cam])}
}
function setPanel(i){
 if(typeof location!=='undefined'&&i<2&&['#pfd','#pid'].includes(location.hash)){try{history.replaceState(null,'','#simulation')}catch{}}
 let work=$('workspace'),bench=i<2
 rendering=panes[i];if(bench&&i===1)schematic()
 $('runPlots').hidden=!bench;$('desk').hidden=$('below').hidden=!bench;work.hidden=bench
 $('stage').hidden=$('tools').hidden=$('focusButtons').hidden=i!==0;$('schematic').hidden=i!==1
 $('hint').textContent=i?'Select a tagged component to inspect its role. Schematic only, dimensions are illustrative.':'Drag to rotate · Pinch or scroll to zoom · Select a tag to inspect'
 for(let e of document.querySelectorAll('[data-pane]')){e.classList.toggle('active',+e.dataset.pane===i);e.setAttribute('aria-pressed',+e.dataset.pane===i)}
 if(bench){work.innerHTML='';paintBench();return}
 let title=`<div class="row"><h2>${panes[i]}</h2>${action('Back to 3D lab','back')}</div>${daq.panelStatus(i)}`
 if(i===2)work.innerHTML=title+`<p>Five inspection points on the ${spec.name.toLowerCase()}. Choose a tag to locate it in the 3D model.</p>`+spec.parts.map(([tag,name,d,q],j)=>`<article class="equip"><button data-find="${j}">${tag}</button><div><h3>${name}</h3><p>${d}</p><p class="sub">${q}</p></div></article>`).join('')+`<h3>Instrument and model ranges</h3>`+table(['Setting','Range','Unit'],spec.controls.map(([k,a,b,s,v,u,o])=>[k,o?o.join(' / '):a+' to '+b,u||'1']))
 if(i===3)work.innerHTML=title+`<p>Choose an investigation. The task appears below the bench in Guided mode. Use a fresh seed for independent measurements.</p>`+spec.tasks.map(([h,b,r],j)=>`<article class="equip"><button data-task="${j}">Task ${j+1}</button><div><h3>${h}</h3><p>${b}</p>${details('What you should find',E(r))}</div></article>`).join('')+`<div class="call">${E(L.task)}</div>`
 if(i===4)work.innerHTML=title+daq.analysisPanel()
 if(i===5)work.innerHTML=title+notebook()
 if(i===6)work.innerHTML=title+report()
 if(i===8||i===9){
 let code=(i===8?'PFD':'PID')+'-'+[301,302,303,305][n-9],src='../assets/'+code+'.svg',prompt=spec.prompt
 work.innerHTML=title+`<p>${prompt}</p>${routeGuide(true)}<figure class="drawing"><button class="zoom" onclick="enlarge(this)" aria-label="Enlarge ${code}"><img src="${src}" alt="${spec.name} · ${panes[i]} · ${code}"></button><figcaption class="info">${code} · Default teaching case. Select the drawing to enlarge. Values are independent of the live settings.</figcaption></figure><div class="actions"><a href="${src}" class="btn" download>Download SVG</a>${spec.parts.map(([tag,name],j)=>`<button data-find="${j}" title="Find ${name} in 3D">${tag}</button>`).join('')}</div><p>Choose an equipment tag to locate it on the 3D bench.</p>`
 }
 if(i===7){let tests=Engine.tests();work.innerHTML=title+`<div class="call">${tests.filter(t=>t[3]).length} of ${tests.length} built-in model checks passed. These checks cover synthetic teaching cases only.</div>`+table(['Model check','Calculated','Expected','Result'],tests.map(([a,b,c,d])=>[a,typeof b==='number'?short(b,6):b,typeof c==='number'?short(c,6):c,d?'Pass':'Review']))}
}
function slider(c,j,v,p){
 const [name,lo,hi,step,init,unit,options]=c,key=p+j
 return options?`<label class="toggle">${E(name)}<select id="${key}">${options.map((s,i)=>`<option value="${lo+i*step}" ${v===lo+i*step?'selected':''}>${s}</option>`).join('')}</select></label>`:`<div class="dial"><div class="row"><label for="${key}">${E(name)} ${E(unit)}</label><input aria-label="${E(name)} value" id="${key}n" type="number" min="${lo}" max="${hi}" step="${step}" value="${v}"></div><input id="${key}" type="range" min="${lo}" max="${hi}" step="${step}" value="${v}"></div>`
}
function meterLabels(){
 if(n!==10)return
 let fl=knobs[2]===3
 for(let id of ['d1','d1n'])$(id).disabled=fl
 let title=document.querySelector('label[for="d0"]')
 if(title)title.textContent=fl?'Float index':'Differential kPa'
}
function controls(){
 $('tune').hidden=true
 $('knobs').innerHTML=spec.controls.map((c,i)=>blind()&&spec.hidden.includes(i)?'':slider(c,i,knobs[i],'d')).join('')
 spec.controls.forEach((c,i)=>{
 let el=$('d'+i),numEl=$('d'+i+'n')
 if(!el)return
 function change(x){
 const old=knobs[i];el.value=x;knobs[i]=+el.value;meterLabels();if(numEl)numEl.value=knobs[i]
 let same=!finished&&(i===0||n===10&&(i===2||i===3))
 if(knobs[i]===old)return
 if(finished)fresh()
 liveTrace.tune(el,knobs,i,old,!same,c)
 }
 el.oninput=()=>change(el.value)
 if(numEl)numEl.onchange=()=>{if(!numEl.value||!numEl.validity.valid){numEl.value=knobs[i];$('message').textContent='Outside the allowed range or increment. Previous value retained.';return}change(numEl.value)}
 })
 meterLabels();$('planNote').textContent=spec.note
 $('presetNote').textContent=blind()?'Some source settings are hidden. Use the same seed for follow-up trials and defend your diagnosis in Report.':'While running, adjustments take effect at the next reading. Changes to fixed conditions start a separate series. Export the full trace from Notebook.'
}
function preset(){
 pause();knobs=Object.assign(initial(),spec.presets[scenario])
 if(blind()){
 let odd=seed%2
 if(n===9){knobs[3]=odd ? .045:.0015;knobs[4]=odd?40:-20}
 if(n===10){knobs[4]=odd?-3:5;knobs[5]=odd?30:-40}
 if(n===11)knobs[4]=odd?7:-5
 if(n===12){knobs[1]=odd ? .5:1.1;knobs[4]=odd?150:-200}

 }
 $('preset').innerHTML=choice(blind()?['Unknown condition']:spec.cases,scenario);$('preset').disabled=blind()
 controls();fresh();tick(true);eventLine('Run '+runNo+' ready. Preview only. Start or Step to acquire readings.')
}
let finished=false
function pause(){daq.halt();clearInterval(timer);live=false;liveTrace.apply();if($('run'))$('run').textContent='Start'}
function fresh(){daq.reset();
 liveTrace.reset();pause();finished=false;runNo++;remember('run',runNo)
 reader=Engine.make(n,knobs,seed,blind());trace=[];session=[];row=null;paintBench()
}
function decorate(r){return {run:runNo,mode:modeId,scenario:blind()?'Unknown':spec.cases[scenario],seed,...r}}
function tick(initial=false){
 liveTrace.apply()
 if(finished){fresh();eventLine('New manual run. Previous batch saved in Notebook.')}
 if(liveTrace.atLimit()){pause();paintBench();return}
 row=decorate(reader(knobs));trace.push(row);daq.acquire(initial);paintBench()
}
function keep(){daq.keep()}
function storeSamples(a){daq.store(a)}
function batch(){
 fresh();trace=Engine.batch(n,knobs,seed,blind()).map(decorate);session=trace.slice();row=trace.at(-1);finished=true
 knobs[0]=n===10?row.load:n===12?row.velocity:row.flow
 if(n===10)knobs[2]=row.meter
 controls();storeSamples(session);eventLine('Saved '+session.length+' observations in run '+runNo+'. Step begins a new manual run.');paintBench();setPanel(4)
}
function paintBench(){
 if(!$('desk')||!knobs.length)return
 $('meters').innerHTML=meters()
 $('clock').textContent=row?('Trial '+row.trial):'Awaiting sample'
 if(row)$('clock').textContent=liveTrace.label()+$('clock').textContent
 $('keep').disabled=!row||session.includes(row)
 $('decision').innerHTML=decision()
 if(rendering==='Schematic')schematic();else if(rendering==='3D lab'){
  const ports=n===9?'H is upstream of L.':n===10?(knobs[2]===3?'The float rises with flow. PDT-302 is offline.':knobs[2]===1?'H is upstream. L is at the Venturi throat.':'H is upstream of the orifice. L is downstream.'):n===12?'H is above the distributor. L is above the bed.':''
  $('hint').textContent='Drag to rotate · Pinch or scroll to zoom · Select a tag to inspect'+(ports?' · '+ports:'')
  scene?.update(data())
 }
 let task=spec.tasks[taskIndex]
 $('below').innerHTML=(modeId==='Guided'?`<div class="strip"><div class="row"><h3>${taskIndex+1} / 12 &nbsp; ${task[0]}</h3>${action('All investigations','tasks')}</div><p>${task[1]}</p><p class="info">Open Experiments to review the expected result.</p></div>`:`<div class="call">${E(L.task)}</div>`)
 historyPlots.draw();daq.render();syncRoutes()
 if($('runPlots').open)$('runBody').innerHTML=charts()
}
function meters(){
 let r=row||{},v=knobs
 let pairs=({9:[['Tap Δp · Pa',r.measured],['Reynolds',r.re],['Darcy f',r.observed,5]],10:[['Indicated · L/min',r.indicated],['Net mass · kg',r.measured],['Reference · L/min',r.reference]],11:[['Head · m',r.head],['Shaft · W',r.measured],['Apparent η · %',r.efficiency]],12:[['Bed Δp · Pa',r.measured],['Weight · Pa',r.weight],['Velocity · m/s',v[0]]]})[n]
 return pairs.map(([k,x,d])=>`<div>${k}<strong>${short(x,d??(Math.abs(x)>=100?1:3))}</strong></div>`).join('')
}
function issue(r){
 if(n===11&&(r.measured<=0||r.measured<r.hydraulic))return 'Check the power reading. Shaft input must cover hydraulic output. Excluded from peak ranking.'
 if(r.measured<=0)return 'Nonpositive reading. Preserve it and investigate the instrument zero.'
 return ''
}
function decision(){
 let r=row,txt=''
 if(!r)return '<p class="info">Step for a new observation at these settings.</p>'
 if(n===9)txt=regime(r)+' flow. '+(r.re>2300&&r.re<4000?'Do not infer roughness from the transition model.':'The pressure taps exclude fittings and return losses.')
 if(n===10)txt=meterName(r)+'. '+(r.meter===3?'The float index is dimensionless. The pressure channel and bore ratio are inactive.':'The differential is measured across the primary device. Permanent loss is unknown.')
 if(n===11)txt=duty(r)+' '+(r.free>65?'The free intersection lies beyond the 65 L/min test limit.':'Compare this test point with the free system duty.')
 if(n===12)txt=blind()?'Look for a sustained plateau. An offset can move the apparent crossing.':r.umf>1.2?'Onset above the sweep limit. This experiment cannot bracket it.':r.velocity<r.umf?'Fixed bed. Compare viscous and inertial resistance.':'Ideal suspension plateau. Bed expansion and carryover are outside the model.'
 return (issue(r)?'<div class="call orange">'+issue(r)+'</div>':'')+'<p class="info">'+txt+'</p>'
}
const regime=r=>r.re<=2300?'Laminar':r.re>=4000?'Turbulent':'Transitional'
const meterName=r=>['','Venturi','Orifice','Rotameter'][r.meter]
const duty=r=>Math.abs(r.head-r.system)<1e-6?'At free duty.':r.head<r.system?'Test point only. Pump head is insufficient for this system.':'Surplus head. Delivery at this flow requires additional resistance.'
function readings(a){
 let cols=({9:[['flow','Flow (L/min)'],['re','Re'],['measured','Δp (Pa)'],['observed','Darcy f',6],['type','Regime']],10:[['meter','Meter'],['load','kPa or index'],['seconds','Time (s)'],['measured','Net mass (kg)',5],['indicated','Indicated (L/min)'],['reference','Ref. (L/min)'],['cd','Apparent Cd',5],['error','Error (L/min)']],11:[['flow','Flow (L/min)'],['head','Pump (m)'],['system','System (m)'],['hydraulic','Water (W)'],['measured','Shaft (W)'],['efficiency','η (%)'],['state','Duty']],12:[['velocity','U (m/s)'],['measured','Bed Δp (Pa)'],['weight','Weight (Pa)'],['fixed','Fixed prediction (Pa)']]})[n]
 return table(['Run','Trial',...cols.map(c=>c[1]),'Quality flag'],a.map(r=>[r.run,r.trial,...cols.map(([k,,d])=>k==='meter'?meterName(r):k==='type'?regime(r):k==='state'?duty(r):short(r[k],d??(Math.abs(r[k])>=100?2:4))),issue(r)||'—']))
}
function charts(){
 let a=trace.slice(-160)
 if(!a.length)return '<p>Step or run the experiment to draw the first chart.</p>'
 const xy=(x,y,z)=>a.filter(r=>Number.isFinite(r[y])&&(!z||Number.isFinite(r[z]))).sort((a,b)=>a[x]-b[x]).map(r=>[r[x],r[y],r[z]])
 let first,second,desc
 if(n===9){
 first=plot('Tap differential (Pa)','Flow (L/min)',xy('flow','measured',blind()?null:'theory'),!blind())
 second=plot('Darcy friction factor','Reynolds number',xy('re','observed',blind()?null:'colebrook'),!blind())
 desc=blind()?'Blue shows readings and derived factors.':'Blue shows readings and derived factors. Orange shows the ideal Haaland-based drop and the Colebrook-based factor.'
 }else if(n===10){
 first=plot('Indicated flow (L/min)','Reference (L/min)',a.filter(r=>r.reference!=='').sort((a,b)=>a.reference-b.reference).map(r=>[r.reference,r.indicated,r.reference]))
 second=plot('Indicated minus reference (L/min)','Trial in run order',xy('trial','error'),false)
 desc='Orange is perfect agreement. Meter changes can produce steps in the trial sequence. Check the meter column before interpreting any slope.'
 }else if(n===11){
 first=plot('Head (m)','Test flow (L/min)',xy('flow','head','system'))
 second=plot('Apparent efficiency (%)','Test flow (L/min)',xy('flow','efficiency'),false)
 desc='Blue is pump head and dashed orange is system demand. The efficiency plot retains outliers for diagnosis.'
 }else{
 first=plot('Pressure (Pa)','Gas velocity (m/s)',xy('velocity','measured','weight'))
 second=blind()?plot('Indication minus weight (Pa)','Velocity (m/s)',a.map(r=>[r.velocity,r.measured-r.weight]),false):plot('Fixed-bed continuation (Pa)','Velocity (m/s)',xy('velocity','fixed','weight'))
 desc='Blue in the first chart shows the measured drop. The orange line marks effective weight per unit area.'+(blind()?'':' The fixed-bed curve above onset is hypothetical.')
 }
 return '<h3>Last '+a.length+' observations</h3><p class="info">'+desc+' Lines join recorded points for visual comparison.</p><div class="pair">'+first+second+'</div>'
}
function analysis(){
 const a=session,v=knobs
 let text=`<p>Run ${runNo} · Seed ${seed} · ${a.length} saved observations</p>`
 if(!a.length)return text+'<div class="call">Use '+spec.action+' or record readings. Only saved observations enter this analysis.</div>'
 let last=a.at(-1),bad=a.filter(issue).length
 if(bad)text+='<div class="call orange">'+bad+' flagged readings. Review the quality column before reporting.</div>'
 if(n===9){
 text+='<h3>Flow regime and friction</h3>'+table(['Regime','Count','Mean observed f','Mean absolute Δp error (Pa)'],['Laminar','Transitional','Turbulent'].map(k=>{
 let group=a.filter(r=>regime(r)===k)
 return [k,group.length,short(avg(group.map(r=>r.observed)),6),blind()?'—':short(avg(group.map(r=>Math.abs(r.residual))),2)]
 }))
 text+='<p>Each mean describes the sampled flows only. Estimate roughness from the turbulent range. Nonpositive differential readings have no reported friction factor.</p>'
 if(!blind()){
 let T=20,rho=1000*(1-(T+288.9414)/(508929.2*(T+68.12963))*(T-3.9863)**2),mu=2.414e-5*10**(247.8/(T+133.15))
 text+='<h3>Match the H-301 specimen</h3><p>At the same imposed flow, compare pressure drop in Pa. The first change isolates friction correlation. The next also changes water properties to H-301 at 20 °C. The last column is a calculation at the specified geometry. The full circuit may not deliver this flow or offer this exact pipe.</p>'+table(['L/min','Haaland','Colebrook','Colebrook at 20 °C'],a.slice(-16).map(r=>{
 let p=Engine.pipe(r.flow,r.bore,r.span,r.rough,rho,mu)
 return [r.flow,short(r.theory,2),short(r.theory*r.colebrook/r.factor,2),short(p.scale*p.colebrook,2)]
 }))+'<p>Last 16 saved points. Both methods use the laminar solution below transition. For a close match on H-301, select commercial steel, 15 mm bore, 2 m span, 20 °C, linear valve at 49% and 1375 rpm. The reference steady solution gives 12.004 L/min and about 2.747 kPa across the taps. Compare the 12 L/min row for Commercial steel here. The full circuit includes additional losses.</p>'
 }
 text+=benchmark
 }else if(n===10){
 text+='<h3>Compare calibration against collected mass</h3>'+table(['Meter','Valid trials','Mean error (L/min)','RMSE (L/min)','Mean apparent Cd','Index slope¹'],[1,2,3].map(m=>{
 let g=a.filter(r=>r.meter===m&&r.reference!=='')
 return [['','Venturi','Orifice','Rotameter'][m],g.length,short(avg(g.map(r=>r.error)),4),short(Math.sqrt(avg(g.map(r=>r.error**2))??NaN),4),short(avg(g.map(r=>r.cd)),5),m===3?short(avg(g.map(r=>r.reference/r.load)),4):'—']
 }))+'<p>Error is indicated minus reference flow. A negative error means under-reading. RMSE weights every saved trial equally. ¹ The float result is the mean reference flow per scale division in L/min. Compare residuals at a common collection time before assigning a cause.</p>'
 }else if(n===11){
 let best=a.filter(r=>!issue(r)).sort((a,b)=>b.efficiency-a.efficiency)[0]
 text+='<h3>Peak versus operating point</h3>'+table(['Quantity','Result'],[['Best valid tested flow (L/min)',short(best?.flow,1)],['Highest valid apparent efficiency (%)',short(best?.efficiency,3)],['Free intersection (L/min)',short(last.free,3)],['Additional head needed at last flow (m)',short(Math.max(0,last.system-last.head))],['Surplus at last flow (m)',short(Math.max(0,last.head-last.system))],...(blind()?[]:[['Ideal peak flow (L/min)',short(last.bep,2)]])])
 text+='<p>'+duty(last)+' A maximum among saved points is sensitive to spacing, scatter and bias. The dynamometer can map a pump separately from the stated delivery system.</p>'
 if(last.free>65||last.free<5)text+='<div class="call orange">Extrapolation only. The supplied curve does not establish an operating point in the tested range.</div>'
 else if(Math.min(...a.map(r=>r.flow))>last.free||Math.max(...a.map(r=>r.flow))<last.free)text+='<p>The recorded flows do not span the calculated intersection.</p>'
 }else{
 let sorted=[...a].sort((p,q)=>p.velocity-q.velocity),i=sorted.findIndex(r=>r.measured>=r.weight)
 let message=i<0?'No measured crossing within these observations.':!i?'First reading already at or above weight. No lower bracket.':sorted[i-1].velocity===sorted[i].velocity?'Repeat readings at one velocity straddle the threshold. No distinct bracket.':'First measured crossing between '+sorted[i-1].velocity+' and '+sorted[i].velocity+' m/s.'
 text+='<h3>Incipient suspension</h3><p>'+message+' Noise or offset can create a premature crossing. Check whether subsequent samples sustain a plateau.</p>'
 if(!blind()){
 let r=last,b=Engine.bed(r.diameter,r.voidage,r.height)
 text+=table(['Calculated quantity','Value'],[['Viscous coefficient (Pa·s/m²)',short(b.a,2)],['Inertial coefficient (kg/m⁴)',short(b.b,2)],['Weight per area (Pa)',short(r.weight,2)],['Onset (m/s)',short(r.umf,6)],['Last viscous term (Pa)',short(r.height*b.a*r.velocity,2)],['Last inertial term (Pa)',short(r.height*b.b*r.velocity**2,2)]])
 text+='<p>These terms describe a hypothetical fixed bed. Above onset the model limits the ideal differential to effective solids weight per area.</p>'
 if(r.umf>1.2)text+='<div class="call orange">Predicted onset exceeds the test range. No physical onset can be established by this sweep.</div>'
 }
 }
 return text+'<h3>Recorded observations</h3>'+readings(a)
}
function avg(values){let a=values.filter(Number.isFinite);return a.length?a.reduce((x,y)=>x+y,0)/a.length:null}

function notebook(){return daq.notebook()}
const reportFields=['Investigator and date','Objective and prediction','Apparatus, controls and test matrix','Risk review, holds and deviations','Results, units and uncertainty','Competing explanation and check','Recommendation and next test']
function report(){
 return `<p>${E(L.task)}</p><p role="alert" id="noteError">${noteWarning()}</p><div class="read">${reportFields.map((k,j)=>`<label class="report"><b>${k}</b><textarea data-report="${j}">${E(readBox('report'+j,''))}</textarea></label>`).join('')}<p><span id="reportCount">${logbook.length}</span> observations will be included. Notes save locally as you type.</p>${action('Download report','report',true)}</div>`
}
function exportData(rows,file){
 if(!rows.length){alert('Record a measurement first.');return}
 const keys=Array.from(new Set(rows.flatMap(r=>Object.keys(r))))
 download(file+'.csv','\ufeff'+[keys,...rows.map(r=>keys.map(k=>r[k]??''))].map(r=>r.map(v=>'"'+String(v).replaceAll('"','""')+'"').join(',')).join('\r\n'),'text/csv')
}
function operation(key){
 if(daq.handle(key))return
 switch(key){
 case 'whole':case 'recent':historyPlots.range(key==='recent');break
 case 'expand':{let b=$('desk').classList.toggle('expanded');document.querySelector('[data-do="expand"]').textContent=b?'Collapse':'Expand';break}
 case 'step':pause();tick();break
 case 'reset':fresh();eventLine('Run reset. Saved observations remain in Notebook.');break
 case 'defaults':pause();modeId='Guided';$('mod').value=modeId;scenario=0;seed=301;$('seed').value=seed;preset();break
 case 'batch':batch();break
 case 'back':setPanel(0);break
 case 'tasks':setPanel(3);break
 case 'register':setPanel(2);break
 case 'csv':exportData(logbook,'notebook');break
 case 'current':exportData(session,'run');break
 case 'trace':exportData(liveTrace.all(),'trace');break
 case 'report':download('report.txt',L.id+' · '+L.title+'\n\n'+reportFields.map((h,i)=>h+'\n'+readBox('report'+i,'')).join('\n\n')+'\n\nRecorded observations\n'+JSON.stringify(logbook,null,2)+'\n\nControl changes\n'+JSON.stringify(daq.log(),null,2)+'\n\nEvent log\n'+JSON.stringify(events,null,2),'text/plain');break
 }
 if(['tasks','register','batch','back'].includes(key))document.querySelector('.subtabs').scrollIntoView({block:'nearest'})
}
function setup(){daq.bind();
 $('runPlots').ontoggle=()=>{if($('runPlots').open)$('runBody').innerHTML=charts()}
 $('mod').onchange=()=>{pause();modeId=$('mod').value;scenario=0;preset();setPanel(0)}
 $('preset').onchange=()=>{pause();scenario=+$('preset').value;preset();setPanel(0)}
 $('seed').onchange=()=>{if(!$('seed').validity.valid||!$('seed').value){$('seed').value=seed;return}pause();seed=+$('seed').value;if(blind())preset();else{fresh();eventLine('New seed. Step to acquire a sample.')}setPanel(0)}
 $('equipment').onchange=()=>inspectBench(+$('equipment').value)
 $('run').onclick=()=>{if(live){pause();paintBench();return}if(finished)fresh();if(liveTrace.atLimit())return;live=true;$('run').textContent='Pause';daq.begin()}
 $('keep').onclick=keep
 $('schematic').onkeydown=e=>{if(['Enter',' '].includes(e.key)&&e.target.closest('[data-part]')){e.preventDefault();inspectBench(+e.target.closest('[data-part]').dataset.part)}}
 let lab=view.querySelector('.bench')
 lab.oninput=e=>{let id=e.target.dataset.report;if(id!==undefined)remember('report'+id,e.target.value)}
 lab.onclick=e=>{
 let a=e.target.closest('[data-cam],[data-pane],[data-do],[data-part],[data-find],[data-task]');if(!a)return;let d=a.dataset
 if(d.cam)setCamera(d.cam)
 if(d.pane!==undefined){setPanel(+d.pane);if(['#pfd','#pid'].includes(location.hash)||+d.pane>=8){try{history.replaceState(null,'',+d.pane===8?'#pfd':+d.pane===9?'#pid':'#simulation')}catch{}}}
 if(d.do)operation(d.do)
 if(d.part!==undefined)inspectBench(+d.part)
 if(d.find!==undefined){setPanel(0);setCamera('reset');$('stage').scrollIntoView({block:"center"});inspectBench(+d.find);setCamera('focus')}
 if(d.task!==undefined){document.querySelector('.subtabs').scrollIntoView();taskIndex=+d.task;remember('task',taskIndex);if(modeId!=='Guided'){modeId='Guided';$('mod').value=modeId;scenario=0;preset()}setPanel(0);eventLine(spec.tasks[taskIndex][1])}
 }
 rendering='3D lab'
 if(!knobs.length)preset()
 else{ $('preset').innerHTML=choice(blind()?['Unknown condition']:spec.cases,scenario);$('preset').disabled=blind();controls()}
 scene=mountBench($('stage'),n,spec.parts,inspectBench,data());$('engine').textContent=scene.renderer;inspectBench(selected);setCamera('reset');setPanel(0)
}
function stop(){pause();scene?.destroy();scene=null}
function download(name,text,mime){let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type:mime}));a.download=L.id+'_V2_'+name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)}


const daq=createDAQ()

// Keep a back-forward cache entry usable. Release the rig for discarded pages.
function releaseLab(){
 if(!scene&&!live)return
 const host=document.getElementById('stage')
 try{stop()}finally{
  if(host)for(const c of host.querySelectorAll('canvas')){c.width=0;c.height=0}
 }
}
window.addEventListener('pagehide',event=>{if(!event.persisted)releaseLab()})
