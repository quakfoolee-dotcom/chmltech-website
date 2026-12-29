export default function run({rating,shaft,share,hours,drive,standby}){
 const calc_low=((shaft+1.8)+(0.00048*(shaft**2)))
 const calc_high=((45+1.8)+(0.00048*(45**2)))
 const calc_old=((hours*((share*calc_low)+((1-share)*calc_high)))/1000)
 const calc_fixed=(0.016*rating)
 const calc_motor=((shaft+calc_fixed)+((0.024*(shaft**2))/rating))
 const calc_eff=(shaft/calc_motor)
 const calc_newlow=(calc_motor/drive)
 const calc_newhigh=(((45+calc_fixed)+((0.024*(45**2))/rating))/drive)
 const calc_idle=(((8760-hours)*standby)/1000)
 const calc_annual=(((hours*((share*calc_newlow)+((1-share)*calc_newhigh)))/1000)+calc_idle)
 const calc_saving=(calc_old-calc_annual)
 return {low:calc_low,high:calc_high,old:calc_old,fixed:calc_fixed,motor:calc_motor,eff:calc_eff,newlow:calc_newlow,newhigh:calc_newhigh,idle:calc_idle,annual:calc_annual,saving:calc_saving}
}
