export const solve=p=>{const {recycle,steps,fresh,cp,delta}=p;const {log,exp,sqrt,min,max}=Math;
const r=recycle/100;
const exact=fresh/(1-r);
const flow=exact*(1-r**steps);
const resid=fresh*r**steps;
const error=resid/(1-r);
const heat=flow*cp*delta;
const bias=error*cp*delta;
const relative=100*r**steps;
return {r,exact,flow,resid,error,heat,bias,relative}}