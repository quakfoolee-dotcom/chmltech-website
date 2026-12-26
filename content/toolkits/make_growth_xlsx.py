"""Chmltech Corporate Strategy & Growth Toolkit workbook (V2, red-team fixes).
Sheets: Cover, How to use, 1 Portfolio, 2 Growth options, 3 Export markets, 4 Make buy or partner, 5 Growth plan.
Formulas mirror assets/js/growth-toolkit.js (growth-share quadrants, Ansoff scores with risk weighting, export market scores,
make-buy-partner points). Scores use ROUND(ROUND(x,6),0), as the page does.
Run: python3 content/toolkits/make_growth_xlsx.py            -> /mnt/user-data/outputs/Chmltech_Corporate_Strategy_Growth_Toolkit_V2.xlsx
     GR_FILL=/tmp/x.xlsx python3 content/toolkits/make_growth_xlsx.py  -> a copy with the example typed into the input cells (for checking)."""
import os
FILL = os.environ.get('GR_FILL')
exec(open('/home/claude/build/xlsx_helpers_ai.py').read()
     .replace('Chmltech_Digital_AI_Adoption_Toolkit_V1.xlsx', 'Chmltech_Corporate_Strategy_Growth_Toolkit_V2.xlsx')
     .replace("VER = 'V1 · December 2026'", "VER = 'V2 · December 2026'")
     .replace('Chmltech Digital and AI Adoption Toolkit · chmltech.com/digital-ai-adoption-toolkit', 'Chmltech Corporate Strategy and Growth Toolkit · chmltech.com/corporate-strategy-growth-toolkit'))
if FILL: OUT = FILL
from openpyxl.chart import ScatterChart, Reference, Series
from openpyxl.chart.marker import Marker
from openpyxl.chart.shapes import GraphicalProperties

INDS = ['Manufacturing', 'Distribution and wholesale', 'Construction and trades', 'Retail and e-commerce', 'Food and beverage', 'Professional services', 'Technology', 'Health care', 'Other']
BOXES = [('Market penetration', 1.00, 'Sell more of what you sell now, to the customers and regions you already serve', 'Lowest risk'),
         ('Product development', 0.85, 'New products or services for the customers you already serve', 'Medium risk'),
         ('Market development', 0.85, 'What you sell now, in new regions, countries or customer groups', 'Medium risk'),
         ('Diversification', 0.70, 'New products for new customers', 'Highest risk')]
MK = [('United States', 'CUSMA', 'Yes', 5, 5, 3, 2), ('Mexico', 'CUSMA and CPTPP', 'Yes', 4, 2, 3, 4),
      ('United Kingdom', 'CUKTCA, and CPTPP since 1 September 2026', 'Yes', 3, 5, 3, 4), ('Germany', 'CETA', 'Yes', 3, 3, 2, 4),
      ('France', 'CETA', 'Yes', 3, 2, 2, 4), ('Netherlands', 'CETA', 'Yes', 3, 4, 2, 4), ('Ireland', 'CETA', 'Yes', 3, 5, 2, 4),
      ('Japan', 'CPTPP', 'Yes', 2, 2, 2, 4), ('South Korea', 'CKFTA', 'Yes', 2, 2, 2, 4), ('Australia', 'CPTPP', 'Yes', 2, 5, 3, 4),
      ('Vietnam', 'CPTPP', 'Yes', 2, 2, 2, 4), ('Singapore', 'CPTPP', 'Yes', 2, 5, 4, 5), ('Chile', 'Canada–Chile FTA and CPTPP', 'Yes', 2, 2, 3, 4),
      ('India', 'None in force (CEPA talks concluded December 2026; not yet in force)', 'No', 2, 4, 2, 2)]
MBF = [('Control', 'How much control do you need over quality, know-how and the customer?', [('High', (2, 2, 0)), ('Some', (1, 1, 1)), ('Little', (0, 0, 2))]),
       ('Speed', 'How soon do you need to be selling?', [('Within 6 months', (0, 2, 2)), ('6 to 18 months', (1, 1, 2)), ('No rush', (2, 0, 1))]),
       ('Capability', 'Do you have the skills, equipment and people today?', [('Mostly yes', (2, 0, 1)), ('Partly', (1, 1, 2)), ('No', (0, 2, 2))]),
       ('Cost and cash', 'How much cash can you put in up front?', [('Plenty', (1, 2, 1)), ('Some', (2, 0, 1)), ('Very little', (0, 0, 2))]),
       ('Risk', 'How uncertain is demand for it?', [('Low: demand is proven', (1, 2, 0)), ('Medium', (1, 1, 1)), ('High: not yet proven', (1, 0, 2))]),
       ('Strategic importance', 'How central is it to your future?', [('Core to our future', (2, 1, 0)), ('Important', (1, 1, 1)), ('A side bet', (0, 0, 2))])]
ROUTES = [('Build in-house', 'Hire, train, equip and develop it yourselves. The most control and margin, but the slowest, and you carry all the risk.'),
          ('Buy or acquire', 'Buy a business, a product line, a customer list or licence rights outright. The fastest way to scale, but the most cash up front and real integration risk.'),
          ('Partner or license', 'Work with a distributor, agent, licensor, contract manufacturer or joint-venture partner. Fast and light on cash; you share margin and control.')]
KPIS = ['Revenue against the growth target, monthly', 'Gross margin % by product or service', 'Revenue from new products, services or markets',
        'Share of revenue from outside your home province', 'Number of active dealers, distributors or partners', 'Sales pipeline value and win rate',
        'Share of revenue from your largest customer', 'Cash conversion cycle (days)']
# The example (same as the page's "Try it with an example")
EX_BIZ = ('Coastline Windows & Doors (example)', 'Manufacturing', '10–49', 6000000, 10000000, 2030)
EX_PRODS = [('Vinyl windows for BC home builders', 2700000, 28, 2, 1.4), ('Replacement windows for renovations', 1300000, 34, 7, 1.1),
            ('Patio and entry doors', 1200000, 24, 3, 0.6), ('Triple-glazed high-efficiency windows', 500000, 38, 15, 0.4), ('Service and repairs', 300000, 45, 4, 0.8)]
EX_OPTS = [('Market penetration', 'Win more Fraser Valley and Vancouver Island builders with a second sales rep', (3, 3, 5, 4, 5, 4), 900000),
           ('Product development', 'Launch a full triple-glazed window line ahead of stricter BC energy-efficiency rules', (4, 4, 4, 2, 3, 3), 1500000),
           ('Market development', 'Sell through window dealers in Washington and Oregon (US Pacific Northwest)', (5, 3, 3, 3, 3, 2), 1800000),
           ('Market development', 'Sign window dealers in Calgary and Edmonton', (3, 3, 4, 3, 4, 3), 1000000),
           ('Diversification', 'Offer full window replacement and installation for strata buildings', (3, 3, 2, 3, 2, 2), 700000)]
EX_MKTS = [('United States', 5, 2), ('Mexico', 3, 3), ('United Kingdom', 3, 2), ('Australia', 3, 3)]
EX_MBP = [('Some', 'Medium'), ('6 to 18 months', 'High'), ('Partly', 'High'), ('Some', 'Medium'), ('High: not yet proven', 'Medium'), ('Core to our future', 'Low')]
EX_MOVES = [('Hire a second sales rep for the Fraser Valley and Vancouver Island', 'Owner', '31 March 2027'),
            ('Shortlist two triple-glazed window system makers to license from, and ask for terms', 'Production manager', '30 April 2027'),
            ('Register with the Trade Commissioner Service and book a call about Washington and Oregon dealers', 'Owner', '31 January 2027')]
EX_KPI = [1, 1, 1, 0, 1, 0, 0, 0]

def ex(c, center=False):
    c.font = font(italic=True, color=MUTED); c.fill = fill('EEEEEE'); c.border = BOX; c.alignment = CENTER if center else WRAP
def note(ws, ref, text, h=None):
    ws[ref] = text; ws[ref].font = font(size=9, italic=True, color=MUTED); ws[ref].alignment = WRAP
    if h: ws.row_dimensions[ws[ref].row].height = h
def link(c, text, url):
    c.value = text; c.hyperlink = url; c.font = font(size=10, color=BLUE, underline='single')
def dv_whole(ws, lo, hi, rng, msg):
    dv = DataValidation(type='whole', operator='between', formula1=str(lo), formula2=str(hi), allow_blank=True); dv.error = msg; dv.showErrorMessage = True; ws.add_data_validation(dv); dv.add(rng)
def dv_dec(ws, lo, hi, rng, msg):
    dv = DataValidation(type='decimal', operator='between', formula1=str(lo), formula2=str(hi), allow_blank=True); dv.error = msg; dv.showErrorMessage = True; ws.add_data_validation(dv); dv.add(rng)
def R(x): return f'ROUND(ROUND({x},6),0)'

# ------------------------------------------------------------------ Cover
ws = wb.active; ws.title = 'Cover'; ws.sheet_view.showGridLines = False
for col, w in {'A': 4, 'B': 30, 'C': 72}.items(): ws.column_dimensions[col].width = w
img = XLImage(LOGO); img.width, img.height = 130, 94; ws.add_image(img, 'B2')
ws['B9'] = 'CHMLTECH  |  SME TOOLKIT'; ws['B9'].font = font(size=10, bold=True, color=GDK)
ws['B10'] = 'Corporate Strategy & Growth Toolkit'; ws['B10'].font = font(size=26, bold=True, color=NAVY)
ws['B11'] = 'Grow where you can win, not just where it is busy.'; ws['B11'].font = font(size=13, color=BLUE)
ws['B13'] = ('A working file for owners of Canadian small and medium-sized businesses deciding where to grow next: sort what you sell now, '
             'rank your growth options on the Ansoff matrix, pick export markets, and decide whether to build, buy or partner.')
ws.merge_cells('B13:C13'); ws['B13'].alignment = WRAP; ws['B13'].font = font(size=11); ws.row_dimensions[13].height = 36
ws['B15'] = 'Contents'; ws['B15'].font = font(size=12, bold=True, color=NAVY)
contents = [('How to use', 'Steps, the colour key and the scoring rules'),
            ('1 Portfolio', 'Your business, growth goal and up to 8 products, services or customer groups on a growth-share matrix'),
            ('2 Growth options', 'Up to 12 options in the four Ansoff boxes, scored, risk-weighted and ranked, with a chart'),
            ('3 Export markets', 'Up to 8 markets with Canada\'s trade agreements, scored and ranked, with how-to-start links'),
            ('4 Make buy or partner', 'Six weighted questions that point to build, buy or partner for your chosen option'),
            ('5 Growth plan', 'Everything on one page, with your first three moves, KPIs and the next 90 days')]
for i, (s_, d) in enumerate(contents):
    r = 16 + i
    c = ws.cell(row=r, column=2, value=s_); c.hyperlink = Hyperlink(ref=c.coordinate, location=f"'{s_}'!A1"); c.font = font(size=11, color=BLUE, underline='single')
    ws.cell(row=r, column=3, value=d).font = font(size=11)
ws['B23'] = 'Also online'; ws['B23'].font = font(size=12, bold=True, color=NAVY)
link(ws['B24'], 'Interactive version, free: chmltech.com/corporate-strategy-growth-toolkit', 'https://www.chmltech.com/corporate-strategy-growth-toolkit'); ws['B24'].font = font(size=11, color=BLUE, underline='single')
link(ws['B25'], 'Start with the Business Strategy Toolkit (PESTLE, Five Forces, SWOT): chmltech.com/business-strategy-toolkit', 'https://www.chmltech.com/business-strategy-toolkit'); ws['B25'].font = font(size=11, color=BLUE, underline='single')
link(ws['B26'], 'US tariffs in 2026: what CUSMA still protects: chmltech.com/post/us-tariffs-2026-what-canadian-smes-need-to-know', 'https://www.chmltech.com/post/us-tariffs-2026-what-canadian-smes-need-to-know'); ws['B26'].font = font(size=11, color=BLUE, underline='single')
ws['B28'] = ('This workbook is a planning aid based on your own scores and estimates. The quadrant lines, risk weights and market defaults are rules of thumb, '
             'and trade agreement details change: check them with the Trade Commissioner Service. It is not legal, tax, investment or financial advice.')
ws.merge_cells('B28:C28'); ws['B28'].alignment = WRAP; ws['B28'].font = font(size=9, italic=True, color=MUTED); ws.row_dimensions[28].height = 30
ws['B30'] = f'© 2026 Chmltech Ltd. · Vancouver, BC · info@chmltech.com · {VER}'; ws['B30'].font = font(size=9, color=MUTED)
ws.page_setup.orientation = 'portrait'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 1; ws.sheet_properties.pageSetUpPr.fitToPage = True

# ------------------------------------------------------------------ How to use
ws = sheet('How to use', {'A': 4, 'B': 26, 'C': 96}, 'How to use this workbook', 'Work through the tabs in order. Each tab feeds the plan, so you only type things once.')
steps = [('1 Portfolio', 'Enter your business, your growth goal (optional) and up to 8 products, services or customer groups with revenue, gross margin, market growth and your size against your largest rival.'),
         ('2 Growth options', 'Pick a box for each option, describe it and score six things from 1 to 5. On every score, 5 is the good end: a big market, high margin, strong fit, small investment, all the capability, low risk.'),
         ('3 Export markets', 'Pick up to 8 markets from the list (or "Other" and type the name). Score demand and competition. Distance, language, rules and tariff risk start with our general guesses; type over them for your product.'),
         ('4 Make buy or partner', 'Choose the growth option to decide on (blank = your top-ranked), answer the six questions and say how much each matters.'),
         ('5 Growth plan', 'Type your first three moves with an owner and a due date, mark the KPIs you will watch, and use the page with your team.')]
section(ws, 'B4', 'Steps')
for i, (s_, d) in enumerate(steps):
    r = 5 + i
    lb = ws.cell(row=r, column=2, value=s_); lb.font = font(bold=True); lb.alignment = WRAP
    c = ws.cell(row=r, column=3, value=d); c.alignment = WRAP; c.font = font(); ws.row_dimensions[r].height = 40
section(ws, 'B11', 'Colour key')
ws['B12'] = 'Type here'; inp(ws['B12']); ws['B12'].protection = Protection(locked=True)
ws['C12'] = 'Light yellow cells with blue text are yours to fill in.'
ws['B13'] = 'Calculated'; out(ws['B13'])
ws['C13'] = 'White cells are calculated. Sheets are protected (no password) so formulas are not overwritten by accident.'
ws['B14'] = 'Example'; ex(ws['B14'])
ws['C14'] = 'Grey italic cells show the example company, Coastline Windows & Doors, a fictional Vancouver windows and doors maker used in the other Chmltech toolkits. They are not counted.'
ws['C14'].alignment = WRAP; ws.row_dimensions[14].height = 28
section(ws, 'B16', 'How the scores work (rules of thumb)')
rules = [('Portfolio', 'Star: market growth at or above the high-growth line and your size ÷ largest rival at or above the leader line. Cash cow (cash generator): leader in a slower market. Question mark: growing market, small position. Dog: small position in a slow market. Default lines: 5% growth and 1×. The classic BCG chart used 10% and put the bigger share on the left; we use 5% because most Canadian SME markets grow far slower, and the quadrant names mean the same.'),
         ('Growth options', 'Attractiveness = (size + margin + fit − 3) ÷ 12 × 100. Feasibility = (investment + capability + risk − 3) ÷ 12 × 100 × the Ansoff risk weight: penetration 1.00, product and market development 0.85, diversification 0.70. Score = average of the two. Each is rounded to a whole number.'),
         ('Export markets', 'Attractiveness = (demand + competition − 2) ÷ 8 × 100. Ease = (agreement + distance + language + rules + tariff − 5) ÷ 20 × 100, where an agreement in force counts 5 and none counts 2. Score = average of the two.'),
         ('Make, buy or partner', 'Each answer gives 0, 1 or 2 points to build, buy and partner, multiplied by how much it matters (low 1, medium 2, high 3). The route with the most points wins; a tie goes to build, then partner. A gap under 10% of the maximum is a close call; if all three are equal, there is no clear winner.')]
for i, (a, b) in enumerate(rules):
    r = 17 + i
    lb = ws.cell(row=r, column=2, value=a); lb.font = font(bold=True); lb.alignment = WRAP; c = ws.cell(row=r, column=3, value=b); c.font = font(); c.alignment = WRAP; ws.row_dimensions[r].height = 46

# ------------------------------------------------------------------ 1 Portfolio
PO = '1 Portfolio'
ws = sheet(PO, {'A': 4, 'B': 40, 'C': 16, 'D': 14, 'E': 14, 'F': 14, 'G': 8, 'H': 15, 'I': 12, 'J': 12, 'K': 16}, '1 · Portfolio',
           'Your business, your growth goal and what you sell now. Gross margin and market growth are in % (type 28 for 28%).')
hdr(ws, 4, ['Your business', 'Your answer', '', 'Example'], start=2); ws.merge_cells('C4:D4')
biz = [('Business name', 'name'), ('Industry', 'ind'), ('Employees', 'size'), ('Revenue now ($, last 12 months; blank = portfolio total)', 'rev'), ('Target revenue ($)', 'target'), ('By the end of (year)', 'tyear')]
B = {}
for i, (lab, k) in enumerate(biz):
    r = 5 + i
    out(ws.cell(row=r, column=2, value=lab), bold=True); inp(ws.cell(row=r, column=3), center=k != 'name'); ws.merge_cells(f'C{r}:D{r}')
    ex(ws.cell(row=r, column=5, value=EX_BIZ[i]), center=True); ws.merge_cells(f'E{r}:G{r}')
    B[k] = f"'{PO}'!$C${r}"
    if k in ('rev', 'target'): ws[f'C{r}'].number_format = '$#,##0'; ws[f'E{r}'].number_format = '$#,##0'
dv_list(ws, INDS, 'C6'); dv_list(ws, ['1–9', '10–49', '50–99', '100–499'], 'C7')
dv_dec(ws, 0, 10000000000, 'C8:C9', 'Enter an amount of 0 or more, in dollars.'); dv_whole(ws, 2000, 2100, 'C10', 'Enter a year from 2000 to 2100.')
out(ws['B12'], bold=True); ws['B12'] = 'High-growth line: market growth of at least (%)'; inp(ws['C12'], center=True); ws['C12'] = 5
ws['D12'] = 'Rule of thumb; the classic BCG chart used 10%, but most Canadian SME markets grow far slower. Blank = 5.'; ws['D12'].font = font(size=9, color=MUTED); ws.merge_cells('D12:K12')
out(ws['B13'], bold=True); ws['B13'] = 'Leader line: your size ÷ largest rival of at least'; inp(ws['C13'], center=True); ws['C13'] = 1
ws['D13'] = '1 = as big as your largest rival. Blank = 1.'; ws['D13'].font = font(size=9, color=MUTED); ws.merge_cells('D13:K13')
dv_dec(ws, -50, 100, 'C12', 'Enter a growth rate from -50 to 100 (%).'); dv_dec(ws, 0.01, 20, 'C13', 'Enter a number from 0.01 to 20.')
CG = f"IF(ISNUMBER('{PO}'!$C$12),'{PO}'!$C$12,5)"; CS = f"IF(ISNUMBER('{PO}'!$C$13),'{PO}'!$C$13,1)"
hdr(ws, 15, ['Product, service or customer group', 'Revenue last year ($)', 'Gross margin %', 'Market growth % a year', 'Your size ÷ largest rival', 'Counted', 'Gross profit ($)', 'Share of sales', 'Share of gross profit', 'Where it sits'], start=2)
P0, P1 = 16, 23
for r in range(P0, P1 + 1):
    inp(ws[f'B{r}'])
    for c_ in 'CDEF': inp(ws[f'{c_}{r}'], center=True)
    ws[f'C{r}'].number_format = '$#,##0'; ws[f'D{r}'].number_format = '0.0'; ws[f'E{r}'].number_format = '0.0'; ws[f'F{r}'].number_format = '0.00'
    ws[f'G{r}'] = f'=IF(AND(TRIM(B{r})<>"",ISNUMBER(C{r})),IF(C{r}>0,1,0),0)'
    ws[f'H{r}'] = f'=IF(AND(G{r}=1,ISNUMBER(D{r})),C{r}*D{r}/100,"")'
    ws[f'I{r}'] = f'=IF(AND(G{r}=1,$C$26>0),C{r}/$C$26,"")'
    ws[f'J{r}'] = f'=IF(AND(ISNUMBER(H{r}),$C$27>0),H{r}/$C$27,"")'
    ws[f'K{r}'] = f'=IF(OR(G{r}<>1,NOT(ISNUMBER(E{r})),NOT(ISNUMBER(F{r}))),"",IF(E{r}>={CG},IF(F{r}>={CS},"Star","Question mark"),IF(F{r}>={CS},"Cash cow","Dog")))'
    for c_ in 'GHIJK': out(ws[f'{c_}{r}'], center=True)
    ws[f'H{r}'].number_format = '$#,##0;-$#,##0'; ws[f'I{r}'].number_format = ws[f'J{r}'].number_format = '0.0%'; ws[f'G{r}'].number_format = '0;-0;;@'
dv_dec(ws, 0, 10000000000, f'C{P0}:C{P1}', 'Enter revenue of 0 or more, in dollars.'); dv_dec(ws, -100, 100, f'D{P0}:D{P1}', 'Enter a gross margin from -100 to 100 (%).')
dv_dec(ws, -50, 100, f'E{P0}:E{P1}', 'Enter market growth from -50 to 100 (% a year).'); dv_dec(ws, 0.01, 20, f'F{P0}:F{P1}', 'Enter your size ÷ largest rival from 0.01 to 20, e.g. 0.5.')
for txt, col_ in (('"Star"', 'E6EEF8'), ('"Cash cow"', 'E3F1D0'), ('"Question mark"', 'FCEBCB'), ('"Dog"', 'ECE9E1')):
    ws.conditional_formatting.add(f'K{P0}:K{P1}', CellIsRule(operator='equal', formula=[txt], fill=fill(col_)))
PR = lambda c_: f"'{PO}'!${c_}${P0}:${c_}${P1}"
section(ws, 'B25', 'Totals')
tot = [('Revenue counted', f'=SUMIF(G{P0}:G{P1},1,C{P0}:C{P1})', '$#,##0'), ('Gross profit', f'=SUM(H{P0}:H{P1})', '$#,##0;-$#,##0'),
       ('Gross margin', f'=IF(SUMPRODUCT(--(G{P0}:G{P1}=1),--ISNUMBER(D{P0}:D{P1}),C{P0}:C{P1})>0,C27/SUMPRODUCT(--(G{P0}:G{P1}=1),--ISNUMBER(D{P0}:D{P1}),C{P0}:C{P1}),"")', '0.0%'),
       ('Largest profit source', f'=IF(COUNT(H{P0}:H{P1})=0,"",INDEX(B{P0}:B{P1},MATCH(MAX(H{P0}:H{P1}),H{P0}:H{P1},0)))', 'General'),
       ('Its share of gross profit', f'=IF(OR(C29="",C27<=0),"",MAX(H{P0}:H{P1})/C27)', '0.0%')]
for i, (lab, f, fmt) in enumerate(tot):
    r = 26 + i; out(ws.cell(row=r, column=2, value=lab), bold=True); ws[f'C{r}'] = f; out(ws[f'C{r}'], center=True, bold=True); ws[f'C{r}'].number_format = fmt; ws.merge_cells(f'C{r}:E{r}')
REV, GPT, GMT, TOPN, TOPS = (f"'{PO}'!$C${r}" for r in range(26, 31))
hdr(ws, 25, ['Quadrant', 'Items', 'Sales', 'Gross profit'], start=7)
QN = [('Star', 'Star: growing and leading'), ('Cash cow', 'Cash cow: cash generator, leading in a slow market'), ('Question mark', 'Question mark: growing market, small position'), ('Dog', 'Dog: small position in a slow market')]
QROW = {}
for i, (q, lab) in enumerate(QN):
    r = 26 + i; QROW[q] = r
    ws[f'G{r}'] = q; out(ws[f'G{r}'], bold=True)
    ws[f'H{r}'] = f'=COUNTIF(K{P0}:K{P1},G{r})'; ws[f'I{r}'] = f'=IF($C$26>0,SUMIF(K{P0}:K{P1},G{r},C{P0}:C{P1})/$C$26,"")'; ws[f'J{r}'] = f'=IF($C$27>0,SUMIF(K{P0}:K{P1},G{r},H{P0}:H{P1})/$C$27,"")'
    for c_ in 'HIJ': out(ws[f'{c_}{r}'], center=True)
    ws[f'I{r}'].number_format = ws[f'J{r}'].number_format = '0.0%'
ws['G30'] = 'Stars + cash cows'; out(ws['G30'], bold=True); ws.merge_cells('G30:I30'); ws['J30'] = '=IF($C$27>0,J26+J27,"")'; out(ws['J30'], center=True, bold=True); ws['J30'].number_format = '0.0%'
section(ws, 'B32', 'What each quadrant means')
adv = [('Star', 'Invest to keep the lead: capacity, people and marketing.'), ('Cash cow', 'Protect it and run it for cash; fund the next growth bets from it.'),
       ('Question mark', 'Decide: invest hard to win a strong position, or step back.'), ('Dog', 'Fix the margin, reposition it, or plan an exit.')]
for i, (q, t) in enumerate(adv):
    r = 33 + i; ws[f'B{r}'] = q; ws[f'B{r}'].font = font(bold=True); ws[f'C{r}'] = t; ws.merge_cells(f'C{r}:K{r}')
section(ws, 'B38', 'Example (not counted): Coastline Windows & Doors')
hdr(ws, 39, ['Product, service or customer group', 'Revenue ($)', 'Gross margin %', 'Market growth %', 'Size ÷ rival'], start=2)
for i, row in enumerate(EX_PRODS):
    r = 40 + i
    for j, v in enumerate(row): c = ws.cell(row=r, column=2 + j, value=v); ex(c, center=j > 0)
    ws[f'C{r}'].number_format = '$#,##0'
note(ws, 'B46', 'Example result: $6,000,000 of sales, $1,811,000 gross profit (30.2%). Cash cow: vinyl windows for builders (41.7% of gross profit). Star: replacement windows. Question mark: triple-glazed windows. Dogs: doors, service.', 28)
ws.merge_cells('B46:K46')
ws.freeze_panes = 'C16'
if FILL:
    for i, v in enumerate(EX_BIZ): ws.cell(row=5 + i, column=3, value=v)
    for i, row in enumerate(EX_PRODS):
        for j, v in enumerate(row): ws.cell(row=P0 + i, column=2 + j, value=v)

# ------------------------------------------------------------------ 2 Growth options
GO = '2 Growth options'
ws = sheet(GO, {'A': 4, 'B': 20, 'C': 46, 'D': 9, 'E': 9, 'F': 9, 'G': 10, 'H': 10, 'I': 9, 'J': 15, 'K': 13, 'L': 13, 'M': 13, 'N': 9, 'O': 15, 'P': 6},
           '2 · Growth options (Ansoff matrix)', 'Score each option 1 to 5, where 5 is always the good end: big market, high margin, strong fit, small investment, all the capability, low risk.')
hdr(ws, 4, ['Ansoff box', 'Growth option', 'Market size', 'Margin', 'Fit with strengths', 'Investment needed (5 = small)', 'Capability today', 'Risk (5 = low)', 'Extra yearly revenue by target year ($)', 'Ready', 'Attractive-ness', 'Feasibility (risk-weighted)', 'Score', 'Where'], start=2)
ws.row_dimensions[4].height = 44
O0, O1 = 6, 17
ws['B5'] = EX_OPTS[1][0]; ws['C5'] = 'Example: ' + EX_OPTS[1][1]
for j, v in enumerate(EX_OPTS[1][2]): ws.cell(row=5, column=4 + j, value=v)
ws['J5'] = EX_OPTS[1][3]; ws['L5'] = 75; ws['M5'] = 35; ws['N5'] = 55; ws['O5'] = 'Build up to it'
for c_ in 'BCDEFGHIJKLMNO': ex(ws[f'{c_}5'], center=c_ not in 'BC')
ws['J5'].number_format = '$#,##0'; ws.row_dimensions[5].height = 30
boxes = '{"' + '","'.join(b[0] for b in BOXES) + '"}'
for r in range(O0, O1 + 1):
    inp(ws[f'B{r}']); inp(ws[f'C{r}'])
    for c_ in 'DEFGHIJ': inp(ws[f'{c_}{r}'], center=True)
    ws[f'J{r}'].number_format = '$#,##0'
    fac = f'IF(B{r}="Market penetration",1,IF(B{r}="Diversification",0.7,0.85))'
    ws[f'K{r}'] = f'=IF(AND(ISNUMBER(MATCH(B{r},{boxes},0)),TRIM(C{r})<>"",COUNT(D{r}:I{r})=6),1,0)'
    ws[f'L{r}'] = f'=IF(K{r}=1,{R(f"(D{r}+E{r}+F{r}-3)/12*100")},"")'
    ws[f'M{r}'] = f'=IF(K{r}=1,{R(f"(G{r}+H{r}+I{r}-3)/12*100*{fac}")},"")'
    ws[f'N{r}'] = f'=IF(K{r}=1,{R(f"(L{r}+M{r})/2")},"")'
    ws[f'O{r}'] = f'=IF(K{r}=1,IF(L{r}>=50,IF(M{r}>=50,"Go first","Build up to it"),IF(M{r}>=50,"Easy add-on","Park it")),"")'
    ws[f'P{r}'] = f'=IF(K{r}=1,N{r}*1000000+L{r}*1000+(100-(ROW()-{O0})),"")'
    for c_ in 'KLMNOP': out(ws[f'{c_}{r}'], center=True)
    ws[f'K{r}'].number_format = '0;-0;;@'; ws.row_dimensions[r].height = 30
ws.column_dimensions['P'].hidden = True
dv_list(ws, [b[0] for b in BOXES], f'B{O0}:B{O1}'); dv_whole(ws, 1, 5, f'D{O0}:I{O1}', 'Score from 1 to 5 (5 = the good end).'); dv_dec(ws, 0, 10000000000, f'J{O0}:J{O1}', 'Enter an amount of 0 or more, in dollars.')
note(ws, f'B{O1 + 1}', 'An option is ranked when it has a box, a description and all six scores. Feasibility × risk weight: penetration 1.00, product and market development 0.85, diversification 0.70 (rules of thumb).')
ws.merge_cells(f'B{O1 + 1}:O{O1 + 1}')
section(ws, 'B20', 'Your options, ranked')
hdr(ws, 21, ['Rank', 'Growth option', 'Box', '', '', 'Attractiveness', 'Feasibility', 'Score', 'Where', 'Extra revenue ($)'], start=2); ws.merge_cells('D21:F21')
RK0 = 22
for n in range(12):
    r = RK0 + n; key = f'LARGE($P${O0}:$P${O1},{n + 1})'; rw = f'MATCH({key},$P${O0}:$P${O1},0)'
    ws[f'B{r}'] = f'=IF(COUNT($P${O0}:$P${O1})>={n + 1},{n + 1},"")'
    ws[f'C{r}'] = f'=IFERROR(INDEX($C${O0}:$C${O1},{rw}),IF({n}=0,"No ranked options yet.",""))'
    ws[f'D{r}'] = f'=IFERROR(INDEX($B${O0}:$B${O1},{rw}),"")'; ws.merge_cells(f'D{r}:F{r}')
    for c_, src in (('G', 'L'), ('H', 'M'), ('I', 'N'), ('J', 'O'), ('K', 'J')):
        ws[f'{c_}{r}'] = f'=IFERROR(INDEX(${src}${O0}:${src}${O1},{rw}),"")'
    for c_ in 'BCDGHIJK': out(ws[f'{c_}{r}'], center=c_ not in 'CD')
    ws[f'K{r}'].number_format = '$#,##0'
for c_ in 'CDGHIJK': ws[f'{c_}{RK0}'].fill = fill('E3F1D0')
ch = ScatterChart(); ch.title = 'Growth options: feasibility vs attractiveness'; ch.style = 13; ch.height = 9; ch.width = 15
ch.x_axis.title = 'Feasibility, risk-weighted (easier to the right)'; ch.y_axis.title = 'Attractiveness'
ch.x_axis.scaling.min = 0; ch.x_axis.scaling.max = 100; ch.y_axis.scaling.min = 0; ch.y_axis.scaling.max = 100; ch.x_axis.majorUnit = 50; ch.y_axis.majorUnit = 50
se = Series(Reference(ws, min_col=12, min_row=O0, max_row=O1), Reference(ws, min_col=13, min_row=O0, max_row=O1), title='Options')
se.marker = Marker(symbol='circle', size=10); se.marker.graphicalProperties = GraphicalProperties(solidFill='0B6FA4'); se.marker.graphicalProperties.line.solidFill = 'FFFFFF'; se.graphicalProperties.line.noFill = True; ch.series.append(se); ch.legend = None
ch.x_axis.delete = False; ch.y_axis.delete = False
ws.add_chart(ch, 'C37')
note(ws, 'B34', 'Top right (both 50 or more) = go first; top left = build up to it; bottom right = easy add-on; bottom left = park it.')
ws.merge_cells('B34:O34')
ws.freeze_panes = 'D6'
if FILL:
    for i, (bx, nm, v, r3) in enumerate(EX_OPTS):
        r = O0 + i; ws[f'B{r}'] = bx; ws[f'C{r}'] = nm; ws[f'J{r}'] = r3
        for j, x in enumerate(v): ws.cell(row=r, column=4 + j, value=x)
ONAMES = f"'{GO}'!$C${O0}:$C${O1}"

# ------------------------------------------------------------------ 3 Export markets
EM = '3 Export markets'
ws = sheet(EM, {'A': 4, 'B': 18, 'C': 16, 'D': 12, 'E': 10, 'F': 11, 'G': 10, 'H': 10, 'I': 10, 'J': 10, 'K': 18, 'L': 26, 'M': 8, 'N': 8, 'O': 8, 'P': 8, 'Q': 8, 'R': 8, 'S': 10, 'T': 8, 'U': 8, 'V': 6},
           '3 · Export markets', 'Score 1 to 5 (5 = the good end). Distance, language, rules and tariff risk: blank = our general starting guess for that market, shown under "Values used".')
hdr(ws, 4, ['Market', 'Other: name', 'Other: agreement in force?', 'Demand', 'Competition (5 = light)', 'Distance and time zone', 'Language and culture', 'Rules (5 = light)', 'Tariff risk (5 = low)',
            'Market name', 'Trade agreement in force with Canada', 'Agree-ment', 'Dist.', 'Lang.', 'Rules', 'Tariff', 'Ready', 'Attract-iveness', 'Ease', 'Score'], start=2)
ws.row_dimensions[4].height = 44
ws['L3'] = 'Values used'; ws['L3'].font = font(bold=True, color=NAVY)
ws['B5'] = 'United States'; ws['C5'] = ''; ws['D5'] = ''; ws['E5'] = 5; ws['F5'] = 2
for c_, v in zip('KLMNOPQRSTU', ['Example', 'CUSMA', 5, 5, 5, 3, 2, 1, 63, 75, 69]): ws[f'{c_}5'] = v
for c_ in 'BCDEFGHIJKLMNOPQRSTU': ex(ws[f'{c_}5'], center=c_ not in 'BKL')
REF0 = 32; REF1 = REF0 + len(MK) - 1
M0, M1 = 6, 13
names = [m[0] for m in MK] + ['Other']
for r in range(M0, M1 + 1):
    for c_ in 'BCD': inp(ws[f'{c_}{r}'], center=c_ == 'D')
    for c_ in 'EFGHIJ': inp(ws[f'{c_}{r}'], center=True)
    idx = f'MATCH(B{r},$B${REF0}:$B${REF1},0)'
    ws[f'K{r}'] = f'=IF(B{r}="Other",TRIM(C{r}),IF(ISNUMBER({idx}),B{r},""))'
    ws[f'L{r}'] = f'=IF(B{r}="Other",IF(D{r}="Yes","Yes (you said)",IF(D{r}="No","None in force (you said)","")),IFERROR(INDEX($C${REF0}:$C${REF1},{idx}),""))'
    ws[f'M{r}'] = f'=IF(B{r}="Other",IF(D{r}="Yes",5,IF(D{r}="No",2,"")),IFERROR(IF(INDEX($D${REF0}:$D${REF1},{idx})="Yes",5,2),""))'
    for c_, src, dc in (('N', 'G', 'E'), ('O', 'H', 'F'), ('P', 'I', 'G'), ('Q', 'J', 'H')):
        ws[f'{c_}{r}'] = f'=IF(ISNUMBER({src}{r}),{src}{r},IF(B{r}="Other","",IFERROR(INDEX(${dc}${REF0}:${dc}${REF1},{idx}),"")))'
    ws[f'R{r}'] = f'=IF(AND(K{r}<>"",ISNUMBER(M{r}),COUNT(E{r}:F{r},N{r}:Q{r})=6),1,0)'
    ws[f'S{r}'] = f'=IF(R{r}=1,{R(f"(E{r}+F{r}-2)/8*100")},"")'
    ws[f'T{r}'] = f'=IF(R{r}=1,{R(f"(M{r}+N{r}+O{r}+P{r}+Q{r}-5)/20*100")},"")'
    ws[f'U{r}'] = f'=IF(R{r}=1,{R(f"(S{r}+T{r})/2")},"")'
    ws[f'V{r}'] = f'=IF(R{r}=1,U{r}*1000000+S{r}*1000+(100-(ROW()-{M0})),"")'
    for c_ in 'KLMNOPQRSTUV': out(ws[f'{c_}{r}'], center=c_ not in 'KL')
    ws[f'L{r}'].font = font(size=9); ws[f'R{r}'].number_format = '0;-0;;@'; ws.row_dimensions[r].height = 30
ws.column_dimensions['V'].hidden = True
dv_list(ws, names, f'B{M0}:B{M1}'); dv_list(ws, ['Yes', 'No'], f'D{M0}:D{M1}'); dv_whole(ws, 1, 5, f'E{M0}:J{M1}', 'Score from 1 to 5 (5 = the good end).')
ws[f'B{M1 + 1}'] = f'=IF(SUMPRODUCT((B{M0}:B{M1}<>"")*(B{M0}:B{M1}<>"Other")*(COUNTIF(B{M0}:B{M1},B{M0}:B{M1})>1))>0,"The same market is listed twice: remove one.","")'
ws[f'B{M1 + 1}'].font = font(bold=True, color='9A2B17'); ws.merge_cells(f'B{M1 + 1}:U{M1 + 1}')
section(ws, 'B16', 'Your markets, ranked')
hdr(ws, 17, ['Rank', 'Market', 'Trade agreement', '', '', 'Attractiveness', 'Ease', 'Score'], start=2); ws.merge_cells('D17:F17')
MR0 = 18
for n in range(8):
    r = MR0 + n; key = f'LARGE($V${M0}:$V${M1},{n + 1})'; rw = f'MATCH({key},$V${M0}:$V${M1},0)'
    ws[f'B{r}'] = f'=IF(COUNT($V${M0}:$V${M1})>={n + 1},{n + 1},"")'
    ws[f'C{r}'] = f'=IFERROR(INDEX($K${M0}:$K${M1},{rw}),IF({n}=0,"No ranked markets yet.",""))'
    ws[f'D{r}'] = f'=IFERROR(INDEX($L${M0}:$L${M1},{rw}),"")'; ws.merge_cells(f'D{r}:F{r}')
    for c_, src in (('G', 'S'), ('H', 'T'), ('I', 'U')): ws[f'{c_}{r}'] = f'=IFERROR(INDEX(${src}${M0}:${src}${M1},{rw}),"")'
    for c_ in 'BCDGHI': out(ws[f'{c_}{r}'], center=c_ not in 'CD')
for c_ in 'CDGHI': ws[f'{c_}{MR0}'].fill = fill('E3F1D0')
section(ws, 'K16', 'How to start exporting (free federal services)')
LINKS = [('Trade Commissioner Service: step-by-step guide to exporting', 'https://www.tradecommissioner.gc.ca/en/step-by-step-guide-exporting/introduction.html'),
         ('Register with the Trade Commissioner Service (My TCS)', 'https://www.tradecommissioner.gc.ca/en/mytcs-registration.html'),
         ('CanExport SMEs funding: how to apply', 'https://www.tradecommissioner.gc.ca/en/our-solutions/funding-financing-international-business/canexport-smes/how-to-apply.html'),
         ('EDC guide to exporting', 'https://www.edc.ca/en/article/guide-to-exporting.html'),
         ('EDC guide to exporting to the US', 'https://www.edc.ca/en/guide/export-to-us.html'),
         ('Exporting to the UK under the TCA and the CPTPP', 'https://www.tradecommissioner.gc.ca/en/market-industry-info/search-country-region/country/canada-united-kingdom-export/tca-cptpp.html'),
         ("Canada's free trade agreements in force", 'https://www.tradecommissioner.gc.ca/en/market-industry-info/free-trade-agreements.html'),
         ('EDC country information', 'https://www.edc.ca/en/country-info.html'),
         ('Funding Match: export and growth funding', 'https://www.chmltech.com/funding')]
for i, (t, u) in enumerate(LINKS):
    link(ws[f'K{17 + i}'], t, u); ws.merge_cells(f'K{17 + i}:U{17 + i}')
section(ws, f'B{REF0 - 2}', 'Market list and starting guesses (checked December 2026 against the Trade Commissioner Service list of agreements in force)')
hdr(ws, REF0 - 1, ['Market', 'Agreement in force', 'In force?', 'Distance', 'Language', 'Rules', 'Tariff risk'], start=2)
for i, m in enumerate(MK):
    r = REF0 + i
    for j, v in enumerate(m): c = ws.cell(row=r, column=2 + j, value=v); out(c, center=j > 1)
    ws.cell(row=r, column=3).font = font(size=9)
    if m[0] == 'India': ws.row_dimensions[r].height = 48
note(ws, f'B{REF1 + 1}', 'An agreement helps only if your product meets its rules of origin. CETA has been provisionally applied since 2017. The CPTPP has applied between Canada and the UK since 1 September 2026, alongside the CUKTCA. As of December 2026, some US tariffs (for example on steel, aluminum and copper) apply to Canadian goods even when they meet CUSMA rules, and US tariffs have changed often, so US tariff risk starts at 2 (high); check the current rules for your product.', 40)
ws.merge_cells(f'B{REF1 + 1}:U{REF1 + 1}')
ws.freeze_panes = 'C6'
if FILL:
    for i, (nm, d, c_) in enumerate(EX_MKTS):
        r = M0 + i; ws[f'B{r}'] = nm; ws[f'E{r}'] = d; ws[f'F{r}'] = c_

# ------------------------------------------------------------------ 4 Make buy or partner
MB = '4 Make buy or partner'
ws = sheet(MB, {'A': 4, 'B': 28, 'C': 46, 'D': 24, 'E': 14, 'F': 9, 'G': 9, 'H': 9, 'I': 9, 'J': 10, 'K': 18},
           '4 · Make, buy or partner', 'For your chosen growth option: answer six questions and say how much each one matters. Rules of thumb, not advice on a deal.')
ws['B4'] = 'Growth option to decide on'; ws['B4'].font = font(bold=True); inp(ws['C4']); ws.merge_cells('C4:E4')
DVO = DataValidation(type='list', formula1=f"={ONAMES}", allow_blank=True); DVO.showErrorMessage = False; ws.add_data_validation(DVO); DVO.add('C4')
ws['B5'] = 'Option used'; ws['B5'].font = font(bold=True)
TOPOPT = f"'{GO}'!$C${RK0}"
ws['C5'] = f"=IF(AND(TRIM(C4)<>\"\",COUNTIF({ONAMES},C4)>0),C4,IF(COUNT('{GO}'!$P${O0}:$P${O1})>0,{TOPOPT},\"No ranked option yet: score one on 2 Growth options.\"))"
out(ws['C5'], bold=True); ws.merge_cells('C5:E5'); ws.row_dimensions[5].height = 30
ws['F4'] = 'Blank = your top-ranked option.'; ws['F4'].font = font(size=9, color=MUTED); ws.merge_cells('F4:K4')
hdr(ws, 7, ['Factor', 'Question', 'Answer', 'How much it matters', 'Weight', 'Build', 'Buy', 'Partner', 'Example answer', 'Example importance'], start=2)
F0 = 8
for i, (fac, q, ans) in enumerate(MBF):
    r = F0 + i
    out(ws.cell(row=r, column=2, value=fac), bold=True); out(ws.cell(row=r, column=3, value=q))
    inp(ws[f'D{r}']); inp(ws[f'E{r}'], center=True)
    dv_list(ws, [a[0] for a in ans], f'D{r}'); dv_list(ws, ['Low', 'Medium', 'High'], f'E{r}')
    for k, (a, pts) in enumerate(ans):  # hidden answer table: M..O answers, P..X points
        ws.cell(row=r, column=13 + k, value=a)
        for j, p_ in enumerate(pts): ws.cell(row=r, column=16 + 3 * k + j, value=p_)
    ws[f'F{r}'] = f'=IF(E{r}="Low",1,IF(E{r}="High",3,2))'
    ws[f'L{r}'] = f'=IFERROR(MATCH(D{r},M{r}:O{r},0)-1,"")'
    ws[f'G{r}'] = f'=IF(ISNUMBER(L{r}),F{r}*CHOOSE(L{r}+1,P{r},S{r},V{r}),"")'
    ws[f'H{r}'] = f'=IF(ISNUMBER(L{r}),F{r}*CHOOSE(L{r}+1,Q{r},T{r},W{r}),"")'
    ws[f'I{r}'] = f'=IF(ISNUMBER(L{r}),F{r}*CHOOSE(L{r}+1,R{r},U{r},X{r}),"")'
    for c_ in 'FGHI': out(ws[f'{c_}{r}'], center=True)
    ex(ws.cell(row=r, column=10, value=EX_MBP[i][0])); ex(ws.cell(row=r, column=11, value=EX_MBP[i][1]), center=True)
    ws.row_dimensions[r].height = 32
    # reason key: winner gets 2 points on this factor -> weight*10 + (10 - factor index)
    ws[f'Y{r}'] = f'=IF(AND(ISNUMBER(L{r}),$C$16<>"",$C$16<>"No clear winner"),IF(CHOOSE(L{r}+1,CHOOSE($Z$16+1,P{r},Q{r},R{r}),CHOOSE($Z$16+1,S{r},T{r},U{r}),CHOOSE($Z$16+1,V{r},W{r},X{r}))=2,F{r}*10+(10-{i}),""),"")'
for c_ in 'LMNOPQRSTUVWXYZ': ws.column_dimensions[c_].hidden = True
F1 = F0 + 5
ws['B14'] = 'Points (answered questions)'; ws['B14'].font = font(bold=True); ws.merge_cells('B14:E14')
for c_ in 'GHI': ws[f'{c_}14'] = f'=SUM({c_}{F0}:{c_}{F1})'; out(ws[f'{c_}14'], center=True, bold=True)
ws['B15'] = 'Share of the maximum'; ws['B15'].font = font(bold=True); ws.merge_cells('B15:E15')
ws['F15'] = f'=COUNT(L{F0}:L{F1})'; ws['F15'].number_format = '0" of 6"'; out(ws['F15'], center=True)
ws['K15'] = f'=SUMPRODUCT(ISNUMBER(L{F0}:L{F1})*F{F0}:F{F1})*2'; ws['K15'].font = font(size=8, color=MUTED); ws['K15'].number_format = '"max "0'
for c_ in 'GHI': ws[f'{c_}15'] = f'=IF($F$15>=3,{R(f"{c_}14/$K$15*100")},"")'; out(ws[f'{c_}15'], center=True, bold=True); ws[f'{c_}15'].number_format = '0"%"'
ws['B16'] = 'Recommendation'; ws['B16'].font = font(size=12, bold=True, color=NAVY)
ws['C16'] = '=IF($F$15<3,"",IF(AND(G14=H14,H14=I14),"No clear winner",IF(G14=MAX(G14:I14),"Build in-house",IF(I14=MAX(G14:I14),"Partner or license","Buy or acquire"))))'
ws['C16'].font = font(size=14, bold=True, color=NAVY); ws['C16'].fill = fill('E3F1D0')
ws['Z16'] = '=IF(C16="Build in-house",0,IF(C16="Buy or acquire",1,2))'
ws['D16'] = '=IF($F$15<3,"Answer at least three questions ("&$F$15&" of 6 so far).",IF(C16="No clear winner","All three routes score the same.",IF((MAX(G14:I14)-LARGE(G14:I14,2))/$K$15<0.1,"Close call: the top two routes are within 10 points.","Clear lead.")))'
ws['D16'].font = font(bold=True); ws.merge_cells('D16:K16')
ws['C17'] = '=IF(C16="","",IF(C16="No clear winner","All three routes score the same. Answer the remaining questions, or change how much each one matters, to separate them.",IF(C16="Build in-house","' + ROUTES[0][1] + '",IF(C16="Buy or acquire","' + ROUTES[1][1] + '","' + ROUTES[2][1] + '"))))'
ws['C17'].alignment = WRAP; ws.merge_cells('C17:K17'); ws.row_dimensions[17].height = 30
ws['B18'] = 'Why'; ws['B18'].font = font(bold=True)
for n in range(3):
    r = 18 + n; key = f'LARGE($Y${F0}:$Y${F1},{n + 1})'; rw = f'MATCH({key},$Y${F0}:$Y${F1},0)'
    ws[f'C{r}'] = (f'=IFERROR(INDEX($B${F0}:$B${F1},{rw})&": "&LOWER(INDEX($D${F0}:$D${F1},{rw}))&" ("&LOWER(IF(INDEX($E${F0}:$E${F1},{rw})="",'
                   f'"Medium",INDEX($E${F0}:$E${F1},{rw})))&" importance)","")')
    ws.merge_cells(f'C{r}:K{r}'); ws[f'C{r}'].font = font()
ws['C17'].font = font()
note(ws, 'B22', 'Each answer gives 0, 1 or 2 points to build, buy and partner, times its weight (low 1, medium 2, high 3; blank = medium). Ties go to build, then partner; if all three are equal there is no clear winner. Example (triple-glazed line): build 62%, buy 35%, partner 77% → partner or license.', 30)
ws.merge_cells('B22:K22')
section(ws, 'B24', 'What each route means')
for i, (a, b) in enumerate(ROUTES):
    r = 25 + i; ws[f'B{r}'] = a; ws[f'B{r}'].font = font(bold=True); ws[f'B{r}'].alignment = WRAP; ws[f'C{r}'] = b; ws.merge_cells(f'C{r}:K{r}'); ws[f'C{r}'].alignment = WRAP; ws[f'C{r}'].font = font(); ws.row_dimensions[r].height = 30
if FILL:
    ws['C4'] = EX_OPTS[1][1]
    for i, (a, w) in enumerate(EX_MBP): ws[f'D{F0 + i}'] = a; ws[f'E{F0 + i}'] = w

# ------------------------------------------------------------------ 5 Growth plan
PL = '5 Growth plan'
ws = sheet(PL, {'A': 4, 'B': 44, 'C': 20, 'D': 16, 'E': 16, 'F': 22, 'G': 12}, '5 · Growth plan', 'Everything on one page. Type your first three moves and mark your KPIs; the rest comes from the other tabs.')
ws['B3'] = f"=IF(TRIM({B['name']})=\"\",\"Your business\",{B['name']})&IF({B['ind']}<>\"\",\" · \"&{B['ind']},\"\")"; ws['B3'].font = font(size=12, bold=True, color=NAVY); ws.merge_cells('B3:G3')
section(ws, 'B5', 'Growth goal')
NOW = f"IF(AND(ISNUMBER({B['rev']}),{B['rev']}>0),{B['rev']},IF({REV}>0,{REV},\"\"))"
gl = [('Revenue now', f'={NOW}', '$#,##0'), ('Target revenue', f"=IF(ISNUMBER({B['target']}),{B['target']},\"\")", '$#,##0'), ('By the end of', f"=IF(ISNUMBER({B['tyear']}),{B['tyear']},\"\")", '0'),
      ('Years from now', f"=IF(AND(ISNUMBER(C8),C8>=2000),C8-YEAR(TODAY()),\"\")", '0'),
      ('Growth needed a year', '=IF(AND(ISNUMBER(C6),ISNUMBER(C7),C7>0,ISNUMBER(C9)),IF(C9>=1,(C7/C6)^(1/C9)-1,"Pick a later year"),"")', '0.0%'),
      ('Gap to fill (yearly revenue)', '=IF(AND(ISNUMBER(C6),ISNUMBER(C7),C7>0,ISNUMBER(C9)),C7-C6,"")', '$#,##0;-$#,##0'),
      ('Top 3 options could add', f"=IF(AND(ISNUMBER(C11),SUM('{GO}'!$K${RK0}:$K${RK0 + 2})>0),SUM('{GO}'!$K${RK0}:$K${RK0 + 2}),\"\")", '$#,##0'),
      ('Share of the gap', '=IF(AND(ISNUMBER(C11),C11>0,ISNUMBER(C12)),C12/C11,"")', '0%')]
for i, (lab, f, fmt) in enumerate(gl):
    r = 6 + i; out(ws.cell(row=r, column=2, value=lab), bold=True); ws[f'C{r}'] = f; out(ws[f'C{r}'], center=True, bold=i == 4); ws[f'C{r}'].number_format = fmt
section(ws, 'D5', 'Portfolio')
hdr(ws, 6, ['Quadrant', 'Items', 'Sales', 'Gross profit'], start=4)
QPL = [('Star', 'Stars'), ('Cash cow', 'Cash generators (cash cows)'), ('Question mark', 'Question marks'), ('Dog', 'Dogs')]
for i, (q, lab) in enumerate(QPL):
    r = 7 + i; src = QROW[q]
    ws[f'D{r}'] = lab; ws[f'D{r}'].font = font(bold=True); ws[f'D{r}'].alignment = WRAP
    ws[f'E{r}'] = f"='{PO}'!H{src}"; ws[f'F{r}'] = f"='{PO}'!I{src}"; ws[f'G{r}'] = f"='{PO}'!J{src}"
    for c_ in 'EFG': out(ws[f'{c_}{r}'], center=True)
    ws[f'F{r}'].number_format = ws[f'G{r}'].number_format = '0.0%'
ws['D11'] = f"=IF({REV}>0,TEXT({REV},\"$#,##0\")&\" of sales\"&IF({GMT}<>\"\",\" at \"&TEXT({GMT},\"0.0%\")&\" gross margin\",\"\")&IF(AND({TOPN}<>\"\",{GPT}>0),\". Largest profit source: \"&{TOPN}&\".\",\".\"),\"Not used.\")"
ws['D11'].alignment = WRAP; ws['D11'].font = font(size=9); ws.merge_cells('D11:G13')
section(ws, 'B15', 'Top growth options')
hdr(ws, 16, ['Option', 'Box', 'Score', 'Where'], start=2)
for n in range(5):
    r = 17 + n; src = RK0 + n
    ws[f'B{r}'] = f"=IF('{GO}'!B{src}=\"\",IF({n}=0,\"No ranked options yet.\",\"\"),'{GO}'!B{src}&\". \"&'{GO}'!C{src})"
    ws[f'C{r}'] = f"='{GO}'!D{src}"; ws[f'D{r}'] = f"='{GO}'!I{src}"; ws[f'E{r}'] = f"='{GO}'!J{src}"
    for c_ in 'BCDE': out(ws[f'{c_}{r}'], center=c_ in 'DE')
    ws.row_dimensions[r].height = 30
section(ws, 'F15', 'Target markets')
hdr(ws, 16, ['Market', 'Score'], start=6)
for n in range(3):
    r = 17 + n; src = MR0 + n
    ws[f'F{r}'] = f"=IF('{EM}'!B{src}=\"\",IF({n}=0,\"Not used.\",\"\"),'{EM}'!B{src}&\". \"&'{EM}'!C{src}&\" (\"&'{EM}'!D{src}&\")\")"
    ws[f'G{r}'] = f"='{EM}'!I{src}"
    out(ws[f'F{r}']); ws[f'F{r}'].font = font(size=9); out(ws[f'G{r}'], center=True)
section(ws, 'B23', 'Chosen path')
ws['B24'] = 'Growth option'; ws['B24'].font = font(bold=True); ws['C24'] = f"='{MB}'!C5"; ws.merge_cells('C24:G24'); ws['C24'].alignment = WRAP; ws['C24'].font = font(bold=True); ws.row_dimensions[24].height = 30
ws['B25'] = 'Route'; ws['B25'].font = font(bold=True); ws['C25'] = f"=IF('{MB}'!C16=\"\",\"Make, buy or partner not answered.\",'{MB}'!C16&IF(LEFT('{MB}'!D16,5)=\"Close\",\" (close call)\",\"\"))"; ws.merge_cells('C25:G25')
ws['C25'].font = font(bold=True, color=NAVY)
ws['B26'] = 'Because of'; ws['B26'].font = font(bold=True); ws['C26'] = f"='{MB}'!C18&IF('{MB}'!C19<>\"\",\"; \"&'{MB}'!C19,\"\")&IF('{MB}'!C20<>\"\",\"; \"&'{MB}'!C20,\"\")"; ws.merge_cells('C26:G26'); ws['C26'].alignment = WRAP; ws['C26'].font = font(); ws.row_dimensions[26].height = 30
for r_ in (24, 25, 26): ws[f'B{r_}'].alignment = WRAP; ws[f'C{r_}'].alignment = WRAP
section(ws, 'B28', 'First three moves')
hdr(ws, 29, ['Move', 'Owner', '', 'Due'], start=2); ws.merge_cells('C29:D29')
for i in range(3):
    r = 30 + i; inp(ws[f'B{r}']); inp(ws[f'C{r}']); ws.merge_cells(f'C{r}:D{r}'); inp(ws[f'E{r}']); ws.row_dimensions[r].height = 32
    if FILL: ws[f'B{r}'], ws[f'C{r}'], ws[f'E{r}'] = EX_MOVES[i]
note(ws, 'B33', 'Example: ' + EX_MOVES[0][0] + ' · ' + EX_MOVES[0][1] + ' · ' + EX_MOVES[0][2]); ws.merge_cells('B33:G33')
section(ws, 'B35', 'KPIs to watch')
hdr(ws, 36, ['KPI', 'Watch it? (Yes)'], start=2)
for i, k in enumerate(KPIS):
    r = 37 + i; out(ws.cell(row=r, column=2, value=k)); inp(ws[f'C{r}'], center=True)
    if FILL and EX_KPI[i]: ws[f'C{r}'] = 'Yes'
ws['B45'] = 'Your own KPI'; ws['B45'].font = font(bold=True); inp(ws['C45']); ws.merge_cells('C45:G45')
dv_list(ws, ['Yes'], 'C37:C44')
ws.conditional_formatting.add('C37:C44', CellIsRule(operator='equal', formula=['"Yes"'], fill=fill('E3F1D0')))
section(ws, 'B47', 'The next 90 days')
nd = [('Days 1–30', f"=\"Start the first three moves\"&IF(LEFT('{MB}'!C5,3)=\"No \",\"\",\" and test demand for \"\"\"&'{MB}'!C5&\"\"\" with five to ten real customers before committing money\")&\".\""),
      ('Days 31–60', f"=IF('{MB}'!C16=\"Build in-house\",\"Plan the people, equipment and cash to build it in-house, in stages.\",IF('{MB}'!C16=\"Buy or acquire\",\"Draw up a shortlist of businesses or product lines to buy, and get advice on valuation before any offer.\",IF('{MB}'!C16=\"Partner or license\",\"Shortlist two or three partners, ask for references and agree terms for a trial.\",\"Decide whether to build, buy or partner.\")))&IF('{EM}'!C{MR0}=\"No ranked markets yet.\",\"\",\" Book a call with a trade commissioner about \"&IF(OR('{EM}'!C{MR0}=\"United States\",'{EM}'!C{MR0}=\"United Kingdom\",'{EM}'!C{MR0}=\"Netherlands\"),\"the \",\"\")&'{EM}'!C{MR0}&\".\")"),
      ('Days 61–90', 'Check the KPIs against the goal, re-score your options with what you learned, and decide go, adjust or stop.')]
for i, (a, b) in enumerate(nd):
    r = 48 + i; ws[f'B{r}'] = a; ws[f'B{r}'].font = font(bold=True); ws[f'B{r}'].alignment = WRAP; ws[f'C{r}'] = b; ws.merge_cells(f'C{r}:G{r}'); ws[f'C{r}'].alignment = WRAP; ws[f'C{r}'].font = font(); ws.row_dimensions[r].height = 40
note(ws, 'B52', 'Made with the Chmltech Corporate Strategy & Growth Toolkit · chmltech.com/corporate-strategy-growth-toolkit · A planning aid; not legal, tax, investment or financial advice.')
ws.merge_cells('B52:G52')
ws.page_setup.orientation = 'portrait'; ws.page_setup.fitToHeight = 1

for name in ('How to use', PO, GO, EM, MB):
    wb[name].page_setup.fitToHeight = 1
for w in wb.worksheets:
    if w.title == 'Cover': continue
    w.protection.sheet = True
    w.protection.formatColumns = False; w.protection.formatRows = False; w.protection.formatCells = False
    w.protection.selectLockedCells = False; w.protection.selectUnlockedCells = False
wb.properties.title = 'Chmltech Corporate Strategy & Growth Toolkit'; wb.properties.creator = 'Chmltech Ltd.'
wb.save(OUT); print('saved', OUT)
