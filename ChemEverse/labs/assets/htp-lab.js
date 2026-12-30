const spec=rigs[n],edu=HTPStudy[n],storeKey='htp2:'+n+':',readBox=(k,df)=>get(storeKey+k,df),remember=(k,v)=>save(storeKey+k,v)
let scene,selected=0,rendering='3D',knobs=[],reader,scenario=0,seed=301,logbook=readBox('samples',[]),events=readBox('events',[]),session=[],sequence=[],trace=[],row=null,live=false,timer,mc=null,taskIndex=readBox('task',0),modeId='Guided',runNo=readBox('run',0),nonce=0
const short=(v,k=3)=>Number.isFinite(v)?(+v.toFixed(k)).toString():'—'
const initial=()=>spec.controls.map(c=>c[4]),blind=()=>modeId==='Challenge'
const choice=(a,i=0)=>a.map((x,j)=>`<option value="${j}" ${i===j?'selected':''}>${E(x)}</option>`).join('')
const action=(label,key,primary=false)=>`<button data-do="${key}" ${primary?'class="primary"':''}>${label}</button>`
const panes=['3D lab','Schematic','Equipment','Experiments','Analysis','Notebook','Report','Verification','Process Flow','P&ID']
function modeOptions(){return ['Guided','Independent','Challenge'].map(s=>`<option ${s===modeId?'selected':''}>${s}</option>`).join('')}
const benchmark=''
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
 const [a,b,c,d,e]=knobs,r=row
 return {running:live,selected,hot:c,cold:d,loss:blind()?null:knobs[5],solid:r?.solid??null,measured:r?.measured??null,flux:n===13?a:d,thickness:b,re:a,bore:c,thi:a,tho:r?.tho??null,tci:b,tco:r?.tco??null,delivered:r?.delivered??null,counter:e,seconds:a}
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
 let code=(i===8?'PFD':'PID')+'-'+(n+388),src='../assets/'+code+'.svg',prompt=spec.prompt
 work.innerHTML=title+`<p>${prompt}</p>${routeGuide(true)}<figure class="drawing"><button class="zoom" onclick="enlarge(this)" aria-label="Enlarge ${code}"><img src="${src}" alt="${spec.name} · ${panes[i]} · ${code}"></button><figcaption class="info">${code} · Default teaching case. Select the drawing to enlarge. Values are independent of the live settings.</figcaption></figure><div class="actions"><a href="${src}" class="btn" download>Download SVG</a>${spec.parts.map(([tag,name],j)=>`<button data-find="${j}" title="Find ${name} in 3D">${tag}</button>`).join('')}</div><p>Choose an equipment tag to locate it on the 3D bench.</p>`
 }
 if(i===7){let tests=Engine.tests();work.innerHTML=title+`<div class="call">${tests.filter(t=>t[3]).length} of ${tests.length} built-in model checks passed. These checks cover synthetic teaching cases only.</div>`+table(['Model check','Calculated','Expected','Result'],tests.map(([a,b,c,d])=>[a,typeof b==='number'?short(b,6):b,typeof c==='number'?short(c,6):c,d?'Pass':'Review']))}
}
function slider(c,j,v,p){
 const [name,lo,hi,step,init,unit,options]=c,key=p+j
 return options?`<label class="toggle">${E(name)}<select id="${key}">${options.map((s,i)=>`<option value="${lo+i*step}" ${v===lo+i*step?'selected':''}>${s}</option>`).join('')}</select></label>`:`<div class="dial"><div class="row"><label for="${key}">${E(name)} ${E(unit)}</label><input aria-label="${E(name)} value" id="${key}n" type="number" min="${lo}" max="${hi}" step="${step}" value="${v}"></div><input id="${key}" type="range" min="${lo}" max="${hi}" step="${step}" value="${v}"></div>`
}
function controls(){
 $('tune').hidden=true
 $('knobs').innerHTML=spec.controls.map((c,i)=>blind()&&spec.hidden.includes(i)?'':slider(c,i,knobs[i],'d')).join('')
 spec.controls.forEach((c,i)=>{
 let el=$('d'+i),numEl=$('d'+i+'n')
 if(!el)return
 function change(x){
 const old=knobs[i];el.value=x;knobs[i]=+el.value;if(numEl)numEl.value=knobs[i]
 let same=!finished&&i===Engine.axis[n]
 if(knobs[i]===old)return
 if(finished)fresh()
 liveTrace.tune(el,knobs,i,old,!same,c)
 }
 if(i===0&&numEl)numEl.onblur=()=>{numEl.value=knobs[0]}
 el.oninput=()=>change(el.value)
 if(numEl)numEl.onchange=()=>{if(!numEl.value||!numEl.validity.valid){numEl.value=knobs[i];$('message').textContent='Outside the allowed range or increment. Previous value retained.';return}change(numEl.value)}
 })
 $('planNote').textContent=spec.note
 $('presetNote').textContent=blind()?'Some source settings are hidden. Use the same seed for follow-up trials and defend your diagnosis in Report.':'While running, adjustments take effect at the next reading. Changes to fixed conditions start a separate series. Export the full trace from Notebook.'
}
function preset(){
 pause();knobs=Object.assign(initial(),spec.presets[scenario])
 if(blind()){
 let odd=seed%2
 if(n===13){knobs[2]=odd?1.5:2;knobs[3]=odd?0.007:0.003;knobs[4]=odd?0.5:-0.5}
 if(n===14)knobs[4]=odd?0.4:-0.3
 if(n===15){knobs[5]=odd?8:3;knobs[7]=odd?-0.3:0.4}
 if(n===16){knobs[1]=odd?100:60;knobs[4]=odd?45:15;knobs[5]=odd?0.2:-0.2}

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
 const advance=liveTrace.apply()
 if(finished){fresh();eventLine('New manual run. Previous batch saved in Notebook.')}
 if(liveTrace.atLimit()){pause();paintBench();return}
 if(n===16&&live&&advance){
 if(knobs[0]>=600){pause();paintBench();return}
 knobs[0]=Math.min(600,knobs[0]+5);$('d0').value=knobs[0];if(document.activeElement!==$('d0n'))$('d0n').value=knobs[0]
 }
 row=decorate(reader(knobs));trace.push(row);daq.acquire(initial);paintBench()
}
function keep(){daq.keep()}
function storeSamples(a){daq.store(a)}
function batch(){
 fresh();trace=Engine.batch(n,knobs,seed,blind()).map(decorate);session=trace.slice();row=trace.at(-1);finished=true
 knobs[Engine.axis[n]]=row[xkey]
 controls();storeSamples(session);eventLine('Saved '+session.length+' observations in run '+runNo+'. Step begins a new manual run.');paintBench();setPanel(4)
}
function paintBench(){
 if(!$('desk')||!knobs.length)return
 $('meters').innerHTML=meters()
 $('clock').textContent=row?('Trial '+row.trial):'Awaiting sample'
 if(row)$('clock').textContent=liveTrace.label()+$('clock').textContent
 $('keep').disabled=!row||session.includes(row)
 $('decision').innerHTML=decision()
 if(rendering==='Schematic')schematic();else if(rendering==='3D lab')scene?.update(data())
 let task=spec.tasks[taskIndex]
 $('below').innerHTML=(modeId==='Guided'?`<div class="strip"><div class="row"><h3>${taskIndex+1} / 12 &nbsp; ${task[0]}</h3>${action('All investigations','tasks')}</div><p>${task[1]}</p><p class="info">Open Experiments to review the expected result.</p></div>`:`<div class="call">${E(L.task)}</div>`)
 historyPlots.draw();daq.render();syncRoutes()
 if($('runPlots').open)$('runBody').innerHTML=charts()
}
function meters(){
 let r=row||{}
 let pairs=({13:[['Drop · K',r.measured],['R″ · m² K/W',r.resistance,6],['k app · W/(m K)',r.apparent]],14:[['Rise · K',r.measured],['Film h · W/(m² K)',r.h],['Nusselt',r.nu]],15:[['Core · kW',r.qh],['User · kW',r.measured],['Gap · kW',r.gap]],16:[['Probe · °C',r.measured],['Elapsed · s',r.seconds],['Excess ratio',r.excess,5]]})[n]
 return pairs.map(([k,x,d])=>`<div>${k}<strong>${short(x,d??3)}</strong></div>`).join('')
}
function issue(r){
 let a=[]
 if(n===16&&r.bi!==''&&r.bi>=.1)a.push('Bi ≥ 0.1. Illustrative extrapolation only. Do not infer a uniform solid temperature.')
 if(n===16&&r.excess<=0)a.push('Nonpositive excess. Excluded from the logarithmic fit.')
 if(n===16&&r.excess>1)a.push('Probe above initial temperature. Inspect zero and scatter.')
 if(n!==16&&r.measured<=0)a.push(n===13?'Nonpositive drop. Review the raw resistance before accepting the fit.':'Nonpositive indication. Inversion or relative comparison withheld.')
 if(n===15&&r.measured>r.qh+1e-8)a.push('Delivery exceeds core duty. Check the measurement boundary and instrument.')
 let diff=n===16?r.measured-20:n===15?r.delivered-r.tci:r.measured
 if(r.noise>0&&diff>0&&diff<=3*r.noise)a.push('Signal within three noise standard deviations of zero.')
 return a.join(' ')
}
function decision(){
 if(!row)return '<p class="info">Step for a new observation at these settings.</p>'
 let r=row,txt=({13:'Compare the inferred conductivity with a fit across several thicknesses.',14:'A small wall rise makes inversion sensitive to sensor bias. Check the sweep slope.',15:(r.measured>=15?'At or above':'Below')+' the 15 kW target on this reading. Verify the uncertainty margin before acceptance.',16:blind()?'The film coefficient is unknown. Uniformity requires an independent Biot check.':'Bi = '+short(r.bi,6)+'. '+(r.bi<.1?'Lumped screening criterion met. ':'')+'Distinguish the probe from the specimen.'})[n]
 return (issue(r)?'<div class="call orange">'+issue(r)+'</div>':'')+'<p class="info">'+txt+'</p>'
}
function readings(a){
 let cols=({13:[['thickness','L (mm)'],['flux','Flux (W/m²)'],['measured','Drop (K)'],['resistance','R″ (m² K/W)'],['apparent','k app (W/(m K))']],14:[['re','Re'],['pr','Pr'],['measured','Rise (K)'],['h','h (W/(m² K))'],['nu','Nu']],15:[['hot','Hot (kg/s)'],['tho','Hot out (°C)'],['tco','Core cold (°C)'],['delivered','User (°C)'],['qh','Core (kW)'],['measured','User (kW)'],['mismatch','Gap (%)']],16:[['seconds','Time (s)'],['solid','Solid (°C)'],['measured','Probe (°C)'],['excess','Excess ratio'],['bi','Bi']]})[n]
 return table(['Run','Trial',...cols.map(c=>c[1]),'Quality flag'],a.map(r=>[r.run,r.trial,...cols.map(([k])=>short(r[k],k==='resistance'?7:5)),issue(r)||'—']))
}
const xkey={13:'thickness',14:'re',15:'hot',16:'seconds'}[n],xlabel={13:'Thickness (mm)',14:'Reynolds number',15:'Hot flow (kg/s)',16:'Elapsed time (s)'}[n]
function coords(a){
 if(n===13)return a.map(r=>[r.thickness/1000,r.resistance])
 if(n===14)return a.filter(r=>r.nu>0).map(r=>[Math.log(r.re),Math.log(r.nu/r.pr**.4)])
 if(n===16)return a.filter(r=>r.excess>0).map(r=>[r.seconds,Math.log(r.excess)])
 return a.map(r=>[r.hot,r.gap])
}
function charts(){
 let a=trace.slice(-160).sort((p,q)=>p[xkey]-q[xkey])
 if(!a.length)return '<p>Step or run the experiment to draw the first chart.</p>'
 let compare=n===15||!blind(),ref=n===15?'qh':n===16?'solid':'theory'
 let first=plot(['Drop (K)','Wall rise (K)','Delivered heat (kW)','Probe (°C)'][n-13],xlabel,a.map(r=>[r[xkey],r.measured,r[ref]]),compare)
 let second=plot(['Area resistance (m² K/W)','ln(Nu / Pr⁰·⁴)','Core − delivered (kW)','ln(excess ratio)'][n-13],n===13?'Thickness (m)':n===14?'ln(Re)':xlabel,coords(a),false)
 let desc=compare?' Orange shows '+(n===15?'core duty.':n===16?'the lumped solid temperature.':'the ideal difference.'):''
 return '<h3>Latest '+a.length+' trials</h3><p class="info">Blue shows observations and derived values.'+desc+' Lines connect samples in order of the horizontal variable. Analysis uses saved readings only.</p><div class="pair">'+first+second+'</div>'
}
function fit(p){
 if(new Set(p.map(t=>t[0])).size<2)return null
 const avg=k=>p.reduce((s,t)=>s+t[k],0)/p.length
 let x=avg(0),y=avg(1),xx=0,xy=0
 for(let [u,v] of p){xx+=(u-x)**2;xy+=(u-x)*(v-y)}
 let m=xy/xx,b=y-m*x,ss=p.reduce((s,[u,v])=>s+(v-b-m*u)**2,0)
 return {m,b,se:p.length>2?Math.sqrt(ss/(p.length-2)/xx):null}
}
function analysis(){
 const a=session.slice().sort((p,q)=>p[xkey]-q[xkey])
 let text=`<p>Run ${runNo} · Seed ${seed} · ${a.length} saved observations</p>`
 if(!a.length)return text+'<div class="call">Use '+spec.action+' or record readings. Only saved observations enter this analysis.</div>'
 const p=coords(a),f=fit(p),r=a.at(-1)
 let flags=a.filter(issue).length
 if(flags)text+='<div class="call orange">'+flags+' flagged readings. Inspect the quality column before accepting a result.</div>'
 if(n===15){
 const pass=a.findIndex(r=>r.measured>=15),up=a[pass],prev=a[pass-1],gaps=a.filter(r=>r.measured>=15).length
 text+='<h3>Delivery at the user boundary</h3><p>'+gaps+' of '+a.length+' readings reach 15 kW. '+(!up?'No observed delivery meets the target.':(prev&&prev.hot<up.hot?'First observed crossing between '+short(prev.hot)+' and '+short(up.hot)+' kg/s.':'Lowest sampled flow meeting the target is '+short(up.hot)+' kg/s.'))+' A single reading cannot certify a guarantee. Check repeats, sensor bias and the agreed test conditions.</p>'
 text+='<h3>Highest sampled hot flow · '+short(r.hot)+' kg/s</h3>'+table(['Core calculation','Value'],[['Flow arrangement',r.counter?'Counterflow':'Parallel'],['Effectiveness',short(r.eff,6)],['NTU',short(r.ntu,6)],['End differences (K)',short(r.d1,6)+' and '+short(r.d2,6)],['Log mean (K)',short(r.lmtd,6)],['Hot duty / log mean (kW/K)',short(r.qh/r.lmtd,6)],['Delivered margin (kW)',short(r.measured-15)],['Margin less twice random σ (kW)',short(r.measured-15-2*4.18*r.cold*r.noise)]])
 text+='<p>The last margin includes random probe scatter only. It excludes uncorrected bias. Pair the core temperatures before the delivery loss. Never combine the delivered duty and the core log mean to diagnose fouling.</p>'
 }else{
 text+='<h3>'+({13:'Area resistance versus thickness',14:'Log transfer versus log Reynolds number',16:'Log excess versus time'})[n]+'</h3><p>'+p.length+' included, '+(a.length-p.length)+' excluded. '+(n===13?'The fit retains signed differences. Nonpositive readings cannot yield a physical apparent conductivity.':'A logarithm requires a positive argument. Exclusions can bias the fit.')+'</p>'
 if(!f)text+='<div class="call">Record two distinct valid horizontal values or use the full sweep.</div>'
 else{
 let label=n===13?'Conductivity (W/(m K))':n===14?'Power law coefficient':'Apparent time constant (s)',value=n===13?(f.m>0?1/f.m:null):n===14?Math.exp(f.b):f.m<0?-1/f.m:null
 text+=table(['Unweighted straight-line fit','Estimate'],[['Slope'+(n===13?' (m K/W)':n===16?' (1/s)':''),short(f.m,7)],['Intercept'+(n===13?' (m² K/W)':''),short(f.b,7)],['Slope standard error',short(f.se,7)],[label,short(value,6)]])
 if(!Number.isFinite(value))text+='<p>Inversion withheld. Check the slope sign and range.</p>'
 text+='<p>'+({13:'The intercept combines contact resistance and zero error divided by flux. Repeat at a second flux to separate them.',14:'The slope estimates the Reynolds exponent. Low rises amplify noise. Check whether the residuals widen as flow increases.',16:'Probe and solid time constants enter the indication symmetrically. A single history cannot reliably assign them. Use an independent probe calibration or vary the specimen length.'})[n]+' A slope standard error needs at least three readings and assumes independent equal-variance residuals in fit coordinates.</p>'
 if(n===16){
 const tau=q=>{let b=fit(q);return b&&b.m<0?short(-1/b.m,3):'—'}
 text+='<p>Early fit (0–120 s) · '+tau(p.filter(v=>v[0]<=120))+' s. Late fit (300–600 s) · '+tau(p.filter(v=>v[0]>=300))+' s.</p><p>'+(blind()?'The film coefficient is hidden. Screen uniformity independently.':r.bi>=.1?'Bi ≥ 0.1. These fits describe an extrapolated model only.':'The Biot screen passes. Check lag and the final signal before interpreting a fitted decay.')+'</p>'
 }
 }
 }
 return text+'<h3>Recorded observations</h3>'+readings(a)
}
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
 $('run').onclick=()=>{if(live){pause();paintBench();return}if(n===16&&knobs[0]>=600){knobs[0]=0;controls();fresh()}else if(finished)fresh();if(liveTrace.atLimit())return;live=true;$('run').textContent='Pause';daq.begin()}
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
