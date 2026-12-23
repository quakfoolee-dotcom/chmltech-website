/* AI Readiness series Part 3 (source: content/articles/air/p3.py) */
(function(){
var $=function(i){return document.getElementById('air3-'+i)}; if(!$('calc')) return;
var EX=[['Emailed POs typed into the ERP',260,12,4,220],['Quote requests worked up by hand',120,50,0,0],['Supplier invoices keyed by hand',380,9,0,0]];
var F=[['Handoff','text'],['Number a month','number',1000000],['Minutes each','number',10000],['Error rate (%)','number',100],['Cost per error ($)','number',1000000]];
var NOTE='Example figures. Quote and invoice minutes are total work time, so only part of them is retyping. Their error rates have not been measured, so they are entered as 0.';
var data,example=true,MAX=20;
function el(t,c,s){var e=document.createElement(t);if(c)e.className=c;if(s!=null)e.textContent=s;return e}
function num(v,mx){v=parseFloat(v);return isFinite(v)&&v>0?Math.min(v,mx):0}
function money(v){return '$'+Math.round(v).toLocaleString('en-CA')}
function hrs(v){return v.toLocaleString('en-CA',{minimumFractionDigits:1,maximumFractionDigits:1})}
function calc(){var rate=num($('rate').value,1000);
 return data.map(function(r,i){var n=num(r[1],1e6),h=n*num(r[2],1e4)/60,l=h*rate,e=n*num(r[3],100)/100*num(r[4],1e6);
  return {name:String(r[0]).trim()||'Handoff '+(i+1),n:n,m:num(r[2],1e4),p:num(r[3],100),c:num(r[4],1e6),h:h,l:l,e:e,t:l+e,used:!!String(r[0]).trim()||n>0}})
  .filter(function(r){return r.used}).sort(function(a,b){return b.t-a.t})}
function flags(){var w=[];[['rate',1000,'Hourly cost']].concat(data.reduce(function(a,_,i){return a.concat(F.slice(1).map(function(f,j){return ['r'+i+'-'+(j+1),f[2],f[0]]}))},[])).forEach(function(q){var e=$(q[0]);if(!e)return;var x=parseFloat(e.value),b=e.value!==''&&(!(x>=0)||x>q[1]);e.setAttribute('aria-invalid',b?'true':'false');if(b)w.push(q[2]+' must be 0 to '+q[1].toLocaleString('en-CA')+'. We used '+num(x,q[1]).toLocaleString('en-CA')+'.')});return w}
function show(){var R=calc(),H=0,T=0,out=$('out');out.textContent='';
 R.forEach(function(r,i){H+=r.h;T+=r.t;var tr=el('tr');[i+1,r.name,hrs(r.h),money(r.l),money(r.e),money(r.t)].forEach(function(v){tr.appendChild(el('td','',v))});out.appendChild(tr)});
 if(!R.length){var tr=el('tr'),td=el('td','','Enter a handoff above to see it ranked here.');td.colSpan=6;tr.appendChild(td);out.appendChild(tr)}
 $('h').textContent=hrs(H);$('m').textContent=money(T);$('y').textContent=money(T*12);
 $('top').textContent=T>0?'Most costly: '+R[0].name+', '+money(R[0].t)+' a month ('+Math.round(R[0].t/T*100)+'% of the total).':'';
 $('csv').disabled=!R.length;$('msg').textContent='';var w=flags();if(w.length)$('top').textContent=w[0]+' '+$('top').textContent}
function rows(){var box=$('rows');box.textContent='';
 data.forEach(function(r,i){var d=el('div','a3-row');d.setAttribute('role','group');d.setAttribute('aria-label','Handoff '+(i+1));
  F.forEach(function(f,j){var l=el('label',j?'':'a3-nm'),p=el('input');l.appendChild(el('span','',f[0]));p.type=f[1];p.id='air3-r'+i+'-'+j;
   if(j){p.min=0;p.max=f[2];p.step='any';p.inputMode='decimal'}else{p.maxLength=80;p.placeholder='From what, into what'}
   p.value=r[j];p.addEventListener('input',function(){data[i][j]=p.value;mark(false);show()});l.appendChild(p);d.appendChild(l)});
  var b=el('button','a3-del','Remove');b.type='button';b.setAttribute('aria-label','Remove handoff '+(i+1));
  b.addEventListener('click',function(){data.splice(i,1);if(!data.length)data=[blank()];mark(false);rows();show();$('r'+Math.min(i,data.length-1)+'-0').focus()});d.appendChild(b);box.appendChild(d)});
 $('add').disabled=data.length>=MAX}
function blank(){return ['','','','','']}
function mark(on){example=on;$('ex').classList.toggle('on',on);$('ex').setAttribute('aria-pressed',on);$('own').classList.toggle('on',!on);$('own').setAttribute('aria-pressed',!on);$('note').textContent=on?NOTE:'Use total minutes only if you cannot separate the retyping. Leave the error boxes at 0 if you have not measured them.'}
function load(){data=EX.map(function(r){return r.slice()});$('rate').value=38;mark(true);rows();show()}
$('ex').addEventListener('click',load);
$('own').addEventListener('click',function(){data=[blank(),blank(),blank()];mark(false);rows();show();$('r0-0').focus()});
$('add').addEventListener('click',function(){data.push(blank());mark(false);rows();show();$('r'+(data.length-1)+'-0').focus()});
$('rate').addEventListener('input',function(){mark(false);show()});
function q(v){v=String(v);if(/^[=+\-@\t\r]/.test(v))v="'"+v;return '"'+v.replace(/"/g,'""')+'"'}
$('csv').addEventListener('click',function(){var rate=num($('rate').value,1000),R=calc();if(!R.length)return;
 var L=[['Rank','Handoff','Number a month','Minutes each','Error rate (%)','Cost per error ($)','Hourly cost ($)','Hours a month','Labour a month ($)','Errors a month ($)','Total a month ($)']];
 R.forEach(function(r,i){L.push([i+1,r.name,r.n,r.m,r.p,r.c,rate,r.h.toFixed(1),r.l.toFixed(2),r.e.toFixed(2),r.t.toFixed(2)])});
 var u=URL.createObjectURL(new Blob(['\ufeff'+L.map(function(x){return x.map(q).join(',')}).join('\r\n')],{type:'text/csv;charset=utf-8'})),a=el('a');
 a.href=u;a.download='handoff-costs.csv';document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u)},1000);$('msg').textContent='File created.'});
load();
})();
