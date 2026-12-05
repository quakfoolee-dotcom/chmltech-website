"""AI Leadership series, Part 8: measuring AI (four layers of measures, KPI card, 90-day review dashboard, review rhythm, series wrap-up)."""
from ailcommon import (Fig, callout, stats, plink, cite, C, CASE, PARTS, SLUGS)

SLUG = "measuring-ai-kpis-and-the-90-day-review"
TITLE = "Measuring AI: The KPIs That Matter and How to Run the 90-Day Review"
DESC = ("Which measures show whether AI is paying off in an SME, a one-page KPI card per use case, and an interactive 90-day "
        "review that recommends scale, fix or stop.")
TAGS = ["AI KPIs", "measuring AI ROI", "AI metrics", "90-day review", "AI performance", "stop fix scale", "AI value tracking"]
READ = 9
NEEDS_ECON_JS = False

f = Fig()

T_LAYERS = f.table(
    ["Layer", "Question it answers", f"{CASE} quote pilot example", "Where the data comes from"],
    [["1. Use", "Are people actually using it, as intended?", "Share of quotes started from an AI draft", "Tool usage report; a tick box in the quote screen"],
     ["2. Quality", "Is the output good enough, and are errors caught?", "Pricing errors per 100 quotes; share of drafts heavily rewritten", "Error log; a weekly sample check"],
     ["3. Operations", "Is the workflow faster, cheaper or more reliable?", "Hours from request to quote sent; minutes per quote", "ERP time stamps; a two-week time study"],
     ["4. Money", "Is it paying for itself?", "Quote win rate and gross profit; monthly running cost", "ERP sales data; invoices for tools and usage"]],
    "Four layers of AI measures. Track at least one per layer for each use case; the money layer is the one that decides.", num_cols=[], cls="prose")

T_CARD = f.table(
    ["Field", f"{CASE}: order entry from emailed POs"],
    [["Priority it serves", "Cut order errors below 1% of lines"],
     ["Owner", "Operations manager"],
     ["Use measure", "Share of emailed POs processed through the agent (target 90%)"],
     ["Quality measure", "Order-line errors found after release, per 100 lines (baseline 1.6, target 0.8)"],
     ["Operations measure", "Minutes of desk time per order (baseline 8, target 3); orders released same day (baseline 70%, target 90%)"],
     ["Money measure", "Running cost per month against budget ($660); errors avoided × cost per error"],
     ["Decision rule", "Scale if every target is met, use is at least 70% and cost is within 10% of budget; fix if measures are on average at least halfway to target; otherwise stop"],
     ["Review dates", "First Monday of each month; stage-gate decision at day 90"]],
    "A KPI card: one page per AI use case, written before the pilot starts.", num_cols=[], cls="prose")

T_PORT = f.table(
    ["Use case", "Day-90 result (illustrative)", "Decision", "Next step"],
    [["Quote drafting", "Turnaround from 48 h to 3 h; win rate 22% to 26%; cost slightly over budget", "Scale", "Roll out to the two outside reps; renegotiate seats at renewal"],
     ["Order entry from emailed POs", "Desk time from 8 to 4 min; errors 1.6 to 1.1 per 100 lines; adoption 60%; at these numbers payback is about 19 months, so the test is not yet met", "Fix", "Add the three biggest customers' PO layouts; retrain the late shift; review again in 45 days"],
     ["Email tidy-up (the original ten licences)", "Little use after week 4; no measurable time saved", "Stop", "Cancel the unused seats; keep the approved assistant for those who use it"],
     ["Demand forecasting (big bet)", "Item clean-up 70% complete", "Not yet started", "Finish clean-up; revisit in Q3 as Part 2 planned"]],
    f"{CASE}'s AI portfolio after 90 days.", num_cols=[], cls="prose")

T_SERIES = f.table(
    ["Part", "The question it answers", "The tool in it"],
    [[f'<a href="{SLUGS[p]}.html">Part {p}: {t}</a>', q, tool] for (p, t), q, tool in zip(PARTS, [
        "Who decides what about AI?", "Which AI use cases first, and which not yet?", "What will it cost, and when does it pay back?",
        "What are the rules?", "How do we bring people with us?", "Who needs which skills?", "How much should AI do on its own?", "Is it working?"], [
        "Five-decision check", "Use-case matrix", "Payback calculator", "AI policy builder", "Change readiness check",
        "Upskill, hire or partner helper", "Autonomy picker", "90-day review dashboard"])],
    "The core eight parts of the AI Leadership series at a glance.", num_cols=[], cls="prose")

DASH = """
<section class="calc ail-dash" id="ail8-dash" aria-label="90-day review dashboard">
<p class="calc-t">Dashboard: run the 90-day review for one use case</p>
<p class="calc-i">Enter the baseline, target and actual for up to four measures, plus use and cost. The dashboard shows progress on each and recommends scale, fix or stop. Change any number to test your own case. Nothing is saved or sent.</p>
<div class="presets"><span>Load example:</span><button type="button" data-ds="q" class="on">Quote drafting</button><button type="button" data-ds="o">Order entry</button><button type="button" data-ds="e">Email tidy-up</button></div>
<p class="ail-scroll-hint">Scroll the table sideways to see every column.</p><div class="ail-dash-tbl"><table><thead><tr><th scope="col">Measure</th><th scope="col">Better if</th><th scope="col">Baseline</th><th scope="col">Target</th><th scope="col">Actual</th><th scope="col">Progress</th></tr></thead><tbody id="ds_rows"></tbody></table></div>
<div class="ail-dash-x">
<label class="ail-f">Use: share of eligible work done with AI (%)<input type="number" id="ds_use" min="0" max="100" step="1"></label>
<label class="ail-f">Running cost budget per month ($)<input type="number" id="ds_bud" min="0" step="10"></label>
<label class="ail-f">Actual running cost per month ($)<input type="number" id="ds_cost" min="0" step="10"></label>
</div>
<div class="ail-dash-res" id="ds_res" aria-live="polite"></div>
</section>"""

BODY = f"""
<p class="lead">The last of the five owner decisions from Part 1 was who owns each use case and how often you review it. This part makes that review work. It sets out what to measure, puts it on one page per use case, and shows how to make the 90-day decision to scale, fix or stop. It is the difference between AI as a cost and AI as an investment you manage.</p>
<p>This is Part 8, the last of the core eight parts of the AI Leadership series; three optional parts follow. It draws on the payback test from {plink(3, 'Part 3')} and the supervision of agents from {plink(7, 'Part 7')}.</p>

{stats([("<1 in 5", "Organizations tracking KPIs", "for gen AI solutions, 2025 survey"),
        ("37%", "Report any profit impact", "from AI, 2026 survey"),
        ("4", "Layers of measures", "use, quality, operations, money"),
        ("1 page", "KPI card", "per use case"),
        ("90 days", "First decision", "scale, fix or stop"),
        ("30 min", "Monthly review", "per use case")])}

<h2>Why measuring is where most firms fall down</h2>
<p>McKinsey's surveys keep finding the same gap. Fewer than one in five respondents said their organizations track well-defined KPIs for their generative AI solutions, even though tracking KPIs was among the adoption practices linked to bottom-line impact{cite('mck25')}. In the 2026 edition, only 37% attributed any profit impact to AI at all{cite('mck26')}. Some of that is AI not working; some is AI working without anyone being able to show it. Either way, without measures nobody can decide what to scale and what to stop.</p>
<p>For an SME the fix is not a data science team. It is a handful of measures per use case, a baseline taken before the pilot, and a short review on a fixed date.</p>

<h2>Four layers of measures</h2>
<p>McKinsey describes a five-layer framework that links AI from its technical performance up to financial results{cite('mck_measure')}. For an SME, four practical layers are enough: use, quality, operations and money. Each one answers a different question, and a use case can look good on one layer while failing on another.</p>
{T_LAYERS}
{callout('Avoid vanity measures', '<p>Number of prompts, number of licences, hours "saved" by a vendor&rsquo;s calculator and staff saying they like it are not results. They can be useful signals on the use layer, but a use case earns its place only on the operations and money layers.</p>', 'warn')}

<h2>One KPI card per use case</h2>
<p>Write the card before the pilot starts, with the use-case owner. It fixes what will count as success, so the 90-day decision is about evidence rather than enthusiasm. Here is {CASE}'s card for order entry.</p>
{T_CARD}

<h2>Run the 90-day review</h2>
<p>The review takes 30 to 45 minutes per use case. The owner of the use case brings the numbers; the owner of the business makes the call.</p>
<ol>
<li><b>Results against the card</b> (10 minutes): each measure against baseline and target.</li>
<li><b>Errors and near misses</b> (10 minutes): from the error log in Part 5; what got through, and why.</li>
<li><b>People</b> (5 minutes): use, the pulse survey, what the champions are hearing.</li>
<li><b>Cost</b> (5 minutes): actual running cost against budget, including usage charges.</li>
<li><b>Decision</b> (5 minutes): scale, fix or stop, with the next review date and, for an agent, its autonomy level (Part 7).</li>
</ol>
{DASH}
<p>The rule behind the dashboard is deliberately simple. <b>Scale</b> when every measure has reached its target, at least 70% of eligible work uses the AI and cost is within 10% of budget. <b>Fix</b> when the measures are, on average, at least halfway from baseline to target (each counted up to 100%) but something specific is holding the result back. <b>Stop</b> when they are less than halfway; a stopped pilot that taught you something is a good outcome, as Part 3 argued.</p>

<h2>{CASE} after 90 days</h2>
{T_PORT}
<p>Four lines, four different decisions, and each is clear because the measures were set in advance. Stopping the unused seats saves about $400 a month, most of what one pilot costs to run.</p>

<h2>The review rhythm</h2>
<ul>
<li><b>Monthly, per use case:</b> 30 minutes on the KPI card, the error log and cost.</li>
<li><b>Quarterly, for the portfolio:</b> move use cases between scale, fix and stop; review agent autonomy levels; update the AI policy and register (Part 4); revisit the not-yet list (Part 2).</li>
<li><b>Yearly:</b> refresh the one-page strategy against next year's business priorities, and retake the <a href="../ai-leadership-scorecard.html">AI Leadership Readiness Scorecard</a> to see how far you have come.</li>
</ul>

<h2>The series in one table</h2>
{T_SERIES}
<p>Taken together, the eight parts are a simple operating system for AI in a small business: decide, plan, fund, govern, bring people along, build skills, supervise and measure. When several use cases are running and connected to each other, that operating system starts to need structure of its own; our page on <a href="../ai-operating-system.html">AI operating systems</a> describes what that looks like.</p>
<p>Three optional parts go further: {plink(9, 'Part 9')} on choosing AI vendors and partners, {plink(10, 'Part 10')} on responsible AI and customer trust, and {plink(11, 'Part 11')} on scaling from pilots to an AI operating system.</p>

<h2>Common questions</h2>
<h3>What if we did not measure a baseline before the pilot?</h3>
<p>Measure the old way now, for two weeks, in a team or a shift that is not using the AI yet, or reconstruct it from system time stamps. It is not perfect, but it is far better than guessing.</p>
<h3>How do we measure time saved honestly?</h3>
<p>Measure the workflow, not people's impressions: time stamps from request to completion, or a short time study before and after. Then ask what the saved time was used for, which is what the money layer counts.</p>
<h3>Who should run the review in a small company?</h3>
<p>The owner chairs it; the use-case owner presents. In a 10-person firm that may be the same two people every time, and that is fine. What matters is the fixed date and the written decision.</p>
<h3>What if the numbers are mixed?</h3>
<p>That usually means fix. Name the one thing holding the result back, change it, and set a shorter next review, typically 45 days.</p>

<h2>Key takeaways</h2>
<ul>
<li>Few organizations track AI against clear measures; doing it puts an SME ahead.</li>
<li>Measure four layers for each use case: use, quality, operations and money. Money decides.</li>
<li>Write a one-page KPI card with baseline, targets and a decision rule before the pilot starts.</li>
<li>At 90 days, decide scale, fix or stop, and write the decision down.</li>
<li>Review each use case monthly, the portfolio quarterly and the strategy yearly.</li>
</ul>
<p><b>Where next:</b> take the free <a href="../ai-leadership-scorecard.html">AI Leadership Readiness Scorecard</a> to see which part of this series to act on first, or go back to {plink(1, 'Part 1')} to make the five decisions. Ready to go further? Continue with {plink(9, 'Part 9')}, on choosing AI vendors and partners.</p>
"""

SCRIPT = """
var box=document.getElementById('ail8-dash'); if(!box) return;
var P={q:{m:[['Hours from request to quote sent','lower',48,4,3],['Quote win rate (%)','higher',22,25,26],['Minutes of work per quote','lower',25,13,12],['Pricing errors per 100 quotes','lower',3,2,2]],use:90,bud:650,cost:700},
 o:{m:[['Minutes of desk time per order','lower',8,3,4],['Order-line errors per 100 lines','lower',1.6,0.8,1.1],['Orders released same day (%)','higher',70,90,85],['','lower',0,0,0]],use:60,bud:660,cost:720},
 e:{m:[['Hours saved per person per week','higher',0,2,0.3],['Staff using it weekly (%)','higher',0,70,25],['','higher',0,0,0],['','higher',0,0,0]],use:25,bud:400,cost:400}};
var cur=null;
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function load(k){cur=JSON.parse(JSON.stringify(P[k]));
 document.getElementById('ds_rows').innerHTML=cur.m.map(function(r,i){return '<tr><td><input type="text" data-i="'+i+'" data-j="0" maxlength="60" placeholder="Measure '+(i+1)+' (optional)" aria-label="Measure '+(i+1)+' name"></td><td><select data-i="'+i+'" data-j="1" aria-label="Measure '+(i+1)+' direction"><option value="lower">Lower</option><option value="higher">Higher</option></select></td>'+[2,3,4].map(function(j){return '<td><input type="number" step="any" data-i="'+i+'" data-j="'+j+'" aria-label="Measure '+(i+1)+' '+['','','baseline','target','actual'][j]+'"></td>'}).join('')+'<td class="ds-p" id="ds_p'+i+'"></td></tr>'}).join('');
 box.querySelectorAll('#ds_rows [data-i]').forEach(function(e){e.value=cur.m[+e.dataset.i][+e.dataset.j]});
 document.getElementById('ds_use').value=cur.use;document.getElementById('ds_bud').value=cur.bud;document.getElementById('ds_cost').value=cur.cost;calc()}
function filled(r){return [2,3,4].every(function(j){return r[j]!==''&&r[j]!==null&&!isNaN(+r[j])})}
function prog(r){var b=+r[2],t=+r[3],a=+r[4];if(t===b)return r[1]==='lower'?(a<=t?1:0):(a>=t?1:0);return (a-b)/(t-b)}
function calc(){var ps=[];cur.m.forEach(function(r,i){var c=document.getElementById('ds_p'+i);if(!String(r[0]).trim()){c.innerHTML='';return}if(!filled(r)){c.innerHTML='<span class="ds-tag mid">Enter numbers</span>';return}var p=prog(r);ps.push(p);
  var cl=p>=1?'good':p>=0.6?'mid':'bad',lab=p>=1?'Target met':p>=0.6?'Close':p>0?'Behind':'No progress';
  c.innerHTML='<span class="ds-tag '+cl+'">'+lab+'</span><span class="ds-pc">'+Math.round(Math.max(0,Math.min(p,1.5))*100)+'%</span>'});
 var use=Math.max(0,Math.min(100,+document.getElementById('ds_use').value||0)),bud=Math.max(0,+document.getElementById('ds_bud').value||0),cost=Math.max(0,+document.getElementById('ds_cost').value||0);
 var out=document.getElementById('ds_res');if(!ps.length){out.innerHTML='<p class="muted">Name at least one measure and enter its baseline, target and actual.</p>';return}
 var avg=ps.reduce(function(a,b){return a+Math.max(0,Math.min(b,1))},0)/ps.length,allMet=ps.every(function(p){return p>=1}),costOk=bud>0?cost<=bud*1.1:cost===0;
 var d,why=[];
 if(allMet&&use>=70&&costOk){d=['good','Scale'];why.push('every measure has reached its target','use is '+use+'%',bud>0?'cost is within 10% of budget':'there is no running cost')}
 else if(avg>=0.5){d=['mid','Fix'];
  var weak=[];cur.m.forEach(function(r,i){if(String(r[0]).trim()&&filled(r)&&prog(r)<1)weak.push(r[0])});
  if(weak.length)why.push('still short on: '+weak.join(', '));if(use<70)why.push('use is only '+use+'%; find out why people are not using it');if(!costOk)why.push(bud>0?'cost is '+Math.round((cost/bud-1)*100)+'% over budget':'there is no budget set for the running cost');
  if(allMet&&!why.length)why.push('results are there; confirm use and cost');why.push('change one thing and review again in about 45 days')}
 else {d=['bad','Stop'];why.push('the measures have moved only '+Math.round(avg*100)+'% of the way to target','record what you learned and free the budget for the next use case')}
 out.innerHTML='<div class="ail-score '+d[0]+'"><span class="sv">'+d[1]+'</span><span>'+why.map(esc).join('; ')+'.</span></div>'}
box.addEventListener('input',function(e){var t=e.target;if(t.dataset&&t.dataset.i!==undefined){var j=+t.dataset.j;cur.m[+t.dataset.i][j]=j===0||j===1?t.value:t.value}calc()});
box.addEventListener('change',function(e){var t=e.target;if(t.tagName==='SELECT'){cur.m[+t.dataset.i][1]=t.value;calc()}});
box.querySelectorAll('[data-ds]').forEach(function(b){b.addEventListener('click',function(){box.querySelectorAll('[data-ds]').forEach(function(x){x.classList.toggle('on',x===b)});load(b.dataset.ds)})});
load('q');
"""
