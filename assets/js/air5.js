/* AI Readiness series Part 5 (source: content/articles/air/p5.py) */
(function(){
var EX={"name": "Order entry from emailed POs", "owner": "Operations manager", "pain": "Customers email purchase orders in their own layouts, and we type every line into the ERP by hand.", "prio": "Cut sales orders with an entry error from 4% to 1%", "vol": "260", "min": "12", "rate": "38", "err": "4", "fix": "220", "src": "Order count from the ERP, minutes timed at the order desk (known). $220 is the controller's estimate (guess).", "will": "Read the emailed PO, match customer and items, and prepare a draft order with doubtful lines marked.", "wont": "Release an order, change a price or send anything to the customer.", "chk": "The order desk compares every draft with the PO, then releases it.", "need": "Past POs with the orders they became, the item list, the customer list, and a way to load a released order into the ERP.", "first": "Ask the largest customers to use one order form.", "meas": "Minutes per order and share of orders with an error, for a month before and after.", "open": "Can the ERP import an order from a file? (IT provider) How many of the last 50 POs were scans or photos? (Order desk)"};
var box=document.getElementById('air5-tool'); if(!box) return;
var KEYS=Object.keys(EX), TXT='';
function g(k){return document.getElementById('air5-'+k)}
function v(k){return g(k).value.trim()}
function num(k){var s=v(k),n=parseFloat(s);return s===''||!isFinite(n)||n<0?null:n}
function fmt(n,d){return n.toLocaleString('en-CA',{maximumFractionDigits:d==null?1:d})}
function money(n){return '$'+fmt(n,0)}
function size(){var a=[],vol=num('vol'),m=num('min'),r=num('rate'),e=num('err'),x=num('fix');
 if(vol!=null&&m!=null){var h=vol*m/60;a.push(fmt(vol)+' times a month × '+fmt(m)+' min = '+fmt(h)+' hours a month'+(r!=null?', about '+money(h*r)+' of staff time':''))}
 if(vol!=null&&e!=null&&e<=100){var k=vol*e/100;a.push(fmt(e)+'% with an error = '+fmt(k)+' a month'+(x!=null?' × '+money(x)+' = '+money(k*x)+' a month':''))}
 return a}
function gaps(){var a=[];
 [['name','Give the use case a name.'],['owner','Name one owner.'],['pain','Write the pain in one sentence.'],['prio','Link it to a business priority. If none fits, park the card.'],
  ['src','Say where the numbers come from, and mark guesses.'],['will','Say what AI will do.'],['wont','Say what AI will not do.'],['chk','Name who checks the result.'],['need','List the documents and access it needs.'],
  ['first','Say what you will try first without AI.'],['meas','Say how you will measure the result.'],['open','List open questions with a name beside each, or write "none".']].forEach(function(p){if(!v(p[0]))a.push(p[1])});
 if(!(num('vol')>0)||!(num('min')>0))a.push('Add how often it happens and how long it takes.');
 ['vol','min','rate','err','fix'].forEach(function(k){var b=v(k)!==''&&(num(k)==null||(k==='err'&&num(k)>100));g(k).setAttribute('aria-invalid',b?'true':'false');if(b&&num(k)==null)a.push('One number is negative. Numbers must be 0 or more.')});
 if(num('rate')==null||num('err')==null)a.push('Add the loaded cost per hour and the share with an error, or write 0.');
 if(num('err')>0&&num('fix')==null)a.push('Add what one error costs to fix.');
 if(num('err')!=null&&num('err')>100)a.push('The error share cannot be more than 100%.');
 var w=v('pain').split(/\s+/).length; if(v('pain')&&w<6)a.push('The pain is very short. Describe the last time it happened.');
 if(/\b(chatgpt|copilot|gemini|claude)\b/i.test(v('name')+' '+v('pain')))a.push('There is a product name in the title or the pain. Describe the work instead.');
 return a}
function add(p,t,c,s){var e=document.createElement(t);if(c)e.className=c;if(s!=null)e.textContent=s;p.appendChild(e);return e}
function draw(){var L=[['The pain',v('pain')],['Priority it serves',v('prio')],['Size today',size().join('\n')],['How we know',v('src')],['AI will',v('will')],['AI will not',v('wont')],
  ['Who checks, and how',v('chk')],['What it needs',v('need')],['What we try first without AI',v('first')],['How we will know it worked',v('meas')],['Open questions',v('open')]];
 var nm=v('name')||'Untitled use case',ow=v('owner')||'not named yet',P=g('prev');P.textContent='';
 add(P,'p','nm',nm);add(P,'p','ow','Owner: '+ow);
 var dl=add(P,'dl');L.forEach(function(r){add(dl,'dt','',r[0]);var d=add(dl,'dd',r[1]?'':'mt');(r[1]||'Still to fill in').split('\n').forEach(function(s){add(d,'span','',s)})});
 TXT='USE-CASE CARD: '+nm+'\nOwner: '+ow+'\n\n'+L.map(function(r){return r[0]+':\n'+(r[1]||'(still to fill in)')}).join('\n\n');
 var G=g('gap'),a=gaps();G.textContent='';G.className='air5-gap '+(a.length?'todo':'ok');
 add(G,'p','gt',a.length?a.length+(a.length===1?' gap':' gaps')+' before this card can be scored':'Ready to score');
 if(a.length){var u=add(G,'ul');a.forEach(function(s){add(u,'li','',s)})}else add(G,'p','','Every box is filled in. Close the open questions, then take the card to the scoring meeting.');
 g('msg').textContent=''}
function load(o){KEYS.forEach(function(k){g(k).value=o[k]||''});draw()}
function mark(b){g('ex').classList.toggle('on',b==='ex');g('new').classList.toggle('on',b==='new');g('ex').setAttribute('aria-pressed',b==='ex');g('new').setAttribute('aria-pressed',b==='new')}
g('ex').addEventListener('click',function(){load(EX);mark('ex')});
g('new').addEventListener('click',function(){load({});mark('new');g('name').focus()});
box.addEventListener('input',function(){mark('none');draw()});
g('copy').addEventListener('click',function(){var m=g('msg');
 function pick(){var r=document.createRange(),s=window.getSelection();r.selectNodeContents(g('prev'));s.removeAllRanges();s.addRange(r);m.textContent='The card is selected. Press Ctrl+C or Cmd+C.'}
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(TXT).then(function(){m.textContent='Copied.'},pick);else pick()});
load(EX);mark('ex');
})();
