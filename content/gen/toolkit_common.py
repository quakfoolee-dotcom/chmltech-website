"""Shared builder for the Chmltech SME Toolkit pages (toolkits V1, Dec 2026).

Each toolkit page = current site head, header and footer (read from ai-leadership-scorecard.html) + a page body in
content/toolkits/<name>_main.html + an emailed report form (report worker, report_kind per toolkit) + an Excel
workbook download dialog (assets/js/download.js). The header gets a "Toolkits" dropdown listing every toolkit in
TOOLKITS; until the dropdown goes site-wide it appears on the toolkit pages only.
"""
import os, re, sys

sys.path.insert(0, os.path.dirname(__file__))
import assetver

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
WORKER = 'https://chmltech-report.quakfoo-lee.workers.dev/'
TOOLKITS = [
    ('business-strategy-toolkit', 'Business Strategy', 'PESTLE, Five Forces, competitors, SWOT, TOWS'),
    ('digital-ai-adoption-toolkit', 'Digital & AI Adoption', 'AI use cases, scoring and a three-pilot plan'),
    ('operations-excellence-toolkit', 'Operations Excellence', 'OEE, waste walk, 5-Why and an improvement plan'),
    ('financial-health-toolkit', 'Financial Health & Cash', 'Cash cycle, ratio check and a 13-week cash flow'),
    ('investment-business-case-toolkit', 'Investment Business Case', 'NPV, IRR, payback, scenarios and funding offsets'),
    ('corporate-strategy-growth-toolkit', 'Corporate Strategy & Growth', 'Ansoff growth options, portfolio and make, buy or partner'),
    ('strategic-planning-execution-toolkit', 'Strategic Planning & Execution', 'OKRs, KPI tree, 90-day plan and quarterly review'),
    ('market-customer-toolkit', 'Market & Customer', 'Segments, value proposition, pricing and sales funnel'),
]


def _src():
    return assetver.strip(open(os.path.join(ROOT, 'ai-leadership-scorecard.html'), encoding='utf-8').read())


def toolkits_dropdown(current):
    links = ''.join(f'<a href="{slug}"{" aria-current=\"page\"" if slug == current else ""}><strong>{name.replace("&", "&amp;")}</strong><span>{desc}</span></a>'
                    for slug, name, desc in TOOLKITS)
    return ('<div class="nav-dd" data-nav-dd><button type="button" class="nav-dd-btn" aria-expanded="false" aria-controls="nav-dd-tk"' + (' aria-current="page"' if current else '') + '>Toolkits'
            '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button>'
            f'<div class="nav-dd-menu" id="nav-dd-tk">{links}</div></div>')


def head(title, desc, url, crumb=None):
    src = _src()
    h = src[:src.index('</head>')]
    h = re.sub(r'<title>.*?</title>', lambda m: f'<title>{title}</title>', h)
    for prop in ('name="description"', 'property="og:description"'):
        h = re.sub(r'(<meta ' + prop + r' content=")[^"]*', lambda m: m.group(1) + desc, h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + title, h)
    h = h.replace('https://www.chmltech.com/ai-leadership-scorecard', url)
    h = h.replace('Free AI Leadership Readiness Scorecard for SMEs | Chmltech', title)
    h = re.sub(r'<link rel="stylesheet" href="assets/css/(course-finder|erp|assess|funding-match|cyber-assess)\.css">\n', '', h)
    h = re.sub(r'<style>@media \(min-width:861px\)\{\.al-cards.*?</style>\n', '', h)
    h = h.replace('<link rel="stylesheet" href="assets/css/styles.css">',
                  '<link rel="stylesheet" href="assets/css/styles.css">\n<link rel="stylesheet" href="assets/css/toolkit.css">\n'
                  '<link rel="stylesheet" href="assets/css/download.css">')
    h = h.replace('<meta name="twitter:card" content="summary_large_image">', '<meta name="twitter:card" content="summary">')
    if crumb: h = h.replace('"name":"' + title + '"', '"name":"' + crumb + '"')
    assert title in h and 'toolkit.css' in h and 'al-cards' not in h and 'scorecard' not in h.split('<title>')[1].split('</title>')[0]
    return h


def header(current):
    src = _src()
    hd = re.search(r'<a class="skip".*?</header>', src, re.S).group(0).replace(' aria-current="page"', '')
    # V5.161: the source page may already carry the site-wide Toolkits dropdown (nav_toolkits_dropdown.py); replace it.
    hd = re.sub(r'<div class="nav-dd" data-nav-dd><button type="button" class="nav-dd-btn" aria-expanded="false" aria-controls="nav-dd-tk".*?</div></div>\n?\s*', '', hd, flags=re.S)
    return hd.replace('<a href="digital-assessment">Digital Assessment</a>', toolkits_dropdown(current) + '\n      <a href="digital-assessment">Digital Assessment</a>')


def footer():
    return re.search(r'<footer class="site-footer">.*?</footer>', _src(), re.S).group(0)


def sitekey():
    return re.search(r'data-sitekey="([^"]+)"', _src()).group(1)


def report_form(prefix, kind, subject, title, blurb, success, review_eyebrow, review_title, review_text):
    return f'''
  <div class="tk-report" id="{prefix}-report" hidden>
    <form class="panel form" data-endpoint="https://api.web3forms.com/submit" data-report-endpoint="{WORKER}" data-report-kind="{kind}" data-subject="{subject}" data-success-report="{success}" data-success="Thank you. We have your results and will email your report within one business day." novalidate>
      <h3 class="h-md" style="font-size:22px">{title}</h3>
      <p class="muted" style="font-size:14.5px">{blurb}</p>
      <input class="hp" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">
      <input type="hidden" name="form" value="{subject}">
      <div class="row">
        <div class="field"><label for="{prefix}-rname">Full name</label><input id="{prefix}-rname" name="name" autocomplete="name" required></div>
        <div class="field"><label for="{prefix}-remail">Work email</label><input id="{prefix}-remail" name="email" type="email" autocomplete="email" required></div>
      </div>
      <div class="field"><label for="{prefix}-rco">Company <span class="hint">(optional)</span></label><input id="{prefix}-rco" name="company" autocomplete="organization"></div>
      <label class="check"><input type="checkbox" name="consent" value="yes" required> I agree that Chmltech Ltd. may email me my report and contact me about it. I can unsubscribe at any time.</label>
      <div><div class="cf-turnstile" data-sitekey="{sitekey()}" data-size="flexible" data-theme="light" style="margin:4px 0 12px"></div>
      <button class="btn" type="submit">Email me my report</button></div>
      <p class="form-status" role="status" tabindex="-1"></p>
    </form>
    <div class="panel tk-review"><p class="eyebrow">{review_eyebrow}</p><h3 class="h-md">{review_title}</h3><p>{review_text}</p><div class="btn-row" style="margin-top:16px"><a class="btn" href="book">Book my free review</a></div></div>
  </div>'''


def download_dialog(xlsx, fname, title, ref, paper):
    return f'''<dialog class="j-dialog" id="dl" aria-labelledby="dl-title" data-file="{xlsx}" data-fname="{fname}" data-title="{title}" data-ref="{ref}">
  <form method="dialog" class="form j-dl-form" novalidate>
    <button type="button" class="j-dl-close" aria-label="Close">×</button>
    <p class="eyebrow">Chmltech SME Toolkit · Free workbook</p>
    <h2 class="h-md" id="dl-title">Download the workbook</h2>
    <p class="muted j-dl-paper">{paper}</p>
    <input class="hp" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">
    <div class="field"><label for="dl-name">Full name</label><input id="dl-name" name="name" autocomplete="name" required></div>
    <div class="field"><label for="dl-email">Work email</label><input id="dl-email" name="email" type="email" autocomplete="email" required></div>
    <div class="field"><label for="dl-company">Company <span class="hint">(optional)</span></label><input id="dl-company" name="company" autocomplete="organization"></div>
    <label class="j-dl-consent"><input type="checkbox" name="updates" value="Yes"> Send me occasional updates on new Chmltech articles and services. I can unsubscribe at any time.</label>
    <p class="j-dl-note">We use your details to record this request and may follow up about it. See our <a href="privacy" target="_blank" rel="noopener">privacy notice</a>.</p>
    <button type="submit" class="btn">Download workbook</button>
    <p class="form-status" role="status" tabindex="-1"></p>
  </form>
</dialog>'''


NOTE = '<p class="muted" style="font-size:13.5px;margin-top:12px">Your answers stay in this browser'


def write(slug, title, desc, main, report, dialog, script, crumb=None, css=None):
    assert main.count(NOTE) == 1
    main = main.replace('\n  ' + NOTE, report + '\n  ' + NOTE).replace('</main>', dialog + '\n</main>')
    hd = head(title, desc, 'https://www.chmltech.com/' + slug, crumb)
    if css:  # an extra stylesheet for one toolkit (wave 2: assets/css/toolkit-<prefix>.css), loaded after toolkit.css
        hd = hd.replace('</head>', '') + f'<link rel="stylesheet" href="assets/css/{css}">\n'
    html = (hd + '</head>\n<body>\n' + header(slug) + '\n' + main + '\n' + footer() + '\n'
            f'<script src="assets/js/main.js" defer></script>\n<script src="assets/js/{script}" defer></script>\n'
            '<script src="assets/js/download.js" defer></script>\n'
            '<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>\n</body>\n</html>\n')
    html = assetver.stamp(html, ROOT)
    open(os.path.join(ROOT, slug + '.html'), 'w', encoding='utf-8').write(html)
    print('wrote', slug + '.html', len(html))
