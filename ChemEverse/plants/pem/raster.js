const T=window.THREE;
const vec=(...a)=>new T.Vector3(...a),camera=new T.OrthographicCamera(-1,1,1,-1,.1,5000),keylight=vec(4,10,5).normalize()
// Both renderers use this preset, including the same key direction for the shadow map.
const lightPresets={
 studio:{name:'Studio',key:[4,10,5],shadow:true},
 balanced:{name:'Balanced',key:[4,10,5],shadow:true},
 daylight:{name:'Daylight',key:[-7,9,4],shadow:true},
 inspection:{name:'Inspection',key:[1,5,6],shadow:false}
};
let lighting='studio',cast=true,ev=0;
function setLight(id,shadows=lightPresets[id].shadow,exposure=0){
 const p=lightPresets[id],direction=vec(...p.key).normalize();
 if(!direction.equals(keylight)){keylight.copy(direction);casters=[]}
 lighting=id;cast=shadows;ev=exposure
}
function exposureCurve(pixels,stops){
 if(!stops)return pixels;
 const lut=new Uint8ClampedArray(256),k=Math.pow(2,stops*.54);
 for(let i=0;i<256;i++)lut[i]=k*i/(1+(k-1)*.64*i/255);
 for(let i=0;i<pixels.length;i+=4)if(zbuf[i>>2]<=1){
  pixels[i]=lut[pixels[i]];pixels[i+1]=lut[pixels[i+1]];pixels[i+2]=lut[pixels[i+2]]
 }
 return pixels
}

let scl=1;
function fitView(objects,width,height,dir,target){
 const b=new T.Box3(),mil=objects.filter(o=>o?.geometry?.boundingBox);
 for(let o of mil)b.union(o.geometry.boundingBox)
 const c=b.getCenter(vec());camera.position.copy(c).addScaledVector(dir.normalize(),1400);camera.lookAt(c);camera.updateMatrixWorld()
 b.makeEmpty();for(let o of mil)b.union(o.geometry.boundingBox.clone().applyMatrix4(camera.matrixWorldInverse))
 const s=b.getSize(vec()),center=b.getCenter(vec()).applyMatrix4(camera.matrixWorld)
 camera.position.add(center.clone().sub(c));target.copy(center)
 scl=Math.max(s.x/width,s.y/height)*(mil.length>25?1.055:1.092);camera.zoom=1;frame(width,height)
}
function frame(w,h){camera.left=-w*scl/2;camera.right=-camera.left;camera.top=h*scl/2;camera.bottom=-camera.top;camera.updateProjectionMatrix();camera.updateMatrixWorld()}
function shadowFactor(){return !cast?0:lighting==='studio'?1.31:lighting==='inspection'?.58:1}
function backgroundBase(){return lighting==='studio'?244:lighting==='daylight'?230:239}
function backgroundRange(){return lighting==='studio'?6:10}
let zbuf,img,buf,w0,h0;
function software(objects,w,h,moving=false){
 let n=w*h;
 if(w0!==w||h0!==h){w0=w;h0=h;zbuf=new Float32Array(n);img=new Uint8ClampedArray(n*4);buf=new Uint32Array(img.buffer)}
 zbuf.fill(2)
 for(let j=0;j<h;j++){let b=backgroundBase()+Math.floor(backgroundRange()*j/h);buf.fill(0xff000000|((b+5)<<16)|((b+2)<<8)|(b-5),j*w,j*w+w)}
 const mat=new T.Matrix4().multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse);
 const lit=cast&&(!moving||casters.length===objects.length&&objects.every((o,i)=>o===casters[i]));
 if(lit)buildShadow(objects);
 paint(objects,w,h,mat,zbuf,false,moving);
 if(lit){if(moving)orbitShadow(mat,w,h);else softShadow(mat,w,h)}
 return exposureCurve(img,ev)
}
// The CPU viewer projects the very same mesh into a second orthographic light camera.
// Keep the light depth map across orbit, pan and zoom. Rebuild on isolation or pipe changes.
let casters=[],lightMatrix,lightDepth,lightSize;
function buildShadow(objects){
 if(casters.length===objects.length&&objects.every((o,i)=>o===casters[i]))return;
 casters=objects.slice();
 let m=new T.Matrix4().lookAt(keylight,vec(),vec(0,1,0)).invert(),b=new T.Box3();
 for(let o of objects)b.union(o.geometry.boundingBox.clone().applyMatrix4(m));
 lightSize=objects.length>12?2048:1536;
 let a=b.min,d=b.max;
 lightMatrix=new T.Matrix4().makeOrthographic(a.x-.1,d.x+.1,d.y+.1,a.y-.1,-d.z-.1,-a.z+.1).multiply(m);
 if(lightDepth?.length!==lightSize*lightSize)lightDepth=new Float32Array(lightSize*lightSize);
 lightDepth.fill(2);paint(objects,lightSize,lightSize,lightMatrix,lightDepth,true,false);
}
// Single shadow-map sample per surface pixel during interaction. Keep full lighting at rest.
function orbitShadow(mat,w,h){
 const M=lightMatrix.clone().multiply(mat.clone().invert()).elements,n=lightSize;
 const shade=shadowFactor(),cr=1-.389*shade,cg=1-.34*shade,cb=1-.28*shade;
 const sx=M[0]*n/w,sy=-M[1]*n/w,sz=2*M[2]/w;
 for(let y=0,j=0;y<h;y++){
  let v=1-2*(y+.5)/h,a=(1+M[12]+M[4]*v-M[0])*n*.5+.5*sx;
  let b=(1-M[13]-M[5]*v+M[1])*n*.5+.5*sy,c=M[14]+M[6]*v-M[2]+.5*sz-3.6/n;
  for(let x=0;x<w;x++,j++){
   let z=zbuf[j];if(z>1)continue;
   const u=(a+sx*x+M[8]*z*n*.5)|0,t=(b+sy*x-M[9]*z*n*.5)|0;
   if(u>=0&&u<n&&t>=0&&t<n&&c+sz*x+M[10]*z>lightDepth[t*n+u]){
    let i=j*4;img[i]*=cr;img[i+1]*=cg;img[i+2]*=cb
   }
  }
 }
}
function softShadow(mat,w,h){
 const shade=shadowFactor();let M=lightMatrix.clone().multiply(mat.clone().invert()).elements,n=lightSize;
 let dx=2/w,dy=-2/h,bias=3.6/n;
 const inv=mat.clone().invert().elements,floor=!casters.some(o=>o.name==="yard")&&inv[9]<-1;
 for(let y=0;y<h;y++){
  let v=1+dy*(y+.5),a=1+M[12]+M[4]*v,b=1-M[13]-M[5]*v,c=M[14]+M[6]*v-bias;
  for(let x=0,j=y*w;x<w;x++,j++){
   let z=zbuf[j],ground=z>1;
   if(ground){if(!floor)continue;z=(-.002-inv[13]-inv[1]*(dx*(x+.5)-1)-inv[5]*v)/inv[9]}
   let u=dx*(x+.5)-1,sx=(a+M[0]*u+M[8]*z)*n*.5-.5,sy=(b-M[1]*u-M[9]*z)*n*.5-.5;
   if(sx<0||sx>=n-1||sy<0||sy>=n-1)continue;
   let l=(sy|0)*n+(sx|0),t=c+M[2]*u+M[10]*z,rx=sx%1,ry=sy%1;
   let f=((t>lightDepth[l])*(1-rx)+(t>lightDepth[l+1])*rx)*(1-ry)+((t>lightDepth[l+n])*(1-rx)+(t>lightDepth[l+n+1])*rx)*ry;
   f*=shade;
   let ao=0;
   if(ground)f*=.53;
   else if(y>6&&y<h-6&&x>6&&x<w-6){
    for(let k=0;k<6;k++){let d=offsets[k];
     let a=z-zbuf[j-d],b=z-zbuf[j+d];
     if(a+b>0.000008){if(a>.000008&&a<.00055)ao+=.031;if(b>.000008&&b<.00055)ao+=.031}
    }
   }
   if(f||ao){let i=j*4;img[i]*=1-.389*f-ao;img[i+1]*=1-.34*f-ao;img[i+2]*=1-.28*f-ao*.94}
  }
 }
}
const diffuse=new Float32Array(16384),metal=new Float32Array(16384),spec=new Float32Array(16384);
let offsets=[];
function lightTable(view,w,quick=false){
 offsets=[2,2*w,5*w+5,5*w-5,6*w,6];
 for(let i=0;i<16384;i+=quick?2:1){
  if(quick&&(i&128)){i+=126;continue}
  let x=(i%128-63.5)/63.5,y=((i>>7)-63.5)/63.5,z=Math.sqrt(Math.max(0,1-x*x-y*y));
  let nx=x*view[0]+y*view[1]+z*view[2],ny=x*view[4]+y*view[5]+z*view[6],nz=x*view[8]+y*view[9]+z*view[10];
  let lit=Math.max(0,keylight.x*nx+keylight.y*ny+keylight.z*nz);
  // Studio strips reflected across the visible normal, with a cooler rim above the floor.
  const horizon=2*z*ny-view[6],rx=2*x*z,ry=2*y*z;
  const strip=Math.exp(-64*(rx+.57)**2)+.74*Math.exp(-110*(rx-.81)**2)+.33*Math.exp(-130*(rx+.94)**2);
  const sky=Math.max(0,horizon),rim=Math.max(0,-nx*.47+ny*.53-nz*.7);
  const sheen=Math.exp(-80*(ry-.68)**2-3*(rx+.07)**2);
  diffuse[i]=.454+.49*lit+.115*ny+.045*z+.14*rim;
  metal[i]=.28+.32*lit+.128*ny+.06*z+.27*sky+.16*rim+.09*strip-.09*Math.exp(-34*horizon*horizon);
  spec[i]=(1-.76*ny*ny)*strip*118+sheen*106+48*Math.exp(-68*(horizon-.19)**2)+36*(1-z)**3;
  if(lighting==='studio'){
   // Reflections of the ceiling, the dark horizontal break and narrow vertical light panels.
   const side=2*z*nx-view[2],back=2*z*nz-view[10];
   const key=Math.max(0,side*keylight.x+horizon*keylight.y+back*keylight.z);
   const edge=Math.max(0,-.455*side+.57*horizon-.68*back);
   const vertical=Math.exp(-13*(horizon-.11)**2);
   const softbox=Math.exp(-75*(horizon-.49)**2)*(.68+.32*Math.abs(back));
   const panel=Math.exp(-138*(side+.49)**2)+.92*Math.exp(-99*(back-.32)**2);
   const fresnel=Math.pow(1-z,3);
   diffuse[i]=.295+.66*lit+.099*ny+.051*z+.15*rim;
   metal[i]=.158+.31*lit+.096*ny+.042*z+.218*sky+.136*rim+.056*panel-.095*vertical;
   spec[i]=234*key**52+152*edge**42+137*softbox+83*panel*vertical+103*Math.exp(-142*(rx+.54)**2)*(1-ny*ny)+48*fresnel+18*strip;
  }else if(lighting==='daylight'){
   const sun=Math.max(0,2*z*lit-(keylight.x*view[2]+keylight.y*view[6]+keylight.z*view[10]));
   diffuse[i]=.604+.48*lit+.087*ny+.035*z;
   metal[i]=.44+.303*lit+.12*ny+.09*z+.25*sky;
   spec[i]=145*sun**32+34*strip+47*Math.exp(-26*(horizon-.12)**2)+31*(1-z)**2;
  }else if(lighting==='inspection'){
   diffuse[i]=.76+.215*z+.084*lit+.056*ny;
   metal[i]=.68+.22*z+.098*lit+.077*ny;
   spec[i]=17*strip+8*sheen;
  }

 }
}
function paint(objects,w,h,mat,depth,shadow,moving){
 const M=mat.elements,view=camera.matrixWorldInverse.elements
 if(!shadow)lightTable(view,w,moving);
 const toByte=val=>Math.min(255,Math.round(255*(val<.0031308?12.92*val:1.055*Math.pow(val,1/2.4)-.055)))
 for(let obj of objects){
 if(!obj.visible||shadow&&!obj.castShadow)continue
 let g=obj.geometry,P=g.attributes.position.array,N=g.attributes.normal.array,C=g.attributes.color?.array,I=moving&&g.dragIndex?.length?g.dragIndex:g.index.array
 if(!shadow&&!g.rgb&&C){let rgb=g.rgb=new Uint8Array(C.length);let last=NaN,t
 for(let j=0;j<C.length;j++){if(C[j]!==last){last=C[j];t=toByte(last)}rgb[j]=t}}
 const UV=g.attributes.uv?.array,surface=obj.material.metalnessMap?.image.data;
 let RGB=g.rgb,sel=obj.material.emissive?.getHex()||0,highlight=sel===0xff6600,offset=obj.position,marker=obj.userData.marker,dx=offset.x,dy=offset.y,dz=offset.z,L=marker?obj.scale.x:1
 let x0=M[12]+dx*M[0]+dy*M[4]+dz*M[8],y0=M[13]+dx*M[1]+dy*M[5]+dz*M[9],z0=M[14]+dx*M[2]+dy*M[6]+dz*M[10]
 for(let k=0;k<I.length;k+=3){
 let a=I[k]*3,b=I[k+1]*3,c=I[k+2]*3
 let ax=P[a]*L,ay=P[a+1]*L,az=P[a+2]*L,bx=P[b]*L,by=P[b+1]*L,bz=P[b+2]*L,cx=P[c]*L,cy=P[c+1]*L,cz=P[c+2]*L
 let X=(1+x0+M[0]*ax+M[4]*ay+M[8]*az)*w*.5,Y=(1-y0-M[1]*ax-M[5]*ay-M[9]*az)*h*.5,
 U=(1+x0+M[0]*bx+M[4]*by+M[8]*bz)*w*.5-X,V=(1-y0-M[1]*bx-M[5]*by-M[9]*bz)*h*.5-Y,
 R=(1+x0+M[0]*cx+M[4]*cy+M[8]*cz)*w*.5-X,S=(1-y0-M[1]*cx-M[5]*cy-M[9]*cz)*h*.5-Y
 let D=U*S-V*R;if(D>=-(moving?.5:.00001))continue
 let l=Math.max(0,Math.ceil(X+Math.min(0,U,R)-.5)),r=Math.min(w-1,Math.floor(X+Math.max(0,U,R)-.5)),
 top=Math.max(0,Math.ceil(Y+Math.min(0,V,S)-.5)),bottom=Math.min(h-1,Math.floor(Y+Math.max(0,V,S)-.5))
 if(r<l||top>bottom)continue
 let Z=z0+M[2]*ax+M[6]*ay+M[10]*az,dz1=z0+M[2]*bx+M[6]*by+M[10]*bz-Z,dz2=z0+M[2]*cx+M[6]*cy+M[10]*cz-Z
 let red=RGB?.[a]||0,green=RGB?.[a+1]||0,blue=RGB?.[a+2]||0;
 let fi=surface&&UV?(UV[2*I[k]]*256|0)*4:0,metallic=surface?surface[fi+2]/255:0,gloss=surface?1-surface[fi+1]/255:.06;
 let strength=(.31+metallic*.96)*gloss;
 if(lighting==='studio'){
  // Preserve the service colour on small lines and uncover the edges of painted dark steel.
  if(obj.name==='yard')metallic=0;
  else strength*=.64+.53*metallic;
 }
 let px=0,py=0,ux=0,uy=0,vx=0,vy=0;
 if(!shadow){
  px=N[a]*view[0]+N[a+1]*view[4]+N[a+2]*view[8];
  py=N[a]*view[1]+N[a+1]*view[5]+N[a+2]*view[9];
  ux=N[b]*view[0]+N[b+1]*view[4]+N[b+2]*view[8]-px;
  uy=N[b]*view[1]+N[b+1]*view[5]+N[b+2]*view[9]-py;
  vx=N[c]*view[0]+N[c+1]*view[4]+N[c+2]*view[8]-px;
  vy=N[c]*view[1]+N[c+1]*view[5]+N[c+2]*view[9]-py;
 }
 let ds=S/D,dr=-R/D,du=U/D,dv=-V/D
 for(let y=top;y<=bottom;y++){
 let t=(l+.5-X)*ds+(y+.5-Y)*dr,u=(l+.5-X)*dv+(y+.5-Y)*du
 // Clip long diagonal faces to their covered span before the per-pixel loop.
 let start=l,end=r;
 if(moving && r-l>7){
  let lo=0,hi=r-l;
  if(ds>0)lo=Math.max(lo,(-t-1e-7)/ds);else if(ds<0)hi=Math.min(hi,(-t-1e-7)/ds);
  if(dv>0)lo=Math.max(lo,(-u-1e-7)/dv);else if(dv<0)hi=Math.min(hi,(-u-1e-7)/dv);
  if(ds+dv>0)hi=Math.min(hi,(1.0000001-t-u)/(ds+dv));else if(ds+dv<0)lo=Math.max(lo,(1.0000001-t-u)/(ds+dv));
  const off=Math.ceil(lo);if(off>hi)continue;
  start+=off;end=l+Math.floor(hi);t+=ds*off;u+=dv*off
 }
 for(let x=start,j=y*w+start;x<=end;x++,j++,t+=ds,u+=dv){
 if(t>=-1e-7&&u>=-1e-7&&t+u<=1.0000001){let z=Z+t*dz1+u*dz2;if(z<depth[j]){
 depth[j]=z;if(shadow)continue;
 let i=((64+63.49*(px+t*ux+u*vx))|0)+128*((64+63.49*(py+t*uy+u*vy))|0);
 if(moving)i&=0x3f7e;
 let f=diffuse[i]+metallic*(metal[i]-diffuse[i]),shine=spec[i]*strength;
 buf[j]=marker?0xff52edff:highlight?0xff1970f5:0xff000000|(Math.min(255,blue*f+shine+5)<<16)|(Math.min(255,green*f+shine+2)<<8)|Math.min(255,red*f+shine)
 }}
 }
 }
 }
 }
 }

// Compose the stack row with its feed header and the rest of the plant still in view.
function stackView(width,height,target){
 const centre=width<height?vec(-8,2.1,1.7):vec(-5.45,2.22,1);
 camera.position.copy(centre).addScaledVector(vec(.435,.47,1).normalize(),1400);
 target.copy(centre);camera.lookAt(target);
 camera.zoom=scl*Math.min(width/(width<height?10.6:24.7),height/11.1);
 frame(width,height)
}
