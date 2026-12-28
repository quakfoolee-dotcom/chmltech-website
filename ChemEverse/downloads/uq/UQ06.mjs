export function solve([t,k,d,b,s]) {
 const x=d*Math.exp(-k*t), y=x+b, dk=-Math.log1p(b/x)/t, kh=k+dk
 return [x,y,kh,100*dk/k,t*x,100*s/(t*x*k)]
}
export const axes=[[0,4,1],[0,5,4],[0,5,2],[0,3,3],[1,2,3]]
export const data=[['Time_min','Excess_K'],[0,48],[8,24],[16,15]]
