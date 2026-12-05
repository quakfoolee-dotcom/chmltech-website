from pmodel import FRASER as F, PACIFIC as P, M, K, P as PC
from pfcommon import Fig, callout, slider, calc, kpi, plink, live, svg_open, txt, rect, line, C

TITLE = 'Opex and Operating Leverage: Why Profit Moves Faster Than Sales'
SLUG = 'opex-and-operating-leverage-for-smes'
SUB = ('When most costs are fixed, a 10% change in sales can move profit by 40% or more than 70%, in either direction. '
       'Here is how to split costs into fixed and variable, measure operating leverage and keep opex in check.')
DESC = ('Operating expenses, the fixed and variable cost split, and the degree of operating leverage: why a 10% change in sales '
        'moves SME profit by far more. Worked example for a manufacturer and a distributor, with a calculator.')
READ = 7

f = Fig()


def eb_at(c, chg):
    return c['ebitda'] + chg * c['cm']


def fig_leverage():
    w, h = 760, 330
    s = svg_open(w, h, 'EBITDA at revenue changes from minus 20% to plus 20%')
    x0, y0m, pw = 100, 160, 490
    lo, hi = -0.6e6, 2.0e6
    ph = 240
    top = 30
    Y = lambda v: top + (hi - v) / (hi - lo) * ph
    X = lambda chg: x0 + (chg + 0.2) / 0.4 * pw
    for v in [-0.5e6, 0, 0.5e6, 1.0e6, 1.5e6, 2.0e6]:
        s += line(x0, Y(v), x0 + pw, Y(v), C['grey'] if v == 0 else C['light'], 1.2 if v == 0 else 1)
        s += txt(x0 - 8, Y(v) + 4, '$0' if v == 0 else ('−' if v < 0 else '') + f"${abs(v)/1e6:.1f}M", 11, C['mute'], 'end')
    for chg in [-0.2, -0.1, 0, 0.1, 0.2]:
        s += line(X(chg), top + ph, X(chg), top + ph + 5, C['grey'])
        s += txt(X(chg), top + ph + 19, f"{chg*100:+.0f}%".replace('+0%', '0%').replace('-', '−'), 11.5, C['mute'], 'middle')
    s += txt(x0 + pw / 2, top + ph + 40, 'Change in revenue', 12.5, C['ink'], 'middle', '600')
    s += f'<text transform="translate(24,{top+ph/2}) rotate(-90)" font-size="12.5" text-anchor="middle" fill="{C["ink"]}" font-weight="600">EBITDA</text>'
    for c, col, dy in [(F, C['amber'], 0), (P, C['teal'], 0)]:
        s += f'<line x1="{X(-0.2):.1f}" y1="{Y(eb_at(c,-0.2)):.1f}" x2="{X(0.2):.1f}" y2="{Y(eb_at(c,0.2)):.1f}" stroke="{col}" stroke-width="2.6"/>'
        for chg in (-0.1, 0, 0.1):
            s += f'<circle cx="{X(chg):.1f}" cy="{Y(eb_at(c,chg)):.1f}" r="5" fill="{col}" stroke="#fff" stroke-width="1.5"/>'
    s += txt(X(0.2) + 10, Y(eb_at(F, 0.2)) - 2, f"Fraser Precision", 12, '#9a5a00', 'start', '700')
    s += txt(X(0.2) + 10, Y(eb_at(F, 0.2)) + 12, f"{K(eb_at(F,0.2))} at +20%", 11.5, '#9a5a00', 'start', '600')
    s += txt(X(0.2) + 10, Y(eb_at(P, 0.2)) + 18, f"Pacific Harbour", 12, C['teal'], 'start', '700')
    s += txt(X(0.2) + 10, Y(eb_at(P, 0.2)) + 32, f"{K(eb_at(P,0.2))} at +20%", 11.5, C['teal'], 'start', '600')
    return s + '</svg>'


T_OPEX = f.table(
    ['Operating expenses (opex)', F['short'], P['short']],
    [[f"{lab}", M(v), '–'] for lab, v in F['opex_lines']] +
    [[f"{lab}", '–', M(v)] for lab, v in P['opex_lines']] +
    [('b', ['Total opex', M(F['opex']), M(P['opex'])]),
     ['Opex as % of revenue', PC(F['opex_pct']), PC(P['opex_pct'])],
     ['Opex per dollar of gross profit', f"${F['opex']/F['gp']:.2f}", f"${P['opex']/P['gp']:.2f}"],
     ('b', ['EBITDA (gross profit − opex)', M(F['ebitda']), M(P['ebitda'])])],
    'Operating expenses for the two companies. Depreciation, interest and tax come below EBITDA (Part 4).')

T_SPLIT = f.table(
    ['Cost behaviour', F['short'], P['short']],
    [['Revenue', M(F['rev']), M(P['rev'])]] +
    [[f"− {lab}", M(v), '–'] for lab, v in F['var_lines']] +
    [[f"− {lab}", '–', M(v)] for lab, v in P['var_lines']] +
    [('b', ['Contribution (revenue − variable costs)', M(F['cm']), M(P['cm'])]),
     ['Contribution margin', PC(F['cm_pct']), PC(P['cm_pct'])],
     ['− Fixed costs (everything else, incl. direct labour at Fraser)', M(F['fixed']), M(P['fixed'])],
     ('b', ['EBITDA', M(F['ebitda']), M(P['ebitda'])])],
    'The same costs regrouped by how they behave. The lines above contribution are the variable costs, which move with sales; fixed costs do not, in the short run.')

T_LEV = f.table(
    ['Operating leverage', F['short'], P['short']],
    [['Degree of operating leverage (contribution ÷ EBITDA)', f"{F['dol']:.2f}×", f"{P['dol']:.2f}×"],
     ['EBITDA if revenue falls 10%', f"{K(F['dn10'])} (−{(1-F['dn10']/F['ebitda'])*100:.1f}%)", f"{K(P['dn10'])} (−{(1-P['dn10']/P['ebitda'])*100:.1f}%)"],
     ['EBITDA now', K(F['ebitda']), K(P['ebitda'])],
     ['EBITDA if revenue rises 10%', f"{K(F['up10'])} (+{(F['up10']/F['ebitda']-1)*100:.1f}%)", f"{K(P['up10'])} (+{(P['up10']/P['ebitda']-1)*100:.1f}%)"]],
    'A 10% change in revenue, with fixed costs unchanged.')

T_DO = f.table(
    ['Practice', 'Why it helps'],
    [['Give every fixed-cost line an owner and an annual budget', 'Fixed costs grow quietly when nobody is accountable for them'],
     ['Track opex per dollar of gross profit monthly', 'Shows overhead creeping up even in a good sales year'],
     ['Review every subscription, lease and service contract once a year', 'Small recurring costs add up and renew automatically'],
     ['Add capacity in reversible steps (overtime, temporary staff, rented space) before adding fixed cost, until growth is proven', 'Keeps operating leverage from turning against you in a downturn'],
     ['Know your next step cost (a second shift, a bigger warehouse) and the revenue that justifies it', 'Avoids adding capacity too early or too late']],
    'Habits that keep operating costs in proportion to the business.', num_cols=[], cls='prose')

CALC = calc(
    'Calculator: how much does a change in sales move your profit?',
    'Enter revenue, contribution margin and fixed costs, then move the revenue change slider.',
    slider('rev', 'Annual revenue', 1, 50, 0.5, 10, fmt='m') +
    slider('cm', 'Contribution margin', 5, 80, 1, 58, fmt='pct') +
    slider('fx', 'Fixed costs per year', 0.1, 20, 0.05, 5.0, fmt='m2') +
    slider('chg', 'Change in revenue', -30, 30, 1, 10, fmt='pct'),
    kpi('o_eb0', 'EBITDA now') + kpi('o_eb1', 'EBITDA after the change') + kpi('o_pc', 'Change in EBITDA') +
    kpi('o_dol', 'Degree of operating leverage') + kpi('o_be', 'EBITDA break-even revenue (Part 5)'))

BODY = f"""
<p class="lead">Below gross profit sit the costs of running the business: salaries, rent, sales and marketing, IT, insurance and the rest. Owners often treat them as a single block called overhead. Splitting them by how they behave, fixed or variable, explains one of the most important facts about an SME's profit: it moves much faster than sales.</p>
<p>{plink(2, 'Part 2')} covered gross margin. This part looks at operating expenses (opex) and operating leverage.</p>

<h2>Operating expenses and the opex ratio</h2>
<p>Opex is every operating cost not already in cost of goods sold. For Fraser Precision that means selling and the office; for Pacific Harbour it also includes the warehouse and delivery fleet, because a distributor's COGS covers only the goods it buys.</p>
{T_OPEX}
<p>Opex as a share of revenue is the usual headline, but it depends on the business model. A more useful internal measure is <b>opex per dollar of gross profit</b>: how much of each dollar the business keeps after COGS is spent on running the place. Fraser Precision spends {F['opex']/F['gp']*100:.0f} cents of each gross profit dollar on opex; Pacific Harbour spends {P['opex']/P['gp']*100:.0f} cents. Watched monthly, it shows overhead creeping up long before profit falls.</p>

<h2>Fixed and variable costs</h2>
<p>The income statement groups costs by function: production, sales, administration. For decisions, group them by behaviour instead. <b>Variable costs</b> rise and fall with each sale: materials, purchased goods, commissions, outbound freight, consumables. <b>Fixed costs</b> stay roughly the same whatever the month's sales: salaries, rent, insurance, software, leases.</p>
<p>Revenue minus variable costs is <b>contribution</b>. Contribution pays the fixed costs first; whatever is left is EBITDA.</p>
[[M:\\text{{Contribution}} = \\text{{Revenue}} - \\text{{Variable costs}}]]
[[M:\\text{{EBITDA}} = \\text{{Contribution}} - \\text{{Fixed costs}}]]
{T_SPLIT}
{callout('Is direct labour fixed or variable?', '<p>In accounting, direct labour sits in COGS and is often called variable. In a job shop with a permanent crew, wages are paid whether or not the work comes in, so in the short run they behave like a fixed cost. This series treats Fraser Precision\'s direct labour as fixed. If your crew flexes with demand through overtime, temporary staff or short shifts, treat that flexible part as variable.</p>', 'note')}

<h2>Operating leverage</h2>
<p>Because fixed costs do not move with sales, every extra dollar of revenue adds its full contribution to EBITDA, and every lost dollar removes it. The <b>degree of operating leverage</b> measures how strongly profit reacts:</p>
[[M:\\text{{DOL}} = \\frac{{\\text{{Contribution}}}}{{\\text{{EBITDA}}}}]]
[[M:\\%\\,\\Delta\\text{{EBITDA}} \\approx \\text{{DOL}} \\times \\%\\,\\Delta\\text{{Revenue}}]]
<p>Fraser Precision's contribution of {M(F['cm'])} against EBITDA of {M(F['ebitda'])} gives a degree of operating leverage of {F['dol']:.2f}. A 10% rise in revenue lifts its EBITDA by {F['dol']*10:.1f}%. Pacific Harbour's leverage is {P['dol']:.2f}, so the same 10% moves its EBITDA by {P['dol']*10:.0f}%.</p>
{T_LEV}
{f.figure(fig_leverage(), f"EBITDA as revenue changes from −20% to +20%. Fraser Precision's line is steeper: it gains faster when sales rise and would fall to an EBITDA loss of about {K(-eb_at(F,-0.2))} if sales dropped 20%. Pacific Harbour's flatter line stays profitable.")}
<p>Operating leverage cuts both ways. It is why a manufacturer with spare capacity can transform its profit with a modest sales push, and why the same business can slip into an EBITDA loss in a soft year. Fraser Precision has high leverage because most of its costs, including its crew, are fixed and its contribution margin is high. Pacific Harbour's thin contribution margin means each sales dollar adds less, so its profit is steadier but harder to grow.</p>
{callout('Fixed costs are fixed only within a range', '<p>The leverage figures hold only while the business stays within its current capacity. If Fraser Precision\'s 10% growth needs a second shift or a new machine, fixed costs step up and much of the gain disappears. Know where your next step cost is and how much extra revenue pays for it before you plan growth around operating leverage.</p>', 'warn')}

<h2>Keeping opex in proportion</h2>
<p>High operating leverage is an asset only if fixed costs stay under control. A few habits make the difference:</p>
{T_DO}
{callout('Key idea', '<p>Group costs by behaviour, not just by function. Contribution pays the fixed costs; what is left is profit. The higher the share of fixed costs, the more profit swings with sales, so add capacity in reversible steps before committing to new fixed costs.</p>')}

{CALC}

<h2>Key takeaways</h2>
<ul>
<li>Track opex per dollar of gross profit; it shows overhead creeping up early. Fraser Precision spends {F['opex']/F['gp']*100:.0f} cents, Pacific Harbour {P['opex']/P['gp']*100:.0f} cents.</li>
<li>Split costs into variable and fixed. Revenue minus variable costs is contribution; contribution minus fixed costs is EBITDA.</li>
<li>Degree of operating leverage = contribution ÷ EBITDA. Fraser Precision's is {F['dol']:.2f}, Pacific Harbour's {P['dol']:.2f}.</li>
<li>A 10% rise in sales lifts Fraser Precision's EBITDA by {F['dol']*10:.1f}% and Pacific Harbour's by {P['dol']*10:.0f}%, and a 10% fall cuts them by the same amounts.</li>
<li>Fixed costs are fixed only within current capacity; know your next step cost.</li>
</ul>
<p><b>Next:</b> {plink(4, 'Part 4, Operating EBITDA, normalized')} turns this EBITDA into the figure lenders and buyers actually use.</p>
"""

SCRIPT = f"""
const presets={{mfr:{{rev:10,cm:58,fx:5.0,chg:10}},dist:{{rev:20,cm:20,fx:3.0,chg:10}}}};
function update(){{const R=val('rev')*1e6,cm=val('cm')/100,FX=val('fx')*1e6,ch=val('chg')/100;
 const e0=R*cm-FX,e1=R*(1+ch)*cm-FX;put('o_eb0',fmt.money(e0),e0<0?'bad':'');put('o_eb1',fmt.money(e1),e1<0?'bad':(e1>e0?'good':''));
 const dol=e0>0?R*cm/e0:0;
 if(e0>0&&dol<=20){{const pc=(e1-e0)/e0;put('o_pc',(pc>=0?'+':'−')+Math.abs(pc*100).toFixed(1)+'%',pc<0?'bad':(pc>0?'good':''));put('o_dol',dol.toFixed(2)+'×','');}}
 else if(e0>0){{put('o_pc','very large (EBITDA near zero)','');put('o_dol','above 20× (EBITDA near zero)','bad');}}
 else{{put('o_pc','– (no profit now)','');put('o_dol','– (no profit now)','');}}
 put('o_be',fmt.money(FX/cm));}}
wireCalc(update,presets);
"""
