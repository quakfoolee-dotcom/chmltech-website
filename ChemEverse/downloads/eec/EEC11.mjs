export default function run({wall,leak,bridges,weather,gains,setback,store}){
 const calc_fabric=(((300*wall)+(120*bridges))+200)
 const calc_air=((((1200*leak)*1.2)*1005)/3600)
 const calc_loss=((calc_fabric+calc_air)/1000)
 const calc_peak=(calc_loss*(21-weather))
 const calc_balance=(21-(gains/calc_loss))
 const calc_day=Math.max(0,((calc_loss*(21-5))-gains))
 const calc_night=(calc_loss*(setback-0))
 const calc_season=(((calc_day*1200)+(calc_night*1800))/1000)
 const calc_tau=(store/calc_loss)
 const calc_coast=(calc_tau*Math.log((21/setback)))
 return {fabric:calc_fabric,air:calc_air,loss:calc_loss,peak:calc_peak,balance:calc_balance,day:calc_day,night:calc_night,season:calc_season,tau:calc_tau,coast:calc_coast}
}
