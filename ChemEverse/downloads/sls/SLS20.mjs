function dose(t,a,j,b){return a*j*Math.log1p(b*t)/(1000*b)}
function fit(){
 let xx=0,xy=0
 for(const [t,a,j,b,c,y] of data.slice(1)){
  const n=dose(t,a,j,b)
  xx+=n*n;xy+=n*Math.log(c*2**.2/y)
 }
 return xy/xx
}
export function solve([t,a,j,b,c]){
 const n=dose(t,a,j,b)
 return [c*2**.2*Math.exp(-k*n),n,1000*n,j/(1+b*t),98*Math.exp(-.004*n),t+1.5]
}
export const data=[["time_h", "area_m2", "initial_flux_L_m2_h", "decay_per_h", "feed_mg_L", "final_mg_L"], [1, 30, 28, 0.2, 200, 129.49036], [1, 30, 28, 0.2, 200, 135.31514], [2, 30, 35, 0.3, 220, 78.48032], [2, 30, 35, 0.3, 220, 76.16087], [3, 40, 28, 0.3, 200, 42.3786], [3, 40, 28, 0.3, 200, 39.51355], [4, 40, 35, 0.2, 220, 12.83033], [4, 40, 35, 0.2, 220, 13.30064], [2.5, 35, 30, 0.25, 210, 57.08614], [2.5, 35, 30, 0.25, 210, 54.08524]]
const k=fit()
export const axes=[[0, 0, 1], [0, 1, 3], [0, 0, 2], [1, 2, 0], [3, 3, 0]]

// Validation fixture
export const validation=[["time_h", "area_m2", "initial_flux_L_m2_h", "decay_per_h", "feed_mg_L", "final_mg_L"], [1.5, 25, 30, 0.2, 180, 104.50164], [3, 50, 32, 0.25, 210, 17.44455], [5, 35, 29, 0.35, 240, 35.2352], [4.5, 45, 35, 0.3, 190, 9.34614], [2, 40, 32, 0.25, 200, 50.0609], [5.5, 30, 28, 0.2, 220, 28.63525]]
export function challenge(){return validation.slice(1).map(r=>solve(r.slice(0,5))[0])}
