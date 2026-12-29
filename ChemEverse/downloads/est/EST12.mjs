export default function run({length,power,res,react,pf,voltage}){
 const reactive=(power*Math.sqrt(((1/(pf**2))-1)))
 const ohm=(res*length)
 const induct=(react*length)
 const along=((ohm*power)+(induct*reactive))
 const cross=((induct*power)-(ohm*reactive))
 const linear=(voltage-(along/voltage))
 const disc=(((voltage**4)-((4*(voltage**2))*along))-(4*(cross**2)))
 const received=Math.sqrt(((((voltage**2)-(2*along))+Math.sqrt(disc))/2))
 const current=((1000*power)/((Math.sqrt(3)*pf)*received))
 const loss=(((3*ohm)*(current**2))/1000)
 const reg=(100*(1-(received/voltage)))
 const error=(1000*(linear-received))
 return {reactive,ohm,induct,along,cross,linear,disc,received,current,loss,reg,error}
}
