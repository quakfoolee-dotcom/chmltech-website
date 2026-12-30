(()=>{
let stage=document.querySelector('#preview'),scene,bar=document.querySelector('#switch'),cap=document.querySelector('#caption')
function show(n){
 scene?.destroy()
 bar.querySelectorAll('button').forEach((b,i)=>b.setAttribute('aria-pressed',n===i+9))
 stage.innerHTML='<canvas aria-hidden="true"></canvas><canvas class="glass" tabindex="0" aria-label="Drag to rotate. Use the arrow keys to turn."></canvas><div class="labels"></div>'
 let r=rigs[n]
 document.querySelector('#open').href='lessons/lab-'+String(n).padStart(2,'0')+'.html#simulation'
 cap.textContent=r.name+' · Drag to turn'
 scene=mountBench(stage,n,r.parts,i=>{scene.inspect(i);cap.textContent=r.parts[i][0]+' · '+r.parts[i][1]},{flow:n===9?12:n===10?25.816:35,dp:n===9?2384.3:n===10?6000:5914.86,mass:13.166,meter:1,rpm:3000,watts:149.53,head:20.325,velocity:.3,diameter:n===9?15:.7,height:.5,fluidized:false})
}
for(let i=9;i<13;i++){let b=document.createElement('button');b.textContent='LAB'+String(i).padStart(2,'0');b.onclick=()=>show(i);bar.append(b)}
show(9)
})()
