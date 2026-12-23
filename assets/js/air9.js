/* AI Readiness series Part 9 (source: content/articles/air/p9.py) */
(function(){
var root=document.getElementById('air9-tool'); if(!root) return;
function $(i){return document.getElementById('air9-'+i)}
var NUM=['n','m0','m1','rate','use','e0','e1','ec','run','one','ceil','lim'], TXT=['co','uc','goal','ppl','fix','sys','must','no','dec','next'];
var EX={n:260,m0:12,m1:4,rate:38,use:100,e0:4,e1:1,ec:220,run:450,one:24000,ceil:40000,lim:12,
 co:'Alderlight Fixtures (fictional example)',uc:'Order entry from emailed POs. AI drafts the order; a person checks and releases every one.',
 goal:'Cut orders with an entry error from 4% to 1%; free time to answer quotes within 1 business day.',ppl:'Dana (owner); operations manager.',
 fix:'Merge duplicate items and customers on recent orders; agree how to handle changes and missing prices.',
 sys:'Connect Microsoft 365 and the ERP. Leave the other eight alone.',must:'PO shown beside the draft; doubtful fields marked; released through the ERP import; full log.',
 no:'Release without a person; unmarked guesses; retyping into the ERP; no test on our own POs.',dec:'End of May 2027. Dana decides go, fix or stop.',
 next:'Quote drafting, after quote outcomes and the price sheet are fixed. Then supplier invoice capture.'};
function g(i){var e=$(i),v=parseFloat(e.value);if(!isFinite(v)||v<0)v=0;if(e.max&&v>+e.max)v=+e.max;return v}
function okv(i){var e=$(i),x=e.value.trim(),v=parseFloat(x);return x!==''&&isFinite(v)&&v>=0&&(!e.max||v<=+e.max)}
function lab(i){var l=root.querySelector('label[for="air9-'+i+'"]');return l?l.firstChild.textContent.trim().toLowerCase():i}
function money(v){var r=Math.round(v);return (r<0?'-':'')+'$'+Math.abs(r).toLocaleString('en-CA')}
function mon(p){return p===null?'None':p>120?'Over 10 years':p.toFixed(1)+' months'}
function pay(one,net){return net>0?one/net:null}
function kpi(i,v,s,c){var k=$('k-'+i);k.className='kpi '+(c||'');k.children[1].textContent=v;k.children[2].textContent=s||''}
function t(i){return $(i).value.trim().replace(/\s+/g,' ')||'(to fill in)'}
function draw(){
 $('msg').textContent='';
 var n=g('n'),hrs=n*(g('m0')-g('m1'))/60,time=hrs*g('rate')*(hrs>0?g('use')/100:1),err=n*(g('e0')-g('e1'))/100*g('ec'),
  ben=time+err,run=g('run'),one=g('one'),net=ben-run,y1=one+12*run,ceil=g('ceil'),lim=g('lim'),
  p=pay(one,net),pe=pay(one,err-run),ph=pay(one,ben/2-run),bad=NUM.filter(function(i){return !okv(i)}),ready=!bad.length&&n>0&&one+run>0&&lim>0&&ceil>0,over=y1>ceil,rd=function(q){return Math.round(q*10)/10},late=p===null||rd(p)>lim,v,c;
 NUM.forEach(function(i){$(i).setAttribute('aria-invalid',$(i).value.trim()!==''&&!okv(i)?'true':'false')});
 function col(q,l){return q===null||rd(q)>l?'bad':'good'}
 if(!ready){['ben','net','pay','y1','err','half'].forEach(function(k){kpi(k,'–','')});
  v=bad.length?'No result yet. Check these boxes: '+bad.map(lab).join('; ')+'. Each needs a number of 0 or more, and shares cannot pass 100%. Type 0 only if it really is zero.':'The monthly count, the costs, the ceiling and the payback limit must be above zero.';c='';}
 else{
  kpi('ben',money(ben),money(time)+' time + '+money(err)+' errors');kpi('net',money(net),'after '+money(run)+' running cost',net>0?'good':'bad');
  kpi('pay',mon(p),'limit '+lim+' months',col(p,lim));kpi('y1',money(y1),'ceiling '+money(ceil),over?'bad':'good');
  kpi('err',mon(pe),'if no saved hour is used; limit '+2*lim,col(pe,2*lim));kpi('half',mon(ph),'if all goes half as well; limit '+2*lim,col(ph,2*lim));
  if(over&&late){v='Not yet. It is over the ceiling and '+(p===null?'never pays back':'too slow to pay back')+'. Shrink it or choose another use case.';c='bad'}
  else if(over){v='Over the ceiling by '+money(y1-ceil)+'. Cut the scope or the price before you go on.';c='bad'}
  else if(late){v=p===null?'No payback: the benefit does not cover the running cost.':'Too slow: '+mon(p)+' against your limit of '+lim+'. Cut the one-off cost to '+money(lim*net)+' or less, or find more benefit.';c='bad'}
  else if(col(pe,2*lim)==='bad'||col(ph,2*lim)==='bad'){v='Passes on plan, but weak if things go badly: a hard case '+(pe===null||ph===null?'never pays back':'takes over '+(2*lim)+' months, twice your limit')+'. Agree where the saved hours go before you spend.';c='mid'}
  else{v='Passes your ceiling and payback limit. Both hard cases stay within '+(2*lim)+' months, twice your limit. Next: test on your own documents.';c='good'}
 }
 $('v').textContent=v;$('v').className='air9-v '+c;
 var L=['AI READINESS PLAN','Company: '+t('co'),'','1. Goal: '+t('goal'),'2. Use case: '+t('uc'),'3. People: '+t('ppl')];
 function z(i){return okv(i)?String(g(i)):'(to fill in)'}
 L.push('4. Starting point: '+z('n')+' a month at '+z('m0')+' minutes each; '+z('e0')+'% with an error');
 L.push('5. Target: '+z('m1')+' minutes each; '+z('e1')+'% with an error');
 L.push('6. Fix first: '+t('fix'),'7. Systems: '+t('sys'));
 if(ready){L.push('8. Money: one-off '+money(one)+'; running '+money(run)+' a month; first year '+money(y1)+' against a ceiling of '+money(ceil));
  L.push('   Benefit '+money(ben)+' a month with '+g('use')+'% of saved hours used; net '+money(net)+'; payback '+mon(p).toLowerCase()+' (limit '+lim+')');
  L.push('   Hard cases: errors only '+mon(pe).toLowerCase()+'; half the benefit '+mon(ph).toLowerCase());L.push('   Check: '+v);}
 else L.push('8. Money: (to fill in)');
 L.push('9. Must have: '+t('must'),'   Will not accept: '+t('no'));
 L.push('10. Steps: days 1 to 30 test and connect; days 31 to 60 run side by side; days 61 to 90 use it, check everything and measure');
 L.push('11. Decision: '+t('dec'),'12. After that: '+t('next'));
 $('plan').textContent=L.join('\n');
}
function load(own){NUM.concat(TXT).forEach(function(i){$(i).value=own?(i==='use'?50:i==='lim'?12:''):EX[i]});
 [['ex',!own],['own',own]].forEach(function(b){$(b[0]).classList.toggle('on',b[1]);$(b[0]).setAttribute('aria-pressed',b[1])});draw();if(own)$('n').focus()}
root.addEventListener('input',function(){['ex','own'].forEach(function(b){$(b).classList.remove('on');$(b).setAttribute('aria-pressed','false')});draw()});
$('ex').addEventListener('click',function(){load(false)});$('own').addEventListener('click',function(){load(true)});
$('copy').addEventListener('click',function(){var m=$('msg'),s=$('plan').textContent;
 function pick(){var r=document.createRange(),w=window.getSelection();r.selectNodeContents($('plan'));w.removeAllRanges();w.addRange(r);var ok=false;try{ok=document.execCommand('copy')}catch(e){}
  m.textContent=ok?'Copied.':'Selected. Press Ctrl+C or Command+C to copy.'}
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(s).then(function(){m.textContent='Copied.'},pick);else pick()});
load(false);
})();
