export const solve=p=>{const {hot,cap,pinch,feed,target}=p;const {log,exp,sqrt,min,max}=Math;
const econ=4.2*(200-feed);
const top=cap*(hot-200-pinch)/2300;
const bottom=cap*(hot-max(target,feed+pinch))/(2300+econ);
const steam=min(top,bottom);
const mid=hot-350*steam/cap;
const evap=hot-2300*steam/cap;
const stack=evap-econ*steam/cap;
const power=steam*520;
const heat=cap*(hot-stack);
return {econ,top,bottom,steam,mid,evap,stack,power,heat}}