'use strict';
const $=x=>document.querySelector(x),all=x=>Array.from(document.querySelectorAll(x)),I=+document.body.dataset.lesson,code='STA'+String(I).padStart(2,'0');
const auditId=new URLSearchParams(location.search).get('check');
const storagePrefix=auditId&&/^[a-z0-9]{10,32}$/.test(auditId)?'ChemEverse.STA8.audit.'+auditId+'.':'ChemEverse.STA8.';
const storeKey=k=>storagePrefix+k;
const savedValues=new Map();
let storageMode='localStorage';
// Share STA progress with the ChemEverse catalog without changing other courses.
const siteStudy='chemeverse:study:v1',siteDone='chemeverse:done:v1'
const lessonId=i=>'sta-'+String(i).padStart(2,'0')
const asList=v=>Array.isArray(v)?v:[]
function loadStudy(){
 const data=JSON.parse(localStorage.getItem(siteStudy)||'{}')
 return {...data,version:1,recent:asList(data.recent),attempts:asList(data.attempts),bookmarks:asList(data.bookmarks)}
}
function syncSite(key,value){
 if(auditId||storageMode!=='localStorage')return
 try{
  const id=lessonId(I),study=loadStudy()
  if(key==='done'+I){
   const done=new Set(asList(JSON.parse(localStorage.getItem(siteDone)||'[]')))
   if(value)done.add(id);else done.delete(id)
   localStorage.setItem(siteDone,JSON.stringify([...done]));return
  }else if(key==='bookmark'+I){
   study.bookmarks=study.bookmarks.filter(x=>x!==id)
   if(value)study.bookmarks.unshift(id)
  }else if(key==='quiz'+I&&value.length===8&&value.every(i=>i>=0)){
   const missed=all('fieldset').map((f,j)=>value[j]===+f.dataset.correct?0:j+1).filter(Boolean)
   study.attempts.unshift({slug:id,time:Date.now(),right:8-missed.length,total:8,missed})
   study.attempts=study.attempts.slice(0,500)
  }else if(key==='open'&&I){
   study.recent=[id,...study.recent.filter(x=>x!==id)].slice(0,12)
  }else return
  localStorage.setItem(siteStudy,JSON.stringify(study))
 }catch{}
}
function siteMark(key){
 const match=/^(done|bookmark)(\d+)$/.exec(key)
 if(auditId||!match||storageMode!=='localStorage')return
 try{
  const values=match[1]==='done'?JSON.parse(localStorage.getItem(siteDone)||'[]'):loadStudy().bookmarks
  return asList(values).includes(lessonId(+match[2]))
 }catch{}
}
syncSite('open')


function storeValue(key,value){
 savedValues.set(key,value)
 for(const type of ['localStorage','sessionStorage']){
  try{let db=window[type],data=JSON.stringify(value);db.setItem(storeKey(key),data);if(db.getItem(storeKey(key))===data){storageMode=type;syncSite(key,value);return true}}catch{}
 }
 storageMode='memory';return true
}
function readValue(key){
 const globalMark=siteMark(key);if(globalMark!==undefined)return globalMark;
 if(savedValues.has(key))return savedValues.get(key);
 for(let type of ['localStorage','sessionStorage']){
  try{let value=window[type].getItem(storeKey(key));if(value!==null){storageMode=type;return JSON.parse(value)}}catch{}
 }
 return null
}
function dl(name,txt,type='text/plain'){
 let blob=URL.createObjectURL(new Blob([txt],{type})),a=document.createElement('a');a.href=blob;a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(blob),1000)
}
function csv(arr){return arr.map(r=>r.map(v=>'"'+String(v).replaceAll('"','""')+'"').join(',')).join('\r\n')}
function state(){
 let n=0;for(let i=1;i<=20;i++){let done=readValue('done'+i);if(done)n++;for(let a of all('[data-num="'+i+'"]'))a.classList.toggle('done',!!done)}
 $('#progress').textContent=I?n+'/20':n+' of 20 complete';$('#progress').setAttribute('aria-label',n+' of 20 complete');$('progress').value=n;$('#persist').textContent=storageMode==='localStorage'?'':storageMode==='sessionStorage'?'Saved for this tab.':'Storage disabled. Save a session file before leaving.'
 for(const el of all('[data-num] .star'))el.hidden=!readValue('bookmark'+el.closest('[data-num]').dataset.num)
 if(I)$('#complete').textContent=readValue('done'+I)?'Mark incomplete':'Mark complete'
}
addEventListener('storage',e=>{if(e.key===siteDone||e.key===siteStudy){state();if(I){let b=$('#bookmark'),v=readValue('bookmark'+I);b.setAttribute('aria-pressed',String(!!v));b.textContent=v?'Bookmarked':'Bookmark'}}});
state();
if(!I){
 let value=151;function draw(){let z=calc(18,[-2,-2,value,0]);$('#heroArt').innerHTML=surf(z.extra,true);$('#angleText').textContent=value+'°'}
 $('#rotate').oninput=e=>{value=+e.target.value;draw()};draw();
 $('#resume').onclick=()=>{for(let i=1;i<=20;i++)if(!readValue('done'+i)){location.href=$('[data-num="'+i+'"]').getAttribute('href');return}location.href=$('[data-num="1"]').href}
 if($('progress').value>0)$('#resume').textContent='Continue course'
}else{
 const toggle=$('#railbtn'),bookmark=$('#bookmark');
 const panel=$('.rail'),chapters=$('#chapters'),groups=all('#chapters details'),here=$('#chapters [aria-current="page"]'),small=matchMedia('(max-width:900px)');
 const navKey=storeKey('panel');
 let snapshot=null;
 try{snapshot=JSON.parse(sessionStorage.getItem(navKey)||'null')}catch{}
 if(Array.isArray(snapshot?.closed))groups.forEach((g,k)=>{if(snapshot.closed.includes(k)&&!g.classList.contains('activegroup'))g.open=false})
 function remember(){
  try{sessionStorage.setItem(navKey,JSON.stringify({top:small.matches?chapters.scrollTop:panel.scrollTop,mode:small.matches,closed:groups.flatMap((g,k)=>g.open?[]:[k])}))}catch{}
 }
 function locate(restore){
  const scroll=small.matches?chapters:panel;
  if(!here||!scroll.clientHeight)return;
  if(restore&&snapshot?.mode===small.matches&&Number.isFinite(snapshot?.top))scroll.scrollTop=snapshot.top;
  const a=here.getBoundingClientRect(),b=scroll.getBoundingClientRect()
  if(a.top<b.top+4||a.bottom>b.bottom-4)scroll.scrollTop+=a.top-b.top-scroll.clientHeight/3
 }
 toggle.onclick=()=>{
  const expanded=toggle.getAttribute('aria-expanded')!=='true';
  if(!expanded)remember();
  toggle.setAttribute('aria-expanded',String(expanded))
  if(expanded)locate(false)
 }
 for(const g of groups)g.addEventListener('toggle',remember)
 panel.addEventListener('click',e=>{if(e.target.closest('a'))remember()})
 addEventListener('pagehide',remember)
 if(!small.matches)locate(true)
 document.fonts.ready.then(()=>locate(false))
 addEventListener('resize',()=>locate(false))
 addEventListener('pageshow',e=>{if(e.persisted){savedValues.clear();state();showBookmark();locate(false)}})


 function showBookmark(){const mark=!!readValue('bookmark'+I);bookmark.setAttribute('aria-pressed',mark);bookmark.textContent=mark?'Bookmarked':'Bookmark'}
 showBookmark();bookmark.onclick=()=>{storeValue('bookmark'+I,!readValue('bookmark'+I));showBookmark();state()}
 for(const [el,label] of [...all('figure.illustration .fit').map(el=>[el,'diagram']),[$('#chart'),'plot']]){
  const btn=document.createElement('button');btn.className='enlarge';btn.textContent='Enlarge '+label;btn.setAttribute('aria-pressed','false');
  el.after(btn);btn.onclick=()=>{const big=el.classList.toggle('zoom');btn.setAttribute('aria-pressed',big);btn.textContent=(big?'Fit ':'Enlarge ')+label;if(!big)el.scrollLeft=0}
 }
 const markers=all('main section'),menu=all('aside a[href^="#"]')
 let tick=false;
 function hilite(){const current=markers.filter(x=>x.getBoundingClientRect().top<150).pop()||markers[0];for(let a of menu)a.classList.toggle('current',a.hash==='#'+current.id);tick=false}
 addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(hilite)}},{passive:true});hilite();
 for(let el of all('.math')){try{katex.render(el.textContent,el,{displayMode:true,throwOnError:true,strict:false})}catch(err){el.classList.add('matherror');console.error(err)}}
 $('#complete').onclick=()=>{storeValue('done'+I,!readValue('done'+I));state()}
 let qs=all('fieldset'),prev=readValue('quiz'+I)||[];
 qs.forEach((f,j)=>{if(Number.isInteger(prev[j])&&prev[j]>=0&&prev[j]<4)f.querySelectorAll('input')[prev[j]].checked=true})
 $('#mark').onclick=()=>{let count=0,picks=[],n=0;
 qs.forEach(f=>{let i=Array.from(f.querySelectorAll('input')).findIndex(x=>x.checked),ok=i===+f.dataset.correct,t=f.querySelector('.feedback');picks.push(i===-1?null:i);t.hidden=false;t.classList.toggle('wrong',!ok);t.querySelector('strong').textContent=i===-1?'Choose an answer. ':ok?'Correct. ':'Try again. ';t.querySelector('span').hidden=i===-1;if(ok)count++;if(i!==-1)n++});
 $('#score').textContent=count+' / 8 correct · '+(8-n)+' unanswered';storeValue('quiz'+I,picks);if(count===8&&!auditId){storeValue('done'+I,true);state()}}
 for(const field of qs)field.onchange=()=>{field.querySelector('.feedback').hidden=true;$('#score').textContent=''}
 $('#clear').onclick=()=>{qs.forEach(f=>{f.querySelectorAll('input').forEach(x=>x.checked=false);f.querySelector('.feedback').hidden=true});$('#score').textContent='';storeValue('quiz'+I,[])}
 const conf=configs[I],vals=defaults(I);
 $('#controls').innerHTML=conf.map(([t,l,h,v,s],j)=>Array.isArray(l)?'<label>'+t+'<select id="ctrl'+j+'">'+l.map((item,k)=>'<option value="'+k+'" '+(k===h?'selected':'')+'>'+item+'</option>').join('')+'</select></label>':'<label>'+t+'<output id="val'+j+'">'+v+'</output><input type="range" id="ctrl'+j+'" min="'+l+'" max="'+h+'" step="'+(s||1)+'" value="'+v+'"></label>').join('');
 conf.forEach(([title],j)=>{
  const control=$('#ctrl'+j)
  control.setAttribute('aria-label',title)
  control.closest('label').htmlFor=control.id
  const output=$('#val'+j)
  if(output)output.setAttribute('for',control.id)
 })
 let model,locked=readValue('decision'),shown=readValue('revealed')
 const decisionRule='Lower 95% bound > 3.00 for mean gain, verify every observed side limit. Baseline 1.2 bar at 0.9 m/s. Stop on incomplete pairs or failed reset.'
 function validLock(r){
  if(!r||!Number.isInteger(r.id)||r.id<1||r.id>9||![r.cap,r.floor,r.solids,r.pred].every(Number.isFinite)||r.cap<.85||r.cap>1.2||r.floor<98||r.floor>99.5||abs(r.solids)>.5)return false
  const z=calc(19,[r.floor,r.cap,r.solids,r.id]);
  return z.extra.valid&&abs(z.metrics['Expected gain']-r.pred)<1e-5&&Number.isFinite(Date.parse(r.at))
 }
 if(I>=19){
  if(!validLock(locked))locked=null
  if(!locked||!shown||!validLock(shown)||['id','floor','cap','solids','at'].some(k=>shown[k]!==locked[k]))shown=null
  if(locked&&I===19)vals.splice(0,4,locked.floor,locked.cap,locked.solids,locked.id)
 }
 if(I===20&&!locked){
  let vals=new URLSearchParams(location.search).get('trial')?.split(',').map(Number);
  if(vals&&vals.length===4&&vals.every(Number.isFinite)&&vals[0]>=98&&vals[0]<=99.5&&vals[1]>=.85&&vals[1]<=1.2&&abs(vals[2])<=.5&&Number.isInteger(vals[3])&&vals[3]>=1&&vals[3]<=9){
   let z=calc(19,vals),pick=z.extra.pick
   if(z.extra.valid){locked={id:pick[0],pred:z.metrics['Expected gain'],at:new Date().toISOString(),setting:fmt(pick[1])+' bar at '+fmt(pick[2])+' m/s',floor:vals[0],cap:vals[1],solids:vals[2],rule:decisionRule};storeValue('decision',locked)}
  }
 }
 
 let pin=null,focus30=false
 if(I===8){
  $('#controls').insertAdjacentHTML('afterend','<div class="designTools" role="group" aria-label="Compare designs"><button type="button" id="designCase">Try 24 pairs</button><button type="button" id="designPin" aria-pressed="false">Pin plan</button><button type="button" id="designMin">Use minimum</button><button type="button" id="designZoom" aria-pressed="false">Focus 3–30</button></div><p id="designNote" role="status"></p>')
  $('#designCase').onclick=()=>{vals.splice(0,4,5,3.25,950,24);refresh()}
  $('#designPin').onclick=()=>{pin=pin?null:calc(8,vals);refresh()}
  $('#designMin').onclick=()=>{let k=model.extra.first[0];if(k<=120){vals[3]=k;refresh()}}
  $('#designZoom').onclick=()=>{focus30=!focus30;refresh()}
  matchMedia('(max-width: 620px)').addEventListener('change',()=>refresh())
 }
 function updateDesign(){
  const e=model.extra,{n,price,current,first,previous}=e,[k,p,cost]=first
  const canFocus=n<=30&&(!pin||pin.extra.n<=30)
  if(!canFocus)focus30=false
  e.focus=focus30;e.pin=pin
  $('#designZoom').disabled=!canFocus
  $('#designZoom').textContent=focus30?'Show 3–120':'Focus 3–30'
  $('#designZoom').setAttribute('aria-pressed',String(focus30))
  $('#designPin').textContent=pin?'Clear pin':'Pin plan'
  $('#designPin').setAttribute('aria-pressed',String(!!pin))
  $('#designMin').disabled=k>120||k===n
  $('#designMin').textContent=k>120?'Minimum >120':k===n?'At minimum':'Use minimum'
  const delta=x=>Math.abs(x)<.05?(x===0?'0':x>0?'under 0.05 more':'under 0.05 fewer'):(x>0?'+':'−')+Math.abs(x).toFixed(1)
  let title=k===n?'First plan to reach 80%':k>n?'Below the 80% target':'Above the minimum'
  let diff=Math.abs(current[1]-p)
  let gap=diff<.05?'less than 0.05 percentage points':diff.toFixed(1)+' percentage points'
  let what=k===n?'One fewer pair '+(previous===null?'is outside the search.':'gives '+powerLabel(previous)+' power.'):
   k>120?'The minimum is '+k+' pairs at '+cad(cost)+', beyond the 120-pair control.':
   k>n?'Add '+(k-n)+' pair'+(k-n===1?'':'s')+' for '+cad(cost-current[2])+' more to reach '+powerLabel(p)+' power.':
   'Compared with '+k+' pairs, the extra '+cad(current[2]-cost)+' buys '+gap+' of power.'
  $('#designNote').innerHTML='<b>'+title+'</b> · '+what+'<br>'+n+' pairs × '+cad(price)+' = <b>'+cad(current[2])+'</b> · '+powerLabel(current[1])+' power'
  const parts=['<span style="color:#007467">● Planned · '+n+'</span>']
  if(k!==n&&k<=(focus30?30:120))parts.push('<span style="color:#a94410">◇ Minimum · '+k+'</span>')
  if(pin)parts.push('<span style="color:#526981">– – Pinned · '+pin.extra.n+'</span>')
  $('#legend').innerHTML=parts.join('')
  $('#metrics').innerHTML=[['Plan power',powerLabel(current[1])],['Plan cost',cad(current[2])],['Minimum pairs',k],['Minimum cost',cad(cost)]].map(([name,v])=>'<div><small>'+name+'</small><b>'+v+'</b></div>').join('')
  let message=''
  if(pin){
   const b=pin.extra,g=current[1]-b.current[1],budget=current[2]-b.current[2]
   message='Pinned plan · '+b.n+' pairs at '+cad(b.price)+' each, gain '+b.gain.toFixed(2)+' and SD '+b.spread.toFixed(2)+' '+J+'. Power '+powerLabel(b.current[1])+', cost '+cad(b.current[2])+'. '
   message+=(g===0?'Power is unchanged':'Power change of '+delta(g)+' percentage points')+(budget===0?' at the same cost.':'. The new plan costs '+cad(abs(budget))+(budget>0?' more.':' less.'))
  }else{
   message='At '+k+' pairs the power is '+powerLabel(p)+'. '+(previous!==null?'At '+(k-1)+' pairs it is '+powerLabel(previous)+'. ':'The search starts at three pairs. ')
  }
  message=message.trimEnd()+' '
  if(k<=120)message+='Each extra pair adds '+cad(price)+' to the budget. Power depends on gain, variability and pair count. '
  message+='Power uses a one-sided paired t test against 3.00 '+J+' at α = 0.05. The budget assumes a constant price per independent pair.'
  $('#insight').textContent=message
  model.comment=title+'. '+what+' '+message
 }


 function refresh(){
 conf.forEach((r,j)=>{let el=$('#ctrl'+j);el.value=vals[j];if($('#val'+j))$('#val'+j).value=I===8&&j===2?cad(vals[j]):fixedSTA(vals[j],I===6&&j===0?2:(String(r[4]||1).split('.')[1]||'').length)})
 model=calc(I,vals,I===20&&shown?shown:null)
 let {metrics,comment,headers,rows,lines,extra}=model
 $('#metrics').innerHTML=Object.entries(metrics).map(([k,v])=>'<div><small>'+k+'</small><b>'+String(metricSTA(I,k,v,vals)).replace(/</g,'&lt;')+'</b></div>').join('')
 if(I===8)updateDesign()
 $('#chart').innerHTML=plot(model);$('#chart').classList.toggle('drag',I===9||I===18&&vals[3]===0)
 if(I!==8)$('#legend').innerHTML=extra?.confirmation?'The headings show average gain by first arm. Compare the groups for a possible order effect. The locked decision uses all twelve pairs.':extra?.surface?(extra.view===1?'Numbers identify settings. Darker green indicates higher flux in L/(m²·h). '+(I===19?'Rust shading is infeasible. '+(extra.pick?'A ring marks the selected ID.':'No numbered setting meets both limits.'):'A diamond marks a stationary point inside the square when present.'):'Modelled flux in L/(m²·h). Dots locate the nine settings. Rotate with the slider or drag the surface.') : lines.map((r,k)=>'<span style="color:'+palette[k]+'">'+(r.style==='guide'?(k%2?'− − ':'━━ '):r.style==='bar'||k%2?'■ ':'● ')+r.name+'</span>').join(' ')
 if(I!==8)$('#insight').textContent=comment;
 if(I===12){let last=$('#legend span:last-child');last.textContent='◆ '+lines[4].name;last.style.color=palette[2]}
 if(I===17)$('#ctrl1').disabled=!extra.hasCentre
 if(I===18)$('#ctrl2').disabled=vals[3]!==0
 if(I===13)$('#ctrl3').disabled=!vals[2]
 $('#results').hidden=!rows.length;$('#csv').disabled=!rows.length;$('#svg').disabled=!$('#chart svg')
 $('#numbers').innerHTML='<thead><tr>'+headers.map(h=>'<th scope="col">'+h+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map((t,j)=>{let td=document.createElement('td');td.textContent=readingSTA(I,j,t);return td.outerHTML}).join('')+'</tr>').join('')+'</tbody>'
 if(I===19){if(locked){let tr=[locked.floor,locked.cap,locked.solids,locked.id].join(',');all('a[href*="sta-20.html"]:not([data-num])').forEach(a=>a.href='sta-20.html?trial='+tr+'#simulation')}$('#lock').disabled=!extra.valid||!!locked;if(locked)$('#locked').textContent='Recorded '+locked.at+' · '+locked.setting+' · forecast gain '+fixedSTA(locked.pred)+' · recovery ≥ '+fixedSTA(locked.floor)+'% · energy ≤ '+fixedSTA(locked.cap)+' kWh/m³.'}
 if(I===20){$('#reveal').disabled=!!shown||!locked;$('#locked').textContent=locked?locked.setting+' · locked '+locked.at+(shown?' · opened '+shown.opened:' · one reveal remaining'):'First record a selection in STA19.';$('#controls').hidden=!shown}
 }
 conf.forEach((r,j)=>{$('#ctrl'+j).oninput=e=>{vals[j]=Number(e.target.value);refresh()}})
 $('#reset').onclick=()=>{pin=null;focus30=false;defaults(I).forEach((x,j)=>vals[j]=x);refresh()}
 $('#csv').onclick=()=>dl(code+'_lab.csv',csv([model.headers,...model.rows]),'text/csv')
 $('#svg').onclick=()=>dl(code+'_plot.svg',plot(model,true),'image/svg+xml')
 $('#log').onclick=()=>dl(code+'_session.json',JSON.stringify({lesson:code,controls:Object.fromEntries(conf.map((r,j)=>[r[0],r.length===3?r[1][vals[j]]:vals[j]])),metrics:model.metrics,...(pin?{comparison:{gain:pin.extra.gain,pairedSD:pin.extra.spread,price:pin.extra.price,pairs:pin.extra.n,power:pin.extra.current[1],budget:pin.extra.current[2]}}:{}),comment:model.comment,rows:[model.headers,...model.rows],note:$('#note').value,protocol:I>18?locked:null,revealTime:I===20&&shown?shown.opened:null},null,2),'application/json')
 $('#note').value=readValue('note'+I)||'';$('#note').oninput=e=>storeValue('note'+I,e.target.value)
 if(I===19)$('#lock').onclick=()=>{
 let r=model.extra.pick;locked={at:new Date().toISOString(),setting:fmt(r[1])+' bar at '+fmt(r[2])+' m/s',pred:model.metrics['Expected gain'],id:r[0],floor:vals[0],cap:vals[1],solids:vals[2],rule:decisionRule,note:$('#note').value};if(!storeValue('decision',locked)){locked=null;$('#locked').textContent='Local storage is unavailable. Enable site storage or use the offline protocol.'};refresh()}
 if(I===20)$('#reveal').onclick=()=>{
 if(!locked||shown)return;
 let bonus=locked.id===4?0:locked.pred-calc(19,defaults(19)).metrics['Expected gain'];
 shown={...locked,gains:G.map(g=>fmt(g+bonus,5)),base:[29.22,29.66,32.34,32.38,33.47,34.2,33.12,34.52,31.09,35.54,33.07,29.47],first:'BBCCBBCBCBCB'.split('').map(x=>x==='B'?'Baseline':'Candidate'),opened:new Date().toISOString(),rec:98.4+.45*(1-grid[locked.id-1][0])-.12*(1-grid[locked.id-1][1])-.4*locked.solids,sec:1.14-.07*(1-grid[locked.id-1][0])-.13*(1-grid[locked.id-1][1])+.14*locked.solids};storeValue('revealed',shown);refresh()}
 if(I===18||I===9){let el=$('#chart'),start;
 el.onpointerdown=e=>{if(I===18&&vals[3]!==0)return;start=[e.clientX,e.clientY,...vals];el.setPointerCapture(e.pointerId)}
 el.onpointermove=e=>{if(!start)return;if(I===18)vals[2]=((Math.round(start[4]+(e.clientX-start[0])*.7)%360)+360)%360;else {vals[0]=Math.min(20,Math.max(6,Math.round(start[2]+.04*(e.clientX-start[0]))));vals[1]=Math.min(48,Math.max(8,Math.round(2*start[3]-.25*(e.clientY-start[1]))/2))}refresh()}
 el.onpointerup=el.onpointercancel=()=>{start=null};el.classList.add('drag')
 }
 refresh()
}



// These examples do not write to the simulation, progress or confirmation record.
if(I){
 const panel=$('#go-deeper'),probe=$('#probe'),out=$('#probeResult'),fx=(x,d=3)=>fixedSTA(x,d),pct=x=>x>0&&x<.0001?'<0.01%':x>.9999&&x<1?'>99.99%':fx(x*100,2)+'%',unit=' '+J
 function explore(v){
  const w=v/100
  switch(I){
   case 1:return ['Variance ratio',fx(.8+.2/v,4),'SD of the run average',fx(2*sqrt(.8+.2/v))+unit]
   case 2:return ['Overall mean',fx(30-10*w,2)+unit,'Overall SD',fx(sqrt(4+100*w*(1-w)))+unit]
   case 3:return ['False double alarms per 100,000',fx(4900*w,0),'Defect given two alarms',pct(1805/(1805+4900*w))]
   case 4:{let n=120/(1+9*w);return ['Equivalent count',fx(n,2),'SE of the mean',fx(3/sqrt(n))+unit]}
   case 5:return ['Wilson upper endpoint',pct(3.8416/(v+3.8416)),'Chance of zero at a true rate of 2%',pct(.98**v)]
   case 6:{let h=.6*tc(8);return ['Central 90% interval',decisionSTA(v-h,3)+' to '+fx(v+h,2)+unit,'95% lower bound',decisionSTA(v-h,3)+(v-h>3?' > 3.00':' ≤ 3.00')+unit]}
   case 7:{let se=sqrt(4*(1-v)),h=tc(7,.025)*se;return ['Paired SE',fx(se)+unit,'95% interval for the gain',decisionSTA(2-h,0)+' to '+fx(2+h,2)+unit]}
   case 8:{let z=Math.ceil(((1.644853627+.841621234)*v/2)**2),n=z;while(power(n,2/v)<.8&&n<100)n++;return ['Normal approximation',z+' pairs','t test at 80% target power',n+' pairs · '+fx(power(n,2/v)*100,1)+'%']}
   case 9:{let a=(v-1)/2,b=4+80*(v-9)/166;
    $('#probeNote').textContent=abs(a-b)<1e-8?'The lines meet at the centroid.':'Gap '+fx(abs(a-b))+' mg/L. '+((a>=6.95)!=(b>=6.95)?'The estimates straddle the reporting threshold.':'Both estimates are '+(a>=6.95?'at or above':'below')+' the reporting threshold.')
    for(let [name,x] of [['forwardPoint',a],['reversePoint',b],['limitPoint',6.95]])$('#'+name).setAttribute('transform','translate('+(40+1300*(x-a+.2))+' 0)')
    $('#scaleLeft').textContent=fx(a-.2,2);$('#scaleMid').textContent=fx(a,2);$('#scaleRight').textContent=fx(a+.2,2)
    return ['Invert the signal fit',fx(a)+' mg/L','Fit concentration directly',fx(b)+' mg/L']}
   case 10:return ['Variance inflation factor',fx(1/(1-w),2),'Pressure slope SE',fx(.4/sqrt(1-w))+' L/(m²·h·bar)']
   case 11:return ['Model A · K = 2 bar',fx(40*v/(2+v))+unit,'Model B · K = 4 bar',fx(80*v/(4+v))+unit]
   case 12:return ['SE for independent batches',fx(2*sqrt(.1+1/v))+unit,'SE for a shared batch',fx(2*sqrt(.6+.5/v))+unit]
   case 13:return ['Per-test threshold',fx(.05/v,4),'Adjusted p for t = 2.50',probSTA(Math.min(1,2*v*ts(2.5,18)))]
   case 14:return ['Additive residual df',String(27*v-11),'Within-cell pure error df',String(27*(v-1))]
   case 15:{let z=(v-.9)/.3;return ['Coded velocity',fx(z,2),'Gain from 0.8 to 1.6 bar',fx(6+4*z,2)+unit]}
   case 16:return ['D = ABC · AB coefficient',fx(3+v,1)+unit,'D = −ABC · AB coefficient',fx(3-v,1)+unit]
   case 17:return ['Pressure axis · J(x, 0)',fx(30+2*v*v,2)+unit,'Velocity axis · J(0, z)',fx(30-2*v*v,2)+unit]
   case 18:{const X=rawGrid.map(r=>[...quad(r[4],r[5]),+(r[0]==='E2'),+(r[0]==='E3')]),f=fit(X,rawGrid.map(r=>r[11])),r=[...quad(v,v),1/3,1/3],h=f.lev(r),se=sqrt(h*f.ss/19)
    return ['Mean estimate ± 95% margin',fx(dot(r,f.b),2)+' ± '+fx(tc(19,.025)*se,2)+unit,'Leverage and mean SE','h = '+fx(h)+' · SE = '+fx(se)+unit]}
   case 19:{let p=phi((v-98)/.2);return ['One run passes',pct(p),'All twelve pass',pct(p**12)]}
   case 20:{let t=(avg(G)-v)*sqrt(G.length)/sd(G);return ['Test statistic',fx(t),'One-sided p-value',probSTA(ts(t,11))]}
  }
 }
 function showProbe(){
  let v=+probe.value,r=explore(v)
  $('#probeValue').textContent=fixedSTA(v,Math.max((probe.step.split('.')[1]||'').length, [6,8,9,11,19,20].includes(I)?2:0))
  for(let k=0;k<4;k++)out.children[k].textContent=r[k]
 }
 probe.addEventListener('input',showProbe)
 $('#probeReset').onclick=()=>{probe.value=probe.defaultValue;showProbe()}
 showProbe()
 function deepLink(){if(location.hash==='#go-deeper'){panel.open=true;requestAnimationFrame(()=>panel.scrollIntoView({block:'start'}))}}
 addEventListener('hashchange',deepLink);deepLink()
}



// STA01. Two volume histories with exactly the same initial and final totals.
if(I===1){
 const byId=id=>document.getElementById(id),time=byId('flowMinute'),mode=byId('flowMode')
 function flowUpdate(){
  const min=+time.value,t=min/60,constant=mode.value==='constant'
  const V=constant?5.1+2.4*t:5.1+4.4*t-4*t*t,Q=constant?2.4:4.4-8*t
  const X=h=>100+900*h,Y=l=>326-180*(l-5.1),x=X(t),y=Y(V)
  const a=Math.max(0,t-.17),b=Math.min(.5,t+.17),point=h=>X(h)+' '+Y(V+Q*(h-t))
  const stamp=min+' min ('+t.toFixed(2)+' h)'
  byId('flowClock').textContent=stamp
  byId('flowTime').textContent='At '+t.toFixed(2)+' h ('+min+' min)'
  byId('flowRate').textContent=Q.toFixed(2)+' L/h'
  byId('volumePath').setAttribute('d',constant?'M100 326 L550 110':'M100 326 Q325 128 550 110')
  byId('volumePath').setAttribute('stroke-width',constant?10:5)
  byId('secantPath').setAttribute('stroke-width',constant?5:3.8)
  byId('flowGuide').setAttribute('d','M'+x+' '+y+'V326')
  byId('tangentPath').setAttribute('d','M'+point(a)+'L'+point(b))
  byId('flowPoint').setAttribute('cx',x)
  byId('flowPoint').setAttribute('cy',y)
  byId('flowLegend').textContent=constant?'Constant flow gives a straight volume trace. All three slopes coincide.':'The total rises more slowly as flow decreases. The slope stays positive.'
  byId('flowNow').textContent='At '+min+' min the meter reads '+V.toFixed(2)+' L. Instantaneous flow is '+Q.toFixed(2)+' L/h and flux is '+(Q/.1).toFixed(1)+' L/(m²·h).'
  byId('flowRelation').textContent=constant?'All readings give the same slope of 2.40 L/h.':min===15?'At the midpoint the tangent is parallel to the secant for this quadratic model.':'The tangent is '+(min<15?'steeper':'flatter')+' than the secant. The average stays at 2.40 L/h.'
 }
 for(const k of [time,mode])k.addEventListener('input',flowUpdate)
 mode.addEventListener('change',flowUpdate)
 byId('flowReset').onclick=()=>{mode.value='declining';time.value=9;flowUpdate()}
 flowUpdate()
}


// Keep each rendered equation and its units table together on narrow screens.
function fitEquations(){
 for(const node of document.querySelectorAll('.math .katex-display')){
  if(!node.clientWidth)continue
  const expression=node.querySelector('.katex')
  expression.style.fontSize=''
  const start=parseFloat(getComputedStyle(expression).fontSize)
  if(expression.scrollWidth>node.clientWidth)expression.style.fontSize=(start*(node.clientWidth-2)/expression.scrollWidth)+'px'
 }
}
if(I){
 fitEquations()
 document.fonts.ready.then(fitEquations)
 addEventListener('resize',fitEquations)
 document.querySelector('#go-deeper').addEventListener('toggle',fitEquations)
}
