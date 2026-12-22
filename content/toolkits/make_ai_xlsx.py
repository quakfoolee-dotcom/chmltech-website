import json
exec(open('/home/claude/build/xlsx_helpers_ai.py').read().replace('_V1.xlsx', '_V2.xlsx').replace("VER = 'V1 · December 2026'", "VER = 'V2 · December 2026'"))
from openpyxl.worksheet.pagebreak import Break

LIB = json.load(open('/home/claude/build/lib.json'))
DEPTS = {'S': 'Sales and marketing', 'C': 'Customer service', 'O': 'Operations and production', 'F': 'Finance and admin', 'H': 'People and HR', 'K': 'Knowledge and analysis'}
INDS = ['Manufacturing', 'Distribution and wholesale', 'Construction and trades', 'Professional services', 'Retail and e-commerce', 'Food and beverage', 'Technology', 'Health care', 'Other']
READY = ['We use business accounts for AI tools (with data controls), not free personal accounts',
         'We have a written AI use policy that staff have read',
         'One named person owns AI adoption and has time for it',
         'Our key data lives in business systems, not scattered spreadsheets',
         'We measure the processes we want to improve (time, errors, cost)']

# ------------------------------------------------------------------ Cover
ws = wb.active; ws.title = 'Cover'; ws.sheet_view.showGridLines = False
for col, w in {'A': 4, 'B': 30, 'C': 70}.items(): ws.column_dimensions[col].width = w
img = XLImage(LOGO); img.width, img.height = 130, 94; ws.add_image(img, 'B2')
ws['B9'] = 'CHMLTECH  |  SME TOOLKIT'; ws['B9'].font = font(size=10, bold=True, color=GDK)
ws['B10'] = 'Digital & AI Adoption Toolkit'; ws['B10'].font = font(size=26, bold=True, color=NAVY)
ws['B11'] = 'Pick the right AI projects. Prove them in 90 days.'; ws['B11'].font = font(size=13, color=BLUE)
ws['B13'] = ('A planning workbook for owners and managers of Canadian small and medium-sized businesses: check your readiness, '
             'pick from 34 SME use cases, score them for value, effort and risk, and run three pilots with owners, measures and guardrails.')
ws.merge_cells('B13:C13'); ws['B13'].alignment = WRAP; ws['B13'].font = font(size=11); ws.row_dimensions[13].height = 48
ws['B15'] = 'Contents'; ws['B15'].font = font(size=12, bold=True, color=NAVY)
contents = [('How to use', 'Steps, the colour key and a two-hour team session'),
            ('1 Start', 'Your business, hourly staff cost and a five-question readiness check'),
            ('2 Use cases', '34 common SME use cases plus your own: pick, score and estimate the value'),
            ('3 Pilot plan', 'Your three pilots with approach, owner, measure and guardrails'),
            ('4 Pilot tracker', 'Track each pilot week by week for 12 weeks')]
for i, (s_, d) in enumerate(contents):
    r = 16 + i
    c = ws.cell(row=r, column=2, value=s_); c.hyperlink = Hyperlink(ref=c.coordinate, location=f"'{s_}'!A1"); c.font = font(size=11, color=BLUE, underline='single')
    ws.cell(row=r, column=3, value=d).font = font(size=11)
ws['B22'] = 'Also online'; ws['B22'].font = font(size=12, bold=True, color=NAVY)
ws['B23'] = 'Interactive version, free: chmltech.com/digital-ai-adoption-toolkit'
ws['B23'].hyperlink = 'https://www.chmltech.com/digital-ai-adoption-toolkit'; ws['B23'].font = font(size=11, color=BLUE, underline='single')
ws['B24'] = 'Check readiness first: chmltech.com/digital-assessment'; ws['B24'].hyperlink = 'https://www.chmltech.com/digital-assessment'; ws['B24'].font = font(size=11, color=BLUE, underline='single')
ws['C24'] = 'and chmltech.com/ai-leadership-scorecard'; ws['C24'].hyperlink = 'https://www.chmltech.com/ai-leadership-scorecard'; ws['C24'].font = font(size=11, color=BLUE, underline='single')
ws['B26'] = ('This workbook is a planning aid. Hours and dollar values are rough estimates. It is not legal, privacy or financial advice. '
             'The use cases are general and were written in December 2026; check what applies to your business.')
ws.merge_cells('B26:C26'); ws['B26'].alignment = WRAP; ws['B26'].font = font(size=9, italic=True, color=MUTED); ws.row_dimensions[26].height = 30
ws['B28'] = f'© 2026 Chmltech Ltd. · Vancouver, BC · info@chmltech.com · {VER}'; ws['B28'].font = font(size=9, color=MUTED)
ws.page_setup.orientation = 'portrait'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 1; ws.sheet_properties.pageSetUpPr.fitToPage = True

# ------------------------------------------------------------------ How to use
ws = sheet('How to use', {'A': 4, 'B': 24, 'C': 92}, 'How to use this workbook', 'Work through the tabs in order. Each tab feeds the next, so you only type things once.')
steps = [('1 Start', 'Enter your business, the average hourly cost of staff time (wage plus benefits) and answer the five readiness questions.'),
         ('2 Use cases', 'Mark Yes in "Pick?" for every use case that could help. Adjust the typical value, effort and risk (1 low – 5 high) and hours saved per week. Add your own in the blank rows. Mark up to three as pilots, or leave them and the workbook suggests the best three.'),
         ('3 Pilot plan', 'Check the three pilots. Name the owner, approach and measure for each in 2 Use cases (columns M–O), so they stay with the use case if the ranking changes. The guardrails are filled in from your answers.'),
         ('4 Pilot tracker', 'Each week, record status, hours saved and errors found for each pilot. Decide at week 12: scale, adjust or stop.')]
section(ws, 'B4', 'Steps')
for i, (s_, d) in enumerate(steps):
    r = 5 + i
    lb = ws.cell(row=r, column=2, value=s_); lb.font = font(bold=True); lb.alignment = WRAP
    c = ws.cell(row=r, column=3, value=d); c.alignment = WRAP; c.font = font(); ws.row_dimensions[r].height = 44
section(ws, 'B10', 'Colour key')
ws['B11'] = 'Type here'; inp(ws['B11']); ws['B11'].protection = Protection(locked=True)
ws['C11'] = 'Light yellow cells with blue text are yours to fill in. Lists and 1–5 scores have drop-downs. Typical scores are filled in for you to change.'
ws['B12'] = 'Calculated'; out(ws['B12'])
ws['C12'] = 'White cells are calculated. Green text is pulled from an earlier tab: change it there. Sheets are protected (no password) so formulas are not overwritten by accident.'
ws['C12'].alignment = WRAP; ws.row_dimensions[12].height = 30
ws['B13'] = 'Example'; ws['B13'].font = font(italic=True, color=MUTED); ws['B13'].fill = fill('EEEEEE'); ws['B13'].border = BOX
ws['C13'] = 'Grey italic rows show the expected format. They are not counted.'
section(ws, 'B15', 'Two-hour team session (suggested)')
agenda = [('0:00 – 0:15', 'Readiness check together. Agree who owns AI adoption.'),
          ('0:15 – 0:55', 'Use cases: each manager picks the ones that would help their team.'),
          ('0:55 – 1:35', 'Scoring: agree value, effort, risk and honest hours saved.'),
          ('1:35 – 2:00', 'Pilot plan: three pilots, owners, measures and the first two weeks.')]
for i, (t, d) in enumerate(agenda):
    ws.cell(row=16 + i, column=2, value=t).font = font(bold=True)
    ws.cell(row=16 + i, column=3, value=d).alignment = WRAP

# ------------------------------------------------------------------ 1 Start
ST = '1 Start'
ws = sheet(ST, {'A': 4, 'B': 70, 'C': 34}, '1 · Start here', 'These details appear on your pilot plan. Do the free Digital Assessment and AI Leadership Scorecard first if you can.')
fields = [('Business name', None), ('Industry', None), ('Employees', None), ('Average hourly cost of staff time ($, wage plus benefits)', 45)]
for i, (l, v) in enumerate(fields):
    r = 4 + i
    ws.cell(row=r, column=2, value=l).font = font(bold=True)
    c = ws.cell(row=r, column=3, value=v); inp(c, center=(i == 3))
ws['C7'].number_format = '$#,##0.00'
dv_list(ws, INDS, 'C5'); dv_list(ws, ['1–9', '10–49', '50–99', '100–499'], 'C6')
dvr = DataValidation(type='decimal', operator='between', formula1='0', formula2='1000', allow_blank=True); dvr.error = 'Enter an hourly cost from 0 to 1,000.'; dvr.showErrorMessage = True
ws.add_data_validation(dvr); dvr.add('C7')
section(ws, 'B9', 'Quick readiness check')
hdr(ws, 10, ['Statement', 'Yes or Not yet'], start=2)
R0 = 11
for i, q in enumerate(READY):
    r = R0 + i
    out(ws.cell(row=r, column=2, value=q)); inp(ws.cell(row=r, column=3), center=True); ws.row_dimensions[r].height = 28
dv_list(ws, ['Yes', 'Not yet'], f'C{R0}:C{R0 + 4}')
ws['B17'] = 'Readiness (out of 5)'; ws['B17'].font = font(bold=True)
ws['C17'] = f'=COUNTIF(C{R0}:C{R0 + 4},"Yes")'; out(ws['C17'], center=True, bold=True)
ws['B19'] = 'If the hourly cost is left blank, $45 is used.'; ws['B19'].font = font(size=9, italic=True, color=MUTED)
ws['B18'] = (f'=IF(COUNTA(C{R0}:C{R0 + 4})<5,"Answer all five to see your result.",IF(C17>=4,"Ready to pilot.",IF(C17>=2,"Ready for low-risk pilots: the plan adds the missing guardrails.",'
             '"Start with the basics: pick internal, low-risk use cases first.")))')
ws['B18'].font = font(bold=True, color=NAVY); ws.merge_cells('B18:C18')
ws.conditional_formatting.add(f'C{R0}:C{R0 + 4}', CellIsRule(operator='equal', formula=['"Yes"'], fill=fill('E3F1D0')))
ws.conditional_formatting.add(f'C{R0}:C{R0 + 4}', CellIsRule(operator='equal', formula=['"Not yet"'], fill=fill('FBE1DC')))
RATE = f"IF(ISNUMBER('{ST}'!$C$7),'{ST}'!$C$7,45)"

# ------------------------------------------------------------------ 2 Use cases
UC = '2 Use cases'
ws = sheet(UC, {'A': 22, 'B': 40, 'C': 54, 'D': 9, 'E': 10, 'F': 10, 'G': 10, 'H': 10, 'I': 11, 'J': 13, 'K': 12, 'L': 9, 'M': 20, 'N': 28, 'O': 34, 'P': 6, 'Q': 6, 'R': 6, 'S': 6},
           '2 · Use cases: pick, score and estimate',
           'Mark Yes in "Pick?". Typical value, effort and risk (1 low – 5 high) and hours saved per week are filled in: change them for your business. Mark up to three as pilots; for pilots, add owner, approach and measure in columns M–O.')
hdr(ws, 5, ['Department', 'Use case', 'What it does', 'Pick? (Yes)', 'Value (1–5)', 'Effort (1–5)', 'Risk (1–5)', 'Hours saved / week', 'Hours / year', 'Est. value / year', 'Quadrant', 'Pilot? (Yes)', 'Owner (pilots)', 'Approach (pilots)', 'Measure and target (pilots)'])
ex = ['Example', 'Draft quotes and proposals from past jobs', 'Pulls scope, pricing and wording from similar past quotes…', 'Yes', 5, 3, 2, 8, 368, '$16,560', 'Quick win', 'Yes', 'Sales manager', 'Add an off-the-shelf AI tool', 'Quote turnaround from 5 days to 2']
for i, v in enumerate(ex):
    c = ws.cell(row=6, column=1 + i, value=v); c.font = font(italic=True, color=MUTED); c.fill = fill('EEEEEE'); c.border = BOX
    c.alignment = WRAP if i in (1, 2, 12, 13, 14) else CENTER
U0 = 7; U1 = U0 + len(LIB) + 10 - 1
KINDS = {}
for k in range(U1 - U0 + 1):
    r = U0 + k
    if k < len(LIB):
        c_ = LIB[k]
        out(ws.cell(row=r, column=1, value=DEPTS[c_[1]])); ws.cell(row=r, column=1).font = font(bold=True, color=NAVY)
        out(ws.cell(row=r, column=2, value=c_[2])); ws.cell(row=r, column=2).font = font(bold=True)
        out(ws.cell(row=r, column=3, value=c_[3])); ws.cell(row=r, column=3).font = font(size=9)
        vals = (c_[4], c_[5], c_[6], c_[7]); kinds = c_[9]; measure = c_[10]
    else:
        inp(ws.cell(row=r, column=1)); inp(ws.cell(row=r, column=2)); out(ws.cell(row=r, column=3, value='Your own use case'))
        ws.cell(row=r, column=3).font = font(size=9, italic=True, color=MUTED)
        vals = (3, 3, 2, 2); kinds = ''; measure = ''
    inp(ws.cell(row=r, column=4), center=True)
    for j, v in enumerate(vals): c = ws.cell(row=r, column=5 + j, value=v); inp(c, center=True)
    ws[f'I{r}'] = f'=IF(AND(D{r}="Yes",TRIM(B{r})<>"",ISNUMBER(H{r})),IF(AND(H{r}>=0,H{r}<=400),H{r}*46,""),"")'; out(ws[f'I{r}'], center=True); ws[f'I{r}'].number_format = '#,##0'
    ws[f'J{r}'] = f'=IF(I{r}="","",IF(ISNUMBER({RATE}),I{r}*{RATE},""))'; out(ws[f'J{r}'], center=True, bold=True); ws[f'J{r}'].number_format = '$#,##0'
    ok = f'AND(D{r}="Yes",TRIM(A{r})<>"",TRIM(B{r})<>"",ISNUMBER(E{r}),ISNUMBER(F{r}),ISNUMBER(G{r}),E{r}>=1,E{r}<=5,F{r}>=1,F{r}<=5,G{r}>=1,G{r}<=5)'
    ws[f'K{r}'] = f'=IF({ok},IF(E{r}>=3,IF(F{r}<=3,"Quick win","Big bet"),IF(F{r}<=3,"Fill-in","Avoid")),"")'; out(ws[f'K{r}'], center=True)
    inp(ws.cell(row=r, column=12), center=True)
    for cc in (13, 14, 15): inp(ws.cell(row=r, column=cc))
    # hidden helpers: P rank key, Q pilot key, R risk kinds, S suggested measure
    ws[f'P{r}'] = (f'=IF(K{r}="","",IF(K{r}="Quick win",3000,IF(K{r}="Big bet",2000,IF(K{r}="Fill-in",1000,0)))+(E{r}-F{r})*100-G{r}*10'
                   f'+IF(AND(ISNUMBER(H{r}),H{r}>=0,H{r}<=400),MIN(H{r},9.9),0)+({U1 + 1}-ROW())/10000)')
    ws[f'Q{r}'] = f'=IF(P{r}="","",IF(L{r}="Yes",P{r}+100000,IF(AND(G{r}<=3,N(H{r})>0),P{r},"")))'
    ws[f'R{r}'] = kinds; ws[f'S{r}'] = measure
    for col in 'PQRS': ws[f'{col}{r}'].font = font(size=8, color='999999')
    ws.row_dimensions[r].height = 30
for col in 'PQRS': ws.column_dimensions[col].hidden = True
APP = ['Use AI already in software you have', 'Add an off-the-shelf AI tool', 'Build an integration or custom agent']
dv_list(ws, APP, f'N{U0}:N{U1}')
dv_list(ws, ['Yes', 'No'], f'D{U0}:D{U1}'); dv_list(ws, ['Yes'], f'L{U0}:L{U1}')
dv_1to(ws, 5, f'E{U0}:G{U1}')
dvh = DataValidation(type='decimal', operator='between', formula1='0', formula2='400', allow_blank=True); dvh.error = 'Enter hours per week from 0 to 400.'; dvh.showErrorMessage = True
ws.add_data_validation(dvh); dvh.add(f'H{U0}:H{U1}')
dv_list(ws, list(DEPTS.values()), f'A{U0 + len(LIB)}:A{U1}')
ws.conditional_formatting.add(f'K{U0}:K{U1}', CellIsRule(operator='equal', formula=['"Quick win"'], fill=fill('E3F1D0'), font=Font(name=F, color=GDK, bold=True)))
ws.conditional_formatting.add(f'K{U0}:K{U1}', CellIsRule(operator='equal', formula=['"Avoid"'], fill=fill('FBE1DC')))
ws.conditional_formatting.add(f'G{U0}:G{U1}', CellIsRule(operator='greaterThanOrEqual', formula=['4'], fill=fill('FBE1DC'), font=Font(name=F, color='9A2B17', bold=True)))
for rng_ in (f'A{U0}:C{U1}', f'I{U0}:K{U1}'): ws.conditional_formatting.add(rng_, FormulaRule(formula=[f'$D{U0}="Yes"'], fill=fill('EEF4FB')))
T = U1 + 2
ws[f'B{T}'] = 'Total for picked use cases'; ws[f'B{T}'].font = font(bold=True)
ws[f'I{T}'] = f'=SUM(I{U0}:I{U1})'; out(ws[f'I{T}'], center=True, bold=True); ws[f'I{T}'].number_format = '#,##0'
ws[f'J{T}'] = f'=SUM(J{U0}:J{U1})'; out(ws[f'J{T}'], center=True, bold=True); ws[f'J{T}'].number_format = '$#,##0'
ws[f'K{T}'] = f'=COUNTIF(D{U0}:D{U1},"Yes")&" picked"'; out(ws[f'K{T}'], center=True)
ws[f'B{T + 1}'] = (f'=IF(COUNTIF(Q{U0}:Q{U1},">=100000")>3,"Pick three pilots at most. Only the first three by rank go on the plan.",'
                   f'IF(COUNTIF(Q{U0}:Q{U1},">=100000")<3,"The plan uses your marked pilots first, then the best use cases with risk 3 or less.",""))')
ws[f'B{T + 1}'].font = font(bold=True, color='9A2B17')
ws[f'B{T + 2}'] = ('Estimated value = hours saved per week × 46 working weeks × the hourly cost in 1 Start. A rough guide to compare use cases, not a forecast. '
                   'Quadrant: Quick win = value 3+ and effort 3 or less · Big bet = value 3+, effort 4+ · Fill-in = low value, low effort · Avoid = low value, high effort. Risk 4+ is shaded red.')
ws[f'B{T + 2}'].font = font(size=9, italic=True, color=MUTED); ws[f'B{T + 2}'].alignment = WRAP; ws.merge_cells(f'B{T + 2}:L{T + 2}'); ws.row_dimensions[T + 2].height = 30
ws.freeze_panes = 'C7'
ws.print_title_rows = '5:5'

def pk(n, col):
    return f"IFERROR(INDEX('{UC}'!${col}${U0}:${col}${U1},MATCH(LARGE('{UC}'!$Q${U0}:$Q${U1},{n}),'{UC}'!$Q${U0}:$Q${U1},0)),\"\")"

# ------------------------------------------------------------------ 3 Pilot plan
PP = '3 Pilot plan'
ws = sheet(PP, {'A': 4, 'B': 26, 'C': 60, 'D': 40}, '3 · Pilot plan', 'Up to three pilots, all pulled from 2 Use cases. Set the owner, approach and measure there (columns M–O), so they stay with the use case if the ranking changes.')
ws['B4'] = (f"=IF('{ST}'!C4=\"\",\"Your business\",'{ST}'!C4)&IF('{ST}'!C5=\"\",\"\",\" · \"&'{ST}'!C5)&\" · readiness \"&'{ST}'!C17&\" of 5\"")
ws['B4'].font = font(size=12, bold=True, color=NAVY); ws.merge_cells('B4:D4')
READY_ACCT, READY_POL = f"'{ST}'!$C${R0}", f"'{ST}'!$C${R0 + 1}"
r = 6
for n in range(1, 4):
    ws.cell(row=r, column=2, value=f'Pilot {n}').font = font(size=13, bold=True, color='FFFFFF')
    for cc in range(2, 5): ws.cell(row=r, column=cc).fill = fill(NAVY)
    ws.cell(row=r, column=3, value=f'={pk(n, "B")}').font = font(size=13, bold=True, color='FFFFFF')
    ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=4); ws.row_dimensions[r].height = 24
    rows = [
        ('Department', f'={pk(n, "A")}&""', None),
        ('Scores', f'=IF({pk(n, "B")}="","",{pk(n, "K")}&": value "&{pk(n, "E")}&", effort "&{pk(n, "F")}&", risk "&{pk(n, "G")})', None),
        ('Estimated value', f'=IF({pk(n, "B")}="","",IF({pk(n, "I")}="","Hours not set in 2 Use cases","About "&TEXT({pk(n, "I")},"#,##0")&" hours ("&TEXT({pk(n, "J")},"$#,##0")&") a year"))', None),
        ('Suggested approach', f'=IF({pk(n, "B")}="","",IF({pk(n, "F")}<=2,"{APP[0]}",IF({pk(n, "F")}=3,"{APP[1]}","{APP[2]}")))', None),
        ('Your approach', f'=IF({pk(n, "B")}="","",IF({pk(n, "N")}="","(choose in 2 Use cases, column N)",{pk(n, "N")}))', None),
        ('Owner', f'=IF({pk(n, "B")}="","",IF({pk(n, "M")}="","(name in 2 Use cases, column M)",{pk(n, "M")}))', None),
        ('Suggested measure', f'=IF({pk(n, "B")}="","",IF({pk(n, "S")}="","Choose one number you can track weekly",{pk(n, "S")}))', None),
        ('Your measure and target', f'=IF({pk(n, "B")}="","",IF({pk(n, "O")}="","(write in 2 Use cases, column O)",{pk(n, "O")}))', None),
        ('Guardrails', (f'=IF({pk(n, "B")}="","",'
                        f'IF(OR({READY_ACCT}<>"Yes",ISNUMBER(SEARCH("p",{pk(n, "R")}))),"• Use a business AI account with data controls. Do not paste personal or customer information into free public AI tools."&CHAR(10),"")'
                        f'&IF(ISNUMBER(SEARCH("c",{pk(n, "R")})),"• A person checks every message before it reaches a customer for the first 90 days."&CHAR(10),"")'
                        f'&IF(ISNUMBER(SEARCH("l",{pk(n, "R")})),"• AI drafts; a qualified person makes the pricing, legal or financial decision."&CHAR(10),"")'
                        f'&IF(ISNUMBER(SEARCH("p",{pk(n, "R")})),"• Check the privacy rules that apply (PIPEDA, Quebec Law 25 or your provincial act) and tell people when AI is used on their information."&CHAR(10),"")'
                        f'&IF(ISNUMBER(SEARCH("r",{pk(n, "R")})),"• Tell people and get their consent before recording calls or meetings."&CHAR(10),"")'
                        f'&IF(N({pk(n, "G")})>=4,"• High risk: start with an internal-only trial and a written go/no-go check before wider use."&CHAR(10),"")'
                        f'&IF({READY_POL}<>"Yes","• Write a one-page AI use policy before the pilot starts."&CHAR(10),"")'
                        f'&"• Review outputs weekly and keep a log of errors found.")'), None),
    ]
    for j, (lab, val, kind) in enumerate(rows):
        rr = r + 1 + j
        ws.cell(row=rr, column=2, value=lab).font = font(bold=True); ws.cell(row=rr, column=2).alignment = Alignment(vertical='top')
        c = ws.cell(row=rr, column=3, value=val)
        out(c); c.font = font(color='008000')
        ws.merge_cells(start_row=rr, start_column=3, end_row=rr, end_column=4)
        ws.row_dimensions[rr].height = 110 if lab == 'Guardrails' else 20
    r += len(rows) + 2
ws.cell(row=r, column=2, value='The 90 days, for each pilot').font = font(size=12, bold=True, color=NAVY)
for i, t in enumerate(['Weeks 1–2: measure today\'s baseline, choose the tool, set up access and the guardrails.',
                       'Weeks 3–8: run the pilot with two or three people; review outputs weekly and log errors.',
                       'Weeks 9–12: compare with the baseline and decide: scale, adjust or stop.']):
    c = ws.cell(row=r + 1 + i, column=2, value=t); c.font = font(); ws.merge_cells(start_row=r + 1 + i, start_column=2, end_row=r + 1 + i, end_column=4)
ws.page_setup.fitToHeight = 0
ws.sheet_properties.pageSetUpPr.fitToPage = False; ws.page_setup.scale = 85
ws.row_breaks.append(Break(id=16)); ws.row_breaks.append(Break(id=27))

# ------------------------------------------------------------------ 4 Pilot tracker
TR = '4 Pilot tracker'
ws = sheet(TR, {'A': 8, 'B': 44, 'C': 14, 'D': 12, 'E': 12, 'F': 14, 'G': 12, 'H': 12, 'I': 14, 'J': 12, 'K': 12, 'L': 30},
           '4 · Pilot tracker', 'Each week: status, hours saved and errors found for each pilot. At week 12, compare with the baseline and decide.')
names = [f"=\"Pilot {n}: \"&IF('{PP}'!C{6 + (n - 1) * 11}=\"\",\"(not set)\",'{PP}'!C{6 + (n - 1) * 11})" for n in (1, 2, 3)]
ws['A4'] = 'Week'; ws['B4'] = 'Planned activity'
for i, col in enumerate(['C', 'F', 'I']):
    ws.merge_cells(f'{col}4:{chr(ord(col) + 2)}4'); ws[f'{col}4'] = names[i]
for c_ in ('A4', 'B4', 'C4', 'F4', 'I4'):
    ws[c_].font = font(bold=True, color='FFFFFF'); ws[c_].fill = fill(NAVY); ws[c_].alignment = CENTER
for col in 'DEGHJK': ws[f'{col}4'].fill = fill(NAVY)
ws.row_dimensions[4].height = 34
hdr(ws, 5, ['', '', 'Status', 'Hours saved', 'Errors found', 'Status', 'Hours saved', 'Errors found', 'Status', 'Hours saved', 'Errors found', 'Notes'])
plan = ['Measure baseline; choose tool', 'Set up access and guardrails'] + ['Run pilot; weekly review'] * 6 + ['Compare with baseline'] * 3 + ['Decide: scale, adjust or stop']
for w in range(12):
    rr = 6 + w
    out(ws.cell(row=rr, column=1, value=w + 1), center=True); out(ws.cell(row=rr, column=2, value=plan[w]))
    for cc in range(3, 13): inp(ws.cell(row=rr, column=cc), center=cc != 12)
for rng_ in ('C6:C17', 'F6:F17', 'I6:I17'): dv_list(ws, ['Not started', 'On track', 'At risk', 'Off track', 'Done'], rng_)
dvn = DataValidation(type='decimal', operator='between', formula1='0', formula2='1000', allow_blank=True); dvn.error = 'Enter a number from 0 to 1,000.'; dvn.showErrorMessage = True
ws.add_data_validation(dvn)
for rng_ in ('D6:D17', 'G6:G17', 'J6:J17'): dvn.add(rng_)
dve = DataValidation(type='whole', operator='between', formula1='0', formula2='10000', allow_blank=True); dve.error = 'Enter a whole number of errors.'; dve.showErrorMessage = True
ws.add_data_validation(dve)
for rng_ in ('E6:E17', 'H6:H17', 'K6:K17'): dve.add(rng_)
ws['B3'] = 'Tracking started for (type the pilot name when you start):'; ws['B3'].font = font(bold=True); ws['B3'].alignment = Alignment(horizontal='right')
for col in ('C', 'F', 'I'):
    ws.merge_cells(f'{col}3:{chr(ord(col) + 2)}3'); inp(ws[f'{col}3'])
PN = [f"'{PP}'!$C${6 + k * 11}" for k in range(3)]
ws['L3'] = (f'=IF(OR(AND(C3<>"",C3<>{PN[0]}),AND(F3<>"",F3<>{PN[1]}),AND(I3<>"",I3<>{PN[2]})),"A pilot changed since tracking started: check which column is which.","")')
ws['L3'].font = font(bold=True, color='9A2B17'); ws['L3'].alignment = WRAP; ws.row_dimensions[3].height = 30
ws['B18'] = 'Total'; ws['B18'].font = font(bold=True)
for col in 'DEGHJK': ws[f'{col}18'] = f'=SUM({col}6:{col}17)'; out(ws[f'{col}18'], center=True, bold=True)
for rng in ('C6:C17', 'F6:F17', 'I6:I17'):
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"On track"'], fill=fill('E3F1D0')))
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"Done"'], fill=fill('C8E3A6')))
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"At risk"'], fill=fill('FFF0C2')))
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"Off track"'], fill=fill('FBE1DC')))
ws['B20'] = 'Example: week 4 · On track · 6 hours saved · 1 error found · "Two quotes needed price corrections"'; ws['B20'].font = font(size=9, italic=True, color=MUTED)
ws.freeze_panes = 'C6'

for name in ('How to use', '1 Start', '4 Pilot tracker'):
    wb[name].page_setup.fitToHeight = 1
for w in wb.worksheets:
    if w.title == 'Cover': continue
    w.protection.sheet = True
    w.protection.formatColumns = False; w.protection.formatRows = False; w.protection.formatCells = False
    w.protection.selectLockedCells = False; w.protection.selectUnlockedCells = False
wb.properties.title = 'Chmltech Digital & AI Adoption Toolkit'; wb.properties.creator = 'Chmltech Ltd.'
wb.save(OUT); print('saved', OUT)
