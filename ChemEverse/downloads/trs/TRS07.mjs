export function solve([t,tau,P,G,b]) {
 const f=-Math.expm1(-t/tau),rise=P*f/G,y=rise+b,a=P/y
 return [a,rise,y,100*(a/G-1),P*f/(y-b),tau*G]
}
export const axes=[[0, 0, 1], [0, 3, 4], [0, 3, 1], [2, 0, 4], [1, 5, 3]]
export const data=[["Record length (s)", "Time constant (s)", "Heater step (W)", "Conductance (W/K)", "Residual baseline (K)", "Apparent UA (W/K)", "True rise (K)", "Measured rise (K)", "Signed error (%)", "Corrected UA (W/K)", "Capacity (J/K)"]]
const base=[120.0, 60.0, 60.0, 15.0, 0.04]
for (let j=0;j<=40;j++) {
 const p=[...base]
 p[0]=Number((20.0+j*5.0).toFixed(8))
 data.push([...p,...solve(p)])
}
