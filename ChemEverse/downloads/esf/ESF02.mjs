export const solve=p=>{const {feed,left,right,sigma,dh}=p;const {log,exp,sqrt,min,max}=Math;
const gap=feed-left-right;
const variance=sigma**2+0.1**2+0.2**2;
const score=gap/sqrt(variance);
const inlet=feed-gap*sigma**2/variance;
const dry=left+gap*0.1**2/variance;
const water=right+gap*0.2**2/variance;
const power=(dry+water)*dh;
const mismatch=gap*dh;
return {gap,var:variance,score,inlet,dry,water,power,mismatch}}