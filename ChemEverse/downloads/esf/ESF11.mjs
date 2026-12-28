export const solve=p=>{const {split,load,drop,eta,grid}=p;const {log,exp,sqrt,min,max}=Math;
const mix=3200-drop*split/100;
const flow=load/(mix-500);
const turb=flow*split/100;
const valve=flow-turb;
const power=turb*drop*0.96;
const extra=(flow*2700-load)*100/eta;
const saved=power*100/grid-extra;
return {mix,flow,turb,valve,power,extra,saved}}