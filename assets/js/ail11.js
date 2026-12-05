/* AI Leadership series Part 11: interactive figure (source: content/articles/ail/p11.py, written by ail_articles.py). */
(function(){
var box=document.getElementById('ail11-mt'); if(!box) return;
var B=["Portfolio", "Data foundation", "Tools and integration", "Governance", "People and skills", "Measurement"];
var D=[['Scattered tools, no list of uses','A few chosen pilots, each with an owner','Portfolio reviewed quarterly; scale, fix or stop applied','Use cases chosen from the strategy and managed as one portfolio'],
 ['Data in spreadsheets and inboxes, with known errors','Key records (items, customers) being cleaned','Clean master data in core systems, with named owners','Data quality measured; AI reads from one trusted source'],
 ['Standalone tools, copy and paste between them','Approved tool list; AI features in existing software','Main AI uses connected to the ERP or CRM','Standard connectors; agents work across systems with set permissions'],
 ['No written rules','One-page policy and approved tools','Register of uses, risk check for customer-facing AI, vendor terms on file','Rules reviewed quarterly; incidents logged and learned from'],
 ['A few enthusiasts','Champions and basic training for everyone','Role-based skills; time saved redeployed by plan','AI in job descriptions, onboarding and reviews'],
 ['No measures','KPI cards for pilots','Monthly reviews and 90-day decisions','One dashboard for the portfolio; results feed the strategy']];
var N=[['Write one list of AI uses and give each an owner (Part 2).','Review the portfolio quarterly and apply scale, fix or stop (Part 8).','Choose new use cases only from the one-page strategy (Part 2).'],
 ['Pick the records your first use cases need and start cleaning them.','Finish the clean-up and name an owner for each type of record.','Measure data quality monthly and fix the source of errors.'],
 ['Publish an approved tool list and switch staff to business accounts (Part 4).','Connect your highest-value AI use to the ERP or CRM, with a partner if needed (Part 9).','Standardize connectors and set clear permissions for agents (Part 7).'],
 ['Write the one-page AI policy (Part 4).','Add a register of uses, the customer-facing risk check (Part 10) and vendor terms (Part 9).','Review the rules quarterly and run incident reviews.'],
 ['Name champions and run basic training (Parts 5 and 6).','Train by role and plan where saved time goes (Part 6).','Write AI into job descriptions, onboarding and reviews.'],
 ['Write a KPI card for each pilot (Part 8).','Hold monthly reviews and make 90-day decisions (Part 8).','Build one dashboard and feed results into the yearly strategy.']];
var S=['Experiments','Managed pilots','Connected workflows','AI operating system'];
var P={a:[3,2,2,3,3,3],b:[4,3,3,4,3,4],c:[1,1,1,1,1,1]};
function upd(){var v=[];for(var i=0;i<6;i++){var e=document.getElementById('mt'+i),x=+e.value;v.push(x);document.getElementById('mt'+i+'_o').textContent=x;document.getElementById('mt'+i+'_d').textContent='Level '+x+': '+D[i][x-1]}
 document.getElementById('mt_bars').innerHTML=v.map(function(x,i){var c=x<=1?'bad':x===2?'mid':'good';return '<div class="ail-bar"><span class="bl">'+B[i]+'</span><span class="bt"><span class="bf '+c+'" style="width:'+(x*25)+'%"></span></span><span class="bv">'+x+'/4</span></div>'}).join('');
 var mn=Math.min.apply(null,v),avg=v.reduce(function(a,b){return a+b},0)/6,low=[];v.forEach(function(x,i){if(x===mn)low.push(i)});
 var h='<div class="ail-score '+(mn>=3?'good':mn===2?'mid':'bad')+'"><span class="sv">Stage '+mn+'</span><span>'+S[mn-1]+(mn<4?(low.length===6?'. Every block is at the same level; start with the portfolio and data.':'. Held back by: '+low.map(function(i){return B[i].toLowerCase()}).join(', ')+'.'):'. Keep it current with the quarterly review.')+'</span></div>';
 if(mn<4){h+='<div class="ail-uh-res"><p><b>Next moves</b></p><ul>'+low.slice(0,3).map(function(i){return '<li><b>'+B[i]+':</b> '+N[i][v[i]-1]+'</li>'}).join('')+'</ul>'+(avg-mn>=1?'<p class="muted">Your average is '+avg.toFixed(1)+', well above your weakest block. Moving effort to the lowest block will pay off fastest.</p>':'')+'</div>'}
 document.getElementById('mt_res').innerHTML=h}
box.querySelectorAll('input[type=range]').forEach(function(e){e.addEventListener('input',function(){box.querySelectorAll('[data-mt]').forEach(function(b){b.classList.remove('on')});upd()})});
box.querySelectorAll('[data-mt]').forEach(function(b){b.addEventListener('click',function(){var p=P[b.dataset.mt];for(var i=0;i<6;i++)document.getElementById('mt'+i).value=p[i];box.querySelectorAll('[data-mt]').forEach(function(x){x.classList.toggle('on',x===b)});upd()})});
var p0=P.a;for(var i=0;i<6;i++)document.getElementById('mt'+i).value=p0[i];upd();
})();
