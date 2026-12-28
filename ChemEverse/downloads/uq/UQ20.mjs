export const axes=[[0,1,4],[0,4,4],[2,3,3],[1,2,0],[3,5,2]]
const train=[.1,-.6,.8,-.7,1.3,-1.2,.6,-.4,-1.4,.9,.4,.6,-.9,.5,-.5,.3]
const phi=(t,k)=>-Math.expm1(-k*t)/k
const grid=Array.from({length:291},(_,i)=>train.map((_,j)=>phi(j+1,(10+i)/1000)))
export function calibrate([n,s,d,b,k]){
 let y=train.map((e,i)=>2*phi(i+1,k)+s*e),best=Infinity,Q,K
 for(let i=0;i<grid.length;i++){
  let p=grid[i],xy=0,xx=0
  for(let j=0;j<n;j++){xy+=p[j]*y[j];xx+=p[j]*p[j]}
  let q=xy/xx,r=0
  for(let j=0;j<n;j++)r+=(y[j]-q*p[j])**2
  if(r<best){Q=q;K=(i+10)/1000;best=r}
 }
 return [Q,K,Math.sqrt(best/n),null,.7*Q*phi(12,K),null]
}
export function forecast(sigma){
 const [q,k,,,mean]=calibrate([16,.2,0,0,.1])
 function row(t,f){return [f*phi(t,k),f*q*((1+k*t)*Math.exp(-k*t)-1)/(k*k)]}
 let a=0,b=0,c=0
 for(let t=1;t<=16;t++){
  const [x,y]=row(t,1)
  a+=x*x;b+=x*y;c+=y*y
 }
 const [x,y]=row(12,.7)
 const se=sigma*Math.sqrt((c*x*x-2*b*x*y+a*y*y)/(a*c-b*b))
 const half=1.96*Math.hypot(sigma,se)
 return {mean,se,lower:mean-half,upper:mean+half}
}
// Validation fixture
const test=[.4,-.3,.7,-.5,1.2,-1,.3,-1.4,.2,.6,-.4,.9]
export const data=[['split','time_min','power_fraction','rise_K'],...([train,test].flatMap((seq,s)=>seq.map((e,i)=>[s,i+1,s ? 0.7 : 1,(s?1.4:2)*phi(i+1,.1)+.2*e])))]
export function solve([n,s,d,b,k]){
 const [Q,K,rmse]=calibrate([n,s,d,b,k])
 let rss=0,f,r
 test.forEach((e,j)=>{f=.7*Q*phi(j+1,K);r=1.4*phi(j+1,k*(1+d/100))+b+s*e-f;rss+=r*r})
 return [Q,K,rmse,Math.sqrt(rss/12),f,r]
}
