(()=>{
 const root=document.getElementById('sequence'),buttons=[...root.querySelectorAll('button[data-pick]')],lines=[...document.querySelectorAll('.mathline')];
 const msg=document.createElement('p');msg.className='case-warning';msg.setAttribute('role','status');root.querySelector('.switchseq').after(msg)
 function showWarning(){const j='ABC'.indexOf(root.dataset.case);msg.textContent=warning(j===2?solve(model.third):model.v[j]);msg.hidden=!msg.textContent}
 showWarning()
 function fit(){
  const h=document.querySelector('header');
  root.style.setProperty('--seqtop',h&&['sticky','fixed'].includes(getComputedStyle(h).position)?h.offsetHeight+'px':'0px');
  const shown=lines.filter(x=>x.clientWidth);
  for(const x of shown)x.firstElementChild.style.zoom='';
  const sizes=shown.map(x=>Math.min(1,(x.clientWidth-6)/Math.max(1,x.firstElementChild.getBoundingClientRect().width)));
  shown.forEach((x,i)=>{if(sizes[i]<1)x.firstElementChild.style.zoom=sizes[i]})
  root.dataset.ready='yes'
 }
 let pending;function resize(){cancelAnimationFrame(pending);pending=requestAnimationFrame(fit)}
 for(const b of buttons)b.onclick=()=>{
  const edge=root.querySelector('.switchseq').getBoundingClientRect().bottom;
  let current=[...root.querySelectorAll('.calcstep')].find(x=>x.getBoundingClientRect().bottom>edge);
  const top=current?.getBoundingClientRect().top;
  root.dataset.case=b.dataset.pick;showWarning();
  for(const x of buttons)x.setAttribute('aria-pressed',x===b)
  fit();if(current&&top<edge+16)window.scrollBy({top:current.getBoundingClientRect().top-top,behavior:'instant'})
 }
 document.addEventListener('toggle',resize,true);window.addEventListener('resize',resize);document.fonts.ready.then(resize);fit()
})()
