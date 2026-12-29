export default function run({hot,fraction,volume,returnt,minimum,rate,time,flow}){
 const constant=((1000*4.18)/3600)
 const lift=((hot-returnt)*Math.exp(((-rate)*time)))
 const mean=(returnt+(fraction*lift))
 const total=(((constant*volume)*fraction)*lift)
 const margin=((returnt+lift)-minimum)
 const period=((fraction*volume)/flow)
 const power=((constant*flow)*lift)
 const usable=((constant*volume)*Math.max(0,(mean-minimum)))
 const duration=((volume/flow)*Math.max(0,Math.log(((mean-returnt)/(minimum-returnt)))))
 const target=((3*flow)/fraction)
 return {constant,lift,mean,total,margin,period,power,usable,duration,target}
}
