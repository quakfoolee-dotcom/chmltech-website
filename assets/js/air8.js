/* AI Readiness series Part 8 (source: content/articles/air/p8.py) */
(function(){
var root=document.getElementById('air8-tool'); if(!root) return;
function $(i){return document.getElementById('air8-'+i)}
var S=['fit','work','lead','risk'],N=['ben','lim','bo','br','do','dr'];
var EX={fit:'link',work:'low',lead:'yes',risk:'yes',ben:3033,lim:12,bo:24000,br:450,do:56000,dr:1300};
var text='',timer=0;
function money(v){var r=Math.round(v);return (r<0?'-':'')+'$'+Math.abs(r).toLocaleString('en-CA')}
function ok(i){var x=$(i).value.trim(),v=parseFloat(x);return x!==''&&isFinite(v)&&v>=0}
function el(t,s,c){var e=document.createElement(t);if(s)e.textContent=s;if(c)e.className=c;return e}
function cost(name,o,r,b,lim){var net=b-r,p=net>0?Math.round(o/net*10)/10:null,t=o+36*r,g=36*b-t;
 return {p:p,pass:p!==null&&p<=lim,s:name+': '+money(t)+' over three years. '+(g>=0?'Gain ':'Loss ')+money(Math.abs(g))+'. '+(p===null?'It never pays back.':'Payback '+(p>120?'over 10 years':p.toFixed(1)+' months')+(p<=lim?', within':', over')+' your limit.')}}
function draw(){
 $('msg').textContent='';var a={};S.forEach(function(i){a[i]=$(i).value});
 var any=N.some(function(i){return i!=='lim'&&$(i).value.trim()!==''});
 N.forEach(function(i){$(i).setAttribute('aria-invalid',$(i).value.trim()!==''&&!ok(i)?'true':'false')});
 var box=$('doc'),L=[];box.textContent='';
 function P(s,c){box.appendChild(el('p',s,c));L.push(s)}
 function U(h,x){if(!x.length)return;box.appendChild(el('p',h,'air8-h'));L.push('',h);var u=el('ul');x.forEach(function(s){u.appendChild(el('li',s));L.push('- '+s)});box.appendChild(u)}
 var miss=S.filter(function(i){return !a[i]}),m=null,b=null,c=[],head='',V=function(i){return +$(i).value},zero=ok('lim')&&V('lim')===0;
 function filled(i){return $(i).value.trim()!==''}
 function lab(i){return root.querySelector('label[for="air8-'+i+'"]').textContent}
 if(zero)$('lim').setAttribute('aria-invalid','true');
 var base=ok('ben')&&ok('lim')&&!zero&&V('ben')>0;
 function route(name,o,r){if(!filled(o)&&!filled(r))return null;if(!base||!ok(o)||!ok(r))return null;
  if(V(o)+V(r)===0){c.push(name+': enter at least one cost above zero.');return null}
  var x=cost(name,V(o),V(r),V('ben'),V('lim'));c.push(x.s);return x}
 b=route('Buy or configure','bo','br');m=route('Build','do','dr');
 var need=[];
 if(any){N.forEach(function(i){var pair={bo:'br',br:'bo','do':'dr',dr:'do'}[i];
   if(filled(i)?!ok(i):(i==='ben'||i==='lim'||filled(pair)))need.push(lab(i))});
  if(ok('ben')&&V('ben')===0)need.push(lab('ben'));if(zero)need.push(lab('lim'))}
 if(miss.length){head='Answer all four questions to see a route.';P(head,'ail-pol-h')}
 else{
  var R={look:['Look first','Compare three products on your own documents before you ask anyone to build. Start with your main software supplier.'],
   all:['Buy it','A product does the job and connects. You do not need a developer for this job.'],
   link:['Buy it, and pay a developer for the link','The product does the common work. Ask for a fixed price for the connection, and own that code.'],
   rules:['Buy or configure most of it, and build only your rules','Keep the rules in a small separate piece that you own, so that you can change the product around it.'],
   none:['Try configuring first; build only if the sums work','Nothing on the market fits, so a general tool you set up yourselves is the next stop. Custom code comes last.']}[a.fit];
  head=R[0];P(R[0],'ail-pol-h');
  if(b&&!b.pass&&a.fit!=='look'){var w='But not yet: on your numbers '+(a.fit==='none'?'configuring':'this route')+(b.p===null?' never pays back':' takes longer to pay back than your limit')+'. Lower the cost, shrink the job, or leave it for now.';head+='. '+w;P(w,'air8-warn')}
  P(R[1]);
  var dev=a.fit!=='look'&&a.fit!=='all',who=[],doit=[];
  if(a.work==='high')who.push('Your other projects may justify an employee. Compare a full year of pay with the total benefit of all of them. Do not hire for this job alone.');
  else if(dev&&a.work==='mid')who.push('Give this job a fixed price. For the other work, agree a set number of days a month with a freelancer or agency. It is not enough for an employee.');
  else if(dev)who.push('Use a freelancer, an agency or your IT provider for one fixed-price job. One project does not fill a job.');
  if(a.fit==='none'&&m)who.push(m.pass?'On your numbers a build pays back within your limit. Get two quotes that include three years of upkeep.':'On your numbers a build does not pay back within your limit. Shrink the job, or wait for a product.');
  U('Who does the work',who);
  if(a.lead==='no')doit.push('Name one person here who will run it. Do not sign with anyone until you have.');
  if(a.fit!=='look'){
   doit.push('Test it on your own documents first, with personal details and prices covered.');
   if(dev)doit.push('Get copyright assigned to the company in a signed contract, and open all accounts in the company\u2019s name.','Before the last payment, have a second developer sign in, set up a copy and restore a backup.');
   doit.push('Check that you can export your data and settings, and how much notice you must give to leave.');
   if(a.risk==='yes')doit.push(dev?'It touches orders, money or personal data: work on a test copy, and have a second qualified developer review the code, above all any written by AI.':'It touches orders, money or personal data: trial it on a test copy, and keep a person approving each item.');
  }
  U('Before you sign',doit);
 }
 if(need.length)c.push('Check these boxes: '+need.join('; ')+'. Each needs a number of 0 or more. The benefit and the payback limit must be above zero.');
 U('Your numbers',c);
 clearTimeout(timer);timer=setTimeout(function(){$('say').textContent=(head+' '+c.join(' ')).trim()},800);
 text='BUY OR BUILD\n'+L.join('\n');
}
function load(own){S.concat(N).forEach(function(i){$(i).value=own?(i==='lim'?12:''):EX[i]});
 [['ex',!own],['own',own]].forEach(function(b){$(b[0]).classList.toggle('on',b[1]);$(b[0]).setAttribute('aria-pressed',b[1])});draw();if(own)$('fit').focus()}
function changed(){['ex','own'].forEach(function(b){$(b).classList.remove('on');$(b).setAttribute('aria-pressed','false')});draw()}
S.forEach(function(i){$(i).addEventListener('change',changed)});N.forEach(function(i){$(i).addEventListener('input',changed)});
$('ex').addEventListener('click',function(){load(false)});$('own').addEventListener('click',function(){load(true)});
$('copy').addEventListener('click',function(){var m=$('msg');
 function pick(){var r=document.createRange(),w=window.getSelection();r.selectNodeContents($('doc'));w.removeAllRanges();w.addRange(r);var k=false;try{k=document.execCommand('copy')}catch(e){}m.textContent=k?'Copied.':'Selected. Press Ctrl+C or Command+C to copy.'}
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(text).then(function(){m.textContent='Copied.'},pick);else pick()});
load(false);
})();
