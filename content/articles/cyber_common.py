"""Shared pieces for the Cybersecurity series (V5.89 draft): slugs, series label, numbered citations, sources, series map.

Citations: write C.cite("key") in a body; finalize(body) numbers them in order of first use, and sources_html()
lists them in the same order. Keys are in SOURCES.
"""
import re

SER_NAME = "Cybersecurity series"
OF = 8
SLUGS = {1: "why-attackers-target-small-businesses-and-what-an-incident-costs",
         2: "cybersecurity-for-small-businesses-tips-and-best-practices",          # existing address, reworked as Part 2
         3: "ransomware-proof-backups-for-small-businesses"}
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
    "rto": ("Canadian Centre for Cyber Security: Ransomware Threat Outlook 2025 to 2027 (January 2026)",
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
    "veeam": ("Veeam: 2024 Ransomware Trends Report", "https://www.veeam.com/analyst-reports/2024-ransomware-trends-report_wp.pdf"),
    "ms": ("Microsoft Canada: Microsoft security pricing for small and medium businesses (prices checked November 2026)",
           "https://microsoft.com/en-ca/security/small-medium-business/pricing"),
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
    """Number the citations in order of first use. Returns (body, ordered keys)."""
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
    titles = {SLUGS[n]: t for n, t in PARTS if n in SLUGS}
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
