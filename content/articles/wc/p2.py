from model import MFR as F, DIST as P, M, K, D, DAYS, COST_OF_FUNDS, MFR_AGING
from wccommon import Fig, callout, slider, calc, kpi, plink, live, svg_open, txt, rect, line, C

TITLE = 'Receivable Days (DSO): How to Measure It and Get Paid Faster'
SLUG = 'receivable-days-dso-for-smes'
SUB = ('Days sales outstanding is usually the biggest working capital lever an SME has. '
       'Measure it properly, find out where the days go, and put a dollar figure on each day you remove.')
DESC = ('How to calculate days sales outstanding (DSO), best possible DSO and average days delinquent, read a '
        'receivables aging, and cut DSO with a worked example for a manufacturer and a distributor. Includes a calculator.')
READ = 9

f = Fig()
cof = int(COST_OF_FUNDS * 100)

# Fraser aging
aging = [(lab, sh, sh * F['ar']) for lab, sh in MFR_AGING]
not_due = MFR_AGING[0][1]
bpdso = F['ar'] * not_due / F['rev_day']
add = F['dso'] - bpdso
over90 = aging[-1][2]

# Where Fraser's days go (illustrative build-up, sums to DSO) and target
BUILD = [('Agreed payment terms (net 30)', 30, 30),
         ('Invoices sent late or to the wrong contact (mail, no AP e-mail on file)', 6, 1),
         ('Disputes: missing PO numbers, wrong prices, short shipments', 10, 5),
         ('Slow payers and no follow-up routine', 14, 12)]
assert sum(b[1] for b in BUILD) == F['dso'] and sum(b[2] for b in BUILD) == F['dso_t']

PBUILD = [('Agreed payment terms (net 30)', 30, 30),
          ('Statements and invoices by mail, not e-mail or portal', 4, 1),
          ('Accounts over their credit limit still shipping', 7, 4),
          ('No reminder before the due date', 4, 3)]
assert sum(b[1] for b in PBUILD) == P['dso'] and sum(b[2] for b in PBUILD) == P['dso_t']


def fig_aging():
    w, h = 760, 280
    s = svg_open(w, h, "Fraser Precision receivables aging")
    x0, y0 = 250, 30
    maxv = 0.9e6
    bw = 440
    cols = [C['teal'], C['amber'], '#d98a3a', C['red'], '#8e2f22']
    for i, (lab, sh, v) in enumerate(aging):
        y = y0 + i * 44
        s += txt(x0 - 12, y + 19, lab, 13, anchor='end', weight='600')
        wv = v / maxv * bw
        s += rect(x0, y + 2, wv, 26, cols[i])
        s += txt(x0 + wv + 8, y + 20, f"{K(v)}  ({sh*100:.0f}%)", 12.5, weight='600')
    s += line(x0, y0 - 6, x0, y0 + 5 * 44, C['grey'])
    s += txt(x0, h - 12, f"Total receivables {M(F['ar'])} · terms net 30 · {(1-not_due)*100:.0f}% of the balance is past due", 12.5, C['mute'])
    return s + '</svg>'


def fig_build():
    """Stacked horizontal bars: where the days go, now vs target, for Fraser."""
    w, h = 760, 230
    s = svg_open(w, h, 'Where Fraser Precision receivable days go, now and target')
    x0, scale = 120, 9.0
    cols = [C['navy'], C['blue'], C['amber'], C['red']]
    for r, (lab, idx) in enumerate([('Now', 1), ('Target', 2)]):
        y = 40 + r * 70
        s += txt(x0 - 14, y + 22, lab, 14, anchor='end', weight='700')
        x = x0
        for i, b in enumerate(BUILD):
            wv = b[idx] * scale
            s += rect(x, y, wv, 34, cols[i], rx=0)
            if wv > 26:
                s += txt(x + wv / 2, y + 22, f"{b[idx]}", 12.5, C['ink'] if i == 2 else '#fff', 'middle', '700')

            x += wv
        s += txt(x + 10, y + 22, f"= {sum(b[idx] for b in BUILD)} days", 14, weight='700')
    # legend
    lx = [x0, x0 + 110, x0 + 330, x0 + 460]
    names = ['Terms', 'Late or mis-sent invoices', 'Disputes', 'Slow payers']
    for i in range(4):
        s += rect(lx[i], 190, 13, 13, cols[i]) + txt(lx[i] + 19, 201, names[i], 12.5)
    return s + '</svg>'


T_AGING = f.table(
    ['Aging bucket (net 30 terms)', 'Share of receivables', 'Amount'],
    [[lab, f"{sh*100:.0f}%", K(v)] for lab, sh, v in aging] + [('b', ['Total', '100%', M(F['ar'])])],
    "Fraser Precision's receivables aging at year-end.")

T_BUILD = f.table(
    ['Where the days go', 'Now', 'Target', 'What changes'],
    [[BUILD[0][0], BUILD[0][1], BUILD[0][2], 'Terms stay the same; customers are not asked to pay sooner'],
     [BUILD[1][0], BUILD[1][1], BUILD[1][2], 'E-mail every invoice to the customer\'s accounts payable inbox the day it is raised'],
     [BUILD[2][0], BUILD[2][1], BUILD[2][2], 'PO number, price and quantity checked before the invoice goes out'],
     [BUILD[3][0], BUILD[3][1], BUILD[3][2], 'Weekly collection calls on anything 7 days past due'],
     ('b', ['Receivable days (DSO)', F['dso'], F['dso_t'], f"{F['dso']-F['dso_t']} days shorter"])],
    "An illustrative build-up of Fraser Precision's 60 days, and the target after the changes. The split comes from tracing a sample of invoices; yours will differ.",
    num_cols=[1, 2])

T_PBUILD = f.table(
    ['Where the days go', 'Now', 'Target', 'What changes'],
    [[PBUILD[0][0], PBUILD[0][1], PBUILD[0][2], 'No change to terms'],
     [PBUILD[1][0], PBUILD[1][1], PBUILD[1][2], 'E-invoicing and a customer portal'],
     [PBUILD[2][0], PBUILD[2][1], PBUILD[2][2], 'Automatic credit hold when an account is over limit or 30 days past due'],
     [PBUILD[3][0], PBUILD[3][1], PBUILD[3][2], 'Automated e-mail reminder 5 days before the due date'],
     ('b', ['Receivable days (DSO)', P['dso'], P['dso_t'], f"{P['dso']-P['dso_t']} days shorter"])],
    "Pacific Harbour's build-up. Most of its customers are trade accounts buying weekly, so the issues are credit control and reminders rather than disputes.",
    num_cols=[1, 2])

T_CASH = f.table(
    ['Result of the DSO changes', F['short'], P['short']],
    [['Receivable days', f"{F['dso']} → {F['dso_t']} days", f"{P['dso']} → {P['dso_t']} days"],
     ['Value of one day of revenue', K(F['rev_day']), K(P['rev_day'])],
     ['Receivables balance', f"{M(F['ar'])} → {M(F['ar_t'])}", f"{M(P['ar'])} → {M(P['ar_t'])}"],
     ('b', ['Cash released (one time)', K(F['rel_dso']), K(P['rel_dso'])]),
     [f'Annual interest saved at {cof}% cost of funds', K(F['int_dso']), K(P['int_dso'])]],
    'What the DSO targets are worth to each company.')

T_ACTIONS = f.table(
    ['Stage', 'Action', 'Best fit'],
    [['Before the sale', 'Credit application and credit limit for every new account; terms written on the quote', 'Both'],
     ['Before the sale', 'Deposit or progress billing on large make-to-order jobs (for example 30% on order)', 'Manufacturer'],
     ['Invoicing', 'Invoice the same day the goods ship or the milestone is reached', 'Both'],
     ['Invoicing', 'Match PO number, price and quantity before sending; attach the proof of delivery', 'Both'],
     ['Invoicing', 'E-invoicing or a customer portal instead of mail', 'Both'],
     ['Collection', 'Reminder before the due date; call on day 7 past due; escalate on day 30', 'Both'],
     ['Collection', 'Automatic credit hold for accounts over limit or 30+ days past due', 'Distributor'],
     ['Payment', 'Accept electronic funds transfer (EFT) and make remittance easy; card payments for small accounts', 'Both']],
    'Practical actions that shorten receivable days, by stage of the order-to-cash process.', num_cols=[], cls='prose')

CALC = calc(
    'Calculator: what are your receivable days worth?',
    'Enter your revenue and DSO. Add the share of your receivables that is not yet due to split DSO into the part your terms explain and the part that is late.',
    slider('rev', 'Annual revenue', 1, 50, 0.5, 10, fmt='m') +
    slider('dso', 'Current receivable days (DSO)', 10, 120, 1, 60, fmt='days') +
    slider('tgt', 'Target receivable days', 10, 120, 1, 48, fmt='days') +
    slider('nd', 'Share of receivables not yet due', 10, 100, 1, 50, fmt='pct') +
    slider('cof', 'Cost of funds (your line of credit rate)', 2, 15, 0.5, cof, fmt='pct1'),
    kpi('o_day', 'Cash value of one day of DSO') + kpi('o_rel', 'Cash released by reaching the target', 'one time') +
    kpi('o_int', 'Interest saved each year') + kpi('o_bp', 'Best possible DSO', 'what your terms explain') +
    kpi('o_add', 'Average days delinquent', 'the late part you can work on'))

BODY = f"""
<p class="lead">For many SMEs, receivables are the largest working capital balance. They are also the easiest to shrink without hurting the business, because much of the delay is self-inflicted: invoices that go out late, invoices that are wrong, and no routine for chasing what is overdue.</p>
<p>{plink(1, 'Part 1')} introduced operating working capital and the two example companies. This part covers the first lever: receivable days, or days sales outstanding (DSO).</p>

<h2>What DSO measures</h2>
<p>DSO is the average number of days between issuing an invoice and receiving the money. It converts the receivables balance into days of sales:</p>
[[M:\\text{{DSO}} = \\frac{{\\text{{Trade receivables}}}}{{\\text{{Revenue for the period}}}} \\times \\text{{Days in the period}}]]
<p>Use credit sales if a large share of your sales is paid at the counter or by card on the day; cash sales never become receivables. For Fraser Precision, with {M(F['ar'])} of receivables and {M(F['revenue'],0)} of revenue:</p>
[[M:\\text{{DSO}} = \\frac{{{F['ar']/1e6:.3f}}}{{{F['revenue']/1e6:.1f}}} \\times 365 = {F['dso']}\\ \\text{{days}}]]
<p>Pacific Harbour's {M(P['ar'])} of receivables on {M(P['revenue'],0)} of revenue gives {P['dso']} days.</p>

<h3>Measuring it monthly</h3>
<p>An annual figure hides seasonality and reacts slowly. For monthly tracking, divide the month-end balance by the last 90 days of revenue and multiply by 90. A business that grows quickly or bills unevenly will get a more honest number this way than from annual revenue.</p>
{callout('Watch out for the growth effect', '<p>When sales are rising, an annual DSO looks worse than reality because the receivables reflect recent, higher sales while the denominator includes the older, lower months. When sales are falling, DSO looks better than it is. The 90-day version reduces both distortions.</p>', 'warn')}

<h2>Best possible DSO and average days delinquent</h2>
<p>DSO mixes two things: how long your terms allow, and how late customers actually pay. Separating them shows how much of the number you can work on. <b>Best possible DSO</b> is the DSO you would have if every customer paid exactly on the due date. It uses only the receivables that are not yet due:</p>
[[M:\\text{{Best possible DSO}} = \\frac{{\\text{{Receivables not yet due}}}}{{\\text{{Revenue}}}} \\times 365]]
[[M:\\text{{Average days delinquent}} = \\text{{DSO}} - \\text{{Best possible DSO}}]]
{T_AGING}
{f.figure(fig_aging(), f"Fraser Precision's receivables by age. Only half the balance is within terms; {K(over90)} is more than 90 days past due and at real risk of becoming a bad debt.")}
<p>Half of Fraser Precision's receivables are not yet due, so its best possible DSO is {bpdso:.0f} days, matching its net 30 terms. Its average days delinquent is {add:.0f} days. In other words, half of its 60 days lies beyond its terms, caused by invoices that arrive late or at the wrong desk, disputes and slow payers. That is the part to go after first, because fixing it does not need a single customer to agree to new terms.</p>

<h2>Where the days go</h2>
<p>A DSO figure tells you there is a problem; it does not tell you where. The quickest way to find out is to trace a sample of 30 to 50 paid invoices from shipment to cash, and note every delay. In manufacturing the delays usually sit in the quote-to-cash process: in shipping paperwork, in invoicing and in disputes. Our {live('q2c', 'quote-to-cash series')} follows a job through that process in detail.</p>
{T_BUILD}
{f.figure(fig_build(), "Fraser Precision's 60 receivable days broken into their causes, now and at the 48-day target. Only the delays beyond the terms change; the terms themselves do not. The thin sliver on the target bar is the 1 day of invoice delivery delay that remains.")}
<p>Notice that Fraser Precision reaches 48 days without asking any customer to pay faster than agreed. It e-mails every invoice to the right contact the day it is raised, sends invoices that match the purchase order, and calls customers as soon as an invoice is a week late. These are internal habits, so they are fully in the company's control.</p>
<p>Pacific Harbour's picture is different. Its customers are mostly trade accounts placing small, frequent orders, so disputes are rare. Its days are lost to mailed invoices, to accounts that keep buying past their credit limit, and to the lack of a reminder before the due date.</p>
{T_PBUILD}

<h2>What the days are worth</h2>
<p>Each day removed from DSO releases one day of revenue in cash. That cash is released once, but it stays released as long as the new habits hold, and it reduces the interest on the operating line every year:</p>
[[M:\\text{{Cash released}} = (\\text{{DSO}}_{{\\text{{now}}}} - \\text{{DSO}}_{{\\text{{target}}}}) \\times \\frac{{\\text{{Revenue}}}}{{365}}]]
{T_CASH}
<p>For Fraser Precision, 12 fewer days release about {K(F['rel_dso'])}. That is more than half the {K(F['growth_cash'])} that Part 1 showed it would need to grow 20%. Pacific Harbour removes fewer days but releases more cash, about {K(P['rel_dso'])}, because each of its receivable days is worth twice as much.</p>
{callout('A note on interest', f"<p>The interest saving uses an {cof}% cost of funds as a planning assumption. Use the rate on your own operating line. If the business has no debt, the released cash still has a value: it is money that can fund growth or equipment without borrowing.</p>", 'note')}

<h2>Actions that shorten DSO</h2>
{T_ACTIONS}
<p>Invoicing on the day of shipment matters as well, but the delay <em>before</em> an invoice is raised does not show up in the DSO formula. It appears as unbilled receivables or as finished goods inventory, depending on how your system records the sale. Either way it is cash waiting, so fix it alongside DSO.</p>
<p>Two cautions. First, offering customers a discount for early payment is an expensive way to cut DSO: a 2% discount for paying in 10 days instead of 30 is equivalent to an annual interest rate of about 37%. {plink(4, 'Part 4')} works through the arithmetic from the buyer's side. Second, tightening credit too hard can cost good customers. The aim is to collect what is already owed on the terms already agreed, then review terms for new or high-risk accounts.</p>
{callout('Key idea', '<p>Split DSO into best possible DSO and average days delinquent. The delinquent part is caused by your own invoicing and follow-up, so you can usually remove most of it without renegotiating anything.</p>')}

{CALC}

<h2>Key takeaways</h2>
<ul>
<li>DSO = receivables ÷ revenue × 365. Track it monthly using the last 90 days of revenue.</li>
<li>Best possible DSO shows what your terms explain; average days delinquent shows what is late. Fraser Precision's 60 days are 30 of each.</li>
<li>Trace a sample of invoices to find where the days go: invoice delays, disputes and missing follow-up are the usual causes.</li>
<li>Fraser Precision's move from 60 to 48 days releases about {K(F['rel_dso'])}; Pacific Harbour's move from 45 to 38 days releases about {K(P['rel_dso'])}.</li>
<li>Early-payment discounts for customers are a costly way to cut DSO. Fix invoicing and collections first.</li>
</ul>
<p><b>Next:</b> {plink(3, 'Part 3, Inventory days and turnover')} looks at the cash sitting on the shelf and in production.</p>
"""

SCRIPT = f"""
const presets={{mfr:{{rev:10,dso:{F['dso']},tgt:{F['dso_t']},nd:{int(not_due*100)},cof:{cof}}},dist:{{rev:20,dso:{P['dso']},tgt:{P['dso_t']},nd:65,cof:{cof}}}}};
function update(){{const R=val('rev')*1e6,day=R/365,d=val('dso'),t=val('tgt');
 put('o_day',fmt.money(day));const rel=(d-t)*day;put('o_rel',fmt.money(rel),rel>0?'good':(rel<0?'bad':''));
 put('o_int',fmt.money(rel*val('cof')/100),rel<0?'bad':'');const bp=d*val('nd')/100;put('o_bp',fmt.days(bp));put('o_add',fmt.days(d-bp));}}
wireCalc(update,presets);
"""
