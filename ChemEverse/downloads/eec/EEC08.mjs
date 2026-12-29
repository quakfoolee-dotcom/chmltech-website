export default function run({repair,unload,pressure,leak,process,hours,eff}){
 const calc_ratio=((pressure+100)/100)
 const calc_after=(((leak*(1-repair))*calc_ratio)/8)
 const calc_full=((((100*(20/60))*4)*((8**0.25)-1))/eff)
 const calc_loaded=((((100*(20/60))*4)*((calc_ratio**0.25)-1))/eff)
 const calc_oldfrac=((process+leak)/20)
 const calc_newfrac=((process+calc_after)/20)
 const calc_old=(calc_full*(calc_oldfrac+((1-calc_oldfrac)*unload)))
 const calc_new=(calc_loaded*(calc_newfrac+((1-calc_newfrac)*unload)))
 const calc_saving=(((calc_old-calc_new)*hours)/1000)
 const calc_gap=((pressure-60)-500)
 return {ratio:calc_ratio,after:calc_after,full:calc_full,loaded:calc_loaded,oldfrac:calc_oldfrac,newfrac:calc_newfrac,old:calc_old,new:calc_new,saving:calc_saving,gap:calc_gap}
}
