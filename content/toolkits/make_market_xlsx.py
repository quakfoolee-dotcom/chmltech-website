"""Chmltech Market & Customer Toolkit workbook (V2: red-team fixes).
Sheets: Cover, How to use, 1 Segments, 2 Value proposition, 3 Pricing, 4 Sales funnel, 5 Market plan.
Formulas mirror assets/js/market-toolkit.js (weighted attractiveness and ability to win, quadrant, rank key; fit check and
sentence defaults; contribution, volume to keep contribution, scenarios, corridor; funnel conversion, stage to fix, CAC, LTV).
Run: python3 content/toolkits/make_market_xlsx.py            -> /mnt/user-data/outputs/Chmltech_Market_Customer_Toolkit_V2.xlsx
     MK_FILL=1 MK_OUT=/tmp/x.xlsx python3 ...                  -> a test copy with the example typed into the input cells."""
import os
exec(open('/home/claude/build/xlsx_helpers_ai.py').read()
     .replace('Chmltech_Digital_AI_Adoption_Toolkit_V1.xlsx', 'Chmltech_Market_Customer_Toolkit_V2.xlsx')
     .replace('Chmltech Digital and AI Adoption Toolkit · chmltech.com/digital-ai-adoption-toolkit', 'Chmltech Market and Customer Toolkit · chmltech.com/market-customer-toolkit'))
FILL = os.environ.get('MK_FILL') == '1'
if os.environ.get('MK_OUT'): OUT = os.environ['MK_OUT']

INDS = ['Manufacturing', 'Distribution and wholesale', 'Construction and trades', 'Retail and e-commerce', 'Food and beverage', 'Professional services', 'Technology', 'Health care', 'Other']
MODELS = ['Business to business (B2B)', 'Business to consumer (B2C)', 'Both B2B and B2C']
CRIT = [('Size', 'How much the segment buys each year', 30), ('Growth', 'How fast its spending is growing', 25), ('Margin', 'The margin you can earn there', 30),
        ('Competition', '5 = few strong rivals, 1 = crowded', 15), ('Ease to reach and win', 'Can you find, reach and win these buyers?', 50), ('Fit with your strengths', 'How well your offer fits what they need', 50)]
EX_SEG = [('Food and beverage processors', 18000000, [4, 4, 4, 3, 3, 4]), ('Construction contractors', 40000000, [5, 3, 2, 2, 4, 3]), ('Sawmills and pulp mills', 25000000, [4, 1, 3, 3, 3, 3]),
          ('Port and marine terminals', 12000000, [3, 4, 4, 4, 2, 3]), ('Municipal and institutional buyers', 15000000, [3, 2, 2, 2, 2, 2]), ('Machine shops and trades (walk-in)', 8000000, [2, 3, 3, 2, 4, 4])]
EX_VP = {'jobs': ['Keep production lines running through every shift', 'Pass food safety and WorkSafeBC audits', 'Control maintenance and supplies spending across the plant'],
         'pains': [('A missing spare part stops a line', 'High'), ('Staff waste time on small orders and invoices', 'High'), ('PPE goes missing or runs out', 'Medium'), ('Proving parts and lubricants are food-grade for audits', 'High')],
         'gains': [('Critical spares always on the shelf', 'High'), ('Usage reports by cost centre for audits and budgets', 'High'), ('Fewer suppliers to manage', 'Medium')],
         'offers': ['On-site vending machines for PPE and consumables', 'Vendor-managed inventory: we count and refill weekly', 'Next-day delivery across the Lower Mainland'],
         'rel': [('Weekly count and refill of critical spares', 'Pain 1'), ('One consolidated invoice a month', 'Pain 2'), ('Vending machines issue PPE by employee badge', 'Pain 3')],
         'cre': [('Min/max levels set with the maintenance lead', 'Gain 1'), ('Monthly usage report by person and cost centre', 'Gain 2')]}
EX_SENT = ['Lower Mainland food and beverage plants', 'lose production when a spare part or PPE runs out', 'vending and vendor-managed stock program',
           'keeps critical spares and PPE on site, counted and refilled every week', 'online and big-box suppliers that ship only when you remember to order']
EX_SC = [(2, -1), (3, -3), (5, -15), (-5, 10)]
EX_ACTS = [('Build a list of 40 food and beverage plants and book 10 site walks', 'Sales manager', '31 January'), ("Roll out the 3% price increase with 30 days' notice and a sales script", 'Owner', '1 March'),
           ('Follow up every quote within two working days and review every loss monthly', 'Inside sales lead', '15 February'), ('Get food-grade certificates for lubricants and parts into one audit binder', 'Purchasing', '28 February')]
EXNAME = 'Pacific Harbour Supply'

def ex(c, center=False):
    c.font = font(italic=True, color=MUTED); c.fill = fill('EEEEEE'); c.border = BOX; c.alignment = CENTER if center else WRAP
def note(ws, ref, text, h=None):
    ws[ref] = text; ws[ref].font = font(size=9, italic=True, color=MUTED); ws[ref].alignment = WRAP
    if h: ws.row_dimensions[ws[ref].row].height = h
def put(c, v):
    if FILL and v is not None and v != '': c.value = v
def exhdr(ws, ref, text='Example'):
    ws[ref] = text; ws[ref].font = font(bold=True, color='FFFFFF'); ws[ref].fill = fill(MUTED); ws[ref].alignment = CENTER
def dv_num(ws, lo, hi, rng, msg, whole=False):
    d = DataValidation(type='whole' if whole else 'decimal', operator='between', formula1=str(lo), formula2=str(hi), allow_blank=True)
    d.error = msg; d.errorTitle = 'Check the number'; d.showErrorMessage = True; ws.add_data_validation(d); d.add(rng)
def lnk(c, text, url):
    c.value = text; c.hyperlink = url; c.font = font(size=11, color=BLUE, underline='single')

# ------------------------------------------------------------------ Cover
ws = wb.active; ws.title = 'Cover'; ws.sheet_view.showGridLines = False
for col, w in {'A': 4, 'B': 30, 'C': 72}.items(): ws.column_dimensions[col].width = w
img = XLImage(LOGO); img.width, img.height = 130, 94; ws.add_image(img, 'B2')
ws['B9'] = 'CHMLTECH  |  SME TOOLKIT'; ws['B9'].font = font(size=10, bold=True, color=GDK)
ws['B10'] = 'Market & Customer Toolkit'; ws['B10'].font = font(size=26, bold=True, color=NAVY)
ws['B11'] = 'The right customers, the right reasons, the right price.'; ws['B11'].font = font(size=13, color=BLUE)
ws['B13'] = ('A working file for owners and sales and marketing leads of Canadian small and medium-sized businesses: pick the customer segments '
             'to focus on, write a value proposition that fits them, check your prices against your contribution margin, and find where your sales funnel leaks.')
ws.merge_cells('B13:C13'); ws['B13'].alignment = WRAP; ws['B13'].font = font(size=11); ws.row_dimensions[13].height = 44
ws['B15'] = 'Contents'; ws['B15'].font = font(size=12, bold=True, color=NAVY)
contents = [('How to use', 'Steps, the colour key and the worked example'), ('1 Segments', 'Up to six segments scored on attractiveness and ability to win; your focus segment'),
            ('2 Value proposition', 'Jobs, pains and gains against your offer; the fit check; your value proposition in one sentence'),
            ('3 Pricing', 'Contribution margin, the volume a price change can lose or must win, price scenarios and the price corridor'),
            ('4 Sales funnel', 'Conversion at each stage, the stage to fix first, CAC, customer lifetime value and LTV:CAC'),
            ('5 Market plan', 'Everything on one page, with actions, KPIs and the next 90 days')]
for i, (s_, d) in enumerate(contents):
    r = 16 + i
    c = ws.cell(row=r, column=2, value=s_); c.hyperlink = Hyperlink(ref=c.coordinate, location=f"'{s_}'!A1"); c.font = font(size=11, color=BLUE, underline='single')
    ws.cell(row=r, column=3, value=d).font = font(size=11)
ws['B23'] = 'Also online'; ws['B23'].font = font(size=12, bold=True, color=NAVY)
lnk(ws['B24'], 'Interactive version, free: chmltech.com/market-customer-toolkit', 'https://www.chmltech.com/market-customer-toolkit')
lnk(ws['B25'], 'What a discount really costs: chmltech.com/post/contribution-margin-and-break-even-for-smes', 'https://www.chmltech.com/post/contribution-margin-and-break-even-for-smes')
lnk(ws['B26'], 'The marketing funnel with real numbers: chmltech.com/post/understanding-the-power-of-tofu-mofu-and-bofu-in-your-digital-marketing-strategy', 'https://www.chmltech.com/post/understanding-the-power-of-tofu-mofu-and-bofu-in-your-digital-marketing-strategy')
ws['B28'] = ('This workbook is a planning aid. Segment scores are your own judgment. The 3 : 1 LTV:CAC figure and the pricing midpoint are rules of thumb, '
             'not industry benchmarks. It is not legal, tax or financial advice; check price changes against your contracts and competition law.')
ws.merge_cells('B28:C28'); ws['B28'].alignment = WRAP; ws['B28'].font = font(size=9, italic=True, color=MUTED); ws.row_dimensions[28].height = 30
ws['B30'] = f'© 2026 Chmltech Ltd. · Vancouver, BC · info@chmltech.com · {VER}'; ws['B30'].font = font(size=9, color=MUTED)
ws.page_setup.orientation = 'portrait'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 1; ws.sheet_properties.pageSetUpPr.fitToPage = True

# ------------------------------------------------------------------ How to use
ws = sheet('How to use', {'A': 4, 'B': 26, 'C': 92}, 'How to use this workbook', 'Work through the tabs in order. Each tab feeds the next and the one-page plan, so you only type things once.')
steps = [('1 Segments', 'List up to six customer segments and rate each from 1 (low) to 5 (high) on the six criteria. Change the weights if you like. The sheet scores, ranks and recommends a focus; you can pick a different one.'),
         ('2 Value proposition', 'For the focus segment, list customer jobs, pains and gains (mark the ones that matter most as High), then your products and services, pain relievers and gain creators. Link each reliever to a pain and each creator to a gain. Then write the sentence.'),
         ('3 Pricing', 'Enter one price and its variable cost (and, if you can, units a year, a competitor price and what it is worth to the buyer). Try four price changes and pick the one you plan.'),
         ('4 Sales funnel', 'Enter a year of lead, qualified, proposal and won counts, your own target conversion at each stage, deal size, costs, and the numbers for customer lifetime value.'),
         ('5 Market plan', 'Check the one-page summary and add three to five actions with an owner and due date.')]
section(ws, 'B4', 'Steps')
for i, (s_, d) in enumerate(steps):
    r = 5 + i
    lb = ws.cell(row=r, column=2, value=s_); lb.font = font(bold=True); lb.alignment = WRAP
    c = ws.cell(row=r, column=3, value=d); c.alignment = WRAP; c.font = font(); ws.row_dimensions[r].height = 42
section(ws, 'B11', 'Colour key')
ws['B12'] = 'Type here'; inp(ws['B12']); ws['B12'].protection = Protection(locked=True)
ws['C12'] = 'Light yellow cells with blue text are yours to fill in. Percentages are typed as numbers: 3 means 3%.'
ws['B13'] = 'Calculated'; out(ws['B13'])
ws['C13'] = 'White cells are calculated. Sheets are protected (no password) so formulas are not overwritten by accident.'
ws['B14'] = 'Example'; ex(ws['B14'])
ws['C14'] = (f'Grey italic cells show the example company, {EXNAME}, the Vancouver distributor of maintenance, repair and operations supplies from '
             'Chmltech\'s profitability and working capital series ($20M revenue, 20% contribution margin). They are not counted. It is a fictional company.')
ws['C14'].alignment = WRAP; ws.row_dimensions[14].height = 42
section(ws, 'B16', 'Good to know')
gk = [('Contribution margin', '(Price − variable cost) ÷ price. Variable costs rise with each unit sold: materials, purchased goods, freight, commissions, card fees. Rent and salaries are fixed.'),
      ('Rules of thumb', 'The 3 : 1 LTV:CAC ratio and the midpoint between the competitor price and the value ceiling are common rules of thumb, not benchmarks for your industry. Your funnel targets are your own.'),
      ('Your own judgment', 'Segment ratings are judgments. Ask two or three colleagues to rate on their own first, then agree.')]
for i, (a, b) in enumerate(gk):
    ws.cell(row=17 + i, column=2, value=a).font = font(bold=True); ws.cell(row=17 + i, column=2).alignment = WRAP
    c = ws.cell(row=17 + i, column=3, value=b); c.font = font(); c.alignment = WRAP; ws.row_dimensions[17 + i].height = 30

# ------------------------------------------------------------------ 1 Segments
SG = '1 Segments'
ws = sheet(SG, {'A': 3, 'B': 34, 'C': 15, 'D': 11, 'E': 11, 'F': 11, 'G': 12, 'H': 12, 'I': 12, 'J': 14, 'K': 12, 'L': 10, 'M': 19, 'N': 8, 'O': 4},
           '1 · Customer segments', 'Rate each segment 1 (low) to 5 (high). Size, growth, margin and competition give attractiveness; ease to reach and win and fit give your ability to win.')
for lbl, r in (('Business name', 4), ('Industry', 5), ('Employees', 6), ('You sell mainly', 7)):
    ws.cell(row=r, column=2, value=lbl).font = font(bold=True); inp(ws.cell(row=r, column=3)); ws.merge_cells(f'C{r}:F{r}')
put(ws['C4'], EXNAME + ' (example)'); put(ws['C5'], 'Distribution and wholesale'); put(ws['C6'], '10–49'); put(ws['C7'], MODELS[0])
dv_list(ws, INDS, 'C5'); dv_list(ws, ['1–9', '10–49', '50–99', '100–499'], 'C6'); dv_list(ws, MODELS, 'C7')
ws['B9'] = 'Weights (0 to 100)'; ws['B9'].font = font(bold=True)
ws['B10'] = 'Blank = the default shown below'; ws['B10'].font = font(size=9, color=MUTED)
ws['B11'] = 'Weight used'; ws['B11'].font = font(size=9, color=MUTED)
WC = 'DEFGHI'
for j, (nm, hint, dw) in enumerate(CRIT):
    c = ws[f'{WC[j]}9']; c.value = nm; c.font = font(bold=True, size=9); c.alignment = CENTER
    inp(ws[f'{WC[j]}10'], center=True); ws[f'{WC[j]}10'].value = dw
    ws[f'{WC[j]}11'] = f'=IF(ISNUMBER({WC[j]}10),{WC[j]}10,{dw})'; out(ws[f'{WC[j]}11'], center=True); ws[f'{WC[j]}11'].font = font(size=9, color=MUTED)
ws.row_dimensions[9].height = 30
dv_num(ws, 0, 100, 'D10:I10', 'Weights are whole numbers from 0 to 100.', whole=True)
ws['J9'] = '← attractiveness (Size to Competition) · ability to win (Ease, Fit) →'; ws['J9'].font = font(size=9, color=MUTED); ws.merge_cells('J9:N9'); ws['J9'].alignment = WRAP
hdr(ws, 13, ['Segment', 'Yearly spend ($)', 'Size', 'Growth', 'Margin', 'Competition', 'Ease to reach and win', 'Fit with your strengths', 'Attractiveness', 'Ability to win', 'Score', 'Where it sits', 'Rank'], start=2)
S0, S1 = 14, 19
for i in range(6):
    r = S0 + i
    inp(ws[f'B{r}']); inp(ws[f'C{r}'], center=True); ws[f'C{r}'].number_format = '$#,##0'
    for j in range(6): inp(ws[f'{WC[j]}{r}'], center=True)
    if FILL:
        n, sz, rt = EX_SEG[i]; ws[f'B{r}'] = n; ws[f'C{r}'] = sz
        for j in range(6): ws[f'{WC[j]}{r}'] = rt[j]
    ok = f'COUNT(D{r}:I{r})=6'
    ws[f'J{r}'] = f'=IF({ok},IF(SUM($D$11:$G$11)>0,SUMPRODUCT($D$11:$G$11,D{r}:G{r})/SUM($D$11:$G$11),AVERAGE(D{r}:G{r})),"")'
    ws[f'K{r}'] = f'=IF({ok},IF(SUM($H$11:$I$11)>0,SUMPRODUCT($H$11:$I$11,H{r}:I{r})/SUM($H$11:$I$11),AVERAGE(H{r}:I{r})),"")'
    ws[f'L{r}'] = f'=IF(J{r}="","",J{r}*K{r})'
    ws[f'M{r}'] = f'=IF(J{r}="","",IF(J{r}>=3,IF(K{r}>=3,"Focus","Build ability to win"),IF(K{r}>=3,"Serve efficiently","Deprioritize")))'
    ws[f'P{r}'] = f'=IF(J{r}="","",ROUND(L{r},6)+ROUND(J{r},2)*1E-9-{i + 1}*1E-13)'
    ws[f'N{r}'] = f'=IF(P{r}="","",RANK(P{r},$P${S0}:$P${S1}))'
    ws[f'Q{r}'] = f'=IF(M{r}="Focus",P{r},"")'
    ws[f'R{r}'] = f'=IF(TRIM(B{r})="","Segment {i + 1}",TRIM(B{r}))'
    for c_ in 'JK': out(ws[f'{c_}{r}'], center=True); ws[f'{c_}{r}'].number_format = '0.00'
    out(ws[f'L{r}'], center=True, bold=True); ws[f'L{r}'].number_format = '0.0'; out(ws[f'M{r}'], center=True); out(ws[f'N{r}'], center=True)
    ws.row_dimensions[r].height = 22
dv_1to(ws, 5, f'D{S0}:I{S1}'); dv_num(ws, 0, 1e12, f'C{S0}:C{S1}', 'Enter a yearly spend of $0 or more.')
for txt, col_ in (('"Focus"', 'E3F1D0'), ('"Build ability to win"', 'E6EEF8'), ('"Serve efficiently"', 'FCEBCB'), ('"Deprioritize"', 'ECE9E1')):
    ws.conditional_formatting.add(f'M{S0}:M{S1}', CellIsRule(operator='equal', formula=[txt], fill=fill(col_)))
for c_ in 'PQR': ws.column_dimensions[c_].hidden = True
NAMES = f"'{SG}'!$R${S0}:$R${S1}"; KEYS = f"'{SG}'!$P${S0}:$P${S1}"
ws[f'B{S1 + 1}'] = 'A segment is scored once all six ratings are filled in. Score = attractiveness × ability to win (1 to 25); the 3.0 lines split segments into four boxes. Equal scores are ranked by attractiveness, then by the order listed.'
ws[f'B{S1 + 1}'].font = font(size=9, italic=True, color=MUTED); ws.merge_cells(f'B{S1 + 1}:N{S1 + 1}')
R0 = S1 + 3
section(ws, f'B{R0}', 'Recommended focus')
NF = f'COUNTIF(M{S0}:M{S1},"Focus")'
ws[f'B{R0 + 1}'] = 'Recommended'; ws[f'B{R0 + 1}'].font = font(bold=True)
ws[f'C{R0 + 1}'] = (f'=IF(COUNT(P{S0}:P{S1})=0,"Rate all six criteria for at least one segment.",IF({NF}>0,INDEX(R{S0}:R{S1},MATCH(LARGE(Q{S0}:Q{S1},1),Q{S0}:Q{S1},0)),'
                    f'INDEX(R{S0}:R{S1},MATCH(LARGE(P{S0}:P{S1},1),P{S0}:P{S1},0))))')
ws[f'B{R0 + 2}'] = 'Next segment'; ws[f'B{R0 + 2}'].font = font(bold=True)
ws[f'C{R0 + 2}'] = f'=IF({NF}>1,INDEX(R{S0}:R{S1},MATCH(LARGE(Q{S0}:Q{S1},2),Q{S0}:Q{S1},0)),"–")'
ws[f'B{R0 + 3}'] = 'Your focus segment (blank = recommended)'; ws[f'B{R0 + 3}'].font = font(bold=True); ws[f'B{R0 + 3}'].alignment = WRAP
inp(ws[f'C{R0 + 3}'])
dvf = DataValidation(type='list', formula1=f'=$R${S0}:$R${S1}', allow_blank=True); dvf.error = 'Pick one of your segments.'; dvf.showErrorMessage = True; ws.add_data_validation(dvf); dvf.add(f'C{R0 + 3}')
ws[f'B{R0 + 4}'] = 'Focus segment used in the plan'; ws[f'B{R0 + 4}'].font = font(bold=True)
OVR = f'C{R0 + 3}'
ws[f'C{R0 + 4}'] = (f'=IF(COUNT(P{S0}:P{S1})=0,"",IF(AND(TRIM({OVR})<>"",COUNTIFS(R{S0}:R{S1},TRIM({OVR}),P{S0}:P{S1},">0")>0),TRIM({OVR}),C{R0 + 1}))')
ws[f'B{R0 + 5}'] = 'Where it sits'; ws[f'B{R0 + 5}'].font = font(bold=True)
ws[f'C{R0 + 5}'] = f'=IF(C{R0 + 4}="","",INDEX(M{S0}:M{S1},MATCH(C{R0 + 4},R{S0}:R{S1},0)))'
for k in range(5):
    c = ws[f'C{R0 + 1 + k}']; out(c, bold=k in (0, 3)) if k != 2 else None; ws.merge_cells(f'C{R0 + 1 + k}:G{R0 + 1 + k}')
ws.row_dimensions[R0 + 3].height = 30
ws[f'B{R0 + 6}'] = (f'=IF(COUNT(P{S0}:P{S1})=0,"",IF({NF}=0,"No segment scores 3 or more on both. The recommendation has the best combined score; check whether a segment you have not listed would suit you better.",'
                    f'IF({NF}>2,{NF}&" segments score 3 or more on attractiveness and ability to win. Lead with the top one and treat the second as your next segment; trying to focus on more at once spreads the sales effort too thin.",IF({NF}>1,"Both score 3 or more on attractiveness and ability to win. Lead with the first; treat the second as your next segment.","It scores 3 or more on attractiveness and ability to win."))))')
ws[f'B{R0 + 6}'].font = font(size=9, italic=True, color=NAVY); ws.merge_cells(f'B{R0 + 6}:N{R0 + 6}'); ws[f'B{R0 + 6}'].alignment = WRAP; ws.row_dimensions[R0 + 6].height = 26
FOCUS = f"'{SG}'!$C${R0 + 4}"; FOCUSQ = f"'{SG}'!$C${R0 + 5}"
K0 = R0 + 8
section(ws, f'B{K0}', 'Ranking')
hdr(ws, K0 + 1, ['Segment', 'Attractiveness', 'Ability to win', 'Score', 'Where it sits', 'Yearly spend ($)'], start=2)
for k in range(6):
    r = K0 + 2 + k; m = f'MATCH(LARGE($P${S0}:$P${S1},{k + 1}),$P${S0}:$P${S1},0)'
    ws[f'B{r}'] = f'=IFERROR(INDEX($R${S0}:$R${S1},{m}),"")'
    for c_, src in zip('CDEFG', 'JKLMC'):
        ws[f'{c_}{r}'] = f'=IFERROR(IF(INDEX(${src}${S0}:${src}${S1},{m})="","",INDEX(${src}${S0}:${src}${S1},{m})),"")'
        out(ws[f'{c_}{r}'], center=True)
    out(ws[f'B{r}'], bold=True); ws[f'C{r}'].number_format = ws[f'D{r}'].number_format = '0.00'; ws[f'E{r}'].number_format = '0.0'; ws[f'G{r}'].number_format = '$#,##0'
RK0 = K0 + 2
# example block
E0 = K0 + 10
section(ws, f'B{E0}', f'Example: {EXNAME} (not counted)', color=MUTED)
for i, (n, sz, rt) in enumerate(EX_SEG):
    r = E0 + 1 + i
    ex(ws[f'B{r}']); ws[f'B{r}'] = n; ex(ws[f'C{r}'], True); ws[f'C{r}'] = sz; ws[f'C{r}'].number_format = '$#,##0'
    for j in range(6): ex(ws[f'{WC[j]}{r}'], True); ws[f'{WC[j]}{r}'] = rt[j]
note(ws, f'B{E0 + 7}', 'With the default weights: Food and beverage processors 3.85 × 3.50 = 13.5 (Focus) and Construction contractors 3.15 × 3.50 = 11.0 (Focus); the focus is Food and beverage processors.', 28)
ws.merge_cells(f'B{E0 + 7}:N{E0 + 7}')
ws.freeze_panes = 'C14'

# ------------------------------------------------------------------ 2 Value proposition
VP = '2 Value proposition'
ws = sheet(VP, {'A': 3, 'B': 16, 'C': 58, 'D': 18, 'E': 14, 'F': 4, 'G': 50, 'H': 12}, '2 · Value proposition canvas',
           'For the focus segment. Mark the pains and gains that matter most as High; link each pain reliever to a pain and each gain creator to a gain.')
ws['B3'] = f'="Focus segment: "&IF({FOCUS}="","not chosen yet (see 1 Segments)",{FOCUS})'; ws['B3'].font = font(size=11, bold=True, color=NAVY); ws.merge_cells('B3:H3')
LISTS = [('jobs', 'Customer jobs', 'Job', None), ('pains', 'Pains', 'Pain', 'imp'), ('gains', 'Gains', 'Gain', 'imp'),
         ('offers', 'Products and services', 'Offer', None), ('rel', 'Pain relievers', 'Reliever', 'Pain'), ('cre', 'Gain creators', 'Creator', 'Gain')]
V = {}
r = 5
for key, title, lab, kind in LISTS:
    side = 'Customer profile · ' if key in ('jobs', 'pains', 'gains') else 'Your offer · '
    third = {'imp': 'Importance', 'Pain': 'Relieves which pain?', 'Gain': 'Creates which gain?'}.get(kind, '')
    hdr(ws, r, ['', side + title, third, 'Fit check' if kind == 'imp' else ''], start=2)
    ws.cell(row=r, column=7, value='Example (not counted)'); exhdr(ws, f'G{r}'); ws.merge_cells(f'G{r}:H{r}')
    r0 = r + 1
    for i in range(6):
        rr = r0 + i
        ws[f'B{rr}'] = f'{lab} {i + 1}' if key not in ('pains', 'gains') else f'{lab} {i + 1}'; out(ws[f'B{rr}'], bold=True)
        inp(ws[f'C{rr}'])
        if kind: inp(ws[f'D{rr}'], center=True)
        else: out(ws[f'D{rr}'])
        exv = EX_VP[key][i] if i < len(EX_VP[key]) else None
        ex(ws[f'G{rr}']); ex(ws[f'H{rr}'], True)
        if exv is not None:
            if isinstance(exv, tuple): ws[f'G{rr}'] = exv[0]; ws[f'H{rr}'] = exv[1]
            else: ws[f'G{rr}'] = exv
            if FILL:
                if isinstance(exv, tuple): ws[f'C{rr}'] = exv[0]; ws[f'D{rr}'] = exv[1]
                else: ws[f'C{rr}'] = exv
        ws.row_dimensions[rr].height = 20
    if kind == 'imp': dv_list(ws, ['High', 'Medium', 'Low'], f'D{r0}:D{r0 + 5}')
    elif kind: dv_list(ws, [f'{kind} {n}' for n in range(1, 7)], f'D{r0}:D{r0 + 5}')
    V[key] = (r0, r0 + 5)
    r = r0 + 7
pr0, pr1 = V['rel']; cr0, cr1 = V['cre']
for key, linkr, lab in (('pains', V['rel'], 'Pain'), ('gains', V['cre'], 'Gain')):
    a, b = V[key]
    for i in range(6):
        rr = a + i
        ws[f'E{rr}'] = (f'=IF(AND(D{rr}="High",TRIM(C{rr})<>""),IF(SUMPRODUCT(($D${linkr[0]}:$D${linkr[1]}="{lab} {i + 1}")*(TRIM($C${linkr[0]}:$C${linkr[1]})<>""))>0,"Addressed","Gap"),"")')
        out(ws[f'E{rr}'], center=True, bold=True)
    ws.conditional_formatting.add(f'E{a}:E{b}', CellIsRule(operator='equal', formula=['"Addressed"'], fill=fill('E3F1D0')))
    ws.conditional_formatting.add(f'E{a}:E{b}', CellIsRule(operator='equal', formula=['"Gap"'], fill=fill('FBE1DC')))
pa, pb = V['pains']; ga, gb = V['gains']
F0 = r
section(ws, f'B{F0}', 'Fit check')
ws[f'B{F0 + 1}'] = 'High-importance items'; ws[f'B{F0 + 1}'].font = font(bold=True)
ws[f'D{F0 + 1}'] = f'=COUNTIF(E{pa}:E{pb},"Addressed")+COUNTIF(E{pa}:E{pb},"Gap")+COUNTIF(E{ga}:E{gb},"Addressed")+COUNTIF(E{ga}:E{gb},"Gap")'
ws[f'B{F0 + 2}'] = 'Addressed by your offer'; ws[f'B{F0 + 2}'].font = font(bold=True)
ws[f'D{F0 + 2}'] = f'=COUNTIF(E{pa}:E{pb},"Addressed")+COUNTIF(E{ga}:E{gb},"Addressed")'
ws[f'B{F0 + 3}'] = 'Fit'; ws[f'B{F0 + 3}'].font = font(bold=True)
ws[f'D{F0 + 3}'] = f'=IF(D{F0 + 1}=0,"",D{F0 + 2}/D{F0 + 1})'; ws[f'D{F0 + 3}'].number_format = '0%'
for k in range(3): out(ws[f'D{F0 + 1 + k}'], center=True, bold=True); ws.merge_cells(f'B{F0 + 1 + k}:C{F0 + 1 + k}')
ws[f'B{F0 + 4}'] = f'=IF(D{F0 + 1}=0,"Mark at least one pain or gain as High to run the fit check.","Fit check: "&D{F0 + 2}&" of "&D{F0 + 1}&" high-importance pains and gains addressed. Gaps are marked in the Fit check column.")'
ws[f'B{F0 + 4}'].font = font(bold=True, color=NAVY); ws.merge_cells(f'B{F0 + 4}:H{F0 + 4}')
FITN, FITD = f"'{VP}'!$D${F0 + 2}", f"'{VP}'!$D${F0 + 1}"
# first gap helper: first Gap among pains then gains
ws[f'B{F0 + 5}'] = 'First gap'; ws[f'B{F0 + 5}'].font = font(bold=True)
ws[f'C{F0 + 5}'] = f'=IFERROR(INDEX(C{pa}:C{pb},MATCH("Gap",E{pa}:E{pb},0)),IFERROR(INDEX(C{ga}:C{gb},MATCH("Gap",E{ga}:E{gb},0)),"None"))'; out(ws[f'C{F0 + 5}'])
GAP1 = f"'{VP}'!$C${F0 + 5}"
T0 = F0 + 7
section(ws, f'B{T0}', 'Your value proposition in one sentence')
note(ws, f'B{T0 + 1}', 'The sentence uses your words. Copy a suggestion (taken from the canvas) into Your words if it fits, then edit until it reads well. A blank segment uses the focus segment; "unlike" is optional.')
ws.merge_cells(f'B{T0 + 1}:H{T0 + 1}')
hdr(ws, T0 + 2, ['Part', 'Your words', 'Suggestion'], start=2); ws.merge_cells(f'D{T0 + 2}:E{T0 + 2}'); exhdr(ws, f'G{T0 + 2}', 'Example (not counted)'); ws.merge_cells(f'G{T0 + 2}:H{T0 + 2}')
jo0, jo1 = V['jobs']; of0, of1 = V['offers']
def first(a, b): return f'IFERROR(TRIM(INDEX($C${a}:$C${b},MATCH(TRUE,INDEX(TRIM($C${a}:$C${b})<>"",0),0))),"")'
sugg = [('For (segment)', f'=IF({FOCUS}="","",{FOCUS})'),
        ('who (job or pain)', f'=IFERROR(TRIM(INDEX($C${pa}:$C${pb},MATCH(1,INDEX(($D${pa}:$D${pb}="High")*(TRIM($C${pa}:$C${pb})<>""),0),0))),IF({first(pa, pb)}<>"",{first(pa, pb)},{first(jo0, jo1)}))'),
        ('our (offer)', '=' + first(of0, of1)),
        ('(benefit)', f'=IF({first(pr0, pr1)}<>"",{first(pr0, pr1)},{first(cr0, cr1)})'),
        ('unlike (the alternative)', '="Optional: e.g. a named competitor, or doing it in-house"')]
for i, (lab, f) in enumerate(sugg):
    rr = T0 + 3 + i
    ws[f'B{rr}'] = lab; out(ws[f'B{rr}'], bold=True); inp(ws[f'C{rr}']); ws[f'D{rr}'] = f; out(ws[f'D{rr}']); ws[f'D{rr}'].font = font(color=MUTED); ws.merge_cells(f'D{rr}:E{rr}')
    ex(ws[f'G{rr}']); ws[f'G{rr}'] = EX_SENT[i]; ws.merge_cells(f'G{rr}:H{rr}'); put(ws[f'C{rr}'], EX_SENT[i]); ws.row_dimensions[rr].height = 30
ws[f'D{T0 + 7}'] = ''
P = [f'IF(TRIM(C{T0 + 3})<>"",TRIM(C{T0 + 3}),D{T0 + 3})'] + [f'TRIM(C{T0 + 3 + i})' for i in range(1, 5)]
PH = ['[segment]', '[job or pain]', '[offer]', '[benefit]', '[the alternative]']
PP = [f'IF({P[i]}="","{PH[i]}",{P[i]})' for i in range(5)]
SENT_R = T0 + 9
ws[f'B{SENT_R - 1}'] = 'Your value proposition'; ws[f'B{SENT_R - 1}'].font = font(bold=True, color=NAVY)
ws[f'B{SENT_R}'] = f'=IF(AND({P[1]}="",{P[2]}="",{P[3]}=""),"","For "&{PP[0]}&" who "&{PP[1]}&", our "&{PP[2]}&" "&{PP[3]}&IF({P[4]}="","",", unlike "&{P[4]})&".")'
ws[f'B{SENT_R}'].font = font(size=12, bold=True, color=NAVY); ws[f'B{SENT_R}'].alignment = WRAP; ws[f'B{SENT_R}'].fill = fill('E3F1D0'); ws.merge_cells(f'B{SENT_R}:H{SENT_R}'); ws.row_dimensions[SENT_R].height = 60
SENT = f"'{VP}'!$B${SENT_R}"
ws.freeze_panes = 'C5'

# ------------------------------------------------------------------ 3 Pricing
PRS = '3 Pricing'
ws = sheet(PRS, {'A': 3, 'B': 36, 'C': 44, 'D': 16, 'E': 16, 'F': 16, 'G': 18, 'H': 16, 'I': 20, 'J': 4, 'K': 12, 'L': 12}, '3 · Pricing check',
           'One product, service or typical order. Variable cost = what each extra unit costs you (materials, purchased goods, freight, commissions, card fees), not rent or salaries.')
hdr(ws, 4, ['Input', 'What to enter', 'Yours'], start=2); exhdr(ws, 'F4')
pin = [('item', 'Product, service or order', 'What one unit is', 'Average order', None), ('price', 'Current price ($)', 'Per unit, before tax', 500, '$#,##0.00'),
       ('vc', 'Variable cost ($)', 'Per unit', 400, '$#,##0.00'), ('units', 'Units a year', 'Optional, for dollar totals', 40000, '#,##0'),
       ('comp', 'Competitor reference price ($)', "Optional: the buyer's next best option", 490, '$#,##0.00'), ('ceil', 'Customer value ceiling ($)', 'Optional: what it is worth to the buyer', 560, '$#,##0.00')]
PR = {}
for i, (k, lab, hint, exv, fmt) in enumerate(pin):
    rr = 5 + i
    out(ws[f'B{rr}'], bold=True); ws[f'B{rr}'] = lab; out(ws[f'C{rr}']); ws[f'C{rr}'] = hint; ws[f'C{rr}'].font = font(size=9, color=MUTED)
    inp(ws[f'D{rr}'], center=True); ex(ws[f'F{rr}'], True); ws[f'F{rr}'] = exv; put(ws[f'D{rr}'], exv)
    if fmt: ws[f'D{rr}'].number_format = ws[f'F{rr}'].number_format = fmt
    PR[k] = f'$D${rr}'
ws.merge_cells('D5:E5')
dv_num(ws, 0, 1e9, 'D6:D7', 'Enter an amount of 0 or more.'); dv_num(ws, 0, 1e10, 'D8', 'Enter 0 or more units.'); dv_num(ws, 0, 1e9, 'D9:D10', 'Enter an amount of 0 or more.')
OK = f'AND(ISNUMBER({PR["price"]}),{PR["price"]}>0,ISNUMBER({PR["vc"]}))'
POS = f'AND({OK},{PR["price"]}-{PR["vc"]}>0)'
section(ws, 'B12', 'Contribution')
res = [('Contribution per unit (price − variable cost)', f'=IF({OK},{PR["price"]}-{PR["vc"]},"")', '$#,##0.00;-$#,##0.00'),
       ('Contribution margin (CM)', f'=IF({OK},({PR["price"]}-{PR["vc"]})/{PR["price"]},"")', '0.0%'),
       ('Total contribution a year', f'=IF(AND({OK},ISNUMBER({PR["units"]})),({PR["price"]}-{PR["vc"]})*{PR["units"]},"")', '$#,##0;-$#,##0')]
for i, (lab, f, fmt) in enumerate(res):
    rr = 13 + i; ws[f'B{rr}'] = lab; out(ws[f'B{rr}'], bold=True); ws.merge_cells(f'B{rr}:C{rr}'); ws[f'D{rr}'] = f; out(ws[f'D{rr}'], center=True, bold=True); ws[f'D{rr}'].number_format = fmt
CU, CMc, TOT = '$D$13', '$D$14', '$D$15'
ws['B16'] = f'=IF(NOT({OK}),"Enter a price above $0 and its variable cost to start.",IF(NOT({POS}),"The price is at or below the variable cost: every unit sold loses money before fixed costs.",""))'
ws['B16'].font = font(bold=True, color='9A2B17'); ws.merge_cells('B16:I16')
ws['B17'] = 'Price rise of p: volume you can afford to lose = p ÷ (CM + p).   Price cut of d: extra volume you must sell = d ÷ (CM − d).'
ws['B17'].font = font(bold=True, color=NAVY); ws.merge_cells('B17:I17')
ws['B18'] = f'=IF({POS},"A 5% rise at your "&TEXT({CMc},"0.0%")&" contribution margin can lose up to "&TEXT(0.05/({CMc}+0.05),"0.0%")&" of volume. A 5% cut "&IF({CMc}>0.05,"needs "&TEXT(0.05/({CMc}-0.05),"0.0%")&" more volume.","is at least as large as your contribution margin, so no extra volume can make up for it."),"")'
ws['B18'].font = font(size=10); ws.merge_cells('B18:I18')
section(ws, 'B20', 'Price change scenarios')
hdr(ws, 21, ['Scenario', 'Price change (%)', 'Volume change you expect (%)', 'New price', 'Contribution per unit', 'Volume change that keeps contribution the same', 'Units', 'Contribution change at your guess'], start=2)
ws.merge_cells('C21:C21')
ws['K21'] = 'Example %'; exhdr(ws, 'K21'); ws['L21'] = 'Example vol. %'; exhdr(ws, 'L21')
SC0 = 22
for i in range(4):
    rr = SC0 + i
    ws[f'B{rr}'] = f'Scenario {i + 1}'; out(ws[f'B{rr}'], bold=True)
    inp(ws[f'C{rr}'], center=True); ws[f'C{rr}'] = [2, 3, 5, -5][i]; inp(ws[f'D{rr}'], center=True); put(ws[f'D{rr}'], EX_SC[i][1])
    if FILL: ws[f'C{rr}'] = EX_SC[i][0]
    ws[f'C{rr}'].number_format = ws[f'D{rr}'].number_format = '0.0'
    ex(ws[f'K{rr}'], True); ws[f'K{rr}'] = EX_SC[i][0]; ex(ws[f'L{rr}'], True); ws[f'L{rr}'] = EX_SC[i][1]
    has = f'AND({OK},ISNUMBER(C{rr}))'
    ws[f'E{rr}'] = f'=IF({has},{PR["price"]}*(1+C{rr}/100),"")'
    ws[f'F{rr}'] = f'=IF({has},E{rr}-{PR["vc"]},"")'
    ws[f'G{rr}'] = f'=IF(AND({POS},ISNUMBER(C{rr})),IF(F{rr}>0,{CU}/F{rr}-1,"No volume is enough"),"")'
    ws[f'H{rr}'] = f'=IF(AND(ISNUMBER(G{rr}),ISNUMBER({PR["units"]})),{PR["units"]}*G{rr},"")'
    ws[f'I{rr}'] = (f'=IF(AND({POS},ISNUMBER(C{rr}),ISNUMBER(D{rr})),IF(ISNUMBER({PR["units"]}),F{rr}*{PR["units"]}*(1+D{rr}/100)-{TOT},F{rr}*(1+D{rr}/100)/{CU}-1),"")')
    ws[f'M{rr}'] = f'=IF(AND({POS},ISNUMBER(C{rr}),ISNUMBER(D{rr})),F{rr}*(1+D{rr}/100)/{CU}-1,"")'  # % change (hidden helper)
    for c_ in 'EFGHI': out(ws[f'{c_}{rr}'], center=True)
    ws[f'E{rr}'].number_format = ws[f'F{rr}'].number_format = '$#,##0.00'; ws[f'G{rr}'].number_format = '+0.0%;-0.0%;0.0%'; ws[f'H{rr}'].number_format = '+#,##0;-#,##0;0'
    ws[f'I{rr}'].number_format = '+$#,##0;-$#,##0;$0' if True else None
    ws.row_dimensions[rr].height = 22
ws.column_dimensions['M'].hidden = True
dv_num(ws, -50, 50, f'C{SC0}:C{SC0 + 3}', 'Price change must be from -50 to 50 (%).'); dv_num(ws, -100, 500, f'D{SC0}:D{SC0 + 3}', 'Expected volume change must be from -100 to 500 (%).')
ws.conditional_formatting.add(f'I{SC0}:I{SC0 + 3}', CellIsRule(operator='lessThan', formula=['0'], font=Font(name=F, color='9A2B17', bold=True)))
ws.conditional_formatting.add(f'I{SC0}:I{SC0 + 3}', CellIsRule(operator='greaterThan', formula=['0'], font=Font(name=F, color='3F6A0E', bold=True)))
ws[f'B{SC0 + 4}'] = 'Units blank: the last column shows the % change in contribution instead of dollars. A minus sign is a cut. Fixed costs do not change with a small price move, so the change in contribution is the change in profit.'
ws[f'B{SC0 + 4}'].font = font(size=9, italic=True, color=MUTED); ws.merge_cells(f'B{SC0 + 4}:I{SC0 + 4}'); ws[f'B{SC0 + 4}'].alignment = WRAP; ws.row_dimensions[SC0 + 4].height = 26
PK = SC0 + 6
ws[f'B{PK}'] = 'The scenario you plan (1 to 4)'; ws[f'B{PK}'].font = font(bold=True); inp(ws[f'D{PK}'], center=True); put(ws[f'D{PK}'], 2); ex(ws[f'F{PK}'], True); ws[f'F{PK}'] = 2
dv_1to(ws, 4, f'D{PK}')
PKOK = f'AND({POS},ISNUMBER($D${PK}))'
ws[f'B{PK + 1}'] = 'Planned price move'; ws[f'B{PK + 1}'].font = font(bold=True)
pc_, pv_ = f'INDEX($C${SC0}:$C${SC0 + 3},$D${PK})', f'INDEX($G${SC0}:$G${SC0 + 3},$D${PK})'
ws[f'C{PK + 1}'] = (f'=IF(NOT({PKOK}),"None chosen yet",IF({pc_}>0,"+",IF({pc_}<0,"-",""))&ABS({pc_})&"% to "&TEXT(INDEX($E${SC0}:$E${SC0 + 3},$D${PK}),"$#,##0.00")&'
                    f'IF(ISNUMBER({pv_}),IF({pc_}>0,"; can lose up to "&TEXT(-{pv_},"0.0%")&" of volume",IF({pc_}<0,"; needs "&TEXT({pv_},"0.0%")&" more volume","")),IF({pc_}<0,"; no volume is enough","")))')
out(ws[f'C{PK + 1}'], bold=True); ws.merge_cells(f'C{PK + 1}:I{PK + 1}')
MOVE = f"'{PRS}'!$C${PK + 1}"; PICKC = f"'{PRS}'!$D${PK}"
PKX = PKOK.replace('$D$', f"'{PRS}'!$D$")
NEWCU = f"IF({PKX},INDEX('{PRS}'!$F${SC0}:$F${SC0 + 3},'{PRS}'!$D${PK}),\"\")"
PCT_PICK = f"IF({PKX},INDEX('{PRS}'!$C${SC0}:$C${SC0 + 3},'{PRS}'!$D${PK}),\"\")"
C0 = PK + 3
section(ws, f'B{C0}', 'Price corridor')
cor = [('Cost floor (variable cost)', f'=IF({OK},{PR["vc"]},"")', '$#,##0.00'), ('Your price', f'=IF({OK},{PR["price"]},"")', '$#,##0.00'),
       ('Competitor reference', f'=IF(AND({OK},N({PR["comp"]})>0),{PR["comp"]},"")', '$#,##0.00'), ('Customer value ceiling', f'=IF(AND({OK},N({PR["ceil"]})>0),{PR["ceil"]},"")', '$#,##0.00'),
       ('Where your price sits (floor = 0%, ceiling = 100%)', f'=IF(AND(ISNUMBER(D{C0 + 4}),D{C0 + 4}>D{C0 + 1},D{C0 + 2}<=D{C0 + 4}),(D{C0 + 2}-D{C0 + 1})/(D{C0 + 4}-D{C0 + 1}),"")', '0%'),
       ('Room to the value ceiling', f'=IF(ISNUMBER(D{C0 + 5}),D{C0 + 4}-D{C0 + 2},"")', '$#,##0.00;-$#,##0.00'),
       ('Your price vs the competitor', f'=IF(ISNUMBER(D{C0 + 3}),(D{C0 + 2}-D{C0 + 3})/D{C0 + 3},"")', '+0.0%;-0.0%;0.0%'),
       ('Halfway between competitor and value ceiling (rule of thumb)', f'=IF(AND(ISNUMBER(D{C0 + 3}),ISNUMBER(D{C0 + 4})),IF(D{C0 + 4}>D{C0 + 3},(D{C0 + 3}+D{C0 + 4})/2,""),"")', '$#,##0.00')]
for i, (lab, f, fmt) in enumerate(cor):
    rr = C0 + 1 + i; ws[f'B{rr}'] = lab; out(ws[f'B{rr}'], bold=True); ws.merge_cells(f'B{rr}:C{rr}'); ws[f'D{rr}'] = f; out(ws[f'D{rr}'], center=True); ws[f'D{rr}'].number_format = fmt
ws[f'B{C0 + 9}'] = f'=IF(AND(ISNUMBER(D{C0 + 4}),ISNUMBER(D{C0 + 1})),IF(D{C0 + 4}<=D{C0 + 1},"The value ceiling is at or below your variable cost: the offer is not worth its cost to this buyer, or the value estimate is too low.",IF(D{C0 + 2}>D{C0 + 4},"Your price is above the value ceiling you entered: either the buyer values the offer more than you think, or you risk losing them on price.","")),"")'
ws[f'B{C0 + 9}'].font = font(bold=True, color='9A2B17'); ws.merge_cells(f'B{C0 + 9}:I{C0 + 9}')
ws[f'B{C0 + 10}'] = (f'=IF(ISNUMBER(D{C0 + 3}),IF(D{C0 + 3}<=D{C0 + 1},"The competitor reference is at or below your variable cost: you cannot win on price alone here, so compete on the value proposition.",'
                     f'IF(AND(ISNUMBER(D{C0 + 4}),D{C0 + 4}<=D{C0 + 3},D{C0 + 4}>D{C0 + 1}),"The value ceiling is at or below the competitor reference, so there is no halfway point. Check the value estimate.","")),"")')
ws[f'B{C0 + 10}'].font = font(bold=True, color='9A2B17'); ws.merge_cells(f'B{C0 + 10}:I{C0 + 10}')
note(ws, f'B{C0 + 11}', 'Pricing between the competitor reference and the value ceiling, sharing the extra value with the customer, is a common rule of thumb and a starting point to test, not a rule.')
ws.merge_cells(f'B{C0 + 11}:I{C0 + 11}')
COMPC, CEILC = f"'{PRS}'!$D${C0 + 3}", f"'{PRS}'!$D${C0 + 4}"
ws.freeze_panes = 'B5'

# ------------------------------------------------------------------ 4 Sales funnel
FN = '4 Sales funnel'
ws = sheet(FN, {'A': 3, 'B': 40, 'C': 46, 'D': 16, 'E': 4, 'F': 16}, '4 · Sales funnel',
           'Use the same period for every number, usually the last 12 months. Set your own stage targets; the sheet does not assume industry benchmarks.')
hdr(ws, 4, ['Input', 'What to enter', 'Yours'], start=2); exhdr(ws, 'F4')
fin = [('leads', 'Leads', 'Enquiries and contacts in the period', 600, '#,##0'), ('qual', 'Qualified', 'Leads that fit and have a real need', 240, '#,##0'),
       ('prop', 'Proposals or quotes', 'Proposals or quotes sent', 120, '#,##0'), ('won', 'Won', 'New customers won', 36, '#,##0'),
       ('tq', 'Target: leads → qualified (%)', 'Your own target', 40, '0.0'), ('tp', 'Target: qualified → proposal (%)', 'Your own target', 60, '0.0'), ('tw', 'Target: proposal → won (%)', 'Your own target', 40, '0.0'),
       ('deal', 'Average deal size ($)', 'Value of a won deal', 24000, '$#,##0'), ('cycle', 'Sales cycle (days)', 'First contact to signed order', 75, '0'),
       ('mkt', 'Marketing cost ($)', 'In the same period: ads, events, website, staff time', 78000, '$#,##0'), ('sales', 'Sales cost ($)', 'Salaries, commissions, travel for new business', 210000, '$#,##0'),
       ('buy', 'Average purchase ($)', 'Blank = deal size', 500, '$#,##0.00'), ('freq', 'Purchases a year', 'Per customer', 48, '0.0'),
       ('mg', 'Margin (%)', 'Blank = contribution margin from 3 Pricing', None, '0.0'), ('ret', 'Customers kept each year (%)', 'Retention, 0 to 99', 85, '0.0'), ('yrs', 'Years to count', '1 to 30 (blank = 5)', 5, '0')]
N = {}
for i, (k, lab, hint, exv, fmt) in enumerate(fin):
    rr = 5 + i + (1 if i >= 4 else 0) + (1 if i >= 7 else 0) + (1 if i >= 11 else 0)
    ws[f'B{rr}'] = lab; out(ws[f'B{rr}'], bold=True); ws[f'C{rr}'] = hint; out(ws[f'C{rr}']); ws[f'C{rr}'].font = font(size=9, color=MUTED)
    inp(ws[f'D{rr}'], center=True); ex(ws[f'F{rr}'], True); ws[f'F{rr}'] = exv if exv is not None else '(blank)'; put(ws[f'D{rr}'], exv)
    ws[f'D{rr}'].number_format = ws[f'F{rr}'].number_format = fmt
    N[k] = f'$D${rr}'
    lim = {'leads': (0, 1e8, 1), 'qual': (0, 1e8, 1), 'prop': (0, 1e8, 1), 'won': (0, 1e8, 1), 'tq': (0, 100, 0), 'tp': (0, 100, 0), 'tw': (0, 100, 0), 'deal': (0, 1e9, 0), 'cycle': (0, 3650, 1),
           'mkt': (0, 1e10, 0), 'sales': (0, 1e10, 0), 'buy': (0, 1e9, 0), 'freq': (0, 1000, 0), 'mg': (0, 100, 0), 'ret': (0, 99, 0), 'yrs': (1, 30, 1)}[k]
    dv_num(ws, int(lim[0]), int(lim[1]), f'D{rr}', f'Enter {"a whole number" if lim[2] else "a number"} from {int(lim[0])} to {int(lim[1]):,}.', whole=bool(lim[2]))
O = 26
section(ws, f'B{O}', 'Conversion and the stage to fix first')
hdr(ws, O + 1, ['Stage', 'Conversion now', 'Your target', 'Extra customers at target'], start=2)
STG = ['Leads → qualified', 'Qualified → proposal', 'Proposal → won']
cnt = [N['leads'], N['qual'], N['prop'], N['won']]; tg = [N['tq'], N['tp'], N['tw']]
for i in range(3):
    rr = O + 2 + i
    ws[f'B{rr}'] = STG[i]; out(ws[f'B{rr}'], bold=True)
    ws[f'C{rr}'] = f'=IF(AND(ISNUMBER({cnt[i]}),{cnt[i]}>0,ISNUMBER({cnt[i + 1]})),{cnt[i + 1]}/{cnt[i]},"")'
    ws[f'D{rr}'] = f'=IF(ISNUMBER({tg[i]}),{tg[i]}/100,"")'
    X = [f'D{O + 2 + j}' if j == i else f'C{O + 2 + j}' for j in range(3)]
    ws[f'E{rr}'] = (f'=IF(AND(ISNUMBER(D{rr}),ISNUMBER(C{rr})),IF(COUNT($C${O + 2}:$C${O + 4})=3,ROUND({N["leads"]}*{X[0]}*{X[1]}*{X[2]}-{N["won"]},9),'
                    f'IF(AND(C{rr}>0,ISNUMBER({N["won"]})),ROUND({N["won"]}*(D{rr}/C{rr}-1),9),"")),"")')
    ws[f'H{rr}'] = f'=IF(AND(ISNUMBER(D{rr}),ISNUMBER(C{rr})),IF(AND(D{rr}>0,C{rr}<D{rr}),C{rr}/D{rr},""),"")'  # hidden helper: how far below target
    for c_ in 'CDE': out(ws[f'{c_}{rr}'], center=True)
    ws[f'C{rr}'].number_format = '0.0%'; ws[f'D{rr}'].number_format = '0%'; ws[f'E{rr}'].number_format = '0.0;-0.0'
ws.column_dimensions['E'].width = 18
ws.column_dimensions['H'].hidden = True
G = f'E{O + 2}:E{O + 4}'; RT = f'C{O + 2}:C{O + 4}'; TG = f'D{O + 2}:D{O + 4}'; BH = f'H{O + 2}:H{O + 4}'
cn = [N['leads'], N['qual'], N['prop'], N['won']]
BADC = 'OR(' + ','.join(f'AND(ISNUMBER({cn[i]}),ISNUMBER({cn[i + 1]}),{cn[i + 1]}>{cn[i]})' for i in range(3)) + ')'
fo = [('Fix first (stage)', f'=IF({BADC},"Check the counts: a later stage is larger than the one before it",IF(AND(COUNT({G})>0,MAX({G})>0),INDEX(B{O + 2}:B{O + 4},MATCH(MAX({G}),{G},0)),'
                             f'IF(COUNT({BH})>0,INDEX(B{O + 2}:B{O + 4},MATCH(MIN({BH}),{BH},0))&" (furthest below target; another stage is at 0% or has no count)",'
                             f'IF(SUMPRODUCT(ISNUMBER({RT})*ISNUMBER({TG}))>0,"Every stage with a target is at or above it",IF(COUNT({RT})>0,INDEX(B{O + 2}:B{O + 4},MATCH(MIN({RT}),{RT},0))&" (biggest drop; set targets to compare)","")))))', None),
      ('Extra customers if that stage reaches its target', f'=IF(ISNUMBER(MATCH(C{O + 6},B{O + 2}:B{O + 4},0)),MAX({G}),"")', '0.0'),
      ('Extra won deals ($)', f'=IF(AND(ISNUMBER(D{O + 7}),ISNUMBER({N["deal"]})),D{O + 7}*{N["deal"]},"")', '$#,##0'),
      ('Overall: leads that become customers', f'=IF(AND(ISNUMBER({N["leads"]}),{N["leads"]}>0,ISNUMBER({N["won"]})),{N["won"]}/{N["leads"]},"")', '0.0%'),
      ('Won deals ($)', f'=IF(AND(ISNUMBER({N["won"]}),ISNUMBER({N["deal"]})),{N["won"]}*{N["deal"]},"")', '$#,##0')]
for i, (lab, f, fmt) in enumerate(fo):
    rr = O + 6 + i; ws[f'B{rr}'] = lab; out(ws[f'B{rr}'], bold=True); ws[f'C{rr}'] = f; out(ws[f'C{rr}'], center=True, bold=i == 0)
    if fmt: ws[f'C{rr}'].number_format = fmt
    ws.merge_cells(f'C{rr}:E{rr}') if i == 0 else None
# fix C{O+7} reference used by row O+8
ws[f'C{O + 8}'] = f'=IF(AND(ISNUMBER(C{O + 7}),ISNUMBER({N["deal"]})),C{O + 7}*{N["deal"]},"")'
FIXS, EXTRA = f"'{FN}'!$C${O + 6}", f"'{FN}'!$C${O + 7}"
ws[f'B{O + 11}'] = (f'=IFERROR(CHOOSE(MATCH(TRUE,INDEX(LEFT(C{O + 6},LEN(B{O + 2}:B{O + 4}))=B{O + 2}:B{O + 4},0),0),'
                    '"Qualify faster: add a short qualifying question to the enquiry form and reply to every enquiry within one working day.",'
                    '"Turn more qualified leads into proposals: a needs call or site visit before quoting, and a standard proposal template that is quick to fill in.",'
                    '"Win more proposals: follow up every quote within two working days, show references from the same segment, and review every loss."),"")')
ws[f'B{O + 11}'].font = font(bold=True, color=NAVY); ws.merge_cells(f'B{O + 11}:F{O + 11}'); ws[f'B{O + 11}'].alignment = WRAP; ws.row_dimensions[O + 11].height = 28
ws.conditional_formatting.add(f'B{O + 2}:E{O + 4}', FormulaRule(formula=[f'$B{O + 2}=LEFT($C${O + 6},LEN($B{O + 2}))'], fill=fill('FDF1EE')))
L0 = O + 13
section(ws, f'B{L0}', 'Customer acquisition cost and lifetime value')
cost = f'IF(OR(ISNUMBER({N["mkt"]}),ISNUMBER({N["sales"]})),N({N["mkt"]})+N({N["sales"]}),"")'
lt = [('Marketing + sales cost', f'={cost}', '$#,##0'),
      ('Customer acquisition cost (CAC) = cost ÷ new customers', f'=IF(AND(ISNUMBER(C{L0 + 1}),ISNUMBER({N["won"]})),IF({N["won"]}>0,C{L0 + 1}/{N["won"]},""),"")', '$#,##0'),
      ('Average purchase used', f'=IF(ISNUMBER({N["buy"]}),{N["buy"]},IF(ISNUMBER({N["deal"]}),{N["deal"]},""))', '$#,##0.00'),
      ('Margin used', f"=IF(ISNUMBER({N['mg']}),{N['mg']}/100,IF(ISNUMBER('{PRS}'!{CMc}),IF('{PRS}'!{CMc}>0,'{PRS}'!{CMc},\"\"),\"\"))", '0.0%'),
      ('Margin a year per customer = purchase × purchases a year × margin', f'=IF(AND(ISNUMBER(C{L0 + 3}),ISNUMBER({N["freq"]}),ISNUMBER(C{L0 + 4}),ISNUMBER({N["ret"]})),C{L0 + 3}*{N["freq"]}*C{L0 + 4},"")', '$#,##0'),
      ('Years of margin = (1 − r^N) ÷ (1 − r); year 1 counts in full', f'=IF(ISNUMBER(C{L0 + 5}),IF({N["ret"]}>0,(1-({N["ret"]}/100)^IF(ISNUMBER({N["yrs"]}),{N["yrs"]},5))/(1-{N["ret"]}/100),1),"")', '0.00'),
      ('Customer lifetime value (LTV)', f'=IF(ISNUMBER(C{L0 + 6}),C{L0 + 5}*C{L0 + 6},"")', '$#,##0'),
      ('LTV:CAC (rule of thumb: 3 : 1 or better)', f'=IF(AND(ISNUMBER(C{L0 + 7}),ISNUMBER(C{L0 + 2})),IF(C{L0 + 2}>0,C{L0 + 7}/C{L0 + 2},""),"")', '0.00" : 1"'),
      ('CAC payback (months)', f'=IF(AND(ISNUMBER(C{L0 + 2}),ISNUMBER(C{L0 + 5})),IF(C{L0 + 5}>0,C{L0 + 2}/(C{L0 + 5}/12),""),"")', '0.0')]
for i, (lab, f, fmt) in enumerate(lt):
    rr = L0 + 1 + i; ws[f'B{rr}'] = lab; out(ws[f'B{rr}'], bold=True); ws[f'C{rr}'] = f; out(ws[f'C{rr}'], center=True, bold=i in (1, 6, 7)); ws[f'C{rr}'].number_format = fmt
CAC, LTV, RATIO = f"'{FN}'!$C${L0 + 2}", f"'{FN}'!$C${L0 + 7}", f"'{FN}'!$C${L0 + 8}"
ws[f'B{L0 + 10}'] = (f'=IF(NOT(ISNUMBER(C{L0 + 8})),"",IF(C{L0 + 8}>=3,"Each customer earns back what it cost to win several times over.",IF(C{L0 + 8}>=1,"Customers pay back what they cost to win, but below the common 3 : 1 rule of thumb. Raise conversion, keep customers longer or cut the cost of winning them.",'
                     '"A new customer earns back less than it cost to win. Fix this before spending more on marketing."))&" The 3 : 1 figure is a rule of thumb, not a benchmark for your industry.")')
ws[f'B{L0 + 10}'].font = font(bold=True, color=NAVY); ws.merge_cells(f'B{L0 + 10}:F{L0 + 10}'); ws[f'B{L0 + 10}'].alignment = WRAP; ws.row_dimensions[L0 + 10].height = 30
ws[f'D{L0 + 2}'] = f'=IF(ISNUMBER(C{L0 + 1}),IF(N({N["won"]})=0,"needs at least one new customer won",""),"")'; ws[f'D{L0 + 2}'].font = font(size=9, italic=True, color=MUTED)
note(ws, f'B{L0 + 11}', 'r = share of customers kept each year; N = years counted. Year 1 counts in full; each later year counts only the customers still kept (r, r², ...). LTV is not discounted for the time value of money. Example: $500 × 48 × 20% = $4,800 a year; × 3.71 years = $17,801; CAC $8,000; LTV:CAC 2.23 : 1.')
ws.merge_cells(f'B{L0 + 11}:F{L0 + 11}'); ws.row_dimensions[L0 + 11].height = 40
ws.freeze_panes = 'B5'

# ------------------------------------------------------------------ 5 Market plan
PL = '5 Market plan'
ws = sheet(PL, {'A': 3, 'B': 46, 'C': 20, 'D': 20, 'E': 22, 'F': 22}, '5 · Market plan', 'Everything on one page, pulled from the other tabs. Add three to five actions with an owner and a due date.')
ws['B3'] = f"=IF(TRIM('{SG}'!C4)=\"\",\"Your business\",'{SG}'!C4)&IF('{SG}'!C5<>\"\",\" · \"&'{SG}'!C5,\"\")"; ws['B3'].font = font(size=12, bold=True, color=NAVY); ws.merge_cells('B3:F3')
section(ws, 'B5', 'Value proposition')
ws['B6'] = f'=IF({SENT}="","Not written yet (2 Value proposition).",{SENT})'; ws['B6'].font = font(size=11, bold=True, color=NAVY); ws['B6'].alignment = WRAP; ws['B6'].fill = fill('E3F1D0'); ws.merge_cells('B6:F6'); ws.row_dimensions[6].height = 48
section(ws, 'B8', 'Focus segment')
ws['B9'] = f'=IF({FOCUS}="","No segments scored.",{FOCUS}&" ("&{FOCUSQ}&")")'; ws['B9'].font = font(bold=True); ws.merge_cells('B9:F9')
hdr(ws, 10, ['Segment', 'Attractiveness', 'Ability to win', 'Score', 'Where it sits'], start=2)
for k in range(6):
    rr = 11 + k; src = RK0 + k
    for c_, s_ in zip('BCDEF', 'BCDEF'):
        ws[f'{c_}{rr}'] = f"=IF('{SG}'!{s_}{src}=\"\",\"\",'{SG}'!{s_}{src})"; out(ws[f'{c_}{rr}'], center=c_ != 'B')
    ws[f'C{rr}'].number_format = ws[f'D{rr}'].number_format = '0.00'; ws[f'E{rr}'].number_format = '0.0'
section(ws, 'B18', 'Value proposition fit')
ws['B19'] = f'=IF({FITD}=0,"No pains or gains marked High.",{FITN}&" of "&{FITD}&" high-importance pains and gains addressed ("&TEXT({FITN}/{FITD},"0%")&"). First gap: "&{GAP1})'
ws['B19'].alignment = WRAP; ws.merge_cells('B19:F19'); ws.row_dimensions[19].height = 30
section(ws, 'B21', 'Price')
pp = [('Price', f"=IF('{PRS}'!{PR['price']}=\"\",\"–\",'{PRS}'!{PR['price']})", '$#,##0.00'), ('Contribution margin', f"=IF('{PRS}'!{CMc}=\"\",\"–\",'{PRS}'!{CMc})", '0.0%'),
      ('Contribution per unit', f"=IF('{PRS}'!{CU}=\"\",\"–\",'{PRS}'!{CU})", '$#,##0.00'), ('Competitor reference', f'=IF({COMPC}="","–",{COMPC})', '$#,##0.00'),
      ('Value ceiling', f'=IF({CEILC}="","–",{CEILC})', '$#,##0.00'), ('Price move', f'={MOVE}', None)]
for i, (lab, f, fmt) in enumerate(pp):
    rr = 22 + i; ws[f'B{rr}'] = lab; out(ws[f'B{rr}'], bold=True); ws[f'C{rr}'] = f; out(ws[f'C{rr}'], center=i < 5)
    if fmt: ws[f'C{rr}'].number_format = fmt
    ws.merge_cells(f'C{rr}:F{rr}')
section(ws, 'B29', 'Sales funnel')
fp = [('Leads → qualified', f"='{FN}'!C{O + 2}", '0.0%'), ('Qualified → proposal', f"='{FN}'!C{O + 3}", '0.0%'), ('Proposal → won', f"='{FN}'!C{O + 4}", '0.0%'),
      ('Fix first', f'={FIXS}', None), ('CAC', f'={CAC}', '$#,##0'), ('LTV', f'={LTV}', '$#,##0'), ('LTV:CAC', f'={RATIO}', '0.00" : 1"')]
for i, (lab, f, fmt) in enumerate(fp):
    rr = 30 + i; ws[f'B{rr}'] = lab; out(ws[f'B{rr}'], bold=True); ws[f'C{rr}'] = f; out(ws[f'C{rr}'], center=True)
    if fmt: ws[f'C{rr}'].number_format = fmt
    if i < 3: ws[f'D{rr}'] = f"=IF('{FN}'!D{O + 2 + i}=\"\",\"\",\"target \"&TEXT('{FN}'!D{O + 2 + i},\"0%\"))"; out(ws[f'D{rr}'])
    ws.merge_cells(f'C{rr}:C{rr}') if i else None
ws.merge_cells('C33:F33')
A0 = 38
section(ws, f'B{A0}', 'Actions (three to five)')
hdr(ws, A0 + 1, ['Action', 'Owner', 'Due'], start=2); ws.merge_cells(f'B{A0 + 1}:C{A0 + 1}'); ws[f'B{A0 + 1}'].value = 'Action'
ws.cell(row=A0 + 1, column=4).value = 'Owner'; ws.cell(row=A0 + 1, column=5).value = 'Due'
for c_ in 'DE': ws[f'{c_}{A0 + 1}'].font = font(bold=True, color='FFFFFF'); ws[f'{c_}{A0 + 1}'].fill = fill(BLUE); ws[f'{c_}{A0 + 1}'].alignment = CENTER
for j in range(5):
    rr = A0 + 2 + j
    inp(ws[f'B{rr}']); ws.merge_cells(f'B{rr}:C{rr}'); inp(ws[f'D{rr}']); inp(ws[f'E{rr}']); ws.row_dimensions[rr].height = 30
    if FILL and j < len(EX_ACTS): ws[f'B{rr}'], ws[f'D{rr}'], ws[f'E{rr}'] = EX_ACTS[j]
ws[f'B{A0 + 7}'] = f'=IF(COUNTA(B{A0 + 2}:B{A0 + 6})<3,"Add "&(3-COUNTA(B{A0 + 2}:B{A0 + 6}))&" more action(s) to reach three.","")'; ws[f'B{A0 + 7}'].font = font(bold=True, color='7A4E0E')
note(ws, f'B{A0 + 8}', 'Example: Build a list of 40 food and beverage plants and book 10 site walks · Sales manager · 31 January.'); ws.merge_cells(f'B{A0 + 8}:F{A0 + 8}')
K0p = A0 + 10
section(ws, f'B{K0p}', 'KPIs to track')
hdr(ws, K0p + 1, ['KPI', 'Now', 'Target'], start=2)
fixrow = f"MATCH(LEFT({FIXS},LEN('{FN}'!B{O + 2})),'{FN}'!B{O + 2}:B{O + 4},0)"
kp = [(f'=IFERROR(INDEX(\'{FN}\'!B{O + 2}:B{O + 4},MATCH(TRUE,INDEX(LEFT({FIXS},LEN(\'{FN}\'!B{O + 2}:B{O + 4}))=\'{FN}\'!B{O + 2}:B{O + 4},0),0))&" conversion","Conversion at the stage to fix")',
       f'=IFERROR(INDEX(\'{FN}\'!C{O + 2}:C{O + 4},MATCH(TRUE,INDEX(LEFT({FIXS},LEN(\'{FN}\'!B{O + 2}:B{O + 4}))=\'{FN}\'!B{O + 2}:B{O + 4},0),0)),"–")',
       f'=IFERROR(IF(INDEX(\'{FN}\'!D{O + 2}:D{O + 4},MATCH(TRUE,INDEX(LEFT({FIXS},LEN(\'{FN}\'!B{O + 2}:B{O + 4}))=\'{FN}\'!B{O + 2}:B{O + 4},0),0))="","set a target",INDEX(\'{FN}\'!D{O + 2}:D{O + 4},MATCH(TRUE,INDEX(LEFT({FIXS},LEN(\'{FN}\'!B{O + 2}:B{O + 4}))=\'{FN}\'!B{O + 2}:B{O + 4},0),0))),"–")', '0.0%', '0%'),
      ('New customers won', f"=IF(ISNUMBER('{FN}'!{N['won']}),'{FN}'!{N['won']},\"–\")", f"=IF(AND(ISNUMBER('{FN}'!{N['won']}),ISNUMBER({EXTRA})),'{FN}'!{N['won']}+{EXTRA},\"track monthly\")", '#,##0', '#,##0'),
      ('Customer acquisition cost', f'=IF(ISNUMBER({CAC}),{CAC},"–")', 'track monthly', '$#,##0', None),
      ('LTV:CAC', f'=IF(ISNUMBER({RATIO}),{RATIO},"–")', '3 : 1 (rule of thumb)', '0.00" : 1"', None),
      ('Contribution per unit', f"=IF(ISNUMBER('{PRS}'!{CU}),IF('{PRS}'!{CU}>0,'{PRS}'!{CU},\"–\"),\"–\")", f'=IF(ISNUMBER({NEWCU}),{NEWCU},"hold or improve")', '$#,##0.00', '$#,##0.00'),
      (f'=IF({FOCUS}="","Share of new customers from the focus segment","Share of new customers from "&{FOCUS})', 'measure it', 'rising each quarter', None, None)]
for i, (a, b, c, fb, fc) in enumerate(kp):
    rr = K0p + 2 + i; ws[f'B{rr}'] = a; ws[f'C{rr}'] = b; ws[f'D{rr}'] = c
    out(ws[f'B{rr}'], bold=True); out(ws[f'C{rr}'], center=True); out(ws[f'D{rr}'], center=True)
    if fb: ws[f'C{rr}'].number_format = fb
    if fc: ws[f'D{rr}'].number_format = fc
N0 = K0p + 9
section(ws, f'B{N0}', 'The next 90 days')
nd = [('Days 1–30', f'="Agree the focus segment and the value proposition with the team"&IF({FOCUS}="",""," ("&{FOCUS}&")")&", and put the sentence into the website, proposals and sales scripts. Start the actions above."'),
      ('Days 31–60', f'=IF(AND(ISNUMBER({PCT_PICK}),N({PCT_PICK})>0),"Give customers notice of the "&{PCT_PICK}&"% price increase and brief the sales team on how to explain it. ","Test your pricing on new quotes before changing list prices. ")&IFERROR("Work on the "&LOWER(INDEX(\'{FN}\'!B{O + 2}:B{O + 4},MATCH(TRUE,INDEX(LEFT({FIXS},LEN(\'{FN}\'!B{O + 2}:B{O + 4}))=\'{FN}\'!B{O + 2}:B{O + 4},0),0)))&" stage and count it every week.","Start counting leads, proposals and wins every week.")'),
      ('Days 61–90', 'Compare the KPIs with the start, re-score the segments with what you have learned, and update this plan for the next quarter.')]
for i, (a, b) in enumerate(nd):
    rr = N0 + 1 + i; ws[f'B{rr}'] = a; ws[f'B{rr}'].font = font(bold=True); ws[f'B{rr}'].alignment = WRAP
    ws[f'C{rr}'] = b; ws.merge_cells(f'C{rr}:F{rr}'); ws[f'C{rr}'].alignment = WRAP; ws.row_dimensions[rr].height = 32
note(ws, f'B{N0 + 5}', 'Made with the Chmltech Market & Customer Toolkit · chmltech.com/market-customer-toolkit · A planning aid; not legal, tax or financial advice.')
ws.merge_cells(f'B{N0 + 5}:F{N0 + 5}')
ws.page_setup.orientation = 'portrait'

for name in ('How to use', SG, VP, PRS, FN, PL):
    wb[name].page_setup.fitToHeight = 1 if name != VP else 0
for w in wb.worksheets:
    if w.title == 'Cover': continue
    w.protection.sheet = True
    w.protection.formatColumns = False; w.protection.formatRows = False; w.protection.formatCells = False
    w.protection.selectLockedCells = False; w.protection.selectUnlockedCells = False
wb.properties.title = 'Chmltech Market & Customer Toolkit'; wb.properties.creator = 'Chmltech Ltd.'
wb.save(OUT); print('saved', OUT)
