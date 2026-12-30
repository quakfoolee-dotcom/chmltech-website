'use strict';
const $=(s,p=document)=>p.querySelector(s), $$=(s,p=document)=>Array.from(p.querySelectorAll(s));
const fmt=x=>!Number.isFinite(x)?'—':x===0?'0':Math.abs(x)<.01||Math.abs(x)>=1e5?x.toExponential(3):String(Number(x.toFixed(Math.min(4,Math.max(0,3-Math.floor(Math.log10(Math.abs(x))))))));
const escapeHTML=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
$$('[data-math]').forEach(e=>{try{katex.render(e.dataset.math,e,{displayMode:e.classList.contains('mathblock'),throwOnError:false,strict:'ignore'});}catch(err){console.error(err);}});
$('#theme')?.addEventListener('click',()=>{document.documentElement.classList.toggle('dark');try{localStorage.setItem('chemeverse:theme',document.documentElement.classList.contains('dark')?'dark':'light');}catch{}});
try{if(localStorage.getItem('chemeverse:theme')==='dark')document.documentElement.classList.add('dark');}catch{}
if($('#tracknav')) $('#tracknav').open=window.innerWidth>900;
$$('figure img').forEach(img=>{const open=()=>{const z=$('#zoomimg');z.src=img.src;z.alt=img.alt;$('#savedrawing').href=img.src;$('#zoom').showModal();};img.addEventListener('click',open);img.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open();}});img.tabIndex=0;img.setAttribute('aria-label',(img.getAttribute('aria-label')||img.alt));});
$('#closezoom')?.addEventListener('click',()=>$('#zoom').close());
const dataEl=$('#lesson-data');
if(dataEl){
 const d=JSON.parse(dataEl.textContent);
 const env={exp:Math.exp,log:Math.log,log10:Math.log10,sqrt:Math.sqrt,min:Math.min,max:Math.max,abs:Math.abs,pow:Math.pow,tanh:Math.tanh,sinh:Math.sinh,cosh:Math.cosh,atan:Math.atan,ceil:Math.ceil,floor:Math.floor,pi:Math.PI};
 let keys=[...Object.keys(env),...d.inputs.map(i=>i.key)];
 const fns=({ads01:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,temp,heat,bref,qs,vol)=>(bref*exp((((heat*1000)/8.314462618)*((1/temp)-(1/298.15))))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,temp,heat,bref,qs,vol,b)=>(b*p),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,temp,heat,bref,qs,vol,b,z)=>(z/(1+z)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,temp,heat,bref,qs,vol,b,z,theta)=>(qs*theta),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,temp,heat,bref,qs,vol,b,z,theta,qabs)=>((p*100000)/(8.314462618*temp)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,temp,heat,bref,qs,vol,b,z,theta,qabs,cgas)=>((vol*0.001)*cgas),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,temp,heat,bref,qs,vol,b,z,theta,qabs,cgas,nref)=>(qabs-nref),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,temp,heat,bref,qs,vol,b,z,theta,qabs,cgas,nref,qexc)=>((100*nref)/qabs),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,temp,heat,bref,qs,vol,b,z,theta,qabs,cgas,nref,qexc,pct)=>(((qs*b)*0.1)/(1+(b*0.1))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,temp,heat,bref,qs,vol,b,z,theta,qabs,cgas,nref,qexc,pct,qlow)=>(qabs-qlow)],ads02:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,b,qs,n)=>(b*p),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,b,qs,n,x)=>((qs*x)/(1+x)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,b,qs,n,x,ql)=>(qs*(x**n)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,b,qs,n,x,ql,qf)=>((qs*(x**n))/(1+(x**n))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,b,qs,n,x,ql,qf,qsi)=>((qs*x)/((1+(x**n))**(1/n))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,b,qs,n,x,ql,qf,qsi,qt)=>((qs*b)/((1+(x**n))**((1/n)+1))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,b,qs,n,x,ql,qf,qsi,qt,slope)=>((p*slope)/qt),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,b,qs,n,x,ql,qf,qsi,qt,slope,elastic)=>(max(ql,qsi,qt)-min(ql,qsi,qt)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,b,qs,n,x,ql,qf,qsi,qt,slope,elastic,spread)=>(((qs*b)*0.1)/((1+((b*0.1)**n))**(1/n))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,b,qs,n,x,ql,qf,qsi,qt,slope,elastic,spread,qtlo)=>(qt-qtlo)],ads03:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,ya,ba,bb,qs)=>(ya*p),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,ya,ba,bb,qs,pa)=>((1-ya)*p),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,ya,ba,bb,qs,pa,pb)=>((ba*pa)+(bb*pb)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,ya,ba,bb,qs,pa,pb,w)=>(qs*log((1+w))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,ya,ba,bb,qs,pa,pb,w,psi)=>(((qs*ba)*pa)/(1+w)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,ya,ba,bb,qs,pa,pb,w,psi,qa)=>(((qs*bb)*pb)/(1+w)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,ya,ba,bb,qs,pa,pb,w,psi,qa,qb)=>(qa+qb),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,ya,ba,bb,qs,pa,pb,w,psi,qa,qb,qtot)=>(qa/qtot),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,ya,ba,bb,qs,pa,pb,w,psi,qa,qb,qtot,xa)=>((qa/qb)/(ya/(1-ya))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,ya,ba,bb,qs,pa,pb,w,psi,qa,qb,qtot,xa,alpha)=>(((qs*ba)*pa)/(1+(ba*pa))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,p,ya,ba,bb,qs,pa,pb,w,psi,qa,qb,qtot,xa,alpha,qapure)=>((100*(qapure-qa))/qapure)],ads04:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,x,vm,cbet,vp,rhos)=>(((vm*cbet)*x)/((1-x)*(1+((cbet-1)*x)))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,x,vm,cbet,vp,rhos,uptake)=>(x/(uptake*(1-x))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,x,vm,cbet,vp,rhos,uptake,ordinate)=>(1/(vm*cbet)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,x,vm,cbet,vp,rhos,uptake,ordinate,intercept)=>((cbet-1)/(vm*cbet)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,x,vm,cbet,vp,rhos,uptake,ordinate,intercept,slope)=>(((vm*6.02214076e+23)*1.62e-19)/22414),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,x,vm,cbet,vp,rhos,uptake,ordinate,intercept,slope,area)=>(1/(1+sqrt(cbet))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,x,vm,cbet,vp,rhos,uptake,ordinate,intercept,slope,area,xm)=>((4000*vp)/area),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,x,vm,cbet,vp,rhos,uptake,ordinate,intercept,slope,area,xm,deq)=>(1/((1/rhos)+vp)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,x,vm,cbet,vp,rhos,uptake,ordinate,intercept,slope,area,xm,deq,rhoenv)=>(vp/((1/rhos)+vp))],ads05:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,radius,diff,film,time,conc,k_eq)=>(radius/1000),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,radius,diff,film,time,conc,k_eq,r)=>(diff*1e-10),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,radius,diff,film,time,conc,k_eq,r,de)=>(((700*k_eq)*r)/((3*film)/1000)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,radius,diff,film,time,conc,k_eq,r,de,tf)=>((r*r)/(15*de)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,radius,diff,film,time,conc,k_eq,r,de,tf,td)=>(1/(tf+td)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,radius,diff,film,time,conc,k_eq,r,de,tf,td,kl)=>(((film/1000)*r)/((700*k_eq)*de)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,radius,diff,film,time,conc,k_eq,r,de,tf,td,kl,bi)=>((100*td)/(tf+td)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,radius,diff,film,time,conc,k_eq,r,de,tf,td,kl,bi,pct)=>(k_eq*conc),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,radius,diff,film,time,conc,k_eq,r,de,tf,td,kl,bi,pct,qstar)=>(1-exp((((-kl)*time)*60))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,radius,diff,film,time,conc,k_eq,r,de,tf,td,kl,bi,pct,qstar,f)=>(qstar*f),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,radius,diff,film,time,conc,k_eq,r,de,tf,td,kl,bi,pct,qstar,f,qbar)=>((log(10)/kl)/60)],ads06:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,velocity,distcoef,dispersion,concentration)=>(0.4*velocity),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,velocity,distcoef,dispersion,concentration,superficial)=>(1+((400*distcoef)/0.4)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,velocity,distcoef,dispersion,concentration,superficial,retard)=>(velocity/retard),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,velocity,distcoef,dispersion,concentration,superficial,retard,drift)=>((velocity*length)/dispersion),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,velocity,distcoef,dispersion,concentration,superficial,retard,drift,peclet)=>((length/velocity)/60),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,velocity,distcoef,dispersion,concentration,superficial,retard,drift,peclet,voidtime)=>(retard*voidtime),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,velocity,distcoef,dispersion,concentration,superficial,retard,drift,peclet,voidtime,meantime)=>(sqrt(((((2*dispersion)*length)*(retard**2))/(velocity**3)))/60),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,velocity,distcoef,dispersion,concentration,superficial,retard,drift,peclet,voidtime,meantime,sigma)=>(sigma/meantime),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,velocity,distcoef,dispersion,concentration,superficial,retard,drift,peclet,voidtime,meantime,sigma,relativewidth)=>(((0.4*retard)*concentration)*length),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,velocity,distcoef,dispersion,concentration,superficial,retard,drift,peclet,voidtime,meantime,sigma,relativewidth,inventory)=>(((superficial*concentration)*meantime)*60)],ads07:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,midpoint,width,threshold,feedflow,feedconc,bedlength)=>(midpoint-(width/2)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,midpoint,width,threshold,feedflow,feedconc,bedlength,start)=>(midpoint+(width/2)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,midpoint,width,threshold,feedflow,feedconc,bedlength,start,end)=>(start+(threshold*width)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,midpoint,width,threshold,feedflow,feedconc,bedlength,start,end,breaktime)=>((feedflow*feedconc)*breaktime),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,midpoint,width,threshold,feedflow,feedconc,bedlength,start,end,breaktime,feedmass)=>((((0.5*feedflow)*feedconc)*width)*(threshold**2)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,midpoint,width,threshold,feedflow,feedconc,bedlength,start,end,breaktime,feedmass,escape)=>(feedmass-escape),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,midpoint,width,threshold,feedflow,feedconc,bedlength,start,end,breaktime,feedmass,escape,captured)=>((feedflow*feedconc)*midpoint),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,midpoint,width,threshold,feedflow,feedconc,bedlength,start,end,breaktime,feedmass,escape,captured,capacity)=>((100*captured)/capacity),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,midpoint,width,threshold,feedflow,feedconc,bedlength,start,end,breaktime,feedmass,escape,captured,capacity,utilization)=>(bedlength*(1-(utilization/100))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,midpoint,width,threshold,feedflow,feedconc,bedlength,start,end,breaktime,feedmass,escape,captured,capacity,utilization,unused)=>((bedlength*width)/midpoint)],ads08:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,loading,heat,capacitycp,duration,conductance,temp0)=>(loading*heat),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,loading,heat,capacitycp,duration,conductance,temp0,energy)=>(energy/capacitycp),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,loading,heat,capacitycp,duration,conductance,temp0,energy,adiabatic)=>(0.06*conductance),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,loading,heat,capacitycp,duration,conductance,temp0,energy,adiabatic,minuteua)=>(capacitycp/minuteua),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,loading,heat,capacitycp,duration,conductance,temp0,energy,adiabatic,minuteua,tauheat)=>(duration/tauheat),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,loading,heat,capacitycp,duration,conductance,temp0,energy,adiabatic,minuteua,tauheat,coolratio)=>((adiabatic*(1-exp((-coolratio))))/coolratio),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,loading,heat,capacitycp,duration,conductance,temp0,energy,adiabatic,minuteua,tauheat,coolratio,risefinal)=>(temp0+risefinal),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,loading,heat,capacitycp,duration,conductance,temp0,energy,adiabatic,minuteua,tauheat,coolratio,risefinal,peaktemp)=>exp((((1000*heat)/8.314)*((1/peaktemp)-(1/temp0)))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,loading,heat,capacitycp,duration,conductance,temp0,energy,adiabatic,minuteua,tauheat,coolratio,risefinal,peaktemp,affinity)=>(0.8*affinity),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,loading,heat,capacitycp,duration,conductance,temp0,energy,adiabatic,minuteua,tauheat,coolratio,risefinal,peaktemp,affinity,xp)=>((100*(xp/(1+xp)))/(0.8/1.8))],ads09:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,sites,weakact,strongact,releasetime,inspecttime)=>((sites*weakact)/(1+weakact)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,sites,weakact,strongact,releasetime,inspecttime,qold)=>((sites*weakact)/((1+weakact)+strongact)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,sites,weakact,strongact,releasetime,inspecttime,qold,qnew)=>((sites*strongact)/((1+weakact)+strongact)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,sites,weakact,strongact,releasetime,inspecttime,qold,qnew,qstrong)=>(10*(qold-qnew)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,sites,weakact,strongact,releasetime,inspecttime,qold,qnew,qstrong,potential)=>(qnew+((qold-qnew)*exp(((-inspecttime)/releasetime)))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,sites,weakact,strongact,releasetime,inspecttime,qold,qnew,qstrong,potential,remaining)=>((potential/releasetime)*exp(((-inspecttime)/releasetime))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,sites,weakact,strongact,releasetime,inspecttime,qold,qnew,qstrong,potential,remaining,release)=>(0.2+release),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,sites,weakact,strongact,releasetime,inspecttime,qold,qnew,qstrong,potential,remaining,release,outrate)=>(outrate/0.2),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,sites,weakact,strongact,releasetime,inspecttime,qold,qnew,qstrong,potential,remaining,release,outrate,rollup)=>(1+(potential/(0.2*releasetime))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,sites,weakact,strongact,releasetime,inspecttime,qold,qnew,qstrong,potential,remaining,release,outrate,rollup,peak)=>(potential*(1-exp(((-inspecttime)/releasetime)))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,sites,weakact,strongact,releasetime,inspecttime,qold,qnew,qstrong,potential,remaining,release,outrate,rollup,peak,integrated)=>(10*(qold-remaining))],ads10:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,velocity,dispersion,retard,cellwidth,timestep)=>((velocity*timestep)/(retard*cellwidth)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,velocity,dispersion,retard,cellwidth,timestep,courant)=>((dispersion*timestep)/(retard*(cellwidth**2))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,velocity,dispersion,retard,cellwidth,timestep,courant,diffnumber)=>((1-courant)-(2*diffnumber)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,velocity,dispersion,retard,cellwidth,timestep,courant,diffnumber,margin)=>((0.6+(courant*(1-0.6)))+(diffnumber*(0.3-0.6))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,velocity,dispersion,retard,cellwidth,timestep,courant,diffnumber,margin,first)=>((0.3+(courant*(0.6-0.3)))+(diffnumber*((0.6-(2*0.3))+0.1))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,velocity,dispersion,retard,cellwidth,timestep,courant,diffnumber,margin,first,middle)=>(0.1+((courant+diffnumber)*(0.3-0.1))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,velocity,dispersion,retard,cellwidth,timestep,courant,diffnumber,margin,first,middle,last)=>((retard*cellwidth)*(((first+middle)+last)-1)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,velocity,dispersion,retard,cellwidth,timestep,courant,diffnumber,margin,first,middle,last,newinventory)=>((0.9*velocity)*timestep),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,velocity,dispersion,retard,cellwidth,timestep,courant,diffnumber,margin,first,middle,last,newinventory,fluxinventory)=>(newinventory-fluxinventory),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,velocity,dispersion,retard,cellwidth,timestep,courant,diffnumber,margin,first,middle,last,newinventory,fluxinventory,residual)=>(((velocity*cellwidth)*(1-courant))/2),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,velocity,dispersion,retard,cellwidth,timestep,courant,diffnumber,margin,first,middle,last,newinventory,fluxinventory,residual,numericaldiff)=>(numericaldiff/dispersion)],ads11:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,feed,yco,mass,purge)=>((((2.5*0.4)*yco)*ph)/(1+((0.4*yco)*ph))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,feed,yco,mass,purge,qh)=>((((2.5*0.4)*0.1)*pl)/(1+((0.4*0.1)*pl))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,feed,yco,mass,purge,qh,ql)=>(0.7*(qh-ql)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,feed,yco,mass,purge,qh,ql,workcap)=>min((feed*yco),(mass*workcap)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,feed,yco,mass,purge,qh,ql,workcap,capture)=>((feed*yco)-capture),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,feed,yco,mass,purge,qh,ql,workcap,capture,slip)=>((feed*(1-yco))*(1-purge)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,feed,yco,mass,purge,qh,ql,workcap,capture,slip,nhprod)=>(nhprod+slip),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,feed,yco,mass,purge,qh,ql,workcap,capture,slip,nhprod,product)=>((100*nhprod)/product),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,feed,yco,mass,purge,qh,ql,workcap,capture,slip,nhprod,product,purity)=>((100*nhprod)/(feed*(1-yco))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,feed,yco,mass,purge,qh,ql,workcap,capture,slip,nhprod,product,purity,recovery)=>(capture+((feed*(1-yco))*purge)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,feed,yco,mass,purge,qh,ql,workcap,capture,slip,nhprod,product,purity,recovery,tail)=>((feed-product)-tail)],ads12:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,pv,feed,yco,mass,eta)=>(((2*10)*yco)/(1+(10*yco))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,pv,feed,yco,mass,eta,qa)=>((((2*10)*0.35)*pv)/(1+((10*0.35)*pv))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,pv,feed,yco,mass,eta,qa,qd)=>(0.65*(qa-qd)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,pv,feed,yco,mass,eta,qa,qd,working)=>min((feed*yco),(mass*working)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,pv,feed,yco,mass,eta,qa,qd,working,capture)=>((100*capture)/(feed*yco)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,pv,feed,yco,mass,eta,qa,qd,working,capture,rec)=>((capture/0.35)+(0.03*mass)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,pv,feed,yco,mass,eta,qa,qd,working,capture,rec,evac)=>((100*capture)/evac),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,pv,feed,yco,mass,eta,qa,qd,working,capture,rec,evac,cofraction)=>(((evac*8.314462618)*298)/(100000*pv)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,pv,feed,yco,mass,eta,qa,qd,working,capture,rec,evac,cofraction,vol)=>((((evac*0.008314462618)*298)*log((1/pv)))/eta),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,pv,feed,yco,mass,eta,qa,qd,working,capture,rec,evac,cofraction,vol,work)=>(work/((3600*4.401e-05)*capture)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,pv,feed,yco,mass,eta,qa,qd,working,capture,rec,evac,cofraction,vol,work,energy)=>((feed*(1-yco))-(evac-capture))],ads13:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,regen,pa,pr,mass,hr,heater)=>(20*exp(((30/0.008314462618)*((1/regen)-(1/298))))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,regen,pa,pr,mass,hr,heater,br)=>(((2*20)*pa)/(1+(20*pa))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,regen,pa,pr,mass,hr,heater,br,qa)=>(((2*br)*pr)/(1+(br*pr))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,regen,pa,pr,mass,hr,heater,br,qa,qr)=>((0.8*mass)*(qa-qr)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,regen,pa,pr,mass,hr,heater,br,qa,qr,released)=>(0.04401*released),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,regen,pa,pr,mass,hr,heater,br,qa,qr,released,comass)=>((mass*1.1)*(regen-298)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,regen,pa,pr,mass,hr,heater,br,qa,qr,released,comass,sens)=>((1-hr)*sens),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,regen,pa,pr,mass,hr,heater,br,qa,qr,released,comass,sens,net_sens)=>(released*30),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,regen,pa,pr,mass,hr,heater,br,qa,qr,released,comass,sens,net_sens,des)=>(0.12*sens),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,regen,pa,pr,mass,hr,heater,br,qa,qr,released,comass,sens,net_sens,des,loss)=>((net_sens+des)+loss),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,regen,pa,pr,mass,hr,heater,br,qa,qr,released,comass,sens,net_sens,des,loss,total)=>(total/(1000*comass)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,regen,pa,pr,mass,hr,heater,br,qa,qr,released,comass,sens,net_sens,des,loss,total,specific)=>(total/(60*heater))],ads14:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,voidv,alpha,slot,flow)=>((ph+pl)/2),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,voidv,alpha,slot,flow,peq)=>((alpha*(ph-pl))/2),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,voidv,alpha,slot,flow,peq,dp)=>(ph-dp),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,voidv,alpha,slot,flow,peq,dp,pd)=>(pl+dp),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,voidv,alpha,slot,flow,peq,dp,pd,pr)=>(((100000*voidv)*dp)/(8.314462618*300)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,voidv,alpha,slot,flow,peq,dp,pd,pr,neq)=>(((100000*voidv)*(ph-pl))/(8.314462618*300)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,voidv,alpha,slot,flow,peq,dp,pd,pr,neq,base_make)=>(base_make-neq),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,voidv,alpha,slot,flow,peq,dp,pd,pr,neq,base_make,makeup)=>((100*neq)/base_make),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,voidv,alpha,slot,flow,peq,dp,pd,pr,neq,base_make,makeup,saved)=>(((0.75*flow)*slot)-makeup),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,voidv,alpha,slot,flow,peq,dp,pd,pr,neq,base_make,makeup,saved,net)=>((3600*net)/slot),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ph,pl,voidv,alpha,slot,flow,peq,dp,pd,pr,neq,base_make,makeup,saved,net,rate)=>(4*slot)],ads15:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ta,tr,ka,kr,mass,dead)=>exp(((-ka)*ta)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ta,tr,ka,kr,mass,dead,af)=>exp(((-kr)*tr)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ta,tr,ka,kr,mass,dead,af,bf)=>(af*bf),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ta,tr,ka,kr,mass,dead,af,bf,contraction)=>((((bf*(1-af))*2)+((1-bf)*0.2))/(1-contraction)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ta,tr,ka,kr,mass,dead,af,bf,contraction,qstar)=>(2+((qstar-2)*af)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ta,tr,ka,kr,mass,dead,af,bf,contraction,qstar,qend)=>(qend-qstar),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ta,tr,ka,kr,mass,dead,af,bf,contraction,qstar,qend,wing)=>(mass*wing),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ta,tr,ka,kr,mass,dead,af,bf,contraction,qstar,qend,wing,ncap)=>((ta+tr)+dead),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ta,tr,ka,kr,mass,dead,af,bf,contraction,qstar,qend,wing,ncap,cyctime)=>((3600*wing)/cyctime),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ta,tr,ka,kr,mass,dead,af,bf,contraction,qstar,qend,wing,ncap,cyctime,prod)=>ceil((log(0.01)/log(contraction))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ta,tr,ka,kr,mass,dead,af,bf,contraction,qstar,qend,wing,ncap,cyctime,prod,nconv)=>(qstar+((0.2-qstar)*(contraction**5))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ta,tr,ka,kr,mass,dead,af,bf,contraction,qstar,qend,wing,ncap,cyctime,prod,nconv,q5)=>((3600*((((((ka*af)*((1-bf)**2))*1.8)/((1-contraction)**2))*cyctime)-wing))/(cyctime**2))],ads16:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ca,cb,kc,qs,mass)=>((kc*ca)/cb),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ca,cb,kc,qs,mass,ratio)=>(ratio/(1+ratio)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ca,cb,kc,qs,mass,ratio,ya)=>(1-ya),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ca,cb,kc,qs,mass,ratio,ya,yb)=>(qs*ya),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ca,cb,kc,qs,mass,ratio,ya,yb,qa)=>(mass*qa),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ca,cb,kc,qs,mass,ratio,ya,yb,qa,na)=>(((qs*kc)*cb)/((cb+(kc*ca))**2)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,ca,cb,kc,qs,mass,ratio,ya,yb,qa,na,slope)=>(1-ya)],ads17:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,vb,qb,util,flow,cf,off)=>((vb*qb)*util),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,vb,qb,util,flow,cf,off,usable)=>((flow*cf)*0.95),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,vb,qb,util,flow,cf,off,usable,rate)=>(usable/rate),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,vb,qb,util,flow,cf,off,usable,rate,service)=>(flow*service),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,vb,qb,util,flow,cf,off,usable,rate,service,treated)=>((1000*treated)/vb),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,vb,qb,util,flow,cf,off,usable,rate,service,treated,bedvol)=>((4*vb)/1000),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,vb,qb,util,flow,cf,off,usable,rate,service,treated,bedvol,waste)=>(treated-waste),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,vb,qb,util,flow,cf,off,usable,rate,service,treated,bedvol,waste,net)=>(net/(service+off)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,vb,qb,util,flow,cf,off,usable,rate,service,treated,bedvol,waste,net,average)=>(service-off)],ads18:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,vel,k1,alpha,eddy,massx)=>(alpha*k1),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,vel,k1,alpha,eddy,massx,k2)=>((eddy+(0.04/vel))+(massx*vel)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,vel,k1,alpha,eddy,massx,k2,h)=>((1000*length)/h),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,vel,k1,alpha,eddy,massx,k2,h,plates)=>((1000*length)/vel),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,vel,k1,alpha,eddy,massx,k2,h,plates,tm)=>(tm*(1+k1)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,vel,k1,alpha,eddy,massx,k2,h,plates,tm,tr1)=>(tm*(1+k2)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,vel,k1,alpha,eddy,massx,k2,h,plates,tm,tr1,tr2)=>((4*tr1)/sqrt(plates)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,vel,k1,alpha,eddy,massx,k2,h,plates,tm,tr1,tr2,w1)=>((4*tr2)/sqrt(plates)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,vel,k1,alpha,eddy,massx,k2,h,plates,tm,tr1,tr2,w1,w2)=>((2*(tr2-tr1))/(w1+w2)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,length,vel,k1,alpha,eddy,massx,k2,h,plates,tm,tr1,tr2,w1,w2,resolution)=>sqrt((0.04/massx))],ads19:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,q0,kd,cy,mass,loss,need)=>exp(((-kd)*cy)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,q0,kd,cy,mass,loss,need,frac)=>(q0*frac),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,q0,kd,cy,mass,loss,need,frac,q)=>(mass*exp(((-loss)*cy))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,q0,kd,cy,mass,loss,need,frac,q,survive)=>(q*survive),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,q0,kd,cy,mass,loss,need,frac,q,survive,working)=>(working-need),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,q0,kd,cy,mass,loss,need,frac,q,survive,working,margin)=>max(0,(log(((q0*mass)/need))/(kd+loss))),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,q0,kd,cy,mass,loss,need,frac,q,survive,working,margin,limit)=>max(0,(floor(limit)-cy))],ads20:[(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,flow,cf,eta,service,qfit,derate)=>((flow*cf)*eta),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,flow,cf,eta,service,qfit,derate,capture)=>(capture*service),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,flow,cf,eta,service,qfit,derate,capture,load)=>(qfit*derate),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,flow,cf,eta,service,qfit,derate,capture,load,qdesign)=>(load/qdesign),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,flow,cf,eta,service,qfit,derate,capture,load,qdesign,media)=>(media/650),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,flow,cf,eta,service,qfit,derate,capture,load,qdesign,media,volume)=>(flow*service),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,flow,cf,eta,service,qfit,derate,capture,load,qdesign,media,volume,gross)=>(4*volume),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,flow,cf,eta,service,qfit,derate,capture,load,qdesign,media,volume,gross,rinse)=>(gross-rinse),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,flow,cf,eta,service,qfit,derate,capture,load,qdesign,media,volume,gross,rinse,net)=>(net/gross),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,flow,cf,eta,service,qfit,derate,capture,load,qdesign,media,volume,gross,rinse,net,recovery)=>((2*media)*14),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,flow,cf,eta,service,qfit,derate,capture,load,qdesign,media,volume,gross,rinse,net,recovery,cost)=>((10*qfit)/((1*3)*0.95)),(exp,log,log10,sqrt,min,max,abs,pow,tanh,sinh,cosh,atan,ceil,floor,pi,flow,cf,eta,service,qfit,derate,capture,load,qdesign,media,volume,gross,rinse,net,recovery,cost,holdout)=>((100*(holdout-2.5))/2.5)]})[d.id];
 const calc=v=>{const r={...v},a=[...Object.values(env),...d.inputs.map(i=>r[i.key])];d.calc.forEach((c,j)=>{const n=fns[j](...a);if(!Number.isFinite(n))throw Error(c.key+' is nonfinite');r[c.key]=n;a.push(n);});return r;};
 const get=()=>Object.fromEntries(d.inputs.map(i=>[i.key,Number($('#control-'+i.key).value)]));
 const xi=d.inputs.find(i=>i.key===d.sweep.x),yi=d.calc.find(i=>i.key===d.sweep.y),fi=d.inputs.find(i=>i.key===d.sweep.family),colors=['#2845bc','#07857f','#bf590c'],dash=['','8 4','2 4'];
 const plot=$('#plot'), inspector=$('#inspect-value');
 const graph=(values,full=true)=>{
  const check=Number(inspector.value), actual=calc(values), fm=[fi.min,fi.min<fi.a&&fi.a<fi.max?fi.a:(fi.min+fi.max)/2,fi.max], N=100;
  const xs=Array.from({length:N+1},(_,j)=>xi.min+(xi.max-xi.min)*j/N),series=fm.map(f=>xs.map(x=>calc({...values,[xi.key]:x,[fi.key]:f})[yi.key]));
  const iv=fm.map(f=>calc({...values,[xi.key]:check,[fi.key]:f})[yi.key]);
  let lo=Math.min(...series.flat(),actual[yi.key],...iv),hi=Math.max(...series.flat(),actual[yi.key],...iv);
  if(hi===lo){lo-=Math.max(1,Math.abs(lo)*.05);hi+=Math.max(1,Math.abs(hi)*.05);}else{const span=hi-lo;lo-=span*.07;hi+=span*.09;}
  const left=97,right=674,top=31,bottom=306,X=x=>left+(x-xi.min)/(xi.max-xi.min)*(right-left),Y=y=>bottom-(y-lo)/(hi-lo)*(bottom-top);
  let out='<title>'+escapeHTML(yi.label+' against '+xi.label)+'</title>';
  for(let i=0;i<=5;i++){const y=lo+(hi-lo)*i/5,py=Y(y),x=xi.min+(xi.max-xi.min)*i/5,px=X(x);out+=`<line x1="${left}" x2="${right}" y1="${py}" y2="${py}" stroke="#b6c1c7" opacity=".6"/><text x="${left-9}" y="${py+5}" text-anchor="end" font-size="15" fill="currentColor">${fmt(y)}</text><text x="${px}" y="${bottom+22}" text-anchor="middle" font-size="15" fill="currentColor">${fmt(x)}</text>`;}
  out+=`<path d="M${left} ${top}V${bottom}H${right}" fill="none" stroke="currentColor" stroke-width="1.4"/><text x="${(left+right)/2}" y="352" text-anchor="middle" font-size="16" fill="currentColor">${escapeHTML(xi.label+' ('+xi.unit+')')}</text><text x="20" y="${(top+bottom)/2}" text-anchor="middle" transform="rotate(-90 20 ${(top+bottom)/2})" font-size="16" fill="currentColor">${escapeHTML(yi.label+' ('+yi.unit+')')}</text>`;
  series.forEach((ys,j)=>{out+=`<polyline points="${xs.map((x,i)=>X(x)+','+Y(ys[i])).join(' ')}" stroke="${colors[j]}" stroke-width="3" fill="none" stroke-dasharray="${dash[j]}"/>`;});
  out+=`<line x1="${X(check)}" x2="${X(check)}" y1="${top}" y2="${bottom}" stroke="currentColor" stroke-dasharray="4 4" opacity=".7"/>`;
  iv.forEach((v,j)=>{out+=`<circle cx="${X(check)}" cy="${Y(v)}" r="4.5" fill="${colors[j]}" stroke="#fff"/>`;});
  out+=`<circle cx="${X(values[xi.key])}" cy="${Y(actual[yi.key])}" r="6" fill="#18242c" stroke="#fff" stroke-width="1.5"/>`;
  plot.innerHTML=out;
  $('#legend').innerHTML='<strong>'+escapeHTML(fi.label+' ('+fi.unit+')')+'</strong> '+fm.map((v,j)=>`<span style="--color:${colors[j]}">${fmt(v)}</span>`).join('')+'<small>● Current operating point</small>';
  $('#inspect-out').textContent=fmt(check);
  $('#inspect-results').innerHTML=iv.map((v,j)=>`<span style="--color:${colors[j]}">${fmt(fm[j])} → ${fmt(v)} ${escapeHTML(yi.unit)}</span>`).join('');
  if(full){d.inputs.forEach(i=>$('#val-'+i.key).textContent=fmt(values[i.key]));
   const selected=[yi,...d.calc.filter(c=>c.key!==yi.key).slice(-2)];
   $('#metrics').innerHTML=selected.map(c=>`<div class="metric"><small>${escapeHTML(c.label)}</small><b data-result="${c.key}">${fmt(actual[c.key])}</b><small>${escapeHTML(c.unit)}</small></div>`).join('');
   $('#modelresults').innerHTML='<thead><tr><th>Calculated quantity</th><th>Value</th><th>Units</th></tr></thead><tbody>'+d.calc.map(c=>`<tr data-key="${c.key}"><td>${escapeHTML(c.label)}</td><td>${fmt(actual[c.key])}</td><td>${escapeHTML(c.unit)}</td></tr>`).join('')+'</tbody>';
  }
 };
 const render=()=>{try{graph(get());}catch(e){console.error(e);$('#metrics').textContent='Invalid model state: '+e.message;}};
 $$('[data-case]').forEach(btn=>btn.addEventListener('click',()=>{$$('[data-case]').forEach(b=>b.setAttribute('aria-pressed',String(b===btn)));d.inputs.forEach(i=>$('#control-'+i.key).value=i[btn.dataset.case]);inspector.value=xi[btn.dataset.case];render();}));
 $$('input[data-key]').forEach(input=>input.addEventListener('input',()=>{$$('[data-case]').forEach(b=>b.setAttribute('aria-pressed','false'));render();}));
 inspector.addEventListener('input',()=>graph(get(),false));render();
 $$('.practice').forEach(p=>$('.checkpractice',p).addEventListener('click',()=>{const input=$('.practice-answer',p),got=Number(input.value),want=Number($('.checkpractice',p).dataset.answer);$('.feedback',p).textContent=input.value===''?'Enter a numerical value.':Math.abs(got-want)<=Math.max(1e-8,.005*Math.abs(want))?'Correct within 0.5% numerical tolerance.':'Not yet. Review the units, equation and intermediate values.';}));
 $('#quizform').addEventListener('submit',e=>{e.preventDefault();let score=0,count=0;d.quiz.forEach((q,j)=>{const a=$('input[name="quiz'+j+'"]:checked');const ok=a&&Number(a.value)===q.correct;if(a)count++;if(ok)score++;$('#feedback-'+j).textContent=(ok?'Correct. ':a?'Not correct. ':'Not answered. ')+q.why;});$('#score').textContent=score+' / '+d.quiz.length+' correct · '+count+' answered';});
 $('#quizform').addEventListener('reset',()=>{$('#score').textContent='';$$('.qq .feedback').forEach(e=>e.textContent='');});
}

const searchIndex={"ads01": "ads01 Thermodynamics of adsorption A gas-purification laboratory compares equilibrium CO\u2082 uptake at two temperatures. A volumetric apparatus reports a surface-excess loading, while the model uses absolute loading. Reconcile those quantities and isolate the temperature dependence of the affinity before translating an equilibrium result into cyclic working capacity. Every parameter and measurement in the model is synthetic. Why does a hot, high-pressure adsorber hold less contaminant than a cool one, and which loading does the balance require? Gas reservoir (p,T) Packed sorbent pellets One pore / ideal surface sites Assigned adsorbed-phase volume Pressure and temperature sensors Start with the inventory boundary Thermodynamic driving force Site occupancy and temperature Interpreting measurements Isostere versus isotherm Engineering working inventory", "ads02": "ads02 Adsorption isotherms and model discrimination A designer screens a heterogeneous sorbent from synthetic equilibrium measurements over a limited pressure range. Compare one-site Langmuir, Freundlich, Sips and Toth responses with harmonized parameters at fixed temperature. Calculate local slopes, working inventory and model disagreement, then decide what additional data would justify extrapolation. Can two isotherms that agree near one test pressure predict different gas-purification performance at a new pressure? Volumetric adsorption cell Pressure transducer Uniform energy sites Distributed energy sites Finite saturation capacity One site versus a distribution A power law has a restricted domain Sips and Toth serve different limits Slope determines more than capacity Fit with an explicit error model Challenge range and physical plausibility", "ads03": "ads03 Multicomponent adsorption and ideal adsorbed solution theory A two-gas polishing bed treats a mixture A/B with ideal gas-phase fugacities and shared sites. Derive competitive Langmuir equilibrium, recover it analytically from ideal adsorbed solution theory (IAST) for equal saturation capacities, and predict loading, adsorbed composition, selectivity and competition loss using synthetic input parameters. When a weakly adsorbed impurity occupies shared sites, how much does the target species lose in equilibrium capture? Mixed feed A and B Common packed-bed sites Vacant sites Competitor B on shared surface Gas outlet Competition changes equilibrium inventory A consistent shared capacity Ideal adsorbed solution theory How IAST is solved Selection and process consequences Model applicability and validation", "ads04": "ads04 Adsorbent structure, physisorption and pore characterization Two hypothetical pellets have different nitrogen physisorption data and pore volume. Evaluate the BET monolayer equivalent and area, compare a simple cylindrical-equivalent diameter and intraparticle porosity, and explain which characterization evidence is still required for a selective adsorbent. Does greater nitrogen BET area necessarily imply greater usable target-gas capacity and faster adsorption? Nitrogen physisorption cell Vacuum and manometric line Pellet envelope Macropore and mesopore pathways Micropore sites Why pores matter A nitrogen measurement is a probe BET as a multilayer model Convert using molecular area Pore volume and envelope Select tests by performance objective", "ads05": "ads05 Adsorption kinetics, film resistance and intraparticle diffusion A stirred laboratory cell applies a constant dilute concentration step to synthetic spherical adsorbent pellets. Calculate film and intraparticle characteristic times, combine them using a moment-matched linear driving force model and compare finite-time loading. Distinguish equilibrium capacity from rate and derive the limits of the lumped model. Will decreasing adsorbent pellet diameter improve usable cycle loading, and which resistance limits the benefit? Step concentration c_b External film Pellet radius Radial internal loading gradient Micropore domains A sequence of transport tasks External film as a boundary condition Internal diffusion and averaging Why the factor 15 appears Sizing trade-off Experimental interpretation From particle to column", "ads06": "ads06 Packed-bed conservation equations and axial dispersion Follow a dilute dissolved impurity through a packed column whose void fraction is 0.40 and dry adsorbent mass per bed volume is 400 kg/m\u00b3. Measure superficial flow, find the storage coefficient of a reversible linear equilibrium, and distinguish retention from spreading. This lesson combines differential conservation with a high-P\u00e9clet, linear-equilibrium moment model. All values are synthetic; there is no fit to a specific plant. A tracer takes seconds to cross a bed. Why does an adsorbing solute take minutes, and what controls how sharply it emerges? Inlet tracer/solute Interparticle liquid Pellet storage q Dispersive flux Effluent sampling A representative section of packing Choose the correct velocity A distributed conservation equation Closure for interphase transfer Boundaries and moments What one trace cannot tell us", "ads07": "ads07 Breakthrough curves and mass-transfer zones A synthetic aqueous polishing column receives constant flow and feed concentration. Model the measured outlet rise with a piecewise linear breakthrough ramp, integrate the retained inventory exactly, and infer an equivalent unused bed length. Use the approximation to estimate service times and identify what new pilot measurements are needed before scale-up. Two beds have the same equilibrium capacity. Which one meets a strict effluent limit for longer? Clean downstream media Loaded upstream media Mass-transfer zone Feed flow Outlet sampling The specification determines service time Read the shape of the evolving front Use area, not a point estimate, for inventory Choose a deliberately simple front Equivalent unused bed length Scale up with front and distribution evidence", "ads08": "ads08 Non-isothermal adsorption and thermal fronts Use a synthetic local bed segment that adsorbs a known amount over an imposed loading interval. Solve a first-order energy balance with heat release, external heat loss and effective thermal capacity on a dry-adsorbent basis. Use a van\u2019t Hoff affinity correction to diagnose how heating may compromise uptake. This is an imposed-uptake model, not a self-consistent packed-bed prediction. A bed has generous equilibrium capacity at room temperature. What happens when adsorption heats the pellets? Inlet gas or liquid Loaded pellets Heat-release zone Wall heat loss Axial heat convection Thermocouples Adsorption redistributes energy Keep a consistent heat convention Effective thermal storage Heat loss competes with release Temperature feeds back into equilibrium A moving thermal front", "ads09": "ads09 Multicomponent breakthrough and competitive displacement Use a local 10 kg-equivalent dry-adsorbent segment to model competition after a feed composition change. A weaker solute W is initially equilibrated with the sorbent. Introducing stronger competitor S decreases the shared-site equilibrium loading of W. The released inventory raises the outlet W rate above its unchanged feed rate. The model assumes constant volumetric flow and instantaneous fluid passthrough of this localized release; it is a mass-balanced pulse proxy, not a spatial breakthrough solver. The incoming weak impurity has not changed, yet the measured outlet exceeds the inlet after a stronger adsorbate enters. Is the analyzer necessarily wrong? Weak W feed Incoming competitor S Shared adsorption sites Released W Outlet analyzer Single component data cannot establish competition An equilibrium shift is a real source to the fluid Why the outlet can exceed the inlet A deliberately local approximation Affinity couples the two components More than one cause of roll-up", "ads10": "ads10 Numerical modelling and verification of fixed beds Advance a synthetic linear-equilibrium adsorption model by one explicit conservative finite-volume step across three cells. Compute the Courant and diffusion numbers, face-flux mass closure, and a leading-order numerical diffusion diagnostic. Learn how to choose time steps, refine grids, preserve species mass and avoid confusing algorithmic smoothing with uptake resistance. A supplemental Python benchmark extends the same spatial scheme to an arbitrary number of cells and repeats the time integration. A coarse-grid simulator gives an attractive broad breakthrough curve. Is that broadening physical or numerical? Feed flux u Cell 1 old 0.6 Cell 2 old 0.3 Cell 3 old 0.1 Shared face fluxes Effluent flux From a PDE to control volumes Advection and dispersion at a face Forward Euler and positivity What numerical diffusion looks like A useful three-cell check Separate verification from validation Extend beyond rapid equilibrium", "ads11": "ads11 Pressure swing adsorption (PSA) A synthetic H\u2082/CO\u2082 separation uses a porous adsorbent that binds CO\u2082 much more strongly than H\u2082. Estimate reversible working capacity, impurity breakthrough losses, product purity and hydrogen recovery over a whole cycle, then test why greater feed pressure can provide diminishing returns. The reduced-order model is an accounting screen, with all cycle quantities measured per bed. It is not a design specification or an operating procedure. Why can a hydrogen purifier meet purity at low throughput yet fail when the same bed processes more gas? H\u2082/CO\u2082 feed Adsorbent pellet bed High-state loading qH Low-state loading qL H\u2082-rich export CO\u2082 release and H\u2082 purge loss A selective solid stores impurity between pressure levels Partial pressure is the thermodynamic driving variable The cycle has distinct flow and inventory events An effective capacity closes one unresolved transport problem Purity is a composition and recovery is a yield A practical model must explain where the simplifications break", "ads12": "ads12 Vacuum swing adsorption (VSA/VPSA) Consider a hypothetical near-atmospheric CO\u2082/N\u2082 separation with an adsorbent that releases CO\u2082 under vacuum. Compare accessible working capacity and CO\u2082 recovery with an idealized vacuum work estimate that accounts for additional evacuated gas. Analyze the lower-bound compression work, the effect of residual gas and how the result changes when the feed becomes dilute. Is a deeper vacuum worth its extra specific electrical demand when the recovery target is already met? Near-atmospheric mixed feed Adsorber CO\u2082-lean exhaust Vacuum pump Mixed evacuated product Discharge reference Vacuum changes equilibrium without feed compression Desorption is paid for through the vacuum system A limited pressure-swing inventory model The vacuum pump moves more than the desired adsorbate Use a well-defined energy denominator The plant criterion needs mass balance, pump data and constraints", "ads13": "ads13 Temperature swing adsorption (TSA) A synthetic solid adsorbent removes CO\u2082 at 298 K and releases it at an elevated temperature under a dilute regeneration environment. Calculate the equilibrium change, released mass, sensible heating, heat of desorption and lumped heat loss. Compare partial sensible-heat recovery and the time scale associated with net heater duty. This is an equilibrium and energy screen for a teaching system, not a facility heat-transfer or control model. Can a hotter regeneration cycle capture more CO\u2082 yet consume more heat per tonne than a cooler cycle? Cool loaded adsorbent Warm regeneration bed Heat recovery loop External heat Released CO\u2082 Cold and hot sorbent states Exothermic sorption favors the cooler equilibrium state Define a synthetic thermodynamic model Sensible energy can exceed the bond-breaking heat Recover part of the sensible heat and preserve the boundary Temperature swings couple heat and mass transport Optimize usable mass per required energy under constraints", "ads14": "ads14 Multi-bed cyclic systems Study a synthetic four-bed staggered cycle using ideal-gas void-volume balances for a donor near the high-pressure state and a receiver near the low-pressure state. Compare full and incomplete pressure equalization, residual pressure gaps, product gas makeup and a recurring export-inventory proxy. The model treats gas transfer as an idealized accounting event. It does not model valve or pressure transient mechanics. How much void gas can be transferred internally during bed-to-bed equalization, and how should that credit enter the net product balance? Adsorbing bed A High-pressure donor D Regenerating bed G Low-pressure receiver R Internal gas transfer D to R Feed and net-product headers Multiple beds share the tasks of a cycle Void gas is a significant storage term Equalization pressure is derived from inventory conservation An incomplete equalization can save only part of the ideal gas inventory Account for makeup and export on a single interval Time and quality must be integrated with gas balance", "ads15": "ads15 Cyclic steady state and cycle optimization Analyze a synthetic single-state adsorption\u2013regeneration map. Propagate adsorbed inventory using finite-rate exponential relaxation, solve the recurring fixed point analytically, estimate cycles to convergence and compare hourly productivity at alternative cycle times. This recurrence is mathematically explicit and verifiable. It is a reduction of a distributed bed, not a complete adsorption cycle simulator. Why can lengthening adsorption increase capacity per cycle while decreasing the amount separated per hour? High equilibrium qH Low equilibrium qL Adsorption endpoint Regeneration endpoint Recurring start q* One complete period Cyclic steady state is periodic An exactly solvable finite-rate state model Compose the exact step maps Derive recurring working capacity Productivity rewards recovered amount and time simultaneously Check convergence and industrial constraints", "ads16": "ads16 Ion exchange equilibrium and selectivity A selective polishing stage treats a sodium-rich stream carrying a monovalent target cation A. Estimate equilibrium bound inventory and its sensitivity to the competing salt, using the same conditional coefficient and concentration convention. Why does a resin lose selectivity when competing salt rises? Fixed negative groups Target A\u207a Competitor B\u207a Pore liquid Outlet A fixed charge needs a counterion Exchange is a coupled reaction Separate preference from capacity Why activity matters Equilibrium is one boundary Unequal charge", "ads17": "ads17 Ion exchange column sizing and regeneration A polishing stage sees constant target load. Estimate usable service inventory, treated volume and regeneration downtime with a defined product boundary. Compare two operating campaigns using the same wet bed. Can a two-bed train finish regeneration before its partner saturates? Feed monitor Duty bed Standby bed Product monitor Regeneration A packed volume is a basis Define a service endpoint Balance service Regeneration and rinse Duty and standby Close the material balance", "ads18": "ads18 Preparative chromatography and resolution Two dilute solutes travel through a liquid chromatography column, with linear equilibrium and a common plate count. Explore the width, retention and productivity tradeoff. Why can a faster column lose resolution even as it finishes sooner? Feed plug Stationary phase Solute A Solute B Detector Collection Retention comes from partitioning Dispersion sets usability Velocity convention Resolution Preparative loading Optimization", "ads19": "ads19 Adsorbent degradation, uncertainty and scale-up A cyclic contactor loses usable capacity with age. Distinguish degradation per surviving kg from lost media inventory and estimate the screening threshold under a synthetic exponential model. Did the adsorbent lose active sites, or did the plant lose adsorbent? Fresh pellets Aged pores Lost fines Bed inventory Outlet filter Two kinds of capacity loss Working capacity Empirical aging law Measurement identifiability Scale-up validity Uncertainty and economics", "ads20": "ads20 Capstone \u00b7 Integrated adsorption and ion exchange process design Synthetic study of clarified industrial water with a monovalent surrogate target. Calibrate inventory, challenge a forecast with reserved data and compare two scale-up designs. Can a pilot model justify a commercial polishing train? Clarified feed Duty column Standby column Product monitor Regenerant waste Reserve data Define boundaries Calibration Reserve data Scale on loading Account water and cost Confirm commercial performance"};
const learn=$('#learning'),dialog=$('#search'),q=$('#q'),results=$('#results'),current=$('.lesson')?.dataset.slug;
let progress={done:[],saved:[]},personal=false;
const studyKey='chemeverse:study:v1',doneKey='chemeverse:done:v1';
const adsSlug=id=>id.replace(/^ads(?=\d)/,'ads-');
const adsIDs=slugs=>slugs.filter(s=>/^ads-(0[1-9]|1[0-9]|20)$/.test(s)).map(s=>s.replace('-',''));
function study(){return {version:1,bookmarks:[],recent:[],attempts:[],...JSON.parse(localStorage.getItem(studyKey)||'{}')}}
function completed(){return JSON.parse(localStorage.getItem(doneKey)||'[]')}
function refreshProgress(){
 try{progress={done:adsIDs(completed()),saved:adsIDs(study().bookmarks)}}catch{}
}
function storeFlag(key,active){
 const slug=adsSlug(current), state=study();
 const others=(key==='done'?completed():state.bookmarks).filter(s=>s!==slug);
 if(active)others.unshift(slug);
 if(key==='done')localStorage.setItem(doneKey,JSON.stringify(others));
 else localStorage.setItem(studyKey,JSON.stringify({...state,bookmarks:others}));
}
refreshProgress();
for(const event of ['pageshow','storage'])addEventListener(event,()=>{refreshProgress();paint()});
if(current){
 const slug=adsSlug(current);
 try{const state=study();state.recent=[slug,...state.recent.filter(v=>v!==slug)].slice(0,12);localStorage.setItem(studyKey,JSON.stringify(state))}catch{}
 $('#quizform').addEventListener('submit',()=>{
  const quiz=JSON.parse(dataEl.textContent).quiz;
  const missed=quiz.flatMap((q,i)=>Number($('input[name="quiz'+i+'"]:checked')?.value)===q.correct?[]:[i+1]);
  try{
   const state=study();
   state.attempts.unshift({slug,time:Date.now(),right:quiz.length-missed.length,total:quiz.length,missed});
   state.attempts=state.attempts.slice(0,500);localStorage.setItem(studyKey,JSON.stringify(state));
   if(!missed.length){storeFlag('done',true);refreshProgress();paint()}
  }catch{}
 });
}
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
  $('#start').href=$('a',rows[0]).href;$('#start').textContent='Start ADS01 →';const next=rows.find(x=>!progress.done.includes(x.dataset.slug));
  if(next&&progress.done.length){$('#start').href=$('a',next).href;$('#start').textContent='Continue '+next.dataset.slug.toUpperCase()+' →'}
 }
}
function toggle(key){let a=progress[key];if(a.includes(current))a.splice(a.indexOf(current),1);else a.push(current);try{storeFlag(key,a.includes(current))}catch{$('#done-state').textContent='Progress is temporary because browser storage is unavailable.';$('#save-lesson').title='Temporary bookmark on this device'}paint()}
$('#mark-done')?.addEventListener('click',()=>toggle('done'));$('#save-lesson')?.addEventListener('click',()=>toggle('saved'));paint();
function showResults(){
 results.replaceChildren();const query=q.value.toLowerCase().trim();
 for(const row of $$('li[data-slug]')){
 const a=$('a',row),slug=row.dataset.slug;if(personal&&!progress.done.includes(slug)&&!progress.saved.includes(slug))continue;
 if(!(a.textContent+' '+searchIndex[slug]).toLowerCase().includes(query))continue;
 const li=document.createElement('li'),link=document.createElement('a');link.href=a.href;link.textContent=a.textContent+(personal?' · '+$('small',row).textContent:'');li.append(link);results.append(li);
 }
 if(!results.children.length){const li=document.createElement('li');li.style.padding='16px';li.textContent=personal?'No matching saved or completed ADS lessons in this browser.':'No matching ADS lessons.';results.append(li)}
}
function search(saved){personal=saved;q.value='';q.placeholder=saved?'My learning · Saved and completed ADS lessons':'Search ADS lessons and equipment…';showResults();dialog.showModal();q.focus()}
$('#open-search').onclick=()=>search(false);q.oninput=showResults;
document.addEventListener('keydown',e=>{if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'){e.preventDefault();search(false)}});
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
