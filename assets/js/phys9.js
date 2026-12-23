/* Physical AI Part 9: payback calculator. Same model as content/articles/phys/pmodel.py; presets come from the page. */
(function(){
  var root=document.getElementById('ph9'); if(!root) return;
  var cfg=JSON.parse(root.querySelector('.oee-calc').getAttribute('data-cfg')), YEARS=7, NS='http://www.w3.org/2000/svg';
  var st={c:'ai',s:'1900',r:'base'};
  function $(i){return document.getElementById('ph9-'+i)}
  function v(i){return parseFloat($(i).value)}
  function num(x){return Math.round(x).toLocaleString('en-CA')}
  function money(x){var r=Math.round(x);return (r<0?'\u2212':'')+'CA$'+num(Math.abs(r))}
  function shortm(x){var r=Math.round(x/1000);return (r<0?'\u2212':'')+'$'+(Math.abs(r)>=1000?(Math.abs(r)/1000).toFixed(1).replace(/\.0$/,'')+'M':Math.abs(r)+(r?'K':''))}
  function net(h,a,w,f,m){return h*a*w*(1-f)-m}
  function payback(i,b){return b<=0?null:i/b}
  function yrs(p){return p===null?'Never':p>99?'Over 99 years':p<0.05?'Under 0.1 years':p.toFixed(1)+' years'}
  function el(p,t,a,s){var e=document.createElementNS(NS,t);for(var k in a)e.setAttribute(k,a[k]);if(s!=null)e.textContent=s;p.appendChild(e);return e}

  function marks(){root.querySelectorAll('.ph9-btn').forEach(function(b){b.setAttribute('aria-pressed',st[b.dataset.g]===b.dataset.v?'true':'false')})}
  function load(g){
    var c=cfg.choices[st.c], r=cfg[st.r];
    if(g==='c'){ $('m').value=c.run; if(c.fee) $('fee').value=c.fee; else $('inv').value=c.invest; }
    if(g==='s') $('h').value=st.s;
    if(g==='r'){ $('a').value=Math.round(r[0]*100); $('f').value=Math.round(r[1]*100); }
  }
  function step(x){var p=Math.pow(10,Math.floor(Math.log10(x))),q=x/p;return (q<=1?1:q<=2?2:q<=5?5:10)*p}

  function chart(inv,b,pb){
    var box=$('chart'), W=Math.max(300,Math.min(760,box.clientWidth||700)), H=W<520?250:270, L=62, R=16, T=30, Bm=42;
    var end=YEARS*b-inv, lo=Math.min(0,-inv,end), hi=Math.max(0,end), k=step(((hi-lo)||1000)/4);
    lo=Math.floor(lo/k)*k; hi=Math.ceil(hi/k)*k; if(hi-end<k*0.25) hi+=k; 
    var X=function(t){return L+(W-L-R)*t/YEARS}, Y=function(c){return T+(H-T-Bm)*(hi-c)/(hi-lo)};
    var s=document.createElementNS(NS,'svg');
    s.setAttribute('viewBox','0 0 '+W+' '+H); s.setAttribute('role','img');
    s.setAttribute('aria-label','Cumulative cash over seven years: starts at '+money(-inv)+' and ends at '+money(end)+'.');
    el(s,'text',{x:0,y:16,'font-weight':600},'Cumulative cash, CA$');
    for(var c=lo;c<=hi+k/2;c+=k){
      var z=Math.abs(c)<k/1e6;
      el(s,'line',{x1:L,x2:W-R,y1:Y(c),y2:Y(c),stroke:z?'#26324A':'#E1E5EC','stroke-width':z?1.4:1});
      el(s,'text',{x:L-8,y:Y(c)+4,'text-anchor':'end'},shortm(c));
    }
    for(var y=0;y<=YEARS;y++) el(s,'text',{x:X(y),y:H-22,'text-anchor':'middle'},y);
    el(s,'text',{x:(L+W-R)/2,y:H-4,'text-anchor':'middle'},'Years after start');
    var col=end>=0?'#4D7F12':'#B43E3E', hit=inv>0&&pb!==null&&pb<=YEARS;
    el(s,'line',{x1:X(0),y1:Y(-inv),x2:X(YEARS),y2:Y(end),stroke:col,'stroke-width':3,'stroke-linecap':'round'});
    el(s,'circle',{cx:X(YEARS),cy:Y(end),r:4,fill:col});
    if(hit){
      el(s,'circle',{cx:X(pb),cy:Y(0),r:6,fill:'#fff',stroke:'#0B2A5A','stroke-width':2.5});
      var right=X(pb)+150<W, t=el(s,'text',{x:X(pb)+(right?12:-12),y:Y(0)+(right?20:-12),'text-anchor':right?'start':'end','font-weight':600,stroke:'#fff','stroke-width':4,'paint-order':'stroke'},'Paid back: '+yrs(pb));
    }
    box.textContent=''; box.appendChild(s);
  }

  function draw(){
    var lease=st.c==='lease', h=v('h'), w=v('w'), a=v('a')/100, f=v('f')/100, fee=lease?v('fee'):0, inv=lease?0:v('inv');
    var m=v('m')+12*fee, b=net(h,a,w,f,m), pb=lease?null:payback(inv,b), cum;
    if(Math.abs(b)<0.5) {b=0; pb=null;}
    cum=YEARS*b-inv;
    $('w-inv').hidden=lease; $('w-fee').classList.toggle('is-on',lease);
    $('inv-o').textContent=money(inv); $('fee-o').textContent=money(v('fee')); $('h-o').textContent=num(h)+' h';
    $('w-o').textContent='CA$'+w; $('a-o').textContent=v('a')+'%'; $('f-o').textContent=v('f')+'%'; $('m-o').textContent=money(v('m'));
    $('hrs').textContent=num(h*a*(1-f)); $('net').textContent=money(b); $('netn').textContent=lease?'after the fee and running cost':'after running cost';
    $('cum').textContent=money(cum);
    $('pbk').textContent=lease?'Net a month':'Simple payback'; $('pb').textContent=lease?money(b/12):yrs(pb);
    $('pbn').textContent=lease?'no investment to pay back':'investment \u00F7 net benefit';
    $('net').classList.toggle('is-bad',b<0); $('cum').classList.toggle('is-bad',cum<0); $('pb').classList.toggle('is-bad',lease?b<0:(pb===null||pb>YEARS));
    var p=cfg.poor, pn=net(h,p[0],w,p[1],m), pp=payback(inv,pn), worse=a*(1-f)>p[0]*(1-p[1])+1e-9, say, cls='';
    var tail=!worse?'':lease?' In the poor case (70% and 30%) it would '+(pn>=0?'leave ':'lose ')+money(Math.abs(pn/12))+' a month.'
      :pp===null?' In the poor case (70% and 30%) it would never pay back.':' In the poor case (70% and 30%) it would take '+yrs(pp).replace(/^[OU]/,function(x){return x.toLowerCase()})+'.';
    if(lease){
      if(b>0){say='The lease leaves '+money(b/12)+' a month. Keep the right to stop.';cls=pn>=0?'is-good':''}
      else if(b===0) say='The lease only breaks even. It has to earn its place some other way.';
      else {say='The fee costs more than the hours it frees. Negotiate the fee, find more hours, or wait.';cls='is-bad';tail=''}
    } else if(pb===null){say='It never pays back: running it costs as much as, or more than, the labour it frees. Wait.';cls='is-bad';tail=''}
    else if(pb>YEARS){say='Wait. Payback falls outside the seven years shown, so the cell may wear out first.';cls='is-bad'}
    else if(pb>cfg.ceil) say='Marginal. Payback is longer than the example owner\u2019s '+cfg.ceil+'-year limit. Wait, or lease with a way out.';
    else if(pp!==null&&pp<=YEARS){say='Worth buying if your own measurements confirm it.';cls='is-good'}
    else say='Worth a pilot, not yet a purchase. It pays only if reliability holds.';
    var q=$('say'); q.textContent=say+tail; q.className='ph9-say '+cls;
    chart(inv,b,pb);
  }

  root.addEventListener('click',function(e){var b=e.target.closest('.ph9-btn'); if(!b) return; st[b.dataset.g]=b.dataset.v; load(b.dataset.g); marks(); draw()});
  function derive(){st.s=String(v('h'));st.r='';['base','poor'].forEach(function(n){if(v('a')===Math.round(cfg[n][0]*100)&&v('f')===Math.round(cfg[n][1]*100))st.r=n})}
  window.addEventListener('pageshow',function(){derive();marks();draw()});   /* the browser may restore old slider values */
  root.addEventListener('input',function(e){
    var i=e.target.id.slice(4);
    if(i==='h') st.s=String(v('h'));
    if(i==='a'||i==='f'){st.r='';['base','poor'].forEach(function(n){if(v('a')===Math.round(cfg[n][0]*100)&&v('f')===Math.round(cfg[n][1]*100))st.r=n})}
    marks(); draw();
  });
  var lastW=0; if(window.ResizeObserver) new ResizeObserver(function(){var w=$('chart').clientWidth; if(w!==lastW){lastW=w;draw()}}).observe($('chart'));
  draw();
})();
