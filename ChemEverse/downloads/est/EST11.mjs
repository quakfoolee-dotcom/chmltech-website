export default function run({power,pf,voltage,rating,core,copper}){
 const apparent=(power/pf)
 const reactive=(power*Math.sqrt(((1/(pf**2))-1)))
 const current=((1000*apparent)/(Math.sqrt(3)*voltage))
 const rated=((1000*rating)/(Math.sqrt(3)*600))
 const loading=((100*current)/rated)
 const room=(rating-apparent)
 const realroom=(pf*(Math.min(rating,((rating*voltage)/600))-apparent))
 const winding=(copper*((current/rated)**2))
 const supply=((power+core)+winding)
 const yieldratio=((100*power)/supply)
 return {apparent,reactive,current,rated,loading,room,realroom,winding,supply,yieldratio}
}
