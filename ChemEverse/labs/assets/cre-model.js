// Fictional A → B, constant density, no material property database.
const CRE=(()=>{
const defaults=n=>({C:1,k:.1,T:300,E:40,order:1,V:10,Q:1,N:3,route:'Series',ratio:1,bypass:0,dead:0,L:10,D:40,disp:.01,Tc:295,UA:2,heat:80,cp:4})
const rate=(p,T=p.T)=>p.k*Math.exp(p.E/.008314*(1/300-1/T))
const volume=p=>1000*p.L*Math.PI*(p.D/2000)**2
const sizes=p=>Array.from({length:p.N},(_,i)=>p.V*(1-p.dead)*(i?1:p.ratio)/(p.N-1+p.ratio))
function batch(p,t,C=p.C){
 const kt=rate(p)*t
 return p.order===0?Math.max(0,C-kt):p.order===1?C*Math.exp(-kt):C/(1+C*kt)
}
function bank(p,stages){
 const series=p.route==='Series',q=p.Q*(1-p.bypass)/(series?1:p.N)
 let c=p.C
 const vs=sizes(p),a=stages||vs.map(v=>c=(series?c:p.C)/(1+rate(p)*v/q))
 c=p.bypass*p.C+(1-p.bypass)*(series?a.at(-1):a.reduce((x,y)=>x+y,0)/p.N)
 return {c,stages:a,x:1-c/p.C,volumes:vs}
}
function profile(p,z){
 const tau=volume(p)/p.Q,Da=rate(p)*tau
 if(!p.disp)return p.C*Math.exp(-Da*z)
 const Pe=p.L**2/(tau*p.disp),a=Math.sqrt(1+4*Da/Pe),r=(a-1)/(a+1)
 return p.C*2/(1+a)*Math.exp(-2*Da*z/(1+a))*(1+r*Math.exp(-Pe*a*(1-z)))/(1-r*r*Math.exp(-Pe*a))
}
function duties(p,T){
 const k=rate(p,T),c=p.C/(1+k*p.V/p.Q)
 return {temp:T,c,gen:p.heat*p.V*k*c,rem:p.cp*p.Q*(T-p.T)+p.UA*(T-p.Tc)}
}
function steady(p){
 const gap=T=>{let v=duties(p,T);return v.gen-v.rem}
 let roots=[],lo=Math.min(p.T,p.Tc)-1,hi=Math.max(p.T,p.Tc)+p.heat*p.C/p.cp+1
 for(let t=lo;t<hi;t+=.1){
  if(gap(t)*gap(t+.1)>0)continue
  let a=t,b=t+.1
  for(let j=0;j<44;j++){let m=(a+b)/2;if(gap(a)*gap(m)<=0)b=m;else a=m}
  if(roots.length&&Math.abs(roots.at(-1).temp-a)<1e-5)continue
  let o=duties(p,a),k=rate(p,a),d=k*p.E/(.008314*a*a)*o.c,h=p.heat/p.cp,f=p.Q/p.V,u=p.UA/p.cp/p.V
  const trace=-2*f-k-u+h*d,det=(f+k)*(f+u)-f*h*d
  roots.push({...o,trace,det,stable:trace<0&&det>0})
 }
 return roots
}
function predict(n,p,t=0){
 if(n===26)return bank(p)
 if(n===28){let v=advance(n,p,initial(n,p),t);return {...v,x:1-v.c/p.C}}
 let c=n===25?batch(p,t):profile(p,1)
 return {c,x:1-c/p.C,...(n===27?{stages:[.25,.5,.75,1].map(z=>profile(p,z))}:{})}
}
function initial(n,p){return {c:p.C,temp:n===28?(p.startT??300):p.T,t:0,stages:Array(n===26?p.N:n===27?4:0).fill(p.C)}}
function rk(a,h,fn){
 const offset=(v,k)=>a.map((x,i)=>x+v[i]*k)
 let b=fn(a),c=fn(offset(b,h/2)),d=fn(offset(c,h/2)),e=fn(offset(d,h))
 return a.map((x,i)=>x+h*(b[i]+2*c[i]+2*d[i]+e[i])/6)
}
function advance(n,p,s,dt){
 let out={...s,t:s.t+dt},k=rate(p)
 if(n===25)out.c=batch(p,dt,s.c)
 if(n===26){
  let vs=sizes(p),series=p.route==='Series',q=p.Q*(1-p.bypass)/(series?1:p.N)
  let a=s.stages.length===p.N?s.stages.slice():Array(p.N).fill(p.C)
  const steps=Math.max(1,Math.ceil(dt*(k+q/Math.min(...vs))/.15))
  for(let j=0;j<steps;j++)a=rk(a,dt/steps,v=>v.map((x,i)=>q/vs[i]*((series&&i?v[i-1]:p.C)-x)-k*x))
  Object.assign(out,bank(p,a))
 }
 if(n===27){
  // Implicit conservative upwind flux on equal-volume cells, zero diffusive exit flux.
  const m=160,b=p.Q/volume(p)*m,d=p.disp*(m/p.L)**2,h=dt/Math.max(1,Math.ceil(dt/.02))
  let a=s.cells?.slice()||Array(m).fill(p.C),u=[],v=[]
  for(let step=0;step<Math.max(1,Math.ceil(dt/.02));step++){
   for(let i=0;i<m;i++){
    let back=i?h*(b+d):0,front=i===m-1?0:h*d
    let den=1+h*k+back+front+(i?0:h*b)-back*(u[i-1]||0)
    u[i]=front/den;v[i]=(a[i]+(i?back*v[i-1]:h*b*p.C))/den
   }
   for(let i=m-1;i>=0;i--)a[i]=v[i]+u[i]*(a[i+1]||0)
  }
  out.cells=a;out.c=a.at(-1);out.stages=[40,80,120,160].map(i=>a[i-1])
 }
 if(n===28){
  const f=p.Q/p.V,u=p.UA/(p.cp*p.V)
  let time=dt,v=[s.c,s.temp],steps=0
  while(time>1e-12){
   const h=Math.min(time,.025,.12/(rate(p,v[1])+f+u))
   v=rk(v,h,([c,T])=>{let r=rate(p,T)*c;return [f*(p.C-c)-r,f*(p.T-T)+p.heat/p.cp*r-u*(T-p.Tc)]})
   time-=h
   if(!v.every(Number.isFinite)||v[1]>420||v[1]<270||v[0]<0||++steps>100000)throw Error('Outside the numerical teaching range. Reduce the disturbance and reset.')
  }
  ;[out.c,out.temp]=v
 }
 out.x=1-out.c/p.C
 return out
}
return {defaults,rate,volume,sizes,batch,profile,bank,duties,steady,predict,initial,advance}
})()
if(typeof module!=='undefined')module.exports=CRE
