/* AI Readiness series Part 1 (source: content/articles/air/p1.py) */
(function(){
var A=[{"n": "Goals", "lv": ["Nobody can say which business result AI is for.", "There are general aims, such as saving time, with no numbers.", "One or two aims have a number, but nobody owns them.", "Two or three priorities have a number today and a target.", "As level 4, and each priority has an owner, a budget limit and a review date."], "ex": 4, "fix": "Turn a general aim into a problem with a number and an owner.", "href": "how-to-run-an-ai-use-case-workshop.html", "lt": "Part 5: run a use-case workshop"}, {"n": "Process", "lv": ["Each person does the work their own way.", "There is a usual way, but only a few people know it.", "The main steps are agreed. Exceptions are handled from memory.", "Main steps and common exceptions are written down and followed.", "As level 4, and time and errors are measured every month."], "ex": 3, "fix": "Write down the steps, handoffs and exceptions for one workflow.", "href": "map-your-systems-before-you-buy-ai.html", "lt": "Part 3: map systems and handoffs"}, {"n": "Systems", "lv": ["Most records are on paper or in personal files.", "Core systems exist, but people retype between most of them.", "Some systems share data. Others only allow a manual export.", "Main systems share data on a schedule, and vendors document how to connect.", "Main systems are connected, access is controlled and links are monitored."], "ex": 2, "fix": "List every system and every place where people retype.", "href": "map-your-systems-before-you-buy-ai.html", "lt": "Part 3: map systems and handoffs"}, {"n": "Data", "lv": ["Nobody knows where the right record is kept.", "The records are digital, but gaps and duplicates are common.", "Gaps are being fixed, and key records are good enough for simple reports.", "Each key record has one home and an owner, and passes regular checks.", "As level 4, and past results, such as won or lost, are recorded every time."], "ex": 2, "fix": "Test a sample of the records your first use case needs.", "href": "data-strategy-for-ai-building-the-foundation-for-scalable.html", "lt": "Part 4: test your data"}, {"n": "People", "lv": ["Nobody has time, and the subject causes worry.", "One or two people are keen. Managers have not discussed it.", "Managers support it and some staff use AI, with little training.", "A named person has weekly time for it, and the first team is trained.", "As level 4, and staff suggest, test and improve uses themselves."], "ex": 3, "fix": "Bring the people who do the work into the choice early.", "href": "how-to-run-an-ai-use-case-workshop.html", "lt": "Part 5: run a use-case workshop"}, {"n": "Rules", "lv": ["Staff may be using AI tools, and nobody has asked.", "Some advice was given aloud. Nothing about AI is in writing.", "A short written rule covers approved tools and banned information.", "Written rules also say who checks AI output and who handles a mistake.", "As level 4, and each AI use has a risk check that is reviewed on a set date."], "ex": 2, "fix": "Write a one-page rule, then check the risk of one use case.", "href": "ai-use-case-risk-check-before-you-commit.html", "lt": "Part 7: do a risk check"}];
var box=document.getElementById('air1-tool'); if(!box) return;
var out=document.getElementById('air1-out'),ex=document.getElementById('air1-ex'),own=document.getElementById('air1-own'),
    copy=document.getElementById('air1-copy'),msg=document.getElementById('air1-msg'),last='';
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function val(i){var r=box.querySelector('input[name="air1-a'+i+'"]:checked');return r?+r.value:0}
function verdict(v){var min=Math.min.apply(null,v);
 if(v[0]<=1)return ['Set the goals first','Without a business result to aim for, the other five scores have nothing to serve. Settle that before you book an assessment.'];
 if(min===1)return ['Fix the lowest area first','A score of 1 can stop a project on its own. Spend a few weeks raising it to a 2 or 3, then start the full assessment.'];
 if(min===2)return ['An assessment is worth doing','You have enough to begin. Close the gaps below only as far as your first use case needs.'];
 if(min===3)return ['You can move quickly','No area is weak enough to hold you back. Do a short check of systems and data, then go to the use-case workshop.'];
 return ['You may not need a full assessment','Choose a use case, check its risk and plan a pilot. Ask someone from another department to test these scores first.']}
function draw(){var v=A.map(function(a,i){return val(i)}),done=v.filter(Boolean).length;
 A.forEach(function(a,i){document.getElementById('air1-now'+i).textContent=v[i]?'Level '+v[i]+': '+a.lv[v[i]-1]:'Not scored yet. Read the five levels and pick one.'});
 out.textContent='';msg.textContent='';copy.hidden=done<A.length;
 if(done<A.length){out.appendChild(el('p','air1-head','Your result'));out.appendChild(el('p','',done+' of 6 areas scored. Your result appears when all six are done.'));last='';return}
 var tot=v.reduce(function(a,b){return a+b},0),min=Math.min.apply(null,v),d=verdict(v),bars=el('div','ail-bars');
 out.appendChild(el('p','air1-head',d[0]));out.appendChild(el('p','',d[1]));
 A.forEach(function(a,i){var r=el('div','ail-bar'),t=el('span','bt'),f=el('span','bf '+(v[i]<=2?'bad':v[i]===3?'mid':'good'));f.style.width=v[i]*20+'%';t.appendChild(f);
  r.appendChild(el('span','',a.n));r.appendChild(t);r.appendChild(el('span','bv',v[i]));bars.appendChild(r)});
 out.appendChild(bars);out.appendChild(el('p','air1-tot','Total '+tot+' of 30. The lowest scores matter more than the total.'));
 var lines=['AI readiness gap check',d[0]+'. '+d[1],''];A.forEach(function(a,i){lines.push(a.n+': '+v[i]+' of 5. '+a.lv[v[i]-1])});lines.push('Total: '+tot+' of 30');
 if(min<4){var weak=[];A.forEach(function(a,i){if(v[i]===min)weak.push(a)});
  out.appendChild(el('p','air1-sub',weak.length===6?'All six areas score the same':weak.length>1?'Weakest areas':'Weakest area'));lines.push('','Work on next:');
  var ul=el('ul','air1-weak');weak.forEach(function(a){var li=el('li'),k=el('a','',a.lt);k.href=a.href;li.appendChild(el('b','',a.n+'. '));li.appendChild(document.createTextNode(a.fix+' '));li.appendChild(k);ul.appendChild(li);lines.push('- '+a.n+': '+a.fix+' ('+a.lt+')')});out.appendChild(ul)}
 else{var p=el('p','','Go to '),q=el('a','','Part 7: do a risk check');q.href=A[5].href;p.appendChild(q);p.appendChild(document.createTextNode(' once you have a use case.'));out.appendChild(p)}
 last=lines.join('\n')}
function mode(m){[ex,own].forEach(function(b){var on=(b===ex)===m;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)})}
function load(isEx){A.forEach(function(a,i){box.querySelectorAll('input[name="air1-a'+i+'"]').forEach(function(r){r.checked=isEx&&+r.value===a.ex})});
 box.querySelectorAll('details').forEach(function(d){d.open=!isEx});mode(isEx);draw()}
ex.addEventListener('click',function(){load(true)});own.addEventListener('click',function(){load(false)});
box.addEventListener('change',function(){mode(A.every(function(a,i){return val(i)===a.ex}));draw()});
function old(){var t=document.createElement('textarea'),ok=false;t.value=last;t.style.position='fixed';t.style.opacity='0';box.appendChild(t);t.select();try{ok=document.execCommand('copy')}catch(e){}t.remove();copy.focus();return ok}
function said(ok){msg.textContent=ok?'Copied':'Could not copy. Select the text above instead.'}
copy.addEventListener('click',function(){if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(last).then(function(){said(true)},function(){said(old())});else said(old())});
load(true);
})();
