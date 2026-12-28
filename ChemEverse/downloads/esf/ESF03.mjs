export const solve=p=>{const {press,hin,flow}=p;const {log,exp,sqrt,min,max}=Math;
const liq=340.5418946764+(1.7558217682)*(press-50)+(-0.4331628900)*max(0,press-75)+(-0.2486736957)*max(0,press-100)+(-0.1630512927)*max(0,press-125)+(-0.1158932559)*max(0,press-150)+(-0.0869893717)*max(0,press-175)+(-0.0679180039)*max(0,press-200)+(-0.0546342038)*max(0,press-225)+(-0.0449892747)*max(0,press-250)+(-0.0377521626)*max(0,press-275);
const vap=2645.2152220008+(0.6868399797)*(press-50)+(-0.1843817407)*max(0,press-75)+(-0.1050753252)*max(0,press-100)+(-0.0684531367)*max(0,press-125)+(-0.0483702650)*max(0,press-150)+(-0.0361091605)*max(0,press-175)+(-0.0280480961)*max(0,press-200)+(-0.0224522059)*max(0,press-225)+(-0.0184021756)*max(0,press-250)+(-0.0153724950)*max(0,press-275);
const coord=(hin-liq)/(vap-liq);
const mass=flow*min(1,max(0,coord));
const drain=flow-mass;
const margin=hin-vap;
return {liq,vap,coord,mass,drain,margin}}