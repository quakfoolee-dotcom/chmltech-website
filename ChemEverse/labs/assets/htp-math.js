// Steady and transient teaching cases. Temperatures in °C, temperature differences in K.
const Engine=(()=>{
const defaults={13:[800,20,1,.005,0,0],14:[30000,5,25,10000,0,0],15:[70,20,.2,.25,1,5,.6,0,0],16:[120,80,5,15,0,0,0]}
const sensor=[[-2,2],[0,1]],limits={13:[[100,1500],[5,50],[.3,5],[0,.02],...sensor],14:[[10000,80000],[1,8],[10,50],[2000,20000],...sensor],15:[[45,85],[10,30],[.05,.5],[.05,.5],[0,1],[0,15],[.2,1.2],...sensor],16:[[0,600],[10,200],[1,15],[1,50],[0,120],...sensor]}
const axis={13:1,14:0,15:2,16:0}
function valid(n,v,seed){
 if(!Object.hasOwn(limits,n)||!Number.isInteger(n)||!Array.isArray(v)||v.length!==limits[n].length||limits[n].some(([lo,hi],i)=>!Number.isFinite(v[i])||v[i]<lo||v[i]>hi)||n===15&&!Number.isInteger(v[4])||!Number.isInteger(seed)||seed<1||seed>999999)throw RangeError('Check the instrument limits and seed.')
}
function lm(a,b){return a>0&&b>0?(a===b?a:(a-b)/Math.log1p((a-b)/b)):''}
function exchanger(thi,tci,hot,cold,counter,loss,ua){
 const ch=4.18*hot,cc=4.18*cold,cmin=Math.min(ch,cc),cr=cmin/Math.max(ch,cc),ntu=ua/cmin
 const m=-Math.expm1(-ntu*(1-cr)),eff=counter?(cr===1?ntu/(1+ntu):m/((1-cr)+cr*m)):-Math.expm1(-ntu*(1+cr))/(1+cr)
 const qh=cmin*eff*(thi-tci),tho=thi-qh/ch,tco=tci+qh/cc,d1=thi-(counter?tco:tci),d2=tho-(counter?tci:tco)
 return {ch,cc,cr,ntu,eff,qh,tho,tco,d1,d2,lmtd:lm(d1,d2),qc:qh*(1-loss/100)}
}
function probe(t,tau,lag){
 const y=Math.exp(-t/tau)
 if(!lag)return y
 if(lag===tau)return y*(1+t/tau)
 // Evaluate close time constants without loss of significance.
 const z=t*(lag-tau)/tau/lag
 return Math.abs(z)<.01?y*(1+lag*Math.expm1(z)/(lag-tau)):(tau*y-lag*Math.exp(-t/lag))/(tau-lag)
}
function make(n,v,seed=301,blind=false){
 valid(n,v,seed)
 let trial=0,state=seed
 const base=v.slice(),hide=x=>blind?'':x,uniform=()=>((state=(Math.imul(1664525,state)+1013904223)>>>0)+.5)/4294967296
 return function next(w=base){
 valid(n,w,seed)
 if(w.some((x,i)=>i!==axis[n]&&x!==base[i]))throw RangeError('Start a new run after a model change.')
 let [a,b,c,d,e,f,g]=w,zero=w.at(-2),noise=w.at(-1),offset=zero+noise*Math.sqrt(-2*Math.log(uniform()))*Math.cos(2*Math.PI*uniform())
 let theory,measured,r
 if(n===13){
 theory=a*(b/1000/c+d);measured=theory+offset
 r={flux:a,thickness:b,k:hide(c),contact:hide(d),resistance:measured/a,apparent:measured>0?a*b/1000/measured:''}
 }else if(n===14){
 let nu=.023*a**.8*b**.4
 theory=d*c/(600*nu);measured=theory+offset
 let h=measured>0?d/measured:''
 r={re:a,pr:b,bore:c,flux:d,h,nu:h===''?'':h*c/600}
 }else if(n===15){
 let {qc,cc,...core}=exchanger(a,b,c,d,e,f,g)
 theory=qc;measured=qc+cc*offset
 let delivered=b+measured/cc
 r={thi:a,tci:b,hot:c,cold:d,counter:e,loss:hide(f),ua:g,...core,delivered,mismatch:measured>0?200*Math.abs(core.qh-measured)/(core.qh+measured):'',gap:core.qh-measured}
 }else{
 let tau=3600*c/b,bi=b*c/(1000*d),solid=20+60*Math.exp(-a/tau)
 theory=20+60*probe(a,tau,e);measured=theory+offset
 r={seconds:a,h:hide(b),length:c,k:d,lag:hide(e),tau:hide(tau),bi:hide(bi),solid:hide(solid),excess:(measured-20)/60}
 }
 return {trial:++trial,...r,zero:hide(zero),noise,measured,theory:hide(theory),residual:hide(measured-theory),units:n===15?'kW':n===16?'°C':'K'}
 }
}
function batch(n,v,seed=301,blind=false){
 const take=make(n,v,seed,blind)
 let [count,start,step,scale]=({13:[10,5,5,1],14:[29,10000,2500,1],15:[46,5,1,100],16:[121,0,5,1]})[n]
 return Array.from({length:count},(_,i)=>{let w=v.slice();w[axis[n]]=(start+i*step)/scale;return take(w)})
}
function tests(){
 let t=[],test=(label,a,b)=>t.push([label,a,b,typeof b==='number'?Math.abs(a-b)<1e-7*Math.max(1,Math.abs(b)):a===b])
 const run=n=>batch(n,defaults[n]),de=n=>make(n,defaults[n])()
 let x=de(13),y=de(14),z=de(15),p=de(16)
 test('Plate drop (K)',x.measured,20);test('Apparent k',x.apparent,.8);test('Area resistance',x.resistance,.025)
 test('No contact',make(13,[800,20,1,0,0,0])().apparent,1)
 test('Film balance',y.h*y.measured,10000);test('Bore conversion',y.nu/y.h,.025/.6)
 test('Re exponent',Math.log(run(14)[4].nu/run(14)[0].nu)/Math.log(2),.8)
 test('Equal terminals',lm(30,30),30);test('Matched rates',exchanger(70,20,.2,.2,1,5,.6).eff,.6/1.436)
 test('Core heat balance',z.qh/z.lmtd,.6);test('Delivery ratio',z.measured/z.qh,.95)
 test('Time constant (s)',p.tau,225);test('Biot',p.bi,.4/15)
 test('Identical time constants',probe(80,80,80),2/Math.E);test('Initial reading',run(16)[0].measured,80)
 for(let i=13;i<=16;i++){
 test('LAB'+i+' replay',JSON.stringify(run(i))===JSON.stringify(run(i)),true)
 test('LAB'+i+' masked reference',batch(i,defaults[i],301,true).every(r=>r.theory===''&&r.residual===''),true)
 }
 return t
}
return {make,batch,axis,tests,defaults,limits,exchanger,lm,probe}
})()
if(typeof module!=='undefined')module.exports=Engine
