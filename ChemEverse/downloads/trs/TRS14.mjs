export function solve([t,G,p,P,C]){
 const f=p/100, tau=f*(1-f)*C/G, m=P*t/C,
 delta=-P*(1-f)/G*Math.expm1(-t/tau),remote=m-f*delta;
 return [m+(1-f)*delta,remote,m,delta,tau,C*(1-f)*remote]
}
export const axes=[[0, 0, 1], [0, 3, 2], [1, 0, 2], [2, 1, 3], [4, 4, 1]]
export const data=[["Source duration (s)", "Exchange (kW/K)", "Local capacity share (%)", "Local source (kW)", "Total capacity (kJ/K)", "Source rise (K)", "Remote rise (K)", "Mean rise (K)", "Contrast (K)", "Exchange time (s)", "Heat transferred (kJ)"]]
for(let i=0;i<=6;i++){const u=[60.0, 1.0, 20.0, 5.0, 100.0];u[0]=0.0+i*20.0;data.push([...u,...solve(u)])}
