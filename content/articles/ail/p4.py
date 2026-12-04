"""AI Leadership series, Part 4: AI governance for a 20-person company (policy, data rules, human checks, the law that already applies)."""
from ailcommon import (Fig, callout, stats, plink, cite, svg_open, txt, rect, line, C, CASE)

SLUG = "ai-governance-for-small-businesses"
TITLE = "AI Governance for a 20-Person Company: A One-Page Policy, Data Rules and Human Checks"
DESC = ("Practical AI governance for Canadian SMEs: approved tools, a traffic-light rule for data, human checks, the laws that "
        "already apply, and a free AI policy builder.")
TAGS = ["AI governance", "AI policy", "AI use policy template", "shadow AI", "PIPEDA AI", "Quebec Law 25", "Ontario AI job posting"]
READ = 10
NEEDS_ECON_JS = False

f = Fig()


def fig_lights():
    w, h = 760, 300
    s = svg_open(w, h, "A traffic-light rule for data in AI tools: green may go into approved tools, amber only into business accounts, red never without a specific approval.")
    cols = [("Green", "Public or harmless", ["Published product and price lists", "Marketing drafts, job ads", "General questions, public websites"], "Any approved AI tool", "#2e8b57", "#e6f4ec"),
            ("Amber", "Internal business information", ["Procedures, quotes, reports", "Supplier and item data", "Everyday emails and notes"], "Business AI accounts only, never personal or free ones", "#e9a23b", "#fdf2df"),
            ("Red", "Sensitive or regulated", ["Customer or staff personal data", "Health, payroll, banking details", "Passwords; clients' confidential files"], "Never, unless a named tool is approved for that purpose", "#c8553d", "#fbe9e5")]
    x0, cw, gap = 20, 233, 20
    for i, (n, sub, ex, rule, col, bg) in enumerate(cols):
        x = x0 + i * (cw + gap)
        s += rect(x, 14, cw, 272, bg, 10, f'stroke="{col}" stroke-width="1.5"')
        s += f'<circle cx="{x+28:.0f}" cy="44" r="13" fill="{col}"/>'
        s += txt(x + 50, 41, n, 17, col, weight="700") + txt(x + 50, 58, sub, 12, C["ink"])
        for k, e in enumerate(ex):
            s += txt(x + 18, 96 + k * 22, "• " + e, 11.5, C["ink"])
        s += line(x + 14, 172, x + cw - 14, 172, col, 1)
        s += txt(x + 18, 196, "May go into:", 12, C["mute"], weight="700")
        words, ln, y = rule.split(), "", 218
        for wd in words:
            if len(ln + " " + wd) > 34:
                s += txt(x + 18, y, ln.strip(), 13, C["ink"], weight="600"); y += 19; ln = ""
            ln += " " + wd
        s += txt(x + 18, y, ln.strip(), 13, C["ink"], weight="600")
    return s + "</svg>"


T_LAW = f.table(
    ["Rule", "Applies to", "What it means for AI use"],
    [["Federal privacy law (PIPEDA) and Canada's privacy regulators' principles for generative AI" + cite("opc_ai"),
      "Private-sector businesses handling personal information in commercial activity (provincial laws apply instead in Alberta, B.C. and Quebec for many activities; PIPEDA still applies to federally regulated businesses and data crossing borders, and covers employee information only at federally regulated employers)",
      "Know why you put personal information into an AI tool, limit it to what is needed, protect it, be open about it, and stay accountable for the result"],
     ["Quebec private-sector privacy law, section 12.1 (from Law 25)" + cite("qc_121"),
      "Any business making a decision about a person based exclusively on automated processing of their personal information",
      "Tell the person, no later than when you tell them the decision; on request, explain the personal information used, the reasons and main factors, and their right to have that information corrected; give them the chance to submit observations to someone who can review the decision"],
     ["Ontario Employment Standards Act, job posting rules" + cite("on_esa"),
      "Ontario employers with 25 or more employees, in publicly advertised job postings, from 1 January 2026",
      "Say in the posting if AI is used to screen, assess or select applicants"],
     ["Negligent misrepresentation and consumer protection law" + cite("moffatt"),
      "Anything AI tells customers on your behalf",
      "Its answers are treated as your answers; a wrong one can make you liable for the customer's loss (in Moffatt, a B.C. tribunal ordered damages)"],
     ["Your contracts", "Customer, supplier and confidentiality agreements",
      "Some forbid sharing client information with third parties, which can include AI services; check before using AI on client files"]],
    "Rules that already apply to AI use in a Canadian SME. General information, not legal advice; check with a lawyer for your situation.", num_cols=[], cls="prose")

T_REG = f.table(
    ["Use case", "Tool and account", "Data used (traffic light)", "Human check", "Owner", "Next review"],
    [["Quote drafting", "Business AI assistant, company accounts", "Amber: past quotes, item data", "Sales manager approves every quote", "Sales manager", "First Monday, monthly"],
     ["Order entry from emailed POs", "Document extraction add-on to the ERP", "Amber: customer POs (business contacts only)", "Order desk checks every order before release", "Operations manager", "First Monday, monthly"],
     ["Email replies and drafts", "Business AI assistant", "Green and amber only", "Sender reads before sending", "Each user", "Quarterly"]],
    f"{CASE}'s register of AI uses. One line per use case; it fits in a shared spreadsheet.", num_cols=[], cls="prose")

BUILDER = """
<section class="calc ail-pol" id="ail4-pol" aria-label="AI policy builder">
<p class="calc-t">AI policy builder: draft your one-page AI use policy</p>
<p class="calc-i">Fill in the blanks and tick what applies. The draft updates as you go; copy it into your own document and have it checked against your situation. Nothing is saved or sent.</p>
<div class="ail-pol-grid">
<div class="ail-pol-in">
<label class="ail-f">Company name<input type="text" id="pol_co" value="Coastline Supply" maxlength="80"></label>
<label class="ail-f">Person responsible for AI use<input type="text" id="pol_lead" value="the Operations Manager" maxlength="80" placeholder="Name or role, e.g. Priya Shah or the Operations Manager"></label>
<label class="ail-f">Approved AI tools (business accounts)<input type="text" id="pol_tools" value="our company AI assistant and the ERP document add-on" maxlength="160"></label>
<fieldset class="ail-f"><legend>Tick what applies</legend>
<label><input type="checkbox" id="pol_pi" checked> We handle personal information of customers or staff</label>
<label><input type="checkbox" id="pol_cust"> AI drafts or sends messages to customers</label>
<label><input type="checkbox" id="pol_bot"> AI answers customers directly (chat or email bot)</label>
<label><input type="checkbox" id="pol_qc"> We serve customers or employ staff in Quebec</label>
<label><input type="checkbox" id="pol_on"> We employ 25+ people in Ontario and may use AI in hiring</label>
<label><input type="checkbox" id="pol_client"> We hold clients' confidential files</label>
</fieldset>
</div>
<div class="ail-pol-out"><div class="ail-pol-doc" id="pol_doc" aria-live="polite"></div>
<button type="button" class="ail-btn" id="pol_copy">Copy the policy text</button><span class="ail-copied" id="pol_msg" role="status"></span></div>
</div>
</section>"""

BODY = f"""
<p class="lead">Governance sounds like something for banks and governments. In a 20-person company it is much simpler: a one-page rule on which AI tools people may use and with what data, a habit of checking AI output before it leaves the building, a short list of where AI is used, and someone who owns it. That is enough to use AI confidently instead of nervously, and it is what customers, insurers and larger clients increasingly ask about.</p>
<p>This is Part 4 of the AI Leadership series. {plink(1, 'Part 1')} made risk one of the five decisions only the owner can make; this part turns it into rules your team can follow. {plink(5, 'Part 5')} covers how to bring people along.</p>

{stats([("48%", "Canadian workers", "use AI in ways that may not fit workplace rules"),
        ("55%", "Rely on AI output", "without checking it, Canadian workers"),
        ("24%", "Canadians with AI training", "2025 survey"),
        ("57%", "Hide their AI use", "employees worldwide"),
        ("25+", "Ontario employers", "must disclose AI in hiring from 2026"),
        ("None", "Broad federal AI law", "privacy, job and consumer law still apply")])}

<h2>Why governance is a now problem, not a later one</h2>
<p>Your staff are almost certainly using AI already. In KPMG and the University of Melbourne's 2025 study, 61% of Canadian workers said they intentionally use AI at work, 48% admitted using it in ways that may not fully fit workplace guidelines, often because they were unsure what was allowed, and 55% had relied on AI output without evaluating it{cite('kpmg_ca')}. Only 24% of Canadians surveyed had received any AI training{cite('kpmg_ca')}. Worldwide, 57% of employees said they hide their use of AI from their employer{cite('kpmg_gl')}.</p>
<p>None of this is malicious. It is what happens when a useful tool arrives before the rules. The risks are concrete, though: customer or employee personal information pasted into a free tool that keeps it, a confident but wrong answer sent to a customer, a quote with an invented price, or a client's confidential file shared in breach of contract. A ban rarely works; it pushes use into personal accounts where you cannot see it. Clear rules and good approved tools work better.</p>

<h2>Five pieces of SME AI governance</h2>
<ol>
<li><b>Approved tools.</b> One or two business AI tools, set up with company accounts, multi-factor sign-in and data controls, so staff have a good option that is not a personal account.</li>
<li><b>Data rules.</b> A traffic-light rule anyone can apply in two seconds (below).</li>
<li><b>Human checks.</b> A named list of outputs that a person must check before they leave the company: quotes, prices, contract terms, customer replies, payments, anything about a person's job or credit.</li>
<li><b>Openness.</b> Tell customers when they are dealing with AI, tell job applicants where the law requires it, and tell staff what AI is used for.</li>
<li><b>A register and a review.</b> One line per AI use case, an owner for each, and a quarterly look at whether the rules still fit.</li>
</ol>

<h2>The traffic-light rule for data</h2>
<p>Most AI incidents in small firms start with the wrong data in the wrong tool. Sort information into three colours and the decision becomes easy.</p>
{f.figure(fig_lights(), "A traffic-light rule for what data may go into AI tools. Adapt the examples to your business.")}
<p>Two details matter. First, "business accounts" means accounts the company controls, where you can set data retention, see usage and remove access when someone leaves; most business plans also keep your data out of model training, but check each vendor's terms. Second, red data is not banned forever: a tool can be approved for a specific purpose, such as a payroll system's built-in AI, after you have checked where the data goes and who can see it.</p>

<h2>The rules that already apply</h2>
<p>Canada has no broad AI law: the previous federal AI bill did not pass, and the June 2026 national strategy, <em>AI for All</em>, is expected to shape future legislation{cite('bm_strategy', 'ai_strategy')}. That does not mean AI is unregulated. Privacy, employment, consumer and contract law all apply to what you do with AI.</p>
{T_LAW}
{callout('The customer-facing test', '<p>Before AI answers a customer directly, ask: would we be comfortable being held to this answer? In <em>Moffatt v. Air Canada</em>, the tribunal held the airline responsible for what its chatbot told a customer, and rejected the idea that the chatbot was a separate entity responsible for its own actions' + cite('moffatt') + '. If the answer must be right, a person checks it, or the AI only answers from approved text.</p>', 'warn')}

<h2>Write the one-page AI policy</h2>
<p>Your policy should fit on one page and be written for the people who use AI every day, not for lawyers. It needs: who is responsible, which tools are approved, the traffic-light data rule, what must be checked by a person, how to be open with customers and applicants, what to do when something goes wrong, and when the policy is reviewed. The builder below drafts one from your answers.</p>
{BUILDER}
<p>Have the draft read by whoever handles your privacy questions, and by a lawyer if you operate in Quebec, use AI in hiring or decisions about people, or hold client files under confidentiality terms. Then go through it with the team in 15 minutes: the policy only works if people know it.</p>

<h2>Keep a register of AI uses</h2>
<p>A register is a list of where AI is used, with what data, under whose responsibility. It answers the questions customers, insurers and auditors ask, and it stops shadow AI from creeping back. {CASE}'s register has three lines:</p>
{T_REG}
<p>Start the register from the stock-take in Part 1's first 30 days. Add a line whenever a new use case starts, and remove it when one is stopped.</p>

<h2>{CASE}'s governance, in practice</h2>
<p>For {CASE}, governance took one afternoon to set up and about an hour a month to run:</p>
<ul>
<li>The operations manager, who also owns the order-entry pilot, is responsible for AI use and keeps the register.</li>
<li>Two approved tools, both with company accounts and multi-factor sign-in; personal AI accounts are not to be used for company work.</li>
<li>The traffic-light rule is printed on one page and pinned in the order desk area.</li>
<li>Every quote, order, price and customer email that AI touched is checked by a person before it goes out.</li>
<li>No AI answers customers directly, for now. The question is revisited each quarter.</li>
<li>Mistakes are logged without blame in a shared sheet; the monthly review looks at them first.</li>
</ul>

<h2>Standards, if a customer asks</h2>
<p>Larger customers sometimes ask how you govern AI. For most SMEs, the policy, the register and evidence of the monthly review are a good answer. If AI becomes central to what you sell, the international management-system standard for AI, ISO/IEC 42001, is the next step; it is built to sit alongside ISO 9001, as our article on <a href="iso-iec-42001-alongside-iso-9001-adding-ai-governance.html">adding AI governance to ISO 9001</a> explains. AI tools also widen what one stolen password can reach, so put the security basics in place first; our <a href="../cyber-readiness-assessment.html">Cyber Readiness Assessment</a> checks them.</p>

<h2>Common questions</h2>
<h3>Should we just ban ChatGPT and similar tools?</h3>
<p>A ban without an alternative tends to push use into personal accounts and phones, where you cannot see it. It is safer to approve a business tool, set the data rule and train people to use it well.</p>
<h3>Do we need a lawyer to write the policy?</h3>
<p>Not to write the first version. Use the builder, then ask a lawyer to review it if you are in Quebec, use AI in hiring or in decisions about individuals, or work under client confidentiality terms.</p>
<h3>What about AI features that appear inside software we already use?</h3>
<p>Treat them like any other AI tool: check where the data goes, decide whether they are approved, and add them to the register. Many vendors switch such features on by default, so ask your IT provider to check your settings.</p>
<h3>How often should the policy change?</h3>
<p>Review it every quarter for the first year, and whenever you add a use case that touches customers, personal information or decisions about people.</p>

<h2>Key takeaways</h2>
<ul>
<li>Staff are already using AI; governance is how you make that safe rather than hidden.</li>
<li>Give people approved business tools, a traffic-light data rule and a list of outputs a person must check.</li>
<li>Canada has no broad AI law, but privacy, employment, consumer and contract law already apply to AI use.</li>
<li>Write a one-page policy, keep a one-line-per-use register, and review both every quarter.</li>
<li>If AI speaks to customers, be ready to stand behind every answer.</li>
</ul>
<p><b>Next:</b> {plink(5, 'Part 5, Leading your people through AI change')} covers the conversation most owners put off: what AI means for jobs.</p>
"""

SCRIPT = """
var box=document.getElementById('ail4-pol'); if(!box) return;
function g(id){return document.getElementById(id)}
function v(id){return (g(id).value||'').trim()}
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
var TXT='';
function build(){var co=v('pol_co')||'Our company',lead=v('pol_lead')||'the owner',tools=v('pol_tools')||'the AI tools listed by '+lead;
 var S=[];
 S.push(['Purpose','This policy explains how people at '+co+' may use artificial intelligence (AI) tools at work, so we get the benefits safely. It applies to everyone who works for us, including contractors.']);
 S.push(['Who is responsible',lead.charAt(0).toUpperCase()+lead.slice(1)+' is responsible for AI use, keeps the list of approved tools and the register of AI uses, and answers questions about this policy.']);
 S.push(['Approved tools','Use only '+tools+', with your company account. Do not use personal or free AI accounts for company work. Ask '+lead+' before trying a new AI tool or turning on an AI feature in existing software.']);
 S.push(['What data may go into AI','Green (public or harmless information): any approved tool. Amber (internal business information such as procedures, quotes and item data): approved business accounts only. Red (sensitive information such as passwords, banking details'+(g('pol_pi').checked?', personal information about customers or staff':'')+(g('pol_client').checked?', clients’ confidential files':'')+', health or payroll records): never, unless '+lead+' has approved a specific tool for that purpose.']);
 var chk='A person must check AI output before it is used for quotes, prices, contract terms, payments'+(g('pol_cust').checked?', messages to customers':'')+' and anything about a person’s job, pay or credit. You are responsible for any work you submit, whether or not AI helped.';
 S.push(['Human checks',chk]);
 var open='Tell colleagues when AI drafted a document they rely on.';
 if(g('pol_bot').checked)open+=' When AI answers customers directly, tell them they are dealing with an AI tool, use only approved information, and make it easy to reach a person.';
 if(g('pol_qc').checked)open+=' If a decision about a person is based only on automated processing, we tell them, explain on request the information and main factors used, and tell them of their right to have that information corrected, and give them the chance to submit observations to someone who can review the decision (Quebec privacy law).';
 if(g('pol_on').checked)open+=' Our public job postings in Ontario say whether AI is used to screen, assess or select applicants.';
 S.push(['Being open',open]);
 S.push(['When something goes wrong','If AI produces something wrong, or data goes where it should not, tell '+lead+' the same day. We log mistakes without blame so we can fix the cause.']);
 S.push(['Review','We keep a register of every AI use case with its tool, data, human check and owner. '+lead.charAt(0).toUpperCase()+lead.slice(1)+' reviews this policy and the register every three months.']);
 TXT=co+' – AI use policy\\n\\n'+S.map(function(x,i){return (i+1)+'. '+x[0]+'\\n'+x[1]}).join('\\n\\n');
 g('pol_doc').innerHTML='<p class="ail-pol-h">'+esc(co)+': AI use policy</p>'+S.map(function(x,i){return '<p><b>'+(i+1)+'. '+esc(x[0])+'.</b> '+esc(x[1])+'</p>'}).join('')+'<p class="ail-pol-f">Draft generated '+new Date().toLocaleDateString('en-CA')+'. General information, not legal advice.</p>';}
box.addEventListener('input',build);box.addEventListener('change',build);
g('pol_copy').addEventListener('click',function(){var m=g('pol_msg');
 if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(TXT).then(function(){m.textContent='Copied.'},function(){m.textContent='Select the text and copy it.'})}else m.textContent='Select the text and copy it.'});
build();
"""
