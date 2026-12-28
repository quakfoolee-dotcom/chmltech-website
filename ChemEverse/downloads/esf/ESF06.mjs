export const solve=p=>{const {air,water,cond,fuel}=p;const {log,exp,sqrt,min,max}=Math;
const oxy=2*(1+air/100);
const nit=3.76*oxy;
const wet=2*18/16+water;
const dryo=100*(oxy-2)/(1+nit+oxy-2);
const hhv=50+2.25*2.44;
const net=(hhv-wet*(1-cond/100)*2.44)/(1+water);
const release=net*fuel*(1+water)/3.6;
const flue=fuel*(1+water+(oxy*32+nit*28)/16);
return {oxy,nit,wet,dryo,hhv,net,release,flue}}