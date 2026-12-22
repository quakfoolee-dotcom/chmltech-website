from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.drawing.image import Image as XLImage
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule, DataBarRule
from openpyxl.comments import Comment
from openpyxl.styles import Protection
from openpyxl.worksheet.hyperlink import Hyperlink

LOGO = '/home/claude/quakfoolee-dotcom/chmltech-website/assets/img/chmltech-logo.png'
OUT = '/mnt/user-data/outputs/Chmltech_Business_Strategy_Toolkit_V4.xlsx'
VER = 'V4 · December 2026'

NAVY, BLUE, GREEN, GDK = '0B2A5A', '0B6FA4', '8DC63F', '4D7F12'
PAPER, LINE, INPUT, MUTED = 'F6F5F1', 'D9D5CA', 'FFF7D6', '5A6475'
F = 'Arial'

def font(**k):
    k.setdefault('name', F); k.setdefault('size', 10); return Font(**k)
def fill(c): return PatternFill('solid', start_color=c, end_color=c)
thin = Side(style='thin', color=LINE)
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical='top')
CENTER = Alignment(horizontal='center', vertical='center', wrap_text=True)

wb = Workbook()

def sheet(name, widths, title, sub):
    ws = wb.create_sheet(name)
    ws.sheet_view.showGridLines = False
    for col, w in widths.items(): ws.column_dimensions[col].width = w
    last = max(widths)
    ws.merge_cells(f'A1:{last}1'); ws.merge_cells(f'A2:{last}2')
    ws['A1'] = title; ws['A1'].font = font(size=16, bold=True, color='FFFFFF'); ws['A1'].fill = fill(NAVY)
    ws['A1'].alignment = Alignment(vertical='center', indent=1)
    ws.row_dimensions[1].height = 34
    ws['A2'] = sub; ws['A2'].font = font(size=10, color='FFFFFF'); ws['A2'].fill = fill(NAVY)
    ws['A2'].alignment = Alignment(vertical='center', indent=1, wrap_text=True)
    ws.row_dimensions[2].height = 30
    ws.oddFooter.left.text = 'Chmltech Business Strategy Toolkit · chmltech.com/business-strategy-toolkit'
    ws.oddFooter.right.text = 'Page &P of &N'
    ws.oddFooter.left.size = ws.oddFooter.right.size = 8
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    return ws

def hdr(ws, row, labels, start=1):
    for i, l in enumerate(labels):
        c = ws.cell(row=row, column=start + i, value=l)
        c.font = font(bold=True, color='FFFFFF'); c.fill = fill(BLUE); c.alignment = CENTER; c.border = BOX
    ws.row_dimensions[row].height = 30

def inp(c, center=False):
    c.fill = fill(INPUT); c.font = font(color='0000FF'); c.border = BOX; c.protection = Protection(locked=False)
    c.alignment = CENTER if center else WRAP

def out(c, center=False, bold=False):
    c.font = font(bold=bold); c.border = BOX; c.alignment = CENTER if center else WRAP

def section(ws, ref, text, color=NAVY):
    ws[ref] = text; ws[ref].font = font(size=12, bold=True, color=color)

def dv_list(ws, items, rng, prompt=None):
    dv = DataValidation(type='list', formula1='"' + ','.join(items) + '"', allow_blank=True)
    if prompt: dv.prompt = prompt; dv.showInputMessage = True
    dv.error = 'Please pick a value from the list.'; dv.errorTitle = 'Not on the list'; dv.showErrorMessage = True
    ws.add_data_validation(dv); dv.add(rng)

def dv_1to(ws, n, rng):
    dv = DataValidation(type='whole', operator='between', formula1='1', formula2=str(n), allow_blank=True)
    dv.error = f'Enter a whole number from 1 to {n}.'; dv.showErrorMessage = True
    ws.add_data_validation(dv); dv.add(rng)

# ------------------------------------------------------------------ Cover
ws = wb.active; ws.title = 'Cover'; ws.sheet_view.showGridLines = False
for col, w in {'A': 4, 'B': 30, 'C': 70}.items(): ws.column_dimensions[col].width = w
img = XLImage(LOGO); img.width, img.height = 130, 94; ws.add_image(img, 'B2')
ws.row_dimensions[8].height = 8
ws['B9'] = 'CHMLTECH  |  SME TOOLKIT'; ws['B9'].font = font(size=10, bold=True, color=GDK)
ws['B10'] = 'Business Strategy Toolkit'; ws['B10'].font = font(size=26, bold=True, color=NAVY)
ws['B11'] = 'Know where you stand. Choose where to compete.'; ws['B11'].font = font(size=13, color=BLUE)
ws['B13'] = ('A planning workbook for owners and managers of Canadian small and medium-sized businesses: scan the forces '
             'changing your market, map your strengths and weaknesses, turn them into strategy options, and run three '
             'priorities through the year.')
ws.merge_cells('B13:C13'); ws['B13'].alignment = WRAP; ws['B13'].font = font(size=11); ws.row_dimensions[13].height = 48
ws['B15'] = 'Contents'; ws['B15'].font = font(size=12, bold=True, color=NAVY)
contents = [('How to use', 'Steps, the colour legend and a half-day planning agenda'),
            ('1 Business', 'Your business basics and three-year goal'),
            ('2 PESTLE', 'Rate 19 Canadian forces (and your own); top five ranked for you'),
            ('3 Five Forces', 'Optional: how much pressure your market puts on prices and profits'),
            ('4 Competitors', 'Optional: score yourself against up to four competitors'),
            ('5 SWOT', 'Strengths, weaknesses, opportunities and threats, pulled from the earlier tabs'),
            ('6 TOWS', 'Turn your SWOT into strategy options; rate value and effort; pick three'),
            ('7 Strategy on a Page', 'Your one-page strategy, ready to print'),
            ('8 Quarterly review', 'Track your three priorities through the year')]
for i, (s, d) in enumerate(contents):
    r = 16 + i
    c = ws.cell(row=r, column=2, value=s); c.hyperlink = Hyperlink(ref=c.coordinate, location=f"'{s}'!A1"); c.font = font(size=11, color=BLUE, underline='single')
    ws.cell(row=r, column=3, value=d).font = font(size=11)
ws['B26'] = 'Also online'; ws['B26'].font = font(size=12, bold=True, color=NAVY)
ws['B27'] = 'Interactive version, free: chmltech.com/business-strategy-toolkit'
ws['B27'].hyperlink = 'https://www.chmltech.com/business-strategy-toolkit'; ws['B27'].font = font(size=11, color=BLUE, underline='single')
ws['B29'] = ('This workbook is a planning aid. It is not financial, legal or tax advice. The suggested forces are general and '
             'were written in December 2026; check what applies to your business.')
ws.merge_cells('B29:C29'); ws['B29'].alignment = WRAP; ws['B29'].font = font(size=9, italic=True, color=MUTED); ws.row_dimensions[29].height = 30
ws.page_setup.orientation = 'portrait'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 1
ws.sheet_properties.pageSetUpPr.fitToPage = True
ws['B31'] = f'© 2026 Chmltech Ltd. · Vancouver, BC · info@chmltech.com · {VER}'; ws['B31'].font = font(size=9, color=MUTED)

# ------------------------------------------------------------------ How to use
ws = sheet('How to use', {'A': 4, 'B': 26, 'C': 90}, 'How to use this workbook', 'Work through the tabs in order. Each tab feeds the next, so you only type things once.')
steps = [('1 Business', 'Enter your business basics and where you want to be in three years.'),
         ('2 PESTLE', 'Mark each force Yes if it matters to you, rate impact and likelihood from 1 (low) to 5 (high), and tag it O (opportunity) or T (threat). Add your own forces in the blank rows.'),
         ('3 Five Forces', 'Optional. Rate 15 statements about your market from 1 to 5. Forces under high pressure become threats; low pressure become opportunities.'),
         ('4 Competitors', 'Optional. Name up to four competitors and score everyone on what customers buy on. Clear gaps on important factors become strengths or weaknesses.'),
         ('5 SWOT', 'Items from the earlier tabs appear automatically in green. Add your own and rate how much each matters (3 = a lot).'),
         ('6 TOWS', 'Your top-rated items are paired into four boxes. Write up to three options per box, rate value and effort, and mark up to three as priorities (Yes).'),
         ('7 Strategy on a Page', 'Check the page, then add a first 90-day action, owner, due date and measure of success for each priority.'),
         ('8 Quarterly review', 'Each quarter, update the status and progress of each priority and note what changed.')]
section(ws, 'B4', 'Steps')
for i, (s, d) in enumerate(steps):
    r = 5 + i
    lb = ws.cell(row=r, column=2, value=s); lb.font = font(bold=True); lb.alignment = WRAP
    c = ws.cell(row=r, column=3, value=d); c.alignment = WRAP; c.font = font()
    ws.row_dimensions[r].height = 30
section(ws, 'B14', 'Colour legend')
ws['B15'] = 'Type here'; inp(ws['B15'])
ws['C15'] = 'Light yellow cells with blue text are yours to fill in. Lists and 1–5 scores have drop-downs.'
ws['B16'] = 'Calculated'; out(ws['B16'])
ws['C16'] = 'White cells are calculated. Green text is pulled from an earlier tab: change it there. Sheets are protected (no password) so formulas are not overwritten by accident.'
ws['C16'].alignment = WRAP; ws.row_dimensions[16].height = 30
ws['B17'] = 'Example'; ws['B17'].font = font(italic=True, color=MUTED); ws['B17'].fill = fill('EEEEEE'); ws['B17'].border = BOX
ws['C17'] = 'Grey italic rows show the expected format. They are not counted.'
section(ws, 'B19', 'Half-day planning session (suggested)')
agenda = [('0:00 – 0:20', 'Read the three-year goal aloud. Agree what success looks like.'),
          ('0:20 – 1:00', 'PESTLE: rate the forces as a group. Argue about the scores, not the list.'),
          ('1:00 – 1:20', 'Five Forces: how much pressure is your market under?'),
          ('1:20 – 1:50', 'Competitors: score yourself honestly. Ask what customers would say.'),
          ('1:50 – 2:00', 'Break'),
          ('2:00 – 2:20', 'SWOT: check what came over, add what is missing.'),
          ('2:20 – 3:10', 'TOWS: write options in each box; rate value and effort; vote on three priorities.'),
          ('3:10 – 3:40', 'Strategy on a Page: first 90-day action, owner and due date for each priority.')]
for i, (t, d) in enumerate(agenda):
    ws.cell(row=20 + i, column=2, value=t).font = font(bold=True)
    ws.cell(row=20 + i, column=3, value=d).alignment = WRAP

# ------------------------------------------------------------------ 1 Business
ws = sheet('1 Business', {'A': 4, 'B': 30, 'C': 70}, '1 · Your business', 'These details appear on your Strategy on a Page.')
fields = [('Business name', ''), ('Industry', ''), ('Province or territory', 'British Columbia'), ('Employees', ''),
          ('Date of this plan', ''), ('Three-year goal', '')]
for i, (l, v) in enumerate(fields):
    r = 4 + i
    ws.cell(row=r, column=2, value=l).font = font(bold=True)
    c = ws.cell(row=r, column=3, value=v or None); inp(c)
ws.row_dimensions[9].height = 60
ws['C8'].number_format = 'mmmm yyyy'
dv_list(ws, ['Manufacturing', 'Distribution and wholesale', 'Construction and trades', 'Professional services', 'Retail and e-commerce', 'Food and beverage', 'Technology', 'Health care', 'Other'], 'C5')
dv_list(ws, ['British Columbia', 'Alberta', 'Saskatchewan', 'Manitoba', 'Ontario', 'Quebec', 'New Brunswick', 'Nova Scotia', 'Prince Edward Island', 'Newfoundland and Labrador', 'Yukon', 'Northwest Territories', 'Nunavut'], 'C6')
dv_list(ws, ['1-9', '10-49', '50-99', '100-499'], 'C7')
ws['B11'] = 'Example goal'; ws['B11'].font = font(italic=True, color=MUTED)
ws['C11'] = 'Grow from $6M to $10M in revenue by 2029, with a quarter of sales from Alberta dealers, while keeping on-time delivery above 95%.'
ws['C11'].font = font(italic=True, color=MUTED); ws['C11'].fill = fill('EEEEEE'); ws['C11'].alignment = WRAP; ws.row_dimensions[11].height = 30
ws['C12'] = 'A good goal has a number, a date and one condition you will not trade away.'; ws['C12'].font = font(size=9, color=MUTED)

# ------------------------------------------------------------------ 2 PESTLE
P = '2 PESTLE'
ws = sheet(P, {'A': 16, 'B': 48, 'C': 10, 'D': 10, 'E': 11, 'F': 9, 'G': 9, 'H': 10, 'I': 8, 'J': 3, 'K': 6, 'L': 44, 'M': 14, 'N': 9, 'O': 8, 'P': 10, 'Q': 10},
           '2 · PESTLE scan: what is changing around you',
           'Mark Yes for the forces that matter, rate impact and likelihood (1 low – 5 high) and tag O or T. Score = impact × likelihood (max 25).')
hdr(ws, 5, ['Category', 'Force', 'Matters? (Yes/No)', 'Impact (1–5)', 'Likelihood (1–5)', 'O or T', 'Score', 'Band', 'Rank'])
ex = ['Example', 'Skilled-trade gaps and an ageing workforce', 'Yes', 5, 4, 'T', 20, 'High', '']
for i, v in enumerate(ex):
    c = ws.cell(row=6, column=1 + i, value=v); c.font = font(italic=True, color=MUTED); c.fill = fill('EEEEEE'); c.border = BOX
    c.alignment = CENTER if i >= 2 else WRAP
CATS = [('Political', ['CUSMA joint review and US tariffs (steel, aluminum, autos, lumber)', 'Interprovincial trade barriers being reduced', 'Federal and provincial support programs for SMEs']),
        ('Economic', ['Bank of Canada interest-rate path and borrowing costs', 'Canadian dollar against the US dollar', 'Input and material cost inflation']),
        ('Social', ['Skilled-trade gaps and an ageing workforce', 'Lower immigration and temporary foreign worker levels', 'Customers shifting to online research and buying', 'Buy-Canadian preference among customers']),
        ('Technological', ['Competitors adopting AI and automation', 'Falling cost of automation and software', 'Ransomware and other cyber threats']),
        ('Legal', ['Privacy law (PIPEDA, Quebec Law 25 and other provincial acts)', 'Changes to employment standards', 'Product, safety or accessibility regulations']),
        ('Environmental', ['Climate disruption (wildfire, flood, heat)', 'Customer and buyer ESG requests', 'Energy costs and industrial carbon pricing'])]
rows = [(c, f) for c, fs in CATS for f in fs] + [(c, None) for c, _ in CATS for _ in range(2)]
R0, R1 = 7, 7 + len(rows) - 1   # 7..36
for i, (cat, force) in enumerate(rows):
    r = R0 + i
    a = ws.cell(row=r, column=1, value=cat)
    if force: out(a); a.font = font(bold=True, color=NAVY)
    else: inp(a); a.font = font(bold=True, color='0000FF')
    b = ws.cell(row=r, column=2, value=force)
    if force: out(b)
    else: inp(b)
    for col in 'CDEF': inp(ws[f'{col}{r}'], center=True)
    ws[f'G{r}'] = f'=IF(AND(TRIM(B{r})<>"",C{r}="Yes",ISNUMBER(D{r}),ISNUMBER(E{r})),IF(AND(D{r}>=1,D{r}<=5,E{r}>=1,E{r}<=5),D{r}*E{r},""),"")'; out(ws[f'G{r}'], center=True, bold=True)
    ws[f'H{r}'] = f'=IF(G{r}="","",IF(G{r}>=15,"High",IF(G{r}>=8,"Medium","Low")))'; out(ws[f'H{r}'], center=True)
    ws[f'I{r}'] = f'=IF(K{r}="","",RANK(K{r},$K${R0}:$K${R1}))'; out(ws[f'I{r}'], center=True)
    # hidden helpers: K tie-broken key, (P) key for O, (Q) key for T
    ws[f'K{r}'] = f'=IF(G{r}="","",G{r}+({R1 + 1}-ROW())/1000)'
    ws[f'P{r}'] = f'=IF(AND(K{r}<>"",F{r}="O"),K{r},"")'
    ws[f'Q{r}'] = f'=IF(AND(K{r}<>"",F{r}="T"),K{r},"")'
    for col in 'KPQ': ws[f'{col}{r}'].font = font(size=8, color='999999')
for col in 'KPQ': ws.column_dimensions[col].hidden = True
dv_list(ws, ['Yes', 'No'], f'C{R0}:C{R1}')
dv_list(ws, [c for c, _ in CATS], f'A{R0 + sum(len(fs) for _, fs in CATS)}:A{R1}')
dv_1to(ws, 5, f'D{R0}:E{R1}')
dv_list(ws, ['O', 'T'], f'F{R0}:F{R1}', 'O = opportunity, T = threat')
ws.conditional_formatting.add(f'G{R0}:G{R1}', CellIsRule(operator='greaterThanOrEqual', formula=['15'], fill=fill(NAVY), font=Font(name=F, color='FFFFFF', bold=True)))
ws.conditional_formatting.add(f'G{R0}:G{R1}', CellIsRule(operator='between', formula=['8', '14'], fill=fill('C9D6EA')))
ws.conditional_formatting.add(f'F{R0}:F{R1}', CellIsRule(operator='equal', formula=['"O"'], fill=fill('E3F1D0')))
ws.conditional_formatting.add(f'F{R0}:F{R1}', CellIsRule(operator='equal', formula=['"T"'], fill=fill('FBE1DC')))
ws.cell(row=R1 + 2, column=1, value='Blank yellow rows are for your own forces: type the force, then rate it.').font = font(size=9, italic=True, color=MUTED)
# Top 5
section(ws, 'L4', 'Your top five forces')
for i, l in enumerate(['Force', 'Category', 'Score', 'O / T']):
    c = ws.cell(row=5, column=12 + i, value=l); c.font = font(bold=True, color='FFFFFF'); c.fill = fill(NAVY); c.alignment = CENTER; c.border = BOX
for n in range(1, 6):
    r = 5 + n
    m = f'MATCH(LARGE($K${R0}:$K${R1},{n}),$K${R0}:$K${R1},0)'
    for j, col in enumerate('BAGF'):
        c = ws.cell(row=r, column=12 + j, value=f'=IFERROR(INDEX(${col}${R0}:${col}${R1},{m})&"","")' if col != 'G' else f'=IFERROR(INDEX(${col}${R0}:${col}${R1},{m}),"")')
        out(c, center=j > 0, bold=j == 2)
ws['L12'] = (f'=IF(COUNTIFS(C{R0}:C{R1},"Yes",F{R0}:F{R1},"")>0,"Tip: "&COUNTIFS(C{R0}:C{R1},"Yes",F{R0}:F{R1},"")&" force(s) marked Yes have no O/T tag, so they will not reach your SWOT. ","")'
             f'&IF(COUNTIFS(C{R0}:C{R1},"Yes",D{R0}:D{R1},"")+COUNTIFS(C{R0}:C{R1},"Yes",E{R0}:E{R1},"")>0,"Some forces marked Yes are missing an impact or likelihood score, so they are not ranked.","")')
ws['L12'].font = font(size=9, color='9A2B17'); ws['L12'].alignment = WRAP
ws.merge_cells('L12:O15')
ws.freeze_panes = 'C7'

# ------------------------------------------------------------------ 3 Five Forces
FFS = '3 Five Forces'
FFD = [('Rivalry among competitors', ['There are many competitors of a similar size', 'Our market is growing slowly or shrinking', 'Customers see little difference between us and competitors'],
        'Intense rivalry: many similar competitors fighting on price', 'Low rivalry: room to hold or raise prices'),
       ('Threat of new entrants', ['A new competitor would need little money or equipment to start', 'No licences, certifications or long relationships are needed', 'New online or overseas sellers are entering our market'],
        'Easy for new competitors to enter our market', 'High barriers protect us from new competitors'),
       ('Buyer power', ['A few customers make up a large share of our sales', 'Customers can easily compare prices and switch', 'Customers could do the work themselves'],
        'Strong buyer power: customers can push our prices down', 'Weak buyer power: customers have few alternatives'),
       ('Supplier power', ['There are few suppliers for our key inputs', 'Switching suppliers would be costly or slow', 'Key inputs are imported or exposed to tariffs'],
        'Strong supplier power: key inputs are hard to replace', 'Weak supplier power: room to negotiate better terms'),
       ('Threat of substitutes', ['Customers could meet the same need in a different way', 'Substitutes are getting cheaper or better', 'Customers have little loyalty to our type of product or service'],
        'Substitutes could replace what we sell', 'Few substitutes for what we sell')]
ws = sheet(FFS, {'A': 26, 'B': 56, 'C': 12, 'D': 3, 'E': 26, 'F': 10, 'G': 11, 'H': 52, 'I': 6, 'J': 6},
           '3 · Five Forces: how tough is your market? (optional)',
           'Rate each statement for your main market from 1 (not true) to 5 (very true). High-pressure forces (3.5+) become threats in 5 SWOT; low-pressure forces (under 2.5) become opportunities.')
hdr(ws, 5, ['Force', 'Statement', 'Rating (1–5)'])
FF0 = 6; r = FF0
for name, qs, hi, lo in FFD:
    for i, q in enumerate(qs):
        a_ = ws.cell(row=r + i, column=1, value=name if i == 0 else None); out(a_); a_.font = font(bold=True, color=NAVY)
        out(ws.cell(row=r + i, column=2, value=q)); inp(ws.cell(row=r + i, column=3), center=True)
        ws.row_dimensions[r + i].height = 28
    r += 3
FF1 = r - 1
dv_1to(ws, 5, f'C{FF0}:C{FF1}')
ws.cell(row=FF1 + 2, column=1, value='Example: "There are many competitors of a similar size" · 4').font = font(size=9, italic=True, color=MUTED)
section(ws, 'E4', 'Pressure on your business')
for i, l in enumerate(['Force', 'Average', 'Pressure', 'Goes to your SWOT']):
    c = ws.cell(row=5, column=5 + i, value=l); c.font = font(bold=True, color='FFFFFF'); c.fill = fill(NAVY); c.alignment = CENTER; c.border = BOX
for k, (name, qs, hi, lo) in enumerate(FFD):
    rr = 6 + k; q0 = FF0 + 3 * k
    out(ws.cell(row=rr, column=5, value=name)); ws.cell(row=rr, column=5).font = font(bold=True, color=NAVY)
    ws[f'F{rr}'] = f'=IF(COUNTIFS(C{q0}:C{q0 + 2},">=1",C{q0}:C{q0 + 2},"<=5")=0,"",AVERAGEIFS(C{q0}:C{q0 + 2},C{q0}:C{q0 + 2},">=1",C{q0}:C{q0 + 2},"<=5"))'; out(ws[f'F{rr}'], center=True, bold=True); ws[f'F{rr}'].number_format = '0.0'
    ws[f'G{rr}'] = f'=IF(F{rr}="","",IF(F{rr}>=3.5,"High",IF(F{rr}>=2.5,"Medium","Low")))'; out(ws[f'G{rr}'], center=True)
    ws[f'H{rr}'] = f'=IF(G{rr}="High","Threat: {hi}",IF(G{rr}="Low","Opportunity: {lo}",""))'; out(ws[f'H{rr}'])
    ws[f'I{rr}'] = f'=IF(G{rr}="High",F{rr}+(20-ROW())/1000,"")'
    ws[f'J{rr}'] = f'=IF(G{rr}="Low",6-F{rr}+(20-ROW())/1000,"")'
    ws[f'K{rr}'] = hi; ws[f'L{rr}'] = lo
    for col in 'IJKL': ws[f'{col}{rr}'].font = font(size=8, color='999999')
    ws.row_dimensions[rr].height = 30
for col in 'IJKL': ws.column_dimensions[col].hidden = True
ws.conditional_formatting.add('G6:G10', CellIsRule(operator='equal', formula=['"High"'], fill=fill('FBE1DC'), font=Font(name=F, color='9A2B17', bold=True)))
ws.conditional_formatting.add('G6:G10', CellIsRule(operator='equal', formula=['"Medium"'], fill=fill('FFF0C2')))
ws.conditional_formatting.add('G6:G10', CellIsRule(operator='equal', formula=['"Low"'], fill=fill('E3F1D0'), font=Font(name=F, color=GDK, bold=True)))
ws['E12'] = 'Market attractiveness (5 = very attractive)'; ws['E12'].font = font(bold=True)
ws['G12'] = '=IF(COUNT(F6:F10)<5,"",6-AVERAGE(F6:F10))'; out(ws['G12'], center=True, bold=True); ws['G12'].number_format = '0.0'
ws['H12'] = '=IF(G12="","Rate at least one statement for each force to see your result.",IF(ROUND(G12,1)>=3.5,"Attractive market",IF(ROUND(G12,1)>=2.5,"Moderately attractive market","Tough market")))'; out(ws['H12'])
ws.conditional_formatting.add('F6:F10', DataBarRule(start_type='num', start_value=1, end_type='num', end_value=5, color='D9705C'))
ws.freeze_panes = 'A6'

# ------------------------------------------------------------------ 4 Competitors
CMS = '4 Competitors'
ws = sheet(CMS, {'A': 34, 'B': 9, 'C': 12, 'D': 9, 'E': 15, 'F': 15, 'G': 15, 'H': 15, 'I': 11, 'J': 9, 'K': 5, 'L': 5, 'M': 5, 'N': 5, 'O': 5},
           '4 · Competitor matrix: how do you compare? (optional)',
           'Name up to four competitors. Score everyone 1 (poor) to 5 (excellent) on what customers buy on, and set each factor\'s importance. Ahead or behind by 1+ on a factor of importance 3+ becomes a strength or weakness in 5 SWOT.')
ws['A5'] = 'Competitor names →'; ws['A5'].font = font(bold=True); ws['A5'].alignment = Alignment(horizontal='right')
for i, col in enumerate('EFGH'): inp(ws[f'{col}5'], center=True)
hdr(ws, 6, ['Factor customers buy on', 'Use? (Yes/No)', 'Importance (1–5)', 'Us (1–5)', '', '', '', '', 'Best competitor', 'Gap'])
for i, col in enumerate('EFGH'):
    ws[f'{col}6'] = f'=IF({col}5="","Competitor {"ABCD"[i]}",{col}5)'
CMF = ['Price', 'Quality', 'Delivery speed and reliability', 'Range or customization', 'Service and support', 'Reputation and trust', 'Online presence and ease of ordering']
CM0 = 7; CM1 = CM0 + len(CMF) + 5 - 1
for k in range(CM1 - CM0 + 1):
    rr = CM0 + k
    if k < len(CMF): out(ws.cell(row=rr, column=1, value=CMF[k]))
    else: inp(ws.cell(row=rr, column=1))
    ws[f'B{rr}'] = 'Yes'; ws[f'C{rr}'] = 3
    for col in 'BCDEFGH': inp(ws[f'{col}{rr}'], center=True)
    ws[f'D{rr}'].font = font(color='0000FF', bold=True)
    ws[f'I{rr}'] = f'=IF(COUNTIFS(E{rr}:H{rr},">=1",E{rr}:H{rr},"<=5")=0,"",_xlfn.MAXIFS(E{rr}:H{rr},E{rr}:H{rr},">=1",E{rr}:H{rr},"<=5"))'; out(ws[f'I{rr}'], center=True)
    ws[f'J{rr}'] = f'=IF(OR(TRIM(A{rr})="",B{rr}<>"Yes",NOT(ISNUMBER(D{rr})),I{rr}=""),"",IF(AND(D{rr}>=1,D{rr}<=5),D{rr}-I{rr},""))'; out(ws[f'J{rr}'], center=True, bold=True); ws[f'J{rr}'].number_format = '+0;-0;0'
    ws[f'K{rr}'] = f'=IF(AND(J{rr}<>"",ISNUMBER(C{rr})),IF(AND(C{rr}>=3,C{rr}<=5,J{rr}>=1),C{rr}*10+J{rr}+(100-ROW())/1000,""),"")'
    ws[f'L{rr}'] = f'=IF(AND(J{rr}<>"",ISNUMBER(C{rr})),IF(AND(C{rr}>=3,C{rr}<=5,J{rr}<=-1),C{rr}*10-J{rr}+(100-ROW())/1000,""),"")'
    ws[f'M{rr}'] = f'=IF(K{rr}="","","Ahead of competitors on "&LOWER(A{rr})&" (us "&D{rr}&" vs best "&I{rr}&")")'
    ws[f'N{rr}'] = f'=IF(L{rr}="","","Behind competitors on "&LOWER(A{rr})&" (us "&D{rr}&" vs best "&I{rr}&")")'
    ws[f'O{rr}'] = f'=IF(ISNUMBER(C{rr}),IF(C{rr}>=4,3,2),2)'
    for col in 'KLMNO': ws[f'{col}{rr}'].font = font(size=8, color='999999')
for col in 'KLMNO': ws.column_dimensions[col].hidden = True
dv_list(ws, ['Yes', 'No'], f'B{CM0}:B{CM1}'); dv_1to(ws, 5, f'C{CM0}:H{CM1}')
ws.conditional_formatting.add(f'J{CM0}:J{CM1}', CellIsRule(operator='greaterThanOrEqual', formula=['1'], fill=fill('EEF7E2'), font=Font(name=F, color=GDK, bold=True)))
ws.conditional_formatting.add(f'J{CM0}:J{CM1}', CellIsRule(operator='lessThanOrEqual', formula=['-1'], fill=fill('FCEFEC'), font=Font(name=F, color='9A2B17', bold=True)))
ws.cell(row=CM1 + 1, column=1, value='Blank yellow rows are for your own factors: type the factor, then check Use and Importance (they start at Yes and 3). Leave a competitor\'s score blank if you do not know it.').font = font(size=9, italic=True, color=MUTED)
ws.cell(row=CM1 + 2, column=1, value='Example: Price · Yes · importance 4 · us 3 · competitors 4, 3, 5 → best 5, gap -2 (a weakness)').font = font(size=9, italic=True, color=MUTED)
section(ws, f'A{CM1 + 4}', 'Weighted score (out of 5)')
WS0 = CM1 + 5
for i, (lab, col) in enumerate([('Us', 'D'), ('', 'E'), ('', 'F'), ('', 'G'), ('', 'H')]):
    rr = WS0 + i
    ws[f'A{rr}'] = lab if lab else f'={col}6'; out(ws[f'A{rr}']); ws[f'A{rr}'].font = font(bold=True, color=NAVY)
    mask = (f'($B${CM0}:$B${CM1}="Yes")*(TRIM($A${CM0}:$A${CM1})<>"")*ISNUMBER($C${CM0}:$C${CM1})*($C${CM0}:$C${CM1}>=1)*($C${CM0}:$C${CM1}<=5)'
            f'*ISNUMBER({col}{CM0}:{col}{CM1})*({col}{CM0}:{col}{CM1}>=1)*({col}{CM0}:{col}{CM1}<=5)')
    ws[f'B{rr}'] = f'=IFERROR(ROUND(SUMPRODUCT({mask},$C${CM0}:$C${CM1},{col}{CM0}:{col}{CM1})/SUMPRODUCT({mask},$C${CM0}:$C${CM1}),1),"")'
    out(ws[f'B{rr}'], center=True, bold=True); ws[f'B{rr}'].number_format = '0.0'
ws.merge_cells(start_row=WS0, start_column=3, end_row=WS0 + 4, end_column=8)
ws.cell(row=WS0, column=3, value='Each score is weighted by how important the factor is to customers. A competitor with no scores shows blank.').font = font(size=9, italic=True, color=MUTED)
ws.cell(row=WS0, column=3).alignment = WRAP
ws.conditional_formatting.add(f'B{WS0}:B{WS0 + 4}', DataBarRule(start_type='num', start_value=0, end_type='num', end_value=5, color='0B6FA4'))
ws.freeze_panes = 'B7'

# ------------------------------------------------------------------ 5 SWOT
S = '5 SWOT'
ws = sheet(S, {'A': 4, 'B': 52, 'C': 12, 'D': 3, 'E': 52, 'F': 12, 'G': 3, 'H': 6, 'I': 6, 'J': 6, 'K': 6},
           '5 · SWOT: where you stand',
           'Green rows come from earlier tabs: strengths and weaknesses from 4 Competitors, opportunities and threats from 2 PESTLE and 3 Five Forces. Add your own in the yellow rows; rate each 3 = a lot, 2 = matters, 1 = minor (blank counts as 2).')
N = 11
def quad(title, sub, r0, col, color):
    c = ws.cell(row=r0, column=col, value=title); c.font = font(size=13, bold=True, color=NAVY); c.fill = fill(color)
    ws.cell(row=r0, column=col + 1).fill = fill(color)
    s_ = ws.cell(row=r0 + 1, column=col, value=sub); s_.font = font(size=9, color=MUTED)
    for j, l in enumerate(['Item', 'Matters (1–3)']):
        h = ws.cell(row=r0 + 2, column=col + j, value=l); h.font = font(bold=True, color='FFFFFF'); h.fill = fill(BLUE); h.border = BOX; h.alignment = CENTER
    return r0 + 3
sS = quad('Strengths', 'Internal: top three from 4 Competitors, then your own', 4, 2, 'F2F8EA')
quad('Weaknesses', 'Internal: top three from 4 Competitors, then your own', 4, 5, 'FDF5E8')
sO = quad('Opportunities', 'External: top five from PESTLE, top two from Five Forces, then your own', 20, 2, 'EEF4FB')
quad('Threats', 'External: top five from PESTLE, top two from Five Forces, then your own', 20, 5, 'FCEFEC')
def pulled(c1, c2):
    for c in (c1, c2): out(c); c.font = font(color='008000')
    c2.alignment = CENTER
def own(c1, c2): inp(c1); inp(c2, center=True)
# S / W: 3 from competitors, 8 own
for colI, colW, key, txt, hk in (('B', 'C', 'K', 'M', 'H'), ('E', 'F', 'L', 'N', 'I')):
    for n in range(1, N + 1):
        r = sS + n - 1
        if n <= 3:
            m = f"MATCH(LARGE('{CMS}'!${key}${CM0}:${key}${CM1},{n}),'{CMS}'!${key}${CM0}:${key}${CM1},0)"
            ws[f'{colI}{r}'] = f"=IFERROR(INDEX('{CMS}'!${txt}${CM0}:${txt}${CM1},{m}),\"\")"
            ws[f'{colW}{r}'] = f"=IFERROR(INDEX('{CMS}'!$O${CM0}:$O${CM1},{m}),\"\")"
            pulled(ws[f'{colI}{r}'], ws[f'{colW}{r}'])
        else: own(ws[f'{colI}{r}'], ws[f'{colW}{r}'])
        ws[f'{hk}{r}'] = f'=IF({colI}{r}="","",IF(ISNUMBER({colW}{r}),{colW}{r},2)+(100-ROW())/1000)'
    dv_1to(ws, 3, f'{colW}{sS + 3}:{colW}{sS + N - 1}')
# O / T: 5 from PESTLE, 2 from Five Forces, 4 own
for q, colI, colW, key, fkey, ftxt, hk in (('O', 'B', 'C', 'P', 'J', 'L', 'J'), ('T', 'E', 'F', 'Q', 'I', 'K', 'K')):
    for n in range(1, N + 1):
        r = sO + n - 1
        if n <= 5:
            m = f"MATCH(LARGE('{P}'!${key}${R0}:${key}${R1},{n}),'{P}'!${key}${R0}:${key}${R1},0)"
            ws[f'{colI}{r}'] = f"=IFERROR(INDEX('{P}'!$B${R0}:$B${R1},{m}),\"\")"
            ws[f'{colW}{r}'] = f"=IFERROR(IF(INDEX('{P}'!$G${R0}:$G${R1},{m})>=15,3,IF(INDEX('{P}'!$G${R0}:$G${R1},{m})>=8,2,1)),\"\")"
            pulled(ws[f'{colI}{r}'], ws[f'{colW}{r}'])
        elif n <= 7:
            m = f"MATCH(LARGE('{FFS}'!${fkey}$6:${fkey}$10,{n - 5}),'{FFS}'!${fkey}$6:${fkey}$10,0)"
            ws[f'{colI}{r}'] = f"=IFERROR(INDEX('{FFS}'!${ftxt}$6:${ftxt}$10,{m}),\"\")"
            ws[f'{colW}{r}'] = (f"=IFERROR(IF(INDEX('{FFS}'!$F$6:$F$10,{m})>=4,3,2),\"\")" if q == 'T' else f"=IFERROR(IF(INDEX('{FFS}'!$F$6:$F$10,{m})<>\"\",2,\"\"),\"\")")
            pulled(ws[f'{colI}{r}'], ws[f'{colW}{r}'])
        else: own(ws[f'{colI}{r}'], ws[f'{colW}{r}'])
        ws[f'{hk}{r}'] = f'=IF({colI}{r}="","",IF(ISNUMBER({colW}{r}),{colW}{r},2)+(100-ROW())/1000)'
    dv_1to(ws, 3, f'{colW}{sO + 7}:{colW}{sO + N - 1}')
for col in 'HIJK':
    ws.column_dimensions[col].hidden = True
    for r in range(sS, sO + N): ws[f'{col}{r}'].font = font(size=8, color='999999')
ws.cell(row=sO + N + 1, column=2, value='Green text is pulled from earlier tabs: change it there. Yellow rows are for items of your own.').font = font(size=9, italic=True, color=MUTED)
ws.cell(row=sS + N, column=2, value='Example: "Strong local reputation with builders" · 3').font = font(size=9, italic=True, color=MUTED)
SR = {'S': ('B', 'H', sS), 'W': ('E', 'I', sS), 'O': ('B', 'J', sO), 'T': ('E', 'K', sO)}
def top(q, n):
    col, key, r0 = SR[q]; r1 = r0 + N - 1
    return (f"IFERROR(INDEX('{S}'!${col}${r0}:${col}${r1},MATCH(LARGE('{S}'!${key}${r0}:${key}${r1},{n}),"
            f"'{S}'!${key}${r0}:${key}${r1},0)),\"\")")

# ------------------------------------------------------------------ 4 TOWS
T = '6 TOWS'
ws = sheet(T, {'A': 7, 'B': 60, 'C': 10, 'D': 10, 'E': 12, 'F': 13, 'G': 4, 'H': 6},
           '6 · TOWS: turn your SWOT into strategy options',
           'Write up to three options per box. Rate value and effort (1 low – 5 high). Mark up to three options Yes as your priorities.')
section(ws, 'A4', 'Your top-rated items')
labels = [('S', 'Strengths'), ('W', 'Weaknesses'), ('O', 'Opportunities'), ('T', 'Threats')]
for i, (q, l) in enumerate(labels):
    r = 5 + i
    ws.cell(row=r, column=1, value=q).font = font(bold=True, color=NAVY)
    c = ws.cell(row=r, column=2, value=f'={top(q, 1)}&IF({top(q, 2)}="",""," · "&{top(q, 2)})'); out(c); c.font = font(color='008000')
    ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=6)
hdr(ws, 10, ['Box', 'Strategy option', 'Value (1–5)', 'Effort (1–5)', 'Priority? (Yes)', 'Quadrant'])
exr = ['e.g. SO', 'Launch a high-efficiency window line for builders, ahead of the new BC energy rules', 5, 3, 'Yes', 'Quick win']
for i, v in enumerate(exr):
    c = ws.cell(row=11, column=1 + i, value=v); c.font = font(italic=True, color=MUTED); c.fill = fill('EEEEEE'); c.border = BOX
    c.alignment = WRAP if i == 1 else CENTER
BOXES = [('SO', 'SO: grow. Use strengths to capture opportunities', 'S', 'O', 'Use "', '" to capture: '),
         ('WO', 'WO: fix to grow. Fix weaknesses so you can capture opportunities', 'W', 'O', 'Fix "', '" so we can capture: '),
         ('ST', 'ST: defend. Use strengths to protect against threats', 'S', 'T', 'Use "', '" to protect against: '),
         ('WT', 'WT: protect. Reduce weaknesses that make threats worse', 'W', 'T', 'Reduce "', '" to limit our exposure to: ')]
r = 13; OPT = []
for code, title, a, b, p1, p2 in BOXES:
    c = ws.cell(row=r, column=1, value=title); c.font = font(size=11, bold=True, color=NAVY)
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
    ws.row_dimensions[r].height = 22
    s = ws.cell(row=r + 1, column=2, value=f'=IF(OR({top(a, 1)}="",{top(b, 1)}=""),"Add items in 5 SWOT to get a suggestion.","Suggested start: {p1.replace(chr(34), chr(34)*2)}"&LEFT({top(a, 1)},FIND(" (us ",{top(a, 1)}&" (us ")-1)&"{p2.replace(chr(34), chr(34)*2)}"&{top(b, 1)})')
    s.font = font(size=9, italic=True, color=MUTED); s.alignment = WRAP
    ws.merge_cells(start_row=r + 1, start_column=2, end_row=r + 1, end_column=6)
    for k in range(3):
        rr = r + 2 + k; OPT.append(rr)
        ws.cell(row=rr, column=1, value=code).font = font(size=9, color=MUTED); ws.cell(row=rr, column=1).alignment = CENTER
        inp(ws[f'B{rr}'])
        for col in 'CDE': inp(ws[f'{col}{rr}'], center=True)
        ws[f'F{rr}'] = (f'=IF(OR(B{rr}="",NOT(ISNUMBER(C{rr})),NOT(ISNUMBER(D{rr})),C{rr}<1,C{rr}>5,D{rr}<1,D{rr}>5),"",IF(C{rr}>=3,IF(D{rr}<=3,"Quick win","Big bet"),'
                        f'IF(D{rr}<=3,"Fill-in","Avoid")))'); out(ws[f'F{rr}'], center=True)
        ws.row_dimensions[rr].height = 30
    r += 6
first, last = OPT[0], OPT[-1]
for rr in range(first, last + 1):
    ws[f'H{rr}'] = f'=IF(AND(E{rr}="Yes",B{rr}<>""),COUNTIFS($E${first}:E{rr},"Yes",$B${first}:B{rr},"<>"),"")'
    ws[f'I{rr}'] = f'=IF(AND(F{rr}<>"",A{rr}<>""),(C{rr}-D{rr})+C{rr}/10+(100-ROW())/100000,"")'
    ws[f'J{rr}'] = f'=IF(COUNT($H${first}:$H${last})>0,H{rr},IF(I{rr}="","",RANK(I{rr},$I${first}:$I${last})))'
    for col in 'HIJ': ws[f'{col}{rr}'].font = font(size=8, color='999999')
for col in 'HIJ': ws.column_dimensions[col].hidden = True
dv_1to(ws, 5, f'C{first}:D{last}'); dv_list(ws, ['Yes'], f'E{first}:E{last}')
ws.conditional_formatting.add(f'F{first}:F{last}', CellIsRule(operator='equal', formula=['"Quick win"'], fill=fill('E3F1D0'), font=Font(name=F, color=GDK, bold=True)))
ws.conditional_formatting.add(f'F{first}:F{last}', CellIsRule(operator='equal', formula=['"Avoid"'], fill=fill('FBE1DC')))
ws.conditional_formatting.add(f'B{first}:E{last}', FormulaRule(formula=[f'$E{first}="Yes"'], fill=fill('DCEBF7')))
ws[f'B{last + 2}'] = (f'=IF(COUNT(H{first}:H{last})>3,"Pick three at most: a strategy with seven priorities has none. Only the first three go on your page.",'
                      f'IF(COUNT(H{first}:H{last})=0,"No priorities marked yet, so your page uses the three options with the best value for the effort. Mark up to three Yes to choose yourself.",COUNT(H{first}:H{last})&" priorit"&IF(COUNT(H{first}:H{last})=1,"y","ies")&" picked."))')
ws[f'B{last + 2}'].font = font(bold=True, color='9A2B17')
ws[f'B{last + 3}'] = 'Quadrant: Quick win = value 3+ and effort 3 or less · Big bet = value 3+, effort 4+ · Fill-in = low value, low effort · Avoid = low value, high effort.'
ws[f'B{last + 3}'].font = font(size=9, italic=True, color=MUTED); ws[f'B{last + 3}'].alignment = WRAP
ws.freeze_panes = 'A11'

def pri(n, col):
    return f"IFERROR(INDEX('{T}'!${col}${first}:${col}${last},MATCH({n},'{T}'!$J${first}:$J${last},0)),\"\")"

# ------------------------------------------------------------------ 5 Strategy on a Page
SP = '7 Strategy on a Page'
ws = wb.create_sheet(SP); ws.sheet_view.showGridLines = False
for col, w in {'A': 2, 'B': 6, 'C': 34, 'D': 34, 'E': 4, 'F': 8, 'G': 40, 'H': 26, 'I': 18, 'J': 14, 'K': 26}.items(): ws.column_dimensions[col].width = w
for cc in range(1, 12): ws.cell(row=3, column=cc).border = Border(bottom=Side(style='thick', color=NAVY))
ws['B2'] = 'Strategy on a Page'; ws['B2'].font = font(size=22, bold=True, color=NAVY)
ws['B3'] = (f"=IF('1 Business'!C4=\"\",\"Your business\",'1 Business'!C4)&IF('1 Business'!C5=\"\",\"\",\" · \"&'1 Business'!C5)"
            f"&IF('1 Business'!C6=\"\",\"\",\" · \"&'1 Business'!C6)&IF('1 Business'!C8=\"\",\"\",\" · \"&TEXT('1 Business'!C8,\"mmmm yyyy\"))")
ws['B3'].font = font(size=10, color=MUTED)
ws.row_dimensions[2].height = 34; ws.row_dimensions[1].height = 10; ws.row_dimensions[3].height = 22
img = XLImage(LOGO); img.width, img.height = 72, 52; ws.add_image(img, 'K1')
ws['B5'] = 'THREE-YEAR GOAL'; ws['B5'].font = font(size=9, bold=True, color=BLUE)
ws.merge_cells('B6:K6'); ws['B6'] = "=IF('1 Business'!C9=\"\",\"Add your three-year goal in 1 Business.\",'1 Business'!C9)"
ws['B6'].font = font(size=13, bold=True, color=NAVY); ws['B6'].alignment = WRAP; ws['B6'].fill = fill('F3F8FC'); ws.row_dimensions[6].height = 40
ws['B8'] = 'WHERE WE STAND'; ws['B8'].font = font(size=9, bold=True, color=MUTED)
ws['F8'] = 'FORCES TO WATCH'; ws['F8'].font = font(size=9, bold=True, color=MUTED)
quads = [('C9', 'Strengths', 'S', 'F2F8EA'), ('D9', 'Weaknesses', 'W', 'FDF5E8'), ('C13', 'Opportunities', 'O', 'EEF4FB'), ('D13', 'Threats', 'T', 'FCEFEC')]
for ref, l, q, color in quads:
    col, row = ref[0], int(ref[1:])
    ws[ref] = l; ws[ref].font = font(bold=True, color=NAVY); ws[ref].fill = fill(color)
    for n in range(1, 4):
        c = ws[f'{col}{row + n}']; c.value = f'=IF({top(q, n)}="","","• "&{top(q, n)})'
        c.fill = fill(color); c.font = font(size=9); c.alignment = WRAP
for rr in range(9, 17): ws.row_dimensions[rr].height = 26
for n in range(1, 6):
    rr = 8 + n
    m = f"MATCH(LARGE('{P}'!$K${R0}:$K${R1},{n}),'{P}'!$K${R0}:$K${R1},0)"
    ws[f'F{rr}'] = f"=IFERROR(INDEX('{P}'!$G${R0}:$G${R1},{m}),\"\")"; ws[f'F{rr}'].font = font(bold=True, color=NAVY); ws[f'F{rr}'].alignment = CENTER
    ws[f'G{rr}'] = f"=IFERROR(INDEX('{P}'!$B${R0}:$B${R1},{m})&IF(INDEX('{P}'!$F${R0}:$F${R1},{m})=\"\",\"\",\"  (\"&INDEX('{P}'!$F${R0}:$F${R1},{m})&\")\"),\"\")"
    ws[f'G{rr}'].font = font(size=9); ws[f'G{rr}'].alignment = WRAP
    ws.merge_cells(f'G{rr}:K{rr}')
    ws[f'F{rr}'].border = Border(bottom=thin); ws[f'G{rr}'].border = Border(bottom=thin)
ws.conditional_formatting.add('F9:F13', CellIsRule(operator='greaterThanOrEqual', formula=['15'], fill=fill(NAVY), font=Font(name=F, color='FFFFFF', bold=True)))
ws.conditional_formatting.add('F9:F13', CellIsRule(operator='between', formula=['8', '14'], fill=fill('C9D6EA')))
HIGHS = "&".join(f"IF('{FFS}'!G{r_}=\"High\",LOWER('{FFS}'!E{r_})&\", \",\"\")" for r_ in range(6, 11))
ws['F15'] = 'Market'; ws['F15'].font = font(size=9, bold=True, color=MUTED); ws['F15'].alignment = Alignment(vertical='top')
ws.merge_cells('G15:K15')
ws['G15'] = (f"=IF('{FFS}'!G12=\"\",\"(Five Forces not complete)\",'{FFS}'!H12&\" (\"&TEXT('{FFS}'!G12,\"0.0\")&\" out of 5)\")"
             f"&IF(COUNTIF('{FFS}'!G6:G10,\"High\")>0,\"; high pressure from \"&LEFT(HIGHS,LEN(HIGHS)-2),\"\")").replace('HIGHS', HIGHS)
ws['F16'] = 'Position'; ws['F16'].font = font(size=9, bold=True, color=MUTED); ws['F16'].alignment = Alignment(vertical='top')
ws.merge_cells('G16:K16')
ws['G16'] = (f"=IF('{CMS}'!B{WS0}=\"\",\"(Competitor matrix not scored)\",IF(COUNT('{CMS}'!B{WS0 + 1}:B{WS0 + 4})=0,\"(Score at least one competitor to compare)\","
             f"\"Weighted score \"&TEXT('{CMS}'!B{WS0},\"0.0\")&\" for us vs \"&TEXT(MAX('{CMS}'!B{WS0 + 1}:B{WS0 + 4}),\"0.0\")&\" for the best competitor, \""
             f"&INDEX('{CMS}'!A{WS0 + 1}:A{WS0 + 4},MATCH(MAX('{CMS}'!B{WS0 + 1}:B{WS0 + 4}),'{CMS}'!B{WS0 + 1}:B{WS0 + 4},0))&\" (out of 5)\"))")
for c_ in ('G15', 'G16'): ws[c_].font = font(size=9); ws[c_].alignment = WRAP
ws.row_dimensions[15].height = 26; ws.row_dimensions[16].height = 26
ws['B18'] = 'OUR THREE STRATEGIC PRIORITIES'; ws['B18'].font = font(size=9, bold=True, color=MUTED)
for i, l in enumerate(['#', 'Priority', '', 'Box', '', 'First 90-day action', 'Owner', 'Due date', 'Status', 'Measure of success']):
    if not l: continue
    c = ws.cell(row=19, column=2 + i, value=l); c.font = font(bold=True, color='FFFFFF'); c.fill = fill(BLUE); c.alignment = CENTER
ws.merge_cells('C19:D19'); ws.merge_cells('E19:F19')
for c in ('D19', 'F19'): ws[c].fill = fill(BLUE)
for n in range(1, 4):
    rr = 19 + n
    ws[f'B{rr}'] = n; ws[f'B{rr}'].font = font(size=14, bold=True, color=NAVY); ws[f'B{rr}'].fill = fill(GREEN); ws[f'B{rr}'].alignment = CENTER
    ws[f'C{rr}'] = f'=IF({pri(n, "B")}="",IF({n}=1,"Write and rate options in 6 TOWS to set your priorities.",""),{pri(n, "B")})'
    ws.merge_cells(f'C{rr}:D{rr}'); ws[f'C{rr}'].font = font(bold=True, color=NAVY); ws[f'C{rr}'].alignment = WRAP; ws[f'C{rr}'].border = BOX
    ws[f'E{rr}'] = f'={pri(n, "A")}'; ws.merge_cells(f'E{rr}:F{rr}'); ws[f'E{rr}'].alignment = CENTER; ws[f'E{rr}'].border = BOX
    for col in 'GHIJK': inp(ws[f'{col}{rr}'], center=col in 'IJ')
    ws[f'I{rr}'].number_format = 'yyyy-mm-dd'
    ws.row_dimensions[rr].height = 44
dv_list(ws, ['Not started', 'On track', 'At risk', 'Off track', 'Done'], 'J20:J22')
ws.merge_cells('B24:K24')
ws['B24'] = 'Made with the Chmltech Business Strategy Toolkit · chmltech.com/business-strategy-toolkit · Review quarterly in 8 Quarterly review'
ws['B24'].font = font(size=8, color=MUTED)
ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 1
ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.print_area = 'A1:K24'
ws.oddFooter.left.text = '© Chmltech Ltd. · planning aid, not financial or legal advice'; ws.oddFooter.left.size = 8

# ------------------------------------------------------------------ 6 Quarterly review
ws = sheet('8 Quarterly review', {'A': 4, 'B': 22, 'C': 28, 'D': 28, 'E': 28, 'F': 28},
           '8 · Quarterly review', 'Each quarter: update status and progress, note what you learned, and set the next action. Re-check your top forces once a year.')
hdr(ws, 4, ['', 'Quarter 1', 'Quarter 2', 'Quarter 3', 'Quarter 4'], start=2)
ws['B5'] = 'Review date'; ws['B5'].font = font(bold=True)
for col in 'CDEF': inp(ws[f'{col}5'], center=True); ws[f'{col}5'].number_format = 'yyyy-mm-dd'
r = 7
for n in range(1, 4):
    c = ws.cell(row=r, column=2, value=f'="Priority {n}: "&IF({pri(n, "B")}="","(not set)",{pri(n, "B")})')
    c.font = font(bold=True, color='FFFFFF'); c.fill = fill(NAVY); c.alignment = Alignment(vertical='center', indent=1, wrap_text=True)
    ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=6); ws.row_dimensions[r].height = 30
    for k, l in enumerate(['Status', 'Progress (%)', 'What happened', 'Next action']):
        rr = r + 1 + k
        ws.cell(row=rr, column=2, value=l).font = font(bold=True)
        for col in 'CDEF':
            inp(ws[f'{col}{rr}'], center=k < 2)
            if k == 1: ws[f'{col}{rr}'].number_format = '0%'
        ws.row_dimensions[rr].height = 34 if k >= 2 else 18
    dv_list(ws, ['Not started', 'On track', 'At risk', 'Off track', 'Done'], f'C{r + 1}:F{r + 1}')
    dvp = DataValidation(type='decimal', operator='between', formula1='0', formula2='1', allow_blank=True)
    dvp.error = 'Enter a percentage from 0% to 100%.'; dvp.showErrorMessage = True; ws.add_data_validation(dvp); dvp.add(f'C{r + 2}:F{r + 2}')
    rng = f'C{r + 1}:F{r + 1}'
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"On track"'], fill=fill('E3F1D0')))
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"Done"'], fill=fill('C8E3A6')))
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"At risk"'], fill=fill('FFF0C2')))
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"Off track"'], fill=fill('FBE1DC')))
    r += 6
ws.cell(row=r, column=2, value='Forces that changed').font = font(bold=True)
for col in 'CDEF': inp(ws[f'{col}{r}']); ws.row_dimensions[r].height = 40
ws.cell(row=r + 1, column=2, value='Example status: On track · 40% · "Dealer pilot signed in Calgary" · "Price second dealer"').font = font(size=9, italic=True, color=MUTED)
ws.freeze_panes = 'C5'

for name in ('5 SWOT', '8 Quarterly review', '4 Competitors', 'How to use', '3 Five Forces'):
    wb[name].page_setup.fitToHeight = 1
for w in wb.worksheets:
    if w.title == 'Cover': continue
    w.protection.sheet = True
    w.protection.formatColumns = False; w.protection.formatRows = False; w.protection.formatCells = False
    w.protection.selectLockedCells = False; w.protection.selectUnlockedCells = False
wb.properties.title = 'Chmltech Business Strategy Toolkit'
wb.properties.creator = 'Chmltech Ltd.'
wb.save(OUT)
print('saved', OUT)
