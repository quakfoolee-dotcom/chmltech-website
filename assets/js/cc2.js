/* Consulting case series, case 2: retyping cost calculator (source: content/articles/client_cases.py, written by it). */
(function(){
const ids=['c2o','c2t','c2m','c2r','c2e','c2c'];
const g=id=>+document.getElementById(id).value;
const money=v=>'$'+Math.round(v).toLocaleString('en-CA');
function out(el){const o=document.getElementById(el.id+'_o');let u=el.dataset.u||'';if(u===' times'&&+el.value===1)u=' time';o.textContent=(el.dataset.p||'')+(+el.value).toLocaleString('en-CA')+u;}
function update(){
 const o=g('c2o'),t=g('c2t'),m=g('c2m'),r=g('c2r'),e=g('c2e')/100,c=g('c2c');
 const hrs=o*t*m/60, tc=hrs*12*r, err=o*12*t*e, ec=err*c;
 const hrs1=o*1*m/60, tc1=hrs1*12*r, err1=o*12*1*e, ec1=err1*c;
 document.getElementById('c2_h').textContent=(hrs<10?hrs.toFixed(1):Math.round(hrs).toLocaleString('en-CA'))+' h';
 document.getElementById('c2_tc').textContent=money(tc);
 document.getElementById('c2_er').textContent=Math.round(err).toLocaleString('en-CA')+' · '+money(ec);
 document.getElementById('c2_sv').textContent=money(Math.max(0,(tc+ec)-(tc1+ec1)));
}
document.addEventListener('DOMContentLoaded',function(){
 ids.forEach(function(id){const el=document.getElementById(id);if(!el)return;out(el);el.addEventListener('input',function(){out(el);update();});});
 if(document.getElementById('c2o'))update();
});
})();
