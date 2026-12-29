export default function run({volume,area,conc,swing,density,pump,pulse}){
 const moles=(((1000*volume)*conc)*swing)
 const capacity=(((moles*96485)*1.25)/3600000)
 const gross=(((density*area)*1.25)/1000)
 const net=((gross*0.96)-pump)
 const full=(capacity/gross)
 const steady=((capacity*0.96)/(100+pump))
 const assist=Math.max(0,(pulse-net))
 const burst=((assist*5)/60)
 const size=(burst/(0.8*0.95))
 const areaadd=Math.max(0,((((pulse+pump)*1000)/((0.96*density)*1.25))-area))
 return {moles,capacity,gross,net,full,steady,assist,burst,size,areaadd}
}
