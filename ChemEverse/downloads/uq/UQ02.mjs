export function solve([b,p,q,s,r]) {
 const c=70+3*b,d=p+q*b,se=s/Math.sqrt(r)
 return [c-d,c+d,2*d,2*q,se,Math.abs(2*q)/se]
}
export const axes=[[0,2,2],[1,1,0],[2,5,3],[4,5,3],[3,4,4]]
export const data=[['Speed_m_min','Air_m_s','Bond_points'],[8,2,69],[12,2,65],[8,4,67],[12,4,79]]
