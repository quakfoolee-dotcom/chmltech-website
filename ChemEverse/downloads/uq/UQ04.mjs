export function solve([x,y,z,c,s]) {
 const i=x*x,j=y*y,k=z*z,t=i+j+k,u=i*i+j*j+k*k,w=i*j+j*k+k*i
 function se(n,a,b){
   const N=n+c
   return s*Math.sqrt(t/a+w/b+(u-t*t/3)/(a-b)+(a+2*b-2*a*t+N*t*t/3)/(N*(a+2*b)-3*a*a))
 }
 const v=[se(14,10,8),se(12,8,4),se(26,18,12)]
 return [82+4*x+2*y+z-4*i-3*j-2*k+2*x*y,...v,1.96*Math.min(...v),1.96*Math.max(...v)]
}
export const axes=[[0,0,1],[0,1,4],[3,5,4],[1,3,4],[0,2,3]]
export const data=[['Flow','Pressure','Composition','Mean_recovery_pct']]
for(let x=-1;x<=1;x++) for(let y=-1;y<=1;y++) for(let z=-1;z<=1;z++) data.push([x,y,z,solve([x,y,z,1,1])[0]])
