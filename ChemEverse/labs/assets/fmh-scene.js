// Renderer and mesh primitives adapted from the supplied H-301 V3.2.1. Units in m.
function mountBench(host,lab,register,select,initial){
const PI=Math.PI;let canvas=host.querySelector('canvas');const hud=host.querySelector('.glass'),readouts=host.querySelector('.labels')
let selected=Number.isInteger(initial?.selected)&&initial.selected>=0&&initial.selected<5?initial.selected:0,selectedPart='',cutaway=false,night=false,exploded=false,currentCamera='',isolate=false,frame=true,labels=true,run=false,info=initial??{},zoom=1,pan=false,dead=false,rr=0,ctx=null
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
let camera={target:[5.25,1,0],yaw:-.12,pitch:.23,span:11.7,px:0,py:0};
let destination=null;
let pointers=new Map(),gesture=null;
let assemblyAngle=0;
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
  uniform float spin;
  uniform float outline;
  uniform float shadow;
  varying vec3 N;
  varying vec3 C;
  varying vec3 P;
  void main(){
   vec3 p=pos;
   vec3 n=nor;
   if(abs(spin)>0.000001){
    float a=cos(spin),b=sin(spin);
    vec2 yz=p.yz-vec2(0.285,0.17);
    p.yz=vec2(a*yz.x-b*yz.y,b*yz.x+a*yz.y)+vec2(0.285,0.17);
    n.yz=vec2(a*n.y-b*n.z,b*n.y+a*n.z);
   }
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
  uniform float clipPart;
  uniform float outline;
  void main(){
   if(clipPart>0.5 && P.z>(clipPart>1.5?-0.12:0.17))discard;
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
function handwheel(p,R,col){
 ring(p,R,R*.09,col,"y",28);
 for(let j=0;j<4;j++){
  const a=j*PI/2;
  cylinder(p,A(p,[R*Math.cos(a),0,R*Math.sin(a)]),R*.055,col,8);
 }
 cylinder(A(p,[0,-.009,0]),A(p,[0,.009,0]),R*.18,DARK,10);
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
  gl.uniform1f(location("spin"),o.part==="Impeller"?assemblyAngle:0);
  gl.uniform1f(location("shadow"),shadow?1:0);
  gl.uniform1f(location("clipPart"),cutaway&&currentCamera==="tank"&&o.tag==="TK-301"?2:cutaway&&!exploded&&o.part==="Volute"?1:0);
  gl.uniform1f(location("highlight"),
   selectedPart?Number(o.part===selectedPart):Number(o.tag===selected&&selected!=="H-301"));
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
 const pick=groups.filter(o=>selectedPart?o.part===selectedPart:selected!=="H-301"&&o.tag===selected);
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
function support(x,z,h){
 b([x,h/2+.1,z],[.03,h,.032],STEEL);b([x,.115,z],[.12,.034,.12],DARK)
 for(const i of [-1,1])bolt([x+.043*i,.132,z+.034])
}
function flask(i,x,z,H=.64){
 add(i,x,.13+H,z)
 V(x,.105,z,.055,.242,DARK);V(x,.16,z,.37,.211,water)
 for(let j=0;j<10;j++)b([x-.05,.2+j*.05,z+.218],[j%2?.032:.06,.006,.008],navy)
 for(let a=0;a<6;a++){let dx=.232*Math.cos(a*PI/3),dz=.232*Math.sin(a*PI/3);V(x+dx,.15,z,H,.006,STEEL)}
 V(x,.106+H,z,.03,.245,STEEL);ring([x,.15,z],.232,.016,STEEL)
 V(x,.14+H,z,.047,.06,DARK)
 begin(i,'shell',.2,.26,'Cover',[0,.27,0]);V(x,.157,z,H-.05,.224,'#9fe2f8')
}
function pump(i,x,y,z,guard=false){
 add(i,x,y,z,1)
 b([x+.06,.14,z],[.62,.072,.32],navy)
 b([x+.16,y-.123,z],[.24,.079,.22],teal)
 X(x+.024,y,z,.255,.134,teal)
 for(let j=0;j<14;j++){let a=j*PI/7;X(x+.035,y+.134*Math.cos(a),z+.134*Math.sin(a),.219,.01,MOTOR)}
 X(x+.28,y,z,.062,.131,DARK);X(x-.11,y,z,.14,.038,STEEL)
 b([x+.15,y+.148,z],[.12,.055,.12],DARK)
 begin(i,'volute',.7,1,'Cover',[-.13,.08,.11])
 X(x-.19,y,z,.12,.14,blue);X(x-.206,y,z,.026,.15,STEEL);X(x-.25,y,z,.05,.055,blue)
 for(let k=0;k<8;k++){let a=k*PI/4;X(x-.222,y+.125*Math.cos(a),z+.125*Math.sin(a),.02,.011,navy)}
 rotor(i,1,2,y,z)
 for(let j=0;j<8;j++){
  const a=j*PI/4,tip=(r,d)=>[x-.121,y+r*Math.cos(a+d),z+r*Math.sin(a+d)]
  c(tip(.032,0),tip(.108,.28),.012,BRASS,8)
 }
 X(x-.136,y,z,.045,.039,STEEL)
 if(guard){begin(i,'guard',.3,1,'Cover',[0,.05,.31]);b([x-.02,y+.041,z],[.116,.21,.203],YELLOW)
 for(let k=0;k<6;k++)b([x-.062+k*.017,y+.04,z+.102],[.006,.12,.006],navy)}
}
function meter(i,x,y,z,chan){
 add(i,x,y+.17,z)
 X(x-.115,y,z,.23,.069,blue)
 for(let u of [-1,1])flange(x+.111*u,y,z,.039)
 V(x,y+.05,z,.12,.023,STEEL);control(x,y+.208,z,.327,.128,chan)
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
 if(!labels||exploded||isolate||S<90||Math.abs(camera.yaw)>.7||camera.pitch>.8)return
 const taken=obstacles.slice(),size=clamp(S*.045,9,12)
 for(const ob of displays){
  const [x,y]=project(ob.p),w=ob.w*S
  taken.push([x-w/2,y-15,w,30])
 }
 ctx.save();ctx.font='bold '+size+'px sans-serif';ctx.textAlign='center';ctx.textBaseline='middle'
 for(const {name,p,side} of flowLabels){
  if(S<135&&name!=="H"&&name!=="L")continue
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
 // Each fixture is a schematic equipment assembly. Displayed dimensions are not survey measurements.
 const pipe=(pts,r=.029,col=water)=>{begin(-3,'pipe');t(pts,r,col,true)}
 const transmitter=(i,x,y,z,ch,span=.35)=>{
  add(i,x,y,z+.095,1)
  support(x,z-.058,y-.1)
  Z(x,y,z-.09,.18,.115,blue)
  Z(x,y,z+.075,.036,.116,STEEL)
  Z(x,y,z+.107,.014,.105,navy)
  screen(x,y,z+.128,span,.098,ch)
  for(let j of [-1,1]){
   X(x+.102*j,y,z,.061*j,.029,STEEL)
   V(x+.135*j,y-.036,z,.072,.019,BRASS)
   V(x+.135*j,y-.004,z,.036,.015,j===1?blue:red)
  }
 }
 const impulse=(pts,col)=>{
   const [a,b,z]=pts[0]
   const q=pts[1]
   c(pts[0],lerp(pts[0],q,.36),.015,BRASS,10)
   t(pts,.009,col)
 }
 const y=.335
 if(lab===9){
  flask(0,-1.042,.02,.67)
  pump(1,-.446,y,.062,true)
  arrows([[-.69,y,.062],[-.58,y,.062],[-.58,.413,.062]])
  arrows([[-.393,.716,.062],[-.165,.716,.062]])
  arrows([[-.021,.716,.062],[1.101,.716,.062]])
  pipe([[-.843,y,.062],[-.69,y,.062]],.037)
  flange(-.766,y,.062,.033)
  pipe([[-.58,.413,.062],[-.58,.716,.062],[-.393,.716,.062]])
  meter(2,-.28,.716,.062,0)
  pipe([[-.165,.716,.062],[-.021,.716,.062]])
  add(3,.529,.716,.062)
  X(-.035,.716,.062,1.14,.011+.0012*(info.diameter??15),water)
  for(let x of [.015,1.053]){
   flange(x,.716,.062,.033)
   upright(x,.062,.66,.028)
  }
  b([.54,.805,.061],[1.024,.061,.019],enamel)
  for(let j=0;j<39;j++)b([.068+j*.024,.789+(j%5?0:.008),.072],[.004,j%5?.023:.039,.003],navy)
  for(let x of [.057,1.019])V(x,.742,.061,.054,.009,DARK)
  begin(3,'shell',.61,.6,'Cover',[0,.222,.071])
  X(.063,.716,.062,.927,.025+.0012*(info.diameter??15),STEEL)
  pipe([[1.101,.716,.062],[1.18,.716,.062],[1.18,.716,-.314],[1.18,.991,-.314],[-1.042,.991,-.314],[-1.042,.991,.02],[-1.042,.49,.02]],.026,'#33789e')
  for(let x of [1.18,-.399])upright(x,-.314,.97)
  transmitter(4,.536,.38,.112,1)
  for(let s of [-1,1]){
   const x=.536+s*(.145+.071*(info.span??2))
   boundary(s<0?'H':'L',x,.62,.062,1)
   impulse([[x,.703,.062],[x,.573,.062],[x,.38,.062],[x,.38,.112],[.536+.15*s,.38,.112]],s===1?blue:red)
  }
 }else if(lab===10){
  const m=info?.meter||1
  // A controlled upstream head is maintained outside the scope of the balance.
  const x=-1.037
  add(0,x,.921,.019)
  for(let dx of [-.149,.149])for(let dz of [-.149,.149])upright(x+dx,dz,.677,.04)
  b([x,.677,0],[.514,.035,.485],navy)
  V(x,.697,0,.027,.231,DARK)
  V(x,.724,0,.327,.209,water)
  for(let j=0;j<6;j++)b([x-.06,.764+j*.046,.212],[j%2?.045:.075,.006,.007],navy)
  begin(0,'shell',.35,.32,'Cover',[-.071,.12,-.139]);V(x,.717,0,.391,.218,'#c0dbed')
  begin(0,'lid',.76,1,'Cover',[0,.14,0]);V(x,1.092,0,.032,.233,STEEL)
  c([x,1.124,0],[x,1.174,0],.209,STEEL,36,.086)
  V(x,1.168,0,.046,.051,DARK)
  pipe([[-.84,.823,0],[-.67,.823,0]],.036)
  handValve('HV-302',0,-.756,.823,0,.036,navy)
  const throat=.065*(info.beta??.5)
  if(m===3)arrows([[-.19,.56,0],[-.19,1.123,0]])
  else arrows([[-.67,.823,0],[.509,.823,0]])
  if(m===3){
   pipe([[-.67,.823,0],[-.525,.823,0],[-.525,.56,0],[-.19,.56,0]],.03)
   add(1,-.19,.863,0)
   for(let yy of [.56,1.123]){
    V(-.19,yy-.048,0,.096,.097,blue)
    V(-.19,yy-.028,0,.022,.101,STEEL)
   }
   b([-.081,.845,0],[.062,.574,.019],enamel)
   for(let j=0;j<=16;j++)b([-.092,.631+j*.026,.012],[j%4?.025:.041,.006,.008],navy)
   V(-.19,.592,0,.5,.005,STEEL)
   const travel=.383*Math.max(0,Math.min(1,(info.flow??0)/44))
   begin(1,'bob',.37,1,'Float',[.201,0,.06])
   c([-.19,.627+travel,0],[-.19,.67+travel,0],.019,orange,18,.044)
   V(-.19,.67+travel,0,.012,.045,red)
   begin(1,'glass',.19,.33,'Cover',[.351,0,.113])
   c([-.19,.6,0],[-.19,1.087,0],.06,'#81bed9',30,.078)
   pipe([[-.19,1.123,0],[.348,1.123,0],[.348,.823,0],[.509,.823,0]])
  }else{
   add(1,-.164,.823,0)
   X(-.67,.823,0,.256,.065,teal)
   flange(-.618,.823,0,.047)
   if(m===1){
    c([-.414,.823,0],[-.212,.823,0],.065,water,32,throat)
    X(-.212,.823,0,.115,throat,water)
    c([-.097,.823,0],[.381,.823,0],throat,water,32,.065)
    X(.375,.823,0,.15,.065,teal)
    begin(1,'cover',.48,.29,'Cover',[0,.13,-.16])
    X(-.422,.823,0,.81,.081,'#90cce0')
   }else{
    X(-.414,.823,0,.247,.065,teal);X(-.153,.823,0,.667,.065,teal)
    begin(1,'rim',.7,1,'Cover',[0,.147,-.134])
    flange(-.16,.823,0,.063)
    begin(1,'plate',.4,1,'Plate',[0,.28,.125])
    // The sharp-edged orifice has an open central bore. Ring remains visible in exploded view.
    for(let j=0;j<32;j++){
     const p=(k,d,r)=>[-.16+d,.823+r*Math.sin(k*PI/16),r*Math.cos(k*PI/16)]
     for(let dx of [-.007,.007])quad(p(j,dx,.124),p(j+1,dx,.124),p(j+1,dx,throat),p(j,dx,throat),orange)
     for(let r of [.124,throat])quad(p(j,-.007,r),p(j+1,-.007,r),p(j+1,.007,r),p(j,.007,r),orange)
    }
    b([-.16,.975,0],[.018,.126,.049],orange)
    X(-.177,1.008,0,.036,.013,DARK)
   }
   begin(1)
   flange(.462,.823,0,.047)
  }
  for(let x of [-.617,.462]){
   if(m!==3)upright(x,0,.742,.031)
   else upright(x,0,.798,.026)
  }
  pipe([[.509,.823,0],[.934,.823,0],[.934,.739,0]],.032)
  transmitter(2,-.232,.31,.082,0)
  if(m!==3){
   const hi=m===1?-.51:-.35,lo=m===1?-.152:.021
   for(let [xp,dx,col] of [[hi,-1,red],[lo,1,blue]]){
    boundary(dx<0?'H':'L',xp,.703,0,1)
    impulse([[xp,.796,0],[xp,.615,0],[xp,.474,0],[-.232+dx*.226,.474,0],[-.232+dx*.226,.31,0],[-.232+dx*.226,.31,.082],[-.232+dx*.15,.31,.082]],col)
   }
  }
  // Material drops freely into a tared removable vessel. No feed pipe bears on the balance.
  add(3,.927,.57,0)
  V(.927,.294,0,.032,.287,STEEL)
  for(let j=0;j<6;j++)b([.819,.342+j*.056,.26],[j%2?.047:.078,.006,.012],navy)
  const fill=.03+.282*(1-Math.exp(-Math.max(0,info.mass??0)/24))
  V(.927,.326,0,fill,.261,water)
  if(info.running){
   begin(3,'jet',.12,.68)
   V(.934,.326+fill,0,.413-fill,.014,water)
   arrows([[.934,.739,0],[.934,.326+fill,0]])
  }
  ring([.927,.684,0],.282,.016,DARK)
  begin(3,'shell',.15,.26,'Cover',[.06,.217,.15]);V(.927,.326,0,.353,.279,'#72c5e1')
  add(4,.927,.198,.331,1)
  b([.927,.157,0],[.695,.096,.658],navy)
  b([.927,.226,0],[.642,.042,.595],DARK)
  b([.927,.271,0],[.696,.046,.647],STEEL)
  control(.927,.197,.33,.444,.146,1)

 }else if(lab===11){
  flask(0,-1.043,.043,.638)
  const z=.068,x=-.456
  pipe([[-.848,y,z],[x,y,z]],.046)
  flange(-.703,y,z,.044)
  add(1,x+.09,y,z,1)
  b([-.021,.138,z],[.991,.068,.419],navy)
  b([-.344,.19,z],[.199,.069,.217],DARK)
  b([.235,.203,z],[.322,.127,.287],teal)
  // Detailed drive shaft, pump eye, volute, feet and fan cover.
  X(x+.103,y,z,.672,.028,STEEL)
  X(.066,y,z,.345,.164,teal)
  for(let j=0;j<16;j++){let a=j*PI/8;X(.084,y+.163*Math.cos(a),z+.163*Math.sin(a),.285,.009,MOTOR)}
  b([.241,y+.167,z],[.182,.072,.12],DARK)
  for(let j=0;j<6;j++)b([.184+.024*j,y+.204,z],[.01,.006,.084],STEEL)
  X(.372,y,z,.061,.159,DARK)
  for(let s of [-1,1])for(let j=0;j<2;j++)bolt([.128+j*.214,.261,z+s*.135],undefined,.009)
  X(x+.164,y,z,.05,.153,blue)
  X(x+.132,y,z,.031,.124,orange)
  rotor(1,1,2,y,z)
  for(let j=0;j<9;j++){
   const a=j*2*PI/9
   const vane=(r,d)=>[x+.119,y+r*Math.cos(a+d),z+r*Math.sin(a+d)]
   tube([vane(.042,0),vane(.067,.05),vane(.091,.18),vane(.111,.31)],.012,BRASS,8)
  }
  begin(1)
  X(x+.053,y,z,.111,.042,STEEL)
  V(-.347,y+.089,z,.123,.051,blue)
  V(-.347,y+.187,z,.028,.074,STEEL)
  begin(1,'volute',.72,1,'Cover',[-.145,.025,.112])
  X(x+.055,y,z,.11,.164,blue);X(x+.04,y,z,.025,.174,STEEL)
  X(x-.025,y,z,.083,.066,blue)
  for(let j=0;j<10;j++){let a=j*PI/5;X(x+.022,y+.146*Math.cos(a),z+.146*Math.sin(a),.024,.009,navy)}
  add(2,-.102,.35,z,1)
  X(-.257,y,z,.32,.042,DARK);X(-.19,y,z,.183,.087,BRASS)
  for(let j=0;j<6;j++)X(-.17+.026*j,y,z,.013,.09,navy)
  begin(2,'guard',.35,1,'Cover',[0,.019,.315])
  b([-.089,.343,z],[.304,.223,.241],YELLOW)
  for(let j=0;j<9;j++)b([-.207+j*.03,.354,z+.121],[.012,.132,.007],BLACK)
  begin(2)
  t([[-.12,.363,z],[-.12,.363,-.203],[.3,.363,-.203],[.3,.605,-.203]],.011,orange)
  upright(.3,-.252,.657,.032)
  b([.3,.674,-.201],[.444,.242,.111],blue)
  screen(.3,.724,-.131,.384,.087,0);screen(.3,.624,-.131,.384,.087,1)
  pipe([[-.347,.544,z],[-.347,.928,z],[-.15,.928,z]],.035)
  meter(3,-.038,.928,z,2)
  arrows([[x,y,z],[-.347,y,z],[-.347,.544,z]])
  arrows([[-.15,.928,z],[.076,.928,z]])
  handValve('HV-303',3,.414,.928,z,.041,navy)
  pipe([[1.23,.746,z],[1.334,.746,z]],.031)
  flange(1.296,.746,z,.031)
  boundary('Out',1.275,.746,z,1)
  pipe([[.076,.928,z],[.755,.928,z],[.755,1.158,z],[1.011,1.158,z],[1.011,.786,z]],.034)
  upright(.592,z,.8)
  V(.592,.797,z,.121,.018,STEEL)
  ring([.592,.928,z],.038,.008,DARK,'x')
  // This elevated receiver represents the specified downstream boundary.
  add(4,1.011,.914,z)
  for(let j of [-1,1])for(let k of [-1,1])upright(1.011+j*.178,z+k*.178,.619,.039)
  for(let j of [-1,1])c([.833,.146,z+j*.178],[1.189,.594,z+j*.178],.014,STEEL,10)
  b([1.011,.618,z],[.557,.05,.547],navy)
  V(1.011,.637,z,.047,.251,STEEL)
  V(1.011,.678,z,.205,.233,water)
  ring([1.011,1.008,z],.25,.014,DARK)
  for(let i=0;i<6;i++)b([.933,.707+i*.05,z+.237],[i%2?.036:.067,.005,.01],navy)
  begin(4,'shell',.3,.26,'Cover',[.069,.168,.095]);V(1.011,.679,z,.333,.242,'#78c5df')
 }else if(lab===12){
  const xx=.209,z=.051
  // Air train, radial blower, inlet dome and external speed drive.
  add(0,-1.018,.376,.082,1)
  b([-.998,.146,.014],[.504,.077,.46],navy)
  b([-.998,.209,.019],[.315,.11,.204],DARK)
  Z(-1.011,.377,-.317,.324,.145,teal)
  for(let k=0;k<14;k++){let a=k*PI/7;Z(-1.011+.144*Math.cos(a),.377+.144*Math.sin(a),-.273,.251,.009,MOTOR)}
  Z(-1.011,.377,-.021,.074,.208,blue)
  Z(-1.011,.377,.048,.037,.178,orange)
  rotor(0,0,1,-1.011,.377)
  for(let j=0;j<10;j++){
   const a=j*PI/5
   c([-1.011+.044*Math.cos(a),.377+.044*Math.sin(a),.098],[-1.011+.147*Math.cos(a+.2),.377+.147*Math.sin(a+.2),.098],.016,YELLOW,8)
  }
  begin(0)
  arrows([[-1.011,.377,.258],[-1.011,.377,z],[-1.011,.536,z],[-.725,.536,z]])
  arrows([[-.56,.536,z],[-.333,.536,z]])
  arrows([[xx,.259,z],[xx,1.153,z]])
  arrows([[.949,1.051,z],[.949,.816,z],[1.054,.816,z]])
  boundary('Air in',-1.011,.377,.258,1)
  boundary('Air out',1.224,1.144,z)
  X(-1.004,.536,z,.29,.064,blue)
  begin(0,'shell',.41,1,'Cover',[0,.019,.25])
  Z(-1.011,.377,.024,.12,.212,blue);Z(-1.011,.377,.143,.072,.14,DARK)
  for(let r of [.037,.068,.098,.132])ring([-1.011,.377,.221],r,.006,STEEL,"z",24)
  for(let j of [-1,1])c([-1.096,.377+.085*j,.224],[-.926,.377-.085*j,.224],.006,STEEL,8)
  pipe([[-.725,.536,z],[-.56,.536,z]],.031,teal)
  meter(1,-.448,.536,z,0)
  upright(-.448,z,.48,.039)
  pipe([[-.333,.536,z],[-.191,.536,z],[-.191,.259,z],[xx,.259,z]],.032,teal)
  add(2,xx,.658,z)
  V(xx,.11,z,.077,.246,navy);V(xx,.187,z,.145,.18,blue)
  V(xx,.324,z,.037,.225,STEEL)
  for(let j=-3;j<=3;j++)for(let k=-3;k<=3;k++)if(j*j+k*k<14)V(xx+.045*j,.36,z+.045*k,.003,.009,BLACK)
  for(let j=0;j<6;j++){
   let a=j*PI/3;V(xx+.207*Math.cos(a),.325,z+.207*Math.sin(a),.777,.008,DARK)
  }
  for(let i=0;i<11;i++)b([xx-.089,.379+i*.066,z+.174],[i%2?.038:.067,.006,.008],DARK)
  const depth=.153+.354*(info?.height??.5)
  // Equal particle count in both states. Dispersion is indicative only.
  for(let j=0;j<13;j++)for(let k=0;k<12;k++){
   if(k===0){begin(2,'particles',.13,1,'Solids');group.motion={phase:j*1.47}}
   let angle=k*.524+j*.26,r=.145-.021*((j+k)%3)
   let lev=(j+.5)/13
   let lift=info?.fluidized ? .06*(Math.cos(137*j+33*k)+1)*lev:0
   let a=xx+r*Math.cos(angle),u=z+r*Math.sin(angle),h=.38+lev*depth+lift
   c([a,h-.014,u],[a,h+.014,u],.017,[orange,BRASS,YELLOW,'#e89039'][(j+3*k)%4],5,.012)
  }

  begin(2,'shell',.21,.18,'Cover',[-.183,.05,.25]);V(xx,.361,z,.694,.189,'#94d4de')
  begin(2,'cap',.6,1,'Cover',[0,.162,0]);V(xx,1.043,z,.042,.228,STEEL)
  c([xx,1.085,z],[xx,1.165,z],.177,teal,32,.064)
  pipe([[xx,1.153,z],[xx,1.222,z],[.949,1.222,z],[.949,1.051,z]],.035,teal)
  transmitter(3,.947,.45,.088,1)
  // Pressure taps are in the column wall, above the distributor and below the outlet.
  for(let s of [-1,1]){
   let high=s<0,h=high?.382:1.003,xp=high?.665:1.173
   const zg=high?z:-.273
   boundary(high?'H':'L',xx+.234,h,z,high?-1:1)
   impulse([[xx+.177,h,z],[xx+.272,h,z],...(high?[]:[[xx+.272,h,zg]]),[xp,h,zg],[xp,.45,zg],[xp,.45,.088],[.947+.15*s,.45,.088]],high?red:blue)
  }
  add(4,.949,.861,z)
  upright(.948,-.15,.818,.034)
  Z(.949,.829,-.152,.208,.025,STEEL)
  V(.949,.706,z,.051,.154,navy)
  V(.949,.752,z,.222,.114,enamel)
  for(let j=0;j<20;j++){let a=j*PI/10;V(.949+.116*Math.cos(a),.757,z+.116*Math.sin(a),.21,.009,BRASS)}
  V(.949,.96,z,.061,.16,blue)
  V(.949,1.015,z,.046,.06,STEEL)
  t([[1.054,.816,z],[1.224,.816,z],[1.224,1.144,z]],.03,teal,true)
  ring([1.224,1.144,z],.03,.006,STEEL)
  V(1.224,1.126,z,.001,.026,navy)
  begin(4,'housing',.25,.29,'Cover',[.156,.018,.207]);V(.949,.751,z,.213,.149,'#7bb0db')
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
 if(lab===9)return [label(info.flow,' L/min',1),label(info.dp,' Pa',1)]
 if(lab===10)return [info.meter===3?'OFF':label(Number.isFinite(info.dp)?info.dp/1000:null,' kPa',1),label(info.mass,' kg',3)]
 if(lab===11)return [label(info.rpm,' rpm',0),label(info.watts,' W',1),label(info.flow,' L/min',1)]
 return [label(info.velocity,' m/s',2),label(info.dp,' Pa',0)]
}
function overlays(){
 if(dead)return
 if(!S||!W||!H)return
 const vals=channels();let bounds=[]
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
   const v=clamp(y+(side<0?-height:0)+side*(24+(height+4)*j),4,H-height-4)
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
  ctx.save();ctx.translate(x,y);ctx.rotate(Math.atan(Math.sin(camera.pitch)*Math.tan(camera.yaw)));let face=ob.w*S*Math.cos(camera.yaw),ht=clamp(ob.w*S/4,9,27);ctx.fillStyle='#102936';ctx.fillRect(-face*.51,-ht/2,face*1.02,ht);ctx.fillStyle='#acffea';ctx.fillText(face<28?(val??'—').replace(/\s(?:rpm|Pa|kPa|kg|W|m\/s|L\/min|°C|kW|g|%)$/,''):val??'—',0,0,ob.w*S*Math.cos(camera.yaw));ctx.restore()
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
  if(g.tag<0||!visible(g))continue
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
 const rebuild=lab===9&&(info.span!==data.span||info.diameter!==data.diameter)||lab===10&&(info.mass!==data.mass||info.beta!==data.beta||info.running!==data.running||info.meter!==data.meter||data.meter===3&&info.flow!==data.flow)||lab===12&&(info.fluidized!==data.fluidized||info.height!==data.height)
 info=data
 if(rebuild){build();redraw()}else overlays()
},destroy(){dead=true;resize.disconnect();cancelAnimationFrame(rr);cancelAnimationFrame(markerFrame);if(gl){canvas.removeEventListener?.('webglcontextlost',onLost);gl.deleteBuffer(buffer);gl.deleteProgram(program);gl.getExtension('WEBGL_lose_context')?.loseContext()}}}
}

