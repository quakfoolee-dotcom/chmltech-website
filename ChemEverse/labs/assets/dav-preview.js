(()=>{
let stage=document.querySelector('#preview'),scene,bar=document.querySelector('#switch'),cap=document.querySelector('#caption')
function show(n){
 scene?.destroy()
 bar.querySelectorAll('button').forEach((b,i)=>b.setAttribute('aria-pressed',n===i+5))
 stage.innerHTML='<canvas aria-hidden="true"></canvas><canvas class="glass" tabindex="0" aria-label="Drag to rotate. Use the arrow keys to turn."></canvas><div class="labels"></div>'
 let r=rigs[n]
 document.querySelector('#open').href='lessons/lab-0'+n+'.html#simulation'
 cap.textContent=r.name+' · Drag to turn'
 scene=mountBench(stage,n,r.parts,i=>{scene.inspect(i);cap.textContent=r.parts[i][0]+' · '+r.parts[i][1]},{source:13,rate:10,measured:20,mass:100.5,shift:1,load:6,temp:35.6,feed:2,rpm:400,yieldPct:65})
}
for(let i=5;i<9;i++){let b=document.createElement('button');b.textContent='LAB0'+i;b.onclick=()=>show(i);bar.append(b)}
show(8)
})()
