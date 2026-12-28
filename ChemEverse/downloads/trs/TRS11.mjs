export function solve([t,q,c,g,h]){
 const C=c+g*t, b=g+h, u=g?Math.log1p(g*t/c)/g:t/c;
 const rise=-q/b*Math.expm1(-b*u);
 return [rise,C,C*rise,Math.max(0,q*t-C*rise),q*Math.exp(-b*u)/C,h*rise]
}
export const axes=[[0, 0, 1], [0, 4, 3], [0, 0, 3], [4, 3, 0], [3, 2, 2]]
export const data=[["Elapsed time (min)", "Heat release (kJ/min)", "Initial capacity (kJ/K)", "Capacity inflow (kJ/(min K))", "Jacket conductance (kJ/(min K))", "Rise (K)", "Capacity (kJ/K)", "Stored heat (kJ)", "Jacket heat (kJ)", "Slope (K/min)", "Jacket duty (kJ/min)"]]
for(let i=0;i<=6;i++){const u=[20.0, 90.0, 100.0, 5.0, 5.0];u[0]=0.0+i*10.0;data.push([...u,...solve(u)])}
