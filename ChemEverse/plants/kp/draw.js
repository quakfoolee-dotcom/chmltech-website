// Orthographic solid renderer for the same V14 indexed geometry, including depth-tested flow markers.
const {T,units,lines,ties,root,layers,paths,A,E,base,compute}=globalThis.geom;
const vec=(...a)=>new T.Vector3(...a),camera=new T.OrthographicCamera(-1,1,1,-1,.1,5000),keylight=vec(-.45,.8,.45).normalize()
let scl=1;
function fitView(objects,width,height,dir,target){
 const b=new T.Box3(),mil=objects.filter(o=>o?.geometry?.boundingBox);
 for(let o of mil)b.union(o.geometry.boundingBox)
 const c=b.getCenter(vec());camera.position.copy(c).addScaledVector(dir.normalize(),1400);camera.lookAt(c);camera.updateMatrixWorld()
 b.makeEmpty();for(let o of mil)b.union(o.geometry.boundingBox.clone().applyMatrix4(camera.matrixWorldInverse))
 const s=b.getSize(vec()),center=b.getCenter(vec()).applyMatrix4(camera.matrixWorld)
 camera.position.add(center.clone().sub(c));target.copy(center)
 scl=Math.max(s.x/width,s.y/height)*1.13;camera.zoom=1;frame(width,height)
}
function frame(w,h){camera.left=-w*scl/2;camera.right=-camera.left;camera.top=h*scl/2;camera.bottom=-camera.top;camera.updateProjectionMatrix();camera.updateMatrixWorld()}
let zbuf,img,buf,w0,h0;
function software(objects,w,h,moving=false){
 let n=w*h;
 if(w0!==w||h0!==h){w0=w;h0=h;zbuf=new Float32Array(n);img=new Uint8ClampedArray(n*4);buf=new Uint32Array(img.buffer)}
 zbuf.fill(2)
 for(let j=0;j<h;j++){let b=239+Math.floor(10*j/h);buf.fill(0xff000000|((b+5)<<16)|((b+2)<<8)|(b-5),j*w,j*w+w)}
 const mat=new T.Matrix4().multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse),view=camera.matrixWorldInverse.elements
 const toByte=val=>Math.min(255,Math.round(255*(val<.0031308?12.92*val:1.055*Math.pow(val,1/2.4)-.055)))
 const M=mat.elements
 for(let obj of objects){
 if(!obj.visible)continue
 let g=obj.geometry,P=g.attributes.position.array,N=g.attributes.normal.array,C=g.attributes.color?.array,I=g.index.array
 if(!g.rgb&&C){let rgb=g.rgb=new Uint8Array(C.length);let last=NaN,t
 for(let j=0;j<C.length;j++){if(C[j]!==last){last=C[j];t=toByte(last)}rgb[j]=t}}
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
 let nx=(N[a]+N[b]+N[c])/3,ny=(N[a+1]+N[b+1]+N[c+1])/3,nz=(N[a+2]+N[b+2]+N[c+2])/3
 let vx=nx*view[0]+ny*view[4]+nz*view[8],f=.67+.4*Math.max(0,-nx*.45+ny*.8+nz*.45)+.06*ny
 let red=RGB?.[a]||0,green=RGB?.[a+1]||0,blue=RGB?.[a+2]||0
 let shine=red>130&&Math.abs(red-blue)<36?42*Math.max(0,1-Math.abs(vx+.38)*3)**2+12*Math.max(0,vx):0
 let col=marker?0xff52edff:highlight?0xff1970f5:0xff000000|(Math.min(255,blue*f+shine+6+(sel?8:0))<<16)|(Math.min(255,green*f+shine+2+(sel?24:0))<<8)|Math.min(255,red*f+shine)
 let ds=S/D,dr=-R/D,du=U/D,dv=-V/D
 for(let y=top;y<=bottom;y++){
 let t=(l+.5-X)*ds+(y+.5-Y)*dr,u=(l+.5-X)*dv+(y+.5-Y)*du
 for(let x=l,j=y*w+l;x<=r;x++,j++,t+=ds,u+=dv){
 if(t>=-1e-7&&u>=-1e-7&&t+u<=1.0000001){let z=Z+t*dz1+u*dz2;if(z<zbuf[j]){zbuf[j]=z;buf[j]=col}}
 }
 }
 }
 }
 // Short contact shadows sampled from the same depth field
 if(!moving)for(let j=3*w+3;j<n;j++){
 let z=zbuf[j];if(z===2)continue
 let delta=z-zbuf[j-w-1],far=z-zbuf[j-3*w-3]
 if(delta>.00017&&delta<.04||far>.00045&&far<.018){let i=j*4;img[i]*=.85;img[i+1]*=.87;img[i+2]*=.9}
 }
 return img
}
if(typeof module!=='undefined')module.exports={fitView,camera,software,vec}
