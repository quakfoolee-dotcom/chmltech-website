export default function run({length,gen,demand,absorb,tap,res,react}){
 const net=(demand-gen)
 const vars=(0.2+absorb)
 const sending=(13.8*tap)
 const along=(length*((res*net)+(react*vars)))
 const cross=(length*((react*net)-(res*vars)))
 const simple=((sending-(along/sending))/13.8)
 const disc=(((sending**4)-((4*(sending**2))*along))-(4*(cross**2)))
 const bus=(Math.sqrt(((((sending**2)-(2*along))+Math.sqrt(disc))/2))/13.8)
 const current=((1000*Math.sqrt(((net**2)+(vars**2))))/((Math.sqrt(3)*13.8)*bus))
 const linearcap=(demand+((((sending*((1.05*13.8)-sending))/length)+(react*vars))/res))
 const inverter=Math.sqrt(((gen**2)+(absorb**2)))
 const excess=(100*(1.05-bus))
 return {net,vars,sending,along,cross,simple,disc,bus,current,linearcap,inverter,excess}
}
