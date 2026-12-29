export default function run({interval,growth,ntu,drop,shutdown,moisture,eff}){
 const calc_feed=(900/(1-moisture))
 const calc_evap=(calc_feed-1000)
 const calc_duty=((calc_evap*3000)/3600)
 const calc_foul=(growth*interval)
 const calc_avg=((ntu*Math.log((1+(calc_foul/(1+ntu)))))/calc_foul)
 const calc_heat=((4*75)*calc_avg)
 const calc_fan=(((4*drop)*(1+(calc_foul/2)))/(1000*0.65))
 const calc_outputmass=((6000*interval)/(interval+shutdown))
 const calc_fuel=((calc_duty-calc_heat)/eff)
 const calc_saving=(((calc_duty/eff)-calc_fuel)-calc_fan)
 const calc_annual=((calc_saving*calc_outputmass)/1000)
 const calc_margin=(calc_outputmass-5900)
 return {feed:calc_feed,evap:calc_evap,duty:calc_duty,foul:calc_foul,avg:calc_avg,heat:calc_heat,fan:calc_fan,outputmass:calc_outputmass,fuel:calc_fuel,saving:calc_saving,annual:calc_annual,margin:calc_margin}
}
