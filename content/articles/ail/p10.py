"""AI Leadership series, Part 10 (optional extra): responsible AI and customer trust (Moffatt v. Air Canada, Canadian rules
in 2026, five commitments, disclosure, when AI gets it wrong, interactive customer-facing AI risk check)."""
from ailcommon import (Fig, callout, stats, plink, cite, C, CASE)

SLUG = "responsible-ai-and-customer-trust-for-smes"
TITLE = "Responsible AI and Customer Trust: Disclosure, Errors and Liability for SMEs"
DESC = ("What customers expect when an SME uses AI, the lessons of Moffatt v. Air Canada, when to tell people AI is "
        "involved, and a free customer-facing AI risk check.")
TAGS = ["responsible AI", "AI customer trust", "AI disclosure", "Moffatt v Air Canada", "AI chatbot liability", "AI transparency Canada", "AI incident"]
READ = 12
DATE = "2026-12-04"
CHECKED = "4 December 2026"
NEEDS_ECON_JS = False

f = Fig()

T_MOFF = f.table(
    ["What happened", "What the tribunal found"],
    [["After his grandmother died in November 2022, Jake Moffatt asked Air Canada's website chatbot about bereavement fares.", "The chatbot said he could submit his ticket for a reduced fare within 90 days of it being issued, even after travel."],
     ["Air Canada's own bereavement page said the policy did not apply to requests made after travel.", "He did not have to check one part of the website against another; relying on the chatbot was reasonable."],
     ["Air Canada argued, in effect, that the chatbot was responsible for its own actions.", "The tribunal called that \"a remarkable submission\": the chatbot is part of Air Canada's website, and Air Canada is responsible for all of it."],
     ["The claim was for the fare difference.", "Air Canada did not take reasonable care that its chatbot was accurate. It was ordered to pay $812.02: $650.88 in damages, $36.14 in interest and $125 in fees."]],
    "Moffatt v. Air Canada, 2024 BCCRT 149, in brief.", num_cols=[], cls="prose")

T_RULES = f.table(
    ["Rule", "What it means for an SME using AI"],
    [["Privacy law (PIPEDA, and provincial laws in Quebec, B.C. and Alberta)", "Generative AI does not sit outside privacy law: purpose, consent, accuracy, safeguards and openness all still apply"],
     ["Quebec, s. 12.1 of the private-sector privacy act", "If a decision about a person is based exclusively on automated processing of their personal information, tell them, explain on request the information and main factors used, and let them put their case to a staff member who can review it"],
     ["Ontario Employment Standards Act (from 1 January 2026)", "Publicly advertised job postings must say if AI is used to screen, assess or select applicants (employers with 25 or more employees)"],
     ["Competition Act", "Claims about your AI, and what your chatbot says about prices, terms and policies, must not be false or misleading; a label does not fix an inaccurate claim"],
     ["Contract and negligence law", "You are responsible for what your AI tells customers, as Moffatt shows"],
     ["Voluntary Code of Conduct on generative AI (2023)", "Not binding, but a useful checklist of six outcomes: accountability, safety, fairness and equity, transparency, human oversight and monitoring, validity and robustness"]],
    "The rules that already apply to AI in a Canadian SME, December 2026. A summary, not legal advice.", num_cols=[], cls="prose")

T_COMMIT = f.table(
    ["Commitment", "What it looks like in a small business", "Code outcome it serves"],
    [["1. Be honest about AI", "Tell people when they are dealing with AI, and do not claim more for it than it does", "Transparency"],
     ["2. Keep a person accountable and reachable", "A named owner for every customer-facing use; an easy route to a human", "Accountability; human oversight"],
     ["3. Check what matters", "A person checks prices, terms, commitments and anything about an individual; the AI answers from approved content", "Validity and robustness; safety"],
     ["4. Protect their data", "Business accounts, vendor terms that keep data out of training (Part 9), only the data the task needs", "Safety; accountability"],
     ["5. Fix mistakes fast and fairly", "Log errors, correct the customer, honour reasonable reliance, fix the source", "Monitoring; fairness and equity"]],
    "Five commitments that make AI trustworthy in a small business, mapped to the outcomes in Canada's voluntary code.", num_cols=[], cls="prose")

T_DISC = f.table(
    ["Situation", "Tell people?", "Example wording"],
    [["Chatbot or AI assistant on your website", "Yes, at the start (good practice)", "\"You're chatting with Coastline's AI assistant. It can make mistakes; a person confirms prices and orders.\""],
     ["Phone or voice AI", "Yes, at the start (good practice)", "\"This is Coastline's automated assistant. Say 'agent' at any time to reach a person.\""],
     ["Decision about a person based only on automated processing", "Yes; required in Quebec (s. 12.1)", "\"This decision was made automatically. You can ask how, and ask a person to review it.\""],
     ["Job posting that uses AI to screen applicants", "Yes; required in Ontario for employers with 25+ staff", "\"We use AI tools to help screen applications.\""],
     ["Email or quote drafted with AI and checked by a person", "Usually no; the person who sends it owns it", "Optional: \"Prepared with the help of AI tools and reviewed by our team.\""],
     ["Realistic AI-generated images or video in marketing", "Yes, where people could be misled", "\"Image created with AI.\""]],
    "When to tell people AI is involved. \"Good practice\" means not a legal requirement in most of Canada today.", num_cols=[], cls="prose")

Q = [("q0", "Does its output reach customers or the public without a person checking it first?", ""),
     ("q1", "Can it state prices, terms, refunds or delivery dates?", ""),
     ("q2", "Does it make or recommend decisions about an individual?", "For example credit terms, hiring, discipline or individual pricing"),
     ("q3", "Does it use personal information?", "Names, contact details, order history, anything about a person"),
     ("q4", "Is it limited to your approved content?", "Your catalogue, price list and published policies, not the model's general knowledge"),
     ("q5", "Do people know when they are dealing with AI?", ""),
     ("q6", "Can a customer reach a person easily?", ""),
     ("q7", "Do you log errors and complaints and review them at least monthly?", "")]

CHECK = """
<section class="calc ail-rc" id="ail10-rc" aria-label="Customer-facing AI risk check">
<p class="calc-t">Risk check: how risky is this customer-facing AI use?</p>
<p class="calc-i">Answer eight questions about one AI use that customers, applicants or the public will see. The check gives a risk level and the controls to put in place first. It is a planning aid, not legal advice. Nothing is saved or sent.</p>
<div class="presets"><span>Load example:</span><button type="button" data-rc="a" class="on">Website assistant, first idea</button><button type="button" data-rc="b">Website assistant, as launched</button><button type="button" data-rc="c">Quote drafting, checked by a person</button></div>
<div class="ail-rows">""" + "".join(
    f'<fieldset class="ail-row"><legend>{t}' + (f'<span>{s}</span>' if s else '') + '</legend>'
    f'<label><input type="radio" name="{k}" value="1"> Yes</label><label><input type="radio" name="{k}" value="0"> No</label></fieldset>'
    for k, t, s in Q) + """</div>
<div class="ail-res" id="rc_res" aria-live="polite"></div>
</section>"""

BODY = f"""
<p class="lead">The first time many customers meet a small business's AI is when it answers their question, drafts their quote or decides something about them. If it gets that wrong, they do not blame the software. They blame you. Responsible AI in an SME is not an ethics committee. It is a handful of habits that keep customers' trust: be honest about AI, keep a person accountable, check what matters, protect their data and fix mistakes quickly.</p>
<p>This is Part 10 of the AI Leadership series, the second optional extra part. It builds on the rules in {plink(4, 'Part 4')}, the human checkpoints in {plink(7, 'Part 7')} and the vendor terms in {plink(9, 'Part 9')}.</p>

{stats([("34%", "Canadians willing to trust AI", "2025 survey"),
        ("75%", "Canadians who say AI regulation is needed", "same survey"),
        ("$812", "Moffatt v. Air Canada", "chatbot error, small claim, big lesson"),
        ("0", "\"AI exceptions\"", "to the Competition Act, says the Bureau"),
        ("6", "Outcomes", "in Canada's voluntary AI code"),
        ("5", "Commitments", "for a trustworthy small business")])}

<h2>Trust is the thing at risk</h2>
<p>Canadians are wary of AI. In the 2025 KPMG and University of Melbourne study, only 34% of Canadians surveyed were willing to trust AI and 75% believed AI regulation is needed; Canada ranked 42nd of 47 countries on trust in AI systems{cite('kpmg_ca_trust')}. Your customers bring that wariness with them. One confident wrong answer, one quote with an invented discount, one unexplained decision can undo years of goodwill. The good news is the reverse also holds: a business that is open about its AI and fixes mistakes well can turn caution into confidence.</p>

<h2>The case every owner should know: Moffatt v. Air Canada</h2>
<p>In February 2024, British Columbia's Civil Resolution Tribunal decided a small claim about an airline chatbot. The amount was small; the lesson was not{cite('moffatt')}.</p>
{T_MOFF}
<p>It is a small-claims tribunal decision, so it does not bind courts, but it is widely cited and its reasoning is plain. Three lessons follow for any SME. <b>You own what your AI says.</b> A chatbot, an AI-written email and a static web page are all your statements. <b>Customers may rely on it.</b> They do not have to cross-check your AI against your policy pages. <b>Reasonable care means testing.</b> If your AI can state policies or prices, you need to check that it states them correctly, and keep checking.</p>

<h2>The rules that already apply</h2>
<p>Canada has no general AI law. The proposed Artificial Intelligence and Data Act died in January 2025, and the national AI strategy launched in June 2026 relies on existing and updated laws rather than a new AI statute{cite('bm_strategy', 'mt_c36')}. That does not leave AI unregulated. Canada's privacy regulators have said generative AI does not sit outside current law, and that organizations using it must comply with the privacy rules that already apply{cite('opc_genai')}.</p>
{T_RULES}
<p>Sources for the table: Quebec's automated-decision rule{cite('qc_121')}, Ontario's job-posting rule{cite('on_esa')}, the Competition Bureau's position on AI claims and chatbot answers{cite('blg_cb')} and the voluntary code{cite('ised_code')}. More may come. Innovation, Science and Economic Development Canada consulted from July to September 2026 on AI transparency, including disclosure of AI-generated content, AI interactions and AI incidents{cite('blg_cb')}. Building the habits now costs little and keeps you ahead of whatever follows.</p>

<h2>Five commitments for a trustworthy small business</h2>
<p>Canada's 2023 voluntary code on generative AI is aimed at the firms that build and run advanced systems, but its six outcomes make a good checklist for any business that uses AI{cite('ised_code')}. Translated for an SME, they come down to five commitments you can write into your AI policy from {plink(4, 'Part 4')} and put on your website.</p>
{T_COMMIT}

<h2>When to tell people AI is involved</h2>
<p>The simple rule: tell people when they are dealing directly with AI, or when AI decides something about them. You do not need to label every email a person drafted with AI help and then checked; the person who sends it owns it.</p>
{T_DISC}
{callout('Labels are not a shield', '<p>The Competition Bureau has said a label alone may not be enough: "AI-generated" or "may contain errors" does not cure an inaccurate or misleading claim' + cite("blg_cb") + '. Disclosure tells people what they are dealing with. Checking what the AI says is still your job.</p>', 'warn')}

<h2>When AI gets it wrong</h2>
<p>It will. Plan the response before it happens, using the error log from {plink(5, 'Part 5')}:</p>
<ol>
<li><b>Stop the harm.</b> Pause the feature or the answer type if the same error could repeat.</li>
<li><b>Put it right with the customer.</b> Correct the information quickly and personally. Where the customer reasonably relied on what your AI said, honouring it is often cheaper than arguing, and Moffatt suggests you may have to.</li>
<li><b>Find the cause.</b> Was it a wrong source document, a missing rule, a gap in human review or a model limitation?</li>
<li><b>Fix the source, not just the answer.</b> Update the content the AI draws on, the prompt or the checkpoint.</li>
<li><b>Record it,</b> and review the log monthly with the KPI card from {plink(8, 'Part 8')}.</li>
</ol>
<p>If the error exposed personal information, privacy law applies. Under PIPEDA, a breach of security safeguards that creates a real risk of significant harm must be reported to the Privacy Commissioner and the affected people must be told; every breach must be recorded, whatever the risk{cite('opc_breach')}.</p>

<h2>Fairness when AI touches decisions about people</h2>
<p>The highest-risk uses are those that decide something about a person: who gets credit terms, which applicant gets an interview, who is flagged for review. For an SME the safest rule is that AI may help prepare such decisions, but a person makes them and can explain them. Test any tool used this way: compare its recommendations across groups of customers or applicants, and look for patterns you could not justify. If a decision is fully automated and uses personal information about someone in Quebec, s. 12.1 applies.</p>

<h2>{CASE} adds a website assistant</h2>
<p>With quote drafting scaled and order entry moving to its new tool, {CASE}'s sales manager proposed a website assistant to answer product and order-status questions out of hours. The first idea was a general chatbot that could answer anything, including prices and delivery dates, with no human hand-off. Run through the risk check below, it scored high.</p>
<p>The version {CASE} launched kept the useful part and removed most of the risk. It answers only from the catalogue, list prices and published policies; it can look up order status but cannot change orders or promise dates; it tells customers at the start that they are talking to an AI assistant; it offers "talk to a person" on every screen and hands over automatically for refunds, discounts or complaints; and every conversation where a customer asks for a person is reviewed weekly. The policy also says that if the assistant gives a reasonable but wrong answer, {CASE} honours it and fixes the source the same day.</p>
{CHECK}

<h2>Common questions</h2>
<h3>Do we have to tell customers we use AI at all?</h3>
<p>Not in general. Tell them when they deal directly with AI, when AI makes a decision about them, and where a specific rule applies, such as Quebec's automated-decision rule or Ontario's job-posting rule. Many firms also publish a short statement of how they use AI; it is a cheap way to build trust.</p>
<h3>Can we put "AI may make mistakes" in our terms and stop there?</h3>
<p>It helps set expectations, but it will not make an inaccurate answer accurate, and the Competition Bureau has warned that labels alone may not be enough. Combine disclosure with checks.</p>
<h3>Who should own customer-facing AI in a small firm?</h3>
<p>The manager who owns the customer relationship it touches, such as sales or customer service, with the operations manager or AI lead from Part 4 checking it against the policy.</p>
<h3>What about AI-generated reviews or testimonials?</h3>
<p>Do not publish them as if real customers wrote them. Invented reviews are misleading whether a person or an AI writes them.</p>

<h2>Key takeaways</h2>
<ul>
<li>You are responsible for what your AI tells customers; Moffatt v. Air Canada makes that concrete.</li>
<li>Canada has no general AI law, but privacy, competition, employment, contract and negligence law all apply now.</li>
<li>Tell people when they deal directly with AI or when it decides something about them.</li>
<li>Check what matters: prices, terms, commitments and decisions about people.</li>
<li>Plan for errors: stop, put it right, fix the source and record it.</li>
</ul>
<p><b>Next:</b> {plink(11, 'Part 11')} pulls the series together: how to move from a few pilots to AI built into how the business runs.</p>
"""

SCRIPT = """
var box=document.getElementById('ail10-rc'); if(!box) return;
var P={a:[1,1,0,1,0,0,0,0],b:[1,1,0,1,1,1,1,1],c:[0,1,0,1,1,1,1,1]};
var C={q0:'Add a person to check anything that commits the business, or limit the AI to information only.',
 q1:'Take prices and terms from your system of record, not the model&rsquo;s memory; hand refunds, discounts and delivery promises to a person; test answers monthly against your published policies.',
 q2:'Keep a person as the decision-maker who can explain the decision; test recommendations for patterns you could not justify. In Quebec, a decision based only on automated processing of personal information must be disclosed, explained on request and open to review by a person (s. 12.1).',
 q3:'Check the vendor&rsquo;s data terms (Part 9) and use only the personal information the task needs. A breach that creates a real risk of significant harm must be reported to the Privacy Commissioner and the people affected.',
 q4n:'Ground the AI on your approved content (catalogue, price list, policies) and have it decline questions outside it.',
 q5n:'Tell people at the start that they are dealing with AI, in plain words.',
 q6n:'Add a visible route to a person, and hand over automatically when the customer asks or the AI is unsure.',
 q7n:'Log errors and complaints, and review them monthly with the use case&rsquo;s KPI card (Part 8).'};
function val(k){var e=box.querySelector('input[name='+k+']:checked');return e?+e.value:null}
function set(a){for(var i=0;i<8;i++){box.querySelectorAll('input[name=q'+i+']').forEach(function(e){e.checked=(+e.value===a[i])})}calc()}
function calc(){var v=[];for(var i=0;i<8;i++)v.push(val('q'+i));var out=document.getElementById('rc_res');
 var miss=v.filter(function(x){return x===null}).length;if(miss){out.innerHTML='<p class="muted">Answer all eight questions to see the risk level ('+miss+' to go).</p>';return}
 var s=(v[0]?3:0)+(v[1]?(v[0]?3:1):0)+(v[2]?3:0)+(v[3]?2:0)+(v[4]?0:2)+(v[5]?0:2)+(v[6]?0:2)+(v[7]?0:1);
 var t=s>=9?['bad','High']:(s>=5||v[2])?['mid','Medium']:['good','Low'];
 var msg={High:'Do not launch this version. Put the controls below in place first, starting with the top two.',Medium:'Launch with the controls below, a named owner and a monthly review.',Low:'Proceed with normal checks: keep the error log and review it monthly.'}[t[1]];
 var L=[];if(v[0])L.push(C.q0);if(v[1])L.push(C.q1);if(v[2])L.push(C.q2);if(v[3])L.push(C.q3);if(!v[4])L.push(C.q4n);if(!v[5])L.push(C.q5n);if(!v[6])L.push(C.q6n);if(!v[7])L.push(C.q7n);
 out.innerHTML='<div class="ail-score '+t[0]+'"><span class="sv">'+t[1]+'</span><span>Risk score '+s+' of 18. '+msg+'</span></div>'+(L.length?'<div class="ail-uh-res"><p><b>Controls to put in place</b></p><ul><li>'+L.join('</li><li>')+'</li></ul></div>':'')}
box.addEventListener('change',function(e){if(e.target.type==='radio'){box.querySelectorAll('[data-rc]').forEach(function(b){b.classList.remove('on')});calc()}});
box.querySelectorAll('[data-rc]').forEach(function(b){b.addEventListener('click',function(){box.querySelectorAll('[data-rc]').forEach(function(x){x.classList.toggle('on',x===b)});set(P[b.dataset.rc])})});
set(P.a);
"""
