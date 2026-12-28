export const solve=p=>{const {press,bleed,eff,flow}=p;const {log,exp,sqrt,min,max}=Math;
const hf=137.7485955977+(12.8013358853)*(press-5)+(-2.8503733789)*max(0,press-7)+(-1.7510020170)*max(0,press-9)+(-1.1928472815)*max(0,press-11)+(-0.8686422019)*max(0,press-13)+(-0.6628255778)*max(0,press-15)+(-0.5236107767)*max(0,press-17)+(-0.4248477134)*max(0,press-19)+(-0.3521267033)*max(0,press-21)+(-0.2969575715)*max(0,press-23);
const hg=2560.7254903778+(5.4976138818)*(press-5)+(-1.2478070962)*max(0,press-7)+(-0.7656185967)*max(0,press-9)+(-0.5209193908)*max(0,press-11)+(-0.3788725866)*max(0,press-13)+(-0.2887574988)*max(0,press-15)+(-0.2278462534)*max(0,press-17)+(-0.1846645688)*max(0,press-19)+(-0.1528914366)*max(0,press-21)+(-0.1288037187)*max(0,press-23);
const sf=0.4761982717+(0.0414147234)*(press-5)+(-0.0097797759)*max(0,press-7)+(-0.0059222603)*max(0,press-9)+(-0.0039887360)*max(0,press-11)+(-0.0028771391)*max(0,press-13)+(-0.0021775331)*max(0,press-15)+(-0.0017078454)*max(0,press-17)+(-0.0013768302)*max(0,press-19)+(-0.0011345386)*max(0,press-21)+(-0.0009517127)*max(0,press-23);
const sg=8.3937958297+(-0.0596669121)*(press-5)+(0.0153567198)*max(0,press-7)+(0.0090881880)*max(0,press-9)+(0.0060089049)*max(0,press-11)+(0.0042674077)*max(0,press-13)+(0.0031865154)*max(0,press-15)+(0.0024696040)*max(0,press-17)+(0.0019697789)*max(0,press-19)+(0.0016074654)*max(0,press-21)+(0.0013364876)*max(0,press-23);
const high=3375.37592866;
const take=2871.63969392;
const xs=(7.012312479-sf)/(sg-sf);
const ideal=hf+xs*(hg-hf);
const out=take-eff/100*(take-ideal);
const quality=(out-hf)/(hg-hf);
const pump=flow*0.001*(6000-press)/0.8;
const net=flow*(high-take+(1-bleed/100)*(take-out))-pump;
const heat=flow*bleed/100*(take-670.4);
const boiler=flow*(high-hf)-pump;
return {hf,hg,sf,sg,high,take,xs,ideal,out,quality,pump,net,heat,boiler}}