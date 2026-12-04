/* AI Leadership series Part 7: interactive figure (source: content/articles/ail/p7.py, written by ail_articles.py). */
(function(){
var box=document.getElementById('ail7-aut'); if(!box) return;
var NM=['','Suggest','Draft for approval','Act on routine, escalate the rest','Act within limits, review after'];
var P={oe:{au_cost:3,au_rev:1,au_cust:0,au_acc:0,au_vol:1},oe2:{au_cost:3,au_rev:1,au_cust:0,au_acc:3,au_vol:1},pay:{au_cost:5,au_rev:0,au_cust:1,au_acc:2,au_vol:1}};
function v(i){return +document.getElementById(i).value}
function upd(){var c=v('au_cost'),r=v('au_rev'),cu=v('au_cust'),a=v('au_acc'),vo=v('au_vol'),L=4,why=[],ctl=[];
 if(a===0){L=Math.min(L,2);why.push('accuracy has not been measured yet')}
 else if(a===1){L=Math.min(L,2);why.push('accuracy is below 95%')}
 else if(a===2){L=Math.min(L,3);why.push('accuracy is good but not yet proven above 99%')}
 if(c>=5){L=Math.min(L,2);why.push('a mistake could cause legal, safety or financial harm')}
 else if(c===4){L=Math.min(L,r?3:2);why.push('mistakes are serious'+(r?'':' and hard to undo'))}
 else if(c===3){L=Math.min(L,3);why.push('mistakes cost real money'+(r?'':' and are hard to undo'))}
 if(cu&&!r){L=Math.min(L,2);why.push('output reaches people directly and cannot be taken back')}
 else if(cu){L=Math.min(L,3);why.push('output reaches people directly')}
 if(vo===0){L=Math.min(L,2);why.push('volume is low, so checking every item is cheap')}
 if(!why.length)why.push('mistakes are cheap and reversible, accuracy is proven and volume is high');
 ctl.push('A named owner and a written scope with limits');ctl.push('Its own account with least permissions, and a full log');
 if(L<=2)ctl.push('A person approves every item before anything happens');
 if(L===3){ctl.push('Clear rules for what counts as routine; everything else goes to a person');ctl.push('A person spot-checks about 1 in 10 routine cases')}
 if(L===4){ctl.push('Hard limits on amounts, recipients and actions');ctl.push('Weekly sample review and monthly error review')}
 ctl.push('Review the level every quarter; drop a level if errors rise');
 document.getElementById('au_lvl').textContent='Level '+L;document.getElementById('au_name').textContent=NM[L];
 document.getElementById('au_res').innerHTML='<p><b>Why:</b> '+why.join('; ')+'.</p><p><b>Controls:</b></p><ul>'+ctl.map(function(t){return '<li>'+t+'</li>'}).join('')+'</ul>'}
box.querySelectorAll('select').forEach(function(e){e.addEventListener('change',function(){box.querySelectorAll('[data-au]').forEach(function(b){b.classList.remove('on')});upd()})});
box.querySelectorAll('[data-au]').forEach(function(b){b.addEventListener('click',function(){var p=P[b.dataset.au];Object.keys(p).forEach(function(k){document.getElementById(k).value=p[k]});box.querySelectorAll('[data-au]').forEach(function(x){x.classList.toggle('on',x===b)});upd()})});
var p0=P.oe;Object.keys(p0).forEach(function(k){document.getElementById(k).value=p0[k]});upd();
})();
