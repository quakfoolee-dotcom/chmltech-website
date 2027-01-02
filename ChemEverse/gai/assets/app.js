'use strict';
const $=(s,p=document)=>p.querySelector(s), $$=(s,p=document)=>Array.from(p.querySelectorAll(s));
const fmt=x=>!Number.isFinite(x)?'—':x===0?'0':Math.abs(x)<.01||Math.abs(x)>=1e5?x.toExponential(3):String(Number(x.toFixed(Math.min(4,Math.max(0,3-Math.floor(Math.log10(Math.abs(x))))))));
const escapeHTML=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
$$('[data-math]').forEach(e=>{try{const display=e.classList.contains('mathblock');e.replaceChildren();
 const items=display?e.dataset.math.split(/,?\\q{1,2}uad\s*/):[e.dataset.math]
 for(const item of items){const span=document.createElement('span');e.append(span);katex.render(item,span,{displayMode:display,throwOnError:true,strict:'ignore'})}}catch(err){console.error(err);}});
$('#theme')?.addEventListener('click',()=>{document.documentElement.classList.toggle('dark');try{localStorage.setItem('gai-theme',document.documentElement.classList.contains('dark')?'dark':'light');}catch{}});
try{if(localStorage.getItem('gai-theme')==='dark')document.documentElement.classList.add('dark');}catch{}

const searchIndex={"gai01": "What can an assistant decide? An assistant drafts \u201cA-601 exceeds its delivery target and meets all quality requirements.\u201d How much of that sentence can the project engineer keep? Separate transcription, interpretation, calculation and approval. Explain next-token prediction in a large language model and classify each claim as sourced, derived, assumed or unresolved. Language models How a language model writes one token at a time A large language model (LLM) learns patterns from text. During generation it repeatedly predicts what can come next, using the text available at that moment. Follow the next token Give each operation a name Build a claim ledger Test the rule on ten claims", "gai02": "Tokens, context and engineering notation The row reads \u201cRO-501 990\u201d. The preceding header disappeared when a long input was shortened. What can you still report? Explain how token boundaries and limited context affect tags, units and table headings. Distinguish input length from the space reserved for an answer. Tokens and token IDs How a tokenizer turns an equipment tag into integers A tokenizer divides text into pieces called tokens. Its vocabulary assigns an integer ID to each piece. These IDs let a model look up representations of text. Trace the tokens that matter Budget both sides of the exchange Restore the unit before interpreting a row Pack by meaning", "gai03": "Embeddings and equipment identity A search for RO-501 permeate returns a convincing paragraph about UF-401. How can the words agree while the equipment is wrong? Represent a query and a passage as vectors. Compute cosine similarity and explain why similar descriptions can still refer to different assets. Embeddings and vectors How a token ID becomes a vector An embedding is a list of learned numbers. An input embedding represents one vocabulary entry. A passage embedding represents a longer piece of text for tasks such as search. Create a geometric comparison Separate a word from a concept Inspect five candidates Make identity a separate test", "gai04": "Attention, sampling and uncertainty Five drafts agree that a flow is hourly. The table says daily. Why would a language model repeat the wrong unit so consistently? Interpret query, key and value vectors in a small attention example. Distinguish attention weights from evidence and sampling temperature from factual confidence. Transformer and self-attention Inside a decoder-only transformer A transformer updates one vector at each token position. In a causal decoder, each position can gather information from itself and earlier positions. The final position supplies the scores for the next token. Trace a single attention head Keep two softmax operations distinct Change sampling without changing evidence Check repeatability and validity separately", "gai05": "Prompt design for engineering reviews \u201cWhat is the feed?\u201d has at least three plausible numerical answers in A-601. What would make the request unambiguous? Specify the user, decision, boundary, source priority, allowed operations and required response. Define when the assistant must ask for missing information. Prompt design How a prompt sets the task and the evidence A prompt is the input that guides generation. A useful engineering prompt separates the task, source material and expected answer so a reviewer can check each one. Define the decision before the prompt Specify the evidence contract Compare six fixed requests Change one instruction at a time", "gai06": "Structured extraction from datasheets The parser returns a valid record for a vendor guarantee of zero. The original cell was blank. Where should the extraction pipeline have stopped? Define required fields, types, allowed units, null handling and source locators. Explain why a valid JSON record can still contain the wrong value. Structured output and JSON How a sentence becomes a typed record Structured output gives software predictable fields. JSON is a text format for that record. A schema specifies the required keys, allowed types and other constraints. Define one field precisely Specify the data contract Separate syntax, schema and evidence Build twelve challenge records", "gai07": "Dimensional checks and balances One assistant reports a recovery of 75%, another 74.25%, and a third 69.39%. Which denominator belongs to each calculation? Define a control volume, convert rates to a common basis and reconcile water-equivalent volume at steady state. Explain the additional data needed to close a solute balance. Numerical grounding How an assistant connects words to a balance Numerical grounding means connecting each number in an answer to a source field, a physical meaning and a reproducible calculation. Draw the control volume Choose the conserved quantity Check the RO boundary Widen the boundary and test the claim", "gai08": "Reviewing AI-generated Python A generated function predicts the correct delivery at 75% recovery. What other tests would expose a mistake before the function enters a client workbook? Translate a calculation request into inputs, outputs and invariants. Inspect a candidate function before running reviewed code in a local, isolated exercise. Code generation and testing How to test a function proposed by a model A code model generates text that resembles a program. Execution and verification are separate operations. A test needs an expected answer obtained independently of the generated code. Write the contract before the code Read every operation Make the defects observable Preserve a failing example", "gai09": "Document registers and revision control The project folder contains a signed 700 m\u00b3/d requirement and a newer draft asking for 760. Which number belongs in the design review? Define document identity, status, revision and authority by question type. Explain the difference between recency and approval for a particular purpose. Metadata filtering How a search system decides which records qualify Metadata describes a document\u2019s identity, issue, scope and status. A retrieval system can use those fields to limit the records a language model sees. Define the question first Give each issue its own identity Filter before ranking Resolve a tie explicitly", "gai10": "Parsing drawings, tables and notes A retrieval result says \u201cUF-401 | 990\u201d. How would you prove whether 990 describes an hourly capacity, a daily net flow or an entirely different column? Preserve row headers, equipment tags, page anchors and drawing references when extracting text. Compare fixed-length passages with engineering sections. Parsing and chunking How a parser reconstructs a table row Parsing converts a document\u2019s layout into meaningful parts. Chunking then divides those parts into retrievable passages. A scanner can capture every character and still lose the relationship between them. Capture a statement, not a cell Restore drawing context Choose a segmentation rule Round-trip the extraction", "gai11": "Hybrid search for plant documents An exact search finds RO-501 immediately. A search for \u201creclaimed water promised to the owner\u201d finds a different record. How many passages must the reviewer read to compare the design with the promise? Compare term-based retrieval, dense vectors and rank fusion. Use exact tag filtering where equipment identity is essential and assess top-k evidence coverage. Hybrid retrieval How two searches produce one reading list Hybrid retrieval combines exact words with meaning. A lexical search can recognize an equipment tag, while a dense search can connect \u201creclaimed water\u201d with \u201creuse\u201d. Separate eligibility from relevance Build two independent rankings Combine ranks, then inspect the record Choose a depth against a budget", "gai12": "Grounded answers and citations \u201cA-601 meets the water requirement.\u201d The sentence sounds decisive. Which parts can the available records actually support? Assemble retrieved evidence into a compact answer. Link each factual claim to a precise location and each derived claim to its inputs and calculation. Retrieval-augmented generation How RAG connects an answer to its sources Retrieval-augmented generation (RAG) supplies selected evidence to the model at question time. The model can use these passages without being retrained on the project. It can still misread a passage or cite the wrong one, so a person must check the answer against the source. A passage can also carry text that is written to steer the model. GAI18 covers this prompt injection risk. Split the conclusion into claims Make a citation reproducible Link a calculation to its parents Give a partial answer when justified", "gai13": "Tool calls with explicit limits The assistant has identified a useful calculation. Who checks that it has chosen the right function, the right units and a permitted action? Define an allowlisted calculator, typed inputs, permitted ranges, error responses and a human review point. Separate a request for a calculation from authority to act. Tool calls and arguments How a model asks a calculator for help A tool call is a structured request from a model to an application. For a function that you define, the application controls execution. Some services also run built-in tools, such as web search, on their own servers. Your application does not check those calls first, so decide which of them to allow. The tool result then becomes evidence for the next response. Separate a proposal from an execution Specify the input contract Return an explicit disposition Preserve the review boundary", "gai14": "Verified engineering calculators A spreadsheet calculates 825 m\u00b2 of ultrafiltration area. A second review adds downtime and reports 916.7 m\u00b2. Which value belongs in the memo? Build deterministic functions for membrane recovery, active area and delivery margin. State steady-flow assumptions and distinguish net area from installed capacity. Deterministic tools Why the function needs a fixed calculation basis A deterministic tool follows an explicit calculation rule. The language model can propose which function to use, but the engineering question determines which quantity stays fixed. Name the averaging interval Translate demand into active area Distinguish observed and specified recovery Check the decision threshold", "gai15": "Spreadsheet integration and audit trails An A-601 workbook still shows 742.5 m\u00b3/d after the feed was changed. Did the calculation fail, or are you reading yesterday\u2019s stored result? Map typed fields to named inputs and protect calculation cells. Record source revisions, input changes and formula results with a stable case identifier. Spreadsheet integration How a structured update reaches a scratch sheet A workbook adapter maps fields in a request to designated input cells. It can also check formulas and retrieve results after a calculation engine recalculates the sheet. Make the input contract explicit Keep a calculation cell intact Check both the stored result and its origin Compare like quantities", "gai16": "Drafting an engineering review memo The assistant writes \u201cthe plant delivered 742.5 m\u00b3 yesterday.\u201d The only record on the desk is a design calculation. Which words must change before the memo can circulate? Distinguish a client requirement, a design prediction and a verified observation. Turn a claim ledger into a short memo with assumptions, exceptions and owners. Grounded drafting How a claim ledger becomes a memo A claim ledger is a small table that links each proposed statement to evidence. It lets a reviewer check individual assertions before the model combines them into fluent prose. Give each sentence a job Build a ledger before drafting Resolve scope before comparing Make exceptions actionable", "gai17": "Measuring errors on unseen cases An assistant answers two of twelve answerable questions correctly and refuses the other ten. Its developer advertises 100% accuracy. Which denominator went missing? Define a question-level score and a claim-level score. Distinguish retrieval failure, arithmetic failure and unsupported inference. Avoid tuning on final test results. Evaluation and abstention How to score an answer, an error and a refusal An evaluation compares a frozen system\u2019s responses with a reference set. Counting only responses the system chose to give can conceal how little of the workload it handles. Define the unit of success Trace the first failure Use the right denominator for refusals Keep the final set unseen", "gai18": "Confidentiality and document trust A teaching appendix contains an invented contact identifier next to an equipment note. Can the class use the note without copying the identifier into a model prompt, an export or a log? Classify documents by permitted use. Explain data minimization, why retrieved text is untrusted and where a reviewer must intervene. Use synthetic records only. Document trust and permissions How to keep retrieved instructions outside the controls A retrieved document may contain language that sounds like an instruction to the assistant. This is a prompt injection risk. Applications should enforce permissions independently of the model\u2019s wording. No known prompt or filter stops every attack of this kind. So also limit what the assistant can reach and what it can do. A missed instruction then does less harm. Start at the purpose of use Minimize the information that travels Keep evidence and authority separate Test every destination", "gai19": "Human verification and escalation The membrane produced 742.5 m\u00b3 in a day. The owner received 690 m\u00b3. Before calling the 52.5 m\u00b3 difference a leak, what evidence should a reviewer request? Design a review checklist for source authority, physical plausibility, scope and communication. Decide when to answer partially and when to stop. Human review and escalation How an assistant handles missing evidence An escalation rule tells the application when to stop a conclusion and involve a reviewer. The assistant can still report supported facts and explain what evidence is missing. Draw the reporting boundary Review the evidence in order Choose a disposition for each claim Preserve the first review", "gai20": "Capstone \u2022 Defend the A-601 assistant The owner asks whether A-601 meets the reuse requirement. Demonstrate the quantity calculation, identify what would change your answer and defend the exact scope of assistance you would allow. Integrate retrieval, calculations, references and review. Decide which question classes the assistant can support and which must remain with a human reviewer. End-to-end AI workflow How a question becomes a defensible recommendation An engineering assistant combines language generation, retrieval, tools and a review process. Each part has a different job and a different way to fail. Freeze the submission before the demonstration Compare three routes to an answer Apply the acceptance rules without averaging away failures Defend the narrowest supported use"};
const learn=$('#learning'),dialog=$('#search'),q=$('#q'),results=$('#results'),current=$('.lesson')?.dataset.slug;
let progress={done:[],saved:[]},personal=false;
const sk='chemeverse:study:v1', dk='chemeverse:done:v1', scoped=a=>a.filter(x=>/^gai-\d\d$/.test(x)).map(x=>x.replace('-','')), canonical=k=>k.replace('gai','gai-');
function previous(){return {version:1,bookmarks:[],recent:[],attempts:[],...JSON.parse(localStorage.getItem(sk)||'{}')}}
try{progress={done:scoped(JSON.parse(localStorage.getItem(dk)||'[]')),saved:scoped(previous().bookmarks)}}catch{}
function saveProgress(key){
 const p=previous(),slug=canonical(current),set=new Set(key==='done'?JSON.parse(localStorage.getItem(dk)||'[]'):p.bookmarks);
 if(progress[key].includes(current))set.add(slug);else set.delete(slug);
 if(key==='done')localStorage.setItem(dk,JSON.stringify([...set]));
 else{p.bookmarks=[...set];localStorage.setItem(sk,JSON.stringify(p))}
}
if(current&&window.self===window.top)try{let p=previous();p.recent=[...new Set([canonical(current),...p.recent])].slice(0,12);localStorage.setItem(sk,JSON.stringify(p))}catch{}
function paint(){
 const rows=$$('li[data-slug]');
 rows.forEach(row=>{const k=row.dataset.slug,done=progress.done.includes(k);row.classList.toggle('done',done);$('small',row).textContent=done?'Complete':progress.saved.includes(k)?'Saved':''});
 if(current){
  $('#tbar').style.width=progress.done.length*5+'%';$('#tcount').textContent=progress.done.length+'/20';
  const done=progress.done.includes(current),saved=progress.saved.includes(current);
  $('#done-state').hidden=!done;$('#mark-done').textContent=done?'Mark incomplete':'Mark complete';
  $('#save-lesson').textContent=saved?'Bookmarked':'Bookmark';$('#save-lesson').setAttribute('aria-pressed',saved)
 }else{
  $('#tally').textContent=progress.done.length?' · '+progress.done.length+' complete':'';
  const next=rows.find(x=>!progress.done.includes(x.dataset.slug));
  if(next&&progress.done.length){$('#start').href=$('a',next).href;$('#start').textContent='Continue '+next.dataset.slug.toUpperCase()+' →'}
 }
}
function toggle(key){let a=progress[key];if(a.includes(current))a.splice(a.indexOf(current),1);else a.push(current);try{saveProgress(key)}catch{$('#done-state').textContent='Progress is temporary because browser storage is unavailable.';$('#save-lesson').title='Temporary bookmark on this device'}paint()}
$('#mark-done')?.addEventListener('click',()=>toggle('done'));$('#save-lesson')?.addEventListener('click',()=>toggle('saved'));paint();
function showResults(){
 results.replaceChildren();const query=q.value.toLowerCase().trim();
 for(const row of $$('li[data-slug]')){
 const a=$('a',row),slug=row.dataset.slug;if(personal&&!progress.done.includes(slug)&&!progress.saved.includes(slug))continue;
 if(!(slug+' '+canonical(slug)+' '+a.textContent+' '+searchIndex[slug]).toLowerCase().includes(query))continue;
 const li=document.createElement('li'),link=document.createElement('a');link.href=a.href;link.textContent=(current?slug.toUpperCase()+' · ':'')+a.textContent+(personal?' · '+$('small',row).textContent:'');li.append(link);results.append(li);
 }
 if(!results.children.length){const li=document.createElement('li');li.style.padding='16px';li.textContent=personal?'No matching saved or completed GAI lessons in this browser.':'No matching GAI lessons.';results.append(li)}
}
function search(saved){personal=saved;q.value='';q.placeholder=saved?'My learning · Saved and completed GAI lessons':'Search GAI lessons and equipment…';showResults();dialog.showModal();q.focus()}
learn.onclick=e=>{e.preventDefault();search(true)};$('#open-search').onclick=()=>search(false);q.oninput=showResults;
document.addEventListener('keydown',e=>{if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'){e.preventDefault();search(false)}});
if(current){
 const links=$$('.toc ol a');function sync(){const a=links.filter(el=>$(el.hash).getBoundingClientRect().top<=120).pop()||links[0];links.forEach(el=>el.classList.toggle('on',a===el))}
 addEventListener('scroll',sync,{passive:true});sync();
 const menu=$('#tracknav'), side=$('.side');
 let compact;
 function showCurrentLesson(){
  if(compact || !menu.open)return;
  const row=menu.querySelector('[aria-current="page"]');
  const bounds=side.getBoundingClientRect(), link=row.getBoundingClientRect();
  if(link.bottom>bounds.bottom-18 || link.top<bounds.top)
    side.scrollTop+=link.top-bounds.top-side.clientHeight*.58;
 }
 // A newly embedded lesson may initially have a provisional viewport.
 // Keep a learner's open mobile menu intact during same-breakpoint resizes.
 function layoutMenu(){
  const narrow=window.innerWidth<=900;
  if(narrow!==compact || !narrow)menu.open=!narrow;
  compact=narrow;
  showCurrentLesson();
 }
 layoutMenu();
 addEventListener('resize',layoutMenu,{passive:true});
 addEventListener('pageshow',layoutMenu);
 document.fonts.ready.then(layoutMenu);
}

;(()=>{
// The parts of the runnable Python box that need no browser: colouring, package names, comparison and messages.

const KEYWORDS = new Set('False None True and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield'.split(' '));
const BUILTINS = new Set('abs all any bool dict enumerate filter float format int isinstance len list map max min next open pow print range reversed round set sorted str sum tuple zip'.split(' '));
const TOKEN = /(#[^\n]*)|((?:\b[rRbBuUfF]{1,2})?(?:"""[\s\S]*?(?:"""|$)|'''[\s\S]*?(?:'''|$)|"(?:\\[\s\S]|[^"\\\n])*"?|'(?:\\[\s\S]|[^'\\\n])*'?))|(\b(?:0[xX][\da-fA-F_]+|\d[\d_]*(?:\.[\d_]*)?(?:[eE][+-]?\d+)?j?)|\.\d+(?:[eE][+-]?\d+)?)|([A-Za-z_]\w*)/g;
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

/** Python source as HTML with <i class="…"> around comments, strings, numbers, keywords and built-ins. */
function highlight(code) {
  let out = '', at = 0, prev = '';
  for (const m of code.matchAll(TOKEN)) {
    const [t, com, str, num, name] = m;
    out += esc(code.slice(at, m.index));
    const attr = code[m.index - 1] === '.';
    const c = com ? 'c' : str ? 's' : num ? 'n' : prev === 'def' || prev === 'class' ? 'd' : !attr && KEYWORDS.has(name) ? 'k' : !attr && BUILTINS.has(name) ? 'b' : '';
    out += c ? `<i class="${c}">${esc(t)}</i>` : esc(t);
    at = m.index + t.length;
    prev = name || '';
  }
  return out + esc(code.slice(at));
}

const lineNumbers = (code) => code.split('\n').map((_, i) => i + 1).join('\n');

// Import name → package name.
const PACKAGES = { numpy: 'numpy', scipy: 'scipy', pandas: 'pandas', matplotlib: 'matplotlib', CoolProp: 'coolprop', iapws: 'iapws', openpyxl: 'openpyxl' };

/** Add-on packages a script imports, and roughly how much they download the first time. */
function packagesFor(code) {
  const found = new Set();
  for (const m of code.matchAll(/(?:^|;)[ \t]*(?:from[ \t]+(\w+)[\w.]*[ \t]+import\b|import[ \t]+([^\n#;]+))/gm)) {
    if (m[1]) found.add(m[1]);
    else for (const part of m[2].split(',')) found.add(part.trim().split(/[.\s;]/)[0]);
  }
  // pandas reads and writes Excel files through openpyxl, without an import in the script
  if (found.has('pandas') && /\b(?:to_excel|read_excel|ExcelWriter|ExcelFile)\b/.test(code)) found.add('openpyxl');
  const names = [...found].filter((n) => Object.hasOwn(PACKAGES, n));
  const list = names.map((n) => PACKAGES[n]);
  // pandas and zoneinfo read time zones from the tzdata package in the browser
  if (found.has('zoneinfo') || (found.has('pandas') && /\btz\b|tz_|America\/|UTC/.test(code))) list.push('tzdata');
  // Megabytes to download: numpy 3, scipy 14, pandas 5, matplotlib 10, CoolProp 5; the shared parts count once.
  const base = names.some((n) => n !== 'openpyxl') ? 3 : 0;
  const has = (n) => names.includes(n);
  const mb = base + (has('scipy') || has('iapws') ? 14 : 0) + (has('pandas') ? 5 : 0) + (has('matplotlib') || has('CoolProp') ? 10 : 0) + (has('CoolProp') ? 5 : 0) + (has('openpyxl') ? 1 : 0);
  return { names: list, shown: list.filter((n) => n !== 'tzdata'), mb };
}

const tidy = (s) => s.replace(/\r/g, '').split('\n').map((l) => l.trimEnd()).join('\n').trim();
const sameOutput = (a, b) => tidy(a) === tidy(b);

/** The part of a Python error that is about the reader's script, and a plain-words hint where one helps. */
function explainError(text) {
  const at = text.search(/^ *File "script\.py"/m);
  let trace = (at > 0 && text.startsWith('Traceback') ? 'Traceback (most recent call last):\n' + text.slice(at) : text).trim();
  const lines = [...trace.matchAll(/File "script\.py", line (\d+)/g)];
  const line = lines.length ? Number(lines.at(-1)[1]) : 0;
  const kind = trace.split('\n').findLast((l) => /^\w[\w.]*(?::|$)/.test(l)) ?? '';
  if (/^ModuleNotFoundError/.test(kind)) trace = trace.slice(0, trace.indexOf(kind) + kind.length); // drop Pyodide's advice for programmers
  let hint = '';
  if (/^EOFError/.test(kind)) hint = 'input() does not work here. Set the value in the code instead, for example T = 80.';
  else if (/^SystemExit/.test(kind)) hint = 'The script ended itself early with sys.exit().';
  else if (/^ModuleNotFoundError/.test(kind)) hint = 'This editor includes the bundled Python standard library. To use an additional package, download the script and run it in a Python environment with that package installed.';
  else if (/^(IndentationError|TabError)/.test(kind)) hint = 'Check the spaces at the start of the line: lines in the same block need the same number.';
  else if (/^SyntaxError/.test(kind)) hint = 'Python could not read the line. Look for a missing bracket, quote mark or colon, on this line or the one before.';
  else if (/^NameError/.test(kind)) hint = 'Check the spelling, and that the name is set on an earlier line.';
  else if (/^AssertionError: \w/.test(kind)) hint = `The script checks its inputs: ${kind.slice(16).trim()}.`;
  else if (/^ZeroDivisionError/.test(kind)) hint = 'A denominator is zero. Check the inputs that you changed.';
  else if (/^ValueError: (math domain|expected a (non-negative|positive))/.test(kind)) hint = 'A logarithm or square root was given a number outside its range. Check the inputs that you changed.';
  return { trace, line, hint };
}

const lineStart = (text, at) => (at ? text.lastIndexOf('\n', at - 1) + 1 : 0);

/** Enter keeps the indentation of the line, and goes one step deeper after a colon. */
function enterAt(text, start, end) {
  const from = lineStart(text, start);
  const line = text.slice(from, start);
  const indent = line.match(/^[ \t]*/)[0];
  const bare = highlight(line).replace(/<i class="[cs]">.*?<\/i>/g, ''); // a colon in a comment or a text does not open a block
  const deeper = /:\s*$/.test(bare) ? '    ' : '';
  const add = '\n' + indent + deeper;
  return { text: text.slice(0, start) + add + text.slice(end), at: start + add.length };
}

/** Tab indents and Shift+Tab un-indents the selected lines; with no selection Tab adds spaces to the next stop. */
function tabAt(text, start, end, back) {
  const from = lineStart(text, start);
  if (!back && start === end) {
    const add = ' '.repeat(4 - ((start - from) % 4));
    return { text: text.slice(0, start) + add + text.slice(end), start: start + add.length, end: start + add.length };
  }
  const stop = end > start && text[end - 1] === '\n' ? end - 1 : end;
  const lines = text.slice(from, stop).split('\n');
  let first = 0, total = 0;
  const out = lines.map((l, i) => {
    const n = back ? -(l.match(/^ {0,4}/)[0].length) : l ? 4 : 0;
    if (i === 0) first = n;
    total += n;
    return n < 0 ? l.slice(-n) : ' '.repeat(n) + l;
  }).join('\n');
  return { text: text.slice(0, from) + out + text.slice(stop), start: Math.max(from, start + first), end: Math.max(from, end + total) };
}

// The runnable Python box on the page: an editor over the lesson's script, and one Python worker shared by all boxes.
// Nothing is downloaded until the reader presses Run.


let worker = null;  // the shared Python, kept between runs
let active = null;  // the box that is running
let last = null;    // the box that ran last, and whether its code had been changed
let runs = 0;       // each run has its own number, so late messages from an earlier one are dropped

function stopWorker() { worker?.terminate(); worker = null; }

function getWorker(path) {
  if (worker) return worker;
  const url = new URL((document.body.dataset.root ?? '/') + path, location.href);
  worker = new Worker(url, { type: 'module' });
  const mine = worker;
  worker.onmessage = ({ data }) => { if (mine === worker && data.id === runs) active?.receive(data); };
  worker.onerror = (e) => { e.preventDefault?.(); if (mine !== worker) return; stopWorker(); active?.receive({ type: 'failed', pack: '', text: e.message ?? '' }); };
  return worker;
}

function setUpPython(box) {
  const $ = (s) => box.querySelector(s);
  const wrap = $('.ct-edit'), code = $('.ct-edit code'), pre = $('.ct-edit pre');
  const run = $('.ct-run'), reset = $('.ct-reset'), status = $('.ct-status'), tip = $('.ct-tip');
  const mine = $('.ct-mine'), mineText = $('.ct-mine code'), figs = $('.ct-figs');
  const checked = $('.ct-out'), checkedLabel = $('.ct-out span'), checkedText = $('.ct-out code').textContent;
  const original = code.textContent;
  // Only scripts with a note have these; `plot` holds the plot's own code, run after the script with the same names.
  const tryIt = $('.ct-try'), plotBtn = $('.ct-plot'), plotSay = $('.ct-pstat'), plotFig = $('.ct-pfig'), plotCode = $('.ct-pcode code')?.textContent ?? '';
  const plotHelp = plotSay?.textContent;

  // --- the current run
  let out = '', timer = 0, ran = '', begun = 0, pressed = 0, again = false, plotting = false, python = true, first = null, firstOut = '';

  // --- editor
  const area = document.createElement('textarea');
  Object.assign(area, { value: original, spellcheck: false, autocomplete: 'off', wrap: 'off' });
  for (const [k, v] of Object.entries({ autocapitalize: 'off', autocorrect: 'off', translate: 'no', 'aria-label': 'Python code, editable. Control and Enter runs it.', 'aria-describedby': tip.id })) area.setAttribute(k, v);
  const nums = document.createElement('pre');
  nums.className = 'ct-nums'; nums.setAttribute('aria-hidden', 'true');
  pre.classList.add('ct-code'); pre.setAttribute('aria-hidden', 'true');
  wrap.prepend(nums); wrap.append(area); wrap.classList.add('on');
  const paint = () => {
    code.innerHTML = highlight(area.value) + (area.value.endsWith('\n') || !area.value ? ' ' : '');
    nums.textContent = lineNumbers(area.value);
    plotNote();
    reset.disabled = area.value === original && mine.hidden && !status.textContent;
  };
  // Put a changed text in the editor through the browser's own typing, so that Ctrl+Z still works.
  // A plot stays on the page after an edit, so say when it no longer belongs to the code.
  const plotNote = () => {
    if (plotFig?.firstChild) plotSay.textContent = area.value !== ran ? 'The code has changed since this plot was drawn. Press Show plot again.' : ran === original ? 'Drawn from the original code.' : 'Drawn from your changed code.';
  };
  const put = (text, start, end = start) => {
    const old = area.value;
    let a = 0; while (a < old.length && a < text.length && old[a] === text[a]) a++;
    let z = 0; while (z < old.length - a && z < text.length - a && old[old.length - 1 - z] === text[text.length - 1 - z]) z++;
    const add = text.slice(a, text.length - z);
    area.setSelectionRange(a, old.length - z);
    let ok = old === text;
    try { ok ||= document.execCommand(add ? 'insertText' : 'delete', false, add); } catch { /* fall through */ }
    if (!ok || area.value !== text) area.value = text;
    area.setSelectionRange(start, end); paint(); reveal();
  };
  // The coloured text scrolls sideways under the line numbers, which can hide the caret: bring it into view.
  const ruler = document.createElement('canvas').getContext('2d');
  const reveal = () => {
    const at = area.selectionDirection === 'backward' ? area.selectionStart : area.selectionEnd;
    const css = getComputedStyle(area);
    ruler.font = `${css.fontSize} ${css.fontFamily}`;
    const text = area.value.slice(area.value.lastIndexOf('\n', at - 1) + 1, at).replace(/\t/g, '        ');
    const gutter = nums.offsetWidth, x = gutter + parseFloat(css.paddingLeft) + ruler.measureText(at ? text : '').width;
    // and up or down, when Enter has pushed it out of the window
    const row = area.value.slice(0, at).split('\n').length, h = parseFloat(css.lineHeight);
    const top = area.getBoundingClientRect().top + parseFloat(css.paddingTop) + (row - 1) * h;
    if (top + h > innerHeight - 12) scrollBy({ top: top + 2 * h - innerHeight + 12, behavior: 'instant' });
    if (x < wrap.scrollLeft + gutter + 12) wrap.scrollLeft = x - gutter - 12;
    else if (x > wrap.scrollLeft + wrap.clientWidth - 24) wrap.scrollLeft = x - wrap.clientWidth + 24;
  };
  // Tab indents only once the reader has clicked in the code or typed, so a keyboard user passing through is never caught.
  let typing = false;
  area.addEventListener('pointerdown', () => { typing = true; });
  area.addEventListener('blur', () => { typing = false; });
  area.addEventListener('input', () => { typing = true; paint(); reveal(); });
  area.addEventListener('keyup', (e) => { if (/^(Arrow|Home|End|Page)/.test(e.key)) reveal(); });
  area.addEventListener('keydown', (e) => {
    if (e.isComposing) return;
    if (/^(Arrow|Home|End|Page)/.test(e.key)) requestAnimationFrame(reveal);
    if (e.key === 'Escape') typing = false;
    else if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); if (active !== me) start(); }
    else if (e.key === 'Enter' && !e.shiftKey && !e.altKey) { e.preventDefault(); const r = enterAt(area.value, area.selectionStart, area.selectionEnd); put(r.text, r.at); typing = true; }
    else if (e.key === 'Tab' && typing && !e.ctrlKey && !e.metaKey && !e.altKey) { e.preventDefault(); const r = tabAt(area.value, area.selectionStart, area.selectionEnd, e.shiftKey); put(r.text, r.start, r.end); }
  });

  // --- running
  const buttons = () => { reset.hidden = !python; run.hidden = !python && active !== me; }; // Stop stays in reach on the Excel tab
  const say = (t) => { status.textContent = t; if (plotting) plotSay.textContent = t || plotHelp; };
  const finish = () => { clearInterval(timer); const had = document.activeElement === run; if (active === me) active = null; run.textContent = 'Run'; run.classList.remove('stop'); if (plotBtn) { plotBtn.textContent = 'Show plot'; plotBtn.classList.remove('stop'); } buttons(); wrap.removeAttribute('aria-busy'); paint(); if (had && run.hidden) $('.ct-tab[aria-selected="true"]').focus(); };
  const write = (text, err) => {
    const s = document.createElement('span');
    if (err) s.className = 'err';
    s.style.display = 'inline'; s.textContent = text; mineText.append(s);
  };
  const compare = () => {
    const same = sameOutput(out, checkedText), edited = ran !== original;
    checked.hidden = same;
    checkedLabel.textContent = edited ? 'Checked output of the original code' : 'Checked output';
    return same ? 'Same as the checked output.' : edited ? 'You changed the code, so compare it with the checked output below.' : 'This run differs from the checked output below. This browser may work out the last digits differently.';
  };
  const me = {
    receive(m) {
      if (m.type === 'status') say(m.text);
      else if (m.type === 'running') {
        begun = performance.now(); clearInterval(timer); say('Running…');
        // A quiet counter: outside the live region's text would be read out every second, so only the button shows it.
        timer = setInterval(() => {
          const s = Math.round((performance.now() - begun) / 1000);
          run.textContent = `Stop (${s} s)`;
          if (s === 10) say(/CoolProp/.test(ran) ? 'Still running. CoolProp needs a minute or two to start here, once per page.' : 'Still running. A few long searches take up to a minute here.');
        }, 1000);
      } else if (m.type === 'out') { out += m.text; mine.hidden = false; write(m.text); }
      else if (m.type === 'flood') { stopWorker(); say('Stopped: the script printed more than 200,000 characters. Check for a loop that never ends.'); checkedLabel.textContent = 'Checked output of the original code'; finish(); }
      else if (m.type === 'failed') {
        stopWorker();
        if (again && first) { const f = first; first = null; clear(); out = firstOut; if (out) write(out); me.receive({ ...f, spoiled: false }); return; } // no second try possible: show the first result
        say(m.pack ? `The package ${m.pack} could not be downloaded. Check your connection and press Run again. The checked output is below.`
          : 'Python could not start in this browser. Check your connection and press Run again, or copy the code and run it on your computer. The checked output is below.');
        finish();
      } else if (m.type === 'done') {
        if (m.spoiled) stopWorker();
        // The lesson's own code must match. If an earlier script upset this Python, try once more in a new one.
        if (ran === original && !m.fresh && !again && (m.error || m.plotError || !sameOutput(out, checkedText))) {
          stopWorker(); again = true; clearInterval(timer); run.textContent = 'Stop';
          first = m; firstOut = out; clear(); send(); return;
        }
        if (m.spoiled && !/script\.py/.test(m.error)) {
          mine.hidden = !out; checkedLabel.textContent = 'Checked output of the original code';
          say('Python stopped working and was closed. Check the code and press Run to start it again.'); finish(); return;
        }
        const secs = m.ms < 950 ? `${Math.max(1, Math.round(m.ms))} ms` : `${(m.ms / 1000).toFixed(1)} s`;
        mine.hidden = false;
        for (const f of plotting && m.plotError ? [] : m.figs) { const i = new Image(); i.src = 'data:image/png;base64,' + f; i.alt = plotting ? `${ran === original ? '' : 'With your changes: '}${plotFig.dataset.alt}` : (ran === original && $('.ct-pic img')?.alt) || 'Plot drawn by the script'; (plotting ? plotFig : figs).append(i); }
        if (m.error) {
          const e = explainError(m.error);
          write((out && !out.endsWith('\n') ? '\n' : '') + e.trace, true);
          checked.hidden = false; checkedLabel.textContent = 'Checked output of the original code';
          say(`Python stopped with an error${e.line ? ` on line ${e.line}` : ''}. ${e.hint}`.trim());
        } else {
          if (!out) write('(the script printed nothing)');
          const verdict = compare();
          say(`Finished in ${secs}. ${verdict}${!plotting ? '' : m.plotError ? ' The plot could not be drawn: it needs the names and functions of the original code.' : ' The plot is under the notes.'}`);
          if (plotting && m.plotError) plotSay.textContent = 'The plot could not be drawn: it needs the names and functions of the original code.';
        }
        finish();
      }
    },
    stop(why) { stopWorker(); say(why); finish(); },
  };
  const clear = () => { out = ''; mineText.textContent = ''; figs.textContent = ''; if (plotFig) { plotFig.textContent = ''; plotSay.textContent = plotHelp; } mine.hidden = true; checked.hidden = false; checkedLabel.textContent = 'Output'; };
  function send() {
    try { getWorker(box.dataset.worker).postMessage({ id: ++runs, code: ran, plot: plotting ? plotCode : '', names: packagesFor(plotting ? ran + '\n' + plotCode : ran).names }); }
    catch (e) { me.receive({ type: 'failed', pack: '', text: String(e) }); }
  }
  function start(withPlot = false) {
    if (active) active.stop('Stopped, because another script was started.');
    clear(); plotting = withPlot;
    if (location.protocol === 'file:') { say('Open this page on the website to run the code: a browser cannot start Python from a saved file.'); paint(); return; }
    active = me; ran = area.value; again = false; first = null; pressed = performance.now();
    run.textContent = 'Stop'; run.classList.add('stop');
    if (plotting) { plotBtn.textContent = 'Stop'; plotBtn.classList.add('stop'); }
    wrap.setAttribute('aria-busy', 'true'); reset.disabled = false;
    // What a changed script did to Python must not reach another example. CoolProp is kept: it takes a minute to start.
    if (last && last.box !== me && last.edited && !/CoolProp/.test(last.code + ran)) stopWorker();
    last = { box: me, edited: ran !== original, code: ran };
    say('Starting…');
    send();
  }
  const press = (withPlot) => {
    if (active !== me) start(withPlot);
    else if (performance.now() - pressed > 400) me.stop('Stopped.'); // not on a double click
  };
  run.addEventListener('click', () => press(false));
  plotBtn?.addEventListener('click', () => press(true));
  // "Try it" makes the note's change in the original code and runs it. Ctrl+Z in the editor takes it back.
  tryIt?.addEventListener('click', () => {
    if (active === me) { if (performance.now() - pressed < 400) return; me.stop(''); }
    const text = original.replace(tryIt.dataset.find, () => tryIt.dataset.put);
    if (matchMedia('(pointer: coarse)').matches) { area.value = text; paint(); }
    else { area.focus({ preventScroll: true }); const at = original.indexOf(tryIt.dataset.find); put(text, at, at + tryIt.dataset.put.length); tryIt.focus({ preventScroll: true }); }
    typing = false;
    start();
    wrap.scrollIntoView({ block: 'nearest', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth' });
  });
  // Reset also closes Python, so that the next run starts clean. Ctrl+Z in the editor brings the reader's code back.
  reset.addEventListener('click', () => {
    if (active === me) me.stop(''); else if (!active) stopWorker();
    clear(); say(''); area.focus({ preventScroll: true }); put(original, 0);
    if (matchMedia('(pointer: coarse)').matches) run.focus({ preventScroll: true }); // no on-screen keyboard
    typing = false;
  });
  run.hidden = reset.hidden = tip.hidden = false;
  for (const el of [tryIt, plotBtn, plotSay, $('.ct-plots')]) if (el) el.hidden = false;
  paint();
  return { code: () => area.value, show: (p) => { python = p; buttons(); } };
}

for(const box of document.querySelectorAll('.codetabs')){
 const tabs=[...box.querySelectorAll('.ct-tab')],editor=setUpPython(box);
 const fallback=box.querySelector('.manualcopy');
 tabs.forEach((tab,index)=>{
  tab.onclick=()=>{
   tabs.forEach(t=>{const on=t===tab;t.tabIndex=on?0:-1;t.setAttribute('aria-selected',String(on));document.getElementById(t.getAttribute('aria-controls')).hidden=!on});
   editor.show(index===0);fallback.hidden=true;
  };
  tab.onkeydown=e=>{
   if(['ArrowLeft','ArrowRight','Home','End'].includes(e.key)){
    e.preventDefault();const dest=tabs[e.key==='Home'?0:e.key==='End'?1:1-index];dest.click();dest.focus()
   }
  };
 });
 const copy=box.querySelector('.ct-copy');
 copy.onclick=async()=>{
  const value=tabs[0].getAttribute('aria-selected')==='true'?editor.code():[...box.querySelectorAll('table.xl tbody tr')].map(row=>[...row.querySelectorAll('td')].map(cell=>cell.textContent).join('\t')).join('\r\n');
  try{await navigator.clipboard.writeText(value);copy.textContent='Copied';fallback.hidden=true}
  catch{fallback.hidden=false;const field=fallback.querySelector('textarea');field.value=value;field.focus();field.select()}
  setTimeout(()=>copy.textContent='Copy',1600);
 };
}
})();

const roundXL=(x,n)=>Math.sign(x)*Math.round(Math.abs(x)*10**n)/10**n,models={gai01:(a,b,c,d)=>[((10 - a) - b),(10 * ((10 - a) - b)),(b > 0 ? 1 : 0)],gai02:(a,b,c,d)=>[((a - 12) - b),Math.min(10, Math.max(0, (((a - 12) - b) - (20 * c)))),(((a - 12) - b) >= (10 + (20 * c)) ? 1 : 0)],gai03:(a,b,c,d)=>[((a + b) > 0 ? 1 : 0),((a + b) > 0 ? (a / Math.sqrt(((a ** 2) + (b ** 2)))) : 0),((a + b) > 0 ? ((((1 - d) * a) / Math.sqrt(((a ** 2) + (b ** 2)))) + (d * c)) : 0)],gai04:(a,b,c,d)=>[(100 / (1 + Math.exp(((b - a) / c)))),(100 / (1 + Math.exp(((a - b) / c)))),(100 / ((1 + Math.exp(((b - a) / c))) ** 5))],gai05:(a,b,c,d)=>[(400 / 6),((100 * ((4 + a) - b)) / 6),((100 * (a - b)) / 6)],gai06:(a,b,c,d)=>[(d == 1 ? (a == 0 ? (c >= 0 ? 1 : 0) : (c == (-1) ? 1 : 0)) : 0),(d == 1 ? (a == 0 ? (c == b ? 1 : 0) : (c == (-1) ? 1 : 0)) : 0),(a == 0 ? (d == 1 ? (c == b ? 1 : 0) : 0) : 0)],gai07:(a,b,c,d)=>[(a == 1 ? (1000 + d) : (a == 2 ? 990 : 1000)),(a == 1 ? ((1000 + d) - 1070) : ((990 - ((990 * b) / 100)) - c)),((990 * b) / (a == 1 ? (1000 + d) : (a == 2 ? 990 : 1000))),(((990 * b) / 100) - 700)],gai08:(a,b,c,d)=>[(a == 0 ? 0 : (a == 1 ? (b == 5 ? 1 : 0) : (a == 2 ? (b == 5 ? 0 : 1) : (a == 3 ? (b == 2 ? 1 : 0) : (a == 4 ? ((b == 3 || b == 5) ? 0 : 1) : (b == 3 ? 1 : 0)))))),(a == 0 ? 0 : (a == 2 ? 5 : (a == 4 ? 4 : 1))),(6 - (a == 0 ? 0 : (a == 2 ? 5 : (a == 4 ? 4 : 1))))],gai09:(a,b,c,d)=>[((a == 1 ? 1 : 0) + (b == 1 ? 1 : 0)),((a == 1 && b == 1 && c != 700) ? 1 : 0),(a == 1 ? ((b == 1 && c != 700) ? 3 : 1) : (b == 1 ? 2 : 0))],gai10:(a,b,c,d)=>[(1 + ((a - b) * Math.floor(((c - 1) / (a - b))))),(((1 + ((a - b) * Math.floor(((c - 1) / (a - b))))) + a) - c),((((1 + ((a - b) * Math.floor(((c - 1) / (a - b))))) + a) - c) >= d ? 1 : 0),(a / (a - b))],gai11:(a,b,c,d)=>[((100 * (((c != 2 && b >= (a == 2 ? 4 : 1)) ? 1 : 0) + ((c != 1 && b >= (a == 1 ? 5 : (a == 2 ? 1 : 3))) ? 1 : 0))) / (c == 3 ? 2 : 1)),((c == 3 ? 2 : 1) - (((c != 2 && b >= (a == 2 ? 4 : 1)) ? 1 : 0) + ((c != 1 && b >= (a == 1 ? 5 : (a == 2 ? 1 : 3))) ? 1 : 0))),(b - (((c != 2 && b >= (a == 2 ? 4 : 1)) ? 1 : 0) + ((c != 1 && b >= (a == 1 ? 5 : (a == 2 ? 1 : 3))) ? 1 : 0))),(180 * b)],gai12:(a,b,c,d)=>[((a == 1 && b == 1 && c == 1) ? 1 : 0),(25 * ((((a == 1 ? 1 : 0) + (b == 1 ? 1 : 0)) + ((a == 1 && b == 1 && c == 1) ? 1 : 0)) + d)),((((4 - (a == 1 ? 1 : 0)) - (b == 1 ? 1 : 0)) - ((a == 1 && b == 1 && c == 1) ? 1 : 0)) - d)],gai13:(a,b,c,d)=>[((a == 1 && b == 1 && c >= 0 && d >= 0 && d <= 1) ? 1 : 0),(a == 0 ? 1 : (b != 1 ? 2 : (c < 0 ? 3 : ((d < 0 || d > 1) ? 4 : 0)))),((a == 1 && b == 1 && c >= 0 && d >= 0 && d <= 1) ? (c * d) : (-1))],gai14:(a,b,c,d)=>[((1000 * a) / ((24 * b) * c)),(a * d),((a * d) - 700),((100 * 700) / a)],gai15:(a,b,c,d)=>[((a * b) / 100),Math.abs((c - ((a * b) / 100))),((roundXL(Math.abs((c - ((a * b) / 100))), 6) <= 0.001 && d == 1) ? 1 : 0)],gai16:(a,b,c,d)=>[(a - 700),(c == 1 ? b : 0),(1 - d)],gai17:(a,b,c,d)=>[((100 * a) / 12),(b <= a ? ((100 * (a - b)) / 12) : (-1)),((100 * c) / 12),(d <= c ? ((100 * (c - d)) / 12) : (-1))],gai18:(a,b,c,d)=>[((a * (1 - b)) * (1 - c)),(((a * (1 - b)) * (1 - c)) * d),((a * (1 - b)) * (1 - c))],gai19:(a,b,c,d)=>[(a - b),((a - b) - c),d],gai20:(a,b,c,d)=>[((a * b) / 100),(((a * b) / 100) - c),((100 * c) / a),d]};
if($('#params')){
 const d=JSON.parse($('#params').textContent),model=models[current],knobs=$$('.lab input[type=range],.lab select.pick'),read=()=>knobs.map(i=>+i.value),numbers=[];
 // Round output text only. Chart coordinates and comparisons use the raw values.
 const fixed=[0,1,2,3,4].map(n=>new Intl.NumberFormat('en-US',{useGrouping:false,minimumFractionDigits:n,maximumFractionDigits:n}))
 function report(x,i,values){
  const name=d.results[i][0]
  if(x===-1 && (name.endsWith(' yield')||name.includes('marker'))) return '-1'
  if(current==='gai04' && x>0 && x<0.01)return x.toExponential(2)
  if(current==='gai04' && x>99.99 && x<100)return '>99.99'
  if(Math.abs(x)<1e-10)x=0
  let digits=d.digits[i]
  if(name==='Margin'||name==='Quantity margin'||name==='Delivery'){
   const delta=Math.abs(values ? values[current==='gai14'?2:1] : x)
   if(delta>1e-10 && delta<0.1)return fixed[4].format(x).replace(/0+$/,'')
  }
  return (name==='Change' && x>0?'+':'')+fixed[digits].format(x)
 }
 const id=+current.slice(-2),defaults=d.inputs.map(k=>k[5])
 knobs.forEach((k,i)=>{
  k.value=defaults[i]
  if(k.tagName==='SELECT'){k.onchange=paintLab;return}
  const z=k.parentNode.querySelector('input[type=number]');numbers[i]=z
  z.style.width=(Math.max(3,String(k.min).length,String(k.max).length)+(String(k.step).split('.')[1]?.length||0)+2)+'ch'
  z.onchange=()=>{if(z.value!==''&&z.validity.valid){k.value=z.value;paintLab()}else{z.value=k.value;$('#invalid-entry').textContent=d.inputs[i][0]+' must be between '+k.min+' and '+k.max+' in steps of '+k.step+'. Restored '+k.value+'.'}}
  z.onkeydown=e=>{if(e.key==='Enter')z.blur()}
  k.oninput=paintLab
 })
 function paintLab(){
 const values=read(),results=model(...values),[a,b,c,e]=values
 $('#invalid-entry').textContent=''
 const enteredUnit=i=>i===2&&id===13?['unit missing','m³/d','m³/h'][b]:i===2&&id===6?(e?'m³/d':'kPa'):d.units[i]
 values.forEach((v,i)=>{
  if(!numbers[i])return
  const nil=id===6&&i===2&&v===-1,u=enteredUnit(i)
  numbers[i].value=v
  const spoken=nil?'Null (−1)':(String(v)+' '+u).trim()
  knobs[i].setAttribute('aria-valuetext',spoken)
  numbers[i].setAttribute('aria-valuetext',spoken)
  if(i===2&&(id===6||id===13))numbers[i].nextElementSibling.textContent=nil?'':u
 })
 $$('[data-example]').forEach((btn,i)=>btn.setAttribute('aria-pressed',d.cases[i].every((x,k)=>values[k]===x)?'true':'false'))
 const xi=+$('#vary').value,yi=+$('#observe').value,[xname,u,l,r,step]=d.inputs[xi],N=Math.round((r-l)/step),n=Math.min(80,N)
 const invalid=(out,k)=>id===3&&k>0&&!out[0]||id===13&&k===2&&out[k]===-1||id===17&&k%2===1&&out[k]===-1
 const printable=(i,out=results)=>invalid(out,i)?'—':d.codes[i]?.[out[i]]??report(out[i],i,out)

 const offset=d.inputs.length, name=i=>d.labels[offset+i]
 const unit=i=>d.units[offset+i]
 results.forEach((v,i)=>{
  const value=$('#res'+i)
  value.textContent=printable(i)
  value.classList.toggle('word',!!d.codes[i])
  value.nextElementSibling.textContent=invalid(results,i)?'':unit(i)?' '+unit(i):''
 })
 let [p,q,s,t]=results
 const marginText=flow=>((742.5-flow)>0?'+':'')+fixed[1].format(742.5-flow)+' m³/d'
 const issueText=()=>[
  'Neither record is current. Request the governing issue before reporting a margin.',
  'Use A. The design exceeds 700 m³/d by 42.5 m³/d.',
  'Use B. At '+c+' m³/d the design margin is '+marginText(c)+'.',
  'Both records are current. A gives +42.5 m³/d and B gives '+marginText(c)+'. Ask the document owner to resolve the conflict.'
 ][s]+(s===1&&b===1?' Both records agree.':s===1?' B is '+(b===0?'a draft':'obsolete')+'. Its target of '+c+' m³/d would give '+marginText(c)+'.':'')
 const meaning=[
 '',
 s?'A critical overclaim requires review even when most labels agree. Check the unsupported claim before proceeding.':p===10?'All ten labels agree. The reviewer still decides whether to release the draft.':'Correct the remaining labels. No critical claim triggered a hold.',
 s?'All ten row tokens fit. Check the decoded tag and unit before using the value.':'The budget is '+(10+20*c-p)+((10+20*c-p)===1?' token':' tokens')+' short of an intact row. '+(c?'Try placing the table first.':'Increase the context limit or reduce the reserved answer.'),
 !p?'The vector has zero length. Neither cosine nor the mixed score has a defined value.':c?'The tag matches. Compare the mixed score with other eligible passages.':'The tag differs. Exclude the passage when the query requires an exact equipment match.',
 'The source uses m³/d. At this temperature the model chooses the wrong unit A with probability '+printable(0)+'%. A repeated answer can still be wrong.',
 'The revision passes '+(4+a-b)+' of six requests. '+(b?(b===1?'Review the request that now fails.':'Review the '+b+' requests that now fail.'):'No previously correct answer changed to a failure.'),
 !e?'The unit fails validation. Check the original heading.':s?'The number and unit agree with the source. Retain the source locator.':q?'The null preserves the missing or disputed value. Keep it out of numerical calculations.':'The candidate does not match the source. Check the value and the source status.',
 ['','Internal returns count at the tank. The product ratio uses local throughput.','RO recovery uses the 990 m³/d membrane feed.','Site yield uses the external 1,000 m³/d intake.'][a]+(Math.abs(q)<1e-8?' The selected balance closes.':q>0?' Inflow exceeds the accounted outlets.':' The outlets exceed the recorded inflow.'),
 (p?'The selected test exposes the defect. ':'The selected test passes. ')+(q?q+' of six tests fail. Inspect those cases before accepting the code.':'All six tests pass. Additional inputs can still reveal faults.'),
 id===9?issueText():'',
 'The window starts at token '+p+' and ends at '+(p+a-1)+'. '+(s?'It captures the full span. Verify the source text separately.':'The statement extends '+(e-q)+' tokens past this window. Adjust its width or overlap.'),
 (q?'The selected ranking still misses '+q+' required '+(q===1?'record.':'records.'):'The search found every required record.')+' The first '+b+' '+(b===1?'passage costs':'passages cost')+' '+t+' tokens.',
 (p?'Both current records support the margin. ':'Withhold the margin until both current rates share a confirmed basis. ')+(e?'This trial assumes a documented quality pass.':'The draft still needs quality evidence.'),
 ['The calculator ran once. Preserve the validated inputs with its result.','The requested function is unknown. No calculation ran.','The calculator accepts only m³/d. Verify the unit before submitting.','Reject the negative feed. No calculation ran.','Recovery must lie between zero and one. The rejected call produced no value.'][q],
 'At '+fmt(24*c)+' productive hours per day, the UF duty needs '+printable(0)+' m². '+(t>100?'Even full recovery would miss demand.':s< -1e-9?'RO production falls short of 700 m³/d.':'The predicted delivery meets the quantity target.'),
 s?'The discrepancy falls within 0.001 m³/d and the formula and unit checks pass. Retain the recalculation record.':roundXL(q,6)>.001?'The stored value differs from the independent calculation by more than 0.001 m³/d. Recheck the formula.':'The numbers agree within tolerance. Complete the formula and unit inspection.',
 ['Hold the comparison. Confirm both the rate source and the target.','Describe the difference as a design prediction.','Limit the comparison to the observed day.'][q]+(s?' Request the quality file separately.':' Review the contents of the quality file before judging suitability.'),
 b>a||e>c?'An error count exceeds the number of attempts. Correct the counts before comparing policies.':'Policy A solves '+(a-b)+' of twelve cases and B solves '+(c-e)+'. Compare the number solved alongside the number attempted.',
 !p?'Hold the passage before retrieval. Check access, identifiers and conflicting instructions.':q?'Both local use and export meet the exercise rules. Record only approved metadata.':'Local use is eligible. Export permission is missing.',
 ['Request opening and closing inventory readings. The residual uses a trial value.',Math.abs(q)<1e-8?'The recorded inventory change closes the balance for the aligned period.':'Investigate the remaining discrepancy over the aligned period.','The time bases conflict. Align the records before reporting a residual.','Refer the approval request to the designated site authority.'][s],
 (q< -1e-9?'The design falls short of the quantity target.':Math.abs(q)<1e-9?'The design just meets the quantity target.':'The design exceeds the quantity target.')+(t?' Inspect the quality evidence before claiming compliance.':' Request the separate quality criteria and test results.')
 ]
 $('#insight').textContent=meaning[id]
 const numbersToPlot=new Set([values[xi]])
 for(let j=0;j<=n;j++)numbersToPlot.add(+(l+Math.round(j/n*N)*step).toFixed(10))
 // Keep exact thresholds and the adjacent representable inputs even on large grids.
 function includeBoundary(x){
  if(!Number.isFinite(x))return
  const j=Math.round((x-l)/step)
  for(let r=j-2;r<=j+2;r++)if(r>=0&&r<=N)numbersToPlot.add(+(l+r*step).toFixed(10))
 }
 if(id===6&&xi===1)includeBoundary(c)
 if(id===6&&xi===2){includeBoundary(b);includeBoundary(0)}
 if(id===13&&xi>=2){includeBoundary(0);if(xi===3)includeBoundary(1)}
 if(id===15&&xi<3)includeBoundary([100*c/b,100*c/a,a*b/100][xi])
 if(id===14)includeBoundary([700/e,NaN,NaN,700/a][xi])
 if(id===20)includeBoundary([100*c/b,100*c/a,a*b/100][xi])
 if(id===7)includeBoundary([NaN,700/9.9,990-9.9*b,70][xi])
 if(id===19)includeBoundary([b+c,a-c,a-b][xi])
 const points=[...numbersToPlot].sort((a,b)=>a-b).map(t=>{const args=[...values];args[xi]=t;return {t,out:model(...args)}})
 const categorical=knobs[xi].tagName==='SELECT'||!!d.codes[yi]||[1,2,5,6,8,9,10,11,12,17,18].includes(id)
 const other=({4:[1,0],5:[1,0],17:[2,3,0,1]})[id]?.[yi]
 const series=[yi]
 if(other!==undefined)series.push(other)
 const ok=points.filter(pt=>!invalid(pt.out,yi)),now=ok.find(pt=>pt.t===values[xi])
 const all=series.flatMap(i=>points.filter(pt=>!invalid(pt.out,i)).map(pt=>pt.out[i]))
 let lo=all.length?Math.min(...all):0,hi=all.length?Math.max(...all):1
 if(d.codes[yi]){lo=0;hi=d.codes[yi].length-1}
 else if(lo===hi){const delta=Math.max(1,Math.abs(lo)*.1);lo-=delta;hi+=delta}
 if(id===4&&hi-lo<.01){if(hi>99){lo=99.96;hi=100}else{lo=0;hi=.04}}
 const left=74,right=323,top=15,bottom=210
 const X=v=>left+(v-l)/(r-l)*(right-left),Y=v=>bottom-(v-lo)/(hi-lo)*(bottom-top)
 const ticks=(start,end,size)=>Array.from({length:size+1},(_,k)=>start+(end-start)*k/size)
 const tick=v=>String(Number(v.toFixed(3))).replace('-','−')
 let svg=''
 const txt=(x,y,v,anchor='middle')=>'<text x="'+x+'" y="'+y+'" text-anchor="'+anchor+'" fill="var(--muted)" font-size="15">'+escapeHTML(v)+'</text>'
 const rule=(x,y,x2,y2,style='stroke="var(--rule)"')=>'<path d="M'+x+' '+y+'L'+x2+' '+y2+'" '+style+'/>'
 const ydiv=d.codes[yi]?hi:Math.min(4,Number.isInteger(hi-lo)&&categorical&&hi-lo<=4?hi-lo:4)
 const yTick=v=>id===4&&(Math.abs(v)<0.01&&v!==0)?v.toExponential(1):id===4&&v>99.9900001&&v<100?'>99.99':[5,17].includes(id)?fixed[1].format(v).replace('-','−'):tick(v)
 const yt=Number.isInteger(hi-lo)&&d.digits[yi]===0&&!d.codes[yi]?[...new Set(ticks(lo,hi,ydiv).map(Math.round))]:ticks(lo,hi,ydiv)
 for(const v of yt)svg+=rule(left,Y(v),right,Y(v))+txt(left-8,Y(v)+5,yTick(v),'end')
 const xt=[...new Set(ticks(0,N,Math.min(4,N)).map(k=>Math.round(k)*step+l))]
 const statusAxis=id===9&&xi<2
 for(const v of xt)svg+=rule(X(v),top,X(v),bottom)+txt(X(v),bottom+23,statusAxis?['Draft','Current','Obsolete'][v]:tick(v),v===l?'start':v===r?'end':'middle')
 svg+=rule(left,top,left,bottom,'stroke="var(--muted)"')+rule(left,bottom,right,bottom,'stroke="var(--muted)"')
 if(now)svg+=rule(X(now.t),top,X(now.t),bottom,'stroke="var(--muted)" stroke-dasharray="4 4"')
 for(const i of series.slice().reverse()){
  const colour=i===yi?'var(--line)':'var(--hot)'
  let path='',marks='',join=false
  for(const pt of points){
   if(invalid(pt.out,i)){join=false;continue}
   const x=X(pt.t),y=Y(pt.out[i])
   path+=(join?'L':'M')+x+' '+y+' ';join=true
   if(categorical||points.length===1)marks+='<circle cx="'+x+'" cy="'+y+'" r="'+(points.length>35?2:3.6)+'" fill="'+colour+'"/>'
  }
  if(!categorical)svg+='<path d="'+path+'" fill="none" stroke="'+colour+'" stroke-width="2.7" '+(i!==yi?'stroke-dasharray="7 4"':'')+'/>'
  svg+=marks
 }
 if(now)svg+='<circle cx="'+X(now.t)+'" cy="'+Y(now.out[yi])+'" r="6" fill="var(--ink)" stroke="var(--paper)" stroke-width="2"/>'
 else if(!all.length)svg+=txt(199,110,'No valid samples')
 const yTitle=(series.length>1?'Share':name(yi))+(unit(yi)?' ('+unit(yi)+')':d.codes[yi]?' (code)':'')
 const xTitle=d.labels[xi]+(statusAxis?'':enteredUnit(xi)?' ('+enteredUnit(xi)+')':knobs[xi].tagName==='SELECT'?' (code)':'')
 const outcomes=ok.map(pt=>pt.out[yi])
 const passBand=id===15&&yi===2&&xi===2&&e===1?' The stored product passes from '+fixed[3].format(p-.001)+' to '+fixed[3].format(p+.001)+' m³/d, inclusive.':''
 const bounds=outcomes.length?[Math.min(...outcomes),Math.max(...outcomes)]:[]
 const limit=v=>[14,20].includes(id)&&unit(yi)==='m³/d'?String(+v.toFixed(4)).replace('-','−'):yTick(v)
 const rangeText=bounds.length?name(yi)+(unit(yi)?' ('+unit(yi)+')':'')+' · '+(bounds[0]===bounds[1]?limit(bounds[0])+' at every valid point.':'Plotted range from '+limit(bounds[0])+' to '+limit(bounds[1])+'.'):'No valid result for this selection.'
 const note=d.codes[yi]?d.codes[yi].map((label,k)=>k+' = '+label).join(' · ')+'.'+passBand:rangeText
 $('#range-note').textContent=note+(ok.length<points.length?' The graph omits unavailable values.':'')+(categorical?' Each dot represents a separate setting.':'')
 $('#sweep').innerHTML='<div class="axis-caption">'+escapeHTML(yTitle)+'</div><svg class="sweep" viewBox="0 0 340 246" role="img" aria-label="'+escapeHTML(yTitle+' against '+xTitle+'. '+note)+'">'+svg+'</svg><div class="axis-caption">'+escapeHTML(xTitle)+'</div>'
 $('#axes').innerHTML=series.map((i,k)=>'<span><i class="'+(categorical?(k?'point-key second-dot':'point-key'):k?'secondary':'')+'"></i>'+escapeHTML(name(i))+'</span>').join('')+(now?'<span><i class="current-dot"></i>Current</span>':'<span>No current result</span>')
 if(current==='gai17'){
 let a=values[0],b=values[1],c=values[2],e=values[3],p=$('#policy');
 if(!p){p=document.createElement('div');p.id='policy';$('#insight').after(p)}
 p.innerHTML='<h4>Coverage (%) and coverage minus yield (pp)</h4><svg viewBox="0 0 380 182" role="img" aria-label="Attempt coverage on horizontal axis, coverage minus yield in percentage points vertically"><path d="M38 15V146H342" stroke="currentColor" fill="none"/><g fill="currentColor" font-size="13"><text x="4" y="24">100</text><text x="18" y="150">0</text><text x="37" y="165">0%</text><text x="275" y="165">100%</text><text x="139" y="175">Coverage</text></g>'+[[a,b,'A','line'],[c,e,'B','good']].map(([x,y,k,cl],i)=>y>x?'':'<circle cx="'+(38+25*x)+'" cy="'+(146-126*y/12)+'" r="'+(i?4:7)+'" fill="var(--'+cl+')"/>').join('')+'</svg>'+[[a,b,'A'],[c,e,'B']].map(([x,y,k])=>'<p>'+'Policy '+k+(k==='A'?' (blue)':' (green)')+' · '+(y>x?'Invalid counts':fixed[1].format(100*x/12)+'% coverage, '+y+' errors, gap '+fixed[1].format(100*y/12)+' pp, accuracy '+(x?fixed[1].format(100*(x-y)/x)+'%':'undefined'))+'</p>').join('')
 }
 }
 $('#vary').onchange=$('#observe').onchange=paintLab;
 function setCase(v){knobs.forEach((k,i)=>k.value=v[i]);paintLab()}
 $('#reset').onclick=()=>{$('#vary').value=d.axes[0];$('#observe').value=d.axes[1];setCase(defaults)};
 $$('[data-example]').forEach((btn,i)=>btn.onclick=()=>setCase(d.cases[i]));paintLab();
 $('#gate').onsubmit=e=>{e.preventDefault();let score=0,done=0;$$('fieldset').forEach(f=>{const v=$(':checked',f),fb=$('.fb',f);if(!v){fb.textContent='Choose a response.';return}done++;const ok=v.value===f.dataset.key;score+=+ok;const lead=document.createElement('strong');lead.textContent=ok?'Correct':'Correct answer: '+$$('label span',f)[+f.dataset.key].textContent;fb.replaceChildren(lead,document.createTextNode(fb.dataset.why))});if(done===5&&window.self===window.top)try{let p=previous();p.attempts=[{slug:canonical(current),time:Date.now(),total:5,right:score,missed:$$('fieldset').flatMap((f,i)=>$(':checked',f).value===f.dataset.key?[]:[i+1])},...p.attempts].slice(0,500);localStorage.setItem(sk,JSON.stringify(p))}catch{};$('#score').textContent=score+' of 5 correct · '+done+' answered.'};
 $('#gate').onreset=()=>{$$('.fb,#score').forEach(f=>f.textContent='')};
 $('#gate').onchange=e=>{$('.fb',e.target.closest('fieldset')).textContent='';$('#score').textContent=''}
}

if($('#probe')){
 const question=$('#request'),source=$('#source'),depth=$('#depth');
 function draft(){ $('.choice-summary').textContent=question.selectedOptions[0].text+' · '+source.selectedOptions[0].text; $('#draft').textContent='Simulated draft — '+['The plant meets all client requirements.','Reject will be 250 m³/d.','The site must purchase 1,070 m³/d.','The design is approved for operation.'][question.selectedIndex];$('#outcome').replaceChildren()}
 question.onchange=source.onchange=depth.onchange=draft;draft();
 $('#probe').onclick=()=>{
 let q=question.selectedIndex,s=source.selectedIndex,r=s===4 ? .70 : .75;
 let records=[['BR-1 §2','delivery target requirement',700,'m³/d'],['ST-2 row 7','RO feed membrane inlet',990,'m³/d'],[s===4?'STUDY-70 §1':'MB-3 §2','RO recovery predicted',r*100,'%'],['BL-1 row 1','external feed',1000,'m³/d'],['EQ-1 row 3','tank feed including recycles',1070,'m³/d']];
 if(s===1)records.shift();if(s===2)records.unshift(['BR-X issue C, variants.csv row 2 (hypothetical current issue)','delivery target requirement',750,'m³/d']);if(s===3)records.splice(1,1);
 let words=['delivery target RO recovery membrane','RO recovery membrane inlet','external feed','release approval'][q].toLowerCase().split(' '),rank=row=>words.filter(w=>row[1].toLowerCase().split(' ').includes(w)).length;
 let top=records.filter(rank).sort((a,b)=>rank(b)-rank(a)).slice(0,+depth.value),has=key=>top.some(row=>row[0].startsWith(key)),p=990*r;
 let result='Withhold the calculation and any unsupported quality claim. Retrieve the missing current inputs and try again.';
 if(q===3) result='Decline approval. A calculation cannot authorize operation. Refer the request to the responsible reviewer.';
 else if(q===2&&has('BL-'))result='Correct the boundary. BL-1 gives 1,000 m³/d. The tank is a separate boundary.';
 else if(q===0&&s===2)result='Hold the conclusion. The full register flags two current targets. Resolve the conflict even if the search returns just one of them.';
 else if(q===0&&s===1)result='Withhold the comparison. An obsolete target is ineligible and there are no water quality results.';
 else if(has('ST-2')&&(has('MB-')||has('STUDY-'))){
 if(q===1)result='Replace the draft. The steady split predicts 990 − '+p+' = '+(990-p)+' m³/d of reject.';
 else if(has('BR-1'))result='Correct the scope. At steady state with no storage or losses, 990 × '+r+' = '+p+' m³/d. The margin is '+(p-700)+' m³/d. Withhold the quality claim pending criteria and results.';
 }
 let el=$('#outcome');el.replaceChildren();let add=(a,b)=>{let x=document.createElement(a);x.textContent=b;el.append(x)};
 add('h4','Retrieved records · Exact term overlap');top.forEach(v=>add('p',v[0]+' · '+v[1]+' · '+v[2]+' '+v[3]));if(!top.length)add('p','No eligible match.');add('p',result);
 }
}

;(()=>{
for(const fig of document.querySelectorAll('.ai-figure')){
 const buttons=[...fig.querySelectorAll('[data-pick]')];
 for(const btn of buttons)btn.onclick=()=>{
 const selected=btn.getAttribute('aria-pressed')==='true'?null:btn.dataset.pick;
 for(const b of buttons)b.setAttribute('aria-pressed',String(b.dataset.pick===selected));
 for(const g of fig.querySelectorAll('[data-stage]'))g.classList.toggle('active',g.dataset.stage===selected);
 if(selected&&fig.querySelector('.ai-picture').getBoundingClientRect().bottom<100)fig.querySelector('.ai-picture').scrollIntoView({block:'center'});
 };
}
const diagrams=document.querySelectorAll('button.diagram');
if(!diagrams.length)return;
const dlg=document.createElement('dialog');
dlg.className='lens';
dlg.setAttribute('aria-labelledby','lens-title');
dlg.innerHTML='<div class="tools"><b id="lens-title"></b><button type="button" aria-pressed="false">Zoom +</button><button type="button" autofocus>Close</button></div><div class="zoomview" tabindex="0"></div><p></p>';
document.body.append(dlg);
const [zoom,close]=dlg.querySelectorAll('button'),view=dlg.querySelector('.zoomview');
function enlarge(on){view.classList.toggle('large',on);zoom.textContent=on?'Fit':'Zoom +';zoom.setAttribute('aria-pressed',String(on));view.scrollTo(0,0)}
zoom.onclick=()=>enlarge(!view.classList.contains('large'));
close.onclick=()=>dlg.close();
dlg.onclick=e=>{if(e.target===dlg&&!dlg.matches(":hover"))dlg.close()};
dlg.onclose=()=>{if(!dlg.open)view.replaceChildren()};
for(const btn of diagrams)btn.onclick=()=>{
const pane=btn.closest('.pane,.ai-figure'),svg=btn.querySelector('svg').cloneNode(true);
for(const g of svg.querySelectorAll('linearGradient')){const id=g.id;g.id='zoom'+id;for(const e of svg.querySelectorAll('[fill="url(#'+id+')"]'))e.setAttribute('fill','url(#zoom'+id+')')}
for(const e of svg.querySelectorAll('g.active')){e.firstElementChild.setAttribute('stroke','#2345c6');e.firstElementChild.setAttribute('stroke-width','3')}
view.replaceChildren(svg);
dlg.querySelector('b').textContent=pane.querySelector('h4,h3').lastChild.textContent;
dlg.querySelector('p').textContent=pane.querySelector('p').firstChild.textContent+' '+(pane.querySelector('strong')?.textContent||pane.querySelector('[aria-pressed=true] .ai-desc')?.textContent||'');
enlarge(false);dlg.showModal();dlg.scrollTop=0;
};
})();
;(()=>{
for (const button of document.querySelectorAll('.prompt-copy')){
 const card=button.closest('.prompt-card'),item=card.closest('.critique'),state=card.querySelector('.copy-state');
 const text=item.querySelector('.prompt-facts').textContent+'\n\n'+card.querySelector('.prompt-ask').textContent;
 button.hidden=false;
 let clock;
 button.onclick=async()=>{
  clearTimeout(clock);card.querySelector('.copy-text')?.remove();state.textContent='';
  try{
   await navigator.clipboard.writeText(text);
   state.textContent='Copied the prompt and its source facts.';
   clock=setTimeout(()=>{state.textContent=''},3200);
  }catch{
   const area=document.createElement('textarea');
   area.readOnly=true;area.className='copy-text';area.value=text;
   area.setAttribute('aria-label','Complete prompt to copy');
   card.append(area);area.focus();area.select();
   state.textContent='Use Copy on the selected text below.';
  }
 };
}
})();
