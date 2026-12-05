from pmodel import FRASER as F, PACIFIC as P, M, K, P as PC, MULT
from pfcommon import Fig, callout, slider, calc, kpi, plink, live, svg_open, txt, rect, line, C

TITLE = 'Operating EBITDA, Normalized: What the Business Really Earns, and How Buyers and Lenders See It'
SLUG = 'normalized-ebitda-for-smes'
SUB = ('Reported EBITDA mixes the business with the owner\'s choices and one-off events. Normalizing it shows what the '
       'business really earns, what it might be worth, and why EBITDA is still not cash.')
DESC = ('What EBITDA is, how to normalize it for owner pay, one-off items and related-party rent, why lenders and buyers '
        'use adjusted EBITDA, and how EBITDA differs from cash. Worked example and calculator.')
READ = 7

f = Fig()
mult = MULT


def fig_cash():
    w, h = 760, 330
    s = svg_open(w, h, 'From EBITDA to cash for both companies')
    x0, y0, ph = 90, 260, 210
    maxv = 1.1e6
    Y = lambda v: y0 - v / maxv * ph
    for v in [0, 0.25e6, 0.5e6, 0.75e6, 1.0e6]:
        s += line(x0, Y(v), 735, Y(v), C['light'])
        s += txt(x0 - 8, Y(v) + 4, '$0' if v == 0 else f"${v/1e6:.2f}M", 11, C['mute'], 'end')
    names = ['EBITDA', 'Capex', 'Working capital', 'Interest', 'Cash left']
    for c, gx in [(F, x0 + 14), (P, x0 + 334)]:
        steps = [-c['capex'], -c['d_owc'], -c['interest']]
        bw, gap = 46, 14
        s += rect(gx, Y(c['ebitda']), bw, y0 - Y(c['ebitda']), C['navy'], rx=0)
        s += txt(gx + bw / 2, Y(c['ebitda']) - 6, K(c['ebitda']), 11, C['ink'], 'middle', '700')
        cum = c['ebitda']
        for i, v in enumerate(steps):
            nx = gx + (i + 1) * (bw + gap)
            s += line(nx - gap, Y(cum), nx, Y(cum), C['grey'], 1, '3 2')
            s += rect(nx, Y(cum), bw, Y(cum + v) - Y(cum), C['red'], rx=0)
            s += txt(nx + bw / 2, Y(cum) - 6, K(v), 11, C['ink'], 'middle', '700')
            cum += v
        ex = gx + 4 * (bw + gap)
        s += line(ex - gap, Y(cum), ex, Y(cum), C['grey'], 1, '3 2')
        s += rect(ex, Y(cum), bw, y0 - Y(cum), C['teal'], rx=0)
        s += txt(ex + bw / 2, Y(cum) - 6, K(cum), 11, C['teal'], 'middle', '700')
        for i, n in enumerate(names):
            s += txt(gx + i * (bw + gap) + bw / 2, y0 + 15, n.split(' ')[0], 10.5, C['ink'], 'middle', '600')
            if n == 'Working capital':
                s += txt(gx + i * (bw + gap) + bw / 2, y0 + 28, 'capital', 10.5, C['ink'], 'middle', '600')
        s += txt(gx + 2 * (bw + gap) + bw / 2, y0 + 50, c['short'], 13, C['navy'], 'middle', '700')
    return s + '</svg>'


def pl_rows(c):
    return [['Revenue', M(c['rev'])], ['− Cost of goods sold', M(c['cogs'])], ['= Gross profit', M(c['gp'])],
            ['− Operating expenses', M(c['opex'])], ('b', ['= EBITDA (reported)', M(c['ebitda'])]),
            ['− Depreciation and amortization', M(c['da'])], ['= EBIT (operating profit)', M(c['ebit'])],
            ['− Interest', M(c['interest'])], ['= Profit before tax', M(c['ebt'])]]


fr, pr = pl_rows(F), pl_rows(P)
rows = []
for a, b in zip(fr, pr):
    if isinstance(a, tuple):
        rows.append(('b', [a[1][0], a[1][1], b[1][1]]))
    else:
        rows.append([a[0], a[1], b[1]])
T_PL = f.table(['Income statement', F['short'], P['short']], rows,
               'Where EBITDA sits in the income statement: earnings before interest, tax, depreciation and amortization.')


def norm_table(c, cap):
    rr = [['Reported EBITDA', K(c['ebitda'])]]
    for lab, v in c['norm']:
        rr.append([('+ ' if v > 0 else '− ') + lab, ('+' if v > 0 else '') + K(v)])
    rr.append(('b', ['Adjusted (normalized) EBITDA', K(c['adj_ebitda'])]))
    rr.append(['Adjusted EBITDA margin', PC(c['adj_m'], 2)])
    return f.table(['Normalizing EBITDA', 'Amount'], rr, cap)


T_NF = norm_table(F, 'Fraser Precision: from reported to adjusted EBITDA. Note the downward adjustment for rent below market.')
T_NP = norm_table(P, 'Pacific Harbour: from reported to adjusted EBITDA.')

T_VAL = f.table(
    [f'Illustrative enterprise value at {mult:.0f}× EBITDA', F['short'], P['short']],
    [['On reported EBITDA', M(F['ebitda'] * mult), M(P['ebitda'] * mult)],
     ['On adjusted EBITDA', M(F['adj_ebitda'] * mult), M(P['adj_ebitda'] * mult)],
     ('b', ['Value of the adjustments', M(F['norm_total'] * mult), M(P['norm_total'] * mult)])],
    f'Why adjustments matter, using a {mult:.0f}× multiple purely as an illustration. This is enterprise value, before deducting debt and adjusting for working capital, so it is not what an owner would receive. Real multiples vary widely by industry, size, growth and risk; this is not a valuation.')

T_RULES = f.table(
    ['Good practice', 'Watch out for'],
    [['Each adjustment backed by a document: payroll record, invoice, lease, court settlement', 'Adjustments that rely on the owner\'s say-so'],
     ['Truly one-off: unlikely to happen again in the normal course of business', '"One-off" costs that appear every year under a new name'],
     ['Both directions: below-market rent or unpaid family help adjusted down as well as up', 'Only upward adjustments'],
     ['Market rate for the owner\'s role taken from real salary data', 'Removing the owner\'s pay entirely, as if the job did itself'],
     ['Same adjustments shown every year', 'Adding back hoped-for savings or synergies that have not happened']],
    'What makes an EBITDA adjustment defensible to a lender or buyer.', num_cols=[], cls='prose')

T_CASH = f.table(
    ['From EBITDA to cash', F['short'], P['short']],
    [['Reported EBITDA (not adjusted: the adjustments are not extra cash)', K(F['ebitda']), K(P['ebitda'])],
     ['− Capital expenditure (equipment, vehicles, IT)', K(-F['capex']), K(-P['capex'])],
     ['− Extra working capital from growth (Working capital series, Part 1)', K(-F['d_owc']), K(-P['d_owc'])],
     ['− Interest', K(-F['interest']), K(-P['interest'])],
     ('b', ['= Cash left before tax and loan repayments', K(F['cash_left']), K(P['cash_left'])])],
    'EBITDA is not cash. The working capital line applies each company\'s operating working capital ratio to this year\'s revenue increase.')

CALC = calc(
    'Calculator: adjusted EBITDA, illustrative value and cash',
    'Start from reported EBITDA, add your adjustments, then see an illustrative value and the cash actually left over.',
    slider('rev', 'Annual revenue', 1, 50, 0.5, 10, fmt='m') +
    slider('eb', 'Reported EBITDA', 0, 5, 0.05, 0.8, fmt='m2') +
    slider('own', 'Owner pay above market (add back)', -200, 500, 10, 150, fmt='k') +
    slider('one', 'One-off items (add back)', -200, 500, 10, 100, fmt='k') +
    slider('oth', 'Other adjustments (rent, family payroll…)', -300, 300, 10, -50, fmt='k') +
    slider('mul', 'Illustrative EBITDA multiple', 2, 10, 0.5, mult, fmt='x') +
    slider('cap', 'Capital expenditure', 0, 2000, 10, 350, fmt='k') +
    slider('dw', 'Extra working capital from growth', -500, 1500, 1, 147, fmt='k') +
    slider('int', 'Interest', 0, 1000, 10, 150, fmt='k'),
    kpi('o_adj', 'Adjusted EBITDA') + kpi('o_m', 'Adjusted EBITDA margin') + kpi('o_v', 'Illustrative enterprise value', 'adjusted EBITDA × multiple, before debt') +
    kpi('o_va', 'Of which from the adjustments') + kpi('o_cash', 'Cash left before tax and loan repayments', 'starts from reported EBITDA'))

BODY = f"""
<p class="lead">EBITDA (earnings before interest, tax, depreciation and amortization) is the profit figure most lenders and buyers start from, because it shows what the operations earn regardless of how the business is financed or how its assets are depreciated. For an owner-managed SME, though, reported EBITDA mixes the business with the owner's personal choices and one-off events. <b>Normalizing</b> it removes that noise.</p>
<p>{plink(3, 'Part 3')} showed how EBITDA swings with sales. This part shows how to turn reported EBITDA into the adjusted figure outsiders use, what it implies for value, and why it is still not the same as cash.</p>

<h2>Where EBITDA sits</h2>
{T_PL}
<p>Fraser Precision reports EBITDA of {M(F['ebitda'])}, an {PC(F['ebitda_m'])} margin. Pacific Harbour reports {M(P['ebitda'])}, a {PC(P['ebitda_m'])} margin. Depreciation, interest and tax come afterwards; that is why EBITDA is often used to compare businesses with different equipment ages and different amounts of debt.</p>

<h2>Why normalize</h2>
<p>An SME's books are kept for tax and for the owner, not for an outside buyer. Four kinds of item typically distort reported EBITDA:</p>
<ul>
<li><b>Owner pay</b> that is above or below what it would cost to hire someone to do the job.</li>
<li><b>One-off items</b> such as a legal settlement, a system implementation or a flood repair.</li>
<li><b>Related-party arrangements</b>, for example rent paid to the owner's holding company at more or less than market rate.</li>
<li><b>Non-business costs</b> run through the company, such as family members on payroll who do not work in the business.</li>
</ul>
[[M:\\text{{Adjusted EBITDA}} = \\text{{Reported EBITDA}} \\pm \\text{{adjustments}}]]
{T_NF}
<p>Fraser Precision's owner is paid {K(400000)} in salary and bonus for a role that would cost about {K(250000)} to fill, including employer CPP and EI contributions and benefits, and the company paid a one-off legal settlement. Both are added back. But the company also rents the owner's building for less than market rent; a new owner would have to pay the full rate, so that adjustment goes the other way. Adjusted EBITDA is {M(F['adj_ebitda'])}, a {PC(F['adj_m'])} margin. If an owner is paid mainly by dividend instead, the adjustment runs the other way: deduct a market salary for the role.</p>
{T_NP}
{callout('A tax caveat', '<p>Wages paid to a family member who does not work in the business are often not tax-deductible and can expose the company to a reassessment. A buyer will treat them as a tax risk as well as an add-back. Get your accountant\'s advice before relying on this adjustment.</p>', 'warn')}

<h2>How buyers and lenders use it</h2>
<p><b>Buyers</b> price on normalized EBITDA, often as a multiple of it. That makes every dollar of adjustment worth several dollars of value, which is why buyers check each one. <b>Lenders</b> are more cautious: bank covenants such as funded debt to EBITDA and debt service coverage are usually tested on reported EBITDA and actual cash flow. Most lenders accept only well-documented one-off items, and will not add back owner pay unless it actually comes down, because it is real cash going out. A later series on liquidity and lender ratios covers those tests.</p>
{T_VAL}
<p>At an illustrative {mult:.0f}× multiple, Fraser Precision's {K(F['norm_total'])} of net adjustments are worth {M(F['norm_total']*mult)} of enterprise value. Expect a buyer, or an accountant doing a quality of earnings review for one, to ask for evidence of every line.</p>
{T_RULES}

<h2>EBITDA is not cash</h2>
<p>EBITDA ignores four things that consume real cash: replacing and adding equipment (capital expenditure), funding extra working capital as the business grows, interest, and tax. Note that the cash bridge starts from <em>reported</em> EBITDA, because the normalizing adjustments describe a hypothetical owner; they do not put any extra cash in the bank.</p>
{T_CASH}
{f.figure(fig_cash(), f"From EBITDA to cash. Fraser Precision's {K(F['ebitda'])} of EBITDA leaves only about {K(F['cash_left'])} before tax and loan repayments, after equipment, extra working capital for growth and interest. Pacific Harbour keeps about {K(P['cash_left'])} of its {K(P['ebitda'])}.")}
<p>This is the link between the profit and cash sides of the business. Fraser Precision's growth absorbed about {K(F['d_owc'])} of working capital, the effect described in Part 1 of the {live('wc1', 'Working capital series')}. Shortening its cash conversion cycle, as shown in {live('wc5', 'Part 5 of that series')}, would leave far more of its EBITDA as cash.</p>
{callout('Key idea', '<p>Normalize EBITDA so it shows what the business earns under any owner, with every adjustment documented and made in both directions. Then remember that EBITDA is not cash: equipment, working capital, interest and tax all come out of it.</p>')}

{CALC}

<h2>Key takeaways</h2>
<ul>
<li>EBITDA is earnings before interest, tax, depreciation and amortization: gross profit minus operating expenses.</li>
<li>Normalize it for owner pay, one-off items, related-party arrangements and non-business costs, in both directions.</li>
<li>Fraser Precision's reported {K(F['ebitda'])} becomes {K(F['adj_ebitda'])} adjusted; Pacific Harbour's {K(P['ebitda'])} becomes {K(P['adj_ebitda'])}.</li>
<li>Because buyers often value businesses on a multiple of adjusted EBITDA, each adjustment can be worth several times its size, so document every one.</li>
<li>EBITDA is not cash. After capex, working capital and interest, Fraser Precision has about {K(F['cash_left'])} left before tax and loan repayments.</li>
</ul>
<p><b>Next:</b> {plink(5, 'Part 5, Contribution margin and break-even')} shows how low sales can fall before the business loses money, and what a discount really costs.</p>
"""

SCRIPT = f"""
const presets={{mfr:{{rev:10,eb:0.8,own:150,one:100,oth:-50,mul:{mult},cap:350,dw:147,int:150}},dist:{{rev:20,eb:1.0,own:50,one:120,oth:80,mul:{mult},cap:150,dw:247,int:200}}}};
function update(){{const R=val('rev')*1e6,E=val('eb')*1e6,adjs=(val('own')+val('one')+val('oth'))*1000,A=E+adjs;
 put('o_adj',fmt.money(A),A<0?'bad':'');put('o_m',neg(A/R)+Math.abs(A/R*100).toFixed(2)+'%');const m=val('mul');
 if(A>0){{put('o_v',fmt.money(A*m),'');put('o_va',fmt.money(adjs*m),adjs<0?'bad':'');}}else{{put('o_v','n/a (adjusted EBITDA ≤ 0)','bad');put('o_va','n/a','');}}
 const cash=E-(val('cap')+val('dw')+val('int'))*1000;put('o_cash',fmt.money(cash),cash<0?'bad':'good');}}
wireCalc(update,presets);
"""
