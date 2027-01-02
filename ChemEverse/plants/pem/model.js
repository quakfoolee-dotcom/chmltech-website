'use strict';
const PEM=(()=>{
// Synthetic commercial case. MW at rectifier inlet. Four independent trains share finishing capacity.
const F=96485.33212,M=2.01588,K=2*F/(M*3600),ratio=18.01528/M,dt=.25;
const fields={
 load:['Train load','%',100,30,100,5],volts:['Cell voltage at full load','V',1.9,1.75,2.15,.01],far:['Faradaic efficiency','%',98,90,100,.5],trains:['Available trains','trains',4,1,4,1],
 ro:['Water recovery','%',75,50,90,1],rinse:['DI losses','kg/kg',.8,0,3,.1],rise:['Coolant temperature rise','°C',8,4,16,.5],rect:['Rectifier efficiency','%',96,90,99,.5],
 rec:['Hydrogen recovery','%',97,90,100,.5],dry:['Finishing electricity','kWh/kg',.8,.3,2,.1],pressure:['Storage header','bar(a)',250,100,400,10],eff:['Compressor efficiency','%',74,55,90,1],
 hours:['Scheduled hours per day','h',24,8,24,1],demand:['Customer request','kg/h',350,150,500,5],capacity:['Usable storage A + B','kg',4000,500,8000,250],hold:['Daily quality hold','h',0,0,6,.25],
 price:['Electricity tariff','$/MWh',55,10,150,5],capex:['Installed cost','$/kW',1300,600,2400,50],carbon:['Electricity intensity','g CO₂e/kWh',40,0,650,10],days:['Operating days per year','d',345,200,365,5]};
const base=Object.fromEntries(Object.entries(fields).map(([k,f])=>[k,f[2]]));
const metrics={
 gross:['Stack hydrogen','kg/h',1],net:['Net hydrogen','kg/h',1],sold:['Delivered','kg/h',1],power:['Site electricity','MW',2],sec:['Site energy','kWh/kg',2],v:['Cell voltage','V',3],current:['Mean current per train','kA',2],dc:['DC to stacks','MW',2],ac:['Rectifier supply','MW',2],raw:['Feedwater','m³/h',2],waste:['RO reject','m³/h',2],water:['DI makeup','m³/h',2],o2:['Oxygen','kg/h',1],loss:['H₂ losses','kg/h',1],cool:['Cooling flow','m³/h',1],heat:['Stack heat','MW',2],conversion:['Rectifier loss','MW',2],comp:['Compression','kWh/kg',2],drive:['Compressor power','kW',0],store:['Stored A + B','kg',2],short:['Unmet demand','kg/h',1],spill:['Curtailed H₂ potential','kg/h',1],production:['Weekly net output','t',2],delivery:['Weekly delivery','t',2],end:['Closing inventory','kg',0],miss:['Weekly shortfall','kg',0],cut:['Weekly curtailment','kg',0],cover:['Demand served','%',2],cost:['Levelized cost','$/kg',2],electric:['Electricity cost','$/kg',2],fixed:['Fixed cost','$/kg',2],annual:['Annual net output','t/y',0],ghg:['Power emissions','kg CO₂e/kg',2],footprint:['Annual power emissions','t CO₂e/y',0],energy:['Week electricity','MWh',1],delta:['Bank change','kg',0]};
function designAt(a){
 const v=a.volts-.24*(1-a.load/100),ac=5*a.trains*a.load/100,dc=ac*a.rect/100;
 const current=dc*1000/(v*400*a.trains),gross=dc*1000*a.far/100/(K*v),net=a.rec===100?gross:gross*a.rec/100;
 const o2=gross*(ratio-1),water=gross*(ratio+a.rinse)/1000,raw=water*100/a.ro;
 const heat=dc-39.4*gross/1000,cool=heat*3600/(4.18*a.rise);
 const comp=3*1.4/.4*(8.314462618/M)*303.15*((a.pressure/25)**(.4/(1.4*3))-1)/(a.eff/100)/3600;
 const drive=net*comp,power=ac+(drive+net*a.dry+raw*2.2+cool*.16)/1000,sec=1000*power/net;
 return {v,current,ac,dc,gross,net,o2,loss:gross-net,water,raw,waste:raw-water,heat,cool,conversion:ac-dc,comp,drive,power,sec};
 }
// One stream specification changes one bounded operating variable.
// Use the same rated model in both directions. Dispatch still limits actuals.
const continuous=new Set(['load','ro','rise','demand','rec']);
function flowControls(s){
 if(s.type==='Power'||s.metric==='transfer')return [];
 if(s.metric==='sold')return ['demand'];
 if(s.metric==='loss')return ['rec'];
 if(s.metric==='cool')return ['rise'];
 if(s.metric==='raw')return ['load','ro'];
 if(s.metric==='waste')return ['ro','load'];
 return ['load']
}
function flowSpec(a,s,key){
 if(!flowControls(s).includes(key))throw Error('Calculated stream');
 const share=typeof s.share==='string'?('ABCD'.indexOf(s.share)<a.trains?1/a.trains:0):s.share;
 if(!share)throw Error('Inactive train');
 const mass=share*(['raw','water','waste','cool'].includes(s.metric)?1000:1);
 const at=x=>key==='demand'?x:designAt({...a,[key]:x})[s.metric]*mass;
 const [,,,lo,hi]=fields[key],low=at(lo),high=at(hi),min=Math.min(low,high),max=Math.max(low,high);
 // The active feed, gas and heat loads rise monotonically with train load.
 // Water intake and circulation decrease with recovery and temperature rise.
 function apply(target){
  if(!Number.isFinite(target)||target<min||target>max)throw RangeError('Outside operating range');
  let left=lo,right=hi;
  for(let i=0;i<50;i++){
   const mid=(left+right)/2;
   if((at(mid)<target)===(low<high))left=mid;else right=mid
  }
  const setting=target===low?lo:target===high?hi:key==='demand'?target:(left+right)/2;
  return solve({...a,[key]:setting})
 }
 return {min,max,current:at(a[key]),mass,apply}
}

function solve(input){
 const a={...base,...input};for(const [k,[,,v,lo,hi]] of Object.entries(fields))if(!Number.isFinite(a[k])||a[k]<lo||a[k]>hi||!continuous.has(k)&&Math.abs((a[k]-lo)/fields[k][5]-Math.round((a[k]-lo)/fields[k][5]))>1e-6)throw Error(k);
 const design=designAt(a),{net,sec,raw}=design;
 const week=[],start=a.capacity/2;let store=start,produced=0,delivered=0,cut=0,energy=0,miss=0;
 for(let i=0;i<672;i++){
  const hour=i%96*dt,run=hour<a.hours,held=run&&hour<a.hold;
  const potential=run&&!held?net:0,sold=Math.min(a.demand,potential+store/dt);
  const made=Math.min(potential,sold+(a.capacity-store)/dt),factor=made/net;
  const previous=store;store=Math.min(a.capacity,Math.max(0,previous+(made-sold)*dt));
  const q={};for(const key in design)q[key]=['v','comp','sec'].includes(key)?(made?design[key]:0):design[key]*factor;
  const short=a.demand-sold,spill=potential-made;
  energy+=q.power*dt;produced+=made*dt;delivered+=sold*dt;miss+=short*dt;cut+=spill*dt;
  week.push({...q,previous,store,sold,short,spill,hour,run,held,i,state:!run?'Off schedule':held?'Quality hold':spill>1e-6?'Capacity limited':'Producing'})
 }
 const active=a.hours-a.hold,daily=Math.min(active*net,active*a.demand+Math.min(a.capacity,(24-active)*a.demand)),annual=daily*a.days/1000,crf=.08/(1-1.08**-20),fixed=20000*a.capex*(crf+.03)/(annual*1000),electric=sec*a.price/1000,feed=raw/net*1.5,ghg=sec*a.carbon/1000;
 const summary={daily,annual,crf,feed,electric,fixed,cost:fixed+electric+feed,energy,ghg,footprint:annual*ghg,production:produced/1000,delivery:delivered/1000,end:store,delta:store-start,miss,cut,cover:100*delivered/(168*a.demand)};
 return {a,week,design,summary,values:{...design,...summary}};
}
const lessons=[
['Load and output','load',50,'EL-201A','net','sec','Does halving load halve production?','Compare AC power and cell voltage. The voltage falls at partial load, so each kilogram needs less stack electricity.','At a fixed train count, which falls faster, power or hydrogen output?'],
['Voltage penalty','volts',2.06,'EL-201B','sec','gross','Why can identical input power give less hydrogen?','Each coulomb requires more energy at a higher cell voltage. The fixed DC budget supplies less current.','Which variable in Faraday’s law changes at fixed power?'],
['Charge efficiency','far',93,'EL-201C','gross','o2','How much current makes hydrogen?','Compare the current with gas output. The model assigns unproductive charge to losses. Oxygen follows reaction stoichiometry.','Does a constant current guarantee constant production?'],
['Train availability','trains',3,'EL-201D','net','miss','What happens when one train is unavailable?','The highest-letter trains are unavailable first. Finite storage initially masks a deficit. Review the first interval with unmet demand.','When does delivery first fall below the request?'],
['Water recovery','ro',60,'RO-101','raw','waste','Can water intake change without a production change?','The same DI requirement is divided by the recovery fraction. A smaller fraction increases the reject stream.','Which downstream flow stays fixed?'],
['DI losses','rinse',2,'TK-102','water','raw','How do polishing and rinse losses affect intake?','The added water leaves as a liquid loss. It is separate from the stoichiometric water consumed at the stacks.','Why does makeup exceed reaction water?'],
['Heat removal','rise',5,'HX-601','cool','heat','How much cooling water must circulate?','Cooling duty is set by the stack balance. A smaller temperature rise requires greater circulation for the same duty.','Does doubling the temperature rise double the cooling duty?'],
['AC to DC','rect',92,'TR-201A','conversion','net','Where does conversion loss appear?','At fixed AC input, a lower efficiency raises heat rejection through the roof fans. The stacks receive less DC power, so their cooling demand falls. The efficiency covers the complete transformer-rectifier package.','Which losses are outside the stack heat balance?'],
['Product recovery','rec',92,'V-301','net','loss','Why is net product below gross production?','Trace the dry product and the combined hydrogen losses. Less recovery reduces saleable output even at unchanged gross rate.','Why does the compressor handle less mass?'],
['Finishing duty','dry',1.7,'DR-302','power','sec','How much electricity does gas finishing use?','Finishing adds electricity per net kilogram outside the rectifier boundary. It changes site energy without changing the stack rate.','How would a stack-only meter bias the estimate?'],
['Pressure ratio','pressure',380,'K-401','comp','drive','How does header pressure affect compression work?','A three-stage, intercooled screening model distributes the pressure ratio equally. Higher ratios require more work. Storage mass is a separate input.','Why is work nonlinear in pressure?'],
['Compressor performance','eff',60,'K-402','drive','sec','How much does efficiency matter at fixed pressure?','The ideal work is divided by efficiency. Both identical duty packages share the displayed total load.','What happens to the pressure ratio when efficiency changes?'],
['Intermittent supply','hours',16,'BK-501A','delivery','miss','Can the bank cover an overnight pause?','Production stops at the end of each scheduled window. Follow bank drawdown and compare the weekly production and delivery totals.','Is the opening inventory replenished?'],
['Demand versus supply','demand',400,'FT-502','delta','miss','Can a delivery meter hide declining reserves?','Demand above net output draws from the bank. Once usable inventory reaches zero the meter can report only current production.','How long does storage conceal the imbalance?'],
['Bank capacity','capacity',1000,'BK-501B','miss','end','Does more storage create more hydrogen?','This exercise uses a daily 20 h supply window and 280 kg/h demand. Compare the overnight troughs. Each bank starts half full.','Does the larger bank finish with its opening mass?',{hours:20,demand:280}],
['Quality hold','hold',3,'AI-303','production','miss','How much weekly output and delivery does a daily hold remove?','The first hours of each daily window have zero generation. Storage may still serve customers. This is a simplified accounting rule.','How much missing production becomes missed delivery?'],
['Power contract','price',90,'TR-201B','electric','cost','How exposed is hydrogen cost to electricity?','The tariff multiplies net specific site energy. Equipment and production stay unchanged. Compare the electricity share in Economics.','What is the effect of another $10/MWh?'],
['Installed capital','capex',1950,'EL-201A','fixed','cost','How does capital recovery change unit cost?','The installed basis stays at 20,000 kW. Capital recovery and fixed maintenance are spread over projected net production.','Does capital cost affect current?'],
['Electricity emissions','carbon',350,'TR-201C','ghg','footprint','How much does the power source matter?','The accounting boundary includes purchased electricity only. Multiplying site energy by its emission factor gives the intensity per net kilogram.','Can identical hydrogen output have different emissions?'],
['Annual utilization','days',250,'FT-502','annual','cost','How does annual uptime affect economics?','Fewer operating days spread the same fixed cost over fewer net kilograms. Costs use a repeating daily cycle, excluding the initial bank fill.','Which cost component stays constant per kilogram?']
];
return {solve,continuousInputs:[...continuous],flowControls,flowSpec,base,fields,metrics,lessons,dt,ratio,K}
})();
if(typeof module!=='undefined')module.exports=PEM;
