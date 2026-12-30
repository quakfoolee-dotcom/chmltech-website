// Synthetic, repeatable teaching data. All times in seconds unless marked ms.
const Engine=(()=>{
const {abs,PI,sqrt,sin,cos,hypot,atan,round}=Math
const mean=a=>a.length?a.reduce((s,x)=>s+x,0)/a.length:null
function sd(a){let m=mean(a);return a.length<2?null:sqrt(a.reduce((s,x)=>s+(x-m)**2,0)/(a.length-1))}
function random(s){let x=s>>>0;return ()=>((x=(Math.imul(1664525,x)+1013904223)>>>0)+.5)/4294967296}
function normal(r){return sqrt(-2*Math.log(r()))*cos(2*PI*r())}
const range={5:[[1,30],[4,80],[1,10],[0,180],[0,200],[1,15],[0,1]],6:[[95,105],[-2,2],[2,30],[.1,2],[0,1],[-.1,.1]],7:[[0,12],[1,5],[-.05,.3],[15,30],[0,1]],8:[[-1,1],[-1,1],[-6,6],[-5,5],[0,2]]}
const defaults={5:[13,10,5,0,0,1,0],6:[100,.5,6,.6,1,0],7:[6,2,.1,20,0],8:[-1,-1,4,2,0]}
function valid(n,v,s){
 let a=range[n]
 if(!a||!Array.isArray(v)||v.length!==a.length||a.some(([lo,hi],i)=>!Number.isFinite(v[i])||v[i]<lo||v[i]>hi)||!Number.isInteger(s)||s<1||s>999999||n===5&&![v[1],v[5]].every(Number.isInteger)||n===6&&![v[2],v[4]].every(Number.isInteger))throw RangeError('Check values and increments')
}
function signal([source,rate,amplitude,phase,tau,window],t){
 let z=2*PI*source*tau/1000,theta=2*PI*source*t+PI*phase/180
 return {alias:abs(source-round(source/rate)*rate),nyquist:rate/2,delay:(window-1)/(2*rate),gain:1/hypot(1,z),phaseLag:atan(z)*180/PI,raw:20+amplitude*sin(theta),filtered:20+amplitude*sin(theta-atan(z))/hypot(1,z)}
}
function make(n,v,seed=301,blind=false){
 valid(n,v,seed)
 const rng=random(seed),hide=x=>blind?'':x
 let j=0,buf=[],baseline=v.slice()
 return function next(w=v,role='manual'){
 valid(n,w,seed)
 if(w.some((x,i)=>x!==baseline[i]&&!({5:[],6:[4],7:[0],8:[0,1]})[n].includes(i)))throw RangeError('Start a new run after a model or acquisition change')
 const [a,b,c,d,e,f,g]=w
 let r={trial:++j,role},y,ref
 if(n===5){
  let seconds=(j-1)/b,p=signal(w,seconds)
  y=p.filtered+g*normal(rng);ref=p.filtered
  buf.push(y);if(buf.length>f)buf.shift()
  Object.assign(r,{source:hide(a),rate:b,amplitude:c,phase:d,tau:e,window:f,noise:g,seconds,raw:hide(p.raw),filtered:hide(ref),average:buf.length===f?mean(buf):'',alias:hide(p.alias),nyquist:p.nyquist,delay:p.delay})
 }else if(n===6){
  ref=a+b*e+f*(j-1);y=ref+d*normal(rng)
  Object.assign(r,{target:a,delta:hide(b),reps:c,sigma:d,shift:e,drift:hide(f)})
 }else if(n===7){
  ref=d+b*a+c*a*a;y=ref+e*normal(rng)
  Object.assign(r,{load:a,gain:hide(b),curve:hide(c),intercept:hide(d),noise:e,tangent:hide(d+b*a),role:a<6?'train':a>=8?'check':'gap'})
 }else{
  ref=65+6*a+3*b+c*a*b+d*(a*a+b*b);y=ref+e*normal(rng)
  Object.assign(r,{A:a,B:b,c:hide(c),d:hide(d),feed:2+a,rpm:400+100*b,noise:e,role:abs(a)===1&&abs(b)===1?'corner':a===0&&b===0?'centre':'check'})
 }
 return {...r,measured:y,theory:hide(ref),residual:hide(y-ref),units:({5:'kPa',6:'g',7:'°C',8:'%'})[n]}
 }}
function batch(n,v,seed=301,blind=false){
 let next=make(n,v,seed,blind),all=[]
 if(n===5)return Array.from({length:2*v[1]},()=>next(v,'scan'))
 if(n===6)for(let i=0;i<v[2];i++)for(let s of [0,1])all.push(next([...v.slice(0,4),s,v[5]],'fill'))
 if(n===7)for(let x of [0,2,4,4,2,0,8,10,12])all.push(next([x,...v.slice(1)]))
 if(n===8){
  let pairs=[[-1,-1],[1,-1],[-1,1],[1,1]],plan=[...pairs,...pairs,[0,0],[0,0],[0,0]],rng=random(seed^0x9b1)
  for(let i=plan.length-1;i>0;i--){let j=Math.floor(rng()*(i+1));[plan[i],plan[j]]=[plan[j],plan[i]]}
  for(let p of [...plan,[0,1]])all.push(next([...p,...v.slice(2)]))
 }
 return all
}
// Centered least squares. Orthogonalize x² against the constant and x.
function fit(rows,degree=1){
 if(rows.some(r=>!Number.isFinite(r.load)||!Number.isFinite(r.measured)||r.role==='train'&&r.load>=6||r.role==='check'&&r.load<8)||![1,2].includes(degree))return null
 let train=rows.filter(r=>r.role==='train'),x=train.map(r=>r.load),y=train.map(r=>r.measured)
 if(new Set(x).size<=degree)return null
 const dot=(a,b)=>a.reduce((s,u,i)=>s+u*b[i],0)
 let u=mean(x),v=mean(y),z=x.map(t=>t-u),yc=y.map(t=>t-v),q=z.map(t=>t*t),sz=dot(z,z),k=dot(q,z)/sz,h=mean(q),r=q.map((p,i)=>p-k*z[i]-h)
 let c=degree===2?dot(yc,r)/dot(r,r):0,b=dot(z,yc)/sz-c*(k+2*u),a=v-b*u-c*mean(x.map(t=>t*t))
 const predict=t=>a+b*t+c*t*t,errors=rs=>rs.map(p=>p.measured-predict(p.load))
 let e=errors(train),checks=errors(rows.filter(p=>p.role==='check')),sse=dot(e,e)
 return {a,b,c,predict,sse,count:train.length,rmse:sqrt(sse/train.length),check:checks.length?sqrt(dot(checks,checks)/checks.length):null}
}
function effects(rows){
 if(rows.some(r=>!Number.isFinite(r.measured)||![r.A,r.B].every(Number.isFinite)||r.role==='centre'&&(r.A!==0||r.B!==0)||r.role==='corner'&&!(abs(r.A)===1&&abs(r.B)===1)))return null
 let corner=[[-1,-1],[1,-1],[-1,1],[1,1]].map(([x,y])=>rows.filter(r=>r.role==='corner'&&r.A===x&&r.B===y).map(r=>r.measured))
 let centre=rows.filter(r=>r.role==='centre').map(r=>r.measured),means=corner.map(mean),mid=mean(centre)
 if(corner.some(a=>!a.length))return null
 let [a,b,c,d]=means,grand=mean(means),A=(b+d-a-c)/2,B=(c+d-a-b)/2,AB=(a+d-b-c)/2,gap=mid===null?null:grand-mid
 const predict=(x,y)=>mid===null?null:mid+(A*x+B*y+AB*x*y+gap*(x*x+y*y))/2
 return {means,grand,mid,A,B,AB,gap,predict,scatter:sd(centre),counts:corner.map(a=>a.length)}
}
function Phi(z){
 let t=1/(1+.2316419*abs(z)),p=Math.exp(-z*z/2)/sqrt(2*PI)*t*(.319381530+t*(-.356563782+t*(1.781477937+t*(-1.821255978+1.330274429*t))))
 return z<0?p:1-p
}
const power=(delta,sigma,n,groups=1)=>{let z=abs(delta)/sigma*sqrt(n/groups);return Phi(z-1.959963985)+Phi(-z-1.959963985)}
function size(delta,sigma,groups=1){
 if(!delta)return null
 let a=1,b=2;while(power(delta,sigma,b,groups)<.8&&b<1e7)b*=2
 while(a<b){let m=Math.floor((a+b)/2);if(power(delta,sigma,m,groups)<.8)a=m+1;else b=m}
 return a
}
function shifts(rows){
 let stats=[0,1].map(s=>{let a=rows.filter(r=>r.shift===s).map(r=>r.measured);return {n:a.length,m:mean(a),s:sd(a)}})
 let [a,b]=stats,sigma=rows[0]?.sigma
 if(!a.n||!b.n)return {stats}
 let diff=b.m-a.m,se=sigma*sqrt(1/a.n+1/b.n)
 return {stats,diff,se,z:diff/se,low:diff-1.959963985*se,high:diff+1.959963985*se}
}
function spectrum(rows){
 if(rows.length<2)return []
 if(rows.some((r,i)=>!Number.isFinite(r.measured)||!Number.isFinite(r.seconds)||!(r.rate>0)||r.rate!==rows[0].rate||Math.abs(r.seconds-rows[0].seconds-i/r.rate)>1e-8))return []
 let x=rows.map(r=>r.measured),m=mean(x),N=x.length
 return Array.from({length:Math.floor(N/2)+1},(_,k)=>{
 let a=0,b=0;for(let j=0;j<N;j++){let t=2*PI*k*j/N;a+=(x[j]-m)*cos(t);b+=(x[j]-m)*sin(t)}
 return [k*rows[0].rate/N,hypot(a,b)*(k===0||k*2===N?1:2)/N]})
}
function tests(){
 let list=[],t=(msg,a,b)=>list.push([msg,a,b,typeof b==='number'?abs(a-b)<1e-5:a===b])
 let r=i=>batch(i,defaults[i])
 t('13 Hz sampled at 10 Hz',signal(defaults[5],0).alias,3)
 t('Exact Nyquist, zero phase',signal([5,10,5,0,0,1],.3).raw,20)
 t('Amplitude at 3 Hz',spectrum(r(5))[6][1],5)
 t('5 scans at 10 Hz · delay s',signal([13,10,5,0,0,5],0).delay,.2)
 t('Shift groups',r(6).length,12);t('Known σ, two-shift SE',shifts(r(6)).se,.34641016)
 t('80% power vs fixed target',size(.5,.6),12);t('80% power per shift',size(.5,.6,2),23)
 t('Line slope',fit(r(7)).b,2.4);t('Quadratic coefficient',fit(r(7),2).c,.1);t('8 kW quadratic prediction',fit(r(7),2).predict(8),42.4)
 let p=effects(r(8));t('Feed effect',p.A,12);t('Agitation effect',p.B,6);t('Interaction effect',p.AB,8);t('Corner minus centre',p.gap,4);t('Independent prediction',p.predict(0,1),70)
 for(let n of [5,6,7,8]){t('LAB0'+n+' seed replay',JSON.stringify(r(n))===JSON.stringify(r(n)),true);t('LAB0'+n+' challenge masking',batch(n,defaults[n],301,true).every(x=>x.theory===''&&x.residual===''),true)}
 return list
}
return {defaults,mean,sd,make,batch,fit,signal,spectrum,shifts,effects,power,size,tests}
})()
if(typeof module!=='undefined')module.exports=Engine
