export default function run({amount,decay,price,capital,rate,maintenance,delay,renew}){
 const calc_years=(15-delay)
 const calc_factor=(1/((1+rate)**delay))
 const calc_ratio=((1-decay)/(1+rate))
 const calc_energy=(((calc_factor*amount)*(1-(calc_ratio**calc_years)))/(rate+decay))
 const calc_annuity=((calc_factor*(1-(1/((1+rate)**calc_years))))/rate)
 const calc_replacement=(renew/((1+rate)**8))
 const calc_cost=((capital+(maintenance*calc_annuity))+calc_replacement)
 const calc_value=((price*calc_energy)/1000)
 const calc_npv=(calc_value-calc_cost)
 const calc_cce=((1000*calc_cost)/calc_energy)
 const calc_margin=(650-capital)
 return {years:calc_years,factor:calc_factor,ratio:calc_ratio,energy:calc_energy,annuity:calc_annuity,replacement:calc_replacement,cost:calc_cost,value:calc_value,npv:calc_npv,cce:calc_cce,margin:calc_margin}
}
