(()=>{const catalog=[["ihd-01.html", "IHD01 \u00b7 Industrial energy systems and heat inventories", "Where does the energy entering the facility go?"], ["ihd-02.html", "IHD02 \u00b7 Exergy analysis and the quality of industrial heat", "Why are two 1 MW heat sources worth different amounts?"], ["ihd-03.html", "IHD03 \u00b7 Industrial steam systems and utility integration", "What happens upstream when one steam user shuts down?"], ["ihd-04.html", "IHD04 \u00b7 Waste heat characterization and recovery potential", "How much of the measured exhaust duty can reach a useful sink?"], ["ihd-05.html", "IHD05 \u00b7 Heat-source and heat-sink matching", "Why can equal annual heat supply and demand yield almost no recovery?"], ["ihd-06.html", "IHD06 \u00b7 Composite curves and minimum temperature approach", "How much heat can the process recover before equipment is selected?"], ["ihd-07.html", "IHD07 \u00b7 Problem table algorithm and heat cascade", "Which temperature interval sets the heating requirement?"], ["ihd-08.html", "IHD08 \u00b7 Grand composite curves and utility selection", "Which heat demands genuinely require high-pressure steam?"], ["ihd-09.html", "IHD09 \u00b7 Heat exchanger network synthesis", "Can a network achieve the energy target without infeasible matches?"], ["ihd-10.html", "IHD10 \u00b7 Heat exchanger network retrofit and optimization", "When does an additional megawatt of recovery cost too much?"], ["ihd-11.html", "IHD11 \u00b7 Industrial heat pumps and temperature lift", "How much electricity does a useful temperature upgrade require?"], ["ihd-12.html", "IHD12 \u00b7 Mechanical and thermal vapour recompression", "Can the vapour leaving an evaporator supply its heating duty?"], ["ihd-13.html", "IHD13 \u00b7 Electric boilers and direct process electrification", "Which duties can be electrified without exceeding the supply limit?"], ["ihd-14.html", "IHD14 \u00b7 Industrial thermal energy storage", "How much stored heat remains usable above the required delivery temperature?"], ["ihd-15.html", "IHD15 \u00b7 Hybrid low-carbon heating systems", "How should the plant dispatch equipment through changing loads and outages?"], ["ihd-16.html", "IHD16 \u00b7 Industrial carbon accounting and marginal emissions", "Does replacing combustion reduce emissions for this operating schedule?"], ["ihd-17.html", "IHD17 \u00b7 Techno-economic analysis and marginal abatement cost", "Which measures remain attractive after financing, replacement and downtime?"], ["ihd-18.html", "IHD18 \u00b7 Integrated energy and decarbonization optimization", "Which hourly dispatch meets the emissions cap at minimum cost?"], ["ihd-19.html", "IHD19 \u00b7 Retrofit engineering, operability and performance verification", "What evidence would establish that the installed retrofit delivers its promised savings?"], ["ihd-20.html", "IHD20 \u00b7 Capstone: Industrial plant decarbonization and FEED study", "Which phased design should management authorize for further engineering?"]];
const get=id=>document.getElementById(id), many=s=>[...document.querySelectorAll(s)]
const open=()=>{get('search').showModal();get('q').value='';get('q').focus();get('q').oninput()}
get('open-search').onclick=open
document.addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();open()}})
get('q').oninput=()=>{let res=document.querySelector('#search ol');res.replaceChildren();for(const [url,name,q] of catalog)if((name+' '+q).toLowerCase().includes(get('q').value.trim().toLowerCase())){let a=document.createElement('a');a.href='../lessons/'+url;a.textContent=name;let li=document.createElement('li');li.append(a);res.append(li)}if(!res.children.length)res.textContent='No matching IHD lessons.'}
if(get('sink')){
let x=get('sink');x.oninput=()=>{get('sinkvalue').textContent=(+x.value).toLocaleString('en-CA');get('balance').textContent=x.value+' kW capacity · '+Math.min(1248,+x.value)+' kW recoverable at most · '+Math.max(0,1248-x.value)+' kW remaining'};x.oninput()
let next=many('.track').find(e=>read(e.dataset.code)!=='1')
if(next&&next.dataset.code!=='IHD01'){get('start').href=next.querySelector('a').href;get('start').textContent='Continue '+next.dataset.code}
get('find').addEventListener('input',()=>many('.mod').forEach(e=>e.hidden=![...e.querySelectorAll('li')].some(li=>li.style.display!=='none')))
}
if(get('save-lesson')){
const bm=get('save-lesson'),key='saved-'+bm.dataset.code
function mark(){let set=read(key)==='1';bm.textContent=set?'Bookmarked':'Bookmark';bm.setAttribute('aria-pressed',set)}
bm.onclick=()=>{put(key,read(key)==='1'?'0':'1');mark()};mark()
let mq=matchMedia('(max-width:900px)'),menu=document.querySelector('.side-list')
function collapse(){menu.open=!mq.matches}
mq.addEventListener('change',collapse);collapse()
function progress(){let n=0;many('.side li').forEach(li=>{let yes=read(li.dataset.code)==='1';li.classList.toggle('done',yes);if(yes)n++});get('tcount').textContent=n+'/20';get('tbar').style.width=n*5+'%'}
const current=menu.querySelector('[aria-current]');if(!mq.matches&&current){const rail=menu.closest('.side');rail.scrollTop=Math.max(0,current.offsetTop-rail.clientHeight/2)}
progress();get('done').addEventListener('click',progress)
const toc=get('toc')
many('.lpart').forEach(s=>{let li=toc.querySelector('a[href="#'+s.id+'"]').parentElement
s.querySelectorAll('h3').forEach((h,i)=>{if(h.closest('details,.quiz'))return;h.id=h.id||s.id+'-heading-'+i;let a=document.createElement('a');a.className='sub';a.textContent=h.textContent;a.href='#'+h.id;li.append(a)})})
let links=many('#toc a'),active
function track(){let cur=links.filter(a=>get(a.hash.slice(1)).getBoundingClientRect().top<140).pop()||links[0];if(cur===active)return;active?.classList.remove('on');active=cur;cur.classList.add('on');let box=toc.parentElement;if(cur.offsetTop>box.scrollTop+box.clientHeight-60||cur.offsetTop<box.scrollTop)box.scrollTop=cur.offsetTop-80}
addEventListener('scroll',track,{passive:true});track()
}
if(get('find')){
const area=get('learning')
function updateLearning(){area.hidden=location.hash!=='#learning';if(!area.hidden){let list=area.querySelector('ul');list.replaceChildren();for(const row of many('.track')){let k=row.dataset.code, saved=read('saved-'+k)==='1', done=read(k)==='1';if(saved||done){let li=document.createElement('li');li.append(row.querySelector('a').cloneNode(true),document.createTextNode((saved?' · Bookmarked':'')+(done?' · Completed':'')));list.append(li)}}if(!list.children.length)list.textContent='Bookmark a lesson or mark it complete to see it here.';area.scrollIntoView()}}
addEventListener('hashchange',updateLearning);updateLearning()

for(let t of many('.track'))if(read('saved-'+t.dataset.code)==='1')t.lastElementChild.textContent+=' ★'
}
})();