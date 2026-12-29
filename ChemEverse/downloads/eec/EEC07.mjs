export default function run({lift,flow,speed,motor,drive,hours}){
 const calc_frac=(flow/60)
 const calc_system=(lift+((40-lift)*(calc_frac**2)))
 const calc_head=(60-(20*(calc_frac**2)))
 const calc_valve=(calc_head-calc_system)
 const calc_need=Math.sqrt(((calc_system+(20*(calc_frac**2)))/60))
 const calc_trial=(60*Math.sqrt((Math.max(0,((60*(speed**2))-lift))/(60-lift))))
 const calc_margin=(calc_trial-flow)
 const calc_baseeff=(0.8-(0.5*((calc_frac-1)**2)))
 const calc_neweff=(0.8-(0.5*(((calc_frac/calc_need)-1)**2)))
 const calc_old=(((9.81*flow)*calc_head)/((1000*calc_baseeff)*motor))
 const calc_power=(((9.81*flow)*calc_system)/(((1000*calc_neweff)*motor)*drive))
 const calc_saving=(((calc_old-calc_power)*hours)/1000)
 return {frac:calc_frac,system:calc_system,head:calc_head,valve:calc_valve,need:calc_need,trial:calc_trial,margin:calc_margin,baseeff:calc_baseeff,neweff:calc_neweff,old:calc_old,power:calc_power,saving:calc_saving}
}
