// Four synthetic teaching models. Each batch has an independent, repeatable seed.
const Engine=(()=>{
const defaults={21:[0,8,3,.1,0,0],22:[60,4,2,15,10,0,0],23:[100,.6,3,2,1,0,0],24:[2400,70,20,1,1,1,0,0]}
const limits={21:[[0,60],[3,15],[1,6],[0,.3],[-.01,.01],[0,.01]],22:[[0,300],[1,8],[.5,3],[5,35],[0,30],[-.5,.5],[0,.2]],23:[[50,200],[.2,.8],[-8,8],[.5,4],[.5,3],[-.5,.5],[0,1]],24:[[1800,3000],[50,80],[10,25],[1,2],[1,3],[.4,1.2],[-15,15],[0,.5]]}
const axis={21:0,22:0,23:-1,24:-1}
function valid(n,v,seed){
 if(n===21&&Array.isArray(v)&&v.length===10){
  const [main,fast,dead,lost]=v.slice(6)
  if(!v.every(Number.isFinite)||!((main===0&&fast===0)||(main>=.5&&main<=1.2&&fast>=0&&fast<=.3))||dead<0||dead>.5||!Number.isInteger(lost)||lost<0||lost>5)throw RangeError('Invalid flow or fault setting.')
  v=v.slice(0,6)
 }
 const j=({21:2,22:0,23:6,24:3})[n]
 if(!Number.isInteger(n)||!limits[n]||!Array.isArray(v)||v.length!==limits[n].length||limits[n].some(([lo,hi],i)=>!Number.isFinite(v[i])||v[i]<lo||v[i]>hi)||!Number.isInteger(v[j])||!Number.isInteger(seed)||seed<1||seed>999999)throw RangeError('Check controls and seed.')
}
function pulse(t,tau,n){
 const rate=n/tau
 return rate*(rate*t)**(n-1)*Math.exp(-rate*t)/[1,1,2,6,24,120][n-1]
}
// LAB21. Prescribed-time experiments resize the virtual working volumes.
// The two flow controllers instead hold independent setpoints on a fixed skid.
function hydraulics(v,{pfr=false}={}){
 const [,nominal,count,f,,,m=0,b=0,dead=0,lost=0]=v
 const fixed=m>0,qMain=fixed?m:pfr?1:1-f,qFast=pfr?0:fixed?b:f,total=qMain+qFast
 const bank=fixed?7.2:qMain*nominal,branch=pfr?0:fixed?.05:qFast*.5
 const mainTime=bank*(1-dead)/qMain,fastTime=qFast>0?branch/qFast:0
 const stages=pfr?0:Math.max(1,count-lost),fraction=qFast/total
 return {fixed,qMain,qFast,total,bank,branch,dead,stages,mainTime,fastTime,fraction,
  mean:(1-fraction)*mainTime+fraction*fastTime}
}
function tracer(v,h=hydraulics(v)){
 const t=v[0],k=h.stages/h.mainTime
 const fastSignal=h.fastTime>0?Math.exp(-t/h.fastTime)/h.fastTime:0
 const stages=Array.from({length:h.stages},(_,i)=>pulse(t,(i+1)/k,i+1))
 const main=stages.at(-1)
 return {main,fastSignal,outSignal:(1-h.fraction)*main+h.fraction*fastSignal,
  stageSignals:Array.from({length:v[2]},(_,i)=>stages[Math.floor(i*h.stages/v[2])])}
}

// Erlang CDF, accumulated from the upper terms near t=0 to avoid cancellation.
function stepFraction(x,j){
 let term=1,sum=1
 for(let i=1;i<j;i++){term*=x/i;sum+=term}
 if(x>=1)return 1-Math.exp(-x)*sum
 let tail=0
 for(let i=j;i<=j+20;i++){term*=x/i;tail+=term}
 return Math.exp(-x)*tail
}
// The branch response to a constant inlet is the time integral of its own
// normalized pulse response. Normalize before flow weighting at the mixer.
function stepTracer(v,h=hydraulics(v)){
 const t=v[0],x=t*h.stages/h.mainTime
 const fastSignal=h.fastTime>0?-Math.expm1(-t/h.fastTime):0
 const levels=Array.from({length:h.stages},(_,i)=>stepFraction(x,i+1))
 const main=levels.at(-1)
 return {main,fastSignal,outSignal:(1-h.fraction)*main+h.fraction*fastSignal,
  stageSignals:Array.from({length:v[2]},(_,i)=>levels[Math.floor(i*h.stages/v[2])])}
}
// Convert the same model states used by the recorder to mg/L. All zones
// share a linear colour scale, with saturation for large fast-path peaks.
function cstrFrame(v,h=hydraulics(v),{step=false,dose=1}={}){
 const signal=step?stepTracer(v,h):tracer(v,h)
 const factor=step?dose:dose/h.total
 const reference=step?dose:factor*h.stages/h.mainTime
 const concentrations={stages:signal.stageSignals.map(x=>x*factor),fast:signal.fastSignal*factor,out:signal.outSignal*factor}
 const intensity=x=>Math.max(0,Math.min(1,x/reference))
 const strength={stages:concentrations.stages.map(intensity),fast:intensity(concentrations.fast),out:intensity(concentrations.out)}
 const zones=Array.from({length:v[2]},(_,i)=>1+Math.floor(i*h.stages/v[2]))
 return {signal,concentrations,strength,reference,zones}
}
function gridTime(i){return i<=80?i/40:2+(i-80)/4}
// A Dirac impulse has no finite peak. The virtual recorder reports its
// average over the time cell containing arrival. These cells are bounded by
// adjacent sample midpoints, so their widths are trapezoidal weights.
// Manual time queries inspect the same cells without changing bandwidth.
function plugSample(t,tau){
 const index=Math.floor((tau<=2?tau*40:80+(tau-2)*4)+.5+1e-12)
 const center=gridTime(index)
 const lower=(center+gridTime(index-1))/2,upper=(center+gridTime(index+1))/2
 const width=upper-lower
 return {center,width,density:t>=lower&&t<upper?1/width:0,step:t+1e-12>=tau?1:0}
}
// Scaled complementary error function for x >= 0. The power series is
// accurate near zero. Laplace's continued fraction avoids subtracting
// nearly equal terms in the tail and never forms exp(x²) for large x.
function erfcx(x){
 const sqrtPi=Math.sqrt(Math.PI)
 if(x<1.5){
  let term=x,sum=x
  for(let i=1;i<=36;i++){
   term*=2*x*x/(2*i+1)
   sum+=term
   if(term<=Number.EPSILON*sum)break
  }
  return Math.exp(x*x)-2*sum/sqrtPi
 }
 let tail=0
 for(let k=x>=4?24:x>=2?56:88;k>0;k--)tail=(k/2)/(x+tail)
 return 1/(sqrtPi*(x+tail))
}
// First passage in a uniform drift-diffusion tube with no upstream wall.
// Pe = uL/Dax; mean = tau, variance = 2*tau²/Pe. The pulse is a density
// in 1/min and the unit step is its exact cumulative distribution.
// At z of the active length, tau and Pe both scale by z.
function dispersion(t,tau,pe){
 if(!(Number.isFinite(t)&&Number.isFinite(tau)&&tau>0&&Number.isFinite(pe)&&pe>0))
  throw RangeError('Use finite time, positive transit time and positive Péclet number.')
 if(t<=0)return {density:0,step:0}
 const x=t/tau,k=.5*Math.sqrt(pe/x),a=(x-1)*k,b=(x+1)*k
 const g=Math.exp(-a*a)
 // b²-a²=Pe. Combining factors before evaluation avoids exp(Pe)*erfc(b).
 const correction=.5*g*(erfcx(b)+(x<1?1:-1)*erfcx(Math.abs(a)))
 return {density:g===0?0:g*k/(Math.sqrt(Math.PI)*t),step:Math.max(0,Math.min(1,(x<1?0:1)+correction))}
}
function tracerRecord(v,config,blind,N){
 const [t,,count,,zero,noise]=v,{pfr,step,dose}=config
 const pe=pfr?config.pe:0,comparePe=pe||config.comparePe
 const pulseMass=step?1:dose,feed=step?dose:1
 const h=hydraulics(v,config),tau0=h.mainTime
 const ideal=plugSample(t,tau0),spread=dispersion(t,tau0,comparePe),tube=pe?spread:ideal
 // Matched references have the same main transit time and total feed.
 // They exclude bypass, finite detector bias and noise. Unselected input
 // uses the same 1 mg pulse or 1 mg/L step convention as the station plots.
 const ports={model_s:t*60,PFR_arrival_s:tau0*60,PFR_step_mg_L:tube.step*feed,pe,comparePe,
  ideal_pulse_mg_L:ideal.density*pulseMass/h.total,ideal_step_mg_L:ideal.step*feed,
  dispersed_pulse_mg_L:spread.density*pulseMass/h.total,dispersed_step_mg_L:spread.step*feed,
  cstr_pulse_mg_L:Math.exp(-t/tau0)/tau0*pulseMass/h.total,cstr_step_mg_L:-Math.expm1(-t/tau0)*feed}
 let main,fastSignal=0,theory
 if(pfr){
  main=theory=step?tube.step*feed:tube.density
  if(!pe){
   ports.PFR_bin_min=ideal.center
   ports.PFR_width_min=ideal.width
  }
  for(const pct of [25,50,75,100]){
   const z=pct/100,tau=tau0*z,sample=pct===100?tube:pe?dispersion(t,tau,z*pe):plugSample(t,tau)
   ports['PFR'+pct+'_arrival_s']=tau*60
   ports['PFR'+pct+'_pulse_mg_L']=sample.density*pulseMass/h.total
   ports['PFR'+pct+'_step_mg_L']=sample.step*feed
  }
 }else{
  const impulses=tracer(v,h),levels=stepTracer(v,h)
  main=step?levels.main*feed:impulses.main
  fastSignal=step?levels.fastSignal*feed:impulses.fastSignal
  theory=step?levels.outSignal*feed:impulses.outSignal
  for(let i=0;i<count;i++){
   ports['CSTR'+(i+1)+'_pulse_mg_L']=impulses.stageSignals[i]*pulseMass/h.total
   ports['CSTR'+(i+1)+'_step_mg_L']=levels.stageSignals[i]*feed
  }
 }
 const measured=theory+zero+noise*N()
 const row={reactor:pfr?'PFR':'CSTR',input:step?'Step':'Pulse',dose,unit:step?'mg/L':'1/min',
  minutes:t,tau:blind?'':h.mainTime,tanks:pfr?0:count,fast:blind?'':h.fraction,main:blind?'':main,zero:blind?'':zero,noise}
 if(!blind)Object.assign(row,{flowMode:h.fixed?'Fixed volumes':'Prescribed times',main_L_min:h.qMain,bypass_L_min:h.qFast,total_L_min:h.total,
  bank_L:h.bank,bypass_L:h.branch,fastMean_min:h.fastTime,deadFraction:h.dead,effectiveStages:h.stages,fastSignal,predictedMean_min:h.mean,
  outlet_mg_L:step?measured:measured*dose/h.total},ports)
 return {row,theory,measured}
}
function response(t,du,g,tau,delay){
 const s=Math.max(0,t-delay),k=g*du,a=tau*(3+Math.sqrt(5))/2,b=tau*tau/a
 const level2=k*(1-(a*Math.exp(-s/a)-b*Math.exp(-s/b))/(a-b))
 const level1=2*level2+tau*k*(Math.exp(-s/a)-Math.exp(-s/b))/(a-b)
 return [s?level2:0,s?level1:0,-k*Math.expm1(-s/(3*tau))]
}
function verdict(q){return q-.5>=15?'Accept':q+.5<15?'Reject':'Inconclusive'}
function thermal(v){
 const [rpm,hot,cold,path,resistance,factor,meterBias]=v
 const m=rpm/2400*Math.sqrt(18/(100+350*resistance)),C=4.18*m
 const duty=u=>C*(hot-cold)*u/(u+C)
 const nominal=duty(path===1?.6:.85),q=duty(path===1?.6*factor:.85)
 return {q,nominal,flow:m*(1+meterBias/100),reference:m,head:350*resistance*m*m,hotOut:hot-q/C,coldOut:cold+q/C}
}
function contract(r){return r.path===1&&r.rpm===2400&&r.resistance===1&&r.hot===70&&r.cold===20}
function make(n,v,seed=301,blind=false,config={}){
 valid(n,v,seed)
 const experiment={pfr:false,step:false,dose:1,pe:0,comparePe:20}
 if(n===21&&!blind){
  Object.assign(experiment,config)
  const {pfr,step,dose,pe,comparePe}=experiment
  const validPe=p=>Number.isInteger(p)&&p>=2&&p<=200
  if((pe!==0&&!validPe(pe))||!validPe(comparePe))throw RangeError('Use a Péclet number from 2 to 200.')
  if(typeof pfr!=='boolean'||typeof step!=='boolean'||!Number.isFinite(dose)||dose<.1||dose>10||Math.abs(dose*10-Math.round(dose*10))>1e-9)throw RangeError('Check reactor, input and dose.')
 }
 let trial=0,state=seed
 const base=v.slice(),hide=x=>blind?'':x,U=()=>((state=(Math.imul(1664525,state)+1013904223)>>>0)+.5)/4294967296
 const N=()=>Math.sqrt(-2*Math.log(U()))*Math.cos(2*Math.PI*U())
 return function next(w=base){
 valid(n,w,seed)
 if(w.length!==base.length||w.some((x,i)=>x!==base[i]&&(n===24?i>=5:i!==axis[n])))throw RangeError('Start another run when changing conditions.')
 let [a,b,c,d,e,f,g,h]=w,theory,measured,r
 if(n===21){
 const record=tracerRecord(w,experiment,blind,N)
 r=record.row;measured=record.measured;theory=record.theory
 }else if(n===22){
 let [y,level1,pole]=response(a,b,c,d,e)
 theory=y;measured=y+f+g*N()
 r={seconds:a,stepFlow:b,gain:hide(c),tau:hide(d),delay:e,level1,pole:hide(pole),series:'manual',zero:hide(f),noise:g}
 }else if(n===23){
 const feed=a+d*g*N(),outletA=a*b+c+e*g*N(),outletB=a*(1-b)+e*g*N()
 const imbalance=feed-outletA-outletB,S=d*d+2*e*e
 theory=-c;measured=imbalance+trial*f
 r={feed,split:b,bias:hide(c),uF:d,uO:e,drift:hide(f),scatter:g,outletA,outletB,imbalance,z:imbalance/Math.sqrt(S),dF:-imbalance*d*d/S,dA:imbalance*e*e/S,dB:imbalance*e*e/S}
 }else{
 const {q,...outputs}=thermal(w);theory=q;measured=q+h*N()
 r={rpm:a,hot:b,cold:c,path:d,resistance:e,factor:hide(f),meterBias:hide(g),noise:h,...outputs}
 r.decision=contract(r)?verdict(measured):'Off contract'
 }
 return {trial:++trial,...r,measured,theory:hide(theory),residual:hide(measured-theory),units:r.unit||['1/min','cm','kg/h','kW'][n-21]}
 }
}
function batch(n,v,seed=301,blind=false,config={}){
 const next=make(n,v,seed,blind,config)
 if(n===21)return Array.from({length:313},(_,j)=>next([gridTime(j),...v.slice(1)]))
 if(n===22){
 let test=[0,v[1]>=4?2:6,...v.slice(2)],alt=make(n,test,seed%999999+1,blind)
 return Array.from({length:602},(_,i)=>({...i<301?next([i,...v.slice(1)]):alt([i-301,...test.slice(1)]),trial:i+1,series:i<301?'train':'test'}))
 }
 if(n===23)return Array.from({length:25},()=>next())
 return [2400,1800,3000,2400].flatMap(rpm=>[1,2].map(path=>next([rpm,v[1],v[2],path,...v.slice(4)])))
}
function average(a){return a.length?a.reduce((s,x)=>s+x,0)/a.length:null}
function sorted(a,key){
 const map=new Map()
 for(let r of a){if(!map.has(r[key]))map.set(r[key],[]);map.get(r[key]).push(r.measured)}
 return Array.from(map,([t,v])=>[t,average(v)]).sort((a,b)=>a[0]-b[0])
}
function moments(p){
 if(p.length<2)return null
 const integ=f=>p.slice(1).reduce((s,[t,y],j)=>s+(t-p[j][0])*(y*f(t)+p[j][1]*f(p[j][0]))/2,0)
 const area=integ(()=>1)
 if(area<=1e-12)return {area}
 let mean=integ(t=>t)/area,variance=integ(t=>(t-mean)**2)/area
 return {area,mean,variance,effective:variance>0&&mean>0?mean**2/variance:null}
}
function identify(a){
 const train=a.filter(r=>r.series!=='test'),test=a.filter(r=>r.series==='test'),p=sorted(train,'seconds')
 if(p.length<2||p[0][0]!==0)return null
 let delay=train[0].delay,last=p.at(-1)[1],gain=last/train[0].stepFlow,target=last*(1-1/Math.E)
 if(!(last>0)||p[0][1]>=target)return null
 let j=p.findIndex(([t,y])=>y>=target)
 if(j<1)return null
 let [t0,y0]=p[j-1],[t1,y1]=p[j],cross=t0+(t1-t0)*(target-y0)/(y1-y0),tau=cross-delay
 if(!(tau>0))return null
 const predict=r=>-gain*r.stepFlow*Math.expm1(-Math.max(0,r.seconds-delay)/tau)
 const err=test.map(r=>predict(r)-r.measured)
 return {gain,cross,tau,predict,rmse:test.length?Math.sqrt(average(err.map(e=>e*e))):null}
}
function tests(){
 let t=[],check=(s,x,y)=>t.push([s,x,y,typeof y==='number'?Math.abs(x-y)<1e-7*Math.max(1,Math.abs(y)):x===y])
 const ref=n=>batch(n,defaults[n])
 check('Exponential at origin',pulse(0,8,1),.125);check('Three stages at origin',pulse(0,8,3),0)
 check('Fast path contribution',ref(21)[0].measured,.2)
 const refRig=hydraulics([...defaults[21],.9,.1,0,0])
 check('Flow closure (L/min)',refRig.total,1)
 check('Bank inventory (L)',refRig.bank,7.2)
 check('Nominal mixed mean (min)',refRig.mean,7.25)
 check('Closed bypass signal',tracer([...defaults[21],.9,0,0,0]).fastSignal,0)
 check('Quarter inactive bank (min)',hydraulics([...defaults[21],.9,.1,.25,0]).mainTime,6)
 check('One effective zone',hydraulics([...defaults[21],.9,.1,0,2]).stages,1)
 const tube=batch(21,defaults[21],301,false,{pfr:true})
 check('PFR pulse recovery',moments(sorted(tube,'minutes')).area,1)
 check('PFR arrival (min)',moments(sorted(tube,'minutes')).mean,8)
 check('PFR bypass isolated',tube[0].bypass_L_min,0)
 check('PFR half-length front',plugSample(4,4).step,1)
 check('PFR before front',plugSample(3.975,4).step,0)
 check('Dispersed density at mean (1/min)',dispersion(8,8,20).density,Math.sqrt(20/(4*Math.PI))/8)
 check('Dispersed fraction at mean',dispersion(8,8,20).step,.561606970043946)
 check('Dispersed zero-time step',dispersion(0,8,200).step,0)
 check('Single tank at one mean',stepTracer([8,8,1,0,0,0]).outSignal,1-Math.exp(-1))
 check('Stage 1 step at origin',stepTracer(defaults[21]).stageSignals[0],0)
 check('Trapezoid area',moments([[0,0],[1,1],[2,0]]).area,1)
 check('Zero before delay',response(9,4,2,15,10)[0],0)
 check('Settled tank 1',response(2000,4,2,15,10)[1],16)
 check('Settled tank 2',response(2000,4,2,15,10)[0],8)
 let a=ref(22);check('Held-out sample excluded',identify(a).gain,identify(a.slice(0,301)).gain)
 let b=ref(23)[0];check('Signed closure',b.imbalance,-3);check('Feed correction',b.dF,2)
 check('Adjusted balance',b.imbalance+b.dF-b.dA-b.dB,0)
 let c=ref(24)[0];check('Reference flow',c.reference,.2);check('Head',c.head,14)
 check('Heat balance',(c.hot-c.hotOut)*4.18*c.reference,c.measured)
 check('Lower guard',verdict(14.5),'Inconclusive');check('Upper guard',verdict(15.5),'Accept')
 for(let n=21;n<=24;n++){check('LAB'+n+' repeat',JSON.stringify(ref(n))===JSON.stringify(ref(n)),true);check('LAB'+n+' mask',batch(n,defaults[n],301,true).every(r=>r.theory===''&&r.residual===''),true)}
 return t
}
return {hydraulics,tracer,stepTracer,cstrFrame,plugSample,dispersion,defaults,limits,axis,make,batch,pulse,response,thermal,verdict,contract,average,sorted,moments,identify,tests}
})()
if(typeof module!=='undefined')module.exports=Engine
