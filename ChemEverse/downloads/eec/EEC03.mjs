export default function run({tonnes,mix,fixed,idle,loss,reject}){
 const calc_hours=(0.2*idle)
 const calc_unit=((0.3*(1-mix))+(0.7*mix))
 const calc_feed=(tonnes/(1-reject))
 const calc_reference=((fixed+calc_hours)+(tonnes*calc_unit))
 const calc_variable=((calc_feed*calc_unit)*(1+(loss/100)))
 const calc_actual=((fixed+calc_hours)+calc_variable)
 const calc_intensity=((1000*calc_actual)/tonnes)
 const calc_variance=(calc_actual-calc_reference)
 const calc_index=((100*calc_actual)/calc_reference)
 const calc_standard=((tonnes*calc_unit)/0.3)
 return {hours:calc_hours,unit:calc_unit,feed:calc_feed,reference:calc_reference,variable:calc_variable,actual:calc_actual,intensity:calc_intensity,variance:calc_variance,index:calc_index,standard:calc_standard}
}
