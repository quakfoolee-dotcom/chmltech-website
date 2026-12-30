const spec=rigs[n],edu=MSRStudy[n],storeKey='msr2:'+n+':',readBox=(k,df)=>get(storeKey+k,df),remember=(k,v)=>save(storeKey+k,v)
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
 const common={running:live,selected,measured:r?.measured??null}
 if(n===17)return {...common,minutes:a,donor:blind()?null:r?.donor,actual:blind()?null:r?.theory}
 if(n===18)return {...common,seconds:a,rpm:b,gas:c,saturation:d,actual:blind()?null:r?.actual}
 if(n===19)return {...common,x:a,yin:d,reflux:e,actual:a}
 return {...common,minutes:a,temp:b,initial:c,actual:blind()?null:r?.theory,conversion:r?.conversion??null}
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
 $('hint').textContent=i?'Reference view at default settings. Current readings appear below. Select a tag to inspect its role.':'Drag to rotate · Pinch or scroll to zoom · Select a tag to inspect'
 for(let e of document.querySelectorAll('[data-pane]')){e.classList.toggle('active',+e.dataset.pane===i);e.setAttribute('aria-pressed',+e.dataset.pane===i)}
 if(bench){work.innerHTML='';paintBench();return}
 let title=`<div class="row"><h2>${panes[i]}</h2>${action('Back to 3D lab','back')}</div>${daq.panelStatus(i)}`
 if(i===2)work.innerHTML=title+`<p>Five inspection points on the ${spec.name.toLowerCase()}. Choose a tag to locate it in the 3D model.</p>`+spec.parts.map(([tag,name,d,q],j)=>`<article class="equip"><button data-find="${j}">${tag}</button><div><h3>${name}</h3><p>${d}</p><p class="sub">${q}</p></div></article>`).join('')+`<h3>Instrument and model ranges</h3>`+table(['Setting','Range','Unit'],spec.controls.map(([k,a,b,s,v,u,o])=>[k,o?o.join(' / '):a+' to '+b,u||'1']))
 if(i===3)work.innerHTML=title+`<p>Choose an investigation. The task appears below the bench in Guided mode. Use a fresh seed for independent measurements.</p>`+spec.tasks.map(([h,b,r],j)=>`<article class="equip"><button data-task="${j}">Task ${j+1}</button><div><h3>${h}</h3><p>${b}</p>${details('What you should find',E(r))}</div></article>`).join('')+`<div class="call">${E(L.task)}</div>`
 if(i===4)work.innerHTML=title+daq.analysisPanel()
 if(i===5)work.innerHTML=title+notebook()
 if(i===6)work.innerHTML=title+report()
 if(i===8||i===9){
 let code=(i===8?'PFD':'PID')+'-'+(n+484),src='../assets/'+code+'.svg',prompt=spec.prompt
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
 $('presetNote').textContent=blind()?'Some source settings are hidden. Seeds 301 and 303 retain the same unknown case with different scatter when σ is positive. A change of parity changes the case.':'While running, adjustments take effect at the next reading. Changes to fixed conditions start a separate series. Export the full trace from Notebook.'
}
function preset(retainVisible=false){
 const previous=knobs
 pause();knobs=Object.assign(initial(),spec.presets[scenario])
 if(blind()){
 let odd=seed%2
 if(n===17){knobs[1]=odd?1.2:1.8;knobs[4]=odd?0.02:-0.025}
 if(n===18){knobs[4]=odd?20:45;knobs[5]=odd?0.02:-0.04}
 if(n===19){knobs[2]=odd?0.65:0.85;knobs[5]=odd?0.01:-0.015}
 if(n===20){knobs[3]=odd?2:1;knobs[4]=odd?50:40;knobs[5]=odd?0.002:-0.003;knobs[6]=.005}
 if(retainVisible)previous.forEach((value,i)=>{if(!spec.hidden.includes(i))knobs[i]=value})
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
 if(n!==19&&live&&advance){
 if(knobs[0]>=spec.controls[0][2]){pause();paintBench();return}
 knobs[0]=Math.min(spec.controls[0][2],knobs[0]+(n===20?1:5));$('d0').value=knobs[0];if(document.activeElement!==$('d0n'))$('d0n').value=knobs[0]
 }
 row=decorate(reader(knobs));trace.push(row);daq.acquire(initial);paintBench()
}
function keep(){daq.keep()}
function storeSamples(a){daq.store(a)}
function batch(){
 fresh();trace=Engine.batch(n,knobs,seed,blind()).map(decorate);session=trace.slice();row=n===20?trace[90]:trace.at(-1);finished=true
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
const xkey=['minutes','seconds','x','minutes'][n-17],xlabel=['Time (min)','Exposure (s)','Liquid fraction','Time (min)'][n-17]
function meters(){
 let r=row||{}
 let pairs=({17:[['Receiver · mol/m³',r.measured],['Donor · mol/m³',r.donor],['Time · min',r.minutes]],18:[['O₂ · mg/L',r.measured],['Deficit · mg/L',r.deficit],['Time · s',r.seconds]],19:[['Outlet y',r.measured],['Ideal y*',r.ystar],['Efficiency',r.observed]],20:[['C · mol/L',r.measured],['Conversion · %',r.conversion],['Time · min',r.minutes]]})[n]
 return pairs.map(([k,x])=>`<div>${k}<strong>${short(x,5)}</strong></div>`).join('')
}
function included(r){
 if(n===17)return r.deficit>Math.max(1e-6,3*r.noise)
 if(n===18){let d=r.deficit/(r.saturation-1);return d>=.1&&d<=.9}
 return true
}
function issue(r){
 if(n===17)return r.measured<0?'Negative indication. Check zero.':!included(r)?'Near or beyond equilibrium. Excluded from log fit.':''
 if(n===18)return r.deficit<=0?'Nonpositive deficit. Log unavailable.':!included(r)?'Outside central recovery window.':''
 if(n===19)return r.measured<0||r.measured>1?'Outside mole fraction range.':r.observed===''?'Vanishing drive. Local ratio withheld.':Math.abs(r.drive)<3*r.noise?'Driving difference smaller than three σ.':r.observed< -1e-10||r.observed>1+1e-10?'Outside model efficiency range.':''
 return r.measured<=0||r.measured>r.initial?'Outside ideal concentration range. Retained in fit.':''
}
function decision(){
 if(!row)return '<p class="info">Step to observe the new setting.</p>'
 let r=row,txt=({17:blind()?'Use the receiver trace to estimate the decay rate. Check for zero error at the start.':'Compare the concentration sum with 10 mol/m³. The most useful samples precede the plateau.',18:'Compare the approach to saturation with the probe response. The gas-flow correlation is synthetic.',19:'The operating line gives '+short(r.yop,5)+' at this x. It is independent of the measured tray test.',20:(finished?'Showing the final point on the first training trace. ':'')+(blind()?'Use the withheld curve to select a law.':'k = '+short(r.k,7)+(r.order===1?' min⁻¹':' L/(mol min)')+'. Compare both fits on the same concentration scale.')})[n]
 return (issue(r)?'<div class="call orange">'+issue(r)+'</div>':'')+'<p class="info">'+txt+'</p>'
}
function readings(a){
 let cols=({17:[['minutes','Time (min)'],['measured','Receiver (mol/m³)'],['donor','Donor (mol/m³)'],['deficit','To equilibrium (mol/m³)']],18:[['seconds','Time (s)'],['measured','Probe (mg/L)'],['actual','Water (mg/L)'],['deficit','Deficit (mg/L)']],19:[['x','Liquid x'],['yin','Inlet'],['measured','Outlet'],['ystar','Ideal'],['observed','Local E'],['yop','Line']],20:[['series','Trace'],['temp','T (K)'],['initial','Start (mol/L)'],['minutes','Time (min)'],['measured','C (mol/L)'],['conversion','Conversion (%)']]})[n]
 return table(['Run','Trial',...cols.map(c=>c[1]),'Quality flag'],a.map(r=>[r.run,r.trial,...cols.map(([k])=>k==='series'?r[k]:short(r[k],6)),issue(r)||'—']))
}
function coords(a){
 return a.filter(included).map(r=>n===17?[r.minutes,Math.log(r.deficit/5)]:n===18?[r.seconds,Math.log(r.deficit/(r.saturation-1))]:[r.drive,r.measured-r.yin])
}
function staircase(r){
 const {steps,pinch,reached}=Engine.stages(r.alpha,r.reflux),X=x=>46+310*x,Y=y=>335-310*y
 let grid='',stairs='M'+X(.95)+' '+Y(.95),curve=''
 for(let j=0;j<=5;j++){let x=j/5;grid+=`<path d="M${X(x)} 25V335M46 ${Y(x)}H356" stroke="#d3deea"/><text x="${X(x)}" y="355">${x}</text><text x="24" y="${Y(x)+4}">${x}</text>`}
 for(let j=0;j<=100;j++){let x=j/100;curve+=(j?'L':'M')+X(x)+' '+Y(r.alpha*x/(1+(r.alpha-1)*x))}
 for(let p of steps)stairs+='H'+X(p.x)+'V'+Y(p.op)
 return `<figure class="study"><button class="zoom" onclick="enlarge(this)" aria-label="Enlarge ideal contact staircase"><svg role="img" aria-label="Rectifying contacts from liquid fraction 0.95 toward 0.5" width="100%" viewBox="0 0 396 390" text-anchor="middle" fill="#17334a" font-size="13">${grid}<g fill="none" stroke-width="2.3"><path d="M46 335L356 25" stroke="#8d9caa" stroke-dasharray="4 4"/><path d="${curve}" stroke="#2146bf"/><path d="M46 ${Y(.95/(1+r.reflux))}L${X(.95)} ${Y(.95)}" stroke="#bb471b"/><path d="${stairs}" stroke="#007466"/><path d="M201 25V335" stroke="#45576a" stroke-width="1.5" stroke-dasharray="5 3"/></g><text x="201" y="379">Liquid mole fraction x</text><text x="46" y="16">y</text></svg></button><figcaption>Blue is equilibrium, orange is the rectifying line and green shows ideal steps. The vertical guide marks x = 0.50. ${reached?steps.length+' steps reach the target.':pinch!==null?'Pinch at x ≈ '+short(pinch,5)+'. The target is unreachable in finite steps.':'The 200-step display limit was reached.'}</figcaption></figure>`
}
function charts(){
 if(!trace.length)return '<p>Step to create a chart.</p>'
 let a=trace.filter(r=>n!==20||['manual','train'].includes(r.series)).slice(-364).sort((p,q)=>p[xkey]-q[xkey])
 let comp=n===19||!blind(),ref=n===19?'ystar':n===18?'actual':'theory'
 let first=plot(['Receiver (mol/m³)','Dissolved oxygen (mg/L)','Outgoing vapour fraction','Concentration (mol/L)'][n-17],xlabel,a.map(r=>[r[xkey],r.measured,r[ref]]),comp)
 let second=n===20?plot('Conversion (%)',xlabel,a.map(r=>[r.minutes,r.conversion]),false):plot(['ln(normalized deficit)','ln(normalized deficit)','Vapour change'][n-17],n===19?'Equilibrium − inlet':xlabel,coords(a),false)
 return '<h3>Current trace · '+a.length+' trials</h3><p class="info">Blue shows observations and derived values. '+(comp?'Orange shows '+(['the ideal receiver.','the actual water concentration.','equilibrium vapour.','the ideal concentration.'][n-17]):'')+(n===20&&finished?' This panel uses the first training curve. The complete data are in Notebook.':'')+'</p><div class="pair">'+first+second+'</div>'
}
function kineticAnalysis(a){
 const by=id=>a.filter(x=>x.series===id),first=a[0].series==='manual'?a:by('train'),test=by('test'),groups=[first,by('temp2'),by('temp3')].filter(g=>g.length)
 if(!first.some(r=>r.minutes>0))return '<p>Include a positive elapsed time to estimate a coefficient.</p>'
 let out='<h3>Which law predicts a new batch?</h3><p>Fit each training trace separately by minimizing the sum of squared concentration errors. Both models use the supplied starting value. Coefficients are constrained to 0–1 in the stated units. The test batch never enters a fit.</p>'
 let scores=[],rows=[],figs=[]
 for(let j of [1,2]){
 let ks=groups.map(g=>Engine.kinetics(g,j)),f=ks.every(k=>k>0&&k<1)&&groups.length===3?Engine.fit(groups.map((g,i)=>[1/g[0].temp,Math.log(ks[i]/.03)])):null
 for(let [i,g] of groups.entries())rows.push([j,g[0].temp,short(ks[i],8),short(Engine.rmse(g,j,ks[i]),7)])
 let err=test.length?Engine.rmse(test,j,ks[0]):null
 scores.push([j,j===1?'min⁻¹':'L/(mol min)',f?short(-f.m*8.314/1000,5):'—',short(err,7)])
 let g=test.length?test:first
 figs.push(plot('Order '+j+' · '+(test.length?'withheld':'training')+' C (mol/L)','Elapsed (min)',g.slice().sort((x,y)=>x.minutes-y.minutes).map(r=>[r.minutes,r.measured,Engine.predict(r.minutes,r.initial,ks[0],j)])))
 }
 out+=table(['Order','T (K)','Fitted k','Training RMSE (mol/L)'],rows)+table(['Order','Units of k','Fitted E (kJ/mol)','Test RMSE (mol/L)'],scores)
 out+='<p>Activation energy comes from the slope of the natural log of the rate coefficient ratio versus reciprocal temperature. Divide each coefficient by its 300 K reference value in the same units. A fit at either bound or missing temperatures prevents this estimate. A wrong order can give a plausible slope.</p>'
 if(test.length){
 let [a1,a2]=scores.map(x=>Number(x[3]))
 out+='<div class="call">At '+first[0].temp+' K, training starts at '+first[0].initial+' mol/L and testing at '+test[0].initial+' mol/L. '+(a1===a2?'Errors tie at the displayed precision.':'Order '+(a1<a2?1:2)+' has the smaller withheld error.')+' Repeat with a new seed and examine systematic errors before choosing a law.</div>'
 }else out+='<p>Use Fit and test rate laws to get all three temperatures and the withheld batch.</p>'
 return out+'<p class="info">Blue shows readings. Orange shows predictions from the first temperature fit.</p><div class="pair">'+figs.join('')+'</div>'
}
function analysis(){
 let a=session,text=`<p>Run ${runNo} · Seed ${seed} · ${a.length} saved observations</p>`
 if(!a.length)return text+'<div class="call">Use '+spec.action+' or record readings. Only saved observations enter this analysis.</div>'
 if(n===20)text+=kineticAnalysis(a)
 else{
 let p=coords(a),f=Engine.fit(p),r=a[0]
 text+='<h3>'+['Diffusivity from the receiver','Transfer rate from the central response','Efficiency from the vapour change'][n-17]+'</h3><p>'+p.length+' included, '+(a.length-p.length)+' excluded. '+['Fit the log of the normalized receiver deficit above the larger of 0.000001 mol/m³ and three noise standard deviations. Late exclusions can bias the result.','Fit the normalized log deficit from 10% through 90% indicated recovery. Probe lag can make the apparent transfer rate too low.','Use the signed vapour change versus the equilibrium driving difference. The intercept estimates a constant outlet bias. All readings enter this diagnostic fit, including suspect fractions.'][n-17]+'</p>'
 if(!f)text+='<div class="call">Record at least two distinct eligible points. Check the sampling interval and the quality flags.</div>'
 else{
 let value=n===17?-f.m*r.thickness/(.12*r.area):n===18?-f.m:f.m
 text+=table(['Linear fit','Estimate'],[['Slope'+(n===17?' (min⁻¹)':n===18?' (s⁻¹)':''),short(f.m,7)],['Intercept',short(f.b,7)],['Slope standard error',short(f.se,7)],[['D (nm²/ns)','Apparent kLa (s⁻¹)','Tray efficiency'][n-17],short(value,7)]])
 text+='<p>Standard error needs three or more readings and assumes independent, equal-variance residuals after transformation. Check this assumption before using it.</p>'
 if(value<=0||n===19&&value>1+1e-9)text+='<p>Fit outside the physical model range. Check offset, noise and signal span.</p>'
 }
 if(n===19)text+='<h3>Rectifying section · independent ideal construction</h3><p>Start on the diagonal at 0.95. Step horizontally to equilibrium, then vertically to the operating line. Count the first contact that reaches or crosses 0.50. No reboiler or condenser is counted.</p>'+staircase(r)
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
 $('seed').onchange=()=>{if(!$('seed').validity.valid||!$('seed').value){$('seed').value=seed;return}pause();seed=+$('seed').value;if(blind())preset(true);else{fresh();eventLine('New seed. Step to acquire a sample.')}setPanel(0)}
 $('equipment').onchange=()=>inspectBench(+$('equipment').value)
 $('run').onclick=()=>{if(live){pause();paintBench();return}if(n!==19&&knobs[0]>=spec.controls[0][2]){knobs[0]=0;controls();fresh()}else if(finished)fresh();if(liveTrace.atLimit())return;live=true;$('run').textContent='Pause';daq.begin()}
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
