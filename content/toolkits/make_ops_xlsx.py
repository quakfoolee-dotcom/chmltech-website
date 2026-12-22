"""Chmltech Operations Excellence Toolkit workbook (V1).
Sheets: Cover, How to use, 1 Start, 2 OEE, 3 Waste walk, 4 Five Whys, 5 Improvement plan, 6 Tracker.
Formulas mirror assets/js/ops-toolkit.js (OEE, losses, target, value; waste totals and top three; root cause = last why)."""
exec(open('/home/claude/build/xlsx_helpers_ai.py').read()
     .replace('Chmltech_Digital_AI_Adoption_Toolkit_V1.xlsx', 'Chmltech_Operations_Excellence_Toolkit_V2.xlsx')
     .replace("VER = 'V1 · December 2026'", "VER = 'V2 · December 2026'")
     .replace('Chmltech Digital and AI Adoption Toolkit · chmltech.com/digital-ai-adoption-toolkit', 'Chmltech Operations Excellence Toolkit · chmltech.com/operations-excellence-toolkit'))
from openpyxl.worksheet.pagebreak import Break
from openpyxl.chart import LineChart, Reference

INDS = ['Manufacturing', 'Food and beverage', 'Distribution and wholesale', 'Construction and trades', 'Retail and e-commerce', 'Professional services', 'Health care', 'Other']
WASTES = [
    ('Defects', 'Scrap, rework, returns, parts that fail inspection. Office: wrong orders, invoice corrections, re-keyed data.', 'Find the step where the defect starts and add a simple check or error-proofing there.'),
    ('Overproduction', 'Making more, or sooner, than the next step needs. Office: reports nobody reads, copies "just in case".', 'Make only what the next step pulls; cut batch sizes.'),
    ('Waiting', 'People or machines idle for material, a changeover, a repair or an approval. Office: waiting for approvals, signatures, answers or information.', 'Stage material before it is needed; set approval limits; balance the work.'),
    ('Non-utilized talent', "Operators' ideas not asked for; skilled people on clerical work. Office: staff not involved in fixing the processes they run.", 'Hold a 10-minute daily huddle and act on staff suggestions within a week.'),
    ('Transportation', 'Moving material, parts or tools further or more often than needed. Office: documents and files passed between people and systems.', 'Change the layout or flow; store material at the point of use.'),
    ('Inventory', 'Excess stock, work in progress and slow movers. Office: full inboxes, backlogs and queues of work.', 'Set min/max levels or kanban cards; work first in, first out.'),
    ('Motion', 'Searching, walking, reaching and bending. Office: searching for files; clicking between screens.', 'Run 5S on the area and write standard work for the task.'),
    ('Extra processing', 'Tighter tolerances or extra finishing the customer does not pay for. Office: double entry, extra approvals, extra steps.', 'Remove or combine steps the customer does not value; enter data once.'),
]
EX = 'EEEEEE'

def ex(c, center=False):
    c.font = font(italic=True, color=MUTED); c.fill = fill(EX); c.border = BOX; c.alignment = CENTER if center else WRAP

def note(ws, ref, text, h=None):
    ws[ref] = text; ws[ref].font = font(size=9, italic=True, color=MUTED); ws[ref].alignment = WRAP
    if h: ws.row_dimensions[ws[ref].row].height = h

# ------------------------------------------------------------------ Cover
ws = wb.active; ws.title = 'Cover'; ws.sheet_view.showGridLines = False
for col, w in {'A': 4, 'B': 30, 'C': 70}.items(): ws.column_dimensions[col].width = w
img = XLImage(LOGO); img.width, img.height = 130, 94; ws.add_image(img, 'B2')
ws['B9'] = 'CHMLTECH  |  SME TOOLKIT'; ws['B9'].font = font(size=10, bold=True, color=GDK)
ws['B10'] = 'Operations Excellence Toolkit'; ws['B10'].font = font(size=26, bold=True, color=NAVY)
ws['B11'] = 'Find where the hours go. Fix the cause, not the symptom.'; ws['B11'].font = font(size=13, color=BLUE)
ws['B13'] = ('A working file for owners, plant managers and supervisors of Canadian small and medium-sized businesses: measure OEE on up to three '
             'machines or lines, walk your areas for the eight wastes, take the biggest problems back to a root cause with 5-Why, and track the actions for 12 weeks.')
ws.merge_cells('B13:C13'); ws['B13'].alignment = WRAP; ws['B13'].font = font(size=11); ws.row_dimensions[13].height = 48
ws['B15'] = 'Contents'; ws['B15'].font = font(size=12, bold=True, color=NAVY)
contents = [('How to use', 'Steps, the colour key and a half-day team session'),
            ('1 Start', 'Your business and how to value an improvement'),
            ('2 OEE', 'Availability, performance and quality for up to three lines, the lost hours and the value of a target'),
            ('3 Waste walk', 'The eight wastes scored 0–3 in up to four areas, with totals and your top three'),
            ('4 Five Whys', 'Up to three problems taken back to a root cause, with a countermeasure'),
            ('5 Improvement plan', 'Everything on one page: OEE, top wastes, root causes, actions and the next 90 days'),
            ('6 Tracker', 'Weekly OEE and action status for 12 weeks, with a chart')]
for i, (s_, d) in enumerate(contents):
    r = 16 + i
    c = ws.cell(row=r, column=2, value=s_); c.hyperlink = Hyperlink(ref=c.coordinate, location=f"'{s_}'!A1"); c.font = font(size=11, color=BLUE, underline='single')
    ws.cell(row=r, column=3, value=d).font = font(size=11)
ws['B24'] = 'Also online'; ws['B24'].font = font(size=12, bold=True, color=NAVY)
ws['B25'] = 'Interactive version, free: chmltech.com/operations-excellence-toolkit'
ws['B25'].hyperlink = 'https://www.chmltech.com/operations-excellence-toolkit'; ws['B25'].font = font(size=11, color=BLUE, underline='single')
ws['B26'] = 'How OEE works: chmltech.com/post/what-oee-really-measures'; ws['B26'].hyperlink = 'https://www.chmltech.com/post/what-oee-really-measures'; ws['B26'].font = font(size=11, color=BLUE, underline='single')
ws['B28'] = ('This workbook is a planning aid. OEE values and dollar figures are estimates from the numbers you enter. '
             'It is not engineering, safety or financial advice.')
ws.merge_cells('B28:C28'); ws['B28'].alignment = WRAP; ws['B28'].font = font(size=9, italic=True, color=MUTED); ws.row_dimensions[28].height = 30
ws['B30'] = f'© 2026 Chmltech Ltd. · Vancouver, BC · info@chmltech.com · {VER}'; ws['B30'].font = font(size=9, color=MUTED)
ws.page_setup.orientation = 'portrait'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 1; ws.sheet_properties.pageSetUpPr.fitToPage = True

# ------------------------------------------------------------------ How to use
ws = sheet('How to use', {'A': 4, 'B': 24, 'C': 92}, 'How to use this workbook', 'Work through the tabs in order. Each tab feeds the next, so you only type things once.')
steps = [('1 Start', 'Enter your business, how to value an improvement (sell more, or demand is fixed), production days a year and, if you want, a target OEE.'),
         ('2 OEE', 'For each machine or line, enter one ordinary day: planned production time, unplanned downtime, the ideal rate, total units and rejects. Add the margin per unit, or the cost that stops when the line stops, to put a dollar value on the target.'),
         ('3 Waste walk', 'Name up to four areas. Walk each for 20 minutes with a colleague and score each waste 0 none, 1 some, 2 often, 3 every day. Write one example you saw.'),
         ('4 Five Whys', 'Pick up to three problems, starting from the biggest OEE loss or top waste. Ask "why?" until the answer is a process cause you can fix. Set an action, owner, due date and measure.'),
         ('5 Improvement plan', 'Check the one-page summary. Print it for the team board.'),
         ('6 Tracker', 'Each week, record OEE for the same day type and the status of each action. Re-walk for waste at week 12.')]
section(ws, 'B4', 'Steps')
for i, (s_, d) in enumerate(steps):
    r = 5 + i
    lb = ws.cell(row=r, column=2, value=s_); lb.font = font(bold=True); lb.alignment = WRAP
    c = ws.cell(row=r, column=3, value=d); c.alignment = WRAP; c.font = font(); ws.row_dimensions[r].height = 40
section(ws, 'B12', 'Colour key')
ws['B13'] = 'Type here'; inp(ws['B13']); ws['B13'].protection = Protection(locked=True)
ws['C13'] = 'Light yellow cells with blue text are yours to fill in. Lists and scores have drop-downs or limits.'
ws['B14'] = 'Calculated'; out(ws['B14'])
ws['C14'] = 'White cells are calculated. Sheets are protected (no password) so formulas are not overwritten by accident.'
ws['B15'] = 'Example'; ex(ws['B15'])
ws['C15'] = 'Grey italic cells show the expected format. They are not counted.'
section(ws, 'B17', 'The 5-Why rules')
rules = ['State the problem with facts and a number: what, where, when, how much.',
         'Ask "why?" about the last answer, not the first. It usually takes three to five whys.',
         'Look for a process cause (no checklist, no standard, no owner), not a person to blame.',
         'Test the root cause: if you fix it, would the problem stop, or come back much less often?',
         'Example: Line stops 40 minutes a day → runs out of cut glass → cutting runs large batches by thickness → schedule set once a day → no one owns matching cutting to the line.']
for i, t in enumerate(rules):
    c = ws.cell(row=18 + i, column=3, value=t); c.alignment = WRAP; ws.cell(row=18 + i, column=2, value=i + 1).font = font(bold=True)
    if i == 4: c.font = font(italic=True, color=MUTED); ws.row_dimensions[18 + i].height = 28
section(ws, 'B24', 'Half-day team session (suggested)')
agenda = [('0:00 – 0:45', 'OEE: pull one ordinary day from the shift log for each line.'),
          ('0:45 – 2:00', 'Waste walk: two people per area, 20 minutes each, then score together.'),
          ('2:00 – 3:15', '5-Why on the top two or three problems, at the place where they happen.'),
          ('3:15 – 4:00', 'Actions, owners and dates; set up the tracker and the daily huddle.')]
for i, (t, d) in enumerate(agenda):
    ws.cell(row=25 + i, column=2, value=t).font = font(bold=True)
    ws.cell(row=25 + i, column=3, value=d).alignment = WRAP

# ------------------------------------------------------------------ 1 Start
ST = '1 Start'
ws = sheet(ST, {'A': 4, 'B': 62, 'C': 40}, '1 · Start here', 'These details appear on your improvement plan and set how improvements are valued.')
fields = [('Business name', None), ('Industry', None), ('Employees', None),
          ('How should an improvement be valued?', 'Sell the extra output'), ('Production days a year', 240), ('Target OEE (%), optional', None)]
for i, (l, v) in enumerate(fields):
    r = 4 + i
    ws.cell(row=r, column=2, value=l).font = font(bold=True)
    c = ws.cell(row=r, column=3, value=v); inp(c, center=i >= 4)
dv_list(ws, INDS, 'C5'); dv_list(ws, ['1–9', '10–49', '50–99', '100–499'], 'C6')
dv_list(ws, ['Sell the extra output', 'Demand is fixed'], 'C7')
dvd = DataValidation(type='whole', operator='between', formula1='1', formula2='366', allow_blank=True); dvd.error = 'Enter 1 to 366 days.'; dvd.showErrorMessage = True; ws.add_data_validation(dvd); dvd.add('C8')
dvt = DataValidation(type='decimal', operator='between', formula1='1', formula2='99', allow_blank=True); dvt.error = 'Enter a target OEE from 1 to 99 (type 80, not 80%).'; dvt.prompt = 'Type the number only, e.g. 80'; dvt.showInputMessage = True; dvt.showErrorMessage = True; ws.add_data_validation(dvt); dvt.add('C9')
note(ws, 'B11', 'Sell the extra output: value = extra good units a day at the target × contribution margin per unit × production days. '
     'Demand is fixed: value = line hours freed a day × the cost that stops when the line stops (overtime or temp labour, energy, consumables; not fixed overhead) × production days. It counts only if you actually cut overtime, a shift or running costs.', 30)
note(ws, 'B12', 'Target OEE left blank: today\'s OEE + 10 points, up to 85%. Production days left blank: 240.', 18)
ws.merge_cells('B11:C11'); ws.merge_cells('B12:C12')
MODE = f"'{ST}'!$C$7"; DAYS = f"IF(ISNUMBER('{ST}'!$C$8),'{ST}'!$C$8,240)"; TGT = f"'{ST}'!$C$9"

# ------------------------------------------------------------------ 2 OEE
OE = '2 OEE'
ws = sheet(OE, {'A': 4, 'B': 46, 'C': 20, 'D': 20, 'E': 20, 'F': 4, 'G': 20}, '2 · OEE', 'One ordinary day for each machine or line. OEE = availability × performance × quality.')
hdr(ws, 4, ['', 'Line 1', 'Line 2', 'Line 3'], start=2); ws['G4'] = 'Example'; ws['G4'].font = font(bold=True, color='FFFFFF'); ws['G4'].fill = fill(MUTED); ws['G4'].alignment = CENTER
rows_in = [('Machine or line name', 'Packaging line'), ('Planned production time (hours a day)', 15), ('Unplanned downtime (hours a day)', 2.25),
           ('Ideal rate (units an hour)', 2000), ('Total units made (a day)', 22950), ('Rejected or reworked units (a day)', 918),
           ('Contribution margin ($ per good unit), if you sell more', 0.5), ('Cost that stops when the line stops ($ an hour), if demand is fixed: overtime or temp labour, energy, consumables; not fixed overhead', 400)]
for i, (l, e) in enumerate(rows_in):
    r = 5 + i
    out(ws.cell(row=r, column=2, value=l))
    for col in 'CDE': inp(ws[f'{col}{r}'], center=True)
    ex(ws[f'G{r}'], center=True); ws[f'G{r}'] = e
    if r in (8, 9, 10): ws[f'G{r}'].number_format = '#,##0'
ws.row_dimensions[11].height = 28; ws.row_dimensions[12].height = 42
for col in 'CDEG':
    ws[f'{col}11'].number_format = '$#,##0.00'; ws[f'{col}12'].number_format = '$#,##0'
dvp = DataValidation(type='decimal', operator='between', formula1='0', formula2='24', allow_blank=True); dvp.error = 'Enter hours from 0 to 24.'; dvp.showErrorMessage = True; ws.add_data_validation(dvp); dvp.add('C6:E7')
dvq = DataValidation(type='decimal', operator='between', formula1='0', formula2='10000000', allow_blank=True); dvq.error = 'Enter a number of 0 or more.'; dvq.showErrorMessage = True; ws.add_data_validation(dvq); dvq.add('C8:E12')
section(ws, 'B14', 'Results')
res = ['Check', 'Run time (hours)', 'Availability', 'Performance', 'Quality', 'OEE', 'Good output (hours)', 'Downtime (hours)', 'Speed loss (hours)', 'Quality loss (hours)',
       'Biggest loss', 'Target OEE', 'Extra good units a day at target', 'Line hours freed a day at target', 'Estimated value a year at target ($)']
R = {n: 15 + i for i, n in enumerate(res)}
for n, r in R.items(): out(ws.cell(row=r, column=2, value=n), bold=n in ('OEE', 'Estimated value a year at target ($)'))
for col in 'CDEG':
    c = lambda n: f'{col}{R[n]}'
    ok = f'{col}${R["Check"]}="OK"'
    ws[c('Check')] = (f'=IF(COUNTA({col}6:{col}10)=0,"",IF(COUNT({col}6:{col}10)<5,"Fill in all five numbers (as numbers)",IF({col}6<=0,"Planned time must be more than 0",'
                      f'IF({col}7>={col}6,"Downtime must be less than planned time",IF({col}8<=0,"Ideal rate must be more than 0",IF({col}9<=0,"Total units must be more than 0",'
                      f'IF({col}10>{col}9,"Rejects cannot be more than total units","OK")))))))')
    ws[c('Run time (hours)')] = f'=IF({ok},{col}6-{col}7,"")'
    ws[c('Availability')] = f'=IF({ok},{c("Run time (hours)")}/{col}6,"")'
    ws[c('Performance')] = f'=IF({ok},MIN(1,{col}9/({col}8*{c("Run time (hours)")})),"")'
    ws[c('Quality')] = f'=IF({ok},({col}9-{col}10)/{col}9,"")'
    ws[c('OEE')] = f'=IF({ok},{c("Availability")}*{c("Performance")}*{c("Quality")},"")'
    ws[c('Good output (hours)')] = f'=IF({ok},({col}9-{col}10)/{col}8,"")'
    ws[c('Downtime (hours)')] = f'=IF({ok},{col}7,"")'
    ws[c('Speed loss (hours)')] = f'=IF({ok},MAX(0,{c("Run time (hours)")}-{col}9/{col}8),"")'
    ws[c('Quality loss (hours)')] = f'=IF({ok},{col}10/{col}8,"")'
    d, s, q = c('Downtime (hours)'), c('Speed loss (hours)'), c('Quality loss (hours)')
    ws[c('Biggest loss')] = f'=IF({ok},IF(AND({d}>={s},{d}>={q}),"Downtime",IF({s}>={q},"Speed","Quality")),"")'
    O = c('OEE'); T = c('Target OEE')
    ws[T] = f'=IF({ok},IF(ISNUMBER({TGT}),{TGT}/100,MAX({O},MIN(0.85,{O}+0.1))),"")'
    ws[c('Extra good units a day at target')] = f'=IF(AND({ok},{MODE}<>"Demand is fixed"),{col}6*{col}8*MAX(0,{T}-{O}),"")'
    ws[c('Line hours freed a day at target')] = f'=IF(AND({ok},{MODE}="Demand is fixed"),IF({O}>0,MAX(0,{col}6*(1-{O}/{T})),0),"")'
    X, H = c('Extra good units a day at target'), c('Line hours freed a day at target')
    ws[c('Estimated value a year at target ($)')] = (f'=IF({ok},IF({T}-{O}<=0.0005,"At target",IF({MODE}="Demand is fixed",IF(ISNUMBER({col}12),{H}*{DAYS}*{col}12,"Enter the cost that stops"),'
                                                   f'IF(ISNUMBER({col}11),{X}*{DAYS}*{col}11,"Enter the margin"))),"")')
    for n, r in R.items():
        cell = ws[f'{col}{r}']
        if col == 'G': ex(cell, center=True)
        else: out(cell, center=True, bold=n in ('OEE', 'Estimated value a year at target ($)'))
        if n in ('Availability', 'Performance', 'Quality', 'OEE', 'Target OEE'): cell.number_format = '0.0%'
        elif 'hours' in n.lower(): cell.number_format = '0.00'
        elif n.startswith('Extra'): cell.number_format = '#,##0'
        elif n.startswith('Estimated'): cell.number_format = '$#,##0'
ws.row_dimensions[R['Check']].height = 30
TOT = R['Estimated value a year at target ($)'] + 1
out(ws.cell(row=TOT, column=2, value='All lines at target ($ a year)'), bold=True)
ws[f'C{TOT}'] = (f'=IF(COUNTIF(C{R["Check"]}:E{R["Check"]},"OK")<2,"",IF(COUNTIF(C{TOT - 1}:E{TOT - 1},"At target")=COUNTIF(C{R["Check"]}:E{R["Check"]},"OK"),"All at target",IF(COUNT(C{TOT - 1}:E{TOT - 1})+COUNTIF(C{TOT - 1}:E{TOT - 1},"At target")=COUNTIF(C{R["Check"]}:E{R["Check"]},"OK"),SUM(C{TOT - 1}:E{TOT - 1}),"Enter the margin or cost for every line")))'); out(ws[f'C{TOT}'], center=True, bold=True); ws[f'C{TOT}'].number_format = '$#,##0'
CHK = TOT + 1
out(ws.cell(row=CHK, column=2, value='Performance check'))
for col in 'CDE':
    ws[f'{col}{CHK}'] = f'=IF({col}${R["Check"]}="OK",IF({col}9/({col}8*{col}{R["Run time (hours)"]})>1.0005,"Total units are more than the ideal rate allows: check the ideal rate. 100% used.",""),"")'
    out(ws[f'{col}{CHK}']); ws[f'{col}{CHK}'].font = font(size=9, color='9A2B17')
ws.row_dimensions[CHK].height = 40
for col in 'CDE':
    ws.conditional_formatting.add(f'{col}{R["Check"]}', FormulaRule(formula=[f'AND({col}{R["Check"]}<>"",{col}{R["Check"]}<>"OK")'], font=Font(name=F, color='9A2B17', bold=True), fill=fill('FBE1DC')))
    ws.conditional_formatting.add(f'{col}{R["OEE"]}', FormulaRule(formula=[f'ISNUMBER({col}{R["OEE"]})'], fill=fill('E6EEF8')))
note(ws, f'B{CHK + 2}', 'Benchmarks: 85% is often quoted as world class for discrete manufacturing, and small plants often find 40 to 60% when they first measure. '
     'Compare a line with itself over time, not with other plants. The example column is the packaging line from chmltech.com/post/what-oee-really-measures.', 42)
ws.merge_cells(f'B{CHK + 2}:G{CHK + 2}')
ws.freeze_panes = 'C5'

# ------------------------------------------------------------------ 3 Waste walk
WW = '3 Waste walk'
ws = sheet(WW, {'A': 4, 'B': 20, 'C': 52, 'D': 13, 'E': 13, 'F': 13, 'G': 13, 'H': 9, 'I': 34, 'J': 44, 'K': 6},
           '3 · Waste walk', 'Score each waste in each area: 0 none, 1 some, 2 often, 3 every day. Name your areas in row 5.')
hdr(ws, 4, ['Waste', 'What to look for', 'Area 1', 'Area 2', 'Area 3', 'Area 4', 'Total', 'Example you saw', 'First countermeasure'], start=2)
ws['K4'] = 'key'; ws['K4'].font = font(size=8, color=MUTED)
out(ws['B5'], bold=True); ws['B5'] = 'Area names →'; out(ws['C5']); ws['C5'] = 'Type the name of each area you walked'
for col, v in zip('DEFG', ['Production', 'Warehouse and shipping', 'Office', None]):
    ws[f'{col}5'] = v; inp(ws[f'{col}5'], center=True)
ws.row_dimensions[5].height = 30
W0 = 6
for i, (n, look, cm) in enumerate(WASTES):
    r = W0 + i
    out(ws.cell(row=r, column=2, value=n), bold=True); out(ws.cell(row=r, column=3, value=look)); ws.row_dimensions[r].height = 42
    for col in 'DEFG': inp(ws[f'{col}{r}'], center=True)
    ws[f'H{r}'] = f'=SUM(D{r}:G{r})'; out(ws[f'H{r}'], center=True, bold=True)
    inp(ws[f'I{r}']); out(ws.cell(row=r, column=10, value=cm))
    ws[f'K{r}'] = f'=IF(H{r}>0,H{r}+({len(WASTES)}-{i})/100,"")'; ws[f'K{r}'].font = font(size=8, color=MUTED); ws[f'K{r}'].number_format = '0.00'
W1 = W0 + len(WASTES) - 1
dvw = DataValidation(type='whole', operator='between', formula1='0', formula2='3', allow_blank=True); dvw.error = 'Score 0 none, 1 some, 2 often or 3 every day.'; dvw.errorTitle = 'Score 0 to 3'
dvw.prompt = '0 none · 1 some · 2 often · 3 every day'; dvw.showInputMessage = True; dvw.showErrorMessage = True; ws.add_data_validation(dvw); dvw.add(f'D{W0}:G{W1}')
for v, colr in ((1, 'FFF6E0'), (2, 'FCE3C6'), (3, 'F7C9BF')):
    ws.conditional_formatting.add(f'D{W0}:G{W1}', CellIsRule(operator='equal', formula=[str(v)], fill=fill(colr)))
AT = W1 + 1
out(ws.cell(row=AT, column=2, value='Area total'), bold=True); out(ws.cell(row=AT, column=3))
for col in 'DEFGH': ws[f'{col}{AT}'] = f'=SUM({col}{W0}:{col}{W1})'; out(ws[f'{col}{AT}'], center=True, bold=True)
note(ws, f'I{W0 - 1}', 'Example: "Glass line waits for cut glass most mornings"')
section(ws, f'B{AT + 2}', 'Your top three wastes')
hdr(ws, AT + 3, ['#', 'Waste', 'Score'], start=2); hdr(ws, AT + 3, ['Example you saw', 'First countermeasure'], start=9)
TOPW = []
for k in range(3):
    r = AT + 4 + k
    key = f'IFERROR(LARGE($K${W0}:$K${W1},{k + 1}),"")'
    pos = f'MATCH(LARGE($K${W0}:$K${W1},{k + 1}),$K${W0}:$K${W1},0)'
    out(ws.cell(row=r, column=2, value=k + 1), center=True)
    ws[f'C{r}'] = f'=IF({key}="","",INDEX($B${W0}:$B${W1},{pos}))'
    ws[f'D{r}'] = f'=IF({key}="","",INDEX($H${W0}:$H${W1},{pos}))'
    ws[f'I{r}'] = f'=IF({key}="","",INDEX($I${W0}:$I${W1},{pos})&"")'
    ws[f'J{r}'] = f'=IF({key}="","",INDEX($J${W0}:$J${W1},{pos}))'
    for col in 'CDIJ': out(ws[f'{col}{r}'], center=col == 'D', bold=col == 'C')
    ws.row_dimensions[r].height = 30
    TOPW.append(r)
r = TOPW[-1] + 1
ws[f'B{r}'] = 'Scored "every day" (3):'; ws[f'B{r}'].font = font(bold=True)
ws[f'C{r}'] = f'=COUNTIF(D{W0}:G{W1},3)&IF(COUNTIF(D{W0}:G{W1},3)=1," cell"," cells")&" (shaded red above)"'; ws[f'C{r}'].font = font()
ws.freeze_panes = 'D6'
ws.column_dimensions['K'].hidden = True

# ------------------------------------------------------------------ 4 Five Whys
FW = '4 Five Whys'
ws = sheet(FW, {'A': 4, 'B': 32, 'C': 90, 'D': 30}, '4 · Five Whys', 'Up to three problems. Start from the biggest OEE loss on 2 OEE or a top waste on 3 Waste walk.')
LABELS = ['Problem statement (what happens, with a number)', 'Where and when', 'Impact', 'Why 1?', 'Why 2?', 'Why 3?', 'Why 4?', 'Why 5?', 'Root cause (the last why)',
          'If you fix it, would the problem stop?', 'Action', 'Owner', 'Due', 'How we will know it worked']
BLOCK = len(LABELS) + 2
P = []
hint = f"Suggested from your numbers: biggest loss on Line 1 is "
for k in range(3):
    top = 4 + k * BLOCK
    section(ws, f'B{top}', f'Problem {k + 1}')
    rr = {}
    for i, l in enumerate(LABELS):
        r = top + 1 + i; rr[l] = r
        out(ws.cell(row=r, column=2, value=l), bold=i in (0, 8))
        if l.startswith('Root cause'):
            w = [f'C{top + 4 + j}' for j in range(5)]
            ws[f'C{r}'] = f'=IF(TRIM({w[4]})<>"",TRIM({w[4]}),IF(TRIM({w[3]})<>"",TRIM({w[3]}),IF(TRIM({w[2]})<>"",TRIM({w[2]}),IF(TRIM({w[1]})<>"",TRIM({w[1]}),IF(TRIM({w[0]})<>"",TRIM({w[0]}),"")))))'
            ws[f'D{r}'] = f'=IF(AND(C{r}<>"",TRIM({w[2]}&{w[3]}&{w[4]})=""),"Two whys is often too few; try asking again.","")'; ws[f'D{r}'].font = font(size=9, italic=True, color='9A2B17')
            out(ws[f'C{r}'], bold=True); ws[f'C{r}'].fill = fill('E3F1D0')
        else:
            inp(ws[f'C{r}'])
            if l == 'Due': ws[f'C{r}'].number_format = '@'
        ws.row_dimensions[r].height = 30 if i == 0 else 20
    dv_list(ws, ['Yes', 'No'], f'C{rr["If you fix it, would the problem stop?"]}')
    ws.conditional_formatting.add(f'C{rr["If you fix it, would the problem stop?"]}', CellIsRule(operator='equal', formula=['"No"'], fill=fill('FBE1DC')))
    P.append(rr)
note(ws, f'B{4 + 3 * BLOCK}', 'Look for a process cause (no standard, no check, no owner), not a person to blame. If fixing the root cause would not stop the problem, keep asking why. See How to use for a worked example.', 30)
ws.merge_cells(f'B{4 + 3 * BLOCK}:D{4 + 3 * BLOCK}')
for k in (1, 2): ws.row_breaks.append(Break(id=4 + k * BLOCK - 1))

# ------------------------------------------------------------------ 5 Improvement plan
PL = '5 Improvement plan'
ws = sheet(PL, {'A': 4, 'B': 30, 'C': 34, 'D': 30, 'E': 18, 'F': 14, 'G': 30}, '5 · Improvement plan', 'Everything on one page, pulled from the other tabs. Print it for the team board.')
ws['B3'] = f"=IF(TRIM('{ST}'!C4)=\"\",\"Your business\",'{ST}'!C4)&IF('{ST}'!C5<>\"\",\" · \"&'{ST}'!C5,\"\")"; ws['B3'].font = font(size=12, bold=True, color=NAVY); ws.merge_cells('B3:G3')
section(ws, 'B5', 'OEE')
hdr(ws, 6, ['Line', 'OEE (A × P × Q)', 'Biggest loss (hours a day)', 'Target OEE', 'Value a year'], start=2)
for k, col in enumerate('CDE'):
    r = 7 + k; ok = f"'{OE}'!{col}${R['Check']}=\"OK\""
    ws[f'B{r}'] = f"=IF({ok},IF('{OE}'!{col}5<>\"\",'{OE}'!{col}5,\"Line {k + 1}\"),\"\")"
    ws[f'C{r}'] = (f"=IF({ok},TEXT('{OE}'!{col}{R['OEE']},\"0.0%\")&\"  (\"&TEXT('{OE}'!{col}{R['Availability']},\"0%\")&\" × \"&TEXT('{OE}'!{col}{R['Performance']},\"0%\")&\" × \"&TEXT('{OE}'!{col}{R['Quality']},\"0%\")&\")\",\"\")")
    bl = f"'{OE}'!{col}{R['Biggest loss']}"
    ws[f'D{r}'] = (f"=IF({ok},{bl}&\" (\"&TEXT(IF({bl}=\"Downtime\",'{OE}'!{col}{R['Downtime (hours)']},IF({bl}=\"Speed\",'{OE}'!{col}{R['Speed loss (hours)']},'{OE}'!{col}{R['Quality loss (hours)']})),\"0.00\")&\" h)\",\"\")")
    at = f"'{OE}'!{col}{R['Target OEE']}-'{OE}'!{col}{R['OEE']}<=0.0005"
    ws[f'E{r}'] = f"=IF({ok},IF({at},\"At target\",'{OE}'!{col}{R['Target OEE']}),\"\")"; ws[f'E{r}'].number_format = '0.0%'
    ws[f'F{r}'] = f"=IF({ok},IF({at},\"At target\",'{OE}'!{col}{R['Estimated value a year at target ($)']}),\"\")"; ws[f'F{r}'].number_format = '$#,##0'
    for c_ in 'BCDEF': out(ws[f'{c_}{r}'], center=c_ in 'EF')
ws['B10'] = "=IF(COUNTIF('" + OE + "'!C" + str(R['Check']) + ":E" + str(R['Check']) + ",\"OK\")=0,\"OEE not used.\",\"\")"; ws['B10'].font = font(italic=True, color=MUTED)
ws['E10'] = 'All lines'; ws['E10'].font = font(bold=True); ws['E10'].alignment = Alignment(horizontal='right')
ws['F10'] = f"='{OE}'!C{TOT}"; ws['F10'].number_format = '$#,##0'; out(ws['F10'], center=True, bold=True)
section(ws, 'B12', 'Top wastes')
hdr(ws, 13, ['Waste (score)', 'Example you saw', 'First countermeasure'], start=2); ws.merge_cells('D13:G13')
for k in range(3):
    r = 14 + k; s = TOPW[k]
    ws[f'B{r}'] = f"=IF('{WW}'!C{s}=\"\",IF({k}=0,\"No waste scored yet.\",\"\"),'{WW}'!C{s}&\" (\"&'{WW}'!D{s}&\")\")"
    ws[f'C{r}'] = f"='{WW}'!I{s}"
    ws[f'D{r}'] = f"='{WW}'!J{s}"; ws.merge_cells(f'D{r}:G{r}')
    for c_ in 'BCD': out(ws[f'{c_}{r}'])
    ws.row_dimensions[r].height = 30
section(ws, 'B18', 'Root causes and actions')
hdr(ws, 19, ['Problem', 'Root cause', 'Action', 'Owner', 'Due', 'Measure'], start=2)
for k in range(3):
    r = 20 + k; p = P[k]
    has = f"TRIM('{FW}'!C{p[LABELS[0]]}&'{FW}'!C{p['Action']})<>\"\""
    ws[f'B{r}'] = f"=IF({has},IF(TRIM('{FW}'!C{p[LABELS[0]]})<>\"\",TRIM('{FW}'!C{p[LABELS[0]]}),\"(no problem statement)\"),IF({k}=0,\"No 5-Why problems yet.\",\"\"))"
    ws[f'C{r}'] = f"=IF({has},IF('{FW}'!C{p['Root cause (the last why)']}<>\"\",'{FW}'!C{p['Root cause (the last why)']},\"not found yet\")&IF('{FW}'!C{p['If you fix it, would the problem stop?']}=\"No\",\"  (CHECK: keep asking why)\",\"\"),\"\")"
    for c_, lab in zip('DEFG', ['Action', 'Owner', 'Due', 'How we will know it worked']):
        src_ = f"'{FW}'!C{p[lab]}"
        val_ = f'IF(ISNUMBER({src_}),TEXT({src_},"d mmmm yyyy"),TRIM({src_}&""))' if lab == 'Due' else f'TRIM({src_}&"")'
        ws[f'{c_}{r}'] = f'=IF({has},IF({val_}<>"",{val_},"to be set"),"")'
    for c_ in 'BCDEFG': out(ws[f'{c_}{r}'])
    ws.row_dimensions[r].height = 44
section(ws, 'B24', 'The next 90 days')
nd = [('Days 1–30, fix', "Start the actions above. Hold a 10-minute daily huddle at a board that shows yesterday's OEE or waste count."),
      ('Days 31–60, hold the gain', 'Write the new way as standard work, run 5S where motion or searching scored high, and train the team.'),
      ('Days 61–90, check', 'Measure OEE again for the same day type, repeat the waste walk, and pick the next problem.')]
for i, (a, b) in enumerate(nd):
    r = 25 + i; ws[f'B{r}'] = a; ws[f'B{r}'].font = font(bold=True); ws[f'B{r}'].alignment = WRAP; ws[f'C{r}'] = b; ws.merge_cells(f'C{r}:G{r}'); ws[f'C{r}'].alignment = WRAP; ws.row_dimensions[r].height = 28
note(ws, 'B29', 'Made with the Chmltech Operations Excellence Toolkit · chmltech.com/operations-excellence-toolkit · A planning aid; dollar values are estimates from your numbers.')
ws.merge_cells('B29:G29')
ws.page_setup.fitToHeight = 1

# ------------------------------------------------------------------ 6 Tracker
TR = '6 Tracker'
ws = sheet(TR, {'A': 8, 'B': 14, 'C': 14, 'D': 14, 'E': 16, 'F': 16, 'G': 16, 'H': 40}, '6 · Tracker', 'Each week: OEE for the same day type on each line (as a %) and the status of each action.')
hdr(ws, 4, ['Week', 'OEE line 1', 'OEE line 2', 'OEE line 3', 'Action 1', 'Action 2', 'Action 3', 'Notes'])
out(ws['A5'], center=True); ws['A5'] = 'Start'
for k, col in enumerate('BCD'):
    src = 'CDE'[k]
    ws[f'{col}5'] = f"=IF('{OE}'!{src}${R['Check']}=\"OK\",'{OE}'!{src}{R['OEE']},\"\")"; out(ws[f'{col}5'], center=True); ws[f'{col}5'].number_format = '0.0%'
for k, col in enumerate('EFG'):
    ws[f'{col}5'] = f"=IF('{FW}'!C{P[k]['Action']}<>\"\",LEFT('{FW}'!C{P[k]['Action']},40),\"\")"; out(ws[f'{col}5']); ws[f'{col}5'].font = font(size=8)
ws.row_dimensions[5].height = 40
for w in range(12):
    r = 6 + w
    out(ws.cell(row=r, column=1, value=w + 1), center=True)
    for col in 'BCD': inp(ws[f'{col}{r}'], center=True); ws[f'{col}{r}'].number_format = '0.0%'
    for col in 'EFG': inp(ws[f'{col}{r}'], center=True)
    inp(ws[f'H{r}'])
dvo = DataValidation(type='decimal', operator='between', formula1='0', formula2='1', allow_blank=True); dvo.error = 'Enter OEE as a percentage, e.g. 68%.'; dvo.showErrorMessage = True
dvo.prompt = 'Type it as a percentage, e.g. 68%'; dvo.showInputMessage = True; ws.add_data_validation(dvo); dvo.add('B6:D17')
dv_list(ws, ['Not started', 'On track', 'At risk', 'Off track', 'Done'], 'E6:G17')
for rng in ('E6:G17',):
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"On track"'], fill=fill('E3F1D0')))
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"Done"'], fill=fill('C8E3A6')))
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"At risk"'], fill=fill('FFF0C2')))
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"Off track"'], fill=fill('FBE1DC')))
note(ws, 'A19', 'Example: week 4 · 68.5% · 76.0% · — · On track · Done · At risk · "Glass buffer rack in use from Tuesday"')
ws.merge_cells('A19:H19')
ch = LineChart(); ch.title = 'Weekly OEE'; ch.height = 7.5; ch.width = 18
ch.y_axis.title = 'OEE'; ch.x_axis.title = 'Week'; ch.y_axis.number_format = '0%'; ch.y_axis.scaling.min = 0; ch.y_axis.scaling.max = 1
from openpyxl.chart import Series
from openpyxl.chart.series import SeriesLabel
from openpyxl.chart.data_source import StrRef
cats = Reference(ws, min_col=1, min_row=6, max_row=17)
for ci in (2, 3, 4):
    se = Series(Reference(ws, min_col=ci, min_row=6, max_row=17)); se.tx = SeriesLabel(strRef=StrRef(f"'{TR}'!${'ABCD'[ci - 1]}$4")); ch.series.append(se)
ch.set_categories(cats)
ch.roundedCorners = False; ch.legend.overlay = False; ch.title.overlay = False; ch.x_axis.title.overlay = False; ch.y_axis.title.overlay = False
ch.x_axis.delete = False; ch.y_axis.delete = False
for s in ch.series: s.smooth = False
ws.add_chart(ch, 'A21')
ws.freeze_panes = 'B6'

for name in ('How to use', '1 Start', '2 OEE', '3 Waste walk', '6 Tracker'):
    wb[name].page_setup.fitToHeight = 1
wb[FW].page_setup.orientation = 'portrait'
for w in wb.worksheets:
    if w.title == 'Cover': continue
    w.protection.sheet = True
    w.protection.formatColumns = False; w.protection.formatRows = False; w.protection.formatCells = False
    w.protection.selectLockedCells = False; w.protection.selectUnlockedCells = False
wb.properties.title = 'Chmltech Operations Excellence Toolkit'; wb.properties.creator = 'Chmltech Ltd.'
wb.save(OUT); print('saved', OUT)
