export const axes=[[0,1,1],[3,2,0],[0,4,3],[3,5,2],[1,1,0]]
const z=[-2,-1,-0.5,0.5,1,2]
export const data=[['batch','first_gL','second_gL'],...z.map((v,i)=>[i+1,20+1.5*v-.4,20+1.5*v+.4])]
export function solve([a,d,B,c]){
 let seed=47891,q=[]
 for(let i=0;i<B;i++){
  let m=0
  for(let j=0;j<6;j++){seed=16807*seed%2147483647;m+=z[Math.floor(6*seed/2147483647)]}
  q.push(20+a*m/6)
 }
 q.sort((x,y)=>x-y)
 const quant=p=>{let r=(q.length-1)*p,i=Math.floor(r);return q[i]+(q[i+1]-q[i])*(r-i)}
 let v=1.75*a*a,p=(1-c/100)/2,l=quant(p),u=quant(1-p)
 return [Math.sqrt(v/6),Math.sqrt((v+d*d)/12),l,u,u-l,B*p]
}

// Probability masses for six independent draws from the six empirical means.
// Use twice the coded batch displacement to index integer-valued sums.
const distribution=(()=>{
 let mass=new Map([[0,1]])
 for(let j=0;j<6;j++){
  const next=new Map()
  for(const [sum,count] of mass)for(const q of z)next.set(sum+2*q,(next.get(sum+2*q)||0)+count)
  mass=next
 }
 return [...mass].sort((a,b)=>a[0]-b[0])
})()
export function exact([scale,,,coverage]){
 const order=k=>{for(const [x,n] of distribution){if(k<n)return x/12;k-=n}}
 const r=(6**6-1)*(100-coverage)/200,j=Math.floor(r)
 const half=-scale*(order(j)+(r-j)*(order(j+1)-order(j)))
 return [20-half,20+half,2*half]
}
