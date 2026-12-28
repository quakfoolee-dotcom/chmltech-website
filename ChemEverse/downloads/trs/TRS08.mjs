export function solve([w,beta,m,h,b]) {
 const u=Math.min(1,w/10),f=u*(2-u),dt=120*w/beta,Q=m*h*f,a=(Q+b*dt)/m
 return [a,100*f,m*h*beta/600,Q,a-h,dt]
}
export const axes=[[0, 0, 1], [0, 4, 1], [0, 0, 4], [1, 2, 3], [2, 4, 4]]
export const data=[["Half-window (K)", "Ramp (K/min)", "Mass (mg)", "Event magnitude (J/g)", "Baseline residue (mW)", "Apparent event (J/g)", "Fraction captured (%)", "True peak (mW)", "Captured (mJ)", "Signed bias (J/g)", "Duration (s)"]]
const base=[5.0, 10.0, 10.0, 60.0, 0.02]
for (let j=0;j<=32;j++) {
 const p=[...base]
 p[0]=Number((2.0+j*0.5).toFixed(8))
 data.push([...p,...solve(p)])
}
