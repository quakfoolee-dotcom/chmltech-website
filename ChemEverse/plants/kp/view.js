const $=id=>document.getElementById(id),entries=Object.entries,values=Object.values,btn=(cmd,label,cl='')=>`<button data-act="${cmd}" class="${cl}">${label}</button>`,opt=(id,label,active=false)=>`<option value="${id}" ${active?'selected':''}>${label}</option>`,
 tag=i=>E[i]?.tag||i,fmt=(n,d=2)=>n==null||!Number.isFinite(n)?'—':n.toLocaleString('en-CA',{minimumFractionDigits:d,maximumFractionDigits:d}),num=v=>fmt(v,Number.isInteger(v)?0:2)
let area=0,selected='203',stream='',scope='mill',showTags=true,pipes=true,flow=false,renderer,ctx,controls,canvas,dirty=true,moving=false,recoverTimer,dimW=1,dimH=1,scene=new T.Scene(),particles=[],curves=[],ratio=1,baseDir=vec(310,425,700),selectedMode=0,mill=compute({}),mode=()=>mill.v10.modes[selectedMode],viewPending=true,viewDir=baseDir
function activeMass(id){return id==='S700'&&lab?.i===16&&sideMode==='lab'&&$('clock')?mill.S.S700.total*Math.max(0,(minute-setting)/28.2):mass(id)}
const routeMesh={...lines,...ties},allUnits=values(units),view=$('view'),hitList=new Map([...entries(units),...entries(routeMesh)].map(([id,m])=>[m,id]))
function mass(id,r=mode(),m=mill){return r.mixes[id]?values(r.mixes[id]).reduce((a,b)=>a+b,0):m.S[id].total*(/^S[78]/.test(id)?r.factor:1)}
const flowCanvas=$('motion'),ink=flowCanvas.getContext('2d'),orb=new T.SphereGeometry(1,10,8),bead=new T.MeshBasicMaterial({color:0xffe457})
function createCanvas(noGL=false){
 canvas=document.createElement('canvas');canvas.tabIndex=0;canvas.setAttribute('aria-label','3D mill. Drag to rotate, pinch or scroll to zoom, use arrow keys to orbit.');$('surface').replaceChildren(canvas)
 try{if(noGL||!canvas.getContext('webgl2',{antialias:true,alpha:true}))throw Error('Use solid renderer')
 renderer=new T.WebGLRenderer({canvas,alpha:true,antialias:true});renderer.setPixelRatio(Math.min(1.65,devicePixelRatio));renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap;renderer.shadowMap.autoUpdate=false
 canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();switchBasic()},{once:true})}
 catch(e){renderer=null;if(noGL){ctx=canvas.getContext('2d',{alpha:false})}else{return createCanvas(true)}}
 controls=new geom.OrbitControls(camera,canvas);controls.minZoom=.18;controls.maxZoom=120;controls.maxPolarAngle=1.54;controls.zoomToCursor=true
 controls.addEventListener('change',()=>{dirty=true});controls.addEventListener('start',()=>{moving=true;clearTimeout(recoverTimer)});controls.addEventListener('end',()=>{recoverTimer=setTimeout(()=>{moving=false;dirty=true},130)})
 let start=null
 canvas.onpointerdown=e=>{start=e.button===0?[e.clientX,e.clientY]:null}
 canvas.onpointerup=e=>{if(start&&Math.hypot(start[0]-e.clientX,start[1]-e.clientY)<5){let a=canvas.getBoundingClientRect(),ray=new T.Raycaster();ray.setFromCamera({x:2*(e.clientX-a.x)/a.width-1,y:1-2*(e.clientY-a.y)/a.height},camera)
 let first=ray.intersectObjects(root.children.filter(o=>o.visible),false)[0],id=hitList.get(first?.object)
 if(id)pick(id)}start=null}
 canvas.onkeydown=e=>{if(!['ArrowRight','ArrowLeft','ArrowUp','ArrowDown','+','-'].includes(e.key))return;e.preventDefault();if(e.key.length===1)return zoom(e.key==='+'?1.25:.8);let p=new T.Spherical().setFromVector(camera.position.clone().sub(controls.target))
 p.theta+=e.key==='ArrowRight'?.15:e.key==='ArrowLeft'?-.15:0;p.phi=Math.max(.02,Math.min(1.53,p.phi+(e.key==='ArrowUp'?-.12:e.key==='ArrowDown'?.12:0)))
 camera.position.setFromSpherical(p).add(controls.target);controls.update();dirty=true}
}
function switchBasic(){let c=controls.target.clone();controls.dispose();createCanvas(true);controls.target.copy(c);controls.update();resizeView(false);vis()}
scene.add(root);let light=new T.DirectionalLight(0xfffaf1,2.2);light.position.set(-235,450,260);light.castShadow=true;Object.assign(light.shadow.camera,{left:-325,right:325,top:310,bottom:-310,far:1200});light.shadow.camera.updateProjectionMatrix();light.shadow.mapSize.set(2048,2048);light.shadow.bias=-.00022;light.shadow.normalBias=.12
scene.add(new T.HemisphereLight(0xf2fbff,0xbac9d1,2.15),light);createCanvas()
function zoom(x){camera.zoom=Math.min(120,Math.max(.18,camera.zoom*x));camera.updateProjectionMatrix();dirty=true}
function resizeView(refit=true){
 if(view.clientWidth<2||view.clientHeight<2)return
 dimW=view.clientWidth;dimH=view.clientHeight;ratio=Math.min(devicePixelRatio>1?1.65:1.32,Math.sqrt(2600000/(dimW*dimH)))
 if(renderer){if(canvas.width!==Math.floor(dimW*renderer.getPixelRatio())||canvas.height!==Math.floor(dimH*renderer.getPixelRatio()))renderer.setSize(dimW,dimH,false)}
 else{let w=Math.round(dimW*ratio),h=Math.round(dimH*ratio);if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h}
 flowCanvas.width=dimW;flowCanvas.height=dimH;frame(dimW,dimH);if(refit)viewPending=true;dirty=true
}
const control=(cmd,v)=>document.querySelector('[data-act="'+cmd+'"]')?.setAttribute('aria-pressed',v)
function vis(){
 const focused=scope==='experiment'&&lab?processSet(lab):null
 const s=mill.S[stream],single=scope==='unit',pair=scope==='trace'&&s
 for(let [id,m] of entries(units)){m.visible=focused?focused.equipment.has(id):single?id===selected:pair?id===s.a||id===s.b:!area||E[id].a===area;m.material.emissive.setHex(id===selected&&area?0x00261e:0)}
 for(let [id,m] of entries(routeMesh)){let v=mill.S[id],same=[E[v.a],E[v.b]].filter(Boolean).every(y=>y.a===area)
 m.visible=focused?pipes&&focused.routes.includes(id):!single&&(pair?id===stream:pipes&&(!area||same));m.material.emissive.setHex(pair&&id===stream?0xff6600:0)}
 for(let [key,mesh] of entries(layers))mesh.visible=!area&&!pair&&!single&&(['ground','frame'].includes(key)||key==='posts'&&pipes)
 $('area').innerHTML=A.map((a,i)=>opt(i,(i?i*100+' · ':'')+a,i===area)).join('')
 $('equip').innerHTML=opt('','Find equipment',!area)+values(E).map(e=>opt(e.id,e.tag+' · '+e.name,area&&selected===e.id)).join('')
 focusControls();updateSteam(!!focused&&lab.i===13)
 $('note').innerHTML=focused?focusText():pair?`<b>${stream} · ${s.name}</b> · ${fmt(activeMass(stream))} t/h<br>${tag(s.a)} to ${tag(s.b)}${ties[stream]?' · Boundary connection':''}`:single?E[selected].tag+' · '+E[selected].name:area?(sideMode==='lab'&&lab&&selected===lab.id?tag(selected)+' · '+lab.line+' · '+fmt(activeMass(lab.line))+' t/h':A[area]):''
 $('legend').hidden=!!pair||single||!!focused;control('labels',showTags);control('pipes',pipes);control('flow',flow)
 if(renderer)renderer.shadowMap.needsUpdate=true
 for(let p of particles)scene.remove(p);particles=[];curves=[]
 if(flow)for(let [id,o] of entries(routeMesh)){
 if(!o.visible||activeMass(id)<1e-6)continue
 let pts=paths[id]||[vec(...o.userData.start),vec(...o.userData.finish)]
 let path=new T.CurvePath();for(let i=1;i<pts.length;i++)path.add(new T.LineCurve3(pts[i-1],pts[i]))
 addMarkers(path,id)}
 if(flow)for(let link of steamLinks)if(link.mesh.visible&&link.rate&&link.rate(mode())>1e-6)addMarkers(link.path,link.caption)
 function addMarkers(path,id){
 let len=path.getLength(),count=Math.min(9,Math.ceil(len/40));if(!len)return
 for(let j=0;j<count;j++){let marker=new T.Mesh(orb,bead);marker.userData.marker=true;curves.push({id,path,len,t:j/count,marker});particles.push(marker);if(renderer)scene.add(marker)}}
 ink.clearRect(0,0,dimW,dimH);dirty=true
}
function traceDir(){if(scope==='experiment')return lab.i===13?vec(-220,535,485):lab.i===14?vec(80,300,-530):vec(145,365,620);const d=scope==='trace'&&({S506:[-1,3,0],S206:[0,1,.01],S301:[-1,.45,0],S305:[1,.45,0],S314:[.87,.45,-.5],S415:[1,.45,0],S502:[0,.45,-1],S509:[1,.45,0],S514:[0,1,.01],S601:[-1,.45,0],S619:[0,1,.01],S612:[0,1,.01],S806:[0,.45,-1],S810:[0,.45,-1],S813:[0,1,.01],S901:[0,1,.01],S903:[0,1,.01],S1010:[-1,.45,0],S1012:[0,1,.01],S1014:[-1,.45,0],S1001:[0,1,.01],S1015:[0,1,.01],S507:[0,1,.01],S1004:[0,.45,1],S409:[0,1,.01],S603:[0,.45,-1],S609:[0,1,.01],S905:[.87,.45,-.5],S807:[0,.45,1],S101:[0,.45,1],S308:[0,.45,-1],S411:[1,.45,0],S1003:[1,.45,0],S1009:[1,.45,0],S307:[-.87,.45,.5],S1006:[.87,.45,-.5],S1016:[.87,.45,-.5]})[stream];return d?vec(...d):scope==='mill'?baseDir:vec(280,320,620)}
function requestFit(dir){viewDir=dir||traceDir();viewPending=true;dirty=true}
function place(kind,id=selected,line=''){
 scope=kind;selected=String(id);stream=line;area=kind==='mill'?0:E[selected].a
 if(kind==='trace'||kind==='experiment')pipes=true
 vis();requestFit()
}
function drawTags(){
 $('labels').replaceChildren();if(!showTags||scope==='unit'||scope==='trace')return
 let spots=[],ids=area?[selected,...Object.keys(units).filter(id=>id!==selected)]:['203','504','804','1005','607','104','304','405','702','902']
 for(let id of ids){let m=units[id];if(!m.visible)continue
 let box=m.geometry.boundingBox,v=box.getCenter(vec());v.y=box.max.y;v.project(camera)
 let x=(1+v.x)*dimW/2,y=(1-v.y)*dimH/2,label=area?tag(id):A[E[id].a],hw=label.length*3.55+10
 if(x<0||x>dimW||y<-5||y>dimH-5)continue
 let left=Math.min(dimW-hw-5,Math.max(hw+5,x)),Y=y-12
 for(let c=0;c<3&&spots.some(([a,b,w])=>Math.abs(a-left)<hw+w+4&&Math.abs(b-Y)<31);c++)Y-=32
 if(scope==='experiment'&&id===selected&&dimH<360){
 if(Y<30||Y<55&&left<260)Y=60
 if(left+hw>dimW-54&&Y<150)left=dimW-55-hw
}
 if(Y<30||Y<55&&left<260&&area||left+hw>dimW-54&&Y<150||spots.some(([a,b,w])=>Math.abs(a-left)<hw+w+4&&Math.abs(b-Y)<31))continue
 spots.push([left,Y,hw]);let q=document.createElement('button');q.className=id===selected&&area?'active':'';q.style.cssText=`left:${left}px;top:${Y}px;--stem:${y-Y}px`;q.textContent=label;q.dataset.act=area?'unit:'+id:'area:'+E[id].a;$('labels').append(q)}
}
let last=0;const motionPhase=new Map()
function applyFit(){
 if(viewPending){viewPending=false;fitView(scope==="trace"&&ties[stream]?[{geometry:{boundingBox:ties[stream].geometry.boundingBox.clone().expandByScalar(2.6)}}]:root.children.filter(o=>o.visible),dimW,dimH,viewDir.clone(),controls.target);
 if(scope==='unit'){camera.zoom=Math.max(.54,Math.min(1-70/dimH,1-70/dimW));camera.updateProjectionMatrix()}
 if(scope==='experiment'){let k=Math.min(.36,dimH<330?44/dimH:60/dimH);camera.zoom=1-k;camera.updateProjectionMatrix()}
 controls.update();dirty=true}
}
function animate(now){
 requestAnimationFrame(animate);if($('workspace').hidden||!dimW)return
 applyFit()
 let anim=flow&&now-last>50;if(!dirty&&!anim)return
 camera.updateMatrixWorld()
 if(dirty){drawTags();if(!renderer){let w=canvas.width,h=canvas.height;ctx.putImageData(new ImageData(software(root.children,w,h,moving),w,h),0,0)}}
 if(flow){let dt=Math.min(.12,(now-last)/1000);last=now;let ticked=new Set();ink.clearRect(0,0,dimW,dimH);let px=scl/camera.zoom
 for(let {id,path,len,t,marker} of curves){
 if(!ticked.has(id)){ticked.add(id);let speed=mill.S[id]?flowSpeed(id):id==='Import'?.4+mode().imported/70:1
 motionPhase.set(id,((motionPhase.get(id)||0)+dt*Math.min(.22,Math.min(.14,6/len)*speed))%1)}
 let u=(t+motionPhase.get(id))%1;path.getPoint(u,marker.position);marker.scale.setScalar(px*3.6)
 if(!renderer){let p=marker.position.clone().project(camera),x=(1+p.x)*dimW/2,y=(1-p.y)*dimH/2,xx=Math.round(x*canvas.width/dimW),yy=Math.round(y*canvas.height/dimH)
 if(xx<0||xx>=canvas.width||yy<0||yy>=canvas.height||p.z-2*Math.max(.48,px*3.6)/5000>zbuf[yy*canvas.width+xx])continue
 ink.fillStyle='#ffdb42';ink.strokeStyle='#624108';ink.beginPath();ink.arc(x,y,3.3,0,Math.PI*2);ink.fill();ink.stroke()}
 }}
 if(renderer)try{renderer.render(scene,camera)}catch(e){switchBasic();return}
 $('loading').hidden=true;dirty=false
}
new ResizeObserver(()=>resizeView()).observe(view);resizeView();vis();requestAnimationFrame(animate)
