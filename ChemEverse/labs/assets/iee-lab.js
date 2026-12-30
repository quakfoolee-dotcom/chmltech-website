const spec=rigs[n],edu=IEEStudy[n],storeKey='iee2:'+n+':',readBox=(k,df)=>get(storeKey+k,df),remember=(k,v)=>save(storeKey+k,v)
let scene,selected=0,rendering='3D',knobs=[],reader,scenario=0,seed=301,logbook=readBox('samples',[]),events=readBox('events',[]),session=[],sequence=[],trace=[],row=null,live=false,timer,mc=null,taskIndex=readBox('task',0),modeId='Guided',runNo=readBox('run',0),nonce=0
const short=(v,k=3)=>Number.isFinite(v)?(+v.toFixed(k)).toString():'—'
const initial=()=>spec.controls.map(c=>c[4]),blind=()=>modeId==='Challenge'
const choice=(a,i=0)=>a.map((x,j)=>`<option value="${j}" ${i===j?'selected':''}>${E(x)}</option>`).join('')
const action=(label,key,primary=false)=>`<button data-do="${key}" ${primary?'class="primary"':''}>${label}</button>`
const panes=['3D lab','Schematic','Equipment','Experiments','Analysis','Notebook','Report','Verification','Process Flow','P&ID']
function modeOptions(){return ['Guided','Independent','Challenge'].map(s=>`<option ${s===modeId?'selected':''}>${s}</option>`).join('')}
const benchmark=''
let rigMode={pfr:false,step:false,dose:1,pe:0,comparePe:20}
const tankParts=spec.parts
const tubeParts=[
 ['INJ-601','Tracer feed','Inject a finite mass or switch to a sustained inlet concentration upstream of R-601.','Why does increasing the tracer dose leave the transit time unchanged?'],
 ['R-601','Plug flow tube','The five passes form one continuous tube. Select ideal flow or axial dispersion. Both use the same active volume and carrier flow.','Use active volume divided by flow to predict the arrival time.'],
 ['AX-601','Axial stations','Virtual sampling points at 25%, 50% and 75% of active volume report local breakthrough. No flow is withdrawn.','At which station does the tracer arrive first?'],
 ['AI-601','Effluent detector','The detector reads the tube outlet before collection in TK-602. Detector offset and scatter apply here only.','How do the ideal arrival time and the recorded sample time differ?'],
 ['DAQ-601','Response logger','The recorder timestamps each result on a nonuniform model clock. Export each station from Notebook.','Why can a manually sampled impulse be missed?']
]
function reactorName(r){
 return r.reactor==='PFR'?(r.pe?'Non-ideal PFR · Pe '+r.pe:'Ideal PFR'):'CSTR × '+(r.tanks||1)
}
function peSettings(){
 const pe=rigMode.comparePe
 return `<section id="dispControl" class="dispControl" hidden>
 <label for="peRange">Axial dispersion · Péclet number</label>
 <input id="peRange" type="range" min="2" max="200" step="1" value="${pe}">
 <input id="peValue" aria-label="Péclet number value" type="number" min="2" max="200" step="1" value="${pe}">
 <span id="peInfo"></span></section>`
}
function setupPe(){
 const el=$('peRange'),field=$('peValue'),fine=$('peFine')
 $('compareTune').hidden=!rigMode.pe||blind()
 $('dispControl').hidden=!rigMode.pe||blind()
 function describe(pe){
  fine.value=pe;$('peNow').textContent='Pe '+pe
  $('peInfo').textContent='Pe = '+pe+' · Dₐₓ/(uL) = '+short(1/pe,4)+' · Lower Pe increases spreading.'
 }
 field.value=el.value=rigMode.comparePe;describe(rigMode.comparePe)
 function tune(v){
  if(!rigMode.pe||blind())return
  const old=rigMode.pe
  if(!Number.isInteger(v)||v<2||v>200){field.value=el.value=old;describe(old);$('rigMessage').textContent='Enter an integer from 2 to 200. Previous setting retained.';return}
  describe(v);field.value=el.value=v
  if(v===old)return
  rigMode.pe=rigMode.comparePe=v
  if(finished){pulseTime(0);fresh()}
  liveTrace.tune(el,rigMode,'pe',old,true,['Péclet number',2,200,1,20,'1'])
  $('rigMessage').textContent=live?'Changing Pe during acquisition restarts at zero on the next reading.':'Pe updated. Start a new injection or run all 313 samples.'
 }
 fine.oninput=()=>tune(+fine.value)
 el.oninput=()=>tune(+el.value)
 field.onchange=()=>tune(+field.value)
}
// Use the detector, never a model or virtual port, for the observation layer.
function detectorValue(r){
 if(r.mode==='Challenge'||!Number.isFinite(r.measured))return null
 if(Number.isFinite(r.outlet_mg_L))return r.outlet_mg_L
 if(r.input==='Step')return r.measured
 // The earliest pulse records had only normalized density and unknown dose.
 return r.input==='Pulse'&&r.dose>0&&r.total_L_min>0?r.measured*r.dose/r.total_L_min:null
}
const markerColors=['#6839b8','#0d58b1','#b21f55','#7d5115','#354674','#7b236e']
function observedPlots(runs,liveView){
 const sets=[],unavailable=[]
 for(const rows of runs){
  const r=rows[0],pe=r.pe||r.comparePe||20
  if(r.mode==='Challenge'||!(r.tau>0&&r.total_L_min>0&&r.dose>0)||!['Step','Pulse'].includes(r.input)){
   unavailable.push('Run '+r.run+(r.mode==='Challenge'?' · Challenge references hidden':' · missing concentration or model settings'))
   continue
  }
  // Match the comparison basis, while allowing different pulse and step doses.
  const key=r.input
  let set=sets.find(x=>x.tau===r.tau&&x.flow===r.total_L_min&&x.pe===pe&&(!x[key]||x[key]===r.dose)&&x.series.length<6)
  if(!set){set={tau:r.tau,flow:r.total_L_min,pe,series:[]};sets.push(set)}
  set[key]=r.dose
  const points=[]
  for(const v of rows){
   const y=detectorValue(v)
   if(Number.isFinite(y)&&Number.isFinite(v.minutes))points.push([60*v.minutes,y,v.trial])
  }
  if(!points.length){unavailable.push('Run '+r.run+' · no usable AI-601 readings');continue}
  set.series.push({r,points,color:markerColors[set.series.length]})
 }
 const notice=unavailable.length?'<p class="info">'+E(unavailable.join(' · '))+'</p>':''
 return notice+sets.filter(x=>x.series.length).map(x=>referencePlots(x.series[0].r,x,liveView)).join('')
}
function referencePlots(r,set=null,liveView=false){
 if(!r||r.mode==='Challenge'||!r.tau||!r.total_L_min)return ''
 const tau=r.tau,pe=r.pe||r.comparePe||20,pulse=set?.Pulse||(r.input==='Pulse'?r.dose:1),feed=set?.Step||(r.input==='Step'?r.dose:1)
 const series=set?.series||[],scale=pulse/r.total_L_min
 const latest=series.length===1?series[0].points.at(-1):null
 function chart(step,detail=false){
  const input=step?'Step':'Pulse',all=series.filter(o=>o.r.input===input)
  const early=180*tau,obs=detail?all.map(o=>({...o,points:o.points.filter(p=>p[0]<=early+1e-7)})).filter(o=>o.points.length):all
  const limit=detail?early:obs.reduce((end,o)=>o.points.reduce((t,p)=>Math.max(t,p[0]),end),early)
  const lines=[{color:'#be4a16',id:'Non-ideal PFR',points:[],step:[]},{color:'#006b66',id:'Single CSTR',points:[],step:[]}]
  // Keep a dense grid around the peak, independently of how long the tail runs.
  for(let i=0;i<=(limit>180*tau?320:240);i++){
   const sec=i<=240?60*tau*i/80:180*tau+(limit-180*tau)*(i-240)/80
   const t=sec/60,a=Engine.dispersion(t,tau,pe)
   lines[0].points.push([sec,scale*a.density]);lines[0].step.push([sec,feed*a.step])
   lines[1].points.push([sec,scale*Math.exp(-t/tau)/tau]);lines[1].step.push([sec,-feed*Math.expm1(-t/tau)])
  }
  const title=step?'Step · '+feed+' mg/L feed':'Pulse · '+pulse+' mg dose'
  const summary=obs.map(o=>`<div class="obsKey"><b style="color:${o.color}">○ AI-601 · Run ${E(o.r.run)}</b> · ${E(reactorName(o.r))} · ${o.points.length} ${liveView?'live':'saved'}${o.points.length===1?' reading':' readings'}<br>Latest · ${short(o.points.at(-1)[0],3)} s · ${short(o.points.at(-1)[1],6)} mg/L</div>`).join('')
  const largestTheory=Math.max(...lines.flatMap(c=>c.points.map(p=>p[1])))
  // Detail can limit the vertical scale for a narrow measured pulse. Full trace remains unscaled.
  const ceiling=detail&&!step&&largestTheory>0&&obs.some(o=>o.points.some(p=>p[1]>2.5*largestTheory))?1.20*largestTheory:null
  const above=ceiling===null?0:obs.reduce((n,o)=>n+o.points.filter(p=>p[1]>ceiling).length,0)
  const figure=pulsePlot(lines,step?'step':'points',title,'mg/L',limit+1e-7,60*tau,feed,null,obs.length&&latest?latest[0]/60:null,obs,{detector:true,detail,ceiling})
  if(detail)return `<div class="detectorDetail" data-detail-input="${input}">${figure}<div class="obsKey">${above?`<b>${above} reading${above===1?'':'s'} above detail scale</b> (▲). Maximum ${short(Math.max(...obs.flatMap(o=>o.points.map(p=>p[1]))),6)} mg/L in this window. See full recorded peak above.`:obs.length?`${obs.reduce((n,o)=>n+o.points.length,0)} reading(s) in this time window.`:'Theory only · No readings in this time window.'}</div></div>`
  return `<div class="detectorPlot" data-input="${input}">${figure}${summary||'<div class="obsKey">Theory only · No '+input.toLowerCase()+' readings selected.</div>'}</div>`
 }
 return `<section class="modelCompare"><h3>Reactor comparison</h3>
 <p>Mean time <b>${short(tau,3)} min</b> · Flow <b>${short(r.total_L_min)} L/min</b> · Theoretical curves exclude bypass and detector error. ${series.some(x=>x.r.fast)||r.fast?'The time matches the main bank before bypass mixing.':''}</p>
 <div class="detectorLegend" aria-label="Chart legend"><span><i class="idealKey"></i> Ideal PFR</span><span><i class="dispKey"></i> Non-ideal PFR · Pe ${pe}</span><span><i class="cstrKey"></i> Single CSTR</span>${series.length?'<span><i class="observedKey"></i> AI-601 readings (colours by run)</span>':''}</div>
 <h4 class="detectorFullTitle">Full response</h4><div class="modelPairs">${chart(false)}${chart(true)}</div>
 ${series.some(o=>o.points.some(p=>p[0]>180*tau||o.r.input==='Pulse'&&o.r.reactor==='PFR'))?`<section class="detectorDetails"><h4>Early response detail</h4><p>First three mean residence times (0–${short(180*tau,4)} s). Full recorded window and peak values remain in the charts above.</p><div class="modelDetailPairs">${chart(false,true)}${chart(true,true)}</div></section>`:''}
 <p>${series.length?'Dots show individual virtual AI-601 readings, including detector offset and noise. Overlapping readings may coincide. To see both inputs, select pulse and step runs in Analysis and choose Compare runs.':'Adjust Pe in Non-ideal PFR mode.'} The ideal pulse arrow marks arrival. The recorded pulse has a finite height because the detector averages over a sample interval.</p>
 <p>Residence-time spread (standard deviation) · Ideal PFR <b>0</b> · Non-ideal PFR <b>${short(tau*Math.sqrt(2/pe),3)} min</b> · Single CSTR <b>${short(tau,3)} min</b>.</p></section>`
}
function previewModels(){
 if(blind())return ''
 const h=Engine.hydraulics(knobs,rigMode)
 return referencePlots({tau:h.mainTime,total_L_min:h.total,fast:h.fraction,input:rigMode.step?'Step':'Pulse',...rigMode})
}
function dispersionLesson(){
 return `<h3>Axial dispersion in R-601</h3>
 <p>Choose Non-ideal PFR. Hold the mean time at 8 min and compare Pe = 5, 20 and 100. Repeat with the step feed. Observe the pulse width, the early breakthrough and the time between 10% and 90% of the inlet concentration.</p>
 <div class="equation"><math display="block"><mi>Pe</mi><mo>=</mo><mfrac><mrow><mi>u</mi><mi>L</mi></mrow><msub><mi>D</mi><mtext>ax</mtext></msub></mfrac><mo>,</mo><mspace width="1em"/><mi>θ</mi><mo>=</mo><mfrac><mi>t</mi><mi>τ</mi></mfrac><mo>,</mo><mspace width="1em"/><msubsup><mi>σ</mi><mi>t</mi><mn>2</mn></msubsup><mo>=</mo><mfrac><mrow><mn>2</mn><msup><mi>τ</mi><mn>2</mn></msup></mrow><mi>Pe</mi></mfrac></math>
 <math display="block"><mi>E</mi><mo>(</mo><mi>t</mi><mo>)</mo><mo>=</mo><mfrac><mn>1</mn><mi>τ</mi></mfrac><msqrt><mfrac><mi>Pe</mi><mrow><mn>4</mn><mi>π</mi><msup><mi>θ</mi><mn>3</mn></msup></mrow></mfrac></msqrt><mi>exp</mi><mo>(</mo><mo>−</mo><mfrac><mrow><mi>Pe</mi><msup><mrow><mo>(</mo><mn>1</mn><mo>−</mo><mi>θ</mi><mo>)</mo></mrow><mn>2</mn></msup></mrow><mrow><mn>4</mn><mi>θ</mi></mrow></mfrac><mo>)</mo></math></div>
 <p>The model follows tracer moving downstream at constant speed <i>u</i> with axial dispersion coefficient <i>D</i><sub>ax</sub>. It counts first crossings at distance <i>L</i> with an unbounded upstream domain. This gives the inverse Gaussian density above for positive time. The step fraction is its cumulative integral. At fraction <i>z</i> of the length, both mean time and Pe scale by <i>z</i>.</p>
 <p>Pe and θ are dimensionless. Use consistent units for speed (m/min), length (m) and dispersion (m²/min). Variance is in min². The model excludes radial gradients, reaction and detector lag. A finite tube with different boundary conditions can give a different response.</p>`
}

function picker(){
 return `<div id="picker" class="rigPick">
 <div><b>Reactor</b><div>${action('CSTRs in series','tankRig')}${action('Ideal PFR','tubeRig')}${action('Non-ideal PFR','dispersedRig')}</div></div>
 <div><b>Tracer input</b><div>${action('Pulse','pulseMode')}${action('Step','stepMode')}</div></div>
 <label><b id="doseLabel">Pulse mass (mg)</b><input type="number" id="tracerDose" min="0.1" max="10" step="0.1" value="1"></label>
 </div>${peSettings()}<div id="rigMessage" class="info"></div>`
}
function renderPick(){
 const {pfr,step,dose}=rigMode
 $('picker').hidden=blind();setupPe()
 $('rigMessage').textContent=blind()?'Challenge uses a unit pulse with unknown conditions.':'Changing reactor, input or dose prepares a new run. Saved readings stay in Notebook.'
 for(const b of document.querySelectorAll('#picker button'))b.setAttribute('aria-pressed',String(({tankRig:!pfr,tubeRig:pfr&&!rigMode.pe,dispersedRig:!!rigMode.pe,pulseMode:!step,stepMode:step})[b.dataset.do]))
 $('doseLabel').textContent=step?'Feed concentration (mg/L)':'Pulse mass (mg)'
 $('tracerDose').value=dose
 $('tracerDose').onchange=()=>{
  const v=$('tracerDose')
  if(!v.value||!v.validity.valid||+v.value<.1||+v.value>10){v.value=dose;$('rigMessage').textContent='Use 0.1 to 10 in increments of 0.1. Previous setting retained.';return}
  switchRig({...rigMode,dose:+v.value})
 }
 $('injectPulse').textContent=step?'Start step feed':'Inject tracer'
 for(const b of document.querySelectorAll('[data-do="batch"]'))b.textContent=step?'Run full step response':'Integrate tracer pulse'
 if(pfr){$('preset').innerHTML=choice(['Straight through · no bypass']);$('preset').disabled=true}
}
function remount(){
 spec.parts=rigMode.pfr?tubeParts:tankParts
 $('schematic').innerHTML=''
 $('equipment').innerHTML=choice(spec.parts.map(p=>p[0]+' · '+p[1]))
 scene?.destroy();scene=mountBench($('stage'),n,spec.parts,inspectBench,data())
 $('engine').textContent=scene.renderer;inspectBench(0);setCamera('reset');setPanel(0)
}
function switchRig(next){
 if(blind()||Object.keys(next).every(k=>next[k]===rigMode[k]))return
 pause()
 const change=next.pfr!==rigMode.pfr
 rigMode=next
 if(change){
  scenario=1;knobs[3]=knobs[7]=knobs[9]=0
  $('preset').innerHTML=choice(spec.cases,scenario);$('preset').disabled=false
 }
 pulseTime(0);controls();fresh();remount()
 eventLine((next.pfr?'R-601 · Plug flow':'V-601 · Stirred tanks')+' · '+(next.step?'Start step feed':'Inject tracer')+' when ready.')
}
function rigLesson(){
 if(rigMode.pe)return dispersionLesson()
 return `<h3>${rigMode.pfr?'Follow the front through R-601':'Trace a sustained feed'}</h3>
 <p>${rigMode.pfr?'Set the transit time to 8 min. Predict arrival at each quarter of the tube before starting.':'Choose No bypass and three tanks. Predict which outlet approaches the feed concentration first.'} Start the selected input or run all 313 readings. Compare the saved runs in Analysis.</p>
 <p>The mean time is <math><mi>τ</mi><mo>=</mo><mfrac><msub><mi>V</mi><mi>active</mi></msub><mi>Q</mi></mfrac></math>. A plug travels without axial mixing. At a fraction <i>z</i> of the volume, its arrival time is <i>zτ</i>. A stirred tank spreads the tracer over many exit times.</p>
 <p>For a step, divide outlet concentration by feed concentration to obtain the cumulative response <i>F</i>(<i>t</i>). For a pulse, integrate the normalized signal <i>E</i>(<i>t</i>) over time. Compare both results at the same flow and active volume.</p>`
}

function simulation(){
return `<section class="bench">
<div class="labtitle"><div><b>${L.id} · ${spec.tag} &nbsp; / &nbsp; ${spec.name}</b> ${benchmark}</div><div class="inline"><label>Mode <select id="mod">${modeOptions()}</select></label><label>Scenario <select id="preset"></select></label><label>Seed <input type="number" min="1" max="999999" value="${seed}" id="seed"></label></div></div>
${n===21?picker():''}<div class="subtabs">${[0,8,9,1,2,3,4,5,6,7].map(i=>`<button data-pane="${i}">${panes[i]}</button>`).join('')}</div>
<div id="desk" class="desk"><div>
<div class="tools" id="tools">${[['reset','Fit rig'],['front','Front'],['top','Top'],['left','Rotate left'],['right','Rotate right'],['less','−'],['more','+'],['pan','Pan'],['tags','Tags'],['structure','Frame'],['light','Night'],...(n>=5?[['cut','Cutaway'],['explode','Explode']]:[])].map(([k,t])=>`<button data-cam="${k}" aria-label="${k==='more'?'Zoom in':k==='less'?'Zoom out':t}">${t}</button>`).join('')}${action('Expand','expand')}</div>
<div class="stage" id="stage"><canvas aria-hidden="true"></canvas><canvas class="glass" tabindex="0" aria-label="Interactive 3D bench. Drag to orbit. Use left and right arrows to turn, plus and minus to zoom."></canvas><div class="labels"></div><span id="engine"></span></div><div id="schematic" hidden></div>
<p class="info" id="hint">Drag to rotate · Pinch or scroll to zoom · Select a tag to inspect</p>
${n===21?'<div id="cstrTracer" class="cstrTracer" hidden></div>':''}${routeGuide()}<div id="meters" class="meters"></div>
${n===21?rigButton():''}${daq.controls()}<div class="tools operations"><button class="primary" id="run">Start</button>${action(n===21?'Manual sample':'Step','step')}${action('Reset run','reset')}<button id="keep">Record reading</button><span id="clock" class="pill"></span></div>
${n===21?'<div id="compareTune" class="compareTune" hidden><label for="peFine">Axial dispersion</label><input type="range" min="2" max="200" step="1" id="peFine"><output id="peNow" for="peFine"></output><small>Changing Pe starts a new series at zero.</small></div><div id="rtdLive"></div>':''}${historyPlots.markup()}${daq.ledger()}
<div id="decision"></div><p id="message" role="status"></p>
<div class="inspect"><div class="row"><label for="equipment">Equipment inspector</label><select id="equipment">${choice(spec.parts.map(p=>p[0]+' · '+p[1]))}</select></div><div id="inspection"></div><div class="tools" id="focusButtons"><button data-cam="focus">Focus</button><button data-cam="isolate">Isolate</button>${action('Equipment register','register')}</div></div>
</div><aside class="panel"><h3>Experiment controls</h3>${n===21?'<div id="hydraulics"></div>':''}<div id="knobs"></div><div class="tools">${action(spec.action,'batch',true)}${action('Defaults','defaults')}</div><div id="planNote"></div><div id="presetNote"></div><details id="tune"><summary>Recorder settings</summary><div id="adjust"></div></details></aside></div>
<div id="below"></div><details class="runCharts" id="runPlots"><summary>Current run plots</summary><div id="runBody"></div></details><div id="workspace" hidden></div></section>`}
function eventLine(msg){
 daq.appendEvent(msg)
 if($('message'))$('message').textContent=msg
}
const cap=()=>n===24&&blind(),spent=()=>logbook.filter(r=>r.mode==='Challenge')
function data(){
 const [a,b,c,d,e]=knobs,r=row
 if(n===21)return {running:live,selected,measured:r?.measured??null,minutes:a,tanks:c,...rigData()}
 const common={running:live,selected,measured:r?.measured??null}
 if(n===22)return {...common,seconds:a,stepFlow:b,gain:c,delay:e,level1:r?.level1??null,level2:r?Engine.response(a,b,c,d,e)[0]:null}
 if(n===23)return {...common,nominalFeed:a,split:b,feed:r?.feed??null,outletA:r?.outletA??null,outletB:r?.outletB??null}
 return {...common,rpm:a,hot:b,cold:c,path:d,flow:r?.flow??null,reference:r?.reference??null,head:r?.head??null}
}
function schematic(){
 let el=$('schematic')
 if(!el.querySelector('img'))el.innerHTML=`<figure><button class="zoom" onclick="enlarge(this)" aria-label="Enlarge equipment layout"><img src="../assets/${L.id}${n===21&&rigMode.pfr?'P':''}.svg" alt="${spec.name}"></button></figure><div class="tools">${spec.parts.map(([k,title],j)=>`<button data-part="${j}" title="${title}">${k}</button>`).join('')}</div>`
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
 $('hint').textContent=i?'Reference view at default settings. Current readings appear below. Select a tag to inspect its role.':'Drag to rotate · Pinch or scroll to zoom · Select a tag to inspect'
 for(let e of document.querySelectorAll('[data-pane]')){e.classList.toggle('active',+e.dataset.pane===i);e.setAttribute('aria-pressed',+e.dataset.pane===i)}
 if(n===21&&i===0)$('hint').textContent=blind()?'Drag to rotate · Scroll or pinch to zoom · Arrows show flow direction':rigMode.pe?'Drag to rotate · Orange shading shows relative tracer strength. Pulse intensity is compressed for visibility.':rigMode.pfr?'Drag to rotate · Scroll or pinch to zoom · Arrows show flow direction · Orange marks tracer location. Band width is illustrative.':'Drag to rotate · Scroll or pinch to zoom · Pale arrows show carrier flow. Orange rings and liquid colour show the tracer.'
 if(bench){work.innerHTML='';paintBench();return}
 let title=`<div class="row"><h2>${panes[i]}</h2>${action('Back to 3D lab','back')}</div>${daq.panelStatus(i)}`
 if(i===2)work.innerHTML=title+`<p>Five inspection points on the ${spec.name.toLowerCase()}. Choose a tag to locate it in the 3D model.</p>`+spec.parts.map(([tag,name,d,q],j)=>`<article class="equip"><button data-find="${j}">${tag}</button><div><h3>${name}</h3><p>${d}</p><p class="sub">${q}</p></div></article>`).join('')+`<h3>Instrument and model ranges</h3>`+table(['Setting','Range','Unit'],spec.controls.filter((c,j)=>!(n===21&&rigMode.pfr&&[2,3,7,9].includes(j))).map(([k,a,b,s,v,u,o])=>[k,o?o.join(' / '):a+' to '+b,u||'1']))
 if(i===2&&n===21&&rigMode.pfr)work.innerHTML+=(rigMode.pe?'<p>Axial dispersion · Péclet number from 2 to 200 (dimensionless).</p>':'')+rigLesson()
 if(i===2&&n===21&&!rigMode.pfr)work.innerHTML+=`<h3>Flow and mixing assumptions</h3>
 <p>Instrument tags are local to RT-601. P-601 supplies steady carrier flow. The two ideal flow controllers maintain their requested rates. The main bank drains through descending, vented stages. The sealed bypass cell uses pump pressure to reach the mixer. Both paths assume sufficient driving head. The model omits pressure loss, valve dynamics and line holdup.</p>
 <div class="equation"><math display="block"><mrow><mi>Q</mi><mo>=</mo><msub><mi>Q</mi><mi>m</mi></msub><mo>+</mo><msub><mi>Q</mi><mi>f</mi></msub><mo>,</mo><mspace width="1em"/><mi>b</mi><mo>=</mo><mfrac><msub><mi>Q</mi><mi>f</mi></msub><mi>Q</mi></mfrac></mrow></math>
 <math display="block"><mrow><msub><mi>τ</mi><mi>m</mi></msub><mo>=</mo><mfrac><mrow><mo>(</mo><mn>1</mn><mo>−</mo><mi>d</mi><mo>)</mo><msub><mi>V</mi><mi>m</mi></msub></mrow><msub><mi>Q</mi><mi>m</mi></msub></mfrac><mo>,</mo><mspace width="1em"/><msub><mi>τ</mi><mi>f</mi></msub><mo>=</mo><mfrac><msub><mi>V</mi><mi>f</mi></msub><msub><mi>Q</mi><mi>f</mi></msub></mfrac></mrow></math></div>
 ${table(['Symbol','Meaning','Unit'],[['Q, Qₘ, Q𝒻','Total, main and bypass flow','L/min'],['Vₘ, V𝒻','Main and bypass working volume','L'],['τₘ, τ𝒻','Main and bypass mean time','min'],['d, b','Inactive fraction of the main bank and bypass flow fraction','1']])}
 <p>For a closed bypass, omit the fast term. In Set flows the bank holds 7.20 L and the cell holds 0.050 L. Backmixing reduces the effective count to a minimum of one zone. Adjacent tanks then share idealized mixing zones. Orange shading indicates tracer strength. Equipment sizes and arrow speeds are illustrative.</p>`
 if(i===3)work.innerHTML=title+`<p>Choose an investigation. The task appears below the bench in Guided mode. Use a fresh seed for independent measurements.</p>`+spec.tasks.map(([h,b,r],j)=>`<article class="equip"><button data-task="${j}">Task ${j+1}</button><div><h3>${h}</h3><p>${b}</p>${details('What you should find',E(r))}</div></article>`).join('')+`<div class="call">${E(L.task)}</div>`
 if(n===21&&i===3){if(rigMode.pfr||rigMode.step)work.innerHTML=title+rigLesson();else work.innerHTML+=rigLesson()}
 if(i===4)work.innerHTML=title+daq.analysisPanel()
 if(i===5)work.innerHTML=title+notebook()
 if(i===6)work.innerHTML=title+report()
 if(i===8||i===9){
 let code=(i===8?'PFD':'PID')+'-'+([601,602,603,701][n-21])+(n===21&&rigMode.pfr?'P':''),src='../assets/'+code+'.svg',prompt=n===21&&rigMode.pfr?'Follow INJ-601 through R-601, the three axial stations and AI-601.':spec.prompt
 work.innerHTML=title+`<p>${prompt}</p>${routeGuide(true)}<figure class="drawing"><button class="zoom" onclick="enlarge(this)" aria-label="Enlarge ${code}"><img src="${src}" alt="${spec.name} · ${panes[i]} · ${code}"></button><figcaption class="info">${code} · Default teaching case. Select the drawing to enlarge. Values are independent of the live settings.</figcaption></figure><div class="actions"><a href="${src}" class="btn" download>Download SVG</a>${spec.parts.map(([tag,name],j)=>`<button data-find="${j}" title="Find ${name} in 3D">${tag}</button>`).join('')}</div><p>Choose an equipment tag to locate it on the 3D bench.</p>`
 }
 if(i===7&&n===21){
 const graphics=scene?.graphics?.()
 if(graphics)title+=`<h3>3D graphics</h3><p>Active renderer · <b>${E(graphics.renderer)}</b> ${E(graphics.reason)}</p>`
 }
 if(i===7){let tests=Engine.tests();work.innerHTML=title+`<div class="call">${tests.filter(t=>t[3]).length} of ${tests.length} built-in model checks passed. These checks cover synthetic teaching cases only.</div>`+table(['Model check','Calculated','Expected','Result'],tests.map(([a,b,c,d])=>[a,typeof b==='number'?short(b,6):b,typeof c==='number'?short(c,6):c,d?'Pass':'Review']))}
}
function slider(c,j,v,p){
 const [name,lo,hi,step,init,unit,options]=c,key=p+j
 return options?`<label class="toggle">${E(name)}<select id="${key}">${options.map((s,i)=>`<option value="${lo+i*step}" ${v===lo+i*step?'selected':''}>${s}</option>`).join('')}</select></label>`:`<div class="dial"><div class="row"><label for="${key}">${E(name)} ${E(unit)}</label><input aria-label="${E(name)} value" id="${key}n" type="number" min="${lo}" max="${hi}" step="${step}" value="${v}"></div><input id="${key}" type="range" min="${lo}" max="${hi}" step="${step}" value="${v}"></div>`
}
function scenarioLabel(){
 if(blind())return 'Unknown'
 if(n!==21)return spec.cases[scenario]
 if(rigMode.pfr)return 'Straight through'
 const presetValues=Object.assign(initial(),spec.presets[scenario])
 const f=v=>v[6]>0?v[7]/(v[6]+v[7]):v[3]
 if(Math.abs(f(knobs)-f(presetValues))>1e-8||knobs[2]!==presetValues[2]||knobs[8]!==presetValues[8]||knobs[9]!==presetValues[9])return 'Custom conditions'
 return spec.cases[scenario]
}
function showScenario(){
 if(n!==21||blind()||rigMode.pfr)return
 const label=scenarioLabel()
 const custom=label==='Custom conditions'
 $('preset').innerHTML=choice(spec.cases,custom?-1:scenario)+(custom?'<option disabled selected value="-1">Custom conditions</option>':'')
}
function controls(){
 $('tune').hidden=true
 if(n===21){
 renderPick();showScenario();$('hydraulics').innerHTML=rigSettings()
 for(const i of [4,5])spec.controls[i][5]=rigMode.step?'mg/L':'1/min'
 spec.controls[1][0]=rigMode.pfr?'Nominal transit time':'Main mean'
 spec.controls[6][0]=rigMode.pfr?'Tube flow':'FIC-602 · Main flow'
 spec.controls[8][0]=rigMode.pfr?'Inactive tube volume':'Inactive bank volume'
 }
 const visible=i=>!(n===21&&rigMode.pfr&&[2,3,7,9].includes(i))&&!(blind()&&spec.hidden.includes(i))&&(n!==21||!(knobs[6]?[1,3]:[6,7]).includes(i))
 $('knobs').innerHTML=spec.controls.map((c,i)=>visible(i)?slider(c,i,knobs[i],'d'):'').join('')
 spec.controls.forEach((c,i)=>{
 if(!visible(i))return
 let el=$('d'+i),numEl=$('d'+i+'n')
 if(!el)return
 function change(x){
 const old=knobs[i];el.value=x;knobs[i]=+el.value;if(numEl)numEl.value=knobs[i]
 let same=!finished&&(i===Engine.axis[n]||n===24&&i<5)
 if(knobs[i]===old)return
 if(n===21&&[2,3,6,7,8,9].includes(i))showScenario()
 if(finished){if(n===21&&i!==0)pulseTime(0);fresh()}
 liveTrace.tune(el,knobs,i,old,!same,c)
 }
 if(i===0&&numEl)numEl.onblur=()=>{numEl.value=knobs[0]}
 el.oninput=()=>change(el.value)
 if(numEl)numEl.onchange=()=>{if(!numEl.value||!numEl.validity.valid){numEl.value=knobs[i];$('message').textContent='Outside the allowed range or increment. Previous value retained.';return}change(numEl.value)}
 })
 $('planNote').textContent=n===21?'Choose an input above the rig. Start the feed for live readings or run the full 313-point experiment immediately. Manual sample takes one reading.':spec.note
 $('presetNote').textContent=cap()?'The first test locks your seed. Eight tests are shared across visits in this browser. Export the dossier before clearing the notebook to start again.':blind()?'Some source settings are hidden. Seeds 301 and 303 retain the same unknown case with different scatter when σ is positive. A change of parity changes the case.':'While running, adjustments take effect at the next reading. Changes to fixed conditions start a separate series. Export the full trace from Notebook.'
}
function preset(retainVisible=false){
 const previous=knobs
 pause();knobs=Object.assign(initial(),spec.presets[scenario])
 if(blind()){
 if(cap()&&spent().length){seed=spent()[0].seed;$('seed').value=seed}
 let odd=seed%2
 if(n===21){knobs[1]=odd?10:6;knobs[3]=odd?.16:.04;knobs[5]=.0002}
 if(n===22){knobs[2]=odd?1.6:2.5;knobs[3]=odd?20:12;knobs[6]=.02}
 if(n===23){knobs[2]=odd?4:0;knobs[5]=odd?0:.25;knobs[6]=1}
 if(n===24){knobs[5]=odd?.66:1;knobs[6]=odd?0:12;knobs[7]=.1}
 if(retainVisible)previous.forEach((value,i)=>{if(!spec.hidden.includes(i))knobs[i]=value})
 }
 $('preset').innerHTML=choice(blind()?['Unknown condition']:spec.cases,scenario);$('preset').disabled=blind()
 controls();fresh();if(n===21){eventLine('Ready. Start the selected input or run the full experiment.');return}if(cap()){eventLine('Plan eight tests. Each Step records immediately.');return}tick(true);eventLine('Run '+runNo+' ready. Preview only. Start or Step to acquire readings.')
}
let finished=false
function pause(){daq.halt();clearInterval(timer);live=false;liveTrace.apply();if($('run'))$('run').textContent='Start'}
function fresh(){daq.reset();
 liveTrace.reset();pause();finished=false
 if(cap()&&spent().length){session=spent();runNo=session[0].run;trace=session.slice();row=null;reader=Engine.make(n,knobs,seed,true);for(let i=0;i<trace.length;i++)reader();paintBench();return}
 runNo=Math.max(runNo,+readBox('run',0)||0,...logbook.map(r=>r.run))+1;remember('run',runNo)
 reader=Engine.make(n,knobs,seed,blind(),rigMode);trace=[];session=[];row=null;paintBench()
}
function decorate(r){return {run:runNo,mode:modeId,scenario:scenarioLabel(),seed,...r}}
function tick(initial=false){
 const prior=runNo
 const advance=liveTrace.apply()&&(n!==21||runNo===prior)

 if(cap()){
 pause()
 if(spent().length>=8){eventLine('Budget spent. Export your dossier.');return}
 row=decorate(reader(knobs));trace.push(row);daq.acquire(initial);paintBench();return
 }
 if(finished){if(n===21)pulseTime(0);fresh();eventLine('New manual run. Previous batch saved in Notebook.')}
 if(liveTrace.atLimit()){pause();paintBench();return}
 if(advance&&row&&(n===21||n===22&&live)){
 if(knobs[0]>=spec.controls[0][2]){pause();paintBench();return}
 knobs[0]=Math.min(spec.controls[0][2],+(knobs[0]+(n===22?1:knobs[0]<2?.025:.25)).toFixed(3));$('d0').value=knobs[0];if(document.activeElement!==$('d0n'))$('d0n').value=knobs[0]
 }
 row=decorate(reader(knobs));trace.push(row)
 if(n===21)row.injection=row.minutes===0&&trace.length===1
 daq.acquire(initial)
 if(n===21&&row.injection)eventLine('INJ-601 · '+(rigMode.step?'Step feed':'Pulse')+' at 0 min · Run '+runNo+'.')
 if(n===21&&row.minutes>=60&&live){pause();eventLine('Experiment complete at 60 min. Compare runs in Analysis.')}
 paintBench()
}
function keep(){daq.keep()}
function storeSamples(a){daq.store(a)}
function batch(){
 if(cap())return
 fresh();trace=Engine.batch(n,knobs,seed,blind(),rigMode).map(decorate);session=trace.slice();row=n===22?trace[300]:trace.at(-1);finished=true
 if(n===21)trace.forEach((r,i)=>r.injection=i===0)
 if(n<23)knobs[0]=row[xkey]
 if(n===24){knobs[0]=row.rpm;knobs[3]=row.path}
 controls();storeSamples(session);eventLine('Saved '+session.length+' observations in run '+runNo+'. The next manual reading starts a new run.');paintBench();setPanel(4)
}
function paintBench(){
 if(!$('desk')||!knobs.length)return
 $('seed').disabled=cap()&&spent().length>0
 $('run').hidden=$('keep').hidden=cap()
 for(let btn of document.querySelectorAll('[data-do="batch"],[data-do="reset"]'))btn.hidden=cap()
 for(let btn of document.querySelectorAll('[data-do="step"]')){btn.textContent=cap()?'Step · record test':n===21?'Manual sample':'Step';btn.disabled=cap()&&spent().length>=8}
 $('meters').innerHTML=meters()
 $('clock').textContent=row?('Trial '+row.trial):'Awaiting sample'
 if(row)$('clock').textContent=liveTrace.label()+$('clock').textContent
 $('keep').disabled=!row||session.includes(row)
 $('decision').innerHTML=decision()
 if(rendering==='Schematic')schematic();else if(rendering==='3D lab')scene?.update(data())
 let task=spec.tasks[taskIndex]
 $('below').innerHTML=(modeId==='Guided'?`<div class="strip"><div class="row"><h3>${taskIndex+1} / 12 &nbsp; ${task[0]}</h3>${action('All investigations','tasks')}</div><p>${task[1]}</p><p class="info">Open Experiments to review the expected result.</p></div>`:`<div class="call">${E(L.task)}</div>`)
 if(n===21&&(rigMode.step||rigMode.pfr))$('below').innerHTML='<div class="strip">'+rigLesson()+'</div>'
 historyPlots.draw();daq.render();syncRoutes();if(n===21)pulsePaint()
 if($('runPlots').open)$('runBody').innerHTML=charts()
}
const xkey=['minutes','seconds','trial','trial'][n-21],xlabel=['Time (min)','Time (s)','Trial','Test'][n-21]
function meters(){
 let r=row||{}
 let pairs=({21:[['Density · 1/min',r.measured],['Time · min',r.minutes],['Main path · 1/min',r.main]],22:[['Tank B · cm',r.measured],['Tank A · cm',r.level1],['Time · s',r.seconds]],23:[['Feed · kg/h',r.feed],['A · kg/h',r.outletA],['B · kg/h',r.outletB],['Balance · kg/h',r.imbalance],['DAQ · kg/h',r.measured],['z',r.z]],24:[['Duty · kW',r.measured],['FT · kg/s',r.flow],['Timed · kg/s',r.reference],['Head · m',r.head],['Hot out · °C',r.hotOut],['Cold out · °C',r.coldOut]]})[n]
 if(n===21&&rigMode.step)pairs=[['AI-601 · mg/L',r.measured],['Time · min',r.minutes],['Feed · mg/L',rigMode.dose]]
 else if(n===21&&rigMode.pfr)pairs[2]=['Outlet · mg/L',r.outlet_mg_L]
 return pairs.map(([k,x])=>`<div>${k}<strong>${short(x,6)}</strong></div>`).join('')
}
function issue(r){
 if(n===21)return r.measured<0?'Negative indication. Retained for diagnosis.':''
 if(n===22)return r.seconds<=r.delay?'Delay window. Check the zero.':''
 if(n===23)return [Math.abs(r.z)>2?'Investigate closure.':'',Math.abs(r.imbalance-r.measured)>.00001?'Recorder differs from raw closure.':''].filter(Boolean).join(' ')
 return r.decision
}
function decision(){
 let budget=cap()?'<div class="call"><b>'+spent().length+' / 8 Challenge tests recorded</b> · '+(spent().length===8?'Budget spent. Review Analysis and export your dossier.':'Step acquires and saves one test. Set the path, inlets, resistance and speed first.')+'</div>':''
 if(n===21&&!row)return ''
 if(!row)return budget+(cap()?'':'<p class="info">Step to acquire a reading.</p>')
 return budget+(issue(row)?'<div class="call orange">'+issue(row)+'</div>':'')+'<p class="info">'+[rigMode.step?'Compare detector concentration to the feed.':rigMode.pfr?'Check the exact arrival against the detector interval.':'Inspect the first two minutes and the tail separately.','Compare level changes from the initial steady state.','Adjust the three component readings. The separate recorder is a diagnostic only.','Judge E-701 only at 2400 rpm, resistance 1 and 70/20 °C. Use a ±0.50 kW guard.'][n-21]+'</p>'
}
function readings(a){
 if(n===21)return table(['Run','Reactor','Input','Time (min)','AI-601','Unit','Outlet (mg/L)','Check'],a.map(r=>[r.run,reactorName(r),r.input||'Pulse',short(r.minutes,3),short(r.measured,6),r.unit||'1/min',short(r.outlet_mg_L,6),issue(r)||'—']))
 const fields=({21:[['minutes','min'],['measured','Density (1/min)'],['main','Main (1/min)']],22:[['series','Series'],['seconds','s'],['stepFlow','Step (L/min)'],['level1','A (cm)'],['measured','B (cm)'],['pole','3τ pole (cm)']],23:[['feed','F'],['outletA','A'],['outletB','B'],['imbalance','Raw r'],['measured','DAQ'],['z','z'],['dF','ΔF'],['dA','ΔA'],['dB','ΔB']],24:[['path','Path'],['rpm','rpm'],['resistance','R'],['hot','Hot °C'],['cold','Cold °C'],['flow','FT kg/s'],['reference','Timed kg/s'],['head','m'],['hotOut','Hot out °C'],['coldOut','Cold out °C'],['nominal','Base kW'],['measured','DAQ kW']]})[n]
 return (n===23?'<p>Flows, residuals and corrections in kg/h. The standardized residual z is dimensionless.</p>':'')+table(['Run','Trial',...fields.map(f=>f[1]),'Check'],a.map(r=>[r.run,r.trial,...fields.map(([k])=>k==='series'?r[k]:k==='path'?'E-70'+r[k]:short(r[k],6)),issue(r)||'—']))
}
function charts(){
 if(!trace.length)return '<p>Acquire a sample to see the trace.</p>'
 if(n===21)return pulseDashboard([trace])
 let a=trace.filter(r=>r.series!=='test').slice().sort((x,y)=>x[xkey]-y[xkey]),v=n-21,comp=n>=23||!blind()
 let first=plot(['Density (1/min)','Tank B (cm)','DAQ and raw balance (kg/h)','Delivery and commissioning (kW)'][v],xlabel,a.map(r=>[r[xkey],r.measured,r[['theory','pole','imbalance','nominal'][v]]]),comp)
 let second=n===21?plot('First two minutes (1/min)',xlabel,a.filter(r=>r.minutes<=2).map(r=>[r.minutes,r.measured]),false):n===22?plot('Level changes (cm)',xlabel,a.map(r=>[r.seconds,r.level1,r.measured])):n===23?plot('Standardized residual',xlabel,a.map(r=>[r.trial,r.z]),false):plot('Indicated and timed flow (kg/s)',xlabel,a.map(r=>[r.trial,r.flow,r.reference]))
 return '<h3>Current trace</h3><p class="info">Blue shows the measured response. '+(comp?['Orange shows the ideal mixture.','Orange shows the 3τ approximation.','Orange shows the raw balance.','Orange shows commissioning duty.'][v]:'')+' '+['The second plot enlarges the fast branch window.','The second plot compares tank A in blue with B in orange. The withheld trace is separate.','The screen uses component readings only.','The second plot compares FT-701 in blue with timed collection in orange.'][v]+'</p><div class="pair">'+first+second+'</div>'
}
function analysis(){
 let a=session,text=`<p>Run ${runNo} · Seed ${seed} · ${a.length} saved observations</p>`
 if(!a.length)return text+'<div class="call">'+(cap()?'Select a test condition and use Step.':'Run a complete experiment or record individual readings.')+'</div>'
 if(n===21&&(a[0].input==='Step'||a[0].reactor==='PFR'))return text+readings(a)
 let avg=Engine.average
 if(n===21){
 const p=Engine.sorted(a,'minutes'),end=p.at(-1)[0],cut=end*2/3,full=Engine.moments(p)
 text+='<h3>Tracer recovery and moments</h3><p>Average repeated times first. Integrate the signed signal and its time-weighted moments by trapezoids, then divide the weighted integrals by recovered area. The shorter window stops at the last point through two thirds of the final time.</p>'
 if(!full||p[0][0]!==0)text+='<div class="call orange">Include zero time and at least one later point to capture the early pulse.</div>'
 const stats=(s,v)=>{let m=Engine.moments(v);return [s,short(v.at(-1)?.[0]),v.length,...['area','mean','variance','effective'].map(k=>short(m?.[k],6))]}
 text+=table(['Window','End (min)','Points','Area','Mean (min)','Variance (min²)','Effective tanks'],[stats('Full',p),stats('Short',p.filter(q=>q[0]<=cut)),stats('Coarse start',p.filter((q,j)=>j===0||q[0]>=2||Math.abs(4*q[0]-Math.round(4*q[0]))<1e-7))])
 if(full?.area>1e-12){
 if(!(full.variance>0&&full.mean>0)||p.some(q=>q[1]<0))text+='<p class="call orange">Signed moments are diagnostic only. Check the baseline, negative signals and spread before interpreting a probability density.</p>'
 text+=plot('Area-normalized signal (1/min)','Time (min)',p.map(([t,y])=>[t,y/full.area]),false)
 }else text+='<p>Insufficient area for normalization. Check baseline and sample timing.</p>'
 text+='<p>The coarse-start comparison keeps quarter-minute samples before 2 min. Effective tanks describe spread. A parallel fast path breaks the single-bank interpretation.</p>'
 }else if(n===22){
 const fit=Engine.identify(a),test=a.filter(r=>r.series==='test')
 text+='<h3>Single-pole identification</h3><p>Use the final training reading as an approximate steady change. Divide by the training amplitude for gain. Interpolate the first crossing of 63.212% of that reading, then subtract the given delay. Incomplete settling, offset and noise can bias both estimates.</p>'
 if(!fit)text+='<div class="call">Include a zero-time sample and a resolved positive rise after the delay. Check the baseline and extend the record.</div>'
 else{
 text+=table(['Training estimate','Value'],[['Gain · cm/(L/min)',short(fit.gain,6)],['Crossing · s',short(fit.cross,5)],['Fitted time · s',short(fit.tau,5)],['Test RMSE · cm',short(fit.rmse,6)]])
 if(test.length)text+='<h3>Withheld step · '+test[0].stepFlow+' L/min</h3><p>Blue shows reserved readings. Orange uses only the training gain, fitted time and known delay. Positive errors mean overprediction.</p><div class="pair">'+plot('Tank B (cm)','Time (s)',test.map(r=>[r.seconds,r.measured,fit.predict(r)]))+plot('Prediction minus reading (cm)','Time (s)',test.map(r=>[r.seconds,fit.predict(r)-r.measured]),false)+'</div>'
 else text+='<p>Use Fit and test step response to add the withheld step.</p>'
 }
 }else if(n===23){
 let last=a.at(-1),mean=k=>avg(a.map(r=>r[k]))
 text+='<h3>Reconcile the raw component readings</h3><p>All rates are in kg/h. Add each signed correction to its own reading. Standard uncertainties set the weights even with scatter off.</p>'+table(['Latest trial','Reading','Correction','Adjusted'],[['Feed','feed','dF'],['Outlet A','outletA','dA'],['Outlet B','outletB','dB']].map(([name,k,d])=>[name,short(last[k],5),short(last[d],5),short(last[k]+last[d],5)]))
 text+=table(['Diagnostic','Value'],[['Mean raw imbalance (kg/h)',short(mean('imbalance'),6)],['Mean display (kg/h)',short(mean('measured'),6)],['Latest adjusted imbalance (kg/h)',short(last.imbalance+last.dF-last.dA-last.dB,7)],['Trials with |z| > 2',a.filter(r=>Math.abs(r.z)>2).length],['Latest display minus raw (kg/h)',short(last.measured-last.imbalance,5)]])
 text+='<p>A large standardized residual calls for investigation. One constraint cannot identify the faulty channel. A growing difference between recorder and raw balance points to a separate recording problem.</p>'+plot('Display minus raw (kg/h)','Trial',a.map(r=>[r.trial,r.measured-r.imbalance]),false)
 }else{
 const points=a.filter(Engine.contract)
 text+='<h3>L-701 acceptance dossier</h3><p>E-701 at 2400 rpm, resistance 1 and 70/20 °C only. Use the combined standard uncertainty of 0.25 kW once. Accept if the lower bound meets 15 kW. Reject if the upper bound is below 15 kW. Otherwise report inconclusive. Keep the full guard on repeats.</p>'
 text+=points.length?table(['Test','Duty (kW)','Lower','Upper','Decision'],points.map(r=>[r.trial,short(r.measured,6),short(r.measured-.5,6),short(r.measured+.5,6),r.decision])):'<div class="call orange">No contract observation. Off-contract data are diagnostic only.</div>'
 if(new Set(points.map(r=>r.decision)).size>1)text+='<div class="call orange">Conflicting classifications. Preserve every result and investigate before making a recommendation.</div>'
 text+='<h3>Discriminate the cause</h3><p>Compare each path with its own commissioning prediction at matching settings. A common indication error shifts FT-701 relative to timed collection. A path-specific duty loss can occur with normal flow. Use the temperatures for a separate energy check.</p>'+table(['Test','Path','FT vs timed (%)','Duty minus baseline (kW)','Timed hot-side duty (kW)'],a.map(r=>[r.trial,'E-70'+r.path,short(100*(r.flow/r.reference-1)),short(r.measured-r.nominal,5),short(4.18*r.reference*(r.hot-r.hotOut),5)]))
 }
 return text+'<h3>Recorded observations</h3>'+readings(a)
}
function notebook(){return daq.notebook()}
const reportFields=n===24?['Investigator, date and proposal','Competing hypotheses and predictions','Risk assessment and stop criteria','Eight-test matrix and withheld condition','Raw data, calibration and deviations','Hydraulic and thermal calculations','Uncertainty budget and decision bounds','Validation and evidence against your diagnosis','Root cause and confirmation test','Acceptance recommendation and final report']:['Investigator and date','Objective and prediction','Apparatus, controls and test matrix','Risk review, holds and deviations','Results, units and uncertainty','Competing explanation and check','Recommendation and next test']
function report(){
 return (n===24?'<p><a href="../downloads/IEE_Student.zip" download>Download project brief, calibration and commissioning curves</a> · L701_Capstone folder</p>':'')+`<p>${E(L.task)}</p><p role="alert" id="noteError">${noteWarning()}</p><div class="read">${reportFields.map((k,j)=>`<label class="report"><b>${k}</b><textarea data-report="${j}">${E(readBox('report'+j,''))}</textarea></label>`).join('')}<p><span id="reportCount">${logbook.length}</span> observations will be included. Notes save locally as you type.</p>${action('Download report','report',true)}</div>`
}
function exportData(rows,file){
 if(!rows.length){alert('Record a measurement first.');return}
 const keys=Array.from(new Set(rows.flatMap(r=>Object.keys(r))))
 download(file+'.csv','\ufeff'+[keys,...rows.map(r=>keys.map(k=>r[k]??''))].map(r=>r.map(v=>'"'+String(v).replaceAll('"','""')+'"').join(',')).join('\r\n'),'text/csv')
}
function operation(key){
 if(n===21&&pulseOp(key))return
 if(daq.handle(key))return
 switch(key){
 case 'whole':case 'recent':historyPlots.range(key==='recent');break
 case 'expand':{let b=$('desk').classList.toggle('expanded');document.querySelector('[data-do="expand"]').textContent=b?'Collapse':'Expand';break}
 case 'step':pause();tick();break
 case 'reset':if(n===21)pulseTime(0);fresh();eventLine('Run reset. Saved observations remain in Notebook.');break
 case 'defaults':pause();if(n===21)rigMode={pfr:false,step:false,dose:1,pe:0,comparePe:20};modeId='Guided';$('mod').value=modeId;scenario=0;seed=301;$('seed').value=seed;preset();if(n===21)remount();break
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
 $('mod').onchange=()=>{pause();modeId=$('mod').value;if(n===21)rigMode={pfr:false,step:false,dose:1,pe:0,comparePe:20};scenario=0;preset();if(n===21)remount();else setPanel(0)}
 $('preset').onchange=()=>{pause();scenario=+$('preset').value;preset();setPanel(0)}
 $('seed').onchange=()=>{if(cap()&&spent().length){$('seed').value=seed;return}if(!$('seed').validity.valid||!$('seed').value){$('seed').value=seed;return}pause();seed=+$('seed').value;if(blind())preset(true);else{fresh();eventLine('New seed. Acquire a fresh sample.')}setPanel(0)}
 $('equipment').onchange=()=>inspectBench(+$('equipment').value)
 $('run').onclick=()=>{if(cap())return;if(live){pause();paintBench();return}if(n===21&&(!trace.length||finished||knobs[0]>=60)){injectPulse();return}if(n<23&&knobs[0]>=spec.controls[0][2]){knobs[0]=0;controls();fresh()}else if(finished)fresh();if(liveTrace.atLimit())return;live=true;$('run').textContent='Pause';daq.begin()}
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


// LAB21 transport and recorder share one model clock. Valve setpoints are
// independent ideal flow loops, not estimates of valve travel or available head.
function rigData(){
 const h=Engine.hydraulics(knobs,rigMode)
 const active=row&&row.acquisition!=='Preview'
 const visible=active&&!blind()
 // Render the last acquired conditions, even when a control edit is pending.
 const sampled=visible&&!rigMode.pfr
 const v=sampled?Object.assign(knobs.slice(),{0:row.minutes,2:row.tanks}):knobs
 const state=sampled?{...h,qMain:row.main_L_min,qFast:row.bypass_L_min,total:row.total_L_min,mainTime:row.tau,fastTime:row.fastMean_min,fraction:row.fast,stages:row.effectiveStages}:h
 const tracerFrame=sampled?Engine.cstrFrame(v,state,{step:row.input==='Step',dose:row.dose}):null
 const signals=tracerFrame?.signal||{stageSignals:[],fastSignal:0,outSignal:0}
 if(visible&&rigMode.pfr)signals.outSignal=rigMode.step?row.theory/rigMode.dose:row.theory
 const {minutes,pe,tau}=row||{}
 return {...rigMode,pe:visible?pe:rigMode.pe,profile:visible&&pe?z=>Engine.dispersion(minutes,tau*z,pe*z):null,tau:blind()?null:tau||h.mainTime,injection:active?runNo:0,minutes:active?row.minutes:knobs[0],tanks:v[2],qMain:blind()?null:state.qMain,qFast:blind()?null:state.qFast,
  effectiveStages:blind()?knobs[2]:state.stages,fast:blind()?null:state.fraction,tracerFrame,concealed:blind(),
  ...signals}
}
function pulseTime(t){
 knobs[0]=t
 if($('d0'))$('d0').value=t
 if($('d0n')&&document.activeElement!==$('d0n'))$('d0n').value=t
}
function injectPulse(){
 pulseTime(0)
 fresh()
 live=true;$('run').textContent='Pause'
 daq.begin()
}
function rigButton(){
 return `<div class="dosebar"><button class="primary" data-do="inject" id="injectPulse">Inject tracer</button><div><strong id="pulseState"></strong><div id="doseNote"></div></div></div>`
}
function rigSettings(){
 if(blind())return '<p>Unknown hydraulic conditions. Estimate the flow pattern from AI-601.</p>'
 const fixed=knobs[6]>0
 if(rigMode.pfr)return `<div class="flowMode">R-601 · Single path<div class="tools"><button data-do="times" aria-pressed="${!fixed}">Set time</button><button data-do="valves" aria-pressed="${fixed}">Set flow</button></div><div id="flowReadout"></div></div>`
 return `<div class="flowMode"><span>Hydraulic model</span><div class="tools"><button data-do="times" aria-pressed="${!fixed}">Set times</button><button data-do="valves" aria-pressed="${fixed}">Set flows</button></div>
 <button type="button" data-do="noBypass">No bypass</button><p class="info">Loads Scenario → No bypass and resets the rig to a fresh reference run. FT-603 should read 0 L/min.</p><div id="flowReadout"></div></div>`
}
function describeFlow(h){
 if(rigMode.pfr)return `<p>FT-601 · ${short(h.total)} L/min<br>Active volume · ${short(h.qMain*h.mainTime)} L<br>Transit time · ${short(h.mainTime)} min</p><p>${h.fixed?'Fixed 7.2 L tube.':'Volume adjusts to the nominal time.'} ${rigMode.pe?'Single path · Pe '+rigMode.pe+'. Orange shading shows relative pulse strength or step fraction.':'No bypass or axial mixing.'}</p>`
 return `<div class="flowReadings"><div>FT-601<strong>${short(h.total)} L/min</strong></div><div>FT-602<strong>${short(h.qMain)} L/min</strong></div><div>FT-603<strong>${short(h.qFast)} L/min</strong></div></div>
 <p>${h.fixed?'FCV-602 and FCV-603 track the two flow setpoints. Fixed working volumes.':'The virtual rig resizes its volumes to meet the specified times at 1 L/min before faults.'}</p>
 <p>V-601 · ${knobs[2]} × ${short(h.bank/knobs[2])} L · ${short(h.mainTime)} min<br>V-602 · ${short(h.branch)} L · ${h.qFast?short(h.fastTime)+' min':'closed'}<br>Bypass · ${short(h.fraction*100,2)}% · ${h.stages} mixing zone${h.stages===1?'':'s'}</p>`
}
function tracerStatus(){
 const el=$('cstrTracer')
 if(!el)return
 el.hidden=rigMode.pfr||blind()||rendering!=='3D lab'
 if(el.hidden){el.innerHTML='';return}
 const d=rigData(),frame=d.tracerFrame
 const values=frame?.concentrations,strength=frame?.strength
 const card=(label,v,c,note='')=>`<div class="tracerStation"><span>${label}</span><strong>${Number.isFinite(v)?short(v,6)+' mg/L':'—'}</strong><div class="tracerTrack" aria-hidden="true"><i style="width:${100*(c||0)}%"></i></div>${note?'<small>'+note+'</small>':''}</div>`
 const cells=Array.from({length:d.tanks},(_,i)=>card('Tank '+(i+1),values?.stages[i],strength?.stages[i],frame&&d.effectiveStages<d.tanks?'Mixing zone '+frame.zones[i]:''))
 cells.push(card('V-602 · Bypass',d.qFast?values?.fast:0,strength?.fast,d.qFast?'':'Closed'),card('MX-601 · Outlet',values?.out,strength?.out))
 const state=frame?(live?'Running':finished||row.minutes===60?'Run complete':'Paused')+' · '+short(row.minutes,3)+' min':'Ready for injection'
 el.innerHTML=`<div class="tracerHead"><b>Model tracer concentration</b><span>${state}</span></div><div class="tracerStations">${cells.join('')}</div><p>${frame?'Orange scale: 0 to '+short(frame.reference,6)+' mg/L ('+(rigMode.step?'feed concentration':'first mixing-zone initial pulse concentration')+'). Higher values use full orange.':'Start or take a manual sample to show the calculated concentrations.'} Tanks are numbered left to right. Mixing particles and pipe marker speeds are illustrative. ${rigMode.step?'The inlet stays orange during the sustained feed.':'The brief inlet marker illustrates injection; the model has no pipe holdup.'} AI-601 readings include detector error.</p>`
}
function pulsePaint(){
 tracerStatus()
 const active=row&&row.acquisition!=='Preview'
 $('injectPulse').disabled=live
 $('run').textContent=live?'Pause':active&&!finished&&knobs[0]<60?'Resume':'Start'
 $('pulseState').textContent=live?(rigMode.step?'Step feed on':'Pulse in transit'):finished||active&&row.minutes===60?'Run complete':active?'Experiment paused':'Ready for injection'
 $('doseNote').textContent=active?'INJ-601 · Run '+runNo+' · '+short(row.minutes,3)+' min'+(row.minutes===0?' · Injection':''):rigMode.dose+(rigMode.step?' mg/L · sustained feed':' mg · single injection')
 if(!blind()&&$('flowReadout'))$('flowReadout').innerHTML=describeFlow(Engine.hydraulics(knobs,rigMode))
 $('keep').disabled=!active||liveTrace.pending()
 $('d0').disabled=$('d0n').disabled=live
 if(!active)$('daqHint').textContent='Start the selected input or use Manual sample. The interval controls playback speed.'
 if(active&&live&&!liveTrace.pending())$('daqHint').textContent=($('autoRecord').checked?'Saving each sample. ':'Manual recording. ')+'A fixed setting change begins a new experiment at zero.'
 $('rtdLive').innerHTML=active?pulseDashboard([trace],true):previewModels()+'<p class="info">Track the response at each station during a run. Compare saved runs in Analysis.</p>'
}
function pulseOp(k){
 if(['tankRig','tubeRig','dispersedRig','pulseMode','stepMode'].includes(k)){
  switchRig({...rigMode,...(k.endsWith('Rig')?{pfr:k!=='tankRig',pe:k==='dispersedRig'?rigMode.comparePe:0}:{step:k==='stepMode'})});return true
 }
 if(k==='noBypass'){
  if(!blind()){scenario=spec.cases.indexOf('No bypass');preset();setPanel(0);eventLine('No bypass · FT-603 reads 0 L/min. Start the selected input to begin.')}
  return true
 }
 if(k==='inject'){if(!live)injectPulse();return true}
 if(k==='times'||k==='valves'){
  if(blind()||((k==='valves')===(knobs[6]>0)))return true
  const running=live
  pause()
  const split=Engine.hydraulics(knobs,rigMode).fraction
  let notice=''
  if(k==='valves'){
   knobs[6]=+(1-split).toFixed(2);knobs[7]=+split.toFixed(2)
   notice=' Total flow starts at 1 L/min. Residence times follow the fixed volumes.'
  }else{
   knobs[3]=split?Math.max(.01,Math.min(.30,+split.toFixed(2))):0
   if(Math.abs(split-knobs[3])>1e-8)notice=' Fast fraction adjusted from '+short(100*split,2)+'% to '+short(100*knobs[3],2)+'% for the 1–30% open range.'
   knobs[6]=knobs[7]=0
  }
  pulseTime(0);controls()
  if(running)injectPulse();else fresh()
  eventLine('New run · '+(knobs[6]?rigMode.pfr?'Fixed tube volume, adjustable flow.':'Fixed volumes, independent flow controllers.':rigMode.pfr?'Prescribed transit time.':'Prescribed branch times.')+notice)
  return true
 }
 return false
}
function pulseSeries(a){
 const points=Engine.sorted(a,'minutes')
 let area=0
 const recovery=points.map(([t,y],j)=>{
  if(j)area+=(t-points[j-1][0])*(y+points[j-1][1])/2
  return [t,100*area]
 })
 return {id:a[0].run,points,recovery,m:Engine.moments(points),zero:points[0][0]===0,
  negative:points.some(p=>p[1]<0),end:points.at(-1)[0]}
}
const traceColors=['#2247bd','#bf4d0e','#007961','#8a3c91','#844917','#006c94']
// Each virtual port is upstream of the final mixer. Keep the measured
// response separate, including the noise and bias applied at AI-601.
function tubeTrends(rows){
 const r=rows.at(-1),step=r.input==='Step'
 const stations=[25,50,75,100].map((pct,i)=>{
  const key='PFR'+pct+(step?'_step':'_pulse')+'_mg_L'
  const points=Engine.sorted(rows.map(q=>({minutes:q.minutes*60,measured:q[key]})),'minutes')
  return {pct,current:r[key],id:pct+'%',points,color:['#2159b6','#863582','#168c80','#b34f0c'][i],time:r['PFR'+pct+'_arrival_s'],zero:points[0][0]===0,stairs:step&&!r.pe}
 })
 return `<section class="cstrTrends"><h3>R-601 · Axial response</h3>
 <p>Run ${r.run} · ${step?'Sustained feed · '+r.dose+' mg/L':'Single pulse · '+r.dose+' mg'} · ${short(r.total_L_min)} L/min</p>
 <div class="cstrLegend">${stations.map(s=>'<span style="color:'+s.color+'">● '+s.id+'</span>').join('')}</div>
 ${pulsePlot(stations,'points',step?'Step along the tube':'Pulse along the tube','mg/L',3600,null,1,r.PFR_arrival_s)}
 ${table(['Station',r.pe?'Mean (s)':'Arrival (s)','Current (mg/L)','Status'],stations.map(s=>[s.id,short(s.time,2),short(s.current,6),r.pe?(r.minutes*60<s.time?'Before mean':'At or past mean'):!step&&s.current>0?'Pulse in sample interval':r.minutes*60+1e-9<s.time?'Awaiting front':step?'Feed present':'Arrival reached']))}
 <p class="info">The stations are at fractions of active volume. The last station is the effluent before detector error. ${r.pe?'With dispersion, station times are means. Tracer can appear before the mean.':step?'The front reaches each station at its transit time. The plotted steps use the first recorded sample at or after arrival.':'The recorder averages an ideal impulse over a sampling interval. The sample centre may precede or follow the exact arrival. The outlet interval is '+short(r.PFR_width_min*60,3)+' s. Its height depends on sampling width. A manual series can miss the pulse or misstate recovery.'}</p></section>`
}
function stepDashboard(groups){
 const series=groups.map(a=>{
  const r=a[0],points=Engine.sorted(a,'minutes'),fraction=points.map(([t,y])=>[t,y/r.dose])
  const hit=p=>fraction.find(v=>v[1]>=p)?.[0]
  return {latest:a.at(-1).measured/r.dose,id:r.run,reactor:reactorName(r),dose:r.dose,points,fraction,zero:points[0][0]===0,stairs:r.reactor==='PFR'&&!r.pe,hit}
 })
 const show=series.slice(0,6)
 return `<section class="pulseBox">${groups.length===1?reactorTrends(groups[0]):''}
 <h3>AI-601 · ${series.length>1?'Step comparison':'Step response'}</h3>
 <div class="cstrLegend">${show.map((c,i)=>'<span style="color:'+traceColors[i]+'">● Run '+c.id+' · '+E(c.reactor)+'</span>').join('')}</div>
 <div class="pulseGrid">${pulsePlot(show,'points','Detector concentration','mg/L',60)}${pulsePlot(show,'fraction','Fraction of inlet','C/C₀',60)}</div>
 ${table(['Run','Feed (mg/L)','t₁₀ (min)','t₅₀ (min)','t₉₀ (min)','Latest C/C₀'],series.map(s=>[s.id,s.dose,...[.1,.5,.9].map(p=>short(s.hit(p),3)),short(s.latest,5)]))}
 <p class="info">${series.length>6?'Plots show six runs. ':''}Times show the first saved crossing of 10%, 50% and 90% of the feed in the displayed data. A dash means no crossing was observed. Missing early samples, bias and noise affect these estimates. A step is sustained, so pulse recovery and pulse moments do not apply.</p></section>`
}
function responseSummary(groups){
 const sets=groups.filter(a=>a.length)
 if(!sets.length)return '<p>No matching readings.</p>'
 return table(['Run','Reactor','Input','Dose or feed','Count','Latest AI-601'],sets.map(a=>{
 const r=a.at(-1)
 return [r.run,reactorName(r),r.input||'Pulse',r.dose>0&&r.input?r.dose+(r.input==='Step'?' mg/L':' mg'):'—',a.length,short(r.measured,6)+' '+(r.unit||'1/min')]
 }))+pulseDashboard(sets)
}

function reactorTrends(rows){
 const r=rows.at(-1)
 if(!r||r.mode==='Challenge')return ''
 if(r.reactor==='PFR')return tubeTrends(rows)
 const pulseMass=r.input==='Pulse'?r.dose:1,feed=r.input==='Step'?r.dose:1
 if(!Number.isFinite(r.CSTR1_pulse_mg_L))return '<p class="info">This run predates reactor sampling. Inject again to capture the individual outlets.</p>'
 const count=r.tanks,ports=Array.from({length:count},(_,i)=>i+1)
 const colors=['#2365ae','#ba3933','#448019','#80419c','#b15900','#04757a']
 const curves=ports.map(j=>{
  const series=key=>Engine.sorted(rows.filter(v=>Number.isFinite(v[key])).map(v=>({minutes:v.minutes*60,measured:v[key]})),'minutes')
  const points=series('CSTR'+j+'_pulse_mg_L'),step=series('CSTR'+j+'_step_mg_L')
  return {now:r['CSTR'+j+'_pulse_mg_L'],level:r['CSTR'+j+'_step_mg_L'],id:'CSTR '+j,color:colors[j-1],points,step,zero:points[0]?.[0]===0,peak:points.reduce((p,v)=>v[1]>p[1]?v:p)}
 })
 const legend=curves.map((c,i)=>`<span style="color:${c.color}"><svg width="29" height="12" aria-hidden="true"><path d="M0 6H29" stroke="currentColor" stroke-width="3" stroke-dasharray="${pulseDashes[i]}"/></svg>${c.id}</span>`).join('')
 const source=step=>`<div class="inputTrace"><svg viewBox="0 0 114 47" width="114" height="47" role="img" aria-label="${step?'Sustained step starting at zero':'Ideal impulse at zero'}"><path d="M6 30H109" stroke="#7991a4"/><path d="${step?'M6 30H29V7H109':'M29 30V4M23 11L29 4 35 11'}" stroke="#ad4515" stroke-width="3" fill="none"/><text x="29" y="44" font-size="11" text-anchor="middle">0 s</text></svg><div><b>${step?'Step input · '+feed+' mg/L':'Pulse input · '+pulseMass+' mg'}</b><br>${step===(r.input==='Step')?'Selected input':'Model comparison'}</div></div>`
 return `<section class="cstrTrends"><h3>Reactor outlet trends</h3>
 <p class="info">Run ${E(r.run)} · Tracer enters upstream of the split. Each line follows the outlet of one tank in the same bank, before the bypass rejoins. ${r.effectiveStages<count?'Tanks sharing a mixing zone have coincident curves.':''}</p>
 <div class="cstrLegend">${legend}<span style="color:#28384a">┄ Ideal PFR · ${short(r.PFR_arrival_s,2)} s</span></div>
 <div class="cstrPairs"><div>${source(false)}${pulsePlot(curves,'points','Pulse response','mg/L',3600,r.PFR_arrival_s)}</div><div>${source(true)}${pulsePlot(curves,'step','Step response','mg/L',3600,r.PFR_arrival_s,feed)}</div></div>
 ${curves[0].points.at(-1)[0]>r.PFR_arrival_s*2?`<div class="cstrZoom">${pulsePlot(curves,'points','Early pulse · first two residence times','mg/L',r.PFR_arrival_s*2,r.PFR_arrival_s)}</div>`:''}
 ${table(['Outlet','Pulse now (mg/L)','Peak so far (mg/L)','Peak time (s)','Step now (mg/L)'],curves.map(c=>[c.id,short(c.now,6),short(c.peak[1],6),short(c.peak[0],2),short(c.level,6)]))}
 <p><b>Ideal plug flow</b> · Same active volume and main flow as the entire bank. The dashed pulse marker indicates arrival at <i>τ</i> = <i>V</i><sub>active</sub>/<i>Q</i><sub>main</sub> = ${short(r.tau,4)} min. Its height has no concentration value. The step jumps from 0 to ${feed} mg/L at that instant. Both reference lines exclude the bypass.</p>
 <p class="info">Virtual sampling ports · The pulse splits in proportion to flow. The other input is a unit reference under the same hydraulic conditions. Peaks use sampled times. Only AI-601 includes detector bias and noise.</p></section>`
}
const pulseDashes=['none','8 4','3 3','10 3 2 3','12 6','4 4']


function pulsePlot(curves,type,title,yLabel,cut,pfr=null,feed=1,tubeTime=null,cursor=null,observations=[],options={}){
 const stage=Number.isFinite(pfr),timeUnit=stage||tubeTime?'s':'min'

 const data=curves.map(c=>c[type].filter(p=>p[0]<=cut))
 let min=0,max=0,xmax=0
 for(const a of data)for(const [t,y] of a){min=Math.min(min,y);max=Math.max(max,y);xmax=Math.max(xmax,t)}
 for(const o of observations)for(const [t,y] of o.points){
  min=Math.min(min,y);max=Math.max(max,y);xmax=Math.max(xmax,t)
 }
 if(tubeTime)xmax=Math.max(xmax,tubeTime*1.15)
 if(stage){
  // Keep the comparison time visible without extrapolating sampled data.
  xmax=Math.max(xmax,pfr*1.35)
  if(type==='step')max=Math.max(feed,max)
 }
 if(!xmax)xmax=cut===2?2:1
 const pad=((options.ceiling??max)-min||.01)*.08
 max=options.ceiling??(max+pad);if(min<0)min-=pad
 const X=t=>+(82+t/xmax*316).toFixed(2),Y=y=>+(154-(y-min)/(max-min)*119).toFixed(2)
 const fmt=x=>x!==0&&Math.abs(x)<.01?x.toExponential(1):Number(x.toPrecision(3))
 let lines='',theory='',idealRef=''
 for(let i=0;i<=3;i++){
  const y=min+i*(max-min)/3,x=i*xmax/3
  lines+=`<path d="M82 ${Y(y)}H398" stroke="#dfe7ee"/><text x="76" y="${Y(y)+4}" text-anchor="end">${fmt(y)}</text><text x="${X(x)}" y="173" text-anchor="middle">${fmt(x)}</text>`
 }
 if(curves.some(c=>c.zero))lines+=`<path d="M82 25V154" stroke="#008674" stroke-width="2" stroke-dasharray="4 3"/><text x="82" y="17" fill="#006552">▼ ${stage?"":"Injection"}</text>`
 if(stage){
  const x=X(pfr),y=Y(feed)
  const d=type==='step'?'M82 '+Y(0)+'H'+x+'V'+y+'H398':'M'+x+' '+Y(0)+'V25l-5 7m5 -7 5 7'
  idealRef='<path d="'+d+'" stroke="#28384a" stroke-width="2" fill="none" stroke-dasharray="5 3"/><text x="'+x+'" y="17" text-anchor="middle">'+(options.detector?'Ideal PFR':'PFR')+'</text>'
  if(!options.detector)theory+=idealRef
 }
 if(cursor!=null&&cursor*60<=xmax)lines+=`<path d="M${X(cursor*60)} 26V154" stroke="#788794" stroke-width="1.5"/><circle cx="${X(cursor*60)}" cy="26" r="3" fill="#788794"/>`
 data.forEach((points,i)=>{
  if(!points.length)return
  const color=curves[i].color||traceColors[i],last=points.at(-1)
  theory+=`<path d="M${points.map(([x,y],j)=>j&&curves[i].stairs?'H'+X(x)+'V'+Y(y):(j?'L':'')+X(x)+' '+Y(y)).join('')}" stroke="${color}" stroke-width="2.6" stroke-dasharray="${pulseDashes[i]}" stroke-linejoin="round" fill="none"/>${options.detector?'':`<circle cx="${X(last[0])}" cy="${Y(last[1])}" r="3.5" fill="${color}"><title>${stage||tubeTime?"":"Run "}${E(curves[i].id)} · ${short(last[0],3)} ${timeUnit} · ${short(last[1],6)}</title></circle>`}`
 })
 if(observations.length&&min<0)lines+=`<path d="M82 ${Y(0)}H398" stroke="#8496a9" stroke-dasharray="2 3"/>`
 if(!options.detector)lines+=theory
 for(const o of observations){
  lines+=`<g class="${options.detail?'aiDetailSamples':'aiSamples'}" data-run="${E(o.r.run)}" fill="${o.color}" stroke="${o.color}" stroke-width=".9">`
  lines+=o.points.map(([t,y,trial],j)=>{
   const tip=`<title>AI-601 · Run ${E(o.r.run)} · Trial ${E(trial)} · ${short(t,3)} s · ${short(y,6)} mg/L</title>`
   if(options.ceiling!=null&&y>options.ceiling){const x=X(t);return `<path d="M${x} 35l-4 6h8z" stroke="white" stroke-width=".6">${tip}</path>`}
   return `<circle cx="${X(t)}" cy="${Y(y)}" r="${j===o.points.length-1?3.6:o.points.length>120?2:2.6}" fill-opacity=".23" stroke-opacity=".85">${tip}</circle>`
  }).join('')
  lines+='</g>'
 }
 if(options.detector)lines+='<g class="detectorTheory" pointer-events="none">'+theory+idealRef+'</g>'
 return `<div class="pulsePlot"><b>${title} · ${yLabel}</b><svg viewBox="0 0 420 202" role="img" aria-label="${options.detail?"Early detail · ":""}${title} in ${yLabel} against time in ${stage||tubeTime?"seconds":"minutes"}">${lines}<text x="240" y="195" text-anchor="middle">Time (${timeUnit})</text></svg></div>`
}
function pulseDashboard(groups,compact=false){
 const runs=groups.filter(a=>a.length)
 if(!runs.length)return ''
 const r=runs[0].at(-1)
 const endTime=Math.max(...runs[0].map(x=>x.minutes))
 const note=r.pe&&r.input==='Pulse'?`<p class="info">Exact model recovery from injection through ${short(endTime,3)} min · ${short(100*Engine.dispersion(endTime,r.tau,r.pe).step,4)}%. The recorded area below uses the sampled window. Narrow peaks, long tails, incomplete records and detector error can shift it above or below the model value.</p>`:''
 return observedPlots(runs,compact)+(runs.length===1?note:'')+recordedResponse(runs,compact)
}
function recordedResponse(groups,compact=false){
 const steps=groups.filter(a=>a[0]?.input==='Step')
 if(steps.length){
  const pulses=groups.filter(a=>a.length&&a[0].input!=='Step')
  return (pulses.length?'<p>Pulse and step runs use different units and are plotted separately.</p>'+recordedResponse(pulses,compact):'')+stepDashboard(steps)
 }
 const curves=groups.filter(a=>a.length).map(pulseSeries)
 if(!curves.length)return ''
 const c=curves[0],m=c.m,one=curves.length===1
 const isTube=one&&groups.find(a=>a.length)[0].reactor==='PFR'
 const summary=one?`<div class="pulseStats">${[['Recovery',m?short(m.area*100,3)+'%':'—'],['Mean · min',short(m?.mean,4)],['Variance · min²',short(m?.variance,4)],[isTube?'Nominal mean · min':'Effective tanks',isTube?short(groups.find(a=>a.length)[0].tau,4):short(m?.effective,3)]].map(([label,v])=>`<div>${label}<strong>${v}</strong></div>`).join('')}</div>`:
 table(['Run','End (min)','Recovery (%)','Mean (min)','Variance (min²)','Effective tanks'],curves.map(r=>[r.id,r.end,r.m?short(100*r.m.area,3):'—',short(r.m?.mean,4),short(r.m?.variance,4),short(r.m?.effective,3)]))
 const show=curves.slice(0,6)
 const key=show.map((r,i)=>`<span style="color:${traceColors[i]}">● Run ${r.id} · ${E(reactorName(groups[i][0]))}</span>`).join(' ')
 return `<section class="pulseBox">${one?reactorTrends(groups.find(a=>a.length)):'<p class="info">Select one run to inspect its individual sampling stations.</p>'}<div class="row"><h3>${one?(isTube?'Pulse response · AI-601 tube outlet':'Pulse response · AI-601 mixed outlet'):'Pulse comparison'}</h3><b class="pulseKey">${key}</b></div>${summary}
 <div class="pulseGrid">${pulsePlot(show,'points','Outlet density','min⁻¹',60)}${pulsePlot(show,'recovery','Cumulative recovery','%',60)}${compact?'':pulsePlot(show,'points','First two minutes','min⁻¹',2)}</div>
 <p class="info">${curves.length>6?'Plots show the first six selected runs. ':''}${curves.some(v=>!v.zero)?'Missing time zero. Only the sampled window is integrated. ':''}${curves.some(v=>v.negative)?'Signed readings retained. Nonphysical moments are diagnostic only. Check the baseline. ':''}${curves.some(v=>v.points.length<3)?'Too few distinct times for reliable moments. ':''}${curves.some(v=>v.end<60)?'Partial window. Moments change as the tail arrives. ':''}Recovery uses the signed signal before normalization. ${compact?'Uses all current readings. Analysis uses saved readings.':''}</p></section>`
}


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
