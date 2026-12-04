/* AI Leadership series Part 1: interactive figure (source: content/articles/ail/p1.py, written by ail_articles.py). */
(function(){
var box=document.getElementById('ail1-check'); if(!box) return;
var PARTS=[['Part 2: A one-page AI strategy','one-page-ai-strategy-for-smes.html'],['Part 3: Budgeting for AI','budgeting-for-ai-real-cost-and-payback-for-smes.html'],
 ['Part 4: AI governance for a 20-person company','ai-governance-for-small-businesses.html'],['Part 5: Leading your people through AI change','leading-your-people-through-ai-change.html'],['Part 7: Managing people and AI agents','managing-a-hybrid-team-of-people-and-ai-agents.html']];
var NAMES=['Where','How much','What risk','People','Who owns it'];
function upd(){var v=[],n=0,s=0;for(var i=0;i<5;i++){var c=box.querySelector('input[name=d'+i+']:checked');v.push(c?+c.value:null);if(c){n++;s+=+c.value}}
 var out=document.getElementById('ail1-res');
 if(n<5){out.innerHTML='<p class="muted">'+(5-n)+' row'+(5-n===1?'':'s')+' left to answer.</p>';return}
 var lvl=s>=9?['good','Ready to lead','You have made the calls that most SMEs skip. Move on to measuring results.']:s>=5?['mid','Partly decided','Some decisions are still open; pilots may drift until they are settled.']:['bad','Not decided yet','AI is probably being used without direction. Start with decision 1.'];
 var gaps=[];for(var j=0;j<5;j++)if(v[j]<2)gaps.push(j);
 var h='<div class="ail-score '+lvl[0]+'"><span class="sv">'+s+' / 10</span><span><b>'+lvl[1]+'.</b> '+lvl[2]+'</span></div>';
 if(gaps.length){h+='<p><b>Settle next:</b></p><ul>'+gaps.map(function(j){var p=PARTS[j];return '<li>'+NAMES[j]+(v[j]===0?' (not yet)':' (discussed)')+': '+(p[1]?'<a href="'+p[1]+'">'+p[0]+'</a>':p[0])+'</li>'}).join('')+'</ul>'}
 h+='<p class="muted">For a fuller picture across six areas, take the <a href="../ai-leadership-scorecard.html">AI Leadership Readiness Scorecard</a>.</p>';
 out.innerHTML=h}
box.addEventListener('change',upd);upd();
})();
