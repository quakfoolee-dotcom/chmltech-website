from pmodel import FRASER as F, PACIFIC as P, M, K, P as PC, disc_vol
from pfcommon import Fig, callout, slider, calc, kpi, plink, live, svg_open, txt, rect, line, C

TITLE = 'Contribution Margin and Break-Even: How Low Can Sales Go, and What Does a Discount Really Cost?'
SLUG = 'contribution-margin-and-break-even-for-smes'
SUB = ('Contribution margin tells you what each sales dollar adds after the costs that come with it. '
       'It gives you the break-even point, the true cost of a discount and the most profitable work to fill your capacity.')
DESC = ('Contribution margin versus gross margin, break-even revenue and margin of safety, the extra volume a discount needs, '
        'and contribution per machine hour and per product line. Worked example and calculator.')
READ = 7

f = Fig()

JOBS = [('Structural beams', 40000, 22000, 50), ('Custom enclosures', 25000, 9000, 20),
        ('Stairs and railings', 60000, 23000, 90)]
jobs = [(n, p, v, h, p - v, (p - v) / p, (p - v) / h) for n, p, v, h in JOBS]
LINES = [('Fasteners and fixings', 0.40, 0.145), ('Safety products', 0.25, 0.26), ('Tools and power tools', 0.35, 0.22)]
assert abs(sum(s * c for _, s, c in LINES) - P['cm_pct']) < 1e-9


def fig_be():
    w, h = 760, 330
    s = svg_open(w, h, 'Break-even charts for both companies')
    panels = [(F, 60, 12e6, 12e6, 'Fraser Precision'), (P, 420, 24e6, 24e6, 'Pacific Harbour')]
    pw, ph, top = 290, 220, 40
    for c, x0, xmax, ymax, name in panels:
        X = lambda r: x0 + r / xmax * pw
        Y = lambda v: top + ph - v / ymax * ph
        s += txt(x0 + pw / 2, 22, name, 13, C['navy'], 'middle', '700')
        for i in range(0, 5):
            v = ymax * i / 4
            s += line(x0, Y(v), x0 + pw, Y(v), C['light'])
            lab = '$0' if v == 0 else f"${v/1e6:.0f}M"
            s += txt(x0 - 6, Y(v) + 4, lab, 10.5, C['mute'], 'end')
            s += txt(X(v), top + ph + 16, lab, 10.5, C['mute'], 'middle')
        # revenue line and total cost line
        s += line(X(0), Y(0), X(xmax), Y(xmax), C['blue'], 2.2)
        s += line(X(0), Y(c['fixed']), X(xmax), Y(c['fixed'] + c['var_pct'] * xmax), C['red'], 2.2)
        s += line(X(0), Y(c['fixed']), X(xmax), Y(c['fixed']), C['grey'], 1.2, '5 4')
        be = c['be']
        s += line(X(be), Y(be), X(be), top + ph, C['ink'], 1, '3 3')
        s += f'<circle cx="{X(be):.1f}" cy="{Y(be):.1f}" r="5" fill="{C["ink"]}"/>'
        s += txt(X(be) - 8, Y(be) - 12, f"Break-even {M(be)}", 11.5, C['ink'], 'end', '700')
        s += f'<circle cx="{X(c["rev"]):.1f}" cy="{Y(c["rev"]):.1f}" r="5" fill="{C["teal"]}"/>'
        s += txt(X(c['rev']) + 6, Y(c['rev']) + 34, f"Now {M(c['rev'],0)}", 11.5, C['teal'], 'start', '700')
        s += txt(X(c['be']) + 6, Y(c['fixed']) - 6, f"Fixed costs {M(c['fixed'],1)}", 10.5, C['mute'], 'start')
    s += txt(60, 312, 'Revenue (horizontal) against costs and revenue (vertical)', 11, C['mute'])
    s += line(430, 308, 452, 308, C['blue'], 2.2) + txt(458, 312, 'Revenue', 11.5)
    s += line(530, 308, 552, 308, C['red'], 2.2) + txt(558, 312, 'Total cost', 11.5)
    return s + '</svg>'


T_GMCM = f.table(
    ['Gross margin versus contribution margin', F['short'], P['short']],
    [['Gross margin (after all cost of goods sold)', PC(F['gm']), PC(P['gm'])],
     ['Contribution margin (after variable costs only)', PC(F['cm_pct']), PC(P['cm_pct'])],
     ['Why they differ', 'COGS includes the crew and fixed shop overhead, which are not variable',
      'Variable costs include outbound freight and commissions, which sit below gross profit']],
    'Gross margin and contribution margin answer different questions. Gross margin is an accounting measure; contribution margin is a decision measure.',
    num_cols=[])

T_BE = f.table(
    ['Break-even', F['short'], P['short']],
    [['Fixed costs per year', M(F['fixed']), M(P['fixed'])],
     ['Contribution margin', PC(F['cm_pct']), PC(P['cm_pct'])],
     ('b', ['EBITDA break-even revenue (fixed costs ÷ contribution margin)', M(F['be']), M(P['be'])]),
     ['Revenue now', M(F['rev']), M(P['rev'])],
     ('b', ['Margin of safety at EBITDA level (how far sales can fall)', PC(F['mos']), PC(P['mos'])]),
     ['Pre-tax break-even (also covers depreciation and interest)', M(F['be_pt']), M(P['be_pt'])],
     ['Margin of safety at pre-tax level', PC(F['mos_pt']), PC(P['mos_pt'])]],
    'Break-even revenue and margin of safety for both companies, at EBITDA level and after depreciation and interest.')

T_DISC = f.table(
    ['Price discount', f"{F['short']} (CM {PC(F['cm_pct'],0)})", f"{P['short']} (CM {PC(P['cm_pct'],0)})"],
    [[f"{d*100:.0f}%", PC(disc_vol(d, F['cm_pct'])), PC(disc_vol(d, P['cm_pct']))] for d in (0.02, 0.05, 0.10)],
    'Extra volume each company must sell just to earn the same contribution after a price cut. CM is contribution margin.', num_cols=[1, 2])

T_JOBS = f.table(
    ['Job type', 'Price', 'Contribution', 'CM', 'Bottleneck hours', 'Per hour'],
    [[n, K(p), K(cm), PC(cmp, 0), h, f"${cph:,.0f}"] for n, p, v, h, cm, cmp, cph in jobs],
    'Three typical Fraser Precision jobs; bottleneck hours are press brake time. By contribution margin (CM), stairs and railings and enclosures look about equal; per bottleneck hour, enclosures earn almost twice as much as stairs and railings.',
    num_cols=[1, 2, 3, 4, 5])

T_LINES = f.table(
    ['Pacific Harbour product line', 'Share of revenue', 'Contribution margin', 'Share of contribution'],
    [[n, PC(s, 0), PC(c), PC(s * c / P['cm_pct'])] for n, s, c in LINES] +
    [('b', ['Total', '100%', PC(P['cm_pct']), '100.0%'])],
    'Contribution by product line. Fasteners are 40% of sales but only 29% of contribution, which is why their growth diluted the margin in Part 2.',
    num_cols=[1, 2, 3])

CALC = calc(
    'Calculator: break-even and the true cost of a discount',
    'Enter revenue, contribution margin and fixed costs, then test a price discount.',
    slider('rev', 'Annual revenue', 1, 50, 0.5, 10, fmt='m') +
    slider('cm', 'Contribution margin', 5, 80, 1, 58, fmt='pct') +
    slider('fx', 'Fixed costs per year', 0.1, 20, 0.05, 5.0, fmt='m2') +
    slider('d', 'Price discount to test', 0, 25, 0.5, 5, fmt='pct1'),
    kpi('o_be', 'EBITDA break-even revenue') + kpi('o_mos', 'Margin of safety', 'how far sales can fall before a loss') +
    kpi('o_eb', 'EBITDA now') + kpi('o_dv', 'Extra volume the discount needs', 'to keep contribution the same') +
    kpi('o_dl', 'Contribution lost if volume does not rise'))

BODY = f"""
<p class="lead">Gross margin is an accounting measure. For everyday decisions, such as whether to take a low-priced order, how much a discount really costs, or which jobs to put through a busy machine, owners need a different figure: <b>contribution margin</b>, the share of each sales dollar left after the costs that rise and fall with that sale.</p>
<p>{plink(3, 'Part 3')} introduced contribution when it split costs into fixed and variable. This final part puts it to work.</p>

<h2>Contribution margin and gross margin</h2>
[[M:\\text{{Contribution margin}} = \\frac{{\\text{{Revenue}} - \\text{{Variable costs}}}}{{\\text{{Revenue}}}}]]
<p>Fraser Precision's contribution margin ({PC(F['cm_pct'],0)}) is higher than its gross margin ({PC(F['gm'],0)}), because its cost of goods sold includes a permanent crew and fixed shop overhead that do not change with each job. Pacific Harbour's is lower ({PC(P['cm_pct'],0)} against {PC(P['gm'],0)}), because outbound freight and sales commissions are variable but sit below gross profit.</p>
{T_GMCM}

<h2>Break-even: how low can sales go?</h2>
<p>Contribution pays the fixed costs first. The business breaks even when total contribution just covers them:</p>
[[M:\\text{{Break-even revenue}} = \\frac{{\\text{{Fixed costs}}}}{{\\text{{Contribution margin}}}}]]
[[M:\\text{{Margin of safety}} = \\frac{{\\text{{Revenue}} - \\text{{Break-even}}}}{{\\text{{Revenue}}}}]]
{T_BE}
{f.figure(fig_be(), f"Break-even charts. Fraser Precision breaks even at {M(F['be'])}, only {PC(F['mos'])} below its current sales. Pacific Harbour breaks even at {M(P['be'])}, {PC(P['mos'],0)} below.")}
<p>The margin of safety connects back to operating leverage in Part 3: the smaller the margin of safety, the more profit swings with sales. Fraser Precision can lose only about {PC(F['mos'],0)} of its sales before EBITDA turns negative, and only about {PC(F['mos_pt'],0)} before it makes a pre-tax loss once depreciation and interest are covered; its pre-tax break-even of {M(F['be_pt'])} is the revenue it earned last year. That is also why losing its largest customer, at {PC(F['cust']['top1'],0)} of sales, would push it below EBITDA break-even, as Part 1 showed.</p>

<h2>What a discount really costs</h2>
<p>A price cut comes straight off contribution, because most variable costs of the sale, such as materials and freight, do not fall with the price. To earn the same total contribution after a discount [[m:d]], volume must rise by the following, where CM is the contribution margin:</p>
[[M:\\text{{Extra volume}} = \\frac{{d}}{{\\text{{CM}} - d}}]]
{T_DISC}
<p>Fraser Precision needs about {PC(disc_vol(0.05, F['cm_pct']),0)} more volume to make up a 5% discount. Pacific Harbour, with its thin contribution margin, needs {PC(disc_vol(0.05, P['cm_pct']),0)} more. At 10% off, it would have to double its volume just to stand still. For a distributor, discounting to win volume is rarely worth it; for a job shop with spare capacity it can be, as long as the discounted work does not crowd out full-price work.</p>
{callout('Before you discount', '<p>Ask three questions. Is there spare capacity, or would the order push out better-paying work? Will the lower price spread to other customers? Would a non-price concession, such as faster delivery, longer terms or a bundle, win the order more cheaply?</p>', 'warn')}

<h2>Contribution per bottleneck hour</h2>
<p>When a business is short of capacity, the best work is not the job with the highest margin but the job that earns the most contribution for each hour of the bottleneck. At Fraser Precision the bottleneck is the press brake.</p>
{T_JOBS}
<p>Custom enclosures earn about {jobs[1][6]/jobs[0][6]:.1f} times as much contribution per bottleneck hour as structural beams. When the shop is full, quoting enclosures and stair work more keenly and beams more firmly will raise profit without adding a single hour. Raising bottleneck availability is the other lever, which is the logic behind our {live('oee_pay', 'OEE project payback')} post.</p>

<h2>Contribution by product line</h2>
<p>A distributor's version of the same analysis ranks product lines and customers by contribution after the variable costs of serving them: freight, commissions, rebates and small-order handling.</p>
{T_LINES}
<p>Pacific Harbour's fasteners bring in 40% of its sales but only about 29% of its contribution. That is the mix effect behind part of the margin slip in Part 2. The response is not to drop fasteners, which bring customers in, but to price small orders properly, set minimum order values and sell more of the higher-contribution lines to the same accounts. {live('abc', 'ABC analysis')} applies the same ranking to stock.</p>
{callout('Key idea', '<p>Use contribution margin, not gross margin, for decisions. It gives the break-even point and margin of safety, shows how much extra volume a discount needs, and, divided by bottleneck hours, tells you which work to fill your capacity with.</p>')}

{CALC}

<h2>Key takeaways</h2>
<ul>
<li>Contribution margin is revenue minus variable costs, divided by revenue. Use it for decisions; use gross margin for reporting.</li>
<li>Break-even revenue = fixed costs ÷ contribution margin. At EBITDA level Fraser Precision breaks even at {M(F['be'])} ({PC(F['mos'])} margin of safety) and Pacific Harbour at {M(P['be'])} ({PC(P['mos'],0)}); after depreciation and interest the figures are {M(F['be_pt'])} and {M(P['be_pt'])}.</li>
<li>A 5% discount needs {PC(disc_vol(0.05, F['cm_pct']),0)} more volume at Fraser Precision and {PC(disc_vol(0.05, P['cm_pct']),0)} more at Pacific Harbour just to stand still.</li>
<li>When capacity is short, rank work by contribution per bottleneck hour, not by margin percent.</li>
<li>Rank product lines and customers by contribution after the variable cost of serving them.</li>
</ul>
<p>This completes the profitability series. The {live('wc1', 'Working capital series')} covers the cash side of the same two companies; together they show how profit and cash connect.</p>
"""

SCRIPT = f"""
const presets={{mfr:{{rev:10,cm:58,fx:5.0,d:5}},dist:{{rev:20,cm:20,fx:3.0,d:5}}}};
function update(){{const R=val('rev')*1e6,cm=val('cm')/100,FX=val('fx')*1e6,d=val('d')/100;
 const be=FX/cm;put('o_be',fmt.money(be));const mos=(R-be)/R;
 if(mos>=0)put('o_mos',fmt.pct(mos),'good');else put('o_mos','Below break-even by '+fmt.money(be-R),'bad');
 const e=R*cm-FX;put('o_eb',fmt.money(e),e<0?'bad':'');
 if(d>=cm)put('o_dv','Not possible: discount ≥ contribution margin','bad');else put('o_dv',d>0?fmt.pct(d/(cm-d)):'–',d>0?'bad':'');
 put('o_dl',fmt.money(R*d),d>0?'bad':'');}}
wireCalc(update,presets);
"""
