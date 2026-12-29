export default function run({breakpoint,outdoor,outputmass,cold,observed}){
 const calc_slope=((28-20)/(80-40))
 const calc_fixed=(20-(40*calc_slope))
 const calc_weather=(((cold-calc_fixed)-(40*calc_slope))/(breakpoint-4))
 const calc_check=((calc_fixed+(60*calc_slope))+(calc_weather*Math.max(0,(breakpoint-12))))
 const calc_error=(28-calc_check)
 const calc_exposure=Math.max(0,(breakpoint-outdoor))
 const calc_baseline=((calc_fixed+(calc_slope*outputmass))+(calc_weather*calc_exposure))
 const calc_saving=(calc_baseline-observed)
 const calc_outside=Math.max(0,Math.max((4-outdoor),(outdoor-20)))
 const calc_excess=Math.max(0,Math.max((40-outputmass),(outputmass-80)))
 return {slope:calc_slope,fixed:calc_fixed,weather:calc_weather,check:calc_check,error:calc_error,exposure:calc_exposure,baseline:calc_baseline,saving:calc_saving,outside:calc_outside,excess:calc_excess}
}
