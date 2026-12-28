export function solve([prior,p,y,s,n]){const a=1/(p*p),b=n/(s*s),m=(a*prior+b*y)/(a+b),d=1/Math.sqrt(a+b)
 return [m,d,100*b/(a+b),m-1.96*d,m+1.96*d,Math.hypot(d,s)]}
export const axes=[[2,0,1],[4,2,3],[4,1,1],[0,4,3],[3,5,1]]
export const data=[['check','difference_K'],[1,.1],[2,.6],[3,1],[4,1.5]]
