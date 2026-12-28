export const axes=[[2,2,0],[0,0,1],[3,4,2],[1,1,0],[3,3,0]]
const inputs=[.12,.25,.5,.75,1,1.5,2.5,4],err=[.2,-.6,1.1,-.4,-.8,.6,-1.1,.5]
export const data=[['x','standardized_error','uptake_mg_g'],...inputs.map((x,i)=>[x,err[i],12*x/(1+x)+.45*x+.35*err[i]])]
export function solve([b,s,k,h]){
 let ff=0,fx=0,xx=0,fy=0,xy=0
 inputs.forEach((x,i)=>{let f=k*x/(1+k*x),y=12*x/(1+x)+b*x+s*err[i];ff+=f*f;fx+=f*x;xx+=x*x;fy+=f*y;xy+=x*y})
 let a=fy/ff,rr=xx-fx*fx/ff,B=(xy-fx*a)/rr,A=a-B*fx/ff,g=B*B*rr/(s*s),F=k*h/(1+k*h),y=12*h/(1+h)+b*h
 return [2-g,Math.log(8)-g,B,Math.abs(a*F-y),Math.abs(A*F+B*h-y),g]
}
