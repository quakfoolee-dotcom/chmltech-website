"""AI Leadership series, Part 7: managing a hybrid team of people and AI agents (levels of autonomy, supervision, accountability)."""
from ailcommon import (Fig, callout, stats, plink, cite, svg_open, txt, rect, line, C, CASE)

SLUG = "managing-a-hybrid-team-of-people-and-ai-agents"
TITLE = "Managing a Hybrid Team of People and AI Agents: How Much to Let AI Do, and Who Answers for It"
DESC = ("How SMEs decide how much autonomy to give AI agents, supervise them like new staff, keep a person accountable, "
        "and redesign jobs around the work that remains.")
TAGS = ["AI agents", "agentic AI SME", "human in the loop", "levels of autonomy", "AI supervision", "AI accountability", "hybrid workforce"]
READ = 9
NEEDS_ECON_JS = False

f = Fig()

LEVELS = [("1", "Suggest", "AI suggests; a person does the work", "Ideas for a reply, a list of likely items"),
          ("2", "Draft for approval", "AI prepares; a person approves every item before anything happens", "Quote drafts, extracted orders held for release"),
          ("3", "Act on routine, escalate the rest", "AI completes cases that meet set rules; flags the rest; a person spot-checks", "Standard reorders from repeat customers"),
          ("4", "Act within limits, review after", "AI acts within limits (amounts, customers, actions); a person reviews samples and the log", "Payment reminders within set wording and amounts"),
          ("5", "Fully autonomous", "AI acts with no routine human review", "Rarely right for an SME's business decisions")]


def fig_flow():
    """Coastline's order-entry workflow at level 3, in swim lanes. Arrows run from a box's right face to the next box's left face."""
    lanes = ["Customer", "AI agent", "Order desk", "ERP"]
    steps = [(0, ["PO email with", "PDF arrives"]), (1, ["Reads the PDF:", "customer, items,", "quantities"]),
             (1, ["Matches items", "and prices;", "flags doubts"]), (2, ["Checks flags;", "spot-checks", "1 in 10 routine"]),
             (3, ["Order released", "to warehouse"]), (1, ["Drafts the order", "confirmation"]),
             (2, ["Reads, then", "sends the", "confirmation"]), (0, ["Receives", "confirmation"])]
    LW, x0, bw, gap, lh, top = 96, 110, 100, 18, 78, 40
    w = x0 + len(steps) * (bw + gap) + 4
    h = top + len(lanes) * lh + 34
    s = svg_open(w, h, f"{CASE}'s order entry with an AI agent at level 3: the agent reads and matches each emailed order, the order desk checks flagged lines and a sample, the ERP releases the order, and the agent drafts a confirmation that a person sends.")
    for i, n in enumerate(lanes):
        y = top + i * lh
        s += rect(8, y, w - 12, lh, "#f6f8fb" if i % 2 == 0 else "#fff", 0, f'stroke="{C["light"]}"')
        s += rect(8, y, LW, lh, "#e8edf3" if n != "AI agent" else "#d9f0ed", 0)
        s += txt(8 + LW / 2, y + lh / 2 + 5, n, 13, C["teal"] if n == "AI agent" else C["navy"], "middle", "700")
    boxes = []
    for k, (ln, lines) in enumerate(steps):
        x = x0 + k * (bw + gap)
        bh = 18 + 15 * len(lines)
        y = top + ln * lh + (lh - bh) / 2
        fill, stroke, tc = ("#0e7f78", "#0e7f78", "#fff") if lanes[ln] == "AI agent" else ("#fff", C["navy"], C["ink"])
        s += rect(x, y, bw, bh, fill, 7, f'stroke="{stroke}" stroke-width="1.3"')
        for j, t in enumerate(lines):
            s += txt(x + bw / 2, y + 20 + j * 15, t, 11.5, tc, "middle", "600" if j == 0 else "400")
        boxes.append((x, y, bw, bh))
    # arrows: right face (mid) of box k -> left face (mid) of box k+1; right-angle route through the gap's midline
    for k in range(len(boxes) - 1):
        ax, ay, aw, ah = boxes[k]
        bx, by, bw2, bh2 = boxes[k + 1]
        sx, sy = ax + aw, ay + ah / 2
        ex, ey = bx, by + bh2 / 2
        mx = (sx + ex) / 2
        tip = ex
        if abs(sy - ey) < 0.5:
            d = f"M{sx:.1f},{sy:.1f} H{tip - 7:.1f}"
        else:
            d = f"M{sx:.1f},{sy:.1f} H{mx:.1f} V{ey:.1f} H{tip - 7:.1f}"
        s += f'<path d="{d}" fill="none" stroke="{C["ink"]}" stroke-width="1.6"/>'
        s += f'<polygon points="{tip - 8:.1f},{ey - 4.5:.1f} {tip:.1f},{ey:.1f} {tip - 8:.1f},{ey + 4.5:.1f}" fill="{C["ink"]}"/>'
    s += txt(x0, h - 12, "Teal boxes: work the AI agent does. White boxes: work people or systems do. A person still answers for every order.", 12, C["mute"])
    return s + "</svg>"


T_AGENT = f.table(
    ["", "AI assistant", "AI agent"],
    [["What it does", "Answers, drafts or summarizes when a person asks", "Carries out a multi-step task: reads, decides, uses your systems, acts"],
     ["Who acts", "The person, using the output", "The agent, within the permissions it is given"],
     ["Main risk", "A wrong answer that someone uses", "A wrong action taken in your systems or with customers"],
     ["Example", "Draft a reply to this customer email", "Read each emailed order, create it in the ERP, draft the confirmation"]],
    "AI assistants and AI agents. The difference that matters to a manager is who takes the action.", num_cols=[], cls="prose")

T_LEVELS = f.table(["Level", "Name", "How work flows", "SME example"],
                   [list(l) for l in LEVELS],
                   "Five levels of autonomy for an AI agent. Most SME use cases belong at level 2 or 3.", num_cols=[], cls="prose")

T_STAFF = f.table(
    ["What you do for a new employee", "The equivalent for an AI agent"],
    [["Job description", "A written scope: which tasks, which customers, which systems, what it must never do"],
     ["Access only to what the job needs", "Its own account with the least permissions that work; no shared passwords"],
     ["A supervisor", "A named person who owns its results (the use-case owner)"],
     ["Probation", "Start at level 2; move up only on measured accuracy"],
     ["Performance reviews", "Monthly: accuracy, exceptions, errors that got through, cost"],
     ["Records of what was done", "A log of every action, input and approval, kept for review"],
     ["The ability to stop", "An off switch and a manual fallback that people still know how to use"]],
    "Manage an AI agent the way you would manage a new hire.", num_cols=[], cls="prose")

PICK = """
<section class="calc ail-aut" id="ail7-aut" aria-label="Autonomy level picker">
<p class="calc-t">Picker: how much autonomy should this AI task have?</p>
<p class="calc-i">Describe one task. The picker suggests the highest sensible level and the controls to put around it. It never suggests level 5 for business decisions. Nothing is saved or sent.</p>
<div class="presets"><span>Load example:</span><button type="button" data-au="oe" class="on">Order entry, week 1</button><button type="button" data-au="oe2">Order entry, week 9</button><button type="button" data-au="pay">Supplier payments</button></div>
<div class="calc-grid"><div class="calc-in ail-aut-in">
<label class="ail-f">Cost of one mistake that gets through<select id="au_cost"><option value="1">Trivial (a typo, a re-send)</option><option value="2">Small (under $100, easily fixed)</option><option value="3">Moderate (a wrong shipment, a credit note)</option><option value="4">Serious (lost customer, large loss)</option><option value="5">Severe (legal, safety or financial harm)</option></select></label>
<label class="ail-f">Can a mistake be undone?<select id="au_rev"><option value="1">Easily, before anyone is affected</option><option value="0">Not easily, once it has happened</option></select></label>
<label class="ail-f">Does the output reach customers or other people directly?<select id="au_cust"><option value="0">No, it stays inside</option><option value="1">Yes</option></select></label>
<label class="ail-f">Measured accuracy on this task so far<select id="au_acc"><option value="0">Not measured yet</option><option value="1">Below 95%</option><option value="2">95% to 99%</option><option value="3">Above 99% over several hundred cases</option></select></label>
<label class="ail-f">Volume per month<select id="au_vol"><option value="0">Under 50</option><option value="1">50 to 500</option><option value="2">Over 500</option></select></label>
</div><div class="calc-out" aria-live="polite"><div class="kpi"><span class="kl">Suggested highest level</span><span class="kv" id="au_lvl">–</span><span class="ks" id="au_name"></span></div><div id="au_res" class="ail-uh-res"></div></div></div>
</section>"""

BODY = f"""
<p class="lead">Until recently, AI in a small business answered questions and drafted text for people to use. AI agents go further: they read an email, look something up, decide what to do and act in your systems. That raises a management question rather than a technical one. How much should the AI be allowed to do on its own, who checks it, and who answers when it gets something wrong?</p>
<p>This is Part 7 of the AI Leadership series. {plink(6, 'Part 6')} covered the skills your people need; this part covers working alongside AI that acts. {plink(8, 'Part 8')} closes the series with how to measure it all.</p>

{stats([("~20%", "Organizations scaling AI agents", "2026 global survey"),
        ("22%", "Smaller firms scaling agents", "under $1B revenue, flat"),
        ("40%+", "Agentic projects to be cancelled", "by end of 2027, Gartner"),
        ("~130", "Agent vendors that are real", "of thousands, Gartner estimate"),
        ("5", "Levels of autonomy", "suggest to fully autonomous"),
        ("1", "Accountable person", "per agent, always")])}

<h2>What an AI agent is, for a manager</h2>
{T_AGENT}
<p>Agents are spreading, mostly in large companies so far. In McKinsey's 2026 survey, about 20% of respondents said their organizations were scaling AI agents, rising to 40% at companies with more than $1 billion in revenue, while smaller organizations were flat at 22%{cite('mck26')}. The hype runs ahead of the results: Gartner expects more than 40% of agentic AI projects to be cancelled by the end of 2027 because of rising costs, unclear value or weak risk controls, and estimates that only about 130 of the thousands of vendors marketing "agentic" products offer real agent capabilities{cite('gartner_ag')}. Gartner's advice is to use agents only where they deliver clear value{cite('gartner_ag')}.</p>
<p>For an SME, that means: treat an agent as a way to run a workflow you have already proved with a person checking every step (Parts 2 and 3), not as a first project.</p>

<h2>Five levels of autonomy</h2>
<p>The key design choice is how much the agent may do without a person. Think of it as five levels, from suggesting to acting alone. Our journal paper on <a href="levels-of-autonomy-and-human-in-the-loop-design-for-ai-agents.html">levels of autonomy and human-in-the-loop design</a> goes into the engineering detail.</p>
{T_LEVELS}
<p>Three things set the right level for a task: what a mistake costs and whether it can be undone, whether the output reaches customers or other people directly, and how accurate the agent has proved on that task. Volume matters too: an agent that handles 20 cases a month rarely justifies anything above level 2, because checking them all is cheap.</p>
{PICK}
{callout('Promotion is earned', '<p>Start every agent at level 2, however good the demo looked. Measure its accuracy on your real cases for several weeks, then move only the routine cases up a level and keep the rest with a person. Move it back down when errors rise. It is the same probation you would give a new employee.</p>', 'key')}

<h2>What a hybrid workflow looks like</h2>
<p>At {CASE}, the order-entry pilot from Part 3 ran at level 2 for its first eight weeks: the agent read each emailed purchase order, matched items and prices, and held every draft order for the order desk to approve. Over about 1,900 order lines, the order desk changed 0.8% of the routine lines from repeat customers, but 6% of lines from new customers or unusual items (illustrative figures). So the owner moved routine orders from repeat customers to level 3 and kept everything else at level 2.</p>
{f.figure(fig_flow(), f"{CASE}'s order entry at level 3: the agent does the reading and matching, people check what is flagged plus a sample, and a person still sends what the customer sees.").replace('<figure class="fig">', '<figure class="fig wide">', 1)}
<p>The order desk did not shrink; its work changed. Clerks now spend their time on exceptions, new customers and supplier follow-ups, which is the work that needs judgement. That is the redesign Part 5 talked about.</p>

<h2>Supervise agents like new staff</h2>
<p>Most of what you need to manage an agent you already know from managing people.</p>
{T_STAFF}
<p>Two of these deserve emphasis. <b>Least permissions:</b> an agent that can only create draft orders cannot accidentally release a shipment or change a price. Ask your IT provider to set up its access that way. <b>Logs:</b> if you cannot see what the agent did and why, you cannot supervise it, fix it or explain it to a customer.</p>

<h2>A person always answers for the result</h2>
<p>Every agent needs one named human owner, usually the manager of the workflow, who answers for its results the way they answer for their team's. Customers see it that way, and so did the tribunal in <em>Moffatt v. Air Canada</em>, which rejected the argument that a chatbot was a separate entity responsible for its own actions{cite('moffatt')}. Where an agent makes or shapes a decision about a person, for example in hiring or credit, the privacy and employment rules in Part 4 apply, and a person should make the final call.</p>
<ul>
<li>Write the owner's name in the register (Part 4).</li>
<li>Agree in writing what the agent may and may not do, and the limits (amounts, customers, actions).</li>
<li>Review its log and its errors monthly, and its level each quarter.</li>
<li>Keep the manual process alive: people who can do the work without the agent if it stops.</li>
</ul>

<h2>Common questions</h2>
<h3>Is an AI agent the same as robotic process automation (RPA)?</h3>
<p>No. RPA follows fixed rules on fixed screens; an AI agent can read messy inputs such as emails and PDFs and decide what to do. Agents handle variation better, but they can be confidently wrong, which is why the levels and checks matter.</p>
<h3>Can a small business build its own agents?</h3>
<p>It can, with the right partner, but most SMEs are better served by agent features in software they already use or by a product built for their workflow. Ask whether a simpler automation would do the job first; Gartner notes that many use cases marketed as agentic do not need agents at all{cite('gartner_ag')}.</p>
<h3>What do we do when an agent makes a mistake?</h3>
<p>Fix the customer's problem first, log it, find the cause (bad input, unclear rule, wrong permission), and decide whether the task should drop a level until it is fixed. Treat it as you would an employee's honest mistake: a process problem to solve.</p>
<h3>Will agents replace our staff?</h3>
<p>In most SMEs the near-term effect is a change in what people do: less re-keying and chasing, more exceptions, customers and judgement. Part 5 covers how to talk about it honestly.</p>

<h2>Key takeaways</h2>
<ul>
<li>An AI agent takes actions, not just gives answers; manage it accordingly.</li>
<li>Agents are spreading but much of the market is hype; use them where a proven workflow can benefit.</li>
<li>Set autonomy by the cost and reversibility of mistakes, customer impact, measured accuracy and volume. Most SME tasks belong at level 2 or 3.</li>
<li>Start at level 2 and promote only on measured accuracy, routine cases first.</li>
<li>Give every agent a job description, least permissions, a log, an off switch and one accountable person.</li>
</ul>
<p><b>Next:</b> {plink(8, 'Part 8, Measuring AI')} closes the series with the measures to track and how to run the 90-day review.</p>
"""

SCRIPT = """
var box=document.getElementById('ail7-aut'); if(!box) return;
var NM=['','Suggest','Draft for approval','Act on routine, escalate the rest','Act within limits, review after'];
var P={oe:{au_cost:3,au_rev:1,au_cust:0,au_acc:0,au_vol:1},oe2:{au_cost:3,au_rev:1,au_cust:0,au_acc:3,au_vol:1},pay:{au_cost:5,au_rev:0,au_cust:1,au_acc:2,au_vol:1}};
function v(i){return +document.getElementById(i).value}
function upd(){var c=v('au_cost'),r=v('au_rev'),cu=v('au_cust'),a=v('au_acc'),vo=v('au_vol'),L=4,why=[],ctl=[];
 if(a===0){L=Math.min(L,2);why.push('accuracy has not been measured yet')}
 else if(a===1){L=Math.min(L,2);why.push('accuracy is below 95%')}
 else if(a===2){L=Math.min(L,3);why.push('accuracy is good but not yet proven above 99%')}
 if(c>=5){L=Math.min(L,2);why.push('a mistake could cause legal, safety or financial harm')}
 else if(c===4){L=Math.min(L,r?3:2);why.push('mistakes are serious'+(r?'':' and hard to undo'))}
 else if(c===3){L=Math.min(L,3);why.push('mistakes cost real money'+(r?'':' and are hard to undo'))}
 if(cu&&!r){L=Math.min(L,2);why.push('output reaches people directly and cannot be taken back')}
 else if(cu){L=Math.min(L,3);why.push('output reaches people directly')}
 if(vo===0){L=Math.min(L,2);why.push('volume is low, so checking every item is cheap')}
 if(!why.length)why.push('mistakes are cheap and reversible, accuracy is proven and volume is high');
 ctl.push('A named owner and a written scope with limits');ctl.push('Its own account with least permissions, and a full log');
 if(L<=2)ctl.push('A person approves every item before anything happens');
 if(L===3){ctl.push('Clear rules for what counts as routine; everything else goes to a person');ctl.push('A person spot-checks about 1 in 10 routine cases')}
 if(L===4){ctl.push('Hard limits on amounts, recipients and actions');ctl.push('Weekly sample review and monthly error review')}
 ctl.push('Review the level every quarter; drop a level if errors rise');
 document.getElementById('au_lvl').textContent='Level '+L;document.getElementById('au_name').textContent=NM[L];
 document.getElementById('au_res').innerHTML='<p><b>Why:</b> '+why.join('; ')+'.</p><p><b>Controls:</b></p><ul>'+ctl.map(function(t){return '<li>'+t+'</li>'}).join('')+'</ul>'}
box.querySelectorAll('select').forEach(function(e){e.addEventListener('change',function(){box.querySelectorAll('[data-au]').forEach(function(b){b.classList.remove('on')});upd()})});
box.querySelectorAll('[data-au]').forEach(function(b){b.addEventListener('click',function(){var p=P[b.dataset.au];Object.keys(p).forEach(function(k){document.getElementById(k).value=p[k]});box.querySelectorAll('[data-au]').forEach(function(x){x.classList.toggle('on',x===b)});upd()})});
var p0=P.oe;Object.keys(p0).forEach(function(k){document.getElementById(k).value=p0[k]});upd();
"""
