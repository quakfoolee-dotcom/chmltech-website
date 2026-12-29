export default function run({shift,duration,rebound,base,prior,price,reward,limit}){
 const calc_removed=(2*shift)
 const calc_added=(calc_removed*rebound)
 const calc_saving=(calc_removed-calc_added)
 const calc_peak=(1000-shift)
 const calc_catchup=(base+(calc_added/duration))
 const calc_old=Math.max(1000,prior)
 const calc_new=Math.max(Math.max(calc_peak,calc_catchup),prior)
 const calc_demand=(15*(calc_old-calc_new))
 const calc_variable=((calc_removed*price)-(calc_added*0.08))
 const calc_total=((calc_demand+calc_variable)+(reward*shift))
 const calc_headroom=(limit-calc_new)
 return {removed:calc_removed,added:calc_added,saving:calc_saving,peak:calc_peak,catchup:calc_catchup,old:calc_old,new:calc_new,demand:calc_demand,variable:calc_variable,total:calc_total,headroom:calc_headroom}
}
