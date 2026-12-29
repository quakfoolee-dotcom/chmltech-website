export default function run({insul,recovery,cop,aux,heat,share,other}){
 const calc_fuel=(heat/0.8)
 const calc_reduce=(heat*insul)
 const calc_alone=(heat*recovery)
 const calc_joint=((heat-calc_reduce)*recovery)
 const calc_overlap=(calc_alone-calc_joint)
 const calc_residual=((heat-calc_reduce)-calc_joint)
 const calc_boiler=((calc_residual*(1-share))/0.8)
 const calc_electric=(((calc_residual*share)/cop)+(calc_joint*aux))
 const calc_source=((calc_residual*share)*(1-(1/cop)))
 const calc_saving=((calc_fuel-calc_boiler)-calc_electric)
 const calc_grid=(other+calc_electric)
 const calc_margin=(1100-calc_grid)
 return {fuel:calc_fuel,reduce:calc_reduce,alone:calc_alone,joint:calc_joint,overlap:calc_overlap,residual:calc_residual,boiler:calc_boiler,electric:calc_electric,source:calc_source,saving:calc_saving,grid:calc_grid,margin:calc_margin}
}
