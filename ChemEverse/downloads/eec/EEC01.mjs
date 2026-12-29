export default function run({main,shared,assigned,fuel,boiler,line}){
 const calc_gas=(fuel/3.6)
 const calc_purchase=(main+calc_gas)
 const calc_allocated=(300+(assigned*shared))
 const calc_other=(80+((1-assigned)*shared))
 const calc_missing=((main-calc_allocated)-calc_other)
 const calc_steam=(calc_gas*boiler)
 const calc_useful=(calc_steam*line)
 const calc_stack=(calc_gas-calc_steam)
 const calc_network=(calc_steam-calc_useful)
 const calc_burden=(calc_allocated+calc_useful)
 const calc_fraction=((100*calc_missing)/main)
 return {gas:calc_gas,purchase:calc_purchase,allocated:calc_allocated,other:calc_other,missing:calc_missing,steam:calc_steam,useful:calc_useful,stack:calc_stack,network:calc_network,burden:calc_burden,fraction:calc_fraction}
}
