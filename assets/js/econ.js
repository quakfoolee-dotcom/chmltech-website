/* Canada SME outlook series (V5.105): shared calculator helpers (number formats, sliders, presets), based on wc.js. Each part's calculator is in econ1.js ... econ6.js. */
const neg=v=>v<0?'−':'';
const fmt={
 money:v=>{const a=Math.abs(v);const s=neg(v);if(a<500)return s+'$'+Math.round(a).toLocaleString('en-CA');return a>=1e6?s+'$'+(a/1e6).toFixed(2)+'M':s+'$'+Math.round(a/1000).toLocaleString('en-CA')+'k'},
 money0:v=>neg(v)+'$'+Math.round(Math.abs(v)).toLocaleString('en-CA'),
 days:v=>{const r=Math.round(v);return neg(r)+Math.abs(r)+(Math.abs(r)===1?' day':' days')},
 int:v=>{const r=Math.round(v);return neg(r)+Math.abs(r)},
 pct:v=>neg(v)+Math.abs(v*100).toFixed(1)+'%', pct0:v=>neg(v)+Math.round(Math.abs(v)*100)+'%',
 num:v=>(+v).toLocaleString('en-CA'), x:v=>(+v).toFixed(1)+'×'
};
function sliderOut(el){const o=document.getElementById(el.id+'_o');const f=el.dataset.fmt;const u=el.dataset.unit||'';
 let v=+el.value;let s;
 if(f==='m')s='$'+v.toFixed(1)+'M';else if(f==='k')s=v>=1000?'$'+(v/1000).toFixed(2)+'M':'$'+v.toLocaleString('en-CA')+'k';else if(f==='pts')s=v.toFixed(2)+' pts';else if(f==='usd')s='$'+v.toLocaleString('en-CA')+u;else if(f==='pct')s=String(v).replace('-','−')+'%';else if(f==='pct1')s=v.toFixed(1)+'%';else if(f==='days')s=v+(v===1?' day':' days');else s=v.toLocaleString('en-CA')+u;
 o.textContent=s}
function val(id){return +document.getElementById(id).value}
function setv(id,v){const e=document.getElementById(id);if(!e)return;e.value=v;sliderOut(e)}
function put(id,s,cls){const e=document.getElementById(id);if(!e)return;e.textContent=s;if(cls!==undefined){e.parentElement.classList.remove('good','bad');if(cls)e.parentElement.classList.add(cls)}}
function wireCalc(update,presets){
 document.querySelectorAll('.calc input[type=range]').forEach(el=>{sliderOut(el);el.addEventListener('input',()=>{sliderOut(el);document.querySelectorAll('.presets button').forEach(b=>b.classList.remove('on'));update()})});
 document.querySelectorAll('.presets button').forEach(b=>b.addEventListener('click',()=>{const p=presets[b.dataset.preset];Object.entries(p).forEach(([k,v])=>setv(k,v));document.querySelectorAll('.presets button').forEach(x=>x.classList.toggle('on',x===b));update()}));
 const first=document.querySelector('.presets button');if(first)first.classList.add('on');
 update()}
