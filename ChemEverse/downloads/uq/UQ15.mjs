export const axes=[[2,3,1],[1,0,2],[0,2,1],[3,4,2],[0,5,2]]
export const data=[['pressure','composition','flux'],...Array.from({length:25},(_,i)=>{let x=i%5/2-1,z=Math.floor(i/5)/2-1;return [x,z,50+2*x+4*z+9*x*z]})]
export function solve([a,b,c,n]){
 let x=a*a/3,z=b*b/3,t=c*c/9,v=x+z+t,u=0
 for(let j=0;j<n;j++)u+=Math.abs(a+c*(2*j/(n-1)-1))
 return [x/v,z/v,t/v,(x+t)/v,u/n,Math.sqrt(v)]
}
