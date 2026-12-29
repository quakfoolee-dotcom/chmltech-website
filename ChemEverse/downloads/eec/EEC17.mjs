export default function run({baseline,reading,weeks,scatter,persistence,common,meter,correlation}){
 const calc_saving=((baseline-reading)*weeks)
 const calc_lag=((persistence*(((weeks*(1-persistence))-1)+(persistence**weeks)))/((1-persistence)**2))
 const calc_inflation=(weeks+(2*calc_lag))
 const calc_randompart=(scatter*Math.sqrt(calc_inflation))
 const calc_shared=(weeks*Math.sqrt((((common-meter)**2)+(((2*common)*meter)*(1-correlation)))))
 const calc_combined=Math.sqrt(((calc_randompart**2)+(calc_shared**2)))
 const calc_width=(1.96*calc_combined)
 const calc_lower=(calc_saving-calc_width)
 const calc_upper=(calc_saving+calc_width)
 const calc_effective=((weeks**2)/calc_inflation)
 const calc_detect=(calc_width/weeks)
 return {saving:calc_saving,lag:calc_lag,inflation:calc_inflation,randompart:calc_randompart,shared:calc_shared,combined:calc_combined,width:calc_width,lower:calc_lower,upper:calc_upper,effective:calc_effective,detect:calc_detect}
}
