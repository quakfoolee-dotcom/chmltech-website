export const axes=[
 [
  0,
  0,
  1
 ],
 [
  0,
  2,
  2
 ],
 [
  0,
  0,
  2
 ],
 [
  0,
  3,
  4
 ],
 [
  1,
  5,
  3
 ]
];
export function solve([t,g,k,A,C]){
const d=k-g,r=Math.exp(-k*t),f=x=>Math.abs(d)<1e-10?A*k*x*Math.exp(-k*x):A*k*Math.exp(-g*x)*(-Math.expm1(-d*x))/d
const tp=Math.abs(d)<1e-10?1/k:Math.log1p(d/g)/d
return [f(t),A*C*k*r,A*C*r,Math.max(0,C*(A*(1-r)-f(t))),tp,f(tp)]
}
export const data=[
 [
  "Elapsed time (min)",
  "Observed rise (K)"
 ],
 [
  2,
  3.47
 ],
 [
  4,
  5.9
 ],
 [
  6,
  7.75
 ],
 [
  8,
  8.78
 ],
 [
  10,
  9.52
 ],
 [
  12,
  9.92
 ],
 [
  14,
  10.01
 ],
 [
  16,
  9.86
 ],
 [
  18,
  9.71
 ],
 [
  20,
  9.28
 ]
]
