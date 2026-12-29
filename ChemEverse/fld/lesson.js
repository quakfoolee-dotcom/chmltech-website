(()=>{
const $=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)],num=Number($('article.lesson').dataset.slug.slice(-2)),m=models[num-1],ins=m.ins,out=m.out,solve=m.solve,
fmt=n=>Number(n.toPrecision(6)).toString(),u=label=>label.slice(label.lastIndexOf(' (')+2,-1).replace(/^(–|dimensionless)$/,''),data=j=>ins.map(k=>k[4+j]),colors=['#2647bf','#be4909','#007765','#823c91','#394f68'],patterns=['','11 6','2 6','10 5 2 5','17 6'];
for (const v of [...ins,...out]) v[1]=v[1].replace(' (–)',' (dimensionless)');
let x=data(0),ref=x.slice(),highlight=-1;
const options=arr=>arr.map(([k,l],i)=>'<option value="'+i+'">'+l+'</option>').join('')
const lab=$('#lab');
lab.innerHTML=`<div class="actions">${['A','B','C'].map((k,i)=>'<button class="load" data-case="'+i+'">Case '+k+'</button>').join('')}<button id="reset">Reset</button></div><small>Sliders select up to five significant figures. Type a value for finer control.</small><div id="inputs">${ins.map(([k,l,lo,hi,a],j)=>`<div><label>${l}<input type="number" value="${a}" aria-label="Enter ${l}" min="${lo}" max="${hi}" step="${k=='N'?1:'any'}"></label><input aria-label="${l}" type="range" min="${lo}" max="${hi}" step="${k=='N'?1:'any'}" value="${a}"><small>${lo} – ${hi}</small></div>`).join('')}</div>
<div class="actions"><button id="save">Save reference</button><button id="recall">Restore reference</button><button id="csv">Export CSV</button></div>
<div id="decision" role="status"></div><div class="chart"><div class="selectors">${[['Horizontal axis',ins],['Compare by',ins],['Response',out]].map(([label,items])=>'<label>'+label+'<select>'+options(items)+'</select></label>').join('')}</div><div id="legend"></div><svg id="graph" xmlns="http://www.w3.org/2000/svg" role="img"></svg><div id="chartNote"></div><p class="small">Select a legend value to isolate a curve. Select it again to restore the family. The red point shows your inputs, which may fall between comparison curves.</p></div>
<h3>Reference and current case</h3>${[...ins,...out].some(v=>u(v[1])==='%')?'<small>Changes in percentages are shown in percentage points (pp).</small>':''}<div class="scroll" tabindex="0"><table><thead><tr><th>Quantity</th><th>Reference</th><th>Current</th><th>Change</th></tr></thead><tbody id="fld-results"></tbody></table></div>`;
const ranges=all('#inputs input[type=range]'),numbers=all('#inputs input[type=number]'),[a,b,c]=all('#lab select');
function defaults(){a.value=num===20?'2':'0';b.value=1;c.value=out.length-1;highlight=-1}defaults();
let csv='';
function thresholdFor(index,m){
 if(index===m.out.length-1)return m.limit[1];
 if(m.id===20)return ({4:.12,5:3.1/3.6,8:600})[index];
 if(m.id===16&&index===2)return 0;
}
function obscures(v,shown,limit){
 return limit!=null&&Math.abs(v-limit)>1e-10&&(v-limit)*(Number(shown)-limit)<=0;
}
function concise(value,limit){
 if(Math.abs(value)<1e-12)return '0';
 let digits=4;
 while(digits<16&&obscures(value,value.toPrecision(digits),limit))digits++;
 return String(Number(value.toPrecision(digits)));
}
function render(){
 let vals=solve(x),result=vals.at(-1),[op,cut]=m.limit,pass=(result-cut)*(op==='<='?1:-1)<=1e-10,aux=num===16&&vals[2]<-1e-10;
 const extra=num===20?[[vals[8],600,'kW load',1],[vals[4],.12,'kg/s loss',1],[vals[5]*3.6,3.1,'t/h product',-1]]:[];
 const missed=extra.some(([v,t,l,k])=>(v-t)*k>1e-10);
 const places=([[3, 3, 1, 2], [6, 6, 1, 0], [2, 4, 4, 4, 4, 4, 4, 4, 4, 3], [6, 0, 0, 0, 4], [4, 4, 4, 3], [2, 3, 3, 2, 2], [2, 3, 2, 3], [1, 5, 1, 2], [6, 2, 3, 1, 4, 3], [6, 2, 3, 3, 4, 4], [1, 2, 2, 4, 2], [4, 4, 2, 2, 2], [4, 4, 4, 2], [1, 2, 2, 2], [4, 2, 2, 2, 2], [2, 2, 2, 2], [0, 0, 3, 0, 3], [1, 0, 1, 3], [1, 6, 3, 3], [2, 4, 4, 3, 3, 3, 2, 2, 2, 2]])[num-1]||[];
 $('#decision').className=num===18?'call':pass&&!aux&&!missed?'verdict':'caution';
 $('#decision').innerHTML='<b>'+out.at(-1)[1]+' = '+concise(result,cut)+'</b> &nbsp; '+
 (num===18?(pass?'Difference unresolved':'Difference resolved')+' at the 95% level. Signed discrepancy '+concise(vals[0])+' Pa. Interval ['+concise(vals[0]-1.96*vals[2])+', '+concise(vals[0]+1.96*vals[2])+'] Pa. A single comparison cannot establish model adequacy.':
 (pass?'Meets':'Misses')+' '+(num===16?'cooling screen ':num===20?'specific energy screen ':'screen ')+(op==='<='?'≤':'≥')+' '+cut+' '+u(out.at(-1)[1]))+
 (aux?'<p><b>Auxiliary heating required.</b> With the coil off, the feed still needs '+concise(-vals[2],0)+' kW more heat.</p>':'')+
 (num===20?'<p><b>'+(missed||!pass?'Review the design':'All four nominal criteria met')+'</b></p>'+extra.map(([v,t,l,k])=>'<div>'+((v-t)*k>1e-10?'Misses':'Meets')+' · '+concise(v,t)+' '+l+' (target '+(k===1?'≤ ':'≥ ')+t+')</div>').join(''):'');
 const rowText=(v,w,i)=>{
   const values=[v,w,w-v].map(z=>Math.abs(z)<1e-12?0:z);
   let d=places[i-ins.length]??0;
   if(i>=ins.length&&d===0&&values.some(v=>Math.abs(v)<1000&&Math.abs(v-Math.round(v))>1e-10))d=2;
   const limit=thresholdFor(i-ins.length,m);
   if(limit!=null){
     while(d<10&&values.slice(0,2).some(v=>obscures(v,v.toFixed(d),limit)))d++;
   }
   if(i<ins.length){
     const decimals=z=>{
       const [mantissa,exponent]=String(+z.toPrecision(12)).split('e');
       return Math.max(0,(mantissa.split('.')[1]||'').length-Number(exponent||0));
     };
     d=Math.max(decimals(v),decimals(w));
   }
   while(d<10 && values.some(z=>z!==0&&Math.abs(z)<Math.pow(10,-d)))d++;
   if(d>5&&i>=ins.length){
     let digits=3;
     while(digits<15&&((values[2]!==0&&v.toExponential(digits)===w.toExponential(digits))||values.slice(0,2).some(z=>obscures(z,z.toExponential(digits),limit))))digits++;
     return values.map(z=>z===0?'0':z.toExponential(digits));
   }
   return values.map(z=>z.toFixed(d))
 };
 let r=[...ref,...solve(ref)],z=[...x,...vals];
 $('#fld-results').innerHTML=[...ins,...out].map((v,i)=>{
    const [base,value,delta]=rowText(r[i],z[i],i);
    return '<tr><td>'+v[1]+'</td><td>'+base+'</td><td>'+value+'</td><td>'+delta+(u(v[1])==='%'?' pp':'')+'</td></tr>'
 }).join('');
 graph()
}
function graph(){
 let X=+a.value,Y=+c.value,B=+b.value,[key,xlabel,lo,hi]=ins[X],[bk,bl,bot,top]=ins[B],ylabel=out[Y][1];
 let settings=Array.from({length:5},(_,j)=>j===4?top:bk==='N'?Math.round(bot+j*(top-bot)/4):bot+j*(top-bot)/4);
 let steps=key==='N'?hi-lo:80;
 let curves=settings.map(v=>Array.from({length:steps+1},(_,j)=>{let arr=x.slice();arr[X]=j===steps?hi:lo+(hi-lo)*j/steps;arr[B]=v;return [arr[X],solve(arr)[Y]]}));
 let point=solve(x)[Y],ys=[point,...curves.flat().map(p=>p[1])],min=Math.min(...ys),max=Math.max(...ys),padding=(max-min||Math.max(1,Math.abs(min)))*.08;
 let same=curves.every(line=>line.every((p,i)=>Math.abs(p[1]-curves[0][i][1])<1e-10));
 // Suppress floating roundoff in invariant responses, e.g. observed grid order.
 if(max-min<1e-10*Math.max(1,Math.abs(min),Math.abs(max))){
  min=max=point;padding=.08*Math.max(1,Math.abs(point))
 }
 min-=padding;max+=padding;
 function axisFormat(lo,hi,n){
  const step=(hi-lo)/n,d=Math.max(0,1-Math.floor(Math.log10(step)));
  const magnitude=Math.max(Math.abs(lo),Math.abs(hi));
  if(d>6||magnitude>=1e5){
   const digits=Math.min(13,Math.max(2,Math.ceil(Math.log10(magnitude/step))+1));
   return v=>Math.abs(v)<step*1e-10?'0':v.toExponential(digits)
  }
  return v=>(Math.abs(v)<step*1e-10?0:v).toFixed(d)
 }
 const tickY=axisFormat(min,max,5);
 let W=Math.max(275,$('.chart').clientWidth-18),H=W<500?360:425,R=W-24,L=W<420?68:86,T=52,D=H-63;
 let xx=t=>L+(t-lo)/(hi-lo)*(R-L),yy=t=>D-(t-min)/(max-min)*(D-T);
 let mk=(p,q,t,align='middle',weight=400)=>`<text x="${p}" y="${q}" text-anchor="${align}" fill="#213247" font-weight="${weight}">${t}</text>`;
 let g=mk(6,24,ylabel,'start',700)+mk((L+R)/2,H-9,xlabel,'middle',700);
 for(let j=0;j<=5;j++){let v=min+j*(max-min)/5;g+=`<path d="M${L} ${yy(v)}H${R}" stroke="#dce1eb"/>`+mk(L-7,yy(v)+5,tickY(v),'end')}
 let nx=W<450?3:5; const tickX=key==='N'?String:axisFormat(lo,hi,nx);
 for(let j=0;j<=nx;j++){let v=lo+(hi-lo)*j/nx;if(key=='N')v=Math.round(v);g+=`<path d="M${xx(v)} ${T}V${D}" stroke="#dce1eb"/>`+mk(xx(v),D+23,tickX(v))}
 g+=`<path d="M${L} ${T}V${D}H${R}" stroke="#304057" fill="none"/>`;
 curves.forEach((line,j)=>{g+=`<path d="M${line.map(([p,q])=>xx(p)+','+yy(q)).join(' L')}" stroke="${colors[j]}" stroke-width="${highlight==j?3.6:2.6}" opacity="${highlight<0||highlight===j?1:.09}" fill="none" stroke-linecap="round" stroke-dasharray="${patterns[j]}"/>`});
 g+=`<circle cx="${xx(x[X])}" cy="${yy(point)}" r="5.8" stroke="white" stroke-width="2" fill="#ae2c13"/>`;
 let svg=$('#graph');svg.setAttribute('viewBox','0 0 '+W+' '+H);svg.setAttribute('aria-label',ylabel+' versus '+xlabel+'. Current result '+concise(point,thresholdFor(Y,m)));svg.innerHTML=g;
 // Fit very long scientific quantities and tick exponents inside narrow viewports.
 svg.querySelectorAll('text').forEach((label,i)=>{
  let px=Number(label.getAttribute('x')),width=label.getComputedTextLength();
  if(i===1&&px+width/2>W-5){px=W/2;label.setAttribute('x',px)}
  const room=i<2?W-12:i<8?L-10:Math.min((R-L)/nx-3,2*(W-px-1));
  if(width>room){label.setAttribute('textLength',room);label.setAttribute('lengthAdjust','spacingAndGlyphs')}
 });
 $('#chartNote').textContent=(same?'These curves coincide under the selected assumptions. Choose a different comparison or response. ':'')+'Selected point · '+xlabel+' = '+x[X]+' · '+bl+' = '+x[B]+' · '+ylabel+' = '+concise(point,thresholdFor(Y,m));
 $('#legend').innerHTML=settings.map((v,j)=>`<button aria-label="${bl} ${fmt(v)}" aria-pressed="${highlight===j}"><svg width="33" height="11"><path d="M2 6H32" stroke-width="3" stroke="${colors[j]}" stroke-dasharray="${patterns[j]}" stroke-linecap="round"/></svg>${fmt(v)}</button>`).join('');
 all('#legend button').forEach((el,i)=>el.onclick=()=>{highlight=highlight===i?-1:i;graph();all('#legend button')[i].focus({preventScroll:true})});
 csv=[xlabel,...settings.map(t=>ylabel+' at '+bl+' = '+fmt(t))].join(',')+'\n'+curves[0].map(([p],i)=>[p,...curves.map(line=>line[i][1])].join(',')).join('\n')
}
$('#csv').onclick=()=>{const el=document.createElement('a');el.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'}));el.download='FLD'+String(num).padStart(2,'0')+'_sweep.csv';el.click();setTimeout(()=>URL.revokeObjectURL(el.href),1500)}
for(const el of [a,b,c])el.onchange=()=>{if(a.value===b.value)(el===a?b:a).value=(+el.value+1)%4;highlight=-1;render()}
function show(v){x=v.slice();x.forEach((t,j)=>{ranges[j].value=numbers[j].value=t});render()}
numbers.forEach((el,j)=>{el.onchange=()=>{if(!el.value||!el.checkValidity()){el.reportValidity();el.value=x[j];return}x[j]=+el.value;show(x)};ranges[j].oninput=()=>{x[j]=+Number(ranges[j].value).toPrecision(5);ranges[j].value=x[j];numbers[j].value=x[j];render()}})
all('.load').forEach(el=>el.onclick=()=>{show(data(+el.dataset.case));if(!el.closest('#lab'))location.hash='simulation'})
$('#pair').onclick=()=>{defaults();ref=data(0);show(data(1));location.hash='simulation'}
$('#save').onclick=()=>{ref=x.slice();render()};$('#recall').onclick=()=>show(ref);$('#reset').onclick=()=>{defaults();ref=data(0);show(ref)};
new ResizeObserver(()=>graph()).observe($('.chart'));render();
function practice(p,j){
 const target=[0,Math.floor(out.length/2),out.length-1][j];
 let v=ins.map(([k,l,lo,hi])=>{let t=lo+(hi-lo)*(.08+.84*Math.random());return k==='N'?Math.round(t):+t.toPrecision(4)});
 let ys=solve(v),goal=ys[target];if(Math.abs(goal)<1e-8)return practice(p,j)
 p.innerHTML=`<h3>${j+1}. ${out[target][1]}</h3><p>${v.map((t,i)=>ins[i][0]+' = '+t+' '+u(ins[i][1])).join(' · ')}</p><label>Your result <input type="number" step="any" aria-label="Practice ${j+1} answer"></label><div class="actions"><button>Check</button><button>Show solution</button><button>New numbers</button></div><div role="status"></div><div class="steps" hidden></div>`;
 const [check,solution,reroll]=p.querySelectorAll('button'),field=p.querySelector('input'),msg=p.querySelector('[role=status]'),steps=p.querySelector('.steps');
 field.oninput=()=>msg.textContent='';
 check.onclick=()=>{msg.textContent=!field.value?'Enter a result first.':Math.abs(+field.value-goal)<=(.01+8*Number.EPSILON)*Math.abs(goal)?'Correct within 1%.':'Try again. Check the units and the first intermediate value.'};
 solution.onclick=()=>{steps.hidden=!steps.hidden;solution.textContent=steps.hidden?'Show solution':'Hide solution';steps.innerHTML=out.slice(0,target+1).map(([k,l,f,w],i)=>'<p><b>'+(i+1)+'. '+(typeof document==='undefined'?k:document.getElementById('law-'+k).innerHTML)+' ≈ '+Number(ys[i].toPrecision(4))+(u(l)?' '+u(l):'')+'.</b> '+w+'</p>').join('')};
 reroll.onclick=()=>{practice(p,j);p.querySelector("input").focus?.()}
}
for(let j=0;j<3;j++){let p=document.createElement('div');p.className='exercise';all('#problems .prob')[j].append(p);practice(p,j)}
$('#grade').onclick=()=>{let total=0;all('fieldset').forEach(f=>{let val=f.querySelector(':checked')?.value,ok=val===f.dataset.correct;total+=Number(ok);let fb=f.querySelector('.feedback');fb.hidden=false;fb.className='feedback '+(ok?'verdict':'caution');let status=fb.querySelector('strong.grade-status')
 if(!status){status=document.createElement('strong');status.className='grade-status';fb.prepend(status)}
 status.textContent=ok?'Correct. ':((val==null?'Unanswered. ':'Review. ')+'Answer '+(1+Number(f.dataset.correct))+'. ')});if(total===8)window.dispatchEvent(new Event('lesson-done'));window.dispatchEvent(new CustomEvent('study-result',{detail:{total:8,right:total,missed:all('fieldset').flatMap((f,i)=>f.querySelector(':checked')?.value===f.dataset.correct?[]:[i+1])}}));$('#score').textContent=total+' of 8 correct. Review each explanation above.'};
$('#quiz').addEventListener('change',event=>{
 if(!event.target.matches('input[type=radio]'))return
 event.target.closest('fieldset').querySelector('.feedback').hidden=true
 $('#score').textContent=''
})
$('#clear').onclick=()=>{all('fieldset input').forEach(r=>r.checked=false);all('.feedback').forEach(f=>f.hidden=true);$('#score').textContent='';$('#quiz').scrollIntoView()};
let worker=null,editor=$('#editor'),original=editor.value;
$('#restore').onclick=()=>replaceCode(original,'Original code restored.');
let previousCode=null;
function replaceCode(next,note){
 if(next!==editor.value){previousCode=editor.value;editor.value=next;$('#undoCode').hidden=false}
 $('#result').textContent=note
}
$('#undoCode').onclick=()=>{
 if(previousCode!=null)replaceCode(previousCode,'Previous code restored.')
};
$('#import').onclick=()=>{
 const cases=/^cases = \[\s*\[[\s\S]*?\]\s*,?\s*\]$/m;
 const loop=/zip\((?:'ABC'|\['Current'\]), cases\)/;
 if(!cases.test(editor.value)||!loop.test(editor.value)){
   $('#result').textContent='The cases block or loop has changed. Your edits are intact. Update the values manually or restore the original code.';return
 }
 const next=editor.value.replace(cases,'cases = ['+JSON.stringify(x)+']').replace(loop,"zip(['Current'], cases)");
 replaceCode(next,'Current inputs loaded. Run Python to calculate.')
};
function busy(flag){
 editor.readOnly=flag;
 for(const id of ['#restore','#import','#undoCode'])$(id).disabled=flag
}
function endPython(t){busy(false);if(worker)worker.terminate();worker=null;$('#run').textContent='Run Python';$('#result').textContent=t}
$('#run').onclick=()=>{if(location.protocol==='file:')return endPython('Serve the extracted folder over HTTP for in-browser Python, or run the downloaded .py file directly. See README.txt.');if(worker)return endPython('Execution stopped.');$('#result').textContent='Starting Python in this browser…';$('#run').textContent='Stop Python';busy(true);try{worker=new Worker('../fld/python-worker.js',{type:'module'})}catch(e){return endPython('Python unavailable. '+e.message)}worker.onerror=e=>endPython('Could not load Python. Serve the extracted site over HTTP or run the .py file directly. '+e.message);worker.onmessage=e=>endPython(e.data);worker.postMessage(editor.value)};
function hash(){let k=document.getElementById(location.hash.slice(1));if(k?.matches('details'))k.open=true;if(k)k.scrollIntoView()}
window.addEventListener('hashchange',hash);if(location.hash)window.addEventListener('load',()=>document.fonts.ready.then(hash),{once:true})

})();
