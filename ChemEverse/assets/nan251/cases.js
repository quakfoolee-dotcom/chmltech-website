const setUpExamples=(()=>{
 let worker=null,active=null,timer;
 const buttons=[];
 function stop(reason){
  if(worker)worker.terminate();worker=null;
  if(active)active({error:reason});
 }
 return function(d,chart,curve,html){
 function run(button,source,report){
  if(active){stop('Run stopped.');return}
  button.textContent='Stop';button.classList.add('stop');
  for(const b of buttons)b.disabled=b!==button;
  active=data=>{
   clearTimeout(timer);active=null;
   button.textContent='Run';button.classList.remove('stop');buttons.forEach(b=>b.disabled=false);
   report(data);
  };
  try{
   worker ||= new Worker(new URL('../assets/nan251/worker.js',document.baseURI),{type:'module'});
   worker.onmessage=({data})=>active?.(data);
   worker.onerror=()=>stop('Python could not load. Check your connection or use Download Python.');
   timer=setTimeout(()=>stop('Run timed out. Check the code and retry.'),90000);
   worker.postMessage({source,names:d.inputs.map((_,i)=>'B'+(i+5))});
  }catch(e){stop(e.message)}
 }
 const colour=line=>{
  let idx=0,out='';
  for(const token of line.matchAll(/#[^\n]*|'(?:\\.|[^'\\])*'|"(?:\\.|[^"\\])*"|\b(?:import|from|as|if|else|def|return|for|in|while|raise|not)\b|\b(?:print|format|float|abs|max|min)\b|\b\d+(?:\.\d*)?(?:[Ee][+-]?\d+)?\b/g)){
   const v=token[0],cls=v[0]==='#'?'c':/^['"]/.test(v)?'s':/^\d/.test(v)?'n':/^(print|format|float|abs|max|min)$/.test(v)?'b':'k';
   out+=html(line.slice(idx,token.index))+'<span class="'+cls+'">'+html(v)+'</span>';idx=token.index+v.length;
  }
  return out+html(line.slice(idx));
 };
 buttons.splice(0,buttons.length,...document.querySelectorAll('.ct-run'));
 for(const panel of document.querySelectorAll('.codetabs')){
  const q=s=>panel.querySelector(s),all=s=>[...panel.querySelectorAll(s)],tabs=all('.ct-tab'),views=all('.ct-panel'),copy=q('.ct-copy'),btn=q('.ct-run'),reset=q('.ct-reset'),status=q('.ct-status'),mine=q('.ct-mine'),box=q('.ct-edit'),pre=q('pre'),initial=pre.textContent,x=+panel.dataset.driver,m=+panel.dataset.target,plot=q('.ct-chart'),toggle=q('.ct-plot');
  const input=document.createElement('textarea');
  input.spellcheck=false;input.autocapitalize='off';input.setAttribute('autocorrect','off');input.setAttribute('aria-label','Python for example '+panel.dataset.letter);input.setAttribute('aria-describedby',q('.ct-tip').id);input.value=initial;
  pre.setAttribute('aria-hidden','true');box.append(input);
  let last=null;
  function message(s,error=false){status.textContent=s;status.classList.toggle('error',error)}
  function closePlot(){plot.hidden=true;toggle.setAttribute('aria-expanded','false');toggle.textContent='Show plot'}
  function edit(){
   pre.innerHTML=input.value.split('\n').map((v,i)=>'<span class="ct-row"><span class="ct-num">'+(i+1)+'</span><span class="ct-txt">'+(colour(v)||'&nbsp;')+'</span></span>').join('');
   last=null;reset.disabled=input.value===initial;mine.hidden=true;message('');closePlot()
  }
  input.addEventListener('input',edit);edit();

  function vals(){
   if(last)return last;
   return d.inputs.map((_,i)=>{
    const found=input.value.split('\n').filter(v=>v.trimStart().startsWith('B'+(i+5)+' '));
    if(found.length!==1)return NaN;
    const v=found[0].split('#')[0].split('=')[1]?.trim();
    return v?Number(v):NaN
   })
  }
  const bounds=v=>d.inputs.findIndex((r,i)=>!Number.isFinite(v[i])||v[i]<r[2]||v[i]>r[3]);
  btn.onclick=()=>{
   const source=input.value;mine.hidden=true;message(worker?'Running…':'Loading Python…');closePlot();
   run(btn,source,({output,error,values})=>{
    if(input.value!==source){message('The code changed. Run again to update the result.');return}
    if(error){message(error,true);return}
    last=values;const bad=bounds(last);
    message(bad<0?'Run complete.':('Check B'+(bad+5)+' against the stated input range before interpreting this result.'),bad>=0);
    q('.ct-mine code').textContent=output||'No printed output.';mine.hidden=false
   })
  };
  reset.onclick=()=>{if(btn.classList.contains('stop'))stop('Stopped');input.value=initial;edit();input.focus({preventScroll:true})};
  q('.ct-try').onclick=()=>{
   let lines=initial.split('\n');lines[3+x]='B'+(5+x)+' = '+panel.dataset.trial+'  #'+lines[3+x].split('#')[1];
   input.value=lines.join('\n');edit();message('Changed B'+(5+x)+'. Press Run to calculate.');panel.scrollIntoView({block:'start'})
  };
  toggle.onclick=()=>{
   if(!plot.hidden)return closePlot();
   const v=vals(),bad=bounds(v);
   plot.hidden=false;toggle.setAttribute('aria-expanded','true');toggle.textContent='Hide plot';
   if(bad>=0){plot.textContent='Enter a value for B'+(bad+5)+' in the stated range, then run the code before plotting.';return}
   chart(plot,[{label:'Example '+panel.dataset.letter+' inputs',v,points:curve(v,x,401)}],x,m)
  };
  tabs.forEach((b,i)=>{
   b.onclick=()=>{
    tabs.forEach((t,j)=>{t.setAttribute('aria-selected',String(i===j));t.tabIndex=i===j?0:-1;views[j].hidden=i!==j});
    btn.hidden=reset.hidden=!!i;copy.textContent='Copy';
   };
   b.onkeydown=ev=>{if(['ArrowLeft','ArrowRight','Home','End'].includes(ev.key)){
    ev.preventDefault();let t=tabs[ev.key==='Home'?0:ev.key==='End'?1:1-i];t.click();t.focus()
   }}
  });
  copy.onclick=async()=>{
   const txt=views[0].hidden?all('table.xl tbody tr').map(r=>[...r.querySelectorAll('td')].map(c=>c.textContent).join('\t')).join('\n'):input.value;
   try{await navigator.clipboard.writeText(txt);copy.textContent='Copied'}
   catch{
    const t=document.createElement('textarea');t.value=txt;t.setAttribute('aria-label','Select and copy');t.style.width='100%';panel.append(t);t.select();
    if(document.execCommand('copy')){copy.textContent='Copied';t.remove()}
    else{copy.textContent='Select and copy';t.onblur=()=>t.remove()}
   }
   setTimeout(()=>copy.textContent='Copy',1800)
  }
 }
}
})();
