export default function run({waste,bias,hours,allow,threshold,event}){
 const calc_process=(waste*hours)
 const calc_instrument=(168*bias)
 const calc_normal=(calc_process+calc_instrument)
 const calc_first=Math.max(0,(calc_normal-allow))
 const calc_second=Math.max(0,(((calc_first+calc_normal)+event)-allow))
 const calc_third=Math.max(0,((calc_second+calc_normal)-allow))
 const calc_fourth=Math.max(0,((calc_third+calc_normal)-allow))
 const calc_margin=(Math.max(Math.max(calc_first,calc_second),Math.max(calc_third,calc_fourth))-threshold)
 const calc_total=((4*calc_normal)+event)
 const calc_off=(bias*(168-hours))
 return {process:calc_process,instrument:calc_instrument,normal:calc_normal,first:calc_first,second:calc_second,third:calc_third,fourth:calc_fourth,margin:calc_margin,total:calc_total,off:calc_off}
}
