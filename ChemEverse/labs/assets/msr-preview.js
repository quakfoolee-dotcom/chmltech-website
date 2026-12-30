(()=>{
let stage=document.querySelector('#preview'),scene,bar=document.querySelector('#switch'),cap=document.querySelector('#caption')
function show(n){
 scene?.destroy()
 bar.querySelectorAll('button').forEach((b,i)=>b.setAttribute('aria-pressed',n===i+17))
 stage.innerHTML='<canvas aria-hidden="true"></canvas><canvas class="glass" tabindex="0" aria-label="Drag to rotate. Use the arrow keys to turn."></canvas><div class="labels"></div>'
 let r=rigs[n]
 document.querySelector('#open').href='lessons/lab-'+String(n).padStart(2,'0')+'.html#simulation'
 cap.textContent=r.name+' · Drag to turn'
 scene=mountBench(stage,n,r.parts,i=>{scene.inspect(i);cap.textContent=r.parts[i][0]+' · '+r.parts[i][1]},{measured:[4.99989800248,5.8916405166,.505769230769,.4464199911][n-17],donor:5.0001019975,minutes:n===17?60:20,seconds:60,rpm:300,gas:4,saturation:8,x:.4,yin:.25,reflux:2,temp:305,initial:1,conversion:55.358})
}
for(let i=17;i<21;i++){let b=document.createElement('button');b.textContent='LAB'+String(i).padStart(2,'0');b.onclick=()=>show(i);bar.append(b)}
show(17)
})()
