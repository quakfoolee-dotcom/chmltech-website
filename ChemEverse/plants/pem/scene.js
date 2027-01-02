'use strict';
function buildPlant(){
 const T=window.THREE,vec=(...p)=>new T.Vector3(...p),units={},links=[],items=[],base=[],steel=0xbdc9d0,dark=0x263848,mid=0x526979,blue=0x1961a3,green=0x008c72,yellow=0xfebe42,white=0xfdfefa;
 const colors={Water:0x178bc4,Hydrogen:0x007e65,Oxygen:0xd36928,Cooling:0x7162aa,Power:0x485e73,Reject:0x967459};
 const shapes=new Map();let pos,normal,index,coarse,clr,o;
 function start(x=0,z=0){o=[x,z];uv=[];pos=[];normal=[];index=[];coarse=[];clr=[]}
 function piece(name,p,scale,color,rot){
  if(!shapes.has(name))shapes.set(name,name==='b'?new T.BoxGeometry():new T.CylinderGeometry(1,1,1,+name));
  let finish=finishes.get(color)?.[2]??.5/256,g=shapes.get(name),c=new T.Color(color),q=rot||new T.Quaternion(),a=pos.length/3,v=vec();
  for(let i=0;i<g.attributes.position.count;i++){
   v.fromBufferAttribute(g.attributes.position,i).multiply(scale).applyQuaternion(q);
   pos.push(v.x+p.x+o[0],v.y+p.y,v.z+p.z+o[1]);v.fromBufferAttribute(g.attributes.normal,i).divide(scale).normalize().applyQuaternion(q);normal.push(v.x,v.y,v.z);clr.push(c.r,c.g,c.b);uv.push(finish,.5)
  }
  for(const i of g.index.array)index.push(i+a);
  // Reuse the exact positions, finishes and normals. Only the index buffers differ in motion.
  if(name==='b'){
   const {x,y,z}=scale;
   if(Math.max(x,y,z)>.32 && (Math.min(x,y,z)>.024||Math.max(x*y,y*z,x*z)>.23))
    for(let i of g.index.array)coarse.push(a+i)
  }else if(name[0]==='e'){
   // Six 6x6 bevel grids. Join their outside corners while orbiting.
   for(let f=a;f<a+216;f+=36)coarse.push(f,f+30,f+5, f+30,f+35,f+5)
  }else if(name[0]==='s'){
   if(Math.max(scale.x,scale.y,scale.z)<.12)return;
   let nx=+name.slice(1),ny=g.parameters.heightSegments;
   const cols=Math.min(12,nx),rows=Math.min(6,ny);
   for(let j=0;j<rows;j++){
    const v=a+Math.round(j*ny/rows)*(nx+1),u=a+Math.round((j+1)*ny/rows)*(nx+1);
    for(let k=0;k<cols;k++){
     const i=Math.round(k*nx/cols),b=Math.round((k+1)*nx/cols);
     if(j)coarse.push(v+b,v+i,u+b);
     if(j+1<rows)coarse.push(v+i,u+i,u+b)
    }
   }
  }else if(name[0]!=='r'){
   const n=+name,r=scale.x;
   if(r<.033||r<.105&&scale.y<.205||r<.77&&scale.y<.096)return;
   const steps=Math.min(n,r>.72?16:r>.21?10:6),bottom=a+n+1,cap=a+3*n+2,base=cap+2*n+1;
   for(let j=0;j<steps;j++){
    const i=Math.round(n*j/steps),k=Math.round(n*(j+1)/steps);
    coarse.push(a+i,bottom+i,a+k,bottom+i,bottom+k,a+k,cap+i,cap+k,cap-n,base+k,base+i,base-n)
   }
  }
 }
 function box(x,y,z,w,h,d,c){if(!Number.isFinite(c)||!(Math.min(w,h,d)>0)||Math.max(w,h,d)>70)throw Error("Invalid block dimensions");piece('b',vec(x,y,z),vec(w,h,d),c)}
 function tube(a,b,r,c,n=12){let s=vec(...a),d=vec(...b).sub(s),l=d.length();if(l<.0001)return;piece(''+n,s.addScaledVector(d,.5),vec(r,l,r),c,new T.Quaternion().setFromUnitVectors(vec(0,1,0),d.normalize()))}
 const cyl=(x,y,z,r,h,c,n=24)=>tube([x,y-h/2,z],[x,y+h/2,z],r,c,n);
 function end(id){
  const g=new T.BufferGeometry();for(let [key,arr] of [['position',pos],['normal',normal],['color',clr]])g.setAttribute(key,new T.Float32BufferAttribute(arr,3));g.setAttribute("uv",new T.Float32BufferAttribute(uv,2));g.setIndex(index);g.dragIndex=new Uint32Array(coarse);g.computeBoundingBox();
  let m=new T.Mesh(g,new T.MeshStandardMaterial({vertexColors:true,...(id==="yard"?{roughness:.81,metalness:.02}:{roughness:1,metalness:1,metalnessMap:surface,roughnessMap:surface})}));m.castShadow=id!=='yard';m.receiveShadow=true;m.name=id;items.push(m);return m
 }
 function unit(id,name,area,x,z,desc,metric,make){start(x,z);make();units[id]={id,name,area,x,z,desc,metric,obj:end(id)}}

 const pi=Math.PI,tau=pi*2,ink=0x162c3d,chrome=0xe1e6eb,alloy=0x91a4b0,red=0xc54727,amber=0xffac19,brass=0xdb9e4e,rubber=0x19232a,sky=0x3bc7d2;
 const X=vec(1,0,0),Y=vec(0,1,0),Z=vec(0,0,1),rot=(axis,a)=>new T.Quaternion().setFromAxisAngle(axis,a);
 function beam(x,y,z,w,h,d,c,q){piece('b',vec(x,y,z),vec(w,h,d),c,q)}
 const rod=(x,y,z,r,h,c,axis=Y,n=14)=>piece(''+n,vec(x,y,z),vec(r,h,r),c,axis===Y?null:new T.Quaternion().setFromUnitVectors(Y,axis));
 function ball(x,y,z,a,b,d,c,n=24){
  const name='s'+n;if(!shapes.has(name))shapes.set(name,new T.SphereGeometry(1,n,Math.max(6,n/2)));
  piece(name,vec(x,y,z),vec(a,b,d),c)
 }
 function hoop(x,y,z,r,d,c,ax=Z,n=24){
  const k='r'+[r,d,n];if(!shapes.has(k))shapes.set(k,new T.TorusGeometry(r,d,6,n));
  piece(k,vec(x,y,z),vec(1,1,1),c,ax===Z?null:new T.Quaternion().setFromUnitVectors(Z,ax))
 }
 // Surface response is stored per vertex so each skid can still be drawn in one call.
 const copper=0xcd7443,graphite=0x23313b,blueGreen=0x087b78,casework=0xe9eef1,paint=0x465b6b;
 const finishes=new Map([
  [steel,[.79,.255]],[chrome,[.87,.185]],[alloy,[.70,.34]],[dark,[.57,.32]],[paint,[.55,.34]],
  [mid,[.54,.34]],[rubber,[.08,.64]],[graphite,[.10,.66]],[casework,[.22,.31]],[white,[.1,.44]],
  [blue,[.4,.32]],[blueGreen,[.37,.29]],[green,[.33,.26]],[red,[.32,.32]],[amber,[.32,.28]],
  [copper,[.75,.28]],[brass,[.66,.27]],[ink,[.42,.32]],[0x103040,[.1,.18]],[0x81929e,[.4,.35]],
  [0x53d5f4,[.3,.24]],[0x007e65,[.38,.27]],[0xf4fffe,[.06,.54]]
 ]);
 const surfaceData=new Uint8Array(256*4);let finishId=1,uv;
 for(const [c,f] of finishes){
  let i=finishId++;surfaceData.set([255,Math.round(f[1]*255),Math.round(f[0]*255),255],4*i);
  f.push((i+.5)/256)
 }
 surfaceData.set([255,86,84,255]);
 const surface=new T.DataTexture(surfaceData,256,1);surface.needsUpdate=true;
 function bevel(x,y,z,w,h,d,r,c){
  const name='edge'+[w,h,d,r];r=Math.min(w*.495,h*.495,d*.495,r);
  if(!shapes.has(name)){
   // Move a segmented box onto the round edge of an inset cuboid.
   const g=new T.BoxGeometry(w,h,d,5,5,5),P=g.attributes.position,N=g.attributes.normal;
   const dims=[w,h,d];
   for(let i=0;i<P.count;i++){
    const p=vec().fromBufferAttribute(P,i),core=vec(),n=vec();
    for(let k=0;k<3;k++){
     const v=p.getComponent(k),side=Math.sign(v);
     core.setComponent(k,side*(dims[k]/2-r));
     n.setComponent(k,side*Math.round((Math.abs(v)/dims[k]-.1)*5))
    }
    n.normalize();core.addScaledVector(n,r);
    P.setXYZ(i,...core.toArray());N.setXYZ(i,...n.toArray())
   }
   shapes.set(name,g)
  }
  piece(name,vec(x,y,z),vec(1,1,1),c)
 }
 function stud(x,y,z,r,axis=Z,side=1){
  let v=vec(x,y,z);
  for(let [h,len,diam,col,n] of [[.12,.24,1.22,steel,12],[.59,.72,1,alloy,6],[1.02,.44,.52,chrome,10]]){
   rod(...v.clone().addScaledVector(axis,h*r*side).toArray(),r*diam,len*r,col,axis,n)
  }
 }
 function face(x,y,z,w,h){
  bevel(x,y,z,w,h,.064,.022,ink);
  box(x,y,z+.034,w*.866,h*.75,.013,0x103040);
  for(let j=0;j<3;j++){
   let l=[.47,.66,.31][j]*w;
   box(x-.36*w+l/2,y+h*(.2-.19*j),z+.043,l,.062*h,.008,j===1?0x00dcaa:0x53d5f4)
  }
  for(let j of [-1,0,1])cyl(x+.36*w,y+h*.19*j,z+.039,.012,.012,chrome,6)
 }
 function panel(x,y,z,w=.85,h=1.04){
  bevel(x,y,z,w,h,.246,.048,casework);
  box(x,y,z+.127,w*.945,h*.95,.015,mid);
  box(x,y,z+.14,w*.924,h*.933,.016,casework);
  face(x,y+h*.134,z+.177,w*.73,h*.397);
  for(let j of [-1,0,1]){
   rod(x+j*w*.234,y-h*.214,z+.169,w*.072,.058,dark,Z);
   rod(x+j*w*.234,y-h*.214,z+.202,w*.052,.043,[green,amber,red][j+1],Z)
  }
  for(let k of [-1,1])for(let j of [-1,1])rod(x+k*w*.417,y+j*h*.413,z+.148,.018,.011,alloy,Z,6)
 }
 function dataPlate(x,y,z,w){
  box(x,y,z,w,.48*w,.026,ink);
  box(x,y,z+.015,w*.917,.411*w,.008,steel);
  for(let k=0;k<5;k++)box(x-w*.337+[.21,.26,.31][k%3]*w,y+(.13-.066*k)*w,z+.021,[.42,.52,.62][k%3]*w,w*.022,.005,dark);
  for(let j=0;j<5;j++)box(x+w*(.241+j*.027),y-.05*w,z+.021,.013*w,w*.22,.005,ink)
 }
 function fan(x,y,z,r){
  rod(x,y,z,r,.107,ink,Z,36);rod(x,y,z+.053,.932*r,.025,0x08101a,Z,32);
  for(let a=0;a<7;a++){
   let t=a*tau/7;beam(x+.48*r*Math.cos(t),y+.48*r*Math.sin(t),z+.073,.75*r,.205*r,.018,paint,rot(Z,t-.27))
  }
  for(let i=1;i<=6;i++)hoop(x,y,z+.107,r*(.11+.138*i),.011,alloy,Z,28);
  for(let i=0;i<4;i++)beam(x,y,z+.124,r*1.92,.026,.022,mid,rot(Z,pi/4*i));
  rod(x,y,z+.106,.195*r,.119,paint,Z,16);stud(x,y,z+.161,r*.072)
 }

 function flange(p,axis,r=.2,n=6){
  const u=(Math.abs(axis.y)>.92?X:Y).clone().cross(axis).normalize(),v=axis.clone().cross(u),point=(along,j=-1)=>p.clone().addScaledVector(axis,along).addScaledVector(u,j<0?0:.78*r*Math.cos(tau*j/n)).addScaledVector(v,j<0?0:.78*r*Math.sin(tau*j/n)).toArray();
  rod(...p.toArray(),r*.97,.125*r,ink,axis,18);
  for(let s of [-1,1]){
   rod(...point(s*.18*r),r,.25*r,steel,axis,20);
   rod(...point(s*.365*r),r*.62,.16*r,alloy,axis,16);
   for(let j=0;j<n;j++)rod(...point(s*.38*r,j),.1*r,.155*r,s===1?chrome:mid,axis,6)
  }
 }
 // Sweep a single circular section through all straight and tangent arc stations.
 // Adjacent spans share their endpoint vertices, including on compound bends.
 const bends=[];
 function bend(points,r,c,radius=.28,n=16){
  const pts=[],stations=[],tangents=[];
  for(const p of points){
   const v=vec(...p),last=pts.at(-1);
   if(last&&v.distanceTo(last)<1e-6)continue;
   if(pts.length>1&&last.clone().sub(pts.at(-2)).normalize().dot(v.clone().sub(last).normalize())>.9999999)pts.pop();
   pts.push(v)
  }
  const add=(p,u)=>{if(!stations.length||p.distanceTo(stations.at(-1))>1e-7){stations.push(p);tangents.push(u)}};
  const dirs=pts.slice(1).map((p,i)=>p.clone().sub(pts[i]).normalize());
  add(pts[0],dirs[0]);
  for(let i=1;i<pts.length-1;i++){
   let p=pts[i],a=dirs[i-1],b=dirs[i],axis=a.clone().cross(b).normalize(),angle=a.angleTo(b),t=Math.tan(angle/2);
   let take=Math.min(radius*t,p.distanceTo(pts[i-1])*(i===1?.92:.47),p.distanceTo(pts[i+1])*(i===pts.length-2?.92:.47));
   const R=take/t;
   if(!(R>r*1.12))throw Error('Insufficient tangent at '+p.toArray()+' R='+R+' r='+r);
   const entry=p.clone().addScaledVector(a,-take),normal=axis.clone().cross(a),center=entry.clone().addScaledVector(normal,R);
   const steps=Math.ceil(angle*24/Math.PI);
   bends.push({R,r,angle,entry:entry.toArray(),exit:p.clone().addScaledVector(b,take).toArray()});
   for(let k=0;k<=steps;k++){
    let q=angle*k/steps;
    add(center.clone().addScaledVector(normal.clone().applyAxisAngle(axis,q),-R),a.clone().applyAxisAngle(axis,q))
   }
  }
  add(pts.at(-1),dirs.at(-1));
  let color=new T.Color(c),base=pos.length/3,t=tangents[0],u=t.clone().cross(Math.abs(t.y)<.94?Y:X).normalize();
  const face=(a,b,c)=>{index.push(a,b,c)};
  for(let i=0;i<stations.length;i++){
   let d=tangents[i],p=stations[i];
   if(i)u.applyQuaternion(new T.Quaternion().setFromUnitVectors(tangents[i-1],d));
   let v=d.clone().cross(u);
   for(let j=0;j<n;j++){
    let q=tau*j/n,h=u.clone().multiplyScalar(Math.cos(q)).addScaledVector(v,Math.sin(q));
    pos.push(o[0]+p.x+h.x*r,p.y+h.y*r,o[1]+p.z+h.z*r);normal.push(h.x,h.y,h.z);clr.push(color.r,color.g,color.b);uv.push(finishes.get(c)?.[2]??.5/256,.5);
    if(i){let a=base+(i-1)*n+j,b=base+(i-1)*n+(j+1)%n;face(a,b,a+n);face(b,b+n,a+n)}
   }
  }
  for(let j=1;j<n-1;j++){
   let last=base+(stations.length-1)*n;face(base,base+j+1,base+j);face(last,last+j,last+j+1)
  }
  // Keep every straight section and both tangent points of every elbow.
  let last=0,m=Math.min(8,n);
  for(let i=1;i<stations.length;i++){
   if(i+1<stations.length&&i-last<4&&tangents[i].dot(tangents[i+1])<.99999&&tangents[i].dot(tangents[i-1])<.99999)continue;
   const x=base+last*n,y=base+i*n;
   for(let k=0;k<m;k++){
    const a=Math.round(k*n/m),b=Math.round((k+1)*n/m)%n;
    coarse.push(x+a,x+b,y+a,x+b,y+b,y+a);
    if(k>0&&k<m-1){
     if(!last)coarse.push(x,x+b,x+a);
     if(i===stations.length-1)coarse.push(y,y+a,y+b)
    }
   }
   last=i
  }
  return stations.map(p=>p.toArray())
 }
 function socket(p,axis,r,paint=alloy){
  rod(...p,r*1.21,r*1.7,paint,axis,20);
  for(let s of [-1,1])rod(...vec(...p).addScaledVector(axis,s*r*.76).toArray(),r*1.26,r*.19,chrome,axis,20)
 }
 function neck(p,axis,length,r){
  const at=l=>vec(...p).addScaledVector(axis,l);
  tube(at(-.045).toArray(),at(length).toArray(),r,alloy,20);
  rod(...at(.014).toArray(),r*1.53,.064,steel,axis,20);
  flange(at(length-.036),axis,r*1.85,6)
 }

 function gauge(x,y,z,r=.155){
  rod(x,y-r*1.45,z,r*.14,r*1.24,brass);rod(x,y,z,r,.102,ink,Z,24);rod(x,y,z+.054,r*.91,.015,0xfffefa,Z,24);
  hoop(x,y,z+.064,r*.94,.012,chrome,Z);
  for(let j=0;j<=10;j++){let a=(j-5)*.43;beam(x+Math.sin(a)*r*.72,y+Math.cos(a)*r*.72,z+.063,.011,r*(j%2?.12:.225),.006,j>8?red:mid,rot(Z,-a))}
  beam(x+.115*r,y+.203*r,z+.068,.016,.86*r,.015,red,rot(Z,-.52));rod(x,y,z+.074,.025,.018,ink,Z,10)
 }
 function valve(x,y,z,axis=X,c=red){
  rod(x,y,z,.154,.4,alloy,axis,14);ball(x,y,z,.192,.188,.192,steel,14);
  for(let s of [-1,1])flange(vec(x,y,z).addScaledVector(axis,.27*s),axis,.19,4);
  if(axis===Y){
   rod(x-.201,y,z,.067,.176,brass,X);rod(x-.316,y,z,.035,.157,chrome,X);
   hoop(x-.399,y,z,.185,.022,red,X);rod(x-.399,y,z,.053,.08,alloy,X,6);
   for(let a of [0,pi/3,2*pi/3])beam(x-.399,y,z,.025,.348,.024,red,rot(X,a));return
  }
  cyl(x,y+.18,z,.086,.12,brass,10);cyl(x,y+.3,z,.035,.17,mid,8);
  hoop(x,y+.39,z,.228,.026,c,Y);cyl(x,y+.39,z,.053,.07,chrome,6);
  for(let a of [0,pi/3,2*pi/3])beam(x,y+.39,z,.442,.028,.025,c,rot(Y,a))
 }
 // Raised engraved-style lettering kept in the mesh so the software view can zoom into it.
 const glyph={
  '0':'205071775828070120', '1':'124048 1868','2':'01105071730878','3':'015071735474775808','4':'6068 600565','5':'70000424537477581807','6':'6020020718587775541405','7':'007028','8':'206071735414031120 145475775818070514','9':'7354140301205071775818','-':'1464',
  A:'08304078 1565',B:'08005071735404 5475775808',C:'7150200107185867',D:'0800406172774808',E:'70000878 0454',F:'700008 0454',H:'0008 7078 0474',I:'1060 3038 1868',K:'0008 700478',L:'000878',O:'206071775828070120',P:'08005071735404',R:'08005071735404 4478',T:'0070 3038',V:'003870',X:'0078 7008'
 };
 function badge(t,x,y,z,w,h,back=ink){
  bevel(x,y,z,w,h,.052,.017,back);
  box(x-w*.5+.036,y,z+.03,.026,h*.78,.012,amber);
  const step=Math.min((w-.15)/t.length,h*.73),sx=step*.088,sy=step*.105,th=step*.112;
  for(let j=0;j<t.length;j++)for(const line of glyph[t[j]].split(' ')){
   for(let i=2;i<line.length;i+=2){
    const a=+line[i-2],b=+line[i-1],dx=(+line[i]-a)*sx,dy=(b-line[i+1])*sy;
    if(dx||dy)beam(x+.015+(j-(t.length-1)/2)*step+(a-3.5)*sx+.5*dx,y+(4-b)*sy+.5*dy,z+.03,Math.hypot(dx,dy)+.55*th,th,.009,0xf4fffe,rot(Z,Math.atan2(dy,dx)))
   }
  }
  for(let k of [-1,1])rod(x+w*.5-.035,y+k*.31*h,z+.031,.012,.015,steel,Z,8)
 }
 function skid(w,d){
  bevel(0,.055,0,w,.11,d,.025,0xa9b4bd);
  box(0,.183,0,w-.16,.101,d-.15,paint);
  box(0,.24,0,w-.24,.019,d-.23,0x81929e);
  for(let x=-w/2+.264;x<w/2-.2;x+=.204)box(x,.253,0,.011,.009,d-.418,paint);
  for(let s of [-1,1])for(let b of [-1,1]){
   let x=s*(w/2-.267),z=b*(d/2-.287);
   box(x,.136,z,.465,.055,.436,alloy);cyl(x,.181,z,.161,.084,rubber);
   for(let i of [-1,1])stud(x+.165*i,.159,z,.033,Y)
  }
  for(let s of [-1,1]){
   box(w*.5*s-s*.16,.292,0,.155,.142,d-.15,dark);
   box(0,.292,(d*.5-.15)*s,w-.34,.142,.156,dark);
   for(let b of [-1,1]){
    const x=(w/2-.2)*b,z=(d/2-.19)*s;
    box(x,.37,z,.29,.035,.27,mid);stud(x,.386,z,.061,Y);
    box((w/2-.4)*b,.285,s*(d/2-.065),.36,.084,.02,amber);
    box(w*.21*b,.288,s*(d/2-.072),Math.min(w*.125,.58),.101,.028,rubber)
   }
  }
 }
 function rack(w,d,h){
  for(let s of [-1,1]){
   for(let a of [-1,1]){let x=s*w/2,z=a*d/2;
    box(x,h/2+.29,z,.13,h,.134,dark);box(x,.418,z,.24,.13,.247,mid);
    box(x,h+.31,z,.22,.09,.22,alloy);box(x,.76,z,.135,.14,.14,amber);
    let t=Math.min(w*.155,.48);beam(x-s*t/2,h+.205-t/2,z,.088,t*1.415,.079,mid,rot(Z,-s*pi/4))
   }
   box(0,h+.21,d*s/2,w+.15,.176,.16,dark);box(w*s/2,h+.21,0,.155,.176,d,dark);
   box(0,h+.308,d*s/2,w+.145,.036,.181,alloy);
   box(w*s*.5,h+.308,0,.17,.035,d,alloy);
  }
 }
 function tank(x,z,r,h,c=steel){
  let top=.26+h;
  const shell=r<.6?blue:steel;
  const lo=r>1.8?.26:.26+.36*r;
  cyl(x,(lo+top)*.5,z,r,top-lo,shell,56);ball(x,top,z,r,r*.33,r,shell,48);
  if(r<=1.8)ball(x,lo,z,r,r*.34,r,shell,40);
  for(let y of [top,lo+.02])hoop(x,y,z,r,.017,chrome,Y,48);
  cyl(x,top-r*.29,z,r+.012,r*.182,r<.6?dark:r>1.8?blue:blueGreen,52);
  for(let y of [top-r*.408,top-r*.173])cyl(x,y,z,r+.017,.028,chrome,52);
  if(r<.6){rod(x,1.19,z+r,.135,.029,mid,Z);dataPlate(x,1.19,z+r+.02,.195)}
  else{
   dataPlate(x+.15*r,.26+h*.628,z+r,.48*r);
   for(let j=0;j<12;j++){let a=j*tau/12;stud(x+Math.cos(a)*(r+.083),.346,z+Math.sin(a)*(r+.083),.04,Y)}
  }
  for(let j=1;j<3;j++)cyl(x,.34+(h-.13)*j/3,z,r+.016,.025,alloy,52);
  cyl(x,.299,z,r+.131,.106,paint,40);cyl(x,.419,z,r*.826,.24,dark,40);cyl(x,top+.32*r,z,.24*r,.21,alloy);
  flange(vec(x,top+.34*r+.1,z),Y,r*.285,8);
  if(r<.6)return;
  const sx=x-.52*r,front=z+1.009*r;
  if(r>1){
  for(let s of [-1,1]){
   box(sx+.245*s,.43+h/2,front,.047,h+.19,.062,alloy);
   const rail=sx+.245*s,wall=z+Math.sqrt(r*r-(rail-x)**2)-.032;
   for(let t=.58;t<h;t+=1.43)box(rail,t,(front+wall)/2,.055,.065,front-wall+.01,mid)
  }
  for(let j=.52;j<top;j+=.32)rod(sx,j,front,.024,.51,chrome,X,8);
  // Bridge every safety hoop to both stiles and terminate the bars at the top hoop.
  const rings=Math.ceil((top-2.45)/.82);
  for(let n=0;n<=rings;n++){
   let y=2.45+n*(top-2.45)/rings;
   for(let k of [-1,1])box(sx+.311*k,y,front,.157,.036,.034,mid);
   for(let j=0;j<8;j++){
   let a=pi*j/8,b=pi*(j+1)/8;
   tube([sx+.38*Math.cos(a),y,front+.38*Math.sin(a)],[sx+.38*Math.cos(b),y,front+.38*Math.sin(b)],.019,alloy,6)
   if(j>0&&j%2===0&&n===0)box(sx+.38*Math.cos(a),.5*(top+2.45),front+.38*Math.sin(a),.02,top-2.45,.02,mid)
  }}
  }
  badge(r>1.9?'TK-102':r>1?'V-301':'DR-302',x+.07*r,.26+h*.72,z+r+.022,Math.min(1.27,.85*r),.32);
  let gx=x+.66*r,gz=z+.815*r;
  box(gx,h*.48,gz,.146,h*.65,.107,mid);box(gx,h*.48,gz+.06,.085,h*.62,.022,white);
  for(let j=0;j<16;j++)box(gx,h*(.19+j*.038),gz+.075,.074,.07,.023,j<10?red:alloy);
  for(let y of [h*.17,h*.79])rod(gx,y,gz-.06,.087,.36,steel,Z);
  let az=z+r+.105;rod(x,.26+h*.34,az,.247*r,.275,alloy,Z,32);
  flange(vec(x,.26+h*.34,az+.155),Z,.31*r,10);
  rod(x,.26+h*.34,az+.16+.111*r,.229*r,.045,chrome,Z,28);
  rod(x-.04*r,.26+h*.34,az+.207+.111*r,.136*r,.048,mid,Y,8);
  gauge(x+.32*r,top+.53,z+.65*r,.174);
  rod(x+.32*r,top+.135,z+.65*r,.052,.42,alloy)
 }
 function motor(x,y,z,len,r,c=blue){
  const L=.5*len;
  rod(x,y,z,r*.912,len,c,X,36);
  for(let j=0;j<28;j++){
   let a=tau*j/28;
   beam(x,y+Math.sin(a)*r*.951,z+Math.cos(a)*r*.951,len*.749,.039*r,.115*r,c,rot(X,-a))
  }
  for(let k of [-1,1]){
   rod(x+k*.82*L,y,z,r*1.025,.09*len,paint,X,36);
   rod(x+k*.92*L,y,z,r*.975,.102*len,c,X,32);
   rod(x+k*.948*L,y,z,r*.987,.021*len,alloy,X,32);
   for(let j=0;j<8;j++){
    let a=(j+.5)*tau/8;
    stud(x+k*.968*L,y+Math.sin(a)*r*.88,z+Math.cos(a)*r*.88,.053*r,X,k)
   }
   bevel(x+k*len*.316,(y+.29)/2,z,len*.117,y-.29,r*1.405,.036,paint);
   box(x+k*len*.316,.312,z,len*.226,.128,r*1.892,alloy);
   for(let t of [-1,1])stud(x+k*len*.316,.37,z+t*r*.831,r*.082,Y)
  }
  rod(x-1.08*L,y,z,r*.879,.111*len,c,X,32);
  rod(x-1.196*L,y,z,r*.812,.018*len,ink,X,36);
  for(let j=1;j<6;j++)hoop(x-1.221*L,y,z,r*j*.147,.014*r,alloy,X,24);
  for(let j=0;j<4;j++)beam(x-1.232*L,y,z,.018,r*1.563,.025,mid,rot(X,j*pi/4));
  rod(x-1.22*L,y,z,r*.166,.045*len,paint,X,16);
  rod(x+1.057*L,y,z,r*.72,.116*len,mid,X,30);
  rod(x+1.213*L,y,z,r*.56,.129*len,amber,X,24);
  for(let k of [-1,1])rod(x+(1.209+k*.102)*L,y,z,r*.584,.035*len,dark,X,24);
  bevel(x,y+r,z,.304*len,r*.418,r*.78,.05,c);
  bevel(x,y+1.212*r,z,.331*len,r*.077,r*.83,.017,dark);
  dataPlate(x,y+r,z+r*.395,Math.min(.439,r*.775));
  bend([[x-.13*len,y+1.032*r,z],[x-.28*len,y+1.032*r,z],[x-.28*len,y+1.032*r,z+.995*r],[x-.28*len,.298,z+.995*r]],.026,rubber,.083,10);
 }
 function cabinet(x,z,w,h){
  const f=z+.725;
  bevel(x,h/2+.29,z,w,h,1.45,.044,casework);
  bevel(x,.367,z,w+.055,.241,1.51,.026,dark);
  for(let s of [-1,1]){
   const u=x+w*.24*s;
   box(u,h*.522+.293,f,w*.478,h*.91,.035,dark);
   bevel(u,h*.522+.293,f+.02,w*.468,h*.90,.039,.017,casework);
   for(let j=0;j<11;j++){
    const y=.561+j*.035;
    box(u,y,f+.043,w*.315,.016,.015,ink);
    beam(u,y+.009,f+.056,w*.32,.012,.026,alloy,rot(X,.25));
    box(x+s*(w*.5+.002),h*.58+j*.041,z,.011,.022,1.015,dark)
   }
   const a=u-s*w*.165;
   bevel(a,h*.52+.175,f+.065,.055,.31,.053,.016,paint);
   rod(a,h*.52+.261,f+.097,.018,.027,chrome,Z,10);
   for(let k of [.26,.84])rod(x+w*.472*s,h*k+.29,f+.045,.022,.17,mid);
   if(s<0)face(u,h*.752+.15,f+.069,Math.min(w*.285,.912),.316);
   else{
    for(let k=-1;k<=1;k++){
     let a=u+k*Math.min(.177,w*.094);
     rod(a,h*.756+.145,f+.058,.056,.055,dark,Z);rod(a,h*.756+.145,f+.094,.043,.039,[green,amber,red][k+1],Z);
     box(a,h*.756+.24,f+.045,.079,.036,.012,mid)
    }
    box(u,h*.58+.191,f+.047,Math.min(.32,w*.191),.145,.018,amber);
    for(let k of [-1,0,1])box(u,h*.58+.192+.028*k,f+.059,.119,.011,.007,graphite)
   }
  }
  bevel(x,h+.306,z,w+.1,.087,1.53,.026,paint);
  for(let i of [-1,1])hoop(x+w*.394*i,h+.387,z,.065,.017,alloy,Z,16)
 }


 start();
 box(0,-.295,-1.93,62.4,.51,34.78,0x8497a4);box(0,-.07,-1.93,62.15,.14,34.56,0xd1dadd);
 for(let i=-30;i<31;i+=5)box(i,-.002,-1.94,.018,.008,34.43,0x9cabb3);
 for(let j=-17;j<15;j+=4)box(0,-.002,j,62,.007,.018,0x9cabb3);
 box(-6,0,10.4,48,.012,2.74,0x72969a);
 for(let k of [-1,1]){
  box(-6,.011,10.4+1.33*k,48,.013,.074,white);
  box(-6,.006,10.4+1.44*k,48,.013,.09,yellow);
  box(-6,.007,10.4+k*1.71,48,.014,.205,mid);
  for(let i=-30;i<18;i+=.48)box(i+.21,.021,10.4+k*1.71,.045,.018,.198,0x97abb7)
 }
 for(let x of [-24,-8,3.6])for(let k of [-1,1])beam(x,.016,10.4+.207*k,.69,.02,.105,white,rot(Y,k*.67))
 for(let x of [-17.1,6.1,8.05])for(let i=0;i<7;i++)box(x+.21*i,.016,10.4,.119,.02,2.41,white);
 for(let [x,z,w,d] of [[-23.35,1.35,11.3,13.4],[-5.5,0,20,12.36],[-5.5,-11,20,3.65],[12.58,-4.33,12.2,5.74],[13,3.44,12.26,7.25],[24,0,9.96,18.4],[24,11,6.52,3.4],[-5,-15.5,19.16,5.4]]){
  for(let k of [-1,1]){box(x,.009,z+k*d/2,w,.02,.071,white);box(x+k*w/2,.009,z,.071,.02,d,white);
   for(let v of [-1,1])box(x+k*(w/2-.41),.028,z+v*d/2,.82,.022,.107,yellow)}
 }
 function post(x,z){cyl(x,.070,z,.172,.14,mid,12);cyl(x,.62,z,.087,1.115,amber,12);for(let j of [.71,.98])cyl(x,j,z,.09,.132,ink,12);ball(x,1.174,z,.087,.065,.087,amber,10)}
 for(let x of [-29.6,-23.4,-18,-15.65,-10.55,-5.55,-.55,4.6,7,13,17.9,20.6,27.46])post(x,7.98+(x>19?1.32:0));
 for(let x of [-30.4,30.4])for(let z=-16;z<=13;z+=4)post(x,z);
 for(let x=-29;x<=31;x+=4)for(let z of [-18.76,13.81]){
  let h=z<0?1.67:.61;
  box(x,h/2,z,.088,h,.088,mid);box(x,h+.01,z,.098,.045,.098,white);
  if(x===31)continue;
  box(x+2,h,z,4,.068,.074,z<0?mid:alloy);box(x+2,h*.56,z,4,.045,.05,mid)
 }
 // Grade-level sole plates carry each stand. A guide band and bracket tie risers to a post or rack.
 function sole(x,z,b=.34){
  box(x,.043,z,b,.086,b,mid);
  for(const i of [-1,1])for(const j of [-1,1])cyl(x+i*b*.34,.092,z+j*b*.34,.021,.018,chrome,6)
 }
 function shoe(x,y,z,r,along=X){
  const top=y-r;
  sole(x,z);
  box(x,top/2,z,.116,top-.088,.116,dark);
  box(x,top-.049,z,along===X?.193:.285,.098,along===X?.285:.193,alloy);
  // Keepers flank the pipe. The seat is tangent to the underside.
  for(let k of [-1,1])box(x+(along===Z?k*(r+.013):0),top+.027,z+(along===X?k*(r+.013):0),along===X?.141:.021,.081,along===X?.021:.141,mid)
 }
 function guide(x,y,z,r,dx,dz){
  const d=Math.hypot(dx,dz);
  rod(x,y,z,r+.017,.089,alloy,Y,20);
  const h=(d+r+.007)/2;
  box(x+dx*h/d,y,z+dz*h/d,dx?d-r-.007:.068,.067,dz?d-r-.007:.068,dark);
  for(const k of [-1,1])box(x+(dx?0:k*(r+.016)),y,z+(dz?0:k*(r+.016)),dx?.039:.043,.068,dz?.039:.043,mid)
 }
 function mast(x,z,r,dx,dz,ys){
  const h=ys.at(-1)+.18;
  sole(x+dx,z+dz,h>5?.44:.34);
  box(x+dx,h*.5,z+dz,.141,h,.141,dark);
  box(x+dx,h,z+dz,.162,.035,.162,alloy);
  for(const y of ys)guide(x,y,z,r,dx,dz)
 }
 for(let x of [-15.6,-10.5,-5.5,-.5,4.5]){
  for(let z of [-7.62,-5.65]){box(x,2.05,z,.137,4.1,.149,dark);sole(x,z,.417)}
  box(x,4.15,-6.64,.18,.2,2.21,mid);
  if(x<4.5)box(x,4.624,-7.22,.16,.75,.14,mid);
  for(let [y,z,r] of [[4.4,-6.06,.071],[5.15,-7.22,.074]]){
   if(y<5?x===-15.6:x===4.5)continue;
   box(x,(y-r+(y<5?4.245:4.994))/2,z,.24,y-r-(y<5?4.245:4.994),.25,alloy)
  }
  for(let j of [-1,1])beam(x,3.78,-6.64+.64*j,.102,.833,.088,mid,rot(X,-j*.758))
 }
 box(-5.55,3.66,-5.65,20.2,.14,.108,mid);
 for(let x of [-13,-8,-3,2]){
  guide(x+.86,3.66,-4.7,.071,0,-.95);
  guide(x-.86,3.66,-5.1,.074,0,-.55)
 }
 // Vertical outlets terminate at the model boundary, above the last restraint.
 mast(-18,-7.22,.074,-.42,0,[5.59,7.98]);
 mast(13.95,-6.2,.063,.34,0,[1.6,4.51]);
 mast(-23.29,0,.082,0,-.38,[2.49,3.96]);
 mast(10.5,-4,.071,0,-.42,[3.96,5.29]);
 mast(15.62,-4,.071,-.297,0,[1.76,2.93]);
 for(let x of [11.14,17.14])mast(x,6.44,.071,-.38,0,[1.87,3.95]);
 for(let z of [-5,5])mast(19,z,.071,-.27,0,[3.78]);
 mast(19,11.64,.071,0,.4,[1.64,3.9]);
 for(let x of [-10.5,-5.5,-.5,4.19]){
  for(let j of [0,1]){
   let y=4.25+j*.45,z=-2+j*3;
   box(x,y/2-.121,z,.119,y-.25,.132,dark);
   sole(x,z,.364);
   box(x,y-.188,z,.188,.15,.454,alloy)
  }
 }
 // Parallel low-level cooling runs share a series of sleepers. The return extends one bay farther.
 for(const z of [-13.55,-9.25,-4.95]){
  sole(5.4,z,.393);
  box(5.4,.414,z,.127,.828,.137,dark);
  box(5.4,.802,z,1.19,.12,.169,mid);
  for(let x of [5,5.8])box(x,.87,z,.31,.034,.192,alloy)
 }
 shoe(4.52,1,-16.4,.113);shoe(5.8,1,-.47,.113,Z);
 mast(5,-2,.113,.38,0,[1.85,3.65]);
 mast(5.8,1,.113,.458,0,[1.85,4.08]);
 for(let x of [-15.4,-10.5,-5.5,-.5])shoe(x,1,5.33,.082);
 for(let [x,z] of [[19,-3.5],[19,1.6],[19,8.67],[14.7,6.44]])shoe(x,4.5,z,.071,x===14.7?X:Z);
 for(let [x,y,z] of [[21.24,1.1,11.64],[26.86,1.1,11.64],[-29.75,1,0],[-29.75,.62,5],[-27,.62,5],[29.7,1.1,11.64],[13.1,1.25,-1.65]])shoe(x,y,z,x===-29.75&&z===0?.082:y===.62?.063:.071);
 shoe(17.14,1.25,-1.25,.071,Z);
 base.push(end('yard'));

 unit('RO-101','Water treatment',1,-26,0,'Parallel membrane housings and a polishing stage supply deionized water. The water recovery sets the raw intake and reject flow.','raw',()=>{
  skid(4.6,7);rack(4,6.2,3.8);for(let y of [1,2,3])for(let x of [-1.4,-.42,.56]){tube([x,y,-3],[x,y,3],.34,white,24);
   for(let k of [-1,1]){flange(vec(x,y,k*3.02),Z,.31,6);rod(x,y,k*3.23,.078,.29,mid,Z)}
   if(y===1)rod(x,2,3.35,.066,2.09,blue,Y);for(let j of [-2.8,0,2.8])tube([x,y,j-.08],[x,y,j+.08],.37,blue,20)}
  rod(-.42,1,3.35,.071,1.96,blue,X);badge('RO-101',0,4.01,3.213,1.35,.365);
  panel(1.461,2.398,3.261,.721,.855);
  for(let y of [1,2,3])for(let x of [-1.4,-.42,.56])for(let z of [-2.45,2.45])rod(x,y,z,.348,.066,paint,Z,28);
  // Support the membrane banks independently of the process manifolds.
  for(let z of [-2.45,2.45]){
   for(let x of [-1.878,1.042])box(x,1.432,z,.088,2.386,.105,mid);
   for(let y of [1,2,3]){
    box(-.418,y-.412,z,3.012,.137,.127,dark);
    for(let x of [-1.4,-.42,.56])box(x,y-.346,z,.32,.056,.115,alloy)
   }
  }
  box(1.47,1.45,3.175,.104,2.423,.127,mid);
  box(1.47,2.26,3.226,.493,.123,.095,alloy);
  gauge(1.47,3.46,3.2,.16);
  bend([[1.48,2.46,2.385],[1.48,2.46,3.2],[1.48,3.21,3.2]],.042,steel,.115);
  for(let z of [-2,0,2])tank(1.48,z,.41,2.7,blue);
  neck([-1.74,1,0],vec(-1,0,0),.28,.082);
  neck([1.89,2,0],X,.36,.082);
  neck([-.42,1,3.35],Z,.31,.063);
  for(let x of [-1.4,-.42,.56])rod(x,2,-3.35,.067,2.12,blue,Y);
  rod(-.42,1,-3.35,.071,2.07,blue,X);
  bend([[.56,2,-3.35],[1.48,2,-3.35],[1.48,2,-2.36]],.064,blue,.18);
  for(let z of [-1,1])rod(1.48,2,z,.066,1.27,blue,Z)
 });
 unit('TK-102','DI water buffer',1,-20,1,'A common buffer decouples water treatment from train demand. The model treats tank level as regulated.','water',()=>{skid(4.7,4.8);tank(0,0,2.02,5.6);
  neck([-1.75,4.5,-1],vec(-1,0,0),.38,.082);
  neck([.83,1,1.82],Z,.36,.082);for(let j=0;j<16;j++){let t=j*Math.PI/8;cyl(1.83*Math.sin(t),6.55,1.83*Math.cos(t),.036,.96,yellow)}for(let i of [6.45,6.99])for(let j=0;j<16;j++){let a=j*Math.PI/8,b=(j+1)*Math.PI/8;tube([1.83*Math.sin(a),i,1.83*Math.cos(a)],[1.83*Math.sin(b),i,1.83*Math.cos(b)],.038,yellow,6)}});
 unit('P-103','DI feed pumps',1,-20,5.8,'The common discharge distributes makeup to the active trains. One pump represents standby capacity.','water',()=>{skid(4,2.1);for(let z of [-.47,.47]){motor(-.6,.94,z,1.55,.37);
   // Casing, removable cover, bolted split joint, drive guard and base shoes.
   bevel(.83,.429,z,.495,.356,.505,.04,paint);bevel(.83,.304,z,.664,.118,.646,.021,alloy);
   for(let x of [.57,1.09])for(let k of [-1,1])stud(x,.362,z+k*.267,.032,Y);
   rod(.401,.94,z,.192,.246,amber,X,32);
   for(let i=0;i<5;i++)rod(.33+i*.035,.94,z,.197,.009,brass,X,24);
   cyl(.83,.975,z,.364,.811,blueGreen,36);
   for(let y of [.596,1.273])cyl(.83,y,z,.38,.052,green,36);
   cyl(.83,1.373,z,.41,.063,alloy,40);cyl(.83,1.415,z,.393,.024,graphite,40);
   cyl(.83,1.449,z,.405,.058,steel,40);ball(.83,1.467,z,.279,.123,.279,green,32);
   for(let j=0;j<10;j++){let a=j*tau/10;stud(.83+.338*Math.sin(a),1.477,z+.338*Math.cos(a),.029,Y)}
   cyl(.83,1.58,z,.087,.106,alloy,8);cyl(.83,1.69,z,.033,.25,brass);gauge(.83,1.91,z,.125);
   rod(1.19,1,z,.113,.165,steel,X,18);
   for(let k of [-1,1])rod(1.25+k*.024,1,z,.155,.039,alloy,X,20);
   dataPlate(.83,.98,z+.368,.262)
  }
  neck([.83,1,-.85],vec(0,0,-1),.26,.082);
  bend([[1.15,1,.47],[1.48,1,.47],[1.48,1,-.47],[1.15,1,-.47]],.082,colors.Water,.18);
  neck([1.48,1,-.47],X,.32,.082);
  bend([[.83,1,-.902],[.83,.514,-.902],[.377,.514,-.902],[.377,.514,.47],[.377,.681,.47],[.526,.681,.47]],.049,steel,.098);
  rod(.83,.81,-.902,.079,.065,alloy);
  badge('P-103',-.35,.41,.994,1.12,.28)
 });
 // One AC boundary per package, one two-pole circuit per train.
 // Geometric sizes are illustrative. Switching and protection are inside the enclosure.
 function rectifier(c){
  skid(4.2,3.18);
  box(0,.339,0,3.9,.176,2.08,graphite);
  for(const s of [-1,1])box(s*1.66,.297,0,.25,.105,2.12,alloy);
  bevel(0,1.58,.04,3.88,2.32,1.83,.052,mid);
  for(const side of [-1,1]){
   const x=1.22*side;
   bevel(x,1.576,.987,1.39,2.24,.085,.023,casework);
   for(const y of [.69,1.59,2.47]){
    rod(x+side*.666,y,1.036,.023,.119,graphite);
    rod(x+side*.666,y,1.036,.018,.143,alloy)
   }
   box(x-side*.593,1.46,1.045,.055,.342,.043,ink);
   box(x-side*.593,1.46,1.075,.029,.254,.027,chrome);
   // Rear filter banks and removable side air inlet screens.
   box(x,1.577,-.89,1.34,2.19,.05,casework);
   for(const y of [1.02,2.12]){
    if(side===1){
     box(x,y,-.922,1.09,.82,.04,dark);
     for(let i=-5;i<=5;i++)beam(x,y+i*.071,-.953,1.07,.038,.066,alloy,rot(X,.43))
    }
    box(side*1.947,y,.042,.031,.838,1.34,graphite);
    for(let i=-5;i<=5;i++)beam(side*1.98,y+i*.071,.042,.074,.035,1.31,steel,rot(Z,-side*.48))
   }
   for(const y of (side<0?[.91,2.21]:[.91])){
    box(x,y,1.035,1.04,.612,.025,ink);
    for(let j=-4;j<=4;j++)beam(x,y+.065*j,1.06,1.015,.032,.056,alloy,rot(X,-.44))
   }
  }
  bevel(0,1.57,.965,.978,2.205,.077,.025,steel);
  badge('TR-201'+c,0,2.54,1.02,.959,.184);
  badge('AC',-1.22,1.646,1.047,.49,.204);
  badge('DC',0,1.688,1.021,.484,.19,0x005d61);
  dataPlate(-1.22,1.366,1.038,.457);
  panel(1.22,1.873,1.131,.798,.949);
  box(0,1.585,-.91,.957,2.204,.086,steel);
  // Supported three-phase feeder riser from the deck penetration to the gland plate.
  const a=-1.22;
  box(a,.307,-1.221,.924,.125,.478,mid);
  box(a,.378,-1.226,.804,.052,.322,graphite);
  bevel(a,1.835,-1.111,1.03,.744,.512,.044,paint);
  box(a,1.456,-1.138,1,.054,.465,steel);
  box(a,1.837,-1.376,.94,.65,.036,alloy);
  for(let side of [-1,1]){
   box(a+side*.406,.924,-1.033,.045,1.13,.135,alloy);
   for(const y of [1.58,2.08])rod(a+side*.399,y,-1.398,.027,.028,chrome,Z,6);
   for(const y of [.56,1.283])box(a+side*.406,y,-.954,.054,.09,.141,dark)
  }
  for(let i=0;i<6;i++)box(a,.493+i*.171,-1.049,.804,.037,.057,paint);
  for(let j=-1;j<=1;j++){
   let x=a+.233*j;
   rod(x,.728,-1.211,.061,1.456,rubber,Y,14);
   for(let y of [.431,1.388]){
    rod(x,y,-1.211,.093,.111,alloy,Y,8);
    rod(x,y+(y<1?.067:-.067),-1.211,.073,.04,brass,Y,12)
   }
   rod(x,1.257,-1.211,.065,.067,[amber,blue,red][j+1],Y,12);
   for(let y of [.664,1.006])box(x,y,-1.187,.161,.058,.232,mid)
  }
  // Air plenum with guarded exhaust fans.
  box(0,2.76,.04,3.963,.093,1.93,graphite);
  bevel(0,2.864,.04,3.97,.135,1.94,.032,steel);
  box(0,2.852,1.011,3.91,.063,.018,blueGreen);
  for(let j=-1;j<=1;j++){
   const x=j*1.237;
   rod(x,2.949,0,.534,.081,ink,Y,32);rod(x,2.993,0,.509,.024,graphite,Y,32);
   for(let k=0;k<7;k++){
    let t=k*tau/7;
    beam(x+.285*Math.cos(t),3.014,-.285*Math.sin(t),.355,.025,.112,alloy,rot(Y,t+.25))
   }
   rod(x,3.04,0,.106,.117,mid);
   for(let r of [.156,.267,.378,.49])hoop(x,3.073,0,r,.009,steel,Y,24);
   for(let t of [0,pi/3,-pi/3])beam(x,3.07,0,1.01,.027,.023,dark,rot(Y,t));
   for(let k of [-1,1])for(let b of [-1,1])stud(x+k*.437,2.929,b*.464,.027,Y)
  }
  bevel(0,.889,1.16,.924,.768,.352,.036,graphite);
  for(const side of [-1,1]){
   let x=side*.24;
   box(x,.82,1.358,.286,.283,.064,alloy);
   box(x,.82,1.393,.186,.178,.055,side<0?red:blue);
   box(x,1.104,1.344,.129,.023,.026,white);if(side<0)box(x,1.104,1.344,.023,.129,.026,white)
  }
 }
 function circuit(x,c,i,u){
  const id='DC'+(i+1),paths=[];
  start(x,0);
  // Polarity bands mark the insulated covers. One circuit carries one power value.
  for(let s of [-1,1]){
   const dx=.24*s,band=s<0?red:blue;
   const path=[[x+dx,.82,-9.608],[x+dx,.82,-4.58],[x+dx,1.4,-4.58],[x+dx,1.4,-3.86]];
   paths.push(s<0?path:path.reverse());
   box(dx,.82,-7.094,.167,.154,5.034,paint);
   box(dx,1.11,-4.58,.167,.58,.154,paint);
   box(dx,1.4,-4.22,.167,.154,.72,paint);
   for(let z of [-9.387,-7.16,-4.893,-4.068]){
    const y=z> -4.5?1.4:.82;
    box(dx,y,z,.182,.17,.125,band);
    for(let j of [-1,1])box(dx,y,z+j*.076,.193,.18,.03,alloy)
   }
   for(let y of [.82,1.4]){
    bevel(dx,y,-4.58,.201,.213,.217,.028,dark);
    for(let k of [-1,1])rod(dx+k*.097,y,-4.58,.037,.031,chrome,X,6)
   }
  }
  for(let z of [-9.049,-7.573,-6.155,-4.765]){
   box(0,.043,z,.673,.09,.338,alloy);
   box(0,.334,z,.132,.52,.135,paint);
   box(0,.622,z,.817,.087,.152,dark);
   for(let s of [-1,1]){
    box(s*.24,.704,z,.192,.085,.132,rubber);
    box(s*.24,.915,z,.224,.048,.102,steel);
    for(let k of [-1,1])rod(s*.24+k*.103,.793,z,.012,.318,alloy,Y,8);
    stud(s*.249,.088,z,.035,Y)
   }
  }
  const obj=end(id);
  links.push({id,name:'DC bus '+c,from:'TR-201'+c,to:u,type:'Power',metric:'dc',pts:paths[0],obj,share:c,radius:.092,branches:[{pts:paths[1],radius:.092,train:c}]})
 }

 const trains='ABCD'.split(''),xs=[-13,-8,-3,2];
 trains.forEach((c,i)=>{
  let x=xs[i];unit('TR-201'+c,'Transformer-rectifier '+c,2,x,-11,'Three AC phases rise from the buried feeder boundary into the transformer bay. The converter feeds a pair of insulated DC busbars. Air enters through louvres and leaves through the roof fans.','conversion',()=>rectifier(c));
  unit('EL-201'+c,'PEM train '+c,2,x,0,'Two parallel stack assemblies represent 400 equivalent series cells at the combined current. Water enters from the front header. Each assembly produces both gases. The model shows combined train headers and omits the internal gas manifolds.','gross',()=>{
   skid(4,8.6);rack(3.68,8,3.56);
   for(let sign of [-1,1]){
    for(let z of [-2.13,2.13])beam(1.84*sign,1.98,z,.07,4.86,.07,alloy,rot(X,Math.sign(z)*.818));
    for(let j of [-2.38,0,2.38])box(0,.385,j,3.7,.293,.167,dark)
   }
   for(let sx of [-.86,.86]){
    // Each band represents a group of cells. Individual insulators sit between conductive plates.
    rod(sx,1.43,0,.641,6.29,graphite,Z,40);
    for(let j=0;j<56;j++){
     let z=(j-27.5)*.109;
     rod(sx,1.43,z,.66,.090,j%2?paint:alloy,Z,36);
    }
    for(let j of [-1,1]){
     rod(sx,1.43,3.076*j,.674,.066,copper,Z,36);
     rod(sx,1.43,3.11*j,.704,.046,graphite,Z,40);
     bevel(sx,1.43,3.242*j,1.591,1.62,.235,.085,paint);
     bevel(sx,1.43,3.378*j,1.525,1.556,.061,.028,alloy);
     bevel(sx,.433,3.218*j,1.345,.376,.528,.042,dark);
     box(sx,.612,3.218*j,1.5,.067,.533,steel);
     for(let a of [-1,1])stud(sx+a*.58,.643,2.999*j,.061,Y)
    }
    for(let j=0;j<12;j++){
     let a=(j+.5)*tau/12,x=sx+.702*Math.cos(a),y=1.43+.702*Math.sin(a);
     rod(x,y,0,.026,7.05,chrome,Z,10);
     for(let side of [-1,1])stud(x,y,3.403*side,.061,Z,side)
    }
    for(let side of [-1,1]){
     let z=side*3.25;
     rod(sx,1.43,3.426*side,.516,.045,dark,Z,36);
     rod(sx,1.43,3.488*side,.491,.08,steel,Z,36);
     rod(sx,1.43,3.527*side,.363,.025,graphite,Z,36);
     rod(sx,1.43,3.558*side,.334,.054,paint,Z,36);
     for(let j=0;j<10;j++){
      const a=tau*j/10;stud(sx+.419*Math.cos(a),1.43+.419*Math.sin(a),3.524*side,.039,Z,side)
     }
     rod(sx,1.43,z+.35*side,.216,.079,alloy,Z,24);rod(sx,1.43,z+.403*side,.175,.045,brass,Z,8);
     rod(sx,1.43,z+.452*side,.139,.08,steel,Z,20);rod(sx,1.43,z+.49*side,.106,.021,side>0?blue:ink,Z,18);
     if(side>0)dataPlate(sx+.456,.876,3.423,.341)
    }
    for(let j of [-2.465,0,2.465]){
     rod(sx,1.43,j,.678,.086,steel,Z,36);
     box(sx,.522,j,1.144,.344,.222,dark);
     box(sx,.721,j,1.185,.086,.258,alloy);
     for(let s of [-1,1]){
      box(sx+.431*s,.744,j,.15,.174,.237,paint);
      rod(sx+.431*s,.804,j,.077,.202,alloy,Z,10)
     }
    }
    for(let j of [-2.5,-.8,.55,2.5]){
     cyl(sx,2.163,j,.118,.262,alloy);cyl(sx,2.203,j,.15,.049,chrome);
     cyl(sx,2.602,j,.064,.666,steel,18);cyl(sx,2.74,j,.101,.07,brass,8);
     cyl(sx,2.87,j,.09,.117,alloy)
    }
    for(let j of [-2,1]){cyl(sx,2.165,j,.112,.26,paint,18);cyl(sx,2.11,j,.139,.061,chrome)}
    tube([sx,2.93,-3.3],[sx,2.93,3.38],.095,sx>0?green:colors.Oxygen,20);
    bend([[sx,1.43,3.74],[sx,1.43,3.978],[sx,1,3.978],[0,1,3.978]],.082,colors.Water,.187,20);
    rod(sx,1.43,3.766,.113,.047,alloy,Z,20);
    for(let z of [-2,1])neck([sx,2.27,z],Y,.086,.057);
    rod(sx,2.93,-3.255,.131,.12,alloy,Z,18);
    flange(vec(sx,2.93,2.86),Z,.21,6);valve(sx,2.93,1.95,Z,red);
    bend([[sx,2.93,3.38],[sx,2.93,3.73],[sx,2.49,3.73]],.061,alloy,.144);
    gauge(sx,2.38,3.74,.162);rod(sx,2.93,3.2,.173,.062,chrome,Z);
   }
   for(let k of [-1,1])box(k*1.85,1.97,0,.105,3.54,.11,dark);
   for(let k of [-1,1]){
    // Each stack receives a rear positive lug and a front return lug.
    // Terminals leave the collector between tie rods, clear of the end plate.
    for(let side of [-1,1]){
     const z=3.076*side;
     box(k*1.458,1.80,z,.342,.082,.036,copper);
     box(k*1.602,side<0?2.0345:2.129,z,.117,side<0?.509:.698,.075,ink);
     box(k*1.602,1.974,z,.136,.071,.084,side<0?red:blue)
    }
    box(k*1.602,2.289,-3.461,.131,.065,.784,paint);
    box(k*1.602,2.478,-.269,.14,.122,6.756,paint);
    for(let z of [-2.83,-1.59,0,1.59,2.83]){
     box(k*1.602,2.374,z,.208,.1,.119,dark);
     box(k*1.602,2.478,z,.163,.136,.084,blue);
     box(k*1.688,2.297,z,.36,.076,.107,alloy);
     if(z!==0){
      box(k*1.735,1.269,z,.078,2.04,.083,mid);
      box(k*1.735,.314,z,.132,.134,.183,alloy)
     }
    }
    for(let j of [-2.5,-.8,.55,2.5])rod(k*.86,2.42,j,.144,.059,chrome);
    for(let j of [-2.465,0,2.465]){
     box(k*.86,.377,j,1.4,.28,.36,mid);
     for(let a of [-1,1])rod(k*.86+a*.564,.524,j,.073,.101,chrome,Y,6)
    }
   }
   socket([0,1,3.978],X,.082,colors.Water);
   rod(0,1,4.055,.097,.171,colors.Water,Z);rod(0,1,4.124,.1,.035,chrome,Z);
   // Two separately insulated distribution rails at different depths.
   for(let s of [-1,1]){
    const z=s<0?-3.84:-3.631,y=s<0?2.289:2.478,band=s<0?red:blue;
    box(0,y,z,3.336,.124,.132,paint);
    box(s*.24,(1.4+y)/2,z,.127,y-1.4,.132,paint);
    box(s*.24,1.4,(-3.87+z)/2,.165,.154,3.87+z,paint);
    bevel(s*.24,1.4,-3.814,.235,.215,.138,.023,graphite);
    box(s*.24,1.4,-3.87,.202,.182,.047,band);
    for(let k of [-1,1]){
     box(k*1.602,y,z,.174,.163,.163,band);
     box(k*.552,y,z,.084,.143,.155,band)
    }
    // Mount each inlet to the rear skid rather than hanging it from the run.
    box(s*.24,.767,-3.81,.104,1.062,.108,alloy);
    box(s*.24,.316,-3.81,.25,.14,.25,dark);
    box(s*.24,1.265,-3.81,.234,.072,.142,ink)
   }
   badge('EL-201'+c,0,3.725,4.1,1.92,.439,0x005d61);
   for(let j of [-1,1])box(j*1.52,3.77,4.087,.347,.067,.02,yellow)
  })
 });
 unit('V-301','Gas separator',3,8,-4,'A common separator receives hydrogen from the trains. S210 and S301 carry the same gross hydrogen rate. The model assigns combined finishing losses to S303 at the dryer.','gross',()=>{skid(4,4);tank(0,0,1.45,6.7);neck([0,4.4,-1.45],vec(0,0,-1),.28,.071);neck([1.45,5.7,0],X,.28,.071);bend([[-.43,.93,1.31],[-.43,.93,1.76],[1.54,.93,1.76],[1.54,.93,0],[1.35,.93,0]],.068,green,.16);valve(.51,.93,1.76);badge('V-301',0,.39,1.9,1.12,.23)});
 unit('DR-302','Twin-bed dryer',3,13,-4,'Two drying beds share one duty. The finishing electricity allowance is charged per kilogram of net hydrogen.','net',()=>{skid(4,3.5);for(let x of [-.95,.95])tank(x,0,.82,4.55,green);
  for(let k of [-1,1]){
   let x=k*.887;
   for(let y of [.7,4.4])rod(x,y,1.335,.053,.29,steel,Z);
   cyl(x,2.54,1.47,.044,3.68,alloy);cyl(x,2.4,1.47,.118,1.52,casework,24);
   for(let y of [1.64,3.16]){cyl(x,y,1.47,.131,.109,paint);cyl(x,y+.068,1.47,.125,.029,chrome)}
   for(let j=0;j<10;j++)box(x,1.89+j*.108,1.591,.085,.018,.012,ink)
  }
  box(0,1.568,1.47,.073,2.66,.083,dark);panel(0,2.82,1.52,.879,.927);
  bend([[0,.7,1.19],[0,.7,1.473],[0,1.15,1.473]],.027,graphite,.11);
  neck([-1.77,3.45,0],vec(-1,0,0),.28,.071);neck([1.77,3.45,0],X,.28,.071);neck([.95,1,-.82],vec(0,0,-1),.28,.063);for(let y of [.7,4.4]){bend([[-.95,y,.68],[-.95,y,1.19],[.95,y,1.19],[.95,y,.68]],.101,steel,.185);valve(0,y,1.19)}
  for(let j of [-1,1]){gauge(j*.95,2.91,.95,.126);rod(j*.95,2.91,.86,.04,.2,mid,Z)}});
 unit('AI-303','Product quality station',3,17,-4,'The quality hold is a scheduled production pause. Stored product remains available for delivery. No purity measurement is inferred.','net',()=>{skid(2.8,2.6);cabinet(.53,-.37,1.39,2.24);badge('AI-303',.53,2.26,.417,1.09,.23);
  bend([[-.98,1.25,0],[-.68,1.25,0],[-.68,1.25,.71],[.14,1.25,.71],[.14,1.25,1.02]],.071,green,.17);
  rod(-.68,1.25,.84,.071,.36,green,Z);socket([-.68,1.25,.71],Z,.072,green);
  for(let x of [-.68,.14])flange(vec(x,1.25,.989),Z,.132,6);
  flange(vec(-.95,1.25,0),X,.132,6);cyl(-.68,.741,.36,.053,1.001,mid);
  bend([[-.68,1.25,.29],[-.68,1.85,.29],[-.68,1.85,-.305],[-.11,1.85,-.305]],.033,chrome,.106);
  gauge(-.68,1.86,.39,.129);rod(-.68,1.86,.31,.044,.17,mid,Z)});
 for(let i=0;i<2;i++)unit('K-40'+(i+1),'Compressor '+(i?'B':'A'),4,10+6*i,3,'Parallel compressor packages each take half the net flow. The work estimate assumes three equal-ratio stages with perfect intercooling.','drive',()=>{
  skid(5,5.5);neck([1.14,1.25,-2.07],vec(0,0,-1),.28,.071);rack(4.66,5.1,3.82);motor(-1,1.35,.91,2,.74,blueGreen);
  bevel(-.942,1.408,-1.892,2.466,1.66,.452,.066,dark);
  for(let j=0;j<30;j++)box(-.942,.786+j*.043,-2.123,2.289,.016,.025,alloy);
  for(let x of [-1.52,-.355]){
   fan(x,1.441,-1.648,.532);
   box(x,.47,-1.898,.151,.453,.211,paint);
   bend([[x,2.12,-1.89],[x,2.322,-1.89],[x+.257,2.322,-1.89],[x+.257,2.12,-1.89]],.031,steel,.074)
  }
  bevel(1.14,.726,.04,1.314,.855,4.525,.12,dark);
  rod(1.14,.757,2.337,.355,.099,paint,Z,32);
  rod(1.14,.757,2.401,.239,.064,steel,Z,32);
  rod(1.14,.757,2.44,.139,.05,mid,Z,28);
  for(let j=0;j<10;j++)stud(1.14+Math.cos(j*tau/10)*.298,.757+Math.sin(j*tau/10)*.298,2.384,.03);
  panel(-1.713,1.48,2.385,.844,.93);box(-1.715,.811,2.281,.106,1.142,.108,paint);
  bend([[-1.639,1.24,2.299],[-1.639,.59,2.299],[-1.639,.59,1.512]],.033,rubber,.093);
  for(let j=0;j<3;j++){let z=1.62-j*1.58;cyl(1.14,1.48,z,.53,1.9,paint,32);
   for(let k=0;k<9;k++)cyl(1.14,1.583+k*.09,z,.598,.037,alloy,32);
   bevel(1.14,2.372,z,1.12,.169,1.12,.054,steel);
   for(let a of [-1,1])for(let b of [-1,1])stud(1.14+a*.441,2.455,z+b*.441,.055,Y);
   tube([1.14,2.42,z],[1.14,3.12,z],.124,mid);tube([-1.7,3.12,z],[1.14,3.12,z],.21,steel,22);cyl(-1.62,2.985,z,.116,.303,green);
   rod(-.38,3.12,z,.244,1.99,alloy,X,22);
   for(let a of [-1.27,.53])flange(vec(a,3.12,z),X,.3);
   for(let l=0;l<11;l++)rod(-1.08+l*.13,3.12,z,.255,.044,chrome,X,16);
   gauge(1.14,2.77,z+.528,.166);rod(1.14,2.77,z+.26,.04,.52,mid,Z);
   rod(1.14,2.47,z,.4,.093,alloy,Y);
   box(1.14,.38,z,1.18,.249,1.19,dark);
   if(j>0){
    bend([[-1.62,2.96,z],[-1.62,2.617,z],[-1.62,2.617,z+1.30],[.837,2.617,z+1.30],[.837,2.436,z+1.30]],.069,green,.151);
    rod(.837,2.478,z+1.3,.114,.084,alloy);
    flange(vec(-.51,2.617,z+1.30),X,.131,6)
   }else{
    bend([[-1.62,2.96,z],[-1.62,2.52,z],[-1.62,2.52,2.31],[1.14,2.52,2.31],[1.14,1.34,2.31],[1.14,1.34,2.43]],.071,green,.188);
    flange(vec(1.14,1.34,2.397),Z,.132,6)
   }
  }
  box(-.49,.455,-.59,2.38,.31,2.98,paint);
  for(let j of [-1.54,.04,1.62]){
   rod(1.14,1.42,j,.556,.121,alloy);
   for(let i=0;i<8;i++){let a=i*tau/8;rod(1.14+.51*Math.cos(a),2.39,j+.51*Math.sin(a),.046,.09,mid,Y,6)}
   flange(vec(-1.62,2.835,j),Y,.162,6)
  }
  badge('K-40'+(i+1),0,4.04,2.655,1.4,.37);
  rod(.69,1.32,.91,.25,.92,amber,X,24)
 });
 for(let s of [-1,1])unit('BK-501'+(s<0?'A':'B'),'Storage bank '+(s<0?'A':'B'),5,24,s*5,'The two banks share usable inventory equally. The tubes illustrate modular storage. Usable mass excludes the unavailable heel.','store',()=>{
  skid(8.9,7.3);
  for(let z of [-2.48,0,2.48]){
   for(let x of [-3.1,0,3.1]){
    for(let j of [-1,1])box(x,2.156,z+j*1.018,.129,3.843,.14,mid);
    for(let y of [.34,2.24,4.12])box(x,y,z,.24,.121,2.159,dark)
   }
   for(let k of [-1,1])for(let y of [.314,2.193])box(k*1.633,y,z,.242,.134,2.054,mid);
   for(let y of [1.29,3.19]){
    rod(0,y,z,.867,6.79,casework,X,44);
    for(let a of [-1,1]){
     rod(a*2.635,y,z,.876,.25,blueGreen,X,44);
     rod(a*1.633,y,z,.879,.098,dark,X,44);
     rod(a*1.633,y,z,.891,.057,alloy,X,44);
     box(a*1.633,y-.842,z,.243,.22,.926,mid);
    }
    dataPlate(.998,y,z+.866,.558);
    for(let j of [-1,1]){
     ball(j*3.38,y,z,.421,.869,.869,steel,28);
     rod(j*3.10,y,z,.888,.145,0x127b7a,X,32);
     rod(j*3.806,y,z,.124,.211,mid,X);
     rod(j*3.925,y,z,.151,.068,brass,X,8);
     rod(j*3.784,y,z,.255,.061,paint,X,28);
     for(let i=0;i<8;i++)stud(j*3.814,y+.215*Math.sin(tau*i/8),z+.215*Math.cos(tau*i/8),.024,X,j);
     if(j===1)rod(j*3.994,y,z,.104,.089,ink,X,8)
    }
    rod(-3.988,y,z,.064,.145,green,X);
    for(let k of [-1,1]){
     rod(k*2.78,y,z,.872,.042,alloy,X,36);
     rod(k*2.68,y,z,.873,.063,0x167d78,X,36);
     box(k*3.1,y-.887,z,.34,.101,1.38,dark);
     for(let v of [-1,1])rod(k*3.1,y-.812,z+v*.577,.047,.093,chrome,Y,6)
    }
    for(let j of [-1,1])box(j*3.1,y-.836,z,.22,.095,.603,alloy)
   }
   bend([[-3.965,1.29,z],[-4.1,1.29,z],[-4.1,3.19,z]],.058,green,.109);
   rod(-4.028,3.19,z,.059,.154,green,X);
   socket([-4.1,3.19,z],Z,.087,green)
  }
  neck([-4.1,3.19,0],vec(-1,0,0),.25,.071);
  rod(-4.1,3.19,0,.087,5.12,green,Z);for(let d of [-1,1])rod(-4.1,3.19,d*2.573,.102,.033,alloy,Z);gauge(-4.08,3.71,2.48,.146);
  rod(-4.08,3.424,2.48,.042,.49,alloy);
  for(let z of [-1.24,1.24])valve(-4.1,3.19,z,Z);
  for(let z of [-2.48,0,2.48]){
   valve(-4.1,2.19,z,Y);
   for(let a of [-1,1]){
    box(0,2.22,z+a*1.02,6.37,.09,.116,paint);
    box(0,.315,z+a*1.02,6.37,.106,.116,paint);
    box(0,4.1,z+a*1.02,6.37,.09,.116,paint)
   }
  }
  badge('BK-501'+(s<0?'A':'B'),0,4.09,3.578,1.83,.369)
 });
 unit('FT-502','Delivery metering',5,24,11,'Customer demand first draws on net production. The banks cover a deficit until usable mass reaches zero.','sold',()=>{skid(5,2.62);
  cabinet(-1.55,-.47,1.24,1.94);badge('FT-502',-1.55,2.007,.317,.93,.213);
  rod(0,1.1,.64,.071,4.08,green,X,20);
  for(let k of [-1,1])flange(vec(k*1.984,1.1,.64),X,.131,6);
  for(let x of [-.4,1.4]){
   rod(x,1.1,.64,.139,.62,alloy,X);
   for(let k of [-1,1])flange(vec(x+k*.326,1.1,.64),X,.20);
   gauge(x,2.04,.957,.163);box(x,.638,.64,.163,.79,.33,mid);cyl(x,1.5,.64,.12,1.1,mid);cyl(x,2.04,.64,.34,.22,blue)
  }});
 unit('HX-601','Cooling station',6,-5,-15.5,'Cooling flow is a recirculating utility. It is separate from consumed DI water. Fan and pump electricity scale with circulation.','cool',()=>{
  skid(18,4.6);rack(17.5,4.2,2.6);
  for(let z of [-.9,.9]){rod(-.241,1,z,.156,14.418,alloy,X);neck([6.91,1,z],X,1.18,.113);flange(vec(6.23,1,z),X,.26)}
  bevel(0,2.2,0,17,.8,4,.054,paint);
  for(let k of [-1,1])for(let j=0;j<9;j++)box(0,1.885+j*.077,k*2.024,16.96,.021,.062,alloy);
  // Cooling coil frame, header shoes and controls are bolted to the skid.
  for(let k of [-1,1]){
   box(7.714*k,.749,1.785,.122,1.019,.137,dark);
   box(7.714*k,1.06,1.811,.516,.31,.123,mid);
   panel(7.714*k,1.06,1.932,.724,.78);
   for(let x of [-8.31,-4,0,4,8.31]){
    box(x,1.043,1.76*k,.141,1.598,.133,dark);
    box(x,1.774,1.76*k,.44,.106,.317,mid)
   }
   for(let x of [-7,-3,1,5]){
    box(x,.551,.9*k,.14,.613,.145,paint);
    box(x,.842,.9*k,.265,.051,.279,alloy)
   }
   rod(-7.46,1,.9*k,.185,.053,steel,X)
  }
  for(let j of [-6,-2,2,6]){
   for(let k=-8;k<=8;k++)box(j+k*.211,2.16,0,.071,.713,4.033,alloy);
   cyl(j,2.73,0,1.75,.38,steel,48);cyl(j,2.95,0,1.64,.14,ink,48);
   for(let k=0;k<9;k++){
    let a=k*tau/9;beam(j+.892*Math.sin(a),3.087,.892*Math.cos(a),.276,.057,1.361,steel,rot(Y,a-.182).multiply(rot(Z,.29)))
   }
   cyl(j,3.162,0,.28,.246,green);
   cyl(j,2.571,0,.081,1.18,alloy);
   // The recirculation pump is manifolded across the local cooler connections.
   motor(j,.89,0,1.94,.39);
   bevel(j+1.405,.876,0,.446,.706,.587,.086,blueGreen);
   box(j+1.405,.393,0,.522,.307,.496,dark);
   // Warm header → pump → coil → cold header, no direct header bypass.
   rod(j+1.405,1,-.498,.087,.815,blueGreen,Z);
   rod(j+1.405,1,-.412,.131,.073,alloy,Z);
   rod(j+1.405,1,-.691,.114,.152,mid,Z);
   for(let k of [-1,1]){
    const z=k<0?0:.9;
    cyl(j+1.405,1.452,z,.087,.935,steel,14);
    cyl(j+1.405,1.452,z,.126,.09,alloy,14);
    rod(j+1.695,3.125,k*.018,.028,.47,dark);
    rod(j-1.695,3.125,k*.018,.028,.47,dark);
    rod(j+k*.018,3.125,1.695,.028,.47,dark);
    rod(j+k*.018,3.125,-1.695,.028,.47,dark)
   }
   for(let r of [.38,.59,.8,1.01,1.22,1.44,1.689])hoop(j,3.336,0,r,.024,alloy,Y,32);
   for(let k=0;k<4;k++)beam(j,3.36,0,.038,.037,3.412,dark,rot(Y,k*pi/4))
  }
  badge('HX-601',0,2.23,2.072,1.58,.405)
 });
 const R={Water:.082,Hydrogen:.071,Oxygen:.074,Cooling:.113,Reject:.063,Power:.061};
 const junctions=[];
 function pipe(id,name,from,to,type,metric,pts,share=1){
  start();let col=colors[type],radius=R[type],branches=[];
  let route=bend(pts,radius,col,radius*3,20);
  const collar=(p,d,r=radius)=>socket(p,d,r,col);
  const tee=(p,axis,side,r=radius)=>{
   collar(p,axis);rod(...vec(...p).addScaledVector(side,r*.85).toArray(),r*1.18,r*1.65,col,side,20);
   rod(...vec(...p).addScaledVector(side,r*1.58).toArray(),r*1.24,.027,alloy,side,20);
   junctions.push({id,p,axis:axis.toArray(),side:side.toArray()})
  };
  const joint=(p,d)=>flange(vec(...p),d,radius*1.87,6);
  // Five off-plot boundaries use a short, gold-banded ferrule with a dark open bore.
  // This treatment is distinct from a blind flange at the end of a local manifold.
  const boundary=(p,d,sign=1)=>{
   joint(p,d);
   const rim=(a,r,l,c)=>rod(...vec(...p).addScaledVector(d,sign*a*radius).toArray(),radius*r,radius*l,c,d,24);
   rim(1.24,1.06,1.24,alloy);rim(1.17,1.10,.31,amber);rim(1.86,.88,.02,ink);
   hoop(...vec(...p).addScaledVector(d,sign*1.86*radius).toArray(),.97*radius,.096*radius,chrome,d)
  };
  const blind=(p,d)=>{joint(p,d);rod(...p,radius*1.58,radius*1.66,alloy,d,20)};
  if(id==='S101'){valve(-28.72,1,0);boundary(pts[0],X,-1)}
  if(id==='S102'){collar([-23.29,3.19,0],Y)}
  if(id==='S103'){boundary(pts.at(-1),X,-1)}
  if(id==='S105'){
   valve(-16.99,1,5.33);gauge(-15.94,1.42,5.33,.143);cyl(-15.94,1.16,5.33,.038,.28,brass);
   for(let x of xs)tee([x,1,5.33],X,vec(0,0,-1));
   blind([2.34,1,5.33],X)
  }
  if(id==='S210'||id==='S211'){
   const h=id==='S210',y=h?4.4:5.15,z=h?-6.06:-7.22;
   for(let x of xs)tee([x+(h?.86:-.86),y,z],X,Z);
   blind(pts[0],X);if(!h)boundary(pts.at(-1),Y)
  }
  if(/^[OH]20/.test(id))joint([pts[0][0],2.93,-3.99],Z);
  if(/^W20/.test(id))joint([pts[0][0],1,4.48],Z);
  if(id==='S301')collar([10.5,4.51,-4],Y);
  if(id==='S303')boundary(pts.at(-1),Y);
  if(id==='S401')joint([13.78,1.25,-1.65],X);
  if(id==='S411'){tee([17.14,4.5,6.44],X,vec(0,-1,0));joint([14,4.5,6.44],X)}
  if(id==='B501'){tee([19,4.5,6.44],Z,vec(-1,0,0));tee([19,4.5,5],Z,vec(0,-1,0));joint([19,4.5,0],Z)}
  if(id==='S502'){valve(20.42,1.1,11.64);joint([19,2.82,11.64],Y)}
  if(id==='S503'){valve(28.13,1.1,11.64);boundary(pts.at(-1),X)}
  if(type==='Cooling'){
   const j=id==='C602'?1:0,y=4.25+j*.45,z=-2+j*3;
   joint([5+j*.8,1,-10.2],Z);joint([5+j*.8,2.68,z],Y);blind([-13.44,y,z],X);
   for(let [idx,x] of xs.entries()){
    const r=.075;
    tee([x,y,z],X,vec(0,-1,0),r);
    const add=(points,rad)=>{
     if(j)points.reverse();
     const path=bend(points,rad,col,rad*2.5,16);
     branches.push({pts:path,radius:rad,train:trains[idx]})
    };
    add([[x,y,z],[x,2.62,z]],r);
    flange(vec(x,3.39,z),Y,.134,6);
    socket([x,2.62,z],Y,r,col);
    for(const k of [-1,1]){
     add([[x,2.62,z],[x+k*.86,2.62,z],[x+k*.86,2.32,z]],.057);
     socket([x+k*.43,2.62,z],X,.057,alloy)
    }
   }
  }
  let obj=end(id);links.push({id,name,from,to,type,metric,pts:route,obj,share,radius,branches})
 }
 const link=(...args)=>pipe(...args);
 link('S101','Raw intake','Supply','RO-101','Water','raw',[[-30,1,0],[-27.98,1,0]]);
 link('S102','DI permeate','RO-101','TK-102','Water','water',[[-23.79,2,0],[-23.29,2,0],[-23.29,4.5,0],[-22.09,4.5,0]]);
 link('S103','Reject water','RO-101','Drain','Reject','waste',[[-26.42,1,3.62],[-26.42,1,4.15],[-26.42,.62,4.15],[-26.42,.62,5],[-30,.62,5]]);
 link('S104','Pump suction','TK-102','P-103','Water','water',[[-19.17,1,3.14],[-19.17,1,4.73]]);
 link('S105','DI header','P-103','Manifold','Water','water',[[-18.24,1,5.33],[2.34,1,5.33]]);
 link('S210','Wet hydrogen','H₂ header','V-301','Hydrogen','gross',[[-12.47,4.4,-6.06],[8,4.4,-6.06],[8,4.4,-5.69]]);
 link('S211','Oxygen outlet','O₂ header','O₂ boundary','Oxygen','o2',[[1.48,5.15,-7.22],[-18,5.15,-7.22],[-18,8.7,-7.22]]);
 trains.forEach((c,i)=>{
  let x=xs[i],u='EL-201'+c;
  pipe('W20'+(i+1),'Water '+c,'Manifold',u,'Water','water',[[x,1,5.33],[x,1,3.978]],c);
  pipe('H20'+(i+1),'Hydrogen '+c,u,'H₂ header','Hydrogen','gross',[[x+.86,2.93,-3.3],[x+.86,2.93,-4.7],[x+.86,4.4,-4.7],[x+.86,4.4,-6.06]],c);
  pipe('O20'+(i+1),'Oxygen '+c,u,'O₂ header','Oxygen','o2',[[x-.86,2.93,-3.3],[x-.86,2.93,-5.1],[x-.86,5.15,-5.1],[x-.86,5.15,-7.22]],c);
  circuit(x,c,i,u)
 });
 link('S301','Separated gas','V-301','DR-302','Hydrogen','gross',[[9.69,5.7,-4],[10.5,5.7,-4],[10.5,3.45,-4],[10.99,3.45,-4]]);
 link('S302','Dry product','DR-302','AI-303','Hydrogen','net',[[15.01,3.45,-4],[15.62,3.45,-4],[15.62,1.25,-4],[16.02,1.25,-4]]);
 link('S303','Finishing losses','DR-302','Loss boundary','Reject','loss',[[13.95,1,-5.06],[13.95,1,-6.2],[13.95,5,-6.2]]);
 for(let i=0;i<2;i++){
  let x=10+6*i,tag='K-40'+(i+1);
  pipe('S40'+(i+1),'Suction '+(i?'B':'A'),'AI-303',tag,'Hydrogen','net',i?[[17.14,1.25,-2.98],[17.14,1.25,.69]]:[[16.32,1.25,-2.98],[16.32,1.25,-1.65],[11.14,1.25,-1.65],[11.14,1.25,.69]],.5);
  pipe('S41'+(i+1),'Discharge '+(i?'B':'A'),tag,'Delivery header','Hydrogen','net',[[x+1.14,1.34,5.39],[x+1.14,1.34,6.44],[x+1.14,4.5,6.44],...i?[]:[[19,4.5,6.44]]],.5);
  let z=i?5:-5;
  pipe('B50'+(i+1),'Bank '+(i?'B':'A')+' transfer','Delivery header','BK-501'+(i?'B':'A'),'Hydrogen','transfer',[...i?[]:[[19,4.5,6.44]],[19,4.5,z],[19,3.19,z],[19.69,3.19,z]],.5)
 }
 link('S502','Customer supply','Delivery header','FT-502','Hydrogen','sold',[[19,4.5,6.44],[19,4.5,11.64],[19,1.1,11.64],[21.99,1.1,11.64]]);
 link('S503','Metered delivery','FT-502','Customer','Hydrogen','sold',[[26.01,1.1,11.64],[30,1.1,11.64]]);
 for(let i=0;i<2;i++){
  let pts=[[3.05,1,-14.6-i*1.8],[5+i*.8,1,-14.6-i*1.8],[5+i*.8,1,-2+i*3],[5+i*.8,4.25+i*.45,-2+i*3],[-13.44,4.25+i*.45,-2+i*3]];
  link('C60'+(i+1),i?'Warm return':'Cold supply',i?'Train manifold':'HX-601',i?'HX-601':'Train manifold','Cooling','cool',i?pts.reverse():pts)
 }
 return {units,links,items,base,colors,bends,junctions}
}
