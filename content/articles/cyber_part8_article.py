"""Cybersecurity series, Part 8: certification and pressure from customers (draft, V5.89).

CyberSecure Canada (now under the Standards Council of Canada, certified against CAN/DGSI 104), the Canadian Program for
Cyber Security Certification (CPCSC) and its 13 Level 1 controls mapped to the baseline controls, other frameworks
customers mention, how to answer security questionnaires, and a decision guide (assets/js/cyber8.js).

Usage: python3 content/articles/cyber_part8_article.py
       python3 content/gen/add_article.py cybersecure-canada-and-cpcsc-certification-for-small-businesses
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import feed_articles as F
import cyber_common as C

SLUG = C.SLUGS[8]
DATE = "2026-11-30"
JS = '<script src="../assets/js/cyber8.js" defer></script>'
L1 = [("03.01.01", "Account management", "Create, change and remove accounts in a controlled way; remove leavers", "12", 5),
      ("03.01.02", "Access enforcement", "People can reach only what their role needs", "12", 5),
      ("03.01.20", "Use of external systems", "Rules for personal devices and outside systems that handle the information", "8, 10", 5),
      ("03.01.22", "Publicly accessible content", "Check that nothing sensitive is posted on the website or social media", "11 (partly)", 8),
      ("03.05.01", "User identification and authentication", "Everyone signs in with their own account", "5, 12", 5),
      ("03.05.02", "Device identification and authentication", "Only known, managed devices connect", "4, 8 (partly)", 5),
      ("03.05.03", "Multifactor authentication", "A second factor beyond the password", "5", 5),
      ("03.08.03", "Media sanitization", "Wipe or destroy drives and devices before disposal", "13 (partly)", 3),
      ("03.10.01", "Physical access authorizations", "A list of who may enter areas with the systems", "&ndash;", 8),
      ("03.10.07", "Physical access control", "Locks and visitor control for those areas", "&ndash;", 8),
      ("03.13.01", "Boundary protection", "Firewall at the internet edge; control what goes in and out", "9", 2),
      ("03.14.01", "Flaw remediation", "Apply security updates promptly", "2", 2),
      ("03.14.02", "Malicious code protection", "Anti-malware that updates and scans", "3", 2)]


def body():
    l1_rows = "".join(f'<tr><td class="nw">{i}</td><td class="nw">{n}</td><td>{w}</td><td class="nw">{b}</td></tr>' for i, n, w, b, _ in L1)
    comp = [("CyberSecure Canada", "Canadian small and medium organizations wanting proof of the baseline", "CAN/DGSI 104 (National Standard of Canada built on the Cyber Centre baseline controls)", "Audit by an accredited certification body", "Voluntary"),
            ("CPCSC Level 1", "Suppliers on Government of Canada defence contracts that require it", "13 controls from ITSP.10.171", "Annual self-assessment", "Mandatory where the contract requires it"),
            ("CPCSC Level 2", "Defence suppliers handling more sensitive information", "98 controls from ITSP.10.171", "External assessment by an accredited certification body, plus annual affirmation", "Mandatory where required"),
            ("CPCSC Level 3", "The most sensitive defence work", "130+ controls", "Assessment by National Defence, plus annual affirmation", "Mandatory where required"),
            ("ISO/IEC 27001", "Firms whose customers want an international management-system certificate", "Information security management system plus controls", "Audit by an accredited certification body", "Voluntary; larger effort"),
            ("SOC 2 report", "Software, cloud and IT service providers, often for U.S. customers", "Trust services criteria", "Attestation report by a public accountant", "Voluntary; customer-driven")]
    comp_rows = "".join(f'<tr><td class="nw"><strong>{a}</strong></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>' for a, b, c, d, e in comp)
    guide = """<div class="oee-calc cy8" role="group" aria-labelledby="cy8h">
<h3 id="cy8h">Try it: which certification, if any, do you need?</h3>
<p class="oee-hint">Answer four questions. This is a starting point; the contract or the customer decides what is required.</p>
<div class="cy8-q" data-k="def"><p>Do you bid on or supply Government of Canada defence or security contracts?</p><span class="cy2-opts"><label><input type="radio" name="cy8-def" value="y"><span>Yes</span></label><label><input type="radio" name="cy8-def" value="p"><span>Planning to</span></label><label><input type="radio" name="cy8-def" value="n"><span>No</span></label></span></div>
<div class="cy8-q" data-k="us"><p>Do you supply the U.S. Department of Defense, directly or through a prime contractor?</p><span class="cy2-opts"><label><input type="radio" name="cy8-us" value="y"><span>Yes</span></label><label><input type="radio" name="cy8-us" value="n"><span>No</span></label></span></div>
<div class="cy8-q" data-k="q"><p>Do customers send security questionnaires or ask for proof of cyber security?</p><span class="cy2-opts"><label><input type="radio" name="cy8-q" value="y"><span>Often</span></label><label><input type="radio" name="cy8-q" value="s"><span>Sometimes</span></label><label><input type="radio" name="cy8-q" value="n"><span>No</span></label></span></div>
<div class="cy8-q" data-k="svc"><p>Do you provide software, cloud or IT services that hold your customers&rsquo; data?</p><span class="cy2-opts"><label><input type="radio" name="cy8-svc" value="y"><span>Yes</span></label><label><input type="radio" name="cy8-svc" value="n"><span>No</span></label></span></div>
<div id="cy8-out" aria-live="polite"></div>
</div>"""
    return f"""{F.CSS}<link rel="stylesheet" href="../assets/css/cyber.css">
<p>Sooner or later a customer asks a small business to prove it takes security seriously: a questionnaire from a large manufacturer, a clause in a government contract, a question at renewal. The earlier parts of this series covered the controls themselves. This last part explains the Canadian certifications that prove them, which one, if any, you need, and how to answer customer questionnaires without starting from scratch each time.</p>

<h2>Why customers are asking</h2>
<p>Large companies have learned that their suppliers are a way in. Verizon&rsquo;s 2026 report found a third party involved in 48% of breaches, up 60% on the year before.{C.cite("dbir26")} A supplier that holds drawings, pricing or access to a customer&rsquo;s systems is part of that customer&rsquo;s risk, so customers now ask suppliers to show their controls, and governments are writing requirements into contracts.</p>

<h2>CyberSecure Canada</h2>
<p>CyberSecure Canada is the national certification program designed for small and medium-sized organizations. It is voluntary.{C.cite("isedinfo")} Two things have changed since it launched in 2019, and many guides are out of date:</p>
<ul>
<li><strong>The program authority.</strong> Since March 31, 2023, Innovation, Science and Economic Development Canada is no longer the program authority; information on the program is now on the Standards Council of Canada&rsquo;s site.{C.cite("ised")}</li>
<li><strong>The standard.</strong> Certification is now against CAN/DGSI 104, <em>Baseline Cyber Security Controls for Small and Medium Organizations</em>, a National Standard of Canada maintained by the Digital Governance Standards Institute, first published in 2021 (as CAN/CIOSC 104), reaffirmed in 2024 and revised in 2026.{C.cite("dgsi")} It builds on the Cyber Centre&rsquo;s baseline controls described in {C.series_link(2)}, with criteria in areas such as governance, risk management, access control, patching, incident response and secure configuration.{C.cite("lexpert")}</li>
</ul>
<p>An accredited certification body checks that you have put the controls in place.{C.cite("isedinfo")} When the program launched, certification was granted for two years.{C.cite("blg19")}{C.cite("isedinfo")} Ask a certification body for the current terms, scope and price before you start. For a small business whose customers want independent proof of good basic security, CyberSecure Canada is usually a lighter undertaking than ISO 27001.</p>

<h2>The Canadian Program for Cyber Security Certification (CPCSC)</h2>
<p>The CPCSC is the mandatory certification for suppliers on Government of Canada defence contracts that require it, managed by Public Services and Procurement Canada. It has three levels: Level 1 is an annual self-assessment of 13 controls; Level 2 is an external assessment by an accredited certification body covering 98 controls, with an annual affirmation; Level 3 is an assessment by National Defence covering more than 130 controls. Level 1 became available in April 2026; Levels 2 and 3 are still being developed.{C.cite("cpcscov")} Level 1 is to be required in select defence contracts from summer 2026, and Level 2 will require an external assessment every three years.{C.cite("cpcscnews")}</p>
<p>A few practical points from the government&rsquo;s guidance: the Level 1 self-assessment is required at contract award, not during bidding; you can complete it with the government&rsquo;s online tool or attest without it; and the government may accept a valid U.S. Cybersecurity Maturity Model Certification (CMMC) case by case, once it confirms the assessment covers the required scope.{C.cite("cpcscl1")} The guidance also asks you to record the self-assessment and its expiry date in your CanadaBuys supplier profile and when you submit a bid, so complete it before bidding on a contract that requires it. The controls come from the Cyber Centre&rsquo;s standard ITSP.10.171 for protecting specified information outside government systems.{C.cite("itsp171")}</p>
<p class="oee-cap">Table 1. The 13 CPCSC Level 1 controls in plain words</p>
<table>
<tr><th>ID</th><th>Control</th><th>What it means for a small supplier</th><th>Baseline control</th></tr>
{l1_rows}
</table>
<p>Source: control IDs and names from Public Services and Procurement Canada;{C.cite("cpcscov")} plain-word summaries and the mapping to the Cyber Centre baseline controls are ours; &ldquo;partly&rdquo; means the baseline control covers only some of the CPCSC requirement. Two Level 1 controls, physical access authorizations and physical access control, have no equivalent in the baseline controls: lock the office and any server or network cupboard, keep a list of who has keys or codes, and sign visitors in.</p>
<p>A business that has the baseline controls in place has most of CPCSC Level 1 covered. The Digital Governance Council has published a guide relating CAN/DGSI 104 to CPCSC Level 1 for exactly this reason.{C.cite("dgcguide")}</p>

<h2>Other frameworks customers mention</h2>
<p class="oee-cap">Table 2. Certifications and reports compared</p>
<table>
<tr><th>Scheme</th><th>Who it suits</th><th>What it covers</th><th>How it is checked</th><th>Status</th></tr>
{comp_rows}
</table>
{guide}

<h2>Answering customer questionnaires</h2>
<p>Security questionnaires vary in length but ask about the same things. Answer them once, properly, and reuse the answers:</p>
<ol>
<li><strong>Build an evidence pack</strong>: your policies (even short ones), the multi-factor report, the backup and restore test record, training records, the incident response plan, insurance certificate and, if you have one, your certificate.</li>
<li><strong>Keep a master answer sheet</strong> mapped to the baseline controls, with the date each answer was checked and who checked it.</li>
<li><strong>Answer truthfully and precisely.</strong> &ldquo;Multi-factor is enforced for all users of Microsoft 365, checked monthly&rdquo; is better than &ldquo;yes&rdquo;. If something is in progress, give the date it will be done.</li>
<li><strong>Do not overclaim.</strong> The answers can become contract terms, and a false answer is a bigger problem than a gap with a plan.</li>
<li><strong>Use a certificate where it fits.</strong> Some customers accept CyberSecure Canada or another certificate in place of part of the questionnaire; ask.</li>
</ol>
<p>The <a href="{C.ASSESS}">Cyber Readiness Assessment</a> scores you against the Cyber Centre&rsquo;s baseline controls and shows your readiness for the 13 CPCSC Level 1 controls, which makes a good first draft of the evidence pack.</p>

<h2>The series</h2>
{C.series_list(8)}

<div class="oee-takeaway"><p><strong>Takeaway.</strong> Customers and governments now ask suppliers for proof. For most Canadian small businesses that means the baseline controls, certified if needed through CyberSecure Canada against CAN/DGSI 104; for defence suppliers it means the CPCSC, starting with the Level 1 self-assessment of 13 controls, most of which the baseline already covers. Keep an evidence pack and a master answer sheet, answer precisely, and never overclaim.</p></div>
{C.NOTE}{JS}"""


def article():
    b, order = C.finalize(body())
    b += C.sources_html(order) + C.related_html([C.SLUGS[2], C.SLUGS[7], C.SLUGS[1]])
    return dict(slug=SLUG, title="CyberSecure Canada, CPCSC and Customer Questionnaires: Which Cyber Certification Do You Need?",
                desc="CyberSecure Canada and CAN/DGSI 104, the CPCSC and its 13 Level 1 controls, ISO 27001 and SOC 2, and how to answer customer security questionnaires.",
                cats=["digital-technology"], tags=["CyberSecure Canada", "CAN/DGSI 104", "CPCSC", "ITSP.10.171", "cyber certification", "security questionnaire", "defence suppliers"],
                body=F.nowrap(b.strip(), [(1, 1, 40), (2, 0, 30)]), date=DATE, author="Quak Foo Lee", read="10 min read",
                series=C.SER(8), cover_label="Cybersecurity for SMEs", related=[C.SLUGS[2], C.SLUGS[7]])


if __name__ == "__main__":
    a = article()
    json.dump(a, open(os.path.join(HERE, SLUG + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", SLUG, "| desc", len(a["desc"]), "| title", len(a["title"]))
