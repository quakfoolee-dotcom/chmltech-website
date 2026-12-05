"""Build ai-leadership-scorecard.html (AI Leadership Readiness Scorecard) — Draft V1 (2026-12-03).

A ten-minute self-assessment for SME owners: 24 questions in six areas (strategy, governance, people, skills, data and tools,
investment and measurement), each tied to a part of the AI Leadership series. Score by area, top priorities with links,
a 90-day plan, and the PDF emailed through the chmltech-report worker (report_kind=aileader; needs worker V30).
Questions, scoring and report: assets/js/ai-leader.js. Styles: cyber-assess.css (shared wizard and result styles) on top of
course-finder.css, erp.css, assess.css and funding-match.css, plus assets/css/ai-leader.css.

Run from the repo root:  python3 content/gen/ai_leader_page.py   then   python3 content/gen/seo_pass.py .
"""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = (ROOT / 'llm-leaderboard.html').read_text()
OUT = ROOT / 'ai-leadership-scorecard.html'

header = re.search(r'<a class="skip".*?</header>', SRC, re.S).group(0).replace(' aria-current="page"', '')
footer = re.search(r'<footer class="site-footer">.*?</footer>', SRC, re.S).group(0)
clarity = re.search(r'<script>\(function\(c,l,a,r,i,t,y\).*?</script>', SRC, re.S).group(0)
mainjs = re.search(r'<script src="assets/js/main\.js[^"]*" defer></script>', SRC).group(0)

title = 'Free AI Leadership Readiness Scorecard for SMEs | Chmltech'
descr = ('Score how well your business leads and manages AI in six areas: strategy, governance, people, skills, data and '
         'measurement. Free priorities and a 90-day plan.')
AREAS = [
    ('Strategy and priorities', 'Business priorities for AI, chosen use cases, a one-page plan and who leads it.', 'Parts 1 and 2'),
    ('Governance and risk', 'An AI use policy, business accounts, human checks before AI reaches customers, and knowing what is in use.', 'Parts 4 and 10'),
    ('People and change', 'What staff have been told, AI champions, openness about mistakes and redesigned workflows.', 'Part 5'),
    ('Skills and roles', 'Basic AI training, managers&rsquo; judgement, practice time and outside know-how.', 'Part 6'),
    ('Data, processes and tools', 'Clean core data, documented workflows, how tools are chosen and the security basics.', 'Parts 9 and 11'),
    ('Investment and measurement', 'Baselines, budgets and payback tests, regular stop-fix-scale reviews and tracking AI spend.', 'Parts 3 and 8')]
cards = ''.join(f'<div class="cy-card"><h3>{n}</h3><p>{d}</p><p class="cy-ctl">AI Leadership series, {p}</p></div>' for n, d, p in AREAS)
FAQ = [
    ('Who is this for?', 'Owners and managers of Canadian small and medium-sized businesses, whether you have not started with AI or already run a few pilots. You do not need technical knowledge; if you are not sure of an answer, choose &ldquo;Not sure&rdquo; and it goes on your list of things to find out.'),
    ('What does it measure?', 'How well AI is led and managed, not how much technology you have. The six areas follow the AI Leadership series: the decisions the owner makes, the rules that keep AI safe, how people are brought along, the skills to use it, the data and processes it depends on, and whether results are measured.'),
    ('How is the score worked out?', 'Each answer scores 0 to 3 points; &ldquo;Not sure&rdquo; scores zero. Each area is scored out of 100, and the overall score weights strategy, governance and measurement slightly higher because they decide whether AI pays. Your top priorities are the gaps with the most weight that are cheapest to fix first.'),
    ('What happens to my answers?', 'Your results are worked out in your browser and are not stored by this page. The site uses Microsoft Clarity analytics, and the scorecard area is masked so your answers are not recorded. Your answers leave your browser only if you ask for the PDF report: it goes to your email and to Chmltech so we can follow up if you want a review.'),
    ('Is it an audit?', 'No. It is a self-assessment based on your answers, meant to show where to start. It is not an audit, a certification or legal advice.')]
faq = ''.join(f'<details class="cy-faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)

page = f'''<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{title}</title>
<meta name="description" content="{descr}">
<link rel="canonical" href="https://www.chmltech.com/ai-leadership-scorecard">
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
<style>@media (min-width:861px){{.al-cards{{grid-template-columns:repeat(3,minmax(0,1fr))}}}}</style>
{clarity}
</head>
<body>
{header}
<main id="main">
<section class="page-hero dark course-hero"><div class="container"><div class="stack-lg">
  <p class="crumbs"><a href="index.html">Home</a> / AI Leadership Readiness Scorecard</p>
  <p class="eyebrow">AI leadership scorecard</p>
  <h1 class="h-xl" style="font-size:clamp(34px,4.4vw,56px)">Free AI leadership readiness scorecard for SMEs</h1>
  <p class="hero-slogan">Is AI being led in your business, or just used?</p>
  <p class="lead">Answer 24 plain-language questions about how your business decides, governs, staffs and measures its use of AI. Get a score for each of six areas, your top priorities with the article that fixes each one, and a 90-day plan.</p>
  <div class="stat-row"><div><strong>6</strong><span>areas of AI leadership</span></div><div><strong>24</strong><span>questions</span></div><div><strong>10 min</strong><span>free, no sign-up</span></div></div>
  <div class="btn-row as-hero-cta"><a class="btn" href="#assess" data-al="start">Start the free scorecard</a><a class="as-textlink" href="#what">or see what it checks →</a></div>
</div></div></section>

<section class="section finder-section" id="assess" style="scroll-margin-top:84px;padding-top:72px"><div class="container">
  <div class="panel finder stack" id="al" data-clarity-mask="true">
    <div class="finder-intro" id="al-intro">
      <div class="stack"><p class="eyebrow">How it works</p><h2 class="h-lg">Seven short steps to your AI leadership score.</h2>
      <ol class="as-stepline"><li>Your business</li><li>Strategy</li><li>Governance</li><li>People</li><li>Skills</li><li>Data and tools</li><li>Measurement</li></ol>
      <p class="muted">Your results appear straight away; your answers are scored in your browser and not saved by us. Not sure of an answer? Choose &ldquo;Not sure&rdquo; and it goes on your list of things to find out.</p></div>
      <div class="btn-row"><button type="button" class="btn" data-al="start">Start</button></div>
    </div>
    <div class="finder-quiz" id="al-quiz" hidden>
      <ol class="as-steps" id="al-steps"></ol>
      <div class="finder-progress"><div class="finder-bar"><span id="al-bar"></span></div></div>
      <p class="as-qcount muted" id="al-qcount"></p>
      <div class="cy-qbox" id="al-qbox"></div>
      <div class="finder-nav"><button type="button" class="btn btn-ghost" id="al-back">← Back</button><span class="cy-left muted" id="al-left"></span><button type="button" class="btn" id="al-next" disabled>Next →</button></div>
    </div>
    <div class="stack" id="al-result" hidden tabindex="-1" aria-labelledby="al-res-h" style="gap:30px">
      <div class="finder-intro"><div class="stack"><p class="eyebrow">Your results</p><h2 class="h-lg" id="al-res-h">Your AI leadership readiness</h2><p class="fm-jump"><a href="#al-report">Get this as a PDF in your inbox →</a></p></div>
        <div class="btn-row"><button type="button" class="btn btn-ghost" data-al="restart">Start again</button></div></div>
      <div class="cy-score" id="al-score"></div>
      <div id="al-areas"></div>
      <div id="al-top"></div>
      <div id="al-plan"></div>
      <div class="erp-lead" id="al-report" style="scroll-margin-top:96px">
        <form class="panel form" data-endpoint="https://api.web3forms.com/submit" data-report-endpoint="https://chmltech-report.quakfoo-lee.workers.dev/" data-report-kind="aileader" data-success-report="Thank you. Your AI Leadership Readiness Report PDF is on its way to your inbox from reports@mail.chmltech.com. If you do not see it in a few minutes, check your junk folder." data-subject="AI leadership readiness report" data-success="Thank you. We have your results and will email your full report within one business day." novalidate>
          <h3 class="h-md" style="font-size:22px">Get the full report</h3>
          <p class="muted" style="font-size:14.5px">Your AI Leadership Readiness Report as a PDF: score by area, top priorities with how to fix them, the 90-day plan and links to the articles. Sent to your inbox in a minute.</p>
          <input class="hp" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">
          <input type="hidden" name="form" value="AI leadership readiness">
          <div class="row">
            <div class="field"><label for="al-name">Full name</label><input id="al-name" name="name" autocomplete="name" required></div>
            <div class="field"><label for="al-email">Work email</label><input id="al-email" name="email" type="email" autocomplete="email" required></div>
          </div>
          <div class="field"><label for="al-co">Company <span class="hint">(optional)</span></label><input id="al-co" name="company" autocomplete="organization"></div>
          <label class="check"><input type="checkbox" name="consent" value="yes" required> I agree that Chmltech Ltd. may email me my report and contact me about it. I can unsubscribe at any time.</label>
          <div><div class="cf-turnstile" data-sitekey="0x4AAAAAAGKoiNXbfnTG_CId" data-size="flexible" data-theme="light" style="margin:4px 0 12px"></div>
          <button class="btn" type="submit">Email me my report</button></div>
          <p class="form-status" role="status" tabindex="-1"></p>
        </form>
        <div class="erp-audit">
          <p class="eyebrow">Free 30-minute AI leadership review</p>
          <h3 class="h-md" style="font-size:24px">Turn the priorities into a plan</h3>
          <p>We go through your results with you and turn them into a one-page AI plan for your team.</p>
          <ul><li>Confirm the use cases worth starting with, or scaling next</li><li>Set the budget, payback test and owners</li><li>Agree the rules for data and human checks</li></ul>
          <div class="btn-row"><a class="btn" href="book">Book my free 30-minute review</a></div>
        </div>
      </div>
      <p class="fm-note">This is a self-assessment based on your answers. It is not an audit, a certification or legal advice. Questions checked December 2026.</p>
    </div>
  </div>
</div></section>

<section class="section" id="what" style="scroll-margin-top:84px"><div class="container stack-lg">
  <div class="section-head"><div class="stack"><p class="eyebrow">What it checks</p><h2 class="h-lg">Six areas of leading and managing AI</h2></div></div>
  <div class="cy-cards al-cards">{cards}</div>
</div></section>

<section class="section sand"><div class="container stack-lg">
  <div class="section-head"><div class="stack"><p class="eyebrow">Read the series</p><h2 class="h-lg">AI Leadership for SMEs</h2></div><a class="btn btn-ghost" href="insights">All articles</a></div>
  <div class="index">
    <a href="post/ai-is-a-leadership-decision-not-an-it-project.html">Part 1: AI is a leadership decision, not an IT project<span aria-hidden="true">→</span></a>
    <a href="post/one-page-ai-strategy-for-smes.html">Part 2: A one-page AI strategy<span aria-hidden="true">→</span></a>
    <a href="post/budgeting-for-ai-real-cost-and-payback-for-smes.html">Part 3: Budgeting for AI: real cost and payback<span aria-hidden="true">→</span></a>
    <a href="post/ai-governance-for-small-businesses.html">Part 4: AI governance for a 20-person company<span aria-hidden="true">→</span></a>
    <a href="post/leading-your-people-through-ai-change.html">Part 5: Leading your people through AI change<span aria-hidden="true">→</span></a>
    <a href="post/ai-skills-by-role-upskill-hire-or-partner.html">Part 6: AI skills by role: upskill, hire or partner<span aria-hidden="true">→</span></a>
    <a href="post/managing-a-hybrid-team-of-people-and-ai-agents.html">Part 7: Managing a hybrid team of people and AI agents<span aria-hidden="true">→</span></a>
    <a href="post/measuring-ai-kpis-and-the-90-day-review.html">Part 8: Measuring AI: KPIs and the 90-day review<span aria-hidden="true">→</span></a>
    <a href="post/choosing-ai-vendors-and-partners-for-smes.html">Part 9: Choosing AI vendors and partners<span aria-hidden="true">→</span></a>
    <a href="post/responsible-ai-and-customer-trust-for-smes.html">Part 10: Responsible AI and customer trust<span aria-hidden="true">→</span></a>
    <a href="post/from-ai-pilots-to-an-ai-operating-system.html">Part 11: From AI pilots to an AI operating system<span aria-hidden="true">→</span></a>
    <a href="cyber-readiness-assessment.html"><strong>Also free: Cyber Readiness Assessment</strong><span aria-hidden="true">→</span></a>
  </div>
</div></section>

<section class="section"><div class="container stack-lg" style="max-width:860px">
  <div class="stack"><p class="eyebrow">Questions</p><h2 class="h-lg">About the scorecard</h2></div>
  <div class="stack">{faq}</div>
</div></section>
</main>
{footer}
{mainjs}
<script src="assets/js/ai-leader.js" defer></script>
<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>
</body>
</html>
'''
OUT.write_text(page)
print('wrote', OUT, len(page), 'bytes')
