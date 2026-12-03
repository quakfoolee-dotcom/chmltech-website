/* Canada SME outlook series Part 4: calculator (source: content/articles/econ/p4.py, written by econ_articles.py). Needs econ.js. */
(function(){
const t=document.getElementById('hm');if(!t)return;const tb=t.tBodies[0];const rows=[...tb.rows];
document.querySelectorAll('.hm-filter button').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('.hm-filter button').forEach(x=>{x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b?'true':'false');});
 const f=b.dataset.f;rows.forEach(r=>{r.hidden=!(f==='all'||r.dataset.net===f);});}));
let last=-1,dir=1;
document.querySelectorAll('.hm-sort').forEach(b=>b.addEventListener('click',()=>{const c=+b.dataset.col;dir=(c===last)?-dir:1;last=c;
 document.querySelectorAll('.hm-sort').forEach(x=>{x.classList.toggle('on',x===b);x.parentElement.setAttribute('aria-sort',x===b?(dir>0?'ascending':'descending'):'none');});
 rows.slice().sort((a,z)=>dir*((+a.cells[c+1].dataset.v)-(+z.cells[c+1].dataset.v))).forEach(r=>tb.appendChild(r));}));
})();
