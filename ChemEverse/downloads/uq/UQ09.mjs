export function solve([T,h,E,d,s]){
 const R=.008314,k=t=>1e7*Math.exp(-E/(R*t)),g=d/R*(1/T-1/(T+h));
 return [k(T),Math.exp(d/(R*T)),k(T+h),k(T+h)*Math.exp(g),g,g/(Math.SQRT2*s)]
}
export const axes=[[1,4,3],[3,1,0],[1,5,4],[1,3,2],[0,0,2]]
export const data=[['temperature_K','baseline_k_min-1','alternative_k_min-1'],...[0,10,20,30,40].map(h=>[320+h,...solve([320,h,50,5,.05]).slice(2,4)])]
