(()=>{
'use strict';
const $=(el,s)=>el.querySelector(s),all=(el,s)=>Array.from(el.querySelectorAll(s));
const {point,scan,rules}=SxEngine;
const num=(v,p=2)=>Math.abs(v)<.5*10**(-p)?'0':v.toLocaleString('en-US',{maximumFractionDigits:p}).replace('-','−');
const unit=l=>l.slice(l.lastIndexOf('(')+1,-1);
const name=l=>l.slice(0,l.lastIndexOf(' ('));
const fmt=(x,l,p=2)=>{
 const u=unit(l);
 if(u==='fraction')return x>0&&x<.000001?'&lt;0.000001':x<1&&x>.999999?'&gt;0.999999':num(x,6)+' ('+num(x*100,4)+'%)';
 return num(x,u==='$/good part'?6:['times','1','1/y'].includes(u)?5:p)+(u==='1'?'':' '+u)
};
const difference=(x,l)=>unit(l)==='fraction'?num(100*x,5)+' percentage points':fmt(x,l);
const roundTex=x=>{
 if(Math.abs(x)<1e-10)return '0';
 let t=Number(x.toPrecision(8)).toString().replace(/e([+-]?\d+)/,'\\times10^{$1}');
 return x<0?'('+t+')':t
};
const tex=s=>katex.renderToString(s,{throwOnError:true,displayMode:false,strict:false});
const titles=['','','Mean vs limit','Volume leader','Binding limit','Preferred layout','Outlay vs A','Cost vs A','Larger share','Year-end cash','Project cash','Offer vs cost','Debt test','Investment test','Loss risk','Carbon test','Best action','Best route','Last task · cash','Receipt basis','Best alternative'];
const sub={1:3,2:4,5:5,7:0,10:5,11:8,12:5,13:6,15:5,17:2,18:1,20:4};
const basis=[
'',
'Each attempt consumes the stated dose. Divide grams by 1,000 to price kilograms. Rejects have no recovery value.',
'Combine independent process and gauge variances. The 1.702 coefficient approximates a normal probability with a logistic curve. Purity is conditional on passing conductivity.',
'Use a 12-month year. Tonnes per year multiplied by dollars per kilogram give thousands of dollars per year.',
'Apply yield first and on-spec share second. The line throttles back when qualified output exceeds orders.',
'Each reference dryer evaporates 500 kg/h. Four units share the duty equally. Recover incremental capital over ten years at 10% per year.',
'Apply the index before adding site services. Convert US dollars to Canadian dollars once. The owner pays costs outside the contingency basis.',
'The equivalent build index starts at one. Each doubling multiplies repeatable cost by the learning ratio. Keep the scope of hardware and one-time charges explicit.',
'Use dry feed as the denominator. Divide dollars per tonne by 1,000 to obtain dollars per kilogram.',
'Use 365 days per year. Each kilogram sold requires 1 ÷ (0.75 × 0.90) kg of feed at $18/kg. Fixed expenses total $1.8 million per year.',
'Use a 67.5% saleable yield, $18/kg of feed and $1.8 million per year in fixed expenses. Spread depreciation evenly over ten years.',
'The line can process 200 t/y before downtime. Feed costs $18/kg, fixed expenses total $1.8 million per year and the capital recovery period is ten years.',
'Repay the loan in five equal principal instalments. Calculate first-year interest on the opening balance. Compare coverage with both 1.0 and the covenant.',
'The line can take 160 t/y of feed. Use 75% process yield, $1.8 million per year in fixed expenses and ten years of capital recovery. The last two steps test the theoretical limit at perfect yield.',
'Apply the same price and cost shocks over ten years. Discount the annual exposure and use the logistic approximation with coefficient 1.702 for the loss probability.',
'Start with 4 and 1 t CO₂e per tonne of product before electricity. Multiply electricity use by grid intensity to obtain the remaining emissions.',
'Stopping pays zero. Compare the weighted gains and losses for each signal before subtracting the fee and the cost of waiting.',
'The plant buys feed at $18/kg. A 75% yield and 90% on-spec share give 0.675 kg sold per kilogram of feed. Fixed costs reach $1,800k/y. Recover capital over ten years at 10%. Tolling, licensing and the 50% joint venture carry annual sponsor costs of $150k, $70k and $50k respectively. Stopping pays zero.',
'The audit follows the demonstration. The customer and site work proceed in parallel. Monthly spending continues until all three paths finish.',
'Use a 12-month year. Both the delivery commitment and shortfall protection apply only after approval and within the supply limit.',
'Discount ten years at 10%. The plant uses $18/kg feed at 67.5% saleable yield. Annual plant costs of $1,800k and toll support of $150k continue through delays. The toll minimum is 60 t/y while selling. Stopping pays zero.'
];
function trace(n,p,m=SxModels[n].metric){
 const d=SxModels[n],env={},table=d.inputs.map(([k,l],i)=>{
  env[k]=p.v[i];return '<tr><td>'+tex(d.symbols[i])+'</td><td>'+name(l)+'</td><td>'+num(p.v[i],8)+'</td><td>'+(unit(l)==='1'?'–':unit(l))+'</td></tr>'
 }).join('');
 let steps=d.steps.map(([key,l,relation,expr,note,template],i)=>{
  const value=p.o[i],numeric=template.replace(/@(\w+)@/g,(_,k)=>roundTex(env[k]));
  env[key]=value;
  if(n===2&&key==='prob')note='Multiply the conductivity pass fraction by the fraction that also passes purity among those lots.';
  const space=s=>'<div class="sl-eq">'+tex('\\displaystyle '+s)+'</div>';
  return '<div class="sl-step'+(i===m?' sl-focus':'')+'"><div><b>'+(i+1)+' · '+name(l)+'</b><strong>'+fmt(value,l,unit(l).startsWith('$k')?2:5)+'</strong></div><p>'+note+'</p>'+space(relation)+space(numeric)+'</div>';
 }).join('');
 return '<div class="sl-trace"><table><thead><tr><th>Symbol</th><th>Input</th><th>Value</th><th>Units</th></tr></thead><tbody>'+table+'</tbody></table><p>'+basis[n]+'</p><p class="sl-note">Read the formula first, then the substituted values. The highlighted step gives the plotted result. Calculations retain full precision.</p>'+steps+'</div>'
}
function fit(root){
 for(const el of all(root,'.sl-eq')){
  if(!el.clientWidth)continue;
  const k=$(el,'.katex');k.style.fontSize='1.13rem';
  const scale=Math.min(1,(el.clientWidth-3)/Math.max(k.scrollWidth,k.getBoundingClientRect().width));
  if(scale<1)k.style.fontSize=(1.13*scale)+'rem'
 }
}
function init(fig){
 const n=Number(fig.id.slice(-2)),d=SxModels[n],base=point(n,d.a),metric=d.steps[d.metric][1];
 const rows=all(fig,'.sx-row'),keys=rows.map(r=>d.inputs.findIndex(i=>i[0]===r.dataset.key));
 const graph=$(fig,'.figurebody'),guide=$(fig,'.sx-key'),caption=$(fig,'figcaption');
 const a=document.createElement('details');a.className='sl-base';
 a.innerHTML='<summary>Calculate Case A · '+fmt(base.o[d.metric],metric)+'</summary>';
 guide.before(a);
 a.ontoggle=()=>{if(a.open){if(!$(a,'.sl-trace'))a.insertAdjacentHTML('beforeend',trace(n,base));fit(a)}};
 let matrix='<div class="sl-matrix"><h4>'+(titles[n]||'Lower spend')+' at each setting</h4><p>'+rules[n]+'</p><table><thead><tr><th>Input</th><th class="sx-low">Low</th><th class="sx-base">Case A</th><th class="sx-high">High</th></tr></thead><tbody>';
 graph.classList.add('sl-graph');
 const tip=document.createElement('p');tip.className='sl-tip';tip.textContent='Select a bar or a row below to trace both endpoints and inspect the curve.';graph.before(tip);
 const barHeight=55,full=graph.querySelector('svg').viewBox.baseVal.height;
 const activate=(i)=>{
  rows.forEach((r,h)=>r.open=i===h);openRow(i);
  const t=$(rows[i],'summary');t.focus({preventScroll:true});t.scrollIntoView({block:'start'})
 };
 keys.forEach((j,i)=>{
  const [,l,lo,hi]=d.inputs[j],btn=document.createElement('button');
  btn.type='button';btn.className='sl-hot';btn.style.top=(97+i*barHeight)*100/full+'%';btn.style.height=barHeight*100/full+'%';
  btn.setAttribute('aria-label','Explore '+name(l)+' response');btn.title='Explore '+name(l);
  btn.onclick=()=>activate(i);graph.append(btn);
  const endpoints=[lo,d.a[j],hi].map(x=>{const v=d.a.slice();v[j]=x;return point(n,v)});
  matrix+='<tr><th><button type="button" data-row="'+i+'">'+name(l)+'</button></th>'+endpoints.map(p=>'<td>'+p.label+'</td>').join('')+'</tr>';
 });
 matrix+='</tbody></table></div>';
 $(fig,'.sx-decision').insertAdjacentHTML('afterend',matrix);
 all(fig,'[data-row]').forEach(b=>b.onclick=()=>activate(+b.dataset.row));
 caption.textContent='Select a bar or input name to inspect the curve and calculations. Rank uses the absolute difference between endpoints. Check the curve for changes inside the range.';
 const hint=$(fig,'.sx-hint');if(hint)hint.textContent='Open a row and move the slider. Select a threshold to see the exact model result. Testing a limit in the simulator restores Case A first.';
 const resize=new ResizeObserver(()=>{fit(fig);for(const r of rows)if(r.open&&r.redraw)r.redraw()});
 resize.observe(fig);
 function openRow(i){
  const row=rows[i];if(!row.open)return;
  if(row.redraw){row.redraw();fit(row);return}
  const j=keys[i],[key,input,lo,hi]=d.inputs[j],xs=scan(n,j),{events,points}=xs;
  const panel=document.createElement('div');panel.className='sl-detail';
  const body=$(row,'.sx-explain');body.insertBefore(panel,$(body,'.sx-controls'));
  const get=x=>{const v=d.a.slice();v[j]=x;return {x,...point(n,v)}};
  let pt=get(d.a[j]),m=d.metric;
  const ys=points.map(p=>p.o[m]),min=Math.min(...ys),max=Math.max(...ys),span=Math.abs(ys.at(-1)-ys[0]);
  const flat=max-min<1e-8,other=flat&&!(n===10&&key==='tax')?(n===17?{r:2,t:1,b:1}[key]:sub[n]):undefined;
  let peak='';
  if(max-Math.max(ys[0],ys.at(-1))>1e-6||Math.min(ys[0],ys.at(-1))-min>1e-6){
   const high=max-Math.max(ys[0],ys.at(-1))>1e-6,idx=ys.indexOf(high?max:min);
   peak='<p class="sl-insight">The endpoints miss an interior '+(high?'maximum':'minimum')+' of <b>'+fmt(ys[idx],metric)+'</b> at '+fmt(points[idx].x,input,5)+'.</p>'
  }
  let tabs=other==null?'':'<div class="sl-tabs"><button type="button" aria-pressed="true">'+name(metric)+'</button><button type="button" aria-pressed="false">'+name(d.steps[other][1])+'</button></div>';
  panel.innerHTML='<div class="sl-plot">'+tabs+'<strong class="sl-y"></strong><div class="sl-drawing"></div><div class="sl-x">'+input+'</div><div class="sl-key">Green dashes mark Case A. '+(events.length?'Orange dots mark thresholds. ':'')+'The ring marks your setting.</div><div class="sl-controls">'+['Low','Case A','High'].map(t=>'<button type="button">'+t+'</button>').join('')+'</div><label class="sl-input">Inspect '+name(input).toLowerCase()+'<output></output><input type="range" min="'+lo+'" max="'+hi+'" step="any" value="'+pt.x+'"></label><div class="sl-read" aria-live="polite"></div></div><p class="sl-note">'+name(metric)+' endpoint span · '+difference(span,metric)+' (absolute difference). '+(flat?'The primary result stays constant over the tested range.':'The solid blue line follows the model.')+'</p>'+peak+
  '<div class="sl-events"><strong>Thresholds and limits</strong>'+(events.length?events.map((e,h)=>'<button type="button" data-event="'+h+'"><b>'+fmt(e.x,input,3)+'</b><span>'+e.name+(e.from?' · '+e.from+' → '+e.to:'')+'</span></button>').join(''):'<p>No threshold falls inside this range. '+(points[0].label===points.at(-1).label?'Both limits give the same classification.':'Check the limiting settings individually.')+'</p>')+'</div>'+
  '<details class="sl-math"><summary>Show the calculation at this setting</summary></details>';
  if(n===10&&key==='tax')panel.querySelector('.sl-note').insertAdjacentHTML('afterend','<p>Try a $74/kg selling price in the simulator. At 90 t/y the taxable income becomes $1,660k. Each extra percentage point of tax then costs $16.6k per year.</p>');
  const slider=$(panel,'input'),summary=$(panel,'.sl-math'),graphBox=$(panel,'.sl-drawing');
  const math=()=>{if(!summary.open)return;$(summary,'.sl-trace')?.remove();summary.insertAdjacentHTML('beforeend',trace(n,pt,m));fit(summary)};
  summary.ontoggle=math;
  function draw(){
   let w=Math.floor(graphBox.clientWidth);if(w<100)return;
   const h=w<415?192:213,values=points.map(p=>p.o[m]);
   let y0=Math.min(...values),y1=Math.max(...values),diff=y1-y0;
   const isFlat=diff<1e-8;
   let pad=isFlat?Math.max(.01,Math.abs(y0)*.1):diff*.07;
   y0-=pad;y1+=pad;
   const labelY=d.steps[m][1], decimals=isFlat?(n===1?6:unit(labelY)==='fraction'?5:2):diff<.01?6:diff<1?4:diff<10?2:1;
   const yTicks=isFlat?[values[0]]:Array.from({length:4},(_,i)=>y0+pad+diff*i/3);
   const tick=y=>num(y,decimals);
   const left=Math.max(39,...yTicks.map(y=>tick(y).length*7.3+10)),right=w-12;
   const X=x=>left+(right-left)*(x-lo)/(hi-lo),Y=y=>h-28-(h-42)*(y-y0)/(y1-y0);
   const text=(x,y,t,a='end')=>'<text x="'+x+'" y="'+y+'" fill="var(--muted)" font-size="13" text-anchor="'+a+'">'+t+'</text>';
   const line=(x,y,u,v,c='var(--rule)',dash='')=>'<path d="M'+x+' '+y+'L'+u+' '+v+'" stroke="'+c+'" stroke-dasharray="'+dash+'"/>';
   let g=yTicks.map(y=>line(left,Y(y),right,Y(y))+text(left-6,Y(y)+4,tick(y))).join('');
   for(const e of events)g+=line(X(e.x),14,X(e.x),h-28,'var(--hot)','2 4');
   const ax=X(d.a[j]),ay=Y(base.o[m]);
   g+=line(left,14,left,h-28)+line(left,h-28,right,h-28)+line(ax,14,ax,h-28,'var(--good)','5 4')+line(left,ay,right,ay,'var(--good)','5 4');
   const steps=w<435?2:4;
   for(let k=0;k<=steps;k++){const x=lo+(hi-lo)*k/steps;g+=text(X(x),h-7,num(x,4),k===0?'start':k===steps?'end':'middle')}
   g+='<polyline points="'+points.map(p=>X(p.x).toFixed(2)+','+Y(p.o[m]).toFixed(2)).join(' ')+'" fill="none" stroke="var(--line)" stroke-width="2.7"/>';
   g+='<circle cx="'+ax+'" cy="'+ay+'" r="4.6" fill="var(--good)"/><circle cx="'+X(pt.x)+'" cy="'+Y(pt.o[m])+'" r="5.2" stroke="var(--ink)" fill="var(--paper)" stroke-width="2.4"/>';
   graphBox.innerHTML='<svg role="img" aria-label="'+labelY+' versus '+input+'" width="'+w+'" height="'+h+'" viewBox="0 0 '+w+' '+h+'">'+g+'</svg>';
   graphBox.onclick=e=>select(Math.max(lo,Math.min(hi,lo+(hi-lo)*(e.clientX-graphBox.getBoundingClientRect().left-left)/(right-left))));
  }
  function select(x){
   pt=get(x);slider.value=x;
   $(panel,'output').innerHTML=fmt(x,input,3);slider.setAttribute('aria-valuetext',$(panel,'output').textContent);
   $(panel,'.sl-y').textContent=d.steps[m][1];
   const delta=pt.o[m]-base.o[m];
   const descriptor=(n===17?'Leading route':n===20?'Leading alternative':titles[n]||'Lower spend');
   $(panel,'.sl-read').innerHTML='<strong>'+fmt(pt.o[m],d.steps[m][1])+'</strong> <span>'+(Math.abs(delta)<1e-8?'Same as Case A':(delta>0?'+':'')+difference(delta,d.steps[m][1])+' vs A')+'</span><div>'+descriptor+' · <b>'+(pt.label.includes(' / ')?'Tie · ':'')+pt.label+'</b></div>';
   $(summary,'summary').innerHTML='Trace the calculation · '+fmt(x,input,3);
   for(const btn of all(panel,'[data-event]'))btn.setAttribute('aria-pressed',String(Math.abs(events[+btn.dataset.event].x-x)<1e-8));
   draw();math();
  }
  slider.oninput=()=>select(+slider.value);
  slider.onkeydown=e=>{
   let sign={ArrowLeft:-1,ArrowRight:1,ArrowUp:1,ArrowDown:-1}[e.key];if(!sign)return;
   e.preventDefault();select(Math.min(hi,Math.max(lo,pt.x+sign*(hi-lo)/400)))
  };
  all(panel,'.sl-controls button').forEach((b,h)=>b.onclick=()=>select([lo,d.a[j],hi][h]));
  all(panel,'[data-event]').forEach((b,h)=>b.onclick=()=>select(events[h].x));
  all(panel,'.sl-tabs button').forEach((b,h)=>b.onclick=()=>{m=h?other:d.metric;all(panel,'.sl-tabs button').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));select(pt.x)});
  row.redraw=draw;select(pt.x);
 }
 rows.forEach((r,i)=>{r.ontoggle=()=>openRow(i);if(r.open)openRow(i)});
}
all(document,'.sensitivity').forEach(init);
})();
