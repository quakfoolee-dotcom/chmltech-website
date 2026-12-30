/* EEF V2: instrumented training bench elevations. Units are shown on the instruments.
   Every component is selectable via its data-part index or the accompanying register. */
function rigSVG(n,data={}){
  const N=Number(n), id='eefRig'+N+'_'+(rigSVG.seq=(rigSVG.seq||0)+1)+'_';
  if(![1,2,3,4].includes(N)) return '';
  const C='#173647',dark='#102c3f',edge='#395a70',white='#fff',teal='#007f82',sky='#2673a8',amber='#e76c24',light='#def0f4',warn='#ad401d';
  const color=x=>'url(#'+id+x+')', steel=color('steel'),frame=color('frame'),horiz=color('horiz'),paint=color('paint'),warm=color('warm'),water=color('water'),ghost=color('ghost');
  const clamp=x=>Math.max(0,Math.min(1,x)),num=(x,p=2)=>Number.isFinite(x)?x.toFixed(p).replace(/^-(0(?:\.0+)?)$/,'$1'):'—';
  const a=(count,fn)=>Array.from({length:count},(_,i)=>fn(i)).join('');
  const g=(x,y,inner,s=1,angle=0)=>'<g transform="translate('+x+' '+y+') rotate('+angle+') scale('+s+')">'+inner+'</g>';
  const path=(d,c=C,w=2,f='none',more='')=>'<path d="'+d+'" stroke="'+c+'" stroke-width="'+w+'" fill="'+f+'" '+more+'/>';
  const box=(x,y,w,h,f=white,r=4,s=C,sw=1.5,extra='')=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+f+'" stroke="'+s+'" stroke-width="'+sw+'" '+extra+'/>';
  const oval=(x,y,rx,ry,f,s='none',w=1.5)=>'<ellipse cx="'+x+'" cy="'+y+'" rx="'+rx+'" ry="'+ry+'" fill="'+f+'" stroke="'+s+'" stroke-width="'+w+'"/>';
  const dot=(x,y,r,f,s,w)=>oval(x,y,r,r,f,s,w);
  const t=(x,y,text,size=14,f=C,b=700,mono=false)=>'<text x="'+x+'" y="'+y+'" text-anchor="middle" style="font-family:'+(mono?'Consolas, DejaVu Sans Mono, monospace':'Arial, sans-serif')+';font-size:'+size+'px;font-weight:'+b+';fill:'+f+';stroke:none">'+text+'</text>';
  const grad=(k,cols,vert=false)=>'<linearGradient id="'+id+k+'" x1="0" y1="0" x2="'+(vert?0:1)+'" y2="'+(vert?1:0)+'">'+cols.map((c,i)=>'<stop offset="'+i/(cols.length-1)+'" stop-color="'+c+'"/>').join('')+'</linearGradient>';
  const defs='<defs>'+
    grad('steel',['#8ba0b4','#ecf4f8','#fff','#c3d2dd','#879cad','#c2d4df'])+
    grad('horiz',['#8ba0b4','#e9f2f9','#fff','#c8d8e3','#879bac','#c4d8df'],true)+
    grad('frame',['#c2d2dd','#f6fcff','#bacfdd','#8ca6b8'],true)+
    grad('water',['#087899','#57c9d4','#a6e6e6','#2ebaca','#228da7'])+
    grad('warm',['#bf4c13','#ffaf51','#ffe3ae','#f28432','#bc3e13'],true)+
    grad('paint',['#254e75','#558eae','#2f6e98','#205782','#113b60'],true)+
    grad('ghost',['#eef6fa','#fafdff','#edf5f9','#dbe9f0'],true)+
    '<pattern id="'+id+'mesh" width="7" height="7" patternUnits="userSpaceOnUse"><rect width="7" height="7" fill="#ffcf66"/>'+dot(3.5,3.5,2.3,'#745435')+'</pattern>'+
    '<pattern id="'+id+'grid" width="21" height="21" patternUnits="userSpaceOnUse">'+dot(2,2,1,'#cedfe7')+'</pattern>'+
    '</defs>';
  const css='<style>.eef-plate [data-part]{cursor:pointer;outline:none}.eef-plate [data-part]:focus-visible .eef-label,.eef-plate [data-part]:hover .eef-label,.eef-plate [aria-pressed="true"] .eef-label{fill:#fff0d9;stroke:#c55712;stroke-width:2.4}.eef-plate [data-part]:focus-visible .eef-pin,.eef-plate [data-part]:hover .eef-pin,.eef-plate [aria-pressed="true"] .eef-pin{fill:#df6518}.eef-plate [data-part]:focus-visible .eef-label{stroke:#163f9c;stroke-width:4;stroke-dasharray:10 3}.eef-plate .eef-pulse{animation:eefFlow 1.35s linear infinite}@keyframes eefRotor{to{transform:rotate(360deg)}}@keyframes eefFlow{to{stroke-dashoffset:-48}}@media(prefers-reduced-motion:reduce){.eef-plate .eef-pulse,.eef-plate .eef-rotor{animation:none!important}}</style>';
  const bolt=(x,y)=>dot(x,y,3.2,'#e6eff4',edge,1)+path('M'+(x-1.8)+' '+(y+1.4)+'l3.6 -2.8',edge,1);
  const hex=(x,y,s=1)=>g(x,y,path('M-5 -8H5L9 0 5 8H-5L-9 0Z',edge,1.1,steel)+dot(0,0,3,edge),s);
  const pulse=(d,c='#fff',w=2.4)=>data.running&&N!==2?path(d,c,w,'none','stroke-dasharray="7 17" class="eef-pulse"'):'';
  const line=(d,heat=false,w=14)=>path(d,C,w+2.8)+path(d,heat?'#a4502e':'#13738c',w)+
    g(0,-1.4,path(d,heat?'#ed883f':'#46b8c6',w*.67))+g(0,-w*.25,path(d,heat?'#ffc982':'#a9e5ed',w*.16))+pulse(d);
  const lead=(d)=>path(d,white,4)+path(d,'#536f80',1.6);
  const checked=k=>data[k]===true||data[k]===1;
  const reading=data.current===undefined&&Number.isFinite(data.indicated)?4+.16*data.indicated:data.current;
  const details = [[],['','',num(data.flow,1)+' L/min',num(data.dp,3)+' kPa',''],
      [checked('guard')?'Verified':'Unverified',num(data.load,2)+' kPa',checked('trip')?'Test on file':'Unverified',checked('records')?'On file':'Incomplete',checked('spill')?'Spill present':'No visible spill'],
      ['','',num(data.ref,1)+' kPa',num(data.indicated)+' kPa',num(reading,3)+' mA'],
      [num(data.mass,3)+' kg/s',num(data.tin)+' °C',num(data.duty)+' kW',num(data.tout)+' °C','']][N];
  const part=(i,title,content,cx,cy,width,tx,ty,custom='')=>{
    const side=cy<200?1:-1,hot=+data.selected===i&&data.selected!=null;
    const full=title+(details[i]?', '+details[i]:'');
    return '<g role="button" tabindex="0" aria-label="'+full+'" aria-pressed="'+hot+'" data-part="'+i+'"><title>'+full+'</title>'+
      content+lead(custom||('M'+cx+' '+(cy+17*side)+'V'+(cy+29*side)+'L'+tx+' '+ty))+dot(tx,ty,5.6,white,edge,1.5)+
      '<circle class="eef-pin" cx="'+tx+'" cy="'+ty+'" r="3.5" fill="'+teal+'"/>'+
      box(cx-width/2,cy-17,width,34,white,7,'#94afc1',1.2,'class="eef-label"')+t(cx,cy+5.5,title,16)+'</g>';
  };
  const collar=(x,y,s=1,rot=0)=>g(x,y,box(-8,-13,16,26,horiz,2)+box(-4,-17,8,34,horiz,1.5)+bolt(0,-12)+bolt(0,12),s,rot);
  const nut=(x,y,s=1)=>g(x,y,box(-10,-7,20,14,steel,2)+box(-13,-3,26,6,steel,1),s);
  const foot=(x,y,w=29)=>box(x-w/2,y-7,w,8,'#385365',2);
  const post=(x,y,h)=>box(x-7,y,14,h,steel,1,edge,1)+path('M'+x+' '+(y+3)+'v'+(h-6),edge,1)+foot(x,y+h);
  const arrow=(x,y,angle=0,c=white)=>g(x,y,path('M-6 -4L6 0 -6 4Z',c,1,c),1,angle);
  const wire=(d,c=amber)=>path(d,dark,5.2)+path(d,c,3.5);
  const display=(x,y,width,title,reading,size=19)=>g(x,y,
    box(-width/2+4,-30,width,65,edge,7)+box(-width/2,-33,width,65,steel,7)+box(5-width/2,-28,width-10,55,dark,4)+
    t(0,-9,title,13.5,'#cedfeb',600)+t(0,17,reading,size,'#78f2da',700,true)+bolt(7-width/2,26)+bolt(width/2-7,26));
  const background=box(0,0,800,420,ghost,12,'none')+box(0,0,800,338,color('grid'),12,'none')+
    path('M0 341H800','#cedce5',1)+oval(402,360,383,18,'#c9dbe6')+
    path('M23 337L58 306H759L782 337Z',edge,1.5,'#cfdee8')+
    path('M43 333L68 311H747L763 333Z','#b5cad7',1.6,'#e8f2f7')+
    box(23,337,759,17,frame,2,edge)+path('M24 349H781',edge,1.3)+
    a(10,i=>bolt(42+80*i,345))+a(4,i=>foot(72+218*i,363,44));
  const tank=(x,y,s=1)=>g(x,y,oval(0,80,70,10,'#acbfcc')+
    box(-48,51,14,27,steel,1)+box(34,51,14,27,steel,1)+foot(-41,81)+foot(41,81)+
    path('M-62 -72V49C-62 78 62 78 62 49V-72Z',edge,2,steel)+
    path('M-58 -30V47C-58 73 58 73 58 47V-30Z',teal,1,water)+oval(0,-30,58,13,'#8bdddf',teal)+
    path('M-56 -25Q-10 -47 56 -30','#dbffff',1.7)+
    path('M-47 -71V44Q-47 49 -43 49',white,5,'none','opacity=".65"')+
    oval(0,-72,62,14,'#dce9f1',edge)+oval(0,-72,48,9,steel,edge,1)+
    box(-15,-91,30,19,steel,3)+oval(0,-91,15,4,light,edge,1)+
    box(-26,-21,52,70,'#e6fbff',5,edge,1.5)+box(-20,-15,14,58,'#98d4de',2,edge,1)+
    box(-18,-2,10,43,teal,0,'none')+
    a(9,i=>path('M-1 '+(-13+6.7*i)+'h'+(i%2?8:16),C,1.6))+
    box(-65,-71,130,7,horiz,1)+box(-64,41,128,7,horiz,1)+a(4,i=>bolt(-55+36*i,44)),s);
  const pump=(x,y,s=1,guard=true)=>g(x,y,oval(91,54,153,10,'#adbfcb')+box(-47,45,290,11,horiz,1)+
    box(122,26,95,18,paint,2)+box(-28,24,65,19,paint,2)+
    box(86,-35,139,70,paint,15)+box(111,-45,49,22,paint,4)+box(109,-49,53,6,steel,1)+
    box(204,-31,18,62,frame,7)+a(6,i=>path('M212 '+(-20+i*8)+'h6',edge,3))+
    a(8,i=>path('M109 '+(-24+7*i)+'H196','#1c3d55',4.2)+path('M109 '+(-25+7*i)+'H196','#84aec4',1.9))+
    box(128,-13,51,25,'#d5e1eb',2)+a(3,i=>path('M135 '+(-6+i*6)+'h'+(i===0?18:35),edge,1.4))+
    box(87,-34,14,67,steel,5)+box(24,-9,65,18,horiz,1)+box(52,-14,12,28,steel,1)+
    box(-12,-52,24,51,paint,1)+box(-21,-54,42,7,horiz,1)+dot(0,0,41,paint,C,2)+dot(0,0,33,steel,C,2)+
    dot(0,0,25,'#1d5676',C,1)+a(8,i=>g(0,0,hex(0,-33,.53),1,45*i))+
    '<g'+(data.running&&N!==2?' class="eef-rotor" style="transform-origin:0px 0px;animation:eefRotor 3.2s linear infinite"':'')+'>'+
    a(6,i=>g(0,0,path('M0 0Q15 -6 7 -21','#9ad3df',3),1,i*60))+'</g>'+
    dot(0,0,8,steel,C,1.3)+dot(0,0,3,C)+
    (guard?box(40,-22,49,43,color('mesh'),5,C,1.8)+box(38,-25,54,6,warm,1)+box(39,20,53,6,warm,1):'')+
    bolt(-37,50)+bolt(231,50),s);
  const valve=(x,y,s=1)=>g(x,y,box(-6,-41,12,34,steel,1)+box(-13,-32,26,11,steel,2)+
    path('M-32 -11L-10 -11 -10 -22H10V-11H32V11H10Q0 26 -10 11H-32Z',C,1.8,horiz)+
    oval(0,0,14,15,warm,C)+dot(0,0,7,steel,C)+path('M-5 0H5',C,2)+
    collar(-32,0,.9)+collar(32,0,.9)+oval(0,-46,28,8,'none','#9a3b14',6)+oval(0,-48,28,8,'none','#ef7b36',3.4)+
    path('M-26 -47H26M0 -54V-40','#e9762c',3)+bolt(0,-47),s);
  const meter=(x,y,title,val,s=1)=>g(x,y,box(-41,-15,82,30,paint,7)+dot(0,0,21,paint,C,1.5)+
    box(-11,-45,22,32,steel,3)+nut(0,-34,.8)+box(-45,-18,9,37,steel,1)+box(36,-18,9,37,steel,1)+
    dot(0,0,14,'#c5e3eb',C,1.2)+arrow(0,0,0,teal)+display(0,-72,112,title,val,20),s);
  const gauge=(x,y,ref,limit,s=1)=>{
    const theta=-130+260*clamp(ref/limit);
    return g(x,y,box(-11,62,22,31,steel,3)+nut(0,85)+
      dot(4,4,78,edge,C)+dot(0,0,77,steel,edge,2.2)+dot(0,0,68,white,C,2)+
      a(41,i=>g(0,0,path('M0 -63V'+(i%10===0?'-48':i%5===0?'-51':'-56'),i%10?edge:C,i%10?1.3:2.5),1,i*6.5-130))+
      a(5,i=>{const r=(i*65-130)*Math.PI/180;return t(38*Math.sin(r),-38*Math.cos(r)+4,limit*i/4,12.5,C)})+
      t(0,22,'kPa',12,edge)+
      (Number.isFinite(ref)?g(0,0,path('M0 -55L-3 8H3Z',warn,1,amber),1,theta):'')+
      dot(0,0,6,steel,edge)+dot(0,0,2,C)+
      box(-35,31,70,24,dark,4)+t(0,48,num(ref,limit===100?1:2),16,'#8cfae4',700,true),s);
  };
  const sensor=(x,y,value,kind)=>g(x,y,box(-9,-47,18,44,steel,2)+nut(0,-25,.93)+box(-13,-13,26,14,steel,2)+dot(0,0,7,white,edge)+dot(0,0,3.5,kind==='Inlet'?sky:amber)+
      display(0,-78,113,kind+'  ·  °C',num(value),20));
  const arrowTip=(x,y,angle=0)=>g(x,y,path('M-12 -7L-1 0 -12 7M0 -7L11 0 0 7',white,2.5),1,angle);
  let body='',title='';
  if(N===1){
    title='Water loop with a flowmeter, test pipe and differential-pressure taps';
    const dp=display(509,99,140,'Δp   ·   kPa',num(data.dp,3),19);
    body=post(507,181,145)+post(727,181,145)+post(390,227,99)+
      line('M148 271H229V187Q229 168 247 168H727Q749 168 749 190V213Q749 233 730 233H116V198')+
      path('M229 219V241',white,29)+line('M229 234V213')+arrow(180,271)+arrowTip(243,168)+arrowTip(745,216,90)+arrowTip(563,233,180)+arrowTip(289,233,180)+
      collar(180,233,.7)+collar(718,233,.7)+
      part(0,'Reservoir',tank(96,245)+box(81,143,31,8,steel,2)+path('M96 143V134H116',edge,5)+nut(159,271,.63),
        98,29,128,96,128)+
      part(1,'Pump and drive',pump(229,271)+collar(229,202,.8,90),
        246,389,169,246,327)+
      part(2,'Flowmeter',meter(307,168,'Flow  ·  L/min',num(data.flow,1)),291,29,131,307,63)+
      part(3,'Test section and Δp',
        g(108,0,box(395,156,230,24,horiz,3)+box(408,161,205,14,'#188399',2,'#196376',1)+
        path('M410 164H610','#7cdee0',3)+pulse('M411 168H609')+arrowTip(509,168)+
        collar(401,168,1.14)+collar(619,168,1.14)+
        path('M427 156V112Q427 100 439 100H461M592 156V112Q592 100 580 100H560',C,5)+
        path('M427 156V112Q427 100 439 100H461M592 156V112Q592 100 580 100H560','#eeb26f',2.4)+
        nut(427,150,.7)+nut(592,150,.7)+dp+
        t(448,149,'H',13,edge)+t(570,149,'L',13,edge)),
        617,29,187,617,66)+
      part(4,'Control valve',valve(441,168),441,29,145,441,110)+
      path('M535 188V201M700 188V201M535 195H700','#678297',1.5)+
      t(617,214,'Tap spacing',14,edge,600)+
      t(606,265,'Return to reservoir',15,edge,600)+
      path('M594 279H540M550 273L540 279 550 285',teal,2.6);
  }
  if(N===2){
    title='Safeguard inspection bench with pressure readout and incident evidence';
    const guard=checked('guard'),trip=checked('trip'),rec=checked('records'),wet=checked('spill');
    const evidence=(x,y,ok,yes='On file')=>g(x,y,
      box(-50,-11,100,22,ok?'#e0faf1':'#fff2d9',4,ok?'#18746d':'#b36b22',1)+
      t(0,5,ok?yes:'Unverified',13.5,ok?'#086257':'#8a451b',600));
    const contact=box(425,96,123,162,'#7d99a9',9)+box(420,92,123,162,steel,9)+
      box(429,101,105,143,'#eef5f7',3,edge,1)+t(481,119,'TRIP TEST',14,C)+
      box(439,129,85,64,dark,3)+
      path('M447 166H462M502 166H516M462 166L495 149','#e6f1ef',3)+dot(462,166,4,'#8ae9d9')+dot(502,166,4,'#8ae9d9')+
      path('M486 134V153','#f89e58',2,'none','stroke-dasharray="3 3"')+t(481,188,'Contact',12,'#cbdfeb',500)+
      evidence(481,219,trip)+bolt(427,100)+bolt(534,100)+bolt(427,247)+bolt(534,247);
    const papers=box(592,91,143,181,edge,6)+box(587,87,143,181,paint,6)+box(596,102,126,155,'#ccdae2',1)+
      box(592,99,127,154,white,1)+box(628,79,56,27,steel,5)+box(645,74,22,12,steel,5)+dot(656,80,3,edge)+
      t(656,126,'TEST LOG',16,C)+path('M606 134H702',edge,1.2)+
      a(3,i=>g(606,144+i*23,box(0,0,14,14,white,1,edge,1)+path('M22 4H93M22 10H66','#9ab2c2',2)+
        (rec||i!==1?path('M2 7L6 11 13 2',teal,2.5):'')))+evidence(656,231,rec);
    const tray=path('M425 305L473 280H733L760 310H445Z',edge,1.7,'#7296ab')+
      path('M442 303L478 285H728L746 303H445Z','#415e74',1.2,'#c0d1dc')+
      path('M425 305L445 310H760V321H445L425 315Z',edge,1.7,horiz)+
      (wet?path('M485 301C456 294 521 294 532 289C562 281 606 289 624 293S682 295 666 300S515 306 485 301Z','#066781',1.4,water)+path('M498 298L540 293M561 292L601 296','#edfdfd',1.7)+oval(693,297,11,3.8,water,teal,1):'');
    body=post(482,216,99)+post(660,242,71)+
      line('M65 261H144V197Q144 181 160 181H274Q290 181 290 197V201')+
      t(134,153,'Static pressure',14,edge,600)+
      box(51,245,7,32,steel,1)+collar(64,261,.8)+
      path('M542 166H593',teal,2.5,'none','stroke-dasharray="5 4"')+arrow(578,166,0,teal)+
      part(0,'Coupling guard',pump(144,261,1,true)+evidence(209,216,guard,'Verified'),
        204,389,176,207,286,'M204 372V333L207 286')+
      part(1,'Pressure indicator',gauge(290,123,data.load,140,.87),290,27,177,290,56)+
      part(2,'Trip contact',contact,482,27,155,482,92)+
      part(3,'Test records',papers,658,27,148,658,74)+
      part(4,'Spill tray',tray,593,389,141,593,317);
  }
  if(N===3){
    title='Common pressure manifold with hand pump, reference, transmitter and current meter';
    const hand=box(48,300,214,23,horiz,5)+foot(70,328)+foot(240,328)+
      path('M75 297L108 204H132L170 297Z',edge,2,paint)+
      box(122,223,125,65,paint,22)+box(131,230,99,47,horiz,8)+a(6,i=>path('M'+(144+14*i)+' 236v34','#86a6b7',1.2))+
      box(212,219,21,72,steel,2)+box(118,220,14,70,steel,1)+
      path('M58 131L133 204',C,16)+path('M58 130L133 203','#c6d8e0',11)+
      path('M44 116L82 152',C,23)+path('M45 113L83 149','#3977a1',13)+
      a(5,i=>path('M'+(45+6*i)+' '+(104+6*i)+'l-9 11',C,1.9))+
      path('M105 179L168 207V222',edge,10)+path('M105 179L168 207V222','#cadce8',5)+
      hex(107,179,1.2)+hex(130,204,1.45)+nut(169,221,1)+
      box(234,238,24,35,steel,2)+box(249,240,10,30,steel,1)+hex(68,311,.7)+hex(235,311,.7);
    const manifold=box(265,236,283,41,horiz,4)+
      box(274,245,265,21,'#e4e9eb',1,edge,1)+
      path('M258 255H528M304 255V230M493 255V232','#92b3c5',5)+
      path('M258 255H528M304 255V230M493 255V232','#267d91',2)+
      a(4,i=>bolt(273+88*i,271))+box(382,208,28,30,steel,3)+box(375,201,42,11,warm,2)+a(5,i=>path('M'+(381+7*i)+' 204v5','#a44724',1.4))+
      box(549,241,12,31,steel,3)+nut(305,236,.86)+nut(493,236,.86);
    const tx=box(477,176,31,54,steel,3)+nut(492,205,1.32)+nut(492,226,1)+
      box(453,163,78,39,paint,8)+box(443,84,101,104,paint,18)+box(429,111,32,45,paint,6)+
      box(534,111,30,45,paint,5)+box(557,116,18,35,steel,3)+box(571,121,9,25,steel,1)+
      dot(493,134,61,paint,C,1.5)+dot(493,134,54,frame,C,1.5)+
      dot(493,134,48,dark,edge,1.5)+
      t(493,118,'kPa',15,'#dcecee',600)+t(493,144,num(data.indicated),18,'#90f6e4',700,true)+
      dot(480,161,4,teal,white,1)+dot(506,161,4,teal,white,1);
    const dmm=box(611,80,139,242,'#70493a',14)+box(605,75,139,242,warm,14)+
      box(613,81,122,228,dark,9)+box(621,93,106,74,'#cce6da',4,'#0b202d',1.2)+
      t(674,114,'DC   mA',15,C)+t(674,148,num(reading,3),22,C,700,true)+
      a(3,i=>box(624+i*36,177,26,12,i===0?'#f7a24d':'#8aa9bb',4,'#a7bfcb',1))+
      dot(674,228,32,'#233d50','#7a9dad',1.6)+
      a(13,i=>g(674,228,path('M0 -29V-24',white,1.4),1,20*i-120))+
      dot(674,228,21,frame,C,1.6)+g(674,228,box(-6,-19,12,38,dark,4),1,-44)+
      t(649,277,'mA',14,white)+t(699,277,'COM',14,white)+
      dot(649,293,10,'#c43627',white,1)+dot(699,293,10,'#101b28',white,1);
    body=post(299,267,57)+post(506,267,57)+post(685,265,59)+
      part(0,'Hand pump',hand,104,29,145,63,111,'M104 46V68L63 111')+
      part(1,'Pressure manifold',manifold,407,389,192,406,277)+
      part(2,'Reference gauge',gauge(304,145,data.ref,100,1),304,29,180,304,68)+
      part(3,'Transmitter',tx,493,29,158,493,73)+
      part(4,'Current meter',dmm+
        wire('M579 127Q592 127 592 142V291Q592 332 624 332Q649 332 649 293','#e84430')+
        wire('M579 139Q583 139 583 149V296Q583 339 616 339H676Q699 339 699 293','#263a48'),
        674,29,155,674,75);
  }
  if(N===4){
    title='Water calorimeter with mass flow, paired thermometers, heater and reservoir';
    const coil=box(321,163,183,84,horiz,7)+box(329,174,167,62,dark,1)+
      path('M328 205H495','#c7e8eb',48)+
      path('M328 205H406','#51c4cc',47)+path('M406 205H495','#ffca8f',47)+
      path('M346 226V185'+a(6,i=>'q0 -6 5 -6h2q5 0 5 6v39q0 6 5 6h2q5 0 5 -6v-39')+'V226','#913811',7)+
      path('M346 226V185'+a(6,i=>'q0 -6 5 -6h2q5 0 5 6v39q0 6 5 6h2q5 0 5 -6v-39')+'V226','#ff8d32',4)+
      path('M330 204H494',dark,2,'none','opacity=".25"')+pulse('M331 205H495',white,3)+
      box(317,159,14,92,steel,2)+box(494,159,14,92,steel,2)+
      bolt(324,166)+bolt(324,244)+bolt(501,166)+bolt(501,244)+
      box(340,246,16,34,steel,2)+box(470,246,16,34,steel,2)+
      wire('M349 246V281H381')+wire('M479 246V281H449','#386080')+
      display(414,283,128,'Calc. duty  ·  kW',num(data.duty,2),20)+
      path('M371 128v17M414 128v17M457 128v17','#bb4e23',2.8)+
      a(3,i=>arrow(371+i*43,145,90,amber));
    body=post(63,206,118)+post(551,205,119)+post(274,206,118)+
      line('M659 273H81Q61 273 61 253V224Q61 205 81 205H327')+
      line('M507 205H731',true)+
      arrowTip(205,205)+arrowTip(606,205)+arrowTip(110,273,180)+
      collar(301,205,.85)+collar(525,205,.85)+
      collar(579,273,.8)+collar(232,273,.8)+
      dot(171,273,25,paint,C,1.5)+dot(171,273,18,steel,edge,2)+arrow(171,273,180,teal)+
      t(170,319,'Circulation',14,edge,600)+
      part(0,'Mass flow',meter(133,205,'Flow   ·   kg/s',num(data.mass,3)),133,29,144,134,100)+
      part(1,'Inlet probe',sensor(257,205,data.tin,'Inlet'),276,29,128,257,94)+
      part(2,'Heater',coil,412,29,107,412,116)+
      part(3,'Outlet probe',sensor(565,205,data.tout,'Outlet'),558,29,152,565,94)+
      part(4,'Reservoir',tank(696,245)+nut(631,205,.78)+nut(631,273,.78),706,29,124,696,147);
  }
  return '<svg class="eef-plate" xmlns="http://www.w3.org/2000/svg" role="group" aria-label="'+title+'" viewBox="0 0 800 420" width="100%" style="display:block;width:100%;height:auto;max-width:none;overflow:visible" stroke-linejoin="round" stroke-linecap="round">'+
    '<title>'+title+'</title>'+defs+css+'<g>'+background+body+'</g></svg>';
}
