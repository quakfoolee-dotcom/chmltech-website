// Synthetic physical transport, binary equilibrium and constant-volume kinetic tests.
const Engine=(()=>{
const defaults={17:[60,1.5,50,50,0,0],18:[60,300,4,8,0,0,0],19:[.4,2.4,.7,.25,2,0,0],20:[20,305,1,1,45,0,0]}
const limits={17:[[0,240],[.5,3],[20,200],[10,100],[-.2,.2],[0,.1]],18:[[0,300],[100,600],[1,10],[6,10],[0,120],[-.5,.5],[0,.2]],19:[[.05,.95],[1.2,4],[.3,1],[.05,.9],[.5,6],[-.05,.05],[0,.02]],20:[[0,90],[290,330],[.2,2],[1,2],[20,70],[-.05,.05],[0,.02]]}
const axis={17:0,18:0,19:0,20:0}
function valid(n,v,seed){
 if(!Number.isInteger(n)||!limits[n]||!Array.isArray(v)||v.length!==limits[n].length||limits[n].some(([l,h],j)=>!Number.isFinite(v[j])||v[j]<l||v[j]>h)||n===20&&!Number.isInteger(v[3])||!Number.isInteger(seed)||seed<1||seed>999999)throw RangeError('Check the instrument limits and seed.')
}
function probe(t,tau,lag){
 const y=Math.exp(-t/tau)
 if(!lag)return y
 if(lag===tau)return y*(1+t/tau)
 const z=t*(lag-tau)/tau/lag
 return Math.abs(z)<.01?y*(1+lag*Math.expm1(z)/(lag-tau)):(tau*y-lag*Math.exp(-t/lag))/(tau-lag)
}
function predict(t,c,k,n){return n===1?c*Math.exp(-k*t):c/(1+c*k*t)}
function make(n,v,seed=301,blind=false){
 valid(n,v,seed)
 let trial=0,state=seed
 const base=v.slice(),hide=x=>blind?'':x,uniform=()=>((state=(Math.imul(1664525,state)+1013904223)>>>0)+.5)/4294967296
 return function next(w=base){
 valid(n,w,seed)
 if(w.some((x,i)=>i>0&&x!==base[i]))throw RangeError('Start a new run after a model change.')
 const [a,b,c,d,e]=w,zero=w.at(-2),noise=w.at(-1),offset=zero+noise*Math.sqrt(-2*Math.log(uniform()))*Math.cos(2*Math.PI*uniform())
 let theory,measured,r
 if(n===17){
 const rate=.12*b*d/c
 theory=-5*Math.expm1(-rate*a);measured=theory+offset
 r={minutes:a,diffusivity:hide(b),thickness:c,area:d,rate:hide(rate),donor:hide(10-theory),deficit:5-measured}
 }else if(n===18){
 const kla=.02*(b/300)**1.2*Math.sqrt(c/4),actual=d-(d-1)*Math.exp(-a*kla)
 theory=d-(d-1)*probe(a,1/kla,e);measured=theory+offset
 r={seconds:a,rpm:b,gas:c,saturation:d,lag:hide(e),kla:hide(kla),actual:hide(actual),deficit:d-measured}
 }else if(n===19){
 const ystar=a*b/(1+(b-1)*a),drive=ystar-d
 theory=d+c*drive;measured=theory+offset
 r={x:a,alpha:b,efficiency:hide(c),yin:d,reflux:e,ystar,yop:(e*a+.95)/(e+1),drive,observed:Math.abs(drive)>=1e-6&&measured>=0&&measured<=1?(measured-d)/drive:''}
 }else{
 const k=.03*Math.exp(1000*e/8.314*(1/300-1/b))
 theory=predict(a,c,k,d);measured=theory+offset
 r={minutes:a,temp:b,initial:c,order:hide(d),activation:hide(e),k:hide(k),conversion:100*(1-measured/c),series:'manual'}
 }
 return {trial:++trial,...r,zero:hide(zero),noise,measured,theory:hide(theory),residual:hide(measured-theory),units:({17:'mol/m³',18:'mg/L',19:'fraction',20:'mol/L'})[n]}
 }
}
function batch(n,v,seed=301,blind=false){
 let next=make(n,v,seed,blind)
 if(n!==20)return Array.from({length:({17:49,18:61,19:19})[n]},(_,j)=>next([n===19?(j+1)/20:5*j,...v.slice(1)]))
 let out=[],temps=[v[1],...[290,330,310].filter(t=>t!==v[1]).slice(0,2),v[1]]
 for(let i=0;i<4;i++){
  let w=v.slice();w[1]=temps[i];if(i===3)w[2]=v[2]>=1 ? .5:2
  let read=i?make(n,w,(seed-1+104729*i)%999999+1,blind):next
  for(let j=0;j<=90;j++){w[0]=j;out.push({...read(w),series:['train','temp2','temp3','test'][i],trial:out.length+1})}
 }
 return out
}
function fit(p){
 if(p.length<2||new Set(p.map(t=>t[0])).size<2)return null
 const avg=k=>p.reduce((s,t)=>s+t[k],0)/p.length
 let x=avg(0),y=avg(1),xx=0,xy=0
 for(let [u,v] of p){xx+=(u-x)**2;xy+=(u-x)*(v-y)}
 let m=xy/xx,b=y-m*x,ss=p.reduce((s,[u,v])=>s+(v-b-m*u)**2,0)
 return {m,b,se:p.length>2?Math.sqrt(ss/(p.length-2)/xx):null}
}
function rmse(rows,n,k){return Math.sqrt(rows.reduce((s,r)=>s+(r.measured-predict(r.minutes,r.initial,k,n))**2,0)/rows.length)}
function kinetics(rows,n){
 if(!rows.some(r=>r.minutes>0))return null
 // Screen the entire interval including both boundaries before local refinement.
 let best=0,err=rmse(rows,n,0)
 for(let j=1;j<=100;j++){let e=rmse(rows,n,j/100);if(e<err){best=j/100;err=e}}
 let l=Math.max(0,best-.01),h=Math.min(1,best+.01)
 for(let j=0;j<88;j++){
  let p=(2*l+h)/3,q=(2*h+l)/3
  if(rmse(rows,n,p)<rmse(rows,n,q))h=q;else l=p
 }
 return rmse(rows,n,(l+h)/2)<err?(l+h)/2:best
}
function stages(alpha,R){
 const steps=[],op=x=>(R*x+.95)/(R+1),eq=x=>alpha*x/(1+(alpha-1)*x)
 let y=.95,x=.95,pinch=null
 if(eq(.5)<=op(.5)+1e-12){
  let a=.5,b=.95
  for(let i=0;i<55;i++){let m=(a+b)/2;if(eq(m)>op(m))b=m;else a=m}
  pinch=(a+b)/2
 }
 for(let i=0;i<200;i++){
  let next=y/(alpha-(alpha-1)*y)
  if(x-next<1e-11)break
  steps.push({x:next,y,op:op(next)})
  if(next<=.5&&pinch===null)break
  y=op(next);x=next
 }
 return {steps,reached:pinch===null&&steps.at(-1)?.x<=.5,pinch}
}
function tests(){
 let t=[],test=(s,a,b)=>t.push([s,a,b,typeof b==='number'?Math.abs(a-b)<1e-7*Math.max(1,Math.abs(b)):a===b])
 const de=n=>make(n,defaults[n])(),batch0=n=>batch(n,defaults[n])
 let w=de(17),g=de(18),y=de(19),k=de(20)
 test('Decay rate (1/min)',w.rate,.18);test('Conservation',w.measured+w.donor,10);test('Initial receiver',batch0(17)[0].measured,0)
 test('Oxygen transfer (1/s)',g.kla,.02);test('Equal time scales',probe(50,50,50),2/Math.E);test('Initial oxygen',batch0(18)[0].measured,1)
 test('Equilibrium',y.ystar,.96/1.56);test('Efficiency recovery',y.observed,.7);test('Operating line',y.yop,1.75/3)
 test('Low reflux pinch',stages(1.2,.5).pinch!==null,true)
 test("Target pinch",stages(4,.5).pinch,.5)
 test('First-order half-life',predict(Math.log(2)/.03,1,.03,1),.5);test('Second-order half-life',predict(1/.06,2,.03,2),1)
 test('Temperature dependence',k.k>.03,true);test('Withheld test excluded',kinetics(batch0(20).slice(0,91),1),k.k)
 for(let i=17;i<=20;i++){
 test('LAB'+i+' replay',JSON.stringify(batch0(i))===JSON.stringify(batch0(i)),true)
 test('LAB'+i+' challenge mask',batch(i,defaults[i],301,true).every(r=>r.theory===''&&r.residual===''),true)
 }
 return t
}
return {defaults,limits,axis,make,batch,tests,fit,kinetics,rmse,probe,stages,predict}
})()
if(typeof module!=='undefined')module.exports=Engine
