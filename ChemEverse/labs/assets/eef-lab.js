const spec=rigs[n],edu=EEFStudy[n],storeKey='eef2:'+n+':',readBox=(k,df)=>get(storeKey+k,df),remember=(k,v)=>save(storeKey+k,v)
let scene,selected=0,rendering='3D',knobs=[],reader,scenario=0,seed=301,logbook=readBox('samples',[]),events=readBox('events',[]),session=[],sequence=[],trace=[],row=null,live=false,timer,mc=null,taskIndex=readBox('task',0),modeId='Guided',runNo=readBox('run',0),nonce=0
const short=(v,k=3)=>Number.isFinite(v)?(+v.toFixed(k)).toString():'—'
const initial=()=>spec.controls.map(c=>c[4]),blind=()=>modeId==='Challenge'
const choice=(a,i=0)=>a.map((x,j)=>`<option value="${j}" ${i===j?'selected':''}>${E(x)}</option>`).join('')
const action=(label,key,primary=false)=>`<button data-do="${key}" ${primary?'class="primary"':''}>${label}</button>`
const panes=['3D lab','Schematic','Equipment','Experiments','Analysis','Notebook','Report','Verification','Process Flow','P&ID']
function modeOptions(){return ['Guided','Independent','Challenge'].map(s=>`<option ${s===modeId?'selected':''}>${s}</option>`).join('')}
function simulation(){
return `<section class="bench">
<div class="labtitle"><div><b>${L.id} · ${spec.tag} &nbsp; / &nbsp; ${spec.name}</b></div><div class="inline"><label>Mode <select id="mod">${modeOptions()}</select></label><label>Scenario <select id="preset"></select></label><label>Seed <input type="number" min="1" max="999999" value="${seed}" id="seed"></label></div></div>
<div class="subtabs">${[0,8,9,1,2,3,4,5,6,7].map(i=>`<button data-pane="${i}">${panes[i]}</button>`).join('')}</div>
<div id="desk" class="desk"><div>
<div class="tools" id="tools">${[['reset','Fit rig'],['front','Front'],['top','Top'],['left','Rotate left'],['right','Rotate right'],['less','−'],['more','+'],['pan','Pan'],['tags','Tags'],['structure','Frame'],['light','Night'],...([2,4,1].includes(n)?[['cut','Cutaway'],['explode','Explode']]:[])].map(([k,t])=>`<button data-cam="${k}" aria-label="${k==='more'?'Zoom in':k==='less'?'Zoom out':t}">${t}</button>`).join('')}${action('Expand','expand')}</div>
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
 return {running:live,selected,sample:row?runNo+'-'+row.trial:null,flow:knobs[0],dp:row?.measured??null,guard:!!knobs[2],load:row?.measured??null,trip:!!knobs[3],records:!!knobs[4],spill:!!knobs[6],ref:knobs[0],indicated:row?.measured??null,current:row?.current??null,mass:row?.mass??knobs[1],tin:row?.tin??20,tout:row?.tout??20+knobs[0],duty:row?.measured??null}}
function schematic(){
 let old=document.activeElement?.closest('#schematic [data-part]')?.dataset.part
 $('schematic').innerHTML=rigSVG(n,data())
 if(old!=null)$('schematic').querySelector('[data-part="'+old+'"]')?.focus({preventScroll:true})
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
 $('hint').textContent=i?'Select a tagged component to inspect its role. Schematic only, dimensions are illustrative.':'Drag to rotate · Pinch or scroll to zoom · Select a tag to inspect · '+["Arrows follow the water loop. H is upstream of L.", "The review flash marks an evidence check. No flow or motor operation is simulated.", "Gold dots trace transmitter data to the readout. Both pressure taps are static.", "Arrows follow the water loop. Circulation and inlet reset are external."][n-1]
 for(let e of document.querySelectorAll('[data-pane]')){e.classList.toggle('active',+e.dataset.pane===i);e.setAttribute('aria-pressed',+e.dataset.pane===i)}
 if(bench){work.innerHTML='';paintBench();return}
 let title=`<div class="row"><h2>${panes[i]}</h2>${action('Back to 3D lab','back')}</div>${daq.panelStatus(i)}`
 if(i===2)work.innerHTML=title+`<p>Five inspection points on the ${spec.name.toLowerCase()}. Choose a tag to locate it in the 3D model.</p>`+spec.parts.map(([tag,name,d,q],j)=>`<article class="equip"><button data-find="${j}">${tag}</button><div><h3>${name}</h3><p>${d}</p><p class="sub">${q}</p></div></article>`).join('')+`<h3>Instrument and model ranges</h3>`+table(['Setting','Range','Unit'],spec.controls.map(([k,a,b,s,v,u,o])=>[k,o?o.join(' / '):a+' to '+b,u||'1']))
 if(i===3)work.innerHTML=title+`<p>Choose an investigation. The task appears below the bench in Guided mode. Use a fresh seed for independent measurements.</p>`+spec.tasks.map(([h,b,r],j)=>`<article class="equip"><button data-task="${j}">Task ${j+1}</button><div><h3>${h}</h3><p>${b}</p>${details('What you should find',E(r))}</div></article>`).join('')+`<div class="call">${E(L.task)}</div>`
 if(i===4)work.innerHTML=title+daq.analysisPanel()
 if(i===5)work.innerHTML=title+notebook()
 if(i===6)work.innerHTML=title+report()
 if(i===8||i===9){
 let code=(i===8?'PFD':'PID')+'-10'+n,src='../assets/'+code+'.svg',prompt=['','Trace the water from TK-101 through P-101, FT-101 and HV-101. Which two taps define the loss, and why is the valve outside the measured interval?','Compare the PI-102 indication with the imposed mock load. The ZS-102 test record is an independent input. Which missing checks would hold a case even with a large pressure margin?','The source imposes a pressure through MV-103. PI-103 and PT-103 see the same pressure. Which path carries a current and which carries pressure?','Follow the water from TK-104 past FT-104 and both temperature probes. Which system boundary must remove the energy supplied by EH-104?'][n]
 work.innerHTML=title+`<p>${prompt}</p>${routeGuide(true)}<figure class="drawing"><button class="zoom" onclick="enlarge(this)" aria-label="Enlarge ${code}"><img src="${src}" alt="${spec.name} · ${panes[i]} · ${code}"></button><figcaption class="info">${code} · Default teaching case. Select the drawing to enlarge. Values are independent of the live settings.</figcaption></figure><div class="actions"><a href="${src}" class="btn" download>Download SVG</a>${spec.parts.map(([tag,name],j)=>`<button data-find="${j}" title="Find ${name} in 3D">${tag}</button>`).join('')}</div><p>Choose an equipment tag to locate it on the 3D bench. ${n===3?'AI-103 is the bench label for the current readout. MV-103 identifies the manifold.':n===2?'ZS-102 identifies the trip test point. The evidence path describes a record check only. The station has no simulated shutdown logic.':''}</p>`
 }
 if(i===7){let tests=Engine.tests();work.innerHTML=title+`<div class="call">${tests.filter(t=>t[3]).length} of ${tests.length} built-in model checks passed. These checks cover synthetic teaching cases only.</div>`+table(['Model check','Calculated','Expected','Result'],tests.map(([a,b,c,d])=>[a,typeof b==='number'?short(b,6):b,typeof c==='number'?short(c,6):c,d?'Pass':'Review']))}
}
function slider(c,j,v,p){
 const [name,lo,hi,step,init,unit,options]=c,key=p+j
 return options?`<label class="toggle">${E(name)}<select id="${key}">${options.map((s,i)=>`<option value="${lo+i*step}" ${v===lo+i*step?'selected':''}>${s}</option>`).join('')}</select></label>`:`<div class="dial"><div class="row"><label for="${key}">${E(name)} ${E(unit)}</label><input aria-label="${E(name)} value" id="${key}n" type="number" min="${lo}" max="${hi}" step="${step}" value="${v}"></div><input id="${key}" type="range" min="${lo}" max="${hi}" step="${step}" value="${v}"></div>`
}
let recorder=[]
function controls(){
 let tune=[['Noise σ',0,.5,.005,0,'kPa'],['Offset',-3,3,.01,0,'kPa'],['Drift',-.05,.05,.001,0,'kPa/s'],['Lag',0,10,.5,0,'s']]
 $('tune').hidden=n===2||n===4||blind()
 for(let [p,cs,vs,id] of [['d',spec.controls,knobs,'knobs'],['z',tune,recorder,'adjust']]){
  $(id).innerHTML=cs.map((c,j)=>p==='d'&&n===3&&blind()&&[1,2,4].includes(j)?'':slider(c,j,vs[j],p)).join('')
  cs.forEach((c,j)=>{
   let el=$(p+j),numEl=$(p+j+'n');if(!el)return
   let change=val=>{
    const old=vs[j];el.value=val;vs[j]=+el.value;if(numEl)numEl.value=vs[j]
    if(vs[j]===old)return
    const separate=p==='z'||n===3&&[1,2,4].includes(j)||n===1&&j>0||n===4
    if(session[0]?.acquisition==='Batch')fresh()
    liveTrace.tune(el,vs,j,old,separate,c)
   }
   el.oninput=()=>change(el.value)
   if(numEl)numEl.onchange=()=>{if(!numEl.value||!numEl.validity.valid){numEl.value=vs[j];$('message').textContent='Value outside the permitted range or increment. Previous setting retained.';return}change(numEl.value)}
  })
 }
}
function preset(){
 pause();knobs=initial();let p=scenario
 recorder=[n===1?.05:n===3?.03:0,0,0,0]
 if(n===1)recorder=[[.05,0,0,0],[0,0,0,0],[0,.2,0,0],[.01,0,.006,0],[.2,0,0,0],[0,0,0,3]][p].slice()
 if(n===2){if(p===1)knobs[3]=0;if(p===2)knobs[2]=0;if(p===3)knobs[6]=1;if(p===4)knobs[0]=97;if(p===5){knobs[0]=100;recorder[3]=8}if(p===6)knobs[4]=0}
 if(n===3){
 if(p!==0)recorder=[0,0,0,0]
 if(p===2)knobs=[50,1,2,1,0];if(p===3)knobs=[50,1.06,0,1,0];if(p===4)knobs[4]=1.2;if(p===5)recorder[2]=.015;if(p===6)recorder[3]=3
 }
 if(n===4){if(p===1)knobs[3]=.5;if(p===2)knobs[3]=-.5;if(p===3)knobs[0]=1;if(p===4)knobs=[20,.2,.05,0,3,2];if(p===5)knobs[3]=1}
 if(blind()){
  if(n===1)recorder=seed%2?[.025,.27,0,0]:[.02,0,.008,0]
  if(n===2){knobs[0]=seed%3===0?98:75;if(seed%3===1)knobs[3]=0;if(seed%3===2)knobs[6]=1}
  if(n===3){knobs[1]=seed%2?1.06:.97;knobs[2]=seed%2?-.7:1.8;knobs[4]=seed%2?.5:.1}
  if(n===4)recorder[1]=seed%2?.38:-.45
 }
 $('preset').innerHTML=choice(blind()?['Unknown condition']:spec.cases,scenario);$('preset').disabled=blind()
 $('presetNote').textContent=blind()?'Blind investigation. The comparison model is withheld. Save your diagnosis in Report.':n===2?'Screening only. No case authorizes physical operation.':n===4?'Standard uncertainties describe the sampled probes and flow. No additional recorder noise.':'Select a case to load starting settings. Adjust them to test your own hypothesis.'
 controls();fresh();tick(true);eventLine('Run '+runNo+' ready. Preview only. Start or Step to acquire readings.')
}
function pause(){daq.halt();clearInterval(timer);live=false;liveTrace.apply();if($('run'))$('run').textContent='Start'}
function fresh(){daq.reset();
 liveTrace.reset();pause();runNo++;remember('run',runNo);reader=Engine.series(n,knobs,seed,recorder,blind());trace=[];session=[];row=null;mc=null;sequence=[];paintBench()
}
function sample(v,trial='',role='manual',block=''){
 let r=reader(v)
 if(n===1)Object.assign(r,{levels:v[1],repeats:v[2],low:v[4],high:v[5],order:v[6]})
 if(n===3&&!blind())Object.assign(r,{gain:v[1],zero:v[2],halfWidth:v[4]})
 return {run:runNo,mode:modeId,scenario:blind()?'Unknown':spec.cases[scenario],seed,trial,block,...r,role:n===3?r.role:role}
}
function tick(initial=false){
 if(session[0]?.acquisition==='Batch')fresh()
 liveTrace.apply()
 if(liveTrace.atLimit()){pause();paintBench();return}
 row=sample(knobs);trace.push(row);daq.acquire(initial);paintBench()
}
function keep(){daq.keep()}
function storeSamples(a){daq.store(a)}
function batch(){
 pause()
 if(n===4){if(blind())return;daq.focusCurrent();mc=Engine.monte(knobs,seed,10000);mc.inputs={run:runNo,seed,draws:mc.count,rise:knobs[0],massSetting:knobs[1],probeU:knobs[2],correlation:knobs[3],flowU:knobs[4],coverage:knobs[5]};eventLine('Monte Carlo complete. The empirical interval is in Analysis.');setPanel(4);return}
 let seq=[]
 if(n===1){seq=Engine.matrix(knobs,seed).map(r=>({...r,v:[r.flow,...knobs.slice(1)]}));if(!seq.length)return}
 if(n===2)seq=[[70,100,1,1,1,4,0],[96,100,1,1,1,4,0],[97,100,1,1,1,4,0],[70,100,1,0,1,4,0],[70,100,1,1,1,4,1]].map(v=>({v,role:'inspection'}))
 if(n===3)for(let dir of [1,-1])for(let a of (dir===1?[0,25,50,65,75,100]:[100,75,65,50,25,0]))seq.push({v:[a,knobs[1],knobs[2],dir,knobs[4]],block:dir===1?'up':'down'})
 if(n===2){scenario=0;recorder=[0,0,0,0];$('preset').value=0}
 fresh()
 seq.forEach(({v,role,block},j)=>{for(let k=0;k<(n===2?1:5);k++){row=sample(v,j+1,role,block);trace.push(row)}session.push(row)})
 knobs=seq.at(-1).v.slice();controls();for(const r of trace)r.settling=!session.includes(r);storeSamples(trace);eventLine('Saved '+session.length+' trials. Inspect the last sample per condition in Analysis.');paintBench();setPanel(4)
}
function meters(){
 const r=row,B=n===4?Engine.budget(knobs):null
 let pairs=[[],[['Pressure drop · kPa',r?.measured],['Flow · L/min',knobs[0]],['Marked / 12',session.filter(r=>r.marked).length]],[['PI-102 · kPa',r?.measured],['Conservative · kPa',r?.margin],['Decision',r?.decision||'HOLD']],[['Indication · kPa',r?.measured],['Reference · kPa',knobs[0]],['Output · mA',r?.current]],[['Duty · kW',r?.measured],['Standard u · kW',B?.uc],['Expanded U · kW',B?.U]]][n]
 return pairs.map(([k,v])=>`<div>${k}<strong>${typeof v==='string'?E(v):short(v)}</strong></div>`).join('')
}
function paintBench(){
 if(!$('desk')||!knobs.length)return
 $('meters').innerHTML=meters();$('clock').textContent=row?'t = '+row.seconds+' s':'Awaiting sample'
 let invalid=n===1&&!Engine.matrix(knobs,seed).length
 if(row)$('clock').textContent=liveTrace.label()+$('clock').textContent
 $('keep').disabled=!row||session.includes(row)||n===1&&(session.length>=12||invalid)
 let btn=document.querySelector('[data-do="batch"]');btn.disabled=invalid||blind()&&[2,4].includes(n)
 $('planNote').textContent=invalid?'Plan exceeds 12 trials or lacks distinct flow levels. Reduce repeats or increase the span.':n===1?knobs[1]*knobs[2]+' of 12 matrix trials planned. One interior level is held out.':n===2?'The five-case audit starts a new reference run.':n===3?'Five fit levels and a 65 kPa check on each approach.':'10,000 draws · normal inputs · independent flow.'
 $('decision').innerHTML=n===2?`<div class="${row?.decision==='REFER'?'call':'call orange'}">${E(row?.reason||'HOLD · Collect a new observation before review.')}${row?'<br>Nominal margin '+short(row.nominal)+' kPa · Indicated margin '+short(row.indicated)+' kPa':''}</div>`:n===3&&row&&(row.current<4||row.current>20)?'<p class="wrong">Outside the nominal 4–20 mA span. Reading retained.</p>':n===4&&row?`<p>Inlet ${short(row.tin)} °C · Outlet ${short(row.tout)} °C · Flow ${short(row.mass,5)} kg/s${row.measured<=0?' · Nonpositive indication retained for review.':''}</p>`:''
 if(rendering==='Schematic')schematic();else if(rendering==='3D lab')scene?.update(data())
 let task=spec.tasks[taskIndex]
 $('below').innerHTML=(modeId==='Guided'?`<div class="strip"><div class="row"><h3>${taskIndex+1} / 12 &nbsp; ${task[0]}</h3>${action('All investigations','tasks')}</div><p>${task[1]}</p><p class="info">Open Experiments to review the expected result.</p></div>`:`<div class="call">${E(L.task)}</div>`)
 historyPlots.draw();daq.render();syncRoutes()
 if($('runPlots').open)$('runBody').innerHTML=charts()
}

function charts(){
 let slice=trace.slice(-60),x=['','flow','load','ref','rise'][n],arr=(session.length?session:slice).slice().sort((a,b)=>a[x]-b[x]),name=blind()?'Reading change':'Reading minus reference'
 return `<div class="row"><h3>Signal history</h3><span class="info">Blue · reading ${blind()?'':' &nbsp; Orange dashes · model or reference'}</span></div><div class="thirds">${plot(spec.y,'Time (s)',slice.map(r=>[r.seconds,r.measured,r.theory]),!blind())}${plot(name+' ('+(n===4?'kW':'kPa')+')','Time (s)',slice.map((r,i)=>[r.seconds,blind()?(i?r.measured-slice[i-1].measured:0):r.residual]),false)}${plot('Response · '+(n===4?'kW':'kPa'),spec.axis,arr.map(r=>[r[x],r.measured,r.theory]),!blind())}</div><p class="info">The first two charts show the last 60 samples. The third sorts saved points by the first setting, or uses the current trace before a reading is saved. ${blind()?'In blind mode the middle trace shows changes from the preceding sample.':'A positive residual means the reading is above '+['','the square-law prediction','the independent mock load','the applied pressure, before calibration correction','the nominal duty'][n]+'.'} Vertical segments can indicate multiple observations at the same setting.</p>`
}
function neat(a){return a.map(row=>row.map(x=>typeof x==='number'?short(x,5):x))}
function readings(rows){
 return table([['Run','Trial','Time (s)'],[[''],['Flow (L/min)','Drop (kPa)','Role'],['Load (kPa)','Read (kPa)','Margin (kPa)','Decision','Review'],['Reference (kPa)','Approach','Read (kPa)','Current (mA)','Role'],['Rise (K)','Inlet (°C)','Outlet (°C)','Mass (kg/s)','Duty (kW)','U (kW)']][n]].flat(),neat(rows.map(r=>[r.run,r.trial,r.seconds,...[[],[r.flow,r.measured,r.role],[r.load,r.measured,r.margin,r.decision,r.reason],[r.ref,r.direction===1?'Rising':'Falling',r.measured,r.current,r.role],[r.rise,r.tin,r.tout,r.mass,r.measured,r.expanded]][n]])))
}
function analysis(){
 let text=`<p>Run ${runNo} · ${session.length} recorded observations · Seed ${seed}</p>`
 if(n===1||n===3){
 let x=r=>n===1?r.flow**2:r.ref
 for(let d of n===1?[0]:[1,-1]){
 let a=session.filter(r=>!d||r.direction===d),tr=a.filter(r=>r.role==='train'),checks=a.filter(r=>r.role==='check'),fit=Engine.fit(tr.map(r=>[x(r),r.measured]))
 text+=`<h3>${d?(d===1?'Rising':'Falling')+' branch':'Pressure versus squared flow'}</h3>`
 if(!fit){text+='<p>Use '+spec.action+' or record two distinct training levels to fit this model.</p>';continue}
 text+=`<div class="equation"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><mrow><mover><mi>y</mi><mo>^</mo></mover><mo>=</mo><mn>${short(fit.zero,5)}</mn><mo>${fit.gain<0?'−':'+'}</mo><mn>${short(Math.abs(fit.gain),6)}</mn>${d?'<mi>x</mi>':'<msup><mi>Q</mi><mn>2</mn></msup>'}</mrow></math></div><p>Intercept ${short(fit.zero,5)} kPa · Gain ${short(fit.gain,6)} ${d?'(kPa/kPa)':'kPa/(L/min)²'} · Training RMSE ${short(fit.rmse,5)} kPa</p><p>${tr.length} training points. ${checks.length} withheld checks, excluded from this fit. ${d?'Indications outside 4–20 mA are synthetic extrapolations. Review range limits before using this fit.':'Compare the error pattern against run order to test for drift.'}</p>`
 if(checks.length)text+=table([d?'Reference (kPa)':'Flow (L/min)','Prediction (kPa)','Reading (kPa)','Error (kPa)'],neat(checks.map(r=>{let y=fit.zero+fit.gain*x(r);return [d?r.ref:r.flow,y,r.measured,r.measured-y]})))
 text+=plot('Fitted residual (kPa)','Trial number',a.map(r=>[r.trial,r.measured-fit.zero-fit.gain*x(r)]),false)
 }}
 if(n===2)text+=`<p>Hold if any evidence is missing, a spill is unresolved, an indication is suspect or the conservative margin is zero or negative. REFER means seek authorized review. It never authorizes equipment use.</p><div class="equation"><math display="block" xmlns="http://www.w3.org/1998/Math/MathML"><mrow><msub><mi>M</mi><mi>c</mi></msub><mo>=</mo><mi>L</mi><mo>−</mo><mi>max</mi><mo>(</mo><mi>P</mi><mo>,</mo><mi>y</mi><mo>)</mo><mo>−</mo><mi>U</mi></mrow></math><p class="info">Subtract the larger of the imposed load and indication from the limit. Then subtract the allowance.</p></div>`
 if(n===4){
 let B=Engine.budget(knobs),p=100*(B.temp/B.uc)**2
 text+=`<h3>Variance contributions</h3><div class="variance"><span style="width:${p}%"></span></div><p>Blue · temperature difference ${short(p,2)}% &nbsp; Orange · mass flow ${short(100-p,2)}%. Fractions use squared standard contributions.</p>`+table(['Quantity','Result'],neat([['Nominal duty (kW)',B.q],['Difference u (K)',B.ut],['Thermal term (kW)',B.temp],['Flow term (kW)',B.flow],['Combined u (kW)',B.uc],['Expanded U (kW)',B.U],['Relative U (%)',B.relative],['Exact product SD (kW)',B.exact]]))
 text+=`<div class="call">${B.grid>25?'No dial setting from 1 to 25 K meets the strict 10% criterion.':'At k = '+knobs[5]+', the rise must exceed '+short(B.limit,5)+' K. The first qualifying 0.5 K grid point is '+B.grid+' K.'}</div><p>Independent mass flow and paired normal temperature errors are assumed. First-order propagation omits the product of the flow and difference variances. The exact product variance includes this small additional term.</p>`
 if(!blind())text+=action('Run Monte Carlo','batch',true)
 if(mc)text+=`<h3>10,000 simulated duties</h3><p>Seed ${seed} · Mean ${short(mc.mean,5)} kW · Sample SD ${short(mc.sd,5)} kW · Central empirical 95% interval ${short(mc.p025,5)} to ${short(mc.p975,5)} kW.</p><div class="hist">${mc.bin.map((j,i)=>`<span style="height:${j*100/Math.max(...mc.bin)}%" title="Bin ${i+1}: ${j} observations"></span>`).join('')}</div><div class="row"><span>${short(mc.lo)} kW</span>Duty<span>${short(mc.hi)} kW</span></div><p>22 equal-width bins. The tallest contains ${Math.max(...mc.bin)} draws. ${mc.nonpositive} nonpositive duties retained. ${mc.nonpositive?'Inspect signal size and distribution assumptions before drawing physical conclusions.':''} This central interval describes the assumed distributions. A chosen k alone does not guarantee 95% coverage.</p>${action('Export histogram CSV','histogram')}`
 }
 if(session.length)text+='<h3>Recorded trials</h3>'+readings(session)
 return text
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
 case 'histogram':exportData(mc.bin.map((count,j)=>({...mc.inputs,lower_kW:mc.lo+j*(mc.hi-mc.lo)/22,upper_kW:mc.lo+(j+1)*(mc.hi-mc.lo)/22,count})),'histogram');break
 case 'report':download('report.txt',L.id+' · '+L.title+'\n\n'+reportFields.map((h,i)=>h+'\n'+readBox('report'+i,'')).join('\n\n')+'\n\nRecorded observations\n'+JSON.stringify(logbook,null,2)+'\n\nControl changes\n'+JSON.stringify(daq.log(),null,2)+'\n\nEvent log\n'+JSON.stringify(events,null,2)+'\n\nCurrent propagation\n'+JSON.stringify(mc,null,2),'text/plain');break
 }
 if(['tasks','register','batch','back'].includes(key))document.querySelector('.subtabs').scrollIntoView({block:'nearest'})
}
function setup(){daq.bind();
 $('runPlots').ontoggle=()=>{if($('runPlots').open)$('runBody').innerHTML=charts()}
 $('mod').onchange=()=>{pause();modeId=$('mod').value;scenario=0;preset();setPanel(0)}
 $('preset').onchange=()=>{pause();scenario=+$('preset').value;preset();setPanel(0)}
 $('seed').onchange=()=>{if(!$('seed').validity.valid||!$('seed').value){$('seed').value=seed;return}pause();seed=+$('seed').value;if(blind())preset();else{fresh();eventLine('New seed. Step to acquire a sample.')}setPanel(0)}
 $('equipment').onchange=()=>inspectBench(+$('equipment').value)
 $('run').onclick=()=>{if(live){pause();paintBench();return}if(session[0]?.acquisition==='Batch')fresh();if(liveTrace.atLimit())return;live=true;$('run').textContent='Pause';daq.begin()}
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
 if(d.find!==undefined){setPanel(0);$('stage').scrollIntoView({block:"center"});inspectBench(+d.find);setCamera('focus')}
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
