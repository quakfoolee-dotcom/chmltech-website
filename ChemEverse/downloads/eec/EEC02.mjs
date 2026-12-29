export default function run({boost,minutes,overlap,rate,prior,price}){
 const calc_added=((boost*minutes)/60)
 const calc_first=(900+((calc_added*overlap)/0.25))
 const calc_second=(900+((calc_added*(1-overlap))/0.25))
 const calc_peak=Math.max(1000,Math.max(calc_first,calc_second))
 const calc_billed=Math.max(prior,calc_peak)
 const calc_energy=((400+(calc_added/1000))*price)
 const calc_demand=(calc_billed*rate)
 const calc_bill=((calc_energy+calc_demand)+500)
 const calc_extra=(((calc_added*price)/1000)+((calc_billed-Math.max(1000,prior))*rate))
 return {added:calc_added,first:calc_first,second:calc_second,peak:calc_peak,billed:calc_billed,energy:calc_energy,demand:calc_demand,bill:calc_bill,extra:calc_extra}
}
