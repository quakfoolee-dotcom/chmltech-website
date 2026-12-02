from model import MFR as F, DIST as P, M, K, D, DAYS, COST_OF_FUNDS
from wccommon import Fig, callout, slider, calc, kpi, plink, live, svg_open, txt, rect, line, C

TITLE = 'Operating Working Capital: Why a Profitable SME Can Still Run Out of Cash'
SLUG = 'operating-working-capital-for-smes'
SUB = ('Receivables, inventory and payables decide how much cash your business needs just to keep running. '
       'Here is how to measure it, and why growth makes it bigger.')
DESC = ('What operating working capital is, how it differs from accounting working capital, how to express it '
        'in days, and why a growing SME needs more cash. Worked example for a manufacturer and a distributor, with a calculator.')
READ = 9

f = Fig()


def fig_owc():
    w, h = 760, 300
    s = svg_open(w, h, 'Operating working capital build-up for both companies')
    scale = 520 / 5.0e6   # px per dollar
    x0 = 200
    rows = [(F, 50), (P, 165)]
    for c, y in rows:
        s += txt(20, y + 10, c['short'], 14, weight='700')
        s += txt(20, y + 28, c['kind'].capitalize() + f", {M(c['revenue'],0)} revenue", 12, C['mute'])
        # AR bar then inventory bar stacked (top), payables bar below as negative from the right end
        ar_w, inv_w, ap_w = c['ar'] * scale, c['inv'] * scale, c['ap'] * scale
        s += rect(x0, y - 18, ar_w, 26, C['blue'])
        s += rect(x0 + ar_w, y - 18, inv_w, 26, C['amber'])
        s += txt(x0 + ar_w / 2, y, f"AR {M(c['ar'])}", 12, '#fff', 'middle', '600')
        s += txt(x0 + ar_w + inv_w / 2, y, f"Inventory {M(c['inv'])}", 12, '#1d2733', 'middle', '600')
        end = x0 + ar_w + inv_w
        s += rect(end - ap_w, y + 14, ap_w, 22, C['red'])
        s += txt(end - ap_w / 2, y + 30, f"− AP {M(c['ap'])}", 12, '#fff', 'middle', '600')
        owc_w = c['owc'] * scale
        s += rect(x0, y + 42, owc_w, 24, C['teal'])
        s += txt(x0 + 8, y + 59, f"OWC {M(c['owc'])} = {c['owc_pct']*100:.1f}% of revenue", 12.5, '#fff', 'start', '700')
    s += line(x0, 22, x0, 270, C['grey'])
    s += txt(x0, 290, '$0', 11, C['mute'], 'middle')
    for v in (1e6, 2e6, 3e6, 4e6, 5e6):
        s += line(x0 + v * scale, 268, x0 + v * scale, 272, C['grey'])
        s += txt(x0 + v * scale, 290, f'${v/1e6:.0f}M', 11, C['mute'], 'middle')
    return s + '</svg>'


def fig_growth():
    w, h = 760, 300
    s = svg_open(w, h, 'Extra working capital needed as revenue grows')
    x0, y0, ch = 90, 250, 190
    maxv = 1.1e6
    for v in (0, 0.25e6, 0.5e6, 0.75e6, 1.0e6):
        y = y0 - v / maxv * ch
        s += line(x0, y, 700, y, C['light'])
        s += txt(x0 - 8, y + 4, f'${v/1e6:.2f}M', 11, C['mute'], 'end')
    growths = [0.10, 0.20, 0.30]
    gw = 190
    for i, g in enumerate(growths):
        gx = x0 + 30 + i * gw
        for j, (c, col) in enumerate([(F, C['navy']), (P, C['teal'])]):
            v = c['owc'] * g
            bh = v / maxv * ch
            bx = gx + j * 62
            s += rect(bx, y0 - bh, 52, bh, col)
            s += txt(bx + 26, y0 - bh - 6, K(v), 12, C['ink'], 'middle', '600')
        s += txt(gx + 57, y0 + 20, f'+{int(g*100)}% revenue', 13, C['ink'], 'middle', '600')
    s += rect(100, 8, 14, 14, C['navy']) + txt(120, 20, 'Fraser Precision', 12.5)
    s += rect(260, 8, 14, 14, C['teal']) + txt(280, 20, 'Pacific Harbour', 12.5)
    return s + '</svg>'


def r1(x):
    return f"{x:.1f}"


T_COMPARE = f.table(
    ['Item', 'Accounting working capital', 'Operating working capital'],
    [['Formula', 'Current assets − current liabilities', 'Trade receivables + inventory − trade payables'],
     ['Includes cash?', 'Yes', 'No'],
     ['Includes bank debt and current portion of loans?', 'Yes', 'No'],
     ['Includes prepaid expenses and GST/PST (HST in some provinces) balances?', 'Yes', 'Usually no (some analysts add them)'],
     ['Answers the question', 'Can we pay our bills over the next 12 months?', 'How much cash do day-to-day operations tie up?'],
     ['Main use', 'Liquidity and lender ratios (liquidity series)', 'Managing cash and growth (this series)']],
    'Accounting working capital and operating working capital answer different questions.', num_cols=[], cls='prose')

T_COMP = f.table(
    ['Year-end figure', F['short'], P['short']],
    [['Business type', 'Make-to-order steel fabrication', 'Industrial MRO distribution'],
     ['Revenue', M(F['revenue']), M(P['revenue'])],
     ['Gross margin', f"{F['gm']*100:.0f}%", f"{P['gm']*100:.0f}%"],
     ['Cost of goods sold (COGS)', M(F['cogs']), M(P['cogs'])],
     ['Trade receivables (AR)', M(F['ar']), M(P['ar'])],
     ['Inventory', M(F['inv']), M(P['inv'])],
     ['Trade payables (AP)', M(F['ap']), M(P['ap'])],
     ('b', ['Operating working capital (OWC)', M(F['owc']), M(P['owc'])]),
     ('b', ['OWC as % of revenue', f"{F['owc_pct']*100:.1f}%", f"{P['owc_pct']*100:.1f}%"])],
    'The two example companies used throughout the series (Vancouver, BC).',
    foot='Both companies are illustrative. Figures are rounded; totals are calculated from unrounded values.')

T_DAYS = f.table(
    ['Measure', 'Based on', F['short'], P['short']],
    [['Receivable days (DSO)', 'Revenue', f"{F['dso']} days", f"{P['dso']} days"],
     ['Inventory days (DIO)', 'COGS', f"{F['dio']} days", f"{P['dio']} days"],
     ['Payable days (DPO)', 'COGS', f"{F['dpo']} days", f"{P['dpo']} days"],
     ('b', ['Cash conversion cycle (CCC)', 'DSO + DIO − DPO', f"{F['ccc']} days", f"{P['ccc']} days"]),
     ['One day of revenue', 'Revenue ÷ 365', K(F['rev_day']), K(P['rev_day'])],
     ['One day of COGS', 'COGS ÷ 365', K(F['cogs_day']), K(P['cogs_day'])]],
    'The same balances expressed in days. The last two rows show what one day is worth in cash.', num_cols=[2, 3])

T_GROW = f.table(
    ['20% revenue growth, same days', F['short'], P['short']],
    [['Extra revenue', M(F['revenue'] * .2), M(P['revenue'] * .2)],
     ['Extra gross profit (before overheads)', K(F['gp'] * .2), K(P['gp'] * .2)],
     ('b', ['Extra working capital to fund', K(F['growth_cash']), K(P['growth_cash'])]),
     ['Working capital as share of the first year\'s extra gross profit', f"{F['growth_cash']/(F['gp']*.2)*100:.0f}%",
      f"{P['growth_cash']/(P['gp']*.2)*100:.0f}%"]],
    'What 20% growth asks of each company in cash, before any change in payment terms or stock policy.')

T_LEVERS = f.table(
    ['Lever', 'What you change', 'Covered in'],
    [['Collect sooner', 'Invoice timing, terms, disputes, collections, deposits', plink(2, 'Part 2: Receivable days')],
     ['Hold less stock', 'Turns, safety stock, lot sizes, slow movers, work in progress', plink(3, 'Part 3: Inventory days and turnover')],
     ['Pay on terms, not early', 'Payment runs, negotiated terms, early-payment discounts', plink(4, 'Part 4: Payable days')],
     ['Manage all three together', 'Cash conversion cycle, targets, 90-day plan, scorecard', plink(5, 'Part 5: Cash conversion cycle')]],
    'The three levers on operating working capital and where each is covered.', num_cols=[])

CALC = calc(
    'Calculator: how much cash do your operations tie up?',
    'Set your revenue, gross margin and day counts. The calculator shows your operating working capital and the cash a growth plan will need.',
    slider('rev', 'Annual revenue', 1, 50, 0.5, 10, fmt='m') +
    slider('gm', 'Gross margin', 5, 60, 1, 35, fmt='pct') +
    slider('dso', 'Receivable days (DSO)', 0, 120, 1, 60, fmt='days') +
    slider('dio', 'Inventory days (DIO)', 0, 200, 1, 90, fmt='days') +
    slider('dpo', 'Payable days (DPO)', 0, 120, 1, 45, fmt='days') +
    slider('gr', 'Planned revenue growth', 0, 50, 1, 20, fmt='pct'),
    kpi('o_owc', 'Operating working capital') + kpi('o_pct', 'OWC as % of revenue') +
    kpi('o_ccc', 'Cash conversion cycle') + kpi('o_grow', 'Extra cash the growth plan needs', 'at the same day counts') +
    kpi('o_gp', 'Share of the extra gross profit absorbed'))

BODY = f"""
<p class="lead">Many owners have lived this: the income statement says the business made money, yet the bank balance keeps shrinking and the line of credit is close to its limit. The usual cause is not a loss. It is cash tied up in <b>operating working capital</b>: money owed by customers, stock on the shelf and in production, less what you still owe suppliers.</p>
<p>This is Part 1 of a five-part series on working capital for small and medium-sized businesses. It sets up the measure and the worked example used throughout. Parts 2 to 4 take each lever in turn, and Part 5 puts them together in the cash conversion cycle.</p>

<h2>Profit is not cash</h2>
<p>Revenue is recorded when the goods are delivered and invoiced. Cash arrives when the customer pays, often 45 to 60 days later. Materials are paid for weeks before the finished product ships. So every sale goes through a gap: you pay out first and collect later. While the gap is open, the cash sits in receivables and inventory instead of the bank.</p>
<p>Supplier credit closes part of the gap. What is left is the cash the owner, the bank or retained profit has to supply. That amount is operating working capital:</p>
[[M:\\text{{OWC}} = \\text{{Trade receivables}} + \\text{{Inventory}} - \\text{{Trade payables}}]]
<p>All three balances come straight from the balance sheet. Use trade balances only: leave out shareholder loans, tax refunds and other items that are not part of buying, making and selling.</p>

<h2>Operating versus accounting working capital</h2>
<p>Bankers and accountants often quote <em>working capital</em> as current assets minus current liabilities. That figure includes cash, bank debt and tax balances, so it answers a different question: can the business meet its obligations over the next year? We return to it in the liquidity series. For managing cash day to day, the operating version is the one to watch, because it moves only when your sales, purchasing and production habits move.</p>
{T_COMPARE}

<h2>The worked example: a manufacturer and a distributor</h2>
<p>The series follows two illustrative Vancouver companies with round numbers. <b>{F['name']}</b> is a {M(F['revenue'],0)} make-to-order steel fabricator with 40 staff. <b>{P['name']}</b> is a {M(P['revenue'],0)} distributor of industrial maintenance, repair and operations (MRO) supplies with 25 staff. Their business models are different, and so is their working capital.</p>
{T_COMP}
{f.figure(fig_owc(), f"How each company's operating working capital builds up: receivables plus inventory, less payables. Fraser Precision ties up {F['owc_pct']*100:.1f} cents of every revenue dollar, Pacific Harbour {P['owc_pct']*100:.1f} cents.")}
<p>Pacific Harbour has twice the revenue but needs only about a third more working capital, so its OWC is a much smaller share of revenue. A distributor turns its stock faster and carries no work in progress. The manufacturer holds raw material, partly built jobs and finished goods, and waits longer to be paid. Neither result is "good" or "bad" in isolation. What matters is whether each is as low as it can sustainably be, and the trend from month to month.</p>

<h2>Expressing working capital in days</h2>
<p>Dollar balances grow with the business, so they are hard to compare across years or companies. Converting each balance into days of activity removes that problem and links each number to a habit someone can change:</p>
[[M:\\text{{DSO}} = \\frac{{\\text{{Receivables}}}}{{\\text{{Revenue}}}}\\times 365]]
[[M:\\text{{DIO}} = \\frac{{\\text{{Inventory}}}}{{\\text{{COGS}}}}\\times 365]]
[[M:\\text{{DPO}} = \\frac{{\\text{{Payables}}}}{{\\text{{COGS}}}}\\times 365]]
<p>Inventory and payables are measured against cost of goods sold (COGS) because both are carried at cost. Receivables are measured against revenue because invoices include your margin. Adding the first two and subtracting the third gives the <b>cash conversion cycle</b>: the number of days a dollar spent on operations takes to come back.</p>
[[M:\\text{{CCC}} = \\text{{DSO}} + \\text{{DIO}} - \\text{{DPO}}]]
{T_DAYS}
<p>The last two rows of Table 3 matter most to an owner. Every day Fraser Precision takes off its receivable days frees about {K(F['rev_day'])} of cash. Every day it takes off inventory frees about {K(F['cogs_day'])}. Pacific Harbour's days are worth more because its volumes are larger: twice as much for a day of receivables, and about 2.3 times as much for a day of inventory or payables.</p>
{callout('Which year-end?', f"<p>Year-end balances can flatter or penalize you. A business that bills heavily in December, or runs inventory down for year-end, will show unusual day counts. Where you can, use the average of the twelve month-end balances, or track the measures monthly using the last 90 days of revenue and COGS. Parts 2 to 4 show how.</p>", 'warn')}
{callout('Sales tax in the balances', '<p>Receivables include the GST and PST charged on each invoice, and payables include the GST you will recover as an input tax credit, but revenue and COGS exclude these taxes. Computed straight from the balance sheet, DSO and DPO will therefore read roughly 5% to 12% high in British Columbia. Either strip the tax out of the balances or accept the overstatement, and use the same basis every month.</p>', 'note')}

<h2>Why growth eats cash</h2>
<p>If the day counts stay the same, working capital grows in step with revenue. A useful rule of thumb follows from the definition:</p>
[[M:\\Delta\\text{{OWC}} \\approx \\frac{{\\text{{OWC}}}}{{\\text{{Revenue}}}} \\times \\Delta\\text{{Revenue}}]]
<p>For Fraser Precision, each extra dollar of sales ties up about {F['owc_pct']*100:.1f} cents of working capital. Growing 20%, from {M(F['revenue'],0)} to {M(F['revenue']*1.2,0)}, needs about {K(F['growth_cash'])} of extra cash before a single new machine or hire.</p>
{T_GROW}
{f.figure(fig_growth(), 'Extra operating working capital each company must fund at 10%, 20% and 30% revenue growth, if the day counts do not change.')}
<p>Table 4 shows why fast-growing SMEs so often run short of cash. Fraser Precision's working capital need is about {F['growth_cash']/(F['gp']*.2)*100:.0f}% of the extra gross profit the growth brings in its first year, and that is before the overheads that come with a bigger business. The cash has to come from somewhere: retained earnings, a larger operating line, or better working capital habits. The third source is the cheapest, and it is the subject of the rest of this series.</p>
{callout('Key idea', f"<p>Working capital is a permanent investment that grows with every extra dollar of sales, and it costs interest every year it is held. Shortening the cycle frees cash once and makes every future dollar of growth cheaper to fund.</p>")}

{CALC}

<h2>Where to start</h2>
<p>Three practical steps give most SMEs a clear picture within a week:</p>
<ol>
<li><b>Pull twelve month-end balances</b> for trade receivables, inventory and trade payables from your accounting system, along with monthly revenue and COGS.</li>
<li><b>Calculate DSO, DIO, DPO and the cash conversion cycle for each month</b> and chart them. Look for trend and seasonality rather than a single number.</li>
<li><b>Put a dollar value on one day</b> of each measure, as in Table 3. That turns an abstract ratio into a figure the team can rally around.</li>
</ol>
<p>Each lever has its own causes and fixes, covered in the next three parts:</p>
{T_LEVERS}

<h2>Key takeaways</h2>
<ul>
<li>Operating working capital is receivables plus inventory minus payables: the cash your day-to-day operations tie up.</li>
<li>It is different from accounting working capital, which includes cash, debt and tax balances.</li>
<li>Expressing each balance in days (DSO, DIO, DPO) makes it comparable over time and links it to habits you can change.</li>
<li>At constant day counts, working capital grows with revenue. Fraser Precision needs about {K(F['growth_cash'])} for 20% growth; Pacific Harbour needs about {K(P['growth_cash'])}.</li>
<li>One day of receivables is worth {K(F['rev_day'])} to Fraser Precision and {K(P['rev_day'])} to Pacific Harbour.</li>
</ul>
<p><b>Next:</b> {plink(2, 'Part 2, Receivable days (DSO)')} looks at the largest single lever for most SMEs: getting paid sooner.</p>
"""

SCRIPT = f"""
const presets={{mfr:{{rev:10,gm:35,dso:{F['dso']},dio:{F['dio']},dpo:{F['dpo']},gr:20}},dist:{{rev:20,gm:25,dso:{P['dso']},dio:{P['dio']},dpo:{P['dpo']},gr:20}}}};
function update(){{const R=val('rev')*1e6,G=val('gm')/100,cogs=R*(1-G);
 const owc=R/365*val('dso')+cogs/365*val('dio')-cogs/365*val('dpo');
 put('o_owc',fmt.money(owc));put('o_pct',fmt.pct(owc/R));put('o_ccc',fmt.days(val('dso')+val('dio')-val('dpo')));
 const g=val('gr')/100;const need=owc*g;const gp=R*G*g;
 if(owc<=0){{put('o_grow',g>0?'None: growth releases cash':'–','good');put('o_gp','–','');}}
 else{{put('o_grow',fmt.money(need),'');put('o_gp',gp>0?fmt.pct0(need/gp):'–',gp>0&&need/gp>0.6?'bad':'');}}}}
wireCalc(update,presets);
"""
