(()=>{
let stage=document.querySelector('#preview'),scene,bar=document.querySelector('#switch'),cap=document.querySelector('#caption')
function show(n){
 scene?.destroy()
 bar.querySelectorAll('button').forEach((b,i)=>b.setAttribute('aria-pressed',n===i+1))
 stage.innerHTML='<canvas aria-hidden="true"></canvas><canvas class="glass" tabindex="0" aria-label="Drag to rotate. Use the arrow keys to turn."></canvas><div class="labels"></div>'
 let r=rigs[n]
 document.querySelector('#open').href='lessons/lab-0'+n+'.html#simulation'
 cap.textContent=r.name+' · Drag to turn'
 scene=mountBench(stage,n,r.parts,i=>{scene.inspect(i);cap.textContent=r.parts[i][0]+' · '+r.parts[i][1]},{flow:10,dp:3,guard:true,load:70,trip:true,records:true,ref:50,indicated:52.3,current:12.368,mass:.2,tin:20,tout:28})
}
for(let i=1;i<5;i++){let b=document.createElement('button');b.textContent='LAB0'+i;b.onclick=()=>show(i);bar.append(b)}
show(3)
})()
