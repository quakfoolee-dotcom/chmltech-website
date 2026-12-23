/* AI Readiness series Part 6 (source: content/articles/air/p6.py) */
(function(){
var CR=[["Fits a business priority", "No link to any priority on the owner's list", "Helps a priority indirectly", "Moves the number in a priority directly"], ["Size of saving", "Task uses under 10 hours a month", "About 30 hours a month", "80 hours a month or more"], ["Result can be measured", "Nobody could say later if it worked", "Someone must start counting first", "Already counted, or quick to count"], ["Data ready", "Not recorded anywhere", "Exists, with gaps you can name", "Sampled, and good enough for this use"], ["Systems can connect", "No export, import or connection", "File export and import, some manual steps", "A documented connection you have tested"], ["Process is steady", "Everyone does it differently", "Main steps agreed, exceptions common", "Written down, followed, few exceptions"], ["Risk can be controlled", "A mistake does harm before anyone sees it", "A person can catch mistakes, with skill and time", "Mistakes are easy to spot and undo"], ["Owner and skills", "Nobody will own it", "Named owner, short on time or skills", "Named owner with time, skills and interest"]],W0=[40, 35, 25, 30, 20, 20, 15, 15],EX=[["Order entry from emailed POs", [5, 4, 5, 4, 3, 5, 4, 4]], ["Quote drafting from past quotes", [5, 5, 4, 3, 3, 2, 3, 4]], ["Supplier invoice capture", [2, 4, 5, 4, 4, 4, 4, 4]], ["Product and install-guide assistant", [3, 3, 2, 4, 4, 4, 3, 3]], ["Component demand forecast", [3, 4, 3, 2, 3, 3, 4, 2]], ["Warranty email sorting", [2, 2, 3, 4, 4, 3, 4, 3]], ["Powder-coat inspection camera", [2, 2, 3, 1, 1, 3, 4, 2]], ["Website chatbot", [2, 1, 2, 3, 3, 2, 2, 2]]];
var $=function(i){return document.getElementById('air6-'+i)}; if(!$('tool')) return;
var GATE=[[3,2],[4,2],[6,3],[7,2]], data, W=W0.slice(), G={}, cur=0, MAX=12;
GATE.forEach(function(g){G[g[0]]=g[1]});
function mk(t,a,s){var e=document.createElement(t);for(var k in a||{})e.setAttribute(k,a[k]);if(s!=null)e.textContent=s;return e}
function copy(){return EX.map(function(r){return {n:r[0],s:r[1].slice()}})}
function nm(r,i){return r.n.trim()||'Use case '+(i+1)}
/* whole-number arithmetic throughout, so 4.325 rounds up to 4.33 */
function r2(num,den){var q=Math.floor((200*num+den)/(2*den));return Math.floor(q/100)+'.'+('0'+q%100).slice(-2)}
function wts(){var v=W.slice(0,3),f=W.slice(3),sum=function(a){return a.reduce(function(x,y){return x+y},0)};
 if(!sum(v))v=[1,1,1]; if(!sum(f))f=[1,1,1,1,1]; return {w:v.concat(f),V:sum(v),F:sum(f)}}
function num(p,b,k){return b*p.v*k.F+(100-b)*p.f*k.V}
function parts(r,k){var v=0,f=0;r.s.forEach(function(x,i){if(i<3)v+=x*k.w[i];else f+=x*k.w[i]});return {v:v,f:f}}
function calc(b){var k=wts(),D=100*k.V*k.F;
 var L=data.map(function(r,i){var p=parts(r,k),st=GATE.filter(function(g){return G[g[0]]&&r.s[g[0]]<G[g[0]]}).map(function(g){return CR[g[0]][0].toLowerCase()});
  return {i:i,n:nm(r,i),p:p,t:num(p,b,k),stop:st}});
 L.sort(function(a,c){return (a.stop.length?1:0)-(c.stop.length?1:0)||c.t-a.t||a.i-c.i});
 var step=0;k.w.forEach(function(w,i){step=Math.max(step,i<3?b*w*k.F:(100-b)*w*k.V)});
 return {L:L,k:k,D:D,step:step}}
function ranks(L){var out=[];L.forEach(function(x,i){if(x.stop.length){out.push('–');return}
 var first=i;while(first>0&&L[first-1].t===x.t)first--;var tie=(i>first)||(L[i+1]&&!L[i+1].stop.length&&L[i+1].t===x.t);out.push((first+1)+(tie?'=':''))});return out}
function draw(){var b=+$('b').value,c=calc(b),L=c.L,k=c.k,rk=ranks(L),body=$('rows');
 $('b-o').textContent=b+'% value, '+(100-b)+'% feasibility';body.textContent='';
 L.forEach(function(x,i){var tr=mk('tr',x.stop.length?{'class':'stop'}:{}),td=mk('td');
  tr.appendChild(mk('td',{'class':'rk'},rk[i]));td.appendChild(mk('span',{'class':'nm'},x.n));
  var bar=mk('span',{'class':'bar','aria-hidden':'true'}),fill=mk('span');fill.style.width=(x.t/c.D/5*100).toFixed(1)+'%';bar.appendChild(fill);td.appendChild(bar);
  var note=x.stop.length?'Stopped by gate: '+x.stop.join(', '):(i>0&&L[i-1].t-x.t<=c.step)?(L[i-1].t===x.t?'Tied with the one above':'Too close to the one above to call'):'';
  if(note)td.appendChild(mk('span',{'class':'nt'},note));tr.appendChild(td);
  tr.appendChild(mk('td',{},r2(x.p.v,k.V)));tr.appendChild(mk('td',{},r2(x.p.f,k.F)));tr.appendChild(mk('td',{'class':'tt'},r2(x.t,c.D)));body.appendChild(tr)});
 msg(b,c);shares(k)}
function msg(b,c){var m=$('msg'),live=c.L.filter(function(x){return !x.stop.length});m.textContent='';
 if(!live.length){m.appendChild(mk('p',{},'Every use case is stopped by a gate. Fix the weakest scores first, or look for other candidates.'));return}
 if(live.length>1&&live[0].t===live[1].t){m.appendChild(mk('p',{},'First place is a tie at these settings. Use a tie-break question, not another decimal.'))}
 else{var top=live[0],lo=b,hi=b,ok=function(q){var t=num(top.p,q,c.k);return live.every(function(x){return num(x.p,q,c.k)<=t})};
  while(lo>0&&ok(lo-1))lo--;while(hi<100&&ok(hi+1))hi++;
  var p=mk('p');p.appendChild(mk('b',{},top.n));p.appendChild(document.createTextNode(live.length<2?' is the only use case that passes the gates.':lo===0&&hi===100?' stays first at any blend of value and feasibility.':' stays first, or tied for first, while value carries '+lo+'% to '+hi+'% of the weight.'));m.appendChild(p)}
 m.appendChild(mk('p',{},'One point on one criterion can move a total by up to '+r2(c.step,c.D)+' here. Treat gaps of that size or less as ties.'))}
function shares(k){W.forEach(function(w,i){var s=k.w[i]/(i<3?k.V:k.F)*100,t=Math.round(s)+'%';$('w'+i+'-o').textContent=t;$('w'+i).value=w;$('w'+i).setAttribute('aria-valuetext',t+' of '+(i<3?'value':'feasibility'))})}
function pick(){var p=$('pick');p.textContent='';data.forEach(function(r,i){p.appendChild(mk('option',{value:i},nm(r,i)))});p.value=cur}
function desc(i){var v=data[cur].s[i],a=CR[i];$('d'+i).textContent=v===1?a[1]:v===3?a[2]:v===5?a[3]:v===2?'Between 1 and 3 (3: '+a[2].charAt(0).toLowerCase()+a[2].slice(1)+')':'Between 3 and 5 (5: '+a[3].charAt(0).toLowerCase()+a[3].slice(1)+')'}
function form(){$('name').value=data[cur].n;CR.forEach(function(c,i){$('s'+i).value=data[cur].s[i];desc(i)});$('del').disabled=data.length<2;$('add').disabled=data.length>=MAX}
function all(){pick();form();draw()}
CR.forEach(function(c,i){
 if(i===0||i===3){$('scores').appendChild(mk('p',{'class':'air6-g'},i?'Feasibility':'Value'));$('weights').appendChild(mk('p',{'class':'air6-g'},i?'Feasibility':'Value'))}
 var d=mk('div',{'class':'air6-sc'}),l=mk('label',{'for':'air6-s'+i},c[0]),s=mk('select',{id:'air6-s'+i,'aria-describedby':'air6-d'+i});
 for(var q=1;q<=5;q++)s.appendChild(mk('option',{value:q},q));d.appendChild(l);d.appendChild(s);d.appendChild(mk('span',{id:'air6-d'+i}));$('scores').appendChild(d);
 s.addEventListener('change',function(){data[cur].s[i]=+s.value;desc(i);draw()});
 var w=mk('div',{'class':'sl'});w.appendChild(mk('label',{'for':'air6-w'+i},c[0]));var r=mk('input',{type:'range',id:'air6-w'+i,min:0,max:100,step:5});w.appendChild(r);w.appendChild(mk('output',{id:'air6-w'+i+'-o','for':'air6-w'+i}));$('weights').appendChild(w);
 r.addEventListener('input',function(){W[i]=+r.value;draw()})});
GATE.forEach(function(g){var i=g[0],d=mk('div',{'class':'air6-gt'}),s=mk('select',{id:'air6-g'+i});d.appendChild(mk('label',{'for':'air6-g'+i},CR[i][0]));
 [[0,'No gate'],[2,'At least 2'],[3,'At least 3'],[4,'At least 4']].forEach(function(o){s.appendChild(mk('option',{value:o[0]},o[1]))});s.value=g[1];d.appendChild(s);$('gates').appendChild(d);
 s.addEventListener('change',function(){G[i]=+s.value;draw()})});
function reset(){W=W0.slice();$('b').value=50}
function load(ex){data=ex?copy():[0,1,2].map(function(){return {n:'',s:[3,3,3,3,3,3,3,3]}});cur=0;reset();GATE.forEach(function(g){G[g[0]]=g[1];$('g'+g[0]).value=g[1]});
 preset(ex?'ex':'own');all()}
function preset(k){['ex','own'].forEach(function(i){$(i).classList.toggle('on',i===k);$(i).setAttribute('aria-pressed',i===k)})}
['scores','weights','gates'].forEach(function(i){$(i).addEventListener('input',function(){preset('')})});$('name').addEventListener('input',function(){preset('')});
$('b').addEventListener('input',draw);
$('pick').addEventListener('change',function(){cur=+this.value;form()});
$('name').addEventListener('input',function(){data[cur].n=this.value;pick();draw()});
$('add').addEventListener('click',function(){if(data.length>=MAX)return;data.push({n:'',s:[3,3,3,3,3,3,3,3]});cur=data.length-1;all();$('name').focus()});
$('del').addEventListener('click',function(){if(data.length<2)return;data.splice(cur,1);cur=Math.min(cur,data.length-1);all();$('pick').focus()});
$('eq').addEventListener('click',function(){W=W0.map(function(){return 20});draw()});
$('rs').addEventListener('click',function(){reset();draw()});
$('ex').addEventListener('click',function(){load(true)});
$('own').addEventListener('click',function(){load(false);$('name').focus()});
$('csv').addEventListener('click',function(){var b=+$('b').value,c=calc(b),k=c.k,rk=ranks(c.L);
 function q(s){s=String(s);if(/^\s*[=+\-@\t]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"'}
 var R=[['Rank','Use case'].concat(CR.map(function(x){return x[0]}),['Value','Feasibility','Total','Stopped by gate'])];
 c.L.forEach(function(x,i){R.push([rk[i]==='–'?'stopped':rk[i],x.n].concat(data[x.i].s,[r2(x.p.v,k.V),r2(x.p.f,k.F),r2(x.t,c.D),x.stop.join('; ')]))});
 R.push(['','Weight within its half, %'].concat(k.w.map(function(w,i){return (w/(i<3?k.V:k.F)*100).toFixed(1)}),[b,100-b,'','']));
 R.push(['','Minimum gate'].concat(CR.map(function(x,i){return G[i]||''}),['','','','']));
 var u=URL.createObjectURL(new Blob(['\ufeff'+R.map(function(r){return r.map(q).join(',')}).join('\r\n')],{type:'text/csv;charset=utf-8'})),a=mk('a',{href:u,download:'ai-use-case-scores.csv'});
 document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u)},1000);$('csv-ok').textContent='Saved to your downloads folder'});
load(true);
})();
