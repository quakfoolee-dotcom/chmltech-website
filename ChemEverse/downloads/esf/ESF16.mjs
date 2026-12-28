export const solve=p=>{const {hours,load,base,slope,week}=p;const {log,exp,sqrt,min,max}=Math;
const lo=base+slope*load;
const hi=base+slope*1000;
const heat=(hours*load+(8000-hours)*1000)/1000;
const fuel=(hours*lo+(8000-hours)*hi)/1000;
const eff=100*heat/fuel;
const naive=100*(hours*load/lo+(8000-hours)*1000/hi)/8000;
const forecast=168*base/1000+slope*week;
const gap=forecast-125;
return {lo,hi,heat,fuel,eff,naive,forecast,gap}}