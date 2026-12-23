/* AI Readiness series Part 2 (source: content/articles/air/p2.py) */
(function(){
var EX=[["Order entry from emailed POs", "read", "mostly", "many", "good", "high", "check"], ["Quote drafting from past quotes", "write", "mostly", "many", "part", "mid", "check"], ["Supplier invoice capture", "read", "mostly", "many", "good", "high", "check"], ["Product and install-guide assistant", "find", "no", "many", "good", "unk", "check"], ["Component demand forecast", "predict", "no", "na", "part", "unk", "check"], ["Warranty email sorting", "sort", "mostly", "many", "good", "mid", "check"], ["Powder-coat inspection camera", "see", "no", "na", "none", "unk", "check"], ["Website chatbot", "find", "no", "many", "part", "unk", "direct"], ["Retyping customers from CRM to ERP", "move", "yes", "same", "good", "unk", "check"]],T={"read": ["Read (document reading)", "Real samples of every layout, with the correct entries to compare against.", "A standard form or file from the sender", "sort", "A misread digit or line, most often on unusual layouts."], "sort": ["Sort (classification)", "Past messages, with the right category or person recorded.", "A web form with a drop-down list", "read", "An urgent message sent to the wrong queue."], "see": ["Look (computer vision)", "Photos taken at the real station, with good and bad items marked.", "Better lighting, a sample board or a go/no-go gauge", "odd", "A change in light, angle or product."], "find": ["Answer (document search)", "Current, approved files in one place, a list of real questions and a route to a person.", "A tidy folder, a one-page FAQ or a better web page", "write", "An answer from an outdated file, or a wrong promise."], "write": ["Draft (generative AI)", "Past examples you are proud of, plus current facts such as prices and product names.", "A template with fill-in fields", "find", "A confident sentence with a wrong fact in it."], "predict": ["Forecast (prediction)", "Dated history that records what actually happened.", "An average, or last year's figure for the same month", "odd", "A sudden change that the history has never seen."], "odd": ["Watch (anomaly detection)", "A long stretch of normal readings or transactions, saved with times.", "A high and low limit, or an exception report", "predict", "So many false alarms that staff ignore them."], "plan": ["Plan (optimization)", "Correct times, capacities, costs and limits.", "A simple priority rule, such as earliest due date", "predict", "A plan that ignores a limit nobody wrote down."]};
function $(i){return document.getElementById('air2-'+i)}
var box=$('pick'); if(!box) return;
var F=['name','kind','rule','form','data','vol','out'], res=$('res'), ex=$('ex');
function p(label,text){var e=document.createElement('p');if(label){var b=document.createElement('b');b.textContent=label+' ';e.appendChild(b)}e.appendChild(document.createTextNode(text));res.appendChild(e)}
function tag(cls,text){var e=document.createElement('p'),s=document.createElement('span');s.className='ds-tag '+cls;s.textContent=text;e.appendChild(s);res.appendChild(e)}
function title(text){var e=document.createElement('p');e.className='air2-fit';e.textContent=text;res.appendChild(e)}
function draw(){
 var v={};F.forEach(function(k){v[k]=$(k).value});res.textContent='';
 var nm=v.name.trim();if(nm){var h=document.createElement('p');h.className='air2-nm';h.textContent=nm;res.appendChild(h)}
 if(!v.kind){p('','Start with question 1. The suggestion appears here.');return}
 if(v.kind==='move'){tag('mid','No AI needed');title('Connect the systems');
  p('Do this:','Set up an integration or a scheduled file import. The data is already digital, so nothing has to be read or guessed.');
  p('Data needed:','A matching customer number and item number in both systems.');
  p('Nearest alternative:','Read (document reading), only if one system cannot export and all you can get is a PDF or a printout.');return}
 var left=['rule','form','data','vol','out'].filter(function(k){return !v[k]}).length;
 var t=T[v.kind],r=T[t[3]];
 if(v.rule==='yes'||(v.kind==='read'&&v.form==='same')){tag('mid','No AI needed');
  title(v.rule==='yes'?'Use a rule, a report or a form':'Import the file or form directly');
  p('Why:',v.rule==='yes'?'You can write the whole decision down, so ordinary software can follow it and give the same answer every time.':'The layout never changes, so a simple import or an online form can place each field.');
  p('Try first:',t[2]+'.');p('If that falls short:',t[0]+'. '+t[1]);return}
 if(v.vol==='low'&&(v.kind==='read'||v.kind==='sort'||v.kind==='see')){tag('mid','No AI needed yet');title('Keep doing it by hand, with a better form or checklist');
  p('Why:','Under 20 times a month, setup and checking will probably cost more than the time you save.');
  p('Try first:',t[2]+'.');p('If volume grows:',t[0]+'. '+t[1]);return}
 var none=v.data==='none';
 tag(none?'bad':left?'mid':v.data==='part'?'mid':'good',none?'Not ready: collect data first':left?'Early view: '+left+' question'+(left>1?'s':'')+' left':v.data==='part'?'Possible fit: fix the data gaps':'Good fit to test');
 title('Best fit: '+t[0]);p('Nearest alternative:',r[0]+'.');p('Data needed:',t[1]);p('Try first:',t[2]+'.');p('Watch for:',t[4]);
 var n=[];
 if(none)n.push('You have nothing to learn from or test against. Start recording now and use the simpler option meanwhile.');
 if(v.data==='part')n.push('Clean only the records this problem needs, then check a sample.');
 if(v.rule==='mostly')n.push('Let fixed rules handle the clear cases and checks. Use AI only for the rest.');
 if(v.out==='direct')n.push('Have your own staff use it first. Do not let it answer outsiders unchecked at the start.');
 if(v.vol==='unk')n.push('Count how often this happens for two weeks before you spend money.');
 if(v.vol==='low')n.push('Volume is low, so the value must come from a better result and not from saved minutes.');
 if(n.length){p('Before you go further:','');var u=document.createElement('ul');n.forEach(function(s){var l=document.createElement('li');l.textContent=s;u.appendChild(l)});res.appendChild(u)}
}
function load(i){var e=EX[i];F.forEach(function(k,j){$(k).value=e[j]});draw()}
function own(){F.forEach(function(k){$(k).value=''});ex.value='own';draw();$('name').focus()}
ex.addEventListener('change',function(){if(ex.value==='own'){F.forEach(function(k){$(k).value=''});draw()}else load(+ex.value)});
$('own').addEventListener('click',own);
F.forEach(function(k){$(k).addEventListener(k==='name'?'input':'change',draw)});
ex.value='0';load(0);
})();
