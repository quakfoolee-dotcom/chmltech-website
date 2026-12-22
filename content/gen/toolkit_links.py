"""Point related articles to the SME toolkits (V5.161).

Each toolkit's "Read next" posts (from content/toolkits/*_main.html) get a sidebar card under the Contents box that links
back to the toolkit, between <!--tk-side-->...<!--/tk-side--> markers. A post listed by more than one toolkit links to the
first one in TOOLKIT_ORDER. Safe to run any number of times. Styles: .ail-side (assets/css/styles.css).

Run from the site root: python3 content/gen/toolkit_links.py .
"""
import os, re, sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
TOOLKITS = [  # slug, main html, card heading, card text
    ('financial-health-toolkit', 'cash_health_main.html', 'Financial Health & Cash Toolkit',
     'Work out your own cash cycle, check eight ratios and forecast 13 weeks of cash. Free, with an emailed plan.'),
    ('operations-excellence-toolkit', 'ops_excellence_main.html', 'Operations Excellence Toolkit',
     'Measure OEE on your lines, walk for the eight wastes and find root causes with 5-Why. Free, with an emailed plan.'),
    ('digital-ai-adoption-toolkit', 'ai_adoption_main.html', 'Digital & AI Adoption Toolkit',
     'Score 34 SME AI use cases for value, effort and risk and leave with a three-pilot plan. Free, with an emailed plan.'),
    ('business-strategy-toolkit', 'business_strategy_main.html', 'Business Strategy Toolkit',
     'PESTLE, Five Forces, competitors, SWOT and TOWS, ending in a one-page strategy. Free, with an emailed plan.'),
]
BLOCK = re.compile(r'\s*<!--tk-side-->.*?<!--/tk-side-->', re.S)


def card(slug, title, text):
    t = title.replace('&', '&amp;')
    return (f'\n    <!--tk-side--><div class="card ail-side"><p class="eyebrow">Free SME toolkit</p><h3>{t}</h3><p>{text}</p>'
            f'<a class="btn" href="../{slug}" style="align-self:flex-start">Open the toolkit</a></div><!--/tk-side-->')


def main():
    target = {}
    for slug, main, title, text in TOOLKITS:
        src = open(os.path.join(ROOT, 'content', 'toolkits', main), encoding='utf-8').read()
        for p in re.findall(r'<a href="post/([a-z0-9-]+)"', src):
            target.setdefault(p, (slug, title, text))
    n = 0
    for post, (slug, title, text) in sorted(target.items()):
        f = os.path.join(ROOT, 'post', post + '.html')
        if not os.path.exists(f):
            print('missing post', post); continue
        s = open(f, encoding='utf-8').read()
        out = BLOCK.sub('', s)
        m = re.search(r'<aside class="aside-sticky">\s*(<div class="card a-toc".*?</div>)?', out, re.S)
        if not m:
            print('no sidebar', post); continue
        out = out[:m.end()] + card(slug, title, text) + out[m.end():]
        if out != s:
            open(f, 'w', encoding='utf-8').write(out); n += 1
    print(f'toolkit cards written in {n} posts ({len(target)} linked)')


if __name__ == '__main__':
    main()
