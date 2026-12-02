from model import MFR as F, DIST as P, M, K, D, DAYS, COST_OF_FUNDS, CARRY_RATE
from wccommon import Fig, callout, slider, calc, kpi, plink, live, svg_open, txt, rect, line, dim_arrow, C

TITLE = 'The Cash Conversion Cycle: Putting Receivables, Inventory and Payables Together'
SLUG = 'cash-conversion-cycle-for-smes'
SUB = ('The cash conversion cycle shows how many days a dollar spent on operations takes to come back. '
       'Here is how to calculate it, value it correctly, and turn it into a 90-day plan and a monthly scorecard.')
DESC = ('How to calculate the cash conversion cycle (CCC = DSO + DIO − DPO), why you cannot value it with a single '
        'daily figure, and a 90-day working capital plan and monthly scorecard for SMEs. Worked example and calculator.')
READ = 9

f = Fig()
cof = int(COST_OF_FUNDS * 100)
carry = int(CARRY_RATE * 100)


def timeline(c, y, sc, x0, which=''):
    """One CCC timeline: inventory bar then receivables bar; payables bar below; CCC bracket."""
    dio, dso, dpo = (c['dio'], c['dso'], c['dpo']) if which == '' else (c['dio_t'], c['dso_t'], c['dpo_t'])
    s = ''
    xi, xr, xe = x0, x0 + dio * sc, x0 + (dio + dso) * sc
    s += rect(xi, y, dio * sc, 26, C['amber'], rx=0)
    s += txt((xi + xr) / 2, y + 18, f"Inventory {dio} days", 12.5, '#1d2733', 'middle', '700')
    s += rect(xr, y, dso * sc, 26, C['blue'], rx=0)
    s += txt((xr + xe) / 2, y + 18, f"Receivables {dso} days", 12.5, '#fff', 'middle', '700')
    xp = x0 + dpo * sc
    s += rect(x0, y + 32, dpo * sc, 22, C['red'], rx=0)
    s += txt((x0 + xp) / 2, y + 47, f"Payables {dpo} days", 12, '#fff', 'middle', '700')
    s += dim_arrow(xp, xe, y + 74, C['teal'], f"Cash conversion cycle {dio+dso-dpo} days", above=False, size=12.5)
    return s


def fig_timeline():
    w, h = 760, 300
    s = svg_open(w, h, 'Fraser Precision cash conversion cycle, now and target')
    x0, sc = 110, 3.4
    s += txt(x0 - 12, 34, 'Now', 14, anchor='end', weight='700')
    s += timeline(F, 18, sc, x0)
    s += txt(x0 - 12, 164, 'Target', 14, anchor='end', weight='700')
    s += timeline(F, 148, sc, x0, 't')
    s += line(x0, 8, x0, 270, C['grey'], 1, '3 3')
    s += txt(x0, 288, 'Material received (day 0)', 11.5, C['mute'], 'start')
    return s + '</svg>'


def fig_waterfall():
    w, h = 760, 330
    s = svg_open(w, h, 'Cash released by each lever for both companies')
    x0, y0, ph = 90, 270, 220
    maxv = 1.2e6
    Y = lambda v: y0 - v / maxv * ph
    for v in (0, .3e6, .6e6, .9e6, 1.2e6):
        s += line(x0, Y(v), 730, Y(v), C['light'])
        s += txt(x0 - 8, Y(v) + 4, f"${v/1e6:.1f}M", 11, C['mute'], 'end')
    groups = [(F, 'Fraser Precision', x0 + 20), (P, 'Pacific Harbour', x0 + 330)]
    for c, name, gx in groups:
        cum = 0
        steps = [('DSO', c['rel_dso'], C['blue']), ('DIO', c['rel_dio'], C['amber']), ('DPO', c['rel_dpo'], C['red'])]
        for i, (lab, v, col) in enumerate(steps):
            bx = gx + i * 66
            s += rect(bx, Y(cum + v), 50, Y(cum) - Y(cum + v), col, rx=0)
            s += txt(bx + 25, Y(cum + v) - 6, K(v), 11.5, C['ink'], 'middle', '600')
            s += txt(bx + 25, y0 + 17, lab, 12, C['ink'], 'middle', '600')
            if i < 2:
                s += line(bx + 50, Y(cum + v), bx + 66, Y(cum + v), C['grey'], 1, '3 2')
            cum += v
        bx = gx + 3 * 66
        s += line(bx - 16, Y(cum), bx, Y(cum), C['grey'], 1, '3 2')
        s += rect(bx, Y(cum), 50, Y(0) - Y(cum), C['teal'], rx=0)
        s += txt(bx + 25, Y(cum) - 6, K(cum), 12, C['teal'], 'middle', '700')
        s += txt(bx + 25, y0 + 17, 'Total', 12, C['ink'], 'middle', '700')
        s += txt(gx + 125, y0 + 42, name, 13.5, C['navy'], 'middle', '700')
    return s + '</svg>'


T_SUM = f.table(
    ['Measure', f"{F['short']} now", 'Target', f"{P['short']} now", 'Target'],
    [['Receivable days (DSO)', F['dso'], F['dso_t'], P['dso'], P['dso_t']],
     ['+ Inventory days (DIO)', F['dio'], F['dio_t'], P['dio'], P['dio_t']],
     ['− Payable days (DPO)', F['dpo'], F['dpo_t'], P['dpo'], P['dpo_t']],
     ('b', ['= Cash conversion cycle (days)', F['ccc'], F['ccc_t'], P['ccc'], P['ccc_t']]),
     ['Operating working capital', M(F['owc']), M(F['owc_t']), M(P['owc']), M(P['owc_t'])],
     ['OWC as % of revenue', f"{F['owc_pct']*100:.1f}%", f"{F['owc_pct_t']*100:.1f}%", f"{P['owc_pct']*100:.1f}%", f"{P['owc_pct_t']*100:.1f}%"]],
    'The cash conversion cycle for both companies, now and after the changes described in Parts 2 to 4. Excludes the early-payment discount in Part 4, which would shorten Pacific Harbour\'s DPO by about 8 days.')

T_VALUE = f.table(
    ['Lever', 'Days improved', 'Value of one day', 'Cash released'],
    [['Fraser Precision: receivables', F['dso'] - F['dso_t'], K(F['rev_day']) + ' (revenue)', K(F['rel_dso'])],
     ['Fraser Precision: inventory', F['dio'] - F['dio_t'], K(F['cogs_day']) + ' (COGS)', K(F['rel_dio'])],
     ['Fraser Precision: payables', F['dpo_t'] - F['dpo'], K(F['cogs_day']) + ' (COGS)', K(F['rel_dpo'])],
     ('b', ['Fraser Precision total', F['ccc'] - F['ccc_t'], '', K(F['rel_total'])]),
     ['Pacific Harbour: receivables', P['dso'] - P['dso_t'], K(P['rev_day']) + ' (revenue)', K(P['rel_dso'])],
     ['Pacific Harbour: inventory', P['dio'] - P['dio_t'], K(P['cogs_day']) + ' (COGS)', K(P['rel_dio'])],
     ['Pacific Harbour: payables', P['dpo_t'] - P['dpo'], K(P['cogs_day']) + ' (COGS)', K(P['rel_dpo'])],
     ('b', ['Pacific Harbour total', P['ccc'] - P['ccc_t'], '', K(P['rel_total'])])],
    'Valuing each lever on its own base. The totals equal the drop in operating working capital in Table 1.')

T_ANNUAL = f.table(
    ['Annual value of the released cash', F['short'], P['short']],
    [[f'Interest saved on released receivables and payables at {cof}%', K(F['int_dso'] + F['int_dpo']), K(P['int_dso'] + P['int_dpo'])],
     [f'Carrying cost saved on lower inventory at {carry}% (includes interest)', K(F['carry_save']), K(P['carry_save'])],
     ('b', ['Total each year', K(F['int_dso'] + F['int_dpo'] + F['carry_save']), K(P['int_dso'] + P['int_dpo'] + P['carry_save'])]),
     ['Working capital needed for 20% growth: now → at target days', f"{K(F['growth_cash'])} → {K(F['owc_t']*.2)}", f"{K(P['growth_cash'])} → {K(P['owc_t']*.2)}"]],
    'The released cash keeps paying: lower interest and carrying cost every year, and cheaper growth. The carrying cost saving is an upper limit; see Part 3.')

T_PLAN = f.table(
    ['Weeks', 'Focus', 'Actions', 'Owner'],
    [['1–2', 'Measure', 'Twelve months of DSO, DIO, DPO and CCC; receivables aging; inventory by stage and by ABC class; supplier terms list', 'Controller'],
     ['3–6', 'Quick wins', 'Invoice on the day of shipment; weekly collection calls; pay on the due date in a set payment run; clear the oldest dead stock', 'Controller, operations'],
     ['3–6', 'Rules', 'Credit limits and credit hold rules; reorder points and safety stock for A items; early-payment discount rule', 'Sales, purchasing'],
     ['7–12', 'Structural', 'Negotiate terms with key suppliers; deposits or progress billing on large jobs; job release rules to cut WIP; review minimum order quantities', 'Owner, purchasing, production'],
     ['13', 'Review', 'Compare the new day counts with the targets; reset targets for the next quarter', 'Owner and leadership team']],
    'A 90-day working capital plan for an SME. Quick wins come first because they need nobody else to agree.', num_cols=[], cls='prose')

T_SCORE = f.table(
    ['KPI', 'Formula', 'Frequency', 'Owner'],
    [['Receivable days (DSO)', 'Receivables ÷ last 90 days revenue × 90', 'Monthly', 'Controller'],
     ['Share of receivables past due', 'Past-due receivables ÷ total receivables', 'Weekly', 'Controller'],
     ['Inventory days (DIO)', 'Inventory ÷ last 90 days COGS × 90', 'Monthly', 'Operations'],
     ['Stock with no movement in 12 months', 'Value of items with no issue in 12 months', 'Quarterly', 'Purchasing'],
     ['Payable days (DPO)', 'Payables ÷ last 90 days COGS × 90', 'Monthly', 'Controller'],
     ['Invoices paid before the due date', 'Count and value, excluding discounts taken', 'Monthly', 'Controller'],
     ('b', ['Cash conversion cycle', 'DSO + DIO − DPO', 'Monthly', 'Owner']),
     ['Operating working capital % of revenue', 'OWC ÷ annualized revenue', 'Monthly', 'Owner']],
    'A one-page working capital scorecard. The 90-day window smooths out monthly swings.', num_cols=[])

CALC = calc(
    'Calculator: your cash conversion cycle, now and at target',
    'Set your revenue, gross margin and current day counts, then the targets. Each lever is valued on its own base, as in Table 2.',
    slider('rev', 'Annual revenue', 1, 50, 0.5, 10, fmt='m') +
    slider('gm', 'Gross margin', 5, 60, 1, 35, fmt='pct') +
    slider('dso', 'Receivable days now', 0, 120, 1, 60, fmt='days') +
    slider('dio', 'Inventory days now', 0, 200, 1, 90, fmt='days') +
    slider('dpo', 'Payable days now', 0, 120, 1, 45, fmt='days') +
    slider('dsot', 'Receivable days target', 0, 120, 1, 48, fmt='days') +
    slider('diot', 'Inventory days target', 0, 200, 1, 70, fmt='days') +
    slider('dpot', 'Payable days target', 0, 120, 1, 50, fmt='days') +
    slider('cof', 'Cost of funds', 2, 15, 0.5, cof, fmt='pct1'),
    kpi('o_ccc', 'Cash conversion cycle, now → target') + kpi('o_owc', 'Operating working capital, now → target') +
    kpi('o_rel', 'Cash released', 'one time') + kpi('o_int', 'Interest saved on all released cash', 'excludes other inventory carrying costs') +
    '<div class="kpi"><span class="kl">Cycle, now (top) and target (bottom)</span><svg id="o_viz" role="img" aria-label="Cash conversion cycle bars" viewBox="0 0 360 120" width="100%"></svg><span class="ks"><b style="color:#b8731a">■</b> Inventory <b style="color:#3d6fb6">■</b> Receivables <b style="color:#c8553d">■</b> Payables <b style="color:#0e7f78">■</b> Cycle</span></div>')

BODY = f"""
<p class="lead">Receivables, inventory and payables are managed by different people: sales and finance chase customers, operations and purchasing hold stock, and finance pays suppliers. The cash conversion cycle (CCC) puts the three together in one number that the whole leadership team can own.</p>
<p>This final part of the series combines the levers from {plink(2, 'Part 2')}, {plink(3, 'Part 3')} and {plink(4, 'Part 4')}, values them correctly, and turns them into a 90-day plan and a monthly scorecard.</p>

<h2>The cycle in one picture</h2>
<p>Think of a single order at Fraser Precision. Steel arrives on day 0. It sits in stock and in production for an average of {F['dio']} days before the job ships. The customer then takes {F['dso']} days to pay. Meanwhile, Fraser Precision pays its steel supplier on day {F['dpo']}. From the day it pays the supplier to the day the customer pays it, Fraser Precision's own cash is tied up: {F['dio']} + {F['dso']} − {F['dpo']} = {F['ccc']} days.</p>
[[M:\\text{{CCC}} = \\text{{DSO}} + \\text{{DIO}} - \\text{{DPO}}]]
{f.figure(fig_timeline(), f"Fraser Precision's cash conversion cycle before and after the changes in Parts 2 to 4. The cycle runs from paying the supplier to collecting from the customer, and shortens from {F['ccc']} to {F['ccc_t']} days.")}
<p>A shorter cycle means each dollar comes back sooner and can be used again. Some retailers and online sellers run a <em>negative</em> cycle: they collect from customers before they pay suppliers, so their suppliers fund the business. Few industrial SMEs can do that, but every day removed from the cycle has the same effect in a smaller way.</p>

<h2>Both companies, now and at target</h2>
{T_SUM}
<p>Fraser Precision's cycle shortens by {F['ccc']-F['ccc_t']} days and Pacific Harbour's by {P['ccc']-P['ccc_t']} days. Operating working capital falls from {F['owc_pct']*100:.1f}% to {F['owc_pct_t']*100:.1f}% of revenue at Fraser Precision, and from {P['owc_pct']*100:.1f}% to {P['owc_pct_t']*100:.1f}% at Pacific Harbour.</p>

<h2>Valuing the cycle correctly</h2>
<p>It is tempting to multiply the days saved by one day of revenue. That overstates the result, because the three measures have different bases. Receivable days are days of <em>revenue</em>; inventory and payable days are days of <em>cost of goods sold</em>. Each lever has to be valued on its own base:</p>
[[M:\\begin{{aligned}}\\text{{Cash released}} = {{}}& \\Delta\\text{{DSO}}\\cdot\\frac{{\\text{{Revenue}}}}{{365}} \\\\ &+ \\Delta\\text{{DIO}}\\cdot\\frac{{\\text{{COGS}}}}{{365}} + \\Delta\\text{{DPO}}\\cdot\\frac{{\\text{{COGS}}}}{{365}}\\end{{aligned}}]]
<p class="where">where each [[m:\\Delta]] is the number of days improved: fewer receivable and inventory days, more payable days.</p>
{T_VALUE}
<p>Multiplying Fraser Precision's {F['ccc']-F['ccc_t']} days by one day of revenue would suggest {K((F['ccc']-F['ccc_t'])*F['rev_day'])}. The correct figure is {K(F['rel_total'])}, about {(1-F['rel_total']/((F['ccc']-F['ccc_t'])*F['rev_day']))*100:.0f}% lower. The gap is largest for high-margin businesses whose improvement comes mostly from inventory and payables, because a day of COGS is then worth much less than a day of revenue.</p>
{f.figure(fig_waterfall(), f"Cash released by each lever. Fraser Precision releases {K(F['rel_total'])}, most of it from inventory and receivables. Pacific Harbour releases {K(P['rel_total'])}, with inventory the largest single lever.")}

<h2>What the released cash is worth every year</h2>
<p>The cash is released once. Its value keeps coming, through lower interest on the operating line, lower inventory carrying cost and a smaller cash need for future growth.</p>
{T_ANNUAL}
<p>The last row links back to {plink(1, 'Part 1')}. At its new day counts, Fraser Precision needs about {K(F['owc_t']*.2)} to fund 20% growth instead of {K(F['growth_cash'])}. The working capital program has made growth about a third cheaper, on top of the {K(F['rel_total'])} it released.</p>
{callout('Beware of gaming the number', '<p>The cycle can be shortened in ways that destroy value: shipping early to customers who did not ask for it, stretching suppliers past their terms, or running stock down at month-end and rebuilding it the next week. Track the measures every month, not just at year-end, and watch service levels, supplier relations and overdue orders alongside them. Part 4 also showed that a profitable decision, such as taking an early-payment discount, can lengthen the cycle. The goal is cash and profit, not the smallest number.</p>', 'warn')}

<h2>A 90-day plan</h2>
<p>Most SMEs can make visible progress in a quarter. The order matters: start with changes that are entirely within your control, then move to those that need customers or suppliers to agree.</p>
{T_PLAN}

<h2>The monthly scorecard</h2>
<p>A short scorecard, reviewed monthly by the leadership team, keeps the gains from slipping back. Give each measure one owner.</p>
{T_SCORE}
{callout('Key idea', '<p>The cash conversion cycle turns three departmental measures into one shared number. Value each lever on its own base, start with what is in your control, and review the cycle monthly.</p>')}

{CALC}

<h2>Key takeaways</h2>
<ul>
<li>CCC = DSO + DIO − DPO: the days your own cash is tied up between paying suppliers and collecting from customers.</li>
<li>Value each lever on its own base: receivable days on revenue, inventory and payable days on COGS.</li>
<li>Fraser Precision's cycle falls from {F['ccc']} to {F['ccc_t']} days and releases about {K(F['rel_total'])}; Pacific Harbour's falls from {P['ccc']} to {P['ccc_t']} days and releases about {K(P['rel_total'])}.</li>
<li>The released cash keeps paying through lower interest and carrying cost, and it makes future growth cheaper to fund.</li>
<li>Run a 90-day plan that starts with internal quick wins, and track the cycle monthly on a one-page scorecard.</li>
</ul>
<p>This completes the working capital series. Start again from {plink(1, 'Part 1')} for the definitions, or jump to the lever that matters most to your business.</p>
"""

SCRIPT = f"""
const presets={{mfr:{{rev:10,gm:35,dso:{F['dso']},dio:{F['dio']},dpo:{F['dpo']},dsot:{F['dso_t']},diot:{F['dio_t']},dpot:{F['dpo_t']},cof:{cof}}},
 dist:{{rev:20,gm:25,dso:{P['dso']},dio:{P['dio']},dpo:{P['dpo']},dsot:{P['dso_t']},diot:{P['dio_t']},dpot:{P['dpo_t']},cof:{cof}}}}};
function bar(y,dio,dso,dpo,max){{const W=340,s=W/max,x0=10;let h='';
 h+=`<rect x="${{x0}}" y="${{y}}" width="${{dio*s}}" height="16" fill="#e9a23b"/>`;
 h+=`<rect x="${{x0+dio*s}}" y="${{y}}" width="${{dso*s}}" height="16" fill="#3d6fb6"/>`;
 h+=`<rect x="${{x0}}" y="${{y+19}}" width="${{dpo*s}}" height="10" fill="#c8553d"/>`;
 const a=x0+Math.min(dpo,dio+dso)*s,b=x0+(dio+dso)*s;
 if(b>a)h+=`<rect x="${{a}}" y="${{y+32}}" width="${{b-a}}" height="5" fill="#0e7f78"/>`;
 return h}}
function update(){{const R=val('rev')*1e6,G=val('gm')/100,cogs=R*(1-G),rd=R/365,cd=cogs/365;
 const c0=val('dso')+val('dio')-val('dpo'),c1=val('dsot')+val('diot')-val('dpot');
 const o0=rd*val('dso')+cd*(val('dio')-val('dpo')),o1=rd*val('dsot')+cd*(val('diot')-val('dpot'));
 put('o_ccc',fmt.int(c0)+' → '+fmt.days(c1));put('o_owc',fmt.money(o0)+' → '+fmt.money(o1));
 const rel=o0-o1;put('o_rel',fmt.money(rel),rel>0?'good':(rel<0?'bad':''));put('o_int',fmt.money(rel*val('cof')/100),rel<0?'bad':'');
 const max=Math.max(val('dio')+val('dso'),val('diot')+val('dsot'),val('dpo'),val('dpot'),1);
 const vz=document.getElementById('o_viz');vz.setAttribute('aria-label','Cycle now '+c0+' days, target '+c1+' days');vz.innerHTML=bar(8,val('dio'),val('dso'),val('dpo'),max)+bar(66,val('diot'),val('dsot'),val('dpot'),max);}}
wireCalc(update,presets);
"""
