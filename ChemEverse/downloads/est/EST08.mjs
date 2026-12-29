export default function run({temp,vap,rate,duration,amount,duty,fraction}){
 const saturation=(10*Math.exp(((65000/8.314)*((1/400)-(1/temp)))))
 const threshold=(1/((1/400)-((8.314/65000)*Math.log((vap/10)))))
 const margin=(temp-threshold)
 const force=Math.max(0,(1-(vap/saturation)))
 const kinetic=(1-Math.exp((((-rate)*force)*duration)))
 const capacity=((amount*65000)/3600)
 const budget=(duty*duration)
 const stored=Math.min((kinetic*capacity),budget)
 const extent=(stored/capacity)
 const usable=(stored*fraction)
 return {saturation,threshold,margin,force,kinetic,capacity,budget,stored,extent,usable}
}
