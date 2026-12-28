export const solve=p=>{const {grid,marg,cop,eta,gas}=p;const {log,exp,sqrt,min,max}=Math;
const boiler=100*gas/eta;
const electric=grid/0.98;
const pump=grid/cop;
const delta=boiler-marg/cop;
const cut=boiler*cop;
const saving=boiler-pump;
return {boiler,electric,pump,delta,cut,saving}}