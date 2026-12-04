"""AI Leadership series, Part 3: budgeting for AI (full cost, benefits that turn into money, payback test, stage gates)."""
from ailcommon import (Fig, callout, stats, slider, calc, kpi, plink, cite, svg_open, txt, rect, line, C, CASE)

SLUG = "budgeting-for-ai-real-cost-and-payback-for-smes"
TITLE = "Budgeting for AI: The Real Cost, the Payback Test and How to Avoid Pilot Purgatory"
DESC = ("What an AI project really costs an SME beyond the licence, how to count benefits that turn into money, and a "
        "payback calculator with stage gates to stop or scale.")
TAGS = ["AI budget", "AI ROI", "AI payback", "total cost of AI", "AI pilot", "pilot purgatory", "SME AI investment"]
READ = 11
NEEDS_ECON_JS = True

f = Fig()

# Coastline Supply's two pilots (illustrative). All amounts CAD.
RATE = 45          # loaded hourly cost of inside-sales and order-desk staff
Q = dict(users=5, lic=40, use=0, setup=5000, train=5 * 6 * RATE, review=10, hrs=60, real=60, gp=1500, err=0, errc=0)
O = dict(users=3, lic=0, use=300, setup=7000, train=3 * 4 * RATE, review=8, hrs=21, real=60, gp=0, err=10, errc=120)
N = dict(users=10, lic=40, use=0, setup=0, train=0, review=0, hrs=30, real=20, gp=0, err=0, errc=0)


def model(p):
    run = p["users"] * p["lic"] + p["use"] + p["review"] * RATE
    one = p["setup"] + p["train"]
    ben = p["hrs"] * RATE * p["real"] / 100 + p["gp"] + p["err"] * p["errc"]
    net = ben - run
    return dict(run=run, one=one, ben=ben, net=net, y1=one + 12 * run, pay=(one / net if net > 0 else None), y3=36 * net - one)


MQ, MO, MN = model(Q), model(O), model(N)
assert abs(MQ["y1"] + MO["y1"] - 29_610) < 1, (MQ["y1"], MO["y1"])


def m(v): return f"${v:,.0f}"


T_COST = f.table(
    ["Cost", "One-time or ongoing", "What drives it", "Often forgotten?"],
    [["Licences or seats", "Ongoing", "Number of users times the monthly price per user", "No"],
     ["Usage (API calls, tokens, documents processed)", "Ongoing", "Volume of work; heavier models and long documents cost more", "Often"],
     ["Set-up and integration", "One-time", "Connecting the tool to email, files, ERP or CRM; templates and prompts", "Sometimes"],
     ["Data clean-up", "One-time", "Inconsistent item, customer or price data the AI has to read", "Often"],
     ["Training", "One-time, then refreshers", "Hours per person times their loaded hourly cost, plus any trainer", "Often"],
     ["Checking the output", "Ongoing", "A person reviews drafts, extractions or answers before they go out", "Almost always"],
     ["Management time", "Ongoing", "The owner of the use case: baseline, monthly review, fixes", "Almost always"],
     ["Security and governance", "One-time, then ongoing", "Business accounts, access settings, a short AI policy, records", "Sometimes"]],
    "The full cost of an AI use case. The last three rows are where most SME budgets go wrong.", num_cols=[], cls="prose")

T_CASE = f.table(
    ["Item", "Quote drafting pilot", "Order entry pilot"],
    [["Users", f"{Q['users']}", f"{O['users']}"],
     ["Licences or tool subscription, per month", m(Q["users"] * Q["lic"]), m(O["use"]) + " (document extraction add-on, incl. usage)"],
     ["Checking the output, per month", f"{Q['review']} h = {m(Q['review'] * RATE)}", f"{O['review']} h = {m(O['review'] * RATE)}"],
     ["Set-up and integration (one-time)", m(Q["setup"]), m(O["setup"]) + " (ERP order-screen connection)"],
     ["Training (one-time)", f"{m(Q['train'])} (5 people, 6 h)", f"{m(O['train'])} (3 people, 4 h)"],
     ["Hours saved per month", f"{Q['hrs']} h (about 300 quotes, 12 min each)", f"{O['hrs']} h (about 250 POs, 5 min saved on each: 8 min today, 3 min target)"],
     ["Share of saved time turned into value", f"{Q['real']}%", f"{O['real']}%"],
     ["Other monthly benefit", f"{m(Q['gp'])} extra gross profit from faster quotes", f"{O['err']} errors avoided × {m(O['errc'])} = {m(O['err'] * O['errc'])}"],
     ("b", ["Net monthly benefit", m(MQ["net"]), m(MO["net"])]),
     ("b", ["Payback on one-time costs", f"{MQ['pay']:.1f} months", f"{MO['pay']:.1f} months"]),
     ("b", ["Year-one spend (one-time + 12 months running)", m(MQ["y1"]), m(MO["y1"])])],
    f"{CASE}'s two pilots, at a loaded staff cost of ${RATE} an hour. Year-one spend for the two pilots: {m(MQ['y1'] + MO['y1'])}, inside the $30,000 pilot budget; wider training (Part 6) has its own budget. Illustrative figures.",
    num_cols=[1, 2], cls="prose")


T_PRICE = f.table(
    ["How the tool charges", "Typical examples", "What to watch"],
    [["Per user (seat) per month", "Business AI assistants, AI features added to office suites", "Paying for seats nobody uses; annual commitments; price rises at renewal"],
     ["By usage (tokens, calls, pages)", "AI models through an API, document extraction, AI agents", "Bills that grow with volume or with longer documents; set a monthly cap and alerts"],
     ["Per transaction or outcome", "Invoice processing, call handling, per resolved ticket", "What counts as a transaction; minimum monthly charges"],
     ["Included in existing software", "AI features inside your ERP, CRM or accounting system", "Higher plan tiers needed to unlock them; data stays where it already is, which helps"],
     ["Set-up or implementation fee", "Integration, templates, training by a partner", "Fixed price against time and materials; who owns what is built"]],
    "How AI tools are priced. Most SME use cases combine two of these.", num_cols=[], cls="prose")

SENS = [(r, model(dict(Q, real=r))) for r in (30, 45, 60, 75, 90)]
T_SENS = f.table(
    ["Share of saved time turned into value", "Net monthly benefit", "Payback on one-time costs", "Three-year net result"],
    [[f"{r}%", m(x["net"]), (f"{x['pay']:.1f} months" if x["pay"] else "No payback"), m(x["y3"])] for r, x in SENS],
    f"{CASE}'s quote pilot at different realization rates, all other inputs unchanged. The pilot still pays back at 30% because of the extra gross profit from faster quotes.",
    num_cols=[1, 2, 3])

T_BBP = f.table(
    ["Approach", "Up-front cost", "Running cost", "Time to value", "Best when"],
    [["Buy a ready-made tool", "Low", "Licences or usage", "Weeks", "The workflow is common (email, documents, quoting) and a product fits it"],
     ["Partner (product plus an implementer)", "Medium", "Licences plus some support", "One to three months", "The product fits but needs connecting to your systems and process"],
     ["Build your own", "High", "Hosting, usage and someone to maintain it", "Months", "The workflow is your competitive edge and no product does it"]],
    "Build, buy or partner. For most SME use cases, buying or partnering is cheaper and faster.", num_cols=[], cls="prose")


def fig_gates():
    w, h = 760, 210
    s = svg_open(w, h, "Four stages of an AI use case (baseline, pilot for 60 to 90 days, scale, run), with a stop, fix or scale gate after the pilot and after scaling.")
    stages = [("Baseline", "2 weeks", "Measure today's hours,\nerrors and days"), ("Pilot", "60–90 days", "One team, one workflow,\nperson checks every output"),
              ("Scale", "3–6 months", "More users or volume,\nconnect to systems"), ("Run", "ongoing", "Owner reviews monthly,\nthen quarterly")]
    x0, bw, gap, y = 20, 160, 33, 40
    for i, (n, t, d) in enumerate(stages):
        x = x0 + i * (bw + gap)
        s += rect(x, y, bw, 100, C["navy"] if i == 1 else "#f3f5f8", 8, f'stroke="{C["navy"]}" stroke-width="1.2"')
        fc = "#fff" if i == 1 else C["navy"]
        s += txt(x + bw / 2, y + 26, n, 15, fc, "middle", "700") + txt(x + bw / 2, y + 44, t, 12, "#cfe3ff" if i == 1 else C["mute"], "middle")
        for k, ln in enumerate(d.split("\n")):
            s += txt(x + bw / 2, y + 68 + k * 16, ln, 11.5, "#fff" if i == 1 else C["ink"], "middle")
        if i < 3:
            gx = x + bw + gap / 2
            s += f'<polygon points="{gx-9:.0f},{y+38} {gx+3:.0f},{y+50} {gx-9:.0f},{y+62}" fill="{C["teal"]}"/>'
            if i >= 1:
                s += txt(gx - 3, y + 118, "Gate", 11.5, C["teal"], "middle", "700")
    s += txt(20, 196, "At each gate: stop (no payback in sight), fix (promising but below target) or scale (meets the test you set in advance).", 12.5, C["ink"])
    return s + "</svg>"


CALC = calc(
    "Calculator: what will this AI use case cost, and when does it pay back?",
    f"Set the costs and benefits for one use case. Saved time only counts when it turns into value: more orders handled, less overtime, "
    f"no new hire. Staff time is costed at the loaded hourly rate below. The presets are {CASE}'s two pilots and the licences-only approach it started with.",
    [("q", "Quote drafting pilot"), ("o", "Order entry pilot"), ("n", "Licences only, no plan")],
    slider("users", "Users", 1, 50, 1, Q["users"]) +
    slider("lic", "Licence per user per month", 0, 150, 5, Q["lic"], fmt="usd") +
    slider("use", "Other tool and usage cost per month", 0, 3000, 50, Q["use"], fmt="usd") +
    slider("setup", "Set-up, integration and data clean-up (one-time)", 0, 50000, 500, Q["setup"], fmt="usd") +
    slider("train", "Training (one-time)", 0, 10000, 10, Q["train"], fmt="usd") +
    slider("rate", "Loaded hourly cost of the staff involved", 20, 150, 1, RATE, fmt="usd", unit="/h") +
    slider("review", "Hours per month spent checking AI output", 0, 80, 1, Q["review"], unit=" h") +
    slider("hrs", "Hours saved per month", 0, 400, 1, Q["hrs"], unit=" h") +
    slider("real", "Share of saved time turned into real value", 0, 100, 5, Q["real"], fmt="pct") +
    slider("gp", "Extra gross profit per month (e.g. more quotes won)", 0, 10000, 100, Q["gp"], fmt="usd") +
    slider("err", "Errors avoided per month", 0, 100, 1, Q["err"]) +
    slider("errc", "Cost of one error (rework, credit, freight)", 0, 1000, 10, Q["errc"], fmt="usd"),
    kpi("o_run", "Running cost per month", "licences, usage and checking time") +
    kpi("o_ben", "Benefit per month", "realized time, extra profit, errors avoided") +
    kpi("o_net", "Net monthly benefit") +
    kpi("o_pay", "Payback on one-time costs") +
    kpi("o_y1", "Year-one spend", "one-time plus 12 months running") +
    kpi("o_y3", "Three-year net result", "36 months of net benefit less one-time costs"))

BODY = f"""
<p class="lead">"How much will AI cost us?" usually gets answered with the price of a licence. That number is the smallest part of the real cost, and it says nothing about whether the money will come back. This part shows how to budget an AI use case properly, how to count only the benefits that turn into money, and how to set a payback test before you start, so pilots end with a decision instead of drifting.</p>
<p>This is Part 3 of the AI Leadership series. {plink(1, 'Part 1')} made budget one of the five decisions the owner cannot delegate; {plink(2, 'Part 2')} chose the use cases. Here we put numbers on them.</p>

{stats([("37%", "Firms reporting any profit impact", "from AI, 2026 global survey"),
        ("~20%", "Held back by running costs", "AI operating costs incl. tokens, 2026"),
        ("60%", "Plan to raise AI spending", "over the next year, 2026"),
        ("~90 days", "Mid-market test to rollout", "vs about 9 months in large firms"),
        (m(MQ["y1"] + MO["y1"]), f"{CASE} year-one budget", "two pilots, illustrative"),
        (f"{MQ['pay']:.1f}–{MO['pay']:.1f} mo", "Pilot payback", f"{CASE}, illustrative")])}

<h2>The real cost of an AI use case</h2>
<p>AI spending is rising, and so are the bills that come with it. In McKinsey's 2026 survey, 60% of respondents expected to increase AI investment over the next year, and about 20% said AI operating costs, including token-based usage charges, had already limited how much they used AI{cite('mck26')}. For an SME the bigger surprise is usually not usage but people's time. Here is the full list.</p>
{T_COST}
<p>Two costs deserve special attention. <b>Checking the output</b> is real work: a person must read every AI-drafted quote, extracted order or customer reply before it goes out, at least until the use case has a track record. And <b>management time</b> is what turns a tool into a result; if nobody has time to own the use case, do not start it. Our <a href="../llm-leaderboard.html">AI Models</a> page compares model cost per task if you are paying for usage directly.</p>

<h2>How AI tools are priced</h2>
<p>Pricing shapes the budget as much as the price. Per-seat plans are predictable but easy to over-buy; usage-based plans start cheap and grow with volume. Know which kind you are signing up for, and what happens at next year's volume.</p>
{T_PRICE}
<h3>Build, buy or partner</h3>
<p>The cheapest AI project is usually one you do not build. In the MIT NANDA study, tools bought from specialist vendors or run with a partner reached deployment about twice as often as internal builds{cite('bdw_nanda')}. Building makes sense when the workflow is what sets you apart and nothing on the market does it.</p>
{T_BBP}

<h2>Count the benefits that turn into money</h2>
<p>AI benefits come in four kinds. Only some of them reach the bank account on their own.</p>
<ul>
<li><b>Time saved.</b> The commonest benefit and the most over-counted. An hour saved is worth money only if it is used: more orders handled with the same team, overtime cut, a hire not needed, or time moved to selling. Apply a realization rate; 50% to 70% is a sensible starting assumption until you have measured it.</li>
<li><b>Errors avoided.</b> Count what an error really costs: rework, credit notes, return freight, a lost customer. Order-entry errors at a distributor often cost more than the time to key the order.</li>
<li><b>Revenue.</b> Faster quotes win more work; better follow-up recovers lapsed customers. Count the extra <em>gross profit</em>, not sales, and be conservative.</li>
<li><b>Cash.</b> Faster invoicing and collections reduce the money tied up in receivables. Our <a href="operating-working-capital-for-smes.html">working capital series</a> shows how to value this.</li>
</ul>
{callout('Why "time saved" misleads', '<p>A pilot that saves 100 hours a month across 25 people saves four hours each. Unless the work is redesigned so those hours land somewhere useful, they disappear into the day. That is why the realization rate matters more than any other input in the calculator below, and why McKinsey finds that the firms with real profit from AI are the ones that redesign workflows' + cite('mck26') + '.</p>', 'warn')}

<h2>{CASE}'s two pilots</h2>
<p>{CASE} approved a year-one budget of up to $30,000 for the two quick wins from Part 2, with training for the wider team budgeted separately (Part 6). Here is how the numbers add up.</p>
{T_CASE}
<p>Both pilots pass the 12-month payback test on paper. The quote pilot pays back fastest because faster quotes win more work, not because of the hours saved. The order-entry pilot depends on the ERP connection: without it, staff would still re-key the extracted data and most of the benefit would disappear. The licence-only approach {CASE} started with, ten licences and no chosen workflow, never pays back in the calculator, which is exactly what happened.</p>
{CALC}
<h3>What if less of the saved time turns into value?</h3>
<p>The realization rate is the input people argue about most, so test it. Here is the quote pilot with everything else held constant.</p>
{T_SENS}
<p>The lesson generalizes: pilots that create revenue or avoid real costs are robust; pilots that only save time depend on what happens to that time. Ask the use-case owner before the pilot what the saved hours will be used for, and write it down.</p>

<h2>Set the payback test before you start</h2>
<p>Write the test into the one-page strategy before the pilot begins, so the decision at the end is about evidence, not enthusiasm. A good test has three parts:</p>
<ol>
<li><b>A baseline</b> measured before the pilot: hours per quote, order error rate, days to collect.</li>
<li><b>A target</b> the pilot must reach on measured numbers, such as a 12-month payback, or quote turnaround under four hours with no rise in errors.</li>
<li><b>A date</b> for the decision: 60 to 90 days is usually enough for a workflow pilot in an SME.</li>
</ol>
{f.figure(fig_gates(), "Stage gates for an AI use case. The decision at each gate is stop, fix or scale, against the test set before the pilot began.")}

<h2>Avoid pilot purgatory</h2>
<p>MIT's NANDA study of generative AI pilots found most of them stalled without measurable profit impact; mid-market firms often moved from test to rollout in about 90 days, against closer to nine months in large enterprises{cite('bdw_nanda')}. Critics question how the study defined failure{cite('bdw_nanda')}, but its point about drift rings true for SMEs. Pilots get stuck for predictable reasons: no baseline, no owner, no end date, or a tool that never gets connected to the system where the work happens. The stage gates fix the first three. The fourth is a budgeting decision: if the integration is what creates the benefit, fund it in the pilot rather than leaving it for "later".</p>
<p>Stopping is a good outcome too. A pilot that fails its test in 90 days has cost little and taught you something. One that runs for a year without a decision costs more and teaches nothing.</p>

<h2>Paying for it</h2>
<p>Most SME AI projects are small enough to fund from operating cash once the payback test is clear. For larger projects, BDC's LIFT program (see our <a href="bdc-lift-program.html">guide to BDC LIFT</a>) offers advice and loans of $25,000 to $5 million for AI, digital and productivity projects{cite('bdc_lift')}; remember a loan has to be repaid from the benefits you have just estimated. Our <a href="../funding.html">Funding Match</a> lists federal and provincial programs you may qualify for, and Part 3 of our Canada SME outlook series covers the <a href="budget-2026-what-it-means-for-canadian-smes.html">Budget 2026 tax measures</a> for business investment. Confirm current terms with each program before relying on it.</p>

<h2>Common questions</h2>
<h3>How do we account for AI spending?</h3>
<p>Subscriptions and usage charges are usually treated as operating expenses, while larger implementation work may be treated differently. Ask your accountant how to handle your specific costs, and whether any investment incentives apply.</p>
<h3>Should every use case pay back within 12 months?</h3>
<p>For a small business's first projects, 12 months is a sensible test: it keeps pilots small and concrete. A big bet such as forecasting may justify a longer payback, but then fund the groundwork, such as data clean-up, as its own step with its own test.</p>
<h3>What if we cannot measure the baseline?</h3>
<p>Then measure it for two weeks before you start, even by hand: a tally of quotes and the time each took, a count of order errors. A rough baseline beats none. If a workflow cannot be measured at all, it is a poor first pilot.</p>
<h3>Do AI prices go down?</h3>
<p>The price per unit of AI work has generally fallen, but bills often rise because use grows and newer models cost more. Budget for the volume you plan, set alerts on usage-based plans, and review spending each quarter ({plink(8, 'Part 8')}).</p>

<h2>Key takeaways</h2>
<ul>
<li>The licence is the smallest cost. Budget for set-up, data clean-up, training, checking the output and management time.</li>
<li>Count only benefits that turn into money: realized time, errors avoided, extra gross profit and cash.</li>
<li>Set a baseline, a target and a decision date before every pilot.</li>
<li>Use stage gates: stop, fix or scale at 60 to 90 days.</li>
<li>If an integration creates the benefit, fund it in the pilot.</li>
</ul>
<p><b>Next:</b> {plink(4, 'Part 4, AI governance for a 20-person company')} turns the risk decision into a short AI policy: which tools, which data, which human checks.</p>
"""

SCRIPT = """
const P={q:%s,o:%s,n:%s};
function update(){const run=val('users')*val('lic')+val('use')+val('review')*val('rate'), one=val('setup')+val('train');
 const ben=val('hrs')*val('rate')*val('real')/100+val('gp')+val('err')*val('errc'), net=ben-run;
 put('o_run',fmt.money0(run),'');put('o_ben',fmt.money0(ben),'');
 put('o_net',(net>0?'+':'')+fmt.money0(net),net>0?'good':'bad');
 put('o_pay',net>0?(one>0?(one/net>36?'Over 3 years':(one/net).toFixed(1)+' months'):'Immediate'):'No payback',net>0&&one/net<=12?'good':'bad');
 put('o_y1',fmt.money0(one+12*run),'');const y3=36*net-one;put('o_y3',(y3>0?'+':'')+fmt.money0(y3),y3>0?'good':(y3<0?'bad':''));}
wireCalc(update,P);
""" % tuple(
    "{" + ",".join(f"{k}:{v}" for k, v in dict(p, rate=RATE).items()) + "}" for p in (Q, O, N))
