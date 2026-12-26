"""Market & Customer Toolkit page (V1 draft): market-customer-toolkit.html. Run from the repo root:
    python3 content/gen/market_toolkit_page.py
Report: report_kind=market (report worker KINDS entry `market`). Workbook: assets/downloads/Chmltech_Market_Customer_Toolkit.xlsx.
Extra styles: assets/css/toolkit-mk.css. Script: assets/js/market-toolkit.js.
"""
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
import toolkit_common as tc

MAIN = open(os.path.join(tc.ROOT, 'content', 'toolkits', 'market_customer_main.html'), encoding='utf-8').read()
XLSX = 'assets/downloads/Chmltech_Market_Customer_Toolkit.xlsx'
DESC = ('Free market toolkit for Canadian SMEs: score customer segments, build a value proposition, check prices and '
        'fix the sales funnel, plus an Excel workbook.')
assert len(DESC) <= 160, len(DESC)

tc.write(
    'market-customer-toolkit',
    'Free Market and Customer Toolkit for Canadian SMEs | Chmltech',
    DESC,
    MAIN,
    tc.report_form('mk', 'market', 'Market and customer toolkit report', 'Email me my Market Plan',
                   'Your plan as a PDF, with your focus segment, value proposition, pricing check, funnel fix, actions, KPIs and a 90-day plan, sent to your inbox in a minute.',
                   'Thank you. Your Market Plan PDF is on its way to your inbox from reports@mail.chmltech.com. If you do not see it in a few minutes, check your junk folder.',
                   'Free 30-minute market and pricing review', 'Turn the plan into sales',
                   'We go through your plan with you: whether the focus segment and value proposition hold up, how to make and explain a price change, and which funnel fix pays back first.'),
    tc.download_dialog(XLSX, 'Chmltech_Market_Customer_Toolkit.xlsx', 'Market and Customer Toolkit (Excel workbook)',
                       'Market and customer toolkit workbook',
                       'Market &amp; Customer Toolkit (Excel workbook): customer segments, value proposition canvas, pricing check, sales funnel and a one-page market plan'),
    'market-toolkit.js',
    crumb='Market and Customer Toolkit',
    css='toolkit-mk.css',
)
