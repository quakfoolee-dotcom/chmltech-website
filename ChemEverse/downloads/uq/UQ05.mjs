export function solve([p,n,a,b]) {
 const f=Math.min(n-1,Math.max(1,Math.round(n*p/100))),w=n-f
 const x=a*a/f,y=b*b/w
 return [f,w,1/(x*y),x+y,1/Math.max(x,y),Math.sqrt(Math.max(x,y))]
}
export const axes=[[0,5,2],[0,2,1],[0,5,3],[0,4,3],[0,3,2]]
export const data=[['Film_runs','Wall_runs','D','A','E','Worst_SE'],...Array.from({length:19},(_,i)=>solve([5*(i+1),20,2,1]))]
