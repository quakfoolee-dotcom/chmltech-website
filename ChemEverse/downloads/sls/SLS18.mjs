export function solve([k,b,s,n]){
 const rows=data.slice(1)
 let m=0,K=0,qy=0,qq=0
 for(const [x,y] of rows){
   const z=x-2,q=z*z-15/9
   m+=y/9;K-=z*y/15;qy+=q*y;qq+=q*q
 }
 const B=m+2*K,base=rows.reduce((v,[x,y])=>v+(y-B+K*x)**2,0)
 const diff=9*(b-B-2*(k-K))**2+15*(k-K)**2
 return [(base+diff)/(s*s),diff/(s*s),K,B,100*Math.exp(b-k*n),qy*qy/(qq*s*s)]
}
export const axes=[[0, 0, 1], [1, 1, 0], [0, 1, 2], [3, 4, 0], [2, 0, 1]]
export const data=[["dose_DV", "log_relative_concentration"], [0.0, 0.03], [0.5, -0.37], [1.0, -0.72], [1.5, -1.08], [2.0, -1.45], [2.5, -1.78], [3.0, -2.09], [3.5, -2.39], [4.0, -2.64]]
