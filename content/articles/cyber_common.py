"""Shared pieces for the Cybersecurity series (V5.89 draft): slugs, series label, numbered citations, sources, series map.

Citations: write C.cite("key") in a body; finalize(body) numbers them in order of first use, and sources_html()
lists them in the same order. Keys are in SOURCES.
"""
import re

SER_NAME = "Cybersecurity series"
OF = 8
SLUGS = {1: "why-attackers-target-small-businesses-and-what-an-incident-costs",
         2: "cybersecurity-for-small-businesses-tips-and-best-practices",          # existing address, reworked as Part 2
         3: "ransomware-proof-backups-for-small-businesses",
         4: "business-email-compromise-and-payment-fraud-for-small-businesses",
         5: "identity-and-access-mfa-passwords-and-leavers",
         6: "one-page-cyber-incident-response-plan-for-small-businesses",
         7: "cyber-insurance-for-small-businesses-in-canada",
         8: "cybersecure-canada-and-cpcsc-certification-for-small-businesses"}
PARTS = [(1, "Why attackers target small businesses, and what one bad week costs"),
         (2, "The baseline controls that stop most attacks"),
         (3, "Backups that survive ransomware"),
         (4, "Business email compromise and payment fraud"),
         (5, "Identity and access: MFA, passwords and leavers"),
         (6, "Incident response on one page"),
         (7, "Cyber insurance: what underwriters now ask for"),
         (8, "Certification and pressure from customers")]
ASSESS = "../cyber-readiness-assessment.html"
COURSE = "../challenge-page/cybersecurity-and-ransomware-basics-for-smes.html"


def SER(n): return {"name": SER_NAME, "part": n, "of": OF}


SOURCES = {
    "sc25": ("Statistics Canada, The Daily: Canadian Survey of Cyber Security and Cybercrime, 2025 results (October 21, 2026)",
             "https://www150.statcan.gc.ca/n1/daily-quotidien/261021/dq261021b-eng.htm"),
    "rto": ("Canadian Centre for Cyber Security: Ransomware Threat Outlook 2025 to 2027",
            "https://www.cyber.gc.ca/en/guidance/ransomware-threat-outlook-2025-2027"),
    "dbir25": ("Verizon: 2025 Data Breach Investigations Report, Small- and Medium-Sized Business Snapshot",
               "https://www.verizon.com/business/resources/infographics/2025-dbir-smb-snapshot.pdf"),
    "dbir26": ("Verizon: 2026 Data Breach Investigations Report and Breach Impact Study, key findings for SMBs",
               "https://www.verizon.com/business/resources/infographics/2026-dbir-bis-smb-revenue-losses.pdf"),
    "sophos": ("Sophos: The State of Ransomware 2025", "https://www.sophos.com/en-us/blog/the-state-of-ransomware-2025"),
    "mfa": ("Meyer et al. (Microsoft): How effective is multifactor authentication at deterring cyberattacks? (2023)",
            "https://arxiv.org/abs/2305.00945"),
    "base": ("Canadian Centre for Cyber Security: Baseline cyber security controls for small and medium organizations (V1.2)",
             "https://cyber.gc.ca/en/guidance/baseline-cyber-security-controls-small-and-medium-organizations"),
    "top": ("Canadian Centre for Cyber Security: Top measures to enhance cyber security for small and medium organizations (ITSAP.10.035)",
            "https://cyber.gc.ca/en/guidance/top-measures-enhance-cyber-security-small-and-medium-organizations-itsap10035"),
    "csc": ("Innovation, Science and Economic Development Canada: CyberSecure Canada", "https://ised-isde.canada.ca/site/cybersecure-canada/en"),
    "cpcsc1": ("Public Services and Procurement Canada: Government of Canada introduces Level 1 of the CPCSC (April 2026)",
               "https://www.canada.ca/en/public-services-procurement/news/2026/04/government-of-canada-introduces-level-1-of-canadian-program-for-cyber-security-certification.html"),
    "cpcsc": ("Public Services and Procurement Canada: Cyber security certification for defence suppliers in Canada",
              "https://www.canada.ca/en/public-services-procurement/services/industrial-security/security-requirements-contracting/cyber-security-certification-defence-suppliers-canada.html"),
    "opc": ("Office of the Privacy Commissioner of Canada: What you need to know about mandatory reporting of breaches of security safeguards",
            "https://www.priv.gc.ca/en/privacy-topics/privacy-breaches/respond-to-a-privacy-breach-at-your-business/gd_pb_201810/"),
    "backup": ("Canadian Centre for Cyber Security: Tips for backing up your information (ITSAP.40.002, June 2024)",
               "https://www.cyber.gc.ca/en/guidance/tips-backing-your-information-itsap40002"),
    "veeam": ("SC Media: Ransomware report finds 43% of data unrecoverable after attack (on Veeam's 2024 Ransomware Trends Report)", "https://www.scworld.com/news/ransomware-report-finds-43-of-data-unrecoverable-after-attack"),
    "ms": ("Microsoft Canada: Microsoft security pricing for small and medium businesses (prices checked November 2026)",
           "https://microsoft.com/en-ca/security/small-medium-business/pricing"),
    "cafc25": ("Canadian Anti-Fraud Centre: Top 10 frauds in 2025", "https://antifraudcentre-centreantifraude.ca/features-vedette/2026/02/top-fraud-2025-fraudes-plus-courantes-eng.htm"),
    "cafc26": ("Canadian Anti-Fraud Centre: Fraud trends, first 6 months of 2026", "https://antifraudcentre-centreantifraude.ca/features-vedette/2026/08/fraud-trends-tendances-matiere-fraude-eng.htm"),
    "cafcrec": ("Canadian Anti-Fraud Centre: partners assist in $3.5M recovery linked to payment redirection fraud (May 2026)", "https://antifraudcentre-centreantifraude.ca/news-nouvelles/2026/2026-05-13-eng.htm"),
    "rcmpbec": ("RCMP: Business email compromise (BEC)", "https://rcmp.ca/en/federal-policing/cybercrime/cyber-features/business-email-compromise"),
    "mfaguide": ("Canadian Centre for Cyber Security: Secure your accounts and devices with multi-factor authentication (ITSAP.30.030)", "https://cyber.gc.ca/en/guidance/secure-your-accounts-and-devices-multi-factor-authentication-itsap30030"),
    "pass": ("Canadian Centre for Cyber Security: Best practices for passphrases and passwords (ITSAP.30.032)", "https://cyber.gc.ca/en/guidance/best-practices-passphrases-and-passwords-itsap30032"),
    "aitm": ("Canadian Centre for Cyber Security: adversary-in-the-middle phishing and phishing-resistant MFA (ITSM.30.031)", "https://www.cyber.gc.ca/sites/default/files/itsm.30.031-e.pdf"),
    "gcmfa": ("Government of Canada: Guideline on multi-factor authentication", "https://www.canada.ca/en/government/system/digital-government/guideline-multi-factor-authentication.html"),
    "irp": ("Canadian Centre for Cyber Security: Developing your incident response plan (ITSAP.40.003)", "https://cyber.gc.ca/en/guidance/developing-your-incident-response-plan-itsap40003"),
    "irpsme": ("Canadian Centre for Cyber Security: Small and medium organizations, develop an incident response plan", "https://www.cyber.gc.ca/en/develop-incident-response-plan"),
    "mcc26": ("McCarthy T\u00e9trault: Navigating the legislative landscape on data breaches, 2026 data breach insights part 3", "https://www.mccarthy.ca/en/insights/publications/navigating-the-legislative-landscape-on-data-breaches-2026-data-breach-insights-part-3"),
    "bdp": ("Burnet, Duckworth & Palmer LLP: How to handle mandatory breach notifications under Canadian privacy law", "https://www.bdplaw.com/insights/how-to-handle-mandatory-breach-notifications-under-canadian-privacy-law"),
    "ibc26": ("Insurance Bureau of Canada: The Canadian Cyber Insurance Market (October 2026)", "https://a.storyblok.com/f/339220/x/18b488bdaf/the-canadian-cyber-insurance-market-2026.pdf"),
    "ibcsur": ("Insurance Bureau of Canada: Canadian small businesses are underprepared for cyber attacks, survey shows (2025)", "https://www.ibc.ca/news-insights/news/canadian-small-businesses-are-underprepared-for-cyber-attacks-survey-shows"),
    "mccins": ("McCarthy T\u00e9trault: Cyber insurance trends, 2026 privacy breach insights part 5", "https://www.mccarthy.ca/en/insights/publications/cyber-insurance-trends-2026-privacy-breach-insights-part-5"),
    "ised": ("Innovation, Science and Economic Development Canada: CyberSecure Canada (program authority moved to the Standards Council of Canada)", "https://ised-isde.canada.ca/site/cybersecure-canada/"),
    "dgsi": ("Digital Governance Standards Institute: CAN/DGSI 104, Baseline Cyber Security Controls for Small and Medium Organizations", "https://dgc-cgn.org/product/can-dgsi-104/"),
    "dgcguide": ("Digital Governance Council: Practical guide to navigating CAN/DGSI 104 and CPCSC Level 1", "https://dgc-cgn.org/product/practical-guide-to-navigating-can-dgsi-104-and-cpcsc-level-1/"),
    "cpcscov": ("Public Services and Procurement Canada: CPCSC program overview and the 13 Level 1 controls", "https://www.canada.ca/en/public-services-procurement/services/industrial-security/security-requirements-contracting/cyber-security-certification-defence-suppliers-canada/program-overview.html"),
    "cpcscl1": ("Public Services and Procurement Canada: How to meet Level 1 cyber security certification requirements", "https://www.canada.ca/en/public-services-procurement/services/industrial-security/security-requirements-contracting/cyber-security-certification-defence-suppliers-canada/meet-level1-certification-requirements.html"),
    "cpcscnews": ("Public Services and Procurement Canada: Canadian Program for Cyber Security Certification, Level 1 (news release, April 2026)", "https://www.canada.ca/en/public-services-procurement/news/2026/04/canadian-program-for-cyber-security-certification-level-1.html"),
    "itsp171": ("Canadian Centre for Cyber Security: Protecting specified information in non-Government of Canada systems and organizations (ITSP.10.171)", "https://www.cyber.gc.ca/en/guidance/protecting-specified-information-non-government-canada-systems-and-organizations-itsp10171"),
    "isedinfo": ("Innovation, Science and Economic Development Canada: CyberSecure Canada information sheet", "https://ised-isde.canada.ca/site/cybersecure-canada/en/node/13"),
    "blg19": ("BLG: Ready, set, certify: Canada's new CyberSecure Canada certification program (2019)", "https://www.blg.com/en/insights/2019/08/ready-set-certify-canadas-new-cybersecure-canada-certification-program"),
    "lexpert": ("Lexpert: Digital Governance Council rolls out practical guide on cybersecurity", "https://www.lexpert.ca/news/technology-law/digital-governance-council-rolls-out-practical-guide-on-cybersecurity/394619"),
    "playbook": ("Canadian Centre for Cyber Security: Ransomware playbook (ITSM.00.099)",
                 "https://www.cyber.gc.ca/en/guidance/ransomware-playbook-itsm00099"),
}

NOTE = ('<p class="oee-note"><em>The businesses, figures and costs in the worked examples are illustrative, with round-number inputs. '
        'They do not describe any real company. Survey figures are the publishers&rsquo; own. This series is general guidance, not legal advice; '
        'check privacy and reporting duties for your province and sector.</em></p>')


def cite(key):
    assert key in SOURCES, key
    return f"@@CITE:{key}@@"


def finalize(body):
    """Number the citations in order of first use, and link plain "Part&nbsp;N" mentions to the other parts.
    Returns (body, ordered keys)."""
    m = re.search(r"<strong>Part (\d): [^<]*</strong> \(this article\)", body)
    cur = int(m.group(1)) if m else 0
    body = re.sub(r'(?<![>"])Part&nbsp;([1-8])(?!</a>)',
                  lambda mo: mo.group(0) if int(mo.group(1)) == cur else series_link(int(mo.group(1))), body)
    order = []
    def rep(mo):
        k = mo.group(1)
        if k not in order: order.append(k)
        n = order.index(k) + 1
        return f'<sup class="cite"><a href="#src-{n}" aria-label="Source {n}">[{n}]</a></sup>'
    return re.sub(r"@@CITE:(\w+)@@", rep, body), order


def sources_html(order):
    li = "".join(f'<li id="src-{i}"><a href="{SOURCES[k][1]}" rel="noopener" target="_blank">{SOURCES[k][0]}</a></li>'
                 for i, k in enumerate(order, 1))
    return f'<h2>Sources</h2>\n<p>Figures checked November 2026.</p>\n<ol class="cy-src">{li}</ol>'


def related_html(items):
    titles = {SLUGS[n]: f"Part {n}: {t}" for n, t in PARTS if n in SLUGS}
    titles["agent-security-and-identity-prompt-injection-least-privilege-credentials-audit"] = "Agent security and identity: prompt injection, least privilege and credentials"
    titles["management-of-change-for-small-plants"] = "Management of change for small plants"
    return "<h2>Related reading</h2><ul>" + "".join(f'<li><a href="../post/{s}.html">{titles.get(s, s)}</a></li>' for s in items) + "</ul>"


def series_link(n, text=None):
    return f'<a href="{SLUGS[n]}.html">{text or "Part&nbsp;" + str(n)}</a>'


def series_list(cur):
    out = []
    for n, t in PARTS:
        if n == cur: out.append(f"<li><strong>Part {n}: {t}</strong> (this article)</li>")
        elif n in SLUGS: out.append(f'<li><a href="{SLUGS[n]}.html">Part {n}: {t}</a></li>')
        else: out.append(f"<li>Part {n}: {t} <span class=\"muted\">(coming soon)</span></li>")
    return '<ol class="cy-series" style="list-style:none;padding-left:0">' + "".join(out) + "</ol>"


def build(body_fn, extra_after=""):
    """body_fn() -> body with @@CITE@@ markers. Appends sources and related reading."""
    b, order = finalize(body_fn())
    return b, order
