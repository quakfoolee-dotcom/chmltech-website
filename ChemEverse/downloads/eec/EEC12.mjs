export default function run({humidity,drop,outdoor,flow,sensible,latent,cop,eff}){
 const calc_dry=(outdoor-(sensible*(outdoor-24)))
 const calc_wet=(humidity-(latent*(humidity-10)))
 const calc_hin=((1.006*outdoor)+((humidity*(2501+(1.86*outdoor)))/1000))
 const calc_hout=((1.006*calc_dry)+((calc_wet*(2501+(1.86*calc_dry)))/1000))
 const calc_heat=((flow*(1.006+(0.00186*humidity)))*(outdoor-calc_dry))
 const calc_water=(((flow*(humidity-calc_wet))*(2501+(1.86*calc_dry)))/1000)
 const calc_coil=(flow*(calc_hin-calc_hout))
 const calc_compressor=(calc_coil/cop)
 const calc_fans=(((2*flow)*drop)/((1.16*eff)*1000))
 const calc_net=(calc_compressor-calc_fans)
 const calc_ceiling=((((calc_compressor*1000)*1.16)*eff)/(2*flow))
 return {dry:calc_dry,wet:calc_wet,hin:calc_hin,hout:calc_hout,heat:calc_heat,water:calc_water,coil:calc_coil,compressor:calc_compressor,fans:calc_fans,net:calc_net,ceiling:calc_ceiling}
}
