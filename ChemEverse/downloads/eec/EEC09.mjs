export default function run({fraction,sink,trap,ret,makeup,eff,process}){
 const calc_flash=((763-419)/2257)
 const calc_vap=((process*fraction)*calc_flash)
 const calc_credit=Math.min(calc_vap,sink)
 const calc_vent=(calc_vap-calc_credit)
 const calc_liquid=((process*fraction)-calc_vap)
 const calc_original=((process+sink)+200)
 const calc_steam=(((process+sink)-calc_credit)+trap)
 const calc_water=(calc_steam-calc_liquid)
 const calc_old=((calc_original*(2778-(4.18*makeup)))/(3600*eff))
 const calc_new=(((calc_steam*2778)-(4.18*((calc_liquid*ret)+(calc_water*makeup))))/(3600*eff))
 const calc_saving=(calc_old-calc_new)
 const calc_watersave=(calc_original-calc_water)
 return {flash:calc_flash,vap:calc_vap,credit:calc_credit,vent:calc_vent,liquid:calc_liquid,original:calc_original,steam:calc_steam,water:calc_water,old:calc_old,new:calc_new,saving:calc_saving,watersave:calc_watersave}
}
