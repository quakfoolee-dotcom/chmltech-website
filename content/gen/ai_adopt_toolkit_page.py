"""Digital & AI Adoption Toolkit page (V1): digital-ai-adoption-toolkit.html. Run from the repo root:
    python3 content/gen/ai_adopt_toolkit_page.py
Report: report_kind=aiadopt (report worker V34). Workbook: assets/downloads/Chmltech_Digital_AI_Adoption_Toolkit.xlsx.
"""
import os, sys

sys.path.insert(0, os.path.dirname(__file__))
import toolkit_common as tc

MAIN = open(os.path.join(tc.ROOT, 'content', 'toolkits', 'ai_adoption_main.html'), encoding='utf-8').read()
XLSX = 'assets/downloads/Chmltech_Digital_AI_Adoption_Toolkit.xlsx'
MAIN = MAIN.replace(f'<a class="btn btn-ghost" href="{XLSX}" data-dl download', f'<a class="btn btn-ghost" href="{XLSX}" data-dl download')

tc.write(
    'digital-ai-adoption-toolkit',
    'Free Digital and AI Adoption Toolkit for Canadian SMEs | Chmltech',
    'Free AI adoption toolkit for Canadian SMEs: readiness check, 34 AI use cases scored for value, effort and risk, and a three-pilot plan with guardrails.'
    ,
    MAIN,
    tc.report_form('ak', 'aiadopt', 'Digital and AI adoption toolkit report', 'Email me my AI Pilot Plan',
                   'Your pilot plan as a PDF, with your readiness check, all the use cases you scored, the guardrails and links to the next steps, sent to your inbox in a minute.',
                   'Thank you. Your AI Pilot Plan PDF is on its way to your inbox from reports@mail.chmltech.com. If you do not see it in a few minutes, check your junk folder.',
                   'Free 30-minute AI adoption review', 'Turn the pilots into results',
                   'We go through your plan with you: are these the right pilots, which tools fit the software you already use, and what funding can help pay for them.'),
    tc.download_dialog(XLSX, 'Chmltech_Digital_AI_Adoption_Toolkit.xlsx', 'Digital and AI Adoption Toolkit (Excel workbook)',
                       'Digital and AI adoption toolkit workbook',
                       'Digital &amp; AI Adoption Toolkit (Excel workbook): readiness check, 34 use cases, scoring, pilot plan and a 12-week pilot tracker'),
    'ai-adopt-toolkit.js',
    crumb='Digital and AI Adoption Toolkit',
)
