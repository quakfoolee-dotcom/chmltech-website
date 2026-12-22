"""Chmltech Financial Health & Cash Toolkit workbook (V1).
Sheets: Cover, How to use, 1 Your numbers, 2 Cash cycle, 3 Ratio check, 4 13-week cash flow, 5 Cash health plan.
Formulas mirror assets/js/cash-toolkit.js (DSO/DIO/DPO, targets, cash released; ratio bands; 13-week running balance)."""
exec(open('/home/claude/build/xlsx_helpers_ai.py').read()
     .replace('Chmltech_Digital_AI_Adoption_Toolkit_V1.xlsx', 'Chmltech_Financial_Health_Cash_Toolkit_V2.xlsx')
     .replace("VER = 'V1 · December 2026'", "VER = 'V2 · December 2026'")
     .replace('Chmltech Digital and AI Adoption Toolkit · chmltech.com/digital-ai-adoption-toolkit', 'Chmltech Financial Health and Cash Toolkit · chmltech.com/financial-health-toolkit'))
from openpyxl.chart import BarChart, Reference, Series
from openpyxl.chart.series import SeriesLabel
from openpyxl.chart.data_source import StrRef

INDS = ['Manufacturing', 'Distribution and wholesale', 'Construction and trades', 'Retail and e-commerce', 'Food and beverage', 'Professional services', 'Technology', 'Health care', 'Other']
FIN = [('rev', 'Revenue (sales)', 'Last 12 months or last year-end', 10000000), ('cogs', 'Cost of goods sold', 'Materials, direct labour and production costs', 6500000),
       ('opex', 'Operating expenses', 'Selling, admin and overhead, before depreciation and interest', 2700000), ('int', 'Interest expense', 'On loans, leases and the operating line', 200000),
       ('cash', 'Cash in the bank', 'At year-end', 250000), ('ar', 'Accounts receivable', 'What customers owe you', 1643836), ('inv', 'Inventory', 'Materials, work in progress and finished goods', 1602740),
       ('oca', 'Other current assets', 'Prepaid expenses, deposits, tax refunds due', 100000), ('ap', 'Accounts payable', 'What you owe suppliers', 801370),
       ('ocl', 'Other current liabilities', 'Accrued wages, taxes owing, the operating line used, loan payments due within a year', 450000),
       ('debt', 'Total debt', 'All loans and leases, including the current portion and the operating line used', 2800000), ('equity', "Owners' equity", 'Share capital plus retained earnings (can be negative)', 2400000)]
LEVERS = [('dso', 'Invoice the same day the job ships or is finished'), ('dso', 'Take deposits or progress billing on large jobs'), ('dso', 'Offer card and EFT payment; send a reminder before the due date'),
          ('dso', 'Credit-check new customers and set credit limits'), ('dso', 'Call on the first day an invoice is overdue, not day 30'),
          ('dio', 'Classify stock A, B, C and set reorder points for A items'), ('dio', 'Clear slow movers with no sales in 12 months'), ('dio', 'Order smaller batches more often from key suppliers'),
          ('dio', 'Cut work in progress: finish jobs before starting new ones'),
          ('dpo', 'Pay on the due date, not early'), ('dpo', 'Ask your top suppliers for 45 to 60 day terms'), ('dpo', 'Consolidate purchases with fewer suppliers to win better terms'),
          ('dpo', 'Take early-payment discounts only when they beat your cost of money (2% 10, net 30 is worth about 37% a year)')]
LEVN = {'dso': 'Receivable days (DSO)', 'dio': 'Inventory days (DIO)', 'dpo': 'Payable days (DPO)'}
CF_IN = ['Customer collections', 'Other receipts (loans, grants, asset sales)']
CF_OUT = ['Suppliers and materials', 'Payroll and remittances', 'Rent and overhead', 'Loan and lease payments', 'Sales tax (GST/HST, PST, QST)', 'One-off items (equipment, tax instalments)']

def ex(c, center=False):
    c.font = font(italic=True, color=MUTED); c.fill = fill('EEEEEE'); c.border = BOX; c.alignment = CENTER if center else WRAP

def note(ws, ref, text, h=None):
    ws[ref] = text; ws[ref].font = font(size=9, italic=True, color=MUTED); ws[ref].alignment = WRAP
    if h: ws.row_dimensions[ws[ref].row].height = h

# ------------------------------------------------------------------ Cover
ws = wb.active; ws.title = 'Cover'; ws.sheet_view.showGridLines = False
for col, w in {'A': 4, 'B': 30, 'C': 70}.items(): ws.column_dimensions[col].width = w
img = XLImage(LOGO); img.width, img.height = 130, 94; ws.add_image(img, 'B2')
ws['B9'] = 'CHMLTECH  |  SME TOOLKIT'; ws['B9'].font = font(size=10, bold=True, color=GDK)
ws['B10'] = 'Financial Health & Cash Toolkit'; ws['B10'].font = font(size=26, bold=True, color=NAVY)
ws['B11'] = 'Profit is an opinion. Cash is a fact.'; ws['B11'].font = font(size=13, color=BLUE)
ws['B13'] = ('A working file for owners and managers of Canadian small and medium-sized businesses: see where your cash is tied up, '
             'check the ratios your lender watches, and forecast the next 13 weeks week by week.')
ws.merge_cells('B13:C13'); ws['B13'].alignment = WRAP; ws['B13'].font = font(size=11); ws.row_dimensions[13].height = 36
ws['B15'] = 'Contents'; ws['B15'].font = font(size=12, bold=True, color=NAVY)
contents = [('How to use', 'Steps, the colour key and where to find the numbers'),
            ('1 Your numbers', 'A dozen figures from last year\'s income statement and balance sheet'),
            ('2 Cash cycle', 'Receivable, inventory and payable days, your targets, the cash freed, and the actions you pick'),
            ('3 Ratio check', 'Eight ratios against general rules of thumb: healthy, watch or at risk'),
            ('4 13-week cash flow', 'Weekly receipts and payments, closing cash, the lowest week and a chart'),
            ('5 Cash health plan', 'Everything on one page, with the next 90 days')]
for i, (s_, d) in enumerate(contents):
    r = 16 + i
    c = ws.cell(row=r, column=2, value=s_); c.hyperlink = Hyperlink(ref=c.coordinate, location=f"'{s_}'!A1"); c.font = font(size=11, color=BLUE, underline='single')
    ws.cell(row=r, column=3, value=d).font = font(size=11)
ws['B23'] = 'Also online'; ws['B23'].font = font(size=12, bold=True, color=NAVY)
ws['B24'] = 'Interactive version, free: chmltech.com/financial-health-toolkit'
ws['B24'].hyperlink = 'https://www.chmltech.com/financial-health-toolkit'; ws['B24'].font = font(size=11, color=BLUE, underline='single')
ws['B25'] = 'The cash conversion cycle explained: chmltech.com/post/cash-conversion-cycle-for-smes'; ws['B25'].hyperlink = 'https://www.chmltech.com/post/cash-conversion-cycle-for-smes'; ws['B25'].font = font(size=11, color=BLUE, underline='single')
ws['B27'] = ('This workbook is a planning aid. The ratio bands are general rules of thumb for small businesses, not industry benchmarks or lender covenants. '
             'It is not accounting, tax, legal or financial advice; check decisions with your accountant.')
ws.merge_cells('B27:C27'); ws['B27'].alignment = WRAP; ws['B27'].font = font(size=9, italic=True, color=MUTED); ws.row_dimensions[27].height = 30
ws['B29'] = f'© 2026 Chmltech Ltd. · Vancouver, BC · info@chmltech.com · {VER}'; ws['B29'].font = font(size=9, color=MUTED)
ws.page_setup.orientation = 'portrait'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 1; ws.sheet_properties.pageSetUpPr.fitToPage = True

# ------------------------------------------------------------------ How to use
ws = sheet('How to use', {'A': 4, 'B': 26, 'C': 92}, 'How to use this workbook', 'Work through the tabs in order. Each tab feeds the next, so you only type things once.')
steps = [('1 Your numbers', 'Copy a dozen figures from last year\'s statements (or the last 12 months in your accounting software). Only revenue is required; each tab tells you if it needs more.'),
         ('2 Cash cycle', 'Check your receivable, inventory and payable days. Set target days (blank = a suggested target), and your cost of money. Mark Yes against the actions you will take, and add your own.'),
         ('3 Ratio check', 'Read the eight ratios and their status. Talk to your accountant about anything marked "At risk".'),
         ('4 13-week cash flow', 'Enter the cash you expect in and out each week, with real dates for payroll, rent, loan payments and sales tax. Update it every Monday and roll it forward.'),
         ('5 Cash health plan', 'Check the one-page summary. Use it with your team, your accountant or your lender.')]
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
ws['C14'] = 'Grey italic cells show the example company, Fraser Precision Fabricators, from Chmltech\'s working capital and profitability series. They are not counted.'
ws['C14'].alignment = WRAP; ws.row_dimensions[14].height = 28
section(ws, 'B16', 'Where to find the numbers')
where = [('Income statement', 'Revenue, cost of goods sold, operating expenses (leave out depreciation and amortization) and interest expense.'),
         ('Balance sheet', 'Cash, accounts receivable, inventory, other current assets, accounts payable, other current liabilities, loans and leases, and owners\' equity.'),
         ('Your accountant', 'Can pull all twelve in a few minutes, and can tell you which ratios your lender tests (your covenants).')]
for i, (a, b) in enumerate(where):
    ws.cell(row=17 + i, column=2, value=a).font = font(bold=True); ws.cell(row=17 + i, column=2).alignment = WRAP; c = ws.cell(row=17 + i, column=3, value=b); c.font = font(); c.alignment = WRAP; ws.row_dimensions[17 + i].height = 28

# ------------------------------------------------------------------ 1 Your numbers
NU = '1 Your numbers'
ws = sheet(NU, {'A': 4, 'B': 34, 'C': 58, 'D': 20, 'E': 4, 'F': 20}, '1 · Your numbers', 'From last year\'s statements, in dollars. Round to the nearest thousand if you like.')
for lbl, r in (('Business name', 4), ('Industry', 5), ('Employees', 6)):
    ws.cell(row=r, column=2, value=lbl).font = font(bold=True); inp(ws.cell(row=r, column=4))
ws.merge_cells('D4:F4')
dv_list(ws, INDS, 'D5'); dv_list(ws, ['1–9', '10–49', '50–99', '100–499'], 'D6')
hdr(ws, 8, ['Figure', 'What to include', 'Your number ($)'], start=2)
ws['F8'] = 'Example ($)'; ws['F8'].font = font(bold=True, color='FFFFFF'); ws['F8'].fill = fill(MUTED); ws['F8'].alignment = CENTER
N = {}
r = 9
for g, rows in (('Income statement (a year)', FIN[:4]), ('Balance sheet (at year-end)', FIN[4:])):
    ws.cell(row=r, column=2, value=g).font = font(bold=True, color=NAVY); r += 1
    for k, lab, hint, exv in rows:
        out(ws.cell(row=r, column=2, value=lab), bold=True); out(ws.cell(row=r, column=3, value=hint)); ws.cell(row=r, column=3).font = font(size=9, color=MUTED)
        inp(ws.cell(row=r, column=4), center=True); ws.cell(row=r, column=4).number_format = '$#,##0;-$#,##0'
        ex(ws.cell(row=r, column=6, value=exv), center=True); ws.cell(row=r, column=6).number_format = '$#,##0'
        ws.row_dimensions[r].height = 28 if len(hint) > 60 else 20
        N[k] = f"'{NU}'!$D${r}"; N[k + '_ex'] = f"'{NU}'!$F${r}"; r += 1
    r += 1
dvm = DataValidation(type='decimal', operator='between', formula1='0', formula2='10000000000', allow_blank=True); dvm.error = 'Enter an amount of 0 or more, in dollars.'; dvm.showErrorMessage = True; ws.add_data_validation(dvm)
dve = DataValidation(type='decimal', operator='between', formula1='-10000000000', formula2='10000000000', allow_blank=True); dve.error = 'Enter an amount in dollars.'; dve.showErrorMessage = True; ws.add_data_validation(dve)
for k, *_ in FIN:
    (dve if k == 'equity' else dvm).add(N[k].split('!')[1].replace('$', ''))
SUMR = r
section(ws, f'B{SUMR}', 'Summary')
summ = [('Gross profit', f"=IF(AND(ISNUMBER({N['rev']}),{N['rev']}>0,ISNUMBER({N['cogs']})),{N['rev']}-{N['cogs']},\"\")", '$#,##0;-$#,##0'),
        ('Gross margin', f"=IF(D{SUMR + 1}=\"\",\"\",D{SUMR + 1}/{N['rev']})", '0.0%'),
        ('EBITDA (gross profit − operating expenses)', f"=IF(OR(D{SUMR + 1}=\"\",NOT(ISNUMBER({N['opex']}))),\"\",D{SUMR + 1}-{N['opex']})", '$#,##0;-$#,##0'),
        ('EBITDA margin', f"=IF(D{SUMR + 3}=\"\",\"\",D{SUMR + 3}/{N['rev']})", '0.0%'),
        ('Weekly costs ((cost of goods sold + operating expenses) ÷ 52)', f"=IF(AND(ISNUMBER({N['rev']}),{N['rev']}>0,ISNUMBER({N['cogs']}),ISNUMBER({N['opex']})),({N['cogs']}+{N['opex']})/52,\"\")", '$#,##0')]
S_ = {}
for i, (lab, f, fmt) in enumerate(summ):
    rr = SUMR + 1 + i; out(ws.cell(row=rr, column=2, value=lab), bold=True); ws.merge_cells(f'B{rr}:C{rr}')
    ws[f'D{rr}'] = f; out(ws[f'D{rr}'], center=True, bold=True); ws[f'D{rr}'].number_format = fmt
    S_[lab.split(' (')[0]] = f"'{NU}'!$D${rr}"
GP, GM, EB, EM, WC = S_['Gross profit'], S_['Gross margin'], S_['EBITDA'], S_['EBITDA margin'], S_['Weekly costs']
ws[f'B{SUMR + 7}'] = f"=IF(NOT(AND(ISNUMBER({N['rev']}),{N['rev']}>0)),\"Enter revenue (more than $0) to start.\",IF(AND(ISNUMBER({N['cogs']}),{N['cogs']}>{N['rev']}),\"Cost of goods sold is more than revenue: check the numbers.\",IF(AND(ISNUMBER(D{SUMR + 3}),D{SUMR + 3}<0),\"EBITDA is negative: the business lost money before depreciation and interest.\",\"\")))"
ws[f'B{SUMR + 7}'].font = font(bold=True, color='9A2B17'); ws.merge_cells(f'B{SUMR + 7}:F{SUMR + 7}')
ws.freeze_panes = 'D9'
REVOK = f"AND(ISNUMBER({N['rev']}),{N['rev']}>0)"

# ------------------------------------------------------------------ 2 Cash cycle
CC = '2 Cash cycle'
ws = sheet(CC, {'A': 4, 'B': 30, 'C': 38, 'D': 14, 'E': 16, 'F': 18, 'G': 16}, '2 · Cash cycle', 'Days of cash tied up: receivable days + inventory days − payable days. Set targets and pick the actions you will take.')
hdr(ws, 4, ['Measure', 'How it is worked out', 'Now (days)', 'Target (days)', 'Cash freed ($)', 'Suggested target'], start=2)
cyc = [('dso', 'Receivable days (DSO)', 'Receivables ÷ revenue × 365', f"IF(AND({REVOK},ISNUMBER({N['ar']})),{N['ar']}/{N['rev']}*365,\"\")", 0.85, N['rev']),
       ('dio', 'Inventory days (DIO)', 'Inventory ÷ cost of goods sold × 365', f"IF(AND({REVOK},ISNUMBER({N['inv']}),ISNUMBER({N['cogs']}),N({N['cogs']})>0),{N['inv']}/{N['cogs']}*365,\"\")", 0.8, N['cogs']),
       ('dpo', 'Payable days (DPO)', 'Payables ÷ cost of goods sold × 365', f"IF(AND({REVOK},ISNUMBER({N['ap']}),ISNUMBER({N['cogs']}),N({N['cogs']})>0),{N['ap']}/{N['cogs']}*365,\"\")", 1.1, N['cogs'])]
C = {}
for i, (k, lab, how, f, fac, base) in enumerate(cyc):
    r = 5 + i
    out(ws.cell(row=r, column=2, value=lab), bold=True); out(ws.cell(row=r, column=3, value=how))
    ws[f'D{r}'] = '=' + f; out(ws[f'D{r}'], center=True, bold=True); ws[f'D{r}'].number_format = '0'
    inp(ws[f'E{r}'], center=True); ws[f'E{r}'].number_format = '0'
    ws[f'G{r}'] = f'=IF(ISNUMBER(D{r}),ROUND(D{r}*{fac},0),"")'; out(ws[f'G{r}'], center=True); ws[f'G{r}'].number_format = '0'
    T = f'IF(ISNUMBER(E{r}),E{r},G{r})'
    sign = f'(D{r}-{T})' if k != 'dpo' else f'({T}-D{r})'
    ws[f'F{r}'] = f'=IF(ISNUMBER(D{r}),{sign}*{base}/365,"")'; out(ws[f'F{r}'], center=True); ws[f'F{r}'].number_format = '$#,##0;-$#,##0'
    C[k] = (f"'{CC}'!$D${r}", f"'{CC}'!IF(ISNUMBER($E${r}),$E${r},$G${r})", f"'{CC}'!$F${r}", r)
dvd = DataValidation(type='whole', operator='between', formula1='0', formula2='999', allow_blank=True); dvd.error = 'Enter target days from 0 to 999.'; dvd.showErrorMessage = True; ws.add_data_validation(dvd); dvd.add('E5:E7')
r = 8
out(ws.cell(row=r, column=2, value='Cash conversion cycle'), bold=True); out(ws.cell(row=r, column=3, value='DSO + DIO − DPO'))
ws['D8'] = '=IF(COUNT(D5:D7)=3,D5+D6-D7,"")'; out(ws['D8'], center=True, bold=True); ws['D8'].number_format = '0'
ws['E8'] = '=IF(COUNT(D5:D7)=3,IF(ISNUMBER(E5),E5,G5)+IF(ISNUMBER(E6),E6,G6)-IF(ISNUMBER(E7),E7,G7),"")'; out(ws['E8'], center=True, bold=True); ws['E8'].number_format = '0'
ws['F8'] = '=IF(COUNT(F5:F7)=0,"",SUM(F5:F7))'; out(ws['F8'], center=True, bold=True); ws['F8'].number_format = '$#,##0;-$#,##0'
for c_ in 'BCDEFG': ws[f'{c_}8'].fill = fill('E6EEF8')
ws['B10'] = 'Your cost of money (% a year)'; ws['B10'].font = font(bold=True); ws['C10'] = 'Interest on your operating line, or what the cash could earn (blank = 8%)'; ws['C10'].alignment = WRAP; ws.row_dimensions[10].height = 28; ws['C10'].font = font(size=9, color=MUTED)
ws['D10'] = 8; inp(ws['D10'], center=True); ws['D10'].number_format = '0.0'
dvr = DataValidation(type='decimal', operator='between', formula1='0', formula2='50', allow_blank=True); dvr.error = 'Enter 0 to 50 (%). Type 8, not 8%.'; dvr.showErrorMessage = True; ws.add_data_validation(dvr); dvr.add('D10')
ws['B11'] = 'Yearly saving from the cash freed'; ws['B11'].font = font(bold=True)
ws['D11'] = '=IF(AND(ISNUMBER(F8),F8>0),F8*IF(ISNUMBER(D10),D10,8)/100,"")'; out(ws['D11'], center=True, bold=True); ws['D11'].number_format = '$#,##0'
ws['B12'] = '=IF(F8="","Fill in revenue, receivables, inventory and payables on 1 Your numbers.",IF(F8<0,"Reaching these targets ties up about "&TEXT(-F8,"$#,##0")&" more cash. ","")&"A one-time release of cash, not extra profit every year. Blank target = suggested target (DSO −15%, DIO −20%, DPO +10%).")'
ws['B12'].font = font(size=9, italic=True, color=MUTED); ws.merge_cells('B12:G12')
section(ws, 'B14', 'Pick the actions you will take')
hdr(ws, 15, ['Improves', 'Action', 'Doing it? (Yes)', 'Owner', 'Due'], start=2)
L0 = 16
for i, (k, t) in enumerate(LEVERS):
    rr = L0 + i
    out(ws.cell(row=rr, column=2, value=LEVN[k])); out(ws.cell(row=rr, column=3, value=t))
    for c_ in 'DEF': inp(ws[f'{c_}{rr}'], center=c_ == 'D')
    ws[f'F{rr}'].number_format = 'd mmm yyyy'
    ws.row_dimensions[rr].height = 44 if len(t) > 70 else 30
OWN0 = L0 + len(LEVERS)
for j in range(3):
    rr = OWN0 + j
    out(ws.cell(row=rr, column=2, value='Your action')); inp(ws[f'C{rr}'])
    for c_ in 'DEF': inp(ws[f'{c_}{rr}'], center=c_ == 'D')
    ws[f'F{rr}'].number_format = 'd mmm yyyy'
    ws.row_dimensions[rr].height = 44
L1 = OWN0 + 2
dv_list(ws, ['Yes'], f'D{L0}:D{L1}')
for c_ in 'DE': ws.conditional_formatting.add(f'D{L0}:D{L1}', CellIsRule(operator='equal', formula=['"Yes"'], fill=fill('E3F1D0')))
note(ws, f'B{L1 + 1}', 'Example: Invoice the same day the job ships · Yes · Controller · 31 January. Your own actions count when the action text is filled in and Doing it? is Yes.')
ws.merge_cells(f'B{L1 + 1}:G{L1 + 1}')
ws[f'B{L1 + 2}'] = f'=IF(SUMPRODUCT((UPPER(D{OWN0}:D{L1})="YES")*(TRIM(C{OWN0}:C{L1})=""))>0,"Type the action text for each of your own actions marked Yes; blank ones are not counted.","")'
ws[f'B{L1 + 2}'].font = font(bold=True, color='9A2B17'); ws.merge_cells(f'B{L1 + 2}:G{L1 + 2}')
# helper rank for plan: column H hidden key
ws['H15'] = 'key'; ws['H15'].font = font(size=8, color=MUTED)
for rr in range(L0, L1 + 1):
    ws[f'H{rr}'] = f'=IF(AND(D{rr}="Yes",TRIM(C{rr})<>""),ROW(),"")'; ws[f'H{rr}'].font = font(size=8, color=MUTED)
ws.column_dimensions['H'].hidden = True

# ------------------------------------------------------------------ 3 Ratio check
RC = '3 Ratio check'
ws = sheet(RC, {'A': 4, 'B': 30, 'C': 52, 'D': 14, 'E': 14, 'F': 30, 'G': 46}, '3 · Ratio check',
           'General rules of thumb for small businesses, not industry benchmarks. Your lender\'s covenants and your own trend matter more.')
hdr(ws, 4, ['Ratio', 'What it shows', 'Value', 'Status', 'Bands', 'What it means'], start=2)
ca = f"{N['cash']}+{N['ar']}+{N['inv']}+{N['oca']}"; cl = f"{N['ap']}+{N['ocl']}"
nums = lambda ks: 'AND(' + ','.join(f'ISNUMBER({N[k]})' for k in ks) + ')'
RAT = [
    ('Current ratio', 'Current assets ÷ current liabilities: can you pay the bills due within a year?',
     f'IF(NOT({nums(["cash", "ar", "inv", "oca", "ap", "ocl"])}),"",IF(({cl})<=0,"No current liabilities",({ca})/({cl})))', 1.5, 1.0, 1, '0.00"×"', 'Healthy 1.5× or more · watch 1×–1.5×',
     ['Comfortable short-term cover.', 'Keep a close eye on bills due in the next 90 days; the 13-week cash flow is the tool.', 'Bills due within a year exceed current assets. Talk to your accountant and lender now.']),
    ('Quick ratio', '(Cash + receivables) ÷ current liabilities: the same test without counting on inventory.',
     f'IF(NOT({nums(["cash", "ar", "ap", "ocl"])}),"",IF(({cl})<=0,"No current liabilities",({N["cash"]}+{N["ar"]})/({cl})))', 1.0, 0.7, 1, '0.00"×"', 'Healthy 1× or more · watch 0.7×–1×',
     ['You can meet short-term bills without selling stock.', 'You depend on selling inventory to pay bills. Collect faster and trim stock.', 'Without inventory sales you cannot cover short-term bills. Make collections the priority.']),
    ('Gross margin', 'Gross profit ÷ revenue. Varies widely by industry: compare with your own past years.', f'IF({GM}="","",{GM})', None, None, 0, '0.0%', 'Compare with your industry and last year', ['', '', '']),
    ('EBITDA margin', 'EBITDA ÷ revenue: operating profit before depreciation, interest and tax.', f'IF({EM}="","",{EM})', 0.10, 0.05, 1, '0.0%', 'Healthy 10% or more · watch 5%–10%',
     ['Healthy operating profit for most SMEs.', 'Thin margin: small shocks hit hard. Review pricing, mix and overhead.', 'Little or no operating profit. Pricing, gross margin and overhead need attention first.']),
    ('Operating expenses ÷ gross profit', 'How many cents of each gross profit dollar overhead uses up.', f'IF(OR({GP}="",NOT(ISNUMBER({N["opex"]}))),"",IF({GP}<=0,"No gross profit",{N["opex"]}/{GP}))', 0.70, 0.85, -1, '0.0%', 'Healthy 70% or less · watch 70%–85%',
     ['Overhead is in proportion to gross profit.', 'Overhead takes most of the gross profit. Look for costs that grew faster than sales.', 'Overhead takes almost all the gross profit. Cut or freeze costs, or raise prices.']),
    ('Debt to EBITDA', 'Total debt ÷ EBITDA: years of operating profit to repay all debt.', f'IF(OR(NOT(ISNUMBER({N["debt"]})),{EB}=""),"",IF({N["debt"]}=0,"No debt",IF({EB}<=0,"EBITDA is zero or negative",{N["debt"]}/{EB})))', 2.5, 4.0, -1, '0.00"×"', 'Healthy 2.5× or less · watch 2.5×–4×',
     ['Debt is modest compared with profit.', 'Many lenders watch this closely around 3×. Avoid new debt until profit grows.', 'Debt is high compared with profit. Plan repayments with your accountant and lender.']),
    ('Debt to equity', "Total debt ÷ owners' equity: how much of the business is funded by lenders.", f'IF(NOT({nums(["debt", "equity"])}),"",IF({N["equity"]}<=0,"Negative or zero equity",{N["debt"]}/{N["equity"]}))', 1.0, 2.0, -1, '0.00"×"', 'Healthy 1× or less · watch 1×–2×',
     ['Owners fund most of the business.', 'Lenders fund about as much as owners. Retain profit before borrowing more.', 'Lenders fund much more than owners, or equity is negative. Rebuilding equity comes first.']),
    ('Interest coverage', 'EBITDA ÷ interest expense: how many times profit covers the interest bill.', f'IF(OR(NOT(ISNUMBER({N["int"]})),{EB}=""),"",IF({N["int"]}=0,"No interest",IF({EB}<=0,"EBITDA is zero or negative",{EB}/{N["int"]})))', 4.0, 2.0, 1, '0.00"×"', 'Healthy 4× or more · watch 2×–4×',
     ['Profit covers interest comfortably.', 'Interest takes a large share of profit. Check your loan covenants.', 'Profit barely covers interest, if at all. Speak to your lender before a covenant test.']),
    ('Weeks of cash', 'Cash ÷ weekly costs ((cost of goods sold + operating expenses) ÷ 52).', f'IF(OR(NOT(ISNUMBER({N["cash"]})),{WC}=""),"",IF({WC}<=0,"No costs entered",{N["cash"]}/{WC}))', 8, 4, 1, '0.0" weeks"', 'Healthy 8 weeks or more · watch 4–8 weeks',
     ['A good cash cushion.', 'A thin cushion: an operating line or tighter collections would help.', 'Very little cash cover. Run the 13-week cash flow every week and arrange a line of credit before you need it.']),
]
GOODTXT = {'No current liabilities': 'Healthy', 'No debt': 'Healthy', 'No interest': 'Healthy'}
R0 = 5
for i, (nm, what, f, g, w, d, fmt, bands, adv) in enumerate(RAT):
    r = R0 + i
    out(ws.cell(row=r, column=2, value=nm), bold=True); out(ws.cell(row=r, column=3, value=what))
    ws[f'D{r}'] = '=' + f; out(ws[f'D{r}'], center=True, bold=True); ws[f'D{r}'].number_format = fmt
    if d == 0:
        ws[f'E{r}'] = f'=IF(D{r}="","Not yet","Info")'
    else:
        cmp_g = f'D{r}>={g}' if d > 0 else f'D{r}<={g}'
        cmp_w = f'D{r}>={w}' if d > 0 else f'D{r}<={w}'
        ws[f'E{r}'] = (f'=IF(D{r}="","Not yet",IF(ISNUMBER(D{r}),IF({cmp_g},"Healthy",IF({cmp_w},"Watch","At risk")),'
                       f'IF(OR(D{r}="No current liabilities",D{r}="No debt",D{r}="No interest"),"Healthy",IF(D{r}="No costs entered","Info","At risk"))))')
    out(ws[f'E{r}'], center=True, bold=True)
    out(ws.cell(row=r, column=6, value=bands)); ws.cell(row=r, column=6).font = font(size=9)
    if d == 0:
        ws[f'G{r}'] = 'Shown for reference only.'
    else:
        ws[f'G{r}'] = f'=IF(E{r}="Healthy","{adv[0]}",IF(E{r}="Watch","{adv[1]}",IF(E{r}="At risk","{adv[2]}","")))'
    out(ws[f'G{r}']); ws.row_dimensions[r].height = 44
R1 = R0 + len(RAT) - 1
for txt, col_ in (('"Healthy"', 'E3F1D0'), ('"Watch"', 'FCEBCB'), ('"At risk"', 'FBE1DC')):
    ws.conditional_formatting.add(f'E{R0}:E{R1}', CellIsRule(operator='equal', formula=[txt], fill=fill(col_)))
ws[f'B{R1 + 2}'] = f'="Healthy "&COUNTIF(E{R0}:E{R1},"Healthy")&" · watch "&COUNTIF(E{R0}:E{R1},"Watch")&" · at risk "&COUNTIF(E{R0}:E{R1},"At risk")'
ws[f'B{R1 + 2}'].font = font(bold=True, color=NAVY)
note(ws, f'B{R1 + 3}', 'The bands are general rules of thumb for small businesses, not industry benchmarks or lender covenants. A blank value means a figure is missing on 1 Your numbers.', 28)
ws.merge_cells(f'B{R1 + 3}:G{R1 + 3}')
ws.freeze_panes = 'C5'

# ------------------------------------------------------------------ 4 13-week cash flow
CF = '4 13-week cash flow'
widths = {'A': 4, 'B': 40}
WK = [chr(ord('C') + i) for i in range(13)]  # C..O
for c_ in WK: widths[c_] = 12
widths['P'] = 14
ws = sheet(CF, widths, '4 · 13-week cash flow', 'Cash you expect in and out each week. Use real dates: payroll days, rent on the 1st, loan payments, the sales tax remittance. Update it every Monday.')
ws['B4'] = 'Opening cash ($)'; ws['B4'].font = font(bold=True)
ws['C4'] = None; inp(ws['C4'], center=True); ws['C4'].number_format = '$#,##0;-$#,##0'
ws['D4'] = f"=\"blank = cash on 1 Your numbers (\"&TEXT(N({N['cash']}),\"$#,##0\")&\")\""; ws['D4'].font = font(size=9, color=MUTED)
ws['B5'] = 'Minimum cash you want to keep ($)'; ws['B5'].font = font(bold=True); inp(ws['C5'], center=True); ws['C5'].number_format = '$#,##0'
ws['D5'] = f"=\"blank = one week of costs (\"&TEXT(N({WC}),\"$#,##0\")&\")\""; ws['D5'].font = font(size=9, color=MUTED)
ws['B6'] = 'Unused operating line ($)'; ws['B6'].font = font(bold=True); inp(ws['C6'], center=True); ws['C6'].number_format = '$#,##0'
dvo4 = DataValidation(type='decimal', operator='between', formula1='-10000000000', formula2='10000000000', allow_blank=True); dvo4.error = 'Enter an amount in dollars.'; dvo4.showErrorMessage = True; ws.add_data_validation(dvo4); dvo4.add('C4')
dvo5 = DataValidation(type='decimal', operator='between', formula1='0', formula2='10000000000', allow_blank=True); dvo5.error = 'Enter an amount of 0 or more, in dollars.'; dvo5.showErrorMessage = True; ws.add_data_validation(dvo5); dvo5.add('C5:C6')
OPEN = f"IF(ISNUMBER(C4),C4,N({N['cash']}))"; BUF = f"IF(ISNUMBER(C5),C5,ROUND(N({WC}),0))"; LINE = 'N(C6)'
hdr(ws, 8, ['Week'] + [str(i + 1) for i in range(13)] + ['Total'], start=2)
r = 9
ws.cell(row=r, column=2, value='Cash in').font = font(bold=True, color=NAVY); r += 1
IN_ROWS = []
for lab in CF_IN:
    out(ws.cell(row=r, column=2, value=lab), bold=True); IN_ROWS.append(r); r += 1
ws.cell(row=r, column=2, value='Cash out').font = font(bold=True, color=NAVY); r += 1
OUT_ROWS = []
for lab in CF_OUT:
    out(ws.cell(row=r, column=2, value=lab), bold=True); OUT_ROWS.append(r); r += 1
for rr in IN_ROWS + OUT_ROWS:
    for c_ in WK: inp(ws[f'{c_}{rr}'], center=True); ws[f'{c_}{rr}'].number_format = '#,##0'
    ws[f'P{rr}'] = f'=SUM(C{rr}:O{rr})'; out(ws[f'P{rr}'], center=True, bold=True); ws[f'P{rr}'].number_format = '#,##0'
    ws.row_dimensions[rr].height = 28 if len(ws.cell(row=rr, column=2).value) > 30 else 20
dvc = DataValidation(type='decimal', operator='between', formula1='0', formula2='10000000000', allow_blank=True); dvc.error = 'Enter 0 or more. Payments go in the cash-out rows as positive numbers.'; dvc.showErrorMessage = True
ws.add_data_validation(dvc); dvc.add(f'C{IN_ROWS[0]}:O{OUT_ROWS[-1]}')
NET, BAL = r, r + 1
out(ws.cell(row=NET, column=2, value='Net cash flow'), bold=True); out(ws.cell(row=BAL, column=2, value='Closing cash'), bold=True)
for i, c_ in enumerate(WK):
    ins = '+'.join(f'N({c_}{x})' for x in IN_ROWS); outs = '+'.join(f'N({c_}{x})' for x in OUT_ROWS)
    ws[f'{c_}{NET}'] = f'={ins}-({outs})'
    ws[f'{c_}{BAL}'] = f'={OPEN}+{c_}{NET}' if i == 0 else f'={WK[i - 1]}{BAL}+{c_}{NET}'
    for rr in (NET, BAL): out(ws[f'{c_}{rr}'], center=True, bold=rr == BAL); ws[f'{c_}{rr}'].number_format = '#,##0;[Red]-#,##0'
ws[f'P{NET}'] = f'=SUM(C{NET}:O{NET})'; out(ws[f'P{NET}'], center=True, bold=True); ws[f'P{NET}'].number_format = '#,##0;[Red]-#,##0'
for c_ in ['B'] + WK + ['P']:
    ws[f'{c_}{NET}'].fill = fill(PAPER); ws[f'{c_}{BAL}'].fill = fill('E6EEF8')
ws.conditional_formatting.add(f'C{BAL}:O{BAL}', FormulaRule(formula=[f'AND(COUNT($C${IN_ROWS[0]}:$O${OUT_ROWS[-1]})>0,C{BAL}<{BUF.replace("C5", "$C$5").replace("C6", "$C$6")})'], fill=fill('FCEBCB')))
ws.conditional_formatting.add(f'C{BAL}:O{BAL}', FormulaRule(formula=[f'AND(COUNT($C${IN_ROWS[0]}:$O${OUT_ROWS[-1]})>0,C{BAL}<0)'], fill=fill('FBE1DC')))
HAS = f'COUNT(C{IN_ROWS[0]}:O{OUT_ROWS[-1]})>0'
S0 = BAL + 2
section(ws, f'B{S0}', 'What it shows')
lines = [('Lowest closing cash', f'=IF({HAS},MIN(C{BAL}:O{BAL}),"")', '$#,##0;[Red]-$#,##0'),
         ('In week', f'=IF({HAS},MATCH(MIN(C{BAL}:O{BAL}),C{BAL}:O{BAL},0),"")', '0'),
         ('Minimum cash used', f'=IF({HAS},{BUF},"")', '$#,##0'),
         ('Weeks below your minimum', f'=IF({HAS},COUNTIF(C{BAL}:O{BAL},"<"&{BUF}),"")', '0'),
         ('Operating line shortfall at the low point', f'=IF({HAS},IF(MIN(C{BAL}:O{BAL})<0,MAX(0,-MIN(C{BAL}:O{BAL})-{LINE}),0),"")', '$#,##0'),
         ('Closing cash in week 13', f'=IF({HAS},O{BAL},"")', '$#,##0;[Red]-$#,##0'),
         ('First week below zero', f'=IF({HAS},IFERROR(MATCH(TRUE,INDEX(C{BAL}:O{BAL}<0,0),0),"None"),"")', '0')]
CFS = {}
for i, (lab, f, fmt) in enumerate(lines):
    rr = S0 + 1 + i
    out(ws.cell(row=rr, column=2, value=lab), bold=True); ws[f'C{rr}'] = f; out(ws[f'C{rr}'], center=True, bold=True); ws[f'C{rr}'].number_format = fmt
    ws.merge_cells(f'C{rr}:D{rr}'); CFS[lab] = f"'{CF}'!$C${rr}"
MSG = S0 + 1 + len(lines)
L, Wk, SF, BW = CFS['Lowest closing cash'], CFS['In week'], CFS['Operating line shortfall at the low point'], CFS['Weeks below your minimum']
ws[f'B{MSG}'] = (f'=IF(NOT({HAS}),"Enter at least one week to see your lowest point.",IF(C{S0 + 1}<0,IF(C{S0 + 5}>0,"Cash goes below zero in week "&C{S0 + 7}&" (lowest in week "&C{S0 + 2}&"), and the operating line does not cover it by "&TEXT(C{S0 + 5},"$#,##0")&". Talk to your lender now.",'
                 f'"Cash goes below zero in week "&C{S0 + 7}&" (lowest in week "&C{S0 + 2}&"); the operating line covers it. Check the line\'s limit and margin conditions."),IF(C{S0 + 4}>0,"Cash is below your minimum in "&C{S0 + 4}&" week(s); lowest in week "&C{S0 + 2}&".","Cash stays above your minimum for all 13 weeks.")))')
ws[f'B{MSG}'].font = font(bold=True, color=NAVY); ws.merge_cells(f'B{MSG}:P{MSG}')
note(ws, f'B{MSG + 1}', 'Example (week 1): collections 165,000 · suppliers 70,000 · payroll 177,000 · rent and overhead 33,000. Enter payments as positive numbers in the cash-out rows.')
ws.merge_cells(f'B{MSG + 1}:P{MSG + 1}')
ch = BarChart(); ch.type = 'col'; ch.title = 'Closing cash by week'; ch.height = 7.5; ch.width = 24
ch.y_axis.title = 'Closing cash ($)'; ch.x_axis.title = 'Week'; ch.y_axis.number_format = '#,##0'
se = Series(Reference(ws, min_col=3, max_col=15, min_row=BAL, max_row=BAL)); se.tx = SeriesLabel(strRef=StrRef(f"'{CF}'!$B${BAL}")); ch.series.append(se)
ch.set_categories(Reference(ws, min_col=3, max_col=15, min_row=8, max_row=8))
ch.roundedCorners = False; ch.legend = None; ch.title.overlay = False; ch.x_axis.title.overlay = False; ch.y_axis.title.overlay = False
ch.x_axis.delete = False; ch.y_axis.delete = False
ws.add_chart(ch, f'B{MSG + 3}')
ws.freeze_panes = 'C9'

# ------------------------------------------------------------------ 5 Cash health plan
PL = '5 Cash health plan'
ws = sheet(PL, {'A': 4, 'B': 46, 'C': 22, 'D': 26, 'E': 22, 'F': 18, 'G': 16}, '5 · Cash health plan', 'Everything on one page, pulled from the other tabs.')
ws['B3'] = f"=IF(TRIM('{NU}'!D4)=\"\",\"Your business\",'{NU}'!D4)&IF('{NU}'!D5<>\"\",\" · \"&'{NU}'!D5,\"\")"; ws['B3'].font = font(size=12, bold=True, color=NAVY); ws.merge_cells('B3:G3')
section(ws, 'B5', 'Key numbers')
kn = [('Revenue', f"=IF({REVOK},{N['rev']},\"–\")", '$#,##0'), ('Gross margin', f"=IF({GM}=\"\",\"–\",{GM})", '0.0%'), ('EBITDA', f"=IF({EB}=\"\",\"–\",{EB})", '$#,##0;-$#,##0'),
      ('EBITDA margin', f"=IF({EM}=\"\",\"–\",{EM})", '0.0%'), ('Operating working capital', f"=IF(AND(ISNUMBER({N['ar']}),ISNUMBER({N['inv']}),ISNUMBER({N['ap']})),{N['ar']}+{N['inv']}-{N['ap']},\"–\")", '$#,##0;-$#,##0')]
for i, (a, f, fmt) in enumerate(kn):
    rr = 6 + i; out(ws.cell(row=rr, column=2, value=a), bold=True); ws[f'C{rr}'] = f; out(ws[f'C{rr}'], center=True); ws[f'C{rr}'].number_format = fmt
section(ws, 'E5', 'Cash cycle')
hdr(ws, 6, ['Now', 'Target', 'Cash'], start=5); ws['D6'] = None
for i, k in enumerate(['dso', 'dio', 'dpo']):
    rr = 7 + i; src = C[k][3]
    ws[f'D{rr}'] = LEVN[k]; ws[f'D{rr}'].font = font(bold=True); ws[f'D{rr}'].alignment = Alignment(horizontal='right')
    ws[f'E{rr}'] = f"='{CC}'!D{src}"; ws[f'F{rr}'] = f"=IF(ISNUMBER('{CC}'!D{src}),IF(ISNUMBER('{CC}'!E{src}),'{CC}'!E{src},'{CC}'!G{src}),\"\")"; ws[f'G{rr}'] = f"='{CC}'!F{src}"
    for c_ in 'EFG': out(ws[f'{c_}{rr}'], center=True)
    ws[f'E{rr}'].number_format = ws[f'F{rr}'].number_format = '0'; ws[f'G{rr}'].number_format = '$#,##0;-$#,##0'
ws['D10'] = 'Cash conversion cycle'; ws['D10'].font = font(bold=True); ws['D10'].alignment = Alignment(horizontal='right')
ws['E10'] = f"='{CC}'!D8"; ws['F10'] = f"='{CC}'!E8"; ws['G10'] = f"='{CC}'!F8"
for c_ in 'EFG': out(ws[f'{c_}10'], center=True, bold=True)
ws['E10'].number_format = ws['F10'].number_format = '0'; ws['G10'].number_format = '$#,##0;-$#,##0'
ws['D11'] = 'Yearly saving'; ws['D11'].alignment = Alignment(horizontal='right'); ws['G11'] = f"='{CC}'!D11"; ws['G11'].number_format = '$#,##0'; out(ws['G11'], center=True)
section(ws, 'B13', 'Ratio check')
hdr(ws, 14, ['Ratio', 'Value', 'Status'], start=2)
for i in range(len(RAT)):
    rr = 15 + i; src = R0 + i
    ws[f'B{rr}'] = f"='{RC}'!B{src}"; ws[f'C{rr}'] = f"='{RC}'!D{src}"; ws[f'D{rr}'] = f"='{RC}'!E{src}"
    for c_ in 'BCD': out(ws[f'{c_}{rr}'], center=c_ != 'B')
    ws[f'C{rr}'].number_format = RAT[i][6]
for txt, col_ in (('"Healthy"', 'E3F1D0'), ('"Watch"', 'FCEBCB'), ('"At risk"', 'FBE1DC')):
    ws.conditional_formatting.add(f'D15:D{14 + len(RAT)}', CellIsRule(operator='equal', formula=[txt], fill=fill(col_)))
section(ws, 'E13', 'Next 13 weeks')
nx = [('Lowest closing cash', '$#,##0;[Red]-$#,##0'), ('In week', '0'), ('Weeks below your minimum', '0'), ('Operating line shortfall at the low point', '$#,##0'), ('Closing cash in week 13', '$#,##0;[Red]-$#,##0')]
for i, (lab, fmt) in enumerate(nx):
    rr = 14 + i; ws[f'E{rr}'] = lab; ws[f'E{rr}'].font = font(bold=True); ws.merge_cells(f'E{rr}:F{rr}')
    ws[f'G{rr}'] = f"={CFS[lab]}"; out(ws[f'G{rr}'], center=True); ws[f'G{rr}'].number_format = fmt
ws['E19'] = f"='{CF}'!B{MSG}"; ws['E19'].font = font(size=9, bold=True, color=NAVY); ws['E19'].alignment = WRAP; ws.merge_cells('E19:G21')
AR0 = 26
section(ws, f'B{AR0 - 1}', 'Actions')
hdr(ws, AR0, ['Action', 'Improves', ''], start=2); hdr(ws, AR0, ['Owner', 'Due'], start=5); ws.merge_cells(f'C{AR0}:D{AR0}')
for j in range(16):
    rr = AR0 + 1 + j
    key = f"SMALL('{CC}'!$H${L0}:$H${L1},{j + 1})"
    ws[f'B{rr}'] = f"=IFERROR(INDEX('{CC}'!$C:$C,{key}),IF({j}=0,\"No actions marked Yes yet on 2 Cash cycle.\",\"\"))"
    ws[f'C{rr}'] = f"=IFERROR(INDEX('{CC}'!$B:$B,{key}),\"\")"; ws.merge_cells(f'C{rr}:D{rr}')
    ws[f'E{rr}'] = f"=IFERROR(IF(INDEX('{CC}'!$E:$E,{key})&\"\"=\"\",\"to be set\",INDEX('{CC}'!$E:$E,{key})&\"\"),\"\")"
    ws[f'F{rr}'] = f"=IFERROR(IF(INDEX('{CC}'!$F:$F,{key})&\"\"=\"\",\"to be set\",IF(ISNUMBER(INDEX('{CC}'!$F:$F,{key})),TEXT(INDEX('{CC}'!$F:$F,{key}),\"d mmmm yyyy\"),INDEX('{CC}'!$F:$F,{key})&\"\")),\"\")"
    for c_ in 'BCEF': out(ws[f'{c_}{rr}'])
    ws.row_dimensions[rr].height = 40
N0 = AR0 + 18
section(ws, f'B{N0}', 'The next 90 days')
nd = [('Every Monday', 'Update the 13-week cash flow with what actually came in and went out, and roll it forward a week.'),
      ('Days 1–30', 'Start the actions above. Talk to your lender early if the forecast shows a low point below your minimum.'),
      ('Days 31–90', 'Track receivable, inventory and payable days each month-end; re-run the ratio check with new numbers at day 90.')]
for i, (a, b) in enumerate(nd):
    rr = N0 + 1 + i; ws[f'B{rr}'] = a; ws[f'B{rr}'].font = font(bold=True); ws[f'B{rr}'].alignment = WRAP
    ws[f'C{rr}'] = b; ws.merge_cells(f'C{rr}:G{rr}'); ws[f'C{rr}'].alignment = WRAP; ws.row_dimensions[rr].height = 28
note(ws, f'B{N0 + 5}', 'Made with the Chmltech Financial Health & Cash Toolkit · chmltech.com/financial-health-toolkit · A planning aid; not accounting, tax, legal or financial advice.')
ws.merge_cells(f'B{N0 + 5}:G{N0 + 5}')
ws.page_setup.fitToHeight = 1

for name in ('How to use', NU, CC, RC, CF):
    wb[name].page_setup.fitToHeight = 1
wb[NU].page_setup.orientation = 'portrait'
for w in wb.worksheets:
    if w.title == 'Cover': continue
    w.protection.sheet = True
    w.protection.formatColumns = False; w.protection.formatRows = False; w.protection.formatCells = False
    w.protection.selectLockedCells = False; w.protection.selectUnlockedCells = False
wb.properties.title = 'Chmltech Financial Health & Cash Toolkit'; wb.properties.creator = 'Chmltech Ltd.'
wb.save(OUT); print('saved', OUT)
