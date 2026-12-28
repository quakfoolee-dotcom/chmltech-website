export const solve=p=>{const {temp,oxygen,blow,hw,steam}=p;const {log,exp,sqrt,min,max}=Math;
const excess=21/(21-oxygen);
const gas=0.1*(1+17.2*excess);
const stack=gas*1.12*(temp-25);
const purge=steam*blow/100*(763-hw);
const direct=100*steam*(2778-hw)/5000;
const indirect=100*(5000-stack-purge-100)/5000;
const gap=(indirect-direct)*50;
const fuel=steam*(2778-hw);
return {excess,gas,stack,purge,direct,indirect,gap,fuel}}