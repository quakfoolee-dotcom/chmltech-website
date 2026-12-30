// EEF V2, synthetic teaching systems. Standard uncertainties are one standard deviation.
const Engine=(()=>{
const {sqrt,exp,log,cos,PI,abs,hypot}=Math
function random(seed){let z=seed>>>0;return ()=>((z=(Math.imul(z,1664525)+1013904223)>>>0)+.5)/4294967296}
function normal(r){return sqrt(-2*log(r()))*cos(2*PI*r())}
const mean=a=>a.reduce((x,y)=>x+y,0)/a.length
const sd=a=>{let m=mean(a);return a.length<2?null:sqrt(a.reduce((s,v)=>s+(v-m)**2,0)/(a.length-1))}
function fit(a){if(a.length<2)return null
 let x=mean(a.map(r=>r[0])),y=mean(a.map(r=>r[1])),ss=a.reduce((s,r)=>s+(r[0]-x)**2,0)
 if(ss<1e-10)return null
 let gain=a.reduce((s,r)=>s+(r[0]-x)*(r[1]-y),0)/ss,zero=y-gain*x
 let residuals=a.map(([t,m])=>m-zero-gain*t)
 return {gain,zero,residuals,rmse:sqrt(mean(residuals.map(e=>e*e)))}
}
function matrix(v,seed){
 const [q,m,r,k,lo,hi,block]=v
 if(![m,r,lo,hi].every(Number.isInteger)||m<3||m>6||r<1||r>4||m*r>12||lo<2||hi>20||hi-lo<m-1)return []
 let seq=[],rand=random(seed^7517),levels=Array.from({length:m},(_,i)=>Math.round(lo+i*(hi-lo)/(m-1)))
 for(let j=0;j<r;j++){let b=levels.map((flow,i)=>({flow,block:j+1,role:i===Math.floor(m/2)?'check':'train'}))
 if(block)for(let i=b.length-1;i>0;i--){let k=Math.floor(rand()*(i+1));[b[i],b[k]]=[b[k],b[i]]}
 seq.push(...b)}
 if(!block)seq.sort((p,q)=>p.flow-q.flow)
 return seq
}
function safety(v,y,stale=false){
 const [p,L,g,t,r,U,spill]=v,reasons=[]
 if(v.length<7||!v.every(Number.isFinite)||!Number.isFinite(y)||y<20||y>120||p<20||p>120||L<80||L>120||U<0||U>10)reasons.push('Invalid measurement or range')
 if(g!==1)reasons.push('Guard unverified')
 if(t!==1)reasons.push('Trip evidence missing')
 if(r!==1)reasons.push('Record incomplete')
 if(spill!==0)reasons.push('Unresolved spill')
 if(stale||Math.abs(y-p)>1e-9)reasons.push('Stale or suspect indication')
 let margin=L-Math.max(p,y)-U
 if(margin<=1e-9)reasons.push('Insufficient margin')
 return {nominal:L-p,indicated:L-y,margin,decision:reasons.length?'HOLD':'REFER',reason:reasons.join(' • ')||'Refer to the authorized reviewer. No permission to operate.'}
}
function budget(v){
 let [d,m,u,r,f,k]=v
 if(v.length<6||!v.every(Number.isFinite)||d<=0||m<=0||u<0||abs(r)>1||f<0||k<=0)throw RangeError('Invalid covariance or input')
 let q=4.18*m*d,ut=u*sqrt(2*(1-r)),temp=4.18*m*ut,flow=q*f/100,uc=hypot(temp,flow),U=k*uc
 let gap=(.1/k)**2-(f/100)**2,limit=gap<=0?Infinity:ut/sqrt(gap),grid=Math.max(1,(Math.floor(2*limit+1e-10)+1)/2)
 return {q,ut,temp,flow,uc,U,relative:100*U/q,exact:hypot(uc,temp*f/100),limit,grid}}
function draw(v,r){
 let [d,m,u,rho,f]=v,z=normal(r),tin=20+u*z,tout=20+d+u*(rho*z+sqrt(1-rho*rho)*normal(r)),mass=m*(1+f*normal(r)/100)
 return {tin,tout,mass,duty:4.18*mass*(tout-tin)}
}
function monte(v,seed,count=10000){
 budget(v);if(!Number.isInteger(count)||count<2||count>1000000)throw RangeError("Invalid sample size")
 const r=random(seed),a=Array.from({length:count},()=>draw(v,r).duty).sort((x,y)=>x-y),lo=a[0],hi=a[count-1],bin=Array(22).fill(0)
 for(let y of a)bin[Math.min(21,Math.floor((y-lo)/(hi-lo||1)*22))]++
 return {count,nonpositive:a.filter(x=>x<=0).length,mean:mean(a),sd:sd(a),p025:a[Math.floor(.025*count)],p975:a[Math.floor(.975*count)],lo,hi,bin}
}
function series(n,v,seed,settings,blind){
 const rng=random(seed),[noise,bias,drift,lag]=settings
 let j=0,sensor=null
 return function sample(v){
  let [a,b,c,d,e,f,g]=v,record={seconds:j++},actual,expected,other={},units='kPa'
  if(n===1){actual=expected=d*a*a;other={flow:a,k:d}}
  if(n===2){actual=expected=a;other={load:a,limit:b,guard:c,trip:d,records:e,allowance:f,spill:g}}
  if(n===3){actual=c+b*a+d*e;expected=a;other={ref:a,direction:d,role:a===65?'check':'train'}}
  if(n===4){let draw1=draw(v,rng),B=budget(v);actual=draw1.duty;expected=B.q;units='kW';other={rise:a,massSetting:b,probeU:c,correlation:d,flowU:e,coverage:f,uc:B.uc,expanded:B.U,relative:B.relative,tin:draw1.tin,tout:draw1.tout,mass:draw1.mass}}
  if(sensor===null)sensor=lag?actual*.7:actual
  sensor=lag?actual+(sensor-actual)*exp(-1/lag):actual
  let measured=sensor+bias+drift*record.seconds+noise*normal(rng)
  if(n===2)Object.assign(other,safety(v,measured,lag>0||bias!==0||drift!==0||noise>0))
  if(n===3)other.current=4+.16*measured
  return {...record,...other,measured,units,theory:blind?'':expected,residual:blind?'':measured-expected,noise:blind?'':noise,bias:blind?'':bias,drift:blind?'':drift,lag:blind?'':lag}
 }}
function tests(){
 const out=[],check=(title,x,t,tol=1e-8)=>out.push([title,x,t,typeof t==='number'?abs(x-t)<tol:x===t])
 let p=[10,4,3,.03,4,16,1],s=[70,100,1,1,1,4,0],c=[50,1.02,1,1,.3],u=[8,.2,.2,0,1,2],read=(n,v)=>series(n,v,301,[0,0,0,0],false)(v).measured
 check('12 trials, 3 checks',matrix(p,301).filter(x=>x.role==='check').length,3)
 check('Reject 15 trials',matrix([10,5,3,.03,4,16,1],301).length,0)
 check('Square law at 10 L/min',read(1,p),3)
 check('Independent slope',fit([[16,.48],[64,1.92],[256,7.68]]).gain,.03)
 check('Single level rejected',fit([[1,5],[1,6]])===null,true)
 check('97 + 4 at 100',safety([97,...s.slice(1)],97).decision,'HOLD')
 check('Equality at 96 + 4',safety([96,...s.slice(1)],96).decision,'HOLD')
 check('Exact margin at 96',safety([96,...s.slice(1)],96).margin,0)
 check('Negative margin at 97',safety([97,...s.slice(1)],97).margin,-1)
 check('Adjacent valid case',safety([95,...s.slice(1)],95).decision,'REFER')
 check('Lagging indication',safety([100,...s.slice(1)],75,true).decision,'HOLD')
 check('Invalid indication',safety(s,NaN).decision,'HOLD')
 for(let j of [2,3,4,6]){let x=s.slice();x[j]=1-x[j];check(['','','Guard','Trip','Records','','Spill'][j]+' gate',safety(x,70).decision,'HOLD')}
 check('Rising at 50 kPa',read(3,c),52.3);c[3]=-1;check('Falling at 50 kPa',read(3,c),51.7)
 check('Duty at 8 K',budget(u).q,6.688);check('First admissible grid rise',budget(u).grid,6)
 check('Shared error cancels',budget([8,.2,.2,1,1,2]).ut,0)
 check('Monte Carlo SD within 0.01 kW',monte(u,301).sd,budget(u).exact,.01)
 check('Seed replay',read(4,u),read(4,u))
 return out
}
return {mean,sd,fit,matrix,safety,budget,monte,series,tests}
})()
if(typeof module!=='undefined')module.exports=Engine

