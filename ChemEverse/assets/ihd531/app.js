const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s)),fmt=x=>Math.abs(x)<1e-10?"0":Number(x.toPrecision(6)).toLocaleString('en-CA',{maximumSignificantDigits:6})
const studyKey='chemeverse:study:v1',doneKey='chemeverse:done:v1'
function readStudy(){return {version:1,recent:[],bookmarks:[],attempts:[],...JSON.parse(localStorage.getItem(studyKey)||'{}')}}
function writeStudy(v){localStorage.setItem(studyKey,JSON.stringify(v))}
function slugIHD(k){return k.toLowerCase().replace(/^ihd/,'ihd-')}
function read(k){try{
 if(k==='theme')return localStorage.getItem('chemeverse:theme')
 if(/^IHD[0-9]{2}$/.test(k))return JSON.parse(localStorage.getItem(doneKey)||'[]').includes(slugIHD(k))?'1':'0'
 if(k.startsWith('saved-'))return readStudy().bookmarks.includes(slugIHD(k.slice(6)))?'1':'0'
 return localStorage.getItem('ihd-'+k)
}catch{}}
function put(k,v){try{
 if(k==='theme'){localStorage.setItem('chemeverse:theme',v);return}
 if(/^IHD[0-9]{2}$/.test(k)){const done=new Set(JSON.parse(localStorage.getItem(doneKey)||'[]'));if(v==='1')done.add(slugIHD(k));else done.delete(slugIHD(k));localStorage.setItem(doneKey,JSON.stringify([...done]));return}
 if(k.startsWith('saved-')){const state=readStudy(),id=slugIHD(k.slice(6));state.bookmarks=state.bookmarks.filter(x=>x!==id);if(v==='1')state.bookmarks.unshift(id);writeStudy(state);return}
 localStorage.setItem('ihd-'+k,v)
}catch{}}
if($('#graded')){
 const slug=slugIHD(model.code)
 try{let state=readStudy();state.recent=[slug,...state.recent.filter(v=>v!==slug)].slice(0,12);writeStudy(state)}catch{}
 $('#graded').addEventListener('submit',()=>{try{
 const q=$$('#graded fieldset'),missed=q.map((el,i)=>el.querySelector('input[data-key]:checked')?0:i+1).filter(Boolean)
 const state=readStudy();state.attempts=[{slug,time:Date.now(),right:q.length-missed.length,total:q.length,missed},...state.attempts].slice(0,500);writeStudy(state)
 }catch{}})
}
document.body.classList.toggle('dark',read('theme')==='dark')
$('#theme').onclick=()=>put('theme',document.body.classList.toggle('dark')?'dark':'light')
if($('#find')){$('#find').oninput=e=>$$('.track').forEach(t=>t.style.display=t.textContent.toLowerCase().includes(e.target.value.toLowerCase())?'':'none');let done=0;$$('.track').forEach(t=>{if(read(t.dataset.code)==='1'){t.lastElementChild.textContent='✓';done++}});$('#progress').textContent=done+' of 20 complete'}
if($('#sim')){
let a=model.a,b=model.b,v=[...model.v,solve(model.third)],k=0,x=0,y=1,o=b.length-1,history=[]
const vals=()=>$$('.controls input').map(e=>e.valueAsNumber)
const go=i=>{k=i;$$('.controls input').forEach((t,j)=>t.value=(i===2?model.third[j]:a[j][3+i]));$('#case').textContent='Case '+('ABC'[k]);$('#ca').classList.toggle('primary',k===0);$('#cb').classList.toggle('primary',k===1);$('#ca').setAttribute('aria-pressed',String(k===0));$('#cb').setAttribute('aria-pressed',String(k===1));$('#cc').classList.toggle('primary',k===2);$('#cc').setAttribute('aria-pressed',String(k===2));render()}
$('#cc').onclick=()=>go(2);$('#ca').onclick=()=>go(0);$('#cb').onclick=()=>go(1);$('#reset').onclick=()=>go(k)
function opts(t,arr,j){$(t).innerHTML=arr.map((r,i)=>'<option value="'+i+'">'+r[1]+' ('+r[2]+')</option>').join('');$(t).value=j}
x=a.findIndex(t=>t[3]!==t[4]);if(x<0)x=0;y=x===0?1:0
o=b.findIndex(t=>t[0]===({IHD01:"gap",IHD04:"bound",IHD07:"heating",IHD08:"medium",IHD10:"actual",IHD14:"available",IHD15:"fuel",IHD18:"cost"}[model.code]||b[o][0]));if(model.code==="IHD03")y=1;if(model.code==="IHD05")y=3
opts('#axis',a,x);opts('#other',a,y);opts('#metric',b,o)
$('#axis').onchange=e=>{x=+e.target.value;if(x===y)y=(x+1)%a.length;$('#other').value=y;render()}
$('#other').onchange=e=>{y=+e.target.value;if(y===x)x=(y+1)%a.length;$('#axis').value=x;render()}
$('#metric').onchange=e=>{o=+e.target.value;render()}
const C='#204bbb',T='#007860',R='#b05312',D='#19344a'
function label(x,y,t,col=D,sz=17,anch='start'){return '<text x="'+x+'" y="'+y+'" fill="'+col+'" font-family="Arial,sans-serif" text-anchor="'+anch+'" font-size="'+sz+'">'+String(t).replaceAll('&','&amp;').replaceAll('<','&lt;')+'</text>'}
function line(x,y,X,Y,c='#c9d6e1',w=1){return '<path stroke="'+c+'" stroke-width="'+w+'" d="M'+x+' '+y+' L'+X+' '+Y+'"/>'}
function plot(id,s,title){let svg='<svg xmlns="http://www.w3.org/2000/svg" width="860" height="426" viewBox="0 0 860 426"><rect width="860" height="426" fill="white"/>'+label(22,32,title,D,Math.min(21,Math.floor(810/Math.max(title.length*.55,1))))+s+'</svg>';$(id).src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg);$(id).alt=title}
let grid=[]
function render(){
let z=vals()
if($$('.controls input').some(t=>!t.checkValidity())){$('#notice').textContent='Outside the model range. Results below retain the last valid inputs.';return}
let res=solve(z),key=b[o][0],u=b[o][2],r=res[key]
$('#notice').textContent=z.some((t,j)=>t!==(k===2?model.third[j]:a[j][3+k]))?'Edited from Case '+('ABC'[k]):'Reference settings'
$('#results').innerHTML=[...new Set([o,b.length-2,b.length-3])].map(i=>'<div>'+b[i][1]+'<strong>'+fmt(res[b[i][0]])+' '+b[i][2]+'</strong></div>').join('')
$('#ledger').innerHTML=b.map(([n,l,u])=>'<tr><td>'+l+'</td><td>'+fmt(res[n])+'</td><td>'+u+'</td></tr>').join('')
$('#warning').textContent=warning(res);let point=(j,i,N)=>a[j][5]+(a[j][6]-a[j][5])*i/N
let test=(h,j=null)=>{let t=z.slice();t[x]=h;if(j!==null)t[y]=j;return solve(t)[key]}
let series=Array.from({length:41},(_,i)=>test(point(x,i,40)))
let lo=Math.min(...series),hi=Math.max(...series),span=hi-lo||1,py=t=>315-218*(t-lo)/span
let s=label(24,61,b[o][1]+' ('+u+')',T,16)
for(let j=0;j<=4;j++){let yy=315-j*54.5;s+=line(126,yy,817,yy)+label(114,yy+6,fmt(lo+span*j/4),D,16,'end')+label(126+j*172.5,346,fmt(point(x,j,4)),D,16,'middle')}
series.slice(1).forEach((t,j)=>s+=line(126+17.25*j,py(series[j]),126+17.25*(j+1),py(t),C,3))
s+='<circle fill="'+R+'" stroke="white" stroke-width="2" r="8" cx="'+(126+690*(z[x]-a[x][5])/(a[x][6]-a[x][5]))+'" cy="'+py(r)+'"/>'+label(450,392,a[x][1]+' ('+a[x][2]+')',D,Math.min(18,Math.floor(740/((a[x][1].length+a[x][2].length+3)*.55))),'middle')
plot('#response',s,'Response curve  /  orange marks the current setting')
grid=[];for(let j=0;j<5;j++)for(let i=0;i<5;i++){let h=point(x,i,4),q=point(y,4-j,4);let zz=z.slice();zz[x]=h;zz[y]=q;grid.push([h,q,test(h,q),warning(solve(zz))?"*":""])}
lo=Math.min(...grid.map(t=>t[2]));hi=Math.max(...grid.map(t=>t[2]))
s=label(22,60,'Rows ↑  '+a[y][1]+' ('+a[y][2]+')',T,17)
grid.forEach(([h,q,t],j)=>{let xx=152+137*(j%5),yy=79+50*Math.floor(j/5),f=(t-lo)/(hi-lo||1);s+='<rect x="'+xx+'" y="'+yy+'" width="135" height="48" fill="hsl(207, 64%, '+(96-f*68)+'%)"/>'+label(xx+68,yy+31,fmt(t)+grid[j][3],f>.55?'white':D,16,'middle');if(j%5===0)s+=label(141,yy+31,fmt(q),D,16,'end');if(j>=20)s+=label(xx+68,355,fmt(h),D,16,'middle')})
plot('#map',s+label(470,398,'Columns →  '+a[x][1]+' ('+a[x][2]+')',D,17,'middle'),'Operating map  /  '+b[o][1]+' ('+u+')')
let bars=a.map((q,j)=>{let t=z.slice();t[j]=q[5];let low=solve(t)[key];t[j]=q[6];return [q[0],low,solve(t)[key]]})
let mx=Math.max(...bars.flatMap(t=>t.slice(1).map(h=>Math.abs(h-r))),1e-9)
s=label(25,62,'Low setting • blue     High setting • brown',D,16)+label(482,62,'Change in '+key+' ('+u+')',D,15,'middle')+line(482,78,482,386)
bars.forEach(([l,h,g],i)=>{let yy=103+i*255/Math.max(1,bars.length-1);s+=label(22,yy+4,l)+line(482,yy-6,482+237*(h-r)/mx,yy-6,C,8)+line(482,yy+6,482+237*(g-r)/mx,yy+6,R,8)+label(837,yy+5,fmt(g-h),D,15,'end')})
s+=label(245,400,fmt(-mx),D,14,'middle')+label(482,400,'0',D,14,'middle')+label(719,400,fmt(mx),D,14,'middle');plot('#sense',s,'One input at a time  /  right column shows high minus low')
let rows=b.slice(Math.max(0,b.length-6));s=label(22,62,'A • blue      B • teal      C • orange      Shared scale within each row only',D,17)
rows.forEach(([n,l,u],i)=>{let yy=95+i*56,mm=Math.max(...v.map(t=>Math.abs(t[n])),1e-8);s+=label(18,yy,l,D,15)+label(18,yy+18,u,T,14)+line(530,yy-20,530,yy+25);v.forEach((t,j)=>s+=line(530,yy-13+j*16,530+170*t[n]/mm,yy-13+j*16,[C,T,R][j],8)+label(832,yy-8+j*16,fmt(t[n]),[C,T,R][j],15,'end'))})
plot('#compare',s,'Cases A, B and C  /  signed results')
}
$('#csv').onclick=()=>{let link=document.createElement('a');link.download=model.code+'-map.csv';link.href='data:text/csv;charset=utf-8,'+encodeURIComponent([[a[x][0],a[y][0],b[o][0],"constraint"],...grid].map(t=>t.join(',')).join('\n'));link.click()}
$$('.controls input').forEach(t=>t.oninput=render)
go(0)
const d=$('dialog')
$$('figure img').forEach((t,i)=>{t.tabIndex=0;t.setAttribute('role','button');t.onclick=()=>{d.querySelector('img').src=t.src;d.querySelector('img').alt=t.alt;d.querySelector('a').href=t.src;d.querySelector('a').download=model.code+'-'+(i+1)+'.svg';d.showModal();zoom(0);d.querySelector('.viewer').scrollTo(0,0)};t.onkeydown=e=>{if(['Enter',' '].includes(e.key)){e.preventDefault();t.click()}}})
function zoom(up){d.querySelector('img').style.width=up?'max(155%,1100px)':'100%';$('#zoom').textContent=up?'Fit drawing':'Zoom in'}
$('#zoom').onclick=()=>zoom($('#zoom').textContent==='Zoom in');$('#close').onclick=()=>d.close();d.addEventListener('click',e=>{if(e.target===d)d.close()})
let done=$('#done')
function show(){done.textContent=read(model.code)==='1'?'Completed ✓ · Undo':'Mark complete'}
done.onclick=()=>{put(model.code,read(model.code)==='1'?'0':'1');show()};show()
}
function warning(v){
if(model.code==='IHD18'&&v.margin < -1e-8)return 'Emissions cap infeasible. The trial cost at maximum heat pump output does not meet the cap.'
if(model.code==='IHD04'&&(v.margin < -1e-8 || v.gross>v.limit+1e-8))return 'Requested temperature is infeasible with this sink. The energy bound alone cannot establish recovery.'
if(model.code==='IHD15'&&v.unserved>1e-8)return 'Service failure. Unserved heat is '+fmt(v.unserved)+' MWh.'
if(model.code==='IHD13'&&Math.min(v.reserve,v.steamreserve)<0)return 'Feeder capacity exceeded by '+(v.reserve<0?'direct heat ':'')+(v.steamreserve<0?'the steam option':'')+'.'
if(model.code==='IHD01'&&v.gap<0)return 'Negative residual. Reconcile the supplied energy, process duties and accumulation.'
if(model.code==='IHD19'&&v.margin<0)return 'The conservative result does not meet the guarantee.'
return ''
}

