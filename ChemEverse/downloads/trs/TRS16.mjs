export const axes=[
 [
  0,
  0,
  1
 ],
 [
  0,
  2,
  4
 ],
 [
  0,
  1,
  1
 ],
 [
  0,
  5,
  2
 ],
 [
  1,
  3,
  3
 ]
];
export function solve([x,a,t,b,h]){
const H=b*x**3-a*x,l=(a-3*b*x*x)/t
return [H,l,(h-H)/t,2*a*Math.sqrt(a/(3*b))/3,b*x**4/4-a*x*x/2-h*x,Math.exp(l)]
}
export const data=[[
 "Scaled temperature x",
 "Feedback a",
 "Time scale (min)",
 "Cubic coefficient b",
 "Applied bias h",
 "Required bias",
 "Local exponent (1/min)",
 "Drift (1/min)",
 "Fold magnitude",
 "Potential",
 "Linear gain at 1 min"
]];
for(let i=0;i<=60;i++){
 const p=[
 0.5,
 1,
 4,
 1,
 0
];p[0]=+(-1.5+i*0.05).toFixed(10);data.push([...p,...solve(p)])
}
