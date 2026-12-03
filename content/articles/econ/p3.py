"""Canada SME outlook series, Part 3: Budget 2026 (capital push, Productivity Mega Deduction, demand programs, restraint)."""
import data as D
from ecommon import (Fig, callout, stats, slider, calc, kpi, plink, cite, svg_open, txt, rect, line, circle, C)

SLUG = "budget-2026-what-it-means-for-canadian-smes"
TITLE = "Budget 2026 for Canadian SMEs: The Productivity Mega Deduction, Defence and What Changes for You"
DESC = ("What Canada's Budget 2026 means for SMEs: the proposed Productivity Mega Deduction, defence and project demand, "
        "immigration limits, and a write-off calculator.")
TAGS = ["Budget 2026", "Productivity Mega Deduction", "immediate expensing", "capital cost allowance", "Defence Industrial Strategy", "SME tax", "Bill C-43"]
READ = 11

f = Fig()


def cca_path(cost, rate, years=8):
    """Cumulative deductions under declining-balance CCA with the half-year rule."""
    ucc, cum, out = cost, 0.0, []
    for y in range(years):
        d = ucc * rate * (0.5 if y == 0 else 1.0)
        ucc -= d
        cum += d
        out.append(cum)
    return out


def fig_writeoff():
    w, h = 760, 300
    cost, rate = 500_000, 0.20
    std = cca_path(cost, rate)
    s = svg_open(w, h, "Cumulative tax deductions on a $500,000 equipment purchase: standard capital cost allowance versus immediate expensing")
    x0, x1, top, bot = 80, 730, 40, 250
    Y = lambda v: bot - v / cost * (bot - top)
    for v in (0, 125_000, 250_000, 375_000, 500_000):
        s += line(x0, Y(v), x1, Y(v), C["light"]) + txt(x0 - 8, Y(v) + 4, f"${v/1000:.0f}k", 11, C["mute"], "end")
    n = len(std)
    slot = (x1 - x0) / n
    for i, v in enumerate(std):
        cx = x0 + slot * (i + .5)
        s += rect(cx - 30, Y(cost), 26, Y(0) - Y(cost), C["teal"])
        s += rect(cx + 2, Y(v), 26, Y(0) - Y(v), C["blue"])
        s += txt(cx + 15, Y(v) - 6, f"{v/cost*100:.0f}%", 11, C["blue"], "middle", "700")
        s += txt(cx, 270, f"Year {i+1}", 12, C["ink"], "middle", "600")
    s += rect(90, 10, 14, 14, C["teal"]) + txt(110, 22, "Immediate expensing (proposed): 100% in year 1", 12.5)
    s += rect(420, 10, 14, 14, C["blue"]) + txt(440, 22, "Standard CCA at 20%, half-year rule", 12.5)
    return s + "</svg>"


T_MEASURES = f.table(
    ["Measure", "What it does", "Status"],
    [["Productivity Mega Deduction" + cite("osler_mega", "fin_mega"), "Permanent immediate write-off of most new depreciable property, covering more than 65% of capital investment", "Proposed; in Bill C-43, not yet law" + cite("parl_c43")],
     ["Ontario matching deduction" + cite("on_mega"), "Ontario proposes to parallel the federal deduction for provincial tax", "Proposed; depends on the federal measure"],
     ["Canada Growth Incentive" + cite("dla_cgi"), "Tax exemption on up to $15 million of capital gains on successful eligible investments", "Proposed in Budget 2026"],
     ["Defence Industrial Strategy" + cite("pm_dis"), "Raise the share of defence acquisitions awarded to Canadian firms to 70%; BDC Defence Platform for SMEs", "Policy since February 2026; multi-year"],
     ["2027–2029 immigration levels" + cite("ctv_imm"), "380,000 permanent residents and 370,000 new temporary residents a year", "Announced with the budget"],
     ["Fuel excise relief" + cite("fuel"), "Suspended to 31 January 2027, half rate to 31 March, full rate from 1 April", "Law (Bill C-38)"]],
    "The Budget 2026 measures that matter most to SMEs, and where each stands.", num_cols=[], cls="prose")

T_WHO = f.table(
    ["Likely to gain", "Likely to feel pressure"],
    [["Profitable, capital-intensive firms that buy equipment, machinery, vehicles and technology", "Firms with little taxable income, which get less immediate cash from expensing"],
     ["Suppliers able to qualify for defence and major-project supply chains", "Suppliers to federal operations being cut back, such as some consulting and IT services"],
     ["Construction, engineering and industrial services tied to funded projects", "Employers that relied on temporary residents for entry-level labour"],
     ["Domestic producers of steel, aluminum and wood favoured by Buy Canadian rules", "Consumer businesses in markets where population growth has slowed"]],
    "Who is likely to gain and who may feel pressure from the budget's direction. These are general tendencies; your own position depends on your customers and costs.",
    num_cols=[], cls="prose")

CALC = calc(
    "Calculator: what is immediate expensing worth to you?",
    "Compare the tax savings from writing off a purchase in year one with standard capital cost allowance (CCA). "
    "The difference is mainly timing: you deduct the same total, but sooner. Results assume you have enough taxable income to use the deduction.",
    [("mach", "Machinery, $500k"), ("tech", "Computers and software, $80k"), ("truck", "Truck fleet, $300k")],
    slider("cost", "Purchase cost", 10, 3000, 10, 500, fmt="k") +
    slider("rate", "Standard CCA rate for the asset class", 4, 100, 1, 20, fmt="pct") +
    slider("tax", "Your combined tax rate on the income it shelters", 9, 30, 0.5, 11, fmt="pct1") +
    slider("disc", "Your cost of money (discount rate)", 2, 15, 0.5, 7, fmt="pct1"),
    kpi("o_y1m", "Tax saved in year 1, immediate expensing") + kpi("o_y1s", "Tax saved in year 1, standard CCA") +
    kpi("o_pv", "Present value gain from expensing", "the real benefit of the earlier deduction") +
    kpi("o_pct", "Gain as a share of the purchase price"))

BODY = f"""
<p class="lead">Budget 2026 is an investment budget. Tabled on 5 November, it projects a $62.3 billion federal deficit for 2026–27{cite('fin_anx1')} and adds $142.1 billion of new tax incentives, spending and other measures over five years{cite('cp24_budget')}. For SMEs, the headline is a proposed permanent write-off for most new equipment, alongside large demand programs in defence and major projects and tighter limits on immigration.</p>
<p>This is Part 3 of a six-part series. {plink(1, 'Part 1')} covered the 2026 economy and {plink(2, 'Part 2')} tariffs and trade. This part explains the budget measures that matter to an SME, what is law and what is still proposed, and who is likely to gain.</p>

{stats([("$142.1B", "New measures", "over five years"),
        ("$36.1B", "Mega Deduction cost", "largest new measure"),
        ("&gt;65%", "Share of investment covered", "by the proposed write-off"),
        ("70%", "Defence buying target", "from Canadian firms"),
        ("380,000", "Permanent residents a year", "2027–2029 plan"),
        ("C-43", "Budget bill", "introduced 26 November")])}

<h2>The measures that matter to SMEs</h2>
{T_MEASURES}

<h2>The Productivity Mega Deduction</h2>
<p>The centrepiece is the Productivity Mega Deduction, announced on 15 September. Once enacted, it would permanently allow immediate expensing of a wide range of depreciable property{cite('osler_mega')}. It is the most expensive new measure in the budget, at $36.1 billion over five years{cite('cp24_budget')}, and the government says it would extend immediate write-off to more than 65% of capital investment{cite('fin_mega')}. Under the draft rules it applies to eligible property acquired on or after 15 September 2026, so purchases already made this fall may qualify once the measure is enacted. Buildings in capital cost allowance Classes 1 and 3 are excluded{cite('mt_mega')}, although manufacturing and processing buildings keep the existing Productivity Super Deduction{cite('osler_mega')}.</p>
{callout('Proposed, not yet law', f'<p>The deduction is in Bill C-43, the Budget 2026 implementation bill introduced on 26 November{cite("fin_c43", "parl_c43")}. Until it passes, final eligibility and start rules can change. Treat it as a planning assumption and confirm the treatment of specific assets with your accountant before you buy.</p>', 'warn')}
<h3>What immediate expensing really changes</h3>
<p>Immediate expensing brings deductions forward; it does not reduce the price of the asset or create extra deductions. Under standard capital cost allowance (CCA), a $500,000 machine in a 20% class is deducted over many years. Under immediate expensing, the full $500,000 is deducted in the first year.</p>
{f.figure(fig_writeoff(), "Cumulative tax deductions on a $500,000 equipment purchase. With standard CCA at 20% and the half-year rule, only about half the cost is deducted by year 4; with immediate expensing the full cost is deducted in year 1. Illustrative; it ignores other accelerated CCA rules that may already apply to some assets.")}
<p>The benefit is the value of getting the tax saving sooner: lower taxes in the year of purchase, which frees cash to service the loan or fund the next project. Three things limit it for an SME:</p>
<ul>
<li><b>Taxable income.</b> A deduction is worth little this year if the business has little taxable income to shelter. Under the draft rules, individuals and partnerships with individual members cannot use immediate expensing to create or increase a loss; the unused amount stays in the capital cost pool for later years{cite('mt_mega')}. Sole proprietors and partnerships should check this with their accountant.</li>
<li><b>Your tax rate.</b> A Canadian-controlled private corporation paying the small business rate (about 11% combined in British Columbia on active business income under the small business limit) gets a much smaller saving per dollar deducted than a corporation paying the general rate.</li>
<li><b>Assets that already get fast write-offs.</b> Some equipment, such as manufacturing machinery and clean energy property, already qualifies for immediate expensing under the 2025 Productivity Super Deduction. Ask what the new rule adds for your specific assets.</li>
</ul>
{CALC}
{callout('Do not buy for the deduction', '<p>Evaluate the project on its own returns first: does the equipment cut costs, raise capacity or win work that pays for it? Then add the tax effect. A purchase that does not pay back without the deduction rarely pays back with it.</p>', 'note')}
<h3>Ontario follows</h3>
<p>Ontario's fall economic outlook proposes to parallel the federal deduction for provincial tax{cite('on_mega')}, which would make the full cost deductible against both federal and Ontario tax once the federal measure is enacted. Other provinces had not all announced their approach at the time of writing.</p>

<h2>Demand programs: defence and major projects</h2>
<p>The second strand of the budget's direction is public demand. The Defence Industrial Strategy, launched in February, aims to raise the share of defence acquisitions awarded to Canadian firms to 70% and points to $180 billion in defence procurement and $290 billion in defence-related capital investment opportunities over ten years{cite('pm_dis')}. It also aims to grow defence revenues for Canadian SMEs by more than $5.1 billion a year{cite('gow_dis')}, supported by a Defence Platform at BDC to help firms, including SMEs, access capital{cite('pm_dis')}.</p>
<p>These are targets over a decade, not orders for 2027. Most of the money flows through large prime contractors and project owners, and SMEs are reached mainly as subcontractors. The opportunity is real for firms that can meet security, quality and certification requirements, but it takes qualification, competitive awards and delivery capacity before it becomes revenue. {plink(4, 'Part 4')} looks at which sectors are best placed.</p>

<h2>Restraint: immigration and the public sector</h2>
<p>The third strand is restraint. The 2027–2029 immigration levels plan holds admissions at 380,000 permanent residents and 370,000 new temporary residents a year{cite('ctv_imm')}, continuing the slowdown in population growth described in {plink(1, 'Part 1')}. Employers that relied on temporary foreign workers or international students for entry-level roles, such as food service, hospitality and some agri-food processing, will have a smaller labour pool. Consumer businesses face slower growth in their customer base.</p>
<p>Federal operating restraint also matters for SMEs that sell services to Ottawa. Demand is shifting from traditional federal services contracts toward procurement tied to defence, Buy Canadian rules and major projects.</p>

<h2>Who gains and who feels pressure</h2>
{T_WHO}

<h2>What to do now</h2>
<ol>
<li><b>List your planned capital purchases for 2027</b> with their CCA class, and ask your accountant how the proposed deduction would apply, including in your province.</li>
<li><b>Check your taxable income outlook.</b> If you expect losses or little income, the deduction helps less in the short term; financing terms may matter more.</li>
<li><b>Pair the deduction with financing.</b> Programs such as BDC's LIFT combine advice with loans for technology and equipment; our <a href="../funding.html#match">Funding Match</a> shows which programs fit your business.</li>
<li><b>If defence or project work fits, start qualifying now.</b> Security clearances, certifications and prime-contractor relationships take months.</li>
<li><b>Plan staffing for a smaller labour pool</b> if you rely on temporary residents, including retention, training and automation of repetitive tasks.</li>
</ol>

<h2>Key takeaways</h2>
<ul>
<li>Budget 2026 adds $142.1 billion of new measures over five years; the largest is the $36.1 billion Productivity Mega Deduction.</li>
<li>The deduction would permanently allow immediate write-off of most new equipment, but it is still proposed in Bill C-43.</li>
<li>Its value is mainly timing, and it depends on taxable income and tax rate. Evaluate projects on their own returns first.</li>
<li>Defence and major projects create real but conditional opportunities, mostly as subcontractor work that needs qualification.</li>
<li>Immigration limits shrink the labour pool for entry-level roles and slow consumer market growth.</li>
</ul>
<p><b>Next:</b> {plink(4, 'Part 4, Sectors')} brings Parts 1 to 3 together sector by sector: who gains, who is squeezed and why.</p>
"""

SCRIPT = """
const presets={mach:{cost:500,rate:20,tax:11,disc:7},tech:{cost:80,rate:55,tax:11,disc:7},truck:{cost:300,rate:30,tax:27,disc:7}};
function update(){const Cc=val('cost')*1000,r=val('rate')/100,t=val('tax')/100,d=val('disc')/100;
 let ucc=Cc,pvS=0,y1s=0; for(let y=0;y<60;y++){const ded=ucc*r*(y===0?0.5:1);ucc-=ded;const sav=ded*t;if(y===0)y1s=sav;pvS+=sav/Math.pow(1+d,y+1);}
 pvS+=ucc*r*t/(d+r)/Math.pow(1+d,60);
 const y1m=Cc*t, pvM=y1m/(1+d), gain=pvM-pvS;
 put('o_y1m',fmt.money(y1m),'good');put('o_y1s',fmt.money(y1s),'');put('o_pv',fmt.money(gain),gain>0?'good':'');put('o_pct',fmt.pct(gain/Cc),'');}
wireCalc(update,presets);
"""
