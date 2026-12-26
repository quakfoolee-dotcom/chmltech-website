"""Corporate Strategy & Growth Toolkit page (V2): corporate-strategy-growth-toolkit.html. Run from the repo root:
    python3 content/gen/growth_toolkit_page.py
Report: report_kind=growth. Workbook: assets/downloads/Chmltech_Corporate_Strategy_Growth_Toolkit.xlsx
(built by content/toolkits/make_growth_xlsx.py). Extra styles: assets/css/toolkit-gr.css.
"""
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
import toolkit_common as tc

MAIN = open(os.path.join(tc.ROOT, 'content', 'toolkits', 'growth_strategy_main.html'), encoding='utf-8').read()
XLSX = 'assets/downloads/Chmltech_Corporate_Strategy_Growth_Toolkit.xlsx'

tc.write(
    'corporate-strategy-growth-toolkit',
    'Free Corporate Strategy and Growth Toolkit for Canadian SMEs | Chmltech',
    'Free growth toolkit for Canadian SMEs: portfolio matrix, Ansoff growth options, export market selector and make, buy or partner, plus an Excel workbook.',
    MAIN,
    tc.report_form('gr', 'growth', 'Corporate strategy and growth toolkit report', 'Email me my Growth Plan',
                   'Your plan as a PDF, with your portfolio, ranked growth options, export markets, make-buy-partner route, first moves and a 90-day plan, sent to your inbox in a minute.',
                   'Thank you. Your Growth Plan PDF is on its way to your inbox from reports@mail.chmltech.com. If you do not see it in a few minutes, check your junk folder.',
                   'Free 30-minute growth strategy review', 'Turn the plan into growth',
                   'We go through your plan with you: whether your top option holds up, how to test it cheaply, and which export, funding and partner programs fit.'),
    tc.download_dialog(XLSX, 'Chmltech_Corporate_Strategy_Growth_Toolkit.xlsx', 'Corporate Strategy and Growth Toolkit (Excel workbook)',
                       'Corporate strategy and growth toolkit workbook',
                       'Corporate Strategy &amp; Growth Toolkit (Excel workbook): portfolio matrix, Ansoff growth options, export markets, make, buy or partner, and a one-page growth plan'),
    'growth-toolkit.js',
    crumb='Corporate Strategy and Growth Toolkit',
    css='toolkit-gr.css',
)
