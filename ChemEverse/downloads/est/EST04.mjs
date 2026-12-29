export default function run({cycles,age,cal,rate,growth,demand,power}){
 const slope=((rate*cycles)/1000)
 const fade=((1-(cal*Math.sqrt(age)))-(slope*age))
 const energy=(760*fade)
 const alternative=(760*((1-((cal*age)/Math.sqrt(10)))-(slope*age)))
 const rise=((growth*cycles)/1000)
 const ceiling=(500/(1+(rise*age)))
 const budget=(1-(demand/760))
 const etime=(((2*budget)/(Math.sqrt(((cal**2)+((4*slope)*budget)))+cal))**2)
 const ptime=(((500/power)-1)/rise)
 const life=Math.min(age,Math.min(etime,ptime))
 const throughput=((cycles*life)*0.95)
 return {slope,fade,energy,alternative,rise,ceiling,budget,etime,ptime,life,throughput}
}
