"""Canada SME outlook series, Part 4: sectors (interactive exposure heatmap, 2027 opportunities, indirect channels, regions)."""
import html
import data as D
from ecommon import (Fig, callout, stats, plink, cite, C)

SLUG = "canadian-sectors-2026-who-gains-and-who-is-squeezed"
TITLE = "Canadian Sectors in 2026: Who Gains, Who Is Squeezed and Where SME Opportunities Are Real"
DESC = ("A sector-by-sector view of how tariffs, energy, the federal budget and trade shifts hit Canadian industries in 2026, "
        "with an interactive heatmap.")
TAGS = ["Canadian industries 2026", "sector outlook", "tariff exposure", "defence supply chain", "LNG", "data centres", "SME opportunities"]
READ = 11

f = Fig()

# Chmltech assessment of 2026 exposure, by channel: (level, sign) with level H/M/L and sign + - ± (or "" for low / n/a)
CH = ["Domestic policy", "US tariffs", "Other geopolitics", "Trade shifts"]
ROWS = [  # sector, [policy, tariffs, geopolitics, trade], net, note
    ("Vehicle assembly", ["M±", "H-", "M-", "H-"], "adv", "25% US tariff on non-US content of CUSMA vehicles; threatened 50% from 1 January 2027."),
    ("Auto parts", ["M±", "M-", "M-", "H-"], "adv", "CUSMA-qualifying parts currently outside the 25% vehicle duty, but exposed to the threatened 50% and to assembly cuts."),
    ("Steel and aluminum", ["M±", "H-", "M±", "H-"], "adv", "US metal tariffs of 15–50% on full value; Buy Canadian rules and counter-tariffs help at home."),
    ("Forestry, wood and paper", ["M+", "H-", "L", "H-"], "adv", "10% US lumber tariff plus separate duties; cabinets to 50% and furniture to 30% on 1 January 2027."),
    ("Machinery, plastics, electronics, chemicals", ["M+", "H-", "M-", "M-"], "adv", "Many lines on the Section 338 lists, which since 15 September can stack on Section 232; oil-based inputs cost more; expensing lowers the cost of new equipment."),
    ("Dairy", ["M±", "H-", "L", "M-"], "adv", "A named Section 338 target; some dairy ingredients and whey banned from the US since 29 September."),
    ("Alcoholic beverages", ["M+", "H-", "L", "M-"], "adv", "A named Section 338 target; US import ban since 29 September; internal trade opening helps at home."),
    ("Agri-food exports (canola, peas, seafood)", ["L", "M-", "H±", "H±"], "mix", "China's suspensions extended to the end of 2028, but canola oil still faces 100%."),
    ("Oil, gas and pipelines", ["H+", "L", "H±", "H+"], "fav", "High oil prices and policy support; heavy oil sells at a wide discount."),
    ("LNG and natural gas", ["H+", "L", "H+", "H+"], "fav", "LNG Canada Phase 2 investment decision in September; Asian demand."),
    ("Mining and critical minerals", ["M+", "L", "H+", "H+"], "fav", "Strong metal prices; most minerals outside the Section 338 lists."),
    ("Defence and aerospace", ["H+", "L", "H+", "M+"], "fav", "Defence Industrial Strategy targets 70% Canadian acquisitions; awards still conditional."),
    ("Transportation and logistics", ["M±", "M-", "H-", "M-"], "adv", "Fuel is the main cost; the fuel excise returns in 2027; trade volumes weaker."),
    ("Wholesale and retail", ["M-", "M-", "M-", "M-"], "adv", "Slower population growth, wages below inflation and counter-tariffs on US goods."),
    ("Construction", ["H±", "M-", "L", "L"], "mix", "Civil and funded-project work gains; new housing slows; US steel inputs cost more."),
    ("Utilities and clean power", ["H+", "", "L", ""], "fav", "Clean investment tax credits and power demand from data centres. Trade exposure not assessed."),
    ("Hospitality, food service and tourism", ["H-", "L", "M-", "L"], "adv", "Fewer temporary residents for staffing; fuel costs."),
    ("Public sector, health and education", ["H-", "L", "L", "L"], "adv", "Federal restraint and fewer international students."),
    ("Professional, technology and AI services", ["M+", "L", "L", "L"], "fav", "AI adoption, cybersecurity and compute investment; little direct tariff exposure."),
]
NET = {"fav": "Mostly favourable", "mix": "Mixed", "adv": "Mostly adverse"}


def cell(code):
    if not code:
        return '<td class="hc na" data-v="0">n/a</td>'
    lvl, sign = code[0], code[1:] if len(code) > 1 else ""
    word = {"H": "High", "M": "Med", "L": "Low"}[lvl]
    cls = {"+": "pos", "-": "neg", "±": "mix", "": "low"}[sign]
    score = {"H": 3, "M": 2, "L": 1}[lvl] * {"+": 1, "-": -1, "±": -0.25, "": 0}[sign]
    shown = {"+": "+", "-": "−", "±": "±", "": ""}[sign]
    return f'<td class="hc {cls} l{lvl}" data-v="{score}">{word} {shown}</td>'


def heatmap():
    head = "".join(f'<th scope="col"><button type="button" class="hm-sort" data-col="{i}" aria-label="Sort by {c}">{c}</button></th>' for i, c in enumerate(CH))
    body = ""
    for sec, cells, net, note in ROWS:
        body += (f'<tr data-net="{net}"><th scope="row">{html.escape(sec)}<span class="hm-sub">{html.escape(note)}</span></th>'
                 + "".join(cell(c) for c in cells) + f'<td class="hm-net {net}">{NET[net]}</td></tr>')
    filt = ('<div class="hm-filter" role="group" aria-label="Filter sectors"><span>Show:</span>'
            '<button type="button" data-f="all" class="on" aria-pressed="true">All sectors</button><button type="button" data-f="fav" aria-pressed="false">Mostly favourable</button>'
            '<button type="button" data-f="mix" aria-pressed="false">Mixed</button><button type="button" data-f="adv" aria-pressed="false">Mostly adverse</button>'
            '<span class="hm-hint">Click a column heading to sort by that channel.</span></div>')
    key = ('<p class="hm-key"><span class="k pos">favourable</span><span class="k mix">mixed</span><span class="k neg">adverse</span>'
           '<span class="k low">low exposure</span> Darker shading = higher exposure.</p>')
    return (f'<figure class="fig hm-fig"><div class="fig-body">{filt}<div class="hm-wrap"><table class="hm" id="hm"><thead><tr><th scope="col">Sector</th>{head}'
            f'<th scope="col">Overall</th></tr></thead><tbody>{body}</tbody></table></div>{key}</div>'
            '<figcaption><b>Figure 1.</b> Exposure of 19 sectors to four channels in 2026: domestic policy, US tariffs, geopolitics outside the US, '
            'and shifts in trade flows. Chmltech assessment based on the sources cited in this series; qualitative ratings, not a statistical index. '
            'n/a = not assessed.</figcaption></figure>')


T_OPP = f.table(
    ["Opportunity for SMEs in 2027", "What the work is", "Main constraint"],
    [["AI integration and cybersecurity", "Workflow integration, data preparation, testing, secure deployment and support", "Client budgets, error risk and liability, competition from packaged software"],
     ["Power and data-centre suppliers", "Electrical equipment, cooling, controls, fit-out, commissioning, maintenance", "Power availability, equipment lead times, customer concentration"],
     ["Defence and dual-use suppliers", "Repair, machining, electronics, software, qualified subcontracting", "Certification, security, export rules, procurement delays, working capital"],
     ["Energy and LNG services", "Operations support, engineering and construction on committed expansions", "Commodity cycles, local capacity, long project schedules"],
     ["Critical-mineral services", "Engineering, environmental work, feasibility, enabling infrastructure", "Financing, permits and long lead times before production"],
     ["Industrial automation", "Retrofits, instrumentation and production systems with proven payback", "Customer capital budgets and the final tax rules"],
     ["Selected housing and civil work", "Renovation, repairs and financed institutional or infrastructure projects", "Weak presales, affordability, construction financing"],
     ["Agri-food and logistics niches", "Process efficiency, cold chain, verified non-US customer contracts", "Thin margins, fuel, destination-specific barriers"]],
    "Where SME demand looks most likely to be real in 2027. Ranked by how well the demand is funded, not by expected profit.",
    num_cols=[], cls="prose")

BODY = f"""
<p class="lead">National averages hide the real story of 2026: some Canadian industries are having one of their best years in a decade while others face their worst trade conditions in a generation. For an SME, which side of the split you are on depends less on your province or size than on what you sell, who buys it and what goes into it.</p>
<p>This is Part 4 of a six-part series. It brings together {plink(1, 'the 2026 economy')}, {plink(2, 'US tariffs')} and {plink(3, 'Budget 2026')} sector by sector, then looks at where the 2027 opportunities are real and how indirect effects reach even firms that never export.</p>

{stats([("19", "Sectors assessed", "four channels each"),
        ("9.3%", "Jobs in US-export-dependent industries", "1.9 million people, 2024"),
        ("$33B", "LNG Canada Phase 2", "investment decision, Sept 2026"),
        ("300 MW", "Bell AI data centre, Sask.", "first data hall 2027"),
        ("70%", "Defence buying target", "from Canadian firms"),
        ("1 Jan 2027", "Scheduled and threatened tariff changes", "autos, steel, wood")])}

<h2>The sector heatmap</h2>
<p>The heatmap rates each sector's exposure in 2026 to four channels. <b>Domestic policy</b> covers the budget, defence, immigration and energy rules. <b>US tariffs</b> covers the measures described in {plink(2, 'Part 2')}. <b>Other geopolitics</b> covers the energy shock and relations with China, Europe and Asia. <b>Trade shifts</b> covers changes in where Canada's goods are sold. Filter by overall direction, or click a column heading to sort.</p>
{heatmap()}

<h2>Who gains</h2>
<p>The sectors with the clearest tailwinds share a funded buyer. LNG is the plainest example: LNG Canada's partners took a final investment decision on Phase 2 in September, a $33 billion private investment{cite('pm_lng')} that will double the Kitimat plant's capacity, with commercial operations expected in the early 2030s{cite('ot_lng')}. The construction and supply work starts well before the gas flows.</p>
<p>Data centres are another. At Bell's 300 MW AI data centre near Regina, more than 500 people were working on site in October, with more than 30 local firms involved{cite('sk_bell')}; the first data hall is due to open in 2027{cite('iic_bell')}. Defence is the third, with a strategy that targets 70% of acquisitions from Canadian firms{cite('pm_dis')}, though awards depend on qualification and procurement timing.</p>
{callout('Announcements are not orders', '<p>A project announcement, a funding envelope, a final investment decision, an awarded contract and a purchase order are different stages. For an SME, demand becomes real when a customer issues a funded work package with delivery and payment dates. Do not count announced megawatts or program totals as revenue.</p>', 'warn')}

<h2>Who is squeezed</h2>
<p>The squeezed sectors sit where US tariffs, energy costs and slower domestic demand overlap. Vehicle assembly, steel and aluminum, wood products, and machinery, plastics and chemicals face the heaviest tariff exposure. Transportation carries the fuel shock most directly. Retail, hospitality and food service feel slower population growth, wages below inflation and a smaller pool of temporary workers. The public sector and its suppliers are exposed through federal restraint rather than trade.</p>
<p>Within these sectors, firms differ. A parts maker whose products qualify under CUSMA currently pays no US vehicle duty on them, while an assembler pays on non-US content{cite('tcs_faq')}. A wood products firm selling lumber faces different rates from one selling cabinets{cite('lv_wood')}. Read the heatmap as a starting point, then check your own product lines.</p>

<h2>Where 2027 opportunities are real</h2>
{T_OPP}
<p>The list favours work tied to funded projects and measurable productivity gains. Low adoption of a technology in a sector does not by itself mean a large profitable market: some firms lack the data, the volume or the budget to make a project pay.</p>

<h2>Insulated is not immune</h2>
<p>Direct exposure to US trade is narrower than the headlines suggest. In 2024, about 1.9 million people, or 9.3% of total employment, worked in industries that depend on US demand for Canadian exports{cite('sc_usdep')}, and those jobs are concentrated in goods-producing industries. Most service businesses sell little across the border. But five indirect channels reach almost every SME in 2026:</p>
<ol>
<li><b>Energy costs</b> flow through fuel, freight, heating and petroleum-based inputs.</li>
<li><b>Interest rates</b> went up in October and may rise again (see {plink(1, 'Part 1')}).</li>
<li><b>Population and real wages:</b> near-zero population growth and wages below inflation limit consumer demand.</li>
<li><b>Input costs:</b> Canadian counter-tariffs raise the price of some US-origin inputs, from steel to appliances.</li>
<li><b>Local confidence:</b> in towns that depend on one plant or industry, a layoff hits every local business.</li>
</ol>
{callout('A two-question exposure check', '<p>First: what share of your revenue comes from goods shipped to the US, especially goods on the Section 232 or 338 lists? Second: how much do you depend on imported, US-origin or oil-based inputs, especially those on Canada\'s counter-tariff list? Domestic service businesses score low on both, but should still stress-test for higher rates, softer consumer demand and slower customer payments.</p>', 'note')}

<h2>Regional implications</h2>
<p>Customer mix matters more than address, but project location shapes local demand:</p>
<ul>
<li><b>Prairies and northern resource regions:</b> look for work tied to real energy, data-centre and mineral-development packages, and allow for a fall in commodity prices.</li>
<li><b>British Columbia:</b> separate LNG and infrastructure work from housing and forestry exposure.</li>
<li><b>Ontario and Quebec:</b> distinguish trade-exposed manufacturers from defence, AI and engineering suppliers.</li>
<li><b>Everywhere:</b> project activity can support local accommodation, food and services. Ask whether that revenue will last after the construction crews leave.</li>
</ul>
<p>The <a href="../digital-assessment.html">Digital Assessment</a> can help you identify productivity projects for your sector, and <a href="../funding.html#match">Funding Match</a> lists programs that support them.</p>

<h2>Key takeaways</h2>
<ul>
<li>2026 split Canadian industry: energy, LNG, mining, defence and technology services gained; autos, metals, wood, machinery, transport and consumer services were squeezed.</li>
<li>The winners share a funded buyer. Count only funded work packages as demand, not announcements.</li>
<li>Within a sector, product lines matter: CUSMA parts and vehicles, lumber and cabinets are treated differently.</li>
<li>About 9.3% of jobs depend on US export demand, but energy, rates, population, input costs and local confidence reach almost every SME.</li>
</ul>
<p><b>Next:</b> {plink(5, 'Part 5, SMEs in 2026')} looks at small business finances, the CEBA deadline and AI adoption: how many firms use it, for what, and how to make it pay.</p>
"""

SCRIPT = """
const t=document.getElementById('hm');if(!t)return;const tb=t.tBodies[0];const rows=[...tb.rows];
document.querySelectorAll('.hm-filter button').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('.hm-filter button').forEach(x=>{x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b?'true':'false');});
 const f=b.dataset.f;rows.forEach(r=>{r.hidden=!(f==='all'||r.dataset.net===f);});}));
let last=-1,dir=1;
document.querySelectorAll('.hm-sort').forEach(b=>b.addEventListener('click',()=>{const c=+b.dataset.col;dir=(c===last)?-dir:1;last=c;
 document.querySelectorAll('.hm-sort').forEach(x=>{x.classList.toggle('on',x===b);x.parentElement.setAttribute('aria-sort',x===b?(dir>0?'ascending':'descending'):'none');});
 rows.slice().sort((a,z)=>dir*((+a.cells[c+1].dataset.v)-(+z.cells[c+1].dataset.v))).forEach(r=>tb.appendChild(r));}));
"""
