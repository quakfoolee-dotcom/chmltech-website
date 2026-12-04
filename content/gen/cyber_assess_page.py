"""Build cyber-readiness-assessment.html (Cyber Readiness Assessment) — Draft V1 (V5.89, 2026-11-30).

A ten-minute self-assessment scored against the Canadian Centre for Cyber Security's baseline controls for small and medium
organizations: score by area, top priorities, a 90-day plan, insurer checklist and obligations, with the PDF emailed through
the chmltech-report worker (report_kind=cyber; worker V28 in content/worker/).
Questions, scoring and report: assets/js/cyber-assess.js. Styles: assets/css/cyber-assess.css on top of course-finder.css,
erp.css, assess.css and funding-match.css.

Run from the repo root:  python3 content/gen/cyber_assess_page.py   then   python3 content/gen/seo_pass.py .
"""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = (ROOT / 'llm-leaderboard.html').read_text()
OUT = ROOT / 'cyber-readiness-assessment.html'

header = re.search(r'<a class="skip".*?</header>', SRC, re.S).group(0).replace(' aria-current="page"', '')
footer = re.search(r'<footer class="site-footer">.*?</footer>', SRC, re.S).group(0)
clarity = re.search(r'<script>\(function\(c,l,a,r,i,t,y\).*?</script>', SRC, re.S).group(0)
mainjs = re.search(r'<script src="assets/js/main\.js[^"]*" defer></script>', SRC).group(0)

title = 'Free Cyber Readiness Assessment for Canadian SMEs | Chmltech'
descr = ('Check your business against the Government of Canada baseline cyber security controls for SMEs and the 13 CPCSC '
         'Level 1 controls. Free score, priorities and 90-day plan.')
AREAS = [
    ('Leadership and planning', 'A named leader and budget, a written policy, a list of your systems and data, a simple risk assessment, scope, threats and an improvement plan.', 'organizational controls'),
    ('Accounts and access', 'Multi-factor authentication, admin rights, leavers and passwords.', '5, 9, 12'),
    ('Updates and malware protection', 'Automatic updates, internet-facing devices, end-of-support devices and endpoint protection.', '2, 3'),
    ('Network, devices and media', 'Firewall, DNS filtering and guest Wi-Fi, default passwords, card and finance systems, managed devices, mobile rules, encryption, USB drives, disposal and physical access.', '4, 8, 9, 13'),
    ('Backups and recovery', 'What is backed up, an offline or immutable copy, restore tests and restore time.', '7'),
    ('Email and payment fraud', 'Bank-detail changes, payment approvals, email filtering and DMARC.', '9'),
    ('People and training', 'Training, practice phishing and how staff report problems.', '6'),
    ('Incident readiness', 'A written response plan, cyber insurance and breach reporting.', '1'),
    ('Suppliers, cloud and AI', 'Cloud apps, IT provider access, AI use rules, your website and what you publish.', '5, 10, 11, 12'),
    ('Plant and control systems', 'Network separation, vendor remote access and copies of PLC programs. Asked only if you run networked production equipment.', '7, 9, 12')]
cards = ''.join(f'<div class="cy-card"><h3>{n}</h3><p>{d}</p><p class="cy-ctl">{(("Baseline controls " if "," in c else "Baseline control ") + c) if c[0].isdigit() else c.capitalize()}</p></div>' for n, d, c in AREAS)
FAQ = [
    ('Who is this for?', 'Owners and managers of Canadian businesses with fewer than 500 employees (the Cyber Centre&rsquo;s definition of small and medium), with or without an IT department. You do not need technical knowledge; where you are not sure, choose &ldquo;Not sure&rdquo; and find out later.'),
    ('Which Canadian standards is it based on?', 'Questions are mapped to the Government of Canada&rsquo;s <a href="https://cyber.gc.ca/en/guidance/baseline-cyber-security-controls-small-and-medium-organizations" rel="noopener" target="_blank">Baseline Cyber Security Controls for Small and Medium Organizations</a> (V1.2) from the Canadian Centre for Cyber Security, covering the organizational controls and all 13 baseline controls, and to the 13 controls of <a href="https://www.canada.ca/en/public-services-procurement/services/industrial-security/security-requirements-contracting/cyber-security-certification-defence-suppliers-canada/program-overview.html" rel="noopener" target="_blank">CPCSC Level 1</a>, the certification for defence suppliers, drawn from the Cyber Centre&rsquo;s ITSP.10.171. The assessment checks the key requirements of each control, not every sub-requirement. It also gives an indicative check of areas that CAN/DGSI 104, the National Standard of Canada used for CyberSecure Canada certification, adds to the baseline. A few questions (payment approvals, AI use) go beyond these standards.'),
    ('Is it the official CPCSC self-assessment or a CyberSecure Canada audit?', 'No. CPCSC Level 1 is an annual self-assessment: suppliers attest that they meet all 13 controls (PSPC&rsquo;s online self-assessment tool is optional but encouraged) and add the proof and expiry date to their CanadaBuys supplier profile. CyberSecure Canada certification is granted only by a certification body accredited through the Standards Council of Canada, against CAN/DGSI 104. This assessment is a free readiness check to prepare for either.'),
    ('How is the score worked out?', 'Each answer scores 0 to 3 points. &ldquo;Not sure&rdquo; scores zero and is listed as something to find out; &ldquo;does not apply&rdquo; is left out. Each area is scored out of 100, and the overall score weights the areas that stop the most attacks (accounts and backups) highest. Separately, each baseline control is shown as in place, partly in place or a gap, and each CPCSC Level 1 control as in place only when every related answer shows it fully implemented.'),
    ('Is it an audit or a certification?', 'No. It is a self-assessment based on your answers. It cannot find technical weaknesses you do not know about. Use it to decide what to fix first and what to ask your IT provider.'),
    ('What happens to my answers?', 'Your results are worked out in your browser and are not stored by this page. The site uses Microsoft Clarity analytics, and the assessment area is masked so your answers are not recorded. Your answers leave your browser only if you ask for the PDF report: it goes to your email and to Chmltech so we can follow up if you want a review. If our report service is unavailable, the form falls back to our form provider, Web3Forms, so we can send the report by hand.'),
    ('Does it replace an IT provider?', 'No. It tells you what to ask for. Most of the top priorities are settings or habits that cost little, but someone needs to switch them on and check them.')]
faq = ''.join(f'<details class="cy-faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)

page = f'''<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{title}</title>
<meta name="description" content="{descr}">
<link rel="canonical" href="https://www.chmltech.com/cyber-readiness-assessment">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Chmltech Ltd.">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{descr}">
<meta property="og:image" content="https://www.chmltech.com/assets/img/chmltech-mark.png">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" href="assets/img/favicon-64.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;family=Space+Grotesk:wght@500;600;700&amp;display=swap">
<link rel="stylesheet" href="assets/css/styles.css">
<link rel="stylesheet" href="assets/css/course-finder.css">
<link rel="stylesheet" href="assets/css/erp.css">
<link rel="stylesheet" href="assets/css/assess.css">
<link rel="stylesheet" href="assets/css/funding-match.css">
<link rel="stylesheet" href="assets/css/cyber-assess.css">
{clarity}
</head>
<body>
{header}
<main id="main">
<section class="page-hero dark course-hero"><div class="container"><div class="stack-lg">
  <p class="crumbs"><a href="index.html">Home</a> / Cyber Readiness Assessment</p>
  <p class="eyebrow">Cyber readiness assessment</p>
  <h1 class="h-xl" style="font-size:clamp(34px,4.4vw,56px)">Free cyber readiness assessment for Canadian SMEs</h1>
  <p class="hero-slogan">See where an attack would hurt, and what to fix first.</p>
  <p class="lead">Answer about 55 plain-language questions mapped to the Government of Canada&rsquo;s baseline cyber security controls for small and medium organizations. Get a score for each area, a control-by-control check against the baseline and CPCSC Level 1, your top priorities, a 90-day plan, the controls insurers ask about and the obligations to check.</p>
  <div class="stat-row"><div><strong>13 + planning</strong><span>Cyber Centre baseline controls, plus organizational controls</span></div><div><strong>13</strong><span>CPCSC Level 1 controls</span></div><div><strong>15 min</strong><span>free, no sign-up</span></div></div>
  <div class="btn-row as-hero-cta"><a class="btn" href="#assess" data-cy="start">Start the free assessment</a><a class="as-textlink" href="#what">or see what it checks →</a></div>
</div></div></section>

<section class="section finder-section" id="assess" style="scroll-margin-top:84px;padding-top:72px"><div class="container">
  <div class="panel finder stack" id="cy" data-clarity-mask="true">
    <div class="finder-intro" id="cy-intro">
      <div class="stack"><p class="eyebrow">How it works</p><h2 class="h-lg">Short steps to your cyber readiness score.</h2>
      <ol class="as-stepline"><li>Your business</li><li>Your IT</li><li>Leadership</li><li>Accounts</li><li>Updates</li><li>Network</li><li>Media and premises</li><li>Backups</li><li>Payments</li><li>People</li><li>Readiness</li><li>Suppliers and AI</li></ol>
      <p class="muted">Your results appear straight away; your answers are scored in your browser and not saved by us. Not sure of an answer? Choose &ldquo;Not sure&rdquo; and it goes on your list of things to find out.</p></div>
      <div class="btn-row"><button type="button" class="btn" data-cy="start">Start</button></div>
    </div>
    <div class="finder-quiz" id="cy-quiz" hidden>
      <ol class="as-steps" id="cy-steps"></ol>
      <div class="finder-progress"><div class="finder-bar"><span id="cy-bar"></span></div></div>
      <p class="as-qcount muted" id="cy-qcount"></p>
      <div class="cy-qbox" id="cy-qbox"></div>
      <div class="finder-nav"><button type="button" class="btn btn-ghost" id="cy-back">← Back</button><span class="cy-left muted" id="cy-left"></span><button type="button" class="btn" id="cy-next" disabled>Next →</button></div>
    </div>
    <div class="stack" id="cy-result" hidden tabindex="-1" aria-labelledby="cy-res-h" style="gap:30px">
      <div class="finder-intro"><div class="stack"><p class="eyebrow">Your results</p><h2 class="h-lg" id="cy-res-h">Your cyber readiness</h2><p class="fm-jump"><a href="#cy-report">Get this as a PDF in your inbox →</a></p></div>
        <div class="btn-row"><button type="button" class="btn btn-ghost" data-cy="restart">Start again</button></div></div>
      <div class="cy-score" id="cy-score"></div>
      <div id="cy-areas"></div>
      <div id="cy-std"></div>
      <div id="cy-top"></div>
      <div id="cy-unknown"></div>
      <div id="cy-plan"></div>
      <div class="cy-two"><div id="cy-ins"></div><div id="cy-duty"></div></div>
      <div class="erp-lead" id="cy-report" style="scroll-margin-top:96px">
        <form class="panel form" data-endpoint="https://api.web3forms.com/submit" data-report-endpoint="https://chmltech-report.quakfoo-lee.workers.dev/" data-report-kind="cyber" data-success-report="Thank you. Your Cyber Readiness Report PDF is on its way to your inbox from reports@mail.chmltech.com. If you do not see it in a few minutes, check your junk folder." data-subject="Cyber readiness report" data-success="Thank you. We have your results and will email your full report within one business day." novalidate>
          <h3 class="h-md" style="font-size:22px">Get the full report</h3>
          <p class="muted" style="font-size:14.5px">Your Cyber Readiness Report as a PDF: score by area, top priorities with how to fix them, the 90-day plan, the insurer checklist and links to the guides. Sent to your inbox in a minute.</p>
          <input class="hp" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">
          <input type="hidden" name="form" value="Cyber readiness">
          <div class="row">
            <div class="field"><label for="cy-name">Full name</label><input id="cy-name" name="name" autocomplete="name" required></div>
            <div class="field"><label for="cy-email">Work email</label><input id="cy-email" name="email" type="email" autocomplete="email" required></div>
          </div>
          <div class="field"><label for="cy-co">Company <span class="hint">(optional)</span></label><input id="cy-co" name="company" autocomplete="organization"></div>
          <label class="check"><input type="checkbox" name="consent" value="yes" required> I agree that Chmltech Ltd. may email me my report and contact me about it. I can unsubscribe at any time.</label>
          <div><div class="cf-turnstile" data-sitekey="0x4AAAAAAGKoiNXbfnTG_CId" data-size="flexible" data-theme="light" style="margin:4px 0 12px"></div>
          <button class="btn" type="submit">Email me my report</button></div>
          <p class="form-status" role="status" tabindex="-1"></p>
        </form>
        <div class="erp-audit">
          <p class="eyebrow">Free 30-minute cyber readiness review</p>
          <h3 class="h-md" style="font-size:24px">Turn the priorities into a plan</h3>
          <p>We go through your results with you and turn them into a short list for your team or IT provider.</p>
          <ul><li>Confirm the gaps that matter most for your business</li><li>Questions to put to your IT provider and insurer</li><li>A realistic order and budget for the fixes</li></ul>
          <div class="btn-row"><a class="btn" href="book">Book my free 30-minute review</a></div>
        </div>
      </div>
      <p class="fm-note">This is a self-assessment based on your answers, built on the Canadian Centre for Cyber Security&rsquo;s baseline controls for small and medium organizations and mapped to the 13 CPCSC Level 1 controls. It is not a CyberSecure Canada audit, not the official CPCSC self-assessment, not a certification and not legal advice, and it cannot find technical weaknesses you are not aware of. Chmltech is not affiliated with the Government of Canada. Questions checked November 2026.</p>
    </div>
  </div>
</div></section>

<section class="section" id="what" style="scroll-margin-top:84px"><div class="container stack-lg">
  <div class="section-head"><div class="stack"><p class="eyebrow">What it checks</p><h2 class="h-lg">Ten areas, mapped to the Government of Canada&rsquo;s baseline controls</h2></div></div>
  <div class="cy-cards">{cards}</div>
</div></section>

<section class="section sand"><div class="container stack-lg">
  <div class="section-head"><div class="stack"><p class="eyebrow">Read the series</p><h2 class="h-lg">Cybersecurity for small businesses</h2></div><a class="btn btn-ghost" href="insights">All articles</a></div>
  <div class="index">
    <a href="post/why-attackers-target-small-businesses-and-what-an-incident-costs.html">Part 1: Why attackers target small businesses, and what one bad week costs<span aria-hidden="true">→</span></a>
    <a href="post/cybersecurity-for-small-businesses-tips-and-best-practices.html">Part 2: The baseline controls that stop most attacks<span aria-hidden="true">→</span></a>
    <a href="post/ransomware-proof-backups-for-small-businesses.html">Part 3: Backups that survive ransomware<span aria-hidden="true">→</span></a>
    <a href="post/business-email-compromise-and-payment-fraud-for-small-businesses.html">Part 4: Business email compromise and payment fraud<span aria-hidden="true">→</span></a>
    <a href="post/identity-and-access-mfa-passwords-and-leavers.html">Part 5: Identity and access<span aria-hidden="true">→</span></a>
    <a href="post/one-page-cyber-incident-response-plan-for-small-businesses.html">Part 6: A one-page incident response plan<span aria-hidden="true">→</span></a>
    <a href="post/cyber-insurance-for-small-businesses-in-canada.html">Part 7: Cyber insurance<span aria-hidden="true">→</span></a>
    <a href="post/cybersecure-canada-and-cpcsc-certification-for-small-businesses.html">Part 8: CyberSecure Canada, CPCSC and questionnaires<span aria-hidden="true">→</span></a>
    <a href="challenge-page/cybersecurity-and-ransomware-basics-for-smes.html"><strong>Free course: Cybersecurity and Ransomware Basics for SMEs</strong><span aria-hidden="true">→</span></a>
  </div>
</div></section>

<section class="section"><div class="container stack-lg" style="max-width:860px">
  <div class="stack"><p class="eyebrow">Questions</p><h2 class="h-lg">About the assessment</h2></div>
  <div class="stack">{faq}</div>
</div></section>
</main>
{footer}
{mainjs}
<script src="assets/js/cyber-assess.js" defer></script>
<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>
</body>
</html>
'''
OUT.write_text(page)
print('wrote', OUT, len(page), 'bytes')
