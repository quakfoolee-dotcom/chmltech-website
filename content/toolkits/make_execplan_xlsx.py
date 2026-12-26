"""Chmltech Strategic Planning & Execution Toolkit workbook (V2, red-team fixes).
Sheets: Cover, How to use, 1 Priorities and OKRs, 2 KPI tree, 3 90-day plan, 4 Rhythm and review, 5 Execution plan.
Formulas mirror assets/js/execplan-toolkit.js (key result quality checks, Balanced Scorecard balance, KPI tree values and the
effect of each driver on its own, biggest lever, 13-week grid, quarterly scores 0 to 1.0).
Run: python3 content/toolkits/make_execplan_xlsx.py            -> outputs _V2.xlsx and copies it to assets/downloads
     PE_EXAMPLE=/tmp/x.xlsx python3 content/toolkits/make_execplan_xlsx.py   -> a test copy with the example typed into the input cells"""
import os, shutil
exec(open('/home/claude/build/xlsx_helpers_ai.py').read()
     .replace('Chmltech_Digital_AI_Adoption_Toolkit_V1.xlsx', 'Chmltech_Strategic_Planning_Execution_Toolkit_V2.xlsx')
     .replace("VER = 'V1 · December 2026'", "VER = 'V2 · December 2026'")
     .replace('Chmltech Digital and AI Adoption Toolkit · chmltech.com/digital-ai-adoption-toolkit', 'Chmltech Strategic Planning and Execution Toolkit · chmltech.com/strategic-planning-execution-toolkit'))
from openpyxl.utils import get_column_letter as CL

EXF = os.environ.get('PE_EXAMPLE')
DL = '/home/claude/site-latest/assets/downloads/Chmltech_Strategic_Planning_Execution_Toolkit.xlsx'
INDS = ['Manufacturing', 'Distribution and wholesale', 'Construction and trades', 'Retail and e-commerce', 'Food and beverage', 'Professional services', 'Technology', 'Health care', 'Other']
BSC = ['Financial', 'Customer', 'Internal process', 'Learning and growth']
TASKV = ['establish', 'ensure', 'get', 'go', 'finalize', 'launch', 'implement', 'build', 'create', 'hold', 'complete', 'start', 'finish', 'install', 'hire', 'run', 'develop', 'write', 'set', 'roll', 'introduce', 'deploy', 'train', 'update', 'review', 'meet', 'organize', 'attend', 'buy', 'purchase', 'migrate', 'publish', 'send', 'call', 'research', 'plan', 'prepare', 'draft', 'design', 'test', 'pilot', 'define', 'document', 'select', 'choose', 'evaluate', 'conduct', 'do', 'make', 'add', 'move', 'upgrade']
MEASW = ['rate', 'rates', 'score', 'scores', 'rating', 'time', 'times', 'cost', 'costs', 'count', 'attainment', 'accuracy', 'adherence', 'volume', 'value', 'success', 'pass', 'coverage', 'conversion', 'yield', 'cycle', 'lead', 'response', 'error', 'errors', 'quality', 'size', 'speed', 'hit', 'win', 'abandon', 'answer', 'completion', 'hours', 'days', 'spend', 'budget', 'participation', 'satisfaction', 'level', 'ratio', 'share', 'margin', 'revenue', 'sales', 'variance', 'frequency', 'duration', 'capacity', 'utilization', 'turnover', 'price', 'prices', 'order', 'orders', 'wins']
DBL = {'run': 'running', 'set': 'setting', 'plan': 'planning'}
def ing(v):
    import re as _re
    return DBL.get(v) or (v[:-1] + 'ing' if _re.search(r'[^e]e$', v) else v + 'ing')
TASKW = TASKV + [ing(v) for v in TASKV]
STATUS = ['Not started', 'On track', 'At risk', 'Off track', 'Done']
STCOL = {'Not started': 'B8BFCB', 'On track': '5E9A1C', 'At risk': 'C7841F', 'Off track': '9A2B17', 'Done': '0B6FA4'}
RED = '9A2B17'

def ex(c, center=False):
    c.font = font(italic=True, color=MUTED); c.fill = fill('EEEEEE'); c.border = BOX; c.alignment = CENTER if center else WRAP

def note(ws, ref, text, h=None):
    ws[ref] = text; ws[ref].font = font(size=9, italic=True, color=MUTED); ws[ref].alignment = WRAP
    if h: ws.row_dimensions[ws[ref].row].height = h

def link(c, url, text=None):
    if text: c.value = text
    c.hyperlink = url; c.font = font(size=11, color=BLUE, underline='single')

def dvnum(ws, rng, lo, hi, msg, whole=False):
    dv = DataValidation(type='whole' if whole else 'decimal', operator='between', formula1=str(lo), formula2=str(hi), allow_blank=True)
    dv.error = msg; dv.showErrorMessage = True; ws.add_data_validation(dv); dv.add(rng)

# ------------------------------------------------------------------ Cover
ws = wb.active; ws.title = 'Cover'; ws.sheet_view.showGridLines = False
for col, w in {'A': 4, 'B': 30, 'C': 70}.items(): ws.column_dimensions[col].width = w
img = XLImage(LOGO); img.width, img.height = 130, 94; ws.add_image(img, 'B2')
ws['B9'] = 'CHMLTECH  |  SME TOOLKIT'; ws['B9'].font = font(size=10, bold=True, color=GDK)
ws['B10'] = 'Strategic Planning & Execution Toolkit'; ws['B10'].font = font(size=26, bold=True, color=NAVY)
ws['B11'] = "A strategy is only as good as next Monday's meeting."; ws['B11'].font = font(size=13, color=BLUE)
ws['B13'] = ('A working file for owners and leadership teams of Canadian small and medium-sized businesses: turn your strategy priorities into '
             'objectives and key results, find your biggest lever with a KPI tree, and run a 90-day plan with a weekly, monthly and quarterly rhythm.')
ws.merge_cells('B13:C13'); ws['B13'].alignment = WRAP; ws['B13'].font = font(size=11); ws.row_dimensions[13].height = 44
ws['B15'] = 'Contents'; ws['B15'].font = font(size=12, bold=True, color=NAVY)
contents = [('How to use', 'Steps, the colour key and the rules of thumb'),
            ('1 Priorities and OKRs', 'Up to three priorities; three objectives tagged to the Balanced Scorecard, each with up to three key results and a quality check'),
            ('2 KPI tree', 'A top outcome broken into drivers two levels down, the effect of each target on its own, and your biggest lever'),
            ('3 90-day plan', 'Up to eight initiatives on a 13-week grid, with status, checks and risks'),
            ('4 Rhythm and review', 'The weekly, monthly and quarterly meetings, and the quarterly scorecard (0 to 1.0; 0.7 is good)'),
            ('5 Execution plan', 'Everything on one page, with the next 90 days')]
for i, (s_, d) in enumerate(contents):
    r = 16 + i
    c = ws.cell(row=r, column=2, value=s_); c.hyperlink = Hyperlink(ref=c.coordinate, location=f"'{s_}'!A1"); c.font = font(size=11, color=BLUE, underline='single')
    c2 = ws.cell(row=r, column=3, value=d); c2.font = font(size=11); c2.alignment = WRAP; ws.row_dimensions[r].height = 30
ws['B23'] = 'Also online'; ws['B23'].font = font(size=12, bold=True, color=NAVY)
link(ws['B24'], 'https://www.chmltech.com/strategic-planning-execution-toolkit', 'Interactive version, free: chmltech.com/strategic-planning-execution-toolkit')
link(ws['B25'], 'https://www.chmltech.com/business-strategy-toolkit', 'Step 1, set your strategy: chmltech.com/business-strategy-toolkit')
link(ws['B26'], 'https://www.chmltech.com/post/effective-communication-of-goals-and-performance', 'Goals, scorecards and a meeting rhythm: chmltech.com/post/effective-communication-of-goals-and-performance')
ws['B28'] = ('This workbook is a planning aid. The quality, balance and scoring checks are rules of thumb, and the KPI tree holds all other drivers fixed, '
             'so its effects are estimates, not forecasts. It is not legal, financial or tax advice.')
ws.merge_cells('B28:C28'); ws['B28'].alignment = WRAP; ws['B28'].font = font(size=9, italic=True, color=MUTED); ws.row_dimensions[28].height = 30
ws['B30'] = f'© 2026 Chmltech Ltd. · Vancouver, BC · info@chmltech.com · {VER}'; ws['B30'].font = font(size=9, color=MUTED)
ws.page_setup.orientation = 'portrait'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 1; ws.sheet_properties.pageSetUpPr.fitToPage = True

# ------------------------------------------------------------------ How to use
ws = sheet('How to use', {'A': 4, 'B': 26, 'C': 96}, 'How to use this workbook', 'Work through the tabs in order. Each tab feeds the next, so you only type things once.')
steps = [('1 Priorities and OKRs', 'Type your strategy priorities (from the Business Strategy Toolkit, or your own). Write up to three objectives, pick a Balanced Scorecard perspective for each, and add up to three key results: a measure, a baseline, a target, a unit, one owner and a due date. Fix anything the check column flags.'),
         ('2 KPI tree', 'Name the top outcome (for example operating profit) and up to four drivers. Each driver is either a value you enter or adds up / multiplies up to four drivers below it. Enter now values (the last 12 months) and targets as a 12-month run rate: what a full year would look like if this quarter\'s key results held. Use the same terms as your key results. The sheet shows the effect of each target on its own and your biggest lever.'),
         ('3 90-day plan', 'List up to eight initiatives, each linked to a key result code (O1 KR1 and so on), with an owner, a start and end week (1 to 13) and a status. Update the status every week. Add up to three risks.'),
         ('4 Rhythm and review', 'Set when the weekly check-in, monthly KPI review and quarterly OKR review happen and who attends. At the end of the quarter, type where each key result landed; the score is worked out (you can override it).'),
         ('5 Execution plan', 'Check the one-page summary and share it with your team.')]
section(ws, 'B4', 'Steps')
for i, (s_, d) in enumerate(steps):
    r = 5 + i
    lb = ws.cell(row=r, column=2, value=s_); lb.font = font(bold=True); lb.alignment = WRAP
    c = ws.cell(row=r, column=3, value=d); c.alignment = WRAP; c.font = font(); ws.row_dimensions[r].height = 62 if s_ == '2 KPI tree' else 44
section(ws, 'B11', 'Colour key')
ws['B12'] = 'Type here'; inp(ws['B12']); ws['B12'].protection = Protection(locked=True)
ws['C12'] = 'Light yellow cells with blue text are yours to fill in.'
ws['B13'] = 'Calculated'; out(ws['B13'])
ws['C13'] = 'White cells are calculated. Sheets are protected (no password) so formulas are not overwritten by accident.'
ws['B14'] = 'Example'; ex(ws['B14'])
ws['C14'] = 'Grey italic cells show the example company, Pacific Harbour Supply, the Vancouver distributor from Chmltech\'s working capital and profitability series ($20M revenue: about 1,400 accounts, 40,000 orders a year at $500, 25% gross margin, EBITDA about $1.0M). They are not counted.'
ws['C14'].alignment = WRAP; ws['C14'].font = font(); ws.row_dimensions[14].height = 46
section(ws, 'B16', 'Rules of thumb used')
rules = [('Key result checks', 'Five checks: it names a measure; it has a baseline and a target number; the target differs from the baseline; it is a result, not a task (it does not start with a word such as launch, implement or build); it has an owner and a due date.'),
         ('Balance', 'Objectives should cover three or four of the Balanced Scorecard perspectives: financial, customer, internal process, and learning and growth. One quarter can rightly focus on fewer.'),
         ('KPI tree signs', 'Use + or − under a driver that adds up, and × or ÷ under one that multiplies, as on the web page. If you pick × under a driver that adds up it counts as +, and ÷ counts as − (and the other way round); the sheet shows the sign in red. A % value is used as a fraction (25 = 25% = 0.25). A blank target means no change. A driver you divide by cannot be zero.'),
         ('Scores', 'Score = share of the way from baseline to target, between 0 and 1.0, rounded to 0.1. 0.7 is a good score for a stretch goal; 1.0 every time means the targets were too easy; below 0.4, find out what went wrong.'),
         ('Initiatives', 'Up to eight in a quarter, and no more than three per owner.')]
for i, (a, b) in enumerate(rules):
    r = 17 + i
    ws.cell(row=r, column=2, value=a).font = font(bold=True); ws.cell(row=r, column=2).alignment = WRAP
    c = ws.cell(row=r, column=3, value=b); c.font = font(); c.alignment = WRAP; ws.row_dimensions[r].height = 64 if a == 'KPI tree signs' else 32

# ------------------------------------------------------------------ 1 Priorities and OKRs
OK = '1 Priorities and OKRs'
ws = sheet(OK, {'A': 4, 'B': 10, 'C': 44, 'D': 20, 'E': 11, 'F': 12, 'G': 12, 'H': 20, 'I': 16, 'J': 10, 'K': 54}, '1 · Priorities and OKRs',
           'Objectives say where you want to go; key results are the numbers that prove you got there. Tag each objective to a Balanced Scorecard perspective.')
for lbl, r in (('Business name', 4), ('Plan period', 5), ('Industry', 6), ('Employees', 7)):
    ws.cell(row=r, column=2, value=lbl).font = font(bold=True); ws.merge_cells(f'B{r}:C{r}'); inp(ws.cell(row=r, column=4)); ws.merge_cells(f'D{r}:F{r}')
dv_list(ws, INDS, 'D6'); dv_list(ws, ['1–9', '10–49', '50–99', '100–499'], 'D7')
note(ws, 'G5', 'e.g. Q1 2027 (January to March)'); ws.merge_cells('G5:I5')
section(ws, 'B9', 'Strategy priorities (up to three)')
for i in range(3):
    r = 10 + i; ws.cell(row=r, column=2, value=f'Priority {i + 1}').font = font(bold=True)
    inp(ws.cell(row=r, column=3)); ws.merge_cells(f'C{r}:I{r}')
note(ws, 'C13', 'From the Strategy on a Page in the Business Strategy Toolkit, or your own. Example: Sell more to the 1,400 accounts we already have.'); ws.merge_cells('C13:K13')
section(ws, 'B14', 'Objectives and key results')
hdr(ws, 15, ['Code', 'Objective (row in bold) or key result measure', 'Perspective · priority', 'Unit', 'Baseline', 'Target', 'Owner', 'Due', 'Checks passed', 'What to fix'], start=2)
# grey example rows
ex(ws.cell(row=16, column=2, value='Example')); ex(ws.cell(row=16, column=3, value='Grow profit from the accounts we already serve')); ex(ws.cell(row=16, column=4, value='Financial · 1'))
for c_ in 'EFGHIJK': ex(ws[f'{c_}16'])
ex(ws.cell(row=17, column=2, value='Example')); ex(ws.cell(row=17, column=3, value='Orders per account per year (Q1 run rate)'))
for c_, v in zip('DEFGHIJK', ['', '#', 28.6, 29.1, 'Sales manager', '31 March 2027', 5, 'Passes all five checks.']): ex(ws[f'{c_}17'], center=c_ in 'EFGJ'); ws[f'{c_}17'].value = v if v != '' else None
WL = '{' + ','.join(f'"{w}"' for w in TASKW) + '}'
ML = '{' + ','.join(f'"{w}"' for w in MEASW) + '}'
OROW, KROW = [], []   # objective rows, list of lists of KR rows
r = 18
for o in range(3):
    ro = r; OROW.append(ro)
    ws.cell(row=ro, column=2, value=f'O{o + 1}').font = font(bold=True, color=NAVY); ws.cell(row=ro, column=2).fill = fill('E6EEF8')
    inp(ws.cell(row=ro, column=3)); ws.cell(row=ro, column=3).font = font(bold=True, color='0000FF')
    inp(ws.cell(row=ro, column=4), center=True); inp(ws.cell(row=ro, column=5), center=True)
    dv_list(ws, BSC, f'D{ro}'); dv_list(ws, ['1', '2', '3'], f'E{ro}', 'Which priority it supports (1 to 3)')
    for c_ in 'FGHIJK': ws[f'{c_}{ro}'].fill = fill('E6EEF8')
    ws[f'F{ro}'] = '← perspective, priority'; ws[f'F{ro}'].font = font(size=8, color=MUTED)
    ws.row_dimensions[ro].height = 24
    krs = []
    for k in range(3):
        rr = ro + 1 + k; krs.append(rr)
        ws.cell(row=rr, column=2, value=f'O{o + 1} KR{k + 1}').font = font(color=NAVY); ws.cell(row=rr, column=2).alignment = WRAP
        for c_ in 'CEFGHI': inp(ws[f'{c_}{rr}'], center=c_ in 'EFG')
        dv_list(ws, ['$', '#', '%', 'days'], f'E{rr}')
        ws[f'D{rr}'] = f'=IF(AND(ISNUMBER(F{rr}),ISNUMBER(G{rr})),IF(G{rr}>F{rr},"higher is better",IF(G{rr}<F{rr},"lower is better","")),"")'; ws[f'D{rr}'].font = font(size=9, color=MUTED); ws[f'D{rr}'].alignment = CENTER
        for c_ in 'FG': ws[f'{c_}{rr}'].number_format = '#,##0.##'
        # hidden checks M..R: used, f1..f5
        ws[f'M{rr}'] = f'=OR(TRIM(C{rr})<>"",ISNUMBER(F{rr}),ISNUMBER(G{rr}))'
        ws[f'N{rr}'] = f'=TRIM(C{rr})=""'
        ws[f'O{rr}'] = f'=NOT(AND(ISNUMBER(F{rr}),ISNUMBER(G{rr})))'
        ws[f'P{rr}'] = f'=IF(O{rr},FALSE,F{rr}=G{rr})'
        # task check, same steps as the page: - , : ; . ( ) become spaces; skip a leading "to", then "we will", then "successfully";
        # first word a task verb (or its -ing form) and the second word not a measure word (rate, score, hours...)
        cl = f'C{rr}&""'
        for ch in '-,:;.()': cl = f'SUBSTITUTE({cl},"{ch}"," ")'
        ws[f'U{rr}'] = f'=IF(LOWER(LEFT(TRIM({cl}),3))="to ",TRIM(MID(TRIM({cl}),4,300)),TRIM({cl}))'
        ws[f'V{rr}'] = f'=IF(LOWER(LEFT(U{rr},8))="we will ",TRIM(MID(U{rr},9,300)),U{rr})'
        ws[f'W{rr}'] = f'=IF(LOWER(LEFT(V{rr},13))="successfully ",TRIM(MID(V{rr},14,300)),V{rr})'
        ws[f'X{rr}'] = f'=LEFT(W{rr},FIND(" ",W{rr}&" ")-1)'
        ws[f'Y{rr}'] = f'=LEFT(TRIM(MID(W{rr},LEN(X{rr})+1,300)),FIND(" ",TRIM(MID(W{rr},LEN(X{rr})+1,300))&" ")-1)'
        ws[f'Q{rr}'] = f'=IF(X{rr}="",FALSE,AND(ISNUMBER(MATCH(LOWER(X{rr}),{WL},0)),NOT(ISNUMBER(MATCH(LOWER(Y{rr}),{ML},0)))))'
        ws[f'R{rr}'] = f'=OR(TRIM(H{rr}&"")="",TRIM(I{rr}&"")="")'
        ws[f'J{rr}'] = f'=IF(M{rr},5-N{rr}-O{rr}-P{rr}-Q{rr}-R{rr},"")'; out(ws[f'J{rr}'], center=True, bold=True)
        ws[f'K{rr}'] = (f'=IF(NOT(M{rr}),"",IF(J{rr}=5,"Passes all five checks.",TRIM(IF(N{rr},"Name the measure. ","")&IF(O{rr},"Add a baseline and a target number. ","")'
                        f'&IF(P{rr},"Target equals baseline: what should change? ","")&IF(Q{rr},"Reads like a task (it starts with "&CHAR(34)&X{rr}&CHAR(34)&"): write the result it should change, and put the task in the 90-day plan. ","")&IF(R{rr},"Give it one owner and a due date.",""))))')
        out(ws[f'K{rr}']); ws[f'K{rr}'].font = font(size=9)
        ws.row_dimensions[rr].height = 30
    KROW.append(krs)
    # objective used flag (L) and perspective if used (S)
    ws[f'L{ro}'] = f'=OR(TRIM(C{ro})<>"",M{krs[0]},M{krs[1]},M{krs[2]})'
    ws[f'S{ro}'] = f'=IF(AND(L{ro},D{ro}<>""),D{ro},"")'
    ws[f'T{ro}'] = f'=AND(L{ro},D{ro}="")'
    r = ro + 4
LASTOKR = r - 1
for c_ in 'LMNOPQRSTUVWX': ws.column_dimensions[c_].hidden = True
ws.conditional_formatting.add(f'J18:J{LASTOKR}', CellIsRule(operator='equal', formula=['5'], fill=fill('E3F1D0')))
ws.conditional_formatting.add(f'J18:J{LASTOKR}', CellIsRule(operator='lessThan', formula=['5'], fill=fill('FCEBCB')))
dvnum(ws, f'F18:G{LASTOKR}', -1e12, 1e12, 'Enter a number, with no commas or $ sign.')
B0 = LASTOKR + 2
section(ws, f'B{B0}', 'Balance check (Balanced Scorecard)')
hdr(ws, B0 + 1, ['Perspective', 'The question it answers', '', '', '', '', '', 'Objectives'], start=3); ws.merge_cells(f'D{B0 + 1}:I{B0 + 1}')
qs = ['How do we look to owners and lenders?', 'How do customers see us?', 'What must we do well?', 'How do our people and systems keep improving?']
PC = []
for i, (p_, q) in enumerate(zip(BSC, qs)):
    rr = B0 + 2 + i
    out(ws.cell(row=rr, column=3, value=p_), bold=True); out(ws.cell(row=rr, column=4, value=q)); ws.merge_cells(f'D{rr}:I{rr}')
    ws[f'J{rr}'] = f'=COUNTIF($S$18:$S${LASTOKR},C{rr})'; out(ws[f'J{rr}'], center=True, bold=True); PC.append(f'J{rr}')
ws.conditional_formatting.add(f'J{B0 + 2}:J{B0 + 5}', CellIsRule(operator='greaterThan', formula=['0'], fill=fill('E3F1D0')))
BR = B0 + 6
ws[f'Y{BR}'] = '=' + '+'.join(f'({p}>0)' for p in PC)       # perspectives covered
miss = '&'.join(f'IF({p}=0,"{n.lower()}, ","")' for p, n in zip(PC, BSC))
ws[f'Z{BR}'] = f'=IF(LEN({miss})>2,LEFT({miss},LEN({miss})-2),"")'
ws[f'AA{BR}'] = f'=COUNTIF($T$18:$T${LASTOKR},TRUE)'
ANYO = 'OR(' + ','.join(f'L{x}' for x in OROW) + ')'
ws[f'B{BR}'] = (f'=IF(NOT({ANYO}),"Write an objective to see the balance check.","Your objectives cover "&Y{BR}&" of the 4 Balanced Scorecard perspectives."'
                f'&IF(Y{BR}=4," Well balanced.",IF(Y{BR}=3," Missing: "&Z{BR}&". Fine for one quarter, but make sure it is not being neglected (a rule of thumb, not a rule).",IF({PC[0]}=0," Missing: "&Z{BR}&". Add a financial objective so you can tell whether the plan pays off, and cover the others over the year."," Missing: "&Z{BR}&". Financial results are lagging measures: customer, process and people objectives are what move them next year.")))'
                f'&IF(AA{BR}>0," "&AA{BR}&IF(AA{BR}>1," objectives have"," objective has")&" no perspective yet.",""))')
ws[f'B{BR}'].font = font(bold=True, color=NAVY); ws[f'B{BR}'].alignment = WRAP; ws.merge_cells(f'B{BR}:K{BR}'); ws.row_dimensions[BR].height = 32
ws[f'B{BR + 1}'] = f'=IF(COUNT(J18:J{LASTOKR})=0,"","Key results passing every quality check: "&COUNTIF(J18:J{LASTOKR},5)&" of "&COUNT(J18:J{LASTOKR})&".")'
ws[f'B{BR + 1}'].font = font(bold=True); ws.merge_cells(f'B{BR + 1}:K{BR + 1}')
for c_ in ('Y', 'Z', 'AA'): ws.column_dimensions[c_].hidden = True
BALMSG = f"'{OK}'!$B${BR}"; QMSG = f"'{OK}'!$B${BR + 1}"
ws.freeze_panes = 'C16'
KRCODES = [f'O{o + 1} KR{k + 1}' for o in range(3) for k in range(3)]
KRCELL = {f'O{o + 1} KR{k + 1}': KROW[o][k] for o in range(3) for k in range(3)}

# ------------------------------------------------------------------ 2 KPI tree
KT = '2 KPI tree'
ws = sheet(KT, {'A': 4, 'B': 13, 'C': 34, 'D': 8, 'E': 8, 'F': 18, 'G': 14, 'H': 14, 'I': 15, 'J': 15, 'K': 15, 'L': 13, 'M': 13}, '2 · KPI tree',
           'Break one top outcome into drivers two levels down. Enter now and target values; see the effect of each target on its own and your biggest lever.')
lab = [('Top outcome', 4), ('Unit', 5), ('Better is', 6), ('Its drivers', 7)]
for l_, rr in lab: ws.cell(row=rr, column=2, value=l_).font = font(bold=True); ws.merge_cells(f'B{rr}:B{rr}')
for rr in (4, 5, 6, 7): inp(ws[f'C{rr}'])
ws['C5'] = '$'; ws['C6'] = 'Higher'; ws['C7'] = 'Add up'
dv_list(ws, ['$', '#', '%', 'days'], 'C5'); dv_list(ws, ['Higher', 'Lower'], 'C6'); dv_list(ws, ['Add up', 'Multiply'], 'C7')
ex(ws['D4'], center=False); ws['D4'] = 'Example: Operating profit (EBITDA) · $ · Higher · Add up'; ws.merge_cells('D4:H4')
TOPOP = '$C$7'; DIR = 'IF($C$6="Lower",-1,1)'; TU = '$C$5'
hdr(ws, 9, ['Level', 'Driver', 'Sign', 'Unit', 'Value (level 1 only)', 'Now (last 12 months)', 'Target (12-month run rate)', 'Now (worked out)', 'Target (worked out)', 'Effect on its own', 'Example now', 'Example target'], start=2)
for c_ in 'LM': ws[f'{c_}9'].fill = fill(MUTED)
EXT = {  # example: (name, sign, unit, value-mode, now, target)
    0: ('Gross profit', '+', '$', 'Multiply drivers', None, None), (0, 0): ('Active accounts', '×', '#', None, 1400, 1415), (0, 1): ('Orders per account per year', '×', '#', None, 28.6, 29.1),
    (0, 2): ('Average order value', '×', '$', None, 500, 505), (0, 3): ('Gross margin', '×', '%', None, 25, 25.2),
    1: ('Operating expenses', '−', '$', 'Add up drivers', None, None), (1, 0): ('Warehouse and delivery', '+', '$', None, 1400000, 1410000), (1, 1): ('Sales', '+', '$', None, 1300000, 1320000),
    (1, 2): ('General and administration', '+', '$', None, 1300000, 1300000)}
L1R, L2R = [], []
r = 10
for i in range(4):
    r1 = r; L1R.append(r1); kids = [r1 + 1 + j for j in range(4)]; L2R.append(kids)
    ws.cell(row=r1, column=2, value=f'{i + 1}').font = font(bold=True, color=NAVY)
    for c_ in 'CDEFGH': inp(ws[f'{c_}{r1}'], center=c_ != 'C')
    ws[f'C{r1}'].font = font(bold=True, color='0000FF')
    for c_ in 'BIJK': ws[f'{c_}{r1}'].fill = fill('E6EEF8')
    for j, rr in enumerate(kids):
        ws.cell(row=rr, column=2, value=f'{i + 1}.{j + 1}').font = font(color=MUTED)
        ws[f'C{rr}'].alignment = Alignment(indent=2)
        for c_ in 'CDEGH': inp(ws[f'{c_}{rr}'], center=c_ != 'C')
        ws[f'C{rr}'].alignment = Alignment(indent=2, wrap_text=True, vertical='top')
        ws[f'F{rr}'] = '↳'; ws[f'F{rr}'].font = font(color=MUTED); ws[f'F{rr}'].alignment = CENTER
    for k_, rr in [(i, r1)] + [((i, j), kids[j]) for j in range(4)]:
        e = EXT.get(k_)
        if e:
            ex(ws[f'L{rr}'], center=True); ex(ws[f'M{rr}'], center=True)
            ws[f'L{rr}'] = e[4] if e[4] is not None else e[3]; ws[f'M{rr}'] = e[5]
        else:
            ex(ws[f'L{rr}']); ex(ws[f'M{rr}'])
    r = r1 + 5
LASTT = r - 1
dv_list(ws, ['+', '−', '×', '÷'], f'D10:D{LASTT}'); dv_list(ws, ['$', '#', '%', 'days'], f'E10:E{LASTT}')
dvv = DataValidation(type='list', formula1='"Enter it,Add up drivers,Multiply drivers"', allow_blank=True); dvv.error = 'Please pick a value from the list.'; dvv.showErrorMessage = True; ws.add_data_validation(dvv)
for x in L1R: dvv.add(f'F{x}')
for x in L1R: ws[f'F{x}'] = 'Enter it'
dvnum(ws, f'G10:H{LASTT}', -1e12, 1e12, 'Enter a number, with no commas or $ sign.')
for rr in range(10, LASTT + 1):
    for c_ in 'GHLM': ws[f'{c_}{rr}'].number_format = '#,##0.##'
# helper columns N..Z (hidden): R used, S neg, N factor now, O factor target, P add-now, Q add-tgt, T mul-now, U mul-tgt, V bad, W lever key
def leafhelpers(rr, parent_op):
    ws[f'R{rr}'] = f'=OR(TRIM(C{rr})<>"",ISNUMBER(G{rr}))'
    ws[f'S{rr}'] = f'=OR(D{rr}="−",D{rr}="÷")'
    ws[f'N{rr}'] = f'=IF(ISNUMBER(G{rr}),IF(E{rr}="%",G{rr}/100,G{rr}),"")'
    ws[f'O{rr}'] = f'=IF(ISNUMBER(H{rr}),IF(E{rr}="%",H{rr}/100,H{rr}),N{rr})'
    ws[f'V{rr}'] = f'=AND(R{rr},OR(NOT(ISNUMBER(N{rr})),AND(S{rr},{parent_op}<>"Add",N{rr}=0)))'
    ws[f'P{rr}'] = f'=IF(AND(R{rr},ISNUMBER(N{rr})),IF(S{rr},-N{rr},N{rr}),0)'
    ws[f'Q{rr}'] = f'=IF(AND(R{rr},ISNUMBER(O{rr})),IF(S{rr},-O{rr},O{rr}),0)'
    ws[f'T{rr}'] = f'=IF(AND(R{rr},ISNUMBER(N{rr})),IF(S{rr},IF(N{rr}=0,1,1/N{rr}),N{rr}),1)'
    ws[f'U{rr}'] = f'=IF(AND(R{rr},ISNUMBER(O{rr})),IF(S{rr},IF(O{rr}=0,1,1/O{rr}),O{rr}),1)'
    ws[f'Y{rr}'] = f'=AND(R{rr},S{rr},{parent_op}<>"Add",ISNUMBER(O{rr}),O{rr}=0)'   # a divisor's target is zero
    ws[f'Z{rr}'] = f'=AND(R{rr},OR(AND({parent_op}="Add",OR(D{rr}="×",D{rr}="÷")),AND({parent_op}="Mul",OR(D{rr}="+",D{rr}="−"))))'   # sign does not match the parent
for i, r1 in enumerate(L1R):
    kids = L2R[i]; K0, K3 = kids[0], kids[-1]
    PO = f'LEFT($F${r1},3)'  # "Add" / "Mul" / "Ent"
    for rr in kids: leafhelpers(rr, PO)
    ws[f'X{r1}'] = f'=COUNTIF(R{K0}:R{K3},TRUE)'
    ws[f'R{r1}'] = f'=OR(TRIM(C{r1})<>"",ISNUMBER(G{r1}),AND(F{r1}<>"Enter it",X{r1}>0))'
    ws[f'S{r1}'] = f'=OR(D{r1}="−",D{r1}="÷")'
    ws[f'N{r1}'] = f'=IF(ISNUMBER(G{r1}),IF(E{r1}="%",G{r1}/100,G{r1}),"")'
    ws[f'O{r1}'] = f'=IF(ISNUMBER(H{r1}),IF(E{r1}="%",H{r1}/100,H{r1}),N{r1})'
    comp = f'F{r1}<>"Enter it"'
    ws[f'I{r1}'] = f'=IF(NOT(R{r1}),"",IF({comp},IF(OR(X{r1}=0,COUNTIF(V{K0}:V{K3},TRUE)>0),"",IF(F{r1}="Add up drivers",SUM(P{K0}:P{K3}),PRODUCT(T{K0}:T{K3}))),N{r1}))'
    ws[f'J{r1}'] = f'=IF(NOT(ISNUMBER(I{r1})),"",IF({comp},IF(COUNTIF(Y{K0}:Y{K3},TRUE)>0,"",IF(F{r1}="Add up drivers",SUM(Q{K0}:Q{K3}),PRODUCT(U{K0}:U{K3}))),O{r1}))'
    ws[f'Y{r1}'] = f'=AND(R{r1},ISNUMBER(I{r1}),OR(NOT(ISNUMBER(J{r1})),AND(S{r1},{TOPOP}<>"Add up",ISNUMBER(J{r1}),N(J{r1})=0)))'
    ws[f'Z{r1}'] = f'=AND(R{r1},OR(AND({TOPOP}="Add up",OR(D{r1}="×",D{r1}="÷")),AND({TOPOP}="Multiply",OR(D{r1}="+",D{r1}="−"))))'
    ws[f'V{r1}'] = f'=AND(R{r1},OR(NOT(ISNUMBER(I{r1})),AND(S{r1},{TOPOP}<>"Add up",I{r1}=0)))'
    ws[f'P{r1}'] = f'=IF(AND(R{r1},ISNUMBER(I{r1})),IF(S{r1},-I{r1},I{r1}),0)'
    ws[f'Q{r1}'] = f'=IF(AND(R{r1},ISNUMBER(J{r1})),IF(S{r1},-J{r1},J{r1}),0)'
    ws[f'T{r1}'] = f'=IF(AND(R{r1},ISNUMBER(I{r1})),IF(S{r1},IF(I{r1}=0,1,1/I{r1}),I{r1}),1)'
    ws[f'U{r1}'] = f'=IF(AND(R{r1},ISNUMBER(J{r1})),IF(S{r1},IF(J{r1}=0,1,1/J{r1}),J{r1}),1)'
    for rr in kids:
        ws[f'I{rr}'] = f'=IF(AND(R{rr},{comp}),N{rr},"")'; ws[f'J{rr}'] = f'=IF(AND(R{rr},{comp},ISNUMBER(N{rr})),O{rr},"")'
L1P = ','.join(f'P{x}' for x in L1R); L1T = ','.join(f'T{x}' for x in L1R); L1Q = ','.join(f'Q{x}' for x in L1R); L1U = ','.join(f'U{x}' for x in L1R)
TR = LASTT + 2
out(ws.cell(row=TR, column=2, value='Top'), bold=True); ws[f'C{TR}'] = '=IF(TRIM($C$4)="","Top outcome",$C$4)'; out(ws[f'C{TR}'], bold=True)
anyl1 = 'OR(' + ','.join(f'R{x}' for x in L1R) + ')'; badl1 = 'OR(' + ','.join(f'V{x}' for x in L1R) + ')'
ws[f'I{TR}'] = f'=IF(OR(NOT({anyl1}),{badl1}),"",IF({TOPOP}="Add up",SUM({L1P}),PRODUCT({L1T})))'
ws[f'J{TR}'] = f'=IF(OR(NOT(ISNUMBER(I{TR})),' + ','.join(f'Y{x}' for x in L1R) + f'),"",IF({TOPOP}="Add up",SUM({L1Q}),PRODUCT({L1U})))'
TOPN, TOPT = f'$I${TR}', f'$J${TR}'
def topswap(i, newv):  # top value with L1 i replaced by value newv (raw L1 value)
    sgn = f'IF(S{L1R[i]},-({newv}),({newv}))'; inv = f'IF(S{L1R[i]},1/({newv}),({newv}))'
    others = '*'.join(f'T{L1R[j]}' for j in range(4) if j != i)
    return f'IF({TOPOP}="Add up",{TOPN}-P{L1R[i]}+{sgn},{others}*{inv})'
for i, r1 in enumerate(L1R):
    kids = L2R[i]
    # level 1 entered directly
    ws[f'K{r1}'] = f'=IF(AND(F{r1}="Enter it",R{r1},ISNUMBER(G{r1}),ISNUMBER(H{r1}),ISNUMBER({TOPN})),IFERROR({topswap(i, f"O{r1}")}-{TOPN},""),"")'
    for j, rr in enumerate(kids):
        oth = '*'.join(f'T{kids[q]}' for q in range(4) if q != j)
        inv = f'IF(S{rr},1/O{rr},O{rr})'
        newl1 = f'IF(F{r1}="Add up drivers",I{r1}-P{rr}+Q{rr},{oth}*{inv})'
        ws[f'K{rr}'] = f'=IF(AND(F{r1}<>"Enter it",R{rr},ISNUMBER(G{rr}),ISNUMBER(H{rr}),ISNUMBER({TOPN})),IFERROR({topswap(i, newl1)}-{TOPN},""),"")'
for rr in list(range(10, LASTT + 1)) + [TR]:
    for c_ in 'IJK': out(ws[f'{c_}{rr}'], center=True)
    ws[f'I{rr}'].number_format = ws[f'J{rr}'].number_format = '#,##0.####'; ws[f'K{rr}'].number_format = '+#,##0;-#,##0;0'
    ws[f'W{rr}'] = f'=IF(ISNUMBER(K{rr}),K{rr}*{DIR},"")' if rr != TR else None
for c_ in 'NOPQRSTUVWXYZ': ws.column_dimensions[c_].hidden = True
ws.conditional_formatting.add(f'D10:D{LASTT}', FormulaRule(formula=['$Z10=TRUE'], fill=fill('FBE1DC'), font=Font(color=RED, bold=True)))
ws[f'I{TR}'].number_format = ws[f'J{TR}'].number_format = '#,##0.##'
for c_ in 'BCIJK': ws[f'{c_}{TR}'].fill = fill('E6EEF8')
note(ws, f'B{TR + 1}', 'Worked-out values for a % driver show as a fraction (0.25 = 25%). Effects are in the top outcome\'s unit. Each effect changes one driver to its target and keeps the rest where they are now.', 28)
ws.merge_cells(f'B{TR + 1}:M{TR + 1}')
S0 = TR + 3
section(ws, f'B{S0}', 'What it shows')
MX = f'MAX(W10:W{LASTT})'
lines = [('Top outcome now', f'=I{TR}', '#,##0.##'), ('At all targets', f'=J{TR}', '#,##0.##'),
         ('Change', f'=IF(AND(ISNUMBER(I{TR}),ISNUMBER(J{TR})),J{TR}-I{TR},"")', '+#,##0.##;-#,##0.##;0'),
         ('Change (%)', f'=IF(AND(ISNUMBER(I{TR}),ISNUMBER(J{TR}),N(I{TR})<>0),(J{TR}-I{TR})/ABS(I{TR}),"")', '+0.0%;-0.0%'),
         ('Biggest lever', f'=IF(AND(COUNT(W10:W{LASTT})>0,{MX}>0),INDEX(C10:C{LASTT},MATCH({MX},W10:W{LASTT},0)),"")', '@'),
         ('Its effect on its own', f'=IF(AND(COUNT(W10:W{LASTT})>0,{MX}>0),INDEX(K10:K{LASTT},MATCH({MX},W10:W{LASTT},0)),"")', '+#,##0;-#,##0;0'),
         ('Separate effects added up', f'=IF(COUNT(K10:K{LASTT})=0,"",SUM(K10:K{LASTT}))', '+#,##0;-#,##0;0')]
KTS = {}
for i, (l_, f, fmt) in enumerate(lines):
    rr = S0 + 1 + i
    out(ws.cell(row=rr, column=2, value=l_), bold=True); ws.merge_cells(f'B{rr}:C{rr}')
    ws[f'D{rr}'] = f; out(ws[f'D{rr}'], center=True, bold=True); ws[f'D{rr}'].number_format = fmt; ws.merge_cells(f'D{rr}:F{rr}')
    KTS[l_] = f"'{KT}'!$D${rr}"
ws[f'B{S0 + 1}'] = 'Top outcome now (last 12 months)'; ws[f'B{S0 + 2}'] = 'At all targets (12-month run rate)'
MSG = S0 + 1 + len(lines)
ws[f'B{MSG}'] = (f'=IF(COUNTIF(Z10:Z{LASTT},TRUE)>0,"Check the signs in red: use + or − under a driver that adds up and × or ÷ under one that multiplies, as on the web page (here × counts as +, ÷ as −, and the other way round). ","")'
                 f'&IF(NOT(ISNUMBER(I{TR})),"Enter the now value of every driver to see the tree. A driver you divide by cannot be zero.",IF(NOT(ISNUMBER(J{TR})),"A driver you divide by has a target of zero, so the total at all targets cannot be worked out. Change that target. ","")&IF(D{S0 + 5}="","Add targets to see each driver\'s effect and your biggest lever.",'
                 f'"Your biggest lever: "&D{S0 + 5}&". Make sure a key result and at least one initiative push on it. The tree holds everything else fixed; in real life some costs rise with volume."))')
ws[f'B{MSG}'].font = font(bold=True, color=NAVY); ws[f'B{MSG}'].alignment = WRAP; ws.merge_cells(f'B{MSG}:M{MSG}'); ws.row_dimensions[MSG].height = 44
KTMSG = f"'{KT}'!$B${MSG}"
ws.freeze_panes = 'D10'

# ------------------------------------------------------------------ 3 90-day plan
PL = '3 90-day plan'
widths = {'A': 4, 'B': 5, 'C': 40, 'D': 11, 'E': 18, 'F': 8, 'G': 8, 'H': 12}
WK = [CL(9 + i) for i in range(13)]  # I..U
for c_ in WK: widths[c_] = 6.5
ws = sheet(PL, widths, '3 · 90-day plan', 'Up to eight initiatives that move your key results, each with one owner, a start and end week and a status. Update the status every week.')
ws['B4'] = 'Week 1 starts on'; ws['B4'].font = font(bold=True); ws.merge_cells('B4:C4')
inp(ws['D4'], center=True); ws['D4'].number_format = 'd mmm yyyy'; ws.merge_cells('D4:E4')
dv = DataValidation(type='date', operator='greaterThan', formula1='36526', allow_blank=True); dv.error = 'Enter a date, for example 2027-01-04.'; dv.showErrorMessage = True; ws.add_data_validation(dv); dv.add('D4')
note(ws, 'F4', 'Optional: shows the date each week starts. Example: 4 Jan 2027.'); ws.merge_cells('F4:Q4')
hdr(ws, 6, ['#', 'Initiative', 'Key result', 'Owner', 'Start week', 'End week', 'Status'] + [str(i + 1) for i in range(13)], start=2)
for i, c_ in enumerate(WK):
    ws[f'{c_}7'] = f'=IF(ISNUMBER($D$4),$D$4+{7 * i},"")'; ws[f'{c_}7'].number_format = 'd mmm'; ws[f'{c_}7'].font = font(size=8, color=MUTED); ws[f'{c_}7'].alignment = CENTER
ws['C7'] = 'Week starts'; ws['C7'].font = font(size=8, color=MUTED); ws['C7'].alignment = Alignment(horizontal='right')
# example row
ex(ws['B8'], center=True); ws['B8'] = 'Ex.'
for c_, v in zip('CDEFGH', ['Set a $150 minimum order value and a small-order fee', 'O1 KR3', 'Sales manager', 1, 4, 'On track']): ex(ws[f'{c_}8'], center=c_ != 'C'); ws[f'{c_}8'] = v
for i, c_ in enumerate(WK): ex(ws[f'{c_}8']); ws[f'{c_}8'].value = 'On track' if i < 4 else None; ws[f'{c_}8'].font = font(size=1, color='EEEEEE')
IR = list(range(9, 17))
for n_, rr in enumerate(IR):
    ws.cell(row=rr, column=2, value=n_ + 1).alignment = CENTER
    for c_ in 'CDEFGH': inp(ws[f'{c_}{rr}'], center=c_ != 'C')
    ws.row_dimensions[rr].height = 30
    for i, c_ in enumerate(WK):
        ws[f'{c_}{rr}'] = f'=IF(AND(TRIM($C{rr})<>"",ISNUMBER($F{rr}),ISNUMBER($G{rr}),{i + 1}>=$F{rr},{i + 1}<=MAX($F{rr},$G{rr})),IF($H{rr}="","Not started",$H{rr}),"")'
        ws[f'{c_}{rr}'].font = font(size=1, color='FFFFFF'); ws[f'{c_}{rr}'].border = BOX
dv_list(ws, KRCODES, 'D9:D16', 'Key result code from 1 Priorities and OKRs'); dv_list(ws, STATUS, 'H9:H16')
dvnum(ws, 'F9:G16', 1, 13, 'Enter a week from 1 to 13.', whole=True)
for st, colr in STCOL.items():
    ws.conditional_formatting.add(f'I8:U16', CellIsRule(operator='equal', formula=[f'"{st}"'], fill=fill(colr), font=Font(color=colr, size=1)))
ws['B17'] = '=IF(SUMPRODUCT((TRIM(C9:C16)<>"")*ISNUMBER(F9:F16)*ISNUMBER(G9:G16)*(G9:G16<F9:F16))>0,"An end week is before its start week: it is shown as one week.","")'
ws['B17'].font = font(bold=True, color=RED); ws.merge_cells('B17:U17')
# checks
section(ws, 'B19', 'Checks')
nokr = '&'.join(f'IF(AND(TRIM(\'{OK}\'!C{KRCELL[c]})<>"",COUNTIFS($D$9:$D$16,"{c}",$C$9:$C$16,"?*")=0),"{c}, ","")' for c in KRCODES)
ws['W20'] = f'={nokr}'
ws['B20'] = '=IF(W20="","Every key result with a measure has an initiative.","No initiative yet for "&LEFT(W20,LEN(W20)-2)&". A key result with nothing planned behind it rarely moves.")'
for rr in IR:
    ws[f'X{rr}'] = f'=IF(TRIM(E{rr})="","",IF(AND(COUNTIFS($E$9:$E$16,E{rr},$C$9:$C$16,"?*")>3,COUNTIF($E$9:E{rr},E{rr})=1),E{rr}&", ",""))'
ws['W21'] = '=' + '&'.join(f'X{rr}' for rr in IR)
ws['B21'] = '=IF(W21="","No owner has more than three initiatives.","More than three initiatives each: "&LEFT(W21,LEN(W21)-2)&". More than three at once usually means some stall (rule of thumb).")'
ws['B22'] = '=IF(COUNTIFS(C9:C16,"?*",E9:E16,"")>0,COUNTIFS(C9:C16,"?*",E9:E16,"")&" initiative(s) with no owner.","Every initiative has an owner.")'
ws['B23'] = '=IF(COUNTIFS(C9:C16,"?*",H9:H16,"At risk")+COUNTIFS(C9:C16,"?*",H9:H16,"Off track")>0,COUNTIFS(C9:C16,"?*",H9:H16,"At risk")+COUNTIFS(C9:C16,"?*",H9:H16,"Off track")&" initiative(s) at risk or off track: put them first on the next weekly check-in.","No initiative is at risk or off track.")'
for rr in (20, 21, 22, 23): ws[f'B{rr}'].font = font(bold=True, color=NAVY); ws.merge_cells(f'B{rr}:U{rr}')
ws.column_dimensions['W'].hidden = True; ws.column_dimensions['X'].hidden = True
section(ws, 'B25', 'Risks and how you will handle them (up to three)')
hdr(ws, 26, ['#', 'Risk', 'What we will do', '', '', '', ''], start=2); ws.merge_cells('D26:H26'); hdr(ws, 26, ['Owner'], start=9); ws.merge_cells('I26:M26')
for j in range(3):
    rr = 27 + j; ws.cell(row=rr, column=2, value=j + 1).alignment = CENTER
    inp(ws[f'C{rr}']); inp(ws[f'D{rr}']); ws.merge_cells(f'D{rr}:H{rr}'); inp(ws[f'I{rr}']); ws.merge_cells(f'I{rr}:M{rr}'); ws.row_dimensions[rr].height = 32
note(ws, 'B30', 'Example: The minimum order value loses small accounts to big-box stores · Waive it for the top 50 accounts; review lost accounts every week · Sales manager.')
ws.merge_cells('B30:U30')
ws.freeze_panes = 'D9'

# ------------------------------------------------------------------ 4 Rhythm and review
RV = '4 Rhythm and review'
ws = sheet(RV, {'A': 4, 'B': 24, 'C': 40, 'D': 15, 'E': 14, 'F': 14, 'G': 14, 'H': 14, 'I': 30}, '4 · Rhythm and review',
           'Three short, regular meetings keep the plan alive. At the end of the quarter, score each key result from 0 to 1.0: 0.7 is a good score.')
section(ws, 'B4', 'Meeting rhythm')
hdr(ws, 5, ['Meeting', 'What it covers', 'Include?', 'Length (min)', 'When', '', 'Who attends', ''], start=2)
ws.merge_cells('F5:G5'); ws.merge_cells('H5:I5')
MEETS = [('Weekly check-in', 30, 'Monday 8:30', 'Leadership team and initiative owners', 'Each owner: initiative status in one line; key results that moved; stuck items: who helps, and by when; top three priorities for next week'),
         ('Monthly KPI review', 90, 'First Tuesday of the month', 'Leadership team and controller', 'KPI tree: actuals against target for each driver; key result progress and confidence; financial results and cash; add, stop or re-scope initiatives; customer and team feedback'),
         ('Quarterly OKR review', 240, 'Last week of the quarter', 'Owner and leadership team', "Score every key result from 0 to 1.0; what we learned; check the strategy priorities still hold; set next quarter's OKRs; reset the 90-day plan and owners")]
MR = []
for i, (m, ln, wh, who, cov) in enumerate(MEETS):
    rr = 6 + i; MR.append(rr)
    out(ws.cell(row=rr, column=2, value=m), bold=True)
    for c_ in 'CDEFH': inp(ws[f'{c_}{rr}'], center=c_ in 'DE')
    ws[f'C{rr}'] = cov; ws[f'D{rr}'] = 'Yes'; ws[f'E{rr}'] = ln; ws[f'F{rr}'] = wh; ws[f'H{rr}'] = who
    ws.merge_cells(f'F{rr}:G{rr}'); ws.merge_cells(f'H{rr}:I{rr}'); ws.row_dimensions[rr].height = 64
dv_list(ws, ['Yes', 'No'], 'D6:D8'); dvnum(ws, 'E6:E8', 5, 480, 'Enter minutes from 5 to 480.', whole=True)
note(ws, 'B9', 'Rules of thumb: keep the weekly check-in standing and to time; look at numbers, not slides; end every meeting with owners and dates.')
ws.merge_cells('B9:I9')
section(ws, 'B11', 'Quarterly review scorecard')
note(ws, 'B12', 'Suggested score = share of the way from baseline to target, between 0 and 1.0, rounded to 0.1. Override it in the yellow column, for example for a yes-or-no key result. 0.7 is a good score for a stretch goal; 1.0 every time means the targets were too easy; below 0.4, find out what went wrong.', 40)
ws.merge_cells('B12:I12')
hdr(ws, 13, ['Key result', 'Measure', 'Baseline', 'Target', 'Actual', 'Suggested', 'Your score (0 to 1)', 'Score'], start=2)
ws['J13'] = 'Example actual'; ws['J13'].font = font(bold=True, color='FFFFFF'); ws['J13'].fill = fill(MUTED); ws['J13'].alignment = CENTER; ws.column_dimensions['J'].width = 13
EXACT = {'O1 KR1': 25.14, 'O1 KR2': 28.95, 'O1 KR3': 503, 'O2 KR1': 1411, 'O2 KR2': 94, 'O2 KR3': 'score 1.0', 'O3 KR1': 56, 'O3 KR2': 43}
SR = {}
for n_, code in enumerate(KRCODES):
    rr = 14 + n_; src = KRCELL[code]; SR[code] = rr
    out(ws.cell(row=rr, column=2, value=code), bold=True)
    ws[f'C{rr}'] = f"=IF('{OK}'!M{src},IF(TRIM('{OK}'!C{src})=\"\",\"(no measure)\",'{OK}'!C{src}),\"\")"
    ws[f'D{rr}'] = f"=IF(ISNUMBER('{OK}'!F{src}),'{OK}'!F{src},\"\")"; ws[f'E{rr}'] = f"=IF(ISNUMBER('{OK}'!G{src}),'{OK}'!G{src},\"\")"
    for c_ in 'CDE': out(ws[f'{c_}{rr}'], center=c_ != 'C')
    inp(ws[f'F{rr}'], center=True); inp(ws[f'H{rr}'], center=True)
    ws[f'G{rr}'] = f'=IF(AND(ISNUMBER(D{rr}),ISNUMBER(E{rr}),ISNUMBER(F{rr})),IF(E{rr}<>D{rr},ROUND(MAX(0,MIN(1,(F{rr}-D{rr})/(E{rr}-D{rr}))),1),""),"")'
    ws[f'I{rr}'] = f"=IF(NOT('{OK}'!M{src}),\"\",IF(ISNUMBER(H{rr}),ROUND(H{rr},1),G{rr}))"
    out(ws[f'G{rr}'], center=True); out(ws[f'I{rr}'], center=True, bold=True)
    for c_ in 'DEF': ws[f'{c_}{rr}'].number_format = '#,##0.##'
    ws[f'G{rr}'].number_format = ws[f'H{rr}'].number_format = ws[f'I{rr}'].number_format = '0.0'
    ex(ws[f'J{rr}'], center=True); ws[f'J{rr}'] = EXACT.get(code)
dvnum(ws, 'F14:F22', -1e12, 1e12, 'Enter a number, with no commas or $ sign.'); dvnum(ws, 'H14:H22', 0, 1, 'Enter a score from 0 to 1, for example 0.7.')
ws.conditional_formatting.add('I14:I22', FormulaRule(formula=['AND(ISNUMBER(I14),I14>=0.7)'], fill=fill('E3F1D0')))
ws.conditional_formatting.add('I14:I22', FormulaRule(formula=['AND(ISNUMBER(I14),I14<0.7,I14>=0.4)'], fill=fill('FCEBCB')))
ws.conditional_formatting.add('I14:I22', FormulaRule(formula=['AND(ISNUMBER(I14),I14<0.4)'], fill=fill('FBE1DC')))
hdr(ws, 24, ['Objective', 'Objective text', 'Score', 'Result'], start=2)
OSR = []
BAND = lambda c: f'IF(NOT(ISNUMBER({c})),"",IF({c}>=0.7-1E-9,"On target",IF({c}>=0.4-1E-9,"Progress","Missed")))'
for o in range(3):
    rr = 25 + o; OSR.append(rr); ro = OROW[o]
    out(ws.cell(row=rr, column=2, value=f'Objective {o + 1}'), bold=True)
    ws[f'C{rr}'] = f"=IF('{OK}'!L{ro},IF(TRIM('{OK}'!C{ro})=\"\",\"(no objective text)\",'{OK}'!C{ro})&IF('{OK}'!D{ro}<>\"\",\" · \"&'{OK}'!D{ro},\"\"),\"\")"
    a, b_ = SR[f'O{o + 1} KR1'], SR[f'O{o + 1} KR3']
    ws[f'D{rr}'] = f"=IF('{OK}'!L{ro},IF(COUNT(I{a}:I{b_})=0,\"\",AVERAGE(I{a}:I{b_})),\"\")"
    ws[f'E{rr}'] = '=' + BAND(f'D{rr}')
    out(ws[f'C{rr}']); out(ws[f'D{rr}'], center=True, bold=True); out(ws[f'E{rr}'], center=True); ws[f'D{rr}'].number_format = '0.00'
rr = 28; out(ws.cell(row=rr, column=2, value='Overall'), bold=True); ws[f'C{rr}'] = 'Average of the objective scores'; out(ws[f'C{rr}'])
ws['D28'] = '=IF(COUNT(D25:D27)=0,"",AVERAGE(D25:D27))'; ws['E28'] = '=' + BAND('D28')
out(ws['D28'], center=True, bold=True); out(ws['E28'], center=True, bold=True); ws['D28'].number_format = '0.00'
for c_ in 'BCDE': ws[f'{c_}28'].fill = fill('E6EEF8')
for txt, colr in (('"On target"', 'E3F1D0'), ('"Progress"', 'FCEBCB'), ('"Missed"', 'FBE1DC')):
    ws.conditional_formatting.add('E25:E28', CellIsRule(operator='equal', formula=[txt], fill=fill(colr)))
ws['B29'] = '=IF(AND(COUNT(I14:I22)>1,COUNTIF(I14:I22,">=1")=COUNT(I14:I22)),"Every key result scored 1.0: next quarter, set stretchier targets.","")'
ws['B29'].font = font(bold=True, color=NAVY); ws.merge_cells('B29:I29')
ws.freeze_panes = 'C6'

# ------------------------------------------------------------------ 5 Execution plan
EP = '5 Execution plan'
ws = sheet(EP, {'A': 4, 'B': 10, 'C': 46, 'D': 20, 'E': 18, 'F': 16, 'G': 12}, '5 · Execution plan', 'Everything on one page, pulled from the other tabs.')
ws['B3'] = f"=IF(TRIM('{OK}'!D4)=\"\",\"Your business\",'{OK}'!D4)&IF('{OK}'!D6<>\"\",\" · \"&'{OK}'!D6,\"\")&IF(TRIM('{OK}'!D5)<>\"\",\" · \"&'{OK}'!D5,\"\")"
ws['B3'].font = font(size=12, bold=True, color=NAVY); ws.merge_cells('B3:G3')
section(ws, 'B5', 'Strategy priorities')
for i in range(3):
    rr = 6 + i; ws[f'B{rr}'] = f'{i + 1}.'; ws[f'C{rr}'] = f"=IF(TRIM('{OK}'!C{10 + i})=\"\",IF({i}=0,\"Not written yet.\",\"\"),'{OK}'!C{10 + i})"; ws.merge_cells(f'C{rr}:G{rr}')
section(ws, 'B10', 'KPI tree')
kt = [('Top outcome', f"='{KT}'!C{TR}", '@'), ('Now (last 12 months)', f"={KTS['Top outcome now']}", '#,##0.##'), ('At all targets (12-month run rate)', f"={KTS['At all targets']}", '#,##0.##'),
      ('Change', f"={KTS['Change']}", '+#,##0;-#,##0;0'), ('Biggest lever', f"={KTS['Biggest lever']}", '@'), ('Its effect on its own', f"={KTS['Its effect on its own']}", '+#,##0;-#,##0;0')]
for i, (a, f, fmt) in enumerate(kt):
    rr = 11 + i; ws[f'B{rr}'] = a; ws[f'B{rr}'].font = font(bold=True); ws.merge_cells(f'B{rr}:C{rr}')
    ws[f'D{rr}'] = f; out(ws[f'D{rr}'], center=True); ws[f'D{rr}'].number_format = fmt; ws.merge_cells(f'D{rr}:E{rr}')
P0 = 18
section(ws, f'B{P0}', 'Objectives and key results')
hdr(ws, P0 + 1, ['Code', 'Objective or key result', 'Baseline → target', 'Owner', 'Due', 'Checks'], start=2)
rr = P0 + 2
for o in range(3):
    ro = OROW[o]
    ws[f'B{rr}'] = f'O{o + 1}'; ws[f'C{rr}'] = f"=IF('{OK}'!L{ro},IF(TRIM('{OK}'!C{ro})=\"\",\"(no objective text)\",'{OK}'!C{ro}),\"\")"
    ws[f'D{rr}'] = f"=IF('{OK}'!L{ro},IF('{OK}'!D{ro}=\"\",\"No perspective\",'{OK}'!D{ro})&IF('{OK}'!E{ro}<>\"\",\" · priority \"&'{OK}'!E{ro},\"\"),\"\")"
    for c_ in 'BCDEFG': out(ws[f'{c_}{rr}'], bold=True); ws[f'{c_}{rr}'].fill = fill('E6EEF8')
    rr += 1
    for k in range(3):
        s_ = KROW[o][k]
        ws[f'B{rr}'] = f"=IF('{OK}'!M{s_},\"KR{k + 1}\",\"\")"
        ws[f'C{rr}'] = f"=IF('{OK}'!M{s_},IF(TRIM('{OK}'!C{s_})=\"\",\"(no measure)\",'{OK}'!C{s_}),\"\")"
        fm = lambda c: f"IF(ISNUMBER({c}),TEXT({c},IF('{OK}'!E{s_}=\"$\",\"$#,##0.##\",\"#,##0.##\"))&IF('{OK}'!E{s_}=\"%\",\"%\",IF('{OK}'!E{s_}=\"days\",\" days\",\"\")),\"–\")"
        ws[f'D{rr}'] = f"=IF('{OK}'!M{s_},IF(AND(NOT(ISNUMBER('{OK}'!F{s_})),NOT(ISNUMBER('{OK}'!G{s_}))),\"no numbers\",{fm(f'{chr(39)}{OK}{chr(39)}!F{s_}')}&\" → \"&{fm(f'{chr(39)}{OK}{chr(39)}!G{s_}')}),\"\")"
        ws[f'E{rr}'] = f"=IF('{OK}'!M{s_},IF(TRIM('{OK}'!H{s_})=\"\",\"to be set\",'{OK}'!H{s_}),\"\")"
        ws[f'F{rr}'] = f"=IF('{OK}'!M{s_},IF(TRIM('{OK}'!I{s_}&\"\")=\"\",\"to be set\",IF(ISNUMBER('{OK}'!I{s_}),TEXT('{OK}'!I{s_},\"d mmmm yyyy\"),'{OK}'!I{s_})),\"\")"
        ws[f'G{rr}'] = f"=IF('{OK}'!M{s_},IF('{OK}'!J{s_}=5,\"OK\",5-'{OK}'!J{s_}&\" to fix\"),\"\")"
        for c_ in 'BCDEFG': out(ws[f'{c_}{rr}'], center=c_ in 'DG')
        rr += 1
ws.conditional_formatting.add(f'G{P0 + 2}:G{rr - 1}', CellIsRule(operator='equal', formula=['"OK"'], fill=fill('E3F1D0')))
ws[f'B{rr}'] = f'={BALMSG}'; ws[f'B{rr}'].font = font(size=9, bold=True, color=NAVY); ws[f'B{rr}'].alignment = WRAP; ws.merge_cells(f'B{rr}:G{rr}'); ws.row_dimensions[rr].height = 30
I0 = rr + 2
section(ws, f'B{I0}', '90-day initiatives')
hdr(ws, I0 + 1, ['#', 'Initiative', 'Key result', 'Owner', 'Weeks', 'Status'], start=2)
for n_, src in enumerate(IR):
    rr = I0 + 2 + n_
    ws[f'B{rr}'] = f"=IF(TRIM('{PL}'!C{src})=\"\",\"\",{n_ + 1})"
    ws[f'C{rr}'] = f"=IF(TRIM('{PL}'!C{src})=\"\",IF({n_}=0,\"No initiatives yet.\",\"\"),'{PL}'!C{src})"
    ws[f'D{rr}'] = f"=IF(TRIM('{PL}'!C{src})=\"\",\"\",IF('{PL}'!D{src}=\"\",\"–\",'{PL}'!D{src}))"
    ws[f'E{rr}'] = f"=IF(TRIM('{PL}'!C{src})=\"\",\"\",IF(TRIM('{PL}'!E{src})=\"\",\"to be set\",'{PL}'!E{src}))"
    ws[f'F{rr}'] = f"=IF(OR(TRIM('{PL}'!C{src})=\"\",NOT(ISNUMBER('{PL}'!F{src}))),\"\",'{PL}'!F{src}&IF(MAX('{PL}'!F{src},N('{PL}'!G{src}))<>'{PL}'!F{src},\"–\"&'{PL}'!G{src},\"\"))"
    ws[f'G{rr}'] = f"=IF(TRIM('{PL}'!C{src})=\"\",\"\",IF('{PL}'!H{src}=\"\",\"Not started\",'{PL}'!H{src}))"
    for c_ in 'BCDEFG': out(ws[f'{c_}{rr}'], center=c_ in 'BDFG')
for st, colr in (('On track', 'E3F1D0'), ('At risk', 'FCEBCB'), ('Off track', 'FBE1DC'), ('Done', 'E1EEF7')):
    ws.conditional_formatting.add(f'G{I0 + 2}:G{I0 + 9}', CellIsRule(operator='equal', formula=[f'"{st}"'], fill=fill(colr)))
M0 = I0 + 11
section(ws, f'B{M0}', 'Meeting rhythm')
for i, src in enumerate(MR):
    rr = M0 + 1 + i
    ws[f'B{rr}'] = f"='{RV}'!B{src}"; ws.merge_cells(f'B{rr}:C{rr}'); ws[f'B{rr}'].font = font(bold=True)
    ws[f'D{rr}'] = f"=IF('{RV}'!D{src}=\"No\",\"Not used\",IF(TRIM('{RV}'!F{src})=\"\",\"time to be set\",'{RV}'!F{src})&\" · \"&'{RV}'!E{src}&\" min\")"; ws.merge_cells(f'D{rr}:E{rr}')
    ws[f'F{rr}'] = f"=IF('{RV}'!D{src}=\"No\",\"\",'{RV}'!H{src})"; ws.merge_cells(f'F{rr}:G{rr}')
    for c_ in 'BDF': ws[f'{c_}{rr}'].alignment = WRAP
    ws.row_dimensions[rr].height = 28
R0 = M0 + 5
section(ws, f'B{R0}', 'Risks')
for j in range(3):
    rr = R0 + 1 + j; src = 27 + j
    ws[f'B{rr}'] = f"=IF(TRIM('{PL}'!C{src})=\"\",IF({j}=0,\"No risks listed.\",\"\"),'{PL}'!C{src})"; ws.merge_cells(f'B{rr}:C{rr}')
    ws[f'D{rr}'] = f"=IF(TRIM('{PL}'!C{src})=\"\",\"\",IF(TRIM('{PL}'!D{src})=\"\",\"Response to be set\",'{PL}'!D{src})&\" · \"&IF(TRIM('{PL}'!I{src})=\"\",\"owner to be set\",'{PL}'!I{src}))"; ws.merge_cells(f'D{rr}:G{rr}')
    for c_ in 'BD': ws[f'{c_}{rr}'].alignment = WRAP
    ws.row_dimensions[rr].height = 28
Q0 = R0 + 5
section(ws, f'B{Q0}', 'Quarterly review scores')
for o in range(3):
    rr = Q0 + 1 + o; ws[f'B{rr}'] = f'O{o + 1}'; ws[f'C{rr}'] = f"='{RV}'!C{OSR[o]}"; ws[f'D{rr}'] = f"='{RV}'!D{OSR[o]}"; ws[f'E{rr}'] = f"='{RV}'!E{OSR[o]}"
    ws[f'D{rr}'].number_format = '0.00'
    for c_ in 'BCDE': out(ws[f'{c_}{rr}'], center=c_ in 'DE')
rr = Q0 + 4; ws[f'B{rr}'] = 'Overall'; ws[f'D{rr}'] = f"='{RV}'!D28"; ws[f'E{rr}'] = f"='{RV}'!E28"; ws[f'D{rr}'].number_format = '0.00'
for c_ in 'BCDE': out(ws[f'{c_}{rr}'], center=c_ in 'DE', bold=True); ws[f'{c_}{rr}'].fill = fill('E6EEF8')
ws[f'C{rr}'] = '0.7 is a good score for a stretch goal'
N0 = Q0 + 6
section(ws, f'B{N0}', 'The next 90 days')
nd = [('Week 1', 'Share the plan with the whole team: the priorities, the OKRs and who owns what. Put this page where people see it.'),
      ('Every week', f"=IF('{RV}'!D6=\"No\",\"A short check-in\",\"The \"&'{RV}'!E6&\"-minute check-in\"&IF(TRIM('{RV}'!F6)<>\"\",\" (\"&'{RV}'!F6&\")\",\"\"))&\": each owner gives initiative status; fix anything at risk or off track first.\""),
      ('Weeks 4 and 9', f"=IF('{RV}'!D7=\"No\",\"A KPI review\",\"The monthly KPI review\")&\": actuals against target for each driver\"&IF({KTS['Biggest lever']}<>\"\",\", starting with \"&{KTS['Biggest lever']},\"\")&\"; add, stop or re-scope initiatives.\""),
      ('Week 13', f"=IF('{RV}'!D8=\"No\",\"A quarterly review\",\"The quarterly OKR review\")&\": score each key result from 0 to 1.0 (0.7 is good), write down what you learned, and set the next quarter's OKRs and 90-day plan.\"")]
for i, (a, b) in enumerate(nd):
    rr = N0 + 1 + i; ws[f'B{rr}'] = a; ws[f'B{rr}'].font = font(bold=True); ws[f'B{rr}'].alignment = WRAP
    ws[f'C{rr}'] = b; ws.merge_cells(f'C{rr}:G{rr}'); ws[f'C{rr}'].alignment = WRAP; ws.row_dimensions[rr].height = 30
note(ws, f'B{N0 + 6}', 'Made with the Chmltech Strategic Planning & Execution Toolkit · chmltech.com/strategic-planning-execution-toolkit · A planning aid; not legal, financial or tax advice.')
ws.merge_cells(f'B{N0 + 6}:G{N0 + 6}')
ws.page_setup.orientation = 'portrait'; ws.page_setup.fitToHeight = 2

for name in ('How to use', OK, KT, PL, RV):
    wb[name].page_setup.fitToHeight = 1
for w in wb.worksheets:
    if w.title == 'Cover': continue
    w.protection.sheet = True
    w.protection.formatColumns = False; w.protection.formatRows = False; w.protection.formatCells = False
    w.protection.selectLockedCells = False; w.protection.selectUnlockedCells = False
wb.properties.title = 'Chmltech Strategic Planning & Execution Toolkit'; wb.properties.creator = 'Chmltech Ltd.'

# ------------------------------------------------------------------ example fill (test copy only)
if EXF:
    o_ = wb[OK]
    o_['D4'] = 'Pacific Harbour Supply (example)'; o_['D5'] = 'Q1 2027 (January to March)'; o_['D6'] = 'Distribution and wholesale'; o_['D7'] = '10–49'
    for i, p_ in enumerate(['Sell more to the 1,400 accounts we already have', 'Raise margin on small orders and fasteners', 'Free cash tied up in stock and receivables']): o_[f'C{10 + i}'] = p_
    D = '31 March 2027'
    OBJ = [('Grow profit from the accounts we already serve', 'Financial', '1', [('Gross margin (Q1)', '%', 25, 25.2, 'Controller'), ('Orders per account per year (Q1 run rate)', '#', 28.6, 29.1, 'Sales manager'), ('Average order value (Q1)', '$', 500, 505, 'Sales manager')]),
           ('Be the easiest MRO supplier in the Lower Mainland to reorder from', 'Customer', '1', [('Active accounts (bought in the last 12 months)', '#', 1400, 1415, 'Sales manager'), ('On-time, in-full deliveries (Q1)', '%', 92, 95, 'Warehouse manager'), ('Launch the online reorder portal', '#', None, None, 'Operations manager')]),
           ('Free the cash tied up in stock and receivables', 'Internal process', '3', [('Inventory days (DIO) at 31 March', 'days', 60, 55, 'Purchasing lead'), ('Receivable days (DSO) at 31 March', 'days', 45, 41, 'Controller')])]
    for oi, (t, b, p_, krs) in enumerate(OBJ):
        ro = OROW[oi]; o_[f'C{ro}'] = t; o_[f'D{ro}'] = b; o_[f'E{ro}'] = p_
        for ki, (m, u, b0, t0, ow) in enumerate(krs):
            rr = KROW[oi][ki]; o_[f'C{rr}'] = m; o_[f'E{rr}'] = u; o_[f'F{rr}'] = b0; o_[f'G{rr}'] = t0; o_[f'H{rr}'] = ow; o_[f'I{rr}'] = D
    k_ = wb[KT]; k_['C4'] = 'Operating profit (EBITDA)'
    for i in range(2):
        e = EXT[i]; r1 = L1R[i]; k_[f'C{r1}'] = e[0]; k_[f'D{r1}'] = e[1]; k_[f'E{r1}'] = e[2]; k_[f'F{r1}'] = e[3]
        for j in range(4):
            e = EXT.get((i, j))
            if e: rr = L2R[i][j]; k_[f'C{rr}'] = e[0]; k_[f'D{rr}'] = e[1]; k_[f'E{rr}'] = e[2]; k_[f'G{rr}'] = e[4]; k_[f'H{rr}'] = e[5]
    import datetime
    p9 = wb[PL]; p9['D4'] = datetime.date(2027, 1, 4)
    INI = [('Set a $150 minimum order value and a small-order fee', 'O1 KR3', 'Sales manager', 1, 4, 'On track'), ('Cross-sell safety and tool lines to the top 200 fastener accounts', 'O1 KR2', 'Inside sales lead', 2, 12, 'On track'),
           ('Pass supplier price increases through within 30 days', 'O1 KR1', 'Controller', 1, 6, 'At risk'), ('Win-back calls to 150 accounts that stopped ordering', 'O2 KR1', 'Sales manager', 3, 13, 'Not started'),
           ('Pick-and-pack checks and a daily late-order huddle', 'O2 KR2', 'Warehouse manager', 1, 8, 'On track'), ('Build and launch the online reorder portal', 'O2 KR3', 'Operations manager', 2, 10, 'On track'),
           ('Clear 12-month non-movers and set reorder points for A items', 'O3 KR1', 'Purchasing lead', 1, 13, 'On track'), ('Call on day 1 overdue; card and EFT payment on every invoice', 'O3 KR2', 'Controller', 1, 6, 'Done')]
    for n_, row in enumerate(INI):
        for c_, v in zip('CDEFGH', row): p9[f'{c_}{IR[n_]}'] = v
    for j, (a, b, c) in enumerate([('The minimum order value loses small accounts to big-box stores', 'Waive it for the top 50 accounts; review lost accounts every week', 'Sales manager'),
                                   ('Warehouse short-staffed during the spring rush', 'Cross-train two inside sales staff on picking', 'Warehouse manager'), ('The portal vendor delivers late', 'Fixed go-live date in the contract; weekly vendor call', 'Operations manager')]):
        p9[f'C{27 + j}'] = a; p9[f'D{27 + j}'] = b; p9[f'I{27 + j}'] = c
    r_ = wb[RV]
    for code, v in EXACT.items():
        if isinstance(v, str): r_[f'H{SR[code]}'] = 1
        else: r_[f'F{SR[code]}'] = v
    wb.save(EXF); print('saved example test copy', EXF)
else:
    wb.save(OUT); print('saved', OUT); shutil.copy(OUT, DL); print('copied to', DL)
