export function solve([n,m,t,s]) {
 const w=2*s*s/m, v=t*t+w, se=Math.sqrt(v/n)
 return [se,1.96*se,n/v,n*(120+20*m),100*w/v,t/Math.sqrt(n)]
}
export const axes=[[1,0,2],[0,2,3],[0,1,2],[1,4,3],[0,3,1]]
export const data=[['Lot','Standard_um','New_um'],[1,40,43],[2,42,44],[3,39,43]]
