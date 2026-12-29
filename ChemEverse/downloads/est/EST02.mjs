export default function run({request,duration,start,reserve,loss,charge,time}){
 const retained=(start*Math.exp(((-6)*loss)))
 const offered=(request*duration)
 const available=(Math.max(0,(retained-reserve))*0.95)
 const served=Math.min((Math.min(request,300)*duration),available)
 const miss=(offered-served)
 const low=(retained-(served/0.95))
 const taken=Math.min((Math.min(charge,180)*time),((900-low)/0.9))
 const unused=((charge*time)-taken)
 const finish=(low+(taken*0.9))
 const debt=(start-finish)
 const required=((start-low)/(0.9*Math.min(charge,180)))
 return {retained,offered,available,served,miss,low,taken,unused,finish,debt,required}
}
