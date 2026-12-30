function score(n){try{return localStorage.getItem('lab:v1:score:'+(n<=24?'v2:':'')+n)}catch{return null}}
for(let e of document.querySelectorAll('[data-progress],[data-start]')){
 let i=+(e.dataset.progress||e.dataset.start),a=[i,i+1,i+2,i+3],done=a.filter(j=>score(j)!==null);
 if(done.length){if(e.dataset.progress)e.textContent=done.length+' / 4 quizzes graded';else{let j=a.find(k=>score(k)===null);e.textContent=j?'Resume course':'Review course';if(j)e.href='lessons/lab-'+String(j).padStart(2,'0')+'.html'}}
}
for(let e of document.querySelectorAll('[data-score]'))if(score(e.dataset.score)!==null)e.textContent='Latest quiz · '+score(e.dataset.score)+(e.dataset.score<=24?'/15':'/10')
