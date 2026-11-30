"""Cybersecurity series, Part 1: why attackers target small businesses, and what one bad week costs (draft, V5.89).

The series (Digital Technology, 8 parts) is written for owners and operations managers of Canadian SMEs, not IT specialists.
Part 1 covers the threat in numbers (Statistics Canada, Cyber Centre, Verizon, Sophos), how a typical ransomware attack
unfolds and where each control breaks it, payment fraud, and the cost of a week of downtime for an illustrative
Vancouver fabricator, with a calculator (assets/js/cyber1.js).

Usage: python3 content/articles/cyber_part1_article.py
       python3 content/gen/add_article.py why-attackers-target-small-businesses-and-what-an-incident-costs
       python3 content/gen/seo_pass.py .
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import feed_articles as F
import cyber_common as C

NAVY, BLUE, GREEN, GREEND, ORANGE, RED = F.NAVY, F.BLUE, F.GREEN, F.GREEND, F.ORANGE, F.RED
MUTED, LINE, PALE, GREENF, ORANGEF = F.MUTED, F.LINE, F.PALE, F.GREENF, F.ORANGEF
svg, fig, txt, box, arrow, DEFS = F.svg, F.fig, F.txt, F.box, F.arrow, F.DEFS

SLUG = C.SLUGS[1]
DATE = "2026-11-30"
JS = '<script src="../assets/js/cyber1.js" defer></script>'


def m(x): return f"${x:,.0f}"


# ───────────────────────── worked example: an illustrative Vancouver fabricator ─────────────────────────
EX = dict(rev=9_000_000, gm=32, payroll=2_600_000, days=8, stop=80, lost=40, help=60_000, legal=15_000, churn=2)
WORKDAYS = 250


def cost(rev, gm, payroll, days, stop, lost, help, legal, churn):
    """Cost of an incident. Returns the five buckets in order (same formula as assets/js/cyber1.js)."""
    d = days * stop / 100
    margin = d * rev / WORKDAYS * gm / 100 * lost / 100       # sales lost for good, at gross margin
    wages = d * payroll / WORKDAYS                             # wages paid while work is stopped
    after = rev * churn / 100 * gm / 100                       # customers who leave afterwards: one year of their margin
    return [("Sales lost for good", margin), ("Wages paid while stopped", wages), ("Incident response and rebuild", help),
            ("Legal and breach notification", legal), ("Customers lost afterwards", after)]


B = cost(**EX)
TOTAL = sum(v for _, v in B)
PERDAY = TOTAL / EX["days"]


def fig_chain():
    """The six stages of a ransomware attack, with the control that breaks each one."""
    s = DEFS
    stages = [("1 Get in", ["Stolen password,", "phishing or an", "unpatched VPN"]),
              ("2 Look around", ["Days to weeks", "inside, often", "unnoticed"]),
              ("3 Steal data", ["Copies files to", "use as a threat"]),
              ("4 Kill backups", ["Deletes or", "encrypts the", "online backups"]),
              ("5 Encrypt", ["Locks servers", "and PCs, leaves", "a ransom note"]),
              ("6 Extort", ["Threatens to leak", "data, contacts", "your customers"])]
    stops = [["MFA, updates"], ["Endpoint", "detection, alerts"], ["Least privilege,", "monitoring"],
             ["Offline or", "immutable copy"], ["Tested restore,", "response plan"], ["Response plan,", "legal advice"]]
    w, gap, x0 = 128, 16, 10
    s += txt(x0, 22, "What the attacker does", "start", MUTED, 12.5, True)
    for i, (t, ln) in enumerate(stages):
        x = x0 + i * (w + gap)
        col = RED if i >= 3 else ORANGE
        s += f'<rect x="{x}" y="34" width="{w}" height="104" rx="8" fill="#FFF6EC" stroke="{col}"/>'
        s += txt(x + w / 2, 56, t, "middle", col, 13.5, True)
        for j, l in enumerate(ln): s += txt(x + w / 2, 80 + j * 17, l, "middle", NAVY, 12.5)
        if i < 5: s += arrow(x + w, 86, x + w + gap - 2, 86, MUTED)
        s += f'<line x1="{x + w / 2}" y1="140" x2="{x + w / 2}" y2="166" stroke="{GREEND}" stroke-width="1.4" stroke-dasharray="4 3"/>'
        s += f'<rect x="{x + 6}" y="166" width="{w - 12}" height="52" rx="8" fill="{GREENF}" stroke="{GREEND}"/>'
        for j, l in enumerate(stops[i]): s += txt(x + w / 2, 188 + j * 16 - (8 if len(stops[i]) > 1 else 0) + 4, l, "middle", GREEND, 12.5, True)
    s += txt(x0, 240, "What breaks the chain at that stage", "start", GREEND, 12.5, True)
    return svg("The six stages of a typical ransomware attack and the control that breaks each one. 1, get in through a stolen password, "
               "phishing or an unpatched VPN: stopped by multi-factor authentication and updates. 2, look around inside for days to weeks: "
               "endpoint detection and alerts. 3, steal data to use as a threat: least privilege and monitoring. 4, delete or encrypt the "
               "online backups: an offline or immutable copy. 5, encrypt servers and PCs and leave a ransom note: a tested restore and a "
               "response plan. 6, threaten to leak data and contact customers: a response plan and legal advice.", 870, 250, s, 680)


def fig_cost():
    """Horizontal stacked bar of the example's cost buckets."""
    s = ""
    cols = [ORANGE, "#E0A458", RED, "#8794A1", BLUE]
    x0, y0, W, H = 20, 40, 820, 46
    x = x0
    for (n, v), c in zip(B, cols):
        w = v / TOTAL * W
        s += f'<rect x="{x:.1f}" y="{y0}" width="{w:.1f}" height="{H}" fill="{c}" stroke="#fff" stroke-width="1.5"/>'
        if w > 70: s += txt(x + w / 2, y0 + H / 2 + 5, m(round(v, -2)), "middle", "#fff", 13, True)
        x += w
    s += txt(x0, 26, f"Total {m(round(TOTAL, -2))} for {EX['days']} working days with {EX['stop']}% of the work stopped", "start", NAVY, 14, True)
    ly = y0 + H + 30
    for i, ((n, v), c) in enumerate(zip(B, cols)):
        cx = x0 + (i % 3) * 280; cy = ly + (i // 3) * 24
        s += f'<rect x="{cx}" y="{cy - 11}" width="14" height="14" rx="2" fill="{c}"/>' + txt(cx + 22, cy, f"{n}: {m(round(v, -2))}", "start", NAVY, 12.5)
    return svg(f"A stacked bar of the example's incident cost, {m(round(TOTAL, -2))} in total: " +
               "; ".join(f"{n.lower()} {m(round(v, -2))}" for n, v in B) +
               ". Wages paid while work is stopped are the largest part, followed by incident response and rebuild, then customers lost afterwards.", 860, 170, s, 620)


def body():
    rows = "".join(f'<tr><td class="nw">{n}</td><td>{how}</td><td class="num">{m(round(v, -2))}</td></tr>'
                   for (n, v), how in zip(B, [
                       f"{EX['days']} days &times; {EX['stop']}% stopped &times; daily sales of {m(EX['rev'] / WORKDAYS)} &times; {EX['gm']}% margin &times; {EX['lost']}% never recovered",
                       f"{EX['days']} days &times; {EX['stop']}% stopped &times; daily payroll of {m(EX['payroll'] / WORKDAYS)}",
                       "Incident response firm, IT time, new hardware, cloud rebuild",
                       "Lawyer, notifying affected people, privacy reporting",
                       f"{EX['churn']}% of annual sales leave for a year, at {EX['gm']}% margin"]))
    calc = f"""<div class="oee-calc" role="group" aria-labelledby="c1h">
<h3 id="c1h">Try it: what would a week of downtime cost you?</h3>
<p class="oee-hint">The starting values are the example above. Set your own figures. Nothing you enter leaves this page.</p>
<div class="oee-sliders">
<div class="oee-sl"><label for="c1-rev">Annual sales <output id="c1-rev-o"></output></label><input type="range" id="c1-rev" min="500000" max="50000000" step="250000" value="{EX['rev']}"></div>
<div class="oee-sl"><label for="c1-gm">Gross margin <output id="c1-gm-o"></output></label><input type="range" id="c1-gm" min="5" max="80" step="1" value="{EX['gm']}"></div>
<div class="oee-sl"><label for="c1-pay">Annual payroll <output id="c1-pay-o"></output></label><input type="range" id="c1-pay" min="100000" max="20000000" step="100000" value="{EX['payroll']}"></div>
<div class="oee-sl"><label for="c1-days">Working days disrupted <output id="c1-days-o"></output></label><input type="range" id="c1-days" min="1" max="40" step="1" value="{EX['days']}"></div>
<div class="oee-sl"><label for="c1-stop">Share of work stopped <output id="c1-stop-o"></output></label><input type="range" id="c1-stop" min="10" max="100" step="5" value="{EX['stop']}"></div>
<div class="oee-sl"><label for="c1-lost">Delayed sales never recovered <output id="c1-lost-o"></output></label><input type="range" id="c1-lost" min="0" max="100" step="5" value="{EX['lost']}"></div>
<div class="oee-sl"><label for="c1-help">Incident response and rebuild <output id="c1-help-o"></output></label><input type="range" id="c1-help" min="0" max="500000" step="5000" value="{EX['help']}"></div>
<div class="oee-sl"><label for="c1-legal">Legal and notification <output id="c1-legal-o"></output></label><input type="range" id="c1-legal" min="0" max="200000" step="5000" value="{EX['legal']}"></div>
<div class="oee-sl"><label for="c1-churn">Sales lost to customers who leave <output id="c1-churn-o"></output></label><input type="range" id="c1-churn" min="0" max="20" step="0.5" value="{EX['churn']}"></div>
</div>
<div class="oee-tiles">
<div class="oee-tile key"><span class="k">Cost of the incident</span><span class="v" id="c1-total"></span><span class="n">before any insurance</span></div>
<div class="oee-tile"><span class="k">Per disrupted day</span><span class="v" id="c1-perday"></span></div>
<div class="oee-tile"><span class="k">Largest part</span><span class="v" id="c1-big" style="font-size:18px"></span><span class="n" id="c1-bign"></span></div>
<div class="oee-tile"><span class="k">Share of a year's gross margin</span><span class="v" id="c1-share"></span></div>
</div>
<div class="c1-bar" id="c1-bar" aria-hidden="true"></div>
<p class="oee-hint" id="c1-read" aria-live="polite"></p>
</div>"""
    return f"""{F.CSS}<link rel="stylesheet" href="../assets/css/cyber.css">
<p>Most owners of small businesses think of cyber attacks as something that happens to banks, hospitals and big retailers. The numbers say otherwise. About one Canadian business in six is hit by a cyber security incident in a year, and the gap between small and large firms has been narrowing. The difference is that a large company has a security team and a budget to recover. A 30-person manufacturer or distributor usually has neither.</p>
<p>This is the first part of an eight-part series for owners and operations managers of small and mid-sized businesses. It does not assume an IT background. This part explains who is attacking small businesses and why, how a typical attack unfolds, and what one bad week would cost your business, with a calculator for your own figures. The later parts cover the controls that stop most attacks, backups that survive ransomware, payment fraud, access, incident response, insurance and certification.</p>

<h2>The threat in numbers</h2>
<p>Statistics Canada surveys businesses every two years. In 2025, 16% of Canadian businesses were affected by a cyber security incident: 15% of small businesses (10 to 49 employees), 21% of medium-sized businesses and 25% of large ones. The gap between small and large businesses has been narrowing since 2019.{C.cite("sc25")}</p>
<p class="oee-cap">Table 1. Cyber incidents at Canadian businesses, 2025</p>
<table>
<tr><th>Measure</th><th class="num">2025</th></tr>
<tr><td>Businesses affected by a cyber security incident</td><td class="num">16%</td></tr>
<tr><td>&nbsp;&nbsp;Small (10 to 49 employees)</td><td class="num">15%</td></tr>
<tr><td>&nbsp;&nbsp;Medium (50 to 249 employees)</td><td class="num">21%</td></tr>
<tr><td>&nbsp;&nbsp;Large (250 or more)</td><td class="num">25%</td></tr>
<tr><td>Affected businesses hit by scams and fraud</td><td class="num">55%</td></tr>
<tr><td>Affected businesses hit by identity theft</td><td class="num">28%</td></tr>
<tr><td>Affected businesses hit through software or network weaknesses</td><td class="num">23%</td></tr>
<tr><td>Affected businesses hit by ransomware</td><td class="num">8%</td></tr>
<tr><td>Affected businesses that reported it to the police</td><td class="num">11%</td></tr>
<tr><td>Businesses with cyber insurance</td><td class="num">34%</td></tr>
</table>
<p>Source: Statistics Canada, Canadian Survey of Cyber Security and Cybercrime, released October 2026.{C.cite("sc25")}</p>
<p>Three other sources fill in the picture:</p>
<ul>
<li><strong>Ransomware is growing in Canada.</strong> The Canadian Centre for Cyber Security (the Cyber Centre) counts ransomware incidents rising by an average of 26% a year from 2021 to 2024, and expects the trend to continue. Total recovery costs reported by Canadian businesses doubled to about CA$1.2 billion in 2023. In 2023 only about 22% of businesses gave formal cyber security training to staff outside IT.{C.cite("rto")}</li>
<li><strong>When small businesses are breached, ransomware is usually involved.</strong> Verizon&rsquo;s 2025 Data Breach Investigations Report found ransomware in 88% of breaches at small and medium-sized businesses, against 39% at larger organizations.{C.cite("dbir25")}</li>
<li><strong>The most common way in is a known weakness.</strong> In Sophos&rsquo;s 2025 survey of organizations hit by ransomware, the most common way in was an unpatched software weakness (32% of attacks), followed by stolen passwords (23%) and malicious or phishing emails.{C.cite("sophos")}</li>
</ul>
<p>The survey figures are what businesses report. The Cyber Centre judges that the real numbers of incidents and payments are almost certainly higher.{C.cite("rto")}</p>

<h2>Why small businesses are targeted</h2>
<p>Most attacks on small businesses are not personal. The Cyber Centre assesses that ransomware groups are opportunistic and financially motivated, so every organization is at some risk.{C.cite("rto")} Attackers scan the internet for anything they can get into, buy stolen passwords in bulk and send phishing emails by the thousand. Whoever has the unpatched firewall or the reused password becomes the victim. Small businesses are attractive for five reasons:</p>
<ol>
<li><strong>Same software, fewer defenders.</strong> A 40-person firm runs the same Microsoft 365, the same VPN and the same accounting software as a large company, but nobody watches it full time.</li>
<li><strong>Money moves by email.</strong> Invoices, bank details and payment approvals travel by email, often approved by one person. That makes payment fraud easy, and it is the most common incident in the Canadian survey.</li>
<li><strong>They cannot afford to stop.</strong> A plant that cannot ship or a distributor that cannot pick orders is under heavy pressure to pay quickly.</li>
<li><strong>They are a way into bigger customers.</strong> Suppliers hold their customers&rsquo; drawings, pricing and system access. Verizon&rsquo;s 2026 report found a third party involved in 48% of breaches, up 60% on the year before.{C.cite("dbir26")}</li>
<li><strong>Their IT provider is a target too.</strong> A managed service provider that looks after dozens of small clients gives an attacker access to all of them at once. The Cyber Centre names managed service providers as attractive targets for this reason.{C.cite("rto")}</li>
</ol>
<p>Artificial intelligence has made all of this cheaper. The Cyber Centre reports that attackers use AI tools to write malware, research weaknesses, produce convincing phishing and deepfakes, and even negotiate with victims.{C.cite("rto")} The old advice to look for spelling mistakes in a suspicious email no longer works.</p>

<h2>How a ransomware attack unfolds</h2>
<p>Ransomware is rarely a single event. It is a sequence, and each stage gives you a chance to stop it. Figure 1 shows the usual order and the control that breaks the chain at each stage. The next parts of this series cover each control in turn.</p>
{fig(fig_chain(), 1, "The six stages of a typical ransomware attack (orange and red) and the control that breaks each one (green). Stopping the attack at stage 1 or 2 costs far less than recovering from stage 5.")}
<p>Three points from the figure matter most to an owner:</p>
<ul>
<li><strong>The way in is usually ordinary.</strong> A password that was reused on a breached website, an employee who typed their login into a fake page, or a firewall or VPN that missed an update. Multi-factor authentication and automatic updates close most of these doors.</li>
<li><strong>Attackers go after the backups first.</strong> Before they encrypt anything, they look for backups they can reach from the network and delete them, so that paying looks like the only way out. Only a copy they cannot reach (offline or locked against changes) is safe. That is {C.series_link(3)}.</li>
<li><strong>Restoring is not the end.</strong> Most groups now copy data before encrypting it and threaten to publish it.{C.cite("rto")} Even with perfect backups you may have a privacy breach to report and customers to contact.</li>
</ul>

<h2>The attack you are more likely to see: payment fraud</h2>
<p>Ransomware makes the news, but scams and fraud affected more than half of the Canadian businesses that had an incident in 2025.{C.cite("sc25")} The most damaging form for a small business is business email compromise. A typical case:</p>
<ol>
<li>An attacker gets into a supplier&rsquo;s mailbox, or registers a look-alike domain one letter different from it.</li>
<li>They read the email thread about a real order, then send a polite note on the supplier&rsquo;s usual letterhead: &ldquo;We have changed banks. Please use the new account details for the attached invoice.&rdquo;</li>
<li>Your accounts payable clerk updates the vendor record and pays the next invoice, say $48,000, to the attacker.</li>
<li>Nobody notices until the real supplier asks why they have not been paid, weeks later. By then the money has moved on and is rarely recovered.</li>
</ol>
<p>No malware is involved, so antivirus software does not help. The fix is a process: any change to bank details is confirmed by calling the supplier on a number you already have, never one in the email. Part&nbsp;4 covers payment fraud in detail, including AI voice cloning.</p>

<h2>What one bad week costs</h2>
<p>To put a number on it, take an illustrative business: a metal fabricator in Vancouver with 40 staff, {m(EX['rev'])} of annual sales, a {EX['gm']}% gross margin and {m(EX['payroll'])} of annual payroll. Ransomware locks its server, its ERP and the shop-floor PCs on a Tuesday morning. With outside help it is back to normal in {EX['days']} working days, with about {EX['stop']}% of the work stopped in that time. It does not pay the ransom.</p>
<p class="oee-cap">Table 2. Cost of the example incident</p>
<table>
<tr><th>Cost</th><th>How it is worked out</th><th class="num">Cost</th></tr>
{rows}
<tr><td class="nw"><strong>Total</strong></td><td></td><td class="num"><strong>{m(round(TOTAL, -2))}</strong></td></tr>
</table>
{fig(fig_cost(), 2, "Where the money goes in the example. Most of the cost is not the IT bill: the largest part is paying people who cannot work.")}
<p>Four things stand out:</p>
<ul>
<li><strong>The IT bill is about a quarter of the total</strong> (a third with legal costs). Wages paid while people cannot work are the largest single cost, and customers who quietly move to a competitor afterwards cost almost as much as the IT bill.</li>
<li><strong>Every day counts.</strong> In this example each disrupted day costs about {m(round(PERDAY, -2))}. Anything that shortens recovery, such as a tested backup and a written response plan, pays back quickly.</li>
<li><strong>Some costs are not in the table.</strong> Late-delivery penalties, a higher insurance premium at renewal, staff overtime to catch up and management time all add to it.</li>
<li><strong>The ransom is not a shortcut.</strong> Paying does not guarantee you get your data back, the attacker may come back for more, and your data may still be published.{C.cite("rto")}</li>
</ul>
{calc}
<p>For context, Canadian businesses spent an average of about $54,800 on cyber security prevention in 2025, with staff time and security software the largest items.{C.cite("sc25")} That average includes large companies; a small business can cover the basics for much less, as {C.series_link(2)} shows.</p>

<h2>Five beliefs that leave businesses exposed</h2>
<p class="oee-cap">Table 3. Common beliefs and what is actually true</p>
<table>
<tr><th>Belief</th><th>What is actually true</th></tr>
<tr><td>&ldquo;We are too small to be a target.&rdquo;</td><td>Most attacks are automated and opportunistic. In 2025, 15% of small Canadian businesses were affected, against 25% of large ones, and the gap has been narrowing.</td></tr>
<tr><td>&ldquo;Our IT person or provider handles it.&rdquo;</td><td>Many providers fix problems but are not contracted to monitor for attacks or test restores. Ask what is in your agreement.</td></tr>
<tr><td>&ldquo;We have antivirus.&rdquo;</td><td>Antivirus does not stop a stolen password, a fake invoice or an attacker using normal admin tools.</td></tr>
<tr><td>&ldquo;Everything is in the cloud, so it is backed up.&rdquo;</td><td>Cloud services keep running, but deleted or encrypted files can be lost. Most providers expect you to keep your own backup. See {C.series_link(3)}.</td></tr>
<tr><td>&ldquo;Insurance will cover it.&rdquo;</td><td>Policies now require controls such as multi-factor authentication and backups, and can refuse a claim if they were not in place. Only 6% of insured businesses that had an incident in 2025 tried to claim.{C.cite("sc25")}</td></tr>
</table>

<h2>What to do this week</h2>
<p>You do not need a large budget to remove most of the risk. Start with these five steps, then use the rest of the series to go deeper:</p>
<ol>
<li><strong>Turn on multi-factor authentication</strong> for email, remote access and every administrator account. A Microsoft study of business accounts found it cut the risk of account compromise by more than 99%.{C.cite("mfa")}</li>
<li><strong>Check that updates install automatically</strong> on every computer, phone, firewall and VPN, and replace anything that no longer receives updates.</li>
<li><strong>Find out whether you have a backup the attacker cannot reach</strong>, and when someone last restored from it.</li>
<li><strong>Agree a call-back rule</strong>: no change to anyone&rsquo;s bank details without a phone call to a number you already have.</li>
<li><strong>Write down who to call</strong>: your IT provider, your bank, your insurer and a lawyer, with phone numbers on paper.</li>
</ol>
<p>To see where your business stands, take the free <a href="../cyber-readiness-assessment.html">Cyber Readiness Assessment</a>. It takes about ten minutes and gives you a score for each area, your top priorities and a 90-day plan. For a structured introduction, the free course <a href="../challenge-page/cybersecurity-and-ransomware-basics-for-smes.html">Cybersecurity and Ransomware Basics for SMEs</a> covers the same ground with exercises, and you can test yourself with the <a href="../cybersecurity-practice-exams.html">cybersecurity practice exams</a>.</p>

<h2>The series</h2>
{C.series_list(1)}

<div class="oee-takeaway"><p><strong>Takeaway.</strong> Small businesses are attacked because they run the same systems as large ones with fewer defenders, because money moves by email, and because they cannot afford to stop. In the example, one week of ransomware costs about {m(round(TOTAL, -3))}, and most of that is lost work and lost customers, not the IT bill. Multi-factor authentication, automatic updates, a backup the attacker cannot reach and a call-back rule for bank details remove most of the risk for very little money.</p></div>
{C.NOTE}{JS}"""


def article():
    b, order = C.finalize(body())
    b += C.sources_html(order)
    b += C.related_html([C.SLUGS[2], C.SLUGS[3], "agent-security-and-identity-prompt-injection-least-privilege-credentials-audit"])
    return dict(slug=SLUG, title="Why Attackers Target Small Businesses, and What One Bad Week Costs",
                desc="Why Canadian SMEs are targeted, how a ransomware attack unfolds and where to stop it, and what a week of downtime costs, with a calculator.",
                cats=["digital-technology"], tags=["cybersecurity", "ransomware", "small business", "SME", "cyber attack cost", "business email compromise", "Canada"],
                body=F.nowrap(b.strip(), [(1, 0, 40), (2, 0, 30)]), date=DATE, author="Quak Foo Lee", read="11 min read",
                series=C.SER(1), cover_label="Cybersecurity for SMEs", related=[C.SLUGS[2], C.SLUGS[3]])


if __name__ == "__main__":
    a = article()
    json.dump(a, open(os.path.join(HERE, SLUG + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", SLUG, "| desc", len(a["desc"]), "| total", round(TOTAL), "per day", round(PERDAY), [(n, round(v)) for n, v in B])
