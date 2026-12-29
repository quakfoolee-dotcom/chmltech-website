export default function run({electric,gas,tonnes,weather,mix,aux,uncert}){
 const calc_ebase=((6500+(0.1*(tonnes-40000)))+(0.04*mix))
 const calc_gbase=(((42000+(0.6*(tonnes-40000)))+(4*(weather-3000)))+(0.12*mix))
 const calc_basis=(calc_ebase+(calc_gbase/3.6))
 const calc_used=((electric+aux)+(gas/3.6))
 const calc_saved=(calc_basis-calc_used)
 const calc_fraction=((100*calc_saved)/calc_basis)
 const calc_lower=(calc_saved-(1.96*uncert))
 const calc_margin=(calc_lower-(0.2*calc_basis))
 const calc_bill=((0.1*((calc_ebase-electric)-aux))+(0.012*(calc_gbase-gas)))
 return {ebase:calc_ebase,gbase:calc_gbase,basis:calc_basis,used:calc_used,saved:calc_saved,fraction:calc_fraction,lower:calc_lower,margin:calc_margin,bill:calc_bill}
}
