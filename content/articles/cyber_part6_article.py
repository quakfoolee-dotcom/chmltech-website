"""Cybersecurity series, Part 6: a one-page incident response plan (draft, V5.89).

What the Cyber Centre says a plan needs, the first hours as seven steps (Figure 1), roles, decisions to make in advance,
privacy breach reporting by jurisdiction (PIPEDA, Alberta, B.C., Quebec), a 30-minute tabletop exercise, and a plan builder
that prints a one-page plan (assets/js/cyber6.js).

Usage: python3 content/articles/cyber_part6_article.py
       python3 content/gen/add_article.py one-page-cyber-incident-response-plan-for-small-businesses
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import feed_articles as F
import cyber_common as C

NAVY, BLUE, GREEN, GREEND, ORANGE, RED = F.NAVY, F.BLUE, F.GREEN, F.GREEND, F.ORANGE, F.RED
MUTED, LINE, PALE, GREENF, ORANGEF = F.MUTED, F.LINE, F.PALE, F.GREENF, F.ORANGEF
svg, fig, txt, box, arrow, DEFS = F.svg, F.fig, F.txt, F.box, F.arrow, F.DEFS

SLUG = C.SLUGS[6]
DATE = "2026-11-30"
JS = '<script src="../assets/js/cyber6.js" defer></script>'
FIELDS = [("lead", "Incident lead (decides)", "Name and mobile"), ("deputy", "Back-up lead", "Name and mobile"),
          ("it", "IT provider or incident response firm", "Company, 24/7 number"), ("ins", "Insurer claims or breach hotline", "Policy number, hotline"),
          ("bank", "Bank fraud line", "Number from the back of your card or your account manager"), ("law", "Lawyer (privacy and breach)", "Name and number"),
          ("comms", "Who speaks to customers and media", "Name"), ("sys", "Our most important systems, in restore order", "e.g. ERP, email, file share"),
          ("bak", "Where the offline or immutable backup is, and who can restore it", "Location, name")]


def fig_steps():
    """The first hours as seven steps in two rows, joined by right-angle arrows."""
    s = DEFS
    st = [("1 Report", ["Staff tell the lead", "at once; no blame"], BLUE), ("2 Isolate", ["Unplug affected devices", "from the network;", "do not wipe them"], RED),
          ("3 Call", ["IT or response firm,", "insurer hotline,", "bank if money moved"], ORANGE), ("4 Assess", ["What is affected?", "Personal information?", "Still spreading?"], BLUE),
          ("5 Recover", ["Clean rebuild, restore", "from the offline copy,", "reset passwords"], GREEND), ("6 Report", ["Cyber Centre, police,", "Anti-Fraud Centre,", "privacy regulator"], ORANGE),
          ("7 Learn", ["Short review within", "two weeks; fix the", "cause; update the plan"], GREEND)]
    w, h, gap = 176, 96, 30
    pos = [(10 + i * (w + gap), 12) for i in range(4)] + [(10 + (2 - i) * (w + gap) + (w + gap) / 2, 150) for i in range(3)]
    for (t, ln, c), (x, y) in zip(st, pos):
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="#fff" stroke="{c}" stroke-width="1.6"/>'
        s += txt(x + w / 2, y + 22, t, "middle", c, 14, True)
        for j, l in enumerate(ln): s += txt(x + w / 2, y + 44 + j * 16, l, "middle", NAVY, 12)
    for i in range(3):
        x1 = pos[i][0] + w; s += arrow(x1, 60, x1 + gap - 3, 60)
    # 4 -> 5: down from step 4's bottom, then left into step 5's right face
    x4 = pos[3][0] + w / 2; x5r = pos[4][0] + w
    s += f'<path d="M{x4},{12 + h} V198 H{x5r + 3}" fill="none" stroke="{NAVY}" stroke-width="1.6" stroke-linejoin="round" marker-end="url(#ah)"/>'
    for i in (4, 5):
        x1 = pos[i][0]; s += arrow(x1, 198, x1 - gap + 3, 198)
    return svg("The first hours of a cyber incident in seven steps. 1 Report: staff tell the incident lead at once, with no blame. "
               "2 Isolate: unplug affected devices from the network, but do not wipe them. 3 Call: the IT provider or response firm, "
               "the insurer's hotline, and the bank if money moved. 4 Assess: what is affected, whether personal information is "
               "involved, and whether it is still spreading. 5 Recover: clean rebuild, restore from the offline copy, reset "
               "passwords. 6 Report: Cyber Centre, police, Canadian Anti-Fraud Centre and, where required, the privacy regulator. "
               "7 Learn: a short review within two weeks, fix the cause and update the plan.", 844, 258, s, 680)


def body():
    fields = "".join(f'<div class="field cy6-f"><label for="cy6-{k}">{l}</label><input id="cy6-{k}" data-k="{k}" placeholder="{p}" autocomplete="off"></div>' for k, l, p in FIELDS)
    priv = [("Federal (PIPEDA): most provinces and territories, and federally regulated businesses",
             "Report to the Privacy Commissioner of Canada and notify affected people as soon as feasible when a breach creates a real risk of significant harm; keep a record of every breach for 24 months.", C.cite("opc")),
            ("Alberta (PIPA)", "Report to the Information and Privacy Commissioner of Alberta without unreasonable delay when there is a real risk of significant harm; the Commissioner can require you to notify the people affected.", C.cite("bdp") + C.cite("mcc26")),
            ("British Columbia (PIPA)", "No mandatory breach notification for private organizations; the B.C. Commissioner encourages voluntary reporting and notifying people when there is a risk of significant harm. The federal law can still apply to a B.C. business, for example to personal information that crosses provincial or national borders; ask your lawyer.", C.cite("mcc26") + C.cite("bdp")),
            ("Quebec (private sector act, as amended by Law 25)", "Promptly notify the Commission d&rsquo;acc&egrave;s &agrave; l&rsquo;information and the people affected when a confidentiality incident presents a risk of serious injury; keep a register of all confidentiality incidents.", C.cite("bdp") + C.cite("mcc26"))]
    priv_rows = "".join(f'<tr><td>{a}</td><td>{b}{c}</td></tr>' for a, b, c in priv)
    return f"""{F.CSS}<link rel="stylesheet" href="../assets/css/cyber.css">
<p>When ransomware locks the server or money goes to a fraudster, the first hours decide how bad it gets. People who have agreed in advance who decides, who to call and what not to touch recover faster and spend less. This part turns that into a plan that fits on one page, with a builder that prints your own. It is control 1 of the Cyber Centre&rsquo;s baseline controls, which asks for a written plan, named people and an up-to-date printed copy.{C.cite("base")}</p>

<h2>Why one page</h2>
<p>A Statistics Canada survey quoted by the Cyber Centre found that 87% of Canadian businesses had no written policy to manage or report cyber security incidents (data for 2017).{C.cite("irpsme")} A 40-page plan nobody has read does not help. One page that names people, phone numbers and the first decisions, printed and kept where people can find it, does. During an attack your files, contact lists and even email may be locked, so the plan has to work on paper.</p>

<h2>What the plan needs</h2>
<p>The Cyber Centre&rsquo;s guidance on incident response plans says to start by identifying the information and systems that matter most, to name the people who respond and their back-ups, to set out a communications plan with one central point of contact for staff to report problems, and to train people on the plan.{C.cite("irp")} For a small business that comes down to five things:</p>
<ol>
<li><strong>Who decides.</strong> One incident lead and a back-up, with authority to shut systems down and spend money on outside help.</li>
<li><strong>Who to call.</strong> IT provider or incident response firm, the insurer&rsquo;s hotline, the bank&rsquo;s fraud line and a lawyer, with numbers on paper.</li>
<li><strong>What matters most.</strong> The systems to protect and restore first, and where the offline or immutable backup is (see {C.series_link(3)}).</li>
<li><strong>The first steps.</strong> Figure 1, below.</li>
<li><strong>Who must be told.</strong> Staff, customers, suppliers, authorities and, if personal information is involved, possibly the privacy regulator and the people affected.</li>
</ol>

<h2>The first hours in seven steps</h2>
{fig(fig_steps(), 1, "The first hours of an incident. Steps 2 and 3 are the ones people get wrong under pressure: isolate without wiping, and call before trying fixes.")}
<p>Three rules that save the most trouble:</p>
<ul>
<li><strong>Disconnect, do not destroy.</strong> Unplug the network cable or turn off Wi-Fi on affected machines, but leave them switched on and do not wipe or rebuild them before the evidence is saved. It shows how the attacker got in, which you need to stop them coming back and may need for insurance and reporting.</li>
<li><strong>If you have cyber insurance, call the hotline early.</strong> Many policies expect you to use the insurer&rsquo;s response firms and lawyers, and may not pay for work arranged without them. Check your policy now, not during the incident (see Part&nbsp;7).</li>
<li><strong>Assume email is watched.</strong> If an attacker may be in your systems, coordinate by phone or a separate channel, not by company email.</li>
</ul>

<h2>Decide these in advance</h2>
<p class="oee-cap">Table 1. Decisions to make before an incident</p>
<table>
<tr><th>Decision</th><th>Why decide now</th></tr>
<tr><td class="nw">Who can shut systems down</td><td>Hesitation lets ransomware spread. Name the person and say they will not be blamed for a false alarm.</td></tr>
<tr><td class="nw">Spending limit for outside help</td><td>An incident response firm may want a retainer or a purchase order before starting.</td></tr>
<tr><td class="nw">Our position on ransom demands</td><td>Paying does not guarantee recovery and the attacker may come back for more.{C.cite("rto")} Agree that any decision is taken only with legal advice and the insurer.</td></tr>
<tr><td class="nw">Who talks to customers and media</td><td>One voice, with facts checked; staff refer questions to that person.</td></tr>
<tr><td class="nw">How we keep working</td><td>Paper order forms, a phone list, which orders ship first if systems are down for a week.</td></tr>
</table>

<h2>Reporting</h2>
<p>The Cyber Centre asks organizations to report incidents to it, to the local police and to the Canadian Anti-Fraud Centre.{C.cite("rto")} Reporting fraud quickly can also improve the chance of getting money back (see {C.series_link(4)}).</p>
<p>If personal information was involved, privacy law may also require you to report the breach and tell the people affected. Which law applies depends on where you operate and your sector:</p>
<p class="oee-cap">Table 2. Privacy breach reporting for private-sector businesses</p>
<table>
<tr><th>Law</th><th>What it requires</th></tr>
{priv_rows}
</table>
<p>Health information, financial services and some other sectors have their own rules. This is general information, not legal advice: when personal information may be involved, call your lawyer early, because the assessment of harm and the notices have to be done properly and quickly.</p>

<h2>Build your one-page plan</h2>
<div class="oee-calc cy6" role="group" aria-labelledby="cy6h">
<h3 id="cy6h">Fill in your plan and print it</h3>
<p class="oee-hint">Type your own names and numbers. Nothing you type leaves this page or is saved; print the page and keep copies at the office and at home.</p>
<div class="cy6-grid">{fields}</div>
<div class="btn-row"><button type="button" class="btn" id="cy6-print">Print my one-page plan</button></div>
<p class="oee-hint">Use this button to print the plan; your browser&rsquo;s own Print command prints the whole article.</p>
</div>
<div class="cy6-sheet" id="cy6-sheet" aria-hidden="true"></div>

<h2>Practise it: a 30-minute tabletop exercise</h2>
<p>Gather the incident lead, the back-up, someone from finance and your IT provider. Read out the scenario one stage at a time and ask &ldquo;what do we do now, and who does it?&rdquo;</p>
<ol>
<li><strong>Monday, 7:40 am.</strong> The first person in finds a message on every screen saying files are encrypted, with a ransom demand. The server and the ERP will not open.</li>
<li><strong>8:15 am.</strong> The IT provider says the online backups were deleted overnight. The weekly offline drive is from last Thursday.</li>
<li><strong>10:00 am.</strong> An email arrives from the attackers with a sample of your customer list and payroll file, threatening to publish them.</li>
<li><strong>Noon.</strong> A large customer calls: they received an email from your accounts address asking them to pay to a new bank account.</li>
</ol>
<p>Write down every gap: a phone number nobody had, a decision nobody felt allowed to make, a step that depended on a locked system. Fix them, update the plan and repeat once a year.</p>

<h2>The series</h2>
{C.series_list(6)}

<div class="oee-takeaway"><p><strong>Takeaway.</strong> Name one person who decides and a back-up, list the numbers you will need on paper, agree the first steps (report, isolate without wiping, call before fixing), know where the offline backup is, and know whether a breach of personal information must be reported where you operate. Print it, practise it once a year, and the worst morning of your business year will be shorter.</p></div>
{C.NOTE}{JS}"""


def article():
    b, order = C.finalize(body())
    b += C.sources_html(order) + C.related_html([C.SLUGS[3], C.SLUGS[7], C.SLUGS[2]])
    return dict(slug=SLUG, title="A One-Page Cyber Incident Response Plan for Small Businesses",
                desc="Who decides, who to call and the first seven steps after a cyber attack, privacy breach reporting in Canada, and a builder that prints your plan.",
                cats=["digital-technology"], tags=["incident response plan", "cyber incident", "ransomware response", "breach notification", "PIPEDA", "tabletop exercise", "small business"],
                body=F.nowrap(b.strip(), [(1, 0, 30)]), date=DATE, author="Quak Foo Lee", read="10 min read",
                series=C.SER(6), cover_label="Cybersecurity for SMEs", related=[C.SLUGS[3], C.SLUGS[7]])


if __name__ == "__main__":
    a = article()
    json.dump(a, open(os.path.join(HERE, SLUG + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", SLUG, "| desc", len(a["desc"]))
