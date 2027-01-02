function equipmentView(id){
 if(id.startsWith('TR-'))return vec(-.52,.54,1);
 if(id.startsWith('EL-'))return vec(1,.32,.46);
 if(id.startsWith('K-'))return vec(-.62,.42,1);
 if(id.startsWith('BK-'))return vec(-.66,.48,1);
 if(id==='P-103')return vec(-.68,.39,1);
 if(id==='HX-601')return vec(.36,.81,1);
 return vec(.48,.36,1)
}
const pipeViews={
 water:['Water inlet & tee',[-8,1.36,4.33],[.44,.47,1],5.6],
 gas:['Gas headers',[-8,3.69,-5.17],[-.45,.48,-1],6.5],
 cooling:['Cooling branches',[-2.6,3.45,.17],[.55,.61,1],5.45],
 feed:['Pump connections',[-19,1.37,4.56],[.69,.49,1],6.4],
 compression:['Compressor discharge',[11.1,2.51,4.74],[.38,.47,1],6.8],
 banks:['Bank transfer tees',[18.97,3.34,5.59],[-.59,.49,1],6.6],
 meter:['Delivery meter',[23.88,1.33,11.64],[.46,.41,1],8.5]
};
// Surface points on upward-facing triangles, verified by source/surface-check.cjs.
const equipmentPins={
 'RO-101':[-26.30566,3.35189,0.08],
 'TK-102':[-20,6.90299,1.21547],
 'P-103':[-19.53086,1.478,5.51387],
 'TR-201A':[-13,3.0985,-11],
 'EL-201A':[-13.80416,3.00686,0],
 'TR-201B':[-8,3.0985,-11],
 'EL-201B':[-8.80416,3.00686,0],
 'TR-201C':[-3,3.0985,-11],
 'EL-201C':[-3.80416,3.00686,0],
 'TR-201D':[2,3.0985,-11],
 'EL-201D':[1.19584,3.00686,0],
 'V-301':[8,7.7369,-3.93993],
 'DR-302':[12.72655,4.96189,-4],
 'AI-303':[17,2.5895,-4],
 'K-401':[9.982,3.375,3.04],
 'K-402':[15.982,3.375,3.04],
 'BK-501A':[23.9555,4.1805,-5],
 'BK-501B':[23.9555,4.1805,5],
 'FT-502':[23.77,2.15,11.34555],
 'HX-601':[-5.2777,3.36,-15.48823]
};
function touchesUnit(line,id){
 return line.from===id||line.to===id||
   (line.type==='Cooling'&&id.startsWith('EL-201')&&line.branches.some(b=>b.train===id.slice(-1)))
}
// Preserve the full physical header. Animate only between connected, active tees.
// Trains drop out in reverse letter order, leaving A at the far end of cooling.
function animatedPoints(g,link,trains){
 const points=link.pts.slice(),tap=id=>g.links.find(l=>l.id===id).pts;
 switch(link.id){
  case 'S105': points[points.length-1]=tap('W20'+trains)[0];break;
  case 'S210': points[0]=tap('H201').at(-1);break;
  case 'S211': points[0]=tap('O20'+trains).at(-1);break;
  case 'C601': points[points.length-1]=link.branches[0].pts[0];break;
  case 'C602': points[0]=link.branches[0].pts.at(-1);break;
 }
 return points
}
function makeView(g,onPick){
 const el=document.getElementById('view'),can=document.getElementById('scene'),flowEl=document.getElementById('dots'),ctx=flowEl.getContext('2d'),labels=document.getElementById('labels'),note=document.getElementById('note');
 const target=vec(),ray=new T.Raycaster();
 let rear=false,closeup=false,gpu,cpu,dir=vec(.53,.7,1),width=1,height=1,w,h,mode='all',key='',tags=true,pipes=true,flow=false,dirty=true,moving=false,pt={},last=0,phase=0,current,paths=[],visible=[],stopped=false;
 // Sample the rendered canvas immediately after drawing, before WebGL clears it.
 let sampled,inspectFrame=false,onSample=null,firstFrame=true,reason='';
 function capture(){
  if(!sampled){const c=document.createElement('canvas');c.width=144;c.height=96;sampled=c.getContext('2d',{willReadFrequently:true})}
  sampled.clearRect(0,0,144,96);sampled.drawImage(cpu?cpu.canvas:can,0,0,144,96);

  let pixels=sampled.getImageData(0,0,144,96).data,lo=255,hi=0,ink=0,gold=0;
  for(let i=0;i<pixels.length;i+=4){
   let y=(pixels[i]+pixels[i+1]+pixels[i+2])/3;
   if(y<lo)lo=y;if(y>hi)hi=y;if(y<198)ink++;
   if(pixels[i]>205&&pixels[i+1]>120&&pixels[i+1]<233&&pixels[i+2]<111)gold++
  }
  return {visible:hi-lo>20&&ink>8,ink,gold}
 }
 function backend(){
  if(!gpu)return 'Software 3D';
  const gl=gpu.getContext();let renderer='';
  try{let ext=gl.getExtension('WEBGL_debug_renderer_info');if(ext)renderer=String(gl.getParameter(ext.UNMASKED_RENDERER_WEBGL))}catch{}
  if(/swiftshader|software|llvmpipe|softpipe|lavapipe|microsoft basic|warp\b/i.test(renderer))return 'WebGL 2 · software';
  if(/nvidia|geforce|adreno|intel|radeon|apple (m|a|gpu)|mali|powervr|amd |xclipse/i.test(renderer))return 'WebGL 2 · GPU reported';
  return 'WebGL 2 · adapter unknown'
 }
 if(new URLSearchParams(location.search).has('device-check')&&parent!==window){
  window.runPlantCheck=async progress=>{
   if(inspectFrame)throw Error('Already running');
   const original={flow,tags,pipes},start=backend(),samples=[];
   inspectFrame=true;flow=true;tags=false;pipes=true;
   async function probe(label,angle,pitch){
    if(angle===undefined)fit();else if(angle===null)detail(label);else{const a=angle*Math.PI/180;fit(vec(Math.sin(a),pitch,Math.cos(a)))}
    let result=await new Promise((resolve,reject)=>{
     const id=setTimeout(()=>{onSample=null;reject(Error('Frame timeout. Keep the check on screen.'))},20000);
     onSample=data=>{clearTimeout(id);resolve(data)}
    });
    samples.push({label,engine:backend(),...result});progress(samples.length,label)
   }
   try{
    select('all');
    for(let p of [.42,1.1])for(let a=0;a<360;a+=15)await probe((p<1?'Low':'High')+' · '+a+'°',a,p);
    await probe('Top',0,1000);
    for(let id of Object.keys(g.units)){select('unit',id);await probe(id)}
    for(let i=0;i<4;i++){
     const tr='TR-201'+'ABCD'[i],dc='DC'+(i+1);
     select('unit',tr);rear=true;await probe(tr+' rear AC');
     select('line',dc);await probe(dc+' circuit')
    }
    for(let id of ['C601','C602']){select('line',id);for(let a of [0,90,180,270])await probe(id+' · '+a+'°',a,.74)}
    select('all');for(let label of Object.keys(pipeViews))await probe(label,null,0);
    const end=backend(),faults=samples.filter(t=>!t.visible).map(t=>t.label);
    return {version:'PEM-01 V1.0 R14',time:new Date().toISOString(),start,end,requested,reason,renderers:samples.reduce((r,s)=>{r[s.engine]=(r[s.engine]||0)+1;return r},{}),viewport:[innerWidth,innerHeight],scene:[width,height],buffer:[w,h],frames:samples.length,blank:faults,minimumInk:Math.min(...samples.map(s=>s.ink)),angles:49,equipment:20,feeders:4,circuits:4,cooling:8,connections:7}
   }finally{onSample=null;inspectFrame=false;flow=original.flow;tags=original.tags;pipes=original.pipes;select('all')}
  }
 }

 const params=new URLSearchParams(location.search),checking=params.has('device-check');
 const pickEngine=document.getElementById('engine'),status=document.getElementById('engineStatus');
 let requested=params.get('renderer'),engine,soft;
 if(!requested&&!checking)try{requested=localStorage.getItem('pem01-renderer')}catch{}
 if(!['auto','webgl','software'].includes(requested))requested='auto';
 function report(){
  const name=gpu?'WebGL 2':'Software 3D',description=backend();
  for(const el of document.querySelectorAll('.lightButton')){
   el.dataset.engine=name;el.querySelector('span').dataset.engine=name;el.setAttribute('aria-describedby','engineStatus')
  }
  status.textContent=reason?reason+' · Software 3D active':description;
  pickEngine.value=requested;
  document.getElementById('retryGL').hidden=!(reason&&requested!=='software')
 }
 function fallback(message){
  gpu=null;reason=message;
  if(!soft){
   const c=document.createElement('canvas');el.insertBefore(c,can);c.style.pointerEvents='none';
   c.setAttribute('aria-hidden','true');soft=c.getContext('2d')
  }
  cpu=soft;cpu.canvas.hidden=false;can.style.opacity=0;dirty=true;report()
 }
 function activate(choice,save=false){
  previewUntil=0;requested=choice;reason='';firstFrame=true;
  if(save&&!checking){
   try{localStorage.setItem('pem01-renderer',choice)}catch{}
   const url=new URL(location.href);url.searchParams.set('renderer',choice);
   try{history.replaceState(history.state,'',url.href)}catch{}
  }
  if(choice==='software')return fallback('');
  try{
   if(!engine){
    const gl=can.getContext('webgl2',{alpha:false,antialias:false,depth:false,stencil:false});
    if(!gl)return fallback('WebGL 2 unavailable');
    if(gl.isContextLost())return fallback('WebGL context lost');
    engine=createPemGL(gl,g)
   }
   gpu=engine;
   if(w&&h)gpu.setSize(w,h);
   if(soft)soft.canvas.hidden=true;
   cpu=null;can.style.opacity=1;dirty=true;report()
  }catch{engine=null;fallback('WebGL initialization failed')}
 }
 pickEngine.onchange=()=>activate(pickEngine.value,true);
 document.getElementById('retryGL').onclick=()=>activate(requested);
 can.addEventListener('webglcontextlost',e=>{
  e.preventDefault();engine=null;if(requested!=='software')fallback('WebGL context lost')
 });
 can.addEventListener('webglcontextrestored',()=>{engine=null;if(requested!=='software')activate(requested)});

 let pathTrains=0;
 function setRates(fn,trains){
  current=fn;
  if(pathTrains===trains)return;
  pathTrains=trains;paths=[];
  for(let link of g.links)for(let segment of [link,...link.branches]){
  const l=segment===link?link:{...link,pts:segment.pts,radius:segment.radius,share:segment.train};
  const pts=segment===link?animatedPoints(g,link,trains):segment.pts;
  let path=new T.CurvePath();for(let i=1;i<pts.length;i++)path.add(new T.LineCurve3(vec(...pts[i-1]),vec(...pts[i])));
  let len=path.getLength(),count=Math.ceil(len/3.2);
  for(let j=0;j<count;j++){const node={position:vec()};paths.push({l,path,len,count,node,j})}
  }
 }
 // Only camera input requests a short-lived preview. A held pointer at rest
 // should still resolve to inspection detail, even without another DOM event.
 let previewUntil=0,previewPixels=226000,renderTime=0,frames=0,hadFlow=false;
 const tagSizes=new Map();
 function preview(){
  if(cpu)previewUntil=-1
 }
 function adapt(ms){
  renderTime+=ms;
  if(++frames<7)return;
  const mean=renderTime/frames;
  if(mean>29)previewPixels=Math.max(96000,Math.round(previewPixels*.66));
  else if(mean<15)previewPixels=Math.min(420000,Math.round(previewPixels*1.28));
  renderTime=frames=0
 }
 let wasExpanded=false;
 function resize(){
  if(!el.clientWidth||!el.clientHeight)return;
  previewUntil=0;tagSizes.clear();
  width=el.clientWidth;height=el.clientHeight;let r=Math.min(Math.max(1.7,devicePixelRatio||1),2,Math.sqrt(3150000/(width*height)));w=Math.round(width*r);h=Math.round(height*r);
  if(gpu)try{gpu.setSize(w,h,false)}catch{fallback('WebGL resize failed')}
  else if(cpu){cpu.canvas.width=w;cpu.canvas.height=h}
  const expanded=document.body.classList.contains('enlarged');
  flowEl.width=w;flowEl.height=h;
  if(closeup)detail(closeup);
  else if((expanded||wasExpanded)&&['unit','line'].includes(mode))fit(camera.position.clone().sub(target).normalize());
  else fit();
  wasExpanded=expanded
 }
 function detail(which='stacks'){
  closeup=which;dirty=true;
  if(which==='stacks'){stackView(width,height,target);return}
  if(!pipes){pipes=true;select('all','',true)}
  const [name,point,dir,span]=pipeViews[which];
  target.set(...point);
  camera.position.copy(target).addScaledVector(vec(...dir).normalize(),1400);camera.lookAt(target);
  camera.zoom=scl*Math.min(width/(span*(width<height?.78:1)),height/(span*.63));frame(width,height);
  document.getElementById('area').value='joint-'+which
 }
 function fit(v){if(pipeViews[closeup])document.getElementById('area').value='';closeup=false;dir=v||(mode==='all'&&height>width?vec(1,.92,.24):mode==='unit'?(rear?vec(-.51,.43,-1):equipmentView(key)):mode==='line'?(key.startsWith('DC')?(width>height?vec(1,.76,.27):vec(.21,1.82,1)):vec(.15,1.8,1)):vec(.414,.65,1));if(visible.length){fitView(visible,width,height,dir.clone(),target);camera.zoom=Math.max(.68,Math.min(1,1-(mode==='all'?14:mode==='unit'&&width>height*1.8?18:49)/height,1-15/width));camera.updateProjectionMatrix();dirty=true}}
 // Keep the same equipment identity at every zoom level and on both renderers.
 const overviewTags=['TK-102','EL-201B','V-301','K-402','BK-501B','HX-601','RO-101','FT-502','DR-302'];
 const shortNames={'TK-102':'DI water','AI-303':'Product quality','FT-502':'Delivery meter','HX-601':'Cooling'};
 const tagButtons=new Map();
 function equipmentTag(id){
  if(!tagButtons.has(id)){
   const u=g.units[id],button=document.createElement('button');
   const code=document.createElement('strong'),name=document.createElement('span');
   code.textContent=id;
   name.textContent=shortNames[id]||u.name.replace('Transformer-rectifier','Rectifier');
   button.append(code,name);button.type='button';button.dataset.go='unit:'+id;
   button.title=id+' · '+u.name;
   tagButtons.set(id,button)
  }
  return tagButtons.get(id)
 }
 function drawLabels(){
  if(!tags||mode==='unit'||mode==='line'||pipeViews[closeup]){labels.replaceChildren();return}
  const ids=mode==='all'?overviewTags:Object.keys(g.units).filter(id=>g.units[id].obj.visible);
  // Batch measurements once per viewport. Orbit frames only update positions.
  const pending=ids.filter(id=>!tagSizes.has(id));
  if(pending.length){
   labels.append(...pending.map(equipmentTag));
   for(const id of pending){
    const l=equipmentTag(id);tagSizes.set(id,[l.offsetWidth,l.offsetHeight])
   }
  }
  const used=[],shown=new Set(),origin=labels.getBoundingClientRect();
  for(const el of [note,document.getElementById('legend'),document.getElementById('cue'),document.querySelector('#view .zoom')]){
   const r=el.getBoundingClientRect();
   if(r.width&&r.height)used.push([r.left-origin.left,r.top-origin.top,r.right-origin.left,r.bottom-origin.top])
  }
  for(const id of ids){
   const box=g.units[id].obj.geometry.boundingBox,p=box.getCenter(vec());
   const upper=vec(...equipmentPins[id]).project(camera),lower=p.setY(box.min.y).project(camera);
   const [ww,hh]=tagSizes.get(id);
   if(ww+12>width)continue;
   // Prefer the top. If crowded, move the caption clear of the equipment
   // and point up from below. Keep the leader aligned to the actual target.
   for(const [anchor,below,gap] of [[upper,false,13],[upper,false,hh+21],[lower,true,12],[lower,true,hh+20]]){
    const x=(1+anchor.x)*width/2,y=(1-anchor.y)*height/2;
    if(x<5||x>width-5||y<0||y>height)continue;

    const Y=below?y+gap:Math.max(6,y-hh-gap);
    if(Y+hh>height-6||(!below&&Y+hh>y+3))continue;
    // Slide a caption sideways before putting it below a different row of equipment.
    const centre=x-ww/2;
    const slots=[centre];
    for(const [a,b,c,d] of used){
     if(Y<d+6&&Y+hh+6>b)slots.push(a-ww-7,c+7)
    }
    const X=slots.map(t=>Math.min(width-ww-6,Math.max(6,t)))
     .sort((a,b)=>Math.abs(a-centre)-Math.abs(b-centre))
     .find(t=>x>=t+4&&x<=t+ww-4&&!used.some(([a,b,c,d])=>
      (t<c+6&&t+ww+6>a&&Y<d+6&&Y+hh+6>b)||
      (x>a-2&&x<c+2&&Math.min(y,Y)<d&&Math.max(y,Y+hh)>b)));
    if(X===undefined)continue;
    const l=equipmentTag(id);
    l.style.left=X+'px';l.style.top=Y+'px';
    l.classList.toggle('below',below);
    l.style.setProperty('--pin',Math.max(3,Math.min(ww-5,x-X-1))+'px');
    l.style.setProperty('--stem',Math.max(0,below?Y-y:y-Y-hh)+'px');
    if(!l.parentNode)labels.append(l);
    used.push([X,Y,X+ww,Y+hh],[x-1,Math.min(y,Y+hh),x+1,Math.max(y,Y)]);
    shown.add(l);break
   }
   if(width<520&&shown.size>=4)break
  }
  for(const l of [...labels.children])if(!shown.has(l))l.remove()
 }
 function select(m='all',id='',keep=false){
  previewUntil=0;
  if(!keep){closeup=false;rear=false}mode=m;key=id;let line=g.links.find(a=>a.id===id),unit=g.units[id],area=m==='area'?Number(id):0;
  for(let u of Object.values(g.units))u.obj.visible=m==='all'||m==='area'&&u.area===area||m==='unit'&&u.id===id||m==='line'&&touchesUnit(line,u.id);
  for(let l of g.links){l.obj.visible=m==='line'?l.id===id:pipes&&(m==='all'||area===2&&['S105','S210','S211','C601','C602'].includes(l.id)||m==='area'&&[l.from,l.to].every(t=>!g.units[t]||g.units[t].area===area)&&[l.from,l.to].some(t=>g.units[t]?.area===area));l.obj.material.emissive.setHex(m==='line'&&l.id===id?0xff6600:0)}
  for(let b of g.base)b.visible=m==='all';visible=g.items.filter(x=>x.visible);
  document.getElementById('area').value=pipeViews[closeup]?'joint-'+closeup:area||unit?.area||'';document.getElementById('pick').value=unit?id:'';
  document.getElementById('enlarge').hidden=m!=='unit'&&m!=='line';
  note.hidden=m==='all';note.textContent=unit?id+' · '+unit.name:line?id+' · '+line.name:document.getElementById('area').selectedOptions[0]?.text;
  document.getElementById('legend').hidden=m==='unit'||m==='line';
  for(let [k,v]of Object.entries({tags,pipes,flow}))document.getElementById(k).setAttribute('aria-pressed',v);
  if(!keep)fit();dirty=true
 }
 function orbit(dx,dy){let o=new T.Spherical().setFromVector3(camera.position.clone().sub(target));o.theta-=dx*.009;o.phi=T.MathUtils.clamp(o.phi-dy*.009,.015,1.55);camera.position.copy(target).add(vec().setFromSpherical(o));camera.lookAt(target);dirty=true}
 function zoom(f){camera.zoom=T.MathUtils.clamp(camera.zoom*f,.2,40);camera.updateProjectionMatrix();dirty=true}
 function pan(dx,dy){let q=vec(-dx,dy,0).multiplyScalar(scl/camera.zoom).applyQuaternion(camera.quaternion);camera.position.add(q);target.add(q);dirty=true}
 const gap=()=>{let [p,q]=Object.values(pt);return Math.hypot(p.x-q.x,p.y-q.y)};
 can.onpointerdown=e=>{can.setPointerCapture(e.pointerId);pt[e.pointerId]={x:e.clientX,y:e.clientY};moving=Object.keys(pt).length>1};
 can.onpointermove=e=>{let p=pt[e.pointerId];if(!p)return;let dx=e.clientX-p.x,dy=e.clientY-p.y;
  if(Object.keys(pt).length>1){let d=gap();p.x=e.clientX;p.y=e.clientY;if(d>3&&gap()>3){preview();zoom(gap()/d)}moving=true;return}
  if(!moving&&Math.hypot(dx,dy)<3)return;
  if(!dx&&!dy)return;preview();moving=true;if(e.shiftKey||e.buttons===2)pan(dx,dy);else orbit(dx,dy);p.x=e.clientX;p.y=e.clientY
 };
 can.onpointerup=e=>{if(!pt[e.pointerId])return;delete pt[e.pointerId];if(!moving&&e.button===0&&e.isPrimary!==false){
  let r=can.getBoundingClientRect();ray.setFromCamera({x:(e.clientX-r.x)/width*2-1,y:1-(e.clientY-r.y)/height*2},camera);
  let hit=ray.intersectObjects(visible.filter(m=>m.name!=='yard'),false)[0];if(hit&&hit.object.name!==key)onPick(hit.object.name)
 }if(!Object.keys(pt).length)moving=false};
 can.onlostpointercapture=e=>{if(pt[e.pointerId]){delete pt[e.pointerId];moving=!!Object.keys(pt).length;dirty=true}};can.onpointercancel=()=>{pt={};moving=false;dirty=true};can.oncontextmenu=e=>e.preventDefault();can.onwheel=e=>{e.preventDefault();preview();zoom(Math.exp(-e.deltaY*.0016))};
 can.onkeydown=e=>{let d={ArrowLeft:[16,0],ArrowRight:[-16,0],ArrowUp:[0,16],ArrowDown:[0,-16]}[e.key];if(d){e.preventDefault();preview();orbit(...d)}};
 function tick(now){
  requestAnimationFrame(tick);
  if(previewUntil>0&&performance.now()>=previewUntil){previewUntil=0;dirty=true}
  if(!el.clientWidth||!w||!current||(!dirty&&(!flow||now-last<45)))return;
  phase+=Math.min(.09,(now-last)/1000);last=now;camera.updateMatrixWorld();
  if(dirty){
   drawLabels();
   if(cpu){
    const quick=!!previewUntil&&!onSample,begin=performance.now();
    const r=quick?Math.min(1,1.2*width/w,Math.sqrt(previewPixels/(w*h))):1;
    const W=Math.max(1,Math.round(w*r)),H=Math.max(1,Math.round(h*r));
    if(cpu.canvas.width!==W||cpu.canvas.height!==H){cpu.canvas.width=W;cpu.canvas.height=H}
    cpu.putImageData(new ImageData(software(visible,W,H,quick),W,H),0,0);
    if(quick){
     const end=performance.now();
     adapt(end-begin);
     // Never expire a request before its first frame, even on throttled tabs.
     if(previewUntil===-1)previewUntil=end+165
    }else previewUntil=0
   }
  }
  if(flow||hadFlow)ctx.clearRect(0,0,w,h);
  hadFlow=flow;const dots=[];
  if(flow)for(let {l,path,len,count,node,j}of paths){
   let rate=current(l);node.visible=l.obj.visible&&Math.abs(rate)>1e-7;if(!node.visible)continue;
   let t=(phase/Math.max(4,len/1.7)+j/count)%1;node.position.copy(path.getPoint(rate<0?1-t:t));
   if(gpu){
     const p=node.position.clone().project(camera);
     if(Math.abs(p.x)<=1&&Math.abs(p.y)<=1)dots.push(p.x,p.y,p.z-(l.radius*1.65+.006)*2/(camera.far-camera.near),Math.max(2.5,Math.min(10,l.radius*1.65*w/width*camera.zoom/scl)))
    }else{let p=node.position.clone().project(camera),x=(p.x+1)*w/2,y=(1-p.y)*h/2;if(x<0||y<0||x>=w||y>=h)continue;
    const radius=Math.max(2.5,Math.min(10,l.radius*1.65*w/width*camera.zoom/scl));
    const near=p.z-(l.radius*1.65+.006)*2/(camera.far-camera.near);
    ctx.save();ctx.beginPath();
    for(let yy=Math.max(0,Math.floor(y-radius-1));yy<Math.min(h,y+radius+1);yy++){
     let start=-1;
     for(let xx=Math.max(0,Math.floor(x-radius-1));xx<=Math.min(w,Math.ceil(x+radius+1));xx++){
      const visible=xx<w&&xx<x+radius+1&&zbuf[Math.floor(yy*h0/h)*w0+Math.floor(xx*w0/w)]>=near;
      if(visible&&start<0)start=xx;
      if(!visible&&start>=0){ctx.rect(start,yy,xx-start,1);start=-1}
     }
    }
    ctx.clip();ctx.beginPath();ctx.arc(x,y,radius,0,Math.PI*2);ctx.fillStyle='#ffcd38';ctx.fill();ctx.strokeStyle='#704017';ctx.stroke();ctx.restore()}
  }
  let sample;
  if(gpu)try{
   gpu.render(visible,dirty,(firstFrame||onSample)?[]:dots);
   if(firstFrame||onSample){
    sample=capture();
    if(firstFrame&&!sample.visible&&visible.length&&w>130&&h>80){fallback('Empty WebGL frame');return}
    if(dots.length)gpu.render(visible,false,dots);
    firstFrame=false
   }
  }catch{fallback('WebGL draw failed');return}
  if(onSample){let done=onSample;onSample=null;done(sample||capture())}
  dirty=false
 }
 function lightingControls(){
  const find=id=>document.getElementById(id),panel=find('lightPanel'),triggers=[...document.querySelectorAll('.lightButton')],buttons=[...panel.querySelectorAll('[data-light]')];
  const hints={studio:'Deep shadows and bright steel edges',balanced:'Revision 5 lighting',daylight:'Warm sunlight from the opposite side',inspection:'Even light for fittings and labels'};
  const pref='pem01-lighting-v1';
  let owner,setting=Object.create(null),value='studio',timer;
  if(!inspectCheck())try{
   const data=JSON.parse(localStorage.getItem(pref));
   if(data&&Object.hasOwn(lightPresets,data.value)){
    value=data.value;
    for(const k of Object.keys(lightPresets)){
     const s=data.setting?.[k];
     if(s&&typeof s.cast==='boolean'&&Number.isFinite(s.ev)&&Math.abs(s.ev)<=1)setting[k]={cast:s.cast,ev:s.ev}
    }
   }
  }catch{}
  const query=new URLSearchParams(location.search),requested=query.get('lighting');
  if(!inspectCheck()&&requested&&Object.hasOwn(lightPresets,requested)){
   value=requested;
   const stops=Number(query.get('ev')),shade=query.get('shadows');
   setting[value]={ev:Number.isFinite(stops)&&Math.abs(stops)<=1?Math.round(stops*10)/10:0,cast:shade==='off'?false:shade==='on'?true:lightPresets[value].shadow}
  }
  function inspectCheck(){return checking}
  function remember(){
   if(inspectCheck())return;
   try{localStorage.setItem(pref,JSON.stringify({value,setting}))}catch{}
   const url=new URL(location.href);
   url.searchParams.set('lighting',value);
   if(ev)url.searchParams.set('ev',ev.toFixed(1));else url.searchParams.delete('ev');
   if(cast!==lightPresets[value].shadow)url.searchParams.set('shadows',cast?'on':'off');else url.searchParams.delete('shadows');
   try{history.replaceState(history.state,'',url.href)}catch{}
  }
  function apply(save=true){
   clearTimeout(timer);
   const p=lightPresets[value],custom=setting[value]||{cast:p.shadow,ev:0};
   setLight(value,custom.cast,custom.ev);
   dirty=true;
   for(const b of triggers){
    b.querySelector('span').textContent=p.name;b.title='Lighting · '+p.name;b.setAttribute('aria-label','Lighting · '+p.name)
   }
   for(const b of buttons)b.setAttribute('aria-pressed',String(b.dataset.light===value));
   find('lightHint').textContent=hints[value];find('cast').checked=cast;
   find('exposure').value=ev;find('lightLevel').textContent=(ev>0?'+':'')+ev.toFixed(1)+' EV';
   if(save)remember()
  }
  function hide(back=false){
   if(panel.hidden)return;
   panel.hidden=true;owner.setAttribute('aria-expanded','false');if(back)owner.focus({preventScroll:true})
  }
  function position(){
   const r=owner.getBoundingClientRect(),gap=7;
   panel.style.left=Math.min(innerWidth-panel.offsetWidth-gap,Math.max(gap,r.left))+'px';
   panel.style.top=Math.max(gap,Math.min(innerHeight-panel.offsetHeight-gap,r.bottom+gap+panel.offsetHeight<=innerHeight?r.bottom+gap:r.top-gap-panel.offsetHeight))+'px'
  }
  new ResizeObserver(()=>{if(!panel.hidden)position()}).observe(panel);
  for(const b of triggers)b.onclick=()=>{
   if(!panel.hidden)return hide();
   owner=b;b.setAttribute('aria-expanded','true');panel.hidden=false;position();
   buttons.find(t=>t.dataset.light===value).focus({preventScroll:true})
  };
  for(const b of buttons)b.onclick=()=>{
   value=b.dataset.light;apply();
   if(innerWidth<650||innerHeight<510)hide(true)
  };
  find('lightClose').onclick=()=>hide(true);
  find('lightReset').onclick=()=>{value='studio';setting=Object.create(null);apply()};
  find('cast').onchange=e=>{setting[value]={cast:e.target.checked,ev:+find('exposure').value};apply()};
  find('exposure').oninput=e=>{
   const next=+e.target.value;
   find('lightLevel').textContent=(next>0?'+':'')+next.toFixed(1)+' EV';
   clearTimeout(timer);
   setting[value]={ev:next,cast};const update=()=>apply();
   if(cpu)timer=setTimeout(update,95);else update()
  };
  find('exposure').onchange=()=>{if(timer){clearTimeout(timer);apply()}};
  function outside(e){
   if(!panel.hidden&&!panel.contains(e.target)&&!owner.contains(e.target))hide()
  }
  document.addEventListener('pointerdown',outside,true);document.addEventListener('focusin',outside);
  document.addEventListener('keydown',e=>{
   if(!panel.hidden&&e.key==='Escape'){e.preventDefault();e.stopImmediatePropagation();hide(true)}
  },true);
  window.addEventListener('resize',()=>hide());
  window.addEventListener('hashchange',()=>hide());
  find('toolbar').addEventListener('scroll',()=>hide());
  apply(false)
 }
 lightingControls();

 activate(requested);new ResizeObserver(resize).observe(el);resize();requestAnimationFrame(tick);
 return {select,setRates,get mode(){return mode},get key(){return key},get renderer(){return gpu?'WebGL':'Software 3D'},cmd(a,focus){if(a==='rear'){rear=true;return fit()}if(['fit','top','front','side'].includes(a))rear=false;if(a==='detail')return detail(focus);if(a==='plus'||a==='minus')return zoom(a==='plus'?1.25:.8);if(['fit','top','front','side'].includes(a))return fit(a==='fit'?null:a==='top'?vec(0,1,.001):a==='side'?vec(1,.04,0):vec(0,.04,1));if(a==='tags')tags=!tags;if(a==='flow')flow=!flow;if(a==='pipes'){pipes=!pipes;if(mode==='line'||mode==='unit')return select()}select(mode,key,true)}}
}
