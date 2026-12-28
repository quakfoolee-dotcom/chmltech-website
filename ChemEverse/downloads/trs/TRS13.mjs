export function solve([A,b,k,dt]){
 const B=A*b,x=Math.max(0,1-1/B), n=128,dx=x/n;
 let s=0;
 for(let i=0;i<=n;i++){const w=i===0||i===n?1:i%2?4:2;
  s+=w*Math.exp(-B*i*dx)/(1-i*dx)}
 const t=s*dx/(3*k);
 return [t,100*x,A*k*(1-x)*Math.exp(B*x),A*k,A*x,t/dt]
}
export const axes=[[0, 0, 1], [0, 2, 2], [0, 0, 1], [1, 4, 0], [2, 5, 3]]
export const data=[["Adiabatic span (K)", "Log sensitivity (1/K)", "Initial coefficient (1/min)", "Sampling interval (min)", "Time to peak (min)", "Peak conversion (%)", "Peak rate (K/min)", "Initial rate (K/min)", "Peak rise (K)", "Intervals to peak (1)"]]
for(let i=0;i<=6;i++){const u=[40.0, 0.05, 0.02, 2.0];u[0]=10.0+i*10.0;data.push([...u,...solve(u)])}
