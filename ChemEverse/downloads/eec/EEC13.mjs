export default function run({supply,pumps,load,cold,factor,defrost,staging}){
 const calc_ideal=(((supply+5)+273.15)/((supply+5)-3))
 const calc_ratio=(load/(300*staging))
 const calc_mildcop=((calc_ideal*factor)*(1-(0.25*((1-calc_ratio)**2))))
 const calc_mild=((load/calc_mildcop)+pumps)
 const calc_coldcop=((factor*((55+5)+273.15))/((55+5)+15))
 const calc_useful=Math.min(cold,(220*(1-defrost)))
 const calc_backup=(cold-calc_useful)
 const calc_winter=((((calc_useful/calc_coldcop)+calc_backup)+12)+(30*defrost))
 const calc_energy=(((calc_mild*3000)+(calc_winter*1000))/1000)
 const calc_output=(((load*3000)+(cold*1000))/1000)
 const calc_spf=(calc_output/calc_energy)
 const calc_share=((100*((calc_backup*1000)/1000))/calc_output)
 return {ideal:calc_ideal,ratio:calc_ratio,mildcop:calc_mildcop,mild:calc_mild,coldcop:calc_coldcop,useful:calc_useful,backup:calc_backup,winter:calc_winter,energy:calc_energy,output:calc_output,spf:calc_spf,share:calc_share}
}
