"""Cybersecurity series, Part 2: the baseline controls that stop most attacks (draft, V5.89).

Reworks the existing post at the same address (first published March 2023, rewritten in V4.73 around the Cyber Centre
baseline controls) into Part 2 of the series. Original publish date kept (original_dates.json); the new date shows as
"Updated". Adds: the 13 controls in plain language with effort and cost, the five to do first with a ten-minute check
for each, a self-check (assets/js/cyber2.js), what the basics cost for a 25-person firm, and links to the rest of the series.
v473b_articles.py no longer writes this post.

Usage: python3 content/articles/cyber_part2_article.py
       python3 content/gen/refresh_article.py cybersecurity-for-small-businesses-tips-and-best-practices
       python3 content/gen/seo_pass.py .
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import feed_articles as F
import cyber_common as C
from v473b_articles import fig_cyber

SLUG = C.SLUGS[2]
DATE = "2026-11-30"
JS = '<script src="../assets/js/cyber2.js" defer></script>'

# (number, control, what it means for a small business, effort, cost, priority order for the self-check)
CONTROLS = [
    (1, "Incident response plan", "A short written plan: who decides, who to call (IT provider, bank, insurer, lawyer), how to isolate a device. Keep a printed copy. Decide whether to buy cyber insurance.", "Low", "$", 6),
    (2, "Automatic patching", "Updates install automatically on computers, phones, servers, firewalls and VPNs. Anything that no longer gets updates is replaced or isolated.", "Low", "$", 2),
    (3, "Security software", "Anti-malware that updates and scans on its own on every device, with the built-in firewall turned on.", "Low", "$", 7),
    (4, "Secure device settings", "Default passwords changed on every device, including printers, cameras and routers; features you do not use switched off.", "Medium", "$", 9),
    (5, "Strong authentication", "Multi-factor authentication on email, remote access, banking and every administrator account; a password manager; passwords changed only when compromised.", "Low", "$", 1),
    (6, "Employee awareness training", "Short, regular training on phishing, passwords, approved software and payment fraud, so staff know what to report and to whom.", "Low", "$", 5),
    (7, "Back up and encrypt data", "Essential data backed up, encrypted and restored in a test. Long-term (for example weekly) backups kept offline.", "Medium", "$$", 3),
    (8, "Secure mobile devices", "Phones and laptops encrypted, work and personal data separated, apps only from trusted stores, lost devices wiped remotely.", "Medium", "$", 11),
    (9, "Basic perimeter defences", "A business firewall, DNS filtering, a VPN with multi-factor for remote access, separate guest Wi-Fi, and email protection (filtering and DMARC).", "Medium", "$$", 8),
    (10, "Secure cloud and outsourced IT", "Know which cloud services and providers hold your data, what security they can show, and that their admin accounts use multi-factor.", "Medium", "$", 10),
    (11, "Secure websites", "Your website and any web shop are built and maintained to a recognized security standard, written into the contract with the developer.", "Medium", "$$", 13),
    (12, "Access control", "Everyone has their own account with only the access they need; administrator accounts are separate and used only for admin work; leavers are removed the same day.", "Low", "$", 4),
    (13, "Secure portable media", "Only company-owned, encrypted USB drives; old drives and computers wiped or destroyed before disposal.", "Low", "$", 12),
]
FIRST5 = [
    ("Multi-factor authentication (control 5)",
     "Stolen and guessed passwords are one of the commonest ways in. A Microsoft study of business accounts found multi-factor authentication cut the risk of account compromise by more than 99%." + C.cite("mfa"),
     "Open your Microsoft 365 or Google Workspace admin page and look at the multi-factor report. Every account should be enrolled, including the owner&rsquo;s and any shared mailbox. Then check remote access, the banking portal and the accounting software."),
    ("Automatic updates (control 2)",
     "Unpatched software was the most common root cause of ransomware attacks in Sophos&rsquo;s 2025 survey, at 32%." + C.cite("sophos") + " Firewalls and VPNs matter most because they face the internet.",
     "Ask your IT provider for a list of devices that are more than 30 days behind on updates, and the model and update date of the firewall and VPN. Any product past its end-of-support date goes on the replacement list."),
    ("A backup the attacker cannot reach (control 7)",
     "Attackers look for backups first and delete the ones they can reach. A copy that is offline, or locked so it cannot be changed, is what lets you recover without paying.",
     "Ask: where is the copy that is not connected to our network? When did we last restore a whole system from it, and how long did it take? If nobody knows, that is the answer. Part&nbsp;3 covers this in detail."),
    ("Separate admin accounts and quick removal of leavers (control 12)",
     "If everyday accounts have administrator rights, one phishing click gives the attacker control of the whole network. Old accounts of people who have left are an easy, unwatched way in.",
     "Count how many people have administrator rights in Microsoft 365 or Google Workspace and on the computers. It should be two or three named people, using separate admin accounts. Compare the user list with the staff list."),
    ("Training and a call-back rule (control 6)",
     "Scams and fraud were the most common type of incident at Canadian businesses in 2025, affecting 55% of businesses that had one." + C.cite("sc25") + " Most are stopped by a person who pauses and checks.",
     "Ask three people what they would do with an email asking them to change a supplier&rsquo;s bank details, and who they would tell about a suspicious email. If the answers differ, write the rule down and train it."),
]


def body():
    rows = "".join(f'<tr><td class="num">{n}</td><td class="nw">{c}</td><td>{w}</td><td>{e}</td><td class="num">{k}</td></tr>' for n, c, w, e, k, _ in CONTROLS)
    first = "".join(f'<h3>{i}. {t}</h3><p><strong>Why first.</strong> {why}</p><p><strong>Ten-minute check.</strong> {chk}</p>'
                    for i, (t, why, chk) in enumerate(FIRST5, 1))
    check_rows = "".join(
        f'<div class="cy2-row" data-c="{n}" data-p="{p}"><span class="cy2-n">{n}</span><span class="cy2-t">{c}</span>'
        f'<span class="cy2-opts" role="radiogroup" aria-label="Control {n}, {c}">'
        + "".join(f'<label><input type="radio" name="cy2-{n}" value="{v}"><span>{t}</span></label>' for v, t in ((2, "Yes"), (1, "Partly"), (0, "No")))
        + '</span></div>' for n, c, _, _, _, p in CONTROLS)
    plan = [("Week 1", "Turn on multi-factor authentication for email, accounting, banking and remote access; remove old accounts", "5, 12"),
            ("Week 2", "Set every computer, phone, firewall and VPN to update automatically; list anything that no longer gets updates", "2, 4"),
            ("Week 3", "Back up key data daily, keep one copy offline or immutable, and test a restore", "7"),
            ("Week 4", "Write a one-page incident plan: who to call, how to isolate a device, how to reach your bank and insurer", "1"),
            ("Month 2", "Run short phishing and payment-fraud training; agree the call-back rule for any change to bank details; separate admin accounts", "6, 12"),
            ("Month 3", "Review cloud services and IT providers (admin rights, where data is kept, what is logged); set up email protection (DMARC) and guest Wi-Fi", "9, 10")]
    plan_rows = "".join(f'<tr><td class="nw">{a}</td><td>{b}</td><td class="nw">{c}</td></tr>' for a, b, c in plan)
    return f"""{F.CSS}<link rel="stylesheet" href="../assets/css/cyber.css">
<p>{C.series_link(1)} showed why small businesses are attacked and what one bad week can cost. This part is about prevention: the short list of controls that stops most attacks on a small or mid-sized business, which ones to do first, how to check them in ten minutes, and what they cost. A self-check lets you see where you stand.</p>
<p>The list comes from the Canadian Centre for Cyber Security (the Cyber Centre), part of the Government of Canada, and it is also the basis of CAN/DGSI 104, the National Standard of Canada used for CyberSecure Canada certification. This article was first written in 2023 as a list of general tips, rewritten in 2026 around the Cyber Centre&rsquo;s controls, and extended in November 2026 as Part&nbsp;2 of the cybersecurity series.</p>

<h2>Why start with the baseline controls</h2>
<p>The Cyber Centre&rsquo;s <em>Baseline Cyber Security Controls for Small and Medium Organizations</em> is written for organizations with fewer than 500 employees whose main threat is everyday cybercrime rather than spies. It applies the 80/20 rule: a short list of lower-cost controls that aims to give most of the protection for a fraction of the effort.{C.cite("base")} It also asks for two things before the controls themselves: one named person in leadership who is responsible for IT security, and a known yearly budget for it.{C.cite("base")}</p>
<p>The same basics appear in the Cyber Centre&rsquo;s ransomware outlook: software updates, multi-factor authentication, backups and caution with phishing remain the core of being ready.{C.cite("rto")}</p>
{F.fig(fig_cyber(), 1, "The Cyber Centre's 13 baseline controls, grouped by what they do. Numbers follow the Cyber Centre's own list.")}

<h2>The 13 controls in plain language</h2>
<p>Table 1 says what each control means for a business with 10 to 100 people. Effort is the work to put it in place the first time; cost is a rough guide ($ is mostly included in software you already pay for or a few dollars per person a month, $$ means some extra spending or a project).</p>
<p class="oee-cap">Table 1. The baseline controls for a small business</p>
<table>
<tr><th class="num">#</th><th>Control</th><th>What it means in practice</th><th>Effort</th><th class="num">Cost</th></tr>
{rows}
</table>
<p>Source: Cyber Centre baseline controls (V1.2), summarized.{C.cite("base")}</p>

<h2>The five to do first</h2>
<p>All 13 matter, but five of them remove most of the risk for the least money. Each comes with a check you can do in about ten minutes, without being an IT specialist.</p>
{first}

<div class="oee-calc cy2" role="group" aria-labelledby="cy2h">
<h3 id="cy2h">Self-check: where do you stand on the 13 controls?</h3>
<p class="oee-hint">Pick Yes, Partly or No for each control. &ldquo;Partly&rdquo; means it is in place for some systems or people but not all. Your answers stay on this page.</p>
<div class="cy2-list">{check_rows}</div>
<div class="oee-tiles">
<div class="oee-tile key"><span class="k">Baseline score</span><span class="v" id="cy2-score">&ndash;</span><span class="n" id="cy2-scoren">Answer the controls above</span></div>
<div class="oee-tile"><span class="k">In place</span><span class="v" id="cy2-yes">&ndash;</span></div>
<div class="oee-tile"><span class="k">Partly</span><span class="v" id="cy2-part">&ndash;</span></div>
<div class="oee-tile"><span class="k">Missing</span><span class="v" id="cy2-no">&ndash;</span></div>
</div>
<div id="cy2-next" aria-live="polite"></div>
<p class="oee-hint">For a fuller picture, with a score for each area, your top priorities and a 90-day plan you can download, take the <a href="{C.ASSESS}">Cyber Readiness Assessment</a>.</p>
</div>

<h2>What the basics cost</h2>
<p>For many small businesses the largest step is already paid for. If you use Microsoft 365, the Business Premium plan lists at CA$29.80 per user per month, paid yearly, and includes Microsoft Defender for Business (device protection against ransomware) and Defender for Office 365 Plan&nbsp;1 (email protection from phishing). Defender for Business on its own lists at CA$4.10 per user per month.{C.cite("ms")} Google Workspace has comparable security features in its business plans. The settings still have to be switched on and checked; buying the licence does not protect you by itself.</p>
<p class="oee-cap">Table 2. Where the money goes for a typical 25-person business</p>
<table>
<tr><th>Item</th><th>What it covers</th><th>How it is usually paid</th></tr>
<tr><td class="nw">Security in your office suite</td><td>Multi-factor, device protection, email filtering, device management (controls 2, 3, 5, 8, 12)</td><td>Per user per month, often an upgrade of the plan you have</td></tr>
<tr><td class="nw">Backup service</td><td>A separate, immutable copy of email, files and servers (control 7)</td><td>Per user or per terabyte per month</td></tr>
<tr><td class="nw">Password manager</td><td>Unique passwords for every system, shared safely (control 5)</td><td>Per user per month</td></tr>
<tr><td class="nw">Awareness training</td><td>Short lessons and practice phishing emails (control 6)</td><td>Per user per year, or free material such as the Cyber Centre&rsquo;s</td></tr>
<tr><td class="nw">Firewall and Wi-Fi</td><td>A supported business firewall, VPN with multi-factor, guest Wi-Fi (control 9)</td><td>Hardware every 5 to 7 years plus a yearly subscription</td></tr>
<tr><td class="nw">IT provider time</td><td>Setting it all up, checking it monthly, testing restores</td><td>Monthly managed service or project hours</td></tr>
</table>
<p>Get quotes for your own business, and ask your IT provider which of these are already in your agreement. The free course <a href="{C.COURSE}">Cybersecurity and Ransomware Basics for SMEs</a> walks through the same controls with exercises.</p>

<h2>A 90-day starting plan</h2>
<p class="oee-cap">Table 3. A 90-day plan</p>
<table>
<tr><th>When</th><th>Action</th><th>Controls</th></tr>
{plan_rows}
</table>
<p>The first three weeks give the largest reduction in risk for the least money. Multi-factor authentication stops most attacks that start with a stolen password, automatic updates close the holes that ransomware uses, and a tested offline backup is what lets you recover without paying.</p>

<h2>When a customer asks for proof</h2>
<ul>
<li><strong>CyberSecure Canada</strong> is the voluntary national certification program for small and medium organizations.{C.cite("isedinfo")} Since March 31, 2023, ISED is no longer the program authority; the program is now run through the Standards Council of Canada.{C.cite("ised")} Certification is against CAN/DGSI 104, the National Standard of Canada that grew out of these baseline controls and adds requirements of its own.{C.cite("lexpert")} An accredited certification body audits you. It is a useful answer when larger customers send security questionnaires.</li>
<li><strong>The Canadian Program for Cyber Security Certification (CPCSC)</strong> applies to some defence suppliers. Level&nbsp;1, an annual self-assessment of 13 controls, was introduced on April 14, 2026, to be required in select defence contracts from summer 2026. Level&nbsp;2, still being developed, will require an external assessment every three years.{C.cite("cpcsc1")}{C.cite("cpcscnews")}</li>
</ul>
<p>{C.series_link(8)} of this series covers certification and customer questionnaires in more detail.</p>

<h2>If something goes wrong</h2>
<p>Isolate the affected device from the network, but do not wipe it. Call your IT provider, your bank if money moved, and your insurer if you have cyber cover. Report the incident to the Cyber Centre and fraud to the Canadian Anti-Fraud Centre. If personal information was involved, the rules depend on where you operate. Under the federal law (PIPEDA), a breach that creates a real risk of significant harm must be reported to the Privacy Commissioner of Canada and the people affected must be told, and every breach must be recorded for 24 months.{C.cite("opc")} Alberta and Quebec have their own reporting rules; British Columbia&rsquo;s private-sector law has no mandatory notification, though reporting is encouraged.{C.cite("mcc26")} {C.series_link(6)} turns this into a one-page plan.</p>

<h2>Plants and operational technology</h2>
<p>For manufacturers and process plants, control systems need the same discipline: separate the plant network from the office network, remove default passwords on PLCs and HMIs, control remote access by vendors, and keep offline copies of control programs. Treat a change to control system access as a change under your <a href="management-of-change-for-small-plants.html">management of change</a> procedure.</p>

<h2>The series</h2>
{C.series_list(2)}

<div class="oee-takeaway"><p><strong>Takeaway.</strong> The Cyber Centre&rsquo;s 13 baseline controls are a short, practical list built for businesses like yours. Start with five: multi-factor authentication, automatic updates, a backup the attacker cannot reach, separate admin accounts, and training with a call-back rule for bank details. Much of the cost is already in the software you pay for; what is usually missing is someone switching it on and checking it.</p></div>
{C.NOTE}{JS}"""


def article():
    b, order = C.finalize(body())
    b += C.sources_html(order) + C.related_html([C.SLUGS[1], C.SLUGS[3], "management-of-change-for-small-plants"])
    return dict(slug=SLUG, title="Cybersecurity for Small Businesses in Canada: The 13 Baseline Controls That Stop Most Attacks",
                desc="The Cyber Centre's 13 baseline controls in plain language, the five to do first, a self-check, what the basics cost and a 90-day plan.",
                cats=["digital-technology"],
                tags=["cybersecurity", "small business", "baseline controls", "Canadian Centre for Cyber Security", "CyberSecure Canada", "CPCSC", "MFA", "ransomware"],
                body=F.nowrap(b.strip(), [(1, 1, 30), (2, 0, 30)]), date=DATE, author="Quak Foo Lee", read="10 min read",
                series=C.SER(2), cover_label="Cybersecurity for SMEs", related=[C.SLUGS[1], C.SLUGS[3], "management-of-change-for-small-plants"])


if __name__ == "__main__":
    a = article()
    json.dump(a, open(os.path.join(HERE, SLUG + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", SLUG, "| desc", len(a["desc"]))
