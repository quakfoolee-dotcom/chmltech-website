const rigHTML='<canvas aria-hidden="true"></canvas><canvas class="glass" tabindex="0" aria-label="3D reactor. Drag or use arrow keys to rotate. Use plus and minus to zoom."></canvas><div class="labels"></div><span id="engine"></span>'
function parts(n,p){
 const a=n+776,r=[],put=(t,name,description)=>r.push([t+'-'+a,name,description])
 put('TK','Feed vessel','Holds the model reactant A. The feed concentration is the basis for conversion.')
 put('P','Feed pump',n===25?'Charges the vessel before the experiment. The pump is off during reaction.':'Sends feed from the tank through the flow transmitter. Q is the total inlet flow.')
 if(n===25)put('XV','Charge isolation valve','Closes at the start of the batch. Check that no arrows enter the reactor.')
 else put('FT','Feed flow transmitter','Read total flow in L/min upstream of the reaction section.')
 if(n===26){
  CRE.sizes(p).forEach((v,j)=>{
   const suffix='802'+'ABCD'[j]
   r.push(['R-'+suffix,'Stirred tank '+(j+1),'Active volume '+v.toFixed(3)+' L. AI-'+suffix+' reads this tank in mol/L. '+(p.route==='Series'?(j===p.N-1?'The outlet mixer receives this concentration.':'The next stage receives this concentration.'):'This branch receives an equal share of the active flow.')])
  })
  r.push(['FV-802B','Bypass valve','Diverts '+(100*p.bypass).toFixed(0)+'% of the feed. The closed line has no moving arrows.'])
  put('MX','Outlet mixer','Combines branch flows and bypass. Use a flow-weighted balance at this point.')
 }else if(n===27){
  put('R','Tubular reactor','Five passes represent a single continuous tube. Length and bore set its volume. The drawing keeps a fixed scale.')
  for(let i=0;i<3;i++)r.push(['AI-803'+'ABC'[i],'Axial analyser','Reads the simulated local concentration at '+(25*(i+1))+'% of reactor length without removing fluid.'])
 }else{
  put('R','Jacketed stirred reactor',n===25?'The vessel holds a fixed, perfectly mixed charge. The temperature controller is ideal.':'Feed enters continuously. The energy model assumes one uniform liquid temperature.')
  put('TV','Jacket utility valve',n===25?'Maintains the prescribed temperature on the virtual bench.':'The jacket removes heat when the liquid is hotter than the utility. UA represents effective thermal conductance.')
  put('TT','Temperature transmitter','Reads the simulated bulk liquid temperature in K.')
  if(n===25)put('SV','Sample valve','This ideal experiment uses an in-situ analyser. The sample valve stays shut, so withdrawal does not change the inventory.')
 }
 put('AI','Concentration analyser','Reads reactant A in mol/L. Apply the specified zero correction before fitting a model.')
 put('DAQ','Data acquisition system','Shows model minutes. Auto-record stores readings in this browser. Download a CSV to retain them elsewhere.')
 return r
}
function sceneInfo(n,p,s,row,running){
 const f=(x,u='')=>Number.isFinite(x)?x.toFixed(3)+u:'—'
 let channels=[p.Q.toFixed(2)+' L/min',...(row.ports||[]).map(v=>f(v))]
 if(n===25||n===28)channels[1]=row.temp.toFixed(1)+' K'
 channels[5]=f(row.y);channels[6]=s.t.toFixed(2)+' min'
 return {...p,...s,channels,running}
}
if(document.querySelector('#preview')){
 const host=document.querySelector('#preview'),bar=document.querySelector('#switch'),cap=document.querySelector('#caption')
 let preview
 function show(n){
  preview?.destroy();host.innerHTML=rigHTML
  const p=CRE.defaults(n),s=CRE.advance(n,p,CRE.initial(n,p),10),reg=parts(n,p)
  preview=mountBench(host,n,reg,i=>{preview.inspect(i);cap.textContent=reg[i][0]+' · '+reg[i][1]},sceneInfo(n,p,s,{ports:s.stages,y:s.c,temp:s.temp},false))
  document.querySelector('#open').href='lessons/lab-'+n+'.html#simulation'
  cap.textContent=['Batch kinetics','CSTR train','Tubular reactor','Thermal response'][n-25]+' · Drag to rotate'
  Array.from(bar.children).forEach((b,i)=>b.setAttribute('aria-pressed',i===n-25))
 }
 for(let i=25;i<=28;i++){let b=document.createElement('button');b.textContent='LAB'+i;b.onclick=()=>show(i);bar.append(b)}
 show(26)
}
