const sections=['3D plant','Process description','Drawings','Streams','Equipment & lines','Operations','Analysis','Economics','Resources'],
 page=$('page'),side=$('side'),workspace=$('workspace'),table=(headers,rows)=>`<div class="scroll"><table><thead><tr>${headers.map(t=>'<th>'+t+'</th>').join('')}</tr></thead><tbody>${rows.join('')}</tbody></table></div>`,
 tr=(data,active=false)=>'<tr class="'+(active?'chosen':'')+'">'+data.map(t=>'<td>'+t+'</td>').join('')+'</tr>',
 eid=i=>'E'+String(i).padStart(2,'0'),download=(filename,content,type='text/csv')=>{let a=document.createElement('a');a.download=filename;a.href=URL.createObjectURL(new Blob([content],{type}));document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),5000)},
 csv=(name,arr,asText=false,prefix='')=>{let csvText='\ufeff'+arr.map(row=>row.map(x=>'"'+String(x??'').replaceAll('"','""')+'"').join(',')).join('\r\n')
 if(!asText)return download(name,csvText)
 let target=$(prefix+'csvText');target.hidden=false;target.value=csvText.slice(1);target.focus();target.select()
 $(prefix+'copyStatus').textContent='CSV selected. Use Copy to keep the rows.'
 if(navigator.clipboard?.writeText)navigator.clipboard.writeText(target.value).then(()=>{if(target.isConnected)$(prefix+'copyStatus').textContent='CSV copied.'}).catch(()=>{})
}
let section=0,lab=null,setting=0,axis=0,sweep=false,trials=new Map(),prices=[45,18,85],records=[],sideMode='',sheet='BFD',drawingData,drawingURL,pct=100,timer,minute=0,focusStream='',filters='',gridRun=false
try{records=JSON.parse(localStorage.getItem('kp01-notebook-v1'))||[]}catch{}
function label(x){return lab.choices?.[x]||num(x)+(lab.u?' '+lab.u:'')}
function formatDecision(m){return m.v11.works?'Conditional':'Blocked'}
function tabs(){
 $('nav').innerHTML=sections.map((name,i)=>`<button data-act="tab:${i}" aria-current="${i===section}">${name}</button>`).join('')
 let active=$('nav').querySelector('[aria-current=true]');if(active.offsetLeft<$('nav').scrollLeft||active.offsetLeft+active.clientWidth>$('nav').scrollLeft+$('nav').clientWidth)$('nav').scrollLeft=active.offsetLeft-15
}
// Keep the comparison in place during a drawing or equipment visit.
let savedTable=null
const tableKey=()=>JSON.stringify([selectedMode,lab?.i,setting,matrixTab,matrixZone,matrixQuery,fullQuery,streamChoice,panelOpen,prices])
function openTab(i){
 const streams=$('streamPage'),target=Number(i)
 if(section===3)savedTable={mill,key:tableKey()}
 stopTime();section=target;tabs();page.hidden=!section||section===3;workspace.hidden=!!section;side.hidden=!!section||!sideMode
 if(section===3){
  page.replaceChildren();streams.hidden=false;streams.inert=false
  if(savedTable?.mill!==mill||savedTable.key!==tableKey())report()
  savedTable=null
  return
 }
 if(section!==0&&section!==2){savedTable=null;streams.hidden=true;$('streamReport').replaceChildren()}
 streams.inert=true
 if(!section){page.innerHTML='';resizeView();vis();return}
 page.innerHTML='<div id="report"></div>';page.scrollTop=0;report()
}
function ticker(){
 const m=mill,r=mode()
 $('ticker').innerHTML=`<b>${lab?eid(lab.i)+' · '+label(setting):'Mill reference'}</b><span>${r.name}</span><span>Target <b>${fmt(m.cap,0)} ADt/y</b></span><span>LP gap <b>${fmt(r.gap)} t/h</b></span><span>Gross <b>${fmt(r.power)} MW</b></span>${btn('tab:6',formatDecision(m),'warn')}`
}
function setPanel(type,body){
 stopTime();sideMode=type;side.hidden=!type;side.innerHTML=body;side.scrollTop=0
}
function closeSide(){setPanel('','');stopTime();vis();if(lab)history.replaceState(null,'','#experiment-'+lab.i+'-view');else history.replaceState(null,'','#mill')}
function fullReset(){
 lab=null;sideMode='';mill=compute({});selectedMode=0;flow=false;pipes=true;showTags=true;closeSide();openTab(0);place('mill','203');ticker();history.replaceState(null,'','#mill')
}
function enterLab(i,fresh=true){
 stopTime()
 if(!lab||fresh){panelOpen=false;streamChoice='';pickedRow='';lab=lessons[i-1];axis=0;sweep=false;gridRun=false;trials=new Map();setting=lab.ref;flow=true;showTags=true;pipes=true}
 const l=lab
 history.replaceState(null,'','#experiment-'+l.i)
 setPanel('lab',`<div class="row top"><select id="course" aria-label="Experiment">${lessons.map(t=>opt(t.i,eid(t.i)+' · '+t.title,l===t)).join('')}</select>${btn('close','×','dismiss')}</div>
 <div class="key">Experiment ${l.i} of 20 · ${processSet(l).name}</div>
 <h2>${l.q}</h2>
 <div class="row actions">${btn('locate','Locate '+tag(l.id))}${btn('trace','Trace '+l.line)}${btn('focusTable','Streams')}</div>
 <ol><li>Start at <b>${label(l.ref)}</b>. Locate ${tag(l.id)} and read the two reference values.</li><li>Select <b>Try ${label(l.test)}</b>. ${l.watch}</li><li>Switch the plotted result. Compare the markers, then check your reasoning.</li></ol>
 <div class="trial"><div class="spread"><b>${l.input}</b><output id="val"></output></div>
 ${l.choices?`<select id="driver" aria-label="${l.input}" style="width:100%;margin:9px 0">${l.choices.map((c,i)=>opt(i,c)).join('')}</select>`:`<input id="driver" type="range" aria-label="${l.input}" min="${l.min}" max="${l.max}" step="${l.step}">`}
 <div class="row actions">${btn('try','Try '+label(l.test),'primary') }${btn('reset','Reset')}</div></div>
 <div id="metrics" class="metrics" aria-live="polite"></div>
 <div id="rates"></div><div class="plot"><select id="axis" aria-label="Result to plot">${opt(0,l.a+' ('+l.au+')',axis===0)}${opt(1,l.b+' ('+l.bu+')',axis===1)}</select>
 <div id="chart"></div><div class="spread"><span id="count" class="sub"></span>${btn('sweep',sweep?'Tested only':'All settings')}</div></div>
 <div id="event"></div><div id="feedback"></div>
 <details><summary>Explain the result</summary><p>${l.why}</p></details>
 <details><summary>Check your reasoning</summary><p>${l.ask}</p><details><summary>Show answer</summary><p>${l.ans}</p></details></details>
 <details><summary>Compare trials</summary><div id="comparison"></div></details>
 <div class="row">${btn('save','Record case') }${btn('export','Export CSV')}${btn('copyCSV','Copy CSV')}<span id="saved"  role="status" class="sub"></span></div>
 <p id="copyStatus" class="sub" role="status"></p><textarea readonly aria-label="Trial CSV" hidden id="csvText" rows="4" style="width:100%"></textarea><details><summary>Notebook</summary><div id="records"></div>${btn('clear','Clear this experiment')}</details>
 <div class="row actions">${l.i>1?btn('previous','Previous'):''}${btn('finish','Return to reference')}</div>
 ${btn('next',l.i<20?'Next · '+lessons[l.i].title:'Explore the analysis','next')}`)
 side.querySelector('.dismiss').setAttribute('aria-label','Close experiments')
 openTab(0);place('experiment',l.id);applySetting(setting);notebook();$('tools').scrollLeft=0
}
function modelMode(){return lab.i===14?[1,6,5][setting]:lab.i===16?5:lab.i>=13?1:0}
function applySetting(x){
 stopTime();$('csvText').hidden=true;$('copyStatus').textContent='';minute=0;setting=x;let l=lab
 mill=compute(l.settings(x));selectedMode=modelMode()
 $('driver').value=x;$('val').textContent=label(x)
 let rr=l.results(mill,x,prices);trials.set(x,rr)
 let ref=l.i===20?l.results(compute(l.settings(l.ref)),l.ref,prices):archive.trials[l.i-1].find(t=>t[0]===l.ref).slice(1,3)
 if(!trials.has(l.ref))trials.set(l.ref,ref)
 $('metrics').innerHTML=[l.a,l.b].map((n,i)=>`<div>${n}<strong>${fmt(rr[i],l.i===19&&!i?0:2)}</strong><small>${i?l.bu:l.au} · ref ${fmt(ref[i],l.i===19&&!i?0:2)}</small></div>`).join('')
 let openRates=[...$('rates').querySelectorAll('details')].map(el=>el.open)
 $('rates').innerHTML=flowDescription()
 $('rates').querySelectorAll('details').forEach((el,i)=>el.open=!!openRates[i])
 let feedback=`<p class="sub">The layout stays fixed. Gold markers show direction and relative rate changes on each line. Compare the numbers for actual mass flow.</p>`
 if(l.i===3)feedback+=`<p>Cooking severity · H-factor ${fmt(mill.hfactor,1)}</p>`
 if(l.i===7)feedback+=`<p>O₂ feed ${fmt(mill.S.S313.total)} t/h · Offgas O₂ ${fmt(mill.S.S314.m.o2)} t/h</p>`
 if(l.i>=13)feedback+=`<div class="tip">${mode().name} · LP gap ${fmt(mode().gap)} t/h · Gross ${fmt(mode().power)} MW<br>Tank drift over the year ${fmt(mill.v10.calendar.end)} m³</div>`
 if(l.i>=19)feedback+=`<p><b>${formatDecision(mill)}</b> · ${mill.v11.reasons.join(' · ')||'All modeled constraints pass. Engineering approval remains open.'}</p>`
 if(l.i===20)feedback+=btn('grid','Run grid search')+' '+btn('tab:7','Economics')+'<div id="gridResult"></div>'
 $('feedback').innerHTML=feedback
 if(l.i===16)eventView()
 if(l.i===20&&gridRun)grid();else plot();ticker();vis();if(l.i===16)drawStock(0)
}
function grid(){
 if(!gridRun)sweep=true;gridRun=true;let a=archive.trials[19],good=a.filter(t=>t[3]),top=good.at(-1),above=a[a.indexOf(top)+1]
 $('gridResult').innerHTML=`<div class="tip"><b>${good.length} of ${a.length} conditional</b><p>Highest conditional grid point · ${fmt(top[0],0)} ADt/y. Area margin ${fmt(top[1])} m². At ${fmt(above[0],0)} ADt/y the margin is ${fmt(above[1])} m².</p>${btn('value:'+top[0],'Load highest fit')}</div>`
 plot()
}
function plot(){
 let l=lab,points=[...trials].sort((a,b)=>a[0]-b[0]),rows=sweep?archive.trials[l.i-1].map(t=>[t[0],l.i===20&&axis?(base.S.S100.total*t[0]/base.cap*prices[0]+t[5]*prices[1]+Math.max(0,-t[6])*prices[2])/(t[0]/base.hours):t[axis+1],t[3]]):points.map(([x,v])=>[x,v[axis],archive.trials[l.i-1].find(t=>t[0]===x)?.[3]])
 let y=rows.map(t=>t[1]),lo=Math.min(...y),hi=Math.max(...y),pad=(hi-lo)*.12||Math.max(.1,Math.abs(lo)*.03)
 lo-=pad;hi+=pad
 const X=x=>82+247*(x-l.min)/(l.max-l.min),Y=v=>130-106*(v-lo)/(hi-lo),curr=trials.get(setting)[axis],name=axis?l.b:l.a,unit=axis?l.bu:l.au
 let h=`<svg viewBox="0 0 360 172" role="img" aria-label="${name} at ${label(setting)} · ${fmt(curr)} ${unit}"><title>${name} (${unit}) against ${l.input}</title>`
 for(let i=0;i<4;i++){let v=lo+(hi-lo)*i/3;h+=`<line x1="77" x2="339" y1="${Y(v)}" y2="${Y(v)}" stroke="#ccdadd"/><text x="72" y="${Y(v)+4}" text-anchor="end">${fmt(v,Math.abs(hi-lo)>300?0:2)}</text>`}
 if(lo<0&&hi>0)h+=`<path d="M77 ${Y(0)}H339" stroke="#b05e13" stroke-dasharray="4 3"/>`
 if(l.choices)l.choices.forEach((name,i)=>h+=`<text x="${X(i)}" y="152" text-anchor="middle">${name.replace('Restart 50%','50%')}</text>`)
 else h+=`<text x="77" y="151">${num(l.min)}</text><text x="339" y="151" text-anchor="end">${num(l.max)}</text>`
 h+=`<text x="190" y="169" text-anchor="middle">${l.input}${l.u?' ('+l.u+')':''}</text>`
 if(!l.choices&&sweep)h+=`<polyline fill="none" stroke="#00786d" stroke-width="2.25" points="${rows.map(([x,v])=>X(x)+','+Y(v)).join(' ')}"/>`
 for(let [x,v,ok] of rows){h+=`<circle cx="${X(x)}" cy="${Y(v)}" r="${x===setting?5.5:x===l.ref?5:3.2}" stroke="${x===l.ref?'#09334c':'white'}" stroke-width="${x===l.ref?2:1}" fill="${x===setting?'#d95e00':l.i>=19&&!ok?'#9babad':'#008073'}"><title>${label(x)} · ${fmt(v)} ${unit}</title></circle>`}
 $('chart').innerHTML=h+`</svg><p class="sub">Orange · current · ${fmt(curr)} ${unit} &nbsp; Navy ring · reference${l.i>=19?' · Grey · blocked':''}</p>`
 document.querySelector('[data-act=sweep]').textContent=sweep?'Tested only':'All settings'
 $('count').textContent=sweep?rows.length+' modeled settings':points.length===1?'Reference only':points.length+' settings tested'
 $('comparison').innerHTML=table([l.input,l.a+' ('+l.au+')',l.b+' ('+l.bu+')'],points.map(([x,v])=>tr([btn('value:'+x,label(x)),...v.map(n=>fmt(n))],x===setting)))
}
function stopTime(){clearInterval(timer);timer=null;if($('play'))$('play').textContent='Play break'}
function eventView(){
 stopTime();let end=setting+30
 $('event').innerHTML=`<h3>TK-407 · First break</h3><div id="stock"></div><input type="range" aria-label="Break clock in minutes" id="clock" min="0" max="${end}" step=".1" value="0"><div class="row">${btn('play','Play break') }${btn('restart','Restart point') }${btn('balance','Rate balance')}</div><p class="sub">The replay changes the S700 flow and inventory. The state tables retain the Stopped snapshot. The machine ramps linearly for 30 minutes. The chart shows net volume added above the initial 80% fill.</p>`
 drawStock(0)
}
function drawStock(t){
 minute=t;let d=setting,r=mill.S.S700.q/60,capV=mill.sizes[407].need*mill.sizes[407].n,maximum=d+30*.94,f=u=>r*(u-Math.max(0,u-d)**2/(60*.94)),peak=f(maximum),X=u=>15+320*u/(d+30),Y=v=>98-89*v/peak
 $('clock').value=t
 $('stock').innerHTML=`<svg viewBox="0 0 350 110" role="img" aria-label="Tank volume added versus time"><path d="M${X(d)} 5V99 M${X(maximum)} 5V99" stroke="#b78436" stroke-dasharray="4 4"/><polyline stroke="#008073" stroke-width="2.5" fill="none" points="${Array.from({length:121},(_,i)=>{let u=i*(d+30)/120;return X(u)+','+Y(f(u))}).join(' ')}"/><circle cx="${X(t)}" cy="${Y(f(t))}" r="5" fill="#cf5700"/></svg><b>${fmt(t,1)} min · +${fmt(f(t))} m³</b> · ${t<d?'Stopped':t===d?'Restart':t<maximum?'Filling':Math.abs(t-maximum)<.01?'Balanced':'Draining'}`
 const frac=Math.max(0,(t-d)/(30*.94)),flowRate=mill.S.S700.total*frac
 if($('qS700'))$('qS700').textContent=fmt(flowRate)
 if((scope==='trace'&&stream!=='S700')||scope==='unit')return
 if(flow&&routeMesh.S700.visible&&curves.some(c=>c.id==='S700')!==(flowRate>1e-6))vis()
 $('note').textContent='Break replay · S700 '+fmt(flowRate)+' t/h · +'+fmt(f(t))+' m³'
}
function notebook(){
 $('csvText').hidden=true;$('copyStatus').textContent='' 
 let a=records.filter(r=>r.i===lab.i);side.querySelector('[data-act=export]').textContent=a.length?'Export saved CSV':'Export trials CSV';$('saved').textContent=a.length+' saved';$('records').innerHTML=a.length?table(['Input',lab.a,lab.b],a.map(r=>tr([label(r.x),...r.v.map(v=>fmt(v))]))):'<p>Use Record case to save a trial in this browser.</p>'
}
function storeRecord(clear=false){
 if(clear)records=records.filter(r=>r.i!==lab.i)
 else records.push({i:lab.i,label:label(setting),x:setting,v:trials.get(setting),decision:formatDecision(mill),basis:mill.v10.modes[modelMode()].name,prices:[...prices]})
 notebook();try{localStorage.setItem('kp01-notebook-v1',JSON.stringify(records))}catch{$('saved').textContent='Saved in this tab only'}
}
function exportCases(asText=false){
 let rows=records.filter(r=>r.i===lab.i)
 if(!rows.length)rows=[...trials].map(([x,v])=>({label:label(x),v,basis:mill.v10.modes[lab.i===14?[1,6,5][x]:modelMode()].name,prices,decision:archive.trials[lab.i-1].find(t=>t[0]===x)[3]?'Conditional':'Blocked'}))
 csv('KP01-'+eid(lab.i)+'.csv',[['Experiment',lab.input,lab.a+' '+lab.au,lab.b+' '+lab.bu,'State','Annual screen','Wet logs $/t','LP $/t','Power $/MWh'],...rows.map(r=>[eid(lab.i),r.label,...r.v,r.basis,r.decision,...r.prices])],asText)
}
