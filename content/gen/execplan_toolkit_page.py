"""Strategic Planning & Execution Toolkit page (V1): strategic-planning-execution-toolkit.html. Run from the repo root:
    python3 content/gen/execplan_toolkit_page.py
Report: report_kind=execplan (needs the execplan KINDS entry in the report worker). Workbook: assets/downloads/Chmltech_Strategic_Planning_Execution_Toolkit.xlsx.
"""
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
import toolkit_common as tc

MAIN = open(os.path.join(tc.ROOT, 'content', 'toolkits', 'execplan_main.html'), encoding='utf-8').read()
XLSX = 'assets/downloads/Chmltech_Strategic_Planning_Execution_Toolkit.xlsx'

tc.write(
    'strategic-planning-execution-toolkit',
    'Free Strategic Planning and Execution Toolkit for SMEs | Chmltech',
    'Free execution toolkit for Canadian SMEs: OKRs with a Balanced Scorecard, a KPI tree, a 90-day plan and review rhythm, plus an Excel workbook.',
    MAIN,
    tc.report_form('pe', 'execplan', 'Strategic planning and execution toolkit report', 'Email me my Execution Plan',
                   'Your plan as a PDF, with your priorities, OKRs, KPI tree and biggest lever, 90-day initiatives, meeting rhythm and next 90 days, sent to your inbox in a minute.',
                   'Thank you. Your Execution Plan PDF is on its way to your inbox from reports@mail.chmltech.com. If you do not see it in a few minutes, check your junk folder.',
                   'Free 30-minute execution planning review', 'Make the plan happen',
                   'We go through your plan with you: whether the key results measure the right things, which lever to pull first, and how to run the weekly and quarterly reviews with your team.'),
    tc.download_dialog(XLSX, 'Chmltech_Strategic_Planning_Execution_Toolkit.xlsx', 'Strategic Planning and Execution Toolkit (Excel workbook)',
                       'Strategic planning and execution toolkit workbook',
                       'Strategic Planning &amp; Execution Toolkit (Excel workbook): OKRs with quality checks, a KPI tree, a 13-week plan, the meeting rhythm and a quarterly scorecard'),
    'execplan-toolkit.js',
    crumb='Strategic Planning and Execution Toolkit',
    css='toolkit-pe.css',
)
