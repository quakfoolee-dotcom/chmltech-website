(()=>{
let stage=document.querySelector('#preview'),scene,bar=document.querySelector('#switch'),cap=document.querySelector('#caption')
function show(n){
 scene?.destroy()
 bar.querySelectorAll('button').forEach((b,i)=>b.setAttribute('aria-pressed',n===i+13))
 stage.innerHTML='<canvas aria-hidden="true"></canvas><canvas class="glass" tabindex="0" aria-label="Drag to rotate. Use the arrow keys to turn."></canvas><div class="labels"></div>'
 let r=rigs[n]
 document.querySelector('#open').href='lessons/lab-'+String(n).padStart(2,'0')+'.html#simulation'
 cap.textContent=r.name+' · Drag to turn'
 scene=mountBench(stage,n,r.parts,i=>{scene.inspect(i);cap.textContent=r.parts[i][0]+' · '+r.parts[i][1]},{measured:[20,2.4933,17.29737,55.19877][n-13],flux:n===13?800:10000,thickness:20,re:30000,bore:25,thi:70,tho:48.2204,tci:20,tco:37.42369,delivered:36.5525,counter:1,seconds:120})
}
for(let i=13;i<17;i++){let b=document.createElement('button');b.textContent='LAB'+String(i).padStart(2,'0');b.onclick=()=>show(i);bar.append(b)}
show(13)
})()
