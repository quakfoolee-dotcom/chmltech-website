// Reuse deterministic normal innovations across settings, one stream per chain.
const streams=[12345,72007,425379,845121].map(seed=>{
 let x=seed;const draw=()=>((x=(Math.imul(1664525,x)+1013904223)>>>0)+.5)/4294967296
 return Array.from({length:340},()=>{let r=Math.sqrt(-2*Math.log(draw())),q=2*Math.PI*draw();return [r*Math.cos(q),r*Math.sin(q)]})
})
function run(r,n,w,d,rows){
 let total=0,ss=0,W=0,means=[]
 const b=Math.sqrt(1-r*r)
 for(let j=0;j<4;j++){
  let y=d*(2*j-3)/3,sum=0,q=0
  for(let i=0;i<n+w;i++){
   let [u,v]=streams[j][i],x=r*y+b*u
   y=r*x+b*v
   if(i>=w){sum+=y;q+=y*y;if(rows)rows.push([j+1,i-w+1,x,y])}
  }
  total+=sum;ss+=q;means.push(sum/n);W+=(q-sum*sum/n)/(n-1)/4
 }
 const avg=total/(4*n),a=r*r,ess=4*n*(1-a)/(1+a),B=n*means.reduce((s,m)=>s+(m-avg)**2,0)/3
 return [a,ess,1/Math.sqrt(ess),avg,Math.sqrt((ss-4*n*avg*avg)/(4*n-1)),Math.sqrt(((n-1)*W+B)/(n*W))]
}
export function solve([r,n,w,d]){return run(r,Math.round(n),Math.round(w),d)}
export const axes=[[0,4,3],[0,2,1],[0,1,1],[0,5,2],[1,5,3]]
export const data=[['chain','draw','x','y']]
run(.9,100,10,5,data)
