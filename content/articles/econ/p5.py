"""Canada SME outlook series, Part 5: SMEs in 2026 (confidence, insolvency, CEBA, financing, AI adoption and proof of value)."""
import data as D
from ecommon import (Fig, callout, stats, slider, calc, kpi, plink, cite, svg_open, txt, rect, line, circle, C)

SLUG = "canadian-smes-in-2026-financing-ceba-and-ai-adoption"
TITLE = "Canadian SMEs in 2026: Cash, the CEBA Deadline and How to Make AI Pay"
DESC = ("How Canadian SMEs are faring in 2026: confidence, insolvencies, the CEBA deadline and financing, plus what the data "
        "really says about AI adoption and productivity.")
TAGS = ["Canadian SMEs 2026", "CEBA repayment", "small business financing", "AI adoption Canada", "AI productivity", "BDC LIFT", "insolvency"]
READ = 11

f = Fig()
AI_YEARS = [("2024", 6.1), ("2025", 12.2), ("2026", 19.2)]
AI_SECT = [("Information and cultural industries", 42.3), ("Finance and insurance", 40.4), ("Professional, scientific and technical services", 32.4),
           ("All industries", 19.2), ("Construction", 9.2), ("Wholesale trade", 7.9), ("Agriculture, forestry, fishing and hunting", 4.5)]


def fig_ai():
    w, h = 760, 300
    s = svg_open(w, h, "Share of Canadian businesses using AI to produce goods or deliver services, 2024 to 2026, and by industry in 2026")
    # left: trend
    x0, bot, top = 60, 250, 50
    Y = lambda v: bot - v / 45 * (bot - top)
    s += txt(20, 24, "All businesses, second quarter of each year", 12.5, C["mute"])
    for v in (0, 10, 20, 30, 40):
        s += line(x0, Y(v), 300, Y(v), C["light"]) + txt(x0 - 6, Y(v) + 4, f"{v}%", 11, C["mute"], "end")
    for i, (yr, v) in enumerate(AI_YEARS):
        cx = x0 + 45 + i * 80
        s += rect(cx - 25, Y(v), 50, Y(0) - Y(v), C["teal"] if yr == "2026" else C["blue"])
        s += txt(cx, Y(v) - 7, f"{v}%", 13, C["ink"], "middle", "700") + txt(cx, 270, yr, 12.5, C["ink"], "middle", "600")
    # right: by industry, horizontal bars
    lx, bx, bw = 340, 600, 120
    s += txt(lx, 24, "By industry, 2026", 12.5, C["mute"])
    for i, (name, v) in enumerate(AI_SECT):
        y = 44 + i * 33
        allr = name == "All industries"
        short = name.replace(", forestry, fishing and hunting", "").replace(", scientific and technical", ", scientific, technical")
        s += txt(bx - 8, y + 15, short, 12, C["ink"], "end", "700" if allr else "400")
        s += rect(bx, y + 3, v / 45 * bw, 18, C["navy"] if allr else C["teal"])
        s += txt(bx + v / 45 * bw + 5, y + 16, f"{v}%", 12, C["ink"], "start", "700")
    return s + "</svg>"


T_FIN = f.table(
    ["Where to look", "What it is", "Watch for"],
    [["Your bank or credit union", "Operating line, term loan, equipment financing", "Rate offered including your spread; covenants; whether CEBA refinancing is possible"],
     ["BDC LIFT" + cite("bdc_lift"), "Advice plus loans of $25,000 to $5 million for AI, digital and productivity projects", "A loan, not a grant; current terms and your ability to repay"],
     ["Tariff-response programs", "Federal and regional support for firms hit by tariffs", "Eligibility rules and intake dates vary by region and sector"],
     ["Funding Match", "Chmltech's free tool listing federal and provincial programs you may qualify for", "Programs change; confirm details with each program"]],
    "Where to look for financing in late 2026. Check current terms before relying on any program.", num_cols=[], cls="prose")

CALC = calc(
    "Calculator: will your AI pilot pay back?",
    "Time saved is not cash saved until it is put to use. Set the hours a workflow saves, your loaded hourly cost, how much of the saved time becomes real value, "
    "and the monthly cost of tools and human review.",
    [("inv", "Invoice processing"), ("quote", "Quoting assistant"), ("svc", "Customer service drafting")],
    slider("hrs", "Hours saved per month", 5, 400, 5, 100, fmt="num", unit=" h") +
    slider("rate", "Loaded hourly cost of the staff involved", 20, 150, 1, 40, fmt="usd", unit="/h") +
    slider("real", "Share of saved time turned into real value", 0, 100, 5, 50, fmt="pct") +
    slider("run", "Monthly cost of tools and human review", 0, 10000, 100, 2000, fmt="usd") +
    slider("setup", "One-time setup and training cost", 0, 100000, 1000, 12000, fmt="usd"),
    kpi("o_gross", "Value of time saved per month", "before realization") + kpi("o_net", "Net monthly benefit", "realized value less running cost") +
    kpi("o_pay", "Payback on the setup cost") + kpi("o_yr", "First-year result", "12 months of net benefit less setup"))

BODY = f"""
<p class="lead">Canada's small and medium-sized businesses went through two shocks in 2026, a fuel price spike in the spring and a new round of US tariffs in late summer, and they enter 2027 cautious, short of easy credit and facing a hard repayment deadline. At the same time, more of them are using AI than ever before. Both stories matter for the year ahead.</p>
<p>This is Part 5 of a six-part series. It looks at how SMEs are faring, the CEBA deadline and financing, and what the evidence says about AI adoption and how to make it pay. {plink(6, 'Part 6')} turns the series into a 2027 plan.</p>

{stats([(f"{D.CFIB_3M}", "CFIB 3-month confidence", "November; 50 = neutral"),
        ("1,133", "Business insolvencies", "Q3 2026, up 2.3% y/y"),
        ("31 Dec", "CEBA loans due", "2026, in full"),
        ("19.2%", "Businesses using AI", "Q2 2026, up from 6.1% in 2024"),
        ("25.2%", "Plan to use AI", "next 12 months, Q3 2026"),
        ("$500M", "BDC LIFT", "loans $25k–$5M")])}

<h2>Confidence: better about 2027, weak for this winter</h2>
<p>CFIB's November survey captures the mood. Its 12-month confidence index rose to {D.CFIB_12M}, but its 3-month index stayed at {D.CFIB_3M}, below the neutral 50. Hiring plans ({D.CFIB_HIRE}% of firms) still trail layoff plans ({D.CFIB_LAYOFF}%){cite('cfib_nov')}. Statistics Canada's broader survey of businesses found cost-related obstacles easing slightly over the summer: 59.8% expected them in the third quarter, down from 64.3% in the second{cite('sc_cbs_q3')}.</p>

<h2>Insolvencies: elevated but not surging</h2>
<p>Business insolvencies remain above pre-pandemic levels but are not spiking. In the third quarter, 1,133 businesses filed, down 11.6% from the second quarter and up 2.3% from a year earlier. Accommodation and food services accounted for the largest share of filings (16.4%), followed by construction (14.9%){cite('insolv')}. Over the 12 months to September, business insolvencies were 5.6% lower than a year earlier{cite('insolv12')}.</p>
<p>That picture could change in early 2027. A hard repayment deadline, higher borrowing costs and slower collections can all add stress, though a deadline does not automatically produce a wave of formal insolvencies. Watch for arrears and lender actions in your own customer base, not just national filings.</p>

<h2>The CEBA deadline</h2>
<p>For eligible borrowers, Canada Emergency Business Account (CEBA) term loans have carried 5% interest since January 2024 and are due in full on {D.CEBA_DUE}. Loans not repaid after the deadline become subject to collection{cite('ceba')}.</p>
{callout('If you still have a CEBA balance', '<ul><li>Confirm the exact balance and payoff process with your lender this week.</li><li>If you can pay, do it before the deadline; partial repayment reduces interest.</li><li>If you cannot, talk to your lender early about refinancing, and consider a licensed insolvency trustee for advice. Collection is not the same as insolvency, but an unpaid government debt does not go away.</li><li>Build the repayment into your 13-week cash forecast so January payroll and suppliers are covered.</li></ul>', 'warn')}

<h2>Financing in late 2026</h2>
<p>Credit is available but more expensive after the October rate increase (see {plink(1, 'Part 1')}), and lenders are looking harder at cash flow. The practical response is to fix working capital first, then borrow for projects that pay back. Our <a href="operating-working-capital-for-smes.html">working capital series</a> shows how to free cash from receivables and inventory.</p>
{T_FIN}

<h2>AI adoption: fast growth from a low base</h2>
<p>AI use among Canadian businesses has tripled in two years. In the second quarter of 2026, 19.2% of businesses reported using AI to produce goods or deliver services over the previous 12 months, up from 12.2% in 2025 and 6.1% in 2024{cite('sc_cbs_q2')}. The most common uses were data analytics and text analytics{cite('sc_cbs_q2')}. Use is concentrated in knowledge industries: 42.3% in information and cultural industries, 40.4% in finance and insurance and 32.4% in professional, scientific and technical services{cite('sc_ai_q2')}.</p>
{f.figure(fig_ai(), f"Share of businesses using AI to produce goods or deliver services over the previous 12 months. Left: all businesses, 2024 to 2026. Right: by industry, 2026.{cite('sc_cbs_q2', 'sc_ai_q2')}")}
<p>Two cautions on reading these numbers. First, 19.2% measures AI used to produce goods or deliver services, not any use at all, such as an employee trying a chatbot; it is a share of businesses, not of workers, tasks or revenue. Second, plans are not adoption. In the third quarter, 25.2% of businesses said they plan to use AI over the next 12 months, up from 14.5% a year earlier, but 52.7% had no plans, and 79.1% of those said AI is not relevant to what they do{cite('sc_cbs_q3')}. The planned figure includes firms already using AI, so it should not be added to the 19.2%.</p>

<h2>Does AI make businesses more productive?</h2>
<p>The evidence is encouraging but needs care. BDC reported in April that the 30% of SMEs using AI in 2025 were 24% more productive than those that were not{cite('bdc_lift')}. (BDC's 30% counts any AI use by SMEs; Statistics Canada's 12.2% for 2025 counts AI used to produce goods or deliver services, across all businesses.) A Statistics Canada study published the same month found AI adopters were 16.8% more productive than non-adopters, but that much of the advantage reflects which firms adopt: those with strong research, cloud, data analytics and training capabilities, rather than AI alone{cite('sc_ai_prod_d', 'sc_ai_prod')}. The study used the 2019 and 2021 waves of Statistics Canada's digital technology survey, before today's generative AI tools{cite('sc_ai_prod')}.</p>
{callout('What this means for an SME', '<p>AI pays where the basics are in place: clean data, digital processes, people trained to use the tools, and a clear measure of the work being improved. Firms that skip those steps often see the cost without the gain. That is why the plan below starts with a baseline.</p>', 'note')}

<h2>Making an AI project pay</h2>
<p>Start with one bounded workflow: invoice extraction, quoting assistance, customer-service drafting, document search or maintenance triage. Measure today's time, error rate and cost. Keep a human approving payments, binding commitments and consequential decisions. Then compare the pilot with the baseline, including the cost of reviewing the AI's output.</p>
{CALC}
<p>The example presets show why realization matters. At 100 hours a month and $40 an hour, a workflow saves $4,000 of staff time. If tools and review cost $2,000 a month and only half the saved time turns into real value, such as more orders handled or less overtime, the net benefit is zero. Scale only what passes a threshold you set in advance.</p>
<h3>Governance and security</h3>
<p>Decide what data may go into an AI tool, who can access it, how long it is kept and how a wrong output can be challenged. Canada's privacy regulators set out these expectations for generative AI{cite('opc_ai')}. AI tools also widen the attack surface; our <a href="../cyber-readiness-assessment.html">Cyber Readiness Assessment</a> and Cybersecurity series cover the controls to put in place first.</p>

<h2>Key takeaways</h2>
<ul>
<li>SME confidence is better for 2027 than for this winter; more firms still plan layoffs than hires.</li>
<li>Business insolvencies are elevated but not surging; accommodation, food services and construction lead filings.</li>
<li>CEBA loans are due in full on 31 December 2026. Confirm your balance and plan repayment now.</li>
<li>AI use has tripled to 19.2% of businesses since 2024, led by knowledge industries; most firms still have no plans.</li>
<li>The productivity gap between AI users and non-users partly reflects which firms adopt. Build the basics and measure a baseline before scaling.</li>
</ul>
<p><b>Next:</b> {plink(6, 'Part 6, Outlook 2027')} brings the series together: three scenarios, the dates to watch and a 90-day plan.</p>
"""

SCRIPT = """
const presets={inv:{hrs:100,rate:40,real:50,run:2000,setup:12000},quote:{hrs:60,rate:75,real:75,run:1500,setup:20000},svc:{hrs:160,rate:35,real:60,run:2500,setup:8000}};
function update(){const h=val('hrs'),r=val('rate'),q=val('real')/100,run=val('run'),su=val('setup');
 const gross=h*r, net=gross*q-run, yr=net*12-su;
 put('o_gross',fmt.money(gross),'');put('o_net',(net>=0?'+':'')+fmt.money(net),net>0?'good':'bad');
 put('o_pay',net>0?(su/net).toFixed(1)+' months':'No payback',net>0&&su/net<=12?'good':'bad');put('o_yr',(yr>0?'+':'')+fmt.money(yr),yr>0?'good':(yr<0?'bad':''));}
wireCalc(update,presets);
"""
