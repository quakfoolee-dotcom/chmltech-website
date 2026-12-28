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
  1
 ],
 [
  0,
  3,
  3
 ],
 [
  2,
  5,
  0
 ]
];
export function solve([s,a,b,n,c]){
const u=s/100,p=a*b/1e4,j=u+(1-u)*p
return [100*j,1e6*j,100*u/j,n*j*c/100,n*p*c/100,j/p]
}
export const data=[[
 "Shared outage (%)",
 "A failure (%)",
 "B failure (%)",
 "Demands per year",
 "Conditional effect (%)",
 "Joint failure (%)",
 "Joint events per million demands",
 "Shared share (%)",
 "Effect frequency (1/y)",
 "Independent estimate (1/y)",
 "Underestimate factor"
]];
for(let i=0;i<=50;i++){
 const p=[
 1,
 5,
 4,
 0.5,
 50
];p[0]=+(0+i*0.1).toFixed(10);data.push([...p,...solve(p)])
}
