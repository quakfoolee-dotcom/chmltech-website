export const solve=p=>{const {dt,hot,cold,extra}=p;const {log,exp,sqrt,min,max}=Math;
const first=hot*(60-dt);
const second=first+(hot-cold)*20;
const third=second-extra;
const fourth=third+(hot-cold)*(30+dt);
const last=fourth-cold*(50-dt);
const qh=-min(0,first,second,third,fourth,last);
const qc=qh+last;
const recovery=110*hot-qc;
return {first,second,third,fourth,last,qh,qc,recovery}}