/* AI Leadership series Part 5: interactive figure (source: content/articles/ail/p5.py, written by ail_articles.py). */
(function(){
var box=document.getElementById('ail5-adk'); if(!box) return;
var N=['Awareness','Desire','Knowledge','Ability','Reinforcement'];
var ACT=['Explain the why again: the business priorities, the first use cases and what will not change. Repeat it in writing.',
 'Talk to worried people one to one; say what happens to time saved; involve sceptics in testing; recognize early users.',
 'Run hands-on training with your own documents; share the AI policy and a one-page how-to.',
 'Protect practice time, pair people with a champion, and fix tool or process problems quickly.',
 'Share results, thank people by name, update procedures and job descriptions, and keep the AI slot in team meetings.'];
var P={a:[5,2,2,1,1],b:[5,4,4,4,3]};
function upd(){var v=[];for(var i=0;i<5;i++){var e=document.getElementById('adk'+i);v.push(+e.value);document.getElementById('adk'+i+'_o').textContent=e.value}
 document.getElementById('adk_bars').innerHTML=v.map(function(x,i){var c=x<=2?'bad':x===3?'mid':'good';return '<div class="ail-bar"><span class="bl">'+N[i]+'</span><span class="bt"><span class="bf '+c+'" style="width:'+(x*20)+'%"></span></span><span class="bv">'+x+'/5</span></div>'}).join('');
 var k=-1;for(var j=0;j<5;j++)if(v[j]<=3){k=j;break}
 var r=document.getElementById('adk_res');
 if(k<0){r.innerHTML='<p><b>All stages are strong.</b> Keep reinforcing: share results and keep the AI slot in team meetings.</p>';return}
 r.innerHTML='<p><b>Stuck at: '+N[k]+'.</b> '+ACT[k]+'</p>'+(k<4&&v.slice(k+1).some(function(x){return x>v[k]})?'<p class="muted">Later stages score higher, but they will not hold until '+N[k].toLowerCase()+' improves.</p>':'');}
box.querySelectorAll('input[type=range]').forEach(function(e){e.addEventListener('input',function(){box.querySelectorAll('[data-adk]').forEach(function(b){b.classList.remove('on')});upd()})});
box.querySelectorAll('[data-adk]').forEach(function(b){b.addEventListener('click',function(){var p=P[b.dataset.adk];for(var i=0;i<5;i++)document.getElementById('adk'+i).value=p[i];box.querySelectorAll('[data-adk]').forEach(function(x){x.classList.toggle('on',x===b)});upd()})});
var p0=P.a;for(var i=0;i<5;i++)document.getElementById('adk'+i).value=p0[i];upd();
})();
