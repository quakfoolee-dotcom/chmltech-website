(()=>{
const dlg=document.createElement('dialog')
dlg.setAttribute('aria-labelledby','plateTitle')
dlg.className='viewer'
dlg.innerHTML='<div class="tools"><b id="plateTitle"></b><div><button type="button" aria-label="Zoom out">−</button><button type="button">Fit</button><button type="button" aria-label="Zoom in">+</button><button type="button">Close</button></div></div><div class="sheet" tabindex="0" aria-label="Drawing, scroll to inspect enlarged details"><img alt=""></div>'
document.body.append(dlg)
const sheet=dlg.querySelector('.sheet'),img=sheet.querySelector('img'),title=dlg.querySelector('b')
const [less,fit,more,done]=dlg.querySelectorAll('button')
let width=0,owner
function size(n){
 const before=img.clientWidth||1,x=(sheet.scrollLeft+sheet.clientWidth/2)/before,y=(sheet.scrollTop+sheet.clientHeight/2)/before
 const min=Math.min(sheet.clientWidth,sheet.clientHeight*img.naturalWidth/img.naturalHeight)
 width=Math.min(3600,Math.max(min,n||0))
 img.style.width=width+'px';sheet.scrollLeft=x*width-sheet.clientWidth/2;sheet.scrollTop=y*width-sheet.clientHeight/2
 less.disabled=width<=min+1;more.disabled=width>=3600
}
less.onclick=()=>size(width/1.42);more.onclick=()=>size(width*1.42);fit.onclick=()=>size(0)
done.onclick=()=>dlg.close()
dlg.addEventListener('close',()=>{if(owner)owner.focus({preventScroll:true})})
dlg.onclick=e=>{if(e.target===dlg)dlg.close()}
for(const a of document.querySelectorAll('a[data-title]'))a.addEventListener('click',e=>{
 if(e.ctrlKey||e.metaKey||e.shiftKey||!dlg.showModal)return
 e.preventDefault();owner=a;title.textContent=img.alt=a.dataset.title
 img.onload=()=>{size(sheet.clientWidth<610?Math.min(950,sheet.clientWidth*2):0);sheet.scrollTo(0,0)}
 img.src=a.href;dlg.showModal();done.focus()
})
})()
