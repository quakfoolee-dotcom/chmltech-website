export default function run({elec,eff,mass,ratio,kept,split,price}){
 const compress=(((4.124*300)*Math.log(ratio))/(0.65*3600))
 const charge=(mass*(elec+compress))
 const available=(mass*kept)
 const direct=(available*split)
 const reconvert=(available-direct)
 const returned=((reconvert*33.33)*eff)
 const ratioall=((100*returned)/charge)
 const roundtrip=((100*returned)/(charge*(1-split)))
 const unitcost=((price*charge)/(1000*available))
 const powercost=((100*price)/roundtrip)
 return {compress,charge,available,direct,reconvert,returned,ratioall,roundtrip,unitcost,powercost}
}
