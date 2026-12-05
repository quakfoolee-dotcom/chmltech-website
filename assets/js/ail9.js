/* AI Leadership series Part 9: interactive figure (source: content/articles/ail/p9.py, written by ail_articles.py). */
(function(){
var box=document.getElementById('ail9-vs'); if(!box) return;
var CR=[["Fit to the workflow", 3, 0], ["Accuracy on your own documents", 3, 0], ["Data terms", 3, 1], ["Security and admin controls", 2, 0], ["Three-year total cost", 2, 0], ["Exit and export", 2, 1], ["Support and partner capability", 1, 0], ["Vendor stability", 1, 0]];
var P={c:{n:['A. ERP add-on','B. PO capture service','C. Custom build'],s:[[4,5,4],[3,5,3],[4,3,5],[4,4,3],[4,3,2],[3,4,5],[3,4,2],[4,3,2]]},
 b:{n:['Option 1','Option 2','Option 3'],s:[[3,3,3],[3,3,3],[3,3,3],[3,3,3],[3,3,3],[3,3,3],[3,3,3],[3,3,3]]}};
function esc(t){return String(t).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function load(k){var p=P[k];for(var o=0;o<3;o++)document.getElementById('vs_n'+o).value=p.n[o];
 box.querySelectorAll('[data-w]').forEach(function(e){e.value=CR[+e.dataset.w][1]});
 box.querySelectorAll('[data-s]').forEach(function(e){e.value=p.s[+e.dataset.s][+e.dataset.o]});calc()}
function calc(){var W=[],tot=0;box.querySelectorAll('[data-w]').forEach(function(e){W[+e.dataset.w]=+e.value;tot+=+e.value});
 var S=[[],[],[]];box.querySelectorAll('[data-s]').forEach(function(e){S[+e.dataset.o][+e.dataset.s]=+e.value});
 var out=[];for(var o=0;o<3;o++){var nm=document.getElementById('vs_n'+o).value.trim()||('Option '+(o+1)),sum=0,fails=[];document.getElementById('vs_h'+o).textContent=nm;
  for(var i=0;i<CR.length;i++){sum+=W[i]*S[o][i];if(CR[i][2]&&S[o][i]<=2)fails.push(CR[i][0].toLowerCase())}
  out.push({n:nm,p:tot?Math.round(sum/(tot*5)*100):0,f:fails})}
 document.getElementById('vs_bars').innerHTML=out.map(function(r){var c=r.f.length?'bad':r.p>=75?'good':r.p>=60?'mid':'bad';
  return '<div class="ail-bar"><span class="bl">'+esc(r.n)+'</span><span class="bt"><span class="bf '+c+'" style="width:'+r.p+'%"></span></span><span class="bv">'+r.p+'%</span></div>'}).join('');
 var res=document.getElementById('vs_res');if(!tot){res.innerHTML='<p>Give at least one criterion a weight above 0.</p>';return}
 var ok=out.filter(function(r){return !r.f.length}).sort(function(a,b){return b.p-a.p});
 var h='';if(!ok.length)h='<p><b>No option passes every must-have.</b> Go back to the vendors on the failing terms, or limit what data the tool may see.</p>';
 else{var best=ok[0],near=ok.filter(function(r){return r.p>=best.p-3}),tie=near.length>1;
  h='<p><b>'+(tie?'Too close to call: '+near.map(function(r){return esc(r.n)}).join(near.length>2?', ':' and ').replace(/, ([^,]*)$/,' and $1'):'Best fit: '+esc(best.n))+'</b> ('+(tie?'within 3 points of each other; top score ':'')+best.p+'% of the maximum weighted score).</p>';
  if(tie)h+='<p>Decide on the criteria you weighted highest, or run a longer trial on your own documents.</p>'}
 var fl=out.filter(function(r){return r.f.length});if(fl.length)h+='<ul>'+fl.map(function(r){return '<li>'+esc(r.n)+' fails a must-have: '+esc(r.f.join(', '))+'.</li>'}).join('')+'</ul>';
 h+='<p class="muted">A score is only as good as the trial behind it. Score accuracy from your own documents, not the vendor&rsquo;s demo.</p>';res.innerHTML=h}
box.addEventListener('change',function(e){if(e.target.tagName==='SELECT'){box.querySelectorAll('[data-vs]').forEach(function(b){b.classList.remove('on')});calc()}});
box.addEventListener('input',function(e){if(e.target.type==='text')calc()});
box.querySelectorAll('[data-vs]').forEach(function(b){b.addEventListener('click',function(){box.querySelectorAll('[data-vs]').forEach(function(x){x.classList.toggle('on',x===b)});load(b.dataset.vs)})});
load('c');
})();
