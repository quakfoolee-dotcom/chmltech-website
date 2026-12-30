"""ChemEverse NAN • run this file beside the nan-xx folders to regenerate the editable process sheets."""
from pathlib import Path
from html import escape as E
import math,runpy,random
ROOT=Path(__file__).resolve().parent
ink='#172b3b';grey='#506578';blue='#2a50b9';green='#007764';hot='#bb4a07';purple='#82466f';white='#fff'
def out(s): parts.append(s)
def path(d,c=ink,w=3,fill='none',extra=''):
 out(f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{fill}" stroke-linejoin="round" stroke-linecap="round" {extra}/>')
def rect(x,y,w,h,f=white,c=ink,r=5,sw=3):
 out(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{c}" stroke-width="{sw}"/>')
def dot(x,y,r,f,c='none',w=2):
 out(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{c}" stroke-width="{w}"/>')
def txt(x,y,s,c=ink,size=20,b=600,a='middle'):
 out(f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{b}" text-anchor="{a}">{E(str(s))}</text>')
def tag(x,y,n):
 black=str(n).isalpha()
 dot(x,y,16,ink if black else white,white if black else ink,2.5)
 txt(x,y+7,n,white if black else ink,19,700)
def flow(pts,c=blue,w=5):
 (u,v),(x,y)=pts[-2:]
 dx,dy=x-u,y-v
 assert dx*dy==0 and abs(dx+dy)>=15
 ax,ay=dx/abs(dx+dy),dy/abs(dx+dy)
 path('M'+' L'.join(f'{i} {j}' for i,j in pts[:-1])+f' L{x-10*ax} {y-10*ay}',c,w)
 path(f'M{x} {y}l{-18*ax+8*ay} {-18*ay-8*ax}l{-16*ay} {16*ax}Z',c,1,c)
def line(x,y,u,v,c=ink,w=2):path(f'M{x} {y}L{u} {v}',c,w)
def gr(name):return 'url(#'+prefix+name+')'
def defs():
 out('<defs>')
 for key,cs in [('steel',['#95a9bb','#f8fbfd','#becddb','#849aaa']),('water',['#f2f6ff','#bacff8']),('mix',['#e0f5f0','#93cec5']),('warm',['#fff9ec','#ffdbb5']),('cake',['#f9dda8','#d39a56'])]:
  axis='x2="0%" y2="100%"' if key!='steel' else ''
  out(f'<linearGradient id="{prefix+key}" {axis}>')
  for j,c in enumerate(cs):out(f'<stop offset="{j/(len(cs)-1):.3f}" stop-color="{c}"/>')
  out('</linearGradient>')
 out('</defs>')
def grains(x,y,w,h,n,c=green,r=3):
 rng=random.Random(17+n)
 for i in range(n):dot(round(x+rng.random()*w,1),round(y+rng.random()*h,1),r if i%2 else r*.7,c)
def tank(x,y,w,h,deep=True,stir=True,liquid='mix'):
 # y is the top tangent. The lower tangent at y+h is the drain elevation.
 u=x+w;t=x+w/2;b=y+h;l=y+int(.32*h);c=green if liquid=='mix' else blue
 shell=f'M{x} {y+26} Q{x} {y} {x+42} {y}H{u-42}Q{u} {y} {u} {y+26}V{b-28}Q{u} {b} {u-44} {b}H{x+44}Q{x} {b} {x} {b-28}Z'
 path(shell,ink,3,'#f6f9fc')
 path(f'M{x} {l} Q{t} {l+8} {u} {l}V{b-28}Q{u} {b} {u-44} {b}H{x+44}Q{x} {b} {x} {b-28}Z','none',0,gr(liquid))
 path(f'M{x} {l} Q{t} {l+8} {u} {l}',c,2.5)
 if deep:grains(x+14,l+14,w-28,b-l-32,int(w/4),c,3.5)
 path(shell);rect(x-6,y+23,w+12,8,gr('steel'),ink,1,2)
 if not stir:return
 rect(t-19,y-48,38,34,gr('steel'),ink,5,2.5)
 for i in (-10,0,10):line(t+i,y-42,t+i,y-22,grey,2)
 rect(t-14,y-14,28,14,gr('steel'),ink,2,2)
 line(t,y,t,b-33,ink,6);line(t-1,y+3,t-1,b-36,'#c2cfdb',2)
 for sign in [-1,1]:
  path(f'M{t} {b-42}l{sign*41} {-sign*11}v16l{-sign*41} {sign*11}Z',ink,2,gr('steel'))
  rect(t+sign*(w/2-18)-4,l-10,8,b-l-28,gr('steel'),grey,1,1.5)
def trays(x,y,w,h,count=3):
 rect(x,y,w,h,gr('steel'),ink,14)
 rect(x+11,y+11,w-22,h-22,gr('warm'),ink,8,2)
 for i in range(count):
  z=y+int((i+1)*h/(count+0.6))
  rect(x+28,z-13,w-56,13,gr('cake'),'#906034',2,1)
  grains(x+33,z-11,w-66,8,int(w/4),'#95572a',1.6)
  rect(x+22,z,w-44,6,gr('steel'),ink,1,1.6)
  for xx in [x+w*.3,x+w*.5,x+w*.7]:path(f'M{xx} {z-20}q-7 -6 0 -12t0 -12',hot,2.5)
def receiver(x,y,w,h):
 rect(x,y,w,h,'#f6faff',ink,10)
 rect(x+2,y+h*.4,w-4,h*.6-2,gr('water'),'none',8)
 line(x+2,y+h*.4,x+w-2,y+h*.4,blue)
 for i in range(1,5):line(x+w-15,y+i*h/5,x+w-2,y+i*h/5,grey)
def pump(x,y):
 dot(x,y,25,gr('steel'),ink,3)
 path(f'M{x-11} {y-15}l29 15 -29 15Z',ink,2,white)
 path(f'M{x-14} {y+21}l-10 10h48l-10 -10',ink,2,gr('steel'))
def precip():
 for i,(y,c) in enumerate([(121,blue),(316,purple)]):
  txt(109,y-16,'Ion '+('A' if not i else 'B')+' feed',c)
  tank(48,y,122,88,False,False,'water')
  if i:path(f'M49 {y+32}H169V{y+60}Q169 {y+87} 126 {y+87}H92Q49 {y+87} 49 {y+60}Z','none',0,'#e3cfe1')
  flow([(170,y+54),(232,y+54),(232,250 if i else 220),(292,250 if i else 220)],c);tag(206,y+54,i+1)
 rect(292,193,124,84,'#eff5fa',ink,7)
 for i in range(5):
  xx=304+i*21
  path(f'M{xx} 205l14 60 M{xx} 265l14 -60',green if i%2 else blue,3)
 tag(354,193,'A');txt(354,310,'Static mixer');txt(354,335,'25 ms',grey,19,400)
 tank(502,169,194,208)
 flow([(416,235),(502,235)],green);tag(458,235,3)
 txt(599,100,'Precipitation vessel');tag(696,197,'B')
 flow([(696,307),(793,307),(793,215),(876,215),(876,262)],green)
 tag(747,307,4)
 txt(857,168,'Slurry sample');receiver(822,262,108,115)
 grains(834,316,69,48,32,green,4)
 txt(597,412,'AB forms in a one-to-one ratio',green)
def ligand():
 tank(154,166,236,213)
 flow([(26,206),(154,206)],blue);tag(91,206,1)
 txt(88,153,'Ligand',blue);txt(88,177,'dose',blue)
 flow([(459,101),(344,101),(344,166)],green);tag(404,101,2)
 txt(447,81,'Particles',green)
 txt(272,415,'Contact vessel');tag(390,188,'A')
 for x,y in [(203,270),(233,292),(324,268),(348,284),(204,331),(309,301)]:
  dot(x,y,12,'#7abbb0',green)
  for j in range(0,6,2):dot(x+12*math.cos(j),y+12*math.sin(j),4,blue)
 dot(324,268,23,'none',grey,2)
 for a,b in [(251,144),(285,370)]:path(f'M344 {a}L620 {b}',grey,1.8,'none','stroke-dasharray="5 6"')
 dot(704,255,147,'#f7fbff',grey,2)
 dot(704,255,75,gr('mix'),green,3)
 for j in range(16):
  a=j*math.pi/8;x=704+76*math.cos(a);y=255+76*math.sin(a)
  dot(x,y,6,white,green,2)
  if j in [0,1,3,5,7,9,11,13,14]:
   u=704+99*math.cos(a);v=255+99*math.sin(a);line(x,y,u,v,blue,3);dot(u,v,7,blue)
 for x,y in [(641,150),(794,169),(583,274),(742,376),(828,273),(617,341)]:dot(x,y,6,blue)
 txt(704,261,'Solid',green);txt(704,88,'Surface at equilibrium');tag(830,151,'B')
 line(583,274,509,295,grey);tag(493,300,3);txt(489,263,'Free',blue)
 line(811,255,876,255,grey);tag(893,255,4);txt(897,293,'Bound',blue)
 txt(704,436,'Open rings mark vacant sites',green,19,500)
def wash():
 tank(122,179,220,189)
 txt(197,85,'Mixed retentate');tag(124,273,'A')
 flow([(21,142),(163,142),(163,179)],blue);tag(93,142,1)
 txt(75,117,'Wash',blue)
 flow([(232,368),(232,410),(361,410)],green)
 pump(386,410);txt(400,295,'Loop');txt(400,319,'pump',grey,19,500)
 flow([(411,410),(477,410),(477,250),(542,250)],green);tag(474,336,2)
 rect(542,191,296,121,gr('steel'),ink,10)
 rect(551,201,278,100,gr('water'),ink,3,1.5)
 rect(551,208,278,62,gr('mix'),'none',0)
 grains(561,229,250,32,29,green,3)
 for i in range(27):rect(552+i*10.2,269,8,7,'#637588',ink,0,1)
 for x in (600,690,780):flow([(x,238),(x,295)],blue,3)
 flow([(629,224),(745,224)],green,4)
 tag(543,192,'B');txt(679,172,'Crossflow membrane')
 flow([(838,237),(905,237),(905,103),(296,103),(296,179)],green)
 tag(755,103,3);txt(542,88,'Retentate return',green)
 flow([(690,312),(690,407),(863,407)],blue);tag(778,407,4)
 txt(827,378,'Permeate',blue)
 txt(76,319,"100 L",green,20,700)
def dry():
 trays(293,150,344,227)
 txt(467,119,'Tray dryer');tag(293,151,'A')
 path('M42 154H169L138 207H74Z',ink,3,gr('steel'))
 path('M56 163H154L133 194H77Z','#906034',1.5,gr('cake'))
 grains(78,166,52,19,32,'#94592f',2)
 txt(105,126,'Wet cake');flow([(106,207),(106,243),(293,243)],blue);tag(204,243,1)
 flow([(56,351),(293,351)],hot);tag(177,351,2);txt(156,324,'Energy supplied',hot)
 flow([(585,150),(585,94),(918,94)],purple);tag(763,94,3);txt(788,133,'Water vapour',purple)
 flow([(637,319),(841,319),(841,359)],green);tag(727,319,4)
 path('M776 359h130l-11 65H787Z',ink,3,gr('steel'))
 path('M788 389l52 -19 54 19 -6 26H795Z','#906034',1.5,gr('cake'))
 grains(805,391,73,18,39,'#956036',2)
 txt(815,284,'Dried material',green)
 tag(637,228,'B');txt(463,420,'Dry solids stay in the product',grey,20,500)
def reactors():
 line(452,85,452,441,'#ccd4dc',2)
 txt(222,98,'Perfectly mixed tank');tank(134,181,196,193,False,True,'water')
 flow([(20,243),(134,243)]);tag(75,243,1)
 flow([(330,260),(428,260)],green);tag(379,260,2)
 tag(134,183,'A')
 path('M196 307Q166 281 204 269 M264 273Q302 298 270 316',blue,3)
 path('M195 263L211 266 201 280Z M269 304L262 321 282 321Z',blue,1,blue)
 txt(227,413,'Uniform composition',grey,19,500)
 txt(698,98,'Ideal plug flow');tag(536,183,'B')
 rect(545,195,317,128,gr('steel'),ink,8)
 for j,c in enumerate(['#c0d0f8','#adcbe9','#9acbd9','#88c9c9','#7dc1b5','#6cb9a8']):
  rect(555+49.5*j,208,49.5,102,c,'none',0)
  for i in range([8,6,4,3,2,1][j]):dot(568+49.5*j+(i%2)*21,222+(i//2)*23,4,blue)
 for x in (545,852):rect(x,185,12,148,gr('steel'),ink,3,2)
 flow([(468,259),(545,259)]);tag(500,259,3)
 flow([(864,259),(947,259)],green);tag(901,259,4)
 flow([(572,162),(831,162)],green,4)
 txt(701,366,'Reactant concentration falls',grey,19,500)
 txt(700,413,'Same flow and working volume',ink,19)
def finish():
 tank(81,185,194,167)
 txt(176,104,'Wash tank')
 flow([(18,234),(81,234)],green);tag(49,234,1)
 flow([(330,117),(240,117),(240,185)],blue);tag(289,117,2)
 txt(363,92,'Wash water',blue)
 tag(80,185,'A')
 flow([(178,352),(178,410),(229,410)],green)
 pump(254,410)
 flow([(279,410),(321,410),(321,218),(393,218)],green)
 rect(393,172,171,150,gr('steel'),ink,11)
 rect(404,186,149,122,gr('water'),ink,4,2)
 rect(405,190,147,54,gr('mix'),'none',0);grains(415,197,119,40,36)
 rect(405,243,147,23,gr('cake'),'#916634',1,1)
 for i in range(14):rect(405+i*10.5,266,8,8,grey,ink,0,1)
 txt(478,146,'Cake filter')
 flow([(479,322),(479,409),(594,409)],blue);txt(537,384,'Filtrate',blue)
 flow([(81,305),(28,305),(28,407)],blue)
 txt(101,378,'Wash',blue,18);txt(101,408,'effluent',blue,18)
 flow([(564,253),(687,253)],green);tag(625,253,3)
 trays(687,172,194,177,2);txt(781,149,'Dryer');tag(688,173,'B')
 flow([(848,172),(848,104),(944,104)],purple);txt(772,110,'Vapour',purple)
 flow([(784,349),(784,411),(938,411)],green);tag(872,411,4);txt(875,387,'Product',green)
 flow([(600,329),(687,329)],hot);txt(635,362,'Heat',hot)
def info(n):
 ns=runpy.run_path(str(ROOT/f'nan-{n:02}/nan-{n:02}.py'))
 a=ns['CASE_A'];v=ns['model'](*a)
 if n==7:
  return precip,'Where do the dissolved ions go?',[(blue,'A solution'),(purple,'B solution'),(green,'Mixed stream')],[
   ('A after mixing',f'{a[0]:g} mmol/L'),('B after mixing',f'{a[1]:g} mmol/L'),('Initial ion product',f'{v[0]:g} (mmol/L)²'),('Solid AB',f'{v[2]:g} mmol/L'),('Mixing / induction',f'{v[6]:g} (dimensionless)'),('A recovered',f'{v[5]:g}%')], 'Both feeds use the combined liquid volume as their concentration basis. At equilibrium, each litre contains 7 mmol of solid AB and 1 mmol each of dissolved A and B. Their residual product is 1 (mmol/L)².','The mixer takes 25 ms against an assumed 50 ms induction time. This ratio alone cannot establish uniform supersaturation.'
 if n==9:
  return ligand,'How much ligand reaches the surface?',[(blue,'Ligand'),(green,'Particle suspension')],[
   ('Ligand charged',f'{a[0]*a[3]:g} mmol'),('Available sites',f'{a[1]*a[3]:g} mmol'),('Free in liquid',f'{v[1]*a[3]:.2f} mmol'),('Bound to particles',f'{v[4]:.2f} mmol'),('Liquid volume',f'{a[3]:g} L'),('Occupied sites',f'{100*v[2]:.2f}%')], 'The 50 mmol dose divides into 16.16 mmol free and 33.84 mmol bound. Divide the bound amount by 60 mmol of sites for coverage, or by the 50 mmol dose for utilization.','The same bound inventory gives 56.39% coverage and 67.67% utilization. The dashed lines mark a magnified view. Dots illustrate binding, not measured counts.'
 if n==11:
  return wash,'Where does the impurity leave?',[(blue,'Wash and permeate'),(green,'Retained suspension')],[
   ('Clean wash added',f'{v[4]:g} L'),('Initial impurity',f'{a[0]*a[3]:g} g'),('Final retentate',f'{v[2]:.2f} g impurity'),('Collected permeate',f'{v[3]:.2f} g impurity'),('Liquid inventory',f'{a[3]:g} L'),('Impurity sieving',f'{v[0]:.2f} (dimensionless)')], 'Replace every litre of permeate with one litre of clean wash. Five tank volumes require 500 L. The loop recirculates liquid internally, so its flow does not count towards wash use.','The balance closes at 11.41 g retained plus 788.59 g removed. The pooled permeate averages 1.58 g/L. Its concentration changes during washing.'
 if n==12:
  return dry,'Which water leaves the dryer?',[(blue,'Wet material'),(hot,'Heat'),(purple,'Vapour'),(green,'Product')],[
   ('Wet charge',f'{a[0]+v[0]:g} kg'),('Energy supplied',f'{v[4]:.2f} MJ'),('Water evaporated',f'{v[2]:.3f} kg'),('Final product',f'{a[0]+v[1]:.3f} kg'),('Initial water',f'{v[0]:g} kg'),('Latent load',f'{v[3]:.2f} MJ')], 'Track the 10 kg of dry solids through the batch. At 5% final moisture on a wet basis, divide 10 kg by 0.95 to obtain the final wet mass. It still contains 0.526 kg of water.','Only half the supplied energy goes to evaporation in this example. The tray layout illustrates the balance. The calculation cannot predict drying time or pore collapse.'
 if n==17:
  return reactors,'What does mixing change at equal residence time?',[(blue,'Feed'),(green,'Flow direction and outlet')],[
   ('Tank feed',f'{v[0]:g} m³/h'),('Tank conversion',f'{v[3]:.2f}%'),('Tube feed',f'{v[0]:g} m³/h'),('Tube conversion',f'{v[4]:.2f}%'),('Tank residence time',f'{v[1]:g} h'),('Tube residence time',f'{v[1]:g} h')], 'Compare two independent designs. Each receives the full feed of 0.6 m³/h and has 0.6 m³ of working volume. The first-order coefficient is 2 h⁻¹ in both, so each has a Damköhler number of 2.','The tank reacts at the lower outlet concentration throughout. In the tube, the inlet region reacts faster. The model predicts a 19.80 percentage point conversion advantage for plug flow.'
 if n==20:
  return finish,'Can one batch meet all three limits?',[(green,'Material'),(blue,'Water and filtrate'),(purple,'Vapour'),(hot,'Heat')],[
   ('Solids after recovery',f'{v[0]:g} kg'),('Wash water',f'{v[1]:g} kg'),('Water in cake',f'{v[0]*a[2]:g} kg'),('Dry product impurity',f'{v[3]:,.0f} ppm'),('Wash discharge',f'{v[1]:g} kg water'),('Dryer energy',f'{v[5]:.2f} MJ')], 'Washing discharges 400 kg of water and 0.973 kg of impurity. The filter removes 60.8 kg of water, leaving 39.2 kg in the cake. Drying evaporates 38.22 kg and leaves 0.98 kg.','Water has the smallest margin. The batch uses 400 of 500 kg permitted, leaving 20% headroom. Impurity and energy remain below 2,000 ppm and 300 MJ. These are teaching limits.'
NUM=(7,9,11,12,17,20)
def svg(n,sheet=False):
 global prefix,parts
 prefix='nan%02dp'%n;parts=[]
 draw,title,key,rows,explain,take=info(n)
 H=846 if sheet else 526
 out(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 {H}" role="img" aria-label="{E(title)}" font-family="Barlow, Arial, sans-serif"><title>{E(title)}</title><desc>{E(explain)}</desc>')
 defs();rect(0,0,960,H,white,'none',0)
 txt(19,37,title,ink,24,700,'start')
 rect(738,13,206,32,white,'#ac342d',4,1.4);txt(841,35,'NOT FOR CONSTRUCTION','#ac342d',14,700)
 line(18,56,942,56,'#d1dce3',1.6)
 draw()
 line(18,460,942,460,'#d1dce3',1.6)
 x=24
 for c,label in key:
  line(x,484,x+32,484,c,5);txt(x+44,490,label,c,18,600,'start');x+=72+len(label)*10.7
 txt(19,516,f'NAN{n:02}    /    Example A    ·    Conceptual process flow    ·    Rev. 2.5',grey,15,500,'start')
 txt(937,516,'Schematic  ·  Not to scale',grey,15,400,'end')
 if sheet:
  import textwrap
  for j,(a,b) in enumerate(rows):
   x=38+(j%3)*312;y=569+(j//3)*75
   tag(x,y,'1234AB'[j]);txt(x+29,y-3,a,grey,18,400,'start');txt(x+29,y+23,b,ink,20,700,'start')
  line(18,686,942,686,'#d1dce3',1.6)
  y=715
  for z in (explain,take):
   for s in textwrap.wrap(z,100):txt(22,y,s,ink,17,400,'start');y+=22
   y+=5
 out('</svg>');return ''.join(parts)
def save():
 for n in NUM:
  (ROOT/f'nan-{n:02}/nan-{n:02}-process.svg').write_text(svg(n,True))
if __name__=='__main__':save()
