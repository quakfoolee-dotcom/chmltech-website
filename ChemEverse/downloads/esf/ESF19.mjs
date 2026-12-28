export const solve=p=>{const {corr,heat,sigma,cop,spread}=p;const {log,exp,sqrt,min,max}=Math;
const power=heat/cop;
const variance=(sigma**2+spread**2-2*corr*sigma*spread)/10000;
const std=power*sqrt(variance);
const pred=sqrt(std**2+12**2);
const low=power-1.96*pred;
const high=power+1.96*pred;
const z=(440-power)/pred;
return {power,var:variance,std,pred,low,high,z}}