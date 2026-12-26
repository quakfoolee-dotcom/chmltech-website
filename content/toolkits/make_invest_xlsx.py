"""Chmltech Investment Business Case Toolkit workbook (V2, red-team fixes).
Sheets: Cover, How to use, 1 Cash flows, 2 Scenarios, 3 Funding, 4 Risks and decision, 5 Business case.
Formulas mirror assets/js/invest-toolkit.js: yearly cash flows, Excel NPV and IRR (IRR only when the cash flows change sign once,
wrapped in IFERROR), simple and discounted payback, ROI, best/likely/worst with a delay, NPV for ±20% on six drivers, break-even
benefit, grant / tax credit / term loan and the owner's cash. Run: python3 content/toolkits/make_invest_xlsx.py [output path]"""
import sys
OUTP = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/outputs/Chmltech_Investment_Business_Case_Toolkit_V2.xlsx'
exec(open('/home/claude/build/xlsx_helpers_ai.py').read()
     .replace("VER = 'V1 · December 2026'", "VER = 'V2 · December 2026'")
     .replace("'/mnt/user-data/outputs/Chmltech_Digital_AI_Adoption_Toolkit_V1.xlsx'", repr(OUTP))
     .replace('Chmltech Digital and AI Adoption Toolkit · chmltech.com/digital-ai-adoption-toolkit', 'Chmltech Investment Business Case Toolkit · chmltech.com/investment-business-case-toolkit'))
from openpyxl.chart import BarChart, Reference, Series
from openpyxl.chart.series import SeriesLabel
from openpyxl.chart.data_source import StrRef
from openpyxl.utils import get_column_letter as CL

INDS = ['Manufacturing', 'Distribution and wholesale', 'Construction and trades', 'Retail and e-commerce', 'Food and beverage', 'Professional services', 'Technology', 'Health care', 'Other']
TYPES = ['Equipment or machinery', 'Automation or robotics', 'Software or IT system', 'Building or facility upgrade', 'Vehicles or fleet', 'Other']
CHECKS = ['Firm quotes in hand for equipment, installation and training',
          "Today's baseline measured for at least four weeks (output, labour hours, scrap)",
          "Supplier's promised gain in writing, tied to an acceptance test",
          'Financing confirmed in principle with the lender or lessor',
          'Funding checked, and applications timed before you commit spending',
          'Accountant has reviewed tax, capital cost allowance (CCA) and how funding affects them',
          'A named owner and a ramp-up plan (training, spare parts)',
          'The business can live with the worst case']
EX_CHECKS = [1, 1, 0, 1, 0, 0, 0, 0]
MONEY = '$#,##0;-$#,##0'
PB_FMT = '[=0]"Immediately";[<0.05]"Under 0.1 years";0.0" years"'
YRS = list(range(11))


def ex(c, center=False):
    c.font = font(italic=True, color=MUTED); c.fill = fill('EEEEEE'); c.border = BOX; c.alignment = CENTER if center else WRAP


def note(ws, ref, text, h=None):
    ws[ref] = text; ws[ref].font = font(size=9, italic=True, color=MUTED); ws[ref].alignment = WRAP
    if h: ws.row_dimensions[ws[ref].row].height = h


def dv_num(ws, rng, lo, hi, msg, whole=False):
    d = DataValidation(type='whole' if whole else 'decimal', operator='between', formula1=str(lo), formula2=str(hi), allow_blank=True)
    d.error = msg; d.errorTitle = 'Check the number'; d.showErrorMessage = True; ws.add_data_validation(d); d.add(rng)


def cash_helpers(ws, col_cf, col_cum, col_s, col_chg, r0, n=11):
    """Cumulative, sign-tracker and sign-change helper columns for a cash-flow column (years 0..10 in rows r0..r0+10)."""
    for i in range(n):
        r = r0 + i; g = f'{col_cf}{r}'
        ws[f'{col_cum}{r}'] = f'=IF({g}="","",SUM({col_cf}${r0}:{col_cf}{r}))'
        if i == 0:
            ws[f'{col_s}{r}'] = f'=IF({g}="",0,SIGN({g}))'; ws[f'{col_chg}{r}'] = 0
        else:
            p = f'{col_s}{r - 1}'
            ws[f'{col_s}{r}'] = f'=IF({g}="",{p},IF({g}<>0,SIGN({g}),{p}))'
            ws[f'{col_chg}{r}'] = f'=IF({g}="",0,IF(AND(SIGN({g})<>0,{p}<>0,SIGN({g})<>{p}),1,0))'
    rng = lambda c: f'{c}{r0}:{c}{r0 + n - 1}'
    return rng(col_cf), rng(col_cum), rng(col_chg)


def f_irr(cf, chg, guard):
    return (f'=IF(NOT({guard}),"",IF(SUM({chg})=0,IF(COUNTIF({cf},"<0")=0,"No IRR (no cash put in)","No IRR (no payback in cash)"),IF(SUM({chg})>1,"Not meaningful (cash flows change sign more than once); use NPV",'
            f'IFERROR(IRR({cf},0.1),IFERROR(IRR({cf},-0.5),IFERROR(IRR({cf},-0.9),IFERROR(IRR({cf},3),"No IRR")))))))')


def f_pb(cf, cum, guard, life):
    # V2: payback = the point after which the cumulative cash stays at or above zero (position of the last negative cumulative + interpolation)
    neg = f'SUMPRODUCT(MAX(ISNUMBER({cum})*({cum}<0)*(ROW({cum})-ROW(INDEX({cum},1,1))+1)))'
    return (f'=IF(NOT({guard}),"",IF({neg}=0,0,IF({neg}>=COUNT({cf}),"Not within "&{life}&IF({life}=1," year"," years"),'
            f'({neg}-1)-INDEX({cum},{neg})/INDEX({cf},{neg}+1))))')


def f_npv(cf_first, cf_rest, rate):
    return f'NPV({rate},{cf_rest})+{cf_first}'


# ------------------------------------------------------------------ Cover
ws = wb.active; ws.title = 'Cover'; ws.sheet_view.showGridLines = False
for col, w in {'A': 4, 'B': 30, 'C': 70}.items(): ws.column_dimensions[col].width = w
img = XLImage(LOGO); img.width, img.height = 130, 94; ws.add_image(img, 'B2')
ws['B9'] = 'CHMLTECH  |  SME TOOLKIT'; ws['B9'].font = font(size=10, bold=True, color=GDK)
ws['B10'] = 'Investment Business Case Toolkit'; ws['B10'].font = font(size=26, bold=True, color=NAVY)
ws['B11'] = 'Know the payback before you sign the purchase order.'; ws['B11'].font = font(size=13, color=BLUE)
ws['B13'] = ('A working file for owners and managers of Canadian small and medium-sized businesses deciding on a capital project: '
             'NPV, IRR and payback, best and worst cases, what moves the answer most, grants, tax credits and a loan, and a one-page business case.')
ws.merge_cells('B13:C13'); ws['B13'].alignment = WRAP; ws['B13'].font = font(size=11); ws.row_dimensions[13].height = 44
ws['B15'] = 'Contents'; ws['B15'].font = font(size=12, bold=True, color=NAVY)
contents = [('How to use', 'Steps, the colour key and the terms in plain language'),
            ('1 Cash flows', 'Project cost, yearly benefits and running costs: NPV, IRR, paybacks, ROI and a year-by-year table with a chart'),
            ('2 Scenarios', 'Best, likely and worst cases, NPV for each driver 20% worse and better, and the break-even benefit'),
            ('3 Funding', 'Grant, tax credit and term loan: the case with and without them, and the loan schedule'),
            ('4 Risks and decision', 'Risks and mitigations, the go/no-go checklist, your recommendation and actions'),
            ('5 Business case', 'Everything on one page, with the next 90 days')]
for i, (s_, d) in enumerate(contents):
    r = 16 + i
    c = ws.cell(row=r, column=2, value=s_); c.hyperlink = Hyperlink(ref=c.coordinate, location=f"'{s_}'!A1"); c.font = font(size=11, color=BLUE, underline='single')
    ws.cell(row=r, column=3, value=d).font = font(size=11)
ws['B23'] = 'Also online'; ws['B23'].font = font(size=12, bold=True, color=NAVY)
links = [('Interactive version, free: chmltech.com/investment-business-case-toolkit', 'https://www.chmltech.com/investment-business-case-toolkit'),
         ('A worked payback example: chmltech.com/post/oee-project-payback', 'https://www.chmltech.com/post/oee-project-payback'),
         ('Find grants, credits and loans: chmltech.com/funding', 'https://www.chmltech.com/funding')]
for i, (t, u) in enumerate(links):
    c = ws.cell(row=24 + i, column=2, value=t); c.hyperlink = u; c.font = font(size=11, color=BLUE, underline='single')
ws['B28'] = ('This workbook is a planning aid. Tax is simplified (no capital cost allowance), and grant, credit and loan figures are your own assumptions, '
             'not program or lender commitments. It is not accounting, tax, legal or financial advice; check decisions with your accountant and lender.')
ws.merge_cells('B28:C28'); ws['B28'].alignment = WRAP; ws['B28'].font = font(size=9, italic=True, color=MUTED); ws.row_dimensions[28].height = 40
ws['B30'] = f'© 2026 Chmltech Ltd. · Vancouver, BC · info@chmltech.com · {VER}'; ws['B30'].font = font(size=9, color=MUTED)
ws.page_setup.orientation = 'portrait'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 1; ws.sheet_properties.pageSetUpPr.fitToPage = True

# ------------------------------------------------------------------ How to use
ws = sheet('How to use', {'A': 4, 'B': 26, 'C': 92}, 'How to use this workbook', 'Work through the tabs in order. Each tab feeds the next, so you only type things once.')
steps = [('1 Cash flows', 'Enter the project, the one-time cost, and what the investment saves, adds and costs to run each year at full performance. Set the life, discount rate and (optionally) a tax rate and the payback you would accept.'),
         ('2 Scenarios', 'Adjust the best, likely and worst cases (benefits %, cost %, months of delay). Read which driver moves the NPV most and how far benefits can fall.'),
         ('3 Funding', 'Enter the grant, tax credit and term loan you expect, as your own assumptions. Use chmltech.com/funding to find programs that may fit.'),
         ('4 Risks and decision', 'List the risks and how you will handle them, mark Yes against the checklist items that are done, pick a recommendation and add your actions.'),
         ('5 Business case', 'Check the one-page summary and use it with your team, your accountant, your board or your lender.')]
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
ws['C14'] = ('Grey italic cells show the example, Fraser Precision Fabricators (a fictional ~$10M manufacturer from Chmltech\'s working capital and profitability series) '
             'buying a robotic welding cell. They are not counted.')
ws['C14'].alignment = WRAP; ws.row_dimensions[14].height = 30
section(ws, 'B16', 'The terms in plain language')
terms = [('NPV', 'Net present value: every year\'s cash, discounted at your cost of capital, less the cost. Above $0, the investment earns more than your money costs. Excel\'s NPV function.'),
         ('IRR', 'Internal rate of return: the discount rate at which NPV is $0. Shown only when the cash flows change sign once (otherwise there may be no IRR, or more than one). Excel\'s IRR function.'),
         ('Payback', 'Years until the cumulative cash reaches zero, counted within the year. Discounted payback does the same with discounted cash.'),
         ('ROI', 'Total net gain over the life (all cash in less the cost, not discounted) divided by the cost.'),
         ('Tax', 'Optional; blank = before tax. The rate is applied to yearly benefits less running costs; in a year when running costs are larger, the tax is negative (the loss is assumed to lower tax on the rest of your profit). CCA, including faster first-year write-offs such as the accelerated investment incentive, is left out, which usually makes the after-tax result look worse than it will be. Ask your accountant.')]
for i, (a, b) in enumerate(terms):
    ws.cell(row=17 + i, column=2, value=a).font = font(bold=True); ws.cell(row=17 + i, column=2).alignment = WRAP; c = ws.cell(row=17 + i, column=3, value=b); c.font = font(); c.alignment = WRAP; ws.row_dimensions[17 + i].height = 30 if a != 'Tax' else 58

# ------------------------------------------------------------------ 1 Cash flows
C1 = '1 Cash flows'
ws = sheet(C1, {'A': 4, 'B': 34, 'C': 44, 'D': 17, 'E': 15, 'F': 17, 'G': 15, 'H': 15, 'I': 15, 'J': 17, 'K': 4, 'L': 6, 'M': 6, 'N': 10},
           '1 · Cash flows and returns', 'One-time cost, and what the investment saves, adds and costs to run each year at full performance. All amounts in today\'s dollars.')
for lbl, r in (('Business name', 4), ('Industry', 5), ('Employees', 6), ('What are you investing in?', 7), ('Type of investment', 8), ('The decision, in one sentence', 9)):
    ws.cell(row=r, column=2, value=lbl).font = font(bold=True); inp(ws.cell(row=r, column=4))
for r in (4, 7, 9): ws.merge_cells(f'D{r}:J{r}')
for r in (5, 6, 8): ws.merge_cells(f'D{r}:F{r}')
ws.row_dimensions[9].height = 32
dv_list(ws, INDS, 'D5'); dv_list(ws, ['1–9', '10–49', '50–99', '100–499'], 'D6'); dv_list(ws, TYPES, 'D8')
note(ws, 'B10', 'Example: Fraser Precision Fabricators (example) · Manufacturing · 10–49 · Robotic welding cell · "Approve $430,000 for a robotic welding cell on the bracket and frame line, to move two welders to custom work and add capacity for the new trailer-frame contract."', 28)
ws.merge_cells('B10:J10')
hdr(ws, 12, ['Figure', 'What to include', 'Your number'], start=2)
ws['F12'] = 'Example'; ws['F12'].font = font(bold=True, color='FFFFFF'); ws['F12'].fill = fill(MUTED); ws['F12'].alignment = CENTER
CFROWS = [('g', 'One-time project cost'),
          ('eq', 'Equipment ($)', 'Purchase price, delivered', 350000, MONEY, (0, 1e10)),
          ('inst', 'Installation and integration ($)', 'Site work, wiring, guarding, programming', 40000, MONEY, (0, 1e10)),
          ('train', 'Training and start-up ($)', 'Training, trial runs, output lost while starting up', 15000, MONEY, (0, 1e10)),
          ('oth', 'Other one-time costs ($)', 'Fixtures, permits, contingency', 25000, MONEY, (0, 1e10)),
          ('tot',),
          ('g', 'Each year at full performance'),
          ('sav', 'Yearly savings ($)', 'Labour, scrap and rework, energy, outsourcing you stop paying', 120000, MONEY, (0, 1e10)),
          ('mar', 'Extra margin from added sales ($)', 'Contribution margin on the extra sales, not the revenue (example: about $69,000 of sales at a 58% contribution margin)', 40000, MONEY, (0, 1e10)),
          ('run', 'Yearly running costs ($)', 'Maintenance, service contract, energy, licences, consumables', 18000, MONEY, (0, 1e10)),
          ('ramp', 'First-year benefit (% of full)', 'Blank = 100 (full benefit in year 1). New equipment rarely delivers from day one.', 50, '0', (0, 100)),
          ('salv', 'Salvage value at the end ($)', 'What you could sell it for in the last year', 30000, MONEY, (0, 1e10)),
          ('g', 'Life, cost of capital and tax'),
          ('life', 'Project life (years)', 'Whole years, 1 to 10. Blank = 10.', 10, '0', (1, 10)),
          ('rate', 'Discount rate (cost of capital, %)', 'Your borrowing rate or the return you expect. Blank = 10 (a common rule of thumb). Type 10, not 10%.', 10, '0.0', (0, 50)),
          ('tax', 'Income tax rate (%, optional)', 'Blank = before tax. Applied to benefits less running costs; no CCA.', None, '0.0', (0, 60)),
          ('target', 'Payback you would accept (years, optional)', 'Many SMEs look for 3 to 5 years (a rule of thumb).', 4, '0.0', (0, 30))]
I = {}
r = 13
for row in CFROWS:
    if row[0] == 'g':
        ws.cell(row=r, column=2, value=row[1]).font = font(bold=True, color=NAVY); r += 1; continue
    if row[0] == 'tot':
        out(ws.cell(row=r, column=2, value='Total project cost'), bold=True)
        ws[f'D{r}'] = f'=N(D{r - 4})+N(D{r - 3})+N(D{r - 2})+N(D{r - 1})'; out(ws[f'D{r}'], center=True, bold=True); ws[f'D{r}'].number_format = MONEY
        ws[f'F{r}'] = f'=SUM(F{r - 4}:F{r - 1})'; ex(ws[f'F{r}'], center=True); ws[f'F{r}'].number_format = MONEY
        for c_ in 'BCD': ws[f'{c_}{r}'].fill = fill('E6EEF8')
        I['cost'] = f"'{C1}'!$D${r}"; r += 2; continue
    k, lab, hint, exv, fmt, (lo, hi) = row
    out(ws.cell(row=r, column=2, value=lab), bold=True); out(ws.cell(row=r, column=3, value=hint)); ws.cell(row=r, column=3).font = font(size=9, color=MUTED)
    inp(ws.cell(row=r, column=4), center=True); ws.cell(row=r, column=4).number_format = fmt
    if k in ('life', 'rate', 'ramp'): ws.cell(row=r, column=4).value = {'life': 10, 'rate': 10, 'ramp': None}[k]
    ex(ws.cell(row=r, column=6, value=exv if exv is not None else 'blank'), center=True); ws.cell(row=r, column=6).number_format = fmt
    dv_num(ws, f'D{r}', lo, hi, f'Enter {lo} to {hi:g}.' if hi < 1e10 else 'Enter an amount of 0 or more, in dollars.', whole=(k == 'life'))
    ws.row_dimensions[r].height = 30 if len(hint) > 60 else 20
    I[k] = f"'{C1}'!$D${r}"; I[k + '_r'] = r; r += 1
# effective values (hidden helper column N)
EFF = {'ramp': f'=IF(ISNUMBER(D{I["ramp_r"]}),D{I["ramp_r"]},100)/100', 'life': f'=IF(ISNUMBER(D{I["life_r"]}),ROUND(D{I["life_r"]},0),10)',
       'rate': f'=IF(ISNUMBER(D{I["rate_r"]}),D{I["rate_r"]},10)/100', 'tax': f'=N(D{I["tax_r"]})/100'}
E = {}
for k, f in EFF.items():
    rr = I[k + '_r']; ws[f'N{rr}'] = f; ws[f'N{rr}'].font = font(size=8, color=MUTED); E[k] = f"'{C1}'!$N${rr}"
ws.column_dimensions['N'].hidden = True
COST, RAMP, LIFE, RATE, TAX = I['cost'], E['ramp'], E['life'], E['rate'], E['tax']
BFULL = f"(N({I['sav']})+N({I['mar']}))"; RUN = f"N({I['run']})"; SALV = f"N({I['salv']})"
HAS = f'{COST}>0'
# results
R = r + 1
section(ws, f'B{R}', 'Results')
Y0 = R + 14  # first row of the year table (year 0)
CFR, CUM, CHG = f'$G${Y0}:$G${Y0 + 10}', f'$H${Y0}:$H${Y0 + 10}', f'$M${Y0}:$M${Y0 + 10}'
DCF, DCUM = f'$I${Y0}:$I${Y0 + 10}', f'$J${Y0}:$J${Y0 + 10}'
res = [('Net present value (NPV)', f'=IF(NOT({HAS}),"",{f_npv(f"G{Y0}", f"G{Y0 + 1}:G{Y0 + 10}", RATE)})', MONEY),
       ('Internal rate of return (IRR)', f_irr(CFR, CHG, HAS), '0.0%'),
       ('Payback', f_pb(CFR, CUM, HAS, LIFE), PB_FMT),
       ('Discounted payback', f_pb(DCF, DCUM, HAS, LIFE), PB_FMT),
       ('ROI over the life (total net gain ÷ cost, not discounted)', f'=IF(NOT({HAS}),"",SUM({CFR})/{COST})', '0%')]
RS = {}
for i, (lab, f, fmt) in enumerate(res):
    rr = R + 1 + i; out(ws.cell(row=rr, column=2, value=lab), bold=True); ws.merge_cells(f'B{rr}:C{rr}')
    ws[f'D{rr}'] = f; out(ws[f'D{rr}'], center=True, bold=True); ws[f'D{rr}'].number_format = fmt
    RS[lab.split(' (')[0]] = f"'{C1}'!$D${rr}"
NPV1, IRR1, PB1, DPB1, ROI1 = RS['Net present value'], RS['Internal rate of return'], RS['Payback'], RS['Discounted payback'], RS['ROI over the life']
ws[f'D{R + 1}'].fill = fill('E6EEF8')
ws[f'B{R + 7}'] = (f'=IF(NOT({HAS}),"Enter the project cost (more than $0) to see the results.",IF(D{R + 1}>=0,"The investment earns more than your "&TEXT({RATE}*100,"0.#")&"% cost of capital: it adds about "&TEXT(D{R + 1},"$#,##0")&" of value over "&{LIFE}&" years.",'
                   f'"On these numbers the investment does not earn your "&TEXT({RATE}*100,"0.#")&"% cost of capital. Look at the scenarios and the break-even benefit on 2 Scenarios.")&IF({BFULL}=0," Enter the yearly savings or extra margin.",IF({RUN}>={BFULL}," Running costs are as large as the benefits: the investment never pays back.","")))')
ws[f'B{R + 7}'].font = font(bold=True, color=NAVY); ws.merge_cells(f'B{R + 7}:J{R + 7}'); ws[f'B{R + 7}'].alignment = WRAP; ws.row_dimensions[R + 7].height = 30
ws[f'B{R + 8}'] = f'=IF(AND(ISNUMBER({I["target"]}),{I["target"]}>0,{HAS}),IF(AND(ISNUMBER(D{R + 3}),D{R + 3}<={I["target"]}),"Payback is within the "&{I["target"]}&" years you would accept.","Payback is longer than the "&{I["target"]}&" years you would accept."),"")'
ws[f'B{R + 8}'].font = font(color=NAVY); ws.merge_cells(f'B{R + 8}:J{R + 8}')
note(ws, f'B{R + 9}', 'NPV uses Excel\'s NPV function on years 1 to 10 plus year 0. IRR uses Excel\'s IRR, shown only when the cash flows change sign once. Tax: the rate is applied to benefits less running costs (negative in a loss year); CCA, salvage and funding are not taxed or deducted here, so after-tax results are usually understated. Payback assumes cash comes in evenly through each year.', 40)
ws.merge_cells(f'B{R + 9}:J{R + 9}')
section(ws, f'B{Y0 - 2}', 'Year by year')
hdr(ws, Y0 - 1, ['Year', 'Benefits', 'Running costs', 'Income tax', 'Cost and salvage', 'Net cash flow', 'Cumulative', 'Discounted', 'Cumulative discounted'], start=2)
for t in YRS:
    rr = Y0 + t; B_ = f'B{rr}'
    ws[B_] = t; out(ws[B_], center=True, bold=True)
    ws[f'C{rr}'] = f'=IF(OR(NOT({HAS}),{B_}>{LIFE}),"",IF({B_}=0,0,{BFULL}*IF({B_}=1,{RAMP},1)))'
    ws[f'D{rr}'] = f'=IF(C{rr}="","",IF({B_}=0,0,-{RUN}))'
    ws[f'E{rr}'] = f'=IF(C{rr}="","",IF({B_}=0,0,-(C{rr}+D{rr})*{TAX}))'
    ws[f'F{rr}'] = f'=IF(C{rr}="","",IF({B_}=0,-{COST},IF({B_}={LIFE},{SALV},0)))'
    ws[f'G{rr}'] = f'=IF(C{rr}="","",C{rr}+D{rr}+E{rr}+F{rr})'
    ws[f'I{rr}'] = f'=IF(G{rr}="","",G{rr}/(1+{RATE})^{B_})'
    ws[f'J{rr}'] = f'=IF(I{rr}="","",SUM(I${Y0}:I{rr}))'
    for c_ in 'CDEFGHIJ': out(ws[f'{c_}{rr}'], center=True, bold=c_ == 'G'); ws[f'{c_}{rr}'].number_format = '$#,##0;[Red]-$#,##0'
cash_helpers(ws, 'G', 'H', 'L', 'M', Y0)
for c_ in 'LM':
    ws.column_dimensions[c_].hidden = True
ch = BarChart(); ch.type = 'col'; ch.title = 'Cumulative cash by year'; ch.height = 7.5; ch.width = 22
ch.y_axis.title = 'Cumulative cash ($)'; ch.x_axis.title = 'Year'; ch.y_axis.number_format = '#,##0'
se = Series(Reference(ws, min_col=8, min_row=Y0, max_row=Y0 + 10)); se.tx = SeriesLabel(v='Cumulative cash'); ch.series.append(se)
se2 = Series(Reference(ws, min_col=10, min_row=Y0, max_row=Y0 + 10)); se2.tx = SeriesLabel(v='Cumulative discounted'); ch.series.append(se2)
ch.set_categories(Reference(ws, min_col=2, min_row=Y0, max_row=Y0 + 10))
ch.roundedCorners = False; ch.title.overlay = False; ch.x_axis.title.overlay = False; ch.y_axis.title.overlay = False; ch.x_axis.delete = False; ch.y_axis.delete = False
ch.legend.position = 'b'
ws.add_chart(ch, f'B{Y0 + 12}')
ws.freeze_panes = 'A13'
NPV0F = f'(-{COST}-{RUN}*(1-{TAX})*IF({RATE}=0,{LIFE},(1-(1+{RATE})^-{LIFE})/{RATE})+{SALV}/(1+{RATE})^{LIFE})'

# ------------------------------------------------------------------ 2 Scenarios
C2 = '2 Scenarios'
w2 = {'A': 4, 'B': 30, 'C': 15, 'D': 15, 'E': 15, 'F': 15, 'G': 15, 'H': 15}
for i in range(9, 9 + 7): w2[CL(i)] = 13
ws = sheet(C2, w2, '2 · Scenarios and sensitivity', 'Best, likely and worst cases, which assumption moves the NPV most, and the break-even benefit. Funding is left out, so you see the project on its own.')
hdr(ws, 4, ['', 'Best case', 'Likely case', 'Worst case'], start=2)
SCD = [('Benefits (% of your estimate)', (110, 100, 75), (0, 300)), ('Project cost (% of quote)', (95, 100, 115), (0, 300)), ('Delay before benefits start (months)', (0, 0, 6), (0, 36))]
for i, (lab, vals, (lo, hi)) in enumerate(SCD):
    rr = 5 + i; out(ws.cell(row=rr, column=2, value=lab), bold=True)
    for j, v in enumerate(vals):
        c = ws.cell(row=rr, column=3 + j, value=v); inp(c, center=True); c.number_format = '0'
    dv_num(ws, f'C{rr}:E{rr}', lo, hi, f'Enter {lo} to {hi}.', whole=(i == 2))
note(ws, 'B8', 'The example uses these defaults. A delay pushes the benefits later; running costs and the project life stay as they are. Blank = the default shown on the web toolkit (110/95/0, 100/100/0, 75/115/6).', 28)
ws.merge_cells('B8:H8')
# per-scenario yearly table
T0 = 32  # year 0 row
section(ws, f'B{T0 - 3}', 'Scenario cash flows (worked out from 1 Cash flows)')
SCOL = []  # (ben, net, cum, sign, chg) letters per scenario
names = ['Best', 'Likely', 'Worst']
for j in range(3):
    base = 3 + j * 3
    cols = [CL(base + q) for q in range(3)] + [CL(27 + j * 2), CL(28 + j * 2)]
    SCOL.append(cols)
    ws.merge_cells(f'{cols[0]}{T0 - 2}:{cols[2]}{T0 - 2}'); ws[f'{cols[0]}{T0 - 2}'] = names[j] + ' case'; ws[f'{cols[0]}{T0 - 2}'].font = font(bold=True, color=NAVY)
    for q, lab in enumerate(['Benefits', 'Net cash', 'Cumulative', 'sign', 'chg']):
        c = ws.cell(row=T0 - 1, column=(base + q) if q < 3 else (27 + j * 2 + q - 3), value=lab); c.font = font(bold=True, color='FFFFFF' if q < 3 else MUTED, size=9); c.fill = fill(BLUE if q < 3 else 'FFFFFF'); c.alignment = CENTER
hdr(ws, T0 - 1, ['Year'], start=2)
for t in YRS:
    rr = T0 + t; ws[f'B{rr}'] = t; out(ws[f'B{rr}'], center=True, bold=True)
    for j, cols in enumerate(SCOL):
        sc = CL(3 + j); bm, cm, d = f'${sc}$5/100', f'${sc}$6/100', f'N(${sc}$7)'
        k_ = f'INT({d}/12)'; f_ = f'(({d})-12*{k_})/12'
        P = lambda x: f'IF(({x})<=0,0,IF(({x})=1,{RAMP},1))'
        ben = f'{BFULL}*{bm}*((1-{f_})*{P(f"$B{rr}-{k_}")}+{f_}*{P(f"$B{rr}-{k_}-1")})'
        ws[f'{cols[0]}{rr}'] = f'=IF(OR(NOT({HAS}),$B{rr}>{LIFE}),"",IF($B{rr}=0,0,{ben}))'
        ws[f'{cols[1]}{rr}'] = f'=IF({cols[0]}{rr}="","",IF($B{rr}=0,-{COST}*{cm},({cols[0]}{rr}-{RUN})*(1-{TAX})+IF($B{rr}={LIFE},{SALV},0)))'
        for q in range(3): out(ws[f'{cols[q]}{rr}'], center=True); ws[f'{cols[q]}{rr}'].number_format = '#,##0;[Red]-#,##0'
        for q in (3, 4): ws[f'{cols[q]}{rr}'].font = font(size=8, color=MUTED)
for cols in SCOL:
    cash_helpers(ws, cols[1], cols[2], cols[3], cols[4], T0)
SCR = {}
labs = ['NPV', 'IRR', 'Payback', 'Project cost']
for i, lab in enumerate(labs):
    rr = 10 + i; out(ws.cell(row=rr, column=2, value=lab), bold=True)
    for j, cols in enumerate(SCOL):
        cf, cum, chg = f'${cols[1]}${T0}:${cols[1]}${T0 + 10}', f'${cols[2]}${T0}:${cols[2]}${T0 + 10}', f'${cols[4]}${T0}:${cols[4]}${T0 + 10}'
        c = ws.cell(row=rr, column=3 + j)
        if lab == 'NPV': c.value = f'=IF(NOT({HAS}),"",{f_npv(f"{cols[1]}{T0}", f"{cols[1]}{T0 + 1}:{cols[1]}{T0 + 10}", RATE)})'; c.number_format = MONEY
        elif lab == 'IRR': c.value = f_irr(cf, chg, HAS); c.number_format = '0.0%'
        elif lab == 'Payback': c.value = f_pb(cf, cum, HAS, LIFE); c.number_format = PB_FMT
        else: c.value = f'=IF(NOT({HAS}),"",{COST}*{CL(3 + j)}6/100)'; c.number_format = MONEY
        out(c, center=True, bold=lab == 'NPV')
        SCR[(lab, j)] = f"'{C2}'!${CL(3 + j)}${rr}"
ws.conditional_formatting.add('C10:E10', CellIsRule(operator='lessThan', formula=['0'], font=Font(color='9A2B17', bold=True)))
# tornado
section(ws, 'B15', 'Which assumption matters most? NPV with each driver 20% worse or better')
hdr(ws, 16, ['Driver', 'NPV at −20%', 'NPV at +20%', '20% worse', '20% better', 'Swing'], start=2)
PVA = lambda r_: f'IF(({r_})=0,{LIFE},(1-(1+({r_}))^-{LIFE})/({r_}))'
def npv_var(cm='1', sm='1', mm='1', rm='1', vm='1', rr_='1'):
    r_ = f'{RATE}*{rr_}'
    pvb = f'({PVA(r_)}-(1-{RAMP})/(1+{r_}))'
    return (f'(-{COST}*{cm}+(1-{TAX})*(N({I["sav"]})*{sm}+N({I["mar"]})*{mm})*{pvb}-(1-{TAX})*{RUN}*{rm}*{PVA(r_)}+{SALV}*{vm}/(1+{r_})^{LIFE})')
DRV = [('Project cost', 'cm'), ('Yearly savings', 'sm'), ('Extra margin', 'mm'), ('Running costs', 'rm'), ('Salvage value', 'vm'), ('Discount rate', 'rr_')]
for i, (nm, key) in enumerate(DRV):
    rr = 17 + i; out(ws.cell(row=rr, column=2, value=nm), bold=True)
    ws[f'C{rr}'] = f'=IF(NOT({HAS}),"",{npv_var(**{key: "0.8"})})'; ws[f'D{rr}'] = f'=IF(NOT({HAS}),"",{npv_var(**{key: "1.2"})})'
    ws[f'E{rr}'] = f'=IF(C{rr}="","",MIN(C{rr},D{rr}))'; ws[f'F{rr}'] = f'=IF(C{rr}="","",MAX(C{rr},D{rr}))'; ws[f'G{rr}'] = f'=IF(C{rr}="","",F{rr}-E{rr})'
    ws[f'AH{rr}'] = f'=IF(G{rr}="","",G{rr}+(10-ROW())/1000000)'
    for c_ in 'CDEFG': out(ws[f'{c_}{rr}'], center=True, bold=c_ == 'G'); ws[f'{c_}{rr}'].number_format = '$#,##0;[Red]-$#,##0'
    ws[f'AH{rr}'].font = font(size=8, color=MUTED)
for i in range(27, 35): ws.column_dimensions[CL(i)].hidden = True
ws['B23'] = 'Your case (likely, no funding)'; ws['B23'].font = font(bold=True)
ws['C23'] = f'=IF(NOT({HAS}),"",{npv_var()})'; out(ws['C23'], center=True, bold=True); ws['C23'].number_format = MONEY
note(ws, 'D23', 'Check: same as the NPV on 1 Cash flows.')
ws.merge_cells('D23:H23')
section(ws, 'J15', 'Sorted by swing (for the chart)')
hdr(ws, 16, ['Driver', '', 'Lower NPV vs your case', '', 'Higher NPV vs your case', ''], start=10)
ws.merge_cells('J16:K16'); ws.merge_cells('L16:M16'); ws.merge_cells('N16:O16')
for i in range(6):
    rr = 17 + i; key = f'MATCH(LARGE($AH$17:$AH$22,{i + 1}),$AH$17:$AH$22,0)'
    ws[f'J{rr}'] = f'=IFERROR(INDEX($B$17:$B$22,{key}),"")'; ws.merge_cells(f'J{rr}:K{rr}')
    ws[f'L{rr}'] = f'=IFERROR(INDEX($E$17:$E$22,{key})-$C$23,0)'; ws.merge_cells(f'L{rr}:M{rr}')
    ws[f'N{rr}'] = f'=IFERROR(INDEX($F$17:$F$22,{key})-$C$23,0)'; ws.merge_cells(f'N{rr}:O{rr}')
    for c_ in 'JLN': out(ws[f'{c_}{rr}'], center=c_ != 'J')
    ws[f'L{rr}'].number_format = ws[f'N{rr}'].number_format = '$#,##0;[Red]-$#,##0'
tch = BarChart(); tch.type = 'bar'; tch.grouping = 'clustered'; tch.overlap = 100; tch.title = 'Change in NPV, driver 20% worse or better'; tch.height = 6.4; tch.width = 15
for col_, nm in ((12, 'Lower NPV'), (14, 'Higher NPV')):
    s_ = Series(Reference(ws, min_col=col_, min_row=17, max_row=22)); s_.tx = SeriesLabel(v=nm); tch.series.append(s_)
tch.series[0].graphicalProperties.solidFill = 'C7841F'; tch.series[1].graphicalProperties.solidFill = '0B6FA4'
tch.set_categories(Reference(ws, min_col=10, min_row=17, max_row=22)); tch.y_axis.number_format = '#,##0'
tch.x_axis.scaling.orientation = 'maxMin'; tch.x_axis.delete = False; tch.y_axis.delete = False; tch.legend.position = 'b'; tch.title.overlay = False
tch.x_axis.tickLblPos = 'low'
from openpyxl.chart.text import RichText
from openpyxl.drawing.text import Paragraph, ParagraphProperties, CharacterProperties
tch.x_axis.txPr = RichText(p=[Paragraph(pPr=ParagraphProperties(defRPr=CharacterProperties(sz=800)), endParaRPr=CharacterProperties(sz=800))])
ws.add_chart(tch, 'G3')
section(ws, 'B25', 'Break-even benefit')
ws['B26'] = 'Yearly benefit at which NPV = $0'; ws['B26'].font = font(bold=True)
ws['C26'] = f'=IF(OR(NOT({HAS}),{BFULL}<=0),"",IF({NPV1}={NPV0F},"",-{NPV0F}/({NPV1}-{NPV0F})*{BFULL}))'; out(ws['C26'], center=True, bold=True); ws['C26'].number_format = MONEY
ws['B27'] = 'As a share of your estimate'; ws['B27'].font = font(bold=True)
ws['C27'] = f'=IF(C26="","",C26/{BFULL})'; out(ws['C27'], center=True); ws['C27'].number_format = '0%'
ws['D26'] = (f'=IF(C26="","Enter yearly savings or extra margin on 1 Cash flows.",IF(C26<=0,"NPV stays positive even with no benefits.",IF(C27<=1,"Benefits can fall "&TEXT(1-C27,"0%")&" before the investment stops earning your "&TEXT({RATE}*100,"0.#")&"% cost of capital.",'
             f'"Benefits would need to be "&TEXT(C27-1,"0%")&" higher than your estimate to earn your cost of capital.")))')
ws['D26'].font = font(bold=True, color=NAVY); ws.merge_cells('D26:H27'); ws['D26'].alignment = WRAP
BE = f"'{C2}'!$C$26"; BEP = f"'{C2}'!$C$27"
ws.freeze_panes = 'A5'

# ------------------------------------------------------------------ 3 Funding
C3 = '3 Funding'
ws = sheet(C3, {'A': 4, 'B': 34, 'C': 44, 'D': 17, 'E': 16, 'F': 17, 'G': 16, 'H': 16, 'I': 16, 'J': 4, 'K': 6, 'L': 6, 'M': 6, 'N': 6, 'O': 6, 'P': 6, 'Q': 6},
           '3 · Funding offsets', 'Grants, tax credits and a loan change your cash, not the project. These are your assumptions until a program or lender approves them. Find programs at chmltech.com/funding.')
hdr(ws, 4, ['Figure', 'Notes', 'Your number'], start=2)
ws['F4'] = 'Example'; ws['F4'].font = font(bold=True, color='FFFFFF'); ws['F4'].fill = fill(MUTED); ws['F4'].alignment = CENTER
FROWS = [('g', 'Grant'),
         ('gmode', 'Grant is', 'A % of the project cost, or a fixed amount', '% of cost', '@'),
         ('gpct', 'Grant (% of project cost)', 'Used when the grant is a % of cost', 20, '0.0'),
         ('gfix', 'Grant (fixed amount, $)', 'Used when the grant is a fixed amount', 'blank', MONEY),
         ('gcap', 'Grant cap ($, optional)', 'The most the program pays; blank = no cap', 75000, MONEY),
         ('g', 'Tax credit'),
         ('cpct', 'Tax credit (% of eligible cost)', 'Use the rate your accountant confirms; not a program rate', 'blank', '0.0'),
         ('cbase', 'Eligible cost ($, optional)', 'Blank = the whole project cost', 'blank', MONEY),
         ('cref', 'Type of credit', 'Refundable (paid even with no tax owing) or non-refundable (only reduces tax you owe)', 'Refundable', '@'),
         ('g', 'Term loan'),
         ('lamt', 'Loan amount ($)', 'Term loan or equipment financing', 300000, MONEY),
         ('lrate', 'Loan interest rate (% a year)', 'Type 8, not 8%', 8, '0.00'),
         ('lyrs', 'Loan term (years)', 'Whole years, 1 to 10; yearly payments', 7, '0')]
FI = {}
r = 5
for row in FROWS:
    if row[0] == 'g': ws.cell(row=r, column=2, value=row[1]).font = font(bold=True, color=NAVY); r += 1; continue
    k, lab, hint, exv, fmt = row
    out(ws.cell(row=r, column=2, value=lab), bold=True); out(ws.cell(row=r, column=3, value=hint)); ws.cell(row=r, column=3).font = font(size=9, color=MUTED)
    inp(ws.cell(row=r, column=4), center=True); ws.cell(row=r, column=4).number_format = fmt
    ex(ws.cell(row=r, column=6, value=exv), center=True); ws.cell(row=r, column=6).number_format = fmt
    ws.row_dimensions[r].height = 30 if len(hint) > 55 else 20
    FI[k] = f"'{C3}'!$D${r}"; FI[k + '_r'] = r; r += 1
ws[f'D{FI["gmode_r"]}'] = '% of cost'; ws[f'D{FI["cref_r"]}'] = 'Refundable'
dv_list(ws, ['% of cost', 'Fixed amount'], f'D{FI["gmode_r"]}'); dv_list(ws, ['Refundable', 'Non-refundable'], f'D{FI["cref_r"]}')
for k, lo, hi, wh in (('gpct', 0, 100, 0), ('cpct', 0, 100, 0), ('lrate', 0, 30, 0), ('lyrs', 1, 10, 1)):
    dv_num(ws, f'D{FI[k + "_r"]}', lo, hi, f'Enter {lo} to {hi}.', whole=bool(wh))
for k in ('gfix', 'gcap', 'cbase', 'lamt'):
    dv_num(ws, f'D{FI[k + "_r"]}', 0, 10000000000, 'Enter an amount of 0 or more, in dollars.')
G0 = r + 1
section(ws, f'B{G0}', 'What the funding is worth')
graw = f'IF({FI["gmode"]}="Fixed amount",N({FI["gfix"]}),{COST}*N({FI["gpct"]})/100)'
fsum = [('Grant', f'=IF(NOT({HAS}),"",MIN({COST},IF(ISNUMBER({FI["gcap"]}),MIN({FI["gcap"]},{graw}),{graw})))', MONEY),
        ('Tax credit', f'=IF(NOT({HAS}),"",N({FI["cpct"]})/100*IF(ISNUMBER({FI["cbase"]}),MIN({FI["cbase"]},{COST}),{COST}))', MONEY),
        ('Loan included?', f'=IF(AND(N({FI["lamt"]})>0,N({FI["lyrs"]})>0),"Yes","No")', '@'),
        ('Yearly loan payment', f'=IF(D{G0 + 3}="Yes",IF(N({FI["lrate"]})=0,{FI["lamt"]}/{FI["lyrs"]},PMT({FI["lrate"]}/100,{FI["lyrs"]},-{FI["lamt"]})),0)', MONEY),
        ('Years shown (longer of project and loan)', f'=MAX({LIFE},IF(D{G0 + 3}="Yes",ROUND({FI["lyrs"]},0),0))', '0')]
for i, (lab, f, fmt) in enumerate(fsum):
    rr = G0 + 1 + i; out(ws.cell(row=rr, column=2, value=lab), bold=True); ws[f'D{rr}'] = f; out(ws[f'D{rr}'], center=True, bold=True); ws[f'D{rr}'].number_format = fmt
GR, CR, LON, PMT_, HZ = (f'$D${G0 + 1}', f'$D${G0 + 2}', f'$D${G0 + 3}', f'$D${G0 + 4}', f'$D${G0 + 5}')
Q3 = lambda x: f"'{C3}'!{x}"
GRq, CRq, LONq, PMTq = Q3(GR), Q3(CR), Q3(LON), Q3(PMT_)
ws[f'B{G0 + 6}'] = f'=IF(AND({FI["cref"]}="Non-refundable",N({CR})>0),"A non-refundable credit only has value if you owe at least "&TEXT({CR},"$#,##0")&" of income tax; unused credits may carry forward. Confirm with your accountant.","")&IF(N({FI["lamt"]})>{COST}," The loan is larger than the project cost.","")&IF(N({GR})+N({CR})>{COST}," The grant and tax credit together are more than the project cost; programs usually limit combined public funding.","")'
ws[f'B{G0 + 6}'].font = font(bold=True, color='9A2B17'); ws.merge_cells(f'B{G0 + 6}:I{G0 + 6}')
# comparison
K0 = G0 + 8
section(ws, f'B{K0}', 'With and without funding')
hdr(ws, K0 + 1, ['', '', 'Project alone', 'With grant and credit', 'With the loan: your cash'], start=2)
ws.merge_cells(f'B{K0 + 1}:C{K0 + 1}')
Y3 = K0 + 12
cols3 = {'cf': 'C', 'cfg': 'D', 'pay': 'E', 'int': 'F', 'prin': 'G', 'bal': 'H', 'own': 'I'}
section(ws, f'B{Y3 - 2}', 'Year by year, with the loan schedule')
hdr(ws, Y3 - 1, ['Year', 'Project cash flow', 'With grant and credit', 'Loan payment', 'Interest', 'Principal', 'Balance owing', 'Your cash after the payment'], start=2)
for t in YRS:
    rr = Y3 + t; B_ = f'B{rr}'; ws[B_] = t; out(ws[B_], center=True, bold=True)
    ws[f'C{rr}'] = f"='{C1}'!G{Y0 + t}&\"\"" if False else f"=IF('{C1}'!G{Y0 + t}=\"\",\"\",'{C1}'!G{Y0 + t})"
    ws[f'D{rr}'] = f'=IF(C{rr}="","",C{rr}+IF({B_}=1,N({GR})+N({CR}),0))'
    act = f'AND({LON}="Yes",{B_}>=1,{B_}<=ROUND({FI["lyrs"]},0))'
    ws[f'E{rr}'] = f'=IF({act},{PMT_},"")'
    prevbal = f'IF({B_}=1,N({FI["lamt"]}),H{rr - 1})'
    ws[f'F{rr}'] = f'=IF({act},{prevbal}*N({FI["lrate"]})/100,"")'
    ws[f'G{rr}'] = f'=IF({act},E{rr}-F{rr},"")'
    ws[f'H{rr}'] = f'=IF({act},IF(ABS({prevbal}-G{rr})<0.005,0,{prevbal}-G{rr}),"")'
    ws[f'I{rr}'] = (f'=IF(OR(NOT({HAS}),{B_}>{HZ}),"",IF({B_}=0,-{COST}+IF({LON}="Yes",N({FI["lamt"]}),0),N(D{rr})-N(E{rr})+N(F{rr})*{TAX}))')
    for c_ in 'CDEFGHI': out(ws[f'{c_}{rr}'], center=True, bold=c_ == 'I'); ws[f'{c_}{rr}'].number_format = '$#,##0;[Red]-$#,##0'
cfA = cash_helpers(ws, 'C', 'K', 'L', 'M', Y3)
cfG = cash_helpers(ws, 'D', 'N', 'O', 'P', Y3)
cfO = cash_helpers(ws, 'I', 'Q', 'R', 'S', Y3)
for c_ in 'KLMNOPQRS': ws.column_dimensions[c_].hidden = True
comp = [('Your cash at the start', lambda c, cum, chg: f'=IF(NOT({HAS}),"",-{c.split(":")[0]})', MONEY),
        ('Grant and credit received', None, MONEY),
        ('Cash in year 1', lambda c, cum, chg: f'=IF(NOT({HAS}),"",N({c.split(":")[0].replace(str(Y3), str(Y3 + 1))}))', MONEY),
        ('NPV at your discount rate', lambda c, cum, chg: f'=IF(NOT({HAS}),"",NPV({RATE},{c[0]}{Y3 + 1}:{c.split(":")[1]})+{c.split(":")[0]})', MONEY),
        ('IRR', lambda c, cum, chg: f_irr(c, chg, HAS), '0.0%'),
        ('Payback', None, PB_FMT)]
FR = {}
for i, (lab, fn, fmt) in enumerate(comp):
    rr = K0 + 2 + i; out(ws.cell(row=rr, column=2, value=lab), bold=True); ws.merge_cells(f'B{rr}:C{rr}')
    for j, (cf, cum, chg) in enumerate((cfA, cfG, cfO)):
        c = ws.cell(row=rr, column=4 + j); cfa = cf.replace('$', ''); cuma = cum
        if lab == 'Grant and credit received': c.value = '="–"' if j == 0 else f'=IF(NOT({HAS}),"",N({GR})+N({CR}))'
        elif lab == 'Payback': c.value = f_pb(cf, cum, HAS, LIFE if j < 2 else HZ)
        else: c.value = fn(cfa, cuma, chg)
        if j == 2 and lab != 'Payback': c.value = f'=IF({LON}="Yes",{c.value[1:]},"No loan")'
        if j == 2 and lab == 'Payback': c.value = f'=IF({LON}="Yes",{c.value[1:]},"No loan")'
        out(c, center=True, bold=lab.startswith('NPV')); c.number_format = fmt
        FR[(lab, j)] = f"'{C3}'!${CL(4 + j)}${rr}"
ws[f'B{K0 + 8}'] = (f'=IF(AND({LON}="Yes",{HAS}),"Loan of "&TEXT({FI["lamt"]},"$#,##0")&" at "&{FI["lrate"]}&"% over "&{FI["lyrs"]}&" years: "&TEXT({PMT_},"$#,##0")&" a year ("&TEXT(SUM(F{Y3}:F{Y3 + 10}),"$#,##0")&" of interest in total). "&'
                    f'IF(COUNTIF(I{Y3 + 1}:I{Y3 + 10},"<0")>0,"In at least one year the project does not cover the loan payment.","The project covers the loan payment in every year.")&IF(N({FI["lrate"]})/100<{RATE}," The NPV of your cash is higher with a loan cheaper than your discount rate; judge the project on its own NPV.",""),"")')
ws[f'B{K0 + 8}'].font = font(bold=True, color=NAVY); ws[f'B{K0 + 8}'].alignment = WRAP; ws.merge_cells(f'B{K0 + 8}:I{K0 + 9}'); ws.row_dimensions[K0 + 8].height = 24
note(ws, f'B{Y3 + 12}', 'Grants and tax credits are counted as cash received in year 1. Their tax treatment is not included. With a tax rate on 1 Cash flows, loan interest is deducted at that rate. Many programs will not pay for costs you commit before approval, so check before you sign.', 30)
ws.merge_cells(f'B{Y3 + 12}:I{Y3 + 12}')
ws.freeze_panes = 'A5'

# ------------------------------------------------------------------ 4 Risks and decision
C4 = '4 Risks and decision'
ws = sheet(C4, {'A': 4, 'B': 44, 'C': 50, 'D': 22, 'E': 4}, '4 · Risks and decision', 'The risks you see, the go/no-go checklist, your recommendation and your actions for the next 90 days.')
section(ws, 'B4', 'Risks and how you will handle them')
hdr(ws, 5, ['Risk', 'How you will handle it', 'Owner'], start=2)
for c_, v in zip('BCD', ['Weld quality on short-run parts falls below spec', 'Trial our five highest-volume parts at the integrator before the order; acceptance test in the contract', 'Production manager']):
    ex(ws[f'{c_}6']); ws[f'{c_}6'] = v
ws.row_dimensions[6].height = 30
RK0 = 7
for j in range(6):
    rr = RK0 + j
    for c_ in 'BCD': inp(ws[f'{c_}{rr}'])
    ws.row_dimensions[rr].height = 30
section(ws, 'B14', 'Go/no-go checklist')
hdr(ws, 15, ['Item', 'Done? (Yes)', 'Example'], start=2)
CK0 = 16
for j, t in enumerate(CHECKS):
    rr = CK0 + j; out(ws.cell(row=rr, column=2, value=t))
    inp(ws[f'C{rr}'], center=True); ex(ws[f'D{rr}'], center=True); ws[f'D{rr}'] = 'Yes' if EX_CHECKS[j] else ''
    ws.row_dimensions[rr].height = 30
dv_list(ws, ['Yes'], f'C{CK0}:C{CK0 + 7}')
ws.conditional_formatting.add(f'C{CK0}:C{CK0 + 7}', CellIsRule(operator='equal', formula=['"Yes"'], fill=fill('E3F1D0')))
TG = I['target']
ws['B25'] = 'Checked from your numbers'; ws['B25'].font = font(bold=True, color=NAVY)
autos = [('NPV is positive on your numbers', f'=IF(NOT({HAS}),"",IF({NPV1}>=0,"Yes","No"))'),
         ('NPV is positive in the worst case', f'=IF(NOT({HAS}),"",IF({SCR[("NPV", 2)]}>=0,"Yes","No"))'),
         ('Payback within the years you would accept', f'=IF(OR(NOT({HAS}),NOT(ISNUMBER({TG})),N({TG})<=0),"No target set",IF(AND(ISNUMBER({PB1}),{PB1}<={TG}),"Yes","No"))')]
for j, (a, f) in enumerate(autos):
    rr = 26 + j; out(ws.cell(row=rr, column=2, value=a)); ws[f'C{rr}'] = f; out(ws[f'C{rr}'], center=True, bold=True)
ws.conditional_formatting.add('C26:C28', CellIsRule(operator='equal', formula=['"Yes"'], fill=fill('E3F1D0')))
ws.conditional_formatting.add('C26:C28', CellIsRule(operator='equal', formula=['"No"'], fill=fill('FBE1DC')))
section(ws, 'B30', 'Recommendation')
ws['B31'] = 'Suggested from the numbers and the checklist'; ws['B31'].font = font(bold=True); ws['B31'].alignment = WRAP
DONE = f'COUNTIF(C{CK0}:C{CK0 + 7},"Yes")'
NPVG_ = FR[("NPV at your discount rate", 1)]; FUNDED = f'AND(N({GRq})+N({CRq})>0,N({NPVG_})>=0)'
QB = f'AND(C{CK0}="Yes",C{CK0 + 1}="Yes")'
TMISS = f'AND(ISNUMBER({TG}),N({TG})>0,OR(NOT(ISNUMBER({PB1})),N({PB1})>{TG}))'
ws['C31'] = (f'=IF(NOT({HAS}),"",IF({NPV1}<0,IF({FUNDED},"Not yet: more work needed","No go"),IF(OR(NOT({QB}),{TMISS}),"Not yet: more work needed",'
             f'IF(AND({DONE}=8,{SCR[("NPV", 2)]}>=0),"Go","Go, with conditions"))))')
out(ws['C31'], bold=True)
ws['B32'] = 'Why'; ws['B32'].font = font(bold=True)
ws['C32'] = (f'=IF(NOT({HAS}),"",IF({NPV1}<0,IF({FUNDED},"On its own the project does not earn your cost of capital; it only does with the grant and tax credit. Get the funding approved in writing before you commit.","NPV is negative on your numbers: the project does not earn your cost of capital."),'
             f'IF(NOT({QB}),"NPV is positive on your numbers, but without firm quotes and a measured baseline the numbers are still estimates. Close those checklist items first.",'
             f'IF(C31="Not yet: more work needed","NPV is positive, but payback is longer than the years you would accept. Rework the price or scope, or decide whether your target or the NPV should rule.",'
             f'IF(C31="Go","NPV is positive in the likely and worst cases, and every checklist item is done.","NPV is positive on your numbers"&IF({SCR[("NPV", 2)]}<0,", but negative in the worst case","")&". "&IF(8-{DONE}>0,(8-{DONE})&" checklist item(s) still open.",""))))))')
ws['C32'].alignment = WRAP; ws.merge_cells('C32:D32'); ws.row_dimensions[32].height = 44
ws['B33'] = 'Your recommendation (blank = the suggestion)'; ws['B33'].font = font(bold=True)
inp(ws['C33']); dv_list(ws, ['Go', 'Go, with conditions', 'Not yet: more work needed', 'No go'], 'C33')
ws['B34'] = 'Recommendation used in the business case'; ws['B34'].font = font(bold=True)
ws['C34'] = '=IF(TRIM(C33)="",C31,C33)'; out(ws['C34'], bold=True); ws['C34'].fill = fill('E6EEF8')
section(ws, 'B36', 'Your actions for the next 90 days')
hdr(ws, 37, ['Action', 'Owner', 'Due'], start=2)
for c_, v in zip('BCD', ['Run trial parts at the integrator and agree the acceptance test', 'Production manager', '31 January']):
    ex(ws[f'{c_}38']); ws[f'{c_}38'] = v
AC0 = 39
for j in range(5):
    rr = AC0 + j
    for c_ in 'BCD': inp(ws[f'{c_}{rr}'])
    ws[f'D{rr}'].number_format = 'd mmm yyyy'; ws.row_dimensions[rr].height = 28
note(ws, 'B45', 'Grey rows are examples and are not counted. Rows with a blank risk or action are left out of the business case.')
ws.merge_cells('B45:E45')
ws['F5'] = 'key'; ws['F37'] = 'key'
for j in range(6): ws[f'F{RK0 + j}'] = f'=IF(TRIM(B{RK0 + j})<>"",ROW(),"")'
for j in range(5): ws[f'F{AC0 + j}'] = f'=IF(TRIM(B{AC0 + j})<>"",ROW(),"")'
ws.column_dimensions['F'].hidden = True

# ------------------------------------------------------------------ 5 Business case
C5 = '5 Business case'
ws = sheet(C5, {'A': 4, 'B': 36, 'C': 22, 'D': 4, 'E': 30, 'F': 16, 'G': 14, 'H': 16}, '5 · Investment Business Case', 'Everything on one page, pulled from the other tabs.')
ws['B3'] = f"=IF(TRIM('{C1}'!D4)=\"\",\"Your business\",'{C1}'!D4)&IF(TRIM('{C1}'!D7)<>\"\",\" · \"&'{C1}'!D7,\"\")&IF('{C1}'!D8<>\"\",\" · \"&'{C1}'!D8,\"\")"
ws['B3'].font = font(size=12, bold=True, color=NAVY); ws.merge_cells('B3:H3')
section(ws, 'B5', 'The decision')
ws['B6'] = f"=IF(TRIM('{C1}'!D9)=\"\",IF({HAS},\"Invest \"&TEXT({COST},\"$#,##0\")&IF(TRIM('{C1}'!D7)<>\"\",\" in \"&'{C1}'!D7,\"\")&\".\",\"Enter the project on 1 Cash flows.\"),'{C1}'!D9)"
ws['B6'].alignment = WRAP; ws['B6'].font = font(size=11); ws['B6'].fill = fill('F3F8FC'); ws.merge_cells('B6:H6'); ws.row_dimensions[6].height = 34
section(ws, 'B8', 'The numbers')
nums = [('Project cost', f'=IF({HAS},{COST},"–")', MONEY), ('Yearly benefit at full performance', f'=IF({HAS},{BFULL},"–")', MONEY), ('Yearly running costs', f'=IF({HAS},{RUN},"–")', MONEY),
        ('NPV', f'={NPV1}', MONEY), ('IRR', f'={IRR1}', '0.0%'), ('Payback', f'={PB1}', PB_FMT), ('Discounted payback', f'={DPB1}', PB_FMT), ('ROI over the life', f'={ROI1}', '0%'),
        ('Break-even yearly benefit', f'={BE}', MONEY)]
for i, (a, f, fmt) in enumerate(nums):
    rr = 9 + i; out(ws.cell(row=rr, column=2, value=a), bold=True); ws[f'C{rr}'] = f; out(ws[f'C{rr}'], center=True); ws[f'C{rr}'].number_format = fmt
ws['B18'] = f'="NPV at "&TEXT({RATE}*100,"0.#")&"% over "&{LIFE}&" years, "&IF({TAX}>0,"after tax at "&TEXT({TAX}*100,"0.#")&"% (no CCA).","before tax.")'
ws['B18'].font = font(size=9, italic=True, color=MUTED); ws.merge_cells('B18:C18')
section(ws, 'E8', 'Scenarios')
hdr(ws, 9, ['', 'NPV', 'IRR', 'Payback'], start=5)
for j, nm in enumerate(['Best case', 'Likely case', 'Worst case']):
    rr = 10 + j; ws[f'E{rr}'] = nm; ws[f'E{rr}'].font = font(bold=True)
    for q, (lab, fmt) in enumerate((('NPV', MONEY), ('IRR', '0.0%'), ('Payback', PB_FMT))):
        c = ws.cell(row=rr, column=6 + q, value=f'={SCR[(lab, j)]}'); out(c, center=True); c.number_format = fmt
ws.conditional_formatting.add('F10:F12', CellIsRule(operator='lessThan', formula=['0'], font=Font(color='9A2B17', bold=True)))
ws['E13'] = f"=\"Most sensitive: \"&'{C2}'!J17&\", \"&'{C2}'!J18&\", \"&'{C2}'!J19&\".\""; ws['E13'].font = font(size=9, color=NAVY); ws.merge_cells('E13:H13')
section(ws, 'E15', 'Funding')
fl = [('Grant and tax credit', f"=IF({HAS},N({GRq})+N({CRq}),\"–\")", MONEY), ('NPV with them', f'={FR[("NPV at your discount rate", 1)]}', MONEY),
      ('Yearly loan payment', f'=IF({LONq}="Yes",{PMTq},"No loan")', MONEY), ('Your cash at the start', f'={FR[("Your cash at the start", 2)]}', MONEY),
      ('NPV of your cash, with the loan', f'={FR[("NPV at your discount rate", 2)]}', MONEY), ('Payback of your cash', f'={FR[("Payback", 2)]}', PB_FMT)]
for i, (a, f, fmt) in enumerate(fl):
    rr = 16 + i; ws[f'E{rr}'] = a; ws[f'E{rr}'].font = font(bold=True); ws.merge_cells(f'E{rr}:F{rr}')
    ws[f'G{rr}'] = f; out(ws[f'G{rr}'], center=True); ws[f'G{rr}'].number_format = fmt; ws.merge_cells(f'G{rr}:H{rr}')
ws['E22'] = 'Assumptions until a program or lender approves them.'; ws['E22'].font = font(size=9, italic=True, color=MUTED)
section(ws, 'B20', 'Recommendation')
ws['B21'] = f"='{C4}'!C34"; ws['B21'].font = font(size=14, bold=True, color=NAVY)
ws['B22'] = f"=IF(AND(TRIM('{C4}'!C33)<>\"\",'{C4}'!C33<>'{C4}'!C31),\"Your own call. The toolkit suggested \"\"\"&'{C4}'!C31&\"\"\": \",\"\")&'{C4}'!C32"; ws['B22'].alignment = WRAP; ws['B22'].font = font(size=9); ws.merge_cells('B22:C23'); ws.row_dimensions[22].height = 40
section(ws, 'B25', 'Go/no-go checklist')
for j in range(8):
    rr = 26 + j; ws[f'B{rr}'] = f"=IF('{C4}'!C{CK0 + j}=\"Yes\",\"✓ \",\"○ \")&'{C4}'!B{CK0 + j}"; ws[f'B{rr}'].font = font(size=9); ws[f'B{rr}'].alignment = WRAP
    ws.merge_cells(f'B{rr}:H{rr}')
section(ws, 'B35', 'Risks and mitigations')
hdr(ws, 36, ['Risk', '', '', 'How we will handle it', '', '', 'Owner'], start=2)
ws.merge_cells('B36:D36'); ws.merge_cells('E36:G36')
for j in range(6):
    rr = 37 + j; key = f"SMALL('{C4}'!$F${RK0}:$F${RK0 + 5},{j + 1})"
    ws[f'B{rr}'] = f"=IFERROR(INDEX('{C4}'!$B:$B,{key}),IF({j}=0,\"No risks entered yet on 4 Risks and decision.\",\"\"))"; ws.merge_cells(f'B{rr}:D{rr}')
    ws[f'E{rr}'] = f"=IFERROR(IF(INDEX('{C4}'!$C:$C,{key})&\"\"=\"\",\"to be set\",INDEX('{C4}'!$C:$C,{key})&\"\"),\"\")"; ws.merge_cells(f'E{rr}:G{rr}')
    ws[f'H{rr}'] = f"=IFERROR(IF(INDEX('{C4}'!$D:$D,{key})&\"\"=\"\",\"to be set\",INDEX('{C4}'!$D:$D,{key})&\"\"),\"\")"
    for c_ in 'BEH': out(ws[f'{c_}{rr}'])
    ws.row_dimensions[rr].height = 30
section(ws, 'B44', 'The next 90 days')
hdr(ws, 45, ['Action', '', '', '', '', 'Owner', 'Due'], start=2)
ws.merge_cells('B45:F45')
for j in range(5):
    rr = 46 + j; key = f"SMALL('{C4}'!$F${AC0}:$F${AC0 + 4},{j + 1})"
    ws[f'B{rr}'] = f"=IFERROR(INDEX('{C4}'!$B:$B,{key}),\"\")"; ws.merge_cells(f'B{rr}:F{rr}')
    ws[f'G{rr}'] = f"=IFERROR(IF(INDEX('{C4}'!$C:$C,{key})&\"\"=\"\",\"to be set\",INDEX('{C4}'!$C:$C,{key})&\"\"),\"\")"
    ws[f'H{rr}'] = f"=IFERROR(IF(INDEX('{C4}'!$D:$D,{key})&\"\"=\"\",\"to be set\",IF(ISNUMBER(INDEX('{C4}'!$D:$D,{key})),TEXT(INDEX('{C4}'!$D:$D,{key}),\"d mmmm yyyy\"),INDEX('{C4}'!$D:$D,{key})&\"\")),\"\")"
    for c_ in 'BGH': out(ws[f'{c_}{rr}'])
nd = [('Days 1–30', "Get final quotes, measure today's baseline, and check funding (chmltech.com/funding) before you commit any spending."),
      ('Days 31–60', 'Take this case to your lender and accountant, close the open checklist items, and make the go/no-go decision.'),
      ('Days 61–90', 'If it is a go, sign with an acceptance test in the contract, plan installation and training, and check actual benefits monthly against this case.')]
for i, (a, b) in enumerate(nd):
    rr = 52 + i; ws[f'B{rr}'] = a; ws[f'B{rr}'].font = font(bold=True); ws[f'B{rr}'].alignment = WRAP
    ws[f'C{rr}'] = b; ws.merge_cells(f'C{rr}:H{rr}'); ws[f'C{rr}'].alignment = WRAP; ws[f'C{rr}'].font = font(); ws.row_dimensions[rr].height = 28
note(ws, 'B56', 'Made with the Chmltech Investment Business Case Toolkit · chmltech.com/investment-business-case-toolkit · A planning aid; not accounting, tax, legal or financial advice.')
ws.merge_cells('B56:H56')

for name in ('How to use', C4, C5):
    wb[name].page_setup.fitToHeight = 1
for name in (C1, C3):
    wb[name].page_setup.orientation = 'portrait'; wb[name].page_setup.fitToHeight = 0
wb[C5].page_setup.orientation = 'portrait'; wb[C4].page_setup.orientation = 'portrait'
for w in wb.worksheets:
    if w.title == 'Cover': continue
    w.protection.sheet = True
    w.protection.formatColumns = False; w.protection.formatRows = False; w.protection.formatCells = False
    w.protection.selectLockedCells = False; w.protection.selectUnlockedCells = False
wb.properties.title = 'Chmltech Investment Business Case Toolkit'; wb.properties.creator = 'Chmltech Ltd.'
wb.save(OUT); print('saved', OUT)
EXPORT = dict(I=I, FI=FI, RK0=RK0, CK0=CK0, AC0=AC0)
