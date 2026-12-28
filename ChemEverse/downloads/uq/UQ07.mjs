export function solve([truth,k,dt,damping,alpha]){
 let g=0,H=0;
 const ts=[dt,2*dt,3*dt,4*dt];
 for(const t of ts){const f=Math.exp(-k*t),j=-t*f;g+=j*(Math.exp(-truth*t)-f);H+=j*j}
 const rates=[k+g/H,k+g/(H+damping),k+alpha*g]
 return [...rates,...rates.map(q=>ts.reduce((s,t)=>s+0.5*(Math.exp(-q*t)-Math.exp(-truth*t))**2,0))]
}
export const axes=[[1,0,0],[1,1,3],[3,4,2],[2,5,4],[1,2,4]]
export const data=[['time_min','fraction'],...[1,2,3,4].map(t=>[t,Math.exp(-0.35*t)])]
