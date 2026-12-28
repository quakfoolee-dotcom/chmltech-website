export function solve([D,t,s,n,z]){
 const k=-Math.log(D)/t,r=z*s*Math.sqrt(2/n),w=r/(t*D),L=-Math.log(D+r)/t,U=-Math.log(D-r)/t;
 return [k-w,k+w,L,U,2*k-U,2*k-L]
}
export const axes=[[0,3,2],[3,2,2],[1,3,0],[0,4,3],[4,5,2]]
export const data=[['time_min','sample','blank'],[2,.24,.03],[2,.26,.07]]
