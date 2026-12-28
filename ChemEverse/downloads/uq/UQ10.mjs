export function solve([c,h,r,s,z]){
 const base=s/Math.sqrt(2*r),gain=base/h,se=base*Math.hypot(1,(z-c)/h);
 return [base*Math.hypot(1,c/h),gain,-c/Math.hypot(c,h),se,1.96*se,-c*gain*gain]
}
export const axes=[[0,2,1],[1,1,2],[4,4,0],[0,0,3],[0,5,1]]
export const data=[['concentration_mg_L','response_AU','role'],...[.478,.495,.507,.52,.882,.89,.91,.918].map((v,i)=>[i<4?12:16,v,"calibration"]),[10,.27,"independent check"]]
