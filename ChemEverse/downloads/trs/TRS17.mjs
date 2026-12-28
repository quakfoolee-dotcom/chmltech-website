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
  2,
  1
 ],
 [
  2,
  1,
  3
 ],
 [
  2,
  4,
  1
 ]
];
export function solve([n,q,l,k]){
const L=l/1000,w=1000*q,exact=4*w*L*L/(Math.PI**2*k)
const rise=N=>w*(L/N)**2/(4*k*Math.sin(Math.PI/(4*N))**2)
const h=rise(n)
return [h,exact,h-exact,100*(h/exact-1),2*w*L/Math.PI,(4*rise(2*n)-h)/3]
}
export const data=[[
 "Intervals per half",
 "Source peak (kW/m³)",
 "Half-width (mm)",
 "Conductivity (W/m K)",
 "Centre rise (K)",
 "Exact rise (K)",
 "Mesh bias (K)",
 "Relative bias (%)",
 "Wall flux (W/m²)",
 "Refined estimate (K)"
]];
for(let i=0;i<=30;i++){
 const p=[
 8,
 50,
 30,
 1.5
];p[0]=+(2+i*1).toFixed(10);data.push([...p,...solve(p)])
}
