// Renderer and mesh primitives adapted from the supplied H-301 V3.2.1. Units in m.
function mountBench(host,lab,register,select,initial){
const PI=Math.PI;let canvas=host.querySelector('canvas');const hud=host.querySelector('.glass'),readouts=host.querySelector('.labels')
let selected=initial?.selected??0,selectedPart='',cutaway=false,night=false,exploded=false,currentCamera='',isolate=false,frame=true,labels=true,run=false,info=initial,zoom=1,pan=false,dead=false,rr=0,ctx=null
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
const FRONT=new Set(["SM-301","PDT-301","PDI-301","DAQ-301","VFD-301","WI-301"]);
function fwd(p){return p[0]>4.8&&p[2]>.2?[p[0],p[1],p[2]+.26]:p}
function fwdG(p,g){return FRONT.has(g.tag)?fwd(p):p}
function vertex(p,n,c){
 p=fwdG(p,group);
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
  for(let j=1;j<=8;j++){
   const t=j/8;
   p.push(A(A(K(start,(1-t)**2),K(b,2*t*(1-t))),K(end,t*t)));
  }
 }
 p.push(points.at(-1));tube(p,r,col);
 if(flow){if(flow!==true)p.signal=flow;paths.push(p)}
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
function valveBody(x,y,z,on){
 cylinder([x-.035,y,z],[x+.035,y,z],.029,on?"#168774":"#536f80");
 cylinder([x-.048,y,z],[x-.033,y,z],.028,BRASS,8);
 cylinder([x+.033,y,z],[x+.048,y,z],.028,BRASS,8);
 cylinder([x,y,z],[x,y+.05,z],.008,STEEL);
 box([x,y+.052,z],[on?.093:.016,.014,on?.016:.093],
 on?"#1aa282":"#c85a39");
}
function tag(id,p,offset=-20){tags.push({id,p:fwd(p),offset})}
function bolt(p,axis=[0,1,0],r=.007){
 cylinder(p,A(p,K(axis,.012)),r,STEEL,6);
}
function gauge(p){
 const [x,y,z]=p;
 cylinder([x,y-.085,z],[x,y,z],.006,BRASS);
 cylinder([x,y,z-.02],[x,y,z+.02],.043,DARK,28);
 cylinder([x,y,z+.02],[x,y,z+.024],.038,"#f1f6f5",28);
 ring([x,y,z+.025],.039,.003,STEEL,"z");
 for(let i=0;i<=10;i++){
  const t=(.75+i*.15)*PI;
  cylinder([x+.028*Math.cos(t),y+.028*Math.sin(t),z+.026],
  [x+.034*Math.cos(t),y+.034*Math.sin(t),z+.026],.0008,BLACK,5);
 }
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
 X(x-.19,y,z,.12,.14,blue);X(x-.206,y,z,.026,.15,STEEL);X(x-.25,y,z,.05,.055,blue)
 for(let k=0;k<8;k++){let a=k*PI/4;X(x-.222,y+.125*Math.cos(a),z+.125*Math.sin(a),.02,.011,navy)}
 if(guard){begin(i,'guard',.3,1,'Cover',[0,.05,.31]);b([x-.02,y+.041,z],[.116,.21,.203],lab===1||info.guard?YELLOW:orange)
 for(let k=0;k<6;k++)b([x-.062+k*.017,y+.04,z+.102],[.006,.12,.006],navy)}
}
function dial(i,x,y,z){
 add(i,x,y,z);Z(x,y,z-.024,.05,.116,navy);Z(x,y,z+.025,.01,.103,enamel)
 ring([x,y,z+.033],.108,.008,STEEL,'z')
 for(let j=0;j<21;j++){let a=PI*(1.25-1.5*j/20);c([x+.092*Math.cos(a),y+.092*Math.sin(a),z+.04],[x+(j%5?.084:.074)*Math.cos(a),y+(j%5?.084:.074)*Math.sin(a),z+.04],.0025,BLACK,6)}
 Z(x,y,z+.035,.011,.012,navy)
 let value=lab===2?info.load:info.ref
 if(!Number.isFinite(value))return
 let angle=PI*(1.25-1.5*clamp(value/(lab===2?140:100),0,1))
 c([x,y,z+.046],[x+.077*Math.cos(angle),y+.077*Math.sin(angle),z+.046],.004,red,8)
}
function meter(i,x,y,z,chan){
 add(i,x,y+.17,z)
 X(x-.115,y,z,.23,.069,blue)
 if(lab===4)paths.push([[x-.105,y,z],[x+.098,y,z]])
 for(let u of [-1,1])flange(x+.111*u,y,z,.039)
 V(x,y+.05,z,.12,.023,STEEL);control(x,y+.208,z,.242,.128,chan)
}
function valve(x,y,z){
 X(x-.09,y,z,.18,.065,teal);V(x,y,z,.093,.042,BRASS);V(x,y+.09,z,.067,.014,STEEL);handwheel([x,y+.166,z],.102,orange)
 for(let u of [-1,1])flange(x+.092*u,y,z,.037)
}
function build(){
 groups=[];objects=[];vertices=[];paths=[];displays.length=0
 begin(-2,'frame',.4)
 b([0,.081,0],[2.68,.055,.92],'#dae4eb');b([0,.049,0],[2.7,.025,.94],navy)
 for(let x of [-1.23,1.23])for(let z of [-.38,.38])V(x,0,z,.05,.057,DARK)
 for(let x of [-1.29,1.29])for(let z of [-.425,.425])bolt([x,.109,z],undefined,.009)
 if(lab===1){
  flask(0,-1.014,-.054)
  pump(1,-.273,.323,.15,true)
  begin(-3,'pipe');t([[-.956,.323,.15],[-.516,.323,.15]],.034,water,true)
  t([[-.397,.392,.15],[-.397,.57,.15],[1.136,.57,.15],[1.136,.57,-.18],[1.136,.845,-.18],[.765,.845,-.18]],.032,water,true)
  for(let x of [.84,-.19])flange(x,.57,.15,.032)
  meter(2,.305,.57,.15,0)
  add(3,-.037,1.108,-.186)
  t([[.765,.845,-.18],[-.655,.845,-.18]],.034,blue,true);for(let x of [-.55,.465]){flange(x,.845,-.18,.034);support(x,-.18,.712);t([[x,.855,-.18],[x,1.104,-.18],[x>0?.101:-.175,1.104,-.18]],.009,BRASS)}
  control(-.037,1.102,-.18,.341,.147,1)
  add(4,.84,.845,-.18);valve(.84,.845,-.18);begin(-3,'pipe');t([[-.655,.845,-.18],[-.893,.845,-.18],[-.893,.615,-.18]],.033,water,true)
 }else if(lab===2){
  pump(0,-.73,.321,.12,true)
  begin(-2,'frame');b([-.51,.58,-.35],[1.56,.91,.04],STEEL)
  for(let x of [-1.22,.19])support(x,-.32,.93)
  begin(-3,'pipe');t([[-1.244,.165,.119],[-1.244,.321,.119],[-.96,.321,.119]],.027,blue)
  V(-1.244,.107,.119,.069,.054,STEEL)
  t([[-.86,.37,.119],[-.86,.557,.119],[-.49,.557,.119],[-.49,.746,-.207]],.022,STEEL)
  dial(1,-.49,.839,-.207)
  add(2,-.059,.687,-.227)
  b([-.059,.66,-.217],[.218,.554,.163],navy)
  b([-.059,.66,-.13],[.2,.535,.019],enamel)
  for(let i=0;i<3;i++)Z(-.059,.829-i*.088,-.12,.034,.031,[info.trip?teal:red,YELLOW,DARK][i])
  Z(-.059,.504,-.12,.034,.072,YELLOW);Z(-.059,.504,-.092,.071,.051,red)
  add(3,.883,.627,-.155)
  support(.883,-.206,.568)
  b([.884,.641,-.17],[.499,.671,.037],BRASS);b([.884,.641,-.14],[.438,.591,.013],enamel)
  b([.884,.922,-.118],[.213,.067,.019],STEEL)
  for(let i=0;i<6;i++){b([.914,.828-i*.079,-.126],[.25,.009,.01],DARK);b([.72,.829-i*.079,-.126],[.034,.034,.01],info.records?teal:orange)}
  add(4,.397,.142,.151,1)
  b([.397,.122,.151],[.872,.024,.454],DARK);b([.397,.14,.151],[.832,.02,.414],info.spill?'#1c96ce':STEEL)
  if(info.spill)for(let j=0;j<5;j++)V(.124+j*.13,.15,.2+.072*Math.sin(j*6),.008,.088,water)
  // Independent record and containment station. No second fluid circuit.
 }else if(lab===3){
  add(0,-.968,.399,.105)
  b([-.928,.146,.117],[.58,.07,.333],DARK);V(-1.034,.171,.134,.31,.094,blue)
  for(let y of [.216,.419,.474])V(-1.034,y,.134,.028,.102,STEEL)
  V(-1.034,.5,.134,.123,.034,BRASS);c([-1.137,.58,.134],[-.628,.778,.134],.021,STEEL)
  c([-.779,.719,.134],[-.572,.798,.134],.041,navy)
  X(-.944,.292,.134,.324,.042,BRASS);handwheel([-.759,.406,.132],.084,orange);V(-.759,.29,.132,.116,.015,STEEL)
  add(1,-.067,.317,.111,1)
  b([-.045,.307,.111],[.873,.153,.137],BRASS)
  for(let x of [-.36,.274]){support(x,.114,.159);V(x,.358,.111,.117,.032,STEEL);handwheel([x,.486,.111],.077,orange)}
  t([[-.621,.292,.134],[-.463,.292,.134]],.023,BLUE)
  dial(2,-.177,.853,.111);V(-.177,.381,.111,.37,.023,STEEL);V(-.177,.569,.111,.063,.044,BRASS)
  add(3,.453,.805,.11)
  t([[.052,.374,.11],[.052,.586,.11],[.453,.586,.11],[.453,.724,.11]],.026,BRASS)
  Z(.453,.834,.04,.153,.138,blue);Z(.453,.834,.194,.016,.112,DARK);control(.453,.834,.212,.213,.117,1)
  add(4,1.013,.483,.056,1)
  b([1.004,.444,.059],[.392,.66,.252],orange);b([1.004,.444,.19],[.354,.62,.033],navy)
  control(1.004,.625,.203,.323,.174,2);Z(1.004,.388,.214,.042,.089,STEEL);Z(1.004,.388,.253,.014,.069,DARK)
  for(let u of [-1,1]){
   const x=1.004+.093*u,terminal=.834+.041*u,lead=u===1?red:BLACK,level=.226+.047*u,side=.697+.03*u
   X(.563,terminal,.113,.041,.017,lead)
   Z(x,.226,.206,.043,.023,lead)
   t([[x,.226,.236],[x,level,.339+.039*u],[side,level,.339+.039*u],[side,terminal,.339+.039*u],[side,terminal,.113],[.599,terminal,.113]].reverse(),.009,lead,u===1?'signal':false)
  }
 }else{
  flask(4,1.017,-.039,.719)
  meter(0,-.855,.49,.109,0)
  begin(-3,'pipe')
  Z(-.745,.28,-.102,.187,.098,MOTOR);Z(-.745,.28,.034,.126,.114,blue)
  Z(-.745,.28,.158,.016,.091,STEEL);Z(-.745,.28,.174,.006,.074,navy)
  for(let k=0;k<6;k++){let a=k*PI/3;Z(-.745+.081*Math.cos(a),.28+.081*Math.sin(a),.174,.009,.008,BLACK)}
  b([-.745,.14,.017],[.219,.077,.223],DARK)
  for(let j of [-1,1])c([-.785,.28,.182],[-.722,.28+.038*j,.182],.008,water,8)
  t([[.851,.28,.089],[-1.188,.28,.089],[-1.188,.49,.109],[-.960,.49,.109]],.028,water,true)
  t([[-.757,.49,.109],[-.321,.49,.109]],.027,water,true)
  add(2,-.023,.512,.109,1)
  t([[-.321,.49,.109],[.336,.49,.109]],.04,'#c96927',true)
  let coils=[];for(let k=0;k<=120;k++)coils.push([-.294+.59*k/120,.49+.083*Math.cos(PI*k/6),.109+.083*Math.sin(PI*k/6)])
  tube(coils,.012,orange,8)
  for(let x of [-.321,.321]){X(x-.027,.49,.109,.054,.133,STEEL);support(x,.109,.267)}
  begin(2,'shell',.3,.56,'Cover',[0,.39,0]);X(-.293,.49,.109,.587,.124,'#94cde0')
  for(let s of [-1,1]){
   let x=.517*s
   add(s===-1?1:3,x,.918,.109)
   V(x,.485,.109,.375,.017,STEEL);V(x,.48,.109,.081,.044,BRASS)
   control(x,.914,.109,.305,.151,s===-1?1:2)
  }
  begin(-3,'pipe');t([[.336,.49,.109],[.692,.49,.109],[.692,.769,.109],[.974,.769,.109]],.029,orange,true)
 }
 if(gl){gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(vertices),gl.STATIC_DRAW)}
}


const clamp=(a,l,h)=>Math.min(h,Math.max(l,a))
let fitted=-1
function home(y=-.33,p=.308){fitted=-1;camera={yaw:y,pitch:p,target:[0,.545,0],px:0,py:0,span:3.12};zoom=1;isolate=false}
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
   let f=.56+.45*Math.abs(-.3*v[j+3]+.77*v[j+4]+.57*v[j+5])
   faces.push([a[2]+b[2]+c[2],a,b,c,'rgba('+v.slice(j+6,j+9).map(t=>Math.round(t*f*255)).join(',')+','+o.alpha+')'])
  }
 }
 ctx.lineWidth=.6
 for(let [,a,b,c,k] of faces.sort((a,b)=>a[0]-b[0])){ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.lineTo(c[0],c[1]);ctx.closePath();ctx.fillStyle=ctx.strokeStyle=k;ctx.fill();ctx.stroke()}
}
function channels(){return [[],[info.flow,info.dp],[],[info.ref,info.indicated,info.current],[info.mass,info.tin,info.tout]][lab]}

// Physical arrows travel along wetted centrelines. Gold dots show signal
// transmission only. Playback speeds are illustrative, never flow estimates.
let motorFrame=0,lastMotion=0,travel=0,flowTravel=0,sampleAt=-Infinity
function showMotion(ctx){
 if(!info.running||exploded||isolate||!host.clientWidth||!host.clientHeight)return
 const elapsed=performance.now()-sampleAt
 ctx.save()
 ctx.lineWidth=1.1
 for(const path of paths){
  const signal=path.signal
  let lens=path.slice(1).map((p,j)=>Math.hypot(...B(p,path[j])))
  const length=lens.reduce((s,x)=>x+s,0)
  if(length<.024)continue
  let pitch=length/Math.max(1,Math.round(length/(signal?.39:.315)))
  for(let d=reduced?pitch*.5:(signal?travel*1.5:flowTravel)%pitch;d<length;d+=pitch){
   let j=0,left=d
   while(j<lens.length-1&&left>lens[j])left-=lens[j++]
   const a=project(path[j]),b=project(path[j+1]),[x,y]=lerp(a,b,left/(lens[j]||1))
   const dx=b[0]-a[0],dy=b[1]-a[1],len=Math.hypot(dx,dy)
   if(len<.15||x<0||x>W||y<0||y>H)continue
   ctx.beginPath()
   const r=clamp(.026*S,3.2,8)
   if(signal){
    ctx.arc(x,y,.73*r,0,2*PI)
    ctx.fillStyle='#ffca54';ctx.strokeStyle='#5b3605'
   }else{
    const u=r*dx/len,v=r*dy/len
    ctx.moveTo(x+u,y+v);ctx.lineTo(x-.77*u-.72*v,y-.77*v+.72*u);ctx.lineTo(x-.77*u+.72*v,y-.77*v-.72*u);ctx.closePath()
    ctx.fillStyle='#f0ffef';ctx.strokeStyle='#004758'
   }
   ctx.fill();ctx.stroke()
  }
 }
 if(lab===2&&!reduced&&elapsed<440){
  // Evidence review flash on the record. No driven shaft or process flow.
  const [x,y]=project([.721,.829,-.11])
  ctx.beginPath();ctx.arc(x,y,clamp(S*.04,5,10)*(1+elapsed/520),0,2*PI)
  ctx.globalAlpha=1-elapsed/440;ctx.strokeStyle=info.records?'#006b62':'#a54711';ctx.lineWidth=2;ctx.stroke()
 }
 ctx.restore()
 if(!reduced&&!motorFrame&&(lab!==2||elapsed<440))motorFrame=requestAnimationFrame(motionFrame)
}
function motionFrame(now){
 motorFrame=0
 if(dead||!info.running||isolate||exploded||!host.clientWidth||!host.clientHeight)return
 const dt=Math.min(120,now-lastMotion)
 if(dt<40){motorFrame=requestAnimationFrame(motionFrame);return}
 // Accumulate distance so a live control change never repositions a marker.
 const speed=lab===1?info.flow/10:lab===4?info.mass/.2:1
 travel+=dt*.00031;flowTravel+=dt*.00031*clamp(Number.isFinite(speed)?speed:1,.22,2.3);lastMotion=now

 drawInstruments()
}


function overlays(){
 if(dead)return
 let bounds=[]
 for(let [i,ob] of anchors.entries()){
  let el=readouts.children[i],[x,y]=project(ob.p);el.hidden=!labels||isolate&&i!==selected||x<0||x>W||y<0||y>H
  if(el.hidden)continue
  let width=el.offsetWidth||62
  let left=clamp(x-width/2,3,W-width-3),top=clamp(y+(ob.offset<0?-55:25),4,H-32)
  for(let j=0;j<6&&bounds.some(([l,h,w])=>left<l+w+3&&l<left+width+3&&Math.abs(top-h)<31);j++)top=top+32<H-28?top+32:4
  bounds.push([left,top,width])
  el.style.left=left+'px';el.style.top=top+'px';el.classList.toggle('chosen',selected===i)
  let dx=x-left-width/2,dy=y-top-14,stem=el.firstChild
  stem.style.width=Math.hypot(dx,dy)+'px';stem.style.transform='rotate('+Math.atan2(dy,dx)+'rad)'
 }
 drawInstruments()
}
function drawInstruments(){
 const vals=channels()
 const ctx=hud.getContext('2d');ctx.clearRect(0,0,hud.width,hud.height)
 showMotion(ctx)
 if(lab===1&&labels&&!isolate&&!exploded&&Math.cos(camera.yaw)>.6&&camera.pitch<.75){
  for(let [x,label] of [[.465,'H'],[-.55,'L']]){
   let [u,v]=project([x,.959,-.18])
   ctx.fillStyle='#203a50';ctx.fillRect(u-8,v-8,16,16)
   ctx.font='bold 12px sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillStyle='white';ctx.fillText(label,u,v)
  }
 }
 if(Math.cos(camera.yaw)>.45&&camera.pitch<.86)for(let ob of displays){
  if(isolate&&ob.id!==selected)continue
  const [x,y]=project(ob.p),val=vals[ob.channel];if(ob.w*S<24)continue
  ctx.font='bold '+clamp(ob.w*S/5.4,7,21)+'px monospace';ctx.fillStyle='#a7ffdf';ctx.textAlign='center';ctx.textBaseline='middle'
  ctx.save();ctx.translate(x,y);ctx.rotate(Math.atan(Math.sin(camera.pitch)*Math.tan(camera.yaw)));let face=ob.w*S*Math.cos(camera.yaw),ht=clamp(ob.w*S/4,9,27);ctx.fillStyle='#102936';ctx.fillRect(-face*.51,-ht/2,face*1.02,ht);ctx.fillStyle='#acffea';ctx.fillText(val==null?'—':Number(val).toFixed(lab===4&&ob.channel===0?3:2),0,0,ob.w*S*Math.cos(camera.yaw));ctx.restore()
 }
}
function paint(){
 rr=0;if(dead)return
 W=host.clientWidth;H=host.clientHeight;if(!W||!H)return
 let unit=Math.min(W/camera.span,H/(lab===1?1.78:1.68))
 if(fitted>=0)fitSelected(fitted,unit)
 S=unit*zoom
 hud.width=W;hud.height=H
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
 let best=1e6,which=-1
 for(let o of objects){
  if(o.group.tag<0||!visible(o.group))continue
  let u=exploded?o.group.shift:[0,0,0],a=project(A(o.a||o.p,u)),b=project(A(o.b||o.p,u)),dx=b[0]-a[0],dy=b[1]-a[1],t=clamp(((x-a[0])*dx+(y-a[1])*dy)/(dx*dx+dy*dy||1),0,1)
  let d=Math.hypot(x-a[0]-t*dx,y-a[1]-t*dy)-Math.min((o.r||Math.min(...o.size)/2)*S,45)-a[2]*4
  if(d<best&&d<19){best=d;which=o.group.tag}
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
 if(data.running&&(!info.running||data.sample!==info.sample))sampleAt=performance.now()
 let change=lab===2&&['guard','records','trip','spill','load'].some(k=>info[k]!==data[k])||lab===3&&info.ref!==data.ref;info=data;if(change){build();redraw()}else overlays()},destroy(){dead=true;cancelAnimationFrame(motorFrame);resize.disconnect();cancelAnimationFrame(rr);if(gl){canvas.removeEventListener?.('webglcontextlost',onLost);gl.deleteBuffer(buffer);gl.deleteProgram(program);gl.getExtension('WEBGL_lose_context')?.loseContext()}}}
}

