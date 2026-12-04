"""AI Leadership series, Part 6: AI skills by role (literacy, new part-time roles, upskill/hire/partner helper, training plan and funding)."""
from ailcommon import (Fig, callout, stats, plink, cite, C, CASE)

SLUG = "ai-skills-by-role-upskill-hire-or-partner"
TITLE = "AI Skills by Role: What Each Person Needs, and When to Upskill, Hire or Partner"
DESC = ("Which AI skills an SME needs by role, the part-time AI roles worth creating, a helper to choose between upskilling, "
        "hiring or partnering, and training funding.")
TAGS = ["AI skills", "AI training for employees", "AI literacy", "AI champion", "upskill or hire", "B.C. Employer Training Grant", "AI talent SME"]
READ = 9
NEEDS_ECON_JS = False

f = Fig()
RATE = 45
TRAIN = [("Owner and managers (4)", "Half-day: use cases, scoring, reading AI output critically, the policy", 4, 4, 600),
         ("Inside sales pilot team (5)", "Two hours of AI basics with own documents, then 4 h on the quoting tool", 5, 6, 0),
         ("Order desk pilot team (3)", "Two hours of AI basics with own documents, then 2 h on the order-entry tool", 3, 4, 0),
         ("AI champions (2, from inside sales)", "Extra: one-day course on prompting and workflow design", 2, 8, 900),
         ("Everyone else (13)", "One hour: what AI is, the traffic-light rule, how to ask for help", 13, 1, 0)]
HRS = sum(n * h for _, _, n, h, _ in TRAIN)
FEES = sum(fee for *_, fee in TRAIN)
TIME = HRS * RATE

T_ROLES = f.table(
    ["Role", "Needs to know", "Needs to be able to do", "Time to get there"],
    [["Owner or CEO", "What AI can and cannot do; the five decisions; the risks", "Choose use cases, set the payback test, lead the jobs conversation", "A day, then a few hours a month"],
     ["Managers and use-case owners", "The AI patterns; how to score use cases; how to judge output quality", "Redesign a workflow, measure a baseline, run the monthly review", "Half a day plus learning on the job"],
     ["Everyday users", "Basic AI literacy; the policy and traffic-light rule; when to check", "Ask clearly, check answers against sources, report problems", "Two hours, then practice"],
     ["AI champions", "Prompting in depth; the tools' settings; common failure modes", "Coach colleagues, collect tips, spot process problems", "A day or two, plus an hour a week"],
     ["IT provider or AI admin", "Data controls, access, integration, logging", "Set up accounts, connect systems, monitor usage and cost", "Their job; check their AI experience"]],
    "AI skills by role in an SME.", num_cols=[], cls="prose")

T_LIT = f.table(
    ["Topic", "What people learn"],
    [["What AI is good and bad at", "Drafting, extracting, summarizing and searching versus facts, arithmetic and anything it was not given"],
     ["Asking clearly", "Give context, an example and the format you want; break big tasks into steps"],
     ["Checking the answer", "Compare with the source, check numbers and names, watch for confident errors"],
     ["The data rule", "Green, amber and red information; which tools are approved (Part 4)"],
     ["When a person must decide", "Quotes, prices, contract terms, customer replies, decisions about people"],
     ["Where to get help", "The AI champion, the policy owner, the error log"]],
    "A two-hour AI literacy session for everyday users. Use your own documents as the examples.", num_cols=[], cls="prose")

T_CAP = f.table(
    ["Capability", "Usual SME answer", "Why"],
    [["Everyday AI use (drafting, summarizing, search)", "Upskill", "Everyone needs it; short training plus practice is enough"],
     ["Choosing use cases and measuring results", "Upskill managers, with an advisor at the start", "It depends on knowing your business; outside help speeds up the first round"],
     ["Prompt and workflow design for a use case", "Upskill champions", "Close to the work; improves with practice"],
     ["Connecting AI to ERP, CRM or email", "Partner", "Needed rarely and deeply technical; your IT provider or the vendor's partner"],
     ["Data clean-up and data engineering", "Partner, or hire at 100+ staff", "Big one-off efforts favour a partner; constant data work justifies a hire"],
     ["Building custom AI applications", "Partner, or hire if it is your product", "Expensive to maintain; only worth owning if it sets you apart"],
     ["AI governance and privacy", "Upskill an owner, with legal review", "Policy must fit how you work; lawyers check the edge cases"]],
    "Upskill, hire or partner: the usual answer for common AI capabilities.", num_cols=[], cls="prose")

T_PLAN = f.table(
    ["Group", "Training", "People", "Hours each", "Course fees"],
    [[g, t, str(n), str(h), f"${fee:,}"] for g, t, n, h, fee in TRAIN] +
    [("b", ["Total", f"{HRS} staff hours, about ${TIME:,} of staff time at ${RATE}/h", str(sum(n for g, _, n, _h, _f in TRAIN if not g.startswith('AI champions'))), "", f"${FEES:,}"])],
    f"{CASE}'s first-year AI training plan (illustrative).", num_cols=[2, 3, 4], cls="prose")

HELPER = """
<section class="calc ail-uhp" id="ail6-uhp" aria-label="Upskill, hire or partner helper">
<p class="calc-t">Helper: upskill, hire or partner for an AI capability?</p>
<p class="calc-i">Pick a capability you need, then rate it. The helper weighs how often you need it, how deep it is, how central it is to your business and how soon you need it. Nothing is saved or sent.</p>
<div class="presets"><span>Load example:</span><button type="button" data-uh="use" class="on">Everyday AI use</button><button type="button" data-uh="int">ERP integration</button><button type="button" data-uh="data">Ongoing data work at 150 staff</button></div>
<div class="calc-grid"><div class="calc-in">
<div class="sl"><label for="uh_f">How often you need it<span class="ail-sub">1 = once or twice a year, 5 = every day</span></label><input type="range" id="uh_f" min="1" max="5" step="1" value="5"><output id="uh_f_o"></output></div>
<div class="sl"><label for="uh_d">How deep or technical it is<span class="ail-sub">1 = anyone can learn it, 5 = specialist skills</span></label><input type="range" id="uh_d" min="1" max="5" step="1" value="2"><output id="uh_d_o"></output></div>
<div class="sl"><label for="uh_c">How central to what sets you apart<span class="ail-sub">1 = generic, 5 = core to your offer</span></label><input type="range" id="uh_c" min="1" max="5" step="1" value="2"><output id="uh_c_o"></output></div>
<div class="sl"><label for="uh_u">How soon you need it<span class="ail-sub">1 = next year, 5 = this month</span></label><input type="range" id="uh_u" min="1" max="5" step="1" value="3"><output id="uh_u_o"></output></div>
<div class="sl"><label for="uh_s">Company size<span class="ail-sub">staff</span></label><input type="range" id="uh_s" min="5" max="500" step="5" value="25"><output id="uh_s_o"></output></div>
</div><div class="calc-out" aria-live="polite">
<div class="kpi"><span class="kl">Upskill your people</span><span class="kv" id="uh_up">–</span></div>
<div class="kpi"><span class="kl">Partner (IT provider, vendor, advisor)</span><span class="kv" id="uh_pa">–</span></div>
<div class="kpi"><span class="kl">Hire</span><span class="kv" id="uh_hi">–</span></div>
<div id="uh_res" class="ail-uh-res"></div>
</div></div>
</section>"""

BODY = f"""
<p class="lead">"We don't have AI skills" is one of the commonest reasons small firms give for holding back. Usually the gap is smaller than it looks. Most of what an SME needs is basic AI literacy for everyone, sharper judgement for managers, and one or two champions who go deeper. The specialist work, such as connecting AI to your systems, is needed rarely and is usually better bought than built.</p>
<p>This is Part 6 of the AI Leadership series. {plink(5, 'Part 5')} covered bringing people with you; this part covers what they need to know, and when to upskill, hire or partner. {plink(7, 'Part 7')} then looks at managing people and AI agents together.</p>

{stats([("24%", "Canadians with AI training", "2025 survey"),
        ("4th lowest", "Canada's AI literacy", "of 47 countries"),
        ("55%", "Rely on AI output unchecked", "Canadian workers"),
        ("80%", "B.C. training grant", "of eligible costs, up to $10k per person"),
        (f"{HRS} h", f"{CASE} training", "staff hours in year one"),
        ("2", "AI champions", f"at {CASE}")])}

<h2>The skills gap, in Canada</h2>
<p>Canadian workers have had less AI training than most. In the KPMG and University of Melbourne 2025 study, only 24% of Canadians surveyed had received any AI training, Canada ranked fourth-lowest of 47 countries for AI training and literacy, and 55% said they had relied on AI output at work without evaluating it{cite('kpmg_ca')}. The federal government's June 2026 strategy, <em>AI for All</em>, puts AI literacy and skills training among its priorities{cite('ai_strategy')}. For an SME, the practical point is simple: a little training goes a long way, because the starting point is low.</p>

<h2>What each role needs</h2>
<p>Not everyone needs the same depth. Match training to what each role decides and does.</p>
{T_ROLES}
<h3>Start with AI literacy for everyone who uses it</h3>
<p>Two hours, run with your own documents rather than generic examples, covers what most users need. The most important skill is not writing clever prompts; it is checking the answer.</p>
{T_LIT}
{callout('Why checking comes first', '<p>AI tools write fluently whether they are right or wrong. A user who knows how to check a quote draft against the price list, or an extracted order against the PDF, turns AI from a risk into a time-saver. That habit is worth more than any prompt template.</p>', 'key')}

<h2>New roles, mostly part-time</h2>
<p>An SME rarely needs new full-time AI jobs. It needs a few existing people to wear new hats:</p>
<ul>
<li><b>AI lead</b> (often the owner or operations manager): owns the policy and the register (Part 4), chairs the monthly review.</li>
<li><b>Use-case owner</b> (the manager of each workflow): owns the baseline, the results and the decision to stop, fix or scale (Parts 3 and 8).</li>
<li><b>AI champion</b> (one or two per team): helps colleagues, collects tips and problems (Part 5).</li>
<li><b>AI admin</b> (often the IT provider): accounts, data settings, integrations, usage and cost reports.</li>
</ul>
<p>Write each hat into the person's job description and give it time. A role nobody has time for is not a role.</p>

<h2>Upskill, hire or partner?</h2>
<p>For each capability, ask four questions: how often you need it, how deep it is, how central it is to what makes you different, and how soon you need it. Frequent, learnable skills are for upskilling. Rare, deep, technical work is for partners. Hiring makes sense when the work is constant, deep and central, which at SME size usually means 100 staff or more, or AI being part of what you sell.</p>
{T_CAP}
{HELPER}
<p>Partners need managing too. Ask a prospective partner what they have done for firms like yours, who will do the work, how they will hand it over, and who owns what they build. Our <a href="../ai-tools.html">AI Tools Landscape</a> helps you compare products before you choose an implementer.</p>
<h3>If you do hire</h3>
<p>Hire for judgement and the ability to explain, not just for tool names that will change next year. And check your own hiring process: in Ontario, employers with 25 or more employees must say in public job postings whether AI is used to screen, assess or select applicants, since 1 January 2026{cite('on_esa')}.</p>

<h2>{CASE}'s training plan</h2>
<p>{CASE} trained by role, starting with the people in the two pilots.</p>
{T_PLAN}
<p>The biggest cost is staff time, not fees. That is why practice time belongs in the budget (Part 3) and why training runs in short sessions close to the real work.</p>

<h2>Paying for training</h2>
<p>Several programs help with training costs. In British Columbia, for example, the B.C. Employer Training Grant reimburses 80% of eligible training costs, up to $10,000 per participant and $300,000 per employer per fiscal year, subject to funding and priority ranking{cite('bc_etg')}. Other provinces run similar programs. Our <a href="../funding.html">Funding Match</a> shows the programs you may qualify for; check each program's current rules before you book training. For free starting points, see our <a href="../courses.html">free courses</a>.</p>

<h2>Common questions</h2>
<h3>Should everyone get the same AI training?</h3>
<p>Everyone who uses AI should get the same two-hour basics, so the rules and habits are shared. After that, train by role: managers on choosing and measuring, champions on depth, users on their specific tools.</p>
<h3>Are online AI certificates worth it?</h3>
<p>Some are useful for champions and managers. Look for courses with hands-on practice on realistic work, and judge success by whether people use AI better in their jobs, not by the certificate.</p>
<h3>How do we keep skills current when tools change so fast?</h3>
<p>Teach habits that last (asking clearly, checking, the data rule) rather than one tool's buttons, and keep the weekly five-minute AI slot from Part 5 so new tips spread.</p>
<h3>Can our IT provider be our AI partner?</h3>
<p>Often, for accounts, security and integrations. Ask about their AI experience specifically; designing workflows and measuring business results may need a different kind of help.</p>

<h2>Key takeaways</h2>
<ul>
<li>Canadian workers have had little AI training, so short, practical training pays off quickly.</li>
<li>Train by role: literacy for everyone, judgement for managers, depth for champions.</li>
<li>The most valuable skill is checking AI output, not writing clever prompts.</li>
<li>Create part-time hats (AI lead, use-case owner, champion, admin) and give them time.</li>
<li>Upskill for frequent, learnable skills; partner for rare, deep technical work; hire only when the work is constant, deep and central.</li>
</ul>
<p><b>Next:</b> {plink(7, 'Part 7, Managing a hybrid team of people and AI agents')} covers how much to let AI do on its own, and how to supervise it.</p>
"""

SCRIPT = """
var box=document.getElementById('ail6-uhp'); if(!box) return;
var P={use:{uh_f:5,uh_d:1,uh_c:2,uh_u:3,uh_s:25},int:{uh_f:1,uh_d:5,uh_c:2,uh_u:4,uh_s:25},data:{uh_f:5,uh_d:4,uh_c:4,uh_u:3,uh_s:150}};
function val(i){return +document.getElementById(i).value}
function out(){['uh_f','uh_d','uh_c','uh_u'].forEach(function(i){document.getElementById(i+'_o').textContent=val(i)+' / 5'});document.getElementById('uh_s_o').textContent=val('uh_s')+' staff'}
function upd(){out();var F=val('uh_f'),D=val('uh_d'),Cc=val('uh_c'),U=val('uh_u'),S=val('uh_s');
 var up=2*F-1.6*D+0.5*Cc-0.6*U+5;
 var pa=2.2*D-1.4*F-0.8*Cc+0.8*U+3;
 var hi=1.2*F+1.2*D+1.6*Cc+(S>=100?3:S>=50?1:-2)-8;if(F<4||D<3)hi-=8;
 var sc=[up,pa,hi],mx=Math.max.apply(null,sc),names=['Upskill','Partner','Hire'],best=sc.indexOf(mx);
 function lab(x,i){return i===best?'Best fit':x>=mx-2?'Possible':'Less suited'}
 [['uh_up',up],['uh_pa',pa],['uh_hi',hi]].forEach(function(p,i){var e=document.getElementById(p[0]);e.textContent=lab(p[1],i);e.parentElement.classList.remove('good','bad');if(i===best)e.parentElement.classList.add('good');else if(p[1]<mx-2)e.parentElement.classList.add('bad')});
 var k=best,why=[];
 if(k===0){why.push(F>=4?'you need it often':'it is learnable');if(D<=2)why.push('it is not deeply technical');why.push('training plus practice time will cover it')}
 if(k===1){why.push(D>=4?'it needs specialist skills':'it is needed occasionally');if(F<=2)why.push('you need it rarely, so a hire would be idle');why.push('agree a handover so you are not dependent')}
 if(k===2){why.push('you need it often and it is specialist work');if(Cc>=4)why.push('it is central to what sets you apart');if(S<100)why.push('check the budget: at your size a part-time contractor may be enough')}
 document.getElementById('uh_res').innerHTML='<p><b>'+names[k]+'</b>, because '+why.join(', ')+'.</p><p class="muted">A rule of thumb, not a decision; mixed answers often mean partner first, then upskill as you learn.</p>'}
box.querySelectorAll('input[type=range]').forEach(function(e){e.addEventListener('input',function(){box.querySelectorAll('[data-uh]').forEach(function(b){b.classList.remove('on')});upd()})});
box.querySelectorAll('[data-uh]').forEach(function(b){b.addEventListener('click',function(){var p=P[b.dataset.uh];Object.keys(p).forEach(function(k){document.getElementById(k).value=p[k]});box.querySelectorAll('[data-uh]').forEach(function(x){x.classList.toggle('on',x===b)});upd()})});
upd();
"""
