// Streams share one selection. Preserve the V14 export and reorder only its presentation.
let matrixTab=true,matrixZone=0,matrixUnit=1,matrixQuery='',matrixData=[],fullQuery=''
let streamChoice='',panelOpen=false,streamIDs=[],pickedRow='',returnToGrid=null
const flowUnit=()=>!matrixTab||matrixUnit===1?'t/h':matrixUnit===1000?'kg/h':'t/d'
const flowNumber=x=>!Number.isFinite(x)?'—':Math.abs(x)>0&&Math.abs(x)<.0001?x.toExponential(2):fmt(x,Math.abs(x)>0&&Math.abs(x)<1?4:2)
const eqTitle=id=>E[id]?tag(id)+' · '+E[id].name:id
function streamsPage(box){
 if(!lab&&matrixZone<0)matrixZone=0
 const old=$('sheetGrid')||$('list')?.querySelector('.scroll')
 let restore=old&&old.id===(matrixTab?'sheetGrid':'')?[old.scrollLeft,old.scrollTop,$('jump')?.value]:null
 box.innerHTML=`<div class="streamHead"><div class="switch" role="group" aria-label="Stream presentation">
 ${btn('streamTab:list','Full list') }${btn('streamTab:matrix','Stream table')}</div>
 <span class="key currentCase">${lab?eid(lab.i)+' · '+label(setting):'Mill reference'}</span>
 <span id="mxCount" role="status"></span>${reportState()}${btn('reInspect','Inspect','inspectAction')}</div>
 <div class="matrixTools">
 ${matrixTab?`<select id="zone" aria-label="Stream scope">${opt(0,'Mill overview',matrixZone===0)}${lab?opt(-1,eid(lab.i)+' streams',matrixZone===-1):''}${A.slice(1).map((e,i)=>opt(i+1,(i+1)*100+' · '+e,matrixZone===i+1)).join('')}</select>
 <input id="mxQuery" type="search" placeholder="Find tag or service" aria-label="Find tag or service">
 <select id="rateUnit" aria-label="Mass flow units">${[1,1000,24].map((v,i)=>opt(v,['t/h','kg/h','t/d'][i],matrixUnit===v)).join('')}</select>`:
 '<input type="search" id="filter" placeholder="Find tag, service or equipment" aria-label="Find tag, service or equipment">'}
 <select id="streamName" aria-label="Stream ID and name"></select>
 ${matrixTab?`<select id="jump" aria-label="Jump to property group"></select>${btn('matrixCSV','Export CSV') }${btn('matrixCopy','Copy CSV')}`:btn('streamsCSV','Export all streams')}
 <span class="sub">${matrixTab?'Select a column':'Select a row'} to inspect a stream.</span></div>
 <div id="conversion"></div>
 <div id="mxcopyStatus" role="status"></div><textarea hidden readonly rows="3" id="mxcsvText" aria-label="Stream CSV"></textarea>
 <div id="streamBody">${matrixTab?'<div id="sheetGrid" tabindex="0" aria-label="Stream comparison" role="region"></div>':'<div id="list"></div>'}
 <section id="streamDetail" tabindex="-1" aria-label="Stream inspector" hidden></section></div>`
 control('streamTab:list',!matrixTab);control('streamTab:matrix',matrixTab)
 if(matrixTab){$('mxQuery').value=matrixQuery;refreshMatrix()}
 else{$('filter').value=fullQuery;listItems()}
 let wrap=$('sheetGrid')||$('list')?.querySelector('.scroll')
 if(restore&&wrap){wrap.scrollLeft=restore[0];wrap.scrollTop=restore[1];if($('jump'))$('jump').value=restore[2]||''}
}
function moveMatrix(id){
 const wrap=$('sheetGrid'),el=$('mx'+id)
 if(!el||!id)wrap.scrollTop=0
 else wrap.scrollTop=Math.max(0,el.getBoundingClientRect().top-wrap.getBoundingClientRect().top+wrap.scrollTop-wrap.querySelector('thead').offsetHeight-1)
}
const matrixFormats=[2,4].map(maximumFractionDigits=>new Intl.NumberFormat('en-CA',{maximumFractionDigits}))
function matrixValue(x){
 if(typeof x!=='number')return x
 if(!Number.isFinite(x))return '—'
 if(!x)return '0'
 let a=Math.abs(x)
 return a<.0001?x.toExponential(2):matrixFormats[+(a<1)].format(x)
}
function refreshMatrix(keep=false){
 const wrap=$('sheetGrid'),left=wrap.scrollLeft,top=wrap.scrollTop
 const active=matrixZone===-1?processSet(lab).routes:null
 const matches=matchingStreams(mill,Math.max(0,matrixZone),matrixQuery).filter(s=>!active||active.includes(s.id))
 if(active)matches.sort((a,b)=>active.indexOf(a.id)-active.indexOf(b.id))
 matrixData=streamMatrix(mill,selectedMode,matrixUnit,matches).map(row=>row.map(x=>typeof x==='number'&&Math.abs(x)<1e-10?0:x))
 $('mxcsvText').hidden=true;$('mxcopyStatus').textContent=''
 for(let id of ['matrixCSV','matrixCopy'])document.querySelector('[data-act='+id+']').disabled=!matches.length
 const jump=$('jump'),oldJump=jump.value
 jump.innerHTML=opt('','Jump to section')
 if(!matches.length){wrap.innerHTML=`<p>No matching streams. ${btn('clearQuery','Show all streams')}</p>`;setChoices([]);return}
 let html=`<table class="matrix" aria-label="Process stream properties"><thead><tr><th scope="col">Material streams</th>${matches.map(s=>`<th scope="col" data-stream="${s.id}"><button data-act="readStream:${s.id}" aria-label="${s.id} · ${s.name}" title="${s.name}">${s.id}<small>${s.name}</small></button></th>`).join('')}</tr></thead><tbody>`
 const first=['Service','From','To','Phase','Temperature','Pressure','Inlet profile','Outlet profile','Total mass','Calendar mass','Volumetric rate','Density','Dry solids','Wood / fibre']
 const primary=first.map(k=>matrixData.findIndex(row=>row[0]===k))
 const order=primary.concat(matrixData.map((row,i)=>i).filter(i=>i&&!primary.includes(i)))
 const rename={'Service':'Name','Total mass':'Total','Conditions':'Design and hydraulics','Inlet profile':'Inlet pressure','Outlet profile':'Outlet pressure'}
 for(let i of order){
 const row=matrixData[i],key=row[0],group=row.slice(2).every(x=>x==='')&&!row[1]
 const caption=(rename[key]||key)+(row[1]?' · '+row[1]:'')
 if((group&&!key.startsWith('¹'))||key==='Mode ID')jump.insertAdjacentHTML('beforeend',opt(i,key==='Mode ID'?'Operating basis':caption.replace('V14 · ','')))
 html+=`<tr id="mx${i}" class="${group?'band':key==='Total mass'?'sumRow':key==='Mode ID'?'modeStart':''}"><th scope="row">${caption}</th>${row.slice(2).map((x,j)=>{
 const endpoint=key==='From'||key==='To',id=matches[j].id
 return `<td data-stream="${id}"${endpoint?' title="'+eqTitle(key==='From'?matches[j].a:matches[j].b)+'"':''}>${typeof x==='number'&&['Temperature','Pressure','Inlet profile','Outlet profile','Total mass','Calendar mass'].includes(key)?flowNumber(x):matrixValue(x)}</td>`
 }).join('')}</tr>`
 }
 wrap.innerHTML=html+'</tbody></table>'
 setChoices(matches.map(m=>m.id))
 if(keep){wrap.scrollLeft=left;wrap.scrollTop=top;jump.value=oldJump}
}
function setChoices(ids){
 streamIDs=ids
 $('mxCount').textContent=ids.length+' of 136 streams'
 let selector=$('streamName')
 selector.disabled=!ids.length
 document.querySelector('[data-act="reInspect"]').disabled=!ids.length
 if(!ids.includes(streamChoice)){streamChoice=ids[0]||'';pickedRow=''}
 selector.innerHTML=ids.length?ids.map(k=>opt(k,k+' · '+mill.S[k].name,k===streamChoice)).join(''):opt('','No matching stream')
 if(!ids.length){panelOpen=false;$('conversion').innerHTML='';$('streamDetail').hidden=true;control('reInspect',false);return}
 updateSelection(true)
}
function readStream(id,row='',from=null){
 if(!streamIDs.includes(id))return
 streamChoice=id;panelOpen=true;pickedRow=row
 returnToGrid=from||$('streamName')
 updateSelection(true)
 const detail=$('streamDetail')
 if(matchMedia('(max-width:760px)').matches||from?.matches('button'))detail.querySelector('button').focus({preventScroll:true})
}
function updateSelection(reveal=false){
 const body=$('streamBody'),detail=$('streamDetail'),s=openStream(streamChoice)
 $('streamName').value=streamChoice
 control('reInspect',panelOpen)
 body.querySelectorAll('.selectedStream,.selectedProp').forEach(el=>el.classList.remove('selectedStream','selectedProp'))
 body.querySelectorAll('[data-stream="'+streamChoice+'"]').forEach(el=>el.classList.add('selectedStream'))
 if(matrixTab&&pickedRow)$(pickedRow)?.classList.add('selectedProp')
 let conversions=[[1,'t/h'],[1000,'kg/h'],[24,'t/d']].map(([factor,name])=>`<span class="${name===flowUnit()?'currentUnit':''}">${flowNumber(s.total*factor)} ${name}</span>`).join('<i>≈</i>')
 $('conversion').innerHTML=`<b>${s.id} · ${s.name}</b>${conversions}<small>${mode().name}${lab?.i===16?' · State snapshot, independent of replay':''} · Conversions use unrounded rates.</small>`
 detail.hidden=!panelOpen
 if(panelOpen){detail.innerHTML=streamDetails(s);detail.scrollTop=0}
 if(reveal){
 let el=body.querySelector('.selectedStream'),wrap=matrixTab?$('sheetGrid'):$('list').querySelector('.scroll')
 if(!el||!wrap)return
 const r=el.getBoundingClientRect(),frame=wrap.getBoundingClientRect()
 if(matrixTab){
 let fixed=wrap.querySelector('thead th').offsetWidth
 if(r.left<frame.left+fixed||r.right>frame.left+wrap.clientWidth)wrap.scrollLeft+=r.left-frame.left-fixed-1
 }else{
 let fixed=wrap.querySelector('thead').offsetHeight
 if(r.top<frame.top+fixed||r.bottom>frame.top+wrap.clientHeight)wrap.scrollTop+=r.top-frame.top-fixed-1
 }
 }
}
function closeStream(){
 panelOpen=false;$('streamDetail').hidden=true;control('reInspect',false)
 const target=returnToGrid?.isConnected?returnToGrid:$('streamName')
 target.focus({preventScroll:true})
}
function streamDetails(s){
 const g=geom.graph7[s.id],line=mill.pipe6[s.id],unit=flowUnit(),scale=matrixTab?matrixUnit:1
 const fact=(term,value)=>`<div class="fact"><span>${term}</span><b>${value}</b></div>`
 const prop=(name,n,u)=>fact(name,Number.isFinite(n)?flowNumber(n)+' '+u:'—')
 const comp=entries(s.m).filter(([,n])=>n>1e-10).sort((a,b)=>b[1]-a[1])
 const profile=mill.v12.hyd.find(v=>v[0]===mode().name&&v[1]===s.id)
 const inlet=profile?.[2]?profile[3]+profile[4]:null
 const econ=s.id==='S100'?`<h3>Wet log cost · CAD</h3>${prop('Unit price',prices[0],'$/t')}${prop('Hourly cost',s.total*prices[0],'$/h')}`:
 s.id==='S1006'?`<h3>LP steam balance</h3>${prop('Internal extraction',mode().lpGiven,'t/h')}${prop('External import',mode().imported,'t/h')}${prop('Remaining gap',mode().gap,'t/h')}${prop('Import cost',mode().imported*prices[1],'CAD/h')}<p class="sub">Only the imported steam is charged. S1006 carries the turbine extraction.</p>`:''
 return `<div class="detailHead"><span class="key">${mode().name} · ${s.phase}</span>${btn('hideStream','Close ×')}</div>
 <h2>${s.id} / ${s.name}</h2>
 <div class="streamMass"><strong>${flowNumber(s.total*scale)} ${unit}</strong>Total mass flow</div>
 <div class="row actions">${btn('line:'+s.id,'Trace in 3D','primary')}${btn('drawing:'+g.sheet+':'+s.id,'P&ID')}</div>
 ${fact('From',eqTitle(s.a))}${fact('To',eqTitle(s.b))}
 ${prop('Temperature',s.T,'°C')}${prop('Pressure',s.P,'bar(a)')}
 ${inlet==null?'':prop('Inlet pressure',inlet,'bar(a)')+prop('Outlet pressure',inlet-profile[5]-profile[6]-profile[7],'bar(a)')}
 ${prop('Volume flow',s.q,'m³/h')}${prop('Density',s.rho,'kg/m³')}${prop('Enthalpy flow',s.props.H,'MW')}
 <h3>Composition</h3>
 ${comp.length?table(['Component',unit,'wt %'],comp.map(([k,n])=>tr([geom.chem[k]?.[0]||k,flowNumber(n*scale),flowNumber(100*n/s.total)]))):'<p>No flow in this operating state.</p>'}
 ${econ}
 <h3>Line and controls</h3>
 ${fact('Line drawing',g.sheet)}${fact('Service',g.svc||s.phase)}
 ${line?.bore?prop('Bore estimate',line.bore*1000,'mm')+prop('Outside diameter',line.od*1000,'mm')+prop('Insulation',line.insulation*1000,'mm'):''}
 ${g.elements.length?fact('Devices',g.elements.join(' → ')):''}
 ${g.loops.map(loop=>`<p><b>${loop.Transmitter} · ${loop.DCS}</b><br>${loop.Function}</p>`).join('')}
 <p class="sub">A dash means no value was assigned. Line sizes and control functions are illustrative.</p>`
}
function exportMatrix(copy=false){
 if(matrixData[0]?.length>2)csv('KP01-stream-table-'+mode().name+'.csv',matrixData,copy,'mx')
}
document.addEventListener('input',e=>{if(e.target.id==='filter'&&section===3)fullQuery=e.target.value})
document.addEventListener('click',e=>{
 if(section!==3||e.target.closest('[data-act]'))return
 const el=e.target.closest('#streamBody [data-stream]')
 if(el)readStream(el.dataset.stream,el.closest('tr')?.id||'',el.closest('tr')?.querySelector('button')||$('streamName'))
})
document.addEventListener('keydown',e=>{
 if(section===3&&panelOpen&&e.key==='Escape'){e.preventDefault();closeStream()}
})
