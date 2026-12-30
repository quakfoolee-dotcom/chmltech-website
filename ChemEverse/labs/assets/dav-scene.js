// Renderer and mesh primitives adapted from the supplied H-301 V3.2.1. Units in m.
function mountBench(host,lab,register,select,initial){
const PI=Math.PI;let canvas=host.querySelector('canvas');const hud=host.querySelector('.glass'),readouts=host.querySelector('.labels')
let selected=Number.isInteger(initial?.selected)&&initial.selected>=0&&initial.selected<5?initial.selected:0,selectedPart='',cutaway=false,night=false,exploded=false,currentCamera='',isolate=false,frame=true,labels=true,run=false,info=initial,zoom=1,pan=false,dead=false,rr=0,ctx=null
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
let assemblyAngle=0,lastSoft=0;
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
    vec2 radial=p.xz-vec2(0.31,0.005);
    p.xz=vec2(a*radial.x-b*radial.y,b*radial.x+a*radial.y)+vec2(0.31,0.005);
    n.xz=vec2(a*n.x-b*n.z,b*n.x+a*n.z);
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
  gl.uniform1f(location("spin"),o.part==="Shaft"?assemblyAngle:0);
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
 if(guard){begin(i,'guard',.3,1,'Cover',[0,.05,.31]);b([x-.02,y+.041,z],[.116,.21,.203],YELLOW)
 for(let k=0;k<6;k++)b([x-.062+k*.017,y+.04,z+.102],[.006,.12,.006],navy)}
}
function meter(i,x,y,z,chan){
 add(i,x,y+.17,z)
 X(x-.115,y,z,.23,.069,blue)
 for(let u of [-1,1])flange(x+.111*u,y,z,.039)
 V(x,y+.05,z,.12,.023,STEEL);control(x,y+.208,z,.327,.128,chan)
}
function build(){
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
 const station=(id,x,y,z,w,h,channel,col=blue)=>{
   add(id,x,y,z+.024)
   b([x,.127,z-.03],[w*.78,.04,.31],navy)
   V(x,.137,z-.032,y-.136,.04,DARK)
   b([x,y,z],[w,h,.107],col)
   b([x,y,z+.055],[w-.028,h-.028,.011],enamel)
   screen(x,y+.041,z+.069,w*.84,h*.42,channel)
   for(let j=0;j<4;j++)b([x-w*.29+j*w*.19,y-h*.31,z+.067],[w*.114,h*.09,.021],[teal,navy,navy,orange][j])
   for(let j=0;j<5;j++)b([x-w*.29+j*w*.142,y+.014,z-.054],[.014,h*.41,.003],BLACK)
 }
 const wireRun=(pts,col=wire,r=.009,kind='signal')=>{begin(-3,'lead');t(pts,r,col,kind)}
 const upright=(x,z,y,w=.023)=>{
   b([x,.108+(y-.108)/2,z],[w,y-.108,w],STEEL)
   b([x,.122,z],[w*2.3,.023,w*2.3],DARK)
 }
 if(lab===5){
   // Dynamic pressure is transmitted by one sealed impulse line.
   add(0,-.995,.393,.09,1)
   b([-.966,.161,.075],[.604,.105,.44],navy)
   for(let x of [-1.14,-.8])b([x,.258,.087],[.084,.18,.276],BLUE)
   X(-1.213,.398,.084,.48,.162,blue)
   X(-1.242,.398,.084,.047,.179,STEEL)
   for(let j=0;j<7;j++)X(-1.179+j*.047,.398,.084,.015,.176,BLUE)
   X(-.87,.398,.084,.148,.033,STEEL)
   X(-.717,.398,.084,.08,.142,DARK)
   X(-.732,.398,.084,.014,.166,BRASS)
   screen(-1.00,.382,.255,.318,.11,0)
   begin(0,'shell',.5,1,'Cover',[0,.235,0])
   X(-.825,.398,.084,.084,.178,teal)
   begin(-3,'pipe')
   t([[-.637,.398,.084],[-.431,.398,.084],[-.431,.741,.084]],.023,BRASS)
   X(-.656,.398,.084,.058,.045,STEEL)
   add(1,-.431,.827,.084)
   V(-.431,.602,.084,.075,.045,STEEL);V(-.431,.666,.084,.078,.058,DARK)
   Z(-.431,.834,.012,.182,.124,blue);Z(-.431,.834,.188,.026,.111,STEEL)
   Z(-.431,.834,.214,.013,.084,navy);Z(-.431,.834,.227,.009,.058,teal)
   ring([-.431,.834,.234],.049,.003,enamel,'z',24)
   X(-.312,.832,.085,.05,.022,DARK)
   // Analogue conditioning and acquisition boards on a common DIN rail.
   begin(-2,'frame')
   for(let x of [-.15,.539])upright(x,-.222,.745,.042)
   b([.197,.556,-.211],[.789,.553,.026],STEEL)
   for(let y of [.36,.7])b([.197,y,-.176],[.81,.035,.049],DARK)
   add(2,.013,.548,-.037,1)
   b([.013,.529,-.144],[.263,.431,.033],teal)
   for(let k=0;k<3;k++){
    let y=.413+.117*k
    b([-.035,y,-.102],[.089,.078,.064],navy)
    Z(.081,y,-.123,.092,.041,BRASS);Z(.081,y,-.032,.006,.038,STEEL)
   }
   b([.013,.725,-.085],[.241,.039,.08],orange)
   b([.013,.332,-.085],[.241,.039,.08],orange)
   for(let x of [-.072,-.017,.038,.093])for(let y of [.725,.332])Z(x,y,-.045,.006,.013,navy)
   begin(2,'shell',.2,.29,'Cover',[0,0,.281])
   b([.013,.529,-.064],[.289,.473,.188],'#81baca')
   add(3,.383,.51,-.024)
   b([.383,.532,-.087],[.349,.467,.146],navy)
   b([.383,.528,-.009],[.321,.422,.018],enamel)
   screen(.383,.65,.004,.276,.09,1)
   for(let j=0;j<4;j++){
    let x=.277+j*.071
    b([x,.432,.007],[.051,.178,.027],BLUE)
    for(let y of [.402,.453])Z(x,y,.017,.017,.016,STEEL)
    Z(x,.49,.027,.006,.009,j?navy:teal)
   }
   station(4,.961,.681,-.055,.58,.389,2,teal)
   wireRun([[-.266,.832,.085],[-.07,.832,.085],[-.07,.832,-.084],[-.07,.724,-.084]],orange)
   wireRun([[.084,.33,-.079],[.084,.207,-.079],[.277,.207,-.079],[.277,.207,.029],[.277,.402,.029]],blue)
   wireRun([[.55,.569,-.097],[.613,.569,-.097],[.613,.72,-.097],[.682,.72,-.097]],wire,.013)
 }else if(lab===6){
   // The nozzle ends above the cup. No fluid line or mechanical connection to the weighing pan.
   const x=.044,z=.132
   add(0,-.882,.779,-.029)
   b([-.882,.529,-.029],[.55,.048,.509],navy)
   for(let u of [-1,1])for(let v of [-1,1])upright(-.882+u*.218,-.029+v*.188,.51,.042)
   V(-.882,.551,-.029,.03,.242,STEEL)
   V(-.882,.581,-.029,.333,.214,water)
   for(let j=0;j<8;j++)b([-.902,.63+j*.048,.204],[j%2?.045:.082,.007,.015],navy)
   ring([-.882,.588,-.029],.235,.016,DARK)
   V(-.882,1.052,-.029,.031,.246,STEEL);V(-.882,1.081,-.029,.046,.056,navy)
   begin(0,'shell',.1,.25,'Cover',[0,.145,0]);V(-.882,.58,-.029,.472,.231,'#a9d9f9')
   begin(-3,'pipe')
   t([[-.697,.651,-.029],[-.56,.651,-.029],[-.56,.651,z],[x,.651,z]],.025,water,true)
   flange(-.366,.651,z,.029)
   add(1,x,.696,z)
   paths.push([[x,.651,z],[x,.475,z]])
   V(x,.499,z,.184,.034,STEEL);V(x,.475,z,.041,.021,BRASS)
   V(x,.599,z,.113,.07,teal);V(x,.711,z,.048,.044,BRASS)
   V(x,.753,z,.14,.016,STEEL);handwheel([x,.888,z],.12,orange)
   b([x,.667,-.058],[.039,.04,.306],DARK);upright(x,-.225,.69,.04)
   add(2,x,.345,z)
   V(x,.278,z,.014,.108,STEEL)
   c([x,.292,z],[x,.382,z],.094,BLUE,32,.104)
   ring([x,.436,z],.118,.008,DARK)
   for(let i=0;i<4;i++)b([x,.311+.034*i,z+.108],[.037,.004,.012],navy)
   begin(2,'shell',.15,.26,'Cover',[.269,0,0]);c([x,.29,z],[x,.438,z],.104,'#b6e7ea',32,.117)
   add(3,.23,.184,.342,1)
   b([x,.161,z],[.586,.102,.509],navy)
   b([x,.21,z],[.592,.032,.515],enamel)
   V(x,.226,z,.026,.063,DARK);V(x,.25,z,.028,.2,STEEL)
   b([x,.186,.367],[.539,.123,.071],teal);screen(x-.04,.186,.402,.349,.088,0)
   for(let u=0;u<2;u++)Z(.238+u*.041,.185,.4,.02,.013,u?orange:navy)
   station(4,.888,.587,.014,.586,.414,1)
   wireRun([[.334,.17,.09],[.564,.17,.09],[.564,.506,.09],[.564,.506,.004],[.606,.506,.004]],wire,.012)
 }else if(lab===7){
   flask(0,-1.021,.002,.662)
   pump(1,-.345,.335,.135,true)
   begin(-3,'pipe')
   t([[-.864,.335,.135],[-.593,.335,.135]],.034,water,true)
   t([[-.474,.404,.135],[-.474,.634,.135],[-.209,.634,.135]],.031,water,true)
   add(2,.146,.634,.135,1)
   X(-.236,.634,.135,.75,.052,'#a9502b')
   paths.push([[-.209,.634,.135],[.505,.634,.135]])
   let coil=[]
   for(let k=0;k<=132;k++)coil.push([-.169+.621*k/132,.634+.085*Math.cos(k*PI/6),.135+.085*Math.sin(k*PI/6)])
   tube(coil,.012,orange,8)
   for(let x of [-.204,.482]){
    X(x-.035,.634,.135,.07,.141,STEEL)
    upright(x,.135,.506,.042)
   }
   b([.085,.651,-.012],[.152,.139,.105],DARK)
   begin(2,'shell',.25,.48,'Cover',[0,.305,.184]);X(-.17,.634,.135,.617,.126,'#67acbb')
   begin(-3,'pipe')
   t([[.505,.634,.135],[.851,.634,.135],[.851,.634,-.247],[.851,.943,-.247],[-1.020,.943,-.247],[-1.020,.943,.002],[-1.020,.808,.002]],.031,'#d4783c',true)
   for(let x of [.842,-.347])upright(x,-.247,.923,.032)
   add(3,.69,.902,.154)
   V(.69,.607,.135,.219,.016,STEEL);V(.69,.593,.135,.082,.041,BRASS)
   Z(.69,.902,.061,.142,.116,blue)
   screen(.69,.902,.217,.315,.094,1)
   station(4,1.087,.389,.013,.43,.33,0)
   wireRun([[.795,.901,.143],[1.097,.901,.143],[1.097,.551,.143],[1.097,.526,.043]],wire)
   wireRun([[.912,.294,-.033],[.912,.26,-.033],[.089,.26,-.033],[.089,.632,-.033]],orange,.013,'power')
 }else if(lab===8){
   // Feed rate is a fixed boundary input. Return, downstream transfer and utilities are out of scope.
   // Elevated feed tank with a free surface above the fill nozzle.
   // FT-208 reports the prescribed charge rate, not a computed head loss.
   const tankX=-1.018
   add(0,tankX,1.149,-.03)
   for(let s of [-1,1])for(let v of [-1,1])upright(tankX+.177*s,-.03+.17*v,.609,.036)
   b([tankX,.615,-.03],[.493,.038,.46],navy)
   V(tankX,.635,-.03,.038,.23,STEEL)
   V(tankX,.673,-.03,.383,.206,water)
   V(tankX,1.12,-.03,.03,.234,STEEL)
   V(tankX,1.15,-.03,.028,.052,DARK)
   for(let k=0;k<8;k++)b([tankX-.044,.712+k*.05,.186],[k%2?.031:.057,.005,.009],navy)
   begin(0,'shell',.2,.26,'Cover',[0,.105,0]);V(tankX,.667,-.03,.453,.216,'#9fe2f8')
   meter(1,-.412,.892,.018,0)
   begin(-3,'pipe')
   t([[-.826,.892,.018],[-.521,.892,.018]],.029,water,true)
   paths.push([[-.521,.892,.018],[-.304,.892,.018]])
   t([[-.304,.892,.018],[.094,.892,.018],[.094,.744,.018]],.023,water,true)
   upright(-.424,.018,.836,.031)
   add(3,.307,.463,.005,1)
   V(.31,.107,.005,.048,.318,navy)
   V(.31,.155,.005,.037,.352,STEEL)
   for(let y of [.197,.766])ring([.31,y,.005],.326,.024,DARK)
   for(let j=0;j<7;j++){
    let a=2*PI*j/7;V(.31+.333*Math.cos(a),.187,.005+.333*Math.sin(a),.593,.008,STEEL)
   }
   for(let j=0;j<8;j++)b([.141,.269+.066*j,.275],[j%2?.052:.079,.007,.012],navy)
   begin(3,'charge',.15,.43);V(.31,.196,.005,.331,.294,teal)
   begin(3,'shell',.12,.23,'Cover',[.236,0,.288]);V(.31,.186,.005,.589,.318,'#82c6d7')
   begin(3,'lid',.7,1,'Cover',[0,.159,0]);V(.31,.771,.005,.044,.355,STEEL)
   add(2,.31,1.038,.005)
   V(.31,.805,.005,.079,.146,DARK)
   V(.31,.88,.005,.213,.128,blue)
   for(let k=0;k<12;k++){let a=k*PI/6;V(.31+.126*Math.cos(a),.896,.005+.126*Math.sin(a),.163,.01,BLUE)}
   V(.31,1.093,.005,.043,.126,navy)
   screen(.31,1.009,.143,.312,.084,1)
   begin(2,'spindle',.65,1,'Shaft',[0,.147,0])
   V(.31,.284,.005,.608,.017,STEEL)
   for(let y of [.301,.454]){
    V(.31,y-.026,.005,.052,.043,DARK)
    for(let j=0;j<4;j++){
     let a=j*PI/2+(y>.4?.59:0),dx=Math.cos(a),dz=Math.sin(a)
     c([.31+.029*dx,y,.005+.029*dz],[.31+.211*dx,y,.005+.211*dz],.022,orange,8,.044)
    }
   }
   add(4,.993,.525,-.026)
   V(.993,.107,-.041,.41,.039,DARK);b([.993,.132,-.041],[.313,.043,.276],navy)
   X(.535,.446,-.035,.4,.022,STEEL);X(.598,.446,-.035,.095,.051,BRASS)
   b([.993,.522,-.035],[.493,.343,.185],teal)
   b([.993,.525,.067],[.46,.307,.025],enamel)
   screen(.993,.572,.099,.391,.137,2)
   for(let j=0;j<5;j++)Z(.857+j*.069,.431,.077,.021,.018,j===0?orange:navy)
 }


 if(gl){gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(vertices),gl.STATIC_DRAW)}
}


const clamp=(a,l,h)=>Math.min(h,Math.max(l,a))
let fitted=-1
function home(y=-.33,p=.308){fitted=-1;camera={yaw:y,pitch:p,target:[0,.60,0],px:0,py:0,span:3.12};zoom=1;isolate=false}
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
 const cs=Math.cos(assemblyAngle),sn=Math.sin(assemblyAngle)
 const rotate=([x,y,z])=>[.31+(x-.31)*cs-(z-.005)*sn,y,.005+(x-.31)*sn+(z-.005)*cs]
 for(let o of groups)if(visible(o)){
  let delta=exploded?o.shift:[0,0,0]
  const world=j=>{const point=v.slice(j,j+3);return project(A(o.part==='Shaft'?rotate(point):point,delta))}
  for(let j=o.start*9;j<9*(o.start+o.count);j+=27){
   let a=world(j),b=world(j+9),c=world(j+18);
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
 if(lab===5)return [label(info.source,' Hz',0),label(info.rate,' Hz',0),label(info.measured,' kPa')]
 if(lab===6)return [label(info.mass,' g'),info.shift===0?'Shift A':info.shift===1?'Shift B':'—']
 if(lab===7)return [label(info.load,' kW',1),label(info.temp,' °C')]
 return [label(info.feed,' L/min',1),label(info.rpm,' rpm',0),label(info.yieldPct,' %')]
}

// Physical arrows travel along wetted centrelines. Gold dots show signal
// transmission only. Playback speeds are illustrative, never flow estimates.
let motorFrame=0,lastMotion=0,travel=0,flowTravel=0,sampleAt=-Infinity
function showMotion(ctx){
 if(!info.running||exploded||isolate||!host.clientWidth||!host.clientHeight)return
 const elapsed=performance.now()-sampleAt
 // A fresh cup or batch is charged once per observation. Mixing continues between charges.
 const batchFeed=lab===6||lab===8
 const activeDose=!batchFeed||reduced||elapsed<340
 ctx.save()
 ctx.lineWidth=1.1
 for(const path of paths){
  const signal=path.signal
  if(!signal&&!activeDose)continue
  if(lab===7&&signal==='power'&&!(info.load>0))continue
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
 if(batchFeed&&activeDose&&!reduced){
  const [x,y]=project(lab===6?[.044,.475,.132]:[.094,.744,.018])
  const [u,v]=project(lab===6?[.044,.379,.132]:[.094,.527,.018])
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(u,v);ctx.strokeStyle='#0099b7';ctx.lineWidth=clamp(.017*S,2,6);ctx.stroke()
 }
 ctx.restore()
 if(!reduced&&!motorFrame)motorFrame=requestAnimationFrame(motionFrame)
}
function motionFrame(now){
 motorFrame=0
 if(dead||!info.running||isolate||exploded||!host.clientWidth||!host.clientHeight)return
 const dt=Math.min(120,now-lastMotion)
 if(dt<40){motorFrame=requestAnimationFrame(motionFrame);return}
 // Accumulate distance so a live control change never repositions a marker.
 const speed=lab===8?info.feed/2:1
 travel+=dt*.00031;flowTravel+=dt*.00031*clamp(Number.isFinite(speed)?speed:1,.22,2.3);lastMotion=now
 if(lab===8){
  assemblyAngle=(assemblyAngle+dt*.003*(info.rpm||400)/400)%(PI*2)
  if(gl)drawGL();else if(now-lastSoft>=125){lastSoft=now;soft()}
 }
 drawInstruments()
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
  for(const side of [pref,-pref])for(const offset of [0,-1,1,-2,2])for(let j=lab===6&&i===2?-1:0;j<=5;j++){
   const u=clamp(x-width/2+offset*(width+4),3,W-width-3)
   const v=clamp(y+(side<0?-height:0)+side*(24+(height+4)*j),4,H-height-4)
   let score=Math.hypot(x-u-width/2,y-v-height/2)+(side===pref?0:22)
   if(Math.abs(y-v-height/2)<height/2+4&&Math.abs(x-u-width/2)<width/2+4)score+=80
   if(lab===6&&i===2&&!isolate&&Math.abs(x-u-width/2)<width/2+16)score+=165
   if(exclusions.some(([a,b,z,r])=>Math.abs(a-u-width/2)<r+width/2+2&&Math.abs(b-v-height/2)<height/2+10))score+=120
   if(bounds.some(([l,h,w,t])=>u<l+w+3&&l<u+width+3&&v<h+t+3&&h<v+height+3))score+=1e5
   if(score<cost){cost=score;left=u;top=v}
  }
  bounds.push([left,top,width,height])
  el.style.left=left+'px';el.style.top=top+'px';el.classList.toggle('chosen',selected===i)
  let dx=x-left-width/2,dy=y-top-height/2,stem=el.firstChild
  stem.style.width=Math.hypot(dx,dy)+'px';stem.style.transform='rotate('+Math.atan2(dy,dx)+'rad)'
 }
 drawInstruments()
}
function drawInstruments(){
 const vals=channels()
 const ctx=hud.getContext('2d');ctx.setTransform(hud.width/W,0,0,hud.height/H,0,0);ctx.clearRect(0,0,W,H)
 showMotion(ctx)
 if(Math.cos(camera.yaw)>.45&&camera.pitch<.86)for(let ob of displays){
  if(isolate&&ob.id!==selected)continue
  const [x,y]=project(ob.p),val=vals[ob.channel];if(ob.w*S<18)continue
  ctx.font='bold '+clamp(ob.w*S/6,7,21)+'px monospace';ctx.fillStyle='#a7ffdf';ctx.textAlign='center';ctx.textBaseline='middle'
  ctx.save();ctx.translate(x,y);ctx.rotate(Math.atan(Math.sin(camera.pitch)*Math.tan(camera.yaw)));let face=ob.w*S*Math.cos(camera.yaw),ht=clamp(ob.w*S/4,9,27);ctx.fillStyle='#102936';ctx.fillRect(-face*.51,-ht/2,face*1.02,ht);ctx.fillStyle='#acffea';ctx.fillText(face<28?(val??'—').replace(/\s(?:rpm|kPa|Hz|L\/min|°C|kW|g|%)$/,''):val??'—',0,0,ob.w*S*Math.cos(camera.yaw));ctx.restore()
 }
}
function paint(){
 rr=0;if(dead)return
 W=host.clientWidth;H=host.clientHeight;if(!W||!H)return
 let unit=Math.min(W/camera.span,H/(exploded?2.07:1.88))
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
 // Frontmost actual projected triangle prevents the circular pan from stealing cup clicks.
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
 if(data.running&&(!info.running||data.sample!==info.sample))sampleAt=performance.now()
 info=data;overlays()},destroy(){dead=true;cancelAnimationFrame(motorFrame);resize.disconnect();cancelAnimationFrame(rr);if(gl){canvas.removeEventListener?.('webglcontextlost',onLost);gl.deleteBuffer(buffer);gl.deleteProgram(program);gl.getExtension('WEBGL_lose_context')?.loseContext()}}}
}

