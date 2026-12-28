export function solve([t,G,C,P]) {
 const tau=C/G,q=-P*Math.expm1(-t/tau),u=C*q/G
 return [q,P-q,q/G,tau,u,P*t-u]
}
export const axes=[[0, 0, 1], [0, 2, 3], [0, 0, 2], [1, 5, 3], [0, 1, 1]]
export const data=[["Elapsed time (s)", "Conductance (W/K)", "Total capacity (J/K)", "Source power (W)", "Jacket (W)", "Storage (W)", "Rise (K)", "Time constant (s)", "Stored (J)", "Removed (J)"]]
const base=[100.0, 10.0, 600.0, 60.0]
for (let j=0;j<=60;j++) {
 const p=[...base]
 p[0]=Number((0.0+j*5.0).toFixed(8))
 data.push([...p,...solve(p)])
}
