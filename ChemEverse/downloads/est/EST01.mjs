export default function run({peak,width,gap,spare,eta,window}){
 const pulse=(peak*width)
 const withdraw=(pulse/eta)
 const restore=Math.min(withdraw,((spare*gap)*eta))
 const swing=((2*withdraw)-restore)
 const rating=(swing/window)
 const hours=(withdraw/(spare*eta))
 const tail=((24-(2*width))-gap)
 const margin=(((tail*spare)*eta)-swing)
 return {pulse,withdraw,restore,swing,rating,hours,tail,margin}
}
