/* AI Leadership series Part 2: interactive figure (source: content/articles/ail/p2.py, written by ail_articles.py). */
(function(){
var box=document.getElementById('ail2-mx'); if(!box) return;
var EX=[["Quote drafting from past quotes", 5, 4], ["Order entry from emailed POs", 4, 4], ["Invoice matching (AP)", 3, 4], ["Email tidy-up and replies", 2, 5], ["Demand forecasting by item", 5, 2], ["Product data clean-up", 3, 3], ["Website chatbot for customers", 2, 2], ["Collections reminders", 3, 5]];
var data=EX.map(function(r){return r.slice()});
var svg=document.getElementById('ail2-svg'), rows=document.getElementById('ail2-rows'), sum=document.getElementById('ail2-sum');
var NS='http://www.w3.org/2000/svg';
function el(t,a,txt){var e=document.createElementNS(NS,t);for(var k in a)e.setAttribute(k,a[k]);if(txt!=null)e.textContent=txt;return e}
var X0=56,X1=404,Y0=16,Y1=364; function px(v){return X0+(v-0.5)/5*(X1-X0)} function py(v){return Y1-(v-0.5)/5*(Y1-Y0)}
function quad(r){var hv=r[1]>=3.5,hf=r[2]>=3.5;return hv&&hf?'Quick win':hv?'Big bet':hf?'Easy extra':'Park'}
function draw(){svg.textContent='';
 var mx=px(3.5),my=py(3.5);
 svg.appendChild(el('rect',{x:mx,y:Y0,width:X1-mx,height:my-Y0,fill:'#e3f3f1'}));
 svg.appendChild(el('rect',{x:X0,y:Y0,width:mx-X0,height:my-Y0,fill:'#fff4e5'}));
 svg.appendChild(el('rect',{x:mx,y:my,width:X1-mx,height:Y1-my,fill:'#f2f5fa'}));
 svg.appendChild(el('rect',{x:X0,y:my,width:mx-X0,height:Y1-my,fill:'#f6f6f6'}));
 [['Quick wins',X1-8,Y0+18,'end','#0a5f59'],['Big bets',X0+8,Y0+18,'start','#8a5300'],['Easy extras',X1-8,Y1-10,'end','#0b2545'],['Park',X0+8,Y1-10,'start','#5b6676']].forEach(function(q){svg.appendChild(el('text',{x:q[1],y:q[2],'text-anchor':q[3],'font-size':13,'font-weight':700,fill:q[4]},q[0]))});
 for(var i=1;i<=5;i++){svg.appendChild(el('text',{x:px(i),y:Y1+18,'text-anchor':'middle','font-size':12,fill:'#5b6676'},i));svg.appendChild(el('text',{x:X0-10,y:py(i)+4,'text-anchor':'end','font-size':12,fill:'#5b6676'},i))}
 svg.appendChild(el('line',{x1:X0,y1:Y1,x2:X1,y2:Y1,stroke:'#8a94a6'}));svg.appendChild(el('line',{x1:X0,y1:Y0,x2:X0,y2:Y1,stroke:'#8a94a6'}));
 svg.appendChild(el('text',{x:(X0+X1)/2,y:Y1+40,'text-anchor':'middle','font-size':13,'font-weight':700,fill:'#1d2733'},'Feasibility: ready to do it now →'));
 var t=el('text',{x:16,y:(Y0+Y1)/2,'text-anchor':'middle','font-size':13,'font-weight':700,fill:'#1d2733',transform:'rotate(-90 16 '+(Y0+Y1)/2+')'},'Value to the business →');svg.appendChild(t);
 var cnt={},idx={};data.forEach(function(r){if(String(r[0]).trim()){var k=r[1]+'_'+r[2];cnt[k]=(cnt[k]||0)+1}});
 data.forEach(function(r,i){if(!String(r[0]).trim())return;var k=r[1]+'_'+r[2],n=idx[k]||0;idx[k]=n+1;
  var per=Math.min(cnt[k],3),row=Math.floor(n/3),col0=n%3,inRow=Math.min(per,cnt[k]-row*3);
  var cx=px(r[2])+(col0-(inRow-1)/2)*26,cy=py(r[1])+row*26;cx=Math.max(X0+14,Math.min(X1-14,cx));cy=Math.max(Y0+14,Math.min(Y1-14,cy));
  var q=quad(r),col=q==='Quick win'?'#0e7f78':q==='Big bet'?'#b86f00':q==='Easy extra'?'#3d6fb6':'#8a94a6';
  var g=el('g',{});g.appendChild(el('circle',{cx:cx,cy:cy,r:12,fill:col,stroke:'#fff','stroke-width':2}));g.appendChild(el('text',{x:cx,y:cy+4.5,'text-anchor':'middle','font-size':12,'font-weight':700,fill:'#fff'},i+1));
  g.appendChild(el('title',{},(i+1)+'. '+r[0]+': value '+r[1]+', feasibility '+r[2]+' ('+q+')'));svg.appendChild(g)});
 var by={};data.forEach(function(r,i){if(!String(r[0]).trim())return;var q=quad(r);(by[q]=by[q]||[]).push((i+1)+'. '+r[0])});
 sum.innerHTML=['Quick win','Big bet','Easy extra','Park'].map(function(q){return by[q]?'<p><b>'+q+(by[q].length>1&&q!=='Park'?'s':'')+':</b> '+by[q].map(function(s){return s.replace(/[&<>]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;'}[c]})}).join('; ')+'</p>':''}).join('')||'<p class="muted">Type a use case and score it to see it on the chart.</p>'}
function sel(i,j,v){var s='<select data-i="'+i+'" data-j="'+j+'" aria-label="'+(j===1?'Value':'Feasibility')+' for use case '+(i+1)+'">';for(var k=1;k<=5;k++)s+='<option'+(k===v?' selected':'')+'>'+k+'</option>';return s+'</select>'}
function table(){rows.innerHTML=data.map(function(r,i){return '<tr><td>'+(i+1)+'</td><td><input type="text" data-i="'+i+'" data-j="0" maxlength="60" placeholder="Use case '+(i+1)+'" aria-label="Use case '+(i+1)+' name"></td><td>'+sel(i,1,r[1])+'</td><td>'+sel(i,2,r[2])+'</td></tr>'}).join('');
 rows.querySelectorAll('input').forEach(function(inp){inp.value=data[+inp.dataset.i][0]})}
rows.addEventListener('input',function(e){var t=e.target,i=+t.dataset.i,j=+t.dataset.j;if(isNaN(i))return;data[i][j]=j?+t.value:t.value;draw()});
rows.addEventListener('change',function(e){var t=e.target;if(t.tagName==='SELECT'){data[+t.dataset.i][+t.dataset.j]=+t.value;draw()}});
box.querySelectorAll('[data-mx]').forEach(function(b){b.addEventListener('click',function(){box.querySelectorAll('[data-mx]').forEach(function(x){x.classList.toggle('on',x===b)});
 data=b.dataset.mx==='ex'?EX.map(function(r){return r.slice()}):[0,1,2,3,4,5,6,7].map(function(){return ['',3,3]});table();draw()})});
table();draw();
})();
