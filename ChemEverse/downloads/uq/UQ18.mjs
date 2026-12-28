export const axes=[[0,0,2],[0,3,2],[0,4,1],[4,1,3],[3,4,0]]
export function solve([x,z,r,s,n]){
 const V=t=>4+6*r*t+2.25*t*t,u=V(x),v=V(z),c=4+3*r*(x+z)+2.25*x*z,t=c*c/(u+s*s/n),g=.5*Math.log1p(n*u/(s*s))
 return [g,g/n,Math.sqrt(v),Math.sqrt(v-t),100*t/v,Math.sqrt(u)]
}
export const data=[['candidate','gain_nat','gain_per_run','prior_sd','updated_sd','variance_reduction_pct','candidate_sd'],...Array.from({length:41},(_,i)=>{let x=(i-20)/20;return [x,...solve([x,-.7,.55,1.5,2])]})]
