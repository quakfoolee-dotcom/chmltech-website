function areaPick(i){if(i==='focused')return processView();let eq=String(values(E).find(e=>e.a===Number(i))?.id||203);place(Number(i)?'area':'mill',eq);if(sideMode==='inspect')inspect(eq)}
let drawingStream=''
function goDrawing(id,line=''){
 drawingStream=line&&geom.graph7[line]?.sheet===id?line:''
 sheet=id;pct=100;openTab(2)
}
function refreshState(n){selectedMode=Number(n);ticker();vis();report()}
function act(cmd){
 let [action,id]=cmd.split(':')
 switch(action){
 case 'home':place('mill');if(sideMode==='inspect')closeSide();break
 case 'fit':requestFit();break
 case 'front':requestFit(vec(0,.001,1));break
 case 'top':requestFit(vec(0,1,.001));break
 case 'plus':zoom(1.25);break
 case 'minus':zoom(.8);break
 case 'labels':showTags=!showTags;vis();break
 case 'pipes':{
 let traced=scope==='trace'
 if(traced)lab&&sideMode==='lab'?place('experiment',lab.id):place('area',selected)
 pipes=!pipes;vis();if(traced&&sideMode==='inspect')inspect(selected);break}
 case 'flow':flow=!flow;vis();break
 case 'area':areaPick(id);break
 case 'inspect':inspect(selected);break
 case 'unit':pick(id,true);break
 case 'solo':pick(id,true);break
 case 'line':flow=true;pick(id);break
 case 'tab':if(id==='0'&&section&&lab&&sideMode==='lab')enterLab(lab.i,false);else {openTab(id);if(!section&&sideMode==='inspect')inspect(selected)}break
 case 'close':closeSide();break
 case 'resume':enterLab(lab.i,false);break
 case 'lab':enterLab(+id);break
 case 'previous':enterLab(lab.i-1);break
 case 'next':if(lab.i===20)openTab(6);else enterLab(lab.i+1);break
 case 'locate':place('unit',lab.id);break
 case 'trace':flow=true;place('trace',lab.id,lab.line);if(lab.i===16)drawStock(minute);break
 case 'focus':processView();break
 case 'whole':if(sideMode==='inspect')closeSide();place('mill',selected);break
 case 'follow':flow=true;place('trace',E[mill.S[id].a]?mill.S[id].a:mill.S[id].b,id);break
 case 'context':place('area',sideMode==='inspect'?selected:lab.id);if(sideMode==='inspect')inspect(selected);break
 case 'readStream':readStream(id,'',document.querySelector('[data-act="readStream:'+id+'"]'));break
 case 'hideStream':closeStream();break
 case 'reInspect':if(panelOpen)closeStream();else readStream(streamChoice,pickedRow,document.querySelector('[data-act=reInspect]'));break
 case 'allTable':matrixTab=true;matrixZone=0;matrixQuery='';openTab(3);break
 case 'streamTab':matrixTab=id==='matrix';report();break
 case 'focusTable':panelOpen=false;streamChoice=lab.line;pickedRow='';matrixTab=true;matrixZone=-1;matrixQuery='';openTab(3);break
 case 'matrixCSV':exportMatrix();break
 case 'matrixCopy':exportMatrix(true);break
 case 'clearQuery':matrixZone=0;matrixQuery='';report();break
 case 'try':applySetting(lab.test);if(side.clientHeight<580)side.scrollTop=$('metrics').offsetTop-side.offsetTop-70;break
 case 'value':applySetting(+id);break
 case 'reset':enterLab(lab.i);break
 case 'finish':panelOpen=false;streamChoice='';matrixZone=0;matrixQuery=fullQuery='';pickedRow='';fullReset();break
 case 'grid':sweep=true;grid();break
 case 'sweep':sweep=!sweep;plot();break
 case 'play':if(timer)return stopTime();if(minute>=setting+30)minute=0;$('play').textContent='Pause';timer=setInterval(()=>{if(!$('clock'))return stopTime();drawStock(Math.min(setting+30,minute+1));if(minute>=setting+30)stopTime()},115);break
 case 'restart':stopTime();drawStock(setting);break
 case 'balance':stopTime();drawStock(setting+28.2);break
 case 'save':storeRecord();break
 case 'copyCSV':exportCases(true);break
 case 'export':exportCases();break
 case 'clear':storeRecord(true);break
 case 'state':refreshState(+id);break
 case 'drawing':goDrawing(id,cmd.split(':')[2]);break
 case 'smaller':case 'bigger':case 'fitDrawing':pct=action==='fitDrawing'?100:Math.min(600,Math.max(100,pct+(action==='smaller'?-50:50)));if($('sheet').firstElementChild){const img=$('sheet').firstElementChild;img.style.width=pct+'%';if(drawingStream)img.onload?.()}break
 case 'svg':if(drawingData)download(sheet+'.svg',drawingData[sheet],'image/svg+xml');break
 case 'links':matrixTab=false;openTab(3);break
 case 'streamsCSV':csv('KP01-'+mode().name+'.csv',[['KP-01',mill.caseId,mode().name,formatDecision(mill)],columns,...dataRows()]);break
 case 'scheduleCSV':csv('KP01-schedule.csv',[['KP-01',mill.caseId,formatDecision(mill)],['Event','End h','Mean PM factor','Net stock m³','Level %','Paper t','Market ADt','Broke t'],...mill.v10.calendar.log]);break
 case 'price':{
 let a=[0,1,2].map(i=>$('p'+i).valueAsNumber)
 if(a.some(x=>!Number.isFinite(x)||x<0||x>10000))return $('priceStatus').textContent='Enter a value from 0 to 10,000 for each input.'
 prices=a;if(lab?.i===20){trials.clear();sweep=false;gridRun=false}
 $('priceStatus').textContent='Prices applied to this session. Recorded cases retain their original prices.';showCosts();break}
 }
}
document.addEventListener('click',e=>{let b=e.target.closest('[data-act]');if(b)act(b.dataset.act)})
$('start').onclick=()=>enterLab(lab?.i||1,!lab)
document.addEventListener('change',e=>{let {id,value:v}=e.target
 if(id==='area')areaPick(v)
 if(id==='streamName')readStream(v)
 if(id==='zone'){matrixZone=Number(v);refreshMatrix()}
 if(id==='rateUnit'){matrixUnit=Number(v);refreshMatrix(true)}
 if(id==='jump')moveMatrix(v)
 if(id==='equip')v?pick(v,true):areaPick(0)
 if(id==='course')enterLab(+v)
 if(id==='axis'){axis=+v;plot()}
 if(id==='driver'&&lab.choices)applySetting(+v)
 if(id==='state')refreshState(+v)
 if(id==='chooseSheet')goDrawing(v)
})
document.addEventListener('input',e=>{let {id,value:v}=e.target
 if(id==='driver'&&!lab.choices)applySetting(+v)
 if(id==='filter')listItems()
 if(id==='mxQuery'){matrixQuery=v;refreshMatrix()}
 if(id==='clock'){stopTime();drawStock(+v)}
})
function route(){
 let key=location.hash.slice(1),i=Number(key.split('-')[1])
 if(/^experiment-\d+/.test(key)&&lessons[i-1])enterLab(i)
 else if(/^stream-table-S\d+$/.test(key)&&mill.S[key.split('-')[2]]){matrixTab=true;matrixZone=0;matrixQuery='';panelOpen=true;streamChoice=key.split('-')[2];pickedRow='';openTab(3)}
 else if(key==='streams'||key==='stream-table'){matrixTab=key==='stream-table';matrixZone=0;matrixQuery='';openTab(3)}
 else if(key==='process')openTab(1)
 else if(key==='resources')openTab(8)
 else if(key==='analysis')openTab(6)
 else if(E[key])pick(key,true)
 else if(mill.S[key])pick(key)
 else fullReset()
}
addEventListener('hashchange',route);tabs();ticker();route()
