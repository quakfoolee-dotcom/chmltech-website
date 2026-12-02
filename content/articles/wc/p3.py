from model import MFR as F, DIST as P, M, K, D, DAYS, COST_OF_FUNDS, CARRY_RATE, MFR_INV_SPLIT
from wccommon import Fig, callout, slider, calc, kpi, plink, live, svg_open, txt, rect, line, C

TITLE = 'Inventory Days and Turnover: Two Views of the Same Cash on the Shelf'
SLUG = 'inventory-days-and-turnover-for-smes'
SUB = ('Days inventory on hand and inventory turnover measure the same thing from opposite ends. '
       'Here is how to calculate both, what carrying stock really costs, and how much cash a realistic target releases.')
DESC = ('How to calculate days inventory on hand (DIO), inventory turnover and GMROI, what inventory carrying cost '
        'includes, and how a manufacturer and a distributor release cash by holding less stock. Includes a calculator.')
READ = 9

f = Fig()
carry = int(CARRY_RATE * 100)
CARRY_SPLIT = [('Cost of funds (interest on the cash tied up)', 8),
               ('Storage and handling (space, racking, labour, equipment)', 7),
               ('Insurance on stock', 2),
               ('Obsolescence, damage and shrinkage', 8)]
assert sum(c[1] for c in CARRY_SPLIT) == carry
split = [(lab, a, b, a * F['cogs_day'], b * F['cogs_day']) for lab, a, b in MFR_INV_SPLIT]


def fig_curve():
    """DIO versus turns hyperbola with both companies marked (now and target)."""
    w, h = 760, 330
    s = svg_open(w, h, 'Inventory days versus inventory turns')
    x0, y0, pw, ph = 80, 280, 620, 240
    tmin, tmax, dmax = 2, 12, 180
    X = lambda t: x0 + (t - tmin) / (tmax - tmin) * pw
    Y = lambda d: y0 - d / dmax * ph
    for d in range(0, dmax + 1, 30):
        s += line(x0, Y(d), x0 + pw, Y(d), C['light'])
        s += txt(x0 - 8, Y(d) + 4, str(d), 11.5, C['mute'], 'end')
    for t in range(tmin, tmax + 1, 2):
        s += line(X(t), y0, X(t), y0 + 5, C['grey'])
        s += txt(X(t), y0 + 19, str(t), 11.5, C['mute'], 'middle')
    pts = ' '.join(f"{X(t):.1f},{Y(365/t):.1f}" for t in [tmin + i * 0.05 for i in range(int((tmax - tmin) / 0.05) + 1)])
    s += f'<polyline points="{pts}" fill="none" stroke="{C["navy"]}" stroke-width="2.4"/>'
    s += txt(x0 + pw / 2, y0 + 40, 'Inventory turns per year', 13, C['ink'], 'middle', '600')
    s += f'<text transform="translate(22,{y0-ph/2}) rotate(-90)" font-size="13" text-anchor="middle" fill="{C["ink"]}" font-weight="600">Days inventory on hand</text>'
    for c, col, dy in [(F, C['amber'], -14), (P, C['teal'], -14)]:
        tcol = '#9a5a00' if c is F else col
        for t, d, lab in [(c['turns'], c['dio'], 'now'), (c['turns_t'], c['dio_t'], 'target')]:
            filled = col if lab == 'now' else '#fff'
            s += f'<circle cx="{X(t):.1f}" cy="{Y(d):.1f}" r="6" fill="{filled}" stroke="{col}" stroke-width="2.5"/>'
        s += txt(X(c['turns']) + 10, Y(c['dio']) + dy, f"{c['short']}: {c['dio']} days → {c['dio_t']} days", 12.5, tcol, 'start', '700')
    s += f'<circle cx="{x0+pw-170}" cy="18" r="6" fill="{C["grey"]}"/>' + txt(x0 + pw - 158, 22, 'now', 12)
    s += f'<circle cx="{x0+pw-100}" cy="18" r="6" fill="#fff" stroke="{C["grey"]}" stroke-width="2.5"/>' + txt(x0 + pw - 88, 22, 'target', 12)
    return s + '</svg>'


def fig_split():
    w, h = 760, 220
    s = svg_open(w, h, 'Fraser Precision inventory by stage, now and target')
    x0, scale = 120, 5.4
    cols = [C['blue'], C['amber'], C['teal']]
    for r, (lab, idx) in enumerate([('Now', 1), ('Target', 2)]):
        y = 34 + r * 66
        s += txt(x0 - 14, y + 22, lab, 14, anchor='end', weight='700')
        x = x0
        for i, sp in enumerate(MFR_INV_SPLIT):
            wv = sp[idx] * scale
            s += rect(x, y, wv, 34, cols[i], rx=0)
            s += txt(x + wv / 2, y + 22, f"{sp[idx]} d", 12.5, C['ink'] if i == 1 else '#fff', 'middle', '700')
            x += wv
        tot = sum(sp[idx] for sp in MFR_INV_SPLIT)
        s += txt(x + 10, y + 22, f"= {tot} days · {M(tot*F['cogs_day'])}", 14, weight='700')
    for i, sp in enumerate(MFR_INV_SPLIT):
        lx = x0 + i * 170
        s += rect(lx, 180, 13, 13, cols[i]) + txt(lx + 19, 191, sp[0], 12.5)
    return s + '</svg>'


T_BASE = f.table(
    ['Measure', F['short'], P['short']],
    [['Cost of goods sold', M(F['cogs']), M(P['cogs'])],
     ['Inventory at cost', M(F['inv']), M(P['inv'])],
     ['Days inventory on hand (DIO)', f"{F['dio']} days", f"{P['dio']} days"],
     ['Inventory turnover', f"{F['turns']:.1f} turns", f"{P['turns']:.1f} turns"],
     ['Value of one day of inventory', K(F['cogs_day']), K(P['cogs_day'])],
     ['GMROI (gross margin $ ÷ inventory at cost)', f"{F['gmroi']:.2f}", f"{P['gmroi']:.2f}"]],
    'Inventory measures for the two companies at year-end.')

T_CARRY = f.table(
    ['Carrying cost component', 'Planning rate (% of inventory value per year)'],
    [[a, f"{b}%"] for a, b in CARRY_SPLIT] + [('b', ['Total carrying cost', f"{carry}%"])],
    f"An illustrative breakdown of a {carry}% annual carrying cost. Replace each line with your own figures; obsolescence varies most between businesses.")

T_SPLIT = f.table(
    ['Stage', 'Days now', 'Days target', 'Value now', 'Value target'],
    [[sp[0], sp[1], sp[2], K(sp[3]), K(sp[4])] for sp in split] +
    [('b', ['Total', F['dio'], F['dio_t'], M(F['inv']), M(F['inv_t'])])],
    "Fraser Precision's inventory by stage. Days are measured against total COGS so the three stages add up to the company's DIO.",
    num_cols=[1, 2, 3, 4])

T_PLEV = f.table(
    ['Lever', 'How Pacific Harbour applies it', 'Further reading'],
    [['ABC classification', 'Rank about 6,000 SKUs by annual dollar usage; review A items weekly, C items quarterly', live('abc', 'ABC Inventory Analysis')],
     ['Safety stock from data', 'Set safety stock from demand and lead-time variation instead of "two months of cover"', live('ss', 'Setting Safety Stock Without Guessing')],
     ['Inventory accuracy', 'Cycle count A items monthly so the system can be trusted and nobody over-orders "just in case"', live('phantom', 'Phantom Stock')],
     ['Slow and dead stock', 'Return to vendor where possible, then discount and clear anything with no sale in 12 months', ''],
     ['Order quantities', 'Renegotiate minimum order quantities and price breaks that push in a year of stock', '']],
    "How the distributor reaches 48 days. These are the same methods used in the Chmltech inventory series.", num_cols=[], cls='prose')

T_RESULT = f.table(
    ['Result of the inventory changes', F['short'], P['short']],
    [['Inventory days', f"{F['dio']} → {F['dio_t']} days", f"{P['dio']} → {P['dio_t']} days"],
     ['Inventory turnover', f"{F['turns']:.1f} → {F['turns_t']:.1f} turns", f"{P['turns']:.1f} → {P['turns_t']:.1f} turns"],
     ['Inventory at cost', f"{M(F['inv'])} → {M(F['inv_t'])}", f"{M(P['inv'])} → {M(P['inv_t'])}"],
     ('b', ['Cash released (one time)', K(F['rel_dio']), K(P['rel_dio'])]),
     [f'Carrying cost saved each year at {carry}%', K(F['carry_save']), K(P['carry_save'])],
     ['GMROI', f"{F['gmroi']:.2f} → {F['gmroi_t']:.2f}", f"{P['gmroi']:.2f} → {P['gmroi_t']:.2f}"]],
    'What the inventory targets are worth. The carrying cost saving already includes interest, so do not add a separate interest figure.')

CALC = calc(
    'Calculator: turns, cash and carrying cost',
    'Enter your cost of goods sold and inventory days. The calculator shows turns, GMROI, the cash a target releases and the carrying cost it saves.',
    slider('cogs', 'Annual cost of goods sold', 0.5, 40, 0.5, 6.5, fmt='m') +
    slider('gm', 'Gross margin', 5, 60, 1, 35, fmt='pct') +
    slider('dio', 'Current inventory days (DIO)', 10, 250, 1, 90, fmt='days') +
    slider('tgt', 'Target inventory days', 10, 250, 1, 70, fmt='days') +
    slider('cr', 'Annual carrying cost rate', 10, 40, 1, carry, fmt='pct'),
    kpi('o_t', 'Inventory turns, now → target') + kpi('o_inv', 'Inventory at cost, now → target') +
    kpi('o_rel', 'Cash released', 'one time') + kpi('o_cs', 'Carrying cost saved each year') +
    kpi('o_g', 'GMROI, now → target', 'gross margin $ per $ of inventory'))

BODY = f"""
<p class="lead">Inventory is cash in another form. Every pallet of steel plate, every partly built job and every box on a distributor's shelf was paid for, or soon will be, and it earns nothing until it is sold. For a manufacturer, inventory is often the largest working capital balance after receivables.</p>
<p>{plink(2, 'Part 2')} dealt with receivables. This part looks at the second lever: how long stock sits before it becomes a sale.</p>

<h2>Two measures, one question</h2>
<p><b>Inventory turnover</b> asks how many times a year the stock is used up and replaced. <b>Days inventory on hand (DIO)</b> asks how many days of usage are sitting in stock today. They are two views of the same thing:</p>
[[M:\\text{{Inventory turnover}} = \\frac{{\\text{{COGS}}}}{{\\text{{Average inventory at cost}}}}]]
[[M:\\text{{DIO}} = \\frac{{\\text{{Inventory}}}}{{\\text{{COGS}}}} \\times 365 = \\frac{{365}}{{\\text{{Turnover}}}}]]
<p>Both use cost of goods sold, not revenue, because inventory is carried at cost. Dividing inventory by revenue mixes cost with margin and makes stock look smaller than it is. Use the average of the opening and closing balances, or better the twelve month-end balances, if stock swings during the year. To keep the examples simple, this series uses year-end balances for both measures, so DIO = 365 ÷ turnover holds exactly.</p>
{T_BASE}
<p>Fraser Precision holds {F['dio']} days of stock, or about {F['turns']:.1f} turns a year. Pacific Harbour holds {P['dio']} days, about {P['turns']:.1f} turns. A distributor buys finished goods and sells them on, so it should turn faster than a manufacturer that also carries raw material and work in progress.</p>

<h3>GMROI for distributors</h3>
<p>Turnover on its own can reward the wrong thing: a distributor could turn faster by carrying only cheap, low-margin items. <b>Gross margin return on inventory investment (GMROI)</b> combines margin and turns in one figure: the gross margin dollars earned for each dollar of average inventory at cost.</p>
[[M:\\text{{GMROI}} = \\frac{{\\text{{Gross margin \\$}}}}{{\\text{{Average inventory at cost}}}}]]
<p>Pacific Harbour earns {M(P['gp'])} of gross margin on {M(P['inv'])} of stock, a GMROI of {P['gmroi']:.2f}. Fraser Precision's figure is {F['gmroi']:.2f}, but GMROI is mainly a retail and distribution measure: for a manufacturer, turns and DIO by stage are more useful.</p>

<h2>Why the first turns are worth the most</h2>
<p>Because DIO equals 365 divided by turns, the relationship is a curve, not a straight line. Moving from 4 to 5 turns removes 18 days of stock; moving from 10 to 11 turns removes only about 3. A business at low turns has far more to gain from each improvement.</p>
{f.figure(fig_curve(), f"Days inventory on hand fall steeply at low turns and flatten at high turns. Fraser Precision's move from {F['turns']:.1f} to {F['turns_t']:.1f} turns removes {F['dio']-F['dio_t']} days; Pacific Harbour's move from {P['turns']:.1f} to {P['turns_t']:.1f} turns removes {P['dio']-P['dio_t']} days.")}

<h2>What carrying inventory really costs</h2>
<p>The cost of holding stock goes well beyond interest. It includes the space and people to store and move it, insurance, and the steady loss to damage, shrinkage and items that become obsolete. Together these are the <b>carrying cost</b>, usually expressed as a percentage of the inventory value per year. The series uses {carry}% as a planning assumption:</p>
{T_CARRY}
<p>At {carry}%, Fraser Precision spends about {K(F['carry'])} a year just to hold its {M(F['inv'])} of stock. Pacific Harbour spends about {K(P['carry'])}. These costs are spread across rent, wages, insurance and write-offs, so they rarely show up as one line in the accounts. That is one reason inventory tends to grow unchallenged.</p>

<h2>The manufacturer: inventory by stage</h2>
<p>A manufacturer should split its inventory into raw material, work in progress (WIP) and finished goods, because each stage has different causes and different owners. Purchasing controls raw material, production controls WIP, and sales and planning control finished goods.</p>
{T_SPLIT}
<ul>
<li><b>Raw material:</b> reorder points from real supplier lead times, and smaller, more frequent steel deliveries.</li>
<li><b>Work in progress:</b> release jobs only when their material and machine time are ready, so fewer jobs sit partly built.</li>
<li><b>Finished goods:</b> ship complete orders sooner, and stop building stock for forecasts that rarely arrive.</li>
</ul>
{f.figure(fig_split(), f"Fraser Precision's inventory days by stage, now and at the {F['dio_t']}-day target.")}
<p>Raw material is Fraser Precision's largest block, so it is the first target. Setting reorder points from measured supplier lead times, as described in {live('ss_mfr', 'Safety Stock for Manufacturers')}, removes most of the "just in case" steel. WIP falls when jobs are released to the floor only when their material and machine time are ready; partly built jobs waiting for a missing part are both inventory and lost capacity. Our {live('oee_pay', 'OEE series')} covers the capacity side of that problem.</p>

<h2>The distributor: fewer items, better counts</h2>
<p>A distributor has no WIP, so its inventory problem is about range and quantity: too many items, too much of the slow ones, and safety stock set by habit rather than data.</p>
{T_PLEV}

<h2>What the targets are worth</h2>
[[M:\\text{{Cash released}} = (\\text{{DIO}}_{{\\text{{now}}}} - \\text{{DIO}}_{{\\text{{target}}}}) \\times \\frac{{\\text{{COGS}}}}{{365}}]]
{T_RESULT}
<p>Inventory improvements pay twice: once when the cash is released, and every year after through the lower carrying cost. Fraser Precision releases about {K(F['rel_dio'])} and saves about {K(F['carry_save'])} a year. Pacific Harbour releases about {K(P['rel_dio'])} and saves about {K(P['carry_save'])} a year. For a business that is paying for warehouse space, the carrying saving can also delay the need for a bigger building, as our {live('layout_cash', 'From Layout to Cash')} post shows. Treat the carrying saving as an upper limit: storage and handling costs fall only when space or labour is actually released. Counting only the cost of funds and obsolescence (16%), the saving is about {K(F['rel_dio']*0.16)} a year for Fraser Precision and {K(P['rel_dio']*0.16)} for Pacific Harbour.</p>
{callout('Do not cut stock blindly', '<p>Lower inventory is only good if service holds. Cutting safety stock across the board, or chasing a turns target at year-end, leads to stockouts, expediting and lost sales that cost more than the carrying cost saved. Set targets item by item, starting with the slow movers and the items with the most excess cover.</p>', 'warn')}
{callout('Key idea', '<p>DIO and turnover are two views of the same cash. The first turns are worth the most, and every day removed pays twice: cash released once, carrying cost saved every year.</p>')}

{CALC}

<h2>Key takeaways</h2>
<ul>
<li>DIO = inventory ÷ COGS × 365 = 365 ÷ turns. Always measure inventory against COGS, not revenue.</li>
<li>GMROI combines margin and turns, and is the better guide for a distributor's range decisions.</li>
<li>Carrying cost covers far more than interest: space, handling, insurance and obsolescence. This series uses 25% a year as a planning assumption; build your own figure from your costs.</li>
<li>Manufacturers should split inventory into raw material, WIP and finished goods, each with its own owner.</li>
<li>Fraser Precision's move from {F['dio']} to {F['dio_t']} days releases about {K(F['rel_dio'])}; Pacific Harbour's move from {P['dio']} to {P['dio_t']} days releases about {K(P['rel_dio'])}.</li>
</ul>
<p><b>Next:</b> {plink(4, 'Part 4, Payable days (DPO)')} looks at the one balance that funds the business instead of tying up its cash: supplier credit.</p>
"""

SCRIPT = f"""
const presets={{mfr:{{cogs:6.5,gm:35,dio:{F['dio']},tgt:{F['dio_t']},cr:{carry}}},dist:{{cogs:15,gm:25,dio:{P['dio']},tgt:{P['dio_t']},cr:{carry}}}}};
function update(){{const cogs=val('cogs')*1e6,G=val('gm')/100,rev=cogs/(1-G),gp=rev-cogs,d=val('dio'),t=val('tgt');
 const inv=cogs/365*d,invt=cogs/365*t;
 put('o_t',(365/d).toFixed(1)+' → '+(365/t).toFixed(1));put('o_inv',fmt.money(inv)+' → '+fmt.money(invt));
 const rel=inv-invt;put('o_rel',fmt.money(rel),rel>0?'good':(rel<0?'bad':''));put('o_cs',fmt.money(rel*val('cr')/100),rel<0?'bad':'');
 put('o_g',(gp/inv).toFixed(2)+' → '+(gp/invt).toFixed(2));}}
wireCalc(update,presets);
"""
