/* AI Readiness series Part 4 (source: content/articles/air/p4.py) */
(function(){
var SAMPLE="Item code,Description,Unit,Lead time (days),Unit cost,Last updated,Supplier\nLP-1001,\"Linear pendant, 4 ft, white\",EA,28,142.50,2026-03-14,Supplier A\nLP-1002,\"Linear pendant, 4 ft, black\",EA,,142.50,2026-03-14,Supplier A\nlp1001,Linear pendant 4 ft white,each,28,$139.00,14/03/2024,supplier a\nWS-2040,\"Wall sconce, up and down\",EA,21,88.00,2025-11-02,Supplier B\nWS-2041,\"Wall sconce, down only\",EA,TBD,81.25,2025-11-02,Supplier B\nWS-2041,\"Wall sconce, down only\",EA,TBD,81.25,2025-11-02,Supplier B\n\nDR-3105,\"Driver, 40 W, dimmable\n(replaces DR-3100)\",EA,45,36.10,2026-08-21,Supplier C\nDR-3110,\"Driver, 60 W, 0 to 10 V\",EA,6 weeks,41.75,2026-08-21,Supplier C\nTR-4001,\"Track head, 90 CRI\",EA,0,57.00,Mar 3 2023,Supplier B\nTR-4002,\"Track head, \"\"warm dim\"\"\",EA,35,63.40,2026-01-30,SUPPLIER B\nCX 5007,Custom canopy plate,Ea,,,2022-06-08,\nCX-5008,Custom canopy ring,EA,14,22.80,2026-05-19,Supplier A\n";

var $=function(i){return document.getElementById('air4-'+i)}; if(!$('tool')) return;
var ta=$('csv'), keySel=$('key'), out=$('out'), msg=$('msg'), loose=$('loose'), fileIn=$('file');
var MAXROWS=50000, MAXCH=8*1024*1024, parsed=null, stale=true;
var MONTH=/^(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*$/i;
function el(t,c,s){var e=document.createElement(t);if(c)e.className=c;if(s!=null)e.textContent=s;return e}
function nf(n){return n.toLocaleString('en-CA')}
function pct(a,b){if(!b)return '0%';var p=100*a/b;return p>0&&p<1?'under 1%':(p>99&&p<100?'over 99%':Math.round(p)+'%')}
function pl(n,s,p){return nf(n)+' '+(n===1?s:(p||s+'s'))}
function clip(s,n){s=String(s).replace(/\s+/g,' ').trim();n=n||40;return s.length>n?s.slice(0,n-1)+'\u2026':s}

/* CSV reader: quoted fields may hold separators, line breaks and doubled quotes. Remembers the line each record starts on. */
function parse(t,sep,max){
 var recs=[],row=[],buf='',q=false,wasQ=false,line=1,start=1,qLine=0,i=0,n=t.length,c;
 function field(){row.push(wasQ?buf:buf.trim());buf='';wasQ=false}
 function rec(){field();recs.push({line:start,f:row});row=[]}
 for(;i<n;i++){c=t[i];
  if(q){if(c==='"'){if(t[i+1]==='"'){buf+='"';i++}else q=false}else{if(c==='\n')line++;buf+=c}continue}
  if(c==='"'&&!wasQ&&!buf.trim()){q=true;wasQ=true;buf='';qLine=line}
  else if(c===sep)field();
  else if(c==='\n'){rec();line++;start=line;if(max&&recs.length>=max)return {recs:recs,open:0}}
  else buf+=c}
 if(buf!==''||row.length||wasQ)rec();
 return {recs:recs,open:q?qLine:0}}
function filled(r){return r.f.some(function(v){return v.trim()!==''})}
function sepOf(t){var head=t.slice(0,20000),best=',',score=0;
 [',','\t',';','|'].forEach(function(s){var w=parse(head,s,12).recs.filter(filled).map(function(r){return r.f.length});if(!w.length)return;
  var same=w.filter(function(x){return x===w[0]}).length/w.length,v=w[0]>1?same*10+Math.min(w[0],50)/50:0;if(v>score){score=v;best=s}});
 return best}
function read(text){
 var t=text.replace(/^\uFEFF/,'').replace(/\r\n?/g,'\n'),m=/^sep=(.)\n/i.exec(t),shift=0;if(m){t=t.slice(m[0].length);shift=1}
 var sep=m?m[1]:sepOf(t),p=parse(t,sep),recs=p.recs.filter(filled);
 if(!recs.length)return {err:'There is nothing to check yet. Paste a list or choose a file.'};
 var h=recs.shift(),width=h.f.length,used={},names;
 recs.forEach(function(r){width=Math.max(width,r.f.length)});
 if(width>300)return {err:'This list has more than 300 columns. Export only the columns you need.'};
 names=[];for(var j=0;j<width;j++){var s=clip(h.f[j]||'',60)||'Column '+(j+1),b=s,k=2;while(used['$'+s])s=b+' ('+(k++)+')';used['$'+s]=1;names.push(s)}
 if(!recs.length)return {err:'Only one line was found. The first line should hold column names, with the data below it.',names:names};
 if(recs.length>MAXROWS)return {err:'This list has '+nf(recs.length)+' rows. The limit is '+nf(MAXROWS)+'. Check it in parts.'};
 var odd=recs.filter(function(r){return r.f.length!==h.f.length});
 return {names:names,rows:recs.map(function(r){var f=r.f.slice();while(f.length<width)f.push('');return f}),lines:recs.map(function(r){return r.line+shift}),
  hw:h.f.length,odd:odd.map(function(r){return r.line+shift}),open:p.open?p.open+shift:0,sep:sep}}

/* How a value is written */
var PH=/^(tbd|tbc|tba|n\/?a|n\.a\.|none|null|nil|unknown|\?+|-+|\u2013|\u2014|x{2,}|#n\/a|#ref!|#value!|1900-01-01|1\/1\/1900|01\/01\/1900)$/i;
var UNIT=/^-?\d+(\.\d+)?\s*(days?|d|weeks?|wks?|months?|mos?|years?|yrs?|hours?|hrs?|ea|each|pcs?|kg|g|lbs?|oz|mm|cm|m|ft|in|w|v)\.?$/i;
function kind(v){
 if(/^\d{4}-\d{1,2}-\d{1,2}([ T]\d.*)?$/.test(v))return 'date like 2026-12-31';
 if(/^\d{4}\/\d{1,2}\/\d{1,2}([ T]\d.*)?$/.test(v))return 'date like 2026/12/31';
 if(/^\d{1,2}\/\d{1,2}\/(\d{2}|\d{4})( .*)?$/.test(v))return 'date with slashes, day and month unclear';
 if(/^\d{1,2}-\d{1,2}-(\d{2}|\d{4})$/.test(v))return 'date with dashes, day and month unclear';
 var m=/^(?:\d{1,2}[- ]([A-Za-z]{3,9})\.?[- ,]+\d{2,4}|([A-Za-z]{3,9})\.? \d{1,2},? \d{4})$/.exec(v);
 if(m&&MONTH.test(m[1]||m[2]))return 'date with the month in letters';
 if(/^0\d+$/.test(v))return 'number with a leading zero';
 if(/^[-+]?(\d+(\.\d*)?|\.\d+)$/.test(v))return 'plain number';
 if(/^[-+]?\d+(\.\d+)?e[-+]?\d+$/i.test(v))return 'scientific notation, often a damaged code';
 if(/^[-(]?\s*(CA|US|C)?\$\s*-?[\d,. ]+\)?$/i.test(v)||/^-?[\d,. ]+\s*\$$/.test(v))return 'number with a dollar sign';
 if(/^-?\d{1,3}(,\d{3})+(\.\d+)?$/.test(v))return 'number with comma separators';
 if(/^-?\d+,\d{1,2}$/.test(v))return 'number with a decimal comma';
 if(/^-?\d+(\.\d+)?\s*%$/.test(v))return 'percentage';
 if(UNIT.test(v))return 'number with a unit';
 if(/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v))return 'email address';
 if(/\d/.test(v)&&v.length<=24&&(v.match(/\s/g)||[]).length<=1)return 'code like '+v.replace(/[A-Z]+/g,'A').replace(/[a-z]+/g,'a').replace(/\d+/g,'9');
 return 'text'}
function norm(v){return v.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^\p{L}\p{N}]+/gu,'')||v.trim().toLowerCase()}

function column(rows,j){
 var r={blank:0,ph:0,phv:new Map(),zero:0,space:0,kinds:new Map(),vals:new Map(),n:0,issues:[]};
 rows.forEach(function(f){var raw=f[j],v=raw.trim();if(!v){r.blank++;return}if(PH.test(v)){r.ph++;r.phv.set(v,1);return}
  r.n++;if(raw!==v||/ {2,}/.test(v))r.space++;if(/^0+(\.0+)?$/.test(v))r.zero++;
  var k=kind(v),e=r.kinds.get(k);if(e)e.n++;else r.kinds.set(k,{k:k,n:1,ex:v});
  r.vals.set(v,(r.vals.get(v)||0)+1)});
 var ks=Array.from(r.kinds.values()).sort(function(a,b){return b.n-a.n}),text=(r.kinds.get('text')||{n:0}).n;
 r.free=r.n>0&&(text/r.n>=0.4||(ks[0]&&ks[0].k.indexOf('code like')===0&&ks[0].n/r.n<0.5&&ks.length>5));
 r.ks=ks;
 if(!r.free&&ks.length>1){r.mixed=r.n-ks[0].n;r.issues.push('mixed')}
 var g=new Map();r.vals.forEach(function(c,v){var k=norm(v),a=g.get(k);if(a)a.push(v);else g.set(k,[v])});
 r.variants=[];g.forEach(function(a){if(a.length>1&&new Set(a.map(function(v){return v.replace(/\s+/g,' ')})).size>1)r.variants.push(a)});
 if(r.free&&r.variants.length)r.issues.push('variants');
 return r}

function dupKeys(rows,lines,j,soft){var g=new Map(),blank=0;
 rows.forEach(function(f,i){var v=f[j].trim();if(!v||PH.test(v)){blank++;return}var k=soft?norm(v):v,a=g.get(k);if(a)a.push(i);else g.set(k,[i])});
 var groups=[],extra=0;g.forEach(function(a){if(a.length>1){groups.push(a);extra+=a.length-1}});
 groups.sort(function(a,b){return b.length-a.length});return {groups:groups,extra:extra,blank:blank}}
function dupRows(rows){var s=new Map(),extra=0,ex=[];rows.forEach(function(f,i){var k=JSON.stringify(f.map(function(v){return v.trim()}));if(s.has(k)){extra++;if(ex.length<5)ex.push([s.get(k),i])}else s.set(k,i)});return {extra:extra,ex:ex}}

function kpi(l,v,s,bad){var d=el('div','kpi'+(bad?' bad':' good'));d.appendChild(el('span','kl',l));d.appendChild(el('span','kv',v));d.appendChild(el('span','ks',s));return d}
function render(){
 out.textContent='';if(!stale)out.style.opacity='';if(!parsed)return;
 if(parsed.err){var e=el('p','air4-warn',parsed.err);out.appendChild(e);return}
 var R=parsed.rows,L=parsed.lines,N=R.length,W=parsed.names.length,j=Math.max(0,+keySel.value||0),cols=parsed.cols,blank=0;
 cols.forEach(function(c){blank+=c.blank});
 var dr=parsed.dr,dk=dupKeys(R,L,j,loose.checked),mixed=cols.filter(function(c){return c.issues.length}).length;
 var k=el('div','air4-kpis');
 k.appendChild(kpi('Rows checked',nf(N),pl(W,'column')));
 var hold=0;cols.forEach(function(c){hold+=c.ph});
 k.appendChild(kpi('Blank cells',pct(blank,N*W),nf(blank)+' of '+nf(N*W)+(hold?', plus '+pl(hold,'placeholder'):''),blank+hold>0));
 k.appendChild(kpi('Repeats in the unique column',nf(dk.extra),pct(dk.extra,N)+' of rows',dk.extra>0));
 k.appendChild(kpi('Exact copies of a row',nf(dr.extra),pct(dr.extra,N)+' of rows',dr.extra>0));
 k.appendChild(kpi('Columns with mixed styles',nf(mixed),'of '+nf(W),mixed>0));
 out.appendChild(k);
 var warn=[];
 if(parsed.open)warn.push('A quotation mark opened on line '+parsed.open+' is never closed. Everything after it was read as one value, so fix that line first.');
 if(parsed.odd.length)warn.push(pl(parsed.odd.length,'row')+(parsed.odd.length===1?' does':' do')+' not have the same number of values as the first line ('+parsed.hw+'). See line '+parsed.odd.slice(0,5).join(', ')+(parsed.odd.length>5?' and others':'')+'. Check for commas that are not inside quotation marks.');
 if(W===1)warn.push('Only one column was found. Empty lines are skipped, so blanks in a single column are not counted.');
 warn.forEach(function(w){out.appendChild(el('p','air4-warn',w))});

 out.appendChild(el('p','air4-h','Column by column'));
 var t=el('table','air4-tbl'),th=el('thead'),tr=el('tr');['Column','Blank','What was found'].forEach(function(h){var x=el('th',null,h);x.scope='col';tr.appendChild(x)});th.appendChild(tr);t.appendChild(th);
 var tb=el('tbody');
 cols.slice(0,60).forEach(function(c,i){var r=el('tr'),h=el('th',null,parsed.names[i]),b=el('td','air4-b'),d=el('td');h.scope='row';r.appendChild(h);
  b.appendChild(el('span','air4-bl','Blank: '));b.appendChild(el('b',null,pct(c.blank,N)));b.appendChild(el('span','air4-n',nf(c.blank)+' of '+nf(N)+(c.ph?', plus '+pct(c.ph,N)+' placeholders':'')));var bar=el('span','air4-bar'),fi=el('span');fi.style.width=(100*(c.blank+c.ph)/N)+'%';bar.appendChild(fi);b.appendChild(bar);r.appendChild(b);
  var any=false;function add(tag,s,cls){any=true;var p=el('p');p.appendChild(el('span','air4-tag '+cls,tag));p.appendChild(document.createTextNode(' '+s));d.appendChild(p)}
  if(!c.n&&!c.ph)add('Empty','No values in this column.','bad');
  if(c.mixed)add('Mixed',pl(c.ks.length,'format')+': '+c.ks.slice(0,5).map(function(x){return nf(x.n)+' \u00d7 '+x.k+' ('+clip(x.ex,24)+')'}).join('; ')+(c.ks.length>5?'; and more':'')+'.','bad');
  if(c.ph)add('Placeholder',pl(c.ph,'value')+' such as '+Array.from(c.phv.keys()).slice(0,3).join(', ')+'. Count these as blank.','mid');
  if(c.free&&c.variants.length)add('Spelling',pl(c.variants.length,'value')+' written more than one way: '+c.variants.slice(0,3).map(function(a){return a.slice(0,3).map(function(v){return clip(v,34)}).join(' / ')}).join('; ')+'.','mid');
  if(c.zero)add('Zero',pl(c.zero,'zero')+'. Check whether each one is real or means "not known".','mid');
  if(c.space)add('Spaces',pl(c.space,'value')+' with extra spaces.','mid');
  if(c.free&&c.vals.size>1&&c.vals.size<=8&&c.n>c.vals.size)add('Values',Array.from(c.vals.entries()).sort(function(a,b){return b[1]-a[1]}).map(function(v){return clip(v[0],24)+' ('+nf(v[1])+')'}).join(', ')+'.','ok');
  if(!any)add('OK',c.free?'Free text. No format problem found.':'All values look like: '+c.ks[0].k+'.','ok');
  r.appendChild(d);tb.appendChild(r)});
 t.appendChild(tb);out.appendChild(t);
 if(W>60)out.appendChild(el('p','air4-help','The first 60 of '+W+' columns are shown.'));

 out.appendChild(el('p','air4-h','Repeats in "'+parsed.names[j]+'"'));
 if(!dk.groups.length)out.appendChild(el('p',null,'No value appears twice in this column.'));
 else{var ul=el('ul');dk.groups.slice(0,10).forEach(function(a){ul.appendChild(el('li',null,Array.from(new Set(a.map(function(i){return clip(R[i][j],40)}))).slice(0,4).join(' / ')+': '+a.length+' rows, on lines '+a.slice(0,8).map(function(i){return L[i]}).join(', ')+(a.length>8?' and more':'')))});out.appendChild(ul);
  if(dk.groups.length>10)out.appendChild(el('p','air4-help','The first 10 of '+nf(dk.groups.length)+' groups are shown.'));
  out.appendChild(el('p','air4-help','A match is a suspect, not proof. Have the owner of the list look at each group before merging.'))}
 if(dk.blank)out.appendChild(el('p',null,pl(dk.blank,'row')+(dk.blank===1?' has':' have')+' no value in this column, so '+(dk.blank===1?'it was':'they were')+' left out of the match.'));
}
function guess(names){var i=names.findIndex(function(n){return /(^|[^a-z])(id|code|sku|item|part|number|no|key)([^a-z]|$)/i.test(n)});return i<0?0:i}
function check(say){
 var v=ta.value;if(v.length>MAXCH){parsed={err:'This list is larger than 8 MB. Check it in parts.'}}else parsed=read(v);
 var old=keySel.options.length?keySel.options[keySel.selectedIndex].textContent:'';keySel.textContent='';
 if(!parsed.err){parsed.cols=parsed.names.map(function(_,j){return column(parsed.rows,j)});parsed.dr=dupRows(parsed.rows);
  parsed.names.forEach(function(n,i){var o=el('option',null,n);o.value=i;keySel.appendChild(o)});
  var at=parsed.names.indexOf(old);keySel.value=String(at<0?guess(parsed.names):at)}
 stale=false;render();msg.textContent=say?(parsed.err?'Not checked.':'Checked '+pl(parsed.rows.length,'row')+'.'):''}
function mode(s){$('sample').classList.toggle('on',s);$('sample').setAttribute('aria-pressed',s)}
function reset(){keySel.textContent=''}
$('go').addEventListener('click',function(){check(true)});
$('sample').addEventListener('click',function(){ta.value=SAMPLE;fileIn.value='';mode(true);reset();check(true)});
$('clear').addEventListener('click',function(){ta.value='';fileIn.value='';parsed=null;stale=true;mode(false);reset();out.textContent='';out.style.opacity='';msg.textContent='Cleared.';ta.focus()});
ta.addEventListener('input',function(){mode(false);if(!stale||msg.textContent){stale=true;out.style.opacity=parsed?'.45':'';msg.textContent=parsed?'The list has changed. The results below are for the previous list. Press Check the data.':'Press Check the data.'}});
/* Browsers insert very long pasted text slowly, so large pastes go in directly. */
ta.addEventListener('paste',function(e){var d=e.clipboardData&&e.clipboardData.getData('text/plain');if(!d||d.length<50000)return;e.preventDefault();
 ta.setRangeText(d,ta.selectionStart,ta.selectionEnd,'end');ta.dispatchEvent(new Event('input',{bubbles:true}))});
keySel.addEventListener('change',render);loose.addEventListener('change',render);
fileIn.addEventListener('change',function(){var fl=fileIn.files[0];if(!fl)return;
 function fail(s){parsed={err:s};ta.value='';mode(false);reset();render();msg.textContent='Not checked.'}
 if(fl.size>MAXCH)return fail('This file is larger than 8 MB. Check it in parts.');
 var rd=new FileReader();rd.onerror=function(){fail('The file could not be read.')};
 rd.onload=function(){var b=new Uint8Array(rd.result),s;
  if(b[0]===0x50&&b[1]===0x4B||b[0]===0xD0&&b[1]===0xCF)return fail('This looks like an Excel workbook. Open it, choose Save As, pick CSV, and load that file.');
  if(b[0]===0xFF&&b[1]===0xFE)s=new TextDecoder('utf-16le').decode(b);
  else try{s=new TextDecoder('utf-8',{fatal:true}).decode(b)}catch(e){s=new TextDecoder('windows-1252').decode(b)}
  ta.value=s;mode(false);reset();check(true)};
 rd.readAsArrayBuffer(fl)});
ta.value=SAMPLE;mode(true);check(false);
})();
