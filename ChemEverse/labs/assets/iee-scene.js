// Renderer and mesh primitives adapted from the supplied H-301 V3.2.1. Illustrative scale.
function mountBench(host,lab,register,select,initial){
const PI=Math.PI;let canvas=host.querySelector('canvas');const hud=host.querySelector('.glass'),readouts=host.querySelector('.labels')
let selected=Number.isInteger(initial?.selected)&&initial.selected>=0&&initial.selected<5?initial.selected:0,selectedPart='',cutaway=false,night=false,exploded=false,isolate=false,frame=true,labels=true,info=initial??{},zoom=1,pan=false,dead=false,rr=0,ctx=null
let gl=null,program=null,buffer=null,rendererIssue=''
function fallback(reason){
 rendererIssue=reason
 if(gl){
  const old=gl
  canvas.removeEventListener?.('webglcontextlost',onLost)
  const fresh=canvas.cloneNode(false)
  canvas.replaceWith(fresh);canvas=fresh
  if(!old.isContextLost())old.getExtension('WEBGL_lose_context')?.loseContext()
 }
 gl=null;program=buffer=null
 ctx=canvas.getContext('2d')
}
function onLost(){
 if(dead||!gl)return
 fallback('WebGL context lost. The run continues in Canvas 3D.')
 const label=host.querySelector('#engine')
 if(label){label.textContent='Canvas 3D';label.title=rendererIssue}
 redraw()
}
let vertices=[],groups=[],objects=[],paths=[],tags=[],hits=[],mixVolumes=[];
let group=null,dirty=true;
const A=(a,b)=>a.map((v,i)=>v+b[i]);
const B=(a,b)=>a.map((v,i)=>v-b[i]);
const K=(a,t)=>a.map(v=>v*t);
const norm=a=>K(a,1/(Math.hypot(...a)||1));
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],
 a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const mid=(a,b)=>K(A(a,b),.5);
const lerp=(a,b,t)=>A(a,K(B(b,a),t));
const color=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16)/255);
const STEEL="#b6c5ce",DARK="#496172",BRASS="#b98743",
 BLUE="#277fa9",MOTOR="#267e73",YELLOW="#e7ac2a",BLACK="#253c49";
let W=900,H=500,S=80;
let camera;

let pointers=new Map(),gesture=null;

const reduced=matchMedia("(prefers-reduced-motion: reduce)").matches;
function initGL(){
 try{
  gl=canvas.getContext("webgl",{antialias:true,alpha:true,stencil:true,preserveDrawingBuffer:true});
  if(!gl)throw Error("WebGL unavailable in this browser. Using Canvas 3D.");
  canvas.addEventListener?.("webglcontextlost",onLost);
  function shader(type,source){
   const s=gl.createShader(type);gl.shaderSource(s,source);gl.compileShader(s);
   if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));
   return s;
  }
  const vs=shader(gl.VERTEX_SHADER,`
  attribute vec3 pos;
  attribute vec3 nor;
  attribute vec3 col;
  uniform vec3 target;
  uniform vec2 angles;
  uniform vec2 factor;
  uniform vec2 offset;
  uniform vec3 shift;
  uniform vec4 spin;
  uniform vec3 pulse;

  uniform float outline;
  uniform float shadow;
  varying vec3 N;
  varying vec3 C;
  varying vec3 P;
  void main(){
   vec3 p=pos;
   vec3 n=nor;
   if(spin.z!=0.0 || spin.w!=0.0){
    mat2 rotor=mat2(spin.z,spin.w,-spin.w,spin.z);
    p.xz=spin.xy+rotor*(p.xz-spin.xy);
    n.xz=rotor*n.xz;
   }
   p.y+=pulse.x-(p.y-0.697)*pulse.y;
   p+=shift+normalize(n)*outline;
   P=p;
   if(shadow>0.5){
    p.x+=p.y*0.23;
    p.z-=p.y*0.18;
    p.y=0.004;
   }
   p-=target;
   float c=cos(angles.x),s=sin(angles.x);
   float x=c*p.x-s*p.z;
   float z=s*p.x+c*p.z;
   float y=cos(angles.y)*p.y-sin(angles.y)*z;
   float depth=sin(angles.y)*p.y+cos(angles.y)*z;
   gl_Position=vec4(x*factor.x+offset.x,y*factor.y+offset.y,-depth/45.0,1.0);
   N=n;C=mix(col,vec3(1.0,0.25,0.025),pulse.z);
  }`);
  const fs=shader(gl.FRAGMENT_SHADER,`
  precision highp float;
  varying vec3 N;
  varying vec3 C;
  varying vec3 P;
  uniform vec2 angles;
  uniform float metal;
  uniform float alpha;
  uniform float highlight;
  uniform float night;
  uniform float shadow;

  uniform float outline;
  void main(){
   if(outline>0.0){gl_FragColor=vec4(0.93,0.47,0.08,1.0);return;}
   if(shadow>0.5){gl_FragColor=vec4(0.08,0.15,0.21,0.20);return;}
   vec3 n=normalize(N);
   vec3 v=normalize(vec3(sin(angles.x)*cos(angles.y),
    sin(angles.y),cos(angles.x)*cos(angles.y)));
   if(dot(n,v)<0.0)n=-n;
   vec3 l=normalize(vec3(-0.38,0.87,0.62));
   vec3 l2=normalize(vec3(0.71,0.32,-0.44));
   float diff=max(dot(n,l),0.0);
   float fill=max(dot(n,l2),0.0);
   vec3 h=normalize(l+v);
   float spec=pow(max(dot(n,h),0.0),mix(20.0,75.0,metal));
   float rim=pow(1.0-max(dot(n,v),0.0),3.0);
   vec3 refl=reflect(-v,n);
   float strip=pow(max(0.0,1.0-abs(refl.y-0.45)*5.0),3.0);
   vec3 base=C*(0.46+0.51*diff+0.17*fill);
   base+=vec3(0.85,0.93,1.0)*(spec*(0.12+metal*0.50)+rim*0.13+strip*metal*0.18);
   base=mix(base,base*vec3(0.66,0.79,0.94),night);
   base+=highlight*0.07;
   gl_FragColor=vec4(base,alpha);
  }`);
  program=gl.createProgram();
  gl.attachShader(program,vs);gl.attachShader(program,fs);
  gl.linkProgram(program);
  if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program));
  gl.useProgram(program);
  buffer=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buffer);
  ["pos","nor","col"].forEach((name,i)=>{
   const a=gl.getAttribLocation(program,name);
   gl.enableVertexAttribArray(a);
   gl.vertexAttribPointer(a,3,gl.FLOAT,false,36,i*12);
  });
  gl.enable(gl.DEPTH_TEST);
  gl.enable(gl.BLEND);
  gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA);
 }catch(e){
  fallback(e.message||'WebGL initialization failed')
 }
}
function begin(tag,layer="equipment",metal=.5,alpha=1,part="",shift=[0,0,0]){
 group={tag,layer,metal,alpha,part,shift,start:vertices.length/9,count:0};
 groups.push(group);
}
function vertex(p,n,c){

 vertices.push(...p,...n,...c);group.count++;
}
function triangle(a,b,c,n,col){
 vertex(a,n,col);vertex(b,n,col);vertex(c,n,col);
}
function quad(a,b,c,d,col){
 const n=norm(cross(B(b,a),B(c,a))),rgb=color(col);
 triangle(a,b,c,n,rgb);triangle(a,c,d,n,rgb);
}
function box(p,size,col){
 const v=[];
 for(const y of [-1,1])for(const z of [-1,1])for(const x of [-1,1])
  v.push(A(p,[x*size[0]/2,y*size[1]/2,z*size[2]/2]));
 const faces=[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]];
 faces.forEach(f=>quad(...f.map(i=>v[i]),col));
 objects.push({p,size,col,group});
}
function cylinder(a,b,r,col,n=36,r2=r){
 const axis=B(b,a),length=Math.hypot(...axis);
 if(length<1e-8)return;
 const u=norm(axis);
 const v=norm(cross(u,Math.abs(u[1])<.9?[0,1,0]:[1,0,0]));
 const w=cross(u,v),rgb=color(col);
 const radial=t=>A(K(v,Math.cos(t)),K(w,Math.sin(t)));
 for(let i=0;i<n;i++){
  const m=radial(i*2*PI/n),k=radial((i+1)*2*PI/n);
  const nm=norm(A(m,K(u,(r-r2)/length)));
  const nk=norm(A(k,K(u,(r-r2)/length)));
  const p=A(a,K(m,r)),q=A(a,K(k,r));
  const s=A(b,K(k,r2)),t=A(b,K(m,r2));
  vertex(p,nm,rgb);vertex(q,nk,rgb);vertex(s,nk,rgb);
  vertex(p,nm,rgb);vertex(s,nk,rgb);vertex(t,nm,rgb);
  triangle(a,q,p,K(u,-1),rgb);triangle(b,t,s,u,rgb);
 }
 objects.push({a,b,r,col,group});
}
function tube(points,r,col,n=20){
 if(points.length<2)return;
 const rings=[],rgb=color(col);
 let previous=null;
 for(let i=0;i<points.length;i++){
  const u=norm(B(points[Math.min(i+1,points.length-1)],points[Math.max(i-1,0)]));
  let v=previous?norm(B(previous,K(u,u.reduce((s,x,j)=>s+x*previous[j],0)))):
  norm(cross(u,Math.abs(u[1])<.9?[0,1,0]:[1,0,0]));
  if(Math.hypot(...v)<.5)v=norm(cross(u,[0,0,1]));
  const w=cross(u,v);
  previous=v;
  const ring=[];
  for(let j=0;j<n;j++){
   const t=j*2*PI/n;
   const normal=A(K(v,Math.cos(t)),K(w,Math.sin(t)));
   ring.push({p:A(points[i],K(normal,r)),n:normal});
  }
  rings.push(ring);
 }
 for(let i=0;i<rings.length-1;i++){
  for(let j=0;j<n;j++){
   const k=(j+1)%n;
   const a=rings[i][j],b=rings[i][k],c=rings[i+1][k],d=rings[i+1][j];
   for(const v of [a,b,c,a,c,d])vertex(v.p,v.n,rgb);
  }
  objects.push({a:points[i],b:points[i+1],r,col,group});
 }
}
function route(points,r,col,flow=false){
 const p=[points[0]];
 for(let i=1;i<points.length-1;i++){
  const a=points[i-1],b=points[i],c=points[i+1];
  const l1=Math.hypot(...B(b,a)),l2=Math.hypot(...B(c,b));
  if(l1<1e-8||l2<1e-8)continue;
  const dist=Math.min(r*3,l1*.38,l2*.38);
  const start=lerp(b,a,dist/l1),end=lerp(b,c,dist/l2);
  p.push(start);
  for(let j=1;j<=5;j++){
   const t=j/5;
   p.push(A(A(K(start,(1-t)**2),K(b,2*t*(1-t))),K(end,t*t)));
  }
 }
 p.push(points.at(-1));tube(p,r,col,r<.015?8:16);
 if(flow)paths.push(p);
}
function ring(p,R,r,col,axis="y",count=32){
 const pts=[];
 for(let i=0;i<=count;i++){
  const t=2*PI*i/count;
  pts.push(axis==="y"?A(p,[R*Math.cos(t),0,R*Math.sin(t)]):
   axis==="x"?A(p,[0,R*Math.cos(t),R*Math.sin(t)]):
   A(p,[R*Math.cos(t),R*Math.sin(t),0]));
 }
 tube(pts,r,col,8);
}
function flange(x,y,z,r){
 for(const dx of [-.013,.013])
  cylinder([x+dx-.006,y,z],[x+dx+.006,y,z],r*1.9,STEEL,24);
 cylinder([x-.007,y,z],[x+.007,y,z],r*1.58,BLACK);
 for(let i=0;i<6;i++){
  const t=i*PI/3,yy=y+r*1.5*Math.cos(t),zz=z+r*1.5*Math.sin(t);
  cylinder([x-.027,yy,zz],[x+.027,yy,zz],.0035,DARK,6);
  cylinder([x-.03,yy,zz],[x-.022,yy,zz],.005,STEEL,6);
 }
}
function bolt(p,axis=[0,1,0],r=.007){
 cylinder(p,A(p,K(axis,.012)),r,STEEL,6);
}
function project(p){
 const a=B(p,camera.target);
 const x=a[0]*Math.cos(camera.yaw)-a[2]*Math.sin(camera.yaw);
 const z=a[0]*Math.sin(camera.yaw)+a[2]*Math.cos(camera.yaw);
 return[W/2+camera.px+x*S,
 H/2+camera.py-(a[1]*Math.cos(camera.pitch)-z*Math.sin(camera.pitch))*S,
 a[1]*Math.sin(camera.pitch)+z*Math.cos(camera.pitch)];
}

function visible(o){return !(isolate&&o.tag!==selected||!frame&&o.layer==='frame'||cutaway&&o.part==='Cover')}
// Signal colours use each stage's simulated concentration, independent of
// arrow speed and shaft motion. Preserve the blind case and the closed branch.
let strokeStart=null,strokeElapsed=0,stroke=info.injection?1:0,phase=0,paintTime=0
function advanceMotion(now){
 if(strokeStart!==null){
  if(lab===21&&!info.pfr){
   if(info.running)strokeElapsed+=Math.min(80,Math.max(0,now-paintTime))
   stroke=clamp(strokeElapsed/720,0,1)
  }else stroke=clamp((now-strokeStart)/720,0,1)
  if(stroke>=1)strokeStart=null
 }
 if(info.running&&!reduced)phase+=Math.min(80,Math.max(0,now-paintTime))*.0037
 paintTime=now
}
let plugAt=null
function plugTime(){
 return info.pfr&&info.injection&&Number.isFinite(info.minutes)&&info.tau>0?info.minutes/info.tau:-1
}
// Evaluate the same distance-dependent first-passage distribution used by
// the virtual ports. A single sample colours all 180 centreline sections,
// even when WebGL redraws the flow arrows several times between readings.
let dyeOwner=null
const dyeCache=new Map()
function dispersedDye(f){
 if(typeof info.profile!=='function')return 0
 if(dyeOwner!==info){
  dyeOwner=info
  dyeCache.clear()
 }
 const z=clamp(f,1e-7,1)
 if(dyeCache.has(z))return dyeCache.get(z)
 const sample=info.profile(z)
 // Dimensionless pulse intensity τE on a compressive colour scale. In step
 // mode C/C0 already spans [0,1]. Neither is affected by detector noise.
 const dye=info.step?sample.step:-Math.expm1(-.85*info.tau*sample.density)
 const value=Number.isFinite(dye)?clamp(dye,0,1):0
 // Do not accumulate moving arrow positions in the cache.
 if(dyeCache.size<256)dyeCache.set(z,value)
 return value
}
function plugDye(f){
 const u=plugTime()
 if(u<0)return 0
 if(info.pe>0)return dispersedDye(f)
 if(info.step)return f<=u?1:0
 // Finite width for visibility only. The model defines the arrival time.
 return u<=1?clamp(1-Math.abs(u-f)/.023,0,1):0
}
function cstrInlet(id){
 if(!info.tracerFrame||info.concealed||!info.injection)return null
 if(id===-5&&!(info.qMain>0)||id===-6&&!(info.qFast>0))return null
 if(info.step)return 1
 // An ideal pulse has zero line holdup. This short schematic sequence
 // shows its split only; first-zone mixing is instantaneous in the model.
 const u=info.minutes/.10
 if(u<0||u>=1)return null
 if(id===-4)return u<1/3?3*u:null
 if(id===-5||id===-6)return u>=1/3?(3*u-1)/2:null
 return null
}
function cstrTint(id){
 if(!info.tracerFrame||info.concealed||!info.injection)return 0
 if(id<=-4)return cstrInlet(id)===null?0:1
 const s=info.tracerFrame.strength
 return id===-2?s.out:id===-1?(info.qFast>0?s.fast:0):s.stages[id]||0
}
function tint(id){
 if(id===undefined||!info.injection)return 0
 if(lab===21&&!info.pfr)return cstrTint(id)
 if(typeof id==='object')return plugDye((id.a+id.b)*.5)
 if(id===-2&&info.pfr&&info.pe>0)return plugDye(1)
 if(id===-3&&info.step)return 1
 if(id===-3)return strokeStart!==null?Math.sin(stroke*PI):0
 const concentration=id===-2?info.outSignal:id===-1?(info.fast===0?0:info.fastSignal):info.stageSignals?.[id]
 return Number.isFinite(concentration)&&concentration>0?(info.step?clamp(concentration,0,1):1-Math.exp(-18*concentration)):0
}
const uniforms=new Map()
function drawGL(){
 if(!gl)return;
 const k=Math.min(devicePixelRatio||1,2);
 const ww=Math.round(W*k),hh=Math.round(H*k);
 if(canvas.width!==ww||canvas.height!==hh){
  canvas.width=ww;canvas.height=hh;
 }
 gl.viewport(0,0,ww,hh);
 gl.clearColor(0,0,0,0);
 gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT|gl.STENCIL_BUFFER_BIT);
 gl.useProgram(program);
 const location=name=>{if(!uniforms.has(name))uniforms.set(name,gl.getUniformLocation(program,name));return uniforms.get(name)}
 gl.uniform3fv(location("target"),camera.target);
 gl.uniform2f(location("angles"),camera.yaw,camera.pitch);
 gl.uniform2f(location("factor"),2*S/W,2*S/H);
 gl.uniform2f(location("offset"),2*camera.px/W,-2*camera.py/H);
 gl.uniform1f(location("night"),night?1:0);
 gl.uniform1f(location("outline"),0);
 function draw(o,shadow=false){
  if(!visible(o)||!o.count)return;
  if(lab===21){
   if(o.rotor)gl.uniform4f(location("spin"),...o.rotor,Math.cos(phase),Math.sin(phase))
   else gl.uniform4f(location("spin"),0,0,0,0)
   gl.uniform3f(location("pulse"),o.layer==='piston'?-.210*stroke:0,o.layer==='dose'?.946*stroke:0,tint(o.signal))
  }
  gl.uniform3fv(location("shift"),exploded?o.shift:[0,0,0]);
  gl.uniform1f(location("metal"),o.metal);
  gl.uniform1f(location("alpha"),o.alpha+(o.alpha<1?.32*tint(o.signal):0));
  gl.uniform1f(location("shadow"),shadow?1:0);
  gl.uniform1f(location("highlight"),
   selectedPart?Number(o.part===selectedPart):Number(o.tag===selected));
  gl.drawArrays(gl.TRIANGLES,o.start,o.count);
 }
 gl.depthMask(true);
 groups.filter(o=>o.layer==="room").forEach(o=>draw(o));
 if(frame&&!night){
  gl.depthMask(false);
  gl.enable(gl.STENCIL_TEST);gl.stencilFunc(gl.EQUAL,0,255);gl.stencilOp(gl.KEEP,gl.KEEP,gl.INCR);groups.filter(o=>o.layer!=="room"&&o.alpha===1).forEach(o=>draw(o,true));gl.disable(gl.STENCIL_TEST);
  gl.depthMask(true);
 }
 groups.filter(o=>o.layer!=="room"&&o.alpha===1).forEach(o=>draw(o));
 gl.depthMask(false);
 groups.filter(o=>o.alpha<1).forEach(o=>draw(o));
 const pick=groups.filter(o=>selectedPart?o.part===selectedPart:o.tag===selected);
 if(pick.length){
  gl.clear(gl.STENCIL_BUFFER_BIT);gl.enable(gl.STENCIL_TEST);gl.disable(gl.DEPTH_TEST);
  gl.stencilFunc(gl.ALWAYS,1,255);gl.stencilOp(gl.REPLACE,gl.REPLACE,gl.REPLACE);
  gl.colorMask(false,false,false,false);pick.forEach(o=>draw(o));gl.colorMask(true,true,true,true);
  gl.stencilFunc(gl.NOTEQUAL,1,255);gl.stencilOp(gl.KEEP,gl.KEEP,gl.KEEP);
  gl.uniform1f(location("outline"),2.5/S);pick.forEach(o=>draw(o));
  gl.uniform1f(location("outline"),0);gl.disable(gl.STENCIL_TEST);gl.enable(gl.DEPTH_TEST);
 }
 gl.depthMask(true);
}

const navy='#193853',water='#15a6ba',orange='#f37a26',red='#c64728',enamel='#f2f6f8',blue='#2159b6',wire='#38434f',teal='#168c80'
const c=cylinder,b=box,t=route,V=(x,y,z,h,w,col)=>c([x,y,z],[x,y+h,z],w,col,24),
 X=(x,y,z,len,r,col)=>c([x,y,z],[x+len,y,z],r,col,20),Z=(x,y,z,len,r,col)=>c([x,y,z],[x,y,z+len],r,col,24)
const anchors=[],displays=[],add=(i,x,y,z,offset=-1)=>{anchors[i]={p:[x,y,z],offset};begin(i)}
const shifts={
 21:[[-.135,0,.015],[0,-.03,.108],[0,.125,-.065],[.127,.018,.06],[.1,.072,.07]],
 22:[[-.089,.065,0],[-.08,0,0],[.08,0,0],[-.08,.111,.072],[.08,.111,.072]],
 23:[[-.117,0,0],[0,0,.1],[.096,.055,0],[.096,-.055,0],[0,.123,.025]],
 24:[[-.104,0,0],[0,0,.173],[.02,.104,.032],[.054,.113,.031],[.052,-.048,.18]]
}[lab]
const offset=i=>shifts[i]||[0,0,0]
const tagPosition=(p,i)=>project(exploded?A(p,offset(i)):p)
function build(){
 groups=[];objects=[];vertices=[];paths=[];mixVolumes=[];displays.length=0
 begin(-2,'frame',.4)
 if(lab===21){
  b([0,.081,0],[3.69,.055,1.1],'#dae4eb');b([0,.049,0],[3.71,.025,1.12],navy)
  for(let x of [-1.68,1.68])for(let z of [-.44,.44])V(x,0,z,.05,.057,DARK)
  for(let x of [-1.8,1.8])for(let z of [-.51,.51])bolt([x,.109,z],undefined,.009)
 }else{
 b([0,.081,0],[2.68,.055,.92],'#dae4eb');b([0,.049,0],[2.7,.025,.94],navy)
 for(let x of [-1.23,1.23])for(let z of [-.38,.38])V(x,0,z,.05,.057,DARK)
 for(let x of [-1.29,1.29])for(let z of [-.425,.425])bolt([x,.109,z],undefined,.009)
 }
 // Front panel displays are projected onto the corresponding 3D housings.
 const screen=(x,y,z,w,h,channel)=>{
   b([x,y,z],[w,h,.048],navy)
   b([x,y,z+.024],[w*.92,h*.82,.008],BLACK)
   displays.push({p:[x,y,z+.031],w:w*.85,id:group.tag,channel})
 }
 const upright=(x,z,y,w=.023)=>{
   b([x,.108+(y-.108)/2,z],[w,y-.108,w],STEEL)
   b([x,.122,z],[w*2.3,.023,w*2.3],DARK)
 }
 // These scaled geometries illustrate equipment and measurement locations.
 const copper='#c9773b',aqua='#2bafa9',hot='#d9572b',cold='#1786aa',grey='#a3b8ca',ice='#d8eaf1',gold='#daa826',glass='#68b6d1'
 const sensor=(i,x,y,z,w,ch,col,side=-1)=>{
  add(i,x,y,z+.066,side)
  b([x,y,z],[w,.159,.103],navy)
  b([x,y,z+.052],[w-.015,.144,.008],ice)
  screen(x,y+.011,z+.065,w*.91,.09,ch)
  b([x,y-.053,z+.058],[w*.53,.012,.008],col)
  Z(x+w*.386,y-.053,z+.052,.016,.012,col)
 }
 function lid(x,y,r,z=0){
  V(x,y-.022,z,.022,r+.004,BLACK);V(x,y,z,.025,r+.02,STEEL)
  for(let j=0;j<12;j++){let a=j*PI/6;bolt([x+(r-.012)*Math.cos(a),y+.025,z+(r-.012)*Math.sin(a)],undefined,.009)}
 }
 function smallTank(id,x,z,y,r,floor,top,col){
  const foot=r*.59
  for(let u of [-foot,foot])for(let w of [-foot,foot]){
   V(x+u,.11,z+w,floor-.11,.014,STEEL);V(x+u,.11,z+w,.016,.024,DARK)
  }
  V(x,floor-.027,z,.041,r+.007,navy)
  ring([x,floor+.018,z],r,.008,STEEL)
  lid(x,y,r,z)
  begin(id,'wall',.2,.13,'Cover')
  c([x,floor,z],[x,y,z],r,glass,26)
  begin(id,'charge',.1,.23)
  V(x,floor+.013,z,top-floor-.013,r-.006,col)
  begin(id,'surface',.15,.57)
  ring([x,top,z],r-.009,.005,col)
  begin(id)
  for(let i=1;i<9;i++)X(x-r*.48,floor+i*(y-floor)/10,z+r*.918,r*(i%2?.12:.26),.0024,DARK)
 }
 function valve(x,y,z,r,open=true){
  X(x-r*2,y,z,r*4,r*1.42,BRASS)
  for(let v of [-1,1])X(x+v*1.7*r,y,z,v*r*.6,r*1.69,STEEL)
  V(x,y+r,z,r*1.76,r*.59,DARK)
  b([x+(open?r*1.2:0),y+r*2.96,z+(open?0:r*1.2)],[r*(open?4.62:1.09),r*.58,r*(open?1.09:4.62)],open?teal:red)
 }
 function flowSensor(id,x,y,z,ch,col){
  if(lab===23){
   X(x-.15,y,z,.3,.038,col)
   for(let d of [-1,1])X(x+.066*d,y,z,.031*d,.052,BRASS)
   V(x,y+.026,z,.14,.018,DARK)
   begin(id,'flow body',.6,1,'Cover')
  }
  X(x-.15,y,z,.3,.064,navy)
  for(let d of [-1,1])flange(x+.138*d,y,z,.039)
  X(x-.088,y,z,.176,.069,col)
  V(x,y,z,.171,.029,STEEL)
  sensor(id,x,y+.176,z,.387,ch,col)
 }
 if(lab===21){
  // The two branch paths share a physical inlet tee and one collector. Positive
  // z faces the operator. Pipe vertices follow the carrier direction throughout.
  const n=clamp(Math.round(info.tanks||3),1,6),pitch=1.50/n,r=Math.min(.195,pitch*.406)
  const z=-.15,front=.414,y=.566,fastY=.295,feedZ=.127,left=-1.098,join=.953
  const fast=info.fast!==0,fastMetal=fast?copper:grey,mainMetal=teal
  const feed=[left,y,feedZ],mix=[join,.484,z]
  const dyeLine=(id,points,radius,col,on=true,stream='total')=>{
   begin(group.tag,'fluid line',.31)
   group.signal=id;t(points,radius,col,on)
   if(on){paths.at(-1).signal=id;paths.at(-1).stream=stream}
   begin(group.tag)
  }
  // Flow monitor readouts and downstream actuated trim valves.
  function meter(x,h,a,ch,col){
   X(x-.052,h,a,.104,.034,col)
   for(let sign of [-1,1])X(x+sign*.05,h,a,.011*sign,.043,STEEL)
   V(x,h+.022,a,.078,.012,STEEL)
   b([x,h+.113,a],[.183,.081,.072],DARK)
   screen(x,h+.117,a+.04,.177,.068,ch)
  }
  function trim(x,h,a,opening,col){
   valve(x,h,a,.020,opening===null||opening>0)
   V(x,h+.04,a,.076,.007,BRASS)
   V(x,h+.099,a,.046,.045,navy)
   V(x,h+.132,a,.016,.048,opening===0?red:col)
   V(x,h+.148,a,.009+.029*(opening??.5),.009,STEEL)
  }
  // TK-601 elevated carrier reservoir and P-601 close-coupled pump. Its
  // flooded rear suction enters axially, the discharge leaves radially.
  plugAt=null
  add(0,-1.247,info.step?1.143:1.218,feedZ,-1)
  smallTank(0,-1.624,-.272,.884,.159,.153,.783,water)
  V(-1.624,.91,-.272,.034,.053,navy)
  t([[-1.624,.24,-.119],[-1.624,.24,.081]],.024,blue,true)
  b([-1.624,.128,.247],[.251,.034,.358],navy)
  b([-1.624,.169,.269],[.144,.065,.238],STEEL)
  Z(-1.624,.24,.056,.034,.047,DARK)
  Z(-1.624,.24,.085,.084,.091,blue)
  Z(-1.624,.24,.169,.037,.052,STEEL)
  Z(-1.624,.24,.204,.171,.076,teal)
  Z(-1.624,.24,.375,.037,.077,navy)
  for(let i=0;i<10;i++)Z(-1.624+.076*Math.cos(i*.2*PI),.24+.076*Math.sin(i*.2*PI),.219,.145,.005,MOTOR)
  t([[-1.624,.302,feedZ],[-1.624,y,feedZ],[-1.247,y,feedZ]],.022,blue,true)
  V(-1.624,.377,feedZ,.023,.037,STEEL)
  meter(-1.459,y,feedZ,2,blue)
  if(info.step){
   // Sustained inlet concentration replaces the single-dose plunger.
   // This ideal feed is held at constant level throughout the run.
   V(-1.247,y,feedZ,.207,.016,BRASS)
   V(-1.247,.645,feedZ,.053,.038,navy)
   X(-1.259,.67,feedZ,.091,.012,STEEL)
   V(-1.176,.642,feedZ,.055,.029,info.injection?teal:red)
   V(-1.247,.754,feedZ,.031,.115,navy)
   V(-1.247,1.075,feedZ,.03,.115,STEEL)
   V(-1.247,1.105,feedZ,.038,.047,navy)
   upright(-1.247,-.032,.78,.025)
   Z(-1.247,.769,-.041,.135,.018,DARK)
   for(let j=0;j<7;j++)X(-1.294,.81+j*.037,feedZ+.104,j%2?.03:.057,.002,DARK)
   begin(0,'feed reservoir',.15,.22,'Cover')
   V(-1.247,.785,feedZ,.29,.104,glass)
   begin(0,'step supply',.08,.85)
   V(-1.247,.785,feedZ,.251,.099,'#ff731b')
   dyeLine(info.pfr?-3:-7,[[-1.247,.754,feedZ],[-1.247,y,feedZ]],.017,BRASS,!!info.injection,'dose')
  }else{
  // INJ-601 has a fixed barrel and a moving, sealed piston. Only the
  // visual stroke is slowed for inspection; the process pulse is at t=0.
  V(-1.247,y,feedZ,.108,.012,BRASS)
  V(-1.247,.609,feedZ,.047,.026,navy)
  upright(-1.247,-.039,.707)
  Z(-1.247,.685,-.041,.168,.015,STEEL)
  V(-1.247,.656,feedZ,.041,.061,DARK)
  V(-1.247,.970,feedZ,.017,.076,STEEL)
  for(let j=0;j<9;j++)X(-1.277,.721+j*.027,feedZ+.048,j%2?.027:.046,.002,DARK)
  begin(0,'barrel',.15,.24,'Cover')
  V(-1.247,.697,feedZ,.273,.054,glass)
  begin(0,'dose',.08,.91)
  V(-1.247,.697,feedZ,.222,.048,'#ff6a15')
  begin(0,'piston')
  V(-1.247,.918,feedZ,.035,.048,BLACK)
  V(-1.247,.953,feedZ,.259,.016,navy)
  V(-1.247,1.21,feedZ,.028,.075,orange)
  }
  dyeLine(info.pfr?-3:-4,[[-1.247,y,feedZ],feed],.022,blue)
  V(left,y-.031,feedZ,.062,.031,STEEL)
  if(info.pfr){
   // R-601. Five constant-bore passes, one continuous centreline. Integrate
   // the actual bend lengths to place the three non-invasive station collars.
   const w=.705,h=1.065,R=.094,pass=.188
   const spine=[[-w,h,z]],end=[w,h-4*pass,z]
   for(let j=0;j<5;j++){
    const s=j%2===0?1:-1,yy=h-pass*j
    for(let i=1;i<=28;i++)spine.push([s*w*(i/14-1),yy,z])
    if(j<4)for(let i=1;i<=10;i++){
     const a=i*PI/10
     spine.push([s*(w+R*Math.sin(a)),yy+R*(Math.cos(a)-1),z])
    }
   }
   const distance=[0]
   for(let j=1;j<spine.length;j++)distance.push(distance.at(-1)+Math.hypot(...B(spine[j],spine[j-1])))
   const total=distance.at(-1)
   const stations=distance.map(u=>u/total)
   plugAt=f=>{
    const j=Math.max(1,stations.findIndex(v=>v>=f))
    return lerp(spine[j-1],spine[j],(f-stations[j-1])/(stations[j]-stations[j-1]))
   }
   add(1,-.334,h+.055,z,-1)
   dyeLine(-3,[feed,[left,y,z],[left,h,z],spine[0]],.024,teal)
   c([-.808,h,z],spine[0],.026,STEEL,24,.055)
   // Continuous wet bore. Split the draw ranges, not the mesh, so the
   // transported front and arrows follow the same U-bends without seams.
   begin(1,'bore',.17)
   tube(spine,.049,water,16)
   const bore=groups.pop()
   for(let j=1;j<spine.length;j++){
    groups.push({...bore,start:bore.start+96*(j-1),count:96,signal:{a:stations[j-1],b:stations[j]}})
   }
   paths.push(spine);spine.bore=true
   begin(1,'tube wall',.23,.18,'Cover')
   tube(spine,.056,'#bcecf3',16)
   begin(1)
   for(const [x,yy] of [[-w,h],[w,end[1]]]){
    for(let side of [-1,1])X(x+.007*side,yy,z,.017*side,.068,STEEL)
    X(x-.007,yy,z,.014,.065,navy)
   }
   c(end,[.803,end[1],z],.055,STEEL,24,.023)
   dyeLine(-2,[end,[join,end[1],z],mix],.022,teal)
   // Clamps, rack and base shoes. The support frame is independent of the
   // fluid path and can be hidden for visual inspection of the return bends.
   begin(-2,'frame')
   for(const x of [-.543,.543]){
    upright(x,z-.121,h+.061,.046)
    b([x,.128,z-.097],[.119,.039,.423],DARK)
    for(const u of [-.252,.056])bolt([x,.148,z+u],undefined,.011)
    for(let i=0;i<5;i++){
     const yy=h-pass*i
     Z(x,yy,z-.122,.074,.023,DARK)
     X(x-.013,yy,z,.026,.063,STEEL)
     X(x-.006,yy,z,.012,.064,navy)
    }
   }
   for(let yy of [h,h-4*pass])b([0,yy,z-.121],[1.08,.041,.037],STEEL)
   // Optical cross sections measure through the wall with no withdrawal.
   const ports=[.25,.50,.75].map(plugAt)
   add(2,ports[2][0],ports[2][1]-.042,z+.067,1)
   for(const [i,[x,yy]] of ports.entries()){
    const col=[blue,'#863582',teal][i]
    for(let s of [-1,1])X(x+s*.034,yy,z,s*.008,.066,STEEL)
    X(x-.034,yy,z,.068,.065,col)
    Z(x,yy,z+.044,.026,.031,DARK)
    b([x,yy,z+.076],[.149,.075,.034],navy)
    screen(x,yy,z+.095,.139,.065,5+i)
    Z(x,yy,z-.066,-.038,.017,DARK)
    // Route each optical lead to its own port on the rear face of DAQ-601.
    const pin=1.203+.042*i,lane=.889+.019*i,rail=1.04-.037*i
    t([[x,yy,z-.103],[x,yy,z-.199],[lane,yy,z-.199],[lane,rail,z-.199],[pin,rail,z-.199],[pin,rail,z-.05]],.004,wire)
    Z(pin,rail,z-.069,.019,.009,STEEL)
   }
  }else{
  // FT-602 and FCV-602. The first vessel inlet is submerged.
  const first=-.663+pitch/2
  add(1,first,1.115,z,-1)
  dyeLine(-5,[feed,[left,y,z],[first-r+.002,y,z]],.02,mainMetal,true,'main')
  meter(-.965,y,z,3,teal);trim(-.793,y,z,info.fast===null?null:1-info.fast,teal)
  // Consecutive free surfaces fall towards the collector. All stages have
  // identical volumes. Each overflow feeds the next stage below its surface.
  for(let k=0;k<n;k++){
   const x=first+k*pitch,level=.902-.048*k,floor=level-.436,top=level+.052
   const inlet=k?floor+.139:y
   const g0=groups.length
   smallTank(1,x,z,top,r,floor,level,water)
   mixVolumes.push({id:k,tag:1,x,z,lo:floor+.025,hi:level-.018,r:r-.017})
   for(let i=g0;i<groups.length;i++)if(['charge','surface'].includes(groups[i].layer))groups[i].signal=k
   // Vertical vent, offset from the agitator boss and circumferential bolts.
   const vx=x+.78*r*Math.cos(PI/12),vz=z+.78*r*Math.sin(PI/12)
   V(vx,top+.025,vz,.072,.009,STEEL);V(vx,top+.096,vz,.002,.006,BLACK)
   V(x,floor+.088,z,.419,.009,STEEL)
   V(x,top+.025,z,.028,.064,teal)
   V(x,top+.053,z,.085,.051,navy)
   V(x,top+.138,z,.012,.055,STEEL)
   for(let a=0;a<8;a++)V(x+.05*Math.cos(a*PI/4),top+.055,z+.05*Math.sin(a*PI/4),.080,.006,teal)
   begin(1,'rotor');group.rotor=[x,z]
   let size=r*.73
   b([x,floor+.089,z],[size*2,.041,.012],navy)
   b([x,floor+.089,z],[.012,.041,size*2],teal)
   b([x+size*.84,floor+.089,z],[size*.32,.045,.014],orange)
   begin(1)
   X(x-r-.011,inlet,z,.015,.022,BRASS)
   X(x+r-.003,level,z,.015,.022,BRASS)
   const pipe=[[x+r-.001,level,z]]
   if(k<n-1)pipe.push([x+pitch/2,level,z],[x+pitch/2,floor+.091,z],[x+pitch-r+.001,floor+.091,z])
   else pipe.push([join,level,z],mix)
   dyeLine(k,pipe,.015,mainMetal,true,'main')
  }
  // FT-603 and FCV-603 before the compact fast-path vessel. A 50 mL
  // reference compartment occupies ~1/48 of the nominal main-stage volume.
  add(2,-.009,.217,front+.058,1)
  dyeLine(-6,[feed,[left,y,front],[left,fastY,front],[-.07,fastY,front]],.016,fastMetal,fast,'fast')
  meter(-.965,fastY,front,4,fastMetal);trim(-.793,fastY,front,info.fast,fastMetal)
  for(let x of [-.437,.528]){
   upright(x,front,fastY-.014,.018)
   X(x-.017,fastY,front,.034,.023,STEEL)
  }
  b([-.01,.162,front],[.134,.11,.132],navy)
  V(-.01,.209,front,.025,.067,STEEL)
  V(-.01,.326,front,.018,.067,STEEL)
  V(-.01,.26,front,.1,.005,STEEL)
  V(-.01,.343,front,.047,.027,teal)
  V(-.01,.39,front,.008,.03,navy)
  begin(2,'bypass rotor')
  if(fast)group.rotor=[-.01,front]
  b([-.01,.26,front],[.073,.015,.009],navy)
  begin(2,'wall',.19,.25,'Cover')
  V(-.01,.234,front,.092,.061,glass)
  begin(2,'fast charge',.06,.48);group.signal=-1
  V(-.01,.235,front,.09,.058,fast?water:grey)
  if(fast)mixVolumes.push({id:-1,tag:2,x:-.01,z:front,lo:.247,hi:.313,r:.043})
  dyeLine(-1,[[.05,fastY,front],[join,fastY,front],[join,.484,front],mix],.016,fastMetal,fast,'fast')
  }
  // MX-601 in-line static mixer and AI-601 probe, followed by TK-602.
  begin(3)
  dyeLine(-2,[mix,[1.655,.484,z],[1.655,.484,.089],[1.655,.397,.089]],.02,blue)
  if(!info.pfr){
  X(join-.034,.484,z,.068,.031,STEEL)
  for(let k=0;k<6;k++){
   let x=1.022+k*.029
   c([x,.484-.024*(k%2?-1:1),z],[x+.026,.484+.024*(k%2?-1:1),z],.011,STEEL,8)
  }
  begin(3,'mixer',.15,.27,'Cover')
  X(1.016,.484,z,.188,.042,glass)
  begin(3)
  for(let x of [1.006,1.194])X(x,.484,z,.018,.046,DARK)
  }
  X(1.261,.484,z,.199,.047,teal)
  for(let x of [1.25,1.451])X(x,.484,z,.022,.057,STEEL)
  upright(1.361,z,.449,.033)
  V(1.361,.522,z,.145,.025,STEEL)
  sensor(3,1.361,.71,z,.409,0,water,1)
  smallTank(3,1.655,.089,.362,.142,.150,.244,water)
  V(1.655,.387,.089,.032,.034,navy)
  sensor(4,1.361,1.002,z,.409,1,copper)
  upright(1.361,-.294,1.028,.028)
  Z(1.361,1.002,-.294,.110,.023,STEEL)
  t([[1.471,.939,z],[1.471,.778,z]],.008,wire)
 }else if(lab===22){
  // Identical tanks with equal-area level scales and a submerged equalizing pipe.
  const z=.044
  begin(0)
  upright(-1.084,-.078,.869,.033);Z(-1.084,.809,-.078,.118,.024,STEEL)
  t([[-1.312,.809,z],[-.742,.809,z],[-.742,1.113,z],[-.583,1.113,z],[-.583,.851,z]],.022,teal,true)
  flowSensor(0,-1.084,.809,z,0,teal)
  paths.at(-1).stream=0
  for(let i of [1,2]){
   const x=i===1?-.375:.499,d=i===1?info.level1:info.level2
   const level=.404+Math.max(-.158,Math.min(.433,(d||0)*.0088))
   add(i,x,.197,z+.286,1)
   smallTank(i,x,z,.875,.289,.196,level,water)
   if(i===1){
    // Discharge above the surface. The step enters only after the delay.
    paths[0].push([-.583,level,z])
    ring([-.583,.899,z],.03,.008,BRASS)
   }
   V(x-.137,.892,z-.141,.069,.023,STEEL)
   ring([x-.137,.959,z-.141],.019,.005,navy)
   for(let j=0;j<10;j++)X(x+.135,.267+j*.053,z+.26,j%2?.036:.072,.0036,navy)
   sensor(i+2,x+.048,1.082,z,.37,i,teal)
   V(x+.048,.901,z,.119,.023,DARK);V(x+.048,.889,z,.051,.042,BRASS)
   V(x+.048,.247,z,.635,.011,STEEL)
   V(x+.048,level-.015,z,.03,.051,orange)
   ring([x+.048,level,z],.05,.007,BRASS)
   begin(i)
   const inlet=x+.287,outlet=i===1?.212:1.289
   t([[inlet,.296,z],[outlet,.296,z]],.025,teal,true)
   paths.at(-1).stream=i
   valve((inlet+outlet)*.5,.296,z,.025)
   flange(inlet+.059,.296,z,.025)
  }
 }else if(lab===23){
  // A single passive junction with three independent local meters and a separate recorder.
  const x=-.044,z=.169
  for(let [i,u,y,col] of [[0,-.872,.544,blue],[2,.783,.856,teal],[3,.783,.248,copper]]){
   begin(i)
   let a=i===0?-1.29:.301,q=i===0?x:1.29
   t([[a,y,z],[q,y,z]],.032,col,true)
   paths.at(-1).stream=i
   for(let v of [-.234,.24]){
    const p=u+v
    upright(p,z,y-.03,.026)
    X(p-.017,y,z,.034,.044,DARK)
    X(p-.012,y,z,.024,.046,grey)
   }
   flowSensor(i,u,y,z,i===0?0:i-1,col)
   flange(i===0?-1.251:1.241,y,z,.032)
   if(i!==0)valve(.393,y,z,.027)
   begin(i,'cable')
   const pin=x+(i===0?-1:i===2?0:1)*.044,back=-.343-.018*i
   t([[u,y+.175,z-.046],[u,y+.175,back],[pin,y+.175,back],[pin,1.014,back],[pin,1.014,-.313]],.008,wire)
  }
  add(1,x,.544,z+.078,1)
  for(let [y,col] of [[.856,teal],[.248,copper]]){
   t([[x,.544,z],[x,y,z],[.301,y,z]],.032,col,true)
   paths.at(-1).stream=y>.544?2:3
   flange(.191,y,z,.032)
  }
  begin(1,'junction guard',.54,1,'Cover')
  V(x,.422,z,.244,.077,DARK);X(x-.147,.544,z,.169,.061,STEEL)
  for(let h of [.432,.62])V(x,h,z,.039,.095,BRASS)
  Z(x,.544,z,.075,.058,navy);Z(x,.544,z+.076,.017,.041,grey)
  begin(1)
  flange(x-.155,.544,z,.034)
  // Three leads run to the back edge of the recorder cabinet.
  sensor(4,x,1.057,-.124,.475,3,gold)
  b([x,1.057,-.221],[.445,.147,.132],DARK)
  for(let d of [-1,1])upright(x+.139*d,-.252,1.035,.039)
  for(let j=0;j<3;j++)Z(x-.044+j*.044,1.014,-.291,-.024,.012,BLACK)
  for(let v of [-1,1])b([x+.248*v,1.057,-.126],[.026,.197,.137],teal)
  b([x,1.157,-.126],[.525,.017,.142],teal)
 }else if(lab===24){
  // L-701 hot-side circuit. Thermal utility ports point out of the rear boundary.
  const z=.167,e1=info.path!==2,tank=-1.099
  add(0,tank,.182,z+.179,1)
  smallTank(0,tank,z,.708,.202,.177,.615,water)
  V(tank,.731,z,.04,.062,navy)
  V(tank,.77,z,.022,.075,BRASS)
  t([[tank+.199,.291,z],[-.774,.291,z]],.03,teal,true)
  // Close-coupled motor and pump with axial suction and radial delivery.
  add(1,-.511,.275,z+.087,1)
  b([-.558,.124,z],[.608,.03,.304],navy)
  for(let w of [-.703,-.458])b([w,.166,z],[.128,.077,.156],STEEL)
  X(-.809,.291,z,.037,.067,STEEL)
  X(-.774,.291,z,.102,.104,blue)
  X(-.671,.291,z,.051,.056,DARK)
  X(-.622,.291,z,.287,.105,teal)
  X(-.334,.291,z,.043,.099,navy)
  for(let j=0;j<12;j++){
   const v=.291+.105*Math.cos(j*Math.PI/6),w=z+.105*Math.sin(j*Math.PI/6)
   X(-.592,v,w,.239,.009,MOTOR)
  }
  b([-.453,.402,z],[.123,.048,.106],BLACK)
  t([[-.725,.366,z],[-.725,.578,z],[-.612,.578,z]],.025,blue,true)
  V(-.725,.443,z,.028,.043,STEEL)
  // Speed indicator on the VFD, mounted behind the tank.
  sensor(1,-1.039,1.044,-.128,.386,0,water)
  b([-1.039,1.044,-.222],[.361,.143,.153],DARK)
  upright(-1.039,-.233,.984,.063)
  t([[-.943,.98,-.225],[-.943,.439,-.225],[-.453,.439,-.225],[-.453,.439,z],[-.453,.419,z]],.009,wire)
  // Meter and splitting tee.
  begin(2)
  t([[-.612,.578,z],[-.109,.578,z]],.025,blue,true)
  flowSensor(2,-.429,.578,z,1,teal)
  // Skid stanchions behind each exchanger.
  begin(-2,'frame')
  for(let x of [.109,.607]){
   upright(x,.004,.954,.029)
   b([x,.809,.106],[.042,.031,.242],DARK)
   b([x,.186,.106],[.047,.039,.24],DARK)
  }
  for(let path of [1,2]){
   const top=path===1,y=top?.919:.342,id=top?3:4,active=top===e1
   const fluid=active?blue:grey,utility=active?aqua:grey
   begin(id)
   // The outlet manifold feeds the packed section. Inactive branches stay grey.
   t([[-.109,.578,z],[-.109,y,z],[.091,y,z]],.024,fluid,active)
   t([[.625,y,z],[.805,y,z],[.805,.605,z]],.024,fluid,active)
   valve(-.012,y,z,.019,active);valve(.722,y,z,.019,active)
   const port=top?y:y+.066
   for(let [x,d] of [[.133,-1],[.581,1]]){
    const ends=[[x,port,-.411],[x,port,z-.062]]
    t(d>0?ends:ends.reverse(),.018,utility,active)
    if(active)paths.at(-1).utility=true
    Z(x,port,-.426,.035,.029,STEEL)
    Z(x,port,z-.11,.065,.026,BRASS)
   }
   if(top){
    add(3,.353,.921,z+.077,-1)
    X(.052,y,z,.612,.031,fluid)
    for(let x of [.089,.602]){
     X(x,y,z,.028,.096,DARK)
     X(x+.01,y,z,.01,.097,STEEL)
    }
    for(let x of [.131,.579])X(x-.011,y,z,.022,.089,BRASS)
    begin(3,'annulus',.4,.29,'Cover')
    X(.116,y,z,.486,.081,utility)

    // TT-701/702 terminate at the rear DAQ. These are signal leads.
    begin(3)
    for(let x of [.059,.659]){
     V(x,y,z,.097,.011,STEEL);V(x,y+.095,z,.025,.021,navy)
     const terminal=x<.1?.137:.403
     t([[x,y+.103,z],[x,y+.103,-.24],[terminal,y+.103,-.24]],.006,wire)
    }
   }else{
    add(4,.369,.324,z+.093,1)
    for(let x of [.083,.573]){
     b([x+.026,y,z],[.054,.281,.245],navy)
     X(x-.043,y,z,.135,.042,fluid)
    }
    for(let j=0;j<22;j++){
     b([.144+j*.02,y,z],[.017,.244,.211],j%2?STEEL:DARK)
     b([.144+j*.02,y,z+.106],[.011,.16,.006],j%2?fluid:utility)
    }
    for(let dy of [-.12,.12])for(let dz of [-.094,.094]){
     X(.07,y+dy,z+dz,.572,.009,BLACK)
     X(.632,y+dy,z+dz,.019,.016,BRASS)
    }

    begin(4,'pressure plate',.7,1,'Cover')
    b([.35,y,z+.12],[.438,.203,.009],grey)
    b([.35,y,z+.135],[.257,.057,.013],navy)
    b([.35,y,z+.144],[.173,.018,.007],fluid)
   }
   if(active){
    // Separate countercurrent passages join both rear utility nozzles.
    const height=top?y+.056:port
    paths.push([[.581,port,z-.062],[.581,height,z-.026],[.133,height,z-.026],[.133,port,z-.062]])
    paths.at(-1).utility=true
    paths.push([[.091,y,z],[.625,y,z]])
   }
  }
  begin(-1)
  // Column C-701, top distributor and lower discharge to V-701.
  const x=1.098
  t([[.805,.605,z],[.904,.605,z],[.904,1.058,z],[x,1.058,z],[x,.923,z]],.023,teal,true)
  V(x,.111,z,.12,.107,DARK)
  V(x,.215,z,.051,.142,navy);lid(x,.922,.127,z)
  for(let a of [.31,.851])ring([x,a,z],.128,.014,DARK)
  for(let j=0;j<12;j++){
   let y=.341+j*.042
   for(let k=0;k<6;k++){
    let a=(k+.5*(j%2))*PI/3,u=x+.077*Math.sin(a),v=z+.077*Math.cos(a)
    c([u-.017,y-.011,v],[u+.017,y+.014,v],.017,j%2?BRASS:grey,6)
   }
  }
  begin(-1,'column cover',.28,.18,'Cover')
  V(x,.266,z,.652,.128,glass)
  paths.push([[x,.923,z],[x,.284,z]])
  begin(-1)
  const rx=.864,rz=-.278
  t([[x,.284,z],[x,.284,rz],[rx+.109,.284,rz]],.024,teal,true)
  smallTank(-1,rx,rz,.566,.112,.178,.556,water)
  V(rx,.589,rz,.026,.048,STEEL)
  t([[rx-.109,.25,rz],[.719,.25,rz],[.719,.134,rz],[tank,.134,rz],[tank,.547,rz],[tank,.547,z-.197]],.021,teal,true)
  // Water-side duty processor DAQ-701 on the rear rack.
  begin(-1)
  b([.27,1.067,-.223],[.423,.158,.144],navy)
  screen(.27,1.078,-.147,.392,.103,2)
  b([.27,1.01,-.135],[.209,.011,.008],e1?orange:water)
  upright(.27,-.226,1.01,.038)
 }
 // In exploded view keep the readouts attached to their parent geometry.
 for(let g of groups)if(g.tag>=0)g.shift=offset(g.tag)

 if(gl){gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(vertices),gl.STATIC_DRAW)}
}


const clamp=(a,l,h)=>Math.min(h,Math.max(l,a))
let fitted=-1
function home(y=lab===21?.109:-.293,p=lab===21?.317:.25){fitted=-1;camera={yaw:y,pitch:p,target:[0,.63,0],px:0,py:0,span:lab===21?4.04:3.12};zoom=1;isolate=false}
// Fallback renderer for browsers without WebGL. Depth-test each covered pixel so
// an oblique view of a cabinet cannot obscure its own front controls.
function rasterize(faces,dpr){
 const w=canvas.width,h=canvas.height,bitmap=ctx.createImageData(w,h)
 if(!bitmap?.data)return false
 const data=bitmap.data,depth=new Float32Array(w*h).fill(-Infinity)
 for(let [,a,b,c,color,alpha] of faces){
  let ax=a[0]*dpr,ay=a[1]*dpr,bx=b[0]*dpr,by=b[1]*dpr,cx=c[0]*dpr,cy=c[1]*dpr
  let x0=Math.max(0,Math.floor(Math.min(ax,bx,cx))),x1=Math.min(w,Math.ceil(Math.max(ax,bx,cx)))
  let y0=Math.max(0,Math.floor(Math.min(ay,by,cy))),y1=Math.min(h,Math.ceil(Math.max(ay,by,cy)))
  let det=(bx-ax)*(cy-ay)-(by-ay)*(cx-ax)
  if(Math.abs(det)<1e-6)continue
  const [red,green,blue]=color
  for(let y=y0;y<y1;y++)for(let x=x0;x<x1;x++){
   const u=((x+.5-ax)*(cy-ay)-(y+.5-ay)*(cx-ax))/det
   const v=((y+.5-ay)*(bx-ax)-(x+.5-ax)*(by-ay))/det
   if(u<0||v<0||u+v>1)continue
   const j=y*w+x,z=a[2]+u*(b[2]-a[2])+v*(c[2]-a[2])
   if(depth[j]>z)continue
   let i=j*4,old=(1-alpha)*data[i+3]/255,sum=alpha+old
   data[i]=(red*alpha+old*data[i])/sum
   data[i+1]=(green*alpha+old*data[i+1])/sum
   data[i+2]=(blue*alpha+old*data[i+2])/sum
   data[i+3]=sum*255
   if(alpha===1)depth[j]=z
  }
 }
 ctx.putImageData(bitmap,0,0)
 return true
}
function soft(){
 const dpr=Math.min(2,devicePixelRatio||1)
 if(canvas.width!==Math.round(W*dpr)||canvas.height!==Math.round(H*dpr)){canvas.width=Math.round(W*dpr);canvas.height=Math.round(H*dpr)}
 ctx.setTransform(dpr,0,0,dpr,0,0);ctx.clearRect(0,0,W,H)
 const faces=[],v=vertices
 for(let o of groups)if(visible(o)){
  let delta=exploded?o.shift:[0,0,0]
  const strength=tint(o.signal)
  const vertexAt=j=>{
   const p=v.slice(j,j+3)
   if(o.rotor){
    const [x,z]=o.rotor,u=p[0]-x,w=p[2]-z
    p[0]=x+u*Math.cos(phase)-w*Math.sin(phase)
    p[2]=z+w*Math.cos(phase)+u*Math.sin(phase)
   }
   if(o.layer==='piston')p[1]-=.210*stroke
   if(o.layer==='dose')p[1]-=(p[1]-.697)*.946*stroke
   return project(A(p,delta))
  }
  for(let j=o.start*9;j<9*(o.start+o.count);j+=27){
   let a=vertexAt(j),b=vertexAt(j+9),c=vertexAt(j+18);
   if(Math.abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))<.05)continue
   let f=(night ? .74 : 1)*(.56+.45*Math.abs(-.3*v[j+3]+.77*v[j+4]+.57*v[j+5]))+(o.tag===selected ? .085 : 0)
   faces.push([a[2]+b[2]+c[2],a,b,c,v.slice(j+6,j+9).map((t,i)=>Math.round((t*(1-strength)+strength*[1,.25,.025][i])*f*255)),o.alpha+(o.alpha<1?.32*strength:0)])
  }
 }
 faces.sort((a,b)=>(b[5]===1)-(a[5]===1)||a[0]-b[0]);if(ctx.createImageData&&rasterize(faces,dpr))return
 ctx.lineWidth=.6
 for(let [,a,b,c,rgb,alpha] of faces){let k='rgba('+rgb.join(',')+','+alpha+')';ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.lineTo(c[0],c[1]);ctx.closePath();ctx.fillStyle=ctx.strokeStyle=k;ctx.fill();ctx.stroke()}
}
function channels(){
 const label=(x,s,p=2)=>Number.isFinite(x)?x.toFixed(p)+s:'—'
 if(lab===21){
  // The course landing preview uses the 1 L/min reference setting.
  const qMain=info.qMain===undefined&&Number.isFinite(info.fast)?1-info.fast:info.qMain
  const qFast=info.qFast===undefined?info.fast:info.qFast
  return [label(info.measured,info.step?' mg/L':' /min',info.step?3:5),label(info.minutes,' min',2),label(qMain==null?null:qMain+(qFast||0),'',2),label(qMain,'',2),label(qFast,'',2),'25%','50%','75%']
 }
 if(lab===22)return [label(info.stepFlow,' L/min',1),label(info.level1,' cm',2),label(info.measured,' cm',2)]
 if(lab===23)return [info.feed,info.outletA,info.outletB,info.measured].map(v=>label(v,' kg/h',2))
 return [label(info.rpm,' rpm',0),label(info.flow,' kg/s',4),label(info.measured,' kW',2)]
}
function overlays(){
 if(dead)return
 if(!S||!W||!H)return
 let bounds=[]
 for(let [i,ob] of anchors.entries()){
  let position=lab===21&&i===0&&!info.step?A(ob.p,[0,-.210*stroke,0]):ob.p
  let el=readouts.children[i],[x,y]=tagPosition(position,i);el.hidden=!labels||isolate&&i!==selected||x<0||x>W||y<0||y>H
  if(el.hidden)continue
  let width=el.offsetWidth||62,height=el.offsetHeight||28
  let left,top,cost=Infinity
  // Try both sides of the tag and reserve space for the numeric indicators.
  const pref=ob.offset<0?-1:1
  const exclusions=displays.filter(d=>d.w*S>=18&&(!isolate||d.id===selected)).map(d=>[...tagPosition(d.p,d.id),d.w*S/2])
  for(const side of [pref,-pref])for(const offset of [0,-1,1,-2,2])for(let j=0;j<=5;j++){
   const u=clamp(x-width/2+offset*(width+4),3,W-width-3)
   const v=clamp(y+(side<0?-height:0)+side*((lab===21&&i===3?Math.max(26,.30*S):Math.abs(ob.offset)*24)+(height+4)*j),4,H-height-4)
   let score=Math.hypot(x-u-width/2,y-v-height/2)+(side===pref?0:22)
   if(Math.abs(y-v-height/2)<height/2+4&&Math.abs(x-u-width/2)<width/2+4)score+=80
   if(exclusions.some(([a,b,z,r])=>Math.abs(a-u-width/2)<r+width/2+2&&Math.abs(b-v-height/2)<height/2+10))score+=120
   if(bounds.some(([l,h,w,t])=>u<l+w+3&&l<u+width+3&&v<h+t+3&&h<v+height+3))score+=1e5
   if(score<cost){cost=score;left=u;top=v}
  }
  bounds.push([left,top,width,height])
  el.style.left=left+'px';el.style.top=top+'px';el.classList.toggle('chosen',selected===i)
  let dx=x-left-width/2,dy=y-top-height/2,stem=el.firstChild
  stem.style.width=Math.hypot(dx,dy)+'px';stem.style.transform='rotate('+Math.atan2(dy,dx)+'rad)'
 }
 tagBounds=bounds;drawIndicators()
}
// Animated markers follow the actual centre lines during acquisition.
// They indicate direction only. Their playback speed is independent of measured velocity.
// Short local tags follow the two actuator stems. Cull them at small scale
// and behind the panel, and reserve the same space as the inspection tags.
let tagBounds=[]
function rigLabels(ctx){
 if((lab!==21&&lab!==24)||!labels||exploded||isolate||S<149||Math.abs(Math.sin(camera.yaw))>.48||Math.cos(camera.yaw)<0||camera.pitch>.69)return
 const drawn=tagBounds.slice()
 const sz=clamp(S*.048,9,13),w=sz*5.3,h=sz*1.55
 ctx.save();ctx.textAlign='center';ctx.textBaseline='middle';ctx.font='bold '+sz+'px sans-serif'
 const ids=lab===24?[['C-701',1.098,1.083,.167],['V-701',.864,.617,-.278],['DAQ-701',.27,1.146,-.223],['TT-701',.059,1.039,.167],['TT-702',.659,1.039,.167]]:info.pfr?[['FT-601',-1.459,.722,.127],['TK-602',1.655,.389,.089],['TK-601',-1.624,.946,-.272]]:[['FCV-602',-.793,.748,-.15],['FCV-603',-.793,.476,.414],['FT-601',-1.459,.722,.127],['FT-602',-.965,.722,-.15],['FT-603',-.965,.452,.414],['MX-601',1.112,.536,-.15],['TK-602',1.655,.389,.089],['TK-601',-1.624,.946,-.272]]
 for(const [label,x,y,z] of ids){
  const [a,b]=project([x,y,z]),left=a-w/2
  if(left<1||left+w>=W-1)continue
  const top=b-5-h
  if(top<1||top+h>H-1||drawn.some(([l,t,u,v])=>left<l+u+2&&left+w+2>l&&top<t+v+2&&top+h+2>t))continue
  ctx.fillStyle=label==='FCV-603'||label==='FT-603'?'#793d12':'#1d475a'
  ctx.fillRect(left,top,w,h);ctx.fillRect(a-.6,top+h,1.2,5)
  ctx.fillStyle='white';ctx.fillText(label,a,top+h*.53,w-4)
  drawn.push([left,top,w,h])
 }
 ctx.restore()
}
let markerFrame=0,markerTime=0
// Rates encode relative throughput. The clocks integrate smoothly when the
// controls change, and instrument noise never drives a hydraulic animation.
function rate(path){
 if(lab===21&&!info.pfr){
  if(info.concealed||info.qMain==null)return 1
  if(path.stream==='main')return info.qMain
  if(path.stream==='fast')return info.qFast||0
  if(path.stream==='dose'&&(!info.step||!info.injection))return 0
  return info.qMain+(info.qFast||0)
 }
 if(lab===22){
  if(!(info.seconds>info.delay))return 0
  if(path.stream===1)return Math.max(0,(info.level1-info.level2)/info.gain/4)
  if(path.stream===2)return Math.max(0,info.level2/info.gain/4)
  return info.stepFlow/4
 }
 if(lab===23)return info.nominalFeed/100*(path.stream===0?1:path.stream===2?info.split:1-info.split)
 if(lab===24)return info.reference/.2
 return 1
}
let markerStep=0,pumpAngle=0,columnTravel=0
function tracerRing(ctx,p,tag,amount,scale=1){
 const [x,y]=tagPosition(p,tag),r=clamp(S*.023*scale,3.1,7)
 if(x<r||x>W-r||y<r||y>H-r||amount<.005)return
 ctx.save()
 ctx.globalAlpha=.30+.70*Math.sqrt(amount)
 ctx.beginPath();ctx.arc(x,y,r,0,2*PI)
 ctx.fillStyle='#ff7414';ctx.fill();ctx.strokeStyle='#65320e';ctx.lineWidth=1;ctx.stroke()
 ctx.beginPath();ctx.arc(x,y,r*.45,0,2*PI);ctx.strokeStyle='#fff5d9';ctx.lineWidth=1;ctx.stroke()
 ctx.restore()
}
function pathLocation(path,segments,d){
 let rem=d,j=0
 while(j<segments.length-1&&rem>segments[j])rem-=segments[j++]
 return lerp(path[j],path[j+1],clamp(rem/(segments[j]||1),0,1))
}
function cstrParticles(ctx){
 if(lab!==21||info.pfr||!info.tracerFrame||info.concealed||exploded||!info.injection)return
 for(const v of mixVolumes){
  if(isolate&&selected!==v.tag)continue
  const strength=cstrTint(v.id)
  if(strength<.005)continue
  // Bounded deterministic points at varied heights/radii illustrate a
  // well-mixed liquid. They have no individual residence-time meaning.
  const count=Math.min(v.id<0?4:S*v.r<15?5:11,Math.ceil(3+7*Math.sqrt(strength)))
  for(let j=0;j<count;j++){
   const r=v.r*Math.sqrt((j+.55)/count)*.90,a=j*2.399963+phase*(.68+(j%3)*.22)
   const frac=.13+.74*((j*.61803399+.16)%1)
   const height=clamp(frac+.10*Math.sin(phase*.8+j*1.91),.10,.90)
   tracerRing(ctx,[v.x+r*Math.cos(a),v.lo+(v.hi-v.lo)*height,v.z+r*Math.sin(a)],v.tag,strength,.64)
  }
 }
}
function flowMarkers(ctx){
 const cstr=lab===21&&!info.pfr
 if((!info.running&&!(cstr&&info.injection))||isolate||exploded||!host.clientWidth||!host.clientHeight)return
 if(lab===24){
  // A coupling witness mark tracks pump speed independently of FT bias.
  const mark=(p,r,col)=>{
   const [x,y]=project(p)
   ctx.beginPath();ctx.arc(x,y,clamp(r*S,1.45,5),0,2*PI)
   ctx.fillStyle=col;ctx.fill();ctx.strokeStyle='#123c58';ctx.lineWidth=.8;ctx.stroke()
  }
  for(let j=0;j<4;j++){
   const a=pumpAngle+j*PI/2
   if(Math.cos(a-camera.pitch)>0)mark([-.646,.291+.058*Math.sin(a),.167+.058*Math.cos(a)],.011,'#ffd563')
  }
  for(let j=0;j<9;j++){
   const u=(columnTravel+j*.381966)%1
   mark([1.098+.07*Math.cos(j*2.4+u*4),.864-.535*u,.167+.078*Math.sin(j*2.4+u*4)],.009,'#aaf8ff')
  }
 }
 for(const path of paths){
  const speed=rate(path)
  if(!(speed>0))continue
  if(path.stamp!==markerTime){
   if(info.running)path.distance=(path.distance||0)+markerStep*(cstr?.00036*Math.sqrt(speed):.00022*speed)
   path.stamp=markerTime
  }
  let segments=path.slice(1).map((p,j)=>Math.hypot(...B(p,path[j])))
  let total=segments.reduce((sum,value)=>sum+value,0)
  if(total<(lab===21?.082:.11))continue
  let pitch=total/Math.max(1,Math.round(total/.31))
  for(let d=reduced ? .5*pitch:(path.distance||0)%pitch;d<total;d+=pitch){
   let rem=d,j=0
   while(j<segments.length-1&&rem>segments[j])rem-=segments[j++]
   let a=project(path[j]),b=project(path[j+1]),frac=rem/(segments[j]||1)
   let [x,y]=lerp(a,b,frac),dx=b[0]-a[0],dy=b[1]-a[1],len=Math.hypot(dx,dy)
   if(len<.3||x<0||x>W||y<0||y>H)continue
   let f=clamp(.027*S,3,8)/len,ex=f*dx,ey=f*dy
   ctx.beginPath()
   ctx.moveTo(x+.8*ex,y+.8*ey);ctx.lineTo(x-.7*ex-.6*ey,y-.7*ey+.6*ex);ctx.lineTo(x-.7*ex+.6*ey,y-.7*ey-.6*ex);ctx.closePath()
   ctx.strokeStyle='#1a465e';ctx.lineWidth=.8;ctx.fillStyle=path.utility?'#68ffff':(!cstr&&(path.bore?plugDye(d/total):tint(path.signal))>.22)?'#ffbb5e':'#efffce';ctx.fill();ctx.stroke()
  }
  if(cstr&&info.tracerFrame&&!info.concealed&&path.signal!==undefined){
   const strength=cstrTint(path.signal)
   if(strength>=.005){
    const tag=path.stream==='fast'?2:path.stream==='main'?1:path.signal===-2?3:0
    const inlet=path.signal<=-4?cstrInlet(path.signal):null
    if(!info.step&&path.signal<=-4){
     if(inlet!==null)tracerRing(ctx,pathLocation(path,segments,total*inlet),tag,1)
    }else{
     // Fewer moving rings at low concentration; carrier arrows remain visible.
     const gap=total/Math.max(1,Math.round(total/(.30+.50*(1-strength))))
     const start=reduced?.5*gap:((path.distance||0)+gap*.55)%gap
     for(let d=start;d<total;d+=gap)tracerRing(ctx,pathLocation(path,segments,d),tag,strength)
    }
   }
  }
 }
 if(info.running&&!reduced&&!markerFrame)markerFrame=requestAnimationFrame(animateMarkers)
}
function animateMarkers(now){
 markerFrame=0
 if(dead||(!info.running&&(strokeStart===null||lab===21&&!info.pfr))||!host.clientWidth||!host.clientHeight)return
 if(now-markerTime<36){markerFrame=requestAnimationFrame(animateMarkers);return}
 markerStep=Math.min(85,Math.max(0,now-markerTime))
 markerTime=now
 if(lab===24){
  pumpAngle+=markerStep*.003*(info.rpm||2400)/2400
  columnTravel+=markerStep*.00042*(info.reference||.2)/.2
 }
 if(lab===21){
  const finishStroke=strokeStart!==null
  advanceMotion(now)
  if(gl)drawGL()
  else if(finishStroke&&strokeStart===null)soft()
 }
 drawIndicators()
}
function drawIndicators(){
 const vals=channels()
 const ctx=hud.getContext('2d');ctx.setTransform(hud.width/W,0,0,hud.height/H,0,0);ctx.clearRect(0,0,W,H)
 flowMarkers(ctx)
 cstrParticles(ctx)
 // A projected locator keeps the front visible as it passes behind a collar.
 const u=plugTime()
 if(plugAt&&!(info.pe>0)&&u>=0&&u<=1&&(!isolate||selected===1)){
  const [x,y]=tagPosition(plugAt(u),1),r=clamp(S*.037,4,12)
  ctx.save()
  ctx.beginPath();ctx.arc(x,y,r,0,2*PI)
  ctx.fillStyle='#ff7414';ctx.fill();ctx.strokeStyle='#632000';ctx.lineWidth=1.3;ctx.stroke()
  ctx.beginPath();ctx.arc(x,y,.51*r,0,2*PI)
  ctx.strokeStyle='#fff4cd';ctx.stroke();ctx.restore()
 }
 rigLabels(ctx)
 if(strokeStart!==null&&!markerFrame&&(info.running||info.pfr))markerFrame=requestAnimationFrame(animateMarkers)
 if(Math.cos(camera.yaw)>.45&&camera.pitch<.86)for(let ob of displays){
  if(isolate&&ob.id!==selected)continue
  const [x,y]=tagPosition(ob.p,ob.id),val=vals[ob.channel];if(ob.w*S<18)continue
  ctx.font='bold '+clamp(ob.w*S/6,7,21)+'px monospace';ctx.fillStyle='#a7ffdf';ctx.textAlign='center';ctx.textBaseline='middle'
  ctx.save();ctx.translate(x,y);ctx.rotate(Math.atan(Math.sin(camera.pitch)*Math.tan(camera.yaw)));let face=ob.w*S*Math.cos(camera.yaw),ht=clamp(ob.w*S/4,9,27);ctx.fillStyle='#102936';ctx.fillRect(-face*.51,-ht/2,face*1.02,ht);ctx.fillStyle='#acffea';ctx.fillText(face<28?(val??'—').replace(/\s(?:rpm|L\/min|kg\/h|kg\/s|kW|cm|min|\/min)$/,''):val??'—',0,0,ob.w*S*Math.cos(camera.yaw));ctx.restore()
 }
}
function paint(){
 rr=0;if(dead)return
 W=host.clientWidth;H=host.clientHeight;if(!W||!H)return
 const reach=(lab===21?(exploded?2.01:1.86):(exploded?1.51:1.35))*Math.abs(Math.sin(camera.yaw))+(exploded ? .82:lab===21?.56:.485)*Math.abs(Math.cos(camera.yaw))
 const rise=(exploded ? .77:.643)*Math.cos(camera.pitch)+reach*Math.abs(Math.sin(camera.pitch))
 let unit=Math.min(W/(exploded?(lab===21?4.54:3.36):camera.span),H/(exploded?2.07:1.88),H*.47/rise)
 if(fitted>=0)fitSelected(fitted,unit)
 S=unit*zoom
 const ratio=Math.min(2,devicePixelRatio||1);hud.width=Math.round(W*ratio);hud.height=Math.round(H*ratio)
 if(lab===21)advanceMotion(performance.now())
 if(gl)drawGL();else soft()
 overlays()
}
function redraw(){if(!rr&&!dead)rr=requestAnimationFrame(paint)}
function fitSelected(i,unit){
 // First centre the orbit on the actual component, then frame its rotated bounds.
 let lo=[Infinity,Infinity,Infinity],hi=[-Infinity,-Infinity,-Infinity]
 for(let o of groups)if(o.tag===i&&visible(o)){
  let delta=exploded?o.shift:[0,0,0]
  for(let j=o.start*9;j<(o.start+o.count)*9;j+=9)for(let k=0;k<3;k++){
   let v=vertices[j+k]+delta[k];lo[k]=Math.min(lo[k],v);hi[k]=Math.max(hi[k],v)
  }
 }
 if(!Number.isFinite(lo[0]))return
 camera.target=mid(lo,hi);camera.px=camera.py=0
 let [x,y,z]=K(B(hi,lo),.5),c=Math.abs(Math.cos(camera.yaw)),s=Math.abs(Math.sin(camera.yaw))
 let rx=x*c+z*s,ry=y*Math.abs(Math.cos(camera.pitch))+(x*s+z*c)*Math.abs(Math.sin(camera.pitch))
 zoom=clamp(Math.min(W*.411/rx,H*.387/ry)/unit,.55,5)
}
function aim(i){if(i<0)return;fitted=i;redraw()}
function action(cmd){
 if(cmd==='more'||cmd==='less')fitted=-1
 switch(cmd){
 case 'reset':home();frame=labels=true;cutaway=night=exploded=pan=false;break
 case 'front':home(0,.055);break
 case 'top':home(0,1.53);break
 case 'more':zoom=Math.min(6,zoom*1.29);break
 case 'less':zoom=Math.max(.55,zoom/1.29);break
 case 'left':camera.yaw-=.36;break
 case 'right':camera.yaw+=.36;break
 case 'focus':aim(selected);break
 case 'isolate':isolate=!isolate;if(isolate)aim(selected);else home();break
 case 'tags':labels=!labels;break
 case 'structure':frame=!frame;break
 case 'cut':cutaway=!cutaway;exploded=false;break
 case 'explode':exploded=!exploded;cutaway=false;break
 case 'pan':pan=!pan;break
 case 'light':night=!night;break
 }
 host.classList.toggle('dark',night);host.classList.toggle('panning',pan);redraw()
 return {tags:labels,structure:frame,pan,light:night,cut:cutaway,explode:exploded,isolate}
}
function coords(e){let r=host.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]}
function pick(x,y){
 // Select the visible component at this pixel, even if its bounding box overlaps another one.
 let z=-Infinity,which=-1
 const cy=Math.cos(camera.yaw),sy=Math.sin(camera.yaw),cp=Math.cos(camera.pitch),sp=Math.sin(camera.pitch)
 const px=(x-W/2-camera.px)/S,py=(H/2+camera.py-y)/S
 for(let g of groups){
  if(g.tag<0||!visible(g)||g.alpha<.25)continue
  const [tx,ty,tz]=exploded?B(camera.target,g.shift):camera.target,v=vertices
  function p(j){
   const X=v[j]-tx,Y=v[j+1]-ty,Z=v[j+2]-tz,a=sy*X+cy*Z
   return [cy*X-sy*Z-px,cp*Y-sp*a-py,sp*Y+cp*a]
  }
  for(let j=g.start*9;j<(g.start+g.count)*9;j+=27){
   let [ax,ay,az]=p(j),[bx,by,bz]=p(j+9),[cx,cyy,cz]=p(j+18)
   let wa=bx*cyy-by*cx,wb=cx*ay-cyy*ax,wc=ax*by-ay*bx
   if((wa<0||wb<0||wc<0)&&(wa>0||wb>0||wc>0))continue
   let sum=wa+wb+wc
   if(Math.abs(sum)<1e-11)continue
   let depth=(wa*az+wb*bz+wc*cz)/sum
   if(depth>z){z=depth;which=g.tag}
  }
 }
 if(which<0){
   let d=16
   for(let [i,o] of anchors.entries())if(!isolate||i===selected){
    let [a,b]=tagPosition(o.p,i),dist=Math.hypot(x-a,y-b)
    if(dist<d){d=dist;which=i}
   }
 }
 if(which>=0)select(which)
}

hud.onpointerdown=e=>{e.preventDefault();if(pointers.size>=2)return;hud.setPointerCapture(e.pointerId);let [x,y]=coords(e);pointers.set(e.pointerId,[x,y]);gesture={x,y,sx:x,sy:y,moved:false};if(pointers.size===2){let [a,b]=pointers.values();gesture.dist=Math.hypot(...B(a,b));gesture.start=zoom;gesture.moved=true}}
hud.onpointermove=e=>{
 if(!pointers.has(e.pointerId)||!gesture)return
 let [x,y]=coords(e),g=gesture;pointers.set(e.pointerId,[x,y])
 if(pointers.size===2){fitted=-1;let [a,b]=pointers.values();zoom=clamp(g.start*Math.hypot(...B(a,b))/(g.dist||1),.55,6)}
 else if(!g.dist){let dx=x-g.x,dy=y-g.y;if(Math.hypot(x-g.sx,y-g.sy)>4)g.moved=true;if(e.shiftKey||pan){fitted=-1;camera.px+=dx;camera.py+=dy}else{camera.yaw-=dx*.009;camera.pitch=clamp(camera.pitch+dy*.009,-.28,1.56)}g.x=x;g.y=y}
 redraw()
}
hud.onpointerup=e=>{
 if(!pointers.delete(e.pointerId))return
 if(gesture&&!gesture.moved)pick(...coords(e))
 if(!pointers.size){gesture=null;return}
 const [x,y]=pointers.values().next().value
 gesture={x,y,sx:x,sy:y,moved:true}
}
hud.onpointercancel=e=>{if(!pointers.has(e.pointerId))return;gesture=null;pointers.clear()}
hud.onwheel=e=>{e.preventDefault();fitted=-1;zoom=clamp(zoom*Math.exp(-e.deltaY*.0013),.55,6);redraw()}
hud.ondblclick=()=>aim(selected)
hud.onkeydown=e=>{let a={ArrowLeft:'left',ArrowRight:'right','+':'more','-':'less',Home:'reset'}[e.key];if(a){e.preventDefault();action(a)}}
readouts.innerHTML=register.map(([tag,title],i)=>'<button data-pick="'+i+'" title="'+title+'"><i></i><span>'+tag+'</span></button>').join('')
for(let [i,button] of [...readouts.children].entries())button.onclick=()=>select(i)
initGL()
if(lab===21){const label=host.querySelector('#engine');if(label)label.title=rendererIssue||'WebGL active'}
home();build();const resize=new ResizeObserver(redraw);resize.observe(host);redraw()
return {action,renderer:gl?'WebGL':'Canvas 3D',graphics(){return {renderer:gl?'WebGL':'Canvas 3D',reason:rendererIssue}},inspect(i){selected=i;if(isolate||fitted>=0)aim(i);redraw()},update(data){
 const rebuild=lab===21?(info.tanks!==data.tanks||info.fast!==data.fast||!!info.pfr!==!!data.pfr||!!info.step!==!!data.step||data.step&&!!info.injection!==!!data.injection)
   :lab===22?(info.level1!==data.level1||info.level2!==data.level2)
   :lab===24&&info.path!==data.path
 if(lab===21){
  if(!data.pfr&&info.injection!==data.injection){phase=0;markerStep=0;paths.forEach(p=>{p.distance=0;p.stamp=markerTime})}
  if(data.step||!data.injection){strokeStart=null;strokeElapsed=0;stroke=0}
  else if(info.injection!==data.injection){
   strokeElapsed=0
   strokeStart=!reduced&&data.minutes===0&&(data.pfr||data.running)?performance.now():null
   stroke=strokeStart!==null?0:1
  }
 }
 info=data
 if(rebuild){
  const previous=paths
  build()
  if(lab===22&&data.seconds>data.delay)paths.forEach((p,j)=>p.distance=previous[j]?.distance||0)
 }
 if(rebuild||lab===21)redraw();else overlays()
},destroy(){dead=true;resize.disconnect();cancelAnimationFrame(rr);cancelAnimationFrame(markerFrame);if(gl){canvas.removeEventListener?.("webglcontextlost",onLost);gl.deleteBuffer(buffer);gl.deleteProgram(program)
 // The next reactor may be mounted on this same host immediately. A canvas
 // whose WebGL context was explicitly lost cannot be reused for that mount.
 if(lab===21&&canvas.parentNode===host)canvas.replaceWith(canvas.cloneNode(false))
 gl.getExtension('WEBGL_lose_context')?.loseContext()}}}
}
