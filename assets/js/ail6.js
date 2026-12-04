/* AI Leadership series Part 6: interactive figure (source: content/articles/ail/p6.py, written by ail_articles.py). */
(function(){
var box=document.getElementById('ail6-uhp'); if(!box) return;
var P={use:{uh_f:5,uh_d:1,uh_c:2,uh_u:3,uh_s:25},int:{uh_f:1,uh_d:5,uh_c:2,uh_u:4,uh_s:25},data:{uh_f:5,uh_d:4,uh_c:4,uh_u:3,uh_s:150}};
function val(i){return +document.getElementById(i).value}
function out(){['uh_f','uh_d','uh_c','uh_u'].forEach(function(i){document.getElementById(i+'_o').textContent=val(i)+' / 5'});document.getElementById('uh_s_o').textContent=val('uh_s')+' staff'}
function upd(){out();var F=val('uh_f'),D=val('uh_d'),Cc=val('uh_c'),U=val('uh_u'),S=val('uh_s');
 var up=2*F-1.6*D+0.5*Cc-0.6*U+5;
 var pa=2.2*D-1.4*F-0.8*Cc+0.8*U+3;
 var hi=1.2*F+1.2*D+1.6*Cc+(S>=100?3:S>=50?1:-2)-8;if(F<4||D<3)hi-=8;
 var sc=[up,pa,hi],mx=Math.max.apply(null,sc),names=['Upskill','Partner','Hire'],best=sc.indexOf(mx);
 function lab(x,i){return i===best?'Best fit':x>=mx-2?'Possible':'Less suited'}
 [['uh_up',up],['uh_pa',pa],['uh_hi',hi]].forEach(function(p,i){var e=document.getElementById(p[0]);e.textContent=lab(p[1],i);e.parentElement.classList.remove('good','bad');if(i===best)e.parentElement.classList.add('good');else if(p[1]<mx-2)e.parentElement.classList.add('bad')});
 var k=best,why=[];
 if(k===0){why.push(F>=4?'you need it often':'it is learnable');if(D<=2)why.push('it is not deeply technical');why.push('training plus practice time will cover it')}
 if(k===1){why.push(D>=4?'it needs specialist skills':'it is needed occasionally');if(F<=2)why.push('you need it rarely, so a hire would be idle');why.push('agree a handover so you are not dependent')}
 if(k===2){why.push('you need it often and it is specialist work');if(Cc>=4)why.push('it is central to what sets you apart');if(S<100)why.push('check the budget: at your size a part-time contractor may be enough')}
 document.getElementById('uh_res').innerHTML='<p><b>'+names[k]+'</b>, because '+why.join(', ')+'.</p><p class="muted">A rule of thumb, not a decision; mixed answers often mean partner first, then upskill as you learn.</p>'}
box.querySelectorAll('input[type=range]').forEach(function(e){e.addEventListener('input',function(){box.querySelectorAll('[data-uh]').forEach(function(b){b.classList.remove('on')});upd()})});
box.querySelectorAll('[data-uh]').forEach(function(b){b.addEventListener('click',function(){var p=P[b.dataset.uh];Object.keys(p).forEach(function(k){document.getElementById(k).value=p[k]});box.querySelectorAll('[data-uh]').forEach(function(x){x.classList.toggle('on',x===b)});upd()})});
upd();
})();
