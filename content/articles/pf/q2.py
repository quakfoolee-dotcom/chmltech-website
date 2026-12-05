from pmodel import FRASER as F, PACIFIC as P, M, K, P as PC
from pfcommon import Fig, callout, slider, calc, kpi, plink, live, svg_open, txt, rect, line, C

TITLE = 'Gross Margin: Build a Margin Bridge to See What Really Moved'
SLUG = 'gross-margin-bridge-for-smes'
SUB = ('Gross margin can fall while sales grow, and the income statement will not tell you why. '
       'A margin bridge splits the change into volume, price, mix and cost, so you know which lever to pull.')
DESC = ('What gross margin measures, what belongs in cost of goods sold, and how to build a gross margin bridge '
        '(volume, price, mix, material and labour) for a manufacturer and a distributor. With a calculator.')
READ = 7

f = Fig()


ORDER = {'Job mix': 0, 'Customer and product mix': 0, 'Steel cost increases not passed through': 1, 'Supplier cost increases': 1, 'Labour': 2}


def items(c):
    return sorted(c['b_items'], key=lambda x: ORDER[x[0].split(' (')[0].split(':')[0]])


def bridge_steps(c):
    return [('Volume', c['b_vol']), ('Price', c['b_price'])] + [(lab, v) for lab, v in items(c)]


def fig_bridge():
    w, h = 760, 340
    s = svg_open(w, h, 'Fraser Precision gross profit bridge from last year to this year')
    x0, y0, ph = 90, 270, 220
    lo, hi = 3.2e6, 3.8e6
    Y = lambda v: y0 - (v - lo) / (hi - lo) * ph
    for v in [3.2e6, 3.3e6, 3.4e6, 3.5e6, 3.6e6, 3.7e6, 3.8e6]:
        s += line(x0, Y(v), 730, Y(v), C['light'])
        s += txt(x0 - 8, Y(v) + 4, f"${v/1e6:.1f}M", 11, C['mute'], 'end')
    steps = bridge_steps(F)
    labels = ['Last year'] + [s_[0] for s_ in steps] + ['This year']
    bw, gap = 58, 32
    bx = x0 + 20
    # start bar
    s += rect(bx, Y(F['gp_py']), bw, y0 - Y(F['gp_py']), C['navy'], rx=0)
    s += txt(bx + bw / 2, Y(F['gp_py']) - 7, K(F['gp_py']), 11.5, C['ink'], 'middle', '700')
    cum = F['gp_py']
    names = ['Last year', 'Volume', 'Price', 'Job mix', 'Steel cost', 'Labour', 'This year']
    assert len(steps) == 5
    s += txt(bx + bw / 2, y0 + 17, names[0], 11.5, C['ink'], 'middle', '600')
    for i, (lab, v) in enumerate(steps):
        nx = bx + (i + 1) * (bw + gap)
        top, bot = max(cum, cum + v), min(cum, cum + v)
        col = C['teal'] if v >= 0 else C['red']
        s += line(nx - gap, Y(cum), nx, Y(cum), C['grey'], 1, '3 2')
        s += rect(nx, Y(top), bw, Y(bot) - Y(top), col, rx=0)
        lab_y = Y(top) - 7
        s += txt(nx + bw / 2, lab_y, ('+' if v >= 0 else '') + K(v), 11.5, C['ink'], 'middle', '700')
        s += txt(nx + bw / 2, y0 + 17, names[i + 1], 11.5, C['ink'], 'middle', '600')
        cum += v
    ex = bx + (len(steps) + 1) * (bw + gap)
    s += line(ex - gap, Y(cum), ex, Y(cum), C['grey'], 1, '3 2')
    s += rect(ex, Y(cum), bw, y0 - Y(cum), C['navy'], rx=0)
    s += txt(ex + bw / 2, Y(cum) - 7, K(cum), 11.5, C['ink'], 'middle', '700')
    s += txt(ex + bw / 2, y0 + 17, names[-1], 11.5, C['ink'], 'middle', '600')
    s += txt(x0, 22, 'Axis starts at $3.2M so the changes are visible', 11.5, C['mute'])
    return s + '</svg>'


T_PL = f.table(
    ['Income statement to gross profit', F['short'], P['short']],
    [['Revenue', M(F['rev']), M(P['rev'])]] +
    [[f"− {lab}", M(v), '–'] for lab, v in F['cogs_lines']] +
    [[f"− {lab}", '–', M(v)] for lab, v in P['cogs_lines']] +
    [('b', ['Gross profit', M(F['gp']), M(P['gp'])]),
     ('b', ['Gross margin', PC(F['gm']), PC(P['gm'])])],
    'What sits in cost of goods sold (COGS) differs by business model. Depreciation is shown separately in Part 4.')

T_YOY = f.table(
    ['Year on year', F['short'], P['short']],
    [['Revenue: last year → this year', f"{M(F['rev_py'])} → {M(F['rev'])}", f"{M(P['rev_py'])} → {M(P['rev'])}"],
     ['Gross margin: last year → this year', f"{PC(F['gm_py'])} → {PC(F['gm'])}", f"{PC(P['gm_py'])} → {PC(P['gm'])}"],
     ['Gross profit: last year → this year', f"{K(F['gp_py'])} → {K(F['gp'])}", f"{K(P['gp_py'])} → {K(P['gp'])}"],
     ('b', ['Change in gross profit', '+' + K(F['gp'] - F['gp_py']), '+' + K(P['gp'] - P['gp_py'])])],
    'Both companies sold more but kept a smaller share of each dollar.')


def bridge_table(c, label):
    rows = [["Volume: real growth in sales at last year's margin", '+' + K(c['b_vol'])],
            [f"Price: {c['price_growth']*100:.1f}% average price increase", '+' + K(c['b_price'])]]
    for lab, v in items(c):
        rows.append([lab, ('+' if v > 0 else '') + K(v)])
    rows.append(('b', ['Change in gross profit', '+' + K(c['gp'] - c['gp_py'])]))
    return f.table(['Bridge line', 'Gross profit'], rows, label)


T_FB = bridge_table(F, "Fraser Precision's gross profit bridge. The lines add up to the change in gross profit.")
T_PB = bridge_table(P, "Pacific Harbour's gross profit bridge.")

T_ACT = f.table(
    ['Bridge line', 'Manufacturer actions', 'Distributor actions'],
    [['Price', 'Annual price review by customer; quote with current shop rates', 'Price matrix reviewed twice a year; fewer manual overrides'],
     ['Mix', 'Quote target margins by job type; decline or reprice the lowest-margin work', 'Customer profitability review; minimum order values; push higher-margin lines'],
     ['Material or purchase cost', 'Steel surcharge or index clause on quotes held longer than 30 days', 'Pass supplier increases through within a set number of days; claim every rebate'],
     ['Labour', 'Track rework and overtime by job; fix the top causes of rework', 'Not in COGS for a distributor (warehouse labour sits in opex)']],
    'What to do about each line of the bridge.', num_cols=[], cls='prose')

CALC = calc(
    'Calculator: build your own gross profit bridge',
    'Enter last year\'s and this year\'s revenue and gross margin, and your average price increase. The calculator splits the change in gross profit into volume, price, and mix, cost and labour.',
    slider('r0', 'Revenue last year', 1, 50, 0.1, 9.4, fmt='m') +
    slider('m0', 'Gross margin last year', 5, 60, 0.5, 37, fmt='pct1') +
    slider('r1', 'Revenue this year', 1, 50, 0.1, 10, fmt='m') +
    slider('m1', 'Gross margin this year', 5, 60, 0.5, 35, fmt='pct1') +
    slider('pr', 'Average price increase', -5, 15, 0.1, 1, fmt='pct1'),
    kpi('o_vol', 'Volume (real growth at last year\'s margin)') + kpi('o_pr', 'Price') +
    kpi('o_rest', 'Mix, cost and labour together') + kpi('o_gp', 'Gross profit, last year → this year') + kpi('o_d', 'Change in gross profit'))

BODY = f"""
<p class="lead">Gross margin is the share of each sales dollar left after paying for what was sold: materials and production for a manufacturer, purchased goods for a distributor. It is the money that pays for everything else, from salaries to rent to profit. When it moves, owners usually know <em>that</em> it moved but not <em>why</em>.</p>
<p>{plink(1, 'Part 1')} looked at the quality of revenue. This part shows how to build a <b>gross margin bridge</b>: a simple breakdown that explains a change in gross profit line by line.</p>

<h2>What gross margin measures</h2>
[[M:\\text{{Gross margin}} = \\frac{{\\text{{Revenue}} - \\text{{Cost of goods sold}}}}{{\\text{{Revenue}}}}]]
<p>What belongs in cost of goods sold (COGS) depends on the business. A manufacturer includes materials, direct labour and the overheads of the shop floor. A distributor includes the goods it resells and usually the inbound freight to bring them in; its warehouse and delivery costs sit below gross profit. Whatever you choose, keep it the same every year, or the margin will move for accounting reasons alone.</p>
<p>One more choice matters: many manufacturers include the depreciation of production equipment in COGS. To keep the two companies comparable, this series shows depreciation separately (Part 4). If your statements put it in COGS, your gross margin will look a few points lower than on this basis.</p>
{T_PL}
{callout('A margin is only as good as the inventory count', f"<p>COGS is usually worked out as opening inventory plus purchases minus closing inventory. A closing count that is too high makes COGS too low and margin too high, and the error reverses the next year. Accurate stock records, covered in Part 3 of the {live('wc3', 'Working capital series')}, are part of an accurate margin.</p>", 'warn')}

<h2>When sales grow but margin falls</h2>
<p>Both example companies had a good year on the top line. Both also saw their gross margin slip, so most of the extra sales did not reach gross profit.</p>
{T_YOY}
<p>Fraser Precision sold {M(F['rev']-F['rev_py'])} more, yet its gross profit rose by only {K(F['gp']-F['gp_py'])}. Something ate almost all of the benefit of the extra volume. The bridge shows what.</p>

<h2>Building the bridge</h2>
<p>A gross profit bridge starts from last year's gross profit and walks to this year's in steps you can act on. The first two steps come straight from the numbers:</p>
<ul>
<li><b>Volume:</b> the real growth in sales, after taking out price increases, earning last year's margin.</li>
<li><b>Price:</b> the extra revenue from price increases. The goods cost the same whatever you charge, so this drops straight to gross profit.</li>
</ul>
[[M:\\text{{Volume}} = \\Big(\\frac{{R_1}}{{1+p}} - R_0\\Big)\\, m_0 \\qquad \\text{{Price}} = R_1 - \\frac{{R_1}}{{1+p}}]]
<p class="where">where [[m:R_0]] and [[m:R_1]] are last year's and this year's revenue, [[m:m_0]] is last year's gross margin and [[m:p]] the average price increase from Part 1.</p>
<p>Whatever is left of the change in gross profit is the effect of <b>mix, cost and labour</b>: selling a different blend of work or products, paying more for materials or purchased goods, and using more labour per job. Split it by comparing the same items or job types across the two years.</p>
<p>For Fraser Precision, real volume added about {K(F['b_vol'])} and its 1% price increase about {K(F['b_price'])}. Together that is +{K(F['b_vol']+F['b_price'])}, but gross profit rose only {K(F['gp']-F['gp_py'])}, so mix, cost and labour took about {K(-F['b_rest'])}.</p>
{T_FB}
{f.figure(fig_bridge(), f"Fraser Precision's gross profit bridge. Real volume and a 1% price increase added about {K(F['b_vol']+F['b_price'])}; job mix, unrecovered steel costs and overtime and rework took about {K(-F['b_rest'])} back.")}
<p>The bridge turns a vague worry ("margins are down") into specific findings. Fraser Precision's 1% price increase was far smaller than the rise in steel costs it absorbed, a heavier share of low-margin structural work diluted the mix, and overtime and rework added cost on top. Each of those has an owner and a fix.</p>

<h3>The distributor's bridge</h3>
<p>Pacific Harbour's bridge has no labour line, because its warehouse labour sits below gross profit.</p>
{T_PB}
<p>Pacific Harbour raised prices by 2.5%, worth about {K(P['b_price'])}, but most of that went to its own suppliers, whose increases cost it about {K(-[v for l,v in P['b_items'] if l.startswith('Supplier')][0])}. On top of that, its fastest-growing business was low-margin commodity fasteners sold to large accounts, which took about {K(100000)}. For a distributor, mix is often the hidden driver: growth with big accounts on commodity lines looks good on the top line and weak on the margin. A customer and product profitability review, covered in {plink(5, 'Part 5')}, shows where the margin is made and lost.</p>

<h2>What to do about each line</h2>
{T_ACT}
{callout('Margin percent or margin dollars?', '<p>A falling margin percent is not always bad. Taking on extra work at a lower margin can still add gross profit dollars, as long as it does not displace better work or add fixed cost. Judge a decision by the gross profit dollars it adds and what it takes away; Part 5 shows how to do this with contribution margin.</p>', 'note')}
{callout('Key idea', '<p>A margin bridge splits the change in gross profit into volume and rate, then splits the rate into price, mix, cost and labour. Build it once a year at least, and once a quarter if margins are under pressure.</p>')}

{CALC}

<h2>Key takeaways</h2>
<ul>
<li>Gross margin is revenue minus cost of goods sold, divided by revenue. Define COGS once and keep it the same.</li>
<li>Bridge last year's gross profit to this year's: real volume at last year's margin, then price increases, then mix, cost and labour.</li>
<li>Split mix, cost and labour by comparing the same items or job types across the two years, and give each line an owner.</li>
<li>Fraser Precision's {M(F['rev']-F['rev_py'])} of extra sales added only {K(F['gp']-F['gp_py'])} of gross profit, because job mix, unrecovered steel costs and rework took about {K(-F['b_rest'])}, against {K(F['b_vol']+F['b_price'])} added by volume and price.</li>
<li>For distributors, check whether price increases are keeping pace with supplier increases, and watch the customer and product mix.</li>
</ul>
<p><b>Next:</b> {plink(3, 'Part 3, Opex and operating leverage')} looks at the costs below gross profit and why profit moves much faster than sales.</p>
"""

SCRIPT = f"""
const presets={{mfr:{{r0:9.4,m0:37,r1:10,m1:35,pr:1}},dist:{{r0:18.5,m0:25.5,r1:20,m1:25,pr:2.5}}}};
function sgn(v,cls){{return (v>=0?'+':'')+fmt.money(v)}}
function update(){{const R0=val('r0')*1e6,R1=val('r1')*1e6,m0=val('m0')/100,m1=val('m1')/100,p=val('pr')/100;
 const vol=(R1/(1+p)-R0)*m0,pr=R1-R1/(1+p),g0=R0*m0,g1=R1*m1,rest=(g1-g0)-vol-pr;
 put('o_vol',sgn(vol),vol<0?'bad':'good');put('o_pr',sgn(pr),pr<0?'bad':(pr>0?'good':''));put('o_rest',sgn(rest),rest<0?'bad':(rest>0?'good':''));
 put('o_gp',fmt.money(g0)+' → '+fmt.money(g1));put('o_d',sgn(g1-g0),g1<g0?'bad':'good');}}
wireCalc(update,presets);
"""
