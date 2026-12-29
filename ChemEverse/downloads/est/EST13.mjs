export default function run({length,charging,power,hours,price,saving,premium}){
 const active=((1000*power)/(Math.sqrt(3)*230))
 const reactive=(charging*length)
 const sending=Math.sqrt(((active**2)+(reactive**2)))
 const acline=((((3*0.035)*length)*((active**2)+((reactive**2)/3)))/1000000)
 const direct=((1000*power)/400)
 const dcline=((((2*0.035)*length)*(direct**2))/1000000)
 const acloss=(acline+(0.004*power))
 const dcloss=(dcline+(0.018*power))
 const delta=(acloss-dcloss)
 const benefit=(((delta*hours)*price)/1000000)
 const capital=((saving*length)-premium)
 const advantage=(benefit+(0.08*capital))
 return {active,reactive,sending,acline,direct,dcline,acloss,dcloss,delta,benefit,capital,advantage}
}
