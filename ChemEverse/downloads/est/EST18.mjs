export default function run({shared,demand,repair,train,bridge,stock}){
 const normal=((2*train)-demand)
 const residual=(train-demand)
 const window=(repair-shared)
 const bridgeuse=(bridge*shared)
 const common=((demand-bridge)*shared)
 const served=Math.min(stock,(Math.min(train,demand)*window))
 const later=((window*demand)-served)
 const unmet=(common+later)
 const exposure=(repair*demand)
 const fraction=((100*(bridgeuse+served))/exposure)
 return {normal,residual,window,bridgeuse,common,served,later,unmet,exposure,fraction}
}
