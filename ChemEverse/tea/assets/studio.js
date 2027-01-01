'use strict';
function annual(v) {
 const {a,y,q,d,p,c,r,h,cost,lag}=v,s=Math.min(200*a*y*q,d);
 let wc=0,net=-c,peak=c,bank=c*.4,flows=[],npv=-c;
 for (let i=1;i<=10;i++){
  let active=i-lag, volume=s*(active<=0?0:active==1?.5:active==2?.8:1),sales=volume*p,variable=volume*cost/y/q,
   surplus=sales-variable-1800,tax=Math.max(0,surplus-c/10)*.25,balance=i==10?0:(sales*45-10*variable)/365,change=balance-wc,
   cash=surplus-tax-change-100-(i==10?200:0),service=i>5?0:bank*.06+c*.08,eq=cash-service;
  wc=balance;bank-=i<=5?c*.08:0;npv+=cash/(1+r)**i;net+=cash;peak=Math.max(peak,-net)
  flows.push([i,volume,surplus,change,tax,cash,service,service?cash/service:null,eq]);
 }
 let pw=(1-(1+r)**-10)/r,years=pw-(1-(1+r)**(-lag))/r;
 let build=years*s*(p-cost/y/q)-1800*pw-c, toll=years*(s*p-Math.max(s,60)*h)-150*pw;
 return {s,flows,peak,npv,steady:(c/pw+1800)/s+cost/y/q,build,toll,threshold:(p*s-(820+150*pw)/years)/Math.max(60,s)}
}
function floorPrice(v){
 let l=0,u=1500;
 if(annual({...v,p:u}).npv<0)return Infinity;
 for(let j=0;j<40;j++){let p=(l+u)/2;if(annual({...v,p}).npv<0)l=p;else u=p}return u;
}
function risk(v){
 let z=72541;const rand=()=>((z=z*16807%2147483647)/2147483647),g=()=>Math.sqrt(-2*Math.log(rand()))*Math.cos(Math.PI*2*rand());
 let arr=[],matrix=[];
 for(let j=0;j<2000;j++){
  let u=g(),k=g(),price=Math.max(0,v.p+6*u),cost=Math.max(0,v.cost+2*(v.rho*u+Math.sqrt(1-v.rho*v.rho)*k)),yield1=Math.min(1,Math.max(.15,v.y+.035*g())),cap=v.c*Math.exp(.15*g()-.01125),d=Math.max(1,v.d+12*g()),a=Math.min(1,Math.max(.3,v.a+.04*g())),lag=Math.min(5,v.lag+(rand()<.2?1:0));
  let result=annual({...v,a,d,p:price,cost,y:yield1,c:cap,lag});arr.push(result.npv);matrix.push([price,cost,yield1,cap,d,a,lag,result.npv,result.peak])
 }
 arr.sort((a,b)=>a-b)
 return {arr,matrix}
}
function tollNPV(price,yieldFraction,demand,availability,lag,quality,rate,fee){
 const plateau=Math.min(demand,200*availability*yieldFraction*quality);
 let pv=0,wc=0;
 for(let t=1;t<=10;t++){
  const k=t-lag,sold=plateau*(k<=0?0:k===1?.5:k===2?.8:1);
  const bill=k<=0?0:fee*Math.max(60,sold),revenue=sold*price;
  const margin=revenue-bill-150,closing=t===10?0:(45*revenue-30*bill)/365;
  pv+=(margin-.25*Math.max(0,margin)+wc-closing)/(1+rate)**t;
  wc=closing;
 }
 return pv
}
function projectRows(v,flows){
 return [[0,0,0,0,0,-v.c,0,null,-.6*v.c],...flows].map(row=>[...row,v.r,row[5]/(1+v.r)**row[0]])
}
function pairedRows(v,matrix){
 return matrix.map(row=>{
  const [price,,y,,d,a,lag]=row;
  return [...row,v.q,v.r,v.h,tollNPV(price,y,d,a,lag,v.q,v.r,v.h)]
 })
}
function ui(){
 const fields=[['p','Net price ($/kg)',30,120,.01,52],['d','Orders (t/y)',30,160,1,90],['a','Availability (%)',50,100,1,80],['y','Yield (%)',50,95,1,75],['q','Accepted mass (%)',60,100,1,90],['c','Capital ($k)',2000,14000,1,8000],['cost','Variable cost ($/kg feed)',10,30,.1,18],['r','Real hurdle (%)',2,20,.25,10],['lag','Lost selling years',0,4,1,0],['h','Toll fee ($/kg)',30,70,.01,42],['rho','Price–feed cost correlation',-.95,.95,.01,.3]];
 const $=id=>document.getElementById(id),num=(v,n=2)=>v==null?'—':v.toLocaleString('en-CA',{minimumFractionDigits:n,maximumFractionDigits:n});
 $('fields').innerHTML=fields.map(([id,label,min,max,step,val])=>'<div class="driver"><label for="f'+id+'">'+label+'</label><input id="o'+id+'" type="number" aria-label="'+label+' exact value" min="'+min+'" max="'+max+'" step="'+step+'" value="'+val+'"><input type="range" id="f'+id+'" step="'+step+'" min="'+min+'" max="'+max+'" value="'+val+'"></div>').join('');
 let current,draws,settings;
 const block=(name,value)=>'<div><small>'+name+'</small><strong>'+value+'</strong></div>';
 function render(){
  const v={};fields.forEach(([id])=>{let x=+$('f'+id).value;const entry=$('o'+id);if(document.activeElement!==entry)entry.value=x;v[id]='ayqr'.includes(id)?x/100:x});
  const z=annual(v),floor=floorPrice(v);current=z.flows;settings=v;
  $('metrics').innerHTML=block('Steady price · $/kg',num(z.steady))+block('Dated price · $/kg',num(floor,4))+block('Project NPV · $k',num(z.npv))+block('Peak deficit · $k',num(z.peak))+block('Year 1 DSCR · times',num(z.flows[0][7],3))+block('Year 1 funding gap · $k',num(Math.max(0,-z.flows[0][8])));
  $('memo').textContent='Plateau sales of '+num(z.s)+' t/y. '+(z.npv<0?'The project misses the return target. ':'The project meets the return target. ')+(z.flows[0][8]<0?'Year one needs extra funding. ':'Year one covers scheduled service. ')+'Minimum cent quote at this volume is $'+num(Math.ceil(floor*100)/100)+'/kg.'+(floor>120?' This exceeds the price slider maximum.':floor<30?' This lies below the price slider minimum.':'');
  $('flows').innerHTML=current.map(row=>'<tr>'+row.map((v,j)=>'<td data-label="'+['Year','Sales (t)','Surplus','ΔWC','Tax','FCF','Service','DSCR','Equity'][j]+'">'+num(v,j===0?0:j===7?3:1)+'</td>').join('')+'</tr>').join('');
  let paths=[['Build',z.build],['Toll',z.toll],['Trial',820],['Stop',0]].sort((a,b)=>b[1]-a[1]);
  $('options').innerHTML=paths.map(([k,x])=>block(k+' · NPV ($k)',num(x))).join('');
  const lead=paths.filter(row=>Math.abs(row[1]-paths[0][1])<1e-8).map(x=>x[0]);
  let comparison=lead.length===1?'Highest screening NPV is '+lead[0].toLowerCase()+'. ':lead.join(' and ')+' tie for first place. ';
  comparison+=z.threshold<0?'Even free tolling falls short of the fixed trial value. Matching it would require a subsidy of $'+num(-z.threshold,3)+'/kg billed.':'The toll fee equating toll and trial is $'+num(z.threshold,3)+'/kg billed. ';
  if(z.threshold>=0&&z.threshold<30)comparison+='Trial beats toll throughout the available fee range. ';
  if(z.threshold>70)comparison+='Toll beats trial throughout the available fee range. ';
  $('which').textContent=comparison+' Compare the build value separately.';
  let {arr,matrix}=risk(v);draws=matrix;
  $('risks').innerHTML=block('Probability of loss',num(arr.filter(x=>x<0).length/20,2)+'%')+block('5th percentile · $k',num(arr[99],0))+block('Median · $k',num((arr[999]+arr[1000])/2,0))+block('95th percentile · $k',num(arr[1899],0));
  const bins=Array(24).fill(0),low=Math.floor(Math.min(0,arr[0])/1000),high=Math.ceil(Math.max(0,arr.at(-1))/1000),width=high-low;
  for(let value of arr)bins[Math.min(23,Math.floor(24*(value/1000-low)/width))]++;
  const top=Math.ceil(Math.max(...bins)/50)*50;
  let t=(x,y,str,align='middle')=>'<text x="'+x+'" y="'+y+'" text-anchor="'+align+'" fill="#163445" font-size="15">'+str+'</text>',img=t(12,20,'Draws per interval','start')
  for(let i=0;i<=2;i++){let y=207-85*i;img+='<path d="M52 '+y+'h480" stroke="#d6dce5"/>'+t(42,y+4,top*i/2,'end')}
  bins.forEach((n,j)=>{let h=n/top*170;img+='<rect x="'+(52+j*20)+'" y="'+(207-h)+'" width="18" height="'+h+'" fill="#3354b6"><title>'+num(low+j*width/24)+' to '+num(low+(j+1)*width/24)+' $M · '+n+' draws</title></rect>'})
  let line=52-480*low/width;
  img+='<path d="M'+line+' 29v179" stroke="#b94816" stroke-width="2" stroke-dasharray="4 3"/>';
  for(let i=0;i<=4;i++)img+=t(52+120*i,230,num(low+i*width/4,1));
  $('hist').innerHTML=img+t(292,257,'Project NPV ($M)');
 }
 $('fields').oninput=e=>{if(e.target.type==='range')render()};
 fields.forEach(([id])=>{
  const box=$('o'+id),slider=$('f'+id);
  const sync=()=>{if(box.value!==''&&box.validity.valid){slider.value=box.value;render()}};
  box.oninput=sync;
  box.onblur=()=>{sync();box.value=slider.value};
  box.onkeydown=e=>{if(e.key==='Enter')box.blur()}
 });
 $('original').onclick=()=>{fields.forEach(([id,,,,,value])=>$('f'+id).value=value);render()};
 $('hurdle').onclick=()=>{$('original').click();$('fp').value=70.21;render()};
 function csv(file,head,rows){const link=document.createElement('a');link.href=URL.createObjectURL(new Blob([head+'\n'+rows.map(r=>r.join(',')).join('\n')],{type:'text/csv'}));link.download=file;link.click();setTimeout(()=>URL.revokeObjectURL(link.href),1500)}
 $('downloadFlow').onclick=()=>csv('cash.csv','year,sales_t,surplus_kCAD,deltaWC_kCAD,tax_kCAD,FCF_kCAD,service_kCAD,DSCR,equity_kCAD,discount_rate_fraction,discounted_FCF_kCAD',projectRows(settings,current));
 $('downloadRisk').onclick=()=>csv('risk.csv','price_CAD_kg,feedCost_CAD_kg,yield_fraction,capital_kCAD,demand_t,availability_fraction,lost_years,owned_NPV_kCAD,owned_peak_kCAD,accepted_fraction,discount_rate_fraction,toll_CAD_per_kg_billed,toll_NPV_kCAD',pairedRows(settings,draws));
 render();
}
if(typeof document!=='undefined')ui()
else module.exports={risk,annual,floorPrice,projectRows,pairedRows,tollNPV}

