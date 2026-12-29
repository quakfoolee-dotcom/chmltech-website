export default function run({tariff,replacement,capital,annual,eff,direct,discount,upgrade}){
 const factor=((1-((1+discount)**(-15)))/discount)
 const energy=(annual/eff)
 const running=(12+((energy*tariff)/1000))
 const future=(replacement/((1+discount)**8))
 const storage=((capital+(running*factor))+future)
 const service=(annual*factor)
 const level=((1000*storage)/service)
 const directpv=(((annual*direct)*factor)/1000)
 const breakcost=(storage-directpv)
 const benefit=(upgrade-breakcost)
 return {factor,energy,running,future,storage,service,level,directpv,breakcost,benefit}
}
