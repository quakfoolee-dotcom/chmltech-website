export default function run({emf,resist,strings,amps,reactive,aux}){
 const saglimit=((1000*(emf-3))/resist)
 const current=Math.min(amps,saglimit)
 const cell=(emf-((current*resist)/1000))
 const bus=(240*cell)
 const dc=(((bus*strings)*current)/1000)
 const heat=((((240*strings)*(current**2))*resist)/1000000)
 const circle=Math.sqrt(((500**2)-(reactive**2)))
 const converted=(0.97*dc)
 const net=(Math.min(converted,circle)-aux)
 const spread=(circle-converted)
 return {saglimit,current,cell,bus,dc,heat,circle,converted,net,spread}
}
