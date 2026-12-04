/* AI Leadership series Part 8: interactive figure (source: content/articles/ail/p8.py, written by ail_articles.py). */
(function(){
var box=document.getElementById('ail8-dash'); if(!box) return;
var P={q:{m:[['Hours from request to quote sent','lower',48,4,3],['Quote win rate (%)','higher',22,25,26],['Minutes of work per quote','lower',25,13,12],['Pricing errors per 100 quotes','lower',3,2,2]],use:90,bud:650,cost:700},
 o:{m:[['Minutes of desk time per order','lower',8,3,4],['Order-line errors per 100 lines','lower',1.6,0.8,1.1],['Orders released same day (%)','higher',70,90,85],['','lower',0,0,0]],use:60,bud:660,cost:720},
 e:{m:[['Hours saved per person per week','higher',0,2,0.3],['Staff using it weekly (%)','higher',0,70,25],['','higher',0,0,0],['','higher',0,0,0]],use:25,bud:400,cost:400}};
var cur=null;
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function load(k){cur=JSON.parse(JSON.stringify(P[k]));
 document.getElementById('ds_rows').innerHTML=cur.m.map(function(r,i){return '<tr><td><input type="text" data-i="'+i+'" data-j="0" maxlength="60" placeholder="Measure '+(i+1)+' (optional)" aria-label="Measure '+(i+1)+' name"></td><td><select data-i="'+i+'" data-j="1" aria-label="Measure '+(i+1)+' direction"><option value="lower">Lower</option><option value="higher">Higher</option></select></td>'+[2,3,4].map(function(j){return '<td><input type="number" step="any" data-i="'+i+'" data-j="'+j+'" aria-label="Measure '+(i+1)+' '+['','','baseline','target','actual'][j]+'"></td>'}).join('')+'<td class="ds-p" id="ds_p'+i+'"></td></tr>'}).join('');
 box.querySelectorAll('#ds_rows [data-i]').forEach(function(e){e.value=cur.m[+e.dataset.i][+e.dataset.j]});
 document.getElementById('ds_use').value=cur.use;document.getElementById('ds_bud').value=cur.bud;document.getElementById('ds_cost').value=cur.cost;calc()}
function filled(r){return [2,3,4].every(function(j){return r[j]!==''&&r[j]!==null&&!isNaN(+r[j])})}
function prog(r){var b=+r[2],t=+r[3],a=+r[4];if(t===b)return r[1]==='lower'?(a<=t?1:0):(a>=t?1:0);return (a-b)/(t-b)}
function calc(){var ps=[];cur.m.forEach(function(r,i){var c=document.getElementById('ds_p'+i);if(!String(r[0]).trim()){c.innerHTML='';return}if(!filled(r)){c.innerHTML='<span class="ds-tag mid">Enter numbers</span>';return}var p=prog(r);ps.push(p);
  var cl=p>=1?'good':p>=0.6?'mid':'bad',lab=p>=1?'Target met':p>=0.6?'Close':p>0?'Behind':'No progress';
  c.innerHTML='<span class="ds-tag '+cl+'">'+lab+'</span><span class="ds-pc">'+Math.round(Math.max(0,Math.min(p,1.5))*100)+'%</span>'});
 var use=Math.max(0,Math.min(100,+document.getElementById('ds_use').value||0)),bud=Math.max(0,+document.getElementById('ds_bud').value||0),cost=Math.max(0,+document.getElementById('ds_cost').value||0);
 var out=document.getElementById('ds_res');if(!ps.length){out.innerHTML='<p class="muted">Name at least one measure and enter its baseline, target and actual.</p>';return}
 var avg=ps.reduce(function(a,b){return a+Math.max(0,Math.min(b,1))},0)/ps.length,allMet=ps.every(function(p){return p>=1}),costOk=bud>0?cost<=bud*1.1:cost===0;
 var d,why=[];
 if(allMet&&use>=70&&costOk){d=['good','Scale'];why.push('every measure has reached its target','use is '+use+'%',bud>0?'cost is within 10% of budget':'there is no running cost')}
 else if(avg>=0.5){d=['mid','Fix'];
  var weak=[];cur.m.forEach(function(r,i){if(String(r[0]).trim()&&filled(r)&&prog(r)<1)weak.push(r[0])});
  if(weak.length)why.push('still short on: '+weak.join(', '));if(use<70)why.push('use is only '+use+'%; find out why people are not using it');if(!costOk)why.push(bud>0?'cost is '+Math.round((cost/bud-1)*100)+'% over budget':'there is no budget set for the running cost');
  if(allMet&&!why.length)why.push('results are there; confirm use and cost');why.push('change one thing and review again in about 45 days')}
 else {d=['bad','Stop'];why.push('the measures have moved only '+Math.round(avg*100)+'% of the way to target','record what you learned and free the budget for the next use case')}
 out.innerHTML='<div class="ail-score '+d[0]+'"><span class="sv">'+d[1]+'</span><span>'+why.map(esc).join('; ')+'.</span></div>'}
box.addEventListener('input',function(e){var t=e.target;if(t.dataset&&t.dataset.i!==undefined){var j=+t.dataset.j;cur.m[+t.dataset.i][j]=j===0||j===1?t.value:t.value}calc()});
box.addEventListener('change',function(e){var t=e.target;if(t.tagName==='SELECT'){cur.m[+t.dataset.i][1]=t.value;calc()}});
box.querySelectorAll('[data-ds]').forEach(function(b){b.addEventListener('click',function(){box.querySelectorAll('[data-ds]').forEach(function(x){x.classList.toggle('on',x===b)});load(b.dataset.ds)})});
load('q');
})();
