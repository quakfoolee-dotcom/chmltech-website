'use strict';
// The same per-normal radiance table and light-space depth samples feed both renderers.
// RGB8 is display-referred. No secondary tone map, material light or gamma correction.
function packedLightTable(){
 lightTable(camera.matrixWorldInverse.elements,1);
 const out=new Float32Array(128*128*4);
 for(let i=0;i<16384;i++){out[4*i]=diffuse[i];out[4*i+1]=metal[i];out[4*i+2]=spec[i]}
 return out
}
const pemShaders={
 vs:`#version 300 es
 precision highp float;
 precision highp int;
 layout(location=0) in vec3 position;
 layout(location=1) in vec3 normal;
 layout(location=2) in vec3 color;
 layout(location=3) in vec2 uv;
 uniform mat4 m,eye;
 flat out vec3 pigment;
 flat out int finishID;
 out vec2 normalXY;
 void main(){
  gl_Position=m*vec4(position,1.);
  normalXY=(eye*vec4(normal,0.)).xy;
  pigment=round(255.*mix(12.92*color,1.055*pow(color,vec3(1./2.4))-.055,greaterThanEqual(color,vec3(.0031308))));
  finishID=int(uv.x*256.);
 }`,
 fs:`#version 300 es
 precision highp float;
 precision highp int;
 precision highp sampler2D;
 flat in vec3 pigment;
 flat in int finishID;
 in vec2 normalXY;
 uniform sampler2D tableTex,finishes;
 uniform int special,studio;
 out vec4 result;
 void main(){
  if(special==2){result=vec4(245.,112.,25.,255.)/255.;return;}
  vec3 light=texelFetch(tableTex,clamp(ivec2(64.+63.49*normalXY),ivec2(0),ivec2(127)),0).rgb;
  vec2 property=texelFetch(finishes,ivec2(finishID,0),0).gb;
  float metallic=special==1?0.:property.y,gloss=special==1?.06:1.-property.x;
  float strength=(.31+.96*metallic)*gloss;
  if(studio==1&&special!=1)strength*=.64+.53*metallic;
  vec3 rgb=pigment*mix(light.r,light.g,metallic)+light.b*strength+vec3(0.,2.,5.);
  result=vec4(floor(clamp(rgb,0.,255.))/255.,1.);
 }`,
 quad:`#version 300 es
 void main(){gl_Position=vec4(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.,0.,1.);}`,
 post:`#version 300 es
 precision highp float;
 precision highp int;
 precision highp sampler2D;
 uniform sampler2D colorTex,depthTex,shadowTex;
 uniform mat4 inv,sun;
 uniform vec4 style;
 uniform int floorOn;
 out vec4 result;
 float depth(ivec2 p){float d=texelFetch(depthTex,p,0).r;return d>=1.?2.:2.*d-1.;}
 float covered(ivec2 p,float z){return z>texelFetch(shadowTex,p,0).r?1.:0.;}
 float shadowAt(vec3 point){
  vec3 p=(sun*vec4(point,1.)).xyz;
  float size=float(textureSize(shadowTex,0).x);
  vec2 q=(vec2(p.x,-p.y)+1.)*(.5*size)-.5;
  if(any(lessThan(q,vec2(0.)))||any(greaterThanEqual(q,vec2(size-1.))))return 0.;
  ivec2 a=ivec2(q);vec2 f=fract(q);float z=p.z-3.6/size;
  return mix(mix(covered(a,z),covered(a+ivec2(1,0),z),f.x),mix(covered(a+ivec2(0,1),z),covered(a+ivec2(1,1),z),f.x),f.y);
 }
 void main(){
  ivec2 dims=textureSize(colorTex,0),p=ivec2(gl_FragCoord.xy);
  vec2 xy=gl_FragCoord.xy/vec2(dims)*2.-1.;
  float z=depth(p);bool bg=z>1.;
  vec3 rgb=round(texelFetch(colorTex,p,0).rgb*255.);
  if(bg){
   float b=style.z+floor(style.w*float(dims.y-1-p.y)/float(dims.y));
   rgb=vec3(b-5.,b+2.,b+5.);
  }
  if(style.x>0.&&(!bg||(floorOn==1&&inv[2].y< -1.))){
   if(bg)z=(-.002-inv[3].y-inv[0].y*xy.x-inv[1].y*xy.y)/inv[2].y;
   float f=style.x*shadowAt(vec3(xy,z))*(bg?.53:1.);
   float ao=0.;
   if(!bg&&p.x>6&&p.x<dims.x-6&&p.y>=6&&p.y<dims.y-7){
    const ivec2 offsets[6]=ivec2[6](ivec2(2,0),ivec2(0,2),ivec2(5,5),ivec2(-5,5),ivec2(0,6),ivec2(6,0));
    for(int i=0;i<6;i++){
     float a=z-depth(p-offsets[i]),b=z-depth(p+offsets[i]);
     if(a+b>.000008){if(a>.000008&&a<.00055)ao+=.031;if(b>.000008&&b<.00055)ao+=.031;}
    }
   }
   rgb=roundEven(max(vec3(0.),rgb*(1.-vec3(.389,.34,.28)*f-vec3(1.,1.,.94)*ao)));
  }
  if(!bg&&style.y!=0.){
   float k=exp2(style.y*.54);rgb=roundEven(k*rgb/(1.+(k-1.)*.64*rgb/255.));
  }
  result=vec4(rgb/255.,1.);
 }`
};

// Flow markers compare their leading edge with the depth of the actual visible hardware.
const dotVertex=`#version 300 es
 layout(location=0) in vec4 point;
 out float radius;
 void main(){gl_Position=vec4(point.xyz,1.);radius=point.w;gl_PointSize=2.*point.w+2.;}`;
const dotFragment=`#version 300 es
 precision highp float;
 precision highp int;
 uniform highp sampler2D depthTex;
 in float radius;
 out vec4 result;
 void main(){
  if(gl_FragCoord.z>texelFetch(depthTex,ivec2(gl_FragCoord.xy),0).r)discard;
  float dist=length(gl_PointCoord-.5)*(2.*radius+2.);
  if(dist>radius+.5)discard;
  result=vec4((dist>radius-.6?vec3(112.,64.,23.):vec3(255.,205.,56.))/255.,1.);
 }`;
function createPemGL(gl,plant){
 const program=(v,f)=>{
  const p=gl.createProgram();
  for(const [type,s] of [[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){
   const sh=gl.createShader(type);gl.shaderSource(sh,s);gl.compileShader(sh);
   if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(sh));
   gl.attachShader(p,sh);gl.deleteShader(sh)
  }
  gl.linkProgram(p);
  if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p));
  const locations=new Map();
  return {p,u(name){if(!locations.has(name))locations.set(name,gl.getUniformLocation(p,name));return locations.get(name)}}
 };
 const mesh=program(pemShaders.vs,pemShaders.fs),screen=program(pemShaders.quad,pemShaders.post),points=program(dotVertex,dotFragment);
 const bind=(unit,tex)=>{gl.activeTexture(gl.TEXTURE0+unit);gl.bindTexture(gl.TEXTURE_2D,tex)};
 function texture(unit){
  const t=gl.createTexture();bind(unit,t);
  for(let k of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,k,gl.NEAREST);
  for(let k of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE);
  return t
 }
 const upload=(i,tex,fmt,w,h,kind,type,data)=>{bind(i,tex);gl.texImage2D(gl.TEXTURE_2D,0,fmt,w,h,0,kind,type,data)};
 const lut=texture(0),palette=texture(1),rgb=texture(2),depth=texture(3),shadow=texture(4),fb=gl.createFramebuffer();
 const finishes=Object.values(plant.units)[0].obj.material.metalnessMap.image.data;
 upload(1,palette,gl.RGBA8,256,1,gl.RGBA,gl.UNSIGNED_BYTE,finishes);
 upload(4,shadow,gl.R32F,1,1,gl.RED,gl.FLOAT,new Float32Array([2]));
 for(let [pr,name,i] of [[mesh,'tableTex',0],[mesh,'finishes',1],[screen,'colorTex',2],[screen,'depthTex',3],[screen,'shadowTex',4],[points,'depthTex',3]]){
  gl.useProgram(pr.p);gl.uniform1i(pr.u(name),i)
 }
 gl.disable(gl.DITHER);
 const arrays=new WeakMap(),dotBuffer=gl.createBuffer(),dotVAO=gl.createVertexArray();
 gl.bindVertexArray(dotVAO);gl.bindBuffer(gl.ARRAY_BUFFER,dotBuffer);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,4,gl.FLOAT,false,0,0);gl.bindVertexArray(null);
 let w,h,lastShadow=null;
 function buffers(g){
  if(!arrays.has(g)){
   const vao=gl.createVertexArray();gl.bindVertexArray(vao);
   for(const [i,name] of ['position','normal','color','uv'].entries()){
    const attr=g.attributes[name];gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,attr.array,gl.STATIC_DRAW);
    gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,attr.itemSize,gl.FLOAT,false,0,0)
   }
   gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,g.index.array,gl.STATIC_DRAW);
   arrays.set(g,vao)
  }
  return arrays.get(g)
 }
 function setSize(W,H){
  if(w===W&&h===H)return;
  w=h=0;
  gl.canvas.width=W;gl.canvas.height=H;
  if(gl.drawingBufferWidth!==W||gl.drawingBufferHeight!==H)throw Error('Size limit');
  gl.viewport(0,0,W,H);
  upload(2,rgb,gl.RGBA8,W,H,gl.RGBA,gl.UNSIGNED_BYTE,null);
  upload(3,depth,gl.DEPTH_COMPONENT24,W,H,gl.DEPTH_COMPONENT,gl.UNSIGNED_INT,null);
  gl.bindFramebuffer(gl.FRAMEBUFFER,fb);
  gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,rgb,0);
  gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,depth,0);
  if(gl.checkFramebufferStatus(gl.FRAMEBUFFER)!==gl.FRAMEBUFFER_COMPLETE)throw Error('Incomplete framebuffer');
  gl.bindFramebuffer(gl.FRAMEBUFFER,null);w=W;h=H
 }
 function render(visible,changed,dots){
  if(gl.isContextLost())throw Error('Context lost');
  if(changed){
   const mat=new T.Matrix4().multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse);
   if(cast)buildShadow(visible);
   if(cast&&lastShadow!==lightMatrix){
    upload(4,shadow,gl.R32F,lightSize,lightSize,gl.RED,gl.FLOAT,lightDepth);lastShadow=lightMatrix
   }
   upload(0,lut,gl.RGBA32F,128,128,gl.RGBA,gl.FLOAT,packedLightTable());
   gl.bindFramebuffer(gl.FRAMEBUFFER,fb);
   gl.enable(gl.DEPTH_TEST);gl.enable(gl.CULL_FACE);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
   gl.useProgram(mesh.p);gl.uniformMatrix4fv(mesh.u('m'),false,mat.elements);gl.uniformMatrix4fv(mesh.u('eye'),false,camera.matrixWorldInverse.elements);
   gl.uniform1i(mesh.u('studio'),lighting==='studio'?1:0);
   for(const obj of visible){
    const g=obj.geometry;gl.bindVertexArray(buffers(g));
    gl.uniform1i(mesh.u('special'),obj.name==='yard'?1:obj.material.emissive.getHex()===0xff6600?2:0);
    gl.drawElements(gl.TRIANGLES,g.index.count,g.index.array.BYTES_PER_ELEMENT===4?gl.UNSIGNED_INT:gl.UNSIGNED_SHORT,0)
   }
   gl.bindVertexArray(null);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.disable(gl.CULL_FACE);gl.disable(gl.DEPTH_TEST);
   const inv=mat.clone().invert();
   gl.useProgram(screen.p);gl.uniformMatrix4fv(screen.u('inv'),false,inv.elements);
   if(cast)gl.uniformMatrix4fv(screen.u('sun'),false,lightMatrix.clone().multiply(inv).elements);
   gl.uniform4f(screen.u('style'),shadowFactor(),ev,backgroundBase(),backgroundRange());
   gl.uniform1i(screen.u('floorOn'),visible.some(o=>o.name==='yard')?0:1)
  }
  gl.useProgram(screen.p);gl.drawArrays(gl.TRIANGLES,0,3);
  if(dots.length){
   gl.useProgram(points.p);gl.bindVertexArray(dotVAO);gl.bindBuffer(gl.ARRAY_BUFFER,dotBuffer);
   gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(dots),gl.DYNAMIC_DRAW);gl.drawArrays(gl.POINTS,0,dots.length/4);gl.bindVertexArray(null)
  }
  if(changed&&gl.getError()!==gl.NO_ERROR)throw Error('WebGL draw failed')
 }
 return {getContext:()=>gl,setSize,render}
}

