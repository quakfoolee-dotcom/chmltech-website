"""Business Strategy Toolkit page (V5): business-strategy-toolkit.html. Run from the repo root:
    python3 content/gen/strategy_toolkit_page.py
Report: report_kind=strategy (report worker V33+). Workbook: assets/downloads/Chmltech_Business_Strategy_Toolkit.xlsx.
"""
import os, re, sys

sys.path.insert(0, os.path.dirname(__file__))
import toolkit_common as tc

MAIN = open(os.path.join(tc.ROOT, 'content', 'toolkits', 'business_strategy_main.html'), encoding='utf-8').read()
XLSX = 'assets/downloads/Chmltech_Business_Strategy_Toolkit.xlsx'
OLD_CARD = re.search(r'<div class="tk-card"><span class="tk-st st-next">Coming next</span><h3>Excel workbook</h3>.*?</div>', MAIN)
if OLD_CARD:
    MAIN = MAIN.replace(OLD_CARD.group(0), '<div class="tk-card"><span class="tk-st st-live">Live</span><h3>Excel workbook</h3><p>The whole toolkit as a workbook for your planning day, with a quarterly review tab. Free with your name and email.</p>'
                        f'<a class="btn btn-ghost" href="{XLSX}" data-dl download style="align-self:flex-start;margin-top:auto">Download the workbook</a></div>')
MAIN = MAIN.replace('<a href="funding"><strong>Next: find funding for your priorities</strong>',
                    '<a href="digital-ai-adoption-toolkit"><strong>Also: the Digital &amp; AI Adoption Toolkit</strong>') \
    if '<a href="digital-ai-adoption-toolkit">' not in MAIN else MAIN

tc.write(
    'business-strategy-toolkit',
    'Free Business Strategy Toolkit for Canadian SMEs | Chmltech',
    'Free business strategy toolkit for Canadian SMEs: PESTLE, Five Forces, competitor matrix and SWOT to TOWS, ending in a one-page strategy and Excel workbook.'
    ,
    MAIN,
    tc.report_form('tk', 'strategy', 'Business strategy toolkit report', 'Email me my Strategy on a Page',
                   'Your page as a PDF, with the full PESTLE ranking, Five Forces and competitor scores, SWOT and TOWS options, sent to your inbox in a minute.',
                   'Thank you. Your Strategy on a Page PDF is on its way to your inbox from reports@mail.chmltech.com. If you do not see it in a few minutes, check your junk folder.',
                   'Free 30-minute strategy review', 'Pressure-test your priorities',
                   'We go through your page with you: are these the right three, what will they cost, and what funding can help pay for them.'),
    tc.download_dialog(XLSX, 'Chmltech_Business_Strategy_Toolkit.xlsx', 'Business Strategy Toolkit (Excel workbook)',
                       'Business strategy toolkit workbook',
                       'Business Strategy Toolkit (Excel workbook): PESTLE, Five Forces, competitor matrix, SWOT, TOWS, Strategy on a Page and a quarterly review'),
    'bs-toolkit.js',
    crumb='Business Strategy Toolkit',
)
