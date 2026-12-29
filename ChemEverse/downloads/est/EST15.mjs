export default function run({flow,bore,length,insul,supply,back,ground}){
 const cond=(((2*3.14159265)*0.04)/Math.log((1+((2*insul)/bore))))
 const number=((cond*length)/(4180*flow))
 const endtemp=(ground+((supply-ground)*Math.exp((-number))))
 const plantret=(ground+((back-ground)*Math.exp((-number))))
 const delivered=((flow*4.18)*(endtemp-back))
 const loss=(((flow*4.18)*(supply-plantret))-delivered)
 const speed=((4*flow)/((1000*3.14159265)*(bore**2)))
 const drop=(((0.02*((2*length)/bore))*(speed**2))/2)
 const electric=((drop*flow)/(1000*0.72))
 const target=(endtemp-80)
 return {cond,number,endtemp,plantret,delivered,loss,speed,drop,electric,target}
}
