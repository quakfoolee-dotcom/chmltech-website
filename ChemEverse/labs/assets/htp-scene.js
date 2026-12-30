// Renderer and mesh primitives adapted from the supplied H-301 V3.2.1. Units in m.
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
let vertices=[],groups=[],objects=[],paths=[],tags=[],hits=[];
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
  if(!gl)throw Error("WebGL unavailable");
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

  uniform float outline;
  uniform float shadow;
  varying vec3 N;
  varying vec3 C;
  varying vec3 P;
  void main(){
   vec3 p=pos;
   vec3 n=nor;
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
   N=n;C=col;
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
  fallback(e.message||'WebGL setup failed')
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
 const location=name=>gl.getUniformLocation(program,name);
 gl.uniform3fv(location("target"),camera.target);
 gl.uniform2f(location("angles"),camera.yaw,camera.pitch);
 gl.uniform2f(location("factor"),2*S/W,2*S/H);
 gl.uniform2f(location("offset"),2*camera.px/W,-2*camera.py/H);
 gl.uniform1f(location("night"),night?1:0);
 gl.uniform1f(location("outline"),0);
 function draw(o,shadow=false){
  if(!visible(o)||!o.count)return;
  gl.uniform3fv(location("shift"),exploded?o.shift:[0,0,0]);
  gl.uniform1f(location("metal"),o.metal);
  gl.uniform1f(location("alpha"),o.alpha);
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
function control(x,y,z,w=.29,h=.16,channel=0){
 b([x,y,z],[w,h,.078],navy);b([x,y,z+.04],[w*.92,h*.8,.012],enamel)
 b([x-.018,y+.008,z+.048],[w*.66,h*.48,.008],BLACK)
 for(let j=0;j<3;j++)Z(x+w*.36,y+.038-j*.036,z+.047,.01,.011,[water,orange,teal][j])
 displays.push({p:[x-.018,y+.008,z+.054],w:w*.63,id:group.tag,channel})
}
function handwheel(p,R,col){
 ring(p,R,R*.09,col,"y",28);
 for(let j=0;j<4;j++){
  const a=j*PI/2;
  cylinder(p,A(p,[R*Math.cos(a),0,R*Math.sin(a)]),R*.055,col,8);
 }
 cylinder(A(p,[0,-.009,0]),A(p,[0,.009,0]),R*.18,DARK,10);
}

// Equipment-specific animation uses the same transformed coordinates for
// the WebGL mesh and depth-buffered Canvas fallback. Time is illustrative.
let motionTime=0,lastMotion=0,lastDraw=0
const devices=[],flowLabels=[]
let obstacles=[]
function rotor(tag,i,j,x,y){
 begin(tag,'rotor')
 group.motion={i,j,x,y}
}
function arrows(points,service='carrier'){
 const p=points.map(a=>a.slice());p.service=service;paths.push(p)
}
function markService(service){paths.at(-1).service=service}
function boundary(name,x,y,z,side=-1){flowLabels.push({name,p:[x,y,z],side})}
function handValve(name,tag,x,y,z,r,col){
 begin(tag,'valve')
 X(x-1.4*r,y,z,2.8*r,r*1.3,BRASS)
 for(let side of [-1,1])X(x+side*r*1.27,y,z,side*r*.37,r*1.5,STEEL)
 V(x,y+.6*r,z,1.39*r,r*.7,DARK)
 V(x,y+1.96*r,z,.86*r,r*.24,STEEL)
 handwheel([x,y+2.81*r,z],1.44*r,col)
 boundary(name,x,y+3.04*r,z)
}
function moveRig(now){
 const dt=Math.min(100,Math.max(0,now-lastMotion))
 lastMotion=now
 motionTime+=dt*.003*(lab===11?(info.rpm||3000)/3000:lab===12?.75+.9*(info.velocity||.3):1)
 const cos=Math.cos(motionTime),sin=Math.sin(motionTime)
 for(const o of devices){
  if(!visible(o))continue
  const start=o.start*9,end=start+o.count*9
  if(!o.fixed)o.fixed=new Float32Array(vertices.slice(start,end))
  const {i,j,x,y,phase}=o.motion
  const v=o.fixed
  if(phase!==undefined){
   if(!info.fluidized)continue
   const lift=(phase===0?.004:.012)*Math.sin(2*motionTime+phase),drift=.007*Math.sin(motionTime+phase)
   for(let a=0;a<v.length;a+=9){
    vertices[start+a]=v[a]+drift
    vertices[start+a+1]=v[a+1]+lift
   }
  }else{
   for(let a=0;a<v.length;a+=9){
    const dx=v[a+i]-x,dy=v[a+j]-y
    vertices[start+a+i]=x+cos*dx-sin*dy
    vertices[start+a+j]=y+sin*dx+cos*dy
    vertices[start+a+i+3]=cos*v[a+i+3]-sin*v[a+j+3]
    vertices[start+a+j+3]=sin*v[a+i+3]+cos*v[a+j+3]
   }
  }
  if(gl)gl.bufferSubData(gl.ARRAY_BUFFER,start*4,new Float32Array(vertices.slice(start,end)))
 }
}
function boundaryLabels(ctx){
 if(!labels||exploded||isolate||S<135||Math.abs(camera.yaw)>.7||camera.pitch>.8)return
 const taken=obstacles.slice(),size=clamp(S*.045,9,12)
 for(const ob of displays){
  const [x,y]=project(ob.p),w=ob.w*S
  taken.push([x-w/2,y-15,w,30])
 }
 ctx.save();ctx.font='bold '+size+'px sans-serif';ctx.textAlign='center';ctx.textBaseline='middle'
 for(const {name,p,side} of flowLabels){
  const [x,y]=project(p),w=(name.length*.64+1)*size,h=1.65*size,l=x-w/2
  if(l<2||l+w>W-2)continue
  for(let j=0;j<3;j++){
   const edge=y+side*(6+j*(h+3)),t=edge-(side<0?h:0)
   if(t<2||t+h>H-2||taken.some(([a,b,c,d])=>l<a+c+2&&a<l+w+2&&t<b+d+2&&b<t+h+2))continue
   ctx.fillStyle='#183e57';ctx.fillRect(l,t,w,h);ctx.fillRect(x-.5,Math.min(y,edge),1,Math.abs(edge-y))
   ctx.fillStyle='#fff';ctx.fillText(name,x,t+h*.53,w-4)
   taken.push([l,t,w,h]);break
  }
 }
 ctx.restore()
}
function speedFactor(service){
 // Visual transport depends on the active model setting. It is not a clock.
 if(service==='heat')return clamp(Math.sqrt((info.flux||800)/(lab===13?800:10000)),.42,1.8)
 if(lab===9)return clamp(Math.sqrt((info.flow||12)/12)*15/(info.diameter||15),.4,2.4)
 if(lab===10||lab===11)return clamp(Math.sqrt((info.flow||25)/(lab===10?25:35)),.45,2)
 if(lab===12)return clamp(Math.sqrt((info.velocity||.3)/.3),.4,2)
 if(lab===14)return clamp(Math.sqrt((info.re||30000)/30000)*25/(info.bore||25),.42,2)
 if(lab===15)return Math.sqrt(service==='cold'?(info.cold||.25)/.25:(info.hot||.2)/.2)
 return 1
}


function build(){
 devices.length=flowLabels.length=0
 groups=[];objects=[];vertices=[];paths=[];displays.length=0
 begin(-2,'frame',.4)
 b([0,.081,0],[2.68,.055,.92],'#dae4eb');b([0,.049,0],[2.7,.025,.94],navy)
 for(let x of [-1.23,1.23])for(let z of [-.38,.38])V(x,0,z,.05,.057,DARK)
 for(let x of [-1.29,1.29])for(let z of [-.425,.425])bolt([x,.109,z],undefined,.009)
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
 // Teaching geometries are schematic. They do not define fabrication dimensions.
 const copper='#c9773b',aqua='#2bafa9',hot='#d9572b',cold='#1786aa',grey='#a3b8ca',ice='#d8eaf1'
 const line=(pts,r,col)=>{begin(-3,'pipe');t(pts,r,col,true)}
 const mount=(x,y,z,r)=>{
  upright(x,z,y-r,.043)
  b([x,y-r-.024,z],[.093,.047,.157],DARK)
  ring([x,y,z],r+.002,.01,STEEL,'x',24)
 }
 const sensor=(i,x,y,z,w,ch,col,side=-1)=>{
  add(i,x,y,z+.066,side)
  b([x,y,z],[w,.159,.103],navy)
  b([x,y,z+.052],[w-.015,.144,.008],ice)
  screen(x,y+.011,z+.065,w*.91,.09,ch)
  b([x,y-.053,z+.058],[w*.53,.012,.008],col)
  Z(x+w*.386,y-.053,z+.052,.016,.012,col)
 }
 const stud=(x,y,z,side)=>{
  X(x,y,z,.114*side,.03,STEEL)
  c([x+side*.025,y,z],[x+side*.066,y,z],.046,DARK,6)
 }
 // Closed, instrumented stack. The jaw travel is exaggerated to show changes of specimen.
 if(lab===13){
  const a=.048+.0021*(info.thickness??20),y=.553,z=.035
  begin(-2,'frame')
  for(let side of [-1,1]){
   const x=.613*side
   b([x,.458,z],[.078,.697,.665],grey)
   b([x,.139,z],[.227,.06,.734],navy)
   for(let dz of [-.31,.31])bolt([x+.076*side,.169,z+dz])
   X(x-.057,y,z,.114,.099,DARK)
   X(x,y,z,side*(a+.217-.613),.059,BRASS)
   if(side===-1){
    X(-.834,y,z,.213,.038,STEEL)
    ring([-.845,y,z],.19,.022,navy,'x')
    for(let j=0;j<5;j++)c([-.845,y,z],[-.845,y+.19*Math.cos(j*2*PI/5),z+.19*Math.sin(j*2*PI/5)],.012,DARK,8)
    X(-.89,y,z,.081,.045,DARK);X(-.989,y+.19,z,.15,.023,BLACK)
   }
  }
  for(let yy of [.307,.782])for(let zz of [-.249,.249]){
   X(-.674,yy,z+zz,1.348,.016,STEEL)
   for(let side of [-1,1])stud(.626*side,yy,z+zz,side)
  }
  // A guarded electric element and a serpentine coolant passage.
  for(let side of [-1,1]){
   let x=side*(a+.122),col=side<0?hot:cold,tag=side+1
   add(tag,x,y,z+.205,1)
   b([side*(a+.034),y,z],[.068,.481,.424],side<0?copper:STEEL)
   b([side*(a+.182),y,z],[.089,.493,.449],side<0?red:blue)
   const pts=[]
   for(let k=0;k<5;k++)for(let dz of [-1,1])pts.push([x,y-.168+k*.084,z+.165*dz*(k%2?-1:1)])
   t(pts,.023,side<0?orange:water,side>0)
   if(side>0)markService('coil')
   begin(tag,'housing',.32,.88,'Cover',[.21*side,.16,-.2])
   b([x,y,z],[.111,.479,.433],col)
   begin(tag)
   b([side*(a+.19),y,z+.228],[.049,.247,.009],enamel)
   for(let j=-4;j<=4;j++)b([side*(a+.19),y+.025*j,z+.234],[.032,.008,.005],col)
  }
  add(1,0,.633,z+.218)
  b([0,y,z],[a*2,.474,.432],'#e8be74')
  for(let k=-2;k<=2;k++)b([0,y+k*.081,z+.216],[a*1.83,.009,.004],'#9f6824')
  for(let dy of [-.115,0,.115])arrows([[-a-.04,y+dy,z+.226],[a+.04,y+dy,z+.226]],'heat')
  handValve('HV-401',2,.833,.259,-.396,.034,navy)
  boundary('Coolant in',1.125,.259,-.396,1)
  boundary('Return',1.125,.721,.395)
  // Heater supply on the left. The jacket connections clear the tie rods and cross member.
  begin(0)
  b([-1.058,.237,-.061],[.376,.254,.428],navy)
  screen(-1.058,.259,.168,.338,.113,2)
  for(let j=0;j<5;j++)b([-1.161+.051*j,.155,.157],[.026,.013,.009],j?grey:orange)
  for(let s of [-1,1])t([[-1.064,.318,-.211+s*.044],[-1.064,.368,-.352+s*.029],[-a-.123,.368,-.352+s*.029],...(s<0?[[-a-.122,.385,-.13]]:[[-a-.122,.864,-.323],[-a-.122,.864,.2],[-a-.122,.721,.2]])],.01,s<0?red:wire)
  line([[1.262,.259,-.396],[a+.122,.259,-.396],[a+.122,.385,-.396],[a+.122,.385,-.13]],.029,cold)
  line([[a+.122,.721,.2],[a+.122,.721,.395],[1.26,.721,.395]],.028,teal)
  for(let [yy,zz] of [[.259,-.396],[.721,.395]]){
   begin(2);flange(1.149,yy,zz,.033);mount(1.016,yy,Math.sign(zz)*.401,.03)
  }
  for(let side of [-1,1]){
   const i=side<0?3:4,p=side*(a+.033),x=.406*side
   sensor(i,x,1.067,z,.388,i-3,side<0?red:cold)
   V(p,.731,z,.092,.016,STEEL);V(p,.813,z,.044,.034,BRASS)
   t([[p,.841,z],[p,.918,z],[x,.918,z],[x,.992,z]],.014,DARK)
   V(x,.976,z,.021,.028,STEEL)
  }
 }else if(lab===14){
  const y=.62,z=.029,r=.031+.00065*(info.bore??25)
  line([[-1.29,y,z],[-1.062,y,z]],r,cold)
  handValve('HV-402',0,-1.198,y,z,.047,navy)
  boundary('In',-1.25,y,z,1)
  boundary('Out',1.222,y,z,1)
  arrows([[-1.062,y,z],[-.856,y,z]])
  add(0,-.958,y+.185,z)
  X(-1.062,y,z,.206,.079,teal);V(-.958,y+.061,z,.104,.023,STEEL)
  for(let x of [-1.085,-.836])flange(x,y,z,.048)
  control(-.958,y+.222,z,.361,.16,0)
  mount(-.955,y,z,.08)
  line([[-.856,y,z],[-.704,y,z]],r,cold)
  line([[.88,y,z],[1.292,y,z]],r,hot)
  add(1,-.198,y,z+.12,1)
  X(-.704,y,z,1.584,r,copper)
  for(let x of [-.683,.855]){
   X(x-.039,y,z,.078,.125,grey)
   X(x-.024,y,z,.048,.143,navy)
   mount(x,y,z,.143)
  }
  // Helical resistance heater wrapped round the tube. A removable jacket exposes the turns.
  const coil=[]
  for(let k=0;k<=228;k++)coil.push([-.63+k*1.434/228,y+(r+.011)*Math.sin(k*PI/6),z+(r+.011)*Math.cos(k*PI/6)])
  tube(coil,.01,orange,6)
  arrows([[-.704,y,z],[.88,y,z]])
  for(const x of [-.41,.53])for(const side of [-1,1])arrows([[x,y+side*.18,z],[x,y+side*r,z]],'heat')
  for(let x of [-.578,.752]){
   X(x-.049,y,z,.098,.112,DARK)
   for(let j=0;j<5;j++)X(x-.04+j*.018,y,z,.008,.117,STEEL)
  }
  begin(1,'jacket',.44,1,'Cover',[0,.284,-.213])
  X(-.55,y,z,1.28,.115,hot)
  for(let x of [-.486,-.386,.553,.653])X(x,y,z,.024,.12,STEEL)
  b([.098,y,z+.12],[.583,.082,.013],navy)
  for(let j=0;j<8;j++)b([-.15+.069*j,y,z+.129],[.029,.018,.004],orange)
  // Both probes share one axial station. The outer leg stops at the wall.
  // The second reaches the flow. Side arms offset the two instrument faces.
  const station=.092
  for(let s of [-1,1]){
   const x=s<0?-.275:.508,zz=s<0?z+r:z,col=s<0?hot:cold
   sensor(s<0?2:3,x,1.042,z,.405,s<0?1:2,col)
   t([[station,y+(s<0?.002:0),zz],[station,y+.168,zz],[station+s*.104,y+.242,zz],[x,y+.242,zz],...(s<0?[[x,y+.242,z]]:[]),[x,.973,z]],.013,STEEL)
   V(station,y+.109,zz,.055,.022,s<0?BRASS:navy)
   V(x,.918,z,.061,.032,DARK)
  }
  sensor(4,.09,.278,.169,.449,3,teal,1)
  b([.09,.242,.091],[.506,.266,.166],blue)
  for(let x of [-.275,.508]){
   let dx=x<0?-.092:.272
   t([[x,1.042,-.018],[x,1.042,-.216],[x,.261,-.216],[dx,.261,-.216],[dx,.261,.064]],.011,x<0?red:cold)
   V(dx,.372,.102,.026,.021,BRASS)
  }
 }else if(lab===15){
  const y=.743,z=.039,d=info.counter===false||info.counter===0?1:-1
  add(0,0,y,z+.102)
  X(-.81,y,z,1.62,.048,copper)
  for(let side of [-1,1]){
   let x=.663*side
   X(x-.053,y,z,.106,.144,navy)
   X(x-.013,y,z,.026,.148,STEEL)
   for(let j=0;j<8;j++){
    let a=j*PI/4
    c([x-.073,y+.119*Math.sin(a),z+.119*Math.cos(a)],[x+.073,y+.119*Math.sin(a),z+.119*Math.cos(a)],.009,STEEL,6)
   }
   mount(x,y,z,.146)
   flange(.776*side,y,z,.047)
   X(.51*side,y,z,.039*side,.116,teal)
   V(.512*side,.536,z,.139,.058,cold);V(.512*side,.556,z,.025,.075,STEEL)
  }
  // Hot fluid traverses the inner pipe left to right. The cold annulus reverses with the setting.
  arrows([[-.81,y,z],[.81,y,z]],'hot')
  boundary('Hot in',-1.19,y,z,1)
  boundary('Hot out',1.212,y,z,1)
  boundary('Cold in',-1.142*d,.286,.275,1)
  boundary('To user',1.15*d,.267,.292,1)
  handValve('HV-403',0,1.098,y,z,.043,navy)
  begin(0)
  for(let x of [-.307,0,.307])arrows([[x,y+.016,z],[x,y+.105,z]],'heat')
  arrows([[.817*d,.267,.292],[.817*d,.156,.292]],'loss')
  arrows([[-.512*d,.536,z],[-.512*d,y-.084,z],[.512*d,y-.084,z],[.512*d,.536,z]],'cold')
  begin(0,'shell',.27,.34,'Cover',[0,.286,-.186])
  X(-.624,y,z,1.248,.112,'#48b0e3')
  for(let x of [-.421,.383])X(x,y,z,.033,.116,STEEL)
  line([[-1.298,y,z],[-.81,y,z]],.043,red);markService('hot')
  line([[.81,y,z],[1.298,y,z]],.043,hot);markService('hot')
  for(let side of [-1,1]){
   let i=side===-1?1:2,x=.945*side
   sensor(i,x,1.043,z,.407,i-1,hot)
   X(x-.06,y,z,.12,.056,hot)
   V(x,y+.019,z,.201,.019,STEEL)
   V(x,y+.043,z,.056,.036,BRASS)
   V(x,.919,z,.047,.032,DARK)
   flange(1.19*side,y,z,.043)
  }
  // Off-bench inlet, core outlet, bare delivery line and delivered outlet.
  line([[-1.298*d,.286,.275],[-.512*d,.286,.275],[-.512*d,.286,z],[-.512*d,.536,z]],.034,cold);markService('cold')
  flange(-1.144*d,.286,.275,.031)
  mount(-.917*d,.286,.275,.034)
  line([[.512*d,.536,z],[.512*d,.267,z],[.512*d,.267,.292],[1.291*d,.267,.292]],.036,teal);markService('cold')
  sensor(3,.363*d,.442,.182,.36,2,teal,1)
  Z(.512*d,.442,z,.143,.017,STEEL);Z(.512*d,.442,.063,.043,.034,BRASS)
  begin(3,'transfer')
  X(.608*d,.267,.292,.438*d,.045,STEEL)
  for(let j=0;j<5;j++)X((.65+.079*j)*d,.267,.292,.02*d,.047,grey)
  sensor(4,1.075*d,.486,.292,.384,3,teal,2)
  V(1.075*d,.281,.292,.13,.016,STEEL)
  V(1.075*d,.295,.292,.043,.03,BRASS)
  mount(1.075*d,.267,.292,.037)
  flange(1.211*d,.267,.292,.032)
 }else if(lab===16){
  const x=.216,z=.025,u=-.561
  add(0,-.108,.237,.389,1)
  b([0,.177,0],[1.838,.145,.826],navy)
  b([0,.239,0],[1.813,.033,.804],STEEL)
  for(let s of [-1,1]){
   b([.891*s,.526,0],[.023,.558,.791],grey)
   b([0,.815,.392*s],[1.828,.038,.036],DARK)
   b([.892*s,.815,0],[.044,.038,.772],DARK)
   for(let d of [-1,1])b([.891*s,.53,.391*d],[.042,.555,.037],DARK)
  }
  for(let i=0;i<8;i++)b([-.785,.296+i*.056,.404],[i%2?.055:.119,.012,.009],navy)
  // Transparent bath, removable front panel and a visible water surface.
  begin(0,'water',.2,.15)
  b([0,.456,0],[1.741,.398,.752],water)
  begin(0,'wall',.1,.12,'Cover',[0,.041,.203])
  b([0,.524,.39],[1.784,.537,.012],'#76b9e0')
  begin(0,'back',.15,.32);b([0,.524,-.39],[1.784,.537,.012],'#79c6e6')
  add(1,u,1.023,-.041)
  b([u,.837,-.041],[.474,.038,.91],STEEL)
  V(u,.859,-.041,.046,.159,navy);V(u,.9,-.041,.201,.137,teal)
  V(u,1.097,-.041,.064,.14,DARK)
  for(let k=0;k<16;k++)V(u+.136*Math.cos(k*PI/8),.905,-.041+.136*Math.sin(k*PI/8),.194,.009,MOTOR)
  b([u,.996,.108],[.158,.12,.081],DARK)
  V(u,.382,-.041,.467,.015,STEEL);V(u,.338,-.041,.081,.034,BRASS)
  rotor(1,0,2,u,-.041)
  for(let j=0;j<4;j++){
   const a=j*PI/2,blade=(r,w)=>[u+r*Math.cos(a)-w*Math.sin(a),.379+w*.68,-.041+r*Math.sin(a)+w*Math.cos(a)]
   quad(blade(.019,-.024),blade(.161,-.043),blade(.161,.043),blade(.019,.024),STEEL)
  }
  const swirl=[]
  for(let j=0;j<=24;j++)swirl.push([u+.235*Math.cos(j*PI/12),.458,-.041+.235*Math.sin(j*PI/12)])
  paths.push(swirl)
  boundary('Closed bath',-.369,.665,.301)
  for(const side of [-1,1])arrows([[x+.14*side,.462,z],[x+.31*side,.462,z]],'heat')
  const loop=[]
  for(let j=0;j<=40;j++)loop.push([.047+.672*Math.cos(j*PI/20),.472+.115*Math.sin(j*PI/20),.266])
  arrows(loop,'cold')
  // The solid is held clear of the floor. Only the probe collar carries a temperature colour.
  const m=Number.isFinite(info.measured)?Math.max(0,Math.min(5,Math.floor((info.measured-20)/10))):-1
  add(2,x,.47,z+.084,1)
  const tint=['#8faab4','#ab927c','#c48049','#d77236','#e4642d','#ea4d21'][m]||grey
  V(x,.332,z,.256,.136,copper)
  for(let h of [.333,.576])ring([x,h,z],.141,.01,STEEL)
  for(let s of [-1,1]){
   V(x+.143*s,.332,z,.534,.008,DARK)
   b([x+.143*s,.845,z],[.043,.026,.838],grey)
   bolt([x+.143*s,.859,z])
  }
  X(x-.155,.33,z,.31,.009,DARK)
  sensor(3,x,1.064,z,.405,0,orange)
  V(x,.446,z,.55,.014,STEEL);V(x,.696,z,.068,.038,tint);V(x,.918,z,.069,.035,BRASS)
  sensor(4,.831,1.064,z,.407,1,cold)
  V(.728,.422,z,.565,.017,STEEL);V(.728,.918,z,.072,.034,BRASS)
  b([.811,.846,z],[.208,.039,.083],grey)
  V(.727,.864,z,.031,.034,navy)
  Z(.728,.428,z-.008,.019,.027,BRASS)
 }

 devices.push(...groups.filter(o=>o.motion))
 if(gl){gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(vertices),gl.STATIC_DRAW)}
}


const clamp=(a,l,h)=>Math.min(h,Math.max(l,a))
let fitted=-1
function home(y=-.293,p=.25){fitted=-1;camera={yaw:y,pitch:p,target:[0,.63,0],px:0,py:0,span:3.12};zoom=1;isolate=false}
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
  for(let j=o.start*9;j<9*(o.start+o.count);j+=27){
   let a=project(A(v.slice(j,j+3),delta)),b=project(A(v.slice(j+9,j+12),delta)),c=project(A(v.slice(j+18,j+21),delta));
   if(Math.abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))<.05)continue
   let f=(night ? .74 : 1)*(.56+.45*Math.abs(-.3*v[j+3]+.77*v[j+4]+.57*v[j+5]))+(o.tag===selected ? .085 : 0)
   faces.push([a[2]+b[2]+c[2],a,b,c,v.slice(j+6,j+9).map(t=>Math.round(t*f*255)),o.alpha])
  }
 }
 faces.sort((a,b)=>(b[5]===1)-(a[5]===1)||a[0]-b[0]);if(ctx.createImageData&&rasterize(faces,dpr))return
 ctx.lineWidth=.6
 for(let [,a,b,c,rgb,alpha] of faces){let k='rgba('+rgb.join(',')+','+alpha+')';ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.lineTo(c[0],c[1]);ctx.closePath();ctx.fillStyle=ctx.strokeStyle=k;ctx.fill();ctx.stroke()}
}
function channels(){
 const label=(x,s,p=2)=>Number.isFinite(x)?x.toFixed(p)+s:'—'
 const ref=(t)=>label(Number.isFinite(info.measured)?info.measured+t:null,' °C',2)
 if(lab===13)return [ref(20),label(20,' °C'),label(info.flux,' W/m²',0)]
 if(lab===14)return [Number.isFinite(info.re)?'Re '+info.re:'—',ref(30),label(30,' °C'),label(info.measured,' K')]
 if(lab===15)return [info.thi,info.tho,info.tco,info.delivered].map(x=>label(x,' °C'))
 return [label(info.measured,' °C'),label(20,' °C')]
}
function overlays(){
 if(dead)return
 if(!S||!W||!H)return
 let bounds=[]
 for(let [i,ob] of anchors.entries()){
  let el=readouts.children[i],[x,y]=project(ob.p);el.hidden=!labels||isolate&&i!==selected||x<0||x>W||y<0||y>H
  if(el.hidden)continue
  let width=el.offsetWidth||62,height=el.offsetHeight||28
  let left,top,cost=Infinity
  // Try both sides of the tag and reserve space for the numeric indicators.
  const pref=ob.offset<0?-1:1
  const exclusions=displays.filter(d=>d.w*S>=18&&(!isolate||d.id===selected)).map(d=>[...project(d.p),d.w*S/2])
  for(const side of [pref,-pref])for(const offset of [0,-1,1,-2,2])for(let j=0;j<=5;j++){
   const u=clamp(x-width/2+offset*(width+4),3,W-width-3)
   const v=clamp(y+(side<0?-height:0)+side*(Math.abs(ob.offset)*24+(height+4)*j),4,H-height-4)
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
 obstacles=bounds
 drawIndicators()
}
// Animated markers follow the actual centre lines during acquisition.
// They indicate direction only. Rates are indicative only.
let markerFrame=0,markerTime=0
function flowMarkers(ctx){
 if(!info.running||isolate||exploded||!host.clientWidth||!host.clientHeight)return
 const deficit=lab===11&&info.system!=null&&info.head!=null&&info.system>info.head
 if(deficit){
  ctx.save();ctx.fillStyle='#7f340b';ctx.fillRect(4,H-22,Math.min(W-8,248),19)
  ctx.fillStyle='white';ctx.font='bold 11px sans-serif';ctx.textAlign='left';ctx.textBaseline='middle'
  ctx.fillText('Insufficient head for selected flow',10,H-12,W-18);ctx.restore()
 }
 for(const path of paths){
  if(deficit||path.service==='coil'&&!cutaway||path.service==='loss'&&!(info.loss>0)||lab===16&&path.service==='heat'&&!(info.solid>20.01))continue
  let segments=path.slice(1).map((p,j)=>Math.hypot(...B(p,path[j])))
  let total=segments.reduce((sum,value)=>sum+value,0)
  if(total<.075)continue
  let pitch=total/Math.max(1,Math.round(total/(path.service==="coil"?.19:.31)))
  const dt=Math.max(0,Math.min(100,markerTime-(path.last??markerTime)))
  path.last=markerTime
  path.offset=((path.offset??(.5*pitch))+dt*.00022*speedFactor(path.service))%pitch
  for(let d=reduced ? .5*pitch:path.offset;d<total;d+=pitch){
   let rem=d,j=0
   while(j<segments.length-1&&rem>segments[j])rem-=segments[j++]
   let a=project(path[j]),b=project(path[j+1]),frac=rem/(segments[j]||1)
   let [x,y]=lerp(a,b,frac),dx=b[0]-a[0],dy=b[1]-a[1],len=Math.hypot(dx,dy)
   if(len<.3||x<0||x>W||y<0||y>H)continue
   let f=clamp(.027*S,3,8)/len,ex=f*dx,ey=f*dy
   ctx.beginPath()
   ctx.moveTo(x+.8*ex,y+.8*ey);ctx.lineTo(x-.7*ex-.6*ey,y-.7*ey+.6*ex);ctx.lineTo(x-.7*ex+.6*ey,y-.7*ey-.6*ex);ctx.closePath()
   const heat=path.service==='heat'||path.service==='loss',warm=path.service==='hot'
   ctx.strokeStyle=heat||warm?'#882a12':'#123f5a';ctx.lineWidth=.95;ctx.fillStyle=heat?'#ffc145':warm?'#fff1c7':path.service?'#baffff':'#efffce';ctx.fill();ctx.stroke()
  }
 }
 if(!reduced&&!markerFrame)markerFrame=requestAnimationFrame(animateMarkers)
}
function animateMarkers(now){
 markerFrame=0
 if(dead||!info.running||!host.clientWidth||!host.clientHeight)return
 if(now-markerTime<36){markerFrame=requestAnimationFrame(animateMarkers);return}
 markerTime=now
 if(devices.length&&!exploded&&(lab===16||cutaway||lab===12&&info.fluidized)&&now-lastDraw>(gl?50:225)){
  lastDraw=now;moveRig(now);if(gl)drawGL();else soft()
 }
 drawIndicators()
}
function drawIndicators(){
 const vals=channels()
 const ctx=hud.getContext('2d');ctx.setTransform(hud.width/W,0,0,hud.height/H,0,0);ctx.clearRect(0,0,W,H)
 flowMarkers(ctx)
 boundaryLabels(ctx)
 if(Math.cos(camera.yaw)>.45&&camera.pitch<.86)for(let ob of displays){
  if(isolate&&ob.id!==selected)continue
  const [x,y]=project(ob.p),val=vals[ob.channel];if(ob.w*S<18)continue
  ctx.font='bold '+clamp(ob.w*S/6,7,21)+'px monospace';ctx.fillStyle='#a7ffdf';ctx.textAlign='center';ctx.textBaseline='middle'
  ctx.save();ctx.translate(x,y);ctx.rotate(Math.atan(Math.sin(camera.pitch)*Math.tan(camera.yaw)));let face=ob.w*S*Math.cos(camera.yaw),ht=clamp(ob.w*S/4,9,27);ctx.fillStyle='#102936';ctx.fillRect(-face*.51,-ht/2,face*1.02,ht);ctx.fillStyle='#acffea';ctx.fillText(face<28?(val??'—').replace(/\s(?:K|W\/m²|°C)$/,''):val??'—',0,0,ob.w*S*Math.cos(camera.yaw));ctx.restore()
 }
}
function paint(){
 rr=0;if(dead)return
 W=host.clientWidth;H=host.clientHeight;if(!W||!H)return
 const reach=1.35*Math.abs(Math.sin(camera.yaw))+(exploded ? .65:.485)*Math.abs(Math.cos(camera.yaw))
 const rise=(exploded ? .735:.643)*Math.cos(camera.pitch)+reach*Math.abs(Math.sin(camera.pitch))
 let unit=Math.min(W/camera.span,H/(exploded?2.07:1.88),H*.47/rise)
 if(fitted>=0)fitSelected(fitted,unit)
 S=unit*zoom
 const ratio=Math.min(2,devicePixelRatio||1);hud.width=Math.round(W*ratio);hud.height=Math.round(H*ratio)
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
    let [a,b]=project(o.p),dist=Math.hypot(x-a,y-b)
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
initGL();if(!gl)ctx=canvas.getContext('2d')
home();build();const resize=new ResizeObserver(redraw);resize.observe(host);redraw()
return {action,renderer:gl?'WebGL':'Canvas 3D',graphics(){return {renderer:gl?'WebGL':'Canvas 3D',reason:rendererIssue}},inspect(i){selected=i;if(isolate||fitted>=0)aim(i);redraw()},update(data){
 const bin=v=>Number.isFinite(v)?clamp(Math.floor((v-20)/10),0,5):-1
 const rebuild=lab===13&&info.thickness!==data.thickness||lab===14&&info.bore!==data.bore||lab===15&&info.counter!==data.counter||lab===16&&bin(info.measured)!==bin(data.measured)
 info=data
 if(rebuild){build();redraw()}else overlays()
},destroy(){dead=true;resize.disconnect();cancelAnimationFrame(rr);cancelAnimationFrame(markerFrame);if(gl){canvas.removeEventListener?.('webglcontextlost',onLost);gl.deleteBuffer(buffer);gl.deleteProgram(program);gl.getExtension('WEBGL_lose_context')?.loseContext()}}}
}
