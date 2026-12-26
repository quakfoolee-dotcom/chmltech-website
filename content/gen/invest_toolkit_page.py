"""Investment Business Case Toolkit page (V2): investment-business-case-toolkit.html. Run from the repo root:
    python3 content/gen/invest_toolkit_page.py
Report: report_kind=invest (report worker: add the KINDS entry). Workbook: assets/downloads/Chmltech_Investment_Business_Case_Toolkit.xlsx.
"""
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
import toolkit_common as tc

MAIN = open(os.path.join(tc.ROOT, 'content', 'toolkits', 'invest_case_main.html'), encoding='utf-8').read()
XLSX = 'assets/downloads/Chmltech_Investment_Business_Case_Toolkit.xlsx'
DESC = 'Free investment toolkit for Canadian SMEs: NPV, IRR, payback, best and worst cases, grants and loans, and a one-page business case, plus an Excel workbook.'
assert len(DESC) <= 160, len(DESC)

tc.write(
    'investment-business-case-toolkit',
    'Free Investment Business Case Toolkit for Canadian SMEs | Chmltech',
    DESC,
    MAIN,
    tc.report_form('iv', 'invest', 'Investment business case toolkit report', 'Email me my Business Case',
                   'Your business case as a PDF, with the NPV, IRR and payback, your scenarios, funding, risks, recommendation and a 90-day plan, sent to your inbox in a minute.',
                   'Thank you. Your Business Case PDF is on its way to your inbox from reports@mail.chmltech.com. If you do not see it in a few minutes, check your junk folder.',
                   'Free 30-minute business case review', 'Make the case to your lender',
                   'We go through your case with you: whether the numbers hold up, which assumptions a lender will question, and what funding or financing may fit the project.'),
    tc.download_dialog(XLSX, 'Chmltech_Investment_Business_Case_Toolkit.xlsx', 'Investment Business Case Toolkit (Excel workbook)',
                       'Investment business case toolkit workbook',
                       'Investment Business Case Toolkit (Excel workbook): cash flows, NPV and IRR, scenarios and a tornado table, funding offsets with a loan schedule, and a one-page business case'),
    'invest-toolkit.js',
    crumb='Investment Business Case Toolkit',
    css='toolkit-iv.css',
)
