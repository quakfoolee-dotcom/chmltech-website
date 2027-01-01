const descriptions=[
['104','Logs pass through debarking, chipping and screening. Oversize chips return to the chipper. Bark and fines fuel BL-1001. Compare wet log mass with dry accepted chips before attributing a yield change to cooking.'],
['203','Steam heats the chips before white liquor penetrates them. DG-203 removes lignin under pressure. Trace cooked stock to TK-204 and extraction liquor to TK-501. Residence time, temperature and alkali jointly set cooking severity.'],
['302','Knotters and screens remove coarse rejects. W-302 recovers dissolved wood and spent cooking chemicals. Oxygen treatment removes more lignin before bleaching. Follow returning wash filtrate to see why more washing increases the recovery load.'],
['405','The first chlorine dioxide stage, reinforced alkaline extraction and final chlorine dioxide stage brighten the pulp. Washers separate the stages. TK-407 splits bleached stock between paper and market pulp, buffering short paper-line interruptions.'],
['502','EV-502 concentrates weak liquor in six effects. BL-504 burns organic solids to raise steam and converts inorganic chemicals into smelt. Dissolution produces green liquor. Trace steam to TG-1002 and smelt to TK-505.'],
['607','Clarified green liquor reacts with slaked lime. Filtration separates regenerated white liquor and lime mud. LK-607 converts calcium carbonate back to lime. Trace the return to impregnation and oxygen treatment.'],
['704','Refiners develop the fibres. The blend and machine chests feed the approach system. The fan pump circulates diluted stock through pressure screens. White-water recovery reduces the fresh water load.'],
['804','The headbox feeds a twin-wire former. Presses remove water mechanically before steam cylinders dry the sheet. A coater, after-dryers, calender and winder finish the paper. Faster running raises the instantaneous drying load.'],
['902','The market branch presses and dries bleached stock separately. The cutter and baler deliver market pulp. In the reference split, this line takes 60% of the dry fibre and keeps running during a paper break.'],
['1002','The recovery and biomass boilers supply the turbine. Steam extractions serve process heaters and dryers. Primary clarification, biological treatment and final clarification handle effluent. Condenser makeup and boiler feedwater sit outside the fresh process water figure.']]
const reportState=()=>`<div class="row"><select id="state" aria-label="Operating state">${mill.v10.modes.map((r,i)=>opt(i,r.name,i===selectedMode)).join('')}</select>${btn('finish','Reset mill')} ${lab?btn('resume','Resume '+eid(lab.i)):''}</div>`
const linked=(id,caption)=>E[id]?btn('unit:'+id,caption||tag(id)):tag(id)
const openStream=id=>geom.streamValue(mill,mill.S[id],selectedMode)
function inspect(id){
 const e=E[id],size=mill.sizes[id],s=stream&&openStream(stream),g=geom.graph7[stream]
 let connections=values(mill.S).filter(x=>x.a===id||x.b===id)
 setPanel('inspect',`<div class="row top"><b>${s?s.id:e.tag}</b>${lab?btn('resume','Resume '+eid(lab.i)):''}${btn('close','Close')}</div>
 <div class="key">${A[e.a]} · ${mode().name}</div><h2>${s?s.name:e.name}</h2>
 ${s?`<p>${tag(s.a)} to ${tag(s.b)} · ${s.phase}</p><p class="tip"><b>${fmt(s.total)} t/h</b> · ${fmt(s.T,1)} °C · ${fmt(s.P)} bar(a)</p>
 <div class="row">${linked(s.a)} ${linked(s.b)} ${btn('drawing:'+g.sheet+':'+s.id,'Line P&ID')}</div>
 <h3>Composition</h3>${table(['Component','t/h'],entries(s.m).filter(t=>Math.abs(t[1])>1e-8).map(([k,v])=>tr([geom.chem[k]?.[0]||k,fmt(v,4)])))}
 <p>${g.nodes.join(' · ')}</p><p>${g.note||''}</p>${g.loops.map(t=>`<p><b>${t.Transmitter} · ${t.DCS}</b><br>${t.Function}</p>`).join('')}`:
 `<p>${e.desc}</p><div class="row actions">${scope==='unit'?btn('whole','Entire mill'):btn('solo:'+id,'Isolate') }${btn('area:'+e.a,'Area') }${btn('drawing:'+archive.pid[id],'P&ID')}</div><h3>Trial sizing</h3><p>${size.basis}</p><b>${size.n} × ${fmt(size.need)} ${size.unit}</b><p class="sub">Calculated per duty position. Fixed 3D geometry represents the reference layout.</p><p>${size.moc||'Material selection open'}</p>`}
 <h3>${e.tag} · Connections</h3>${table(['Stream','Service','t/h'],connections.map(z=>tr([btn('line:'+z.id,z.id),z.name,fmt(mass(z.id))],z.id===stream)))}
 <p class="sub">Gold markers show direction along the selected connection. Boundary lines end at a short tie-in.</p>`)
 vis()
}
function pick(id,isolate=false){
 let s=mill.S[id],eq=s?(E[s.a]?s.a:s.b):id
 if(!E[eq])return
 if(section)openTab(0)
 const stay=lab&&['experiment','trace','unit'].includes(scope)&&processSet(lab).equipment.has(eq)
 place(s?'trace':isolate?'unit':stay?'experiment':'area',eq,s?id:'')
 inspect(eq)
}
function dataRows(){return values(mill.S).map(s=>openStream(s.id)).map(s=>[s.id,s.name,tag(s.a),tag(s.b),s.phase,s.total,s.T,s.P,s.q,s.solid,s.props.H])}
const columns=['Stream','Name','From','To','Phase','t/h','°C','bar(a)','m³/h','Solids %','MW enthalpy']
function listItems(){
 const line=section===3,query=$('filter').value.toLowerCase(),rows=line?dataRows():values(E).map(e=>[e.tag,e.name,A[e.a],mill.sizes[e.id].n,mill.sizes[e.id].need,mill.sizes[e.id].unit,e.id])
 const keep=rows.filter(r=>r.join(' ').toLowerCase().includes(query))
 $('list').innerHTML=keep.length?table(line?columns:['Tag','Equipment','Area','Duty units','Per unit','Unit','Drawing'],keep.map(row=>tr(line?[btn('readStream:'+row[0],row[0]),...row.slice(1,5),...row.slice(5).map(v=>fmt(v,3))]:[btn('unit:'+row[6],row[0]),...row.slice(1,4),fmt(row[4]),row[5],btn('drawing:'+archive.pid[row[6]],'P&ID')]))):'<p>No match. Try a tag or part of a service name.</p>'
 if(line){
  $('list').querySelectorAll('tbody tr').forEach((el,i)=>el.dataset.stream=keep[i][0])
  setChoices(keep.map(row=>row[0]))
 }
}
function decision(m){return `<div class="tip"><b>${formatDecision(m)} · ${fmt(m.cap,0)} ADt/y target</b><p>${m.v11.works?'No blocking checks in this trial. The result is conditional on model assumptions.':m.v11.reasons.length+' checks block this case. Check each operating state before increasing the rate.'}</p></div>`}
function report(){
 let m=mill,r=mode(),a=m.v10.modes,box=$('report'),body=''
 let head=`<div class="key">KP-01 · ${lab?eid(lab.i)+' · '+label(setting):'Reference case'}</div><h2>${sections[section]}</h2>`
 if(section===1)body=`<p>Follow eucalyptus from the log deck to two products. Then trace the liquor, steam and water loops that keep the fibreline moving. Select an area to see its equipment at the original layout scale.</p><p><b>Reference target</b> · 2,000,000 ADt/y over 350 days. One air-dry tonne is 900 kg of dry pulp. The paper machine takes 40% of the fibre. The remaining 60% goes to market pulp.</p>
 <div class="tip">The reference mill cannot meet all constraints. Look for the running steam gap and inventory left after the year. All scenarios are conceptual training cases.</div>
 <div class="keynav">${btn('drawing:BFD','Block diagram') }${btn('lab:1','Start E01') }${btn('tab:5','Operating states')}</div>
 <div class="cols">${descriptions.map(([id,p],i)=>`<article class="chapter"><h3>${(i+1)*100} · ${A[i+1]}</h3><img src="kp/area${i+1}.webp" loading="lazy" alt="${A[i+1]} in the reference mill"><p>${p}</p><div class="row">${btn('unit:'+id,'Locate '+tag(id))} ${btn('drawing:PFD-'+(i+1)*100,'Process flow diagram')}</div></article>`).join('')}</div>`
 if(section===2){let choices=[['BFD','Block diagram'],...A.slice(1).map((n,i)=>['PFD-'+(i+1)*100,n]),...entries(archive.draw).map(([k,v])=>[k,v[1]])]
 body=`<div class="row"><select aria-label="Drawing" id="chooseSheet" style="max-width:min(100%,510px)">${choices.map(([k,v])=>opt(k,k+' · '+v,k===sheet)).join('')}</select>${btn('smaller','−') }${btn('bigger','+') }${btn('fitDrawing','Fit') }${btn('svg','Save SVG')} ${archive.draw[sheet]?.[2]?linked(archive.draw[sheet][2],'Locate in 3D'):''}</div><p class="sub">${drawingStream?'<b>'+drawingStream+' · '+mill.S[drawingStream].name+'</b> · ':''}V14 reference drawing. Open Streams for trial values.</p><div id="sheet">Opening drawing…</div>`}
 if(section===3)return streamsPage($('streamReport'))
 if(section===4)body=`<p>${section===3?'136 streams on the chosen operating basis. Select a stream ID to trace it and inspect component mass rates. A dash means the model has no assigned value.':'58 equipment groups. Sizing values show calculated duties for the trial configuration. Use the tag to inspect individual streams and the P&ID to check connections.'}</p>${reportState()}<div class="row" style="margin-top:12px"><input type="search" id="filter" class="grow" placeholder="Find tag, service or equipment" aria-label="Find tag, service or equipment">${section===3?btn('streamsCSV','Export all streams'):btn('links','Line directory')}</div><div id="list"></div>`
 if(section===5)body=`${reportState()}<h3>Operating states</h3><p>Calendar averages include downtime. Running reflects the online paper speed. Select a state to set the stream basis and compare process steam, gross generation and whole-mill intake.</p>
 ${table(['State','Paper factor','LP need t/h','LP gap t/h','Gross MW','Grid MW','Intake t/h'],a.map((v,j)=>tr([btn('state:'+j,v.name),fmt(v.factor,3),fmt(v.lp),fmt(v.gap),fmt(v.power),fmt(v.grid),fmt(v.intake11)],j===selectedMode)))}
 <p class="sub">Negative grid power means imports. A dash indicates that dispatch is constrained.</p>
 <div class="row">${btn('allTable','State stream table') }${btn('lab:14','Compare turbine loads') }${btn('lab:16','Replay shutdown')}</div>
 <h3>TK-407 · Annual schedule</h3><p>The annual schedule integrates the paper interruptions separately from the state snapshot. Positive final stock indicates unrecovered production. Export the schedule for the full numerical record.</p>
 ${schedule(m)}${btn('scheduleCSV','Export annual schedule') }`
 if(section===6)body=`${reportState()}${decision(m)}
 <h3>Calendar and annual balance</h3>${table(['Measure','Value','Basis'],[['Bleached stock',fmt(m.cap/m.hours),'ADt/h required'],['Dry accepted chips',fmt(m.wood),'t/h'],['Dry yield',fmt(m.effectiveYield),'%'],['Paper target',fmt(m.paper),'t/y'],['Scheduled paper',fmt(m.v10.calendar.P),'t/y'],['TK-407 final change',fmt(m.v10.calendar.end),'m³'],['Largest equipment mass residual',m.err.toExponential(2),'t/h · calendar'],['State mass residual',r.peakErr.toExponential(2),'t/h · '+r.name],['State water residual',r.waterErr.toExponential(2),'t/h · '+r.name]].map(v=>tr(v)))}
 <div class="cols"><div><h3>Blocking checks</h3><ul>${m.v11.reasons.map(n=>'<li>'+n+'</li>').join('')||'<li>None in the current trial</li>'}</ul></div>
 <div><h3>Open engineering questions</h3><ul>${m.v11.pending.slice(0,10).map(n=>'<li>'+n+'</li>').join('')}</ul><p>Reference V14 retains 317 open local heat checks and a P-704 motor lift conflict with S707. Equipment margins and protection functions have no approval. Use the mill for learning only.</p></div></div>
 <h3>Clarifier and steam · ${r.name}</h3><p>CL-1005 needs ${fmt(m.v12.clarifier[selectedMode][9])} m² against ${fmt(m.v12.clarifier[selectedMode][10])} m² trial area. The LP header receives ${fmt(r.lpGiven)} t/h internally and imports ${fmt(r.imported)} t/h against ${fmt(r.lp)} t/h demand.</p>
 <div class="row">${btn('lab:19','Test upgrades') }${btn('lab:20','Search capacity')}</div>`
 if(section===7)body=`<p>Price three inputs for one running hour in Canadian dollars. The values below are illustrative assumptions. No annual weighting or export credit is applied. Capital, labour, chemicals and other utilities are excluded.</p>
 <div class="row">${['Wet logs · $/t','Imported steam · $/t','Purchased power · $/MWh'].map((n,i)=>`<label>${n} <input class="tariff" type="number" min="0" max="10000" step="any" value="${prices[i]}" id="p${i}"></label>`).join('')}${btn('price','Apply prices','primary')}</div><p role="status" id="priceStatus"></p><div id="costs"></div>
 <p>Sum the three hourly costs and divide by the target ADt/h. A constrained grid dispatch leaves the total unavailable. A cost on a blocked annual trial is only a running-hour sensitivity.</p><div class="row">${btn('lab:20','Load E20 uprated case') }${lab?btn('resume','Resume '+eid(lab.i)):''}</div>`
 if(section===8)body=`<p>The 20 experiments use the Continuous Kraft Mill V14.0 reference. The original workbook and drawings retain their reference values. Export a trial inside an experiment to keep your own results.</p>
 <div class="keynav"><a download href="../downloads/kp01/KP01.zip">Offline study pack</a><a download href="../downloads/kp01/KP01_Engineering_V14.xlsx">Engineering workbook</a><a href="../downloads/kp01/KP01_Engineering_Guide_V14.pdf">Engineering guide</a><a href="../downloads/kp01/KP01_Drawings_V14.pdf">425-sheet drawing book</a><a href="../downloads/kp01/KP01_Cooking_V14.pdf">Cooking drawings</a><a href="../downloads/kp01/KP01_Visual_Atlas_V14.pdf">Visual atlas</a><a href="../downloads/kp01/KP01_Streams_V14.csv" download>Calendar CSV</a><a href="kp/LICENSE-three.txt">Three.js license</a></div>
 <h3>Reading the mill</h3><p>Drag to orbit, pinch or scroll to zoom, and right-drag to pan. Each experiment opens on its process equipment. Choose Area view for geographic context or Entire mill for all areas. In Streams, select a column or a Full list row to inspect the stream. Use Trace in 3D to follow its route. The CSV preserves the original V14 field order. Use the area and equipment menus for direct access. Tracing isolates the selected line with its endpoints. Short tie-ins represent boundaries. The 3D layout stays fixed when you change a process variable.</p>
 <p>ADt = air-dry tonne at 90% dry solids. LP, MP and HP refer to low-, medium- and high-pressure steam. PM means paper machine. ClO₂ denotes chlorine dioxide. A kappa number estimates residual lignin. ISO brightness describes blue-light reflectance.</p>
 <h3>Model limits</h3><p>The geometry and calculations represent an illustrative mill. Scenarios use steady operating states and a scheduled paper-line inventory model. The chemical and energy relationships still need plant-specific validation. This material does not authorize process operation, equipment selection or construction.</p>
 <h3>Experiments</h3><div class="keynav">${lessons.map(l=>btn('lab:'+l.i,eid(l.i)+' · '+l.title)).join('')}</div>`
 box.innerHTML=head+body
 if(section===2)showSheet()
 if(section===4)listItems()
 if(section===7)showCosts()
}
function schedule(m){
 let log=m.v10.calendar.log,ys=[0,...log.map(v=>v[3])],lo=Math.min(...ys),hi=Math.max(...ys),Y=y=>115-100*(y-lo)/(hi-lo||1)
 return `<svg viewBox="0 0 840 142" style="width:100%" role="img" aria-label="Annual change in stock volume above starting inventory"><path d="M40 ${Y(0)} H820" stroke="#94a9b2"/><polyline stroke="#00736a" stroke-width="1.1" fill="none" points="40,${Y(0)} ${log.map(t=>[40+t[1]/m.hours*780,Y(t[3])].join(',')).join(' ')}"/><text x="40" y="137">0 h</text><text x="710" y="137">${fmt(m.hours,0)} h</text></svg><p>Stock change · low ${fmt(lo)} m³ · high ${fmt(hi)} m³ · final ${fmt(m.v10.calendar.end)} m³</p>`
}
function showCosts(){
 let r=mill.v10.modes[1],c=cost(mill,prices)
 $('costs').innerHTML=table(['Running input','Hourly quantity','$/ADt'],['Wet logs','LP steam imports','Grid imports'].map((n,i)=>tr([n,fmt([mill.S.S100.total,r.imported,r.grid==null?null:Math.max(0,-r.grid)][i]),fmt(c.values[i])])).concat(tr(['Selected costs',formatDecision(mill),c.total==null?'Dispatch blocked':'$'+fmt(c.total)])))
}
async function showSheet(){
 try{if(!drawingData)drawingData=globalThis.offlineSheets||await fetch('kp/draw.json').then(r=>r.json())
 if(!$('sheet'))return
 if(drawingURL)URL.revokeObjectURL(drawingURL)
 const pane=$('sheet'),line=drawingStream,source=drawingData[sheet]
 let svg=source,y=0
 if(line){
  const doc=new DOMParser().parseFromString(source,'image/svg+xml')
  const title=doc.querySelector('g[data-s="'+line+'"] text')
  if(title){
   y=Number(title.getAttribute('y'))
   const mark=doc.createElementNS('http://www.w3.org/2000/svg','rect')
   for(const [k,v] of Object.entries({x:26,y:y-28,width:1548,height:206,rx:7,fill:'none',stroke:'#008475','stroke-width':5}))mark.setAttribute(k,v)
   doc.documentElement.append(mark)
   svg=new XMLSerializer().serializeToString(doc.documentElement)
  }
 }
 drawingURL=URL.createObjectURL(new Blob([svg],{type:'image/svg+xml'}))
 const img=new Image()
 img.alt=sheet+' · V14 reference drawing'+(line?' · '+line+' '+mill.S[line].name:'')
 if(y&&innerWidth<600)pct=Math.min(350,Math.ceil(95000/pane.clientWidth))
 img.style.width=pct+'%'
 img.onload=()=>{
  if(!y||!img.isConnected)return
  pane.scrollTop=Math.max(0,(y-40)*img.clientWidth/1600)
  if(innerHeight<540||pane.getBoundingClientRect().top>innerHeight-180)page.scrollTop+=pane.getBoundingClientRect().top-page.getBoundingClientRect().top
 }
 img.src=drawingURL;pane.replaceChildren(img);if(img.complete)img.onload()
 }catch{$('sheet').innerHTML='Use the drawing book under Resources to inspect this sheet.'}
}
