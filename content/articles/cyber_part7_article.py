"""Cybersecurity series, Part 7: cyber insurance for small businesses in Canada (draft, V5.89).

Who carries it (IBC, Statistics Canada), what a policy usually covers and leaves out, what underwriters ask and how each
question maps to the baseline controls, how to buy and how to avoid a refused claim, with an application readiness check
(assets/js/cyber7.js).

Usage: python3 content/articles/cyber_part7_article.py
       python3 content/gen/add_article.py cyber-insurance-for-small-businesses-in-canada
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import feed_articles as F
import cyber_common as C

SLUG = C.SLUGS[7]
DATE = "2026-11-30"
JS = '<script src="../assets/js/cyber7.js" defer></script>'
CHECKS = [("mfa_mail", "Multi-factor on every email account, including the owner&rsquo;s and shared mailboxes", "5", 5),
          ("mfa_rem", "Multi-factor on remote access, administrator and banking accounts", "5, 9", 5),
          ("bak", "An offline or immutable backup, tested by a restore in the last year", "7", 3),
          ("edr", "Endpoint detection and response on computers and servers, with someone watching alerts", "3", 2),
          ("patch", "Automatic updates, and nothing past end of support facing the internet", "2", 2),
          ("train", "Yearly security training with practice phishing emails", "6", 6),
          ("pay", "A call-back rule and two-person approval for payments and bank detail changes", "6", 4),
          ("irp", "A written incident response plan with the insurer&rsquo;s hotline in it", "1", 6),
          ("admin", "Separate administrator accounts held by a few named people", "12", 5),
          ("rdp", "No remote desktop open to the internet; remote access only through a VPN or gateway with multi-factor", "9", 5)]


def body():
    rows = "".join(f'<label class="cy7-row"><input type="checkbox" value="{k}"><span>{t} <small>Baseline control {c} &middot; Part&nbsp;{p}</small></span></label>' for k, t, c, p in CHECKS)
    cov = [("Incident response", "Forensic investigators, IT recovery, legal advice and breach coach, usually from the insurer&rsquo;s panel", "First party"),
           ("Data and system restoration", "Cost of restoring data and rebuilding systems", "First party"),
           ("Business interruption", "Lost income while systems are down, after a waiting period of some hours", "First party"),
           ("Cyber extortion", "Negotiation and, where lawful and agreed with the insurer, payment", "First party"),
           ("Breach notification and credit monitoring", "Notifying affected people and offering them monitoring", "First party"),
           ("Privacy and network liability", "Claims from customers or others whose data or systems were affected", "Third party"),
           ("Regulatory defence", "Responding to a privacy regulator; fines only where the law allows them to be insured", "Third party"),
           ("Social engineering and funds transfer fraud", "Money sent to a fraudster; often a separate, smaller limit or an add-on, sometimes excluded", "Check carefully")]
    cov_rows = "".join(f'<tr><td class="nw">{a}</td><td>{b}</td><td class="nw">{c}</td></tr>' for a, b, c in cov)
    asks = [("Is multi-factor required for email, remote access and admin accounts?", "5, 9", 5), ("Do you keep backups offline or immutable, and test restores?", "7", 3),
            ("What endpoint protection do you use, and who monitors it?", "3", 2), ("How quickly are critical updates applied? Any end-of-life systems?", "2", 2),
            ("Do staff get security and phishing training?", "6", 6), ("How are payment and bank detail changes verified?", "6", 4),
            ("Do you have an incident response plan?", "1", 6), ("How much personal or card data do you hold, and is it encrypted?", "7, 9", 6),
            ("Have you had an incident or claim in the last few years?", "&ndash;", 1)]
    ask_rows = "".join(f'<tr><td>{q}</td><td class="nw">{c}</td><td class="nw">{C.series_link(p, "Part&nbsp;" + str(p)) if p in C.SLUGS and p != 7 else "Part&nbsp;" + str(p)}</td></tr>' for q, c, p in asks)
    return f"""{F.CSS}<link rel="stylesheet" href="../assets/css/cyber.css">
<p>Cyber insurance can pay for the experts, the rebuild and the lost income after an attack, which for a small business can be the difference between a bad month and closing. It is not a substitute for the controls in the earlier parts of this series: insurers now ask about those controls before they offer cover, and the answers on the application matter if you ever claim. This part explains what a policy usually covers, what underwriters ask and how to buy well.</p>

<h2>Who has it</h2>
<p>Most small businesses in Canada do not have cyber insurance. The Insurance Bureau of Canada (IBC) reports that in 2025 only 22% of small and medium-sized enterprises carried cyber insurance, and only 12% had stand-alone cyber coverage, so many of those with some cover relied on limited cover added to another policy.{C.cite("ibc26")} Statistics Canada, surveying businesses with 10 or more employees (large firms included), found 34% had cyber risk insurance in 2025, up from 22% in 2023, but only 6% of insured businesses that had an incident tried to make a claim.{C.cite("sc25")} An IBC survey in 2025 found fewer than half (48%) of small and medium business owners believed their business was vulnerable to a cyber attack or data breach.{C.cite("ibcsur")}</p>

<h2>What a policy usually covers</h2>
<p>Wordings differ a lot between insurers, so treat Table 1 as a checklist of what to look for, not a promise of what any policy includes.</p>
<p class="oee-cap">Table 1. Common parts of a cyber policy</p>
<table>
<tr><th>Cover</th><th>What it pays for</th><th>Type</th></tr>
{cov_rows}
</table>
<p>Two things catch small businesses out. First, a cyber &ldquo;endorsement&rdquo; on a package or liability policy can have a low limit and narrow cover; compare it with a stand-alone policy. Second, the fraud in {C.series_link(4)}, money sent to a fraudster because of a fake email, is often treated separately from a hack, with its own small limit or conditions such as a call-back procedure. Ask about it by name.</p>

<h2>What underwriters ask</h2>
<p>Insurers have tightened their requirements. McCarthy T&eacute;trault notes that policies increasingly require baseline controls such as multi-factor authentication, regular backups and staff training.{C.cite("mccins")} The IBC describes underwriting requirements such as staff cyber training and keeping security software up to date as one way insurance encourages preparedness.{C.cite("ibc26")} Most application forms come back to the same questions, and each one maps to a control covered in this series.</p>
<p class="oee-cap">Table 2. Typical application questions</p>
<table>
<tr><th>Question</th><th>Baseline control</th><th>Covered in</th></tr>
{ask_rows}
</table>

<div class="oee-calc cy7" role="group" aria-labelledby="cy7h">
<h3 id="cy7h">Try it: are you ready for the application form?</h3>
<p class="oee-hint">Tick what is fully in place today, for every user and system. Your answers stay on this page.</p>
<div class="cy7-list">{rows}</div>
<div class="oee-tiles">
<div class="oee-tile key"><span class="k">In place</span><span class="v" id="cy7-n">0 of {len(CHECKS)}</span><span class="n" id="cy7-l">Tick the controls above</span></div>
</div>
<div id="cy7-next" aria-live="polite"></div>
</div>

<h2>Answer the application truthfully</h2>
<p>An application is a statement of fact that the insurer relies on. If it says multi-factor is on for every email account and the investigation after an attack finds three accounts without it, the claim can be disputed or refused, and the policy can be voided for misrepresentation. Before you sign:</p>
<ul>
<li><strong>Check each answer with your IT provider</strong>, in writing. &ldquo;Mostly&rdquo; is not &ldquo;yes&rdquo;.</li>
<li><strong>Keep evidence</strong>: the multi-factor report, the last restore test, the training records, the incident plan.</li>
<li><strong>If a control is only partly in place, say so</strong> and give a date to finish it. It may cost more or come with conditions, but an honest answer protects your claim; a wrong one can put the whole policy at risk.</li>
<li><strong>Tell the insurer about changes</strong> during the policy term if your policy requires it.</li>
</ul>

<h2>How to buy</h2>
<ol>
<li><strong>Work out what an incident would cost you.</strong> The calculator in {C.series_link(1)} gives a starting figure for the limit you need.</li>
<li><strong>Use a broker who places cyber regularly</strong>, and ask for quotes on stand-alone cyber, not only an endorsement.</li>
<li><strong>Compare wordings, not just premiums</strong>: limits and sub-limits, the deductible, the business interruption waiting period, social engineering cover, exclusions (war, infrastructure failure, unpatched systems, prior incidents) and whether you must use the insurer&rsquo;s panel firms.</li>
<li><strong>Put the claims hotline in your incident plan</strong>, with the policy number (see {C.series_link(6)}).</li>
<li><strong>Use the insurer&rsquo;s free services.</strong> Many include training, phishing tests or a pre-arranged incident response firm.</li>
<li><strong>Review every year at renewal</strong>, as your business, systems and the market change.</li>
</ol>
<p>Deciding not to insure is a legitimate choice for some businesses. The Cyber Centre&rsquo;s baseline controls ask you to consider cyber insurance and to record your reasons if you decide against it.{C.cite("base")}</p>

<h2>The series</h2>
{C.series_list(7)}

<div class="oee-takeaway"><p><strong>Takeaway.</strong> Cyber insurance pays for experts, rebuilding and lost income, but only if the controls you declared are really in place. Get the baseline in order first (multi-factor, tested offline backups, endpoint protection, training, a payment call-back rule and an incident plan), answer the application truthfully with evidence, and compare wordings, especially limits for social engineering fraud and business interruption. The <a href="{C.ASSESS}">Cyber Readiness Assessment</a> includes a checklist of the controls insurers commonly ask about.</p></div>
{C.NOTE}{JS}"""


def article():
    b, order = C.finalize(body())
    b += C.sources_html(order) + C.related_html([C.SLUGS[1], C.SLUGS[6], C.SLUGS[8]])
    return dict(slug=SLUG, title="Cyber Insurance for Canadian Small Businesses: What It Covers and What Underwriters Ask",
                desc="What cyber insurance covers, what underwriters ask and how it maps to the baseline controls, how to answer truthfully and how to compare policies.",
                cats=["digital-technology"], tags=["cyber insurance", "small business", "underwriting", "ransomware", "social engineering fraud", "Canada"],
                body=F.nowrap(b.strip(), [(1, 0, 30)]), date=DATE, author="Quak Foo Lee", read="9 min read",
                series=C.SER(7), cover_label="Cybersecurity for SMEs", related=[C.SLUGS[1], C.SLUGS[6]])


if __name__ == "__main__":
    a = article()
    json.dump(a, open(os.path.join(HERE, SLUG + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", SLUG, "| desc", len(a["desc"]))
