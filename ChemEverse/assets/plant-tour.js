for(const button of document.querySelectorAll('.overview')){
 const guide=document.getElementById(button.getAttribute('aria-controls'));
 button.addEventListener('click',()=>{
   guide.hidden=!guide.hidden;
   button.setAttribute('aria-expanded',String(!guide.hidden));
   button.textContent=guide.hidden?'View plant overview':'Hide plant overview';
   if(!guide.hidden)button.scrollIntoView({block:'start'});
 });
}
