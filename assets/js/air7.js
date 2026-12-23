/* AI Readiness series Part 7 (source: content/articles/air/p7.py) */
(function(){
var box=document.getElementById('air7-tool'); if(!box) return;
function $(id){return document.getElementById('air7-'+id)}
var Q=['people','safety','act','write','ext','money','info','cost','back','qc'];
var P={oe:{name:'Order entry from emailed POs',owner:'Operations manager',people:'no',safety:'no',act:'all',write:'draft',ext:'yes',money:'yes',info:'pers',cost:'mid',back:'yes',qc:'no'},
 hr:{name:'Sorting job applications',owner:'Owner',people:'yes',safety:'no',act:'all',write:'read',ext:'yes',money:'no',info:'pers',cost:'mid',back:'yes',qc:'no'},
 own:{name:'',owner:''}};
var last=null;
function check(a){
 var hi=[],me=[],ct=[],st=[],law=[];
 function yes(k){return a[k]==='yes'||a[k]==='ns'}
 function H(t){hi.push(t)} function M(t){me.push(t)} function C(t){if(ct.indexOf(t)<0)ct.push(t)}
 var auto=a.act==='none'||a.act==='ns',live=a.write==='live'||a.write==='ns',pers=a.info==='pers'||a.info==='sens'||a.info==='ns';
 if(yes('people')){H('It helps decide about a person');C('A trained person makes every decision about a person and records the reason');C('Tell the people affected that AI is used, and how to ask for a human review');C('Check results for unfair patterns between groups before and during use');law.push('Get legal advice first: privacy, human rights and employment or credit rules may apply.')}
 if(yes('safety')){H('A wrong answer could hurt someone');C('A qualified person checks every output against the original standard or drawing');C('Keep the AI out of any step that controls equipment or signs off safety')}
 if(auto){H('Nobody checks before it acts');C('Change the design so that a person approves every item before it takes effect')}
 else if(a.act==='some'){M('Some output goes out unchecked');C('For the pilot, move to checking every item; reduce checks only on measured accuracy')}
 else if(a.act==='all'){C('A person approves every item; plant a few errors each week to test the check')}
 if(live&&yes('ext'))H('Outside documents can influence a tool that changes live records or sends messages');
 else if(live)M('It can change live records or send messages');
 if(live)C('Cut its access to drafts only until the pilot is over');
 if(a.write==='draft'||a.write==='read')C('Keep its access to what it has now; any new access means a new risk check');
 if(yes('ext')){M('It reads files or messages from outside, which can carry hidden instructions');C('Treat outside text as data; test with a harmless hidden instruction before launch and every month')}
 if(yes('money')){M('Fraudsters may change bank, payment or delivery details');C('Confirm any changed bank, payment or delivery detail by phone, on a number already on file')}
 if(a.info==='sens'||a.info==='ns')H(a.info==='ns'?'You are not sure what information about people it sees':'It sees sensitive information about people');
 else if(a.info==='pers')M('It sees personal information');
 if(pers){C('Send the AI only the personal information it needs');C('Get supplier terms in writing: no training on your data, storage place, deletion date, breach notice');law.push('Confirm which privacy law applies (PIPEDA, or the BC, Alberta or Quebec law) and that your privacy notice covers this use.')}
 if(yes('qc')&&(pers||yes('people')))law.push('Quebec: ask about a privacy impact assessment, breach reporting and the rules on automated decisions.');
 else if(yes('qc'))law.push('Quebec: you said no personal information is involved. Confirm that, because Quebec privacy rules apply if this changes.');
 if(a.cost==='high'||a.cost==='ns')H(a.cost==='ns'?'You do not know what a mistake costs':'A mistake is serious or cannot be undone');
 else if(a.cost==='mid')M('A mistake costs real money or upsets a customer');
 if(a.cost==='high'||a.cost==='ns')C('Set a limit on value and volume, and work out the cost of a typical mistake');
 if(a.back==='no'||a.back==='ns'){M('Staff may not be able to do the work without it');C('Write down the manual steps and practise them every month')}
 C('Scan attachments for malware, and require a second sign-in step on the mailbox and the tool');C('Keep a log of what it read, what it produced and who approved it');
 st.push('Anything takes effect without the approval agreed on this page');
 st.push('The AI does something outside its written job');
 if(yes('ext'))st.push('Text inside a document changes what the AI does');
 if(yes('money'))st.push('A changed bank, payment or delivery detail is accepted without a phone call');
 if(pers)st.push('Information about a person reaches someone who should not have it');
 if(yes('people'))st.push('A decision about a person is made without a human reviewer');
 if(yes('safety'))st.push('A wrong safety answer gets past the check, even if nobody is hurt');
 st.push('More errors get through than before the AI (write in your own number)');
 var left=Q.filter(function(k){return !a[k]}).length,lv=hi.length?'High':left?'':me.length?'Medium':'Low';
 return {lv:lv,left:left,why:hi.concat(me),ct:ct,st:st,law:law}}
var MEAN={High:'Do not start with this as it stands. Redesign it or choose another use case, and get advice first.',Medium:'Go to a pilot only when every control below is in place.',Low:'Suitable for a small trial with the basic controls below.'};
function read(){var a={name:$('name').value.trim(),owner:$('owner').value.trim()};Q.forEach(function(k){a[k]=$(k).value});return a}
function el(t,s,c){var e=document.createElement(t);if(s)e.textContent=s;if(c)e.className=c;return e}
function draw(){
 var a=read(),r=check(a),d=$('doc'),any=Q.some(function(k){return a[k]});
 $('score').className='ail-score '+({High:'bad',Medium:'mid',Low:'good'}[r.lv]||'');
 $('level').textContent=r.lv||'Not rated';
 $('mean').textContent=(r.lv?MEAN[r.lv]:'Answer every question to see a level.')+(r.left?' Questions left: '+r.left+'.':'');
 var lines=[];d.textContent='';
 function p(t,c){d.appendChild(el('p',t,c));lines.push(t)}
 function list(h,xs){if(!xs.length)return;d.appendChild(el('h4',h));var u=el('ul');lines.push('',h);xs.forEach(function(x){u.appendChild(el('li',x));var o=h==='Controls to put in place'?'. Owner: ________':'';if(o)u.lastChild.textContent=x+o;lines.push('- '+x+o)});d.appendChild(u)}
 p('AI risk check: '+(a.name||'(name your use case)'),'ail-pol-h');
 p('Answers for it: '+(a.owner||'(name one person)'));
 p('Risk level: '+(r.lv||'not rated yet')+(r.left?' ('+r.left+' questions left)':''));
 if(any){if(r.lv)p(MEAN[r.lv]);list('Why',r.why.length?r.why:(r.left?[]:['No higher-risk answers']));list('Controls to put in place',r.ct);list('Legal check',r.law);list('Stop the pilot if',r.st);
  d.appendChild(el('h4','Sign-off'));lines.push('','Sign-off');p('Owner of the business: ____________   Date: ____________');p('Planning aid only, not legal advice.','ail-pol-f')}
 last={text:lines.join('\n'),lv:r.lv};$('copied').textContent=''}
function mark(k){box.querySelectorAll('[data-p]').forEach(function(b){var on=b.dataset.p===k;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)})}
function load(k){var p=P[k];$('name').value=p.name;$('owner').value=p.owner;Q.forEach(function(q){$(q).value=p[q]||''});mark(k);draw()}
box.querySelectorAll('[data-p]').forEach(function(b){b.addEventListener('click',function(){load(b.dataset.p);if(b.dataset.p==='own')$('name').focus()})});
box.querySelectorAll('select,input').forEach(function(e){e.addEventListener('input',function(){mark('own');draw()})});
function old(t){var x=document.createElement('textarea');x.value=t;x.style.position='fixed';x.style.opacity='0';document.body.appendChild(x);x.select();var ok=false;try{ok=document.execCommand('copy')}catch(e){}x.remove();return ok}
$('copy').addEventListener('click',function(){var t=last.text;function done(ok){$('copied').textContent=ok?'Copied':'Copy failed; select the text instead';if(ok)$('copy').focus()}
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(function(){done(true)},function(){done(old(t))});else done(old(t))});
load('oe');
})();
