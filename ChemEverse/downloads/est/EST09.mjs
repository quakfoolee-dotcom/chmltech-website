export default function run({ratio,hot,air,volume,head,drop,loss}){
 const mean=(head-(drop/2))
 const pump=(((9.81*volume)*(mean+loss))/(3600*0.88))
 const hydro=((((9.81*volume)*(mean-loss))*0.9)/3600)
 const factor=(ratio**(1/7))
 const thermal=(((air*1000)*1.005)/3600)
 const work=((((2*thermal)*300)*(factor-1))/0.8)
 const cold=(hot*(1-(0.85*(1-(1/factor)))))
 const output=((2*thermal)*(hot-cold))
 const outside=(thermal*(((hot-300)+hot)-cold))
 const fuel=(outside/0.9)
 const apparent=((100*output)/work)
 const combined=((100*output)/(work+fuel))
 return {mean,pump,hydro,factor,thermal,work,cold,output,outside,fuel,apparent,combined}
}
