// Each test is a signed distance from a named engineering boundary.
// Only decision-relevant route ties appear in the comparison.
const SxEngine = (function(M){
const near=(a,b)=>Math.abs(a-b)<=1e-9*Math.max(1,Math.abs(a),Math.abs(b));
const compare=(v,low,high,tie='Equal')=>near(v,0)?tie:v<0?low:high;
const winner=(names,vals)=>names.filter((_,i)=>near(vals[i],Math.max(...vals))).join(' / ');
const rules=[
'',
'Compare the two additive bills per accepted part. A lower bill favours that formulation if performance matches.',
'Compare mean conductivity with the lower limit. At equality half the lots clear this screen. Purity still limits release.',
'Compare firm volume with the new account’s contribution in year one. Their shares describe customer exposure, not a sales target.',
'The smaller of qualified capacity and orders sets shipments. At equality the line fills the order book with no spare capacity.',
'Compare avoided outage losses with the annual capital charge on the four-train premium. Positive net benefit favours four trains.',
'Compare the initial outlay with the $8 million Case A estimate. This is a cost reference, not an approved budget.',
'Compare each estimate with the $8 million first build in Case A. Only repeatable work benefits from experience.',
'Compare fixed cost per kilogram with variable cost per kilogram. At equal shares, each accounts for half the total.',
'Operating cash changes sign when operating surplus covers the increase in working capital. A negative increase releases cash.',
'Check for positive taxable income separately from positive project cash. Depreciation reduces taxable income without using cash.',
'Compare the offer with the required price using actual shipments. Orders above qualified capacity cannot spread fixed costs further.',
'First test whether cash covers the payment. Then compare signed coverage with the lender’s target. A negative ratio still indicates a cash deficit.',
'Check physical capacity first. Next compare annual surplus with zero and the signed capital ceiling with the quoted investment.',
'At zero mean NPV the symmetric model puts half its probability below zero. This is a reference point, not a risk tolerance.',
'Compare the value of avoided emissions with the cost premium. At parity the carbon benefit exactly covers the difference.',
'Compare a pilot with the best immediate action. Only build on a signal if its probability-weighted contribution is positive. The pilot must also recover its fee and delay cost.',
'Compare annual sponsor values for ownership, tolling, licensing, the joint venture and stopping ($0). Subtract the highest value from ownership. A zero gap means ownership leads or ties.',
'The last task to finish sets first shipment. Compare spending through that month with funds on hand. A zero gap can still mean no cash buffer.',
'Cap both orders and the contractual floor at available supply. Apply the shortfall rate only to eligible tonnes above deliveries during approved months.',
'Compare tolling, demonstration and stopping ($0) to set the alternative. Subtract its NPV from build NPV. A positive advantage favours building.'
];
function point(n,v){
 const o=M[n].solve(v),tests=[];
 const add=(value,name,valid=true)=>{tests.push({value,name,valid});return value};
 let label;
 const cash=x=>compare(x,'Cash deficit','Cash surplus','Cash balance');
 function routes(names,values){
  const best=Math.max(...values);
  for(let a=0;a<values.length;a++)for(let b=a+1;b<values.length;b++)
   add(values[a]-values[b],names[a]+' and '+names[b]+' tie',near(values[a],best)&&near(values[b],best));
  return winner(names,values);
 }
 switch(n){
 case 1:label=compare(add(o[3],'Equal spend per good part'),'Reference','Candidate','Same spend');break;
 case 2:label=compare(add(v[0]-v[3],'Mean meets conductivity limit'),'Below limit','Above limit','At limit');break;
 case 3:add(12-v[0],'No first-year sales to the new account');label=compare(add(v[1]-o[0]*v[2],'Both accounts supply equal volumes'),'New leads','Firm leads','Equal volumes');break;
 case 4:label=compare(add(o[0]-v[1],'Capacity matches orders'),'Capacity binds','Orders bind','Exact match');break;
 case 5:add(o[3],'The installed premium disappears');label=compare(add(o[5],'Outage savings cover the annual premium'),'One train','Four trains','Break-even');break;
 case 6:case 7:label=compare(add(o[M[n].metric]-8000,'Cost matches Case A'),'Below A','Above A','Same as A');break;
 case 8:label=compare(add(o[5]-2*o[2],'Fixed and variable shares match'),'Variable leads','Fixed leads','Equal shares');break;
 case 9:add(o[6],'Working capital stops absorbing or releasing cash');label=cash(add(o[7],'Operating cash breaks even'));break;
 case 10:add(o[2],'Taxable income reaches zero');label=cash(add(o[4],'Project cash breaks even'));break;
 case 11:add(o[0]-v[0],'Orders match qualified capacity');label=compare(add(o[8],'Offer matches required price'),'Below cost','Surplus','Break-even');break;
 case 12:add(o[4],'Coverage reaches zero');add(o[4]-1,'Cash covers the payment exactly');label=compare(add(o[4]-v[4],'Coverage meets the covenant'),o[4]<1-1e-9?'Payment short':'Covenant short','Meets target','At target');break;
 case 13:{
  const margin=add(120*v[3]-v[1],'Sales use all qualified capacity');
  add(o[1],'Operating surplus reaches zero');
  const affordable=add(o[2]-v[4],'Ceiling matches investment');
  label=margin< -1e-8?'Supply short':compare(affordable,o[1]<-1e-8?'Operating loss':'Over ceiling','Affordable','At ceiling');break;
 }
 case 14:label=compare(add(v[3],'Loss probability reaches 50%'),'Risk above 50%','Risk below 50%','50% risk');break;
 case 15:add(o[3],'Both processes cost the same');label=compare(add(o[5],'Carbon benefit covers the cost premium'),'Falls short','Covers cost','Break-even');break;
 case 16:add(v[2]*v[3]-(1-v[2])*v[4],'Build now and stop tie');add(o[1],'Build and stop tie after a positive signal');add(o[2],'Build and stop tie after a negative signal');
 label=compare(add(o[5],'Pilot breaks even against immediate action'),o[0]>0?'Build now':'Stop','Pilot','Pilot ties');break;
 case 17:label=routes(['Own','Toll','Licence','JV','Stop'],[...o.slice(0,4),0]);add(v[0]-v[3],'Sales equal the minimum bill');break;
 case 18:{
  let times=[o[0],v[3],v[0]];
  let lead=routes(['Technical','Site','Customer'],times);
  label=lead+' · '+compare(add(v[5]-o[3],'Funds cover the wait exactly'),'short','funded','no buffer');break;
 }
 case 19:add(v[2],'No call-off');add(v[5],'Shortfall earns no payment');add(1-v[5],'Shortfall earns full price');add(v[1]-v[3],'Annual minimum equals supply');add(v[2]-v[3],'Call-off equals supply');add(v[1]-v[2],'Call-off equals the annual minimum',v[2]<=v[3]);add(12-v[0],'No approved months remain');
 label=o[0]<=0?'No receipts':o[3]<=1e-9?'Sales only':v[5]===0?'Unpaid shortfall':o[1]<=1e-9?'Payment only':'Sales + payment';break;
 case 20:label=routes(['Toll','Demo','Stop'],[o[3],o[4],0]);add(v[1]-60,'Orders equal the minimum bill');add(o[6],'Build matches the best alternative');break;
 }
 return {o,v,label,tests};
}
function scan(n,j){
 const d=M[n], [, ,low,high]=d.inputs[j],events=[],points=[];
 function run(x){const v=d.a.slice();v[j]=x;return {...point(n,v),x}}
 const steps=400;
 for(let i=0;i<=steps;i++)points.push(run(i===steps?high:low+(high-low)*i/steps));
 function root(k,a,b){
  const fn=t=>t.tests[k].value;
  if(near(fn(a),0))return a;
  if(near(fn(b),0))return b;
  for(let h=0;h<55;h++){let m=run((a.x+b.x)/2); if((fn(a)<0)===(fn(m)<0))a=m;else b=m}
  return run((a.x+b.x)/2);
 }
 points[0].tests.forEach((_,k)=>{
  for(let i=1;i<=steps;i++){
   const a=points[i-1],b=points[i],u=a.tests[k].value,w=b.tests[k].value;
   if((near(u,0)&&near(w,0))||(!near(u,0)&&!near(w,0)&&u*w>0))continue;
   const r=root(k,a,b),test=r.tests[k];
   if(!test.valid||events.some(e=>near(e.x,r.x)&&e.name===test.name))continue;
   const dx=(high-low)*1e-6;
   const left=run(Math.max(low,r.x-dx)),right=run(Math.min(high,r.x+dx));
   const change=left.label!==right.label&&r.x>low+dx&&r.x<high-dx;
   events.push({x:r.x,name:test.name,from:change?left.label:'',to:change?right.label:''});
  }
 });
 events.sort((a,b)=>a.x-b.x);
 for(const x of [d.a[j],...events.map(e=>e.x)])if(!points.some(p=>near(x,p.x)))points.push(run(x));
 points.sort((a,b)=>a.x-b.x);
 return {events,points};
}
return {point,scan,rules};
})(typeof module!=='undefined'?require('./sx-models.js'):SxModels);
if(typeof module!=='undefined')module.exports=SxEngine;
