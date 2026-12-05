"""AI Leadership series, Part 11 (optional extra): from AI pilots to an AI operating system (why pilots stall, four stages,
six building blocks, 12-month roadmap, running it in a small firm, funding, interactive maturity check, series wrap-up)."""
from ailcommon import (Fig, callout, stats, plink, cite, svg_open, txt, rect, line, C, CASE, PARTS, SLUGS)

SLUG = "from-ai-pilots-to-an-ai-operating-system"
TITLE = "From AI Pilots to an AI Operating System: A Scaling Roadmap for SMEs"
DESC = ("How an SME moves from a few AI pilots to AI built into how the business runs: four stages, six building blocks, "
        "a 12-month roadmap and a free maturity check.")
TAGS = ["AI operating system", "scaling AI", "AI roadmap", "AI maturity", "AI pilots to production", "SME AI strategy", "AI portfolio"]
READ = 10
DATE = "2026-12-04"
CHECKED = "4 December 2026"
NEEDS_ECON_JS = False

f = Fig()

STAGES = [("1. Experiments", ["People try tools on", "their own; no owner,", "no measures"]),
          ("2. Managed pilots", ["Chosen use cases with", "owners, KPI cards", "and rules"]),
          ("3. Connected workflows", ["AI built into core", "systems; data flows", "between steps"]),
          ("4. AI operating system", ["Shared data, tools,", "rules, skills and reviews", "run every use case"])]


def fig_stages():
    w, h = 840, 250
    s = svg_open(w, h, "Four stages from AI experiments to an AI operating system: experiments, managed pilots, connected workflows, "
                       "AI operating system. Coastline Supply is at stage 2 today and aims for stage 3 in 12 months.")
    bw, bh, gap, x0, y0 = 180, 128, 36, 12, 40
    cols = [C["grey"], C["blue"], C["teal"], C["navy"]]
    for i, (t, sub) in enumerate(STAGES):
        x = x0 + i * (bw + gap)
        s += rect(x, y0, bw, bh, cols[i], 8)
        s += txt(x + bw / 2, y0 + 30, t, 13.5, "#fff", "middle", "700")
        for j, ln in enumerate(sub):
            s += txt(x + bw / 2, y0 + 62 + j * 19, ln, 12, "#fff", "middle")
        if i < 3:   # arrow: right face of this box to left face of the next, at mid-height, at right angles
            ax0, ax1, ay = x + bw, x + bw + gap, y0 + bh / 2
            s += line(ax0, ay, ax1 - 8, ay, C["ink"], 2)
            s += f'<polygon points="{ax1 - 8:.1f},{ay - 5:.1f} {ax1:.1f},{ay:.1f} {ax1 - 8:.1f},{ay + 5:.1f}" fill="{C["ink"]}"/>'
    for i, lab in [(1, f"{CASE} today"), (2, "Its 12-month goal")]:
        cx = x0 + i * (bw + gap) + bw / 2
        s += line(cx, y0 + bh + 6, cx, y0 + bh + 26, C["amber"], 2)
        s += txt(cx, y0 + bh + 44, lab, 13, C["ink"], "middle", "700")
    s += txt(x0, h - 14, "Move to the next stage when every building block is at least at that level (see the maturity check below).", 12, C["mute"])
    return s + "</svg>"


FIG1 = f.figure(fig_stages(), "Four stages of AI maturity in a small business. Most SMEs that use AI are at stage 1 or 2.")

T_STALL = f.table(
    ["Why pilots stall at scale", "What it looks like", "The building block that fixes it"],
    [["Unclear business value", "Nobody can say what the pilot earned", "Measurement (Part 8)"],
     ["Poor data", "The AI works on clean test files, not on the real item list", "Data foundation"],
     ["Rising costs", "Usage charges grow faster than results", "Portfolio and measurement (Parts 3 and 8)"],
     ["Weak risk controls", "Nobody is sure it is safe to let customers see it", "Governance (Parts 4 and 10)"],
     ["Islands of tools", "Each pilot has its own tool, login and copy-paste step", "Tools and integration (Part 9)"],
     ["People left behind", "Use drops after the launch week", "People and skills (Parts 5 and 6)"]],
    "Why AI pilots fail to scale, and what fixes each cause. The first four are the reasons Gartner gives for abandoned generative AI projects.", num_cols=[], cls="prose")

T_BLOCKS = f.table(
    ["Building block", "What good looks like in a 25-person firm", "Where the series covers it"],
    [["1. Portfolio", "One list of AI use cases, each with an owner, a KPI card and a scale, fix or stop status", f'<a href="{SLUGS[2]}.html">Part 2</a>, <a href="{SLUGS[8]}.html">Part 8</a>'],
     ["2. Data foundation", "Clean item, customer and supplier records in the ERP, with a named owner for each", f'<a href="{SLUGS[2]}.html">Part 2</a> (the not-yet list)'],
     ["3. Tools and integration", "A short list of approved tools; the main AI uses connected to the ERP or CRM, not run by copy and paste", f'<a href="{SLUGS[9]}.html">Part 9</a>'],
     ["4. Governance", "Policy, register of uses, risk check for customer-facing AI, vendor terms on file", f'<a href="{SLUGS[4]}.html">Part 4</a>, <a href="{SLUGS[10]}.html">Part 10</a>'],
     ["5. People and skills", "Champions, role-based training, a plan for time saved, AI in job descriptions", f'<a href="{SLUGS[5]}.html">Part 5</a>, <a href="{SLUGS[6]}.html">Part 6</a>, <a href="{SLUGS[7]}.html">Part 7</a>'],
     ["6. Measurement and review", "Monthly use-case reviews, a quarterly portfolio review, one dashboard", f'<a href="{SLUGS[8]}.html">Part 8</a>']],
    "The six building blocks of an AI operating system for a small business.", num_cols=[], cls="prose")

T_ROAD = f.table(
    ["Quarter", "Use cases", "Building blocks", "Done when"],
    [["Q1", "Quote drafting rolled out to outside reps; order entry moved to the new capture service (Part 9)", "Item master clean-up finished; vendor terms filed; AI register updated", "Order errors below 1 per 100 lines; clean-up signed off"],
     ["Q2", "Order entry connected end to end: email, capture, ERP, customer confirmation; website assistant launched with controls (Part 10)", "Customer and supplier records cleaned; 'talk to a person' hand-off tested; second training round", "Same-day release at 90%; assistant risk check at medium or low"],
     ["Q3", "Demand forecasting pilot (the big bet from Part 2), on clean item data", "Forecast KPI card written before the pilot; data owner named for item records", "Pilot running with a baseline taken"],
     ["Q4", "Portfolio review: scale, fix or stop for each use case", "One-page strategy refreshed for next year; scorecard retaken; one dashboard for all use cases", "Every building block at level 3 or above"]],
    f"{CASE}'s 12-month roadmap from stage 2 to stage 3 (illustrative).", num_cols=[], cls="prose")

T_SERIES = f.table(
    ["Part", "The question it answers"],
    [[f'<a href="{SLUGS[p]}.html">Part {p}: {t}</a>', q] for (p, t), q in zip(PARTS, [
        "Who decides what about AI?", "Which AI use cases first, and which not yet?", "What will it cost, and when does it pay back?",
        "What are the rules?", "How do we bring people with us?", "Who needs which skills?", "How much should AI do on its own?",
        "Is it working?", "Which vendors and partners, on what terms?", "How do we keep customers' trust?", "How do we scale beyond pilots?"])],
    "The AI Leadership series at a glance.", num_cols=[], cls="prose")

BLOCKS = ["Portfolio", "Data foundation", "Tools and integration", "Governance", "People and skills", "Measurement"]

CHECK = """
<section class="calc ail-mt" id="ail11-mt" aria-label="AI operating system maturity check">
<p class="calc-t">Maturity check: how far along is your AI operating system?</p>
<p class="calc-i">Set each building block to the level that best describes your business today. The check shows your stage, the block holding you back and the next moves. A business is only as far along as its weakest block. Nothing is saved or sent.</p>
<div class="presets"><span>Load example:</span><button type="button" data-mt="a" class="on">Coastline today</button><button type="button" data-mt="b">Coastline in 12 months</button><button type="button" data-mt="c">Just starting</button></div>
<div class="ail-adk-grid ail-mt-grid">
<div class="ail-adk-in">""" + "".join(
    f'<div class="sl"><label for="mt{i}">{n}<span class="ail-sub" id="mt{i}_d"></span></label><input type="range" id="mt{i}" min="1" max="4" step="1" value="2"><output id="mt{i}_o">2</output></div>'
    for i, n in enumerate(BLOCKS)) + """</div>
<div class="ail-adk-out"><div id="mt_bars" class="ail-bars"></div><div id="mt_res" aria-live="polite"></div></div>
</div>
</section>"""

BODY = f"""
<p class="lead">After the first 90-day reviews, the question changes. It is no longer "does this AI tool work?" but "how do we run five or ten AI uses without each one becoming its own project?" The answer is what we call an AI operating system: not a product you buy, but a small set of shared building blocks (one portfolio, clean data, connected tools, clear rules, skilled people and a review rhythm) that every new use case plugs into.</p>
<p>This is Part 11, the last of the three optional extra parts and the end of the AI Leadership series. It pulls together everything from {plink(1, 'Part 1')} to {plink(10, 'Part 10')} into a roadmap.</p>

{stats([("19.2%", "Canadian businesses using AI", "to produce goods or services, Q2 2026"),
        ("8%", "SMEs that have formally integrated AI", "national AI strategy, 2026"),
        ("30%+", "Gen AI projects abandoned", "after proof of concept, Gartner forecast"),
        ("1 in 3", "Smaller firms that have scaled AI", "vs 54% of larger ones, 2026 survey"),
        ("70%", "Effort in people and process", "BCG's 10-20-70 rule"),
        ("6", "Building blocks", "of an AI operating system")])}

<h2>Why so many pilots never scale</h2>
<p>Using AI and building it into the business are different things. In Statistics Canada's survey for the second quarter of 2026, 19.2% of businesses had used AI to produce goods or deliver services over the previous 12 months{cite('sc_ai_q2')}. Figures in the national AI strategy, as summarized by CPA Ontario, are lower for deep use: only 12% of Canadian businesses had formally integrated AI into their operations, and 8% of SMEs{cite('cpa_on')}. Scaling is harder still for smaller firms. In McKinsey's 2026 survey, about one-third of respondents at smaller companies said they had scaled AI across the business, against 54% at larger ones{cite('mck26')}.</p>
<p>Gartner forecast that at least 30% of generative AI projects would be abandoned after the proof of concept by the end of 2025, because of poor data quality, inadequate risk controls, escalating costs or unclear business value{cite('gartner_poc')}. Each of those causes is a missing building block, not a weak tool.</p>
{T_STALL}
<p>Statistics Canada's research points the same way. AI adopters were more productive than other firms, but much of the gap reflected firms that already had strong data, cloud, analytics and training capabilities{cite('sc_ai_prod')}. The foundation does a lot of the work.</p>

<h2>Four stages from experiments to an operating system</h2>
{FIG1}
<p>Stage 1 is where most businesses start: individual staff trying tools. The core eight parts of this series take a business to stage 2, with chosen use cases, owners, rules and reviews. Stage 3 is where AI stops being a set of projects and becomes part of the main systems: the order-entry agent writes to the ERP, the quote assistant reads live prices, the customer gets a confirmation without anyone re-keying it. Stage 4 is the operating system: every new use case starts from the same data, tools, rules, skills and review rhythm, so the tenth use case is much cheaper than the first.</p>
<p>Most SMEs do not need stage 4 everywhere. Stage 3 in the two or three workflows that matter most is a strong result for a 25-person business.</p>

<h2>The six building blocks</h2>
{T_BLOCKS}
<p>BCG's 10-20-70 rule, from {plink(1, 'Part 1')}, applies here too: about 10% of the effort is the algorithms, 20% the technology and data, and 70% the people and processes{cite('bcg_1020')}. Four of the six building blocks are mostly about people and process.</p>

<h2>{CASE}'s 12-month roadmap</h2>
<p>About six months after its first pilots, {CASE} has one use case scaled (quote drafting), one fixed and moving to a new tool (order entry), one stopped (the unused email licences), a website assistant ready to launch and a big bet waiting for clean data (demand forecasting). Its maturity check, below, puts it at stage 2, held back by data and integration. The roadmap aims for stage 3.</p>
{T_ROAD}
<p>Two things stand out. First, half the work in each quarter is on the building blocks, not new use cases; that is the 70% in practice. Second, the big bet waits until the data is ready, exactly as the one-page strategy in {plink(2, 'Part 2')} planned.</p>

<h2>Running it in a small firm</h2>
<p>An AI operating system needs a light structure, not a department:</p>
<ul>
<li><b>A monthly AI meeting</b> of 60 minutes, chaired by the owner: KPI cards, the error log, cost, the register and the next use case.</li>
<li><b>A part-time AI lead</b>, often the operations manager, who keeps the register, the policy and the vendor list current (Part 4).</li>
<li><b>Use-case owners</b> in the business, each accountable for one KPI card (Part 8).</li>
<li><b>Champions</b> in each team who help colleagues and bring back problems (Part 5).</li>
<li><b>A partner</b> for integration and deep technical work, managed against outcomes (Parts 6 and 9).</li>
<li><b>A yearly AI budget line</b> covering running costs, improvements and training, reviewed quarterly against results (Part 3).</li>
</ul>
{callout('Funding the next stage', '<p>Moving to stage 3 often means integration work and data clean-up, which cost more than licences. BDC&rsquo;s LIFT program offers advice and loans of $25,000 to $5 million for AI, digital and productivity projects' + cite('bdc_lift') + '. The <a href="../funding.html">Funding Match</a> shows other programs that may apply, and the <a href="../digital-assessment.html">Digital Assessment</a> helps you check the data and systems foundation first.</p>')}

<h2>Check your own maturity</h2>
<p>Use the check to place your business. Be honest: a block is at a level only if it is true for your main AI uses, not just one.</p>
{CHECK}
<p>The weakest block sets the stage because the blocks depend on each other. A strong portfolio cannot scale on poor data; good tools do not help if nobody is trained to use them; clever pilots will not survive without measures. Work on the lowest block first.</p>

<h2>How we help</h2>
<p>Chmltech builds AI operating systems for SMEs: the portfolio, data and integration work, governance and the review rhythm described here, set up around your business. Our <a href="../ai-operating-system.html">AI Operating System</a> page explains how it works, and the free <a href="../ai-leadership-scorecard.html">AI Leadership Readiness Scorecard</a> is a quick place to start.</p>

<h2>The series in one table</h2>
{T_SERIES}

<h2>Common questions</h2>
<h3>Is an AI operating system a piece of software?</h3>
<p>No. It is how the business runs AI: shared data, tools, rules, skills and reviews. Software is part of it, mostly your existing ERP, CRM and approved AI tools, connected together.</p>
<h3>How long does it take to reach stage 3?</h3>
<p>For a 20 to 50-person business that has done the work in Parts 1 to 8, about a year is realistic, mostly set by data clean-up and integration. Rushing new use cases onto a weak foundation usually takes longer.</p>
<h3>Do we need a data warehouse or data scientists?</h3>
<p>Usually not at this size. Clean master data in the ERP and a few well-chosen reports go a long way. Bring in specialists for specific projects, such as forecasting, through a partner.</p>
<h3>What if one block is far ahead of the others?</h3>
<p>That is common: governance often runs ahead because a policy is quick to write. Keep it current, and move effort to the lowest block.</p>

<h2>Key takeaways</h2>
<ul>
<li>Many firms use AI; few have built it into how they run. The gap is the foundation, not the tools.</li>
<li>An AI operating system is six shared building blocks: portfolio, data, tools and integration, governance, people and measurement.</li>
<li>Your stage is set by your weakest block; work on that one first.</li>
<li>Plan a year at a time, with about half the effort on the building blocks.</li>
<li>Run it with a monthly AI meeting, a part-time AI lead, use-case owners, champions and a partner.</li>
</ul>
<p><b>Where next:</b> retake the free <a href="../ai-leadership-scorecard.html">AI Leadership Readiness Scorecard</a> to see how far you have come, or start again at {plink(1, 'Part 1')} with your next use case.</p>
"""

SCRIPT = """
var box=document.getElementById('ail11-mt'); if(!box) return;
var B=""" + str(BLOCKS).replace("'", '"') + """;
var D=[['Scattered tools, no list of uses','A few chosen pilots, each with an owner','Portfolio reviewed quarterly; scale, fix or stop applied','Use cases chosen from the strategy and managed as one portfolio'],
 ['Data in spreadsheets and inboxes, with known errors','Key records (items, customers) being cleaned','Clean master data in core systems, with named owners','Data quality measured; AI reads from one trusted source'],
 ['Standalone tools, copy and paste between them','Approved tool list; AI features in existing software','Main AI uses connected to the ERP or CRM','Standard connectors; agents work across systems with set permissions'],
 ['No written rules','One-page policy and approved tools','Register of uses, risk check for customer-facing AI, vendor terms on file','Rules reviewed quarterly; incidents logged and learned from'],
 ['A few enthusiasts','Champions and basic training for everyone','Role-based skills; time saved redeployed by plan','AI in job descriptions, onboarding and reviews'],
 ['No measures','KPI cards for pilots','Monthly reviews and 90-day decisions','One dashboard for the portfolio; results feed the strategy']];
var N=[['Write one list of AI uses and give each an owner (Part 2).','Review the portfolio quarterly and apply scale, fix or stop (Part 8).','Choose new use cases only from the one-page strategy (Part 2).'],
 ['Pick the records your first use cases need and start cleaning them.','Finish the clean-up and name an owner for each type of record.','Measure data quality monthly and fix the source of errors.'],
 ['Publish an approved tool list and switch staff to business accounts (Part 4).','Connect your highest-value AI use to the ERP or CRM, with a partner if needed (Part 9).','Standardize connectors and set clear permissions for agents (Part 7).'],
 ['Write the one-page AI policy (Part 4).','Add a register of uses, the customer-facing risk check (Part 10) and vendor terms (Part 9).','Review the rules quarterly and run incident reviews.'],
 ['Name champions and run basic training (Parts 5 and 6).','Train by role and plan where saved time goes (Part 6).','Write AI into job descriptions, onboarding and reviews.'],
 ['Write a KPI card for each pilot (Part 8).','Hold monthly reviews and make 90-day decisions (Part 8).','Build one dashboard and feed results into the yearly strategy.']];
var S=['Experiments','Managed pilots','Connected workflows','AI operating system'];
var P={a:[3,2,2,3,3,3],b:[4,3,3,4,3,4],c:[1,1,1,1,1,1]};
function upd(){var v=[];for(var i=0;i<6;i++){var e=document.getElementById('mt'+i),x=+e.value;v.push(x);document.getElementById('mt'+i+'_o').textContent=x;document.getElementById('mt'+i+'_d').textContent='Level '+x+': '+D[i][x-1]}
 document.getElementById('mt_bars').innerHTML=v.map(function(x,i){var c=x<=1?'bad':x===2?'mid':'good';return '<div class="ail-bar"><span class="bl">'+B[i]+'</span><span class="bt"><span class="bf '+c+'" style="width:'+(x*25)+'%"></span></span><span class="bv">'+x+'/4</span></div>'}).join('');
 var mn=Math.min.apply(null,v),avg=v.reduce(function(a,b){return a+b},0)/6,low=[];v.forEach(function(x,i){if(x===mn)low.push(i)});
 var h='<div class="ail-score '+(mn>=3?'good':mn===2?'mid':'bad')+'"><span class="sv">Stage '+mn+'</span><span>'+S[mn-1]+(mn<4?(low.length===6?'. Every block is at the same level; start with the portfolio and data.':'. Held back by: '+low.map(function(i){return B[i].toLowerCase()}).join(', ')+'.'):'. Keep it current with the quarterly review.')+'</span></div>';
 if(mn<4){h+='<div class="ail-uh-res"><p><b>Next moves</b></p><ul>'+low.slice(0,3).map(function(i){return '<li><b>'+B[i]+':</b> '+N[i][v[i]-1]+'</li>'}).join('')+'</ul>'+(avg-mn>=1?'<p class="muted">Your average is '+avg.toFixed(1)+', well above your weakest block. Moving effort to the lowest block will pay off fastest.</p>':'')+'</div>'}
 document.getElementById('mt_res').innerHTML=h}
box.querySelectorAll('input[type=range]').forEach(function(e){e.addEventListener('input',function(){box.querySelectorAll('[data-mt]').forEach(function(b){b.classList.remove('on')});upd()})});
box.querySelectorAll('[data-mt]').forEach(function(b){b.addEventListener('click',function(){var p=P[b.dataset.mt];for(var i=0;i<6;i++)document.getElementById('mt'+i).value=p[i];box.querySelectorAll('[data-mt]').forEach(function(x){x.classList.toggle('on',x===b)});upd()})});
var p0=P.a;for(var i=0;i<6;i++)document.getElementById('mt'+i).value=p0[i];upd();
"""
