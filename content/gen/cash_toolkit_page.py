"""Financial Health & Cash Toolkit page (V1): financial-health-toolkit.html. Run from the repo root:
    python3 content/gen/cash_toolkit_page.py
Report: report_kind=cash (report worker V36). Workbook: assets/downloads/Chmltech_Financial_Health_Cash_Toolkit.xlsx.
"""
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
import toolkit_common as tc

MAIN = open(os.path.join(tc.ROOT, 'content', 'toolkits', 'cash_health_main.html'), encoding='utf-8').read()
XLSX = 'assets/downloads/Chmltech_Financial_Health_Cash_Toolkit.xlsx'

tc.write(
    'financial-health-toolkit',
    'Free Financial Health and Cash Toolkit for Canadian SMEs | Chmltech',
    'Free cash toolkit for Canadian SMEs: cash conversion cycle, an eight-ratio health check and a 13-week cash flow forecast, plus an Excel workbook.'
    ,
    MAIN,
    tc.report_form('fh', 'cash', 'Financial health and cash toolkit report', 'Email me my Cash Health Plan',
                   'Your plan as a PDF, with your cash cycle, ratio check, 13-week low point, actions and a 90-day plan, sent to your inbox in a minute.',
                   'Thank you. Your Cash Health Plan PDF is on its way to your inbox from reports@mail.chmltech.com. If you do not see it in a few minutes, check your junk folder.',
                   'Free 30-minute cash and financing review', 'Turn the plan into cash',
                   'We go through your plan with you: which levers free the most cash fastest, how to present the numbers to your lender, and what financing or funding fits.'),
    tc.download_dialog(XLSX, 'Chmltech_Financial_Health_Cash_Toolkit.xlsx', 'Financial Health and Cash Toolkit (Excel workbook)',
                       'Financial health and cash toolkit workbook',
                       'Financial Health &amp; Cash Toolkit (Excel workbook): your numbers, cash conversion cycle, ratio check and a 13-week cash flow'),
    'cash-toolkit.js',
    crumb='Financial Health and Cash Toolkit',
)
