export default function run({led,rebound,control,heat,fraction,boiler,cool}){
 const calc_clock=(4000*(1-(control/100)))
 const calc_hours=(calc_clock*(1+(rebound/100)))
 const calc_new=((led*calc_hours)/1000)
 const calc_direct=(((24*4000)/1000)-calc_new)
 const calc_zone=(calc_direct*fraction)
 const calc_gas=((calc_zone*heat)/boiler)
 const calc_chiller=((calc_zone*0.2)/cool)
 const calc_electric=(calc_direct+calc_chiller)
 const calc_net=(calc_electric-calc_gas)
 const calc_threshold=(100*((96000/(led*calc_clock))-1))
 return {clock:calc_clock,hours:calc_hours,new:calc_new,direct:calc_direct,zone:calc_zone,gas:calc_gas,chiller:calc_chiller,electric:calc_electric,net:calc_net,threshold:calc_threshold}
}
