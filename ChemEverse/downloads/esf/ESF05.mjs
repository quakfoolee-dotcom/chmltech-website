export const solve=p=>{const {hot,env,load,ratio,eff}=p;const {log,exp,sqrt,min,max}=Math;
const fuel=load*ratio*100/eff;
const heat=load*(1-env/hot);
const use=load*(1-env/360);
const escape=(load*100/eff-load)*(1-env/370);
const burn=fuel-heat-escape;
const transfer=heat-use;
const second=100*use/fuel;
return {fuel,heat,use,escape,burn,transfer,second}}