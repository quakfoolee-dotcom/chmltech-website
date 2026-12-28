export const solve=p=>{const {fuel,eta,pipe,rate}=p;const {log,exp,sqrt,min,max}=Math;
const steam=fuel*eta/100;
const stack=fuel-steam;
const loss=steam*pipe/100;
const heat=steam-loss;
const system=100*heat/fuel;
const intensity=fuel/rate;
const service=heat/rate;
return {steam,stack,loss,heat,system,intensity,service}}