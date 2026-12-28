export const axes=[
 [
  0,
  0,
  1
 ],
 [
  0,
  1,
  1
 ],
 [
  0,
  0,
  1
 ],
 [
  2,
  3,
  3
 ],
 [
  4,
  5,
  3
 ]
];
export function solve([a,r,b,m,y]){
const v=(a-r*b)**2+b*b*(1-r*r),s=Math.sqrt(v),mu=m*Math.exp(v/2)
return [m*Math.exp(1.6448536269514722*s),s,mu,mu*Math.sqrt(Math.expm1(v)),m*s,Math.log(y/m)/s]
}
export const data=[[
 "Log SD of heat",
 "Correlation",
 "Log SD of capacity",
 "Median rise (K)",
 "Observed rise (K)",
 "Upper 95th percentile (K)",
 "Log SD of rise",
 "Mean rise (K)",
 "Exact SD (K)",
 "Linear SD (K)",
 "Standardized log residual"
]];
for(let i=0;i<=40;i++){
 const p=[
 0.2,
 0,
 0.15,
 20,
 25
];p[0]=+(0.02+i*0.01).toFixed(10);data.push([...p,...solve(p)])
}
