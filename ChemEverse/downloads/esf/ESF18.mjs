export const solve=p=>{const {hours,rate,price,cop,capital}=p;const {log,exp,sqrt,min,max}=Math;
const r=rate/100;
const ann=(1-(1+r)**(-15))/r;
const fixed=capital+100/(1+r)**8+12*ann;
const heat=hours*ann;
const level=1000*fixed/heat+price/cop;
const crossing=(65-1000*fixed/heat)*cop;
const npv=(65-level)*heat/1000;
return {r,ann,fixed,heat,level,switch:crossing,npv}}