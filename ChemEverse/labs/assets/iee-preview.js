(()=>{
let stage=document.querySelector('#preview'),scene,bar=document.querySelector('#switch'),cap=document.querySelector('#caption')
function show(n){
 scene?.destroy()
 bar.querySelectorAll('button').forEach((b,i)=>b.setAttribute('aria-pressed',n===i+21))
 stage.innerHTML='<canvas aria-hidden="true"></canvas><canvas class="glass" tabindex="0" aria-label="Drag to rotate. Use the arrow keys to turn."></canvas><div class="labels"></div>'
 let r=rigs[n]
 document.querySelector('#open').href='lessons/lab-'+String(n).padStart(2,'0')+'.html#simulation'
 cap.textContent=r.name+' · Drag to turn'
 scene=mountBench(stage,n,r.parts,i=>{scene.inspect(i);cap.textContent=r.parts[i][0]+' · '+r.parts[i][1]},{measured:[.090988711195,5.378250967,-3,17.465181058][n-21],minutes:5,qMain:.9,qFast:.1,seconds:60,tanks:3,fast:.1,stepFlow:4,level1:11.757425,feed:100,outletA:63,outletB:40,rpm:2400,hot:70,cold:20,path:1,flow:.2,head:14})
}
for(let i=21;i<25;i++){let b=document.createElement('button');b.textContent='LAB'+String(i).padStart(2,'0');b.onclick=()=>show(i);bar.append(b)}
show(21)
})()
