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
  uniform vec4 spin;
  uniform float tint;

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
   N=n;C=mix(col,vec3(0.97,0.36,0.02),tint);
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
// Visual rotor speed is scaled for observation. Colour uses the physical
// solution signal, independent of instrument noise and recorder zero shift.
let phase=0,lastTurn=0
function advanceMotion(now){
 if(info.running&&!reduced)phase+=Math.min(80,Math.max(0,now-lastTurn))*.003*(lab===18?(info.rpm||300)/300:1)
 lastTurn=now
}
function dye(o){
 if(o.signal===undefined||info.actual==null)return 0
 if(lab===17)return clamp((o.signal===0?10-info.actual:info.actual)/10,0,1)
 if(lab===18)return clamp((info.actual-1)/(info.saturation-1),0,1)*.67
 if(lab===19)return clamp(info.x,0,1)
 if(lab===20)return clamp(info.actual/info.initial,0,1)
 return 0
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
  if(o.rotor)gl.uniform4f(location("spin"),...o.rotor,Math.cos(phase),Math.sin(phase))
  else gl.uniform4f(location("spin"),0,0,0,0)
  gl.uniform1f(location("tint"),dye(o))
  gl.uniform3fv(location("shift"),exploded?o.shift:[0,0,0]);
  gl.uniform1f(location("metal"),o.metal);
  gl.uniform1f(location("alpha"),o.alpha+.22*dye(o));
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
 17:[[-.156,0,0],[0,.045,.21],[.156,0,0],[-.156,.069,.059],[.156,.069,.059]],
 18:[[0,0,0],[0,.129,0],[-.061,0,0],[0,-.047,.402],[.06,.06,.095]],
 19:[[0,0,0],[0,.016,.429],[-.133,0,0],[-.133,0,0],[.133,0,0]],
 20:[[0,0,0],[0,.139,0],[-.095,.081,0],[.115,.081,0],[.091,0,0]]
}[lab]
const offset=i=>shifts[i]||[0,0,0]
const tagPosition=(p,i)=>project(exploded?A(p,offset(i)):p)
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
 function mixer(x,y,z,bottom,ch){
  add(1,x,y+.117,z+.103)
  V(x,y,z,.033,.135,navy);V(x,y+.033,z,.154,.106,teal)
  V(x,y+.187,z,.043,.112,DARK)
  for(let k=0;k<14;k++)V(x+.105*Math.cos(k*PI/7),y+.04,z+.105*Math.sin(k*PI/7),.144,.007,MOTOR)
  b([x,y+.114,z+.115],[.11,.096,.066],DARK)
  V(x,bottom,z,y-bottom,.011,STEEL)
  V(x,bottom-.029,z,.065,.032,BRASS)
  begin(1,'impeller');group.rotor=[x,z]
  for(let j=0;j<4;j++){
   let a=j*PI/2+.3
   let pt=(u,w)=>[x+u*Math.cos(a)-w*Math.sin(a),bottom+w*.7,z+u*Math.sin(a)+w*Math.cos(a)]
   quad(pt(.018,-.024),pt(.167,-.044),pt(.167,.044),pt(.018,.024),STEEL)
  }
  begin(1)
  if(ch!=null){b([x,y+.115,z+.144],[.251,.092,.033],DARK);screen(x,y+.115,z+.159,.231,.077,ch)}
 }
 function panel(i,x,y,z,w,ch,col,side,point){
  sensor(i,x,y,z,w,ch,col,side)
  upright(x,z-.106,y,.033);Z(x,y,z-.11,.084,.019,DARK)
  V(x,.11,z-.106,.021,.058,DARK)
  if(point){
   const [u,v,h]=point
   const cable=lab===18?[[x,y+.065,z],[x,.964,z],[u,.964,h]]:[[x,y-.065,z],[x,y-.126,z],[u,y-.126,z],[u,y-.126,h],[u,v,h]]
   t(cable.filter((q,k)=>!k||q.some((v,i)=>v!==cable[k-1][i])),.009,wire)
   V(x,y-.119,z,.042,.015,STEEL)
  }
 }
 function vessel(x,z,y,r,base,level,col){
  for(let s of [-1,1])for(let q of [-1,1]){
   let u=x+s*r*.685,w=z+q*r*.685
   V(u,.108,w,base-.108,.023,STEEL)
   V(u,.108,w,.021,.043,DARK)
  }
  V(x,base-.035,z,.045,r+.008,DARK)
  ring([x,base+.01,z],r,.011,STEEL)
  lid(x,y,r,z)
  begin(0,'wall',.2,.12,'Cover')
  c([x,base,z],[x,y,z],r,glass,40)
  begin(0,'charge',.1,.22);group.signal=0
  c([x,base+.01,z],[x,level,z],r-.012,col,40)
  begin(0,'surface',.2,.61)
  ring([x,level,z],r-.015,.005,col)
  for(let j=0;j<9;j++){
   const offset=j%2?.022:.048
   X(x-r*.5,base+.095+j*.047,z+r*.89,offset,.0036,DARK)
  }
 }
 if(lab===17){
  // Equal sealed cells. A flat membrane occupies their shared opening.
  for(let s of [-1,1]){
   const x=s*.408,id=s<0?0:2,col=s<0?'#078ba3':'#36b7c4'
   add(id,x,.198,.337,1)
   b([x,.188,0],[.746,.153,.647],navy)
   b([x,.266,0],[.75,.035,.657],grey)
   for(let j of [-1,1]){
    Z(x+.243*j,.184,.324,.028,.041,j<0?DARK:teal)
    Z(x+.243*j,.184,.352,.009,.012,j<0?ice:water)
   }
   b([x,.185,.326],[.296,.018,.01],col)
   b([x,.916,0],[.765,.032,.665],STEEL)
   b([x,.894,0],[.739,.012,.64],navy)
   for(let a of [-.3,.3])for(let u of [-.278,.278])bolt([x+a,.933,u],undefined,.011)
   b([x+s*.358,.587,0],[.017,.604,.608],glass)
   for(let dz of [-.314,.314])b([x+s*.364,.588,dz],[.033,.619,.031],DARK)
   b([x-s*.016,.59,-.311],[.756,.612,.021],ice)
   for(let j=0;j<10;j++)b([x+s*.268,.338+j*.047,.325],[j%2?.046:.105,.006,.006],navy)
   // Rounded magnetic bar with central pivot band.
   begin(id,'stir bar');group.rotor=[x,.067]
   X(x-.136,.323,.067,.272,.029,enamel);X(x-.012,.323,.067,.024,.033,teal)
   begin(id,'cell',.2,.14,'Cover')
   b([x-s*.016,.585,.312],[.76,.608,.014],glass)
   begin(id,'solution',.15,.23);group.signal=id
   // Liquid reaches the two faces of M-501. Each compartment is sealed.
   b([x-s*.019,.522,0],[.748,.462,.6],water)
   begin(id,'surface',.2,.64)
   group.signal=id;b([x-s*.019,.755,0],[.748,.005,.602],water)
   const u=.502*s
   sensor(s<0?3:4,u,1.113,.075,.465,s<0?0:1,col)
   V(u,.47,.075,.584,.013,STEEL);V(u,.457,.075,.063,.024,BLACK)
   V(u,.932,.075,.057,.034,BRASS);V(u,.987,.075,.054,.023,DARK)
  }
  add(1,0,.6,.347,-1)
  b([0,.597,0],[.03,.634,.668],gold)
  for(let s of [-1,1]){
   b([s*.027,.596,.31],[.022,.645,.064],BRASS)
   b([s*.027,.59,-.297],[.022,.634,.056],BRASS)
   b([s*.028,.315,0],[.023,.066,.626],BRASS)
   b([s*.028,.844,0],[.023,.132,.637],BRASS)
   for(let j=0;j<5;j++)Z(s*.026,.343+j*.127,.338,.013,.008,DARK)
  }
  b([0,.6,.339],[.021,.64,.019],orange)
  // No bulk flow crosses M-501. Only diffusing solute is drawn below.
 }else if(lab===18){
  const x=.056
  add(0,x,.233,.345,1)
  vessel(x,0,.885,.366,.245,.698,water)
  begin(0,'vent')
  t([[x+.189,.849,-.151],[x+.189,1.083,-.151],[x+.555,1.083,-.151]],.021,blue,true)
  X(x+.533,1.083,-.151,.04,.033,STEEL)
  V(x+.189,.907,-.151,.05,.036,BRASS)
  for(let i of [-1,1])b([x+.298*i,.528,-.14],[.061,.455,.012],grey)
  mixer(x,.91,0,.438,0)
  begin(2)
  upright(-.864,-.116,.938,.044)
  b([-.864,.572,-.058],[.251,.713,.039],ice)
  for(let j=0;j<10;j++)b([-.79,.41+j*.039,-.036],[j%2?.035:.058,.007,.005],navy)
  Z(-.864,.868,-.116,.175,.037,STEEL)
  V(-.864,.323,.043,.51,.016,grey)
  paths.push([[-.864,.333,.043],[-.864,.826,.043]])
  for(let h of [.327,.788]){
   V(-.864,h,.043,.055,.072,navy);V(-.864,h+.008,.043,.016,.074,STEEL)
  }
  sensor(2,-.864,.876,.077,.407,1,teal)
  begin(2,'supply')
  t([[-1.25,.226,.043],[-.864,.226,.043],[-.864,.333,.043]],.023,blue,true)
  flange(-1.17,.226,.043,.023)
  Z(-1.054,.226,.049,.056,.04,DARK);Z(-1.054,.226,.105,.036,.054,orange)
  t([[-.864,.826,.043],[-.566,.826,.043],[-.566,.312,.043],[x-.211,.312,.043]],.02,blue,true)
  flange(-.431,.312,.043,.02)
  const q=.365*Math.min(1,Math.max(0,(Number.isFinite(info.gas)?info.gas:0)/10))+.39
  if(Number.isFinite(info.gas))c([-.864,q-.017,.043],[-.864,q+.017,.043],.019,orange,12,.034)
  begin(2,'flowmeter',.3,.18,'Cover')
  V(-.864,.38,.043,.411,.048,glass)
  // Air is released through the holes of the ring below the impeller.
  add(3,x,.312,.223,1)
  X(x-.379,.312,.043,.174,.019,BRASS)
  ring([x,.312,0],.215,.018,BRASS)
  for(let j=0;j<16;j++){
   let a=j*PI/8,u=x+.215*Math.cos(a),z=.215*Math.sin(a)
   V(u,.326,z,.007,.008,navy)
  }
  // Both halves of the perforated ring are fed from the same nozzle.
  for(let side of [-1,1])paths.push(Array.from({length:17},(_,j)=>{
   const phi=PI-Math.asin(.043/.215)+side*j*PI/16
   return [x+.215*Math.cos(phi),.312,.215*Math.sin(phi)]
  }))
  panel(4,.91,.814,.037,.428,2,water,-1,[x+.261,.966,.053])
  V(x+.261,.459,.053,.493,.015,STEEL);V(x+.261,.907,.053,.051,.032,BRASS)
  V(x+.261,.441,.053,.06,.021,navy)
 }else if(lab===19){
  // One highlighted vapour–liquid contact with ghosted neighbouring internals.
  const r=.344
  add(0,0,1.059,.349,-1)
  b([0,.136,0],[.89,.052,.79],navy)
  V(0,.162,0,.048,.389,DARK);V(0,.203,0,.031,.377,STEEL)
  lid(0,1.06,r)
  for(let s of [-1,1])for(let h of [-1,1]){
   V(.259*s,.222,h*.26,.867,.012,DARK)
   V(.259*s,1.088,h*.26,.018,.019,BRASS)
  }
  for(let y of [.245,.374,.894,1.051])ring([0,y,0],r,.011,grey)
  t([[.144,1.055,0],[.144,1.196,0],[.494,1.196,0]],.026,blue,true)
  X(.495,1.196,0,-.021,.039,STEEL)
  t([[-.521,1.147,0],[-.263,1.147,0],[-.263,1.055,0]],.021,teal,true)
  X(-.506,1.147,0,-.022,.035,STEEL)
  t([[-.541,.267,0],[-.333,.267,0]],.024,blue,true)
  t([[.331,.267,0],[.541,.267,0]],.024,teal,true)
  for(let s of [-1,1])X(.52*s,.267,0,.023*s,.039,STEEL)
  begin(0,'wall',.22,.13,'Cover')
  c([0,.219,0],[0,1.062,0],r,glass,40)
  begin(0,'context',.3,.43,'Cover')
  // These are open support rings, not extra equilibrium stages.
  for(let y of [.379,.886])ring([0,y,0],r-.012,.009,STEEL)
  add(1,.055,.625,.349,1)
  // Tray deck and froth. Liquid enters at left and exits at right.
  // Sieve deck with a cutout along the outlet downcomer.
  for(let j=-12;j<=12;j++){
   const z=.026*j,w=Math.sqrt(.337**2-z*z)
   const end=Math.abs(z)<.16?.221:w
   b([(end-w)/2,.621,z],[w+end,.022,.026],gold)
  }
  ring([0,.623,0],.342,.017,orange)
  for(let j=-2;j<=2;j++)for(let h=-3;h<=3;h++)if(Math.hypot(j*.067,h*.072)<.256){
   V(j*.067,.632,h*.072,.008,.012,navy)

  }
  for(let s of [-1,1]){
   const y=s===1?.435:.677
   b([s*.221,y+.118,0],[.017,.236,.346],BRASS)
   b([s*.28,y+.118,-.158],[.116,.236,.011],STEEL)
   b([s*.28,y+.118,.158],[.116,.236,.011],STEEL)
  }
  begin(1,'liquid',.15,.21);group.signal=1
  V(0,.633,0,.058,.33,water)
  for(let s of [-1,1])b([s*.262,(s===1?.535:.785),0],[.059,.21,.303],aqua)
  paths.push([[-.263,1.055,0],[-.263,.654,0],[-.175,.654,0],[.182,.681,0],[.27,.681,0],[.27,.267,0],[.331,.267,0]])
  paths.push([[-.333,.267,0],[-.095,.267,0],[-.095,.612,0],[-.095,.929,0],[.144,1.055,0]])
  paths.push([[.095,.514,.04],[.095,.999,.04]])
  panel(2,-.979,.452,.021,.365,0,hot,1,[-.651,.326,.021])
  X(-.657,.473,.021,.515,.016,STEEL);V(-.651,.325,.021,.153,.021,DARK)
  X(-.385,.473,.021,.066,.044,BRASS)
  panel(3,-.979,1.036,.021,.365,1,orange,-1,[-.651,.91,.021])
  X(-.657,.811,.021,.515,.016,STEEL);V(-.651,.807,.021,.104,.021,DARK)
  X(-.385,.811,.021,.066,.044,BRASS)
  panel(4,.97,.805,.014,.375,2,teal,-1,[.651,.679,.014])
  X(.27,.577,.014,.402,.018,STEEL);V(.651,.57,.014,.115,.021,DARK)
  X(.32,.577,.014,.065,.044,BRASS)
 }else if(lab===20){
  const x=-.397,z=0
  add(0,x,.225,.33,1)
  vessel(x,z,.875,.326,.239,.714,water)
  begin(0,'jacket',.16,.14,'Cover')
  V(x,.292,0,.504,.374,water)
  begin(0,'ferrules')
  for(let a of [.286,.796]){
   ring([x,a,0],.35,.027,teal)
   ring([x,a+.018,0],.351,.014,STEEL)
  }
  for(let h of [.372,.504,.637])ring([x,h,0],.367,.006,glass)
  mixer(x,.9,0,.425,null)
  sensor(2,-1.036,1.071,.03,.377,0,orange)
  t([[-1.036,.999,.03],[-1.036,.947,.03],[x-.238,.947,.03],[x-.238,.402,.03]],.016,STEEL)
  V(x-.238,.896,.03,.046,.033,BRASS)
  V(-1.036,.954,.03,.048,.027,DARK)
  sensor(3,.283,1.071,.058,.459,1,water)
  t([[.283,.997,.058],[.283,.947,.058],[x+.235,.947,.058],[x+.235,.442,.058]],.013,STEEL)
  V(x+.235,.896,.058,.043,.033,BRASS)
  V(x+.235,.442,.058,.066,.022,navy)
  V(.283,.951,.058,.048,.027,DARK)
  // A thermostatic circulator provides the jacket boundary. No process stream enters or leaves.
  const u=.874
  add(4,u,.428,.352,1)
  b([u,.364,0],[.695,.494,.675],ice)
  b([u,.143,0],[.714,.066,.7],navy)
  b([u,.607,0],[.725,.049,.706],DARK)
  b([u,.641,0],[.636,.031,.617],STEEL)
  b([u,.719,-.192],[.648,.218,.296],teal)
  b([u,.81,-.192],[.661,.043,.317],navy)
  for(let j=0;j<8;j++)b([u-.148,.241+j*.039,.341],[.287,.015,.008],DARK)
  b([u+.164,.38,.34],[.173,.299,.009],navy)
  Z(u+.164,.449,.351,.037,.047,orange)
  for(let a of [-1,1])Z(u+.164+.033*a,.31,.351,.022,.017,a<0?water:teal)
  V(u,.66,.162,.048,.138,DARK)
  V(u,.706,.162,.014,.122,STEEL)
  for(let s of [-1,1])V(u+.252*s,.645,.158,.038,.034,BLACK)
  for(let [y,h,col] of [[.351,-.117,teal],[.726,.116,teal]]){
   let pts=[[x+Math.sqrt(.351**2-h*h),y,h],[.241,y,h],[.241,y===.351?.287:.501,h],[.538,y===.351?.287:.501,h]]
   t(y===.351?pts.reverse():pts,.029,col,true)
   X(x+.316,y,h,.048,.042,STEEL);X(.474,y===.351?.287:.501,h,.057,.043,DARK)
   flange(.398,y===.351?.287:.501,h,.026)
  }
  // A notional jacket streamline links the low supply to the high return.
  const a0=Math.asin(-.117/.351),a1=Math.asin(.116/.351)
  paths.push(Array.from({length:65},(_,j)=>{
   const k=j/64,ang=a0+(a1-a0+4*PI)*k
   return [x+.351*Math.cos(ang),.351+.375*k,.351*Math.sin(ang)]
  }))
 }
 // In exploded view keep the readouts attached to their parent geometry.
 for(let g of groups)if(g.tag>=0)g.shift=offset(g.tag)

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
  const strength=dye(o)
  function point(j){
   const p=v.slice(j,j+3)
   if(o.rotor){
    const [x,z]=o.rotor,u=p[0]-x,w=p[2]-z
    p[0]=x+u*Math.cos(phase)-w*Math.sin(phase)
    p[2]=z+w*Math.cos(phase)+u*Math.sin(phase)
   }
   return project(A(p,delta))
  }
  for(let j=o.start*9;j<9*(o.start+o.count);j+=27){
   let a=point(j),b=point(j+9),c=point(j+18)
   if(Math.abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))<.05)continue
   let f=(night ? .74 : 1)*(.56+.45*Math.abs(-.3*v[j+3]+.77*v[j+4]+.57*v[j+5]))+(o.tag===selected ? .085 : 0)
   faces.push([a[2]+b[2]+c[2],a,b,c,v.slice(j+6,j+9).map((t,i)=>Math.round((t*(1-strength)+strength*[.97,.36,.02][i])*f*255)),o.alpha+.22*strength])
  }
 }
 faces.sort((a,b)=>(b[5]===1)-(a[5]===1)||a[0]-b[0]);if(ctx.createImageData&&rasterize(faces,dpr))return
 ctx.lineWidth=.6
 for(let [,a,b,c,rgb,alpha] of faces){let k='rgba('+rgb.join(',')+','+alpha+')';ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.lineTo(c[0],c[1]);ctx.closePath();ctx.fillStyle=ctx.strokeStyle=k;ctx.fill();ctx.stroke()}
}
function channels(){
 const label=(x,s,p=2)=>Number.isFinite(x)?x.toFixed(p)+s:'—'
 if(lab===17)return [label(info.donor,' mol/m³',4),label(info.measured,' mol/m³',4)]
 if(lab===18)return [label(info.rpm,' rpm',0),label(info.gas,' L/min',1),label(info.measured,' mg/L',3)]
 if(lab===19)return [info.yin,info.measured,info.x].map(v=>label(v,'',4))
 return [label(info.temp,' K',0),label(info.measured,' mol/L',4)]
}
function overlays(){
 if(dead)return
 if(!S||!W||!H)return
 let bounds=[]
 for(let [i,ob] of anchors.entries()){
  let el=readouts.children[i],[x,y]=tagPosition(ob.p,i);el.hidden=!labels||isolate&&i!==selected||x<0||x>W||y<0||y>H
  if(el.hidden)continue
  let width=el.offsetWidth||62,height=el.offsetHeight||28
  let left,top,cost=Infinity
  // Try both sides of the tag and reserve space for the numeric indicators.
  const pref=ob.offset<0?-1:1
  const exclusions=displays.filter(d=>d.w*S>=18&&(!isolate||d.id===selected)).map(d=>[...tagPosition(d.p,d.id),d.w*S/2])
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
 drawIndicators()
}
// Animated markers follow the actual centre lines during acquisition.
// They indicate direction only. Their playback speed is independent of measured velocity.
let markerFrame=0,markerTime=0,activeSeconds=0,markerDistance=0
function flowMarkers(ctx){
 if(!info.running||isolate||exploded||!host.clientWidth||!host.clientHeight)return
 // Particles are projected from rig coordinates, including on mobile.
 const time=reduced?0:activeSeconds
 const particle=(p,size,colour)=>{
  const [x,y]=project(p)
  ctx.beginPath();ctx.arc(x,y,clamp(size*S,1.45,5),0,2*PI)
  ctx.fillStyle=colour;ctx.fill();ctx.strokeStyle='#194c66';ctx.lineWidth=.8;ctx.stroke()
 }
 if(lab===17){
  // Gradient-dependent solute transfer. At equilibrium the net flux disappears.
  const drive=info.actual==null?0:clamp(1-info.actual/5,0,1)
  // Random motion persists in each well-mixed cell at equilibrium.
  for(let side of [-1,1]){
   const count=info.actual==null?8:Math.round(10*(1-side*drive))
   for(let j=0;j<count;j++){
    const a=j*2.4+time*.8,b=time+j*1.7
    particle([side*(.39+.245*Math.cos(a)),.54+.15*Math.sin(b),.21*Math.sin(a)],.009,'#ffca68')
   }
  }
  for(let j=0;j<Math.round(21*drive);j++){
   const u=(time*.44+j*.381966)%1
   particle([-.246+.492*u,.397+.035*(j%10)+.017*Math.sin(6*PI*u+j),.127*Math.sin(2*PI*u+j)],.013,'#ffad37')
  }
 }
 if(lab===18){
  for(let j=0;j<Math.round(8+4*(info.gas||0));j++){
   const u=(time*.62+j*.61803)%1
   const a=j*PI/8+u*.2,rad=.215+.011*Math.sin(j+u*14)
   particle([.056+rad*Math.cos(a),.335+u*.353,rad*Math.sin(a)],.008+.005*u,'#e7fdff')
  }
 }
 if(lab===19){
  for(let j=0;j<24;j++){
   const u=(time*1.38+j*.382)%1
   particle([.067*((j%5)-2),.641+u*.058,.072*(Math.floor(j/5)-2)],.009,'#defaff')
  }
 }
 for(const path of paths){
  let segments=path.slice(1).map((p,j)=>Math.hypot(...B(p,path[j])))
  let total=segments.reduce((sum,value)=>sum+value,0)
  if(total<.11)continue
  let pitch=total/Math.max(1,Math.round(total/(lab===20&&total>2?.64:.31)))
  for(let d=reduced ? .5*pitch:markerDistance%pitch;d<total;d+=pitch){
   let rem=d,j=0
   while(j<segments.length-1&&rem>segments[j])rem-=segments[j++]
   let a=project(path[j]),b=project(path[j+1]),frac=rem/(segments[j]||1)
   let [x,y]=lerp(a,b,frac),dx=b[0]-a[0],dy=b[1]-a[1],len=Math.hypot(dx,dy)
   if(len<.3||x<0||x>W||y<0||y>H)continue
   let f=clamp(.027*S,3,8)/len,ex=f*dx,ey=f*dy
   ctx.beginPath()
   ctx.moveTo(x+.8*ex,y+.8*ey);ctx.lineTo(x-.7*ex-.6*ey,y-.7*ey+.6*ex);ctx.lineTo(x-.7*ex+.6*ey,y-.7*ey-.6*ex);ctx.closePath()
   ctx.strokeStyle='#1a465e';ctx.lineWidth=.8;ctx.fillStyle=lab===19?(path.at(-1)[1]>path[0][1]||path[0][0]===-.541?'#c0e9ff':'#acffdb'):'#efffce';ctx.fill();ctx.stroke()
  }
 }
 if(!reduced&&!markerFrame)markerFrame=requestAnimationFrame(animateMarkers)
}
function animateMarkers(now){
 markerFrame=0
 if(dead||!info.running||!host.clientWidth||!host.clientHeight)return
 if(now-markerTime<36){markerFrame=requestAnimationFrame(animateMarkers);return}
 // Integrate travel so adjusting the gas rate cannot move arrows backwards.
 const dt=Math.min(80,Math.max(0,now-markerTime))*.001
 activeSeconds+=dt
 markerDistance+=dt*(lab===18?.08+.03*(info.gas||0):.22)
 markerTime=now;advanceMotion(now)
 if(gl&&lab!==19)drawGL()
 drawIndicators()
}
function drawIndicators(){
 const vals=channels()
 const ctx=hud.getContext('2d');ctx.setTransform(hud.width/W,0,0,hud.height/H,0,0);ctx.clearRect(0,0,W,H)
 flowMarkers(ctx)
 if(Math.cos(camera.yaw)>.45&&camera.pitch<.86)for(let ob of displays){
  if(isolate&&ob.id!==selected)continue
  const [x,y]=tagPosition(ob.p,ob.id),val=vals[ob.channel];if(ob.w*S<18)continue
  ctx.font='bold '+clamp(ob.w*S/6,7,21)+'px monospace';ctx.fillStyle='#a7ffdf';ctx.textAlign='center';ctx.textBaseline='middle'
  ctx.save();ctx.translate(x,y);ctx.rotate(Math.atan(Math.sin(camera.pitch)*Math.tan(camera.yaw)));let face=ob.w*S*Math.cos(camera.yaw),ht=clamp(ob.w*S/4,9,27);ctx.fillStyle='#102936';ctx.fillRect(-face*.51,-ht/2,face*1.02,ht);ctx.fillStyle='#acffea';ctx.fillText(face<28?(val??'—').replace(/\s(?:K|rpm|L\/min|mg\/L|mol\/m³|mol\/L)$/,''):val??'—',0,0,ob.w*S*Math.cos(camera.yaw));ctx.restore()
 }
}
function paint(){
 rr=0;if(dead)return
 W=host.clientWidth;H=host.clientHeight;if(!W||!H)return
 const reach=(exploded?1.42:1.35)*Math.abs(Math.sin(camera.yaw))+(exploded ? .82:.485)*Math.abs(Math.cos(camera.yaw))
 const rise=(exploded ? .77:.643)*Math.cos(camera.pitch)+reach*Math.abs(Math.sin(camera.pitch))
 let unit=Math.min(W/(exploded?3.36:camera.span),H/(exploded?2.07:1.88),H*.47/rise)
 if(fitted>=0)fitSelected(fitted,unit)
 S=unit*zoom
 const ratio=Math.min(2,devicePixelRatio||1);hud.width=Math.round(W*ratio);hud.height=Math.round(H*ratio)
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
initGL();if(!gl)ctx=canvas.getContext('2d')
home();build();const resize=new ResizeObserver(redraw);resize.observe(host);redraw()
return {action,renderer:gl?'WebGL':'Canvas 3D',graphics(){return {renderer:gl?'WebGL':'Canvas 3D',reason:rendererIssue}},inspect(i){selected=i;if(isolate||fitted>=0)aim(i);redraw()},update(data){
 const rebuild=lab===18&&info.gas!==data.gas
 info=data
 if(rebuild)build()
 redraw()
},destroy(){dead=true;resize.disconnect();cancelAnimationFrame(rr);cancelAnimationFrame(markerFrame);if(gl){canvas.removeEventListener?.('webglcontextlost',onLost);gl.deleteBuffer(buffer);gl.deleteProgram(program);gl.getExtension('WEBGL_lose_context')?.loseContext()}}}
}
