export const solve=p=>{const {pr,hot,air,ec,et}=p;const {log,exp,sqrt,min,max}=Math;
const r=pr**(2/7);
const tout=air*(1+(r-1)*100/ec);
const exhaust=hot*(1-et/100*(1-1/r));
const compression=1.005*(tout-air);
const gross=1.005*(hot-exhaust);
const net=gross-compression;
const input=1.005*(hot-tout);
const eff=100*net/input;
const opt=(hot*ec*et/(air*10000))**1.75;
return {r,tout,exhaust,compression,gross,net,input,eff,opt}}