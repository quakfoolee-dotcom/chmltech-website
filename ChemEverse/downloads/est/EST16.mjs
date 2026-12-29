export default function run({demand,share,power,rating,reactive,resist,react}){
 const localp=(share*power)
 const branch=(demand-localp)
 const apparent=Math.sqrt(((branch**2)+(reactive**2)))
 const amps=(apparent/(Math.sqrt(3)*4.16))
 const loss=(((3*(amps**2))*resist)/1000)
 const grid=((demand-power)+loss)
 const volt=(4.16-(((resist*branch)+(react*reactive))/(1000*4.16)))
 const util=((100*apparent)/rating)
 const margin=(rating-apparent)
 return {localp,branch,apparent,amps,loss,grid,volt,util,margin}
}
