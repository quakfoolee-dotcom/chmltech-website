export const solve=p=>{const {approach,load,cap,cold,env}=p;const {log,exp,sqrt,min,max}=Math;
const co=cold+load/cap;
const hi=co+approach;
const ho=cold+approach;
const gain=cap*log(co/cold);
const change=cap*log(ho/hi);
const gen=gain+change;
const lost=env*gen;
const ua=load/approach;
return {co,hi,ho,gain,change,gen,lost,ua}}