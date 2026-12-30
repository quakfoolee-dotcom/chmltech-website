const spec=rigs[n],edu=DAVStudy[n],storeKey='dav2:'+n+':',readBox=(k,df)=>get(storeKey+k,df),remember=(k,v)=>save(storeKey+k,v)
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
 return {running:live,selected,sample:row?runNo+'-'+row.trial:null,measured:row?.measured??null,source:blind()?null:knobs[0],rate:knobs[1],mass:row?.measured??null,shift:knobs[4],load:knobs[0],temp:row?.measured??null,feed:2+knobs[0],rpm:400+100*knobs[1],yieldPct:row?.measured??null}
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
 $('hint').textContent=i?'Select a tagged component to inspect its role. Schematic only, dimensions are illustrative.':'Drag to rotate · Pinch or scroll to zoom · Select a tag to inspect · '+["Gold dots trace signal transmission only. The impulse line is sealed.", "Each pulse represents a fresh tared cup. Gold dots trace the scale signal.", "Arrows show circulation. Gold dots show heater commands and temperature data.", "Each reading represents a fresh batch. Arrows show the charge path. Animation speed is illustrative."][n-5]
 for(let e of document.querySelectorAll('[data-pane]')){e.classList.toggle('active',+e.dataset.pane===i);e.setAttribute('aria-pressed',+e.dataset.pane===i)}
 if(bench){work.innerHTML='';paintBench();return}
 let title=`<div class="row"><h2>${panes[i]}</h2>${action('Back to 3D lab','back')}</div>${daq.panelStatus(i)}`
 if(i===2)work.innerHTML=title+`<p>Five inspection points on the ${spec.name.toLowerCase()}. Choose a tag to locate it in the 3D model.</p>`+spec.parts.map(([tag,name,d,q],j)=>`<article class="equip"><button data-find="${j}">${tag}</button><div><h3>${name}</h3><p>${d}</p><p class="sub">${q}</p></div></article>`).join('')+`<h3>Instrument and model ranges</h3>`+table(['Setting','Range','Unit'],spec.controls.map(([k,a,b,s,v,u,o])=>[k,o?o.join(' / '):a+' to '+b,u||'1']))
 if(i===3)work.innerHTML=title+`<p>Choose an investigation. The task appears below the bench in Guided mode. Use a fresh seed for independent measurements.</p>`+spec.tasks.map(([h,b,r],j)=>`<article class="equip"><button data-task="${j}">Task ${j+1}</button><div><h3>${h}</h3><p>${b}</p>${details('What you should find',E(r))}</div></article>`).join('')+`<div class="call">${E(L.task)}</div>`
 if(i===4)work.innerHTML=title+daq.analysisPanel()
 if(i===5)work.innerHTML=title+notebook()
 if(i===6)work.innerHTML=title+report()
 if(i===8||i===9){
 let code=(i===8?'PFD':'PID')+'-20'+n,src='../assets/'+code+'.svg',prompt=spec.prompt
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
 let same=({5:[],6:[4],7:[0],8:[0,1]})[n].includes(i)
 if(knobs[i]===old)return
 if(finished)fresh()
 liveTrace.tune(el,knobs,i,old,!same,c)
 }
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
 if(n===5)knobs[0]=odd?17:23
 if(n===6){knobs[1]=odd?-.7:.3;knobs[5]=odd?0:.04}
 if(n===7){knobs[1]=odd?2.5:1.8;knobs[2]=odd?.08:-.04;knobs[3]=odd?19:21}
 if(n===8){knobs[2]=odd?-3:5;knobs[3]=odd?2:-2}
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
 if(n===6)knobs[4]=row.shift
 if(n===7)knobs[0]=row.load
 if(n===8){knobs[0]=row.A;knobs[1]=row.B}
 controls();storeSamples(session);eventLine('Saved '+session.length+' observations in run '+runNo+'. Step begins a new manual run.');paintBench();setPanel(4)
}
function meters(){
 const r=row,m=r?.measured,v=knobs
 let pairs=({5:[['Scan · kPa',m],['Mean · kPa',r?.average],['Nyquist · Hz',v[1]/2]],6:[['Fill · g',m],['Shift',v[4]?'B':'A'],['Saved fills',session.length]],7:[['Outlet · °C',m],['Load · kW',v[0]],['Set',v[0]<6?'Train':v[0]>=8?'Check':'Gap']],8:[['Yield · %',m],['Feed · L/min',2+v[0]],['Mixer · rpm',400+100*v[1]]]})[n]
 return pairs.map(([k,x])=>`<div>${k}<strong>${typeof x==='string'?E(x||'—'):short(x)}</strong></div>`).join('')
}
function paintBench(){
 if(!$('desk')||!knobs.length)return
 $('meters').innerHTML=meters()
 $('clock').textContent=row?(n===5?'t = '+short(row.seconds,4)+' s':'Trial '+row.trial):'Awaiting sample'
 if(row)$('clock').textContent=liveTrace.label()+$('clock').textContent
 $('keep').disabled=!row||session.includes(row)
 $('decision').innerHTML=decision()
 if(rendering==='Schematic')schematic();else if(rendering==='3D lab')scene?.update(data())
 let task=spec.tasks[taskIndex]
 $('below').innerHTML=(modeId==='Guided'?`<div class="strip"><div class="row"><h3>${taskIndex+1} / 12 &nbsp; ${task[0]}</h3>${action('All investigations','tasks')}</div><p>${task[1]}</p><p class="info">Open Experiments to review the expected result.</p></div>`:`<div class="call">${E(L.task)}</div>`)
 historyPlots.draw();daq.render();syncRoutes()
 if($('runPlots').open)$('runBody').innerHTML=charts()
}
function decision(){
 let [a,b,c,d,e,f]=knobs
 let txt=n===5?blind()?'Compare the same source at two rates.':2*a>=b?(2*a===b?'Exactly at Nyquist. Phase can hide the oscillation.':'Undersampled. The predicted fold is '+short(Engine.signal(knobs,0).alias)+' Hz.'):'The fundamental is below Nyquist. Check analog attenuation and higher harmonics.':
 n===6?blind()?'Check for a drift within each shift before pooling fills.':f!==0?'Drift is active. The unadjusted shift interval can be misleading.':'One reading represents one independent fill. Compare the uncertainty of two means with that of a single mean.':
 n===7?a<6?'Training observation. Used in both regressions.':a>=8?'Independent check. Excluded from both fits.':'Gap observation. Excluded from the fit and check scores.':
 a===0&&b===0?'Centre run. Compare with the average of the four corner means.':Math.abs(a*b)===1?'Corner run. Preserve both codes for the interaction contrast.':'Confirmation run. Excluded from the factorial estimates.'
 if(n===7&&row&&row.measured>=100)txt+=' This high temperature is a synthetic extrapolation. No phase behaviour or physical operating range has been validated.'
 return '<p class="info">'+E(txt)+'</p>'
}
function readings(a){
 let cols=({5:[['seconds','Time (s)'],['rate','Rate (Hz)'],['measured','Pressure (kPa)'],['average','Average (kPa)']],6:[['shift','Shift'],['target','Target (g)'],['measured','Mass (g)']],7:[['role','Set'],['load','Load (kW)'],['measured','Outlet (°C)']],8:[['role','Set'],['A','A'],['B','B'],['feed','Feed (L/min)'],['rpm','Speed (rpm)'],['measured','Yield (%)']]})[n]
 return table(['Run','Trial',...cols.map(c=>c[1])],a.map(r=>[r.run,r.trial,...cols.map(([k])=>k==='shift'?r.shift?'B':'A':typeof r[k]==='number'?short(r[k],k==='seconds'?5:4):r[k]||'—')]))
}
function charts(){
 let a=trace.slice(-160)
 if(!a.length)return '<p>Step through a measurement or run the design to draw the first chart.</p>'
 let first=plot(n===5?'Acquired pressure (kPa)':n===6?'Measured mass (g)':n===7?'Outlet temperature (°C)':'Yield (%)',n===5?'Time (s)':'Trial in execution order',a.map(r=>[n===5?r.seconds:r.trial,r.measured,r.theory]),!blind())
 let second='',desc=''
 const graph=(label,x,a)=>plot(label,x,a,false)
 if(n===5){
 second=graph('Trailing average (kPa)','Time (s)',a.filter(r=>r.average!=='').map(r=>[r.seconds,r.average]))
 desc='Only complete windows appear. The time is the last scan in each window. Smoothing may conceal peaks.'
 }else if(n===6){
 second=graph('Departure from target (g)','Trial in execution order',a.map(r=>[r.trial,r.measured-r.target]))
 desc='A persistent slope suggests order effects. In a comparison run the odd trials belong to A and even trials to B.'
 }else if(n===7){
 let p=Engine.fit(session)
 second=p?graph('Observed minus training line (K)','Load (kW)',session.slice().sort((x,y)=>x.load-y.load).map(r=>[r.load,r.measured-p.predict(r.load)])):graph('Observed outlet (°C)','Heater load (kW)',a.slice().sort((x,y)=>x.load-y.load).map(r=>[r.load,r.measured]))
 desc=p?'The second plot uses saved observations. A positive residual at 8–12 kW means the training line underpredicts the outlet.':'Record two distinct training loads to replace the response chart with fitted residuals.'
 }else{
 let p=Engine.effects(session)
 second=p?plot('Interaction · yield (%)','Feed code A',[[-1,p.means[0],p.means[2]],[1,p.means[1],p.means[3]]]):graph('Agitation setting (rpm)','Trial in execution order',a.map(r=>[r.trial,r.rpm]))
 desc=p?'The second chart compares low agitation in blue and high agitation in dashed orange. Nonparallel lines indicate an interaction.':'Record all four corners to see an interaction plot grouped by agitation.'
 }
 return `<h3>Signal history</h3><p class="info">Up to 160 recent trials. Blue shows observations${blind()?'':', dashed orange shows the expected response in the first chart'}. ${desc}</p><div class="pair">${first}${second}</div>`
}
function analysis(){
 let a=session,v=knobs,[x,y,z,w,k,f]=v
 let text=`<p>Run ${runNo} · Seed ${seed} · ${a.length} saved observations</p>`
 if(!a.length&&n!==5)text+='<div class="call">Use '+spec.action+' or record manual readings to analyse this run.</div>'
 if(n===5){
 let p=Engine.signal(v,0),points=Engine.spectrum(trace),peak=points.slice(1).sort((a,b)=>b[1]-a[1])[0]
 text+='<h3>Frequency diagnosis</h3>'+table(['Quantity','Value'],[['Scan rate (Hz)',y],['Nyquist limit (Hz)',y/2],['Boxcar delay (s)',short(p.delay,5)],...(blind()?[]:[['Predicted alias (Hz)',short(p.alias)],['Analog gain',short(p.gain,5)],['Phase lag (°)',short(p.phaseLag)],['Filtered amplitude (kPa)',short(z*p.gain)]])])
 if(peak){
 text+=graphSpectrum(points)+`<p>${peak[1]<1e-8?'No resolvable oscillation. A flat record can still hide synchronous pulsation.':'The largest nonzero bin is '+short(peak[0],4)+' Hz with amplitude '+short(peak[1],4)+' kPa.'} This one-sided spectrum uses all ${trace.length} consecutive scans after subtracting their mean. The bin spacing is ${short(y/trace.length,4)} Hz. An off-bin source spreads energy across neighbouring bins. Multiple sources can give the same sampled peak.</p>`
 }
 text+='<p>The trailing average traces the sampled signal. Attenuate unwanted frequencies before sampling. A digital smoother cannot restore lost frequencies.</p>'
 }
 if(n===6){
 let res=Engine.shifts(a),s=res.stats
 text+='<h3>Independent fills</h3>'+table(['Shift','n','Mean (g)','Sample SD (g)','Known SE (g)'],s.map((r,i)=>[i?'B':'A',r.n,short(r.m,4),short(r.s,4),r.n?short(w/Math.sqrt(r.n),4):'—']))
 if(res.diff!==undefined)text+=`<p>Observed B − A = <b>${short(res.diff,4)} g</b>. Standard error ${short(res.se,4)} g. The nominal two-sided 95% interval is ${short(res.low,4)} to ${short(res.high,4)} g. ${res.low<=0&&res.high>=0?'Zero is inside the interval. This does not demonstrate equivalence.':'Zero lies outside this interval under the assumed model.'}</p>`
 if(!blind())text+='<h3>Plan the next test</h3>'+table(['Comparison','SE (g)','Power at n = '+z,'n for 80% power'],[1,2].map(i=>[i===1?'One mean vs target':'Two means, per shift',short(w*Math.sqrt(i/z),4),short(100*Engine.power(y,w,z,i),2)+'%',Engine.size(y,w,i)??'No finite n']))+'<p>Power uses the planned offset and known population σ at a two-sided 5% level. It is a probability over repeated studies. The observed contrast above uses your actual saved sample counts.</p>'
 text+='<div class="call '+(f!==0&&!blind()?'orange':'')+'">These intervals assume independent normal fills with known σ and no drift. A time trend can bias the difference. Inspect each shift in run order. With estimated variances, use an appropriate t procedure.</div>'
 }
 if(n===7){
 let line=Engine.fit(a),quad=Engine.fit(a,2)
 text+='<h3>Train below 6 kW, test from 8 kW</h3>'
 if(!line)text+='<p>Record at least two distinct low loads for a line and three for curvature.</p>'
 else{
 let fits=quad?[line,quad]:[line]
 text+=table(['Model','a (°C)','b (K/kW)','c (K/kW²)','Train RMSE (K)','Check RMSE (K)'],fits.map((p,i)=>[i?'Quadratic':'Line',...['a','b','c','rmse','check'].map(key=>short(p[key],5))]))
 text+=`<p>Both models estimate coefficients from the ${line.count} training rows only. RMSE is the square root of mean squared prediction error in each set. A lower training error alone does not justify a higher order model.</p>`
 if(!quad)text+='<p>A quadratic needs three distinct training loads.</p>'
 let checks=a.filter(r=>r.role==='check')
 if(checks.length)text+=table(['Load (kW)','Observed (°C)','Line (°C)','Line error (K)','Quadratic (°C)','Quadratic error (K)'],checks.map(r=>[r.load,short(r.measured,4),...([line,quad].flatMap(p=>p?[short(p.predict(r.load),4),short(r.measured-p.predict(r.load),4)]:['—','—']))]))
 else text+='<p>Withhold a high-load reading to obtain independent prediction errors.</p>'
 }
 if(!blind())text+=`<p>The model tangent at zero is ${w} °C plus ${y} K/kW times load. This reference is independent of the fitted regression. Positive errors mean the estimate was low.</p>`
 }
 if(n===8){
 let p=Engine.effects(a)
 text+='<h3>Factorial contrasts</h3>'
 if(!p)text+='<p>Record all four corner settings. A centre observation is needed to separate the corner average from the centre response.</p>'
 else{
 text+=table(['Feed A','Agitation B','Batches','Mean yield (%)'],p.means.map((m,i)=>[i%2?1:-1,i<2?-1:1,p.counts[i],short(m,4)]))
 text+=table(['Estimate','Value'],[['Feed effect (pp)',short(p.A,4)],['Agitation effect (pp)',short(p.B,4)],['Interaction effect (pp)',short(p.AB,4)],['Interaction coefficient (pp)',short(p.AB/2,4)],['Corner mean (%)',short(p.grand,4)],['Centre mean (%)',short(p.mid,4)],['Centre sample SD (pp)',short(p.scatter,4)],['Corner minus centre (pp)',short(p.gap,4)]])
 text+='<p>pp means percentage points. Each corner mean gets equal weight. Only the sum of both pure quadratic coefficients can be recovered. The check prediction assigns half the curvature gap to each square term.</p>'
 let checks=a.filter(r=>r.role==='check')
 if(p.mid===null)text+='<p>Record the centre to estimate the curvature gap.</p>'
 else if(checks.length)text+='<h3>Independent confirmation</h3>'+table(['A','B','Observed (%)','Prediction (%)','Error (pp)'],checks.map(r=>[r.A,r.B,short(r.measured,4),short(p.predict(r.A,r.B),4),short(r.measured-p.predict(r.A,r.B),4)]))
 else text+='<p>Try (0, +1) to test the equal-curvature assumption. Keep confirmation rows out of every contrast.</p>'
 }}
 if(a.length)text+='<h3>Recorded observations</h3>'+readings(a)
 return text
}
function graphSpectrum(points){return '<div class="read">'+plot('Single-sided amplitude (kPa)','Frequency (Hz)',points,false)+'</div>'}

function notebook(){return daq.notebook()}
const reportFields=['Investigator and date','Objective and prediction','Apparatus, controls and test matrix','Risk review, holds and deviations','Results, units and uncertainty','Competing explanation and check','Recommendation and next test']
function report(){
 return `<p>${E(L.task)}</p><p role="alert" id="noteError">${noteWarning()}</p><div class="read">${reportFields.map((k,j)=>`<label class="report"><b>${k}</b><textarea data-report="${j}">${E(readBox('report'+j,''))}</textarea></label>`).join('')}<p><span id="reportCount">${logbook.length}</span> observations will be included. Notes save locally as you type.</p>${action('Download report','report',true)}</div>`
}
function exportData(rows,file){
 if(!rows.length){alert('Record a measurement first.');return}
 if(n===7){
 let fits=new Map()
 for(let id of new Set(rows.map(r=>r.run))){let group=rows.filter(r=>r.run===id&&Number.isFinite(r.measured));fits.set(id,[Engine.fit(group),Engine.fit(group,2)])}
 rows=rows.map(r=>{if(r.kind==="change"||!Number.isFinite(r.measured))return r;let [a,b]=fits.get(r.run),{residual,...rest}=r;return {...rest,sensorError:residual,lineError:a?r.measured-a.predict(r.load):'',quadraticError:b?r.measured-b.predict(r.load):''}})
 }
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
