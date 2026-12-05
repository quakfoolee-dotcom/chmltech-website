from pmodel import FRASER as F, PACIFIC as P, M, K, P as PC
from pfcommon import Fig, callout, slider, calc, kpi, plink, live, svg_open, txt, rect, line, C

TITLE = 'Revenue Quality: Why What Is Inside the Top Line Matters More Than Its Size'
SLUG = 'revenue-quality-for-smes'
SUB = ('Two companies can report the same growth with very different risk. Real growth, gross profit per employee, '
       'customer concentration and repeat revenue show how much the top line can be trusted.')
DESC = ('How to judge revenue quality in an SME: real growth after price increases, revenue and gross profit per employee, '
        'customer concentration and repeat revenue. Worked example and calculator.')
READ = 7

f = Fig()


def loss_if_top_leaves(c):
    lost_rev = c['cust']['top1'] * c['rev']
    lost_cm = lost_rev * c['cm_pct']
    return lost_rev, lost_cm, c['ebitda'] - lost_cm


FL = loss_if_top_leaves(F)
PL = loss_if_top_leaves(P)


def fig_per_emp():
    w, h = 760, 290
    s = svg_open(w, h, 'Revenue and gross profit per employee for both companies')
    x0, y0, ph = 90, 240, 190
    maxv = 900e3
    Y = lambda v: y0 - v / maxv * ph
    for v in range(0, 900001, 150000):
        s += line(x0, Y(v), 720, Y(v), C['light'])
        s += txt(x0 - 8, Y(v) + 4, f"${v//1000}k", 11, C['mute'], 'end')
    for gi, (c, gx) in enumerate([(F, x0 + 60), (P, x0 + 360)]):
        for j, (lab, v, col) in enumerate([('Revenue', c['rev_emp'], C['blue']), ('Gross profit', c['gp_emp'], C['teal'])]):
            bx = gx + j * 110
            s += rect(bx, Y(v), 80, y0 - Y(v), col, rx=0)
            s += txt(bx + 40, Y(v) - 7, K(v), 12.5, C['ink'], 'middle', '700')
            s += txt(bx + 40, y0 + 17, lab, 12, C['ink'], 'middle', '600')
        s += txt(gx + 95, y0 + 38, f"{c['short']} ({c['staff']} staff)", 13, C['navy'], 'middle', '700')
    return s + '</svg>'


def fig_top_leaves():
    w, h = 760, 260
    s = svg_open(w, h, 'EBITDA before and after losing the largest customer')
    scale = 220 / 1.0e6
    zero = 380
    s += line(zero, 20, zero, 210, C['grey'])
    s += txt(zero, 228, '$0', 11, C['mute'], 'middle')
    for v in (-0.5e6, 0.5e6, 1.0e6):
        s += line(zero + v * scale, 206, zero + v * scale, 212, C['grey'])
        s += txt(zero + v * scale, 228, ('−' if v < 0 else '') + f"${abs(v)/1e6:.1f}M", 11, C['mute'], 'middle')
    rows = [(F, FL, 30), (P, PL, 120)]
    for c, (lr, lc, after), y in rows:
        s += txt(20, y + 30, c['short'], 13.5, weight='700')
        s += txt(20, y + 48, f"top customer = {c['cust']['top1']*100:.0f}% of revenue", 12, C['mute'])
        for k, (lab, v, col) in enumerate([('Now', c['ebitda'], C['navy']), ('Without the top customer', after, C['red'] if after < 0 else C['amber'])]):
            yy = y + k * 34
            x = zero if v >= 0 else zero + v * scale
            s += rect(x, yy + 6, abs(v) * scale, 24, col, rx=0)
            if v >= 0:
                s += txt(zero + v * scale + 8, yy + 23, f"{lab}: {K(v)}", 12, C['ink'], 'start', '600')
            else:
                s += txt(zero + 8, yy + 23, f"{lab}: {K(v)}", 12, C['ink'], 'start', '600')
    return s + '</svg>'


T_BASE = f.table(
    ['Revenue measure', F['short'], P['short']],
    [['Revenue last year', M(F['rev_py']), M(P['rev_py'])],
     ['Revenue this year', M(F['rev']), M(P['rev'])],
     ['Reported growth', PC(F['growth']), PC(P['growth'])],
     ['Average price increase in the year', PC(F['price_growth']), PC(P['price_growth'])],
     ('b', ['Real (volume) growth', PC(F['real_growth']), PC(P['real_growth'])]),
     ['Staff', F['staff'], P['staff']],
     ['Revenue per employee', K(F['rev_emp']), K(P['rev_emp'])],
     ['Gross profit per employee', K(F['gp_emp']), K(P['gp_emp'])]],
    'Growth and productivity measures for the two example companies.')

T_CONC = f.table(
    ['Customer measure', F['short'], P['short']],
    [['Active customers in the year', f"{F['cust']['customers']}", f"{P['cust']['customers']:,}"],
     ['Largest customer, share of revenue', PC(F['cust']['top1'], 0), PC(P['cust']['top1'], 0)],
     ['Largest 5 customers (Fraser) / 10 customers (Pacific)', PC(F['cust']['top5'], 0), PC(P['cust']['top10'], 0)],
     ['Revenue from customers who also bought last year', PC(F['cust']['repeat'], 0), PC(P['cust']['repeat'], 0)],
     ['Revenue lost if the largest customer leaves', M(FL[0]), M(PL[0])],
     ['Contribution lost (revenue × contribution margin)', M(FL[1]), K(PL[1])],
     ('b', ['EBITDA after losing the largest customer', K(FL[2]), K(PL[2])])],
    'Customer concentration and what it would cost to lose the largest customer, before any cost cuts. Uses the company-average contribution margin; the real figure depends on what that customer buys.')

T_SCORE = f.table(
    ['Measure', 'How to calculate', 'What to watch'],
    [['Real growth', '(1 + reported growth) ÷ (1 + average price increase) − 1', 'Growth that is mostly price, or real growth that is falling'],
     ['Gross profit per employee', 'Gross profit ÷ full-time equivalent staff', 'A falling trend while revenue rises'],
     ['Largest customer share', 'Largest customer revenue ÷ total revenue', 'One customer whose loss would wipe out EBITDA'],
     ['Top-5 or top-10 share', 'Revenue of the largest 5 or 10 customers ÷ total revenue', 'Rising concentration year on year'],
     ['Repeat revenue share', 'Revenue from customers who also bought last year ÷ total revenue', 'A business that must win most of its sales again every year'],
     ['Quote win rate (job shops)', 'Quotes won ÷ quotes issued, by value', 'Win rate rising only because prices are too low']],
    'A six-line revenue quality scorecard. Review it once a quarter.', num_cols=[], cls='prose')

CALC = calc(
    'Calculator: how good is your revenue?',
    'Enter your revenue, growth, price increases and largest customer. The calculator shows real growth and what losing that customer would do to EBITDA.',
    slider('rev', 'Annual revenue', 1, 50, 0.5, 10, fmt='m') +
    slider('gr', 'Reported revenue growth', -20, 40, 0.1, 6.4, fmt='pct1') +
    slider('pr', 'Average price increase', 0, 15, 0.1, 1, fmt='pct1') +
    slider('tc', 'Largest customer, share of revenue', 0, 60, 1, 22, fmt='pct') +
    slider('cm', 'Contribution margin (see Part 5)', 5, 80, 1, 58, fmt='pct') +
    slider('eb', 'EBITDA this year', 0, 5, 0.05, 0.8, fmt='m2'),
    kpi('o_real', 'Real (volume) growth') + kpi('o_lost', 'Revenue at risk with the largest customer') +
    kpi('o_cm', 'Contribution lost if that customer leaves') + kpi('o_after', 'EBITDA after the loss', 'before any cost cuts'))

BODY = f"""
<p class="lead">Owners, lenders and buyers all look at revenue first. But a dollar of revenue from a loyal customer who buys every month is worth more than a dollar from a one-off job that may never repeat, and growth that comes only from price increases is not the same as selling more. <b>Revenue quality</b> is the set of checks that tells you how far the top line can be trusted.</p>
<p>This is Part 1 of a five-part series on profitability for small and medium-sized businesses. It uses the same two example companies as our {live('wc1', 'Working capital series')}, so the numbers connect. Parts 2 to 5 work down the income statement: gross margin, operating costs, EBITDA and contribution margin.</p>

<h2>The two companies</h2>
<p><b>{F['name']}</b> is a Vancouver make-to-order steel fabricator with {F['staff']} staff and {M(F['rev'],0)} of revenue. <b>{P['name']}</b> is a Vancouver distributor of industrial maintenance, repair and operations (MRO) supplies with {P['staff']} staff and {M(P['rev'],0)} of revenue. Both grew last year, both are profitable, and on the surface both look healthy.</p>
{T_BASE}

<h2>Real growth: strip out the price increases</h2>
<p>Reported growth mixes two things: selling more, and charging more for the same thing. Separating them shows whether the business is actually winning customers and volume.</p>
[[M:\\text{{Real growth}} = \\frac{{1 + \\text{{reported growth}}}}{{1 + \\text{{average price increase}}}} - 1]]
<p>Fraser Precision grew {PC(F['growth'])}, of which about 1 point came from price, so its real growth was about {PC(F['real_growth'])}. Pacific Harbour grew {PC(P['growth'])}, but it raised prices by about {PC(P['price_growth'])}, so its real growth was about {PC(P['real_growth'])}. Pacific Harbour's headline looks better; in volume terms, the two companies grew at almost the same rate.</p>
{callout('Where to get the price figure', '<p>A distributor can measure price change directly from its price lists or from the same items sold in both years. A job shop has no catalogue, so use the change in quoted rates (for example, price per tonne or per shop hour) on comparable jobs. A rough figure is far better than none.</p>', 'note')}

<h2>Revenue per employee is not comparable; gross profit per employee is</h2>
<p>Revenue per employee is a popular productivity measure, but it rewards businesses that resell expensive goods. Pacific Harbour brings in {K(P['rev_emp'])} per employee against Fraser Precision's {K(F['rev_emp'])}, mostly because it passes {PC(1-P['gm'],0)} of every sales dollar straight through to its suppliers.</p>
<p>Gross profit per employee removes the purchased content and shows the value the team itself adds. It is the better measure for comparing years, sites or very different businesses.</p>
{f.figure(fig_per_emp(), f"Revenue per employee makes the distributor look three times as productive as the manufacturer. Gross profit per employee narrows the gap to about 2.3 times: {K(P['gp_emp'])} against {K(F['gp_emp'])}.")}

<h2>Customer concentration: how much rests on one relationship</h2>
<p>The single biggest revenue quality question for many SMEs is how much depends on a few customers. Fraser Precision has about {F['cust']['customers']} active customers, but its largest one accounts for {PC(F['cust']['top1'],0)} of revenue and its top five for {PC(F['cust']['top5'],0)}. Pacific Harbour sells to about {P['cust']['customers']:,} accounts; its largest is {PC(P['cust']['top1'],0)} of revenue.</p>
<p>The right way to size the risk is not the revenue at stake but the <b>contribution</b> at stake: the revenue lost minus the variable costs that would go with it. Part 5 covers contribution margin in detail. Fraser Precision keeps {PC(F['cm_pct'],0)} of each sales dollar after variable costs, so losing its largest customer would remove about {M(FL[1])} of contribution, more than its whole EBITDA of {K(F['ebitda'])}. This uses the company-average margin; a customer who buys mostly low-margin work would cost less, one who buys high-margin work more.</p>
{T_CONC}
{f.figure(fig_top_leaves(), f"EBITDA now and after losing the largest customer, before any cost cuts. Fraser Precision would swing to an EBITDA loss of about {K(-FL[2])}; Pacific Harbour would keep most of its profit.")}
<p>That does not mean Fraser Precision should turn away its biggest customer. It means the relationship deserves the attention of a key account, with a contract or blanket order where possible, a clear view of the customer's own plans, and a sales plan to grow the next five customers so that no single loss can sink the year. Lenders and buyers will ask the same question about any customer large enough to change the year's result.</p>

<h2>Repeat revenue versus one-off sales</h2>
<p>Revenue that repeats is easier to plan for, cheaper to win and more valuable to a buyer. About {PC(P['cust']['repeat'],0)} of Pacific Harbour's revenue comes from customers who also bought last year, most of them contract accounts that reorder every week. Only about {PC(F['cust']['repeat'],0)} of Fraser Precision's comes from repeat customers, mainly through programs and blanket orders; the rest must be won job by job, through quotes it wins about {PC(F['cust']['win'],0)} of the time.</p>
<p>For a job shop, two practical moves raise repeat revenue: turning frequent one-off buyers into blanket orders or annual agreements, and tracking the quote win rate by customer and job type, so the sales team spends its time where it wins. Our {live('q2c', 'quote-to-cash series')} covers the quoting process itself.</p>

<h2>A revenue quality scorecard</h2>
{T_SCORE}
{callout('Key idea', '<p>Judge revenue by what is inside it, not by its size: real growth, gross profit per employee, concentration measured in contribution, and the share that repeats. Two companies with the same top line can carry very different risk.</p>')}

{CALC}

<h2>Key takeaways</h2>
<ul>
<li>Separate real growth from price: Fraser Precision's {PC(F['growth'])} is about {PC(F['real_growth'])} in volume; Pacific Harbour's {PC(P['growth'])} is about {PC(P['real_growth'])}.</li>
<li>Use gross profit per employee, not revenue per employee, to compare productivity across years or business models.</li>
<li>Size customer concentration in contribution, not revenue. Losing its largest customer would turn Fraser Precision's {K(F['ebitda'])} EBITDA into an EBITDA loss of about {K(-FL[2])}.</li>
<li>Repeat revenue is worth more than one-off revenue; job shops can build it with blanket orders and annual agreements.</li>
<li>Review a short revenue quality scorecard every quarter.</li>
</ul>
<p><b>Next:</b> {plink(2, 'Part 2, Gross margin and the margin bridge')} looks at what each sales dollar keeps after the cost of making or buying what was sold.</p>
"""

SCRIPT = f"""
const presets={{mfr:{{rev:10,gr:6.4,pr:1,tc:22,cm:58,eb:0.8}},dist:{{rev:20,gr:8.1,pr:2.5,tc:6,cm:20,eb:1.0}}}};
function update(){{const R=val('rev')*1e6;const g=val('gr')/100,p=val('pr')/100;
 const real=(1+g)/(1+p)-1;put('o_real',fmt.pct(real),real<0?'bad':'');
 const lost=R*val('tc')/100;put('o_lost',fmt.money(lost));const lc=lost*val('cm')/100;put('o_cm',fmt.money(lc));
 const after=val('eb')*1e6-lc;put('o_after',fmt.money(after),after<0?'bad':'good');}}
wireCalc(update,presets);
"""
