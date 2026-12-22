"""Operations Excellence Toolkit page (V1): operations-excellence-toolkit.html. Run from the repo root:
    python3 content/gen/ops_toolkit_page.py
Report: report_kind=opsex (report worker V35). Workbook: assets/downloads/Chmltech_Operations_Excellence_Toolkit.xlsx.
"""
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
import toolkit_common as tc

MAIN = open(os.path.join(tc.ROOT, 'content', 'toolkits', 'ops_excellence_main.html'), encoding='utf-8').read()
XLSX = 'assets/downloads/Chmltech_Operations_Excellence_Toolkit.xlsx'

tc.write(
    'operations-excellence-toolkit',
    'Free Operations Excellence Toolkit for Canadian SMEs | Chmltech',
    'Free operations toolkit for Canadian SMEs: OEE calculator, an eight-wastes walk and 5-Why root cause, ending in a one-page improvement plan and Excel workbook.'
    ,
    MAIN,
    tc.report_form('ox', 'opsex', 'Operations excellence toolkit report', 'Email me my Operations Improvement Plan',
                   'Your plan as a PDF, with your OEE results, top wastes, root causes, actions and a 90-day plan, sent to your inbox in a minute.',
                   'Thank you. Your Operations Improvement Plan PDF is on its way to your inbox from reports@mail.chmltech.com. If you do not see it in a few minutes, check your junk folder.',
                   'Free 30-minute operations review', 'Turn the findings into results',
                   'We go through your plan with you: are these the right problems, what a realistic OEE target is for your lines, and what funding can help pay for improvements.'),
    tc.download_dialog(XLSX, 'Chmltech_Operations_Excellence_Toolkit.xlsx', 'Operations Excellence Toolkit (Excel workbook)',
                       'Operations excellence toolkit workbook',
                       'Operations Excellence Toolkit (Excel workbook): OEE for three lines, waste walk, 5-Why, improvement plan and a 12-week tracker'),
    'ops-toolkit.js',
    crumb='Operations Excellence Toolkit',
)
