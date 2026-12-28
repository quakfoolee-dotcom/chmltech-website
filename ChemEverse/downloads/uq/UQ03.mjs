export function solve([k,a,c,l,r]) {
 const n=2**(k-1)*r, h=c*l**(k-3),se=4/Math.sqrt(n)
 return [n,h,a+h,a-h,se,Math.hypot(h,se)]
}
export const axes=[[0,2,3],[4,4,0],[4,5,0],[2,3,1],[1,2,2]]
export const data=[['Sign','Low_flux','High_flux'],[1,31,40],[-1,34,37]]
