from model import MFR as F, DIST as P, M, K, D, DAYS, COST_OF_FUNDS, DISC, ear
from wccommon import Fig, callout, slider, calc, kpi, plink, live, svg_open, txt, rect, line, C

TITLE = 'Payable Days (DPO): Using Supplier Credit Without Burning Your Suppliers'
SLUG = 'payable-days-dpo-for-smes'
SUB = ('Supplier credit is the one working capital balance that funds the business. '
       'Here is how to measure payable days, how to lengthen them fairly, and when an early-payment discount beats holding the cash.')
DESC = ('How to calculate days payable outstanding (DPO), why to pay on the due date rather than early, how to '
        'negotiate terms, and how to decide whether to take an early-payment discount such as 2/10 net 30. Includes a calculator.')
READ = 8

f = Fig()
cof = int(COST_OF_FUNDS * 100)
credit_purch = 5.85e6
dpo_purch = F['ap'] / credit_purch * DAYS
dpo_cut = DISC['extra_cash'] / P['cogs_day']
TERMS = [('1/10 net 30', .01, 10, 30), ('2/10 net 30', .02, 10, 30), ('2/10 net 45', .02, 10, 45),
         ('2/10 net 60', .02, 10, 60), ('1/15 net 45', .01, 15, 45)]


def fig_ear():
    w, h = 760, 320
    s = svg_open(w, h, 'Annualized cost of skipping an early-payment discount')
    x0, y0, pw, ph = 80, 260, 600, 210
    nmin, nmax, rmax = 20, 90, 0.80
    X = lambda n: x0 + (n - nmin) / (nmax - nmin) * pw
    Y = lambda r: y0 - r / rmax * ph
    for r in [0, .1, .2, .3, .4, .5, .6, .7, .8]:
        s += line(x0, Y(r), x0 + pw, Y(r), C['light'])
        s += txt(x0 - 8, Y(r) + 4, f"{int(r*100)}%", 11.5, C['mute'], 'end')
    for n in range(nmin, nmax + 1, 10):
        s += line(X(n), y0, X(n), y0 + 5, C['grey'])
        s += txt(X(n), y0 + 19, str(n), 11.5, C['mute'], 'middle')
    for d, col, lab in [(.02, C['navy'], '2% discount within 10 days'), (.01, C['teal'], '1% discount within 10 days')]:
        pts = ' '.join(f"{X(n):.1f},{Y(min(ear(d,10,n),rmax)):.1f}" for n in [nmin + i * 0.5 for i in range((nmax - nmin) * 2 + 1)] if ear(d, 10, n) <= rmax)
        s += f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.4"/>'
    s += line(x0, Y(COST_OF_FUNDS), x0 + pw, Y(COST_OF_FUNDS), C['red'], 2, '6 4')
    s += txt(x0 + 8, Y(COST_OF_FUNDS) - 7, f'Your cost of funds ({cof}%)', 12, C['red'], 'start', '700')
    pt = (X(30), Y(DISC['ear']))
    s += f'<circle cx="{pt[0]:.1f}" cy="{pt[1]:.1f}" r="6" fill="{C["navy"]}"/>'
    s += txt(pt[0] + 12, pt[1] - 12, f"2/10 net 30 = {DISC['ear']*100:.1f}% a year", 12.5, C['navy'], 'start', '700')
    s += txt(x0 + pw / 2, y0 + 42, 'Net payment days (N)', 13, C['ink'], 'middle', '600')
    s += f'<text transform="translate(22,{y0-ph/2}) rotate(-90)" font-size="13" text-anchor="middle" fill="{C["ink"]}" font-weight="600">Annual cost of skipping</text>'
    s += rect(430, 22, 22, 3, C['navy']) + txt(458, 28, '2% within 10 days', 12)
    s += rect(580, 22, 22, 3, C['teal']) + txt(608, 28, '1% within 10 days', 12)
    return s + '</svg>'


T_BASE = f.table(
    ['Measure', F['short'], P['short']],
    [['Trade payables', M(F['ap']), M(P['ap'])],
     ['Cost of goods sold', M(F['cogs']), M(P['cogs'])],
     ['Payable days (DPO, COGS basis)', f"{F['dpo']} days", f"{P['dpo']} days"],
     ['Typical supplier terms', 'Net 30 to net 60', 'Net 30 to net 60'],
     ['Value of one day of payables', K(F['cogs_day']), K(P['cogs_day'])]],
    'Payable days for the two companies at year-end.')

T_RESULT = f.table(
    ['Result of the payables changes', F['short'], P['short']],
    [['Payable days', f"{F['dpo']} → {F['dpo_t']} days", f"{P['dpo']} → {P['dpo_t']} days"],
     ['Trade payables', f"{M(F['ap'])} → {M(F['ap_t'])}", f"{M(P['ap'])} → {M(P['ap_t'])}"],
     ('b', ['Cash retained (one time)', K(F['rel_dpo']), K(P['rel_dpo'])]),
     [f'Annual interest saved at {cof}%', K(F['int_dpo']), K(P['int_dpo'])]],
    'What the payables targets are worth: paying on the due date plus the negotiated terms. Neither company pays any supplier later than agreed.')

T_EAR = f.table(
    ['Terms', 'Discount', 'Discount days', 'Net days', 'Annual cost', 'Take it?'],
    [[t, f"{d*100:.0f}%", Dd, N, f"{ear(d,Dd,N)*100:.1f}%", 'Yes' if ear(d, Dd, N) > COST_OF_FUNDS else 'No'] for t, d, Dd, N in TERMS],
    f'The annualized cost of not taking common early-payment discounts, tested against an {cof}% cost of funds. Every one of these beats it.',
    num_cols=[1, 2, 3, 4])

T_DISC = f.table(
    ['Pacific Harbour: take 2/10 net 30 on eligible suppliers?', 'Amount'],
    [['Purchases from suppliers offering 2/10 net 30 (40% of COGS)', M(DISC['purch'])],
     ['Discount earned each year (2%)', K(DISC['saving'])],
     ['Extra cash needed to pay 20 days earlier', K(DISC['extra_cash'])],
     [f'Interest on that cash at {cof}%', K(DISC['funding_cost'])],
     ('b', ['Net gain each year', K(DISC['net'])]),
     ['Effect on payable days', f"about {dpo_cut:.0f} days shorter"]],
    "The discount decision for Pacific Harbour. Taking the discount lowers DPO, and it is still the right call.")

T_DO = f.table(
    ['Do', 'Do not'],
    [['Pay on the due date, in a weekly or twice-monthly payment run', 'Pay late without agreement; it damages trust and can trigger credit holds'],
     ['Negotiate longer terms openly, in return for volume, forecasts or reliability', 'Stretch small suppliers who depend on you; they often cannot absorb it'],
     ['Take early-payment discounts whose annual rate beats your cost of funds', 'Pay early by habit, on receipt of the invoice, without a discount'],
     ['Consolidate purchases with fewer suppliers to earn better terms', 'Ignore late-payment fees and interest charges written into supplier terms'],
     ['Ask key suppliers about consignment stock or vendor-managed inventory', 'Count a short-term stretch at year-end as a real improvement']],
    'Using supplier credit fairly.', num_cols=[], cls='prose')

CALC = calc(
    'Calculator: payable days and the early-payment discount',
    'The top three sliders value a change in payable days. The rest test an early-payment discount against your cost of funds.',
    slider('cogs', 'Annual cost of goods sold', 0.5, 40, 0.5, 6.5, fmt='m') +
    slider('dpo', 'Current payable days (DPO)', 5, 120, 1, 45, fmt='days') +
    slider('tgt', 'Target payable days', 5, 120, 1, 50, fmt='days') +
    slider('d', 'Discount offered', 0.5, 5, 0.5, 2, fmt='pct1') +
    slider('dd', 'Discount if paid within', 0, 30, 1, 10, fmt='days') +
    slider('nn', 'Otherwise due in', 15, 120, 1, 30, fmt='days') +
    slider('elig', 'Share of purchases offered this discount', 0, 100, 5, 0, fmt='pct') +
    slider('cof', 'Your cost of funds', 2, 15, 0.5, cof, fmt='pct1'),
    kpi('o_rel', 'Cash retained by the DPO target', 'one time') +
    kpi('o_ear', 'Annual cost of skipping the discount') + kpi('o_v', 'Verdict') +
    kpi('o_net', 'Net gain each year from taking it') + kpi('o_cut', 'Effect on payable days'))

BODY = f"""
<p class="lead">Receivables and inventory tie up cash. Payables do the opposite: every day you take to pay a supplier, within the terms you agreed, is a day the supplier funds your business at no explicit interest, unless you give up an early-payment discount to get it. Used well, supplier credit is often the cheapest finance an SME has. Used badly, it damages the relationships the business depends on.</p>
<p>{plink(3, 'Part 3')} covered inventory. This part looks at the third lever: payable days, also called days payable outstanding (DPO).</p>

<h2>Measuring payable days</h2>
[[M:\\text{{DPO}} = \\frac{{\\text{{Trade payables}}}}{{\\text{{COGS}}}} \\times 365]]
<p>Fraser Precision owes suppliers {M(F['ap'])} against {M(F['cogs'])} of cost of goods sold, so it pays in {F['dpo']} days on average. Pacific Harbour owes {M(P['ap'])} against {M(P['cogs'])}, so {P['dpo']} days.</p>
{T_BASE}
{callout('COGS or purchases?', f"<p>This series measures DPO against COGS so that it can be added to DIO in the cash conversion cycle (Part 5). For a manufacturer, though, COGS includes wages and overheads that are never bought on credit. Measured against credit purchases only, DPO shows more accurately how fast you actually pay suppliers. If about {M(credit_purch,1)} of Fraser Precision's COGS is bought on credit, its purchases-based DPO is about {dpo_purch:.0f} days rather than {F['dpo']}. At the 50-day target it would be about {F['ap_t']/credit_purch*365:.0f} days, still within net 60. Either basis is fine, as long as you use the same one every month, and the purchases-based figure must always stay within your agreed terms.</p>", 'note')}

<h2>The first step: stop paying early</h2>
<p>Many SMEs pay faster than they need to without realizing it. Invoices are paid as they arrive, or whenever someone has time, rather than on the due date. Others pay on fixed dates that bear no relation to the terms. A simple discipline fixes this: enter every invoice with its due date, and pay in a weekly or twice-monthly run that releases only what is due before the next run.</p>
<p>This costs suppliers nothing they did not agree to, and it is often worth several days of DPO on its own. In both example companies, it is the first change made.</p>

<h2>The second step: negotiate terms, openly</h2>
<p>Longer terms are a commercial request like any other, and they are easiest to win when you offer something in return: a volume commitment, a rolling forecast that helps the supplier plan, consolidation of spend from several suppliers into one, or simply a record of always paying on time. Fraser Precision agreed net 60 with its two largest steel suppliers; Pacific Harbour agreed net 60 with three of its main product lines.</p>
{T_RESULT}
{callout('Stretching is not the same as negotiating', '<p>Paying beyond the agreed terms without asking is a loan the supplier never agreed to make. It invites late-payment charges, credit holds and price increases, and it tends to land hardest on small suppliers, who may be SMEs with their own cash problems. The improvement then reverses as soon as the supplier pushes back. Count only days you have agreed. Businesses working on construction projects should also check the prompt-payment rules that apply in their province and contract.</p>', 'warn')}

<h2>When an early-payment discount beats holding the cash</h2>
<p>Some suppliers offer a discount for paying early. "2/10 net 30" means: take 2% off if you pay within 10 days; otherwise pay the full amount in 30. Skipping the discount means paying 2% more for the use of the money for 20 extra days. Expressed as a simple annual rate:</p>
[[M:\\text{{Annual cost of skipping}} = \\frac{{d}}{{1-d}} \\times \\frac{{365}}{{N - D}}]]
<p class="where">where [[m:d]] is the discount, [[m:D]] the discount period in days and [[m:N]] the net payment period in days.</p>
[[M:\\frac{{0.02}}{{0.98}} \\times \\frac{{365}}{{30 - 10}} = {DISC['ear']*100:.1f}\\%\\ \\text{{a year (simple rate)}}]]
<p>That is far more than an operating line of credit costs. If you have the cash, or room on the line, taking a 2/10 net 30 discount is one of the best returns available to an SME. The decision rule is simple: take the discount when its annual rate is higher than your cost of funds.</p>
{T_EAR}
{f.figure(fig_ear(), 'The annual cost of skipping an early-payment discount falls as the net period gets longer. A 2% discount stays above an 8% cost of funds across this whole range; a 1% discount drops below it once net terms pass about 56 days.')}

<h3>The distributor's decision</h3>
<p>Suppliers making up about 40% of Pacific Harbour's purchases offer 2/10 net 30. Taking the discount on all of them earns {K(DISC['saving'])} a year. Paying 20 days sooner on {M(DISC['purch'],1)} of purchases needs about {K(DISC['extra_cash'])} of extra cash, which costs {K(DISC['funding_cost'])} a year at {cof}%.</p>
{T_DISC}
<p>Taking the discount shortens Pacific Harbour's payable days by about {dpo_cut:.0f} days, which looks worse on a working capital report. It is still worth about {K(DISC['net'])} a year to the business. This is why DPO should never be a target on its own: the goal is the most cash and profit, not the longest payables. The scenario in {plink(5, 'Part 5')} leaves the discount out so the three levers can be compared cleanly; in practice Pacific Harbour should take it if its line of credit has room.</p>
{callout('Key idea', '<p>Pay on the due date, negotiate longer terms openly, and take any early-payment discount whose annual rate beats your cost of funds. Never stretch suppliers beyond what was agreed.</p>')}
{T_DO}

{CALC}

<h2>Key takeaways</h2>
<ul>
<li>DPO = trade payables ÷ COGS × 365. Manufacturers can also measure it against credit purchases for a truer picture.</li>
<li>Paying on the due date instead of on receipt is the quickest and fairest way to add payable days.</li>
<li>Longer terms should be negotiated, with something offered in return, never taken by paying late.</li>
<li>Skipping a 2/10 net 30 discount costs about {DISC['ear']*100:.0f}% a year. Take discounts whose annual rate beats your cost of funds, even though DPO falls.</li>
<li>Fraser Precision's move from {F['dpo']} to {F['dpo_t']} days keeps about {K(F['rel_dpo'])} in the business; Pacific Harbour's move from {P['dpo']} to {P['dpo_t']} days keeps about {K(P['rel_dpo'])}.</li>
</ul>
<p><b>Next:</b> {plink(5, 'Part 5, The cash conversion cycle')} puts receivables, inventory and payables together and builds a 90-day plan.</p>
"""

SCRIPT = f"""
const presets={{mfr:{{cogs:6.5,dpo:{F['dpo']},tgt:{F['dpo_t']},d:2,dd:10,nn:30,elig:0,cof:{cof}}},dist:{{cogs:15,dpo:{P['dpo']},tgt:{P['dpo_t']},d:2,dd:10,nn:30,elig:40,cof:{cof}}}}};
function update(){{const cogs=val('cogs')*1e6,day=cogs/365;
 const rel=(val('tgt')-val('dpo'))*day;put('o_rel',fmt.money(rel),rel>0?'good':(rel<0?'bad':''));
 const d=val('d')/100,D=val('dd'),N=val('nn'),c=val('cof')/100;
 if(N<=D){{put('o_ear','–','');put('o_v','Net period must be longer than the discount period','');put('o_net','–','');put('o_cut','–','');return}}
 const e=d/(1-d)*365/(N-D);put('o_ear',fmt.pct(e));
 put('o_v',e>c?'Take the discount':'Keep the cash',e>c?'good':'bad');
 const pur=cogs*val('elig')/100;const net=pur*d-pur/365*(N-D)*c;put('o_net',pur>0?fmt.money(net):'–',pur>0?(net>0?'good':'bad'):'');
 put('o_cut',pur>0?fmt.days(pur/365*(N-D)/day)+' shorter':'–');}}
wireCalc(update,presets);
"""
