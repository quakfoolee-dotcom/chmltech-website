"""AI Leadership series, Part 1: AI is a leadership decision, not an IT project (the five decisions only the owner can make)."""
from ailcommon import (Fig, callout, stats, plink, cite, svg_open, txt, rect, line, circle, C, CASE)

SLUG = "ai-is-a-leadership-decision-not-an-it-project"
TITLE = "AI Is a Leadership Decision, Not an IT Project: The Five Choices Only the Owner Can Make"
DESC = ("Why AI stalls when it is handed to IT, and the five decisions an SME owner must make first: where, how much, "
        "what risk, what it means for people and who owns it.")
TAGS = ["AI leadership", "AI strategy for SMEs", "AI governance", "SME owner", "AI adoption Canada", "decision rights", "AI pilots"]
READ = 14
NEEDS_ECON_JS = False

f = Fig()


def fig_effort():
    """10-20-70: where the effort in an AI project goes, and who naturally owns each slice."""
    w, h = 760, 250
    s = svg_open(w, h, "Where the effort in an AI project goes: about 10 percent algorithms, 20 percent technology and data, "
                       "70 percent changing how the business works. The first two can be delegated; the last needs the owner.")
    x0, x1, y, bh = 40, 720, 70, 56
    tot = x1 - x0
    segs = [(10, "Algorithms", "the AI model or tool", C["grey"]), (20, "Technology", "set-up, integration, data clean-up", C["blue"]),
            (70, "People and processes", "new workflows, roles, rules, habits", C["teal"])]
    s += txt(x0, 32, "Share of effort and investment in AI that delivers value (BCG's 10-20-70 rule)", 14, C["ink"], weight="700")
    x = x0
    for pct, name, sub, col in segs:
        wd = tot * pct / 100
        s += rect(x, y, wd - 3, bh, col, 4)
        s += txt(x + wd / 2, y + 25, f"{pct}%", 18, "#fff", "middle", "700")
        s += txt(x + wd / 2, y + 44, name if pct >= 20 else "Model", 12.5, "#fff", "middle", "600")
        x += wd
    # owner brackets
    s += line(x0, 150, x0 + tot * 0.30 - 4, 150, C["mute"], 2) + line(x0, 144, x0, 156, C["mute"], 2) + line(x0 + tot * 0.30 - 4, 144, x0 + tot * 0.30 - 4, 156, C["mute"], 2)
    s += txt(x0 + tot * 0.15, 176, "Can be delegated", 13, C["mute"], "middle", "700")
    s += txt(x0 + tot * 0.15, 194, "to an IT provider or vendor", 12.5, C["mute"], "middle")
    a = x0 + tot * 0.30 + 4
    s += line(a, 150, x1, 150, C["navy"], 2) + line(a, 144, a, 156, C["navy"], 2) + line(x1, 144, x1, 156, C["navy"], 2)
    s += txt((a + x1) / 2, 176, "Needs the owner", 13, C["navy"], "middle", "700")
    s += txt((a + x1) / 2, 194, "which work changes, who does what, what is allowed, what is measured", 12.5, C["navy"], "middle")
    s += txt(x0, 232, "10%: the AI model or algorithm itself. 20%: technology (set-up, integration, data). 70%: new workflows, roles, rules and habits.", 12, C["mute"])
    return s + "</svg>"


SHORT = ["Which workflows change first", "Budget and payback test", "Data, decisions, customers", "Jobs, training, promises", "Owner per use case, reviews"]
DEC = [("Where", "Which two or three workflows AI should change first"),
       ("How much", "The budget, and the payback you require"),
       ("What risk", "What data, decisions and customers AI may touch"),
       ("People", "What changes for staff, and what you promise them"),
       ("Who owns it", "One accountable owner per use case, and the review rhythm")]
ROLES = ["Owner / CEO", "Managers", "IT provider", "Staff"]
# D decides, I gives input, E carries out, '' not involved
GRID = [["D", "I", "I", "I"], ["D", "I", "I", ""], ["D", "I", "I", "I"], ["D", "E", "", "I"], ["D", "E", "E", ""]]


def fig_rights():
    w, h = 760, 330
    s = svg_open(w, h, "Decision rights for AI in an SME: the owner decides all five; managers, the IT provider and staff give input or carry out.")
    cx0, cw, ry0, rh = 300, 110, 64, 48
    for j, r in enumerate(ROLES):
        s += txt(cx0 + j * cw + cw / 2, 46, r, 13, C["ink"], "middle", "700")
    col = {"D": C["navy"], "I": "#bfe3df", "E": C["teal"]}
    tc = {"D": "#fff", "I": "#0a4f4a", "E": "#fff"}
    lab = {"D": "Decides", "I": "Input", "E": "Carries out"}
    for i, (name, q) in enumerate(DEC):
        y = ry0 + i * rh
        s += rect(20, y + 4, 270, rh - 8, "#f3f5f8", 6)
        s += txt(32, y + 22, f"{i+1}. {name}", 13.5, C["navy"], weight="700") + txt(32, y + 38, SHORT[i], 11.5, C["mute"])
        for j, v in enumerate(GRID[i]):
            x = cx0 + j * cw
            if v:
                s += rect(x + 8, y + 8, cw - 16, rh - 16, col[v], 6) + txt(x + cw / 2, y + rh / 2 + 4.5, lab[v], 12.5, tc[v], "middle", "700")
            else:
                s += txt(x + cw / 2, y + rh / 2 + 4.5, "–", 13, C["grey"], "middle")
    s += txt(20, 322, "The owner may consult widely, but the five calls cannot be delegated without delegating the business result too.", 12, C["mute"])
    return s + "</svg>"


T_DEC = f.table(
    ["Decision", "The question only you can answer", "What goes wrong if nobody decides", "Covered in"],
    [["1. Where", "Which two or three workflows matter most to customers, margin or cash, and should change first?",
      "Tools get bought before problems are chosen; staff use AI for odd jobs and nothing measurable changes.", plink(2)],
     ["2. How much", "What will you spend in year one, and what payback do you need before you scale?",
      "Subscriptions pile up with no owner; the project runs for months without a stop or scale decision.", plink(3)],
     ["3. What risk", "What customer data, decisions and public answers may AI handle, and with what human check?",
      "Private data goes into public tools; an AI answer makes the company liable for something nobody approved.", plink(4)],
     ["4. People", "Which jobs change, who is trained, and what do you promise staff about their roles?",
      "Fear and quiet resistance; the best users keep their tricks to themselves; nobody admits mistakes.", plink(5) + ", " + plink(6)],
     ["5. Who owns it", "Who is accountable for each use case, and how often do you review results?",
      "Everyone experiments, no one is responsible; pilots never end and never scale.", plink(7) + ", " + plink(8)]],
    "The five AI decisions an SME owner cannot hand to IT.", num_cols=[], cls="prose")

T_DELEG = f.table(
    ["Delegate to your IT provider or vendor", "Keep with the owner and management team"],
    [["Setting up accounts, single sign-on and multi-factor authentication", "Choosing which workflows change first"],
     ["Connecting AI tools to email, files, ERP or CRM", "Setting the budget and the payback test"],
     ["Security settings, data retention and logging", "Deciding what data and decisions AI may touch"],
     ["Comparing products against your requirements", "Deciding what changes for people, and saying it out loud"],
     ["Technical training on the tool", "Naming an owner for each use case and reviewing results"]],
    "What to delegate and what to keep. IT makes the tools work; the owner decides what the work becomes.", num_cols=[], cls="prose")

T_SIZE = f.table(
    ["Decision", "About 10 staff", "About 50 staff", "About 200 staff"],
    [["Where", "One workflow the owner feels every week, such as quoting or invoicing", "Two or three workflows across sales, operations and finance", "A short portfolio per department, ranked at the leadership table"],
     ["How much", "A few thousand dollars a year; mostly licences and the owner's time", "Tens of thousands; a pilot budget plus integration work", "A yearly AI line in the budget, with a payback test per use case"],
     ["What risk", "A half-page rule: business accounts, no customer data in free tools, a person checks what goes out", "A one-page AI policy and an approved-tools list", "A policy, a register of AI uses and an owner for privacy and security"],
     ["People", "Talk to everyone in one meeting", "Brief managers first, then teams; name AI champions", "A change plan with HR, training by role and regular updates"],
     ["Who owns it", "The owner, with one helper", "One owner per use case; the owner chairs a monthly review", "Use-case owners report to a leadership sponsor; quarterly portfolio review"]],
    "How the five decisions scale with company size. The decisions stay the same; the paperwork grows.", num_cols=[], cls="prose")

SIGNS = """<ul>
<li>The first AI conversation was about which tool to buy, not which problem to solve.</li>
<li>The IT provider or a vendor wrote the plan, and no manager owns a result.</li>
<li>Nobody can say what the AI spend is, or what it has delivered.</li>
<li>Staff use AI, but each in their own way, in their own accounts, with their own rules.</li>
<li>Pilots have no end date, and none has ever been stopped.</li>
<li>Leadership meetings discuss AI as news, not as a line on the agenda with numbers.</li>
</ul>"""

CHECK = """
<section class="calc ail-check" id="ail1-check" aria-label="Five-decision check">
<p class="calc-t">Check: have you made the five decisions?</p>
<p class="calc-i">For each decision, pick where your business stands today. The check scores your answers in your browser and tells you what to read next. Nothing is saved or sent.</p>
<div class="ail-rows">
""" + "".join(
    f'<fieldset class="ail-row"><legend><b>{i+1}. {n}</b><span>{q}</span></legend>'
    f'<label><input type="radio" name="d{i}" value="2"> Decided and written down</label>'
    f'<label><input type="radio" name="d{i}" value="1"> Discussed, not settled</label>'
    f'<label><input type="radio" name="d{i}" value="0"> Not yet</label></fieldset>' for i, (n, q) in enumerate(DEC)) + """
</div>
<div class="ail-res" id="ail1-res" aria-live="polite"><p class="muted">Answer the five rows to see your result.</p></div>
</section>"""

BODY = f"""
<p class="lead">Most small businesses meet AI the same way: someone buys a few chatbot licences, a keen employee builds a clever prompt, and six months later the owner asks what changed. Usually the honest answer is "not much". The problem is rarely the tool. It is that nobody with the authority to change how the business works ever decided what AI was for.</p>
<p>This is Part 1 of an eleven-part series (eight core parts and three optional extras) on leading and managing AI in a small or medium-sized business. It sets out the five decisions that belong to the owner, and why handing them to IT is the most common reason AI projects stall. {plink(2, 'Part 2')} turns the first decision into a one-page AI strategy.</p>

{stats([("37%", "Firms reporting any profit impact", "from AI, 2026 global survey"),
        ("~6%", "AI high performers", "5%+ of EBIT from AI; flat since 2025"),
        ("2×", "Leader commitment", "high performers vs others"),
        ("19.2%", "Canadian businesses using AI", "to produce goods or services, Q2 2026"),
        ("70%", "Effort on people and processes", "in AI work that delivers value"),
        ("2×", "Success rate", "buying or partnering vs building in-house")])}

<h2>Why AI stalls when it is treated as an IT project</h2>
<p>Use is no longer the hard part. McKinsey's 2026 global survey found that only 37% of respondents attribute any profit (EBIT) impact to AI, about the same as a year earlier, and the share of "high performers" that get 5% or more of EBIT from AI has stayed at about 6%{cite('mck26')}. What separates those high performers is not better software. Nearly three-quarters of them have fundamentally redesigned workflows around AI, compared with about one-quarter of everyone else, and they are twice as likely to say their senior leaders show real commitment to AI{cite('mck26')}. In an earlier edition of the same survey, a CEO's oversight of AI governance was one of the factors most closely linked to bottom-line impact, especially at larger companies{cite('mck25')}. In a small firm the owner usually holds that role already; the question is whether they use it.</p>
<p>The same pattern shows up in research on pilots. MIT's NANDA initiative reported in 2025 that most generative AI pilots it studied delivered little or no measurable profit impact. The ones that worked picked one pain point, put line managers rather than a central lab in charge of adoption, and bought or partnered rather than built: purchased tools and vendor partnerships reached deployment about twice as often as internal builds (roughly 67% against 33%){cite('mit_nanda', 'bdw_nanda')}. Critics say the headline failure rate is loosely defined, so read it as a warning rather than a precise figure{cite('bdw_nanda')}.</p>
<p>Boston Consulting Group puts the reason in one rule: in AI work that delivers value, about 10% of the effort and investment goes into algorithms, 20% into technology, and 70% into embedding AI in business processes and ways of working{cite('bcg_1020')}. An IT provider can carry the first 30%. Only the people who run the business can carry the 70%.</p>
{f.figure(fig_effort(), f"Where the effort goes in AI projects that deliver value, and who can carry each part.{cite('bcg_1020')}")}
<p>Canadian evidence points the same way. Statistics Canada found AI adopters were more productive than non-adopters, but much of the gap reflects firms that already had strong data, cloud, analytics and training capabilities, not AI on its own{cite('sc_ai_prod')}. AI amplifies how well a business is run. It does not replace running it.</p>
{callout('A note on the numbers', '<p>Most AI surveys over-represent large companies. In McKinsey&rsquo;s 2026 survey, for example, about a third of respondents work at firms with more than $1 billion in revenue, and smaller firms in it were far less likely to have scaled AI across the business (about one-third, against 54% of larger ones)' + cite('mck26') + '. Treat the figures as direction. The point for an SME is the pattern: value follows decisions about work, not purchases of tools.</p>', 'note')}

<h3>Six signs AI is being run as an IT project</h3>
<p>If two or more of these sound familiar, the decisions below are probably still open.</p>
{SIGNS}

<h2>Why it matters now in Canada</h2>
<p>AI use among Canadian businesses has risen fast from a low base. Statistics Canada's quarterly survey found 19.2% of businesses used AI to produce goods or deliver services in the year to the second quarter of 2026, up from 12.2% a year earlier and 6.1% in 2024; the top uses were data analytics, text analytics and chatbots{cite('sc_cbs_q2')}. In June 2026 the federal government launched <em>AI for All</em>, a national AI strategy that aims to lift business AI adoption from just over 12% to 60% by 2034, with commitments to help SMEs adopt AI, train workers and build AI literacy{cite('ai_strategy')}. Canada still has no broad AI law of its own: the earlier federal AI bill did not pass, and the new strategy is expected to shape any future legislation{cite('bm_strategy')}.</p>
<p>For an SME owner that means two things. Competitors and customers are moving, so standing still is a choice with a cost. And there is no national rulebook telling you how to run AI inside your business: existing privacy, employment and consumer law already applies, and the rest is up to you. That makes the owner's decisions more important, not less.</p>

<h2>The five decisions only the owner can make</h2>
<p>In a company of 10 to 200 people, the owner or CEO is the only person who can trade off customers, cash, risk and people at the same time. That is why these five choices sit with you, even if you take advice on every one of them.</p>
{T_DEC}
<h3>1. Where AI should change the business first</h3>
<p>Start from the business, not the tool. Which workflows cost you the most time, errors or lost sales: quoting, order entry, invoice matching, customer questions, scheduling? Pick two or three, not ten. Statistics Canada's surveys show the commonest AI uses in Canadian businesses are data and text analytics{cite('sc_cbs_q2')}, which is a reminder that many good first uses are in the back office, not on the website.</p>
<h3>2. How much to spend, and what payback you need</h3>
<p>AI costs more than the licence: set-up, integration, training, staff time and someone checking the output. Decide the year-one budget and the test a pilot must pass before it gets more money. Without that, pilots drift. {plink(3, 'Part 3')} builds the full cost and payback model.</p>
<h3>3. What risk you will accept</h3>
<p>Decide what data may go into which tools, which decisions always need a person, and what AI may say to customers. This is not abstract. In <em>Moffatt v. Air Canada</em>, British Columbia's Civil Resolution Tribunal held the airline responsible for wrong refund information its website chatbot gave a customer, and rejected the argument that the chatbot was responsible for its own words{cite('moffatt')}. If AI speaks for your business, its answers are your answers. Canada's privacy regulators have also set out what they expect from organizations using generative AI{cite('opc_ai')}.</p>
<h3>4. What changes for people</h3>
<p>Staff will ask, out loud or not, whether AI is coming for their job. Silence is an answer too, and usually the worst one. Decide which roles change, who gets trained, and what you can honestly promise, for example that time saved goes first into growth and service rather than cuts. {plink(5, 'Part 5')} and {plink(6, 'Part 6')} cover this in depth.</p>
<h3>5. Who owns each use case</h3>
<p>Every AI use case needs one named owner who answers for its results, usually the manager of the workflow, not the IT provider. Add a simple review rhythm: monthly during a pilot, quarterly after that. {plink(7, 'Part 7')} and {plink(8, 'Part 8')} show how to manage AI work and measure it.</p>
{f.figure(fig_rights(), "Who decides, who gives input and who carries out each of the five AI decisions in an SME.")}
<h3>The same decisions at different sizes</h3>
<p>A 10-person firm and a 200-person firm make the same five decisions. What changes is how formal they need to be.</p>
{T_SIZE}

<h2>The worked example: {CASE}</h2>
<p>Throughout this series we follow {CASE}, a fictional industrial distributor in Vancouver with 25 staff, about 6,000 active items and $14 million in annual sales. Its story is typical. In early 2026 the office manager bought ten chatbot licences for the office team. People used them to tidy emails. Six months and about $2,400 in subscriptions later, quote turnaround was still two days and order-entry errors had not moved.</p>
<p>The owner reset the effort with the five decisions in one afternoon:</p>
<ul>
<li><b>Where:</b> quote turnaround (lost bids to faster competitors) and order entry from emailed purchase orders (errors and re-keying).</li>
<li><b>How much:</b> up to $30,000 in year one for the two pilots, plus a separate training budget, with each pilot that that must show a 12-month payback on its own numbers before it scales.</li>
<li><b>What risk:</b> no customer pricing or personal data in consumer AI accounts; a person approves every quote and every order before it is sent; no AI answers on the website for now.</li>
<li><b>People:</b> no layoffs from the pilots; time saved goes into calling lapsed customers. Two inside-sales reps are trained first and become the team's AI champions.</li>
<li><b>Who owns it:</b> the sales manager owns the quoting pilot, the operations manager owns order entry; a 30-minute review on the first Monday of each month.</li>
</ul>
<p>Nothing in that list needed an IT decision. All of it shaped what the IT provider was then asked to do. We come back to {CASE} in every part.</p>

<h2>What to delegate and what to keep</h2>
<p>None of this means the owner should configure software. It means the owner sets the direction and the limits, and the technical work happens inside them.</p>
{T_DELEG}
<h3>Questions to put to your IT provider or AI vendor</h3>
<ul>
<li>Where is our data stored and processed, is it used to train the vendor's models, and can we turn that off?</li>
<li>Can we use our existing sign-in with multi-factor authentication, and remove access the day someone leaves?</li>
<li>What does it cost at our volume next year, not just this month, including usage charges?</li>
<li>Which of our systems does it need to connect to for the benefit to appear, and who builds that?</li>
<li>How do we see what it did: logs, history, who approved what?</li>
<li>How do we get our data out if we stop using it?</li>
</ul>
<p>A good provider will welcome these questions. Their answers belong in your one-page strategy ({plink(2, 'Part 2')}) and your AI policy ({plink(4, 'Part 4')}).</p>

{CHECK}

<h2>Your first 30 days</h2>
<ol>
<li><b>Week 1:</b> list what is already in use. Ask each team which AI tools they use, for what, and with which data. You will probably find more than you expect.</li>
<li><b>Week 2:</b> make decisions 1 and 3. Pick two or three workflows and write a one-paragraph rule on data and human checks. Share both with the team.</li>
<li><b>Week 3:</b> make decisions 2 and 5. Set a year-one budget, a payback test and an owner for each pilot.</li>
<li><b>Week 4:</b> make decision 4. Tell staff what is changing, what is not, and who will be trained first. Then brief your IT provider.</li>
</ol>
<p>Our free <a href="../digital-assessment.html">Digital Assessment</a> can help with the first decision, and the <a href="../funding.html">Funding Match</a> shows programs that may help pay for the work, such as BDC's LIFT loans for AI and productivity projects{cite('bdc_lift')}.</p>

<h2>Common questions</h2>
<h3>Only a few of us use ChatGPT or Copilot. Do we really need to decide all this?</h3>
<p>Yes, but lightly. Even casual use raises the risk decision (what data goes in) and the people decision (who may use what). A half-page rule and one conversation with the team covers it until you choose real use cases.</p>
<h3>Should we hire a chief AI officer?</h3>
<p>Rarely, at SME size. What you need is an owner who makes the five decisions, one manager per use case, and outside help for the technical work you do rarely. A dedicated AI role starts to make sense when several use cases are running and someone must keep them all working.</p>
<h3>How much of the owner's time does this take?</h3>
<p>Expect a day to make the five decisions the first time, then about two to four hours a month: the monthly review, a few approvals and talking to the team. That is far less than the time a drifting pilot wastes.</p>
<h3>Our IT provider is keen on one product. Is that a problem?</h3>
<p>Not if the product fits a workflow you chose first. Ask the questions above, compare it with one or two alternatives on our <a href="../ai-tools.html">AI Tools Landscape</a>, and decide on your use case, not on the demo.</p>

<h2>Key takeaways</h2>
<ul>
<li>AI use is widespread; profit from AI is not. The gap is decisions about work, not the choice of tool.</li>
<li>About 70% of the effort in successful AI work is people and processes, which only management can lead.</li>
<li>Five decisions belong to the owner: where, how much, what risk, what changes for people, and who owns each use case.</li>
<li>If AI speaks to your customers, its answers are your company's answers.</li>
<li>Delegate the set-up. Keep the direction, the limits and the review.</li>
</ul>
<p><b>Next:</b> {plink(2, 'Part 2, A one-page AI strategy')} turns the first decision into a page you can share with your team, with an interactive matrix for ranking AI use cases.</p>
"""

SCRIPT = """
var box=document.getElementById('ail1-check'); if(!box) return;
var PARTS=[['Part 2: A one-page AI strategy','one-page-ai-strategy-for-smes.html'],['Part 3: Budgeting for AI','budgeting-for-ai-real-cost-and-payback-for-smes.html'],
 ['Part 4: AI governance for a 20-person company','ai-governance-for-small-businesses.html'],['Part 5: Leading your people through AI change','leading-your-people-through-ai-change.html'],['Part 7: Managing people and AI agents','managing-a-hybrid-team-of-people-and-ai-agents.html']];
var NAMES=['Where','How much','What risk','People','Who owns it'];
function upd(){var v=[],n=0,s=0;for(var i=0;i<5;i++){var c=box.querySelector('input[name=d'+i+']:checked');v.push(c?+c.value:null);if(c){n++;s+=+c.value}}
 var out=document.getElementById('ail1-res');
 if(n<5){out.innerHTML='<p class="muted">'+(5-n)+' row'+(5-n===1?'':'s')+' left to answer.</p>';return}
 var lvl=s>=9?['good','Ready to lead','You have made the calls that most SMEs skip. Move on to measuring results.']:s>=5?['mid','Partly decided','Some decisions are still open; pilots may drift until they are settled.']:['bad','Not decided yet','AI is probably being used without direction. Start with decision 1.'];
 var gaps=[];for(var j=0;j<5;j++)if(v[j]<2)gaps.push(j);
 var h='<div class="ail-score '+lvl[0]+'"><span class="sv">'+s+' / 10</span><span><b>'+lvl[1]+'.</b> '+lvl[2]+'</span></div>';
 if(gaps.length){h+='<p><b>Settle next:</b></p><ul>'+gaps.map(function(j){var p=PARTS[j];return '<li>'+NAMES[j]+(v[j]===0?' (not yet)':' (discussed)')+': '+(p[1]?'<a href="'+p[1]+'">'+p[0]+'</a>':p[0])+'</li>'}).join('')+'</ul>'}
 h+='<p class="muted">For a fuller picture across six areas, take the <a href="../ai-leadership-scorecard.html">AI Leadership Readiness Scorecard</a>.</p>';
 out.innerHTML=h}
box.addEventListener('change',upd);upd();
"""
