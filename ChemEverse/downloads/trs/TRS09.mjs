export function solve([t,Cc,Cs,Q,k]) {
 const f=-Math.expm1(-k*t),q=Q*k*Math.exp(-k*t),C=Cc+Cs
 return [Q*f/C,Q*f/Cs,C/Cs,q/C,q/Cs,100*f]
}
export const axes=[[0, 0, 1], [1, 2, 2], [0, 3, 1], [0, 1, 4], [2, 4, 3]]
export const data=[["Elapsed time (min)", "Cell capacity (J/K)", "Sample capacity (J/K)", "Total release (J)", "Decay constant (1/min)", "Measured rise (K)", "Sample-only rise (K)", "Inertia factor (1)", "Measured slope (K/min)", "Corrected slope (K/min)", "Released (%)"]]
const base=[10.0, 6.0, 12.0, 360.0, 0.1]
for (let j=0;j<=40;j++) {
 const p=[...base]
 p[0]=Number((0.0+j*0.5).toFixed(8))
 data.push([...p,...solve(p)])
}
