export function solve([a,b,s,t]){const v=s*s+t*t,p=s*s/v;
 return [a+(b-a)*p,s===t?(a+b)/2:s<t?a:b,Math.sqrt(a*b),s*t/Math.sqrt(v),100*p,Math.abs(a-b)/Math.sqrt(v)]}
export const axes=[[1,0,3],[2,4,3],[1,5,2],[3,3,2],[0,2,1]]
export const data=[['analyzer','concentration_mg_L','sd_mg_L'],[1,10,1],[2,16,2]]
