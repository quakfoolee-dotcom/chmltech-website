export function solve([t,k,F,C0,T]){
 const N=-F*Math.expm1(-k*t)/k, C=C0+0.5*F*t;
 const Q=40*N, rise=Q/C;
 return [N,Math.max(0,F*t-N),100*N/(60*F),Q,rise,T+rise]
}
export const axes=[[0, 4, 1], [0, 0, 2], [0, 4, 1], [2, 5, 3], [1, 2, 0]]
export const data=[["Time into feed (min)", "Rate coefficient (1/min)", "Molar feed (mol/min)", "Initial capacity (kJ/K)", "Process temperature (°C)", "Residual (mol)", "Reacted (mol)", "Accumulated (% of plan)", "Residual energy (kJ)", "Residual rise (K)", "Conditional endpoint (°C)"]]
for(let i=0;i<=6;i++){const u=[20.0, 0.1, 2.0, 40.0, 25.0];u[0]=0.0+i*10.0;data.push([...u,...solve(u)])}
