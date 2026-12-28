export function solve([cm,h,k,q]){
 const R=cm/100, flux=1000*q*R/3, ext=flux/h, core=flux*R/(2*k);
 return [ext+core,ext,core,h*R/k,flux,4*Math.PI*R*R*flux]
}
export const axes=[[0, 0, 1], [0, 2, 2], [0, 0, 2], [1, 1, 0], [3, 5, 0]]
export const data=[["Radius (cm)", "Surface coefficient (W/(m² K))", "Conductivity (W/(m K))", "Volumetric source (kW/m³)", "Centre rise (K)", "Surface rise (K)", "Internal drop (K)", "Biot based on radius (1)", "Surface flux (W/m²)", "Total power (W)"]]
for(let i=0;i<=6;i++){const u=[5.0, 40.0, 1.0, 6.0];u[0]=1.0+i*2.0;data.push([...u,...solve(u)])}
