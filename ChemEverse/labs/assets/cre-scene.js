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
function tube(points,r,col,n=20,tangents=null){
 if(points.length<2)return;
 const rings=[],rgb=color(col);
 let previous=null;
 for(let i=0;i<points.length;i++){
  const u=tangents?.[i]||norm(B(points[Math.min(i+1,points.length-1)],points[Math.max(i-1,0)]));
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
 // Trim each straight to its tangent point. Use the arc tangent for every
 // section so a short bend next to a long straight cannot pinch the bore.
 const p=[],axes=[],pts=points.filter((v,i)=>!i||Math.hypot(...B(v,points[i-1]))>1e-8)
 if(pts.length<2)return
 const addPoint=(v,u)=>{p.push(v);axes.push(u)}
 const direction=j=>norm(B(pts[j+1],pts[j]))
 addPoint(pts[0],direction(0))
 for(let i=1;i<pts.length-1;i++){
  const b=pts[i],u=direction(i-1),v=direction(i)
  const dot=u.reduce((sum,x,j)=>sum+x*v[j],0)
  if(dot>.999999)continue
  const angle=Math.acos(Math.max(-1,dot)),tan=Math.tan(angle/2)
  const trim=Math.min(2.3*r*tan,Math.hypot(...B(b,pts[i-1]))*(i===1?.85:.47),
    Math.hypot(...B(b,pts[i+1]))*(i===pts.length-2?.85:.47))
  const radius=trim/tan,side=norm(B(v,K(u,dot))),start=B(b,K(u,trim))
  const steps=Math.ceil(8*angle/(PI/2))
  for(let j=0;j<=steps;j++){
   const a=angle*j/steps,co=Math.cos(a),si=Math.sin(a)
   addPoint(A(start,A(K(u,radius*si),K(side,radius*(1-co)))),A(K(u,co),K(side,si)))
  }
 }
 addPoint(pts.at(-1),direction(pts.length-2))
 tube(p,r,col,r<.015?8:16,axes)
 if(flow)paths.push(p)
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
function tint(id){
 if(id===undefined)return 0
 const c=id>=10?info.cells?.[(id-10)*4+3]:id===9?info.c:info.stages?.[id]??info.c
 return clamp(1-(c??info.C)/info.C,0,1)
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
  {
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
const offset=i=>[(i-3)*.027,0,.018*i]
const tagPosition=(p,i)=>project(exploded?A(p,offset(i)):p)
function build(){
 groups=[];objects=[];vertices=[];paths=[];mixVolumes=[];displays.length=0
 begin(-2,'frame',.4)
 {
  b([0,.081,0],[3.69,.055,1.1],'#dae4eb');b([0,.049,0],[3.71,.025,1.12],navy)
  for(let x of [-1.68,1.68])for(let z of [-.44,.44])V(x,0,z,.05,.057,DARK)
  for(let x of [-1.8,1.8])for(let z of [-.51,.51])bolt([x,.109,z],undefined,.009)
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
 const feed=-1.51,fy=.39
 const pipe=(i,pts,col=teal,speed=1,sig)=>{
  begin(i);t(pts,.024,col,speed>0)
  if(speed>0)Object.assign(paths.at(-1),{speed,signal:sig,utility:col===cold})
  group.signal=sig
 }
 const vessel=(i,x,r,sig,thermal=false)=>{
  begin(i);smallTank(i,x,0,.925,r,.26,.798,water)
  let liquid=groups.findLast(g=>g.tag===i&&g.layer==='charge')
  liquid.signal=sig
  begin(i);V(x,.325,0,.692,.013,STEEL)
  for(let y of [.36,.62]){
   begin(i);group.rotor=[x,0]
   b([x,y,0],[r*1.51,.038,.025],navy);b([x,y,0],[.025,.041,r*1.51],navy)
  }
  begin(i);V(x,.95,0,.05,.077,navy);V(x,1,0,.144,.066,MOTOR)
  for(let h=0;h<6;h++)V(x,1+h*.019,0,.007,.073,DARK)
  V(x,1.144,0,.017,.068,STEEL)
  if(thermal){
   begin(i,'wall',.18,.13,'Cover');V(x,.29,0,.485,r+.032,cold)
   begin(i);for(const y of [.29,.775])ring([x,y,0],r+.034,.011,STEEL)
  }
 }
 add(0,feed,.94,0);smallTank(0,feed,0,.89,.184,.26,.71,water)
 add(1,-1.222,fy,.03,1)
 b([-1.216,.136,0],[.255,.048,.25],navy);V(-1.22,.15,0,.21,.074,STEEL)
 Z(-1.22,fy,-.14,.245,.099,MOTOR);Z(-1.22,fy,.104,.038,.109,navy)
 for(let j=0;j<6;j++)Z(-1.22,fy,-.145+j*.022,.009,.108,STEEL)
 Z(-1.22,fy,.142,.012,.056,BRASS)
 X(feed+.166,fy,0,.038,.034,STEEL)
 pipe(1,[[feed+.166,fy,0],[-1.312,fy,0]],teal,lab===25?0:info.Q)
 X(-1.139,fy,0,.041,.036,STEEL)
 pipe(1,[[-1.129,fy,0],[-1.036,fy,0],[-1.036,.725,0],[-.94,.725,0]],teal,lab===25?0:info.Q)
 add(2,-.91,.725,0)
 if(lab===25)valve(-.91,.725,0,.039,false)
 else{
  X(-.94,.725,0,.13,.044,navy);for(const x of [-.948,-.818])X(x,.725,0,.016,.049,STEEL);V(-.89,.73,0,.144,.014,STEEL)
  screen(-.89,.903,0,.292,.125,0)
 }
 const inlet=lab===25?-.89:-.81
 let end
 if(lab===26){
  const xs=Array.from({length:info.N},(_,j)=>.145+(j-(info.N-1)/2)*.47)
  const par=info.route==='Parallel',main=info.Q*(1-info.bypass),split=-.755
  const branch=main/info.N,last=info.N-1
  const tee=(x,y,z,sign)=>{
   X(x-.041,y,z,.082,.031,teal)
   V(x,y,z,sign*.043,.03,teal)
   V(x,y+sign*.04,z,sign*.008,.032,STEEL)
  }
  for(let j=0;j<xs.length;j++){
   const x=xs[j],i=3+j,r=.171
   add(i,x,1.15,0);vessel(i,x,r,j)
   begin(i);Z(x,.485,.153,.088,.018,STEEL);screen(x,.485,.257,.31,.126,1+j)
   if(par){
    // Only split a header mesh at a real three-port fitting. At its blind
    // end the run curves directly into the vessel branch, even for N=1.
    const entry=[x,.965,-.28],drop=[[x,.70,-.28],[x,.70,-.161]]
    const supply=j?[[xs[j-1],.965,-.28]]:[[split,.725,-.28],[split,.965,-.28]]
    pipe(i,[...supply,entry,...(j===last?drop:[])],teal,branch*(info.N-j))
    if(j!==last){pipe(i,[entry,...drop],teal,branch);begin(i);tee(...entry,-1)}
    const junction=[x,.218,.356],exit=[[x,.34,.161],[x,.34,.356],junction]
    if(j){pipe(i,exit,teal,branch,j);begin(i);tee(...junction,1)}
    const discharge=j===last?[[1.102,.218,.356],[1.102,.405,.356],[1.102,.405,0]]:[[xs[j+1],.218,.356]]
    pipe(i,[...(j?[junction]:exit),...discharge],teal,branch*(j+1),j?undefined:0)
    begin(i);Z(x,.70,-.196,.041,.033,STEEL);Z(x,.34,.155,.043,.033,STEEL)
   }else{
    if(j)pipe(i,[[xs[j-1]+.162,.405,0],[x-.235,.405,0],[x-.235,.725,0],[x-.162,.725,0]],teal,main,j-1)
    begin(i);X(x-.189,.725,0,.034,.031,STEEL);X(x+.155,.405,0,.034,.031,STEEL)
   }
  }
  const takeoff=[split,.725,par?-.28:0]
  pipe(2,par?[[inlet,.725,0],[split,.725,0],takeoff]:[[inlet,.725,0],takeoff],teal,info.Q)
  if(!par)pipe(2,[takeoff,[xs[0]-.162,.725,0]],teal,main)
  begin(2)
  if(par){Z(split,.725,-.324,.088,.032,teal);V(split,.725,-.28,.042,.031,teal)}
  else{X(split-.035,.725,0,.07,.03,teal);Z(split,.725,-.044,.044,.031,teal)}
  end=info.N+3
  add(end,-.61,1.159,-.437)
  pipe(end,[takeoff,[split,.725,-.437],[split,1.159,-.437],[1.102,1.159,-.437],[1.102,.405,-.437],[1.102,.405,0]],info.bypass?copper:DARK,info.Q*info.bypass)
  valve(-.61,1.159,-.437,.034,info.bypass>0)
  add(++end,1.102,.405,0,1)
  if(!par)pipe(end,[[xs.at(-1)+.162,.405,0],[1.102,.405,0]],teal,main)
  X(1.06,.405,0,.1,.067,BRASS)
  Z(1.102,.405,-.082,.033,.035,STEEL)
  if(par)Z(1.102,.405,.049,.033,.035,STEEL)
 }else if(lab===27){
  add(3,.2,1.18,0)
  const firstY=1.093,pitch=.172,bendR=pitch/2
  for(let x of [-.4,.8]){upright(x,-.133,1.153,.046);for(let j=0;j<5;j++)Z(x,firstY-j*pitch,-.13,.14,.022,STEEL)}
  pipe(3,[[inlet,.725,0],[-.706,.725,0],[-.706,firstY,0],[-.52,firstY,0]],teal,info.Q)
  begin(3);c([-.628,firstY,0],[-.52,firstY,0],.025,STEEL,24,.052)
  X(-.534,firstY,0,.023,.057,navy)
  // Full-bore 180 degree returns, tangent to consecutive straight passes.
  for(let i=0;i<5;i++){
   const a=i%2?.92:-.52,y=firstY-i*pitch,dx=i%2?-1:1
   for(let j=0;j<8;j++){
    const x=a+dx*.18*j
    begin(3);X(x,y,0,dx*.18,.052,water);group.signal=10+i*8+j
   }
   const e=a+dx*1.44,pts=[[a,y,0],[e,y,0]]
   if(i<4){
    const arc=Array.from({length:21},(_,k)=>[e+dx*bendR*Math.sin(k*PI/20),y-bendR*(1-Math.cos(k*PI/20)),0])
    begin(3);group.signal=17+i*8;tube(arc,.052,water,20,arc.map((_,k)=>[dx*Math.cos(k*PI/20),-Math.sin(k*PI/20),0]))
    pts.push(...arc.slice(1))
    for(const h of [y,y-pitch])X(e-dx*.016,h,0,dx*.02,.055,STEEL)
   }
   paths.push(Object.assign(pts,{speed:info.Q,signal:14+i*8}))
   for(let x of [-.4,.8])X(x-.018,y,0,.036,.063,STEEL)
  }
  for(let j=0;j<3;j++){
   const x=[.56,.20,-.16][j],y=firstY-(j+1)*pitch
   add(4+j,x,y,.183,j===2?1:-1);Z(x,y,.048,.103,.021,BRASS);screen(x,y,.173,.275,.117,j+1)
  }
  end=6;pipe(3,[[.92,.405,0],[1.102,.405,0]],teal,info.Q,49)
  begin(3);c([.92,.405,0],[1.028,.405,0],.052,STEEL,24,.025)
  X(.911,.405,0,.023,.057,navy)
 }else{
  add(3,0,1.15,0);vessel(3,0,.33,0,true)
  pipe(2,[[inlet,.725,0],[-.57,.725,0],[-.57,1.073,0],[-.186,1.073,0],[-.186,.942,0]],teal,lab===25?0:info.Q)
  begin(2);V(-.186,.946,0,.021,.045,STEEL);V(-.186,.967,0,.013,.034,navy)
  begin(3);X(.321,.405,0,.078,.035,STEEL);X(.382,.405,0,.023,.046,navy)
  // Bottom coolant supply and upper return terminate on the jacket, clear of the rims.
  for(let side of [-1,1]){
   let h=side<0?.35:.71
   begin(4);X(side*.357,h,0,side*.044,.034,STEEL);X(side*.39,h,0,side*.016,.041,navy)
  }
  add(4,-.759,.35,.34,1)
  let util=lab===25?1:info.UA>0?1:0
  pipe(4,[[-1.02,.35,.34],[-.512,.35,.34],[-.512,.35,0],[-.36,.35,0]],cold,util)
  X(-1.02,.35,.34,.026,.034,STEEL);X(-1.021,.35,.34,.002,.02,BLACK)
  valve(-.759,.35,.34,.036,!!util)
  pipe(4,[[.36,.71,0],[.84,.71,0],[.84,.94,0],[1.163,.94,0]],cold,util)
  X(1.137,.94,0,.026,.034,STEEL);X(1.162,.94,0,.002,.02,BLACK)
  add(5,.354,1.07,0);V(.169,.46,0,.61,.014,BRASS);V(.169,.945,0,.026,.032,STEEL)
  V(.169,1.045,0,.05,.024,STEEL);X(.169,1.07,0,.065,.016,STEEL);screen(.39,1.07,0,.349,.146,1)
  end=5
  if(lab===25){
   add(++end,.756,.405,0,1);pipe(end,[[.33,.405,0],[1.326,.405,0],[1.326,.31,0]],DARK,0)
   valve(.756,.405,0,.035,false)
   begin(end,'wall',.1,.28);V(1.326,.112,0,.148,.078,ice)
   begin(end);ring([1.326,.26,0],.077,.005,STEEL);V(1.326,.299,0,.02,.027,STEEL)
  }else pipe(3,[[.33,.405,0],[1.102,.405,0]],teal,info.Q,0)
 }
 if(lab===25){
  add(end+1,0,.55,.425,1);Z(0,.55,.31,.105,.018,BRASS);screen(0,.55,.43,.404,.151,5)
 }else{
  add(end+1,1.35,.64,0);pipe(end+1,[[1.102,.405,0],[1.739,.405,0]],teal,info.Q,9)
  X(1.22,.405,0,.226,.063,MOTOR);V(1.336,.44,0,.16,.02,STEEL)
  screen(1.336,.643,0,.376,.145,5)
  for(let x of [1.21,1.43])flange(x,.405,0,.043)
  upright(1.336,0,.347)
  X(1.715,.405,0,.024,.034,STEEL);X(1.739,.405,0,.001,.021,BLACK)
 }
 add(end+2,1.484,1.086,-.28);upright(1.484,-.28,1.079)
 screen(1.484,1.084,-.28,.398,.155,6)
 // In exploded view keep the readouts attached to their parent geometry.
 for(let g of groups)if(g.tag>=0)g.shift=offset(g.tag)

 vertices=new Float32Array(vertices)
 if(gl){gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,vertices,gl.STATIC_DRAW)}
}


const clamp=(a,l,h)=>Math.min(h,Math.max(l,a))
let fitted=-1
function home(y=true?.109:-.293,p=true?.317:.25){fitted=-1;camera={yaw:y,pitch:p,target:[0,.63,0],px:0,py:0,span:true?4.04:3.12};zoom=1;isolate=false}
// Fallback renderer for browsers without WebGL. Depth-test each covered pixel so
// an oblique view of a cabinet cannot obscure its own front controls.
let bitmap=null,depth=null
function rasterize(faces,dpr){
 const w=canvas.width,h=canvas.height
 if(bitmap?.width!==w||bitmap.height!==h){
  bitmap=ctx.createImageData(w,h)
  depth=new Float32Array(w*h)
 }
 if(!bitmap?.data)return false
 const data=bitmap.data
 data.fill(0);depth.fill(-Infinity)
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
   const p=[v[j],v[j+1],v[j+2]]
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
   faces.push([a[2]+b[2]+c[2],a,b,c,[v[j+6],v[j+7],v[j+8]].map((t,i)=>Math.round((t*(1-strength)+strength*[1,.25,.025][i])*f*255)),o.alpha+(o.alpha<1?.32*strength:0)])
  }
 }
 faces.sort((a,b)=>(b[5]===1)-(a[5]===1)||a[0]-b[0]);if(ctx.createImageData&&rasterize(faces,dpr))return
 ctx.lineWidth=.6
 for(let [,a,b,c,rgb,alpha] of faces){let k='rgba('+rgb.join(',')+','+alpha+')';ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.lineTo(c[0],c[1]);ctx.closePath();ctx.fillStyle=ctx.strokeStyle=k;ctx.fill();ctx.stroke()}
}
function channels(){return info.channels}
// Each pass accounts for one fifth of the teaching length, as in Schematic.
function probe32(percent){
 const z=percent/20,i=Math.floor(z),d=i%2?-1:1,y=1.093-i*.172
 if(z===i&&i>0&&i<5)return [i%2?1.006:-.606,y+.086,0]
 return [(i%2?.92:-.52)+d*1.44*(z-i),y,0]
}
function probePixel(){
 if(lab!==27||!Number.isFinite(info.position)||isolate&&selected!==3)return null
 return tagPosition(probe32(info.position),3)
}
function overlays(){
 if(dead)return
 if(!S||!W||!H)return
 let bounds=[]
 for(let [i,ob] of anchors.entries()){
  let position=lab===21&&i===0&&!info.step?A(ob.p,[0,-.210*stroke,0]):ob.p
  let el=readouts.children[i],[x,y]=tagPosition(position,i);el.hidden=!labels||isolate&&i!==selected||x<0||x>W||y<0||y>H
  if(el.hidden)continue
  if(lab===26&&i>=3&&i<3+info.N){
   el.lastChild.style.borderLeft='5px solid '+['#1f49c4','#b64317','#087663','#7832ad'][i-3]
  }
  let width=el.offsetWidth||62,height=el.offsetHeight||28
  let left,top,cost=Infinity
  // Try both sides of the tag and reserve space for the numeric indicators.
  const pref=ob.offset<0?-1:1
  const exclusions=displays.filter(d=>d.w*S>=18&&(!isolate||d.id===selected)).map(d=>[...tagPosition(d.p,d.id),d.w*S/2])
  const probe=probePixel();if(probe)exclusions.push([...probe,12])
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
let markerFrame=0,markerTime=0
// Rates encode relative throughput. The clocks integrate smoothly when the
// controls change, and instrument noise never drives a hydraulic animation.
function rate(path){
 return Math.sqrt(path.speed||1)
}
let markerStep=0,pumpAngle=0,columnTravel=0
function flowMarkers(ctx){
 const cstr=lab===21&&!info.pfr
 if((!info.running&&!(cstr&&info.injection))||isolate||exploded||!host.clientWidth||!host.clientHeight)return
 for(const path of paths){
  const speed=rate(path)
  if(!(speed>0))continue
  if(path.stamp!==markerTime){
   if(info.running)path.distance=(path.distance||0)+markerStep*(cstr?.00036*Math.sqrt(speed):.00022*speed)
   path.stamp=markerTime
  }
  let segments=path.slice(1).map((p,j)=>Math.hypot(...B(p,path[j])))
  let total=segments.reduce((sum,value)=>sum+value,0)
  if(total<(true?.082:.11))continue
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
   ctx.strokeStyle='#1a465e';ctx.lineWidth=.8;ctx.fillStyle=path.utility?'#68ffff':(!cstr&&(tint(path.signal))>.22)?'#ffbb5e':'#efffce';ctx.fill();ctx.stroke()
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
 advanceMotion(now)
 if(gl)drawGL()
 drawIndicators()
}
function drawIndicators(){
 const vals=channels()
 const ctx=hud.getContext('2d');ctx.setTransform(hud.width/W,0,0,hud.height/H,0,0);ctx.clearRect(0,0,W,H)
 flowMarkers(ctx)
 if(strokeStart!==null&&!markerFrame&&(info.running||info.pfr))markerFrame=requestAnimationFrame(animateMarkers)
 if(Math.cos(camera.yaw)>.45&&camera.pitch<.86)for(let ob of displays){
  if(isolate&&ob.id!==selected)continue
  const [x,y]=tagPosition(ob.p,ob.id),val=vals[ob.channel];if(ob.w*S<18)continue
  ctx.font='bold '+clamp(ob.w*S/6,7,21)+'px monospace';ctx.fillStyle='#a7ffdf';ctx.textAlign='center';ctx.textBaseline='middle'
  ctx.save();ctx.translate(x,y);ctx.rotate(Math.atan(Math.sin(camera.pitch)*Math.tan(camera.yaw)));let face=ob.w*S*Math.cos(camera.yaw),ht=clamp(ob.w*S/4,9,27);ctx.fillStyle='#102936';ctx.fillRect(-face*.51,-ht/2,face*1.02,ht);ctx.fillStyle='#acffea';ctx.fillText(face<28?(val??'—').replace(/\s(?:rpm|L\/min|kg\/h|kg\/s|kW|cm|min|\/min)$/,''):val??'—',0,0,ob.w*S*Math.cos(camera.yaw));ctx.restore()
 }
 const probe=probePixel()
 if(probe){
  ctx.save()
  ctx.beginPath();ctx.arc(probe[0],probe[1],clamp(.068*S,7,14),0,2*PI)
  ctx.lineWidth=5;ctx.strokeStyle='#fff';ctx.stroke()
  ctx.lineWidth=3;ctx.strokeStyle='#cf5200';ctx.stroke()
  ctx.restore()
 }
}
function paint(){
 rr=0;if(dead)return
 W=host.clientWidth;H=host.clientHeight;if(!W||!H)return
 const reach=(true?(exploded?2.01:1.86):(exploded?1.51:1.35))*Math.abs(Math.sin(camera.yaw))+(exploded ? .82:true?.56:.485)*Math.abs(Math.cos(camera.yaw))
 const rise=(exploded ? .77:.643)*Math.cos(camera.pitch)+reach*Math.abs(Math.sin(camera.pitch))
 let unit=Math.min(W/(exploded?(true?4.54:3.36):camera.span),H/(exploded?2.07:1.88),H*.47/rise)
 if(fitted>=0)fitSelected(fitted,unit)
 S=unit*zoom
 const ratio=Math.min(2,devicePixelRatio||1);if(hud.width!==Math.round(W*ratio))hud.width=Math.round(W*ratio);if(hud.height!==Math.round(H*ratio))hud.height=Math.round(H*ratio)
 advanceMotion(performance.now())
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
{const label=host.querySelector('#engine');if(label)label.title=rendererIssue||'WebGL active'}
home();build();const resize=new ResizeObserver(redraw);resize.observe(host);redraw()
return {action,renderer:gl?'WebGL':'Canvas 3D',graphics(){return {renderer:gl?'WebGL':'Canvas 3D',reason:rendererIssue}},inspect(i){selected=i;if(isolate||fitted>=0)aim(i);redraw()},update(data){
 const rebuild=info.N!==data.N||info.route!==data.route||info.Q!==data.Q||info.bypass!==data.bypass||info.UA!==data.UA
 info=data
 if(rebuild){
  const previous=paths
  build()
  if(lab===22&&data.seconds>data.delay)paths.forEach((p,j)=>p.distance=previous[j]?.distance||0)
 }
 redraw()
},destroy(){dead=true;bitmap=depth=null;vertices=[];resize.disconnect();cancelAnimationFrame(rr);cancelAnimationFrame(markerFrame);if(gl){canvas.removeEventListener?.("webglcontextlost",onLost);gl.deleteBuffer(buffer);gl.deleteProgram(program)
 // The next reactor may be mounted on this same host immediately. A canvas
 // whose WebGL context was explicitly lost cannot be reused for that mount.
 if(canvas.parentNode===host)canvas.replaceWith(canvas.cloneNode(false))
 gl.getExtension('WEBGL_lose_context')?.loseContext()}}}
}
