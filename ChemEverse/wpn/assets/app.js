'use strict';
const $=(s,p=document)=>p.querySelector(s), $$=(s,p=document)=>Array.from(p.querySelectorAll(s));
const fmt=x=>!Number.isFinite(x)?'—':x===0?'0':Math.abs(x)<.01||Math.abs(x)>=1e5?x.toExponential(3):String(Number(x.toFixed(Math.min(4,Math.max(0,3-Math.floor(Math.log10(Math.abs(x))))))));
const escapeHTML=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
$$('[data-math]').forEach(e=>{try{katex.render(e.dataset.math,e,{displayMode:e.classList.contains('mathblock'),throwOnError:false,strict:'ignore'});}catch(err){console.error(err);}});
$('#theme')?.addEventListener('click',()=>{document.documentElement.classList.toggle('dark');try{localStorage.setItem('chemeverse:theme',document.documentElement.dataset.theme=document.documentElement.classList.contains('dark')?'dark':'light');}catch{}});
try{if((localStorage.getItem('chemeverse:theme')|| (matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light'))==='dark')document.documentElement.classList.add('dark');}catch{}
if($('#tracknav')) $('#tracknav').open=window.innerWidth>900;
$$('figure img').forEach(img=>{const open=()=>{const z=$('#zoomimg');z.src=img.src;z.alt=img.alt;$('#savedrawing').href=img.src;const dlg=$('#zoom');dlg.setAttribute('aria-label',img.alt);dlg.showModal();dlg.scrollTop=0;dlg.scrollLeft=img.dataset.half==='1'?dlg.scrollWidth:0;
  z.onload=()=>{dlg.scrollLeft=img.dataset.half==='1'?dlg.scrollWidth:0};};img.addEventListener('click',open);img.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open();}});img.tabIndex=0;img.setAttribute('aria-label',(img.getAttribute('aria-label')||img.alt));});
$('#closezoom')?.addEventListener('click',()=>$('#zoom').close());
const dataEl=$('#lesson-data');
if(dataEl){
 const d=JSON.parse(dataEl.textContent);
 const env={exp:Math.exp,log:Math.log,log10:Math.log10,sqrt:Math.sqrt,min:Math.min,max:Math.max,abs:Math.abs,pow:Math.pow,tanh:Math.tanh,sinh:Math.sinh,cosh:Math.cosh,atan:Math.atan,ceil:Math.ceil,floor:Math.floor,pi:Math.PI};
 let keys=[...Object.keys(env),...d.inputs.map(i=>i.key)];
 const fns=({wpn01:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,fresh,loss,gain,recycle,prod)=>(fresh+recycle),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,fresh,loss,gain,recycle,prod,gross)=>((fresh-loss)-gain),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,fresh,loss,gain,recycle,prod,gross,outlet)=>(outlet+gain),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,fresh,loss,gain,recycle,prod,gross,outlet,steady)=>(recycle/gross),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,fresh,loss,gain,recycle,prod,gross,outlet,steady,share)=>(fresh/prod)],wpn02:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,fin,eff,loss,sf,sd,sl)=>((fin-eff)-loss),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,fin,eff,loss,sf,sd,sl,gap)=>(((sf**2)+(sd**2))+(sl**2)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,fin,eff,loss,sf,sd,sl,gap,varsum)=>(gap/sqrt(varsum)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,fin,eff,loss,sf,sd,sl,gap,varsum,zscore)=>(fin-((gap*(sf**2))/varsum)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,fin,eff,loss,sf,sd,sl,gap,varsum,zscore,fitin)=>(eff+((gap*(sd**2))/varsum)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,fin,eff,loss,sf,sd,sl,gap,varsum,zscore,fitin,fitout)=>(loss+((gap*(sl**2))/varsum)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,fin,eff,loss,sf,sd,sl,gap,varsum,zscore,fitin,fitout,fitloss)=>(sd*sqrt((1-((sd**2)/varsum))))],wpn03:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ma,mb,cap)=>((1000*ma)/50),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ma,mb,cap,af)=>((1000*mb)/(150-cap)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ma,mb,cap,af,bf)=>(ma+((bf*(50-cap))/1000)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ma,mb,cap,af,bf,mid)=>((1000*mid)/50),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ma,mb,cap,af,bf,mid,pin)=>((1000*(ma+mb))/150),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ma,mb,cap,af,bf,mid,pin,total)=>max(pin,total),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ma,mb,cap,af,bf,mid,pin,total,target)=>min(af,((bf*cap)/50)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ma,mb,cap,af,bf,mid,pin,total,target,transfer)=>((target-af)+transfer),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ma,mb,cap,af,bf,mid,pin,total,target,transfer,feed)=>((50*transfer)/feed)],wpn04:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,chlor,sulf,demand,supply)=>((demand*(100-20))/(chlor-20)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,chlor,sulf,demand,supply,rc)=>((demand*(70-10))/(sulf-10)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,chlor,sulf,demand,supply,rc,rs)=>min(rc,rs,demand,supply),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,chlor,sulf,demand,supply,rc,rs,reuse)=>(demand-reuse),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,chlor,sulf,demand,supply,rc,rs,reuse,makeup)=>(supply-reuse),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,chlor,sulf,demand,supply,rc,rs,reuse,makeup,unused)=>(20+(((chlor-20)*reuse)/demand)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,chlor,sulf,demand,supply,rc,rs,reuse,makeup,unused,cmix)=>(10+(((sulf-10)*reuse)/demand))],wpn05:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,avail,cap,days,price,fixed)=>min(avail,cap),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,avail,cap,days,price,fixed,rate)=>(rate*days),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,avail,cap,days,price,fixed,rate,vol)=>(vol*price),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,avail,cap,days,price,fixed,rate,vol,benefit)=>(benefit-fixed),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,avail,cap,days,price,fixed,rate,vol,benefit,margin)=>max(0,margin),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,avail,cap,days,price,fixed,rate,vol,benefit,margin,saving)=>(rate/cap),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,avail,cap,days,price,fixed,rate,vol,benefit,margin,saving,frac)=>max(0,(benefit-(fixed*frac))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,avail,cap,days,price,fixed,rate,vol,benefit,margin,saving,frac,relax)=>(relax-saving)],wpn06:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,hold,wash,eff,feed)=>(wash*eff),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,hold,wash,eff,feed,active)=>(active/hold),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,hold,wash,eff,feed,active,ratio)=>(((1+ratio)+(ratio**2))+(ratio**3)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,hold,wash,eff,feed,active,ratio,factor)=>(feed/factor),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,hold,wash,eff,feed,active,ratio,factor,last)=>(last*(1+ratio)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,hold,wash,eff,feed,active,ratio,factor,last,second)=>(last*((1+ratio)+(ratio**2))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,hold,wash,eff,feed,active,ratio,factor,last,second,first)=>(feed/(1+ratio)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,hold,wash,eff,feed,active,ratio,factor,last,second,first,single)=>(first*active)],wpn07:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,rate,delay,usable,heel,startc,retc)=>min(8,delay),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,rate,delay,usable,heel,startc,retc,fill)=>(rate*fill),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,rate,delay,usable,heel,startc,retc,fill,span)=>(usable-span),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,rate,delay,usable,heel,startc,retc,fill,span,margin)=>(heel+span),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,rate,delay,usable,heel,startc,retc,fill,span,margin,peak)=>(8-fill),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,rate,delay,usable,heel,startc,retc,fill,span,margin,peak,overlap)=>(((heel*startc)+(span*retc))/peak),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,rate,delay,usable,heel,startc,retc,fill,span,margin,peak,overlap,mixed)=>(retc+((mixed-retc)*exp((((-rate)*overlap)/peak)))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,rate,delay,usable,heel,startc,retc,fill,span,margin,peak,overlap,mixed,endc)=>(heel*(endc-startc)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,rate,delay,usable,heel,startc,retc,fill,span,margin,peak,overlap,mixed,endc,mass)=>(retc-(mass/(rate*8)))],wpn08:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ev,cycles,drift,ret,lift)=>(ev/(cycles-1)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ev,cycles,drift,ret,lift,liq)=>(liq-drift),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ev,cycles,drift,ret,lift,liq,purge)=>(ev+liq),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ev,cycles,drift,ret,lift,liq,purge,make)=>(104-ret),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ev,cycles,drift,ret,lift,liq,purge,make,boil)=>(make+boil),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ev,cycles,drift,ret,lift,liq,purge,make,boil,fresh)=>((4.18*ret)*lift),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ev,cycles,drift,ret,lift,liq,purge,make,boil,fresh,heat)=>(100-ret)],wpn09:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ca,so,factor,alpha,beta,gamma)=>((ca*factor)*alpha),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ca,so,factor,alpha,beta,gamma,fc)=>((so*factor)*beta),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ca,so,factor,alpha,beta,gamma,fc,fs)=>(((gamma**2)*(fc/1000))*(fs/1000)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ca,so,factor,alpha,beta,gamma,fc,fs,iap)=>(iap/2.5e-05),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ca,so,factor,alpha,beta,gamma,fc,fs,iap,ratio)=>log10(ratio),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ca,so,factor,alpha,beta,gamma,fc,fs,iap,ratio,si)=>(factor/sqrt(ratio)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ca,so,factor,alpha,beta,gamma,fc,fs,iap,ratio,si,onset)=>(onset-factor)],wpn10:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,feed,loss,gang,moist)=>(10**(18-(2*ph))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,feed,loss,gang,moist,resid)=>(100*(feed-resid)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,feed,loss,gang,moist,resid,extent)=>(2*extent),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,feed,loss,gang,moist,resid,extent,base)=>((0.08895*extent)*(1-(loss/100))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,feed,loss,gang,moist,resid,extent,base,target)=>(target+gang),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,feed,loss,gang,moist,resid,extent,base,target,dry)=>((100*target)/dry),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,feed,loss,gang,moist,resid,extent,base,target,dry,grade)=>(dry/(1-(moist/100))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,feed,loss,gang,moist,resid,extent,base,target,dry,grade,wet)=>((100*(1-(resid/feed)))*(1-(loss/100)))],wpn11:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,outlet,cap,wash,eta,share)=>(100*(feed-outlet)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,outlet,cap,wash,eta,share,load)=>(load/cap),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,outlet,cap,wash,eta,share,load,runs)=>(24/runs),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,outlet,cap,wash,eta,share,load,runs,service)=>(runs*wash),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,outlet,cap,wash,eta,share,load,runs,service,waste)=>((load*96485)/(((86400*50)*eta)*share)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,outlet,cap,wash,eta,share,load,runs,service,waste,current)=>(((current*30)*24)/1000),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,outlet,cap,wash,eta,share,load,runs,service,waste,current,energy)=>((load*(1-share))/share)],wpn12:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,capture,limit,high,demand,buyer)=>((1000*capture)/100),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,capture,limit,high,demand,buyer,collected)=>(0.9*collected),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,capture,limit,high,demand,buyer,collected,finished)=>min(1,((limit-0.1)/(high-0.1))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,capture,limit,high,demand,buyer,collected,finished,passed)=>(passed*finished),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,capture,limit,high,demand,buyer,collected,finished,passed,qualified)=>min(demand,qualified),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,capture,limit,high,demand,buyer,collected,finished,passed,qualified,inside)=>min(buyer,(qualified-inside)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,capture,limit,high,demand,buyer,collected,finished,passed,qualified,inside,sale)=>((1000-inside)-sale),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,capture,limit,high,demand,buyer,collected,finished,passed,qualified,inside,sale,residue)=>((((0.6*inside)+(0.25*sale))-(0.08*collected))-(0.12*residue)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,capture,limit,high,demand,buyer,collected,finished,passed,qualified,inside,sale,residue,value)=>((100*(inside+sale))/1000)],wpn13:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,passage,recovery,flux,transfer,perm)=>(feed*passage),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,passage,recovery,flux,transfer,perm,inlet)=>(0.01*inlet),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,passage,recovery,flux,transfer,perm,inlet,product)=>(80*recovery),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,passage,recovery,flux,transfer,perm,inlet,product,water)=>((inlet-(recovery*product))/(1-recovery)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,passage,recovery,flux,transfer,perm,inlet,product,water,bulk)=>(product+((bulk-product)*exp((flux/transfer)))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,passage,recovery,flux,transfer,perm,inlet,product,water,bulk,wall)=>(0.8*(wall-product)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,passage,recovery,flux,transfer,perm,inlet,product,water,bulk,wall,osm)=>((2+osm)+(flux/perm)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,passage,recovery,flux,transfer,perm,inlet,product,water,bulk,wall,osm,pressure)=>max((pressure/60),(wall/40),(flux/25),(product/0.08)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,passage,recovery,flux,transfer,perm,inlet,product,water,bulk,wall,osm,pressure,index)=>(100-water)],wpn14:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,salt,tariff,steam,coef,eff)=>(2*salt),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,salt,tariff,steam,coef,eff,brine)=>((0.8*brine)+10),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,salt,tariff,steam,coef,eff,brine,pressure)=>((coef*salt)+1),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,salt,tariff,steam,coef,eff,brine,pressure,edwork)=>((2*pressure)/(36*eff)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,salt,tariff,steam,coef,eff,brine,pressure,edwork,rowork)=>(edwork*tariff),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,salt,tariff,steam,coef,eff,brine,pressure,edwork,rowork,edcost)=>(rowork*tariff),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,salt,tariff,steam,coef,eff,brine,pressure,edwork,rowork,edcost,rocost)=>((180*steam)+(1.2*tariff)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,salt,tariff,steam,coef,eff,brine,pressure,edwork,rowork,edcost,rocost,thermal)=>(edcost-thermal),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,salt,tariff,steam,coef,eff,brine,pressure,edwork,rowork,edcost,rocost,thermal,gap)=>(50*gap)],wpn15:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,xin,xout,bcoef,lift,uval,eff)=>((feed*xin)/xout),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,xin,xout,bcoef,lift,uval,eff,brine)=>(feed-brine),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,xin,xout,bcoef,lift,uval,eff,brine,vap)=>(bcoef*xout),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,xin,xout,bcoef,lift,uval,eff,brine,vap,rise)=>(lift-rise),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,xin,xout,bcoef,lift,uval,eff,brine,vap,rise,drive)=>((vap*2300)/3600),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,xin,xout,bcoef,lift,uval,eff,brine,vap,rise,drive,duty)=>(duty/(uval*drive)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,xin,xout,bcoef,lift,uval,eff,brine,vap,rise,drive,duty,area)=>((eff*(350+lift))/lift),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,feed,xin,xout,bcoef,lift,uval,eff,brine,vap,rise,drive,duty,area,cop)=>(duty/cop)],wpn16:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,load,ship,grade,carry,chem)=>(ship*grade),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,load,ship,grade,carry,chem,allow)=>(allow/carry),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,load,ship,grade,carry,chem,allow,limit)=>min(limit,chem),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,load,ship,grade,carry,chem,allow,limit,bound)=>max(0,((load/bound)-carry)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,load,ship,grade,carry,chem,allow,limit,bound,purge)=>(load/(carry+purge)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,load,ship,grade,carry,chem,allow,limit,bound,purge,conc)=>(conc*carry),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,load,ship,grade,carry,chem,allow,limit,bound,purge,conc,cake)=>(purge*conc)],wpn17:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,demand,supply,raw,limit,remove,price,charge,fee)=>(raw*(1-remove)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,demand,supply,raw,limit,remove,price,charge,fee,clean)=>min(supply,demand,((demand*limit)/raw)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,demand,supply,raw,limit,remove,price,charge,fee,clean,direct)=>min(supply,demand,((demand*limit)/clean)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,demand,supply,raw,limit,remove,price,charge,fee,clean,direct,treat)=>(price*(demand-direct)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,demand,supply,raw,limit,remove,price,charge,fee,clean,direct,treat,base)=>(((price*(demand-treat))+(charge*treat))+fee),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,demand,supply,raw,limit,remove,price,charge,fee,clean,direct,treat,base,upgrade)=>(base-upgrade),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,demand,supply,raw,limit,remove,price,charge,fee,clean,direct,treat,base,upgrade,save)=>min(base,upgrade),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,demand,supply,raw,limit,remove,price,charge,fee,clean,direct,treat,base,upgrade,save,opt)=>min(base,(upgrade-fee))],wpn18:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,initial,maximum,start,inlet,limit,flow,duration,capacity)=>(maximum-initial),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,initial,maximum,start,inlet,limit,flow,duration,capacity,space)=>((initial*(limit-start))/(inlet-limit)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,initial,maximum,start,inlet,limit,flow,duration,capacity,space,quality)=>(min(space,quality)/flow),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,initial,maximum,start,inlet,limit,flow,duration,capacity,space,quality,first)=>(first-duration),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,initial,maximum,start,inlet,limit,flow,duration,capacity,space,quality,first,margin)=>min((flow*duration),space,quality),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,initial,maximum,start,inlet,limit,flow,duration,capacity,space,quality,first,margin,held)=>((flow*duration)-held),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,initial,maximum,start,inlet,limit,flow,duration,capacity,space,quality,first,margin,held,divert)=>(((initial*start)+(held*inlet))/(initial+held)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,initial,maximum,start,inlet,limit,flow,duration,capacity,space,quality,first,margin,held,divert,assay)=>(held/(capacity-flow))],wpn19:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,capital,rate,flow,energy,tariff,other,grid,corr)=>(flow*330),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,capital,rate,flow,energy,tariff,other,grid,corr,annual)=>((capital*rate)/(1-((1+rate)**(-15)))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,capital,rate,flow,energy,tariff,other,grid,corr,annual,annuity)=>((annual*energy)*tariff),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,capital,rate,flow,energy,tariff,other,grid,corr,annual,annuity,bill)=>((annuity+bill)+(annual*other)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,capital,rate,flow,energy,tariff,other,grid,corr,annual,annuity,bill,total)=>(total/annual),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,capital,rate,flow,energy,tariff,other,grid,corr,annual,annuity,bill,total,breakfee)=>((annual*energy)*grid),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,capital,rate,flow,energy,tariff,other,grid,corr,annual,annuity,bill,total,breakfee,emissions)=>((energy*tariff)*sqrt((((0.1**2)+(0.2**2))+(((2*corr)*0.1)*0.2))))],wpn20:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,reuse,share,yieldw,tracer,solid,spec)=>((1000-200)-reuse),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,reuse,share,yieldw,tracer,solid,spec,tail)=>(tail*(1-share)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,reuse,share,yieldw,tracer,solid,spec,tail,drain)=>((tail*share)*yieldw),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,reuse,share,yieldw,tracer,solid,spec,tail,drain,distill)=>(200+((tail*share)*(1-yieldw))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,reuse,share,yieldw,tracer,solid,spec,tail,drain,distill,loss)=>((1000-reuse)-distill),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,reuse,share,yieldw,tracer,solid,spec,tail,drain,distill,loss,fresh)=>(400-fresh),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,reuse,share,yieldw,tracer,solid,spec,tail,drain,distill,loss,fresh,margin)=>(tracer*(1-share)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,reuse,share,yieldw,tracer,solid,spec,tail,drain,distill,loss,fresh,margin,liquid)=>min((tracer*share),((solid*share)*spec)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,reuse,share,yieldw,tracer,solid,spec,tail,drain,distill,loss,fresh,margin,liquid,sales)=>((tracer*share)-sales)]})[d.id];
 const calc=v=>{const r={...v},a=[...Object.values(env),...d.inputs.map(i=>r[i.key])];d.calc.forEach((c,j)=>{const n=fns[j](...a);if(!Number.isFinite(n))throw Error(c.key+' is nonfinite');r[c.key]=n;a.push(n);});
  for(const k of ({wpn05:['margin','saving','gap'],wpn09:['si','margin'],wpn12:['sale'],wpn14:['gap','daily'],wpn17:['save']}[d.id]||[]))if(Math.abs(r[k])<(d.id==='wpn09'?1e-12:1e-9))r[k]=0;
  return r;};
 const get=()=>Object.fromEntries(inputs.map(i=>[i.key,Number(control(i.key).value)]));
 const number=Number(d.id.slice(-2)),aux=$('#aux'),menu=$('#plot-choice');
 const inputs=[...d.inputs],responses=[...d.calc];
 if(aux){
  inputs.push({key:'aux',label:aux.dataset.label,unit:aux.dataset.unit,min:0,max:+aux.max,step:+aux.step});
  responses.push({key:'extra',label:aux.dataset.response,unit:aux.dataset.resultUnit});
 }
 const control=k=>k==='aux'?aux:$('#control-'+k);
 const evaluate=v=>{
  const q=calc(v);
  if(aux)q.extra=number===1?Math.max(0,q.aux-q.recycle):number===16?q.aux-q.purge:q.first+q.aux/q.flow;
  return q;
 };
 const colors=['var(--curve1)','var(--curve2)','var(--curve3)'],dash=['','8 4','2 4'];
 const plot=$('#plot'), inspector=$('#inspect-value');
 const inputByKey=k=>inputs.find(i=>i.key===k);
 let xi,yi,fi,related,domain;
 const selectView=option=>{
  domain=null;
  menu.value=option.value;
  const {axis,output,parameters,family,why}=option.dataset;
  xi=inputByKey(axis);yi=responses.find(i=>i.key===output);fi=inputByKey(family);
  related=new Set([axis,...parameters.split(' ').filter(Boolean)]);
  for(const row of $$('.sim-controls [data-input]')){
   const k=row.dataset.input;
   row.classList.toggle('related',related.has(k));
   row.classList.toggle('axis',k===axis);
   const role=k===axis?'Horizontal axis':k===family?'Comparison curves':related.has(k)?'Affects the selected response':'Opens a related plot';
   control(k).setAttribute('aria-description',role);
   row.title=role;
  }
  $('#inspect-name').textContent=xi.label;
  $('#inspect-heading').textContent=fi?'Compare the three curves and export data':'Inspect the curve and export data';
  $('#inspect-help').textContent='Move the guide to read '+(fi?'all three curves':'the curve')+' at another input value. The black dot stays at your operating point.';
  Object.assign(inspector,{min:xi.min,max:xi.max,step:xi.step,value:control(axis).value});
  $('#plot-subject').textContent=option.textContent;
  $('#plot-reason').textContent=why;
 };
 const levels=values=>fi?[fi.min,fi.min<values[fi.key]&&values[fi.key]<fi.max?values[fi.key]:(fi.min+fi.max)/2,fi.max]:[null];
 // Include the actual operating point exactly, even when it falls between grid nodes.
 const coordinates=v=>{
  const selected=[v[xi.key]];
  if($('#curve-inspector').open)selected.push(+inspector.value);
  const grid=Array.from({length:101},(_,j)=>xi.min+(xi.max-xi.min)*j/100);
  const distinct=grid.filter(x=>!selected.some(z=>Math.abs(x-z)<1e-11*(xi.max-xi.min)));
  return [...new Set([...distinct,...selected])].sort((a,b)=>a-b);
 };
 const sample=(v,x,f)=>evaluate({...v,[xi.key]:x,...(fi?{[fi.key]:f}:{})});
 window.waterlab={d,get,calc:evaluate,inputs,responses,levels,sample,coordinates,get xi(){return xi},get yi(){return yi},get fi(){return fi}};
 selectView(menu.options[0]);
 const primary=[
  'share gross outlet intensity','fitin fitout fitloss zscore','target transfer feed cin','reuse makeup cmix smix',
  'saving rate benefit margin','last single active ratio','span margin peak average','fresh make boil purge',
  'si ratio onset margin','grade resid dry yieldpct','current service waste energy','value qualified inside sale',
  'pressure wall product index','gap edcost thermal rocost','area drive duty power','purge conc cake waste',
  'save direct treat opt','first margin held divert','breakfee annual bill uncert','fresh drain distill residue'
 ][number-1].split(' ').map(k=>d.calc.find(c=>c.key===k));
 // Retain sufficient digits to put the number on the same side of a
 // specification as the unrounded comparison, including the stricter buyer.
 const cutoffs={2:{zscore:[-1.96,1.96]},9:{ratio:[1]},10:{grade:[90,95]},
  13:{index:[1],wall:[40],product:[.08],pressure:[60],loadPct:[100]},
  14:{brine:[100],pressure:[80]},15:{area:[200,250]},19:{breakfee:[7]},20:{fresh:[400]}};
 const report=(key,x)=>{
  const display=fmt(x);
  const cutoff=cutoffs[number]?.[key]?.find(z=>Number(display)===z);
  if(cutoff===undefined||Math.abs(x-cutoff)<=1e-10)return display;
  for(let k=5;k<=9;k++){const more=Number(x.toPrecision(k));if(more!==cutoff)return String(more)}
  return String(x);
 };
 const message=v=>{
  const f=fmt;
  switch(number){
   case 1:return `The return supplies ${f(100*v.share)}% of the header flow. `+(v.gain>0?`The tank stores ${f(v.gain)} m³/d, so subtract that amount when you calculate discharge.`:v.gain<0?`The tank releases ${f(-v.gain)} m³/d, so add that amount to the steady discharge.`:'The tank level holds steady. Subtract water losses from intake to find discharge.');
   case 2:return `The raw balance leaves a difference of ${f(v.gap)} m³/d. `+(Math.abs(v.zscore)>1.96?'The mismatch exceeds the 95% threshold. Check the meters before you allocate water.':'The readings pass the 95% consistency check. A shared meter bias can still escape detection.');
   case 3:return (Math.abs(v.pin-v.total)<1e-8?'Both flow limits give the same target.':v.pin>v.total?'The 50 mg/L limit sets the intake.':'The combined load sets the intake.')+` Washer B takes ${f(v.transfer)} m³/d from A and ${f(v.target-v.af)} m³/d of fresh water.`;
   case 4:{const limits=['chloride','sulfate','wash demand','available supply'].filter((_,i)=>Math.abs([v.rc,v.rs,v.demand,v.supply][i]-v.reuse)<1e-8);return `The wash can reuse ${f(v.reuse)} m³/d before it reaches the limit for ${limits.join(' and ')}. Send the remaining ${f(v.unused)} m³/d to treatment.`;}
   case 5:return v.margin>0?`The connection saves CAD ${f(v.saving)} each year after the fixed charge. `+(v.avail>=v.cap?'The pipe already carries its maximum flow.':'More compatible return could increase savings.'):v.margin<0?`The annual benefit falls CAD ${f(-v.margin)} short of the connection charge. Skipping the connection avoids that loss.`:'The benefit exactly covers the connection charge. Both choices break even.';
   case 6:return `The solids contact ${f(v.active)} L of wash per batch. Three countercurrent stages leave ${f(v.last)} mg/L in the retained liquid, compared with ${f(v.single)} mg/L after one contact.`;
   case 7:return (v.margin<0?`The tank needs another ${f(-v.margin)} m³ of usable space. The concentration calculation assumes you provide that space.`:`The tank has ${f(v.margin)} m³ of working space left at peak fill. The heel occupies a further ${f(v.heel)} m³ outside that working volume.`);
   case 8:return v.purge<0?'Drift alone exceeds the allowable liquid loss. Reduce the cycles of concentration to restore a feasible balance.':`The tower replaces ${f(v.ev)} m³/d of evaporation plus ${f(v.liq)} m³/d of liquid losses. Returning condensate reduces boiler makeup by ${f(v.ret)} m³/d.`;
   case 9:return (v.si>0?'The solution exceeds saturation for the model calcium sulfate solid. The index alone cannot predict how quickly scale forms.':v.si<0?'The solution remains below saturation for the model calcium sulfate solid.':'The solution has reached saturation for the model calcium sulfate solid.')+` With these activity coefficients, the model predicts saturation at a concentration factor of ${f(v.onset)}.`;
   case 10:return `At pH ${v.ph.toFixed(2)}, the cake ${v.grade>=90-1e-9?'meets':'falls short of'} the 90% dry grade target. The retained hydroxide can carry up to ${Number((v.target/9).toPrecision(6))} kg/d of gangue at that grade. The feed adds ${f(v.gang)} kg/d.`;
   case 11:return `The bed removes ${f(v.load)} eq/d of the target ion. `+(v.other>1e-9?`The stack also transports ${f(v.other)} eq/d of competing ions, so a smaller target share raises the required current.`:'The target carries all the useful cation charge, so the current is at its lowest for this load and efficiency.');
   case 12:return `Use ${f(v.inside)} kg/d internally first. The buyer takes ${f(v.sale)} kg/d of the remainder. The plant must manage ${f(v.residue)} kg/d of residue across all stages.`;
   case 13:{const binding=['Inlet pressure','Wall salinity','Flux','Permeate salinity'].filter((_,i)=>Math.abs([v.pressure/60,v.wall/40,v.flux/25,v.product/.08][i]-v.index)<1e-8);return `${binding.join(' and ')} ${binding.length>1?'reach':'reaches'} ${report('loadPct',100*v.index)}% of the limit. `+(v.index>1+1e-9?'The membrane train exceeds at least one limit. Check all four before increasing recovery.':'The membrane train meets all four screening limits.');}
   case 14:return (v.gap===0?'EDR and evaporation have equal energy costs.':`EDR costs CAD ${f(Math.abs(v.gap))}/m³ ${v.gap>0?'more':'less'} than evaporation.`)+(v.brine>100?' Exclude EDR because brine exceeds 100 g/L.':'')+(v.pressure>80?' Exclude RO because pressure exceeds 80 bar.':'');
   case 15:return `The brine boils ${f(v.rise)} K above the pure solvent, leaving ${f(v.drive)} K for heat transfer. `+(v.area>250?`The heater needs ${f(v.area-250)} m² more than the installed 250 m².`:`The installed heater has ${f(250-v.area)} m² to spare at this duty.`);
   case 16:return v.purge>0?`The ${v.limit<=v.chem?'product grade':'liquor concentration'} limit sets the purge. The liquor on the cake carries ${f(v.cake)} kg/d of tracer and the purge carries ${f(v.waste)} kg/d.`:'The liquor on the crystals can carry the entire tracer load. This balance requires no additional purge.';
   case 17:return `Polishing lets the plant reuse an extra ${f(v.treat-v.direct)} m³/d. `+(v.save>0?`This saves CAD ${f(v.save)}/d after treatment and installation charges.`:v.save<0?`Direct reuse costs CAD ${f(-v.save)}/d less at this tariff.`:'Direct reuse and full polishing cost the same.');
   case 18:return (Math.abs(v.space-v.quality)<1e-8?'The tank reaches both limits together.':v.space<v.quality?'The tank runs out of space first.':'The mixture reaches its concentration limit first.')+(v.margin<0?` Divert ${f(v.divert)} m³ during the remaining ${f(-v.margin)} h of the outage.`:` The primary tank covers the outage with ${f(v.margin)} h to spare.`);
   case 19:return (v.breakfee<=7?'The avoided fee of CAD 7/m³ covers the modelled cost.':'The avoided fee of CAD 7/m³ falls short of the modelled cost.')+` Each CAD 0.01/kWh rise in the tariff adds CAD ${f(v.energy*.01)}/m³ to the break-even fee.`;
   case 20:{const flow=v.tail*v.share;return (flow>220+1e-8?`The final stage exceeds capacity by ${f(flow-220)} m³/d. Treat these flows as hypothetical.`:v.drain>1e-8?`The plant still discharges ${f(v.drain)} m³/d of liquid.`:'The plant achieves zero liquid discharge within the 220 m³/d capacity.')+(v.margin< -1e-8?' Intake exceeds the 400 m³/d target.':' Intake meets the 400 m³/d target.');}
  }
 };
 const unit=i=>i.unit==='1'?'':i.unit;
 const caption=i=>i.label+(unit(i)?' ('+i.unit+')':'');
 const value=(i,x)=>(i.key==='ph'?x.toFixed(2):report(i.key,x))+(unit(i)?' '+unit(i):'');
 const tick=x=>Math.abs(x)<1e-12?'0':Math.abs(x)>=1e5?Number((x/1e6).toPrecision(4))+'M':Math.abs(x)>=10000?Number((x/1000).toPrecision(4))+'k':String(Number(x.toPrecision(4)));
 const axisLabel=i=>{const label=caption(i);return (label.length>32?'<tspan textLength="268" lengthAdjust="spacingAndGlyphs">'+escapeHTML(label)+'</tspan>':escapeHTML(label))};
 const graph=(values,full=true)=>{
  const check=Number(inspector.value),actual=evaluate(values),fm=levels(values);
  const xs=coordinates(values);
  const series=fm.map(f=>xs.map(x=>sample(values,x,f)[yi.key]));
  const iv=fm.map(f=>sample(values,check,f)[yi.key]);
  const inspectExtrema=$('#curve-inspector').open?iv:[];
  // Preserve the y scale as a parameter moves the curve. Refit on a new
  // preset or plot, or if the old scale would hide most of the variation.
  const low=Math.min(...series.flat(),actual[yi.key],...inspectExtrema),high=Math.max(...series.flat(),actual[yi.key],...inspectExtrema);
  const span=high-low, pad=span<1e-12*Math.max(1,Math.abs(high))?Math.max(1,Math.abs(low)*.05):span*.12;
  let lo=low-pad,hi=high+pad;
  if(low>=0)lo=Math.max(0,lo);
  if(yi.unit==='%'&&high<=100)hi=Math.min(100,hi);
  if(domain&&domain.hi-domain.lo<=2.8*(hi-lo)&&low<domain.hi&&high>domain.lo){
   if(low>=domain.lo)lo=domain.lo;
   if(high<=domain.hi)hi=domain.hi;
  }
  domain={lo,hi};
  const left=97,right=380,top=21,bottom=300,X=x=>left+(x-xi.min)/(xi.max-xi.min)*(right-left),Y=y=>bottom-(y-lo)/(hi-lo)*(bottom-top);
  const open=$('#curve-inspector').open;
  let out='<title id="plot-name">'+escapeHTML(yi.label+' against '+xi.label)+'</title><desc id="plot-desc">'+escapeHTML('Current point at '+value(xi,values[xi.key])+', '+value(yi,actual[yi.key])+(fi?'. The lines compare '+fi.label+'.':'.'))+'</desc>';
  // Keep the response range while placing the grid at readable increments.
  const rough=(hi-lo)/4, scale=10**Math.floor(Math.log10(rough));
  const step=[1,1.5,2,2.5,3,4,5,6,8,10].map(r=>r*scale).reduce((a,b)=>Math.abs(a-rough)<=Math.abs(b-rough)?a:b);
  for(let i=Math.ceil(lo/step-1e-10);i<=Math.floor(hi/step+1e-10);i++){
   const y=i*step,py=Y(y);
   out+=`<path d="M${left} ${py}H${right}" stroke="var(--rule)"/><text x="${left-9}" y="${py+5}" text-anchor="end">${tick(y)}</text>`;
  }
  for(let i=0;i<=4;i++){
   const x=xi.min+(xi.max-xi.min)*i/4,px=X(x);
   out+=`<path d="M${px} ${top}V${bottom}" stroke="var(--rule)"/><text x="${px}" y="${bottom+22}" text-anchor="middle">${tick(x)}</text>`;
  }
  out+=`<path d="M${left} ${top}V${bottom}H${right}" fill="none" stroke="var(--muted)"/><g font-weight="600"><text x="${(left+right)/2}" y="349" text-anchor="middle">${axisLabel(xi)}</text><text x="20" y="160" text-anchor="middle" transform="rotate(-90 20 160)">${axisLabel(yi)}</text></g>`;
  if(lo<0&&hi>0)out+=`<path d="M${left} ${Y(0)}H${right}" stroke="currentColor" stroke-dasharray="5 4"/>`;
  series.forEach((ys,j)=>{out+=`<polyline points="${xs.map((x,i)=>X(x)+','+Y(ys[i])).join(' ')}" stroke="${colors[j]}" stroke-width="3.2" fill="none" stroke-dasharray="${dash[j]}"/>`;});
  if(open){
   out+=`<path d="M${X(check)} ${top}V${bottom}" stroke="currentColor" stroke-dasharray="4 4" opacity=".7"/>`;
   iv.forEach((v,j)=>{out+=`<circle cx="${X(check)}" cy="${Y(v)}" r="5" fill="${colors[j]}" stroke="#fff"/>`;});
  }
  out+=`<circle cx="${X(values[xi.key])}" cy="${Y(actual[yi.key])}" r="6.5" fill="#15191e" stroke="#fff" stroke-width="2"/>`;
  plot.innerHTML=out;
  const current=value(yi,actual[yi.key]);
  const point=fi?series[fm.indexOf(values[fi.key])]:series[0];
  const flat=Math.max(...point)-Math.min(...point)<1e-12*Math.max(1,...point.map(Math.abs));
  $('#plot-reading').innerHTML=`<span>${escapeHTML(yi.label)}</span><b>${escapeHTML(current)}</b>`;
  $('#legend').innerHTML=(fi?'<strong>'+escapeHTML(caption(fi))+'</strong>'+fm.map((v,j)=>`<span style="--color:${colors[j]}">${fmt(v)}</span>`).join(''):'')+`<small>${escapeHTML(xi.label)} · ${escapeHTML(value(xi,values[xi.key]))}</small>`;
  $('#inspect-out').textContent=value(xi,check);
  $('#inspect-results').innerHTML=iv.map((v,j)=>`<span style="--color:${colors[j]}">${escapeHTML(fi?value(fi,fm[j]):value(xi,check))} → ${escapeHTML(value(yi,v))}</span>`).join('');
  if(full){
   $('#plot-reason').textContent=menu.selectedOptions[0].dataset.why+(flat?' With your other settings fixed, this response stays constant over the whole horizontal range.':'');
   inputs.forEach(i=>{
    const s=value(i,values[i.key]);
    $(i.key==='aux'?'#auxval':'#val-'+i.key).textContent=s;
    control(i.key).setAttribute('aria-valuetext',s);
   });
   $('#metrics').innerHTML=primary.map(c=>`<div><div><b data-result="${c.key}">${report(c.key,actual[c.key])}</b> <strong>${escapeHTML(unit(c))}</strong></div><small>${escapeHTML(c.label)}</small></div>`).join('');
   const closeToLimit=responses.some(r=>report(r.key,actual[r.key])!==fmt(actual[r.key]));
   $('#insight').textContent=message(actual)+(closeToLimit?' The result is close to a limit. The model uses the unrounded value for its decision and shows extra digits here.':'');
   $('#modelresults').innerHTML='<thead><tr><th>Calculated quantity</th><th>Value</th><th>Units</th></tr></thead><tbody>'+responses.map(c=>`<tr data-key="${c.key}"><td>${escapeHTML(c.label)}</td><td>${report(c.key,actual[c.key])}</td><td>${escapeHTML(c.unit)}</td></tr>`).join('')+'</tbody>';
  }
 };
 let previous;
 const render=()=>{try{const v=get();graph(v);previous=v;}catch(e){console.error(e);$('#metrics').textContent='Invalid model state: '+e.message;}};
 menu.addEventListener('change',()=>{selectView(menu.selectedOptions[0]);render()});
 $$('[data-case]').forEach(btn=>btn.addEventListener('click',()=>{
  $$('[data-case]').forEach(b=>b.setAttribute('aria-pressed',String(b===btn)));
  d.inputs.forEach(i=>control(i.key).value=i[btn.dataset.case]);
  if(aux)aux.value=aux.defaultValue;
  domain=null;
  inspector.value=control(xi.key).value;
  render();
 }));
 inputs.forEach(i=>control(i.key).addEventListener('input',()=>{
  $$('[data-case]').forEach(b=>b.setAttribute('aria-pressed','false'));
  // A binding constraint can mask a genuine input relationship. When that
  // happens, show the input along its own axis so the flat region is visible.
  const now=get();
  if(i.key!==xi.key && (!related.has(i.key) || (previous && evaluate(previous)[yi.key]===evaluate(now)[yi.key])))selectView(Array.from(menu.options).find(o=>o.dataset.axis===i.key));
  render();
 }));
 $('#curve-inspector').addEventListener('toggle',()=>graph(get(),false));
 inspector.addEventListener('input',()=>graph(get(),false));render();
 $$('.practice').forEach(p=>$('.checkpractice',p).addEventListener('click',()=>{const input=$('.practice-answer',p),got=Number(input.value),want=Number($('.checkpractice',p).dataset.answer);$('.feedback',p).textContent=input.value===''?'Enter a numerical value.':Math.abs(got-want)<=Math.max(1e-8,.005*Math.abs(want))?'Correct within 0.5% numerical tolerance.':'Not yet. Review the units, equation and intermediate values.';}));
 $('#quizform').addEventListener('submit',e=>{e.preventDefault();let score=0,count=0;d.quiz.forEach((q,j)=>{const a=$('input[name="quiz'+j+'"]:checked');const ok=a&&Number(a.value)===q.correct;if(a)count++;if(ok)score++;$('#feedback-'+j).textContent=(ok?'Correct. ':a?'Not correct. ':'Not answered. ')+q.why;});$('#score').textContent=score+' / '+d.quiz.length+' correct · '+count+' answered';});
 $('#quizform').addEventListener('reset',()=>{$('#score').textContent='';$$('.quizitem .feedback').forEach(e=>e.textContent='');});
}

// Give KaTeX the full expression first. Break only the rows which need it.
// Each alternative preserves the operators, group boundaries and unit labels.
function equationLayouts(tex) {
 const rows = a => String.raw`\begin{aligned}&${a.join('\\\\[3pt]&')}\end{aligned}`;
 const split = (s,pattern) => {
   let depth=0,start=0,parts=[];
   for(const m of s.matchAll(/\\left\(|\\right\)|\\cdot\s*|[{}()\[\],+=\-]/g)){
     const t=m[0];
     if(t==='{'||t.endsWith('(')||t==='[')depth++;
     else if(t==='}'||t.endsWith(')')||t===']')depth--;
     else if(!depth && m.index>start && pattern.test(t)){
       const end=m.index+(t===','?1:0);
       parts.push(s.slice(start,end));start=end;
     }
   }
   parts.push(s.slice(start));
   return parts;
 };
 const lines=(s,multiply)=>{
   let list=split(s,/[+\-]/);
   if(multiply)list=list.flatMap(t=>split(t,/^\\cdot/));
   return list.map((t,i)=>i?'{}'+t:t);
 };
 const aligned=(lhs,list)=>String.raw`\begin{aligned}${lhs}&\approx ${list.join('\\\\[3pt]&')}\end{aligned}`;
 // Restructure the inside of a fraction or a min/max before splitting a product.
 function nested(s,multiply){
   const group=(v)=>{
     const a=lines(v,multiply);
     return a.length>1?rows(a):v;
   };
   function walk(index,until=''){
     let out='';
     while(index<s.length){
       if(until && s.startsWith(until,index))return [out,index+until.length];
       const par=s.startsWith('\\left(',index);
       if(par||s[index]==='{'){
         const begin=par?'\\left(':'{',end=par?'\\right)':'}';
         const [inner,next]=walk(index+begin.length,end);
         let formatted=inner;
         if(par){
           const args=split(inner,/,/);
           if(args.length>1)formatted=rows(args.map(v=>group(v)));
           else if(multiply)formatted=group(inner);
         }else if(!/\\(?:text|mathrm)$/.test(out) && /\\(?:frac|sqrt)$|\}$/.test(out)){
           formatted=group(inner);
         }
         out+=begin+formatted+end;
         index=next;
       }else out+=s[index++];
     }
     return [out,index];
   }
   return walk(0)[0];
 }
 const choices=new Set([tex]);
 if(tex.includes('\\approx ')&&!tex.includes('\\begin')){
   const [lhs,...rest]=tex.split('\\approx '), body=rest.join('\\approx ');
   const shorter=body.replace(/\\left\((\d+(?:\.\d+)?\\,\\text\{[^{}]+\})\\right\)(?!\^|\}\^)/g,'$1');
   for(const s of [body,shorter]){
     const terms=lines(s,false);
     if(terms.length>1)choices.add(aligned(lhs,terms));
     if(s!==body&&terms.length===1)choices.add(lhs+'\\approx '+s);
   }
   const a=lines(nested(shorter,false),false);
   choices.add(aligned(lhs,a));
   const b=lines(nested(shorter,true),true);
   choices.add(aligned(lhs,b));
   choices.add(rows([lhs+'\\approx{}',...b]));
 }else if(!tex.includes('\\begin')&&tex.includes('\\quad')){
   choices.add(rows(tex.split(/\\quad\s*/)));
 }else if(tex.includes('=')&&!tex.startsWith('\\begin')){
   const [lhs,...pieces]=split(tex,/=/);
   if(!pieces.length)return [...choices];
   const eq=lhs.length, rhs=tex.slice(eq+1);
   if(pieces.length>1)choices.add(String.raw`\begin{aligned}${lhs}&${pieces.join('\\\\[3pt]&')}\end{aligned}`);
   if(!rhs.includes('\\begin')){
     const sum=lines(rhs,false);
     if(sum.length>1)choices.add(String.raw`\begin{aligned}${lhs}&=${sum.join('\\\\[3pt]&')}\end{aligned}`);
     const args=rhs.match(/^(\\(?:min|max))\((.+)\)$/);
     if(args){
       const parts=split(args[2],/,/);
       if(parts.length>1)choices.add(lhs+'='+args[1]+'\\left('+rows(parts)+'\\right)');
     }
   }
   choices.add(rows([tex.slice(0,eq+1)+'{}',rhs]));
   if(rhs.startsWith('\\begin{cases}')){
     const stacked=rhs.replace('1000(1-c/50)/(150-c)','\\dfrac{1000(1-c/50)}{150-c}').replace('1000/150','\\dfrac{1000}{150}');
     choices.add(rows([tex.slice(0,eq+1)+'{}',stacked]));
   }
 }
 return [...choices];
}

// A comma between symbols is a break opportunity. Commas inside a
// subscript or function belong to that symbol and remain together.
function wrapSymbolLists(){
 for(const cell of $$('.term-table .math[data-math]')){
   const tex=cell.dataset.math;
   let depth=0,start=0,items=[];
   for(let i=0;i<tex.length;i++){
     if('{('.includes(tex[i]))depth++;
     if('})'.includes(tex[i]))depth--;
     if(tex[i]===','&&!depth){items.push(tex.slice(start,i+1));start=i+1}
   }
   if(!items.length)continue;
   items.push(tex.slice(start));
   cell.classList.add('symbol-list');
   cell.replaceChildren(...items.map(item=>{
     const node=document.createElement('span');
     katex.render(item,node,{strict:'ignore'});
     return node;
   }));
 }
}
wrapSymbolLists();
function fitLessonMath(){
 const targets=$$('.equation[data-math]');
 if(!targets.length)return;
 const cache=new WeakMap();
 const paint=(e,tex)=>katex.render(tex,e,{displayMode:true,throwOnError:true,strict:'ignore'});
 const measure=e=>e.querySelector('.katex-display').getBoundingClientRect().width;
 function fit(items,refresh=false){
   let tasks=[];
   for(const e of items){
     if(!e.clientWidth)continue;
     const css=getComputedStyle(e);
     const width=e.clientWidth-parseFloat(css.paddingLeft)-parseFloat(css.paddingRight)-2;
     const key=width+' '+css.fontSize;
     if(width<=0||(!refresh&&cache.get(e)===key))continue;
     cache.set(e,key);
     tasks.push({e,width,i:0,first:!e.hasAttribute('data-layout')});
   }
   for(const t of tasks){
     t.e.style.removeProperty('--equation-scale');
     if(!t.first && t.e.dataset.layout==='wrapped')paint(t.e,t.e.dataset.math);
   }
   while(tasks.length){
     for(const t of tasks)t.size=measure(t.e);
     const pending=[];
     for(const t of tasks){
       const {e,width,size}=t;
       if(size>width){
         t.options??=equationLayouts(e.dataset.math);
         if(!t.best||size<t.best.size)t.best={size,i:t.i};
         if(size>width*1.045&&t.i+1<t.options.length){
           paint(e,t.options[++t.i]);pending.push(t);continue;
         }
         if(t.i!==t.best.i)paint(e,t.options[t.i=t.best.i]);
         e.style.setProperty('--equation-scale',String((width-1)/t.best.size));
       }
       e.dataset.layout=t.i?'wrapped':'single';
     }
     tasks=pending;
   }
 }
 // Closed explanations have no width until opened. Observe the available
 // content width so they also reflow after rotation or a sidebar change.
 const observer=new ResizeObserver(entries=>fit(entries.map(x=>x.target)));
 targets.forEach(e=>observer.observe(e));
 document.fonts.ready.then(()=>fit(targets));
 document.fonts.addEventListener('loadingdone',()=>fit(targets,true));
}
fitLessonMath();

// WPN uses the same progress records as the main catalogue and My Learning.
const current=$('.lesson')?.dataset.slug;
const studyKey='chemeverse:study:v1',doneKey='chemeverse:done:v1';
let progress={done:[],saved:[]};
function study(){
 const record={version:1,recent:[],bookmarks:[],attempts:[],...JSON.parse(localStorage.getItem(studyKey)||'{}')};
 const done=JSON.parse(localStorage.getItem(doneKey)||'[]');
 if(![record.recent,record.bookmarks,record.attempts,done].every(Array.isArray))throw Error('Invalid progress');
 return {record,done};
}
function readProgress(){
 try{
  const {record,done}=study(),wpn=x=>/^wpn-(0[1-9]|1[0-9]|20)$/.test(x);
  progress={done:done.filter(wpn),saved:record.bookmarks.filter(wpn)};
 }catch{}
}
function updateStudy(key,result){
 try{
  const {record,done}=study(),change=a=>a.includes(current)?a.filter(x=>x!==current):[current,...a];
  if(key==='recent')record.recent=[current,...record.recent.filter(x=>x!==current)].slice(0,12);
  if(key==='saved')record.bookmarks=change(record.bookmarks);
  if(key==='attempt')record.attempts=[{slug:current,time:Date.now(),...result},...record.attempts].slice(0,500);
  if(key==='done'||(key==='attempt'&&!result.missed.length&&!done.includes(current)))localStorage.setItem(doneKey,JSON.stringify(change(done)));
  if(key!=='done')localStorage.setItem(studyKey,JSON.stringify(record));
 }catch{
  if(key==='done'||key==='saved'){const a=progress[key];progress[key]=a.includes(current)?a.filter(x=>x!==current):[current,...a]}
  if(current)$('#save-lesson').title='Progress is temporary because browser storage is unavailable.';
 }
 syncProgress();
}
function syncProgress(){readProgress();paint()}
addEventListener('pageshow',syncProgress);
addEventListener('storage',e=>{if(!e.key||[studyKey,doneKey].includes(e.key))syncProgress()});
function toggle(k){updateStudy(k)}
if(current){
 updateStudy('recent');
 $('#quizform').addEventListener('submit',()=>{
   const d=JSON.parse(dataEl.textContent); const missed=d.quiz.flatMap((q,i)=>Number($('input[name="quiz'+i+'"]:checked')?.value)===q.correct?[]:[i+1]);
   updateStudy('attempt',{total:d.quiz.length,right:d.quiz.length-missed.length,missed});
 });
}else readProgress();
function paint(){
 const rows=$$('li[data-slug]');
 rows.forEach(row=>{const k=row.dataset.slug,done=progress.done.includes(k);row.classList.toggle('done',done);$('small',row).textContent=done?'Complete':progress.saved.includes(k)?'Saved':''});
 if(current){
  $('#tbar').style.width=progress.done.length*5+'%';$('#tcount').textContent=progress.done.length+'/20';
  const done=progress.done.includes(current),saved=progress.saved.includes(current);
  $('#done-state').hidden=!done;$('#mark-done').textContent=done?'Mark incomplete':'Mark complete';
  $('#save-lesson').textContent=saved?'Bookmarked':'Bookmark';$('#save-lesson').setAttribute('aria-pressed',saved)
 }else{
  $('#tally').textContent=progress.done.length?' · '+progress.done.length+' complete':'';
  const next=rows.find(x=>!progress.done.includes(x.dataset.slug));
  if(!next){$('#start').href='#outline';$('#start').textContent='Review all 20 lessons'}else if(!progress.done.length){$('#start').href=$('a',next).href;$('#start').textContent='Start WPN01 →'}else {$('#start').href=$('a',next).href;$('#start').textContent='Continue '+next.dataset.slug.toUpperCase()+' →'}
 }
}
$('#mark-done')?.addEventListener('click',()=>toggle('done'));$('#save-lesson')?.addEventListener('click',()=>toggle('saved'));paint();
if(current){
 const links=$$('.toc ol a');function sync(){const a=links.filter(el=>$(el.hash).getBoundingClientRect().top<=120).pop()||links[0];links.forEach(el=>el.classList.toggle('on',a===el))}
 addEventListener('scroll',sync,{passive:true});sync();
 const menu=$('#tracknav'), side=$('.side');
 let compact;
 function showCurrentLesson(){
  if(compact || !menu.open)return;
  const row=menu.querySelector('[aria-current="page"]');
  const bounds=side.getBoundingClientRect(), link=row.getBoundingClientRect();
  if(link.bottom>bounds.bottom-18 || link.top<bounds.top)
    side.scrollTop+=link.top-bounds.top-side.clientHeight*.58;
 }
 // A newly embedded lesson may initially have a provisional viewport.
 // Keep a learner's open mobile menu intact during same-breakpoint resizes.
 function layoutMenu(){
  const narrow=window.innerWidth<=900;
  if(narrow!==compact || !narrow)menu.open=!narrow;
  compact=narrow;
  showCurrentLesson();
 }
 layoutMenu();
 addEventListener('resize',layoutMenu,{passive:true});
 addEventListener('pageshow',layoutMenu);
 document.fonts.ready.then(layoutMenu);
}

;(()=>{
{
      const root = document.body.dataset.root || './';
      const dlg = document.getElementById('search');
      const q = document.getElementById('q');
      const list = document.getElementById('results');
      let timer = 0;
      const cache = new Map();
      const esc = (s) => s.replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
      function load(name) {
        if (!cache.has(name)) cache.set(name, fetch(root + name).then(r => {
          if (!r.ok) throw Error();
          return r.json();
        }).catch(() => {cache.delete(name);return [];}));
        return cache.get(name);
      }
      async function run(full = false) {
        const term = q.value.trim().toLowerCase();
        if (!term) { list.innerHTML = ''; return; }
        const words = term.split(/\s+/).filter(Boolean);
        const labs = 'assets/lab34-search.json';
        const summary = (await Promise.all(['search-summary.json', labs].map(load))).flat();
        let docs = summary;
        if (full || !docs.some(d => words.every(w => d.title.toLowerCase().includes(w)))) {
          const sources = ['search-index.json', labs, 'wpn/search.json', 'tea/search.json', 'eqp/search.json', 'gai/search.json', 'assets/ads8/search.json',
            'assets/ihd531/search.json', 'assets/cap15/search.json', 'assets/tph8/search.json'];
          const unique = new Map(summary.map(d => [d.url,d]));
          for (const d of (await Promise.all(sources.map(load))).flat()) unique.set(d.url,d);
          docs = [...unique.values()];
        }
        if (term !== q.value.trim().toLowerCase()) return;
        const hits = docs.map((d) => {
          const t = d.text.toLowerCase(), ti = d.title.toLowerCase();
          let score = ti.includes(term) ? 100 : 0;
          for (const w of words) {
            if (!t.includes(w) && !ti.includes(w)) return null;
            score += (ti.includes(w) ? 10 : 0) + t.split(w).length - 1;
          }
          const at = Math.max(0, t.indexOf(words[0]) - 60);
          return { d, score, ex: d.text.slice(at, at + 160) };
        }).filter(Boolean).sort((a, b) => b.score - a.score).slice(0, 8);
        const re = new RegExp('(' + words.map((w) => w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|') + ')', 'gi');
        list.innerHTML = hits.length ? hits.map(({ d, ex }) =>
          `<li><a href="${esc(root + d.url)}"><b>${esc(d.title)}</b><span>…${esc(ex).replace(re, '<mark>$1</mark>')}…</span></a></li>`).join('')
          : '<li class="muted" style="padding:12px">No matches. Try a shorter term or another spelling.</li>';
        if (!docs.length) list.textContent = 'Search unavailable. Check the connection and try again.';
        if (docs === summary) {
          const more = document.createElement('button');
          more.type = 'button';
          more.textContent = 'Search full lesson text';
          more.onclick = () => run(true);
          const row = document.createElement('li');
          row.append(more);
          list.append(row);
        }
      }
      document.getElementById('open-search').addEventListener('click', () => { dlg.showModal(); q.focus(); });
      addEventListener('keydown', (e) => {
        if (document.querySelector('dialog[open]:not(#search)')) return;
        if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); dlg.open ? dlg.close() : (dlg.showModal(), q.focus()); }
      });
      q.addEventListener('keydown', e => {
        if (e.key === 'Escape') { e.preventDefault(); dlg.close(); }
        if (e.key === 'Enter') { e.preventDefault(); clearTimeout(timer); run(); }
      });
      q.addEventListener('input', () => { clearTimeout(timer); timer = window.setTimeout(run, 150); });
      document.getElementById('search-form').addEventListener('submit', (e) => { if (e.submitter?.getAttribute('value') !== 'close') { e.preventDefault(); run(); } });
    }
})();

;(()=>{
// The parts of the runnable Python box that need no browser: colouring, package names, comparison and messages.

const KEYWORDS = new Set('False None True and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield'.split(' '));
const BUILTINS = new Set('abs all any bool dict enumerate filter float format int isinstance len list map max min next open pow print range reversed round set sorted str sum tuple zip'.split(' '));
const TOKEN = /(#[^\n]*)|((?:\b[rRbBuUfF]{1,2})?(?:"""[\s\S]*?(?:"""|$)|'''[\s\S]*?(?:'''|$)|"(?:\\[\s\S]|[^"\\\n])*"?|'(?:\\[\s\S]|[^'\\\n])*'?))|(\b(?:0[xX][\da-fA-F_]+|\d[\d_]*(?:\.[\d_]*)?(?:[eE][+-]?\d+)?j?)|\.\d+(?:[eE][+-]?\d+)?)|([A-Za-z_]\w*)/g;
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

/** Python source as HTML with <i class="…"> around comments, strings, numbers, keywords and built-ins. */
function highlight(code) {
  let out = '', at = 0, prev = '';
  for (const m of code.matchAll(TOKEN)) {
    const [t, com, str, num, name] = m;
    out += esc(code.slice(at, m.index));
    const attr = code[m.index - 1] === '.';
    const c = com ? 'c' : str ? 's' : num ? 'n' : prev === 'def' || prev === 'class' ? 'd' : !attr && KEYWORDS.has(name) ? 'k' : !attr && BUILTINS.has(name) ? 'b' : '';
    out += c ? `<i class="${c}">${esc(t)}</i>` : esc(t);
    at = m.index + t.length;
    prev = name || '';
  }
  return out + esc(code.slice(at));
}

const lineNumbers = (code) => code.split('\n').map((_, i) => i + 1).join('\n');

// Import name → package name.
const PACKAGES = { numpy: 'numpy', scipy: 'scipy', pandas: 'pandas', matplotlib: 'matplotlib', CoolProp: 'coolprop', iapws: 'iapws', openpyxl: 'openpyxl' };

/** Add-on packages a script imports, and roughly how much they download the first time. */
function packagesFor(code) {
  const found = new Set();
  for (const m of code.matchAll(/(?:^|;)[ \t]*(?:from[ \t]+(\w+)[\w.]*[ \t]+import\b|import[ \t]+([^\n#;]+))/gm)) {
    if (m[1]) found.add(m[1]);
    else for (const part of m[2].split(',')) found.add(part.trim().split(/[.\s;]/)[0]);
  }
  // pandas reads and writes Excel files through openpyxl, without an import in the script
  if (found.has('pandas') && /\b(?:to_excel|read_excel|ExcelWriter|ExcelFile)\b/.test(code)) found.add('openpyxl');
  const names = [...found].filter((n) => Object.hasOwn(PACKAGES, n));
  const list = names.map((n) => PACKAGES[n]);
  // pandas and zoneinfo read time zones from the tzdata package in the browser
  if (found.has('zoneinfo') || (found.has('pandas') && /\btz\b|tz_|America\/|UTC/.test(code))) list.push('tzdata');
  // Megabytes to download: numpy 3, scipy 14, pandas 5, matplotlib 10, CoolProp 5; the shared parts count once.
  const base = names.some((n) => n !== 'openpyxl') ? 3 : 0;
  const has = (n) => names.includes(n);
  const mb = base + (has('scipy') || has('iapws') ? 14 : 0) + (has('pandas') ? 5 : 0) + (has('matplotlib') || has('CoolProp') ? 10 : 0) + (has('CoolProp') ? 5 : 0) + (has('openpyxl') ? 1 : 0);
  return { names: list, shown: list.filter((n) => n !== 'tzdata'), mb };
}

const tidy = (s) => s.replace(/\r/g, '').split('\n').map((l) => l.trimEnd()).join('\n').trim();
const sameOutput = (a, b) => tidy(a) === tidy(b);

/** The part of a Python error that is about the reader's script, and a plain-words hint where one helps. */
function explainError(text) {
  const at = text.search(/^ *File "script\.py"/m);
  let trace = (at > 0 && text.startsWith('Traceback') ? 'Traceback (most recent call last):\n' + text.slice(at) : text).trim();
  const lines = [...trace.matchAll(/File "script\.py", line (\d+)/g)];
  const line = lines.length ? Number(lines.at(-1)[1]) : 0;
  const kind = trace.split('\n').findLast((l) => /^\w[\w.]*(?::|$)/.test(l)) ?? '';
  if (/^ModuleNotFoundError/.test(kind)) trace = trace.slice(0, trace.indexOf(kind) + kind.length); // drop Pyodide's advice for programmers
  let hint = '';
  if (/^EOFError/.test(kind)) hint = 'input() does not work here. Set the value in the code instead, for example T = 80.';
  else if (/^SystemExit/.test(kind)) hint = 'The script ended itself early with sys.exit().';
  else if (/^ModuleNotFoundError/.test(kind)) hint = 'This editor includes the bundled Python standard library. To use an additional package, download the script and run it in a Python environment with that package installed.';
  else if (/^(IndentationError|TabError)/.test(kind)) hint = 'Check the spaces at the start of the line: lines in the same block need the same number.';
  else if (/^SyntaxError/.test(kind)) hint = 'Python could not read the line. Look for a missing bracket, quote mark or colon, on this line or the one before.';
  else if (/^NameError/.test(kind)) hint = 'Check the spelling, and that the name is set on an earlier line.';
  else if (/^AssertionError: \w/.test(kind)) hint = `The script checks its inputs: ${kind.slice(16).trim()}.`;
  else if (/^ZeroDivisionError/.test(kind)) hint = 'A denominator is zero. Check the inputs that you changed.';
  else if (/^ValueError: (math domain|expected a (non-negative|positive))/.test(kind)) hint = 'A logarithm or square root was given a number outside its range. Check the inputs that you changed.';
  return { trace, line, hint };
}

const lineStart = (text, at) => (at ? text.lastIndexOf('\n', at - 1) + 1 : 0);

/** Enter keeps the indentation of the line, and goes one step deeper after a colon. */
function enterAt(text, start, end) {
  const from = lineStart(text, start);
  const line = text.slice(from, start);
  const indent = line.match(/^[ \t]*/)[0];
  const bare = highlight(line).replace(/<i class="[cs]">.*?<\/i>/g, ''); // a colon in a comment or a text does not open a block
  const deeper = /:\s*$/.test(bare) ? '    ' : '';
  const add = '\n' + indent + deeper;
  return { text: text.slice(0, start) + add + text.slice(end), at: start + add.length };
}

/** Tab indents and Shift+Tab un-indents the selected lines; with no selection Tab adds spaces to the next stop. */
function tabAt(text, start, end, back) {
  const from = lineStart(text, start);
  if (!back && start === end) {
    const add = ' '.repeat(4 - ((start - from) % 4));
    return { text: text.slice(0, start) + add + text.slice(end), start: start + add.length, end: start + add.length };
  }
  const stop = end > start && text[end - 1] === '\n' ? end - 1 : end;
  const lines = text.slice(from, stop).split('\n');
  let first = 0, total = 0;
  const out = lines.map((l, i) => {
    const n = back ? -(l.match(/^ {0,4}/)[0].length) : l ? 4 : 0;
    if (i === 0) first = n;
    total += n;
    return n < 0 ? l.slice(-n) : ' '.repeat(n) + l;
  }).join('\n');
  return { text: text.slice(0, from) + out + text.slice(stop), start: Math.max(from, start + first), end: Math.max(from, end + total) };
}

// The runnable Python box on the page: an editor over the lesson's script, and one Python worker shared by all boxes.
// Nothing is downloaded until the reader presses Run.


let worker = null;  // the shared Python, kept between runs
let active = null;  // the box that is running
let last = null;    // the box that ran last, and whether its code had been changed
let runs = 0;       // each run has its own number, so late messages from an earlier one are dropped

function stopWorker() { worker?.terminate(); worker = null; }

function getWorker(path) {
  if (worker) return worker;
  const url = new URL((document.body.dataset.root ?? '/') + path, location.href);
  worker = new Worker(url, { type: 'module' });
  const mine = worker;
  worker.onmessage = ({ data }) => { if (mine === worker && data.id === runs) active?.receive(data); };
  worker.onerror = (e) => { e.preventDefault?.(); if (mine !== worker) return; stopWorker(); active?.receive({ type: 'failed', pack: '', text: e.message ?? '' }); };
  return worker;
}

function setUpPython(box) {
  const $ = (s) => box.querySelector(s);
  const wrap = $('.ct-edit'), code = $('.ct-edit code'), pre = $('.ct-edit pre');
  const run = $('.ct-run'), reset = $('.ct-reset'), status = $('.ct-status'), tip = $('.ct-tip');
  const mine = $('.ct-mine'), mineText = $('.ct-mine code'), figs = $('.ct-figs');
  const checked = $('.ct-out'), checkedLabel = $('.ct-out span'), checkedText = $('.ct-out code').textContent;
  const original = code.textContent;
  // Only scripts with a note have these; `plot` holds the plot's own code, run after the script with the same names.
  const tryIt = $('.ct-try'), plotBtn = $('.ct-plot'), plotSay = $('.ct-pstat'), plotFig = $('.ct-pfig'), plotCode = $('.ct-pcode code')?.textContent ?? '';
  const plotHelp = plotSay?.textContent;

  // --- the current run
  let out = '', timer = 0, ran = '', begun = 0, pressed = 0, again = false, plotting = false, python = true, first = null, firstOut = '';

  // --- editor
  const area = document.createElement('textarea');
  Object.assign(area, { value: original, spellcheck: false, autocomplete: 'off', wrap: 'off' });
  for (const [k, v] of Object.entries({ autocapitalize: 'off', autocorrect: 'off', translate: 'no', 'aria-label': 'Python code, editable. Control and Enter runs it.', 'aria-describedby': tip.id })) area.setAttribute(k, v);
  const nums = document.createElement('pre');
  nums.className = 'ct-nums'; nums.setAttribute('aria-hidden', 'true');
  pre.classList.add('ct-code'); pre.setAttribute('aria-hidden', 'true');
  wrap.prepend(nums); wrap.append(area); wrap.classList.add('on');
  const paint = () => {
    code.innerHTML = highlight(area.value) + (area.value.endsWith('\n') || !area.value ? ' ' : '');
    nums.textContent = lineNumbers(area.value);
    plotNote();
    reset.disabled = area.value === original && mine.hidden && !status.textContent;
  };
  // Put a changed text in the editor through the browser's own typing, so that Ctrl+Z still works.
  // A plot stays on the page after an edit, so say when it no longer belongs to the code.
  const plotNote = () => {
    if (plotFig?.firstChild) plotSay.textContent = area.value !== ran ? 'The code has changed since this plot was drawn. Press Show plot again.' : ran === original ? 'Drawn from the original code.' : 'Drawn from your changed code.';
  };
  const put = (text, start, end = start) => {
    const old = area.value;
    let a = 0; while (a < old.length && a < text.length && old[a] === text[a]) a++;
    let z = 0; while (z < old.length - a && z < text.length - a && old[old.length - 1 - z] === text[text.length - 1 - z]) z++;
    const add = text.slice(a, text.length - z);
    area.setSelectionRange(a, old.length - z);
    let ok = old === text;
    try { ok ||= document.execCommand(add ? 'insertText' : 'delete', false, add); } catch { /* fall through */ }
    if (!ok || area.value !== text) area.value = text;
    area.setSelectionRange(start, end); paint(); reveal();
  };
  // The coloured text scrolls sideways under the line numbers, which can hide the caret: bring it into view.
  const ruler = document.createElement('canvas').getContext('2d');
  const reveal = () => {
    const at = area.selectionDirection === 'backward' ? area.selectionStart : area.selectionEnd;
    const css = getComputedStyle(area);
    ruler.font = `${css.fontSize} ${css.fontFamily}`;
    const text = area.value.slice(area.value.lastIndexOf('\n', at - 1) + 1, at).replace(/\t/g, '        ');
    const gutter = nums.offsetWidth, x = gutter + parseFloat(css.paddingLeft) + ruler.measureText(at ? text : '').width;
    // and up or down, when Enter has pushed it out of the window
    const row = area.value.slice(0, at).split('\n').length, h = parseFloat(css.lineHeight);
    const top = area.getBoundingClientRect().top + parseFloat(css.paddingTop) + (row - 1) * h;
    if (top + h > innerHeight - 12) scrollBy({ top: top + 2 * h - innerHeight + 12, behavior: 'instant' });
    if (x < wrap.scrollLeft + gutter + 12) wrap.scrollLeft = x - gutter - 12;
    else if (x > wrap.scrollLeft + wrap.clientWidth - 24) wrap.scrollLeft = x - wrap.clientWidth + 24;
  };
  // Tab indents only once the reader has clicked in the code or typed, so a keyboard user passing through is never caught.
  let typing = false;
  area.addEventListener('pointerdown', () => { typing = true; });
  area.addEventListener('blur', () => { typing = false; });
  area.addEventListener('input', () => { typing = true; paint(); reveal(); });
  area.addEventListener('keyup', (e) => { if (/^(Arrow|Home|End|Page)/.test(e.key)) reveal(); });
  area.addEventListener('keydown', (e) => {
    if (e.isComposing) return;
    if (/^(Arrow|Home|End|Page)/.test(e.key)) requestAnimationFrame(reveal);
    if (e.key === 'Escape') typing = false;
    else if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); if (active !== me) start(); }
    else if (e.key === 'Enter' && !e.shiftKey && !e.altKey) { e.preventDefault(); const r = enterAt(area.value, area.selectionStart, area.selectionEnd); put(r.text, r.at); typing = true; }
    else if (e.key === 'Tab' && typing && !e.ctrlKey && !e.metaKey && !e.altKey) { e.preventDefault(); const r = tabAt(area.value, area.selectionStart, area.selectionEnd, e.shiftKey); put(r.text, r.start, r.end); }
  });

  // --- running
  const buttons = () => { reset.hidden = !python; run.hidden = !python && active !== me; }; // Stop stays in reach on the Excel tab
  const say = (t) => { status.textContent = t; if (plotting) plotSay.textContent = t || plotHelp; };
  const finish = () => { clearInterval(timer); const had = document.activeElement === run; if (active === me) active = null; run.textContent = 'Run'; run.classList.remove('stop'); if (plotBtn) { plotBtn.textContent = 'Show plot'; plotBtn.classList.remove('stop'); } buttons(); wrap.removeAttribute('aria-busy'); paint(); if (had && run.hidden) $('.ct-tab[aria-selected="true"]').focus(); };
  const write = (text, err) => {
    const s = document.createElement('span');
    if (err) s.className = 'err';
    s.style.display = 'inline'; s.textContent = text; mineText.append(s);
  };
  const compare = () => {
    const same = sameOutput(out, checkedText), edited = ran !== original;
    checked.hidden = same;
    checkedLabel.textContent = edited ? 'Checked output of the original code' : 'Checked output';
    return same ? 'Same as the checked output.' : edited ? 'You changed the code, so compare it with the checked output below.' : 'This run differs from the checked output below. This browser may work out the last digits differently.';
  };
  const me = {
    receive(m) {
      if (m.type === 'status') say(m.text);
      else if (m.type === 'running') {
        begun = performance.now(); clearInterval(timer); say('Running…');
        // A quiet counter: outside the live region's text would be read out every second, so only the button shows it.
        timer = setInterval(() => {
          const s = Math.round((performance.now() - begun) / 1000);
          run.textContent = `Stop (${s} s)`;
          if (s === 10) say(/CoolProp/.test(ran) ? 'Still running. CoolProp needs a minute or two to start here, once per page.' : 'Still running. A few long searches take up to a minute here.');
        }, 1000);
      } else if (m.type === 'out') { out += m.text; mine.hidden = false; write(m.text); }
      else if (m.type === 'flood') { stopWorker(); say('Stopped: the script printed more than 200,000 characters. Check for a loop that never ends.'); checkedLabel.textContent = 'Checked output of the original code'; finish(); }
      else if (m.type === 'failed') {
        stopWorker();
        if (again && first) { const f = first; first = null; clear(); out = firstOut; if (out) write(out); me.receive({ ...f, spoiled: false }); return; } // no second try possible: show the first result
        say(m.pack ? `The package ${m.pack} could not be downloaded. Check your connection and press Run again. The checked output is below.`
          : 'Python could not start in this browser. Check your connection and press Run again, or copy the code and run it on your computer. The checked output is below.');
        finish();
      } else if (m.type === 'done') {
        if (m.spoiled) stopWorker();
        // The lesson's own code must match. If an earlier script upset this Python, try once more in a new one.
        if (ran === original && !m.fresh && !again && (m.error || m.plotError || !sameOutput(out, checkedText))) {
          stopWorker(); again = true; clearInterval(timer); run.textContent = 'Stop';
          first = m; firstOut = out; clear(); send(); return;
        }
        if (m.spoiled && !/script\.py/.test(m.error)) {
          mine.hidden = !out; checkedLabel.textContent = 'Checked output of the original code';
          say('Python stopped working and was closed. Check the code and press Run to start it again.'); finish(); return;
        }
        const secs = m.ms < 950 ? `${Math.max(1, Math.round(m.ms))} ms` : `${(m.ms / 1000).toFixed(1)} s`;
        mine.hidden = false;
        for (const f of plotting && m.plotError ? [] : m.figs) { const i = new Image(); i.src = 'data:image/png;base64,' + f; i.alt = plotting ? `${ran === original ? '' : 'With your changes: '}${plotFig.dataset.alt}` : (ran === original && $('.ct-pic img')?.alt) || 'Plot drawn by the script'; (plotting ? plotFig : figs).append(i); }
        if (m.error) {
          const e = explainError(m.error);
          write((out && !out.endsWith('\n') ? '\n' : '') + e.trace, true);
          checked.hidden = false; checkedLabel.textContent = 'Checked output of the original code';
          say(`Python stopped with an error${e.line ? ` on line ${e.line}` : ''}. ${e.hint}`.trim());
        } else {
          if (!out) write('(the script printed nothing)');
          const verdict = compare();
          say(`Finished in ${secs}. ${verdict}${!plotting ? '' : m.plotError ? ' The plot could not be drawn: it needs the names and functions of the original code.' : ' The plot is under the notes.'}`);
          if (plotting && m.plotError) plotSay.textContent = 'The plot could not be drawn: it needs the names and functions of the original code.';
        }
        finish();
      }
    },
    stop(why) { stopWorker(); say(why); finish(); },
  };
  const clear = () => { out = ''; mineText.textContent = ''; figs.textContent = ''; if (plotFig) { plotFig.textContent = ''; plotSay.textContent = plotHelp; } mine.hidden = true; checked.hidden = false; checkedLabel.textContent = 'Output'; };
  function send() {
    try { getWorker(box.dataset.worker).postMessage({ id: ++runs, code: ran, plot: plotting ? plotCode : '', names: packagesFor(plotting ? ran + '\n' + plotCode : ran).names }); }
    catch (e) { me.receive({ type: 'failed', pack: '', text: String(e) }); }
  }
  function start(withPlot = false) {
    if (active) active.stop('Stopped, because another script was started.');
    clear(); plotting = withPlot;
    if (location.protocol === 'file:') { say('Open this page on the website to run the code: a browser cannot start Python from a saved file.'); paint(); return; }
    active = me; ran = area.value; again = false; first = null; pressed = performance.now();
    run.textContent = 'Stop'; run.classList.add('stop');
    if (plotting) { plotBtn.textContent = 'Stop'; plotBtn.classList.add('stop'); }
    wrap.setAttribute('aria-busy', 'true'); reset.disabled = false;
    // What a changed script did to Python must not reach another example. CoolProp is kept: it takes a minute to start.
    if (last && last.box !== me && last.edited && !/CoolProp/.test(last.code + ran)) stopWorker();
    last = { box: me, edited: ran !== original, code: ran };
    say('Starting…');
    send();
  }
  const press = (withPlot) => {
    if (active !== me) start(withPlot);
    else if (performance.now() - pressed > 400) me.stop('Stopped.'); // not on a double click
  };
  run.addEventListener('click', () => press(false));
  plotBtn?.addEventListener('click', () => press(true));
  // "Try it" makes the note's change in the original code and runs it. Ctrl+Z in the editor takes it back.
  tryIt?.addEventListener('click', () => {
    if (active === me) { if (performance.now() - pressed < 400) return; me.stop(''); }
    const text = original.replace(tryIt.dataset.find, () => tryIt.dataset.put);
    if (matchMedia('(pointer: coarse)').matches) { area.value = text; paint(); }
    else { area.focus({ preventScroll: true }); const at = original.indexOf(tryIt.dataset.find); put(text, at, at + tryIt.dataset.put.length); tryIt.focus({ preventScroll: true }); }
    typing = false;
    start();
    wrap.scrollIntoView({ block: 'nearest', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth' });
  });
  // Reset also closes Python, so that the next run starts clean. Ctrl+Z in the editor brings the reader's code back.
  reset.addEventListener('click', () => {
    if (active === me) me.stop(''); else if (!active) stopWorker();
    clear(); say(''); area.focus({ preventScroll: true }); put(original, 0);
    if (matchMedia('(pointer: coarse)').matches) run.focus({ preventScroll: true }); // no on-screen keyboard
    typing = false;
  });
  run.hidden = reset.hidden = tip.hidden = false;
  for (const el of [tryIt, plotBtn, plotSay, $('.ct-plots')]) if (el) el.hidden = false;
  paint();
  return { code: () => area.value, show: (p) => { python = p; buttons(); } };
}

for(const box of document.querySelectorAll('.codetabs')){
 const tabs=[...box.querySelectorAll('.ct-tab')],editor=setUpPython(box);
 const fallback=box.querySelector('.manualcopy');
 tabs.forEach((tab,index)=>{
  tab.onclick=()=>{
   tabs.forEach(t=>{const on=t===tab;t.tabIndex=on?0:-1;t.setAttribute('aria-selected',String(on));document.getElementById(t.getAttribute('aria-controls')).hidden=!on});
   editor.show(index===0);fallback.hidden=true;
  };
  tab.onkeydown=e=>{
   if(['ArrowLeft','ArrowRight','Home','End'].includes(e.key)){
    e.preventDefault();const dest=tabs[e.key==='Home'?0:e.key==='End'?1:1-index];dest.click();dest.focus()
   }
  };
 });
 const copy=box.querySelector('.ct-copy');
 copy.onclick=async()=>{
  const value=tabs[0].getAttribute('aria-selected')==='true'?editor.code():[...box.querySelectorAll('table.xl tbody tr')].map(row=>[...row.querySelectorAll('td')].map(cell=>cell.textContent).join('\t')).join('\r\n');
  try{await navigator.clipboard.writeText(value);copy.textContent='Copied';fallback.hidden=true}
  catch{fallback.hidden=false;const field=fallback.querySelector('textarea');field.value=value;field.focus();field.select()}
  setTimeout(()=>copy.textContent='Copy',1600);
 };
}
})();

function allocate(v,pipes){
 const constraints=[], add=(a,b)=>constraints.push([...a,b]);
 add([1,1,0,0],v.supply);add([0,0,1,1],50);
 for(let j=0;j<2;j++){
  const a=(x,y)=>j?[0,x,0,y]:[x,0,y,0],q=j?60:v.demand;
  add(a(1,1),q);add(a(v.chlor-20,40),q*(j?140:80));add(a(v.sulf-10,150),q*(j?130:60));
 }
 pipes.forEach((p,j)=>{add([0,1,2,3].map(k=>k===j?-1:0),0);if(!p)add([0,1,2,3].map(k=>k===j?1:0),0)});
 let best=0,sol=[0,0,0,0];
 function vertex(rows){
  let Z=rows.map(a=>a.slice());
  for(let j=0;j<4;j++){
   let p=j;for(let i=j+1;i<4;i++)if(Math.abs(Z[i][j])>Math.abs(Z[p][j]))p=i;
   if(Math.abs(Z[p][j])<1e-9)return;
   [Z[j],Z[p]]=[Z[p],Z[j]];const g=Z[j][j];for(let k=j;k<5;k++)Z[j][k]/=g;
   for(let i=0;i<4;i++)if(i!==j){const g=Z[i][j];for(let k=j;k<5;k++)Z[i][k]-=g*Z[j][k]}
  }
  const x=Z.map(a=>Math.abs(a[4])<1e-8?0:a[4]),total=x.reduce((a,b)=>a+b);
  if(total>best+1e-8&&constraints.every(a=>x.reduce((s,v,j)=>s+a[j]*v,0)<=a[4]+1e-7)){best=total;sol=x}
 }
 function search(start,rows){if(rows.length===4)return vertex(rows);for(let i=start;i<=constraints.length-4+rows.length;i++)search(i+1,[...rows,constraints[i]])}
 search(0,[]);return sol
}
function risk(v){
 let seed=1819;
 const U=()=>((seed=seed*16807%2147483647)/2147483647),N=()=>Math.sqrt(-2*Math.log(U()))*Math.cos(2*Math.PI*U());
 const a=[];for(let i=0;i<2500;i++){
  const x=N(),z=v.corr*x+Math.sqrt(1-v.corr**2)*N();
  a.push(v.annuity/v.annual+v.other+v.energy*Math.max(0,1+.1*x)*v.tariff*Math.max(0,1+.2*z))
 }
 a.sort((x,y)=>x-y);return [a[124],a[1249],a[2374]]
}
function labText(n,v,t,p){
 const f=fmt;
 switch(n){
 case 1:{const m=Math.max(0,t-v.recycle);return ['The header needs '+f(m)+' m³/d of makeup water. '+(m<v.loss?'The plant loses more water than it takes in. It cannot hold the tank level steady.':'Steady effluent would be '+f(m-v.loss)+' m³/d.'),m<v.loss]}
 case 2:return [Math.abs(v.zscore)>1.96?'Investigate the inconsistency before allocating water. The mismatch exceeds the two-sided 95% threshold.':'The meter readings pass this check. They can still share a common bias.',Math.abs(v.zscore)>1.96]
 case 3:return ['The '+(Math.abs(v.pin-v.total)<1e-8?'two intervals tie':v.pin>v.total?'50 mg/L pinch governs':'overall load governs')+'. Compared with separate supplies of '+f(v.af+1000*v.mb/150)+' m³/d, the target saves '+f(v.af+1000*v.mb/150-v.target)+' m³/d.',false,[['Bound','m³/d'],['At 50 mg/L',v.pin],['At 150 mg/L',v.total],['Fresh to B',v.target-v.af],['A to B',v.transfer]]]
 case 4:{const [a,b,c,d]=allocate(v,p),row=(name,x,y,q)=>[name,x,y,Math.max(0,q-x-y),20+(x*(v.chlor-20)+40*y)/q,10+(x*(v.sulf-10)+150*y)/q];return ['Together the two users need at least '+f(Math.max(0,v.demand+60-a-b-c-d))+' m³/d of freshwater. They leave an unused return of '+f(Math.max(0,v.supply+50-a-b-c-d))+' m³/d. Flows in m³/d and assays in mg/L.',false,[['User','R1','R2','Fresh','Cl⁻','SO₄²⁻'],row('Wash',a,c,v.demand),row('Scrubber',b,d,60)]]}
 case 5:return [(v.margin>1e-8?'Install the connection. ':v.margin< -1e-8?'Do not install the connection. ':'Both options cost the same. ')+'The break-even fixed charge is CAD '+f(v.benefit)+'/y. The relaxed solution overstates the saving by CAD '+f(v.gap)+' per year.',v.margin< -1e-8]
 case 6:{
  const rows=[['Stages','Final mg/L','Retained mg/batch']];let sum=1;
  for(let j=1;j<=6;j++){sum+=v.ratio**j;rows.push([j,v.feed/sum,v.feed*v.hold/sum])}
  return ['Compare one to six stages at the same wash flow. Each row adds one more term to the geometric sum. Bypass water never touches the solids.',false,rows]}
 case 7:{
  const volume=h=>v.heel+v.rate*(Math.min(8,h)-Math.max(0,Math.min(8,h-v.delay)));
  return [v.margin< -1e-8?'The tank needs another '+f(-v.margin)+' m³ of usable space. Add storage or change the schedule before you rely on the concentration profile.':'The tank returns to its starting level with '+f(v.margin)+' m³ of unused working volume. The heel may still change composition.',v.margin<0,[['Hour','Required inventory (m³)'],...[...new Set([0,4,8,12,16,20,24,v.delay,v.delay+8])].sort((a,b)=>a-b).map(h=>[h,volume(h)])]]}
 case 8:return ['The return offsets '+f(.75*v.heat)+' MJ/d of purchased heat. '+(v.purge<0?'Infeasible cycles. Drift alone exceeds the liquid allowance.':'The tower can release '+f(v.purge)+' m³/d as blowdown.'),v.purge<0]
 case 9:{const m=5/(v.gamma*Math.sqrt(v.alpha*v.beta));return ['At equal totals, saturation requires '+f(m)+' mmol/kg in the reduced model, '+f(100*(m/15.1-1))+'% relative difference from the published total. '+(v.si>1e-12?'Supersaturated at the selected operating point. Check kinetics and local concentration.':'At or below saturation under the stated approximation.'),v.si>1e-12]}
 case 10:return ['Maximum dry gangue is '+f(v.target/19)+' kg/d at 95% grade. '+(v.grade>=95-1e-9?'The lot meets the grade requirement.':'Segregate the lot or improve selectivity before release.'),v.grade<95-1e-9]
 case 11:return ['Minimum number of beds including time for regeneration = '+Math.ceil(1+6/v.service-1e-12)+'. Regeneration sends '+f(v.waste)+' m³/d to waste. The alternative stack transfers '+f(v.other)+' eq/d of competing ions.',false]
 case 12:return [v.sale===0?'The plant makes no external sales. Removing the buyer leaves daily value unchanged at CAD '+f(v.value)+'. Check both the buyer’s capacity and how much qualified material remains after internal use.':'Without the buyer, value falls by CAD '+f(.37*v.sale)+'/d because the plant loses sales and pays for disposal. The daily contribution falls to CAD '+f(v.value-.37*v.sale)+'.',v.value-.37*v.sale<0]
 case 13:{const z=[['Pressure',v.pressure/60],['Wall salinity',v.wall/40],['Flux',v.flux/25],['Permeate',v.product/.08]].sort((a,b)=>b[1]-a[1]);return [(z[0][1]>1+1e-9?'Infeasible. ':'The operating point meets all four limits. ')+z[0][0]+' has the highest ratio of operating value to limit. A ratio above 1 means the process exceeds that limit.',z[0][1]>1+1e-9,[['Constraint','Operating value / limit'],...z]]}
 case 14:{
  const routes=[['Pressure membrane',v.rocost,v.pressure<=80],['Electrodialysis reversal',v.edcost,v.brine<=100],['Evaporation',v.thermal,true]].sort((a,b)=>a[1]-b[1]);
  const allowed=routes.filter(o=>o[2]),best=allowed.filter(o=>Math.abs(o[1]-allowed[0][1])<=1e-9);
  return [best.map(o=>o[0]).join(' and ')+(best.length>1?' tie for':' has')+' the lowest feasible variable energy cost. Confirm salt quality and available heat before ranking installed alternatives.',false,[['Route','CAD/m³','Screen'],...routes.map(([k,c,a])=>[k,c,a?'Within limits':'Exclude'])]]}
 case 15:return ['After fouling, the heater needs '+f(v.area/.8)+' m². At 250 m² the shortfall is '+f(v.area/.8>250+1e-9?v.duty-.8*v.uval*250*v.drive:0)+' kW if you hold the other thermal conditions constant. '+(v.area/.8>250+1e-9?'The installed heater falls short.':'The installed heater can meet the duty.'),v.area/.8>250+1e-9]
 case 16:return [v.purge>t+1e-9?'The feed exceeds dryer capacity by '+f(v.purge-t)+' m³/d. Divert the excess or liquid will accumulate.':'Spare dryer throughput is '+f(Math.max(0,t-v.purge))+' m³/d. Verify that '+f(v.waste)+' kg/d of trace material exits in the residue.',v.purge>t+1e-9]
 case 17:{const q=Math.max(0,(v.raw*v.treat-v.limit*v.demand)/(v.raw-v.clean)),cost=v.price*(v.demand-v.treat)+v.charge*q+(q>1e-8?v.fee:0),use=cost<v.base;return ['Minimum joint cost CAD '+f(Math.min(cost,v.base))+'/d. Treat '+f(use?q:0)+' m³/d and bypass '+f(use?v.treat-q:v.direct)+' m³/d of the recovered stream. Compare with the all-or-nothing optimum above.',false]}
 case 18:return ['Primary and standby capacity together cover '+f(v.first+t/v.flow)+' hours. '+(t+1e-9<v.divert?'Curtail or divert '+f(v.divert-t)+' m³ elsewhere.':'No additional diversion is needed during the selected outage.'),t+1e-9<v.divert]
 case 19:{const [a,b,c]=risk(v);return ['Break-even fee in CAD/m³ from 2,500 reproducible draws. The upper tail gives a more conservative fee than a central estimate.',false,[['5th percentile','Median','95th percentile'],[a,b,c]]]}
 case 20:{
  const feed=v.tail*v.share, excess=feed-220;
  const notice='Terminal feed '+f(feed)+' m³/d. '+(excess>1e-8?'Infeasible at the 220 m³/d limit. Overload is '+f(excess)+' m³/d. The following balance is hypothetical. ': 'Spare capacity '+f(Math.max(0,-excess))+' m³/d. ');
  return [notice+(v.margin< -1e-8?'The plant misses the freshwater target. ':'The plant meets the freshwater target. ')+(v.drain>1e-7?'The plant still needs a liquid outlet. ':'The model predicts zero liquid discharge. ')+(v.residue>1e-9?f(v.residue)+' kg/d of tracer requires a separate residue route. Confirm the destination before granting credit.':'No tracer needs a separate residue route at this setting.'),excess>1e-8||v.margin<0||v.residue>0,[['Balance','Input','Accounted exits'],['Water (m³/d)',v.fresh,v.drain+v.loss],['Tracer (kg/d)',v.tracer,v.liquid+v.sales+v.residue]]]}
 default:return ['Compare the three test points below. Keep all other inputs fixed. Compare the middle response with the average of the two endpoints.',false]
 }
}
if(dataEl){
 const {d,get,calc}=window.waterlab,n=+d.id.slice(-2),aux=$('#aux'),pipes=$$('.pipe');
 function refresh(){
  const {xi,yi}=window.waterlab;
  const v=get(),q=calc(v),f=x=>calc({...v,[xi.key]:x})[yi.key];
  const [s,w,rows]=labText(n,q,Number(aux?.value),pipes.map(x=>x.checked));
  $('#extra-result').textContent=s;$('#extra-result').classList.toggle('warn',!!w);
  const table=rows||[[xi.label+' ('+xi.unit+')',yi.label+' ('+yi.unit+')'],...[xi.min,(xi.max+xi.min)/2,xi.max].map(x=>[x,f(x)])];
  $('#extra-table').innerHTML='<table class="result-table">'+table.map((r,i)=>'<tr>'+r.map(v=>{const k=i?'td':'th';return '<'+k+'>'+escapeHTML(typeof v==='number'?fmt(v):v)+'</'+k+'>'}).join('')+'</tr>').join('')+'</table>'
 }
 $('#plot-choice').addEventListener('change',refresh);
 for(const x of $$('input[data-key],.pipe,#aux'))x.addEventListener('input',refresh);
 for(const b of $$('[data-case]'))b.addEventListener('click',refresh);
 $('#start-over').onclick=()=>{const menu=$('#plot-choice');menu.selectedIndex=0;menu.dispatchEvent(new Event('change'));if(aux)aux.value=aux.defaultValue;pipes.forEach(p=>p.checked=true);$('[data-case=a]').click()};
 function selectedCSV(){
  const {xi,yi,fi,levels,sample,coordinates,inputs,responses}=window.waterlab;
  const v=get(),cols=[...inputs,...responses],xvals=coordinates(v);
  const quote=s=>'"'+s.replaceAll('"','""')+'"';
  const out=[['Plot','Series','Operating point','Guide','X key','Y key',...cols.map(i=>i.label+' ('+i.unit+')')].map(quote).join(',')];
  for(const f of levels(v))for(const x of xvals){
   const state=sample(v,x,f);
   const operating=x===v[xi.key]&&(!fi||v[fi.key]===f);
   const guide=$('#curve-inspector').open&&x===Number($('#inspect-value').value);
   out.push([quote($('#plot-choice').selectedOptions[0].textContent),quote(fi?fi.label+' = '+f+' '+(fi.unit==='1'?'':fi.unit):'Current settings'),Number(operating),Number(guide),xi.key,yi.key,...cols.map(i=>state[i.key])].join(','));
  }
  return out.join('\r\n')+'\r\n';
 }
 window.waterlab.selectedCSV=selectedCSV;
 $('#save-series').onclick=()=>{
  const {xi,yi}=window.waterlab;
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob(['\uFEFF',selectedCSV()],{type:'text/csv;charset=utf-8'}));
  a.download=d.id+'-'+yi.key+'-vs-'+xi.key+'.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)
 };refresh()
}
