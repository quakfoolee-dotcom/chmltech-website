export default function run({area,delta,duty,volume,conduct,film,latent}){
 const length=(volume/area)
 const energy=(((900*volume)*latent)/3600)
 const initial=(((film*area)*delta)/1000)
 const resist=((area*delta)/(1000*duty))
 const depth=Math.min(length,Math.max(0,(conduct*(resist-(1/film)))))
 const fraction=(depth/length)
 const useful=(energy*fraction)
 const left=(energy-useful)
 const clock=(((900*latent)*((depth/film)+((depth**2)/(2*conduct))))/(3.6*delta))
 const regulated=(useful/duty)
 return {length,energy,initial,resist,depth,fraction,useful,left,clock,regulated}
}
