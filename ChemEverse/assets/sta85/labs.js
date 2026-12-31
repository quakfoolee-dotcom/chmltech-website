const rawGrid=[["E1", 1, 0.8, 0.9, -1, 0, 22, 2, 1.365, 0.1, 0.5, 27.3, 99.45, 0.82], ["E1", 2, 1.6, 0.9, 1, 0, 22, 2, 1.64, 0.1, 0.5, 32.8, 98.55, 0.96], ["E1", 3, 1.2, 0.9, 0, 0, 22, 2, 1.61, 0.1, 0.5, 32.2, 99.0, 0.89], ["E1", 4, 0.8, 1.2, -1, 1, 22, 2, 1.35, 0.1, 0.5, 27, 99.57, 0.95], ["E1", 5, 1.2, 0.6, 0, -1, 22, 2, 1.3075, 0.1, 0.5, 26.15, 98.88, 0.76], ["E1", 6, 0.8, 0.6, -1, -1, 22, 2, 1.15, 0.1, 0.5, 23, 99.33, 0.69], ["E1", 7, 1.6, 1.2, 1, 1, 22, 2, 1.8, 0.1, 0.5, 36, 98.67, 1.09], ["E1", 8, 1.2, 1.2, 0, 1, 22, 2, 1.69, 0.1, 0.5, 33.8, 99.12, 1.02], ["E1", 9, 1.6, 0.6, 1, -1, 22, 2, 1.3, 0.1, 0.5, 26, 98.43, 0.83], ["E2", 1, 1.2, 0.9, 0, 0, 22, 2, 1.65, 0.1, 0.5, 33.0, 99.1, 0.91], ["E2", 2, 1.6, 1.2, 1, 1, 22, 2, 1.9, 0.1, 0.5, 38, 98.77, 1.11], ["E2", 3, 1.2, 0.6, 0, -1, 22, 2, 1.3425, 0.1, 0.5, 26.85, 98.98, 0.78], ["E2", 4, 1.6, 0.9, 1, 0, 22, 2, 1.695, 0.1, 0.5, 33.9, 98.65, 0.98], ["E2", 5, 0.8, 0.9, -1, 0, 22, 2, 1.41, 0.1, 0.5, 28.2, 99.55, 0.84], ["E2", 6, 1.6, 0.6, 1, -1, 22, 2, 1.3, 0.1, 0.5, 26, 98.53, 0.85], ["E2", 7, 1.2, 1.2, 0, 1, 22, 2, 1.7525, 0.1, 0.5, 35.05, 99.22, 1.04], ["E2", 8, 0.8, 1.2, -1, 1, 22, 2, 1.4, 0.1, 0.5, 28, 99.67, 0.97], ["E2", 9, 0.8, 0.6, -1, -1, 22, 2, 1.2, 0.1, 0.5, 24, 99.43, 0.71], ["E3", 1, 1.2, 1.2, 0, 1, 22, 2, 1.815, 0.1, 0.5, 36.3, 99.32, 1.06], ["E3", 2, 1.2, 0.9, 0, 0, 22, 2, 1.69, 0.1, 0.5, 33.8, 99.2, 0.93], ["E3", 3, 0.8, 1.2, -1, 1, 22, 2, 1.45, 0.1, 0.5, 29, 99.77, 0.99], ["E3", 4, 0.8, 0.9, -1, 0, 22, 2, 1.455, 0.1, 0.5, 29.1, 99.65, 0.86], ["E3", 5, 1.6, 0.9, 1, 0, 22, 2, 1.75, 0.1, 0.5, 35.0, 98.75, 1.0], ["E3", 6, 1.2, 0.6, 0, -1, 22, 2, 1.3775, 0.1, 0.5, 27.55, 99.08, 0.8], ["E3", 7, 0.8, 0.6, -1, -1, 22, 2, 1.25, 0.1, 0.5, 25, 99.53, 0.73], ["E3", 8, 1.6, 1.2, 1, 1, 22, 2, 2.0, 0.1, 0.5, 40, 98.87, 1.13], ["E3", 9, 1.6, 0.6, 1, -1, 22, 2, 1.3, 0.1, 0.5, 26, 98.63, 0.87]];
'use strict';
const seq=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((x,y)=>x+y,0),avg=a=>sum(a)/a.length,sd=a=>{let m=avg(a);return Math.sqrt(sum(a.map(x=>(x-m)**2))/(a.length-1))},sqrt=Math.sqrt,abs=Math.abs,fmt=(x,n=3)=>typeof x==='number'?Number(x.toFixed(n)):x;
function beta(x,a,b){
 function lg(z){let r=0;while(z<15){r-=Math.log(z);z++}return r+(z-.5)*Math.log(z)-z+.9189385332046727+1/(12*z)-1/(360*z**3)+1/(1260*z**5)-1/(1680*z**7)}
 if(x<=0)return 0;if(x>=1)return 1;
 if(x>(a+1)/(a+b+2))return 1-beta(1-x,b,a);
 let v=1,c=1,d=0;
 for(let i=1;i<300;i++){let k=Math.floor(i/2),t=i%2?-(a+k)*(a+b+k)*x/((a+2*k)*(a+2*k+1)):k*(b-k)*x/((a+2*k-1)*(a+2*k));d=1/(1+t*d);c=1+t/c;v*=c*d;if(Math.abs(c*d-1)<1e-14&&i>2)break}
 return Math.exp(lg(a+b)-lg(a)-lg(b)+a*Math.log(x)+b*Math.log(1-x))/a/v
}
function ts(t,df){let v=.5*beta(df/(df+t*t),df/2,.5);return t>=0?v:1-v}
let cache={};
function tc(df,alpha=.05){let id=df+'_'+alpha;if(id in cache)return cache[id];let l=0,h=100;for(let k=0;k<46;k++){let m=(l+h)/2;if(ts(m,df)>alpha)l=m;else h=m}return cache[id]=(l+h)/2}
function phi(z){let a=abs(z),t=1/(1+.2316419*a),p=.3989422804*Math.exp(-a*a/2)*t*(.31938153+t*(-.356563782+t*(1.781477937+t*(-1.821255978+t*1.330274429))));return z>=0?1-p:p}
function power(n,eff){
 let df=n-1,u=tc(df),m=sqrt(df-1),den=0,num=0
 let N=n===3?8000:800;for(let j=0;j<N;j++){let x=(m+9)*(j+.5)/N,w=Math.exp((df-1)*Math.log(x/Math.max(1,m))+(m*m-x*x)/2);den+=w;num+=w*phi(eff*sqrt(n)-u*x/sqrt(df))}
 return num/den
}
function rank(rows){
 let a=rows.map(r=>r.slice()),i=0;
 for(let j=0;j<a[0].length&&i<a.length;j++){let k=a.findIndex((r,k)=>k>=i&&abs(r[j])>1e-8);if(k<0)continue;[a[i],a[k]]=[a[k],a[i]];let v=a[i][j];a[i]=a[i].map(x=>x/v);a=a.map((r,k)=>k===i?r:r.map((x,h)=>x-a[i][h]*r[j]));i++}return i
}
const dot=(a,b)=>sum(a.map((x,i)=>x*b[i]))
function fit(X,y){
 let p=X[0].length,a=seq(p).map(j=>[...seq(p).map(i=>sum(X.map(r=>r[i]*r[j]))),sum(X.map((r,k)=>r[j]*y[k])),...seq(p).map(i=>+(i===j))])
 for(let j=0;j<p;j++){let v=a[j][j];if(abs(v)<1e-9)throw Error('Columns are dependent. Change the design before fitting.');a[j]=a[j].map(t=>t/v);a=a.map((r,i)=>i===j?r:r.map((t,k)=>t-a[j][k]*r[j]))}
 let b=a.map(r=>r[p]),pr=X.map(r=>dot(r,b)),e=y.map((v,i)=>v-pr[i]),ss=dot(e,e),iv=a.map(r=>r.slice(p+1))
 return {b,pr,e,ss,lev:r=>dot(r,iv.map(z=>dot(z,r))),R:1-ss/((y.length-1)*sd(y)**2)}
}
const grid=[[-1,-1],[1,-1],[-1,1],[1,1],[0,0],[-1,0],[1,0],[0,-1],[0,1]],quad=(x,z)=>[1,x,z,x*z,x*x,z*z],J='L/(m²·h)',G=[6,1,7,2,4,3,6,1,5,2,7,4],series=(a,b=1)=>a.map((y,i)=>[i+b,y]);
const configs=[null,
[['Feed lots',2,40,12],['Readings per lot',1,24,6],['Within-lot correlation',0,1,.8,.05]],
[['Spike position',1,20,14],['Spike height',0,30,12],['Shift B offset',0,12,4]],
[['Defect rate (%)',1,50,2],['False alarm (%)',1,25,5],['Sensitivity (%)',50,100,95]],
[['Readings / sample',2,100,10],['Common variance share',0,1,0,.05],['Seed',1,100,42]],
[['Sample size',5,100,20],['Defect rate (%)',1,50,5],['Seed',1,100,9]],
[['Reference gain',0,6,3,.1],['Test',['Upper tail','Two sided'],0],['Significance (%)',1,10,5]],
[['Lot SD',0,6.5,4,.5],['Record',['Complete','One missing arm'],0],['Seed',1,100,17]],
[['True gain · L/(m²·h)',3.5,9,5,.25],['Paired SD · L/(m²·h)',1,6,2.5,.25],['Cost / pair (CAD)',100,3000,600,50],['Pairs',3,120,12]],
[['Last standard (mg/L)',6,20,12],['Last signal (mV)',8,48,29,.5],['Unknown (mg/L)',0,20,4,.5]],
[['Temperature linkage (%)',0,100,80],['Temperature effect',-2,2,1,.2],['Seed',1,100,13]],
[['Saturation strength',0,2,.7,.1],['Noise growth',0,4,1,.25],['Drift per run',0,1,0,.05],['Fit',['Straight line','Saturating','Weighted saturation'],1],['View',['Residual vs fit','Residual vs order','Normal Q–Q','Influence'],0]],
[['Pressure (bar)',.4,2.2,1.3,.05],['Band',['Fitted mean','Future observation'],1],['Validation',['Whole lots','Within lots'],0]],
[['Centre difference',0,10,3,.5],['Noise SD',.5,6,2,.5],['Group C runs',0,14,6],['Comparisons',1,15,3]],
[['Order',['Rising ramp','Randomized'],1],['Drift / run',-2,2,-1,.2],['Analysis',['Pooled','Block by lot'],1],['Seed',1,100,5]],
[['Low P · low v',10,45,24],['High P · low v',10,45,26],['Low P · high v',10,45,28],['High P · high v',10,45,38],['Interaction SD',0,4.5,1,.25]],
[['Design',['D = ABC','D = −ABC','Full design'],0],['Pair',['AB vs CD','AC vs BD','AD vs BC'],0]],
[['Settings per lot',4,9,5],['Centre offset',-5,5,0,.5]],
[['Pressure curvature',-5,4,-2,.25],['Velocity curvature',-5,4,-2,.25],['Rotation (°)',0,360,151],['View',['Surface','Contours','Residuals'],0]],
[['Recovery floor (%)',98,99.5,98,.05],['Energy cap (kWh/m³)',.85,1.2,1.2,.01],['Solids deviation (pp)',-.5,.5,0,.1],['Selection',['Highest feasible','0.8 bar · 0.6 m/s','1.6 bar · 0.6 m/s','0.8 bar · 1.2 m/s','1.6 bar · 1.2 m/s','1.2 bar · 0.9 m/s','0.8 bar · 0.9 m/s','1.6 bar · 0.9 m/s','1.2 bar · 0.6 m/s','1.2 bar · 1.2 m/s'],0]],
[['Comparator',['Useful gain','Zero (sensitivity only)'],0],['Audit',['Original record','Missing pair','Failed reset','Zero variation'],0]]
];
const defaults=i=>configs[i].map(x=>x.length===3?x[2]:x[3]);
// The price and the planned count do not enter the power calculation.
const powerGrid=new Map()
function planningPower(effect){
 if(!powerGrid.has(effect))powerGrid.set(effect,seq(118).map(k=>100*power(k+3,effect)))
 return powerGrid.get(effect)
}
function calc(i,v,plan=null){
 let [a,b,c,d,e]=v,seed=v[configs[i].findIndex(r=>r[0]==='Seed')]||17;
 function rnd(){seed=seed*16807%2147483647;return seed/2147483647}
 function normal(){return sqrt(-2*Math.log(rnd()))*Math.cos(2*Math.PI*rnd())}
 const arr=(n,fn)=>seq(n).map(fn),q=(y,t)=>{let z=y.slice().sort((a,b)=>a-b),k=(z.length-1)*t,l=Math.floor(k);return z[l]+(k-l)*((z[l+1]??z[l])-z[l])}
 let lines=[],headers=[],rows=[],xlabel='',ylabel='',metrics={},comment='',extra=null,kind='line';
 const chart=(x,y,...L)=>{xlabel=x;ylabel=y;lines=L.map(([name,points,style])=>({name,points,style:style||'line'}))};
 const table=(h,r)=>{headers=h;rows=r}
 const stats=(m,t)=>{metrics=m;comment=t}
 switch(i){
 case 1:{
 let z=arr(b,k=>[k+1,4/sqrt(a*(k+1)),4*sqrt((1+k*c)/a/(k+1))]);table(['Readings / lot','Naive SE','Cluster SE'],z);chart('Readings per lot','Flux SE · '+J,['Assume independence',z.map(([x,y])=>[x,y])],['Allow clustering',z.map(([x,,y])=>[x,y])]);stats({'Independent lots':a,'Records':a*b,'Effective n':a*b/(1+(b-1)*c),'SE ratio':sqrt(1+(b-1)*c)},'Each reading has SD 4. Within a lot every pair has the same correlation. Effective n describes precision, while the number of independently assigned lots remains '+a+'.');break}
 case 2:{
 let y=arr(20,j=>25+normal()*1.5+(j>=10?c:0)+(j===a-1?b:0)),m=avg(y),s=sd(y);
 table(['Run','Shift','Flux'],y.map((v,j)=>[j+1,j<10?'A':'B',v]));chart('Run order','Flux · '+J,['Readings',series(y)],['Median',[[1,q(y,.5)],[20,q(y,.5)]],'guide']);let h=arr(13,k=>[20+4*k,y.filter(t=>t>=20+4*k&&t<24+4*k).length]);extra={hist:h,box:[Math.min(...y),q(y,.25),q(y,.5),q(y,.75),Math.max(...y)]};stats({Mean:m,Median:q(y,.5),SD:s,IQR:q(y,.75)-q(y,.25),'CV (%)':100*s/m},'Mean A = '+fixedSTA(avg(y.slice(0,10)))+', mean B = '+fixedSTA(avg(y.slice(10)))+'. '+(b?'Check the spike at run '+a+' against the raw log. ':'No spike was added. ')+(c?'Investigate the shift before pooling. ':'No shift offset was added. ')+'The box spans the middle half. Whiskers mark extremes.');break}
 case 3:{
 let tp=a*c,fp=(100-a)*b;table(['Status','Alarm','Clear'],[['Defective',tp,100*a-tp],['Acceptable',fp,100*(100-a)-fp]]);chart('Defect prevalence (%)','Probability after alarm (%)',['Positive predictive value',arr(50,j=>[j+1,100*(j+1)*c/((j+1)*c+(99-j)*b)]),'guide'],['Selected',[[a,100*tp/(tp+fp)]],'dots']);extra={tree:true};stats({'True alarms':tp,'False alarms':fp,'Defect | alarm (%)':100*tp/(tp+fp)},'Out of 10,000 items, '+100*a+' are defective. Of these, '+tp+' trigger the alarm. The other '+100*(100-a)+' acceptable items generate '+fp+' false alarms. Read the denominator as all alarms.');break}
 case 4:{
 let means=arr(600,()=>{let shared=-Math.log(rnd())-1;return 25+4*(sqrt(b)*shared+sqrt(1-b)*avg(arr(a,()=>-Math.log(rnd())-1)))});
 let m=Math.min(...means),w=(Math.max(...means)-m)/22,bins=arr(22,j=>[m+(j+.5)*w,0]);means.forEach(x=>bins[Math.min(21,Math.floor((x-m)/w))][1]++);table(['Sample','Mean flux'],series(means));chart('Sample mean · '+J,'Frequency',['600 samples',bins,'bar']);stats({'Observed SE':sd(means),'Independent SE':4/sqrt(a),'Correlated SE':4*sqrt(b+(1-b)/a)},'Each observation combines a common and an independent centred exponential disturbance. The shared variance cannot be removed by averaging more readings from one sample.');break}
 case 5:{
 let t=tc(a-1,.025),k=1.95996398,p=b/100,sim=arr(500,(_,)=>{let y=arr(a,normal),s=sd(y)/sqrt(a),m=avg(y),f=avg(arr(a,()=>+(rnd()<p))),w=k*sqrt(f*(1-f)/a),z=(f+k*k/2/a)/(1+k*k/a),r=k*sqrt(f*(1-f)/a+k*k/4/a/a)/(1+k*k/a);return [m-t*s,m+t*s,f-w,f+w,f===0?0:z-r,f===1?1:z+r]})
 let cover=(j,x)=>sim.filter(r=>r[j]<=x&&x<=r[j+1]).length/5;const covers=(r,j,x)=>r[j]<=x&&x<=r[j+1],status=(r,j,x)=>covers(r,j,x)?'Covers':'Misses'
 table(['t low','t high','Wald low','Wald high','Wilson low','Wilson high','Trial','t','Wald','Wilson'],sim.map((r,k)=>[...r,k+1,status(r,0,0),status(r,2,p),status(r,4,p)]))
 const intervals=hit=>sim.slice(0,30).flatMap((r,k)=>covers(r,4,p)===hit?[[k+1,r[4],r[5]]]:[])
 chart('Experiment','Defect fraction',['Wilson covers',intervals(true),'interval'],['Wilson misses',intervals(false),'interval'],['Truth',[[1,p],[30,p]],'guide'])
 stats({'t coverage (%)':cover(0,0),'Wald (%)':cover(2,p),'Wilson (%)':cover(4,p)},'500 repetitions use a standard normal mean and a separate binomial count. Each bar shows one of the first 30 Wilson intervals. The table flags misses for all three methods. An all-clear sample collapses the Wald interval even when defects remain possible.');break}
 case 6:case 20:{
 if(i===20&&!plan){stats({'Fresh pairs':12},'Freeze one setting in STA19. The confirmation records stay hidden until you request the reveal.');break}
 let y=i===6?G:plan.gains,ref=i===6?a:a===0?3:0;
 if(i===20&&b){stats({'Valid analysis':'No'},['','One arm is missing. Verify the paired IDs and use the agreed missing-data policy.','A reset failed. Carryover invalidates the comparison.','All differences coincide. The standard error is zero. Check resolution and duplication.'][b]);break}
 if(i===20&&(!Array.isArray(y)||y.length!==12||!y.every(Number.isFinite)||!Array.isArray(plan.base)||plan.base.length!==12||!plan.base.every(Number.isFinite)||!Array.isArray(plan.first)||plan.first.length!==12||![plan.rec,plan.sec,plan.floor,plan.cap,plan.pred].every(Number.isFinite)||sd(y)<1e-12)){
 stats({'Valid analysis':'No'},'Hold. Verify the twelve complete pairs, nonzero variation and recorded limits before analysis.');break}
 let se=sd(y)/sqrt(y.length),m=avg(y),tw=i===6&&b,alpha=i===6?c/100:.05,T=(m-ref)/se,L=m-tc(y.length-1,alpha/(tw?2:1))*se,p=tw?2*ts(abs(T),11):ts(T,11);
 table(['Lot','Gain','Reference'],y.map((v,j)=>[j+1,v,ref]));chart('Paired lot','Flux gain · '+J,['Gain',series(y),'dots'],['Reference',[[1,ref],[12,ref]],'guide'],['Mean',[[1,m],[12,m]],'guide'],['Lower bound',[[1,L],[12,L]],'guide']);if(tw)lines.push({name:'Upper bound',style:'guide',points:[[1,2*m-L],[12,2*m-L]]});stats({'Mean gain':m,'SE':se,'t statistic':T,'Lower bound':L,'p-value':p},tw?'Two-sided interval ['+decisionSTA(L,ref)+', '+decisionSTA(2*m-L,ref)+']. '+(p<alpha?'Evidence of a difference.':'The interval includes the reference.'):'One-sided test against '+fixedSTA(ref)+'. '+(L>ref?'The lower bound clears this comparator.':'The gain is not established at this threshold.'));
 if(i===20){extra={confirmation:true,y,first:plan.first,ref,L,m};let ok=m-tc(11)*se>3&&plan.rec>=plan.floor-1e-10&&plan.sec<=plan.cap+1e-10;comment+=' Locked decision — '+(ok?'Advance':'Hold')+'. Forecast gain '+fixedSTA(plan.pred)+'. Lowest recovery '+fixedSTA(plan.rec)+'% (minimum '+fixedSTA(plan.floor)+'%), highest energy '+fixedSTA(plan.sec)+' kWh/m³ (maximum '+fixedSTA(plan.cap)+'). Switching the comparator cannot change the locked rule.';table(['Lot','Baseline','Candidate','Gain','Recovery %','kWh/m³','First arm'],y.map((v,k)=>[k+1,plan.base[k],plan.base[k]+v,v,plan.rec+.09*(k%6),plan.sec-.018*(k%5),plan.first[k]]))}
 break}
 case 7:{
 let lot=arr(12,()=>a*normal()),x=lot.map(v=>30+v+normal()),y=lot.map(v=>33+v+normal()),g=y.map((t,k)=>t-x[k]),u=arr(12,()=>30+a*normal()+normal()),w=arr(12,()=>33+a*normal()+normal()),v1=sd(u)**2/12,v2=sd(w)**2/12,df=(v1+v2)**2/(v1*v1+v2*v2)*11,hw=tc(df,.025)*sqrt(v1+v2),hp=tc(11,.025)*sd(g)/sqrt(12);
 table(['Pair','A','B','Independent A','Independent B'],x.map((t,j)=>[j+1,t,b&&j===11?'Missing':y[j],u[j],w[j]]));chart('Lot','Flux · '+J,['Arm A',series(x)],['Arm B',series(y.slice(0,12-b))]);stats({'Paired 95% half-width':b?'Withheld':hp,'Welch half-width':hw,'Welch df':df},(b?'Pair 12 is incomplete. Stop and reconcile the missing reading.':('Paired change '+fixedSTA(avg(g))+' ± '+fixedSTA(hp)+'.'))+' Separate independent groups yield '+fixedSTA(avg(w)-avg(u))+' ± '+fixedSTA(hw)+'. Never pair by row number alone.');break}
 case 8:{
 let powers=planningPower((a-3)/b),vals=arr(118,j=>[j+3,powers[j],(j+3)*c]),first=vals.find(r=>r[1]>=80)
 if(!first){
  let lo=120,hi=240
  while(power(hi,(a-3)/b)<.8){lo=hi;hi*=2}
  while(hi-lo>1){let m=Math.floor((hi+lo)/2);if(power(m,(a-3)/b)<.8)lo=m;else hi=m}
  first=[hi,100*power(hi,(a-3)/b),hi*c]
 }
 extra={planning:true,gain:a,spread:b,price:c,n:d,first,current:vals[d-3],previous:first[0]>3?(first[0]>120?100*power(first[0]-1,(a-3)/b):powers[first[0]-4]):null}
 table(['Pairs','Power (%)','Cost (CAD)'],vals);chart('Independent pairs','Power (%)',['Noncentral t',vals.map(r=>r.slice(0,2)),'guide'],['Target',[[3,80],[120,80]],'guide'],['Planned',[[d,vals[d-3][1]]],'dots']);stats({'Power (%)':vals[d-3][1],'Budget CAD':d*c,'Min pairs (n ≥ 3)':first[0],'Min cost CAD':first[2]},'The search starts at 3 pairs. Upper-tail test against 3 with α = 0.05. Numerical integration over the chi distribution averages the conditional normal tail. Normal approximation gives '+Math.ceil((2.486475*b/(a-3))**2)+ (Math.ceil((2.486475*b/(a-3))**2)===1?' pair. ':' pairs. ')+(first[0]>120?'The minimum exceeds the plotted range of 3–120.':'Round up, then check t power.'));break}

 case 9:{
 let x=[0,1,2,3,4,5,a],y=[1.2,3.1,5.8,8.2,10.5,12.2,b],f=fit(x.map(t=>[1,t]),y);
 chart('Concentration (mg/L)','Signal (mV)',['Calibration',x.map((t,k)=>[t,y[k]]),'dots'],['Fit',[[0,f.b[0]],[Math.max(c,a),dot(f.b,[1,Math.max(c,a)])]],'guide'],['Forecast',[[c,dot(f.b,[1,c])]],'dots']);table(['mg/L','mV','Fit','Residual','Leverage'],x.map((t,k)=>[t,y[k],f.pr[k],f.e[k],f.lev([1,t])]));stats({'Slope':f.b[1],Intercept:f.b[0],'R²':f.R,'Signal mV':dot(f.b,[1,c])},(c>a?'Extrapolation. Verify another standard. ':'Within measured range. ')+'Last leverage '+fixedSTA(f.lev([1,a]),3)+'. A remote standard can dominate a fit even with a modest residual.');break}
 case 10:{
 let x=arr(30,()=>normal()*.24),t=x.map(u=>a/100*u*8+sqrt(1-(a/100)**2)*normal()*1.9),s=x.map(()=>normal()*.22),y=x.map((u,j)=>30+4*u+b*t[j]-5*s[j]+normal()*.6),f=fit(x.map(u=>[1,u]),y);
 chart('TMP (bar)','Flux · '+J,['Measured',x.map((u,k)=>[u+1.2,y[k]]),'dots'],['Pooled',[Math.min(...x),Math.max(...x)].map(u=>[u+1.2,dot(f.b,[1,u])]),'guide']);table(['bar','°C','Solids %','Flux'],x.map((u,k)=>[u+1.2,t[k]+22,s[k]+2,y[k]]));
 if(a===100){stats({'Pooled slope':f.b[1],'VIF':'Unbounded'},'Exact collinearity. Temperature is a linear function of pressure. The partial slopes are not separately identifiable.');break}
 let g=fit(x.map((u,k)=>[1,u,t[k],s[k]]),y),vf=fit(x.map((_,k)=>[1,t[k],s[k]]),x);
 lines.push({name:'At 22 °C, 2%',style:'guide',points:[Math.min(...x),Math.max(...x)].map(u=>[u+1.2,dot(g.b,[1,u,0,0])])});stats({'Pooled slope':f.b[1],'Adjusted slope':g.b[1],'Flux / °C':g.b[2],'Flux / solids pp':g.b[3],'VIF':1/(1-vf.R)},'The conditional pressure effect is evaluated at fixed temperature and solids. Higher linkage makes the separate effects unstable. These simulated associations require a designed test.');break}
 case 11:{
 let x=arr(22,j=>.1+j*.1),y=x.map((u,k)=>12+25*u/(1+a*u)+normal()*(.6+b*u/2)+c*k),best;
 for(let j=0;j<=(d?200:0);j++){let h=j/100,w=x.map(u=>d===2?1/(.6+b*u/2):1),f=fit(x.map((u,k)=>[w[k],w[k]*u/(1+h*u)]),y.map((u,k)=>u*w[k]));if(!best||f.ss<best.ss)best={...f,h,w}}
 let f=best,pr=x.map(u=>f.b[0]+f.b[1]*u/(1+f.h*u)),res=y.map((v,k)=>v-pr[k]),z=f.e.map(v=>v/sqrt(f.ss/(d?19:20))),normalQ=p=>{let l=-6,h=6;for(let i=0;i<30;i++){let m=(l+h)/2;if(phi(m)<p)l=m;else h=m}return l},lev=x.map((u,k)=>f.lev([f.w[k],f.w[k]*u/(1+f.h*u)])),inf=z.map((v,k)=>v*v*lev[k]/(2*(1-lev[k])**2));
 let pts=[pr.map((v,k)=>[v,z[k]]),series(z),z.slice().sort((a,b)=>a-b).map((v,k)=>[normalQ((k+.5)/22),v]),series(inf)][e];
 chart(['Fitted flux · '+J,'Run','Normal quantile','Run'][e],e===3?'Influence proxy':'Scaled residual',['Observations',pts,'dots'],['Guide',[Math.min(...pts.map(r=>r[0])),Math.max(...pts.map(r=>r[0]))].map(t=>[t,e===2?t:0]),'guide']);table(['Run','P (bar)','Flux','Fitted','Residual','Scaled','Influence'],x.map((u,k)=>[k+1,u,y[k],pr[k],res[k],z[k],inf[k]]));stats({'Fitted curvature':f.h,'RMSE':sqrt(dot(res,res)/22),'Max influence':Math.max(...inf)},'Fit J = A + BP/(1 + hP) on a grid of h from 0 to 2. Weighting divides by the simulated noise SD. Influence holds h fixed. A rising pressure ramp confounds drift with curvature.');break}
 case 12:{
 let x=arr(16,j=>.8+(j%8)*.1),y=x.map((u,j)=>20+9*u+normal()+Math.floor(j/8)*1.1),f=fit(x.map(u=>[1,u]),y),s=sqrt(f.ss/14),mid=u=>dot(f.b,[1,u]),w=u=>tc(14,.025)*s*sqrt(b+f.lev([1,u])),xx=arr(41,j=>.4+1.8*j/40);
 chart('Pressure (bar)','Flux · '+J,['Training',x.map((t,k)=>[t,y[k]]),'dots'],[(b?'Prediction':'Mean')+' lower',xx.map(u=>[u,mid(u)-w(u)]),'guide'],[(b?'Prediction':'Mean')+' upper',xx.map(u=>[u,mid(u)+w(u)]),'guide'],['Point estimate',[[a,mid(a)]],'dots']);
 let test=arr(8,k=>[x[k],20+9*x[k]+(c?0:4)+normal()]);lines.push({name:c?'Within-lot test':'New lot test',style:'dots',points:test})
 extra={validation:true,within:!!c,alt:test.map(([u,t])=>[u,t+(c?4:-4)])}
 table(['Set','Lot','Pressure (bar)','Measured','Predicted','Error'],[...x.map((u,k)=>['Training',1+Math.floor(k/8),u,y[k],mid(u),y[k]-mid(u)]),...test.map(([u,t])=>['Validation',c?1:3,u,t,mid(u),t-mid(u)])]);stats({'Prediction':mid(a),'95% half-width':w(a),'95% lower':mid(a)-w(a),'95% upper':mid(a)+w(a),'Test RMSE':sqrt(avg(test.map(([u,t])=>(t-mid(u))**2)))},(a>1.5||a<.8?'Outside 0.8–1.5 bar. ':'Inside calibration. ')+'Textbook bands assume independent residuals. Validation simulates '+(c?'repeat observations on the same lot.':'a future lot with a +4 shift.')+' Neither band corrects a lot shift.');break}
 case 13:{
 if(!c){stats({'Group C':'Missing'},'Cannot estimate a three-group ANOVA with an empty treatment group. Collect the missing observations or reframe the question.');break}
 let groups=[6,6,c].map((n,j)=>arr(n,()=>25+a*j+b*normal())),m=avg(groups.flat()),bn=sum(groups.map(r=>r.length*(avg(r)-m)**2)),wn=sum(groups.map(r=>sum(r.map(t=>(t-avg(r))**2)))),df=c+9,F=(bn/2)/(wn/df);
 extra={family:d};chart('Membrane type (1, 2, 3)','Flux · '+J,['Replicates',groups.flatMap((r,i)=>r.map((v,k)=>[i+1+(k-(r.length-1)/2)*.025,v])),'dots'],['Means',groups.map((r,i)=>[i+1,avg(r)]),'dots']);table(['Source','SS','df','MS','Type','Run','Flux'],[['Between',bn,2,bn/2,'','',''],['Within',wn,df,wn/df,'','',''],['Total',bn+wn,df+2,'—','','',''],...groups.flatMap((r,i)=>r.map((v,k)=>['Observation','','','','ABC'[i],k+1,v]))]);stats({'F ratio':F,'p-value':beta(df/(df+2*F),df/2,1),'Bonferroni α':.05/d},'The omnibus test concerns equality of all three means. Under independent null tests the chance of at least one false alarm is '+fixedSTA(100*(1-.95**d),2)+'%. Pairwise tests sharing groups are dependent.');break}
 case 14:{
 let r=[];for(let j=0;j<3;j++){let x=[0,0,1,1,2,2];for(let k=5;k;k--){let t=Math.floor(rnd()*(k+1));if(a)[x[k],x[t]]=[x[t],x[k]]}x.forEach((t,k)=>r.push([j+1,k+1,.8+.4*t,25+4*j+2*t+b*k+normal()*.4]))}
 let f=fit(r.map(([j,k,p])=>c?[1,p,+(j===2),+(j===3)]:[1,p]),r.map(t=>t[3]));let residuals=[0,1].map(block=>{let g=fit(r.map(([j,k,p])=>block?[1,p,+(j===2),+(j===3)]:[1,p]),r.map(t=>t[3]));return g.ss/(18-g.b.length)})
 extra={residuals,block:c}
 chart('Run within lot','Flux · '+J,...[1,2,3].map(j=>['Lot '+j,r.filter(t=>t[0]===j).map(t=>[t[1],t[3]])]));table(['Lot','Order','bar','Flux'],r);stats({'Fitted effect / bar':f.b[1],'True effect':5,'Residual MS':f.ss/(18-f.b.length)},'Blocking absorbs the lot offset. It cannot remove time drift within a lot. Change the order and compare the fitted slope to the generating value of 5.');break}
 case 15:{
 let u=b-a,w=d-c,eff=(w-u)/2,half=tc(2,.025)*e/sqrt(3);
 chart('Pressure (bar)','Mean flux · '+J,['0.6 m/s',[[.8,a],[1.6,b]]],['1.2 m/s',[[.8,c],[1.6,d]]]);table(['Lot','Low, low','High, low','Low, high','High, high','Effect'],[-1,0,1].map((t,k)=>[k+1,a+t*e,b,c+t*e,d+2*t*e,eff+t*e]));stats({'Mean P effect':(u+w)/2,'Interaction':eff,'Coefficient':eff/2,'95% half-width':e?half:'Degenerate'},'Pressure gains are '+u+' and '+w+'. Their difference is '+(w-u)+'. The factorial effect halves this contrast. '+(e?'Interval ['+fixedSTA(eff-half)+', '+fixedSTA(eff+half)+'] using three independent lot contrasts.':'Zero spread gives no usable error estimate.'));extra={cube:true,effect:eff,half,spread:e};break}
 case 16:{
 let r=arr(a===2?16:8,k=>{let p=2*(k%2)-1,q=2*((k>>1)%2)-1,s=2*((k>>2)%2)-1,t=(k>=8||a===1?-1:1)*p*q*s;return [k+1,p,q,s,t,[p*q,p*s,p*t][b],[s*t,q*t,q*s][b]]}),[l,h]=configs[16][1][1][b].split(' vs ');
 chart(a===2?'Run by fraction':'Run in standard order','Column sign',[l,r.map(t=>[t[0],t[5]])],[h,r.map(t=>[t[0],t[6]]),'dots']);table(['Run','A','B','C','D',l,h],r);stats({'Settings':r.length,'Column product sum':sum(r.map(t=>t[5]*t[6])),'Rank of pair':rank(r.map(t=>t.slice(5)))},['The two columns coincide. Add the complementary half before assigning a cause.','The signs reverse. Combining both fractions separates the columns.','The two columns are orthogonal. Additional replication is needed to estimate error in a saturated full model.'][a]);break}
 case 17:{
 let points=grid.slice(0,a),r=points.map(([x,z])=>quad(x,z)),k=rank(r);
 extra={centre:true,hasCentre:a>4,response:33+b};chart('Coded pressure x','Coded velocity z',['Settings',points,'dots']);table(['1','x','z','xz','x²','z²'],r);stats({'Runs over 3 lots':a*3,'Model rank':k,'Centre − corners':a>4?4+b:'No centre'},(k<6?'The six coefficients cannot all be estimated.':'The six coefficients are estimable. Check leverage and lack of fit.')+(a>4?' Centre response = '+(33+b)+'.':' No centre observation yet.')+' The corner mean is 29. Counting repeated lots does not change the rank of these columns.');break}
 case 18:case 19:{
 const xmat=rawGrid.map(r=>[...quad(r[4],r[5]),+(r[0]==='E2'),+(r[0]==='E3')]),y=rawGrid.map(r=>r[11]+(i===18?(a+2)*r[4]**2+(b+2)*r[5]**2:0)),f=fit(xmat,y),basis=(x,z)=>[...quad(x,z),1/3,1/3],pred=(x,z)=>dot(basis(x,z),f.b)-(i===19?4*c:0),recovery=(x,z)=>99.1-.45*x+.12*z-(i===19?.4*c:0),energy=(x,z)=>.91+.07*x+.13*z+(i===19?.14*c:0),peak=grid.map(([x,z],k)=>[k+1,fmt(1.2+.4*x,1),fmt(.9+.3*z,1),pred(x,z),recovery(x,z),energy(x,z)]),s=sqrt(f.ss/19);
 extra={surface:true,angle:i===18?c:42,view:i===18?d:1,fn:pred,grid:peak,allowed:(x,z)=>i===18||recovery(x,z)>=a-1e-10&&energy(x,z)<=b+1e-10};
 if(i===18){
 let [_,u,w,t,g,h]=f.b,det=4*g*h-t*t,X=(t*w-2*h*u)/det,Z=(t*u-2*g*w)/det,full=fit(xmat.map(r=>[...grid.map(([x,z])=>+(x===r[1]&&z===r[2])),...r.slice(6)]),y),F=((f.ss-full.ss)/3)/(full.ss/16);
 if(abs(det)>=1e-9&&abs(X)<=1&&abs(Z)<=1)extra.stationary=[X,Z]
 chart('Campaign order','Residual · '+J,['Observed − fit',series(f.e),'dots'],['Zero',[[1,0],[27,0]],'guide']);table(['Lot','x','z','Flux','Fitted','Residual','Mean SE'],rawGrid.map((r,k)=>[r[0],r[4],r[5],y[k],f.pr[k],f.e[k],s*sqrt(f.lev(basis(r[4],r[5])))]));
 stats({'Model rank':rank(xmat),'Residual SD':s,'Lack of fit F':F,'Corner mean SE':s*sqrt(f.lev(basis(1,1)))},'Quadratic versus setting means with lot offsets, F(3, 16). The denominator includes possible lot interactions. '+(abs(det)<1e-9?'No unique stationary point.':(det<0?'Saddle':g<0?'Maximum':'Minimum')+' at coded ('+fmt(X)+', '+fmt(Z)+'). '+(abs(X)>1||abs(Z)>1?'Outside the experiment. Compare the edges.':'Inside the experimental square.')));if(d===2)extra=null
 }else{
 let ok=peak.filter((r,k)=>extra.allowed(...grid[k])),pick=d?peak[d-1]:ok.sort((x,y)=>y[3]-x[3])[0];
 table(['ID','bar','m/s','Flux','Recovery %','kWh/m³','Feasible'],peak.map(r=>[...r,ok.includes(r)?'Yes':'No']));
 // Clip the map to the same two linear limits used for the nine settings.
 let region=[[-1,-1],[1,-1],[1,1],[-1,1]]
 for(let margin of [(x,z)=>recovery(x,z)-a,(x,z)=>b-energy(x,z)]){
  region=region.flatMap((p,k)=>{
   let q=region[(k+1)%region.length],u=margin(...p),v=margin(...q)
   let out=u>=0?[p]:[]
   if((u>=0)!==(v>=0))out.push(p.map((t,j)=>t+(q[j]-t)*u/(u-v)))
   return out
  })
 }
 extra.region=region
 extra.pick=pick;extra.valid=!!pick&&ok.includes(pick)&&pick[0]!==5;
 stats({'Feasible':ok.length,'Setting':pick?.[0]||'None','Expected gain':pick?pick[3]-peak[4][3]:'—'},extra.valid?'Selected '+fmt(pick[1])+' bar at '+fmt(pick[2])+' m/s. Baseline is setting 5. Apply the constraints before ranking. The model uses a solids sensitivity scenario.':!ok.length?'No setting meets both limits. Reconsider the operating range before planning a trial.':pick[0]===5?'Setting 5 is the baseline. Select a feasible alternative to run a comparison.':'The selected setting violates at least one limit. Choose a feasible setting distinct from the baseline.');}
 break}
 }
 return {lines,headers,rows,xlabel,ylabel,metrics,comment,extra}
}


// Presentation only. Do not pass a display value back to a calculation.
const staFormatters=[]
function fixedSTA(v,d=2){
 if(typeof v!=='number')return v
 if(abs(v)<1e-12)return (0).toFixed(d)
 if(abs(v)<.5*10**(-d))return v.toExponential(2)
 return (staFormatters[d]??=new Intl.NumberFormat('en-CA',{useGrouping:false,minimumFractionDigits:d,maximumFractionDigits:d})).format(v)
}
function decisionSTA(x,limit,d=2){
 while(d<6&&abs(x-limit)>1e-12&&Math.abs(Number(x.toFixed(d))-limit)<1e-12)d++
 return fixedSTA(x,d)
}
function probSTA(p,alpha=.05){
 return p<.001?'<0.001':p>.999&&p<1?'>0.999':decisionSTA(p,alpha,3)
}
function metricSTA(i,k,v,controls){
 if(typeof v!=='number')return v
 if(k==='p-value')return probSTA(v,i===6?controls[2]/100:.05)
 if(k==='Lower bound')return decisionSTA(v,i===6?controls[0]:controls[0]===0?3:0)
 if(/^(Independent lots|Records|True alarms|False alarms|Fresh pairs|Group C|Settings|Column product sum|Rank of pair|Runs over 3 lots|Model rank|Feasible|Setting)$/.test(k))return v.toLocaleString('en-CA')
 if(k.includes('(%)'))return fixedSTA(v,1)
 if(k==='Bonferroni α')return fixedSTA(v,4)
 return fixedSTA(v,/(\bSE\b|slope|Residual SD|Residual MS|RMSE|t statistic|Correlation|R²|Max influence|Fitted curvature|Flux \/|Fitted effect \/ bar|True effect)/i.test(k)?3:2)
}
function readingSTA(i,j,t){
 if(typeof t!=='number')return t
 if(i===8&&j===1)return powerLabel(t).replace(/%$/,'')
 if(i===8&&j===2)return cad(t)
 const columns=['','033','002','000','02','2244440000','022','02222','010','22223','2222','0222233','002222','0203002','0022','022222','0000000','000000','0222223','0222230','0222230']
 return fixedSTA(t,Number(columns[i][j]||0))
}
function tickSTA(ticks){
 let d=0
 while(d<4 && ticks.some(x=>abs(x-Number(x.toFixed(d)))>1e-8))d++
 if(d===4 && new Set(ticks.map(x=>x.toFixed(2))).size===ticks.length)d=2
 return x=>Number(x.toFixed(d))===0?(0).toFixed(d):x.toFixed(d)
}

const palette=['#1851bc','#ae481b','#007467','#6c4398','#304c5a']
function svg(body,label,w=640,h=365){return '<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="'+label+'" viewBox="0 0 '+w+' '+h+'" font-family="Barlow, Arial, sans-serif" font-size="16" fill="#172c39">'+body+'</svg>'}
const path=(d,stroke='#567786',width=1,fill='none',attr='')=>'<path d="'+d+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+width+'" '+attr+'/>',label=(x,y,t,attr='middle',more='')=>'<text x="'+x+'" y="'+y+'" text-anchor="'+attr+'" '+more+'>'+t+'</text>',circle=(x,y,r,col,stroke='#fff')=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+col+'" stroke="'+stroke+'" stroke-width="1.4"/>',rect=(x,y,w,h,fill,attr='')=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+fill+'" '+attr+'/>';
function surf(o,hero=false,standalone=false){
 const ang=o.angle*Math.PI/180,cs=Math.cos(ang),sn=Math.sin(ang),flat=o.view===1;
 let color=t=>'#'+[205-180*t,222-97*t,255-154*t].map(v=>Math.max(0,Math.min(255,Math.round(v))).toString(16).padStart(2,'0')).join(''),p=(x,z,j)=>flat?[302+x*184,188-z*153]:[310+146*(cs*x-sn*z),253+54*(sn*x+cs*z)-(j-base)*130/(hi-base)],s='',base=19;
 // Quadratic extrema occur on an edge or at an interior stationary point.
 let values=[]
 for(let sign of [-1,1])for(let edge of [t=>o.fn(sign,t),t=>o.fn(t,sign)]){
  const l=edge(-1),r=edge(1),t=(l-r)/(2*(l+r-2*edge(0)))
  values.push(l,r)
  if(abs(t)<1)values.push(edge(t))
 }
 if(o.stationary)values.push(o.fn(...o.stationary))
 let lo=Math.min(...values),hi=Math.max(...values)
 base=Math.min(19,lo-1);let tiles=[],N=flat?40:18;
 for(let i=0;i<N;i++)for(let h=0;h<N;h++){
  let x=2*i/N-1,z=2*h/N-1,l=2/N,v=o.fn(x+l/2,z+l/2),pts=[[x,z],[x+l,z],[x+l,z+l],[x,z+l]].map(([u,w])=>p(u,w,o.fn(u,w)));
  let col=color(flat?Math.min(9,Math.floor(10*(v-lo)/(hi-lo)))/10:(v-lo)/(hi-lo));
  tiles.push([sn*x+cs*z,path('M'+pts.join('L')+'Z',flat?col:'#f2fbff',flat?.8:.85,col)])
 }
 if(!flat){for(let t of [-1,-.5,0,.5,1])s+=path('M'+p(t,-1,base)+'L'+p(t,1,base)+'M'+p(-1,t,base)+'L'+p(1,t,base),'#d6e1ea',1.4)}
 s+=tiles.sort((x,y)=>x[0]-y[0]).map(r=>r[1]).join('')
 if(flat&&o.region){
  const hole=o.region.length?'M'+o.region.map(([x,z])=>p(x,z)).join('L')+'Z':''
  s+=path('M118 35H486V341H118Z'+hole,'none',0,'#efdcd3','fill-rule="evenodd"')
 }
 if(flat){
  for(let k=0;k<10;k++)s+=rect(527,297-24*k,16,24.3,color(k/10))
  s+=label(551,86,fixedSTA(hi,1),'start')+label(551,326,fixedSTA(lo,1),'start')+label(535,51,'Flux')
 }
 for(let [k,r] of o.grid.entries()){
  let [x,z]=grid[k],j=o.fn(x,z),[u,v]=p(x,z,j),selected=o.pick&&r[0]===o.pick[0]
  if(flat){
   if(o.stationary){
    const [a,b]=p(...o.stationary)
    if(Math.hypot(a-u,b-v)<24){
     const [dx,dy]=[[40,0],[-40,0],[0,40],[0,-40]]
      .filter(([i,j])=>u+i>=118&&u+i<=486&&v+j>=35&&v+j<=341)
      .sort(([i,j],[k,l])=>(i-k)*(a-u)+(j-l)*(b-v))[0]
     s+=path('M'+u+' '+v+'l'+dx+' '+dy,'#153858',1.4)+circle(u,v,3,'#153858')
     u+=dx;v+=dy
    }
   }
   if(selected)s+=circle(u,v,18,'white','#af431d')
   s+=circle(u,v,13,o.allowed(x,z)?'#11324a':'#866b65')+label(u,v+5,r[0],'middle','fill="#fff" font-weight="bold"')
  }else s+=circle(u,v,5,'#153858')
 }
 let height=415
 if(flat){
  if(o.stationary){let [u,v]=p(...o.stationary);s+=path('M'+u+' '+(v-8)+'l8 8 -8 8 -8 -8Z','#172c39',2,'#f7cf57')}
  for(let [k,t] of [-1,0,1].entries())s+=label(302+t*184,375,[.8,1.2,1.6][k])+label(92,194-t*153,[.6,.9,1.2][k],'end')
  s+=label(302,402,'Transmembrane pressure (bar)')+label(40,187,'Crossflow (m/s)','middle','transform="rotate(-90 40 187)"')
  if(standalone){
   s+=label(320,435,'Numbered settings · Flux in L/(m²·h) increases from blue to green.')
   height=452
   if(o.stationary){s+=label(320,460,'Gold diamond · stationary point');height=476}
   if(Object.hasOwn(o,'pick')){s+=label(320,460,'Rust shading · infeasible'+(o.pick?'   |   Ring · selected ID '+o.pick[0]: '   |   No feasible ID'));height=476}
  }
 }else{
  s+=label(20,25,'Flux · L/(m²·h)','start','font-weight="600"')+label(620,25,fixedSTA(lo,1)+' to '+fixedSTA(hi,1),'end')
  // Direction keys use the same projected vectors as the rotating base.
  for(let [x,dx,dy,txt,col] of [[65,146*cs,54*sn,'TMP  0.8 to 1.6 bar',palette[0]],[345,-146*sn,54*cs,'Velocity  0.6 to 1.2 m/s',palette[2]]]){
   let rot=Math.atan2(dy,dx)*180/Math.PI
   s+='<g transform="translate('+x+' 375) rotate('+rot+')">'+path('M-21 0H20M10 -8L21 0L10 8',col,3)+'</g>'+label(x+38,381,txt,'start','font-weight="600"')
  }
  if(standalone){s+=label(320,421,'Arrows show increasing settings. Dots mark the nine design points.');height=438}
 }
 return svg(s,'Flux over the experimental pressure and velocity range',640,height)
}
function plot(o,standalone=false){

 let {lines,xlabel,ylabel,extra}=o
 if(extra?.planning)return designPlot(o,standalone)
 if(extra?.confirmation)return confirmationPlot(extra)
 if(extra?.surface)return surf(extra,false,standalone)
 if(!lines.length)return ''
 let pts=lines.flatMap(r=>r.points).concat(extra?.alt||[]),xs=pts.map(r=>r[0]),ys=pts.map(r=>r[1])
 for(let r of lines)if(r.style==='interval')ys.push(...r.points.map(t=>t[2]))
 if(lines.some(r=>r.style==='bar'))ys.push(0)
 let x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys);if(x0===x1){x0-=1;x1+=1}if(y1-y0<1e-12){if(xlabel==='Readings per lot'){y0=0;y1*=1.1}else{y0--;y1++}}
 const discrete=/^(Run|Lot|Paired lot|Experiment|Campaign order|Readings per lot|Independent pairs)/.test(xlabel)
 if(xlabel.startsWith('Membrane type')){x0=.7;x1=3.3}
 if(lines[0].style==='bar'){let step=(x1-x0)/(pts.length-1);x0-=step/2;x1+=step/2}
 let X=x=>74+530*(x-x0)/(x1-x0),Y=y=>289-224*(y-y0)/(y1-y0)
 const signed=ylabel==='Column sign',coded=xlabel==='Coded pressure x'
 let s=label(12,25,ylabel,'start','font-weight="600"')+label(340,344,xlabel);
 let levels=signed?[-1,1]:coded?[-1,0,1]:seq(6).map(j=>y0+j*(y1-y0)/5)
 if(lines[0].style==='bar')levels=[...new Set(levels.map(Math.round))]
 const levelText=tickSTA(levels)
 for(let val of levels){s+=path('M69 '+Y(val)+'H612','#d3dfe6')+label(60,Y(val)+5,levelText(val),'end')}
 let ticks=xlabel.startsWith('Membrane type')?[1,2,3]:discrete?[...new Set(seq(6).map(j=>Math.round(x0+j*(x1-x0)/5)))]:seq(6).map(j=>x0+j*(x1-x0)/5)
 if(discrete&&x1-x0<=15)ticks=[...new Set(xs)].sort((a,b)=>a-b)
 if(coded)ticks=[-1,0,1]
 if(extra?.cube)ticks=[.8,1.6]
 const tickText=tickSTA(ticks)
 for(let v of ticks)s+=label(X(v),318,tickText(v))
 // Draw reference curves first. Only measured settings and explicit highlights get markers.
 for(let [i,r] of lines.entries()){
  let col=palette[i],l=r.points
  if(r.style==='bar'){let w=530/l.length;for(let [u,v] of l)s+=rect(X(u)-w/2,Y(v),w-.8,Y(0)-Y(v),col)}
  if(r.style==='guide'||r.style==='line'){
   let dash=i%2?'stroke-dasharray="9 4"':''
   if(r.name==='Lower bound')dash='stroke-dasharray="3 4"'
   s+=path('M'+l.map(([u,v])=>X(u)+','+Y(v)).join('L'),col,r.name==='Reference'?4:2.8,'none',dash)
  }
 }
 for(let [i,r] of lines.entries()){
  let col=palette[i],l=r.points
  if(r.style==='interval'){for(let [x,lo,hi] of l){s+=path('M'+X(x)+' '+Y(lo)+'V'+Y(hi),col,i?4:2.5);for(let y of [lo,hi])s+=i?rect(X(x)-4,Y(y)-4,8,8,col):circle(X(x),Y(y),3.5,col)}}
  if(r.style==='dots'||r.style==='line')for(let [u,v] of l){
   if(extra?.validation&&i===4){s+=path('M'+X(u)+' '+Y(v)+'m0 -7l7 7 -7 7 -7 -7Z','#fff',1.5,palette[2]);continue}
   const paired=signed||xlabel==='Readings per lot'||extra?.cube||r.name==='Calibration'
   s+=i%2?rect(X(u)-4,Y(v)-4,8,8,col,'stroke="white"'):circle(X(u),Y(v),paired?7.5:5,col)
  }
 }
 let h=370;
 if(extra?.tree){
  const [[,tp,fn],[,fp,tn]]=o.rows
  s+=label(18,385,'Expected frequencies per 10,000 inspections','start','font-weight="600"')
  s+=label(25,480,'10,000 items','start')+path('M132 475H159V437H190M159 475V513H190')
  for(let [j,name,alarm,clear] of [[0,'Defective',tp,fn],[1,'Acceptable',fp,tn]]){
   let y=437+76*j
   s+=label(202,y+5,name+' · '+(alarm+clear),'start')+path('M360 '+y+'h22v-16h26M382 '+y+'v16h26')
   s+=label(422,y-11,'Alarm · '+alarm,'start','fill="'+palette[1]+'" font-weight="bold"')+label(422,y+21,'Clear · '+clear,'start')
  }
  h=550
 }
 if(extra?.hist){
 let max=Math.max(...extra.hist.map(r=>r[1])),B=extra.box,U=t=>80+518*(t-20)/52;
 s+=label(18,383,'Frequency · bins of 4','start','font-weight="600"')
 let width=U(24)-U(20)
 for(let [t,v] of extra.hist){s+=rect(U(t),487-70*v/max,width-.8,70*v/max,palette[0])+label(U(t)+width/2,480-70*v/max,v)+label(U(t),505,t)}
 s+=label(U(72),505,72)
 let [l,q,m,r,t]=B.map(U);s+=path('M'+l+' 542H'+t)+rect(q,529,r-q,26,'#91cfce')+path('M'+m+' 529V555M'+l+' 534V550M'+t+' 534V550','#143549',3)+label(330,585,'Flux · '+J);h=600
 }
 if(extra?.cube){s+=label(12,384,'Factorial contrasts · coded corners','start','font-weight="600"')
 let vals=[o.rows.map(r=>r[1]),o.rows.map(r=>r[2]),o.rows.map(r=>r[3]),o.rows.map(r=>r[4])].map(avg)
 for(let k=0;k<2;k++){let l=110+95*k,t=530-90*k;s+=path('M'+l+' '+t+'h300','#2a475b',2);for(let j=0;j<2;j++){let x=l+j*300;if(k===0)s+=path('M'+x+' '+t+'l95 -90','#2a475b',2);s+=circle(x,t,20,palette[k])+label(x,t+5,vals[k*2+j],'middle','fill="white"')+label(x,t+40,(j?'P+':'P−')+' / '+(k?'v+':'v−'))}}h=594}
 if(extra?.family||extra?.residuals||extra?.cube||extra?.centre||extra?.validation){
  let panel=teachingPanel(o,h)
  s+=panel.body;h+=panel.height
 }
 if(standalone){
  for(let [k,r] of lines.entries()){
   let x=45+310*(k%2),y=h+15+29*Math.floor(k/2),col=palette[k]
   if(extra?.validation&&k===4){s+=path('M'+x+' '+y+'m0 -7l7 7 -7 7 -7 -7Z','#fff',1.5,palette[2])+label(x+28,y+5,r.name,'start');continue}
   if(r.style!=='dots'&&r.style!=='bar')s+=path('M'+(x-19)+' '+y+'h38',col,2.5,'none',r.name==='Lower bound'?'stroke-dasharray="3 4"':k%2&&r.style!=='interval'?'stroke-dasharray="9 4"':'')
   if(r.style!=='guide')s+=r.style==='bar'||k%2?rect(x-5,y-5,10,10,col):circle(x,y,5,col)
   s+=label(x+28,y+5,r.name,'start')
  }
  h+=29*Math.ceil(lines.length/2)+10
 }
 return svg(s,ylabel+' against '+xlabel+(extra?.teachingLabel?'. '+extra.teachingLabel:''),640,h)
}

function confirmationPlot(o){
 const {y,first,ref,L,m}=o
 const ids=seq(y.length),a=ids.filter(i=>first[i]==='Baseline'),b=ids.filter(i=>first[i]!=='Baseline')
 const rows=[...a,...b],w=44,mid=66+w*a.length
 const bot=Math.floor(Math.min(...y,ref,L,0))-1,top=Math.ceil(Math.max(...y,ref,m,0))+1
 const Y=v=>309-219*(v-bot)/(top-bot),X=k=>88+w*k
 let s=rect(0,0,640,386,"white")+label(65,25,'Candidate − baseline  ·  L/(m²·h)','start','font-size="19" font-weight="600"')
 for(let [name,group,l,r,c,bg] of [['Baseline first',a,66,mid,palette[0],'#f1f6ff'],['Candidate first',b,mid,594,palette[2],'#eef9f6']]){
  if(!group.length)continue
  s+=rect(l,42,r-l,267,bg)+label((l+r)/2,69,name+'  ·  '+fixedSTA(avg(group.map(k=>y[k]))),'middle','font-weight="600" fill="'+c+'"')
 }
 for(let v=bot;v<=top;v+=Math.max(1,Math.ceil((top-bot)/6)))s+=path('M66 '+Y(v)+'H594','#cbdbe4')+label(54,Y(v)+5,v,'end')
 s+=path('M66 90V309H594','#527184',1.6)+path('M'+mid+' 42V309','#adc6ce',1.4)
 s+=path('M66 '+Y(ref)+'H594',palette[1],2,'none','stroke-dasharray="6 4"')
 for(let [k,i] of rows.entries()){
  let x=X(k),u=Y(y[i]),fill=k<a.length?palette[0]:palette[2]
  s+=path('M'+x+' '+Y(ref)+' V'+u,fill,2.3)
  s+=k<a.length?circle(x,u,6.2,fill):rect(x-5.5,u-5.5,11,11,fill,'stroke="white"')
  s+=label(x,332,i+1)
 }
 s+=label(51,332,'Lot','end','font-weight="600"')+path('M68 360h38',palette[1],2,'none','stroke-dasharray="6 4"')+label(116,366,'Comparator '+fixedSTA(ref),'start','fill="'+palette[1]+'"')
 s+=label(306,366,'Mean '+fixedSTA(m))+label(594,366,'95% lower bound '+decisionSTA(L,ref),'end')
 return svg(s,'Gain by lot grouped by treatment order. Group headings show the mean gain. Dashed line shows the selected comparator.',640,386)
}


// Two aligned axes share the same pair count. Price changes only the budget slope.
const cad=v=>'$'+v.toLocaleString('en-CA'),powerLabel=p=>p>=99.95?'>99.9%':p>=79.95&&p<80?'below 80%':p.toFixed(1)+'%'
function designPlot(o,standalone){
 const {current,price,n,first,pin,gain,spread}=o.extra
 const compact=!standalone&&typeof matchMedia==='function'&&matchMedia('(max-width: 620px)').matches
 const W=compact?390:640,L=compact?53:68,R=W-21,limit=o.extra.focus?30:120
 const X=t=>L+(R-L)*t/limit,Y=p=>221-1.60*p,C=v=>410-118*v/(limit*3000)
 const [blue,rust,teal]=palette,grey='#667d91',bold='font-weight="600" ',stroke='stroke-dasharray="6 5"'
 const txt=(x,y,t,col,side='start',size=17)=>label(x,y,t,side,bold+'font-size="'+size+'" fill="'+col+'"')
 const diamond=(x,y)=>path('M'+x+' '+y+'m0 -7l7 7 -7 7 -7 -7Z',rust,2,'white')
 const badge=(x,y)=>circle(x,y,5.6,teal)
 const target=first[0],same=n===target,visible=target<=limit
 let s=rect(0,0,W,469,'white')
 s+=txt(12,23,'Power (%)',blue)+txt(W-12,23,n+' pairs  ·  '+powerLabel(current[1]),teal,'end')
 s+=txt(12,262,'Total cost (CAD)',blue)+txt(W-12,262,cad(current[2]),teal,'end')
 s+=txt(12,45,visible?'80% minimum at '+target+' pairs':'80% needs '+target+' pairs (off scale)',rust,'start',15)
 s+=txt(12,283,cad(price)+' per pair',grey,'start',15)
 for(const k of [0,20,40,60,80,100]){
  s+=path('M'+L+' '+Y(k)+'H'+R,k===80?rust:'#d1dee5',k===80?2:1,'none',k===80?stroke:'')+txt(L-9,Y(k)+5,k,k===80?rust:grey,'end',15)
 }
 for(let k=0;k<=3;k++){
  const v=limit*1000*k
  s+=path('M'+L+' '+C(v)+'H'+R,'#d1dee5')+txt(L-9,C(v)+5,k?'$'+v/1000+'k':'$0',grey,'end',15)
 }
 for(const k of [0,1,2,3,4,5,6]){
  const x=X(k*limit/6)
  s+=path('M'+x+' 61V221M'+x+' 292V410','#dee7ec')+label(x,433,k*limit/6,'middle','font-size="16"')
 }
 s+=path('M'+L+' 61V221H'+R+'M'+L+' 292V410H'+R,'#597184',1.3)
 const guide=(v,col,pattern)=>path('M'+X(v)+' 61V221M'+X(v)+' 292V410',col,1.7,'none',pattern)
 if(visible&&!same)s+=guide(target,rust,'stroke-dasharray="3 5"')
 s+=guide(n,teal,'')
 const curves=(data,ink,dash)=>{
  const d='M'+data.rows.slice(0,limit-2).map(([k,p])=>X(k).toFixed(2)+','+Y(p).toFixed(3)).join('L')
  const b='M'+L+' 410L'+R+' '+C(limit*data.extra.price)
  return path(d,ink,2.9,'none',dash+' data-curve="power"')+path(b,ink,2.9,'none',dash+' data-curve="cost"')
 }
 const points=(row,fn)=>fn(X(row[0]),Y(row[1]))+fn(X(row[0]),C(row[2]))
 if(pin){
  s+=curves(pin,grey,stroke)
  s+=points(pin.extra.current,(x,y)=>rect(x-7,y-7,14,14,'none','stroke="'+grey+'" stroke-width="2"'))
 }
 s+=curves(o,blue,'')
 if(visible&&!same)s+=points(first,diamond)
 s+=points(current,badge)
 s+=txt((L+R)/2,456,'Independent pairs',grey,'middle',16)
 let h=469
 if(standalone){
  s+=badge(24,488)+txt(39,494,same?'Plan at the minimum':'Plan',teal)
  if(visible&&!same)s+=diamond(128,488)+txt(143,494,'First ≥80%',rust)
  s+=txt(12,521,'Gain '+gain.toFixed(2)+'  ·  Paired SD '+spread.toFixed(2)+'  ·  '+J,grey)
  s+=txt(12,547,'Minimum  ·  '+target+' pairs  ·  '+powerLabel(first[1])+'  ·  '+cad(first[2]),rust)
  h=564
  if(pin){
   let p=pin.extra
   s+=txt(12,577,'Dashed grey  ·  '+p.n+' pairs  ·  '+powerLabel(p.current[1])+'  ·  '+cad(p.current[2]),grey)
   s+=txt(12,603,'Pinned gain '+p.gain.toFixed(2)+'  ·  SD '+p.spread.toFixed(2)+'  ·  '+cad(p.price)+' per pair',grey)
   h=620
  }
 }
 return svg(s,'Power and budget versus independent pairs. At '+n+' pairs power is '+powerLabel(current[1])+' and the cost is '+cad(current[2])+'. The first count meeting 80% is '+target+' pairs at '+cad(first[2])+'.',W,h)
}
function teachingPanel(o,top){
 const e=o.extra,[blue,rust,teal]=palette,ink='#17364d',grey='#566b79'
 let body='',height=166
 const text=(x,y,t,c=ink,anchor='start',size=18)=>label(x,y,t,anchor,'font-size="'+size+'" font-weight="600" fill="'+c+'"')
 const rule=(x,y,w)=>path('M'+x+' '+y+'h'+w,'#a9bfcd',1.5)
 const bar=(name,k,value,max,desc,color)=>{
  let y=67+40*k
  return text(16,y+5,name,ink,'start',16)+rect(176,y-9,300,18,'#dfeaf1','rx="3"')+rect(176,y-9,300*value/max,18,color,'rx="3"')+text(620,y+5,desc,color,'end',17)
 }
 let title,note,heading=''
 if(e.validation){
  title=(e.within?'Within-lot':'New lot')+' errors  ·  measured − predicted  ·  '+J+''
  const base=o.rows.slice(-8),bound=Math.ceil(Math.max(...base.flatMap(r=>[abs(r[5]),abs(r[5]+(e.within?4:-4))])))
  body+=rule(64,86,540)
  for(let k of [-bound,0,bound])body+=text(49,91-k*36/bound,k,grey,'end',15)
  base.forEach((r,i)=>{
   let x=94+i*68,y=86-r[5]*36/bound,c=r[5]>0?teal:rust
   body+=path('M'+x+' 86V'+y,c,3)+circle(x,y,5,c)+text(x,145,r[2].toFixed(1),grey,'middle',16)
  })
  note='Pressure (bar)  ·  Test RMSE '+o.metrics['Test RMSE'].toFixed(3)+' '+J
  height=188
 }else if(e.family){
  title='At least one false alarm  ·  '+e.family+' independent null test'+(e.family===1?'':'s')
  let risk=100*(1-.95**e.family),safe=100*(1-(1-.05/e.family)**e.family)
  body+=bar('5% per test',0,risk,60,risk.toFixed(2)+'%',rust)+bar('Bonferroni',1,safe,60,safe.toFixed(2)+'%',teal)
  body+=path('M201 49V125',ink,1.7,'none','stroke-dasharray="4 3"')
  note='Dashed mark = 5% family limit. Both scales run from 0 to 60%.'
 }else if(e.residuals){
  title='Residual mean square  ·  ['+J+']²'
  const hi=Math.max(...e.residuals)
  for(let i=0;i<2;i++)body+=bar((i?'Block by lot':'Pooled')+(i===e.block?'  ✓':''),i,e.residuals[i],hi,e.residuals[i].toFixed(3),i===e.block?teal:'#8398aa')
  note='Selected fit in teal. Both bars start at zero and use the same scale.'
 }else if(e.cube){
  const half=e.half,v=e.effect
  const b=Math.ceil((abs(v)+12)/5)*5,X=x=>320+260*x/b
  title='Interaction effect  ·  95% t interval  ·  '+J
  body+=rule(60,87,520)+path('M320 51V108',grey,2,'none','stroke-dasharray="4 3"')
  for(let t of [-b,-b/2,0,b/2,b])body+=text(X(t),126,t,grey,'middle',16)
  if(half){
   body+=path('M'+X(v-half)+' 87H'+X(v+half),blue,5)
   for(let u of [v-half,v+half])body+=path('M'+X(u)+' 76V98',blue,2)
  }
  body+=circle(X(v),87,6,teal)
  note=half?'['+(v-half).toFixed(2)+', '+(v+half).toFixed(2)+']  ·  '+(abs(v)<=half?'Includes zero':'Excludes zero')+'  ·  3 independent lots':'Zero spread. No usable interval for these three lots.'
 }else{
  const X=v=>62+510*(v-27)/12
  title='Centre versus mean of four corners  ·  '+J
  body+=rule(62,80,510)+path('M'+X(29)+' 52V98',rust,2.4,'none','stroke-dasharray="5 3"')
  for(let v=27;v<=39;v+=2)body+=text(X(v),119,v,grey,'middle',16)
  if(e.hasCentre)body+=path('M'+X(29)+' 80H'+X(e.response),teal,4)+circle(X(e.response),80,7,teal)
  note=e.hasCentre?'Corner mean 29  ·  Centre '+e.response+'  ·  Difference '+(e.response>29?'+':'')+(e.response-29):'Add the fifth setting to observe the centre. Corner mean = 29.'
 }
 e.teachingLabel=title+'. '+note
 body=rect(0,0,640,height-3,'#f3f8fb','rx="9"')+text(16,29,title)+body+text(16,height-14,note,ink,'start',16)
 return {height,body:'<g transform="translate(0 '+top+')" data-panel="outcome">'+body+'</g>'}
}
