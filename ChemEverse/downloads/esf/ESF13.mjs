export const solve=p=>{const {sink,source,flow,frac,load}=p;const {log,exp,sqrt,min,max}=Math;
const lift=sink-source+20;
const cop=(sink+278.15)*frac/(100*lift);
const available=flow*4.18*10;
const heat=min(load,available*cop/(cop-1));
const power=heat/cop;
const draw=heat-power;
const backup=load-heat;
const needed=load*(1-1/cop)/41.8;
return {lift,cop,available,heat,power,draw,backup,needed}}