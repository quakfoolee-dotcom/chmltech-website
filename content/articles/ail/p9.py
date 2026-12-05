"""AI Leadership series, Part 9 (optional extra): choosing AI vendors and partners (supplier types, due-diligence questions,
privacy accountability, contract terms, lock-in and exit, managing partners, interactive vendor scorecard)."""
from ailcommon import (Fig, callout, stats, plink, cite, C, CASE)

SLUG = "choosing-ai-vendors-and-partners-for-smes"
TITLE = "Choosing AI Vendors and Partners: Contracts, Data Ownership, Lock-In and Exit Terms"
DESC = ("How an SME picks AI vendors and partners: the questions to ask, the contract terms that protect your data, how to "
        "avoid lock-in, and a free vendor scorecard.")
TAGS = ["AI vendors", "AI vendor selection", "AI contracts", "data ownership", "vendor lock-in", "AI procurement SME", "PIPEDA outsourcing"]
READ = 13
DATE = "2026-12-04"
CHECKED = "4 December 2026"
NEEDS_ECON_JS = False

f = Fig()

T_TYPES = f.table(
    ["Type of supplier", "Example", "When it fits", "Main lock-in risk"],
    [["AI inside software you already use", "AI features in your ERP, CRM, accounting or email", "The workflow already lives in that system", "Low extra risk, but you depend on the vendor's roadmap and pricing"],
     ["General AI assistant (business plan)", "A company account for a chat assistant", "Drafting, summarizing and research by many staff", "Prompts, saved assistants and habits built around one product"],
     ["Specialist AI product", "A tool built for one job, such as reading purchase orders", "One high-value workflow your main software does poorly", "Your configured rules and history sit in the vendor's system"],
     ["Implementation partner", "An IT provider, integrator or consultant", "Connecting tools, cleaning data, redesigning a process", "Knowledge that only the partner holds"],
     ["Custom build", "A developer builds on a model provider's API", "Rare, core work no product does well", "Code nobody else understands; you carry the upkeep"]],
    "Five kinds of AI supplier. Most SMEs need the first three and a partner; few need a custom build.", num_cols=[], cls="prose")

T_QS = f.table(
    ["Ask the vendor", "Why it matters", "A good answer looks like"],
    [["Is our data used to train or improve your models?", "Your quotes, prices and customer files could shape a model others use.", "No by default, in writing, for the plan you are buying"],
     ["Where is our data stored and processed, and by which subcontractors?", "You stay responsible for it, and Quebec data needs an assessment before it leaves the province.", "A named region (a Canadian option if you need one) and a published subprocessor list"],
     ["How long do you keep our data, and can we delete it?", "Old prompts and files are a breach waiting to happen.", "Retention you can set, and deletion on request or at exit"],
     ["Who owns what we put in and what the tool produces?", "You need to use, change and reuse outputs freely.", "You own inputs and outputs, as far as the law allows"],
     ["What security can you show?", "A small vendor can be the weak link.", "An independent audit report (such as SOC 2 Type 2) or ISO 27001 certificate, single sign-on, multi-factor sign-in"],
     ["Can we see it work on our own documents?", "Demos use the vendor's best examples.", "A paid or free trial on a sample of your real work, with an error count"],
     ["What happens when it is wrong?", "You carry the risk with your customers (Part 10).", "Clear error reporting, a fix process and human review options"],
     ["How is it priced, and how can the price change?", "Usage charges and renewal increases add up.", "Published prices, usage alerts and a cap on renewal increases"],
     ["How do we leave?", "Switching later should be a choice, not a rescue.", "Full export in a standard format and confirmed deletion"],
     ["Will you tell us before you change the underlying model?", "A model swap can change accuracy overnight.", "Advance notice of material changes and a way to test first"]],
    "Ten questions to ask every AI vendor before you sign.", num_cols=[], cls="prose")

T_TERMS = f.table(
    ["Contract term", "What to ask for", "Red flag"],
    [["Use of your data", "Used only to provide the service to you; no training, no sale, no sharing", "Broad licence to use \"customer content\" to improve services"],
     ["Confidentiality and security", "Named safeguards, prompt breach notice to you, cooperation if you must report a breach", "Security described only as \"industry standard\", with no breach notice duty"],
     ["Location and subprocessors", "Stated regions; notice before new subprocessors", "Data may be processed anywhere, with no list"],
     ["Ownership of outputs", "You own outputs; vendor keeps no rights beyond running the service", "Vendor claims rights in outputs or your configurations"],
     ["Liability", "Vendor responsible for its own breaches and failures", "Liability capped at one month's fees for everything, including data breaches"],
     ["Price and term", "Monthly or one-year term to start; cap on renewal increases", "Multi-year commitment with automatic renewal and open-ended increases"],
     ["Exit", "Export of all data and configurations in a standard format; deletion confirmed in writing; help to move", "Export only as PDF, or only for an extra fee, or no deletion commitment"],
     ["Changes to the service", "Notice of material changes, including the AI model behind it", "Vendor may change features or models at any time without notice"]],
    "Contract terms that protect a small business. Have a lawyer review anything you sign; this is a checklist, not legal advice.", num_cols=[], cls="prose")

T_LOCK = f.table(
    ["Kind of lock-in", "What it looks like", "How to limit it"],
    [["Data", "Your history, documents and results live only in the vendor's system", "Keep the master copy in your own systems (ERP, file store); test the export early"],
     ["Process", "Prompts, rules and settings that took months to tune", "Write them down in your own documents, version them, keep a copy outside the tool"],
     ["Contract", "Long terms, automatic renewal, penalties for leaving", "Start monthly or yearly; diarize the renewal notice date"],
     ["Skills", "Only the vendor or one partner knows how it works", "Require handover documents and train an internal owner"],
     ["Technical", "Closed connectors that work only with the vendor's own products", "Prefer tools with open APIs and standard connectors"]],
    "Five kinds of lock-in, and how to limit each.", num_cols=[], cls="prose")

T_COST = f.table(
    ["Option", "Set-up", "Monthly cost", "3-year cost", "Trial accuracy"],
    [["A. ERP add-on (current)", "None", "$660", "~$24,000", "88%"],
     ["B. PO capture service", "$3,000", "$720", "~$29,000", "97%"],
     ["C. Custom build (local developer)", "$30,000", "$500", "~$48,000", "Not testable"]],
    f"{CASE}'s three options for order entry from emailed purchase orders. Monthly cost is the licence, or hosting and support for "
    "the custom build. Trial accuracy is the share of order lines read correctly in a two-week trial on 200 real purchase orders. "
    "Figures are illustrative.", num_cols=[1, 2, 3, 4], cls="prose")

CRIT = [("Fit to the workflow", "Does it do the job the way your process runs?", 3, False),
        ("Accuracy on your own documents", "Measured in a trial on your real work", 3, False),
        ("Data terms", "No training on your data, storage region, retention, deletion", 3, True),
        ("Security and admin controls", "Audit report or certificate, single sign-on, access removal", 2, False),
        ("Three-year total cost", "Set-up, running, usage and staff time (5 = cheapest)", 2, False),
        ("Exit and export", "Standard-format export, deletion, help to move", 2, True),
        ("Support and partner capability", "Who helps when it breaks, and how fast", 1, False),
        ("Vendor stability", "Track record, customers like you, funding", 1, False)]

SCORE = """
<section class="calc ail-vs" id="ail9-vs" aria-label="AI vendor scorecard">
<p class="calc-t">Scorecard: compare up to three AI vendors</p>
<p class="calc-i">Name the options in the boxes, set how much each criterion matters to you (weight 0 to 3), then score each option from 1 (poor) to 5 (excellent). Criteria marked <b>must-have</b> knock an option out if it scores 2 or less, however well it does elsewhere. Nothing is saved or sent.</p>
<div class="presets"><span>Load example:</span><button type="button" data-vs="c" class="on">Coastline order entry</button><button type="button" data-vs="b">Start blank</button></div>
<div class="vs-names">""" + "".join(f'<label>Option {o + 1}<input type="text" id="vs_n{o}" maxlength="30"></label>' for o in range(3)) + """</div>
<div class="ail-mx-tbl ail-vs-tbl"><table><thead><tr><th scope="col">Criterion</th><th scope="col">Weight</th><th scope="col" id="vs_h0">Option 1</th><th scope="col" id="vs_h1">Option 2</th><th scope="col" id="vs_h2">Option 3</th></tr></thead><tbody>""" + "".join(
    f'<tr><td class="vs-c"><b>{n}</b>{" <span class=\"vs-must\">must-have</span>" if must else ""}<span class="ail-sub">{q}</span></td>'
    f'<td><select data-w="{i}" aria-label="Weight for {n}">' + "".join(f'<option value="{v}">{v}</option>' for v in range(4)) + '</select></td>'
    + "".join(f'<td><select data-s="{i}" data-o="{o}" aria-label="Option {o + 1} score for {n}">' + "".join(f'<option value="{v}">{v}</option>' for v in range(1, 6)) + '</select></td>' for o in range(3))
    + '</tr>' for i, (n, q, w, must) in enumerate(CRIT)) + """</tbody></table></div>
<div class="ail-vs-out" aria-live="polite"><div id="vs_bars" class="ail-bars"></div><div id="vs_res" class="ail-uh-res"></div></div>
</section>"""

BODY = f"""
<p class="lead">Most small businesses will buy their AI, not build it. That makes the choice of vendor one of the biggest AI decisions an owner makes. It decides where your data goes, what you will pay in year three, who carries the risk when the tool is wrong and how hard it will be to leave. A good vendor choice takes a few hours of questions, a short trial on your own work and a careful read of the contract.</p>
<p>This is Part 9 of the AI Leadership series, the first of three optional extra parts after the core eight. It builds on the cost and payback test in {plink(3, 'Part 3')}, the rules in {plink(4, 'Part 4')} and the upskill, hire or partner choice in {plink(6, 'Part 6')}.</p>

{stats([("2×", "Deployment rate", "bought or partnered vs built, MIT NANDA study"),
        ("~130", "Real agentic vendors", "of thousands marketing agents, Gartner"),
        ("4.1.3", "PIPEDA principle", "you stay accountable for data you send out"),
        ("s. 17", "Quebec law", "assessment before personal data leaves Quebec"),
        ("10", "Questions", "to ask every vendor"),
        ("90 days", "Exit test", "could you switch in a quarter?")])}

<h2>Buy, partner or build: who you are choosing</h2>
<p>In the MIT NANDA study, AI tools bought from specialist vendors or delivered with a partner reached deployment about twice as often as tools companies built themselves{cite('bdw_nanda')}. For an SME that settles the first question: start by looking for a product or partner. The second question is which kind of supplier you need.</p>
{T_TYPES}
{callout('Beware of AI labels', '<p>Gartner estimates that only about 130 of the thousands of vendors marketing "agentic" AI offer real agent capabilities; the rest are relabelled chatbots and automation tools' + cite("gartner_ag") + '. Canada&rsquo;s Competition Bureau has said there is no &ldquo;AI exception&rdquo; to the law: claims such as &ldquo;AI-powered&rdquo; must not suggest more than the product does, and performance claims need proper testing before they are made' + cite("blg_cb") + '. Ask to see the tool work on your documents, not the demo set.</p>', 'warn')}

<h2>Ten questions to ask before you sign</h2>
<p>Put the same questions to every shortlisted vendor, in writing. The answers make comparison easy and often decide the choice on their own.</p>
{T_QS}
<p>Many vendors now give good answers to the first question for their business plans. OpenAI, for example, says it does not use data from its business products or API to train its models by default{cite('openai_biz')}. Free and personal plans often work differently, which is one reason {plink(4, 'Part 4')} limits staff to business accounts. Check the terms for the exact plan you buy, and check again at renewal.</p>

<h2>Your privacy duties do not transfer with the data</h2>
<p>Sending personal information to an AI vendor does not hand your privacy duties to the vendor. Under PIPEDA's accountability principle, an organization stays responsible for personal information it transfers to a third party for processing and must use contracts or other means to give it a comparable level of protection. The Privacy Commissioner's guidance on cross-border processing applies that rule to service providers outside Canada{cite('opc_xborder')}. In practice that means a written agreement, a clear purpose and the right to get the data back or have it deleted.</p>
<p>Quebec goes further. Before personal information collected in Quebec is communicated outside the province, including to a service provider in another Canadian province, the business must carry out a privacy impact assessment and have a written agreement that takes its results into account{cite('qc_17')}. If you sell to Quebec customers or employ people there, ask where the vendor processes data before you sign.</p>
<p>The federal rules may change. Bill C-36, introduced on 15 June 2026, would enact the Protecting Privacy and Consumer Data Act in place of the privacy part of PIPEDA{cite('mt_c36')}. Contracts signed now should allow for new legal requirements without a full renegotiation.</p>

<h2>Contract terms that protect you</h2>
<p>Standard vendor terms are written for the vendor. You may not be able to change them as a small customer, but you can compare them across vendors, ask for the most important changes and walk away from the worst. These are the terms that matter most for AI.</p>
{T_TERMS}
<p>Liability needs a second look. Vendors usually cap what they will pay at a small multiple of fees and disclaim the accuracy of AI output. That is normal, but it means you carry the risk of a wrong answer reaching a customer, which is the subject of {plink(10, 'Part 10')}. Security matters as much as terms: two of the Canadian Centre for Cyber Security's top 10 AI security actions are securing AI supply chain processes and enforcing data privacy, vendor and contractual controls, with vendor contracts that address data use, privacy, audit and liability{cite('cyber_ai10')}.</p>

<h2>Lock-in: plan the exit before you enter</h2>
<p>Some dependence on a vendor is the price of a good tool. The aim is to make leaving possible, so that renewal is a decision rather than a hostage negotiation. There are five kinds of lock-in to watch.</p>
{T_LOCK}
<p>A simple test before you sign: <b>could we move to another tool within 90 days if we had to?</b> If the answer depends on the vendor's goodwill, fix the contract, the export or your own documentation first. Open standards help; our journal paper on <a href="agent-interoperability-standards-mcp-a2a-erp-crm-plant-systems.html">agent interoperability standards</a> explains how connectors such as MCP reduce the cost of switching.</p>

<h2>Managing an implementation partner</h2>
<p>Partners, whether your IT provider, an integrator or a consultant, are often the fastest route to results, as {plink(6, 'Part 6')} argued. Manage them like any other project supplier:</p>
<ul>
<li><b>A written scope</b> with the business outcome, not just the tasks: "orders from emailed POs entered in under 3 minutes, errors below 1 per 100 lines".</li>
<li><b>Acceptance criteria and milestone payments</b>, so the last payment follows a working result on your data.</li>
<li><b>Ownership</b> of anything built for you: code, prompts, configurations and documents.</li>
<li><b>Handover</b>: documentation and training for the internal owner of the use case, before the project closes.</li>
<li><b>Clear access</b>: named accounts for the partner, removed when the work ends.</li>
</ul>
<p>Our <a href="../ai-tools.html">AI Tools Landscape</a> lists hundreds of tools by job and cost, which helps when you build a shortlist; the questions above help you choose from it.</p>

<h2>{CASE} chooses an order-entry tool</h2>
<p>At the 90-day review in {plink(8, 'Part 8')}, the order-entry pilot got a "fix": add the three biggest customers' purchase-order layouts and review again. The add-on could not read two of those layouts reliably, and its annual renewal was due. Before renewing, the operations manager compared three options and ran a two-week trial of the two that could be tested, on 200 real purchase orders.</p>
{T_COST}
<p>The specialist service cost about $5,000 more over three years, but at 97% of lines read correctly against 88% it removed most of the manual corrections that were holding back the payback. Its standard terms allowed some use of customer data to improve its service; {CASE} asked for, and got, a written no-training commitment, a Canadian storage region and an export clause, on a one-year term. The scorecard below shows the comparison.</p>
{SCORE}
<p>Change the weights to see how sensitive the result is. Drop fit and accuracy to weight 1 and raise cost to 3, and the result becomes too close to call, with the current add-on slightly ahead. Choosing on cost is fair, as long as it is a deliberate choice. A must-have failure, such as a vendor that will not stop training on your data, removes an option whatever its total.</p>

<h2>Common questions</h2>
<h3>Do we need a lawyer to buy a $30-a-month AI tool?</h3>
<p>Not for every subscription. Use the ten questions and the business-account rule from Part 4 for low-risk tools. Get legal advice when the tool will handle personal or confidential information at volume, when the contract runs more than a year, or when the spend is material to you.</p>
<h3>Is a Canadian vendor or Canadian data storage required?</h3>
<p>Not in general. PIPEDA allows processing outside Canada if you stay accountable and protect the data by contract. Some contracts, sectors and customers do require Canadian storage, and Quebec data needs an assessment first. Many large vendors now offer a Canadian storage region.</p>
<h3>What if the vendor will not change its terms?</h3>
<p>Compare. If one vendor will not commit to keeping your data out of training and another will, that is often the deciding difference. If none will, limit what data the tool may see.</p>
<h3>How often should we review vendors?</h3>
<p>At every renewal, and at the quarterly portfolio review in Part 8. Check usage, cost, terms changes and whether a better option now exists.</p>

<h2>Key takeaways</h2>
<ul>
<li>Most SMEs should buy or partner for AI; build only where nothing else fits and the work is core.</li>
<li>Ask every vendor the same ten questions, in writing, and trial the tool on your own documents.</li>
<li>You stay accountable for personal information you send to a vendor; Quebec data needs an assessment before it leaves the province.</li>
<li>Protect yourself in the contract: data use, security, ownership, price caps, exit and notice of model changes.</li>
<li>Plan the exit before you sign: could you switch within 90 days?</li>
</ul>
<p><b>Next:</b> {plink(10, 'Part 10')} covers what happens when your AI talks to customers: disclosure, errors and liability.</p>
"""

SCRIPT = """
var box=document.getElementById('ail9-vs'); if(!box) return;
var CR=""" + str([[n, w, 1 if m else 0] for n, q, w, m in CRIT]).replace("'", '"') + """;
var P={c:{n:['A. ERP add-on','B. PO capture service','C. Custom build'],s:[[4,5,4],[3,5,3],[4,3,5],[4,4,3],[4,3,2],[3,4,5],[3,4,2],[4,3,2]]},
 b:{n:['Option 1','Option 2','Option 3'],s:[[3,3,3],[3,3,3],[3,3,3],[3,3,3],[3,3,3],[3,3,3],[3,3,3],[3,3,3]]}};
function esc(t){return String(t).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function load(k){var p=P[k];for(var o=0;o<3;o++)document.getElementById('vs_n'+o).value=p.n[o];
 box.querySelectorAll('[data-w]').forEach(function(e){e.value=CR[+e.dataset.w][1]});
 box.querySelectorAll('[data-s]').forEach(function(e){e.value=p.s[+e.dataset.s][+e.dataset.o]});calc()}
function calc(){var W=[],tot=0;box.querySelectorAll('[data-w]').forEach(function(e){W[+e.dataset.w]=+e.value;tot+=+e.value});
 var S=[[],[],[]];box.querySelectorAll('[data-s]').forEach(function(e){S[+e.dataset.o][+e.dataset.s]=+e.value});
 var out=[];for(var o=0;o<3;o++){var nm=document.getElementById('vs_n'+o).value.trim()||('Option '+(o+1)),sum=0,fails=[];document.getElementById('vs_h'+o).textContent=nm;
  for(var i=0;i<CR.length;i++){sum+=W[i]*S[o][i];if(CR[i][2]&&S[o][i]<=2)fails.push(CR[i][0].toLowerCase())}
  out.push({n:nm,p:tot?Math.round(sum/(tot*5)*100):0,f:fails})}
 document.getElementById('vs_bars').innerHTML=out.map(function(r){var c=r.f.length?'bad':r.p>=75?'good':r.p>=60?'mid':'bad';
  return '<div class="ail-bar"><span class="bl">'+esc(r.n)+'</span><span class="bt"><span class="bf '+c+'" style="width:'+r.p+'%"></span></span><span class="bv">'+r.p+'%</span></div>'}).join('');
 var res=document.getElementById('vs_res');if(!tot){res.innerHTML='<p>Give at least one criterion a weight above 0.</p>';return}
 var ok=out.filter(function(r){return !r.f.length}).sort(function(a,b){return b.p-a.p});
 var h='';if(!ok.length)h='<p><b>No option passes every must-have.</b> Go back to the vendors on the failing terms, or limit what data the tool may see.</p>';
 else{var best=ok[0],near=ok.filter(function(r){return r.p>=best.p-3}),tie=near.length>1;
  h='<p><b>'+(tie?'Too close to call: '+near.map(function(r){return esc(r.n)}).join(near.length>2?', ':' and ').replace(/, ([^,]*)$/,' and $1'):'Best fit: '+esc(best.n))+'</b> ('+(tie?'within 3 points of each other; top score ':'')+best.p+'% of the maximum weighted score).</p>';
  if(tie)h+='<p>Decide on the criteria you weighted highest, or run a longer trial on your own documents.</p>'}
 var fl=out.filter(function(r){return r.f.length});if(fl.length)h+='<ul>'+fl.map(function(r){return '<li>'+esc(r.n)+' fails a must-have: '+esc(r.f.join(', '))+'.</li>'}).join('')+'</ul>';
 h+='<p class="muted">A score is only as good as the trial behind it. Score accuracy from your own documents, not the vendor&rsquo;s demo.</p>';res.innerHTML=h}
box.addEventListener('change',function(e){if(e.target.tagName==='SELECT'){box.querySelectorAll('[data-vs]').forEach(function(b){b.classList.remove('on')});calc()}});
box.addEventListener('input',function(e){if(e.target.type==='text')calc()});
box.querySelectorAll('[data-vs]').forEach(function(b){b.addEventListener('click',function(){box.querySelectorAll('[data-vs]').forEach(function(x){x.classList.toggle('on',x===b)});load(b.dataset.vs)})});
load('c');
"""
