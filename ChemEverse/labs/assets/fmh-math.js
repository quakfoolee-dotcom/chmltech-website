// FMH experiments. Quantities in column headings, SI inside the balances.
const Engine=(()=>{
const {sqrt,log10,PI,abs,min,max}=Math
const defaults={9:[12,15,2,.01,0,0],10:[6,.5,1,30,2,0,0],11:[35,3000,3,.003,0,0],12:[.3,.7,.4,.5,0,0]}
const limits={9:[[.5,30],[10,25],[.5,4],[0,.1],[-100,100],[0,25]],10:[[1,20],[.3,.75],[1,3],[10,90],[-10,10],[-50,50],[0,10]],11:[[5,65],[2400,3600],[0,8],[.001,.006],[-10,10],[0,3]],12:[[.01,1.2],[.3,2],[.35,.55],[.2,1],[-500,500],[0,100]]}
function valid(n,v,seed){
 if(!limits[n]||!Array.isArray(v)||v.length!==limits[n].length||limits[n].some(([lo,hi],i)=>!Number.isFinite(v[i])||v[i]<lo||v[i]>hi)||n===10&&!Number.isInteger(v[2])||!Number.isInteger(seed)||seed<1||seed>999999)throw RangeError('Check the instrument limits and seed.')
}
function pipe(flow,bore,span,rough,rho=998,mu=.001){
 const d=bore/1000,speed=4*flow/60000/(PI*d*d),re=rho*speed*d/mu,rr=rough/bore
 const lam=64/re,t=min(1,max(0,(re-2300)/1700)),w=t*t*(3-2*t)
 let f=.03
 for(let j=0;j<24;j++)f=1/(-2*log10(rr/3.7+2.51/(re*sqrt(f))))**2
 const ha=1/(-1.8*log10((rr/3.7)**1.11+6.9/re))**2
 const factor=lam+w*(ha-lam),colebrook=lam+w*(f-lam),scale=span/d*rho*speed*speed/2
 return {speed,re,factor,colebrook,scale,dp:scale*factor}
}
function bed(diameter,voidage,height){
 let d=diameter/1000,e=voidage
 let a=150*1.8e-5*(1-e)**2/(e**3*d*d),b=1.75*1.2*(1-e)/(e**3*d)
 let w=(2500-1.2)*(1-e)*9.81
 return {a,b,weight:w*height,umf:2*w/(a+sqrt(a*a+4*b*w))}
}
function make(n,v,seed=301,blind=false){
 valid(n,v,seed)
 const base=v.slice(),hide=x=>blind?'':x
 let state=seed,trial=0
 const uniform=()=>((state=(Math.imul(1664525,state)+1013904223)>>>0)+.5)/4294967296
 return function next(w=v){
 valid(n,w,seed)
 if(w.some((x,i)=>i>0&&!(n===10&&(i===2||i===3))&&x!==base[i]))throw RangeError('Start a new run after a model change.')
 const gaussian=sqrt(-2*Math.log(uniform()))*Math.cos(2*PI*uniform())
 let [x,y,z,t,u,s,j]=w,r={},measured,theory
 if(n===9){
  let {speed,re,factor,colebrook,scale,dp}=pipe(x,y,z,t)
  theory=dp;measured=dp+u+s*gaussian
  r={flow:x,bore:y,span:z,rough:hide(t),zero:hide(u),noise:s,speed,re,factor:hide(factor),colebrook:hide(colebrook),observed:measured>0?measured/scale:''}
 }else if(n===10){
  let nominal=['',.98,.61,''][z],ideal=z===3?null:PI*(.025*y)**2/4*sqrt(2*x/(1-y**4))*60000
  let indicated=z===3?2.2*x:nominal*ideal,flow=indicated*(1+u/100)
  theory=flow*t/60;measured=theory+(s+j*gaussian)/1000
  const ref=measured>0?measured*60/t:''
  r={load:x,beta:y,meter:z,seconds:t,bias:hide(u),zero:hide(s),noise:j,indicated,flow:hide(flow),reference:ref,cd:z===3||ref===''?'':ref/ideal,nominal,error:ref===''?'':indicated-ref}
 }else if(n===11){
  let ratio=y/3000,head=24*ratio**2-.003*x*x,system=z+t*x*x,hydraulic=1000*9.81*x/60000*head
  let eta=.78-.00024*(x/ratio-38)**2
  theory=hydraulic/eta;measured=theory*(1+u/100)+s*gaussian
  r={flow:x,rpm:y,lift:z,k:t,bias:hide(u),noise:s,head,system,hydraulic,efficiency:measured>0?100*hydraulic/measured:'',free:sqrt((24*ratio**2-z)/(.003+t)),bep:38*ratio}
 }else{
  let {a,b,weight,umf}=bed(y,z,t),fixed=t*x*(a+b*x)
  theory=min(weight,fixed);measured=theory+u+s*gaussian
  r={velocity:x,diameter:hide(y),voidage:z,height:t,zero:hide(u),noise:s,fixed:hide(fixed),weight,umf:hide(umf)}
 }
 return {trial:++trial,...r,measured,theory:hide(theory),residual:hide(measured-theory),units:({9:'Pa',10:'kg',11:'W',12:'Pa'})[n]}
 }}
function batch(n,v,seed=301,blind=false){
 let read=make(n,v,seed,blind),a=[]
 if(n===10){
 for(let meter of [1,2,3])for(let x of [1,3,6,10,15,20,6])a.push(read([x,v[1],meter,...v.slice(3)]))
 }else{
 let xs=n===9?[.5,1,1.5,2,2.5,3,4,5,6,8,10,12,15,20,25,30]:n===11?Array.from({length:61},(_,i)=>i+5):[.01,...Array.from({length:60},(_,i)=>(i+1)/50)]
 for(let x of xs)a.push(read([x,...v.slice(1)]))
 }
 return a
}
function tests(){
 const t=[],check=(label,a,b)=>t.push([label,a,b,typeof b==='number'?Math.abs(a-b)<=1e-6*Math.max(1,Math.abs(b)):a===b])
 let run=n=>batch(n,defaults[n]),de=n=>make(n,defaults[n])()
 let l=run(9)[0],p=de(9),o=run(10),h=de(11),f=de(12)
 check('Laminar f × Re',l.factor*l.re,64)
 check('12 L/min velocity (m/s)',p.speed,32/(9*PI))
 check('Recovered friction',p.observed,p.factor)
 check('Span proportionality',pipe(12,15,4,.01).dp/p.theory,2)
 check('Venturi apparent Cd',o[2].cd,.9996)
 check('Orifice apparent Cd',o[9].cd,.6222)
 check('Float at index 6',o[16].indicated,13.2)
 check('Float Cd absent',o[16].cd,'')
 check('Pump head at 35',h.head,20.325)
 check('System head at 35',h.system,6.675)
 check('Peak efficiency (%)',run(11)[33].efficiency,78)
 check('Free intersection',h.free,Math.sqrt(3500))
 check('Effective weight (Pa)',f.weight,7353.9684)
 check('Onset (m/s)',f.umf,.35814)
 check('High speed bed drop',run(12).at(-1).measured,f.weight)
 check('Onset independent of depth',bed(.7,.4,1).umf,f.umf)
 for(let n=9;n<=12;n++){
 check('LAB'+String(n).padStart(2,'0')+' seed replay',JSON.stringify(run(n))===JSON.stringify(run(n)),true)
 check('LAB'+String(n).padStart(2,'0')+' blind reference',batch(n,defaults[n],301,true).every(x=>x.theory===''&&x.residual===''),true)
 }
 return t
}
return {defaults,limits,pipe,bed,make,batch,tests}
})()
if(typeof module!=='undefined')module.exports=Engine
