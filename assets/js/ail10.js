/* AI Leadership series Part 10: interactive figure (source: content/articles/ail/p10.py, written by ail_articles.py). */
(function(){
var box=document.getElementById('ail10-rc'); if(!box) return;
var P={a:[1,1,0,1,0,0,0,0],b:[1,1,0,1,1,1,1,1],c:[0,1,0,1,1,1,1,1]};
var C={q0:'Add a person to check anything that commits the business, or limit the AI to information only.',
 q1:'Take prices and terms from your system of record, not the model&rsquo;s memory; hand refunds, discounts and delivery promises to a person; test answers monthly against your published policies.',
 q2:'Keep a person as the decision-maker who can explain the decision; test recommendations for patterns you could not justify. In Quebec, a decision based only on automated processing of personal information must be disclosed, explained on request and open to review by a person (s. 12.1).',
 q3:'Check the vendor&rsquo;s data terms (Part 9) and use only the personal information the task needs. A breach that creates a real risk of significant harm must be reported to the Privacy Commissioner and the people affected.',
 q4n:'Ground the AI on your approved content (catalogue, price list, policies) and have it decline questions outside it.',
 q5n:'Tell people at the start that they are dealing with AI, in plain words.',
 q6n:'Add a visible route to a person, and hand over automatically when the customer asks or the AI is unsure.',
 q7n:'Log errors and complaints, and review them monthly with the use case&rsquo;s KPI card (Part 8).'};
function val(k){var e=box.querySelector('input[name='+k+']:checked');return e?+e.value:null}
function set(a){for(var i=0;i<8;i++){box.querySelectorAll('input[name=q'+i+']').forEach(function(e){e.checked=(+e.value===a[i])})}calc()}
function calc(){var v=[];for(var i=0;i<8;i++)v.push(val('q'+i));var out=document.getElementById('rc_res');
 var miss=v.filter(function(x){return x===null}).length;if(miss){out.innerHTML='<p class="muted">Answer all eight questions to see the risk level ('+miss+' to go).</p>';return}
 var s=(v[0]?3:0)+(v[1]?(v[0]?3:1):0)+(v[2]?3:0)+(v[3]?2:0)+(v[4]?0:2)+(v[5]?0:2)+(v[6]?0:2)+(v[7]?0:1);
 var t=s>=9?['bad','High']:(s>=5||v[2])?['mid','Medium']:['good','Low'];
 var msg={High:'Do not launch this version. Put the controls below in place first, starting with the top two.',Medium:'Launch with the controls below, a named owner and a monthly review.',Low:'Proceed with normal checks: keep the error log and review it monthly.'}[t[1]];
 var L=[];if(v[0])L.push(C.q0);if(v[1])L.push(C.q1);if(v[2])L.push(C.q2);if(v[3])L.push(C.q3);if(!v[4])L.push(C.q4n);if(!v[5])L.push(C.q5n);if(!v[6])L.push(C.q6n);if(!v[7])L.push(C.q7n);
 out.innerHTML='<div class="ail-score '+t[0]+'"><span class="sv">'+t[1]+'</span><span>Risk score '+s+' of 18. '+msg+'</span></div>'+(L.length?'<div class="ail-uh-res"><p><b>Controls to put in place</b></p><ul><li>'+L.join('</li><li>')+'</li></ul></div>':'')}
box.addEventListener('change',function(e){if(e.target.type==='radio'){box.querySelectorAll('[data-rc]').forEach(function(b){b.classList.remove('on')});calc()}});
box.querySelectorAll('[data-rc]').forEach(function(b){b.addEventListener('click',function(){box.querySelectorAll('[data-rc]').forEach(function(x){x.classList.toggle('on',x===b)});set(P[b.dataset.rc])})});
set(P.a);
})();
