export const solve=p=>{const {load,cool,recover,cop,source,limit}=p;const {log,exp,sqrt,min,max}=Math;
const base=750+cool/3;
const duty=load-recover;
const hp=min(duty,source*cop/(cop-1));
const draw=hp*(1-1/cop);
const full=base+hp/cop+(duty-hp)/0.98;
const electric=base+duty/0.98;
const gap=max(0,full-limit);
const hybrid=min(hp,max(0,limit-base)*cop);
const fuel=(duty-hybrid)/0.8;
const gas=load/0.8;
const hygrid=base+hybrid/cop;
const overload=max(0,base-limit);
return {base,duty,hp,draw,full,electric,gap,hybrid,fuel,gas,hygrid,overload}}