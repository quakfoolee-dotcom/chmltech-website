export const axes=[[2,0,0],[0,4,2],[2,5,0],[3,1,0],[3,2,2]]
function times(n,m,h){let seed=78263;return Array.from({length:n},(_,i)=>{let u=(seed=16807*seed%2147483647)/2147483647;return [m-h+2*h*u,m-h+2*h*(i+u)/n]})}
export const data=[['mc_min','lhs_min','mc_mgL','lhs_mgL'],...times(80,4,2).map(([x,y])=>[x,y,100*Math.exp(-x/2),100*Math.exp(-y/2)])]
export function solve([k,m,h,n,f]){
 let x=k*h,c=f*Math.exp(-k*m),M=c*Math.sinh(x)/x,s=Math.sqrt(c*c*Math.sinh(2*x)/(2*x)-M*M),a=0,b=0
 for(let [t,u] of times(n,m,h)){a+=f*Math.exp(-k*t);b+=f*Math.exp(-k*u)}
 return [M,a/n,b/n,x*c/Math.sqrt(3),s,M-c]
}
