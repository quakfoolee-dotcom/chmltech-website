"""Source for content/courses/cyber-certification.json (run: python3 content/courses/src/cyber_certification.py)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write

M1 = [
step("Why customers and governments ask for proof", 6, """
<p>Sooner or later a customer asks a small business to prove it takes security seriously: a questionnaire from a large manufacturer, a clause in a government contract, a question at insurance renewal. Knowing why they ask helps you answer well and choose the right certification, if you need one at all.</p>
<h3>Suppliers are a way in</h3>
<p>Large organizations have learned that attackers reach them through smaller suppliers. Verizon's 2026 Data Breach Investigations Report found a third party involved in 48% of breaches, up 60% on the year before. A supplier that holds a customer's drawings, pricing or personal information, or has access to its systems, is part of that customer's risk.</p>
<h3>Three kinds of request</h3>
<ul><li><strong>Questionnaires:</strong> a customer sends a list of security questions, from ten to several hundred, before or during a contract.</li>
<li><strong>Contract clauses:</strong> a contract requires specific controls, breach notification within a set time, or a certification.</li>
<li><strong>Certification requirements:</strong> a buyer, most notably the Government of Canada for certain defence contracts, requires a named certification at a set level.</li></ul>
<h3>Proof, not promises</h3>
<p>Each request asks the same underlying question: can you show that basic security controls are in place and working? A certification is one way to show it, because an independent party (or, for a self-assessment, your signed attestation) stands behind the answer. Good records are the other way: policies, reports and test results that back up what you say.</p>
<h3>What this course covers</h3>
<p>You will learn the Canadian schemes small businesses meet most often, CyberSecure Canada and the Canadian Program for Cyber Security Certification (CPCSC), and how they relate to the Cyber Centre's baseline controls, ISO/IEC 27001, SOC 2 and the U.S. CMMC. Then you will decide which one, if any, fits your business, prepare the evidence and answer questionnaires without starting from scratch each time. Requirements change, so always confirm the current terms with the program, the contract or the certification body. This course is general guidance, not legal or procurement advice.</p>
""", ["Customers ask for proof because suppliers are a common route into larger organizations.", "Requests come as questionnaires, contract clauses or named certification requirements.", "Certifications and good records both serve as proof that controls are in place."],
 "List every customer, contract or insurer that has asked about your security in the last two years, and what they asked for.",
 "Why do large customers increasingly ask suppliers to prove their security?", ["New federal privacy law requires every buyer to audit suppliers", "Attackers often reach large organizations through suppliers", "Insurers will not cover a company whose suppliers lack ISO 27001", "Certification lets customers stop doing their own security work"], 1,
 "Third parties are involved in a large share of breaches, so suppliers are part of a customer's risk."),
step("The Cyber Centre baseline controls: the foundation", 7, """
<p>CyberSecure Canada, and most customer questionnaires, build on one foundation: the <strong>Baseline Cyber Security Controls for Small and Medium Organizations</strong> published by the Canadian Centre for Cyber Security (the Cyber Centre). If you understand the baseline, the certifications make sense.</p>
<h3>What the baseline contains</h3>
<p>The baseline starts with organizational controls (your size, which IT is in scope, what your information and systems are worth, the threat you face and how much to invest) and then sets out 13 controls:</p>
<table><thead><tr><th>#</th><th>Control area</th></tr></thead><tbody>
<tr><td>1</td><td>Develop an incident response plan</td></tr>
<tr><td>2</td><td>Automatically patch operating systems and applications</td></tr>
<tr><td>3</td><td>Enable security software</td></tr>
<tr><td>4</td><td>Securely configure devices</td></tr>
<tr><td>5</td><td>Use strong user authentication</td></tr>
<tr><td>6</td><td>Provide employee awareness training</td></tr>
<tr><td>7</td><td>Back up and encrypt data</td></tr>
<tr><td>8</td><td>Secure mobility</td></tr>
<tr><td>9</td><td>Establish basic perimeter defences</td></tr>
<tr><td>10</td><td>Secure cloud and outsourced IT services</td></tr>
<tr><td>11</td><td>Secure websites</td></tr>
<tr><td>12</td><td>Implement access control and authorization</td></tr>
<tr><td>13</td><td>Secure portable media</td></tr>
</tbody></table>
<h3>Why it matters for certification</h3>
<ul><li><strong>CyberSecure Canada</strong> certifies against a National Standard of Canada built on the baseline controls.</li>
<li><strong>CPCSC Level 1</strong> uses 13 controls from a different Cyber Centre standard, but a business with the baseline in place has most of them covered.</li>
<li>Customer questionnaires usually ask about the same areas: MFA, patching, backups, training and incident response.</li></ul>
<p>The baseline is free to read and is written for organizations without a security team. The free Cyber Readiness Assessment on the Chmltech website scores your business against it and shows your readiness for CPCSC Level 1, which is a useful starting point before any certification.</p>
""", ["The Cyber Centre's baseline controls are the foundation for most Canadian SME schemes.", "The baseline has organizational controls plus 13 control areas.", "Having the baseline in place covers most of CPCSC Level 1 and most questionnaire topics."],
 "Score your business against the 13 baseline control areas: in place, partly, or not yet. Keep the list; you will use it throughout this course.",
 "Why is the Cyber Centre's baseline a useful starting point before any certification?", ["It is the only standard Canadian buyers accept for any contract", "CyberSecure Canada builds on it, and it covers most questionnaires", "Meeting it automatically grants CyberSecure Canada certification", "It replaces the CPCSC Level 1 self-assessment for defence work"], 1,
 "CyberSecure Canada builds on it and it covers most CPCSC Level 1 and questionnaire topics."),
step("The schemes you will meet", 7, """
<p>Several schemes appear in customer requests. They differ in who they suit, what they cover and how they are checked.</p>
<table><thead><tr><th>Scheme</th><th>Who it suits</th><th>What it covers</th><th>How it is checked</th><th>Status</th></tr></thead><tbody>
<tr><td>CyberSecure Canada</td><td>Canadian small and medium organizations wanting proof of the baseline</td><td>CAN/DGSI 104, a National Standard of Canada built on the Cyber Centre baseline</td><td>Audit by an accredited certification body</td><td>Voluntary</td></tr>
<tr><td>CPCSC Level 1</td><td>Suppliers on Government of Canada defence contracts that require it</td><td>13 controls from ITSP.10.171</td><td>Annual self-assessment</td><td>Mandatory where the contract requires it</td></tr>
<tr><td>CPCSC Level 2</td><td>Defence suppliers handling more sensitive information</td><td>98 controls from ITSP.10.171</td><td>External assessment by an accredited certification body, plus annual affirmation</td><td>Mandatory where required</td></tr>
<tr><td>CPCSC Level 3</td><td>The most sensitive defence work</td><td>130+ controls</td><td>Assessment by National Defence, plus annual affirmation</td><td>Mandatory where required</td></tr>
<tr><td>ISO/IEC 27001</td><td>Firms whose customers want an international management-system certificate</td><td>Information security management system plus controls</td><td>Audit by an accredited certification body</td><td>Voluntary; larger effort</td></tr>
<tr><td>SOC 2 report</td><td>Software, cloud and IT service providers, often for U.S. customers</td><td>Trust services criteria</td><td>Attestation report by a public accountant</td><td>Voluntary; customer-driven</td></tr>
</tbody></table>
<h3>Self-assessment, certification and attestation</h3>
<ul><li><strong>Self-assessment:</strong> you check yourself against the controls and attest that you meet them. Quick and inexpensive, but your signature carries the weight, and a false attestation has consequences.</li>
<li><strong>Certification:</strong> an accredited body audits you and issues a certificate if you meet the standard.</li>
<li><strong>Attestation report:</strong> for SOC 2, an accountant examines your controls and issues a report that customers read.</li></ul>
<p>The figure compares the three CPCSC levels. The matrix lab after the next lesson asks you to place the schemes by effort and the assurance they give customers.</p>
""", ["CyberSecure Canada is voluntary and audited; CPCSC is mandatory where a defence contract requires it.", "CPCSC has three levels with 13, 98 and 130+ controls.", "ISO 27001 and SOC 2 are larger, customer-driven efforts."],
 "For each scheme in the table, write yes, maybe or no: has any customer or contract asked for it?",
 "How is CPCSC Level 1 checked?", ["An external audit by an accredited body", "An annual self-assessment of 13 controls", "An assessment by National Defence staff", "A SOC 2 report by a public accountant"], 1,
 "Level 1 is an annual self-assessment; Level 2 is external and Level 3 is assessed by National Defence."),
step("Which one, if any, do you need?", 7, """
<p>The right answer depends on who your customers are and what they ask. Many small businesses need no certification at all: good controls and a solid evidence pack answer their customers' questions.</p>
<h3>Four questions</h3>
<ol><li><strong>Do you bid on or supply Government of Canada defence or security contracts?</strong> If a contract requires CPCSC, you need the level it names. Level 1 is a self-assessment you can prepare for now.</li>
<li><strong>Do you supply the U.S. Department of Defense, directly or through a prime contractor?</strong> You may need the U.S. Cybersecurity Maturity Model Certification (CMMC). The Government of Canada may accept a valid CMMC case by case for CPCSC, once it confirms the assessment covers the required scope.</li>
<li><strong>Do customers send security questionnaires or ask for proof?</strong> If often, CyberSecure Canada can give independent proof of good basic security with less effort than ISO 27001. Ask your customers whether they would accept it in place of part of their questionnaire.</li>
<li><strong>Do you provide software, cloud or IT services that hold customers' data?</strong> Customers, especially in the U.S. or larger enterprises, may expect ISO 27001 or a SOC 2 report.</li></ol>
<h3>Let the customer decide</h3>
<p>The contract or the customer decides what is required. Before investing, ask the customer directly: which certification, at what level, by when, and whether anything else would satisfy them. Get the answer in writing.</p>
<h3>Don't buy more than you need</h3>
<p>Choosing ISO 27001 when a customer only needs answers to a questionnaire costs time and money for little benefit. Choosing nothing when a defence contract requires CPCSC can cost you the contract. Match the scheme to a real requirement, and build the baseline controls regardless, because they protect you whichever scheme you choose.</p>
<p>Try the matrix lab: place six options on a grid of effort against the assurance they give customers.</p>
""", ["Many small businesses need no certification; good controls and evidence answer most requests.", "Defence work may require CPCSC or CMMC; frequent questionnaires suggest CyberSecure Canada; service providers may need ISO 27001 or SOC 2.", "Ask the customer in writing which scheme, level and date they require."],
 "Answer the four questions for your business and write down which scheme, if any, you need in the next 12 months.",
 "A customer sends a short security questionnaire once a year and has never mentioned certification. What is a sensible approach?", ["Start ISO 27001 so the questionnaire never has to be answered again", "Answer from a kept-up evidence pack and ask if a certificate is needed", "Answer yes to every question to keep the relationship running smoothly", "Ask the customer to send its own questionnaire answers to compare"], 1,
 "Match effort to the real requirement; an evidence pack answers most questionnaires."),
]

M2 = [
step("CyberSecure Canada: what it is today", 7, """
<p>CyberSecure Canada is the national certification program designed for small and medium-sized organizations. It is voluntary. Many guides written when it launched in 2019 are out of date, so start with the current facts.</p>
<h3>What has changed</h3>
<ul><li><strong>The program authority:</strong> since March 31, 2023, Innovation, Science and Economic Development Canada (ISED) is no longer the program authority. Information on the program is now on the Standards Council of Canada's site.</li>
<li><strong>The standard:</strong> certification is against <strong>CAN/DGSI 104, Baseline Cyber Security Controls for Small and Medium Organizations</strong>, a National Standard of Canada maintained by the Digital Governance Standards Institute. It was first published in 2021 (as CAN/CIOSC 104), reaffirmed in 2024 and revised in 2026.</li></ul>
<h3>What the standard covers</h3>
<p>CAN/DGSI 104 builds on the Cyber Centre's baseline controls. Public descriptions of the standard show it is organized in two levels and adds requirements such as leadership and accountability, a cyber security risk assessment and supplier security. The standard itself is available from the Digital Governance Council (listed at no charge when this course was written), so get a copy before you plan a certification; summaries are not a substitute for the requirements.</p>
<h3>How certification works</h3>
<ol><li>Get the standard and compare your controls with it (a gap assessment).</li>
<li>Close the gaps and collect evidence.</li>
<li>Choose an accredited certification body and agree the scope.</li>
<li>The certification body audits your controls and evidence.</li>
<li>If you meet the requirements, you receive a certificate; keep the controls running for surveillance and renewal.</li></ol>
<p>When the program launched, certification was granted for two years. Ask a certification body for the current terms, scope, timeline and price before you start, and get them in writing.</p>
<h3>When it fits</h3>
<p>For a small business whose customers want independent proof of good basic security, CyberSecure Canada is usually a lighter undertaking than ISO 27001, and it is built around Canadian guidance.</p>
""", ["CyberSecure Canada is voluntary; since 2023 information is on the Standards Council of Canada's site, not ISED's.", "Certification is against CAN/DGSI 104, built on the Cyber Centre baseline and revised in 2026.", "Get the standard, close gaps, then be audited by an accredited certification body."],
 "Find two accredited certification bodies for CyberSecure Canada and ask each for current scope, timeline, price and validity terms.",
 "Who audits a business for CyberSecure Canada certification?", ["The Standards Council of Canada", "An accredited certification body", "The Canadian Centre for Cyber Security", "Its largest customer's security team"], 1,
 "An accredited certification body checks that the controls are in place."),
step("The Canadian Program for Cyber Security Certification (CPCSC)", 8, """
<p>The CPCSC is the certification for suppliers on Government of Canada defence contracts that require it. It is managed by Public Services and Procurement Canada (PSPC). Unlike CyberSecure Canada, it is mandatory where a contract requires it.</p>
<h3>Three levels</h3>
<table><thead><tr><th>Level</th><th>Controls</th><th>How it is checked</th></tr></thead><tbody>
<tr><td>Level 1</td><td>13 controls</td><td>Annual self-assessment</td></tr>
<tr><td>Level 2</td><td>98 controls</td><td>External assessment by an accredited certification body, with an annual affirmation; an external assessment every three years</td></tr>
<tr><td>Level 3</td><td>More than 130 controls</td><td>Assessment by National Defence every three years, with an annual affirmation</td></tr>
</tbody></table>
<h3>Where the controls come from</h3>
<p>The controls come from the Cyber Centre's standard <strong>ITSP.10.171</strong>, for protecting specified information outside government systems. It is closely aligned with the U.S. NIST SP 800-171 used for CMMC, which is why the Government of Canada may accept a valid CMMC case by case. <strong>Specified information</strong> includes unclassified contract details not meant for public release, controlled goods information and protected information.</p>
<h3>Timing</h3>
<p>Level 1 became available in April 2026. PSPC said it would be introduced in select defence contracts beginning in summer 2026, so a solicitation you see now may already include it. Not every defence contract requires it (commercial off-the-shelf purchases may be exempt), so check each solicitation and contract. Levels 2 and 3 are still being developed. Check PSPC's current guidance before you plan, because dates and details may change.</p>
<h3>Practical points from the government's guidance</h3>
<ul><li>The Level 1 self-assessment is required at <strong>contract award</strong>, not during bidding. Completing it before you bid on a contract that requires it avoids delays.</li>
<li>PSPC offers an online self-assessment tool; using it is optional but encouraged. You can attest without it.</li>
<li>Record the self-assessment and its expiry date in your CanadaBuys supplier profile and when you submit a bid.</li>
<li>The self-assessment is annual, so plan to repeat it each year.</li></ul>
<p>The next two lessons go through the 13 Level 1 controls and how to prepare an honest self-assessment.</p>
""", ["CPCSC is mandatory for defence contracts that require it and is managed by PSPC.", "Level 1 is an annual self-assessment of 13 controls; Levels 2 and 3 are external and larger.", "Level 1 is required at contract award; record it and its expiry in your CanadaBuys profile."],
 "If you bid on federal work, log in to CanadaBuys and find where the CPCSC self-assessment and expiry date are recorded in your supplier profile.",
 "When is the CPCSC Level 1 self-assessment required?", ["When the business first registers in CanadaBuys", "At contract award, so doing it before bidding avoids delays", "Only after the first year of the contract has been delivered", "Before any bid on any federal contract, defence or not"], 1,
 "PSPC guidance says it is required at contract award; preparing it before bidding avoids delays."),
step("The 13 CPCSC Level 1 controls in plain words", 8, """
<p>Level 1 contains 13 controls. Each has an ID from ITSP.10.171. The table puts them in plain words and shows which Cyber Centre baseline control covers similar ground.</p>
<table><thead><tr><th>ID</th><th>Control</th><th>What it means for a small supplier</th><th>Baseline</th></tr></thead><tbody>
<tr><td>03.01.01</td><td>Account management</td><td>Create, change and remove accounts in a controlled way; remove leavers</td><td>12</td></tr>
<tr><td>03.01.02</td><td>Access enforcement</td><td>People can reach only what their role needs</td><td>12</td></tr>
<tr><td>03.01.20</td><td>Use of external systems</td><td>Rules for personal devices and outside systems that handle the information</td><td>8, 10</td></tr>
<tr><td>03.01.22</td><td>Publicly accessible content</td><td>Check that nothing sensitive is posted on the website or social media</td><td>11 (partly)</td></tr>
<tr><td>03.05.01</td><td>User identification, authentication and re-authentication</td><td>Everyone signs in with their own account</td><td>5, 12</td></tr>
<tr><td>03.05.02</td><td>Device identification and authentication</td><td>Only known, managed devices connect</td><td>4, 8 (partly)</td></tr>
<tr><td>03.05.03</td><td>Multi-factor authentication</td><td>A second factor beyond the password</td><td>5</td></tr>
<tr><td>03.08.03</td><td>Media sanitization</td><td>Wipe or destroy drives and devices before disposal</td><td>13 (partly)</td></tr>
<tr><td>03.10.01</td><td>Physical access authorizations</td><td>A list of who may enter areas with the systems</td><td>–</td></tr>
<tr><td>03.10.07</td><td>Physical access control</td><td>Locks and visitor control for those areas</td><td>–</td></tr>
<tr><td>03.13.01</td><td>Boundary protection</td><td>Firewall at the internet edge; control what goes in and out</td><td>9</td></tr>
<tr><td>03.14.01</td><td>Flaw remediation</td><td>Apply security updates promptly</td><td>2</td></tr>
<tr><td>03.14.02</td><td>Malicious code protection</td><td>Anti-malware that updates and scans</td><td>3</td></tr>
</tbody></table>
<p>Control IDs and names are from Public Services and Procurement Canada. The plain-word summaries and the mapping to the baseline are Chmltech's; "partly" means the baseline control covers only some of the CPCSC requirement.</p>
<h3>The two gaps</h3>
<p>Two Level 1 controls, physical access authorizations and physical access control, have no equivalent in the baseline. They are easy to meet: lock the office and any server or network cupboard, keep a list of who has keys or codes, and sign visitors in.</p>
<h3>Covered by the baseline</h3>
<p>A business with the baseline controls in place has most of Level 1 covered. The Digital Governance Council has published a guide relating CAN/DGSI 104 to CPCSC Level 1 for this reason. The classify lab after this lesson asks you to match practical tasks to the Level 1 control they support.</p>
""", ["Level 1's 13 controls cover accounts, access, external systems, public content, authentication, MFA, media, physical access, boundary, patching and malware.", "Two physical access controls have no baseline equivalent but are simple to meet.", "A business with the baseline in place has most of Level 1 covered."],
 "Mark each of the 13 Level 1 controls as met, partly met or not met in your business, with one line of evidence for each one you mark met.",
 "Which two CPCSC Level 1 controls have no equivalent in the Cyber Centre baseline controls?", ["Multi-factor authentication and flaw remediation", "Physical access authorizations and physical access control", "Account management and access enforcement controls", "Boundary protection and malicious code protection"], 1,
 "The two physical access controls are the gap; locks, a key list and visitor sign-in close it."),
step("Preparing an honest Level 1 self-assessment", 7, """
<p>A self-assessment is quick, but it is not a formality. You attest that your business meets the controls, and contracts rely on that attestation. An honest assessment backed by evidence protects you; an optimistic one creates risk.</p>
<h3>Define the scope</h3>
<p>Start by identifying where the contract's information will be stored, processed or sent: which people, devices, cloud services and locations. The controls apply to that environment. A smaller, well-defined scope is easier to protect and to assess, for example a dedicated team, folder and set of managed devices. It must still include everything that can reach the contract's information: email and collaboration tools, phones used for email, paper records, home workspaces and any IT provider staff who support those systems. PSPC's Level 1 scoping guide says a boundary too small to check a requirement honestly is likely too narrow, and asks you to write down why anything is excluded.</p>
<h3>Work through each control</h3>
<ol><li>Read the control's requirement in the government's guidance, not only the summary.</li>
<li>Describe how you meet it in one or two sentences.</li>
<li>Attach evidence: a screenshot, a report, a policy, a log or a photo.</li>
<li>Mark gaps honestly and record the fix, the owner and the date.</li></ol>
<h3>Evidence examples</h3>
<table><thead><tr><th>Control</th><th>Evidence</th></tr></thead><tbody>
<tr><td>Multifactor authentication</td><td>An admin-console report showing MFA enforced for every user</td></tr>
<tr><td>Flaw remediation</td><td>An update-compliance report from your device management tool</td></tr>
<tr><td>Account management</td><td>The leaver checklist and a list of active accounts reviewed this quarter</td></tr>
<tr><td>Physical access control</td><td>A key and code register and the visitor log</td></tr>
<tr><td>Media sanitization</td><td>Disposal certificates or a wipe log for retired drives</td></tr>
</tbody></table>
<h3>Attest only when you meet every control</h3>
<p>Do not attest to controls you have not met. Close the gaps first; most Level 1 gaps for a business with the baseline in place can often be closed within weeks. Keep the evidence for at least a year (PSPC asks for the attestation cycle or at least one year), because a customer or the government may ask for it, and you will need it again for next year's assessment.</p>
""", ["Define the scope: the people, devices, services and places that handle the contract's information.", "For each control, describe how you meet it and attach evidence; record gaps with owners and dates.", "Attest only when every control is met, and keep the evidence for next year."],
 "Draw a simple diagram of where contract information would live in your business: people, devices, cloud services and locations.",
 "What should you do if one Level 1 control is not yet met when you complete the self-assessment?", ["Attest now and note the gap so it can be fixed after award", "Close the gap first, then attest with evidence for each control", "Attest for the 12 controls that are met and leave that one out", "Ask your IT provider to sign the attestation on your behalf"], 1,
 "The attestation must be true; close the gap, then attest with evidence."),
]

M3 = [
step("ISO 27001, SOC 2 and CMMC compared", 7, """
<p>Some customers, especially larger or international ones, ask for schemes beyond the Canadian programs. Understanding them helps you judge whether a request is a real requirement and what it would take.</p>
<h3>ISO/IEC 27001</h3>
<p>An international standard for an <strong>information security management system (ISMS)</strong>: a way of running security with defined scope, risk assessment, policies, controls, internal audit and management review. Certification is by an accredited certification body, with surveillance audits between recertifications. It suits firms whose customers want an internationally recognized certificate. For a small business, it is a substantially larger effort than CyberSecure Canada, because the management system itself must be built and run.</p>
<h3>SOC 2</h3>
<p>Not a certification but an <strong>attestation report</strong> by a public accountant against trust services criteria such as security, availability and confidentiality. A Type 1 report covers whether controls are suitably designed at a point in time; a Type 2 report also tests how they operated over a period, typically 6 to 12 months. It is mostly requested of software, cloud and IT service providers, often by U.S. customers.</p>
<h3>CMMC</h3>
<p>The U.S. <strong>Cybersecurity Maturity Model Certification</strong> applies to suppliers to the U.S. Department of Defense, including suppliers further down the chain through a prime contractor. Its higher levels are built on NIST SP 800-171, which is closely aligned with the ITSP.10.171 standard behind CPCSC (ITSP.10.171 follows Rev. 3 of NIST SP 800-171; CMMC Level 2 currently references Rev. 2, one reason acceptance is checked case by case). The Government of Canada may accept a valid CMMC for CPCSC case by case, once it confirms the assessment covers the required scope.</p>
<h3>How they relate</h3>
<ul><li>All of them expect the basics: MFA, patching, backups, access control, training and incident response.</li>
<li>Building the Cyber Centre baseline first is useful preparation for any of them.</li>
<li>Choose based on the customers and contracts you have or want, not on which scheme sounds most impressive.</li></ul>
""", ["ISO 27001 certifies a full management system and is a larger effort for a small business.", "SOC 2 is an accountant's attestation report, mostly for software and IT service providers.", "CMMC applies to U.S. defence supply chains and may be accepted case by case for CPCSC."],
 "If a customer has asked for ISO 27001 or SOC 2, ask them whether CyberSecure Canada or your evidence pack would satisfy part of the requirement.",
 "What is a SOC 2 report?", ["A Canadian government certificate for cloud providers", "An accountant's attestation report on a firm's controls", "A free self-assessment for suppliers on defence work", "An ISO management-system standard for data centres"], 1,
 "SOC 2 is an attestation report, not a certificate, typically requested of service providers."),
step("Answering customer questionnaires", 7, """
<p>Security questionnaires vary in length but ask about the same things. Answer them once, properly, and reuse the answers.</p>
<h3>Build a master answer sheet</h3>
<ul><li>Keep one master set of answers mapped to the Cyber Centre's baseline controls.</li>
<li>Record the date each answer was last checked and who checked it.</li>
<li>Link each answer to its evidence in the evidence pack.</li></ul>
<h3>Answer truthfully and precisely</h3>
<p>"Multi-factor is enforced for all users of Microsoft 365, checked monthly" is better than "yes". Precise answers build trust and reduce follow-up questions. If something is in progress, say so and give the date it will be done.</p>
<h3>Do not overclaim</h3>
<p>Questionnaire answers can become contract terms. A false answer is a bigger problem than a gap with a plan: it can breach the contract, void insurance and damage the relationship if an incident reveals the truth. When unsure, say what you do and what you do not do.</p>
<h3>Common questions and good answers</h3>
<table><thead><tr><th>Question</th><th>A good answer includes</th></tr></thead><tbody>
<tr><td>Do you use MFA?</td><td>Which systems, which users, which method, and how it is enforced</td></tr>
<tr><td>How do you back up data?</td><td>Frequency, an offline or immutable copy, and the date of the last restore test</td></tr>
<tr><td>Do you train staff?</td><td>How often, what topics, and records kept</td></tr>
<tr><td>Do you have an incident response plan?</td><td>Its date, who owns it, and the last exercise</td></tr>
<tr><td>How will you notify us of a breach?</td><td>Who contacts whom and within what time</td></tr>
</tbody></table>
<h3>Use a certificate where it fits</h3>
<p>Some customers accept CyberSecure Canada or another certificate in place of part of the questionnaire. Ask. It can turn a 200-question exercise into a certificate and a few follow-ups.</p>
""", ["Keep one master answer sheet mapped to the baseline, with dates, owners and evidence links.", "Answer precisely and truthfully; never overclaim, because answers can become contract terms.", "Ask whether a certificate can replace part of a questionnaire."],
 "Create your master answer sheet with the five common questions above and write a precise answer to each.",
 "Why is overclaiming in a security questionnaire risky?", ["Customers compare answers between suppliers and publish them", "Answers can become contract terms and void insurance if false", "Overclaiming makes the questionnaire take longer to complete", "Certification bodies fine suppliers for optimistic answers"], 1,
 "A false answer is worse than an honest gap with a plan."),
step("Building your evidence pack", 7, """
<p>An evidence pack is a folder of documents that proves your controls are in place. It answers questionnaires, supports a self-assessment or audit, and helps at insurance renewal. Build it once and keep it current.</p>
<h3>What goes in it</h3>
<table><thead><tr><th>Area</th><th>Evidence</th></tr></thead><tbody>
<tr><td>Governance</td><td>Named owner of cyber security, a short security policy, the asset and data list, a risk assessment</td></tr>
<tr><td>Accounts and MFA</td><td>MFA enforcement report, list of active accounts, leaver checklist, admin account list</td></tr>
<tr><td>Patching and malware</td><td>Update-compliance report, endpoint protection status report</td></tr>
<tr><td>Network and devices</td><td>Firewall configuration summary, device inventory, guest Wi-Fi separation</td></tr>
<tr><td>Backups</td><td>Backup configuration, offline or immutable copy, the latest restore test record</td></tr>
<tr><td>People</td><td>Training records and topics, phishing exercise results if any</td></tr>
<tr><td>Incidents</td><td>Incident response plan, contact sheet, the last tabletop exercise record</td></tr>
<tr><td>Suppliers and cloud</td><td>List of IT providers and cloud services, their security commitments</td></tr>
<tr><td>Physical</td><td>Key and code register, visitor log, media disposal records</td></tr>
<tr><td>Insurance and certificates</td><td>Insurance certificate, any security certificates and self-assessments with expiry dates</td></tr>
</tbody></table>
<h3>Keep it lean and current</h3>
<ul><li>Short documents are fine. A one-page policy that people follow beats a 40-page template nobody reads.</li>
<li>Date every item and note who produced it.</li>
<li>Refresh reports quarterly: MFA, patching, accounts and backups change.</li>
<li>Store it where only authorized people can reach it; it describes your defences.</li></ul>
<h3>Share carefully</h3>
<p>Customers rarely need the whole pack. Share summaries or specific reports, and avoid sending network diagrams, configuration details or vulnerability findings unless there is a clear need and an agreement to protect them.</p>
""", ["An evidence pack proves controls with short, dated documents and reports across ten areas.", "Refresh changing reports quarterly and store the pack securely.", "Share summaries, not sensitive configuration details, unless there is a clear need."],
 "Create the ten folders of the evidence pack and put at least one dated item in each this month.",
 "Which item belongs in the backups section of an evidence pack?", ["The backup software's purchase invoice", "The latest restore test record", "A photo of the backup drive in the office", "The backup vendor's product brochure"], 1,
 "A dated restore test proves backups actually work."),
step("Working with certification bodies and assessors", 6, """
<p>For CyberSecure Canada, ISO 27001 or CPCSC Level 2, an outside party checks your controls. A little preparation makes the process smoother and cheaper.</p>
<h3>Choosing a certification body</h3>
<ul><li>Confirm it is accredited for the scheme you need.</li>
<li>Ask for the current scope options, timeline, price, validity period and surveillance or renewal requirements, in writing.</li>
<li>Ask what evidence they expect and in what form, and whether they offer a pre-assessment.</li>
<li>Check that their auditors understand businesses of your size and sector.</li></ul>
<h3>Consultants and auditors are different roles</h3>
<p>A consultant can help you prepare; the certification body audits you. For impartiality, the same organization should not both build your controls and certify them. If a provider offers both, ask how they keep the roles separate.</p>
<h3>Preparing for the audit</h3>
<ol><li>Agree the scope clearly: which locations, systems and people are included.</li>
<li>Run your own check against the standard and close gaps first.</li>
<li>Organize the evidence pack by the standard's sections.</li>
<li>Make the right people available: whoever looks after IT, the owner and someone from finance or HR.</li>
<li>Answer what is asked, show the evidence, and say "I will find out" rather than guessing.</li></ol>
<h3>After the audit</h3>
<p>Auditors may raise findings that must be fixed before or after certification. Fix them promptly and keep records. Then keep the controls running: certification is a snapshot, and surveillance audits or the next renewal will check that they still work.</p>
""", ["Choose an accredited certification body and get scope, price, timeline and validity in writing.", "Keep consulting and certifying separate for impartiality.", "Close gaps and organize evidence before the audit; fix findings promptly afterwards."],
 "Write a one-page scope statement: locations, systems, people and services you would include in a certification.",
 "Why should the same organization not both build your controls and certify them?", ["Certification bodies are not allowed to read the standard", "An auditor should not audit its own work", "Using two firms is always cheaper in total", "Consultants cannot sign off on any controls"], 1,
 "Separating the roles keeps the audit independent and credible."),
]

M4 = [
step("Supplier security beyond your own walls", 6, """
<p>Certification schemes and customer questionnaires increasingly ask not only about your controls but about your own suppliers: the IT provider who manages your systems, the cloud services that hold your data and any subcontractors who handle customer information.</p>
<h3>Why it matters</h3>
<p>If your IT provider's remote access tool is compromised, so are you. If a subcontractor handles a customer's drawings, the customer's information is only as safe as that subcontractor. Contracts that require you to protect specified information commonly expect the same of subcontractors who handle it; check your contract's terms.</p>
<h3>What to do</h3>
<ul><li><strong>List your suppliers</strong> with access to your systems or customer information: IT provider, cloud services, payroll, accounting, subcontractors.</li>
<li><strong>Ask key questions</strong> of your IT provider: do they use MFA on every account that can reach your systems, how do they protect their remote management tools, how fast will they tell you about an incident, and who owns your admin accounts?</li>
<li><strong>Check cloud settings:</strong> under the shared responsibility model, your business manages its own users, MFA and sharing settings, even in a well-run cloud service.</li>
<li><strong>Flow down requirements:</strong> if a contract requires you to protect information, require the same of subcontractors who handle it, in writing.</li>
<li><strong>Keep the admin keys:</strong> make sure your business, not only your provider, holds administrator access to your critical systems.</li></ul>
<h3>Keep it proportionate</h3>
<p>Focus on the few suppliers that matter most: those with administrative access or that hold sensitive customer information. A short annual check of those is worth more than a long questionnaire sent to every vendor.</p>
""", ["Customers and contracts increasingly ask how you manage your own suppliers.", "Ask your IT provider about MFA, remote tools, incident notice and admin ownership.", "Flow contract security requirements down to subcontractors who handle the information."],
 "List the suppliers with admin access to your systems or access to customer information, and send your IT provider the four key questions.",
 "Under the shared responsibility model for cloud services, who manages your users' MFA and sharing settings?", ["The cloud provider", "Your business", "Your IT reseller", "The certification body"], 1,
 "Your business, as the cloud provider's customer, is responsible for its own accounts, MFA and sharing settings."),
step("Keeping certified: running the controls all year", 6, """
<p>A certificate or self-assessment describes your business on one day. Customers and contracts assume it stays true. Keeping controls running all year is what makes the certificate honest and renewal easy.</p>
<h3>A simple calendar</h3>
<table><thead><tr><th>Frequency</th><th>Tasks</th></tr></thead><tbody>
<tr><td>Monthly</td><td>Check MFA coverage and update compliance; review new and removed accounts; five-minute awareness topic</td></tr>
<tr><td>Quarterly</td><td>Refresh evidence-pack reports; review all accounts, admin accounts and access by role (CPCSC Level 1 asks for an account review at least quarterly); restore a file from backup; check the key and visitor registers</td></tr>
<tr><td>Twice a year</td><td>Full restore test of a critical system; review supplier access</td></tr>
<tr><td>Yearly</td><td>Tabletop incident exercise; update the risk assessment and policy; repeat the CPCSC Level 1 self-assessment if you hold one; review insurance; prepare for surveillance or renewal</td></tr>
</tbody></table>
<h3>Track expiry dates</h3>
<p>Keep a register of every certificate and self-assessment with its expiry date, and set reminders well ahead. A CPCSC Level 1 self-assessment is annual; an expired one recorded in CanadaBuys could hold up a contract award.</p>
<h3>Handle changes</h3>
<p>New systems, a new office, a new IT provider or a move to a new cloud service can change your scope. Check whether the change affects your certificate or self-assessment, and update the evidence. Tell the certification body about significant changes if your agreement requires it.</p>
<h3>Measure</h3>
<p>A short scorecard keeps attention on the controls: percentage of users with MFA, devices fully patched, days since the last restore test, staff trained this year, and open audit findings.</p>
""", ["A certificate is a snapshot; keep controls running all year with a simple calendar.", "Track every certificate and self-assessment expiry date with early reminders.", "Check whether changes to systems, offices or providers affect your scope."],
 "Create a register of your certificates, self-assessments and insurance with expiry dates, and add reminders 60 days ahead.",
 "How often must a CPCSC Level 1 self-assessment be repeated?", ["Every three years", "Annually", "Every five years", "Only when the contract changes"], 1,
 "Level 1 is an annual self-assessment, so it must be renewed each year."),
step("Costs, effort and the business case", 6, """
<p>Certification takes time and money. A clear business case helps you decide whether and when to invest, and makes the conversation with partners easier.</p>
<h3>Where the costs are</h3>
<ul><li><strong>Closing gaps:</strong> tools, services and staff time to put missing controls in place. For many small businesses this is the largest cost, and it protects the business whether or not you certify.</li>
<li><strong>Preparation:</strong> writing short policies, building the evidence pack, and any consultant support.</li>
<li><strong>The standard:</strong> ISO standards must be purchased; CAN/DGSI 104 is available from the Digital Governance Council (check the current price).</li>
<li><strong>Audit or assessment:</strong> certification body fees for CyberSecure Canada, ISO 27001 or CPCSC Level 2, and accountant fees for SOC 2. CPCSC Level 1 is a self-assessment with no audit fee.</li>
<li><strong>Keeping it:</strong> surveillance audits, renewals and the staff time to run the controls all year.</li></ul>
<p>Prices vary by scope and provider and change over time, so get written quotes rather than relying on published figures.</p>
<h3>Where the value is</h3>
<ul><li><strong>Contracts you can bid on:</strong> defence work that requires CPCSC, or customers that require a certificate.</li>
<li><strong>Faster sales:</strong> a certificate can replace part of long questionnaires.</li>
<li><strong>Lower risk:</strong> the controls themselves reduce the chance and cost of an incident.</li>
<li><strong>Insurance:</strong> insurers ask about the same controls; good answers help at renewal.</li></ul>
<h3>Funding</h3>
<p>Some government programs fund cyber security improvements or advisory services for small businesses, and availability changes. Check current federal and provincial programs before you start; the Funding Match tool on the Chmltech website is one place to look.</p>
""", ["Closing control gaps is usually the largest cost, and it protects you either way.", "Value comes from contracts, faster sales, lower risk and better insurance answers.", "Get written quotes and check current funding programs before you start."],
 "Write a one-page business case: the contracts or customers that need a certificate, the gaps to close, written quotes and expected benefits.",
 "For many small businesses, what is usually the largest cost of getting certified?", ["The certification body's audit fee", "Closing gaps in the controls themselves", "Buying copies of the standards needed", "Printing and framing the certificate"], 1,
 "Putting missing controls in place takes the most effort, and it protects the business regardless."),
step("Your 90-day certification readiness plan", 6, """
<p>Whether you aim for CyberSecure Canada, CPCSC Level 1 or simply strong questionnaire answers, the first 90 days look much the same.</p>
<h3>Days 1–30: Know where you stand</h3>
<ul><li>Name an owner for cyber security and certification.</li>
<li>Ask key customers, in writing, what they require and by when.</li>
<li>Take the free Cyber Readiness Assessment to score yourself against the baseline and CPCSC Level 1.</li>
<li>Define your scope: the people, devices, services and places that handle customer information.</li>
<li>Choose your target: no certificate, CPCSC Level 1, CyberSecure Canada or another scheme.</li></ul>
<h3>Days 31–60: Close the gaps</h3>
<ul><li>Turn on MFA everywhere, patch and replace unsupported systems, and confirm an offline or immutable backup.</li>
<li>Lock server and network areas, start a key register and visitor log.</li>
<li>Write a short policy and incident response plan.</li>
<li>Ask your IT provider the key questions and take ownership of admin accounts.</li>
<li>If aiming for CyberSecure Canada, get CAN/DGSI 104 and do a gap assessment.</li></ul>
<h3>Days 61–90: Prove it</h3>
<ul><li>Build the evidence pack with dated items in every section.</li>
<li>Write the master questionnaire answer sheet.</li>
<li>Complete the CPCSC Level 1 self-assessment if you need it, and record it in CanadaBuys.</li>
<li>Get written quotes from accredited certification bodies if you are certifying.</li>
<li>Set the monthly, quarterly and yearly calendar and the expiry register.</li></ul>
<p>When you finish, take the final exam for your certificate of completion. The self-assessment lab rates your readiness across eight areas; retake it at day 90.</p>
""", ["Days 1–30: owner, customer requirements, readiness assessment, scope and target.", "Days 31–60: close gaps, including physical access, and get the standard if certifying.", "Days 61–90: evidence pack, answer sheet, self-assessment or quotes, and the running calendar."],
 "Copy the three phases into your calendar with an owner for each task, starting this week.",
 "Which task belongs in the first 30 days of the readiness plan?", ["Booking the certification audit with an accredited body", "Asking key customers in writing what they require", "Completing the second annual Level 1 self-assessment", "Refreshing every evidence-pack report for the quarter"], 1,
 "Knowing the real requirement first stops you building the wrong thing."),
]

course = dict(
 id="cybersecure-canada-and-cpcsc-certification",
 title="CyberSecure Canada and CPCSC Certification for SMEs",
 tagline="Choose the right cyber certification, prepare an honest CPCSC Level 1 self-assessment, build an evidence pack and answer customer questionnaires with confidence.",
 summary="A practical course for owners and managers of Canadian small and mid-sized businesses whose customers, insurers or government contracts ask for proof of cyber security. You will learn the Cyber Centre's baseline controls, CyberSecure Canada and its CAN/DGSI 104 standard, the three levels of the Canadian Program for Cyber Security Certification (CPCSC) and the 13 Level 1 controls, and how they compare with ISO/IEC 27001, SOC 2 and CMMC. Then you will decide which scheme, if any, you need, prepare an honest self-assessment, build an evidence pack, answer questionnaires, work with certification bodies and keep certified all year, with a 90-day plan. Requirements change; confirm current terms with the program or contract. It is general guidance, not legal or procurement advice.",
 audience=["Owners and general managers of Canadian small and mid-sized businesses",
           "Suppliers bidding on Government of Canada defence or security contracts",
           "Managers who answer customer security questionnaires",
           "The person who looks after IT, internally or alongside an outside provider"],
 outcomes=["Explain why customers and governments ask for proof of cyber security",
           "Compare CyberSecure Canada, CPCSC Levels 1–3, ISO 27001, SOC 2 and CMMC",
           "Decide which scheme, if any, your business needs",
           "Prepare an honest CPCSC Level 1 self-assessment with evidence",
           "Build an evidence pack and a reusable questionnaire answer sheet",
           "Keep certified all year and plan the first 90 days"],
 modules=[
  dict(title="Why Proof Matters", summary="Why customers ask, the Cyber Centre baseline controls, the schemes you will meet and how to decide which you need.", steps=M1),
  dict(title="The Canadian Schemes", summary="CyberSecure Canada today, the CPCSC and its three levels, the 13 Level 1 controls and an honest self-assessment.", steps=M2),
  dict(title="Prove It", summary="ISO 27001, SOC 2 and CMMC compared, answering questionnaires, building an evidence pack and working with certification bodies.", steps=M3),
  dict(title="Sustain and Plan", summary="Supplier security, keeping certified all year, costs and the business case, and a 90-day readiness plan.", steps=M4)],
 labs=[
  dict(id="cert-effort-assurance", type="matrix", title="Effort and assurance: comparing the options", after_step=4,
       intro="Six options are placed on a grid of effort for a small business against the independent assurance they give customers. Adjust the positions to fit your business, or add your own.",
       config=dict(x="Effort", y="Assurance", x_low="Lower", x_high="Higher", y_low="Self-declared", y_high="Independent",
        quadrants=dict(top_left="Independent proof", top_right="Only if required", bottom_left="Quick start", bottom_right="Rethink"),
        items=[dict(name="Answering questionnaires from an evidence pack", x=1, y=1),
               dict(name="CPCSC Level 1 self-assessment", x=2, y=2),
               dict(name="CyberSecure Canada certification", x=3, y=4),
               dict(name="CPCSC Level 2 external assessment", x=4, y=4),
               dict(name="ISO/IEC 27001 certification", x=5, y=5),
               dict(name="SOC 2 Type 2 report", x=5, y=4)],
        note="Positions are indicative for a typical small business; your scope and starting point change them.")),
  dict(id="cert-control-match", type="classify", title="Which Level 1 control does it support?", after_step=7,
       intro="Sort twelve practical tasks by the group of CPCSC Level 1 controls they support most directly. Then check your answers.",
       config=dict(categories=["Accounts, access and sign-in", "Devices, network and software", "Physical and media"], items=[
        dict(text="Limiting the drawings folder to the engineering team", answer=0, why="Supports access enforcement (03.01.02)."),
        dict(text="Removing a leaver's accounts on their last day", answer=0, why="Supports account management (03.01.01)."),
        dict(text="Locking the server and network cupboard", answer=2, why="Supports physical access control (03.10.07)."),
        dict(text="Turning on automatic security updates on all laptops", answer=1, why="Supports flaw remediation (03.14.01)."),
        dict(text="Keeping a register of who holds office keys and alarm codes", answer=2, why="Supports physical access authorizations (03.10.01)."),
        dict(text="Enforcing multi-factor authentication for every user", answer=0, why="Supports multifactor authentication (03.05.03)."),
        dict(text="Keeping anti-malware updated and scanning on every computer", answer=1, why="Supports malicious code protection (03.14.02)."),
        dict(text="Wiping or shredding old drives before disposal", answer=2, why="Supports media sanitization (03.08.03)."),
        dict(text="Configuring the firewall to block unneeded inbound connections", answer=1, why="Supports boundary protection (03.13.01)."),
        dict(text="Giving each person their own login instead of a shared one", answer=0, why="Supports user identification and authentication (03.05.01)."),
        dict(text="Signing visitors in and escorting them near systems", answer=2, why="Supports physical access control (03.10.07)."),
        dict(text="Allowing only company-managed devices to connect to the network", answer=1, why="Supports device identification and authentication (03.05.02). It sits in the authentication family, but the task is about which devices may connect, so it is grouped with devices here."),
       ])),
  dict(id="cert-readiness-check", type="assessment", title="Your certification readiness self-assessment", after_step=16,
       intro="Rate your business on eight areas of certification readiness. The radar chart shows strengths and gaps, with a next step for each area. Retake it at day 90.",
       config=dict(scale=["Not started", "Ad hoc", "Defined", "Managed", "Optimized"], dimensions=[
        dict(name="Requirements known", question="Do you know, in writing, which scheme and level each customer or contract requires, and by when?", low="Ask your key customers and review contracts for security requirements this month.", high="Review requirements at every bid and contract renewal."),
        dict(name="Baseline controls", question="Are the Cyber Centre's baseline controls in place across your scope?", low="Take the Cyber Readiness Assessment and close the key gaps, starting with MFA and backups.", high="Track the baseline on a quarterly scorecard."),
        dict(name="CPCSC Level 1 controls", question="Are all 13 Level 1 controls met, including physical access and media sanitization?", low="Mark each control met or not, then lock system areas and start key and visitor registers.", high="Complete and record the annual self-assessment before bidding."),
        dict(name="Scope", question="Have you defined the people, devices, services and places that handle customer information?", low="Draw a one-page scope diagram and keep the scope as small as practical.", high="Review the scope whenever systems, offices or providers change."),
        dict(name="Evidence pack", question="Do you have dated evidence in every area, refreshed quarterly?", low="Create the ten evidence folders and add one dated item to each.", high="Refresh reports quarterly and assign an owner to each folder."),
        dict(name="Questionnaire answers", question="Do you keep a master answer sheet with precise answers linked to evidence?", low="Write precise answers to the five common questions and link evidence.", high="Ask customers to accept your certificate in place of parts of their questionnaires."),
        dict(name="Suppliers", question="Do you know which suppliers have admin access or customer information, and have you checked them?", low="List key suppliers and send your IT provider the four questions.", high="Flow contract requirements down to subcontractors in writing."),
        dict(name="Keeping it running", question="Is there a calendar of checks and a register of expiry dates?", low="Set monthly and quarterly checks and an expiry register with reminders.", high="Run a yearly internal review before surveillance or renewal."),
       ])),
 ],
 figures=[
  dict(step=3, type="bars", title="Controls at each CPCSC level", caption="The number of controls grows with each level, and so does the independence of the check.",
       config=dict(unit="controls", total=False, items=[dict(label="Level 1 (self-assessment)", value=13, highlight=True), dict(label="Level 2 (external assessment)", value=98), dict(label="Level 3 (National Defence)", value=130)],
        note="Level 3 covers more than 130 controls; the bar shows 130 as the minimum. Each level includes the controls of the level below. Source: Public Services and Procurement Canada.")),
  dict(step=5, type="flow", title="The CyberSecure Canada certification path", caption="Click each step from standard to certificate.",
       config=dict(steps=[
        dict(label="Get the standard", text="CAN/DGSI 104 from the Digital Governance Council."),
        dict(label="Gap assessment", text="Compare your controls with the requirements."),
        dict(label="Close gaps", text="Put missing controls in place and collect evidence."),
        dict(label="Choose a body", text="An accredited certification body; agree scope, price and terms."),
        dict(label="Audit", text="The body checks controls and evidence."),
        dict(label="Certificate", text="Keep controls running for surveillance and renewal.")])),
  dict(step=8, type="compare", title="Self-assessment and independent certification", caption="Toggle between the two to see what each gives you and your customers.",
       config=dict(left=dict(title="Self-assessment (e.g. CPCSC Level 1)", points=["You check and attest yourself", "No audit fee; mainly staff time", "Your signature carries the weight", "Must be true and repeated each year"]),
                   right=dict(title="Independent certification (e.g. CyberSecure Canada)", points=["An accredited body audits you", "Audit fees plus preparation", "Outside party stands behind the result", "Surveillance or renewal keeps it current"]))),
  dict(step=11, type="cycle", title="The evidence pack cycle", caption="Click each stage. Evidence is collected, used and refreshed, not built once.",
       config=dict(center="Evidence pack", stages=[
        dict(label="Collect", text="Dated reports, policies, records and photos for each area."),
        dict(label="Use", text="Answer questionnaires, self-assess and support audits."),
        dict(label="Refresh", text="Update changing reports every quarter."),
        dict(label="Review", text="Check scope, owners and expiry dates every year.")])),
  dict(step=14, type="stack", title="From baseline to higher assurance", caption="Click each layer, from the bottom up. The baseline and evidence pack support everything above them; the higher layers give more independent assurance, and you need only the ones your customers or contracts require.",
       config=dict(top_label="Assurance customers can rely on", hint="The baseline and evidence pack support every layer above; you need only the schemes your customers or contracts require.", layers=[
        dict(label="Baseline controls", text="The Cyber Centre's organizational controls plus 13 control areas."),
        dict(label="Evidence pack", text="Dated proof that the controls are in place and working."),
        dict(label="CPCSC Level 1 self-assessment", text="An annual attestation for defence contracts that require it."),
        dict(label="CyberSecure Canada", text="Independent certification against CAN/DGSI 104."),
        dict(label="ISO 27001, SOC 2 or CPCSC Level 2", text="Larger, externally checked schemes when customers or contracts require them.")])),
  dict(step=16, type="timeline", title="A 90-day certification readiness plan", caption="Click each phase to see its main actions.",
       config=dict(phases=[
        dict(label="Days 1–30", title="Know where you stand", items=["Owner and customer requirements", "Readiness assessment", "Scope and target scheme"]),
        dict(label="Days 31–60", title="Close the gaps", items=["MFA, patching, backups", "Physical access and registers", "Policy and incident plan", "Get the standard if certifying"]),
        dict(label="Days 61–90", title="Prove it", items=["Evidence pack", "Master answer sheet", "Self-assessment or quotes", "Calendar and expiry register"])])),
 ],
 exam=[
  E("Why do large customers increasingly ask suppliers for proof of security?", ["New federal privacy law requires every buyer to audit its suppliers", "Attackers often reach large organizations through smaller suppliers", "Insurers refuse cover when any supplier lacks ISO 27001 certification", "Certification lets customers stop doing their own security reviews"], 1, "Third parties are involved in a large share of breaches."),
  E("Which Cyber Centre guidance is CyberSecure Canada's CAN/DGSI 104 built on?", ["ITSP.10.171 for specified information", "The baseline cyber security controls", "The National Cyber Threat Assessment", "The Ransomware Threat Outlook"], 1, "CAN/DGSI 104 builds on the baseline controls, and a business with the baseline in place has most of CPCSC Level 1 covered."),
  E("How many control areas does the Cyber Centre baseline contain, in addition to its organizational controls?", ["5", "13", "98", "130"], 1, "The baseline has organizational controls plus 13 control areas."),
  E("Which statement about CyberSecure Canada is correct?", ["It is mandatory for suppliers on federal contracts", "It is voluntary and certifies against CAN/DGSI 104", "It is a free self-assessment with no outside audit", "It is run by the Canadian Centre for Cyber Security"], 1, "It is a voluntary program with audits by accredited certification bodies."),
  E("Since March 31, 2023, where is information on CyberSecure Canada found?", ["Innovation, Science and Economic Development Canada", "The Standards Council of Canada's site", "The Canadian Centre for Cyber Security", "Public Services and Procurement Canada"], 1, "ISED is no longer the program authority; information is on the SCC's site."),
  E("Who manages the Canadian Program for Cyber Security Certification?", ["The Department of National Defence", "Public Services and Procurement Canada", "The Standards Council of Canada", "The Canadian Centre for Cyber Security"], 1, "PSPC manages the CPCSC."),
  E("How is CPCSC Level 1 checked?", ["An external audit by an accredited body", "An annual self-assessment of 13 controls", "An assessment by National Defence staff", "A SOC 2 report by a public accountant"], 1, "Level 1 is an annual self-assessment."),
  E("How many controls does CPCSC Level 2 cover?", ["13", "98", "130", "171"], 1, "Level 2 covers 98 controls with an external assessment."),
  E("Which Cyber Centre standard do the CPCSC controls come from?", ["CAN/DGSI 104", "ITSP.10.171", "ITSG-33", "NIST CSF 2.0"], 1, "The controls come from ITSP.10.171."),
  E("According to PSPC guidance, when is the Level 1 self-assessment required?", ["When the business first registers in CanadaBuys", "At contract award", "After the first year of the contract", "Before every bid on any federal contract"], 1, "It is required at contract award; completing it before bidding avoids delays."),
  E("Where should a supplier record its CPCSC self-assessment and expiry date?", ["On a page of its own public website", "In its CanadaBuys supplier profile", "With the Standards Council of Canada", "In its annual corporate filing"], 1, "PSPC guidance asks suppliers to record it in CanadaBuys."),
  E("Which two Level 1 controls have no equivalent in the Cyber Centre baseline?", ["Multi-factor authentication and flaw remediation", "Physical access authorizations and physical access control", "Account management and access enforcement controls", "Boundary protection and malicious code protection"], 1, "Locks, a key register and visitor sign-in close this gap."),
  E("What should you do if a Level 1 control is not met?", ["Attest now and fix the gap after the contract award", "Close the gap first, then attest with evidence", "Attest to the controls you meet and leave it out", "Ask your IT provider to attest on your behalf"], 1, "The attestation must be true."),
  E("What is a SOC 2 report?", ["A Canadian government certificate for cloud providers", "An accountant's attestation report on a firm's controls", "A free self-assessment for suppliers on defence work", "An ISO management-system standard for data centres"], 1, "SOC 2 is an attestation report, mainly for service providers."),
  E("How may the Government of Canada treat a valid U.S. CMMC for CPCSC?", ["It is never accepted, so a separate CPCSC is always needed", "It may be accepted case by case once scope is confirmed", "It replaces every Canadian requirement automatically", "It is accepted only for Level 3 work with National Defence"], 1, "Acceptance is case by case after confirming scope."),
  E("Which questionnaire answer is best?", ["Yes, we use multi-factor authentication across the whole company", "MFA is enforced for all Microsoft 365 users, checked monthly", "We take security very seriously and follow industry best practice", "Not applicable, as we are a small business without an IT team"], 1, "Precise answers build trust and reduce follow-up."),
  E("Why is overclaiming in a questionnaire risky?", ["Customers compare answers between suppliers and publish them", "Answers can become contract terms and void insurance if false", "It makes the questionnaire take longer to review and score", "Certification bodies fine suppliers for optimistic answers"], 1, "An honest gap with a plan is safer than a false answer."),
  E("Which item best proves that backups work?", ["The backup software's purchase invoice", "A dated restore test record", "A photo of the backup drive", "The vendor's product brochure"], 1, "A restore test shows recovery actually works."),
  E("Why should consulting and certifying be done by different organizations?", ["Certification bodies are not allowed to read the standard", "An auditor should not audit its own work", "Using two firms is always cheaper in total", "Consultants are not allowed to see the evidence"], 1, "Separate roles keep the audit independent."),
  E("Which task belongs in the first 30 days of a certification readiness plan?", ["Booking the certification audit with an accredited body", "Asking key customers in writing what they require", "Completing the second annual Level 1 self-assessment", "Refreshing every evidence-pack report for the quarter"], 1, "Knowing the real requirement first avoids wasted effort."),
 ],
)

if __name__ == "__main__":
    write(course, "cyber-certification", __file__, balance=True, balance_ex=True, lengths=True)
