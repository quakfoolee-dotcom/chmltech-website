"""Top 10 B.C. Clean Tech to Watch in 2027 (V5.145, Draft V1).

Three Chmltech rankings of B.C.-headquartered clean tech companies: leaders, innovators and next superstars.
Every score is set in SCORES below; the charts, tables and headings read from it.
Research as of 9 December 2026 (public sources only, linked in the text and listed under Sources).

Run:  python3 content/articles/bc_cleantech_2027_article.py
then  python3 content/gen/add_article.py top-10-bc-clean-tech-to-watch-in-2027
and   python3 content/gen/seo_pass.py
"""
import html, json, os, re
from urllib.parse import urlparse

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
SLUG = "top-10-bc-clean-tech-to-watch-in-2027"
E = lambda s: html.escape(s, quote=True)
SOURCES = []


def L(text, url):
    """Inline link; the address is also added to the Sources list."""
    if url not in [u for _, u in SOURCES]:
        SOURCES.append((text, url))
    return f'<a href="{E(url)}" rel="noopener" target="_blank">{text}</a>'


# ---- scores (rank order) -------------------------------------------------------------------------------
LEADERS = [
    ("Svante", "Burnaby", 93), ("Mangrove Lithium", "Delta", 91), ("Moment Energy", "Coquitlam", 85),
    ("Saltworks Technologies", "Richmond", 82), ("CO280", "Vancouver", 76), ("Nano One Materials", "Burnaby", 74),
    ("Arca", "Vancouver", 74), ("Ballard Power Systems", "Burnaby", 73), ("General Fusion", "Richmond", 69),
    ("Pani", "Victoria", 61)]
INNOVATORS = [
    ("pH7 Technologies", "Vancouver", 93), ("Jetson", "Vancouver", 85), ("Anodyne Chemistries", "Burnaby", 79),
    ("Ekona Power", "Burnaby", 79), ("VulcanX", "Vancouver", 75), ("Ionomr Innovations", "Vancouver", 74),
    ("Hydron Energy", "North Vancouver", 73), ("Hydrogen In Motion (H2M)", "Burnaby", 72), ("Maia Farms", "Vancouver", 70),
    ("Carbonyx", "Vancouver", 65)]
SUPERSTARS = [
    ("SenseNet", "North Vancouver", 92), ("4AG Robotics", "Salmon Arm", 88), ("MineSense", "Vancouver", 84),
    ("Semios", "Vancouver", 78), ("Verdi", "Vancouver", 74), ("FireSwarm Solutions", "Squamish", 72),
    ("HTEC", "Vancouver", 70), ("Veritree", "Vancouver", 68), ("Oxygen8", "Vancouver", 61),
    ("Skyward Wildfire", "Vancouver", 61)]


def rk(rows, i):
    """Shared rank: companies with equal scores share a rank, shown as 3=."""
    sc = rows[i][2]
    r = 1 + sum(1 for _, _, x in rows if x > sc)
    return f"{r}=" if sum(1 for _, _, x in rows if x == sc) > 1 else str(r)


def chart(rows, title, sub, n, group):
    """Horizontal bar chart, bars from zero, top three in navy."""
    x0, w, y0, step, bh = 250, 420, 78, 31, 21
    out = [f'<svg viewBox="0 0 760 {y0 + len(rows) * step + 34}" role="img" aria-label="{E(title)}" '
           'xmlns="http://www.w3.org/2000/svg" font-family="Inter, Segoe UI, Arial, sans-serif">',
           f'<text x="20" y="28" font-size="17" font-weight="700" fill="#0B2A5A">{E(title)}</text>',
           f'<text x="20" y="50" font-size="12.5" fill="#5A6475">{E(sub)}</text>']
    for i, (name, _, sc) in enumerate(rows):
        y = y0 + i * step
        fill = "#0B2A5A" if int(rk(rows, i).rstrip("=")) <= 3 else "#B8C1CE"
        out.append(f'<text x="{x0 - 12}" y="{y + 15}" font-size="13" fill="#0B2A5A" text-anchor="end">{rk(rows, i)}. {E(name)}</text>')
        out.append(f'<rect x="{x0}" y="{y}" width="{sc / 100 * w:.1f}" height="{bh}" rx="2" fill="{fill}"><title>{E(name)}: {sc} of 100</title></rect>')
        out.append(f'<text x="{x0 + sc / 100 * w + 8:.1f}" y="{y + 15}" font-size="13" font-weight="600" fill="#0B2A5A">{sc}</text>')
    yl = y0 + len(rows) * step
    out.append(f'<line x1="{x0}" x2="{x0}" y1="{y0 - 6}" y2="{yl - 6}" stroke="#5A6475" stroke-width="1"/>')
    out.append(f'<text x="{x0}" y="{yl + 20}" font-size="12" fill="#5A6475">Navy: top three ranks. Score out of 100. Equal scores share a rank. Bars start at zero.</text>')
    out.append("</svg>")
    return f'<figure class="fig"><div class="fig-body">{"".join(out)}</div><figcaption><b>Figure {n}.</b> Chmltech scores for the ten {E(group)}, out of 100. Public information as of 9 December 2026.</figcaption></figure>'


def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table>\n<tr>{h}</tr>\n{b}\n</table>"


def profile(rank, rows, intro, why, watch, risk, extra=None):
    name, city, sc = rows[rank - 1]
    items = [f"<li><strong>Why we picked it:</strong> {why}</li>"]
    if extra: items.append(f"<li><strong>{extra[0]}</strong> {extra[1]}</li>")
    items += [f"<li><strong>What to watch in 2027:</strong> {watch}</li>", f"<li><strong>Key risk:</strong> {risk}</li>"]
    return f"<h3>{rk(rows, rank - 1)}. {E(name)} ({city}): score {sc}</h3>\n<p>{intro}</p>\n<ul>\n" + "\n".join(items) + "\n</ul>"


B = []
add = B.append

# ---- introduction ---------------------------------------------------------------------------------------
add("<p>Chmltech's pick for the B.C. clean tech company to watch in 2027 is Svante, followed by Mangrove Lithium and Moment Energy. "
    "All three now run commercial plants in Metro Vancouver, and all three face a test of scale next year. Two more lists follow: "
    "ten earlier-stage innovators, led by pH7 Technologies, and ten potential superstars, led by SenseNet.</p>")
add("<p>B.C. punches above its weight. Four of the nine Canadian firms on the "
    + L("2026 Global Cleantech 100", "https://techcouver.com/2026/01/14/bc-companies-named-to-2026-global-cleantech-100/")
    + " are based here. Three B.C. firms were Scale-up finalists at Foresight Canada's "
    + L("first national Cleantech Awards", "https://techcouver.com/2026/03/10/bc-companies-dominate-canadian-cleantech-awards-finalists/")
    + ", and Svante won. But awards measure promise. In 2027 the question becomes whether first-of-a-kind plants run to nameplate and whether buyers keep signing.</p>")
add('<p><strong>In brief:</strong></p><ul>'
    "<li>Three lists, 30 companies, no company on more than one list.</li>"
    "<li>Seven of the ten leaders capture CO2 or supply the lithium battery chain.</li>"
    "<li>Wildfire (three), food production (three) and mining (one) account for seven of the ten superstars.</li>"
    "<li>Every score uses public information as of 9 December 2026. No company paid to appear; one client relationship is disclosed.</li></ul>")

add("<h2>How Chmltech ranked the companies</h2>")
add("<p>We looked at B.C.-headquartered companies through a process engineer's lens. Each company was scored 1 to 5 on five criteria, "
    "then weighted to a score out of 100. Each list asks a different question, so each has its own weights. Companies with equal scores share a rank, shown as 3=.</p>")
add(table(["List", "What it rewards", "Criteria and weights"], [
    ["Leaders", "Execution: plants running and buyers signed", "Scale-up proof 25%, commercial pull 25%, funding runway 20%, 2027 catalyst 15%, strategic fit for Canada 15%"],
    ["Innovators", "The breakthrough itself", "Novelty 30%, size of the problem 20%, proof so far 20%, backing 15%, 2027 milestone 15%"],
    ["Next superstars", "A path to a billion-dollar global leader", "Market size 25%, growth momentum 25%, capital and investors 20%, global reach 15%, defensibility 15%"]]))
add("<p>The weighting favours execution over hype. A company with a famous technology but revenue a decade away can still rank, but not at the top of the leaders list.</p>")

# ---- list 1: leaders ------------------------------------------------------------------------------------
add("<h2>Top 10 B.C. clean tech to watch in 2027: the leaders</h2>")
add("<p>Carbon removal and battery materials dominate: seven of the ten capture CO2 or supply the lithium battery chain.</p>")
add(chart(LEADERS, "Svante leads at 93 of 100; the top three all run commercial plants",
          "Leaders score: scale-up proof, commercial pull, funding runway, 2027 catalyst, strategic fit", 1, "leaders"))
LW = ["Filter volumes from the Redwood plant; North Star moving toward a build decision",
      "Delta plant ramp to 1,000 t/yr; Eastern Canada plant", "Surrey megafactory ramp toward 1 GWh/yr by 2030",
      "Design of a 3,000+ t/yr commercial lithium refinery", "Financing and construction start for its first Gulf Coast mill project",
      "Candiac line at 800 t/yr; first commercial supply deals", "First credit deliveries with Carbon Direct",
      "Target of positive adjusted EBITDA by Q4 2027", "LM26 progress toward 10 keV", "New contracts beyond desalination"]
LS = ["Carbon capture filters and projects", "Electrochemical lithium refining", "Second-life EV battery storage",
      "Industrial water and lithium refining", "Carbon removal at pulp mills", "LFP cathode process technology",
      "Carbon mineralization in mine waste", "Hydrogen fuel cells", "Fusion energy", "AI for water treatment plants"]
add(table(["Rank", "Company", "B.C. base", "Sector", "What to watch in 2027"],
          [[rk(LEADERS, i), n, c, LS[i], LW[i]] for i, (n, c, _) in enumerate(LEADERS)]))

add(profile(1, LEADERS,
    "Svante makes solid-sorbent filters that capture CO2 from flue gas and air, and now develops capture projects too. It is the most complete carbon capture business in Canada: technology, factory and projects under one roof.",
    "its " + L("Redwood plant in Burnaby", "https://www.businesswire.com/news/home/20250513713072/en/Svante-Launches-Worlds-First-Commercial-Gigafactory-for-Carbon-Capture-Removal-Filters")
    + ", which Svante calls the world's first commercial gigafactory for carbon capture filters, already supplies Climeworks. In March 2026 it "
    + L("acquired Carbon Alpha", "https://www.svanteinc.com/?p=28628") + " and its North Star bioenergy carbon capture project with the Meadow Lake Tribal Council. Microsoft has signed a "
    + L("long-term offtake", "https://carbonherald.com/tag/svante/") + " for North Star's removals, and in November 2026 Ottawa "
    + L("named North Star", "https://chemxplore.com/news/north-star-carbon-removal-canada-procurement")
    + " one of three bioenergy carbon capture projects among 19 qualified under its new carbon removal standing offer, though the offer does not guarantee purchases. It also won Scale-up Venture of the Year at the "
    + L("2026 Canadian Cleantech Awards", "https://vantechjournal.com/p/burnaby-takes-two-wins-at-foresight-canada-s-canadian-cleantech-awards") + ".",
    "filter order volumes from Redwood, results of the " + L("Södra pilot", "https://www.businesswire.com/news/home/20251110488946/en")
    + " in Sweden, and North Star moving toward a build decision.",
    "carbon capture still depends on policy and credit buyers. A slow market leaves a big factory under-used."))
add(profile(2, LEADERS,
    "Mangrove refines lithium with electrochemistry instead of the usual reagent-heavy chemical route. In April 2026 it opened what Natural Resources Canada calls "
    + L("North America's first commercial electrochemical lithium refinery", "https://www.canada.ca/en/natural-resources-canada/news/2026/04/government-of-canada-supports-mangrove-lithiums-next-step-in-building-a-made-in-canada-battery-supply-chain.html") + " in Delta.",
    "the Delta plant can make " + L("1,000 tonnes a year of battery-grade lithium hydroxide", "https://www.mining.com/?p=1204128")
    + ", enough for about 25,000 EVs. That fills the refining gap in Canada's battery chain, where China holds most of the world's capacity. Backers include Canada Growth Fund, Breakthrough Energy Ventures and " + L("Mitsubishi", "https://www.businesswire.com/news/home/20250128439650/en") + ", and an "
    + L("MoU with Élévra", "https://www.mining-technology.com/news/mangrove-first-electrochemical-refinery-north-america/") + " lines up Quebec spodumene for a larger plant in Eastern Canada.",
    "how close Delta runs to nameplate, product qualification with cathode makers, and a site and financing for the Eastern Canada plant.",
    "low lithium prices squeeze every refiner. First-of-a-kind electrochemical stacks must also prove their lifetime at scale."))
add(profile(3, LEADERS,
    "Moment turns retired EV battery packs into certified energy storage systems for sites such as data centres, hospitals, factories and microgrids.",
    "in June 2026 it opened " + L("Megafactory 1 in Surrey", "https://electricautonomy.ca/ev-supply-chain/recycling/2026-06-03/moment-energy-ev-battery-recycling/")
    + ", designed to reach up to 1 GWh of storage a year by 2030, with more than 100 jobs over five years. A "
    + L("US$40 million Series B", "https://electricautonomy.ca/ev-supply-chain/recycling/2026-06-03/moment-energy-ev-battery-recycling/")
    + " in May 2026 took total funding past US$100 million, and battery supply comes from Nissan North America and Mercedes-Benz Energy. A second plant in Texas has a US$20.3 million U.S. Department of Energy grant.",
    "the Surrey ramp rate, data-centre contracts, and the Texas build.",
    "used packs vary in health and supply timing, and new low-cost LFP storage keeps pushing prices down."))
add(profile(4, LEADERS,
    "Saltworks designs and builds modular plants for hard industrial wastewater and for refining lithium from brine. It is the process-engineering pick on this list: a shop that turns chemistry into skids that ship.",
    "EMP Metals " + L("commissioned Project Aurora", "https://www.engineeringnews.co.za/article/canadian-lithium-miner-emp-commissions-demo-plant-2026-09-23")
    + " in Saskatchewan in September 2026, a continuous-flow plant using Saltworks technology that takes raw brine from the wellhead to lithium chemicals. Saltworks is using the operating data to design a modular commercial refinery of more than 3,000 tonnes a year. Innovation Saskatchewan added "
    + L("$450,000", "https://www.saskatchewan.ca/government/news-and-media/2026/november/26/innovation-saskatchewan-invests-450000-to-advance-lithium-refining-technology-in-saskatchewan") + " in November 2026.",
    "a year of Aurora data, the commercial refinery design, and more lithium and zero-liquid-discharge orders.",
    "its biggest lithium wins depend on junior miners raising project capital."))
add(profile(5, LEADERS,
    "CO280 adds carbon capture to pulp and paper mills, whose CO2 is biogenic, and sells the removals as credits.",
    "it has signed large, long-term removal contracts: "
    + L("3.7 million tonnes with Microsoft", "https://techcrunch.com/2025/04/11/microsoft-inks-massive-carbon-removal-deal-thats-powered-by-a-paper-mill")
    + " over 12 years and " + L("450,000 tonnes with JPMorgan Chase", "https://esgpost.com/jp-morgan-chase-signs-carbon-removal-deal-with-co280-for-u-s-pulp-and-paper-mill/")
    + ". A test unit ran " + L("more than 4,000 hours at 95% capture", "https://www.blackridgeresearch.com/news-releases/co280-slb-capturi-complete-successful-carbon-capture-field-pilot-us-gulf-coast-pulp-mill")
    + " on a Gulf Coast mill, and a Canadian mill project of over "
    + L("800,000 tonnes a year", "https://www.papnews.com/co280-awards-pre-feed-contracts-for-an-800000-tonnes-per-year-carbon-removal-project-at-a-pulp-and-paper-mill-in-canada/") + " is in Pre-FEED.",
    "project financing and a construction start for the first Gulf Coast mill, which is due to start capturing in 2028.",
    "it is a developer, not yet an operator. Financing, U.S. policy and mill partners all have to line up."))
add(profile(6, LEADERS,
    "Nano One owns a simpler \"One-Pot\" process for making lithium iron phosphate (LFP) cathode, and runs an LFP cathode plant in Candiac, Quebec. Almost all LFP cathode is processed in China today, so a working Western process is strategic.",
    "construction on the " + L("Candiac expansion", "https://www.financialcontent.com/article/bizwire-2026-11-5-nano-one-commences-construction-for-candiac-expansion-provides-update-on-commercial-activities")
    + " started in November 2026, taking capacity to about 800 tonnes a year. The company targets "
    + L("first commercial supply agreements", "https://www.bestmag.co.uk/nano-one-lfp-2026/")
    + " for defence and energy storage, with sales ramping through 2027, and licenses its process package with Worley Chemetics.",
    "commissioning of the 800 t/yr line in the first half of the year, first product revenue, and a first licensee or joint-venture plant.",
    "a licensing model needs partners to build plants, and each plant needs capital Nano One does not hold itself."))
add(profile(7, LEADERS,
    "Arca, a UBC spinoff, speeds up the natural reaction in which alkaline mine waste absorbs CO2 and turns it into rock. It calls the method Industrial Mineralization.",
    "Microsoft has agreed to buy " + L("nearly 300,000 tonnes", "https://www.businesswire.com/news/home/20251029160688/en")
    + " of removals over 10 years. In 2026 it finished an "
    + L("18-month pilot with BHP", "https://thelogic.co/?p=2133672") + ", signed "
    + L("Carbon Direct", "https://www.carbon-direct.com/press/carbon-direct-and-arca-announce-collaboration-on-industrial-mineralization-technology")
    + " as co-developer.",
    "first verified credit deliveries and new mine-site projects.",
    "measuring CO2 uptake across open tailings is hard. Buyers will test the numbers closely."))
add(profile(8, LEADERS,
    "Ballard is B.C.'s best-known fuel cell maker, now focused on buses, rail and marine after a deep restructuring in 2025.",
    "the turnaround is showing. In the " + L("third quarter of 2026", "https://stockanalysis.com/news/pr/275008-ballard-reports-q3-2026-results/")
    + " gross margin reached 20% and the order backlog rose 15% from the second quarter to US$180.6 million. It has also absorbed GeoPura's hydrogen power rental business.",
    "management's target of positive adjusted EBITDA by the fourth quarter of 2027, and full-year profitability in 2028.",
    "the 12-month orderbook is only US$61.4 million, and bus demand rises and falls with public funding."))
add(profile(9, LEADERS,
    "General Fusion is building magnetized target fusion: a plasma compressed inside a liquid-metal wall by pistons. TIME and Statista named it the "
    + L("world's top greentech company of 2026", "https://www.ctvnews.ca/vancouver/article/vancouver-fusion-energy-company-named-times-top-green-tech-firm-for-2026/") + ".",
    "it became the first publicly listed pure-play fusion company on Nasdaq (GFUZ) in July 2026. In October its LM26 machine passed "
    + L("1 keV, over 12 million °C", "https://menafn.com/1111971799/General-Fusion-Reports-Third-Quarter-2026-Results")
    + ", measured with the UK Atomic Energy Authority. It has US$140.9 million in cash and short-term investments, which it says funds LM26 through 2028.",
    "LM26 upgrades on the way to 10 keV, and new commercial partners.",
    "fusion physics milestones can slip, and public shareholders are less patient than private ones.",
    extra=("Why not higher:", "our rubric rewards revenue and plants, and General Fusion's first commercial plant is targeted for around 2035. It is a long-dated bet, not a 2027 business.")))
add(profile(10, LEADERS,
    "Pani sells AI software that helps operators of desalination, industrial and municipal water plants cut energy, chemical use and downtime, without new hardware.",
    "it is on the " + L("2026 Global Cleantech 100", "https://betakit.com/nine-canadian-companies-make-the-2026-global-cleantech-100/")
    + ", and global operators use it, including "
    + L("VA Tech WABAG", "https://www.wateronline.com/doc/wabag-takes-leap-into-artificial-intelligence-treatment-plants-operations-intelligence-platform-0001")
    + " across its plant portfolio. It is also the clearest example on this list of AI applied to process plants, a theme Chmltech writes about often.",
    "contracts beyond desalination and a new funding round.",
    "it has disclosed little recent funding, so we scored funding runway low. Water utilities also buy slowly."))

# ---- list 2: innovators ---------------------------------------------------------------------------------
add("<h2>Top 10 B.C. innovative clean tech to watch</h2>")
add("<p>Chmltech's top innovator pick is pH7 Technologies, which extracts copper and platinum-group metals with a closed-loop electrochemical process instead of smelting. "
    "The leaders list rewards companies already running plants. This list rewards the breakthrough itself: younger B.C. companies whose technology could reset the cost of a whole process if it scales. "
    "Most are at pilot or demonstration stage, and several reach a deciding test in 2027.</p>")
add("<p>Two B.C. companies are racing to make hydrogen from natural gas without CO2, and one more, Carbonyx, turns mine waste into stored carbon. B.C. labs, UBC above all, feed much of this list. "
    "Ekona Power, Ionomr Innovations and Hydron Energy came close on the leaders list's execution criteria and are scored here instead.</p>")
add(chart(INNOVATORS, "pH7 Technologies leads the innovators at 93 of 100",
          "Innovation score: novelty, problem size, proof so far, backing, 2027 milestone", 2, "innovators"))
IB = ["Closed-loop electrochemical copper and PGM extraction", "Low-cost cold-climate home heat pump with its own install model",
      "Electricity-powered enzymes that turn CO2 into chemicals", "Pulsed methane pyrolysis: hydrogen plus solid carbon",
      "Molten-metal methane pyrolysis", "Ion-exchange membranes for electrolyzers and fuel cells",
      "One-step biogas upgrading with a metal-organic framework", "Low-pressure solid-state hydrogen storage in a nanomaterial",
      "Fermented mushroom mycelium protein", "Electrochemical carbon mineralization of waste rock"]
IW = ["Copper demonstration at Trekor Metals' Gibraltar mine", "Heat-pump water heater; new U.S. states",
      "First-of-a-kind commercial demonstration plant", "Results from the expanded Burnaby pilot",
      "Continuous runs at 55 kg/day; 1 t/day plant design", "Volume from its Boston production centre",
      "Bailey Landfill results; first commercial unit", "Certified tanks; first commercial customers",
      "Scale-up of fermentation and extrusion capacity", "First demonstration reactor"]
add(table(["Rank", "Company", "B.C. base", "Breakthrough", "What to watch in 2027"],
          [[rk(INNOVATORS, i), n, c, IB[i], IW[i]] for i, (n, c, _) in enumerate(INNOVATORS)]))

add(profile(1, INNOVATORS,
    "pH7 replaces smelting with a closed-loop organo-electrochemical process that recovers metals from low-grade ore, mine waste and scrap. It already "
    + L("extracts platinum-group metals from spent catalysts", "https://www.businesswire.com/news/home/20251204501812/en") + " at its Vancouver facility.",
    "copper demand is outrunning new mine supply, and pH7 targets ore that is too low-grade to pay today. Natural Resources Canada committed "
    + L("up to $5 million", "https://natural-resources.canada.ca/funding-partnerships/energy-innovation-program/decarbonization-canadian-copper-mines-through-net-zero-copper-processing-technology-eliminates-concentration-smelting-processes-generates-green-hydrogen-h2")
    + " for a demonstration at Trekor Metals' (formerly Taseko) Gibraltar mine: 99.9% copper cathode made on site from a sulfide heap, with green hydrogen as a byproduct. Its Series B closed oversubscribed within a "
    + L("C$55 million financing package", "https://secure.businesswire.com/news/home/20260630802174/en/pH7-Technologies-to-Advance-Evaluation-of-On-Site-Copper-Cathode-Production-from-Low-Grade-Sulfide-Ore-with-Support-from-Natural-Resources-Canada") + ".",
    "first Gibraltar results and a first commercial mine licence.",
    "heap leaching of sulfide ore is slow and site-specific. Recovery rates must hold outside the lab."))
add(profile(2, INNOVATORS,
    "Jetson designs its own smart heat pump and installs it itself, through existing ductwork, as a direct swap for a gas furnace.",
    "the innovation is the whole package: hardware, software, financing and install. Jetson says this cuts the cost of a heat pump upgrade by "
    + L("30 to 50%", "https://www.canarymedia.com/articles/heat-pumps/startup-jetson-raises-50m-heat-pumps") + ", and its unit is rated down to -30°C. It raised a "
    + L("US$50 million Series A", "https://betakit.com/jetson-raises-50-million-usd-series-a-to-heat-more-homes-efficiently")
    + " in January 2026, reported more than $4 million a month in revenue, and passed "
    + L("1,000 installed systems", "https://uwaterloo.ca/engineering/news/alum-heat-pump-company-jetson-secures-backing-fuel-growth") + ".",
    "its planned heat-pump water heater and growth in new U.S. states.",
    "fast growth in installation businesses strains quality and margins."))
add(profile(3, INNOVATORS,
    "Anodyne engineers enzymes, which it calls Anozymes, that run on electricity and turn CO2 into chemicals such as formate. It describes itself as a bioelectric manufacturer.",
    "it swaps natural-gas feedstock for clean electricity and CO2, a strong fit with B.C.'s hydro power. Ottawa backed a "
    + L("$5 million formate pilot", "https://natural-resources.canada.ca/funding-partnerships/pilot-demonstration-carbon-utilization-anozymes")
    + " with $2 million and added " + L("$1.24 million", "https://www.canada.ca/en/agriculture-agri-food/news/2026/04/government-of-canada-invests-in-low-carbon-agrichemicals-to-advance-sustainability-in-agriculture.html")
    + " in April 2026 for low-carbon agrichemicals. The company says it has "
    + L("commissioned its pilot plant and signed its first commercial agreements", "https://www.hydrogen-worldexpo.com/exhibitors/anodyne-chemistries") + ".",
    "progress toward its first-of-a-kind commercial demonstration plant.",
    "enzymes must stay stable for long run times at industrial rates."))
add(profile(4, INNOVATORS,
    "Ekona's pulsed methane pyrolysis reactor splits natural gas into hydrogen and solid carbon, so there is no CO2 to capture or store.",
    "its reactor design addresses the carbon fouling that troubles other pyrolysis routes. NRC IRAP is backing "
    + L("an expanded pilot", "https://pubt.io/view/01B3E3EC2206DFFA658E5CEC599E7136854EA9B7") + " in Burnaby, and a "
    + L("one-tonne-a-day plant", "https://majorprojects.alberta.ca/details/Ekona-Plant-One/11043")
    + " at ARC Resources' Gold Creek gas plant in Alberta has been proposed.",
    "results from the expanded Burnaby pilot and a decision on a first field plant.",
    "the economics depend on selling the solid carbon, and those markets are still forming."))
add(profile(5, INNOVATORS,
    "VulcanX bubbles natural gas through molten metal at high temperature to make hydrogen and solid carbon.",
    "a recirculating molten-metal loop separates the reaction zone from the heating zone, which helps control temperature and stop carbon build-up. Emissions Reduction Alberta backed an upgrade to a "
    + L("55 kg/day demonstration plant", "https://www.eralberta.ca/?p=41180") + ", and FortisBC is funding "
    + L("engineering for a one-tonne-a-day plant", "https://canadianbiomassmagazine.ca/fortisbc-funds-vulanx-tech-for-hydrogen-production-via-natural-gas-pyrolysis") + ".",
    "continuous, stable runs at demo scale and a decision on the 1 t/day plant.",
    "molten metals at high temperature are hard on materials of construction."))
add(profile(6, INNOVATORS,
    "Ionomr makes ion-exchange membranes and polymers, the thin layers at the heart of electrolyzers, fuel cells and flow batteries.",
    "membranes are a bottleneck component for every electrolyzer and fuel cell maker. It was named to the Global Cleantech 100 "
    + L("four years running", "https://decarbon.herokuapp.com/posts/ionomr-innovations-named-to-the-global-cleantech-100-for-the-fourth-year-in-a-row")
    + " to 2025 and opened a " + L("Boston development and manufacturing centre", "https://prnewswire.com/news-releases/ionomr-innovations-opens-boston-development-and-manufacturing-center-302344125.html") + " to scale output.",
    "design wins with electrolyzer and fuel cell makers.",
    "demand depends on a hydrogen market that has grown more slowly than forecast."))
add(profile(7, INNOVATORS,
    "Hydron's INTRUPTor unit uses a metal-organic framework to strip nitrogen and CO2 from landfill gas in one step, at ambient pressure, to make renewable natural gas.",
    "nitrogen removal is one of the costliest problems in landfill gas upgrading, and Hydron skips the usual multi-stage, high-pressure train. It runs a "
    + L("demonstration at Bailey Landfill", "https://futures.tradingcharts.com/news/futures/Hydron_Energy_Showcases_Innovative_RNG_Technology_at_Bailey_Landfill_900119211.html")
    + " in Chilliwack and took a "
    + L("first commercial order", "https://decarbonfuse.com/posts/hydron-energy-announces-sale-of-its-first-commercial-rng-production-plant") + " in 2025.",
    "Bailey Landfill performance data and delivery of the first commercial plant.",
    "cost claims must hold on real landfill gas, which varies day to day."))
add(profile(8, INNOVATORS,
    "H2M stores hydrogen in a patented nanomaterial, so tanks can hold it at low pressure instead of compressing it to hundreds of bar or liquefying it.",
    "storage and transport remain one of the biggest barriers to using hydrogen. Alberta Innovates co-funded a "
    + L("$2.9 million project", "https://albertainnovates.ca/wp-content/uploads/2023/02/Green-Hydrogen-Generation-with-Low-Pressure-Solid-State-Storage-Distribution-and-Transport-2.pdf")
    + " to scale up, certify and demonstrate its low-pressure solid-state storage. In 2026 it received " + L("National Defence funding", "https://search.open.canada.ca/grants/record/dnd-mdn%2C018-2025-2026-Q4-13-RD039%2Ccurrent")
    + " linked to NATO's DIANA accelerator, and its CEO, Grace Quan, became "
    + L("Chair of the Canadian Hydrogen Association", "https://canadah2.ca/the-canadian-hydrogen-association-cha-announces-new-chair-and-board-of-directors/") + ".",
    "certified tank products and first commercial customers.",
    "little is public yet on storage capacity, cost or customers, and hydrogen demand has grown more slowly than forecast.",
    extra=("Disclosure:", "Chmltech provides process engineering services to H2M. Its score uses public information only, against the same rubric as every other company.")))
add(profile(9, INNOVATORS,
    "Maia grows mushroom mycelium in bioreactors and turns it into protein ingredients for food makers. The technology began as an entry in the Deep Space Food Challenge.",
    "mycelium can be harvested in about seven days, against 18 months to raise a cow, according to "
    + L("The Tyee", "https://thetyee.ca/WhatWorks/2025/01/13/Revolutionary-Approach-World-Protein-Problem/") + ". It closed an "
    + L("oversubscribed $3.75 million seed round", "https://www.greenqueen.com.hk/?p=83632")
    + " in January 2026 and was a Startup Venture finalist at the 2026 Canadian Cleantech Awards.",
    "larger fermentation capacity and long-term supply contracts.",
    "alternative-protein demand has cooled, and fermentation capacity is costly to build."))
add(profile(10, INNOVATORS,
    "Carbonyx, from UBC's Berlinguette lab, uses electricity and water to speed up carbon mineralization in waste rock, while recovering minerals it can sell.",
    "its CEO calls it \"a carbon removal company disguised as a materials company\". Selling products as well as credits could free carbon removal from depending on credit buyers alone. It raised a "
    + L("$1.2 million pre-seed round", "https://betakit.com/carbonyx-raises-1-2-million-to-turn-mining-waste-into-usable-materials/") + " in 2026 to build a demonstration unit.",
    "first demonstration reactor data.",
    "it is the earliest-stage company in this article."))

# ---- list 3: superstars ---------------------------------------------------------------------------------
add("<h2>Top 10 B.C. next superstar clean tech companies</h2>")
add("<p>Chmltech's pick for B.C.'s next clean tech superstar is SenseNet, the North Vancouver wildfire-detection company that tripled its monitored area in a year. "
    "By superstar we mean a company with a believable path to becoming a billion-dollar global leader: a large market, fast growth, serious investors and customers outside Canada. "
    "This list weighs growth signals such as revenue, footprint and the size and quality of recent rounds more than plants or patents. "
    "Like Cleantech Group and Foresight Canada, we count climate adaptation, such as wildfire technology, and resource-efficient food production as clean tech.</p>")
add("<p>Wildfire (three companies), food production (three) and mining (one) account for seven of the ten. These sectors face labour shortages, climate damage and rising demand at the same time, and B.C. knows all three first-hand. "
    "The top three have each raised $40 million or more (Canadian or U.S. dollars) in a single financing and sell in several countries.</p>")
add(chart(SUPERSTARS, "SenseNet leads the superstars at 92 of 100",
          "Superstar score: market size, growth momentum, capital, global reach, defensibility", 3, "next superstars"))
SM = ["Wildfire detection and intelligence", "Robotic mushroom harvesting", "Sensor-based ore sorting for copper and other metals",
      "Precision orchard pest control with pheromones", "Irrigation automation retrofits", "Autonomous drone swarms for wildfire suppression",
      "Hydrogen production and truck fuelling network", "Verification platform for nature restoration",
      "All-electric energy-recovery ventilation", "AI forecasting and lightning reduction"]
SW = ["U.S. expansion after its Series B", "Robot output and new countries", "New mine contracts as copper tightens",
      "Growth under its new CEO", "Acreage growth and a Series A", "First paid operational deployments",
      "North Vancouver liquefier and heavy-duty station use", "Corporate buyers of verified restoration",
      "Volume in schools, care homes and retail", "B.C. field-trial results"]
add(table(["Rank", "Company", "B.C. base", "Market", "What to watch in 2027"],
          [[rk(SUPERSTARS, i), n, c, SM[i], SW[i]] for i, (n, c, _) in enumerate(SUPERSTARS)]))

add(profile(1, SUPERSTARS,
    "SenseNet combines AI cameras, ground gas sensors and satellite data to spot wildfires early and give agencies live intelligence on them.",
    "in November 2026 it announced a " + L("US$43 million Series B financing, including venture debt,", "https://betakit.com/as-wildfire-activity-heats-up-sensenet-has-fuelled-up-to-expand-south-of-the-borde/")
    + " to grow in the U.S. In one year its monitored area "
    + L("grew from 130 million to more than 450 million acres", "https://www.tdworld.com/wildfire/news/55422057/sensenet-raises-43-million-to-expand-wildfire-intelligence-operations")
    + ", and it has bought a U.S. competitor. Foresight Canada named it to the "
    + L("2025 Foresight 50", "https://betakit.com/carbonova-sensenet-xatoms-among-cleantech-startups-named-to-latest-foresight-50/")
    + ", its list of Canada's most investible clean tech companies. Wildfire costs keep rising for governments, utilities and insurers.",
    "U.S. utility and state contracts, and how it folds in the acquired business.",
    "public-sector buyers move slowly, and the detection field is getting crowded."))
add(profile(2, SUPERSTARS,
    "4AG builds AI robots that pick and trim commercial mushrooms around the clock, a job that is hard to staff.",
    "harvesting can be " + L("up to half of production cost", "https://bcbusiness.ca/business/tech-science/4ag-robotics-b-c/")
    + " on Western mushroom farms, in a global market heading past $70 billion by 2030. It closed a "
    + L("$40 million Series B", "https://www.aap.com.au/aapreleases/cision20250729ae39108")
    + " led by Astanor and Cibus Capital, and its robots already work on farms in " + L("five countries", "https://www.cbc.ca/1.7600813")
    + ". It is proof that a global hardware company can be built outside Metro Vancouver.",
    "factory output in Salmon Arm and new features such as punnet packing and disease detection.",
    "hardware scale-up eats cash, and each new farm layout needs field service."))
add(profile(3, SUPERSTARS,
    "MineSense fits sensors to shovels and conveyors so mines can tell ore from waste in real time and stop sending waste rock to the mill.",
    "declining ore grades make every tonne of rejected waste valuable, and copper demand is rising. Its "
    + L("US$42 million Series E", "https://fasken.com/en/solution/clientwork/2022/12/minesense-technologies-closes-us$42-million-series-e-financing")
    + " was led by J.P. Morgan.",
    "new copper mine contracts and expansion into nickel, zinc and iron ore.",
    "mining sales cycles are long, and its last public round was in 2022."))
add(profile(4, SUPERSTARS,
    "Semios combines in-orchard sensors and cameras with remotely controlled pheromone dispensers, which disrupt pest mating instead of spraying insecticide. It also sells frost, water and farm-management software.",
    "it pioneered variable-rate pheromone mating disruption and now serves growers on "
    + L("more than 100 million acres in five countries", "https://blog.semios.com/semios-ceo-amie-thesingh")
    + ", through brands that include Agworld, Altrac and Greenbook. It has been named to the "
    + L("Global Cleantech 100", "https://www.semios.com/about") + ", has raised over "
    + L("US$200 million", "https://www.cbinsights.com/company/semiosbio-technologies")
    + " including a $100 million round led by Morningside, and appointed former Cargill and Wilbur-Ellis executive Amie Thesingh as "
    + L("CEO in September 2025", "https://www.thepacker.com/news/people/amie-thesingh-joins-semios-group-ceo") + ".",
    "growth under the new CEO and wider use of pheromone and water tools beyond tree fruit, nuts and vines.",
    "it was founded in 2010 and its last disclosed round was years ago, so we scored growth momentum and capital lower than its reach."))
add(profile(5, SUPERSTARS,
    "Verdi retrofits existing farm irrigation with app-controlled smart devices, so growers can schedule and verify watering remotely.",
    "it automates irrigation on " + L("more than 5,000 acres", "https://techcouver.com/2025/05/15/verdi-to-scale-irrigation-automation-across-north-america/")
    + " for some of the world's largest food and beverage companies, and a co-founder says revenue "
    + L("quadrupled", "https://techcouver.com/2025/09/18/genome-bc-growth-capital-wo-startups-innovating-agtech/")
    + " after its 2025 seed round. Water scarcity makes this a global market.",
    "acreage growth and a Series A round.",
    "its funding to date is small for the market it targets."))
add(profile(6, SUPERSTARS,
    "FireSwarm automates swarms of ultra-heavy-lift drones to fight wildfires, including at night and when crewed aircraft are grounded.",
    "Cleantech Group named it to the " + L("2026 Cleantech 50 to Watch", "https://www.generation-nt.com/communiques-presse/fireswarm-solutions-recognized-globally-among-cleantech-group-eur-2083052")
    + ", and it was one of five " + L("finalists in the $11 million XPRIZE Wildfire", "https://www.aap.com.au/aapreleases/globenewswire9648888/")
    + " autonomous track, though it did not place in the September 2026 results. Detection tells crews where a fire is; FireSwarm aims to put it out.",
    "first paid operational deployments.",
    "aviation rules for heavy autonomous drones are still being written."))
add(profile(7, SUPERSTARS,
    "HTEC designs, builds and runs hydrogen production and fuelling for trucks, buses and cars.",
    "it has major public backing: a "
    + L("$337 million Canada Infrastructure Bank loan", "https://cib-bic.ca/en/medias/articles/cib-invests-337-million-towards-hydrogen-production-and-refuelling-network-in-western-canada/")
    + " for up to 20 stations, plus " + L("$49 million", "https://www.canada.ca/en/innovation-science-economic-development/news/2025/03/investing-in-canadas-hydrogen-potential.html")
    + " toward a $472 million plant that will liquefy 15 tonnes a day of byproduct hydrogen in North Vancouver.",
    "use of its first heavy-duty station in Tsawwassen and progress on the liquefier.",
    "fuel cell truck adoption has been slower than planned, and stations need trucks to pay off."))
add(profile(8, SUPERSTARS,
    "Veritree, spun out of the apparel brand Tentree, gives companies a platform to fund and verify tree-planting and other restoration projects with drones, LiDAR and field data.",
    "buyers of nature-based climate claims now demand proof. It passed "
    + L("100 million trees pledged", "https://betakit.com/tentree-spinout-veritree-announces-9-1-million-cad-series-a-to-help-companies-manage-nature-restoration-projects/")
    + " on its platform and raised a $9.1 million Series A.",
    "large corporate buyers and links with carbon and biodiversity credit standards.",
    "demand depends on companies keeping their nature commitments in a cooler climate-spending market."))
add(profile(9, SUPERSTARS,
    "Oxygen8 makes compact, all-electric ventilation units that use a membrane to recover energy while bringing in 100% fresh air, one unit per zone instead of big rooftop equipment.",
    "cleaner indoor air and building electrification are both moving into building codes. It was a "
    + L("2025 Foresight 50 honouree", "https://foresightcac.com/article/oxygen8-maximizing-business-productivity-through-sustainability")
    + ", integrates with Daikin heat pumps and names Aritzia and JPMorgan Chase among its partners.",
    "volume in schools, seniors' care and retail.",
    "it discloses little on revenue or funding, so we scored it cautiously."))
add(profile(10, SUPERSTARS,
    "Skyward uses AI to forecast high-risk thunderstorms, then seeds them with a material meant to stop lightning from reaching the ground.",
    "lightning caused " + L("70% of B.C. wildfire starts and 97% of area burned", "https://treefrogcreative.ca/?p=366283")
    + " in 2024. If the method works, the market is enormous. B.C. is funding a "
    + L("$1 million field trial", "https://www.ctvnews.ca/vancouver/article/bc-invests-1-million-in-lightning-reduction-technology-in-bid-to-reduce-fires/")
    + " assessed by the BC Wildfire Service.",
    "published field-trial results.",
    "if the trial cannot show a clear effect, the business case falls away.",
    extra=("Why it ties for last:", "independent scientists have " + L("questioned its claims", "https://www.technologyreview.com/2026/03/03/1133848/this-startup-claims-it-can-stop-lightning-and-prevent-catastrophic-wildfires/amp/")
           + ", and it has not yet published field data. This is the highest-risk, highest-reward pick on the list.")))

# ---- closing sections -----------------------------------------------------------------------------------
add("<h2>Honourable mentions</h2>")
add("<ul><li><strong>Close to the leaders list:</strong> Ekona Power, Ionomr Innovations and Hydron Energy narrowly missed on commercial pull. All three appear in the innovators list.</li>"
    "<li><strong>Just outside the innovators list:</strong> Lite-1, which grows dyes with microorganisms and was named again to the "
    + L("2026 Foresight 50", "https://foresightcac.com/announcement/foresight-50-canadas-top-cleantech-companies-selected-by-climate-investors") + ", came close.</li>"
    "<li><strong>The next wave:</strong> 19 of the 50 companies on the "
    + L("2025 Foresight 50", "https://techcouver.com/2025/11/05/bc-ventures-named-to-2025-foresight-50/")
    + " are from B.C., including Sustaero, Atlas Power Technologies and Fuse Power Management. Expect some of them on these lists by 2028.</li></ul>")
add("<h2>Three themes behind the lists</h2>")
add("<ol><li><strong>Carbon removal is becoming a real market.</strong> Microsoft is a buyer from three of the ten leaders, and Ottawa now runs its own "
    + L("standing offer for removal credits", "https://www.gasworld.com/story/canadian-government-to-buy-carbon-offsets-covering-dac-ccs-beccs/2264482.article/")
    + ". B.C. leads with three distinct routes: filters (Svante), mill retrofits (CO280) and mineralization (Arca).</li>"
    "<li><strong>The battery midstream is moving to B.C.</strong> Refining (Mangrove, Saltworks), cathode (Nano One) and second life (Moment) are the steps between the mine and the cell where Canada had little capacity.</li>"
    "<li><strong>Power demand from data centres is pulling clean tech.</strong> Moment sells storage to data centres, and big technology firms such as Microsoft are among the largest buyers of carbon removal.</li></ol>")
add("<h2>What this means for B.C. SMEs</h2>")
add("<p>Every plant on these lists needs local fabricators, instrument and control suppliers, engineering firms, logistics and maintenance. "
    "If your firm serves process industries, these companies and their EPC contractors are customers to approach in 2027. "
    "Several of them grew with public programs such as PacifiCan, NRC IRAP and B.C.'s Integrated Marketplace, which also fund SMEs. "
    'Chmltech\'s free <a href="../funding.html#match">Funding Match assessment</a> shows which programs a business qualifies for.</p>')
add('<p><strong>Building or scaling a clean tech process?</strong> Chmltech\'s process engineers prepare design bases, mass and energy balances and FEED packages that hold up to investor and lender review. '
    '<a href="../book.html">Book a strategy call</a>.</p>')
add("<h2>About this ranking</h2>")
add("<ul><li><strong>Data:</strong> public sources as of 9 December 2026, linked in each profile. Private companies disclose less, so some scores rest on partial information.</li>"
    "<li><strong>Scope:</strong> companies headquartered in B.C. Some, such as Nano One, operate plants elsewhere. Xatoms (Toronto) and Terra CO2 (Golden, Colorado), sometimes listed as Vancouver-based, were not considered. "
    "Corvus Energy, which has a large Richmond plant but is reported as Norway-based, and Ecoation, acquired by Biobest in 2025, were also left out. Ostara, founded in Vancouver, is now "
    + L("listed as based in St. Louis, Missouri", "https://www.fertilizerdaily.com/directory/ostara/") + ", so it was not ranked.</li>"
    "<li><strong>Independence:</strong> no company paid to appear; client relationships are disclosed. Chmltech provides process engineering services to H2M (innovators, rank 8), which was scored on public information only.</li>"
    "<li><strong>Not investment advice:</strong> the scores are Chmltech's editorial judgment on each company's prospects in 2027, not a view on any share price.</li></ul>")


def src_label(text, url):
    host = urlparse(url).netloc.replace("www.", "")
    return f"{host}: {text[:1].upper() + text[1:]}"


body = "\n".join(B) + "\n<h2>Sources</h2><ul>" + "".join(
    f'<li><a href="{E(u)}" rel="noopener" target="_blank">{E(src_label(t, u))}</a></li>' for t, u in SOURCES) + "</ul>"

article = {
    "slug": SLUG,
    "title": "Top 10 B.C. Clean Tech to Watch in 2027",
    "desc": "Chmltech's 2027 rankings of B.C. clean tech: ten leaders led by Svante, ten innovators led by pH7 Technologies, and ten next superstars led by SenseNet.",
    "cats": ["economy-outlook", "esg"],
    "tags": ["clean tech", "British Columbia", "carbon capture", "lithium", "hydrogen", "battery storage", "wildfire technology", "2027 outlook"],
    "body": body,
    "date": "2026-12-09",
    "author": "Quak Foo Lee",
    "read": f"{max(1, round(len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', body, flags=re.S).split()) / 230))} min read",
    "cover_label": "Clean tech",
    "related": ["canada-sme-outlook-2027", "clean-hydrogen-itc-explained-for-plant-owners", "canadian-sectors-2026-who-gains-and-who-is-squeezed"],
}
json.dump(article, open(os.path.join(ROOT, "content", "articles", SLUG + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(SLUG, article["read"], len(SOURCES), "sources")
