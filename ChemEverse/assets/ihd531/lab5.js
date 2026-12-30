(()=>{
const by=id=>document.getElementById(id),src=by('source'),initial=src.value,run=by('runpy'),reset=by('resetpy'),out=by('pyout'),sheet=by('excelpanel'),python=by('pypanel'),grid=by('sheet'),choices=[...document.querySelectorAll('.mcq')];
const enc=t=>t.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
const paint=()=>{const lines=src.value.split('\n');by('lines').textContent=lines.map((_,i)=>i+1).join('\n');by('paint').innerHTML=enc(src.value).replace(/(#.*|"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|\b(?:def|import|from|for|in|return|if|else|assert|and|or|not|as|while|True|False|None)\b|\b(?:print|solve|round|log|min|max)\b|\b\d+(?:\.\d+)?\b)/g,t=>'<span class="'+(t[0]==='#'?'comment':/^['"]/.test(t)?'string':/^\d/.test(t)?'number':'keyword')+'">'+t+'</span>')+'\n';sync();reset.disabled=initial===src.value}
function sync(){by('paint').style.transform='translate('+(-src.scrollLeft)+'px,'+(-src.scrollTop)+'px)';by('lines').style.transform='translateY('+(-src.scrollTop)+'px)'}
src.oninput=()=>{if(worker)stop();out.hidden=true;paint()};src.onscroll=sync;paint()
src.onkeydown=e=>{if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();run.click()}}
let worker,timer
function stop(){clearTimeout(timer);if(worker)worker.terminate();worker=null;run.textContent='Run'}
run.onclick=()=>{if(worker){stop();out.textContent='Stopped';return}
 out.hidden=false;out.textContent='Running…';run.textContent='Stop'
 try{const url=URL.createObjectURL(new Blob([window.ihdRuntime],{type:'text/javascript'}));worker=new Worker(url);URL.revokeObjectURL(url)
 worker.onmessage=e=>{out.textContent=e.data||'Finished without printed output.';stop()}
 worker.onerror=e=>{out.textContent='Python could not start. '+(e.message||'Use the Python files in the student ZIP.');stop()}
 timer=setTimeout(()=>{stop();out.textContent='Stopped after 12 seconds. Check the loop bounds.'},12000);worker.postMessage(src.value)
 }catch(e){stop();out.textContent=e.message}}
reset.onclick=()=>{stop();src.value=initial;src.scrollTop=src.scrollLeft=0;paint();out.hidden=true}
function selectTab(py){python.hidden=!py;sheet.hidden=py;by('pytools').hidden=!py;by('xltools').hidden=py;by('pyselect').setAttribute('aria-selected',py);by('xlselect').setAttribute('aria-selected',!py);if(py)paint()}
by('pyselect').onclick=()=>selectTab(true);by('xlselect').onclick=()=>selectTab(false)
for(const id of ['pyselect','xlselect'])by(id).onkeydown=e=>{if(['ArrowLeft','ArrowRight'].includes(e.key)){e.preventDefault();const a=by(id==='xlselect'?'pyselect':'xlselect');a.click();a.focus()}}
by('copycode').onclick=async e=>{const b=e.currentTarget;try{await navigator.clipboard.writeText(src.value);b.textContent='Copied'}catch{src.focus();src.select();b.textContent=document.execCommand('copy')?'Copied':'Selected'}setTimeout(()=>b.textContent='Copy',1800)}
const res=[...grid.querySelectorAll('tr[data-result]')]
function recalc(){
 let invalid=[],alerts=[]
 for(let j=0;j<3;j++){const a=[...grid.querySelectorAll('input[data-col="'+j+'"]')];let ok=a.every(t=>t.checkValidity());if(!ok)invalid.push('ABC'[j]);let values=ok?solve(a.map(t=>t.valueAsNumber)):null
 if(ok&&warning(values))alerts.push('Case '+'ABC'[j]+' · '+warning(values))
 for(let row of res){let b=row.querySelectorAll('button')[j];b.textContent=ok?fmt(values[row.dataset.result]):'—'
 b.setAttribute('aria-label',[b.dataset.cell,row.cells[1].textContent,b.textContent+' '+row.cells[2].textContent,'View formula'].join(' · '))}}
 by('xlstatus').classList.toggle('has-warning',!!(invalid.length||alerts.length))
 by('xlstatus').textContent=[invalid.length?'Check highlighted inputs in '+invalid.join(', '):'Select a result to inspect its Excel formula.',...alerts].join(' ')}
grid.oninput=()=>{by('formula').textContent='';recalc()};by('xlreset').onclick=()=>{grid.querySelectorAll('input').forEach(t=>t.value=t.defaultValue);by('formula').textContent='';recalc()}
grid.onclick=e=>{const b=e.target.closest('button');if(b)by('formula').textContent=b.dataset.cell+'  '+b.dataset.fx};recalc()
const graded=by('graded')
function clearScore(){by('score').textContent='';for(let q of choices){q.classList.remove('success','miss');q.querySelector('output').hidden=true;q.querySelectorAll('label').forEach(l=>l.classList.remove('right','wrong'))}}
graded.onchange=clearScore;graded.onreset=clearScore
graded.onsubmit=e=>{e.preventDefault();let total=0,missing=0;for(const q of choices){const sel=q.querySelector('input:checked'),ans=q.querySelector('input[data-key]'),ok=sel===ans;if(!sel)missing++;if(ok)total++
 q.classList.add(ok?'success':'miss');ans.closest('label').classList.add('right');if(sel&&!ok)sel.closest('label').classList.add('wrong')
 let msg=q.querySelector('output');msg.hidden=false;msg.textContent=(ok?'Correct. ':sel?'Incorrect. ':'Unanswered. ')+'Answer: '+ans.closest('label').textContent.trim()+'. '+q.dataset.why}
 by('score').textContent=total+' of '+choices.length+' correct · '+total*10+'%'+(missing?' · '+missing+' unanswered':'');by('score').focus()}
})()
