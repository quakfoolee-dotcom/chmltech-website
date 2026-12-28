export function solve([D,s,c,x,r]) {
 const m=-Math.log(r)/D,u=s*Math.hypot(Math.SQRT1_2,Math.SQRT2*(x-c)/D)
 return [8.314*Math.SQRT2*s/D,-8.314*m,-4-m*c,-4+m*(x-c),u,Math.exp(1.96*u)]
}
export const axes=[[0, 0, 1], [0, 1, 4], [3, 5, 0], [2, 2, 4], [3, 3, 4]]
export const data=[["Reciprocal span (1)", "Log-rate SD (1)", "Design center (1)", "Prediction point (1)", "Hot/cold rate ratio (1)", "Energy SE (kJ/mol)", "Fitted energy (kJ/mol)", "Log prefactor (1)", "Predicted log rate (1)", "Mean log-rate SE (1)", "95% factor (1)"]]
const base=[0.2, 0.1, 3.0, 3.2, 4.0]
for (let j=0;j<=40;j++) {
 const p=[...base]
 p[0]=Number((0.1+j*0.01).toFixed(8))
 data.push([...p,...solve(p)])
}
