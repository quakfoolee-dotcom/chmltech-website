export default function run({grid,charge,discharge,extra,save}){
 const peak=(1206.25+extra)
 const day=(1131.25-save)
 const night=((810+(460/1.9))+((740-((460*2.9)/1.9))/0.98))
 const over=(peak-grid)
 const deficit=(((28*over)+(63*Math.max(0,(day-grid))))+(77*Math.max(0,(night-grid))))
 const spare=((63*Math.max(0,(grid-day)))+(77*Math.max(0,(grid-night))))
 const returnable=((spare*charge)*discharge)
 const gap=(deficit-returnable)
 const makeup=(Math.max(0,gap)/(charge*discharge))
 return {peak,day,night,over,deficit,spare,returnable,gap,makeup}
}
