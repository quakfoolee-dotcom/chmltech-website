export const axes=[[0,1,2],[0,5,1],[0,0,1],[1,4,2],[2,3,3]]
const g=(t,T,l)=>Math.abs(T-l)<1e-8?t/T*Math.exp(-t/T):T*(Math.exp(-t/T)-Math.exp(-t/l))/(T-l)
export function solve([p,l,dt,s]){
 let a=0,b=0,c=0
 for(let i=1;i*dt<=60+1e-8;i++){let x=p*g(i*dt,4,l)/s,y=(1-p)*g(i*dt,20,l)/s;a+=x*x;b+=x*y;c+=y*y}
 let d=Math.max(0,a*c-b*b);a+=.04;c+=.04;let r=a*c-b*b
 return [Math.sqrt(c/r),Math.sqrt(a/r),-b/Math.sqrt(a*c),Math.sqrt((a+c-2*b)/r),.5*Math.log(625*r),d]
}
export const data=[['time_s','h_fast','h_slow','reading_K'],...Array.from({length:30},(_,i)=>{let t=2*i+2,x=.5*g(t,4,3),y=.5*g(t,20,3);return [t,x,y,x*8+y*3+.3*Math.sin(9.6*t)]})]
