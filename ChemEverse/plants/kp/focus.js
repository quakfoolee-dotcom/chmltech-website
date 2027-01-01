// Process membership follows V14 stream endpoints. Equipment numbers and stream IDs are distinct.
const focusSets=[
 ['Chip supply','104 107 103'],
 ['Wet log feed','101 100 102'],
 ['Cooking & blow','203 202 207'],
 ['Digester hold-up','202 201 203'],
 ['White liquor charge','202 606 605'],
 ['Wash & recovery','312 303 302 304 310 309 501'],
 ['Oxygen & bleach demand','308 306 313 314 311 400 410'],
 ['Bleach train','411 400 401 404 406 409 410 414'],
 ['Evaporation','503 501 502 504'],
 ['Recovery steam','1003 504 1002 506'],
 ['Chemical recovery','307 506 511 602 603 604 605 606'],
 ['Lime cycle','610 609 611 614 616 612'],
 ['Steam network','1006 1003 1005 1015 1016 200','203 502 804 806 902'],
 ['Turbine & exhaust','1016 1003 1005 1015 1006'],
 ['Paper drying','807 805 806 809 810 811'],
 ['Furnish split','700 414 900'],
 ['White-water loop','710 701 706 707 802 804 709'],
 ['Effluent treatment','1009 1007 1008 1013 1014 1010'],
 ['Upgrade limits','1013 1008 1009 707 700 809 1006 1016'],
 ['Capacity & costs','1009 1008 100 101 1006 707 700 809']
]
function processSet(l){
 let [name,ids,extra='']=focusSets[l.i-1],routes=ids.split(' ').map(i=>'S'+i),equipment=new Set([l.id,...extra.split(' ').filter(Boolean)])
 for(let k of routes)for(let id of [mill.S[k].a,mill.S[k].b])if(E[id])equipment.add(id)
 return {name,routes,equipment}
}
function focusControls(){
 const isLab=typeof lab!=='undefined'&&!!lab,used=isLab&&scope==='experiment'
 $('views').hidden=!isLab
 if(!isLab)return
 control('focus',used);control('context',scope==='area');control('whole',scope==='mill')
 const item=processSet(lab)
 if(used){
 $('area').insertAdjacentHTML('afterbegin',opt('focused',eid(lab.i)+' · '+item.name,true));$('area').value='focused'
 $('equip').innerHTML=[...item.equipment].map(id=>opt(id,tag(id)+' · '+E[id].name,selected===id)).join('')
 }
}
function processView(){
 if(!lab)return
 if(sideMode!=='lab'||selectedMode!==modelMode())return enterLab(lab.i,false)
 place('experiment',lab.id)
}
function focusText(){
 if(lab.i===13){const r=mode();return `<b>LP import ${fmt(r.imported)} t/h</b> · Gap ${fmt(r.gap)} t/h`}
 if(lab.i===16&&$('clock')&&sideMode==='lab')return `S700 · ${fmt(activeMass('S700'))} t/h · ${fmt(minute,1)} min`
 return `<b>${lab.line} · ${mill.S[lab.line].name}</b> · ${fmt(activeMass(lab.line))} t/h`
}
function flowDescription(){
 const set=processSet(lab),r=mode()
 let info=''
 if(lab.i===13){
 const demands=entries(mill.energy.lpUsers).map(([n,q])=>[n,/^DR-80[46]$/.test(n)?q*r.factor:q])
 const residual=r.lp-demands.reduce((a,[n,q])=>a+q,0)
 if(residual>1e-6)demands.push(['Water treatment',residual])
 info=`<div class="steamPanel"><div class="spread"><b>LP header · 6 bar(a)</b><span>t/h</span></div>
 <div class="steamBar" aria-hidden="true"><i style="width:${100*r.lpGiven/r.lp}%"></i><i style="width:${100*r.imported/r.lp}%"></i></div>
 <div class="spread"><span>Extraction</span><b>${fmt(r.lpGiven)}</b></div>
 <div class="spread"><span>Imported</span><b>${fmt(r.imported)}</b></div>
 <div class="spread"><span>Demand</span><b>${fmt(r.lp)}</b></div>
 <div class="spread"><span>Unused external supply</span><b>${fmt(Math.max(0,setting-r.imported))}</b></div>
 <p class="sub">The orange remainder shows unmet demand. Imported steam joins the LP header downstream of TG-1002. S1006 measures extraction alone.</p>
 <details><summary>Steam users &amp; headers</summary>
 <p>HP steam from BL-504 and BL-1001 enters TG-1002. The MP header supplies cooking and other duties at 13 bar(a). Exhaust flows to the condenser.</p>
 ${table(['Header','t/h'],[['HP supply',mill.energy.hp],['MP extraction',r.mpGiven],['LP extraction',r.lpGiven],['Exhaust',r.tail]].map(([n,q])=>tr([n,fmt(q)])))}
 ${table(['LP demand','t/h'],demands.map(([n,q])=>tr([n,fmt(q)])))}
 <p>The coloured links represent steam distribution schematically. They show demand destinations, with no assumed allocation of the shortfall to individual users. Grouped services have no individual 3D tie-in.</p></details></div>`
 }
 let caveat={4:'S202 stays at the requested feed. The chart compares the rate possible at fixed volume.',16:'S700 follows the replay. The stream table uses the selected steady operating state.',18:'S1009 is the running flow. The peak multiplier is applied only in the area calculation.',19:'The streams show Running. The area check uses Catch-up.',20:'The cost and streams use Running. The clarifier check uses Catch-up.'}[lab.i]||''
 return info+`<details><summary>Experiment streams · ${set.routes.length}</summary><p>${caveat} Select a stream to follow its direction in 3D.</p>
 ${table(['Stream','Service','t/h'],set.routes.map(k=>tr([btn('follow:'+k,k),mill.S[k].name,`<span id="q${k}">${fmt(activeMass(k))}</span>`])))}
 ${btn('focusTable','Compare in stream table')}</details>`
}
// Conceptual steam distribution outside the physical tie-ins. The overlays use the same depth buffer.
const steamLinks=[]
function headerPath(coords,color,rate,caption){
 const pts=coords.map(v=>vec(...v)),path=new T.CurvePath()
 for(let j=1;j<pts.length;j++)path.add(new T.LineCurve3(pts[j-1],pts[j]))
 const tube=new T.TubeGeometry(path,Math.max(16,Math.round(path.getLength()/1.4)),.87,8,false)
 const c=new T.Color(color),arr=new Float32Array(tube.attributes.position.count*3)
 for(let i=0;i<arr.length;i+=3)c.toArray(arr,i)
 tube.setAttribute('color',new T.BufferAttribute(arr,3));tube.computeBoundingBox()
 let mesh=new T.Mesh(tube,new T.MeshStandardMaterial({vertexColors:true,roughness:.63}));mesh.visible=false;root.add(mesh)
 steamLinks.push({mesh,path,rate,caption})
}
function makeSteam(){
 if(steamLinks.length)return
 const lp=0xbf5429,mp=0x7961b5,external=0x008977
 const LP=[-164,22,-187],MP=[-62,27,-187],tee=ties.S1006.userData.finish
 headerPath([tee,[tee[0],22,-187],LP],lp,r=>r.lpGiven,'LP')
 headerPath([[-236,22,-187],LP],external,r=>r.imported,'Import')
 let t=ties.S1015.userData.finish
 headerPath([t,[t[0],27,-187],MP,[-62,27,19],[-32,27,19]],mp,r=>r.mpGiven,'MP')
 // The trunk and consumer spurs show connections only. Flow allocation beyond the header is unspecified.
 headerPath([LP,[-164,22,-125],[-69,22,-125],[-69,22,92],[-154,22,92],[-154,22,115],[-154,11,115]],lp)
 headerPath([[-69,22,92],[-71,22,92],[-71,22,115],[-71,9.8,115]],lp)
 headerPath([[-69,22,-125],[197,22,-125],[197,22,-21],[197,16,-21]],lp)
 headerPath([[-20,22,-125],[-20,22,-54.5]],lp)
 headerPath([[-69,22,24.6833],[-81.1923,22,24.6833],ties.S200.userData.start],lp)
}
function updateSteam(enabled){
 if(enabled)makeSteam()
 for(const {mesh} of steamLinks)mesh.visible=enabled&&pipes
 $('steamKey').hidden=!enabled||!pipes
 if(enabled)$('steamKey').innerHTML=`<span>Steam schematic</span><b>LP ${fmt(mode().lpGiven)}</b><b>MP ${fmt(mode().mpGiven)}</b><b>Import ${fmt(mode().imported)}</b> t/h`
}
function flowSpeed(id){
 if(!id)return 1
 let ref=base.S[id].total
 return ref?Math.max(.25,Math.min(2.5,activeMass(id)/ref)):1
}
