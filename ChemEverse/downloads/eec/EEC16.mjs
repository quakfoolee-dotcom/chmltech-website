export default function run({sample,spread,mean,common,site,price}){
 const calc_saving=(200*mean)
 const calc_factor=Math.sqrt(((200-sample)/200))
 const calc_sampling=(((200*spread)*calc_factor)/Math.sqrt(sample))
 const calc_systematic=(200*common)
 const calc_combined=Math.sqrt(((calc_sampling**2)+(calc_systematic**2)))
 const calc_relative=(((100*1.96)*calc_combined)/calc_saving)
 const calc_whole=(((100*1.96)*site)/calc_saving)
 const calc_gap=(calc_whole-calc_relative)
 const calc_budget=(4000+(price*sample))
 const calc_floor=(((100*1.96)*calc_systematic)/calc_saving)
 return {saving:calc_saving,factor:calc_factor,sampling:calc_sampling,systematic:calc_systematic,combined:calc_combined,relative:calc_relative,whole:calc_whole,gap:calc_gap,budget:calc_budget,floor:calc_floor}
}
