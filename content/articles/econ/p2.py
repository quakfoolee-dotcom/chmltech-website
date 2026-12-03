"""Canada SME outlook series, Part 2: tariffs and trade (US regimes, what CUSMA still protects, Canada's response,
relief, diversification, China and new agreements, an exposure check)."""
import data as D
from ecommon import (Fig, callout, stats, slider, calc, kpi, plink, cite, svg_open, txt, rect, line, circle, C)

SLUG = "us-tariffs-2026-what-canadian-smes-need-to-know"
TITLE = "US Tariffs in 2026: What CUSMA Still Protects and How Canadian SMEs Can Check Their Exposure"
DESC = ("The US tariff layers on Canadian goods in 2026, what CUSMA still protects, Canada's counter-tariffs and relief, "
        "and a line-by-line exposure check for SMEs.")
TAGS = ["US tariffs Canada 2026", "CUSMA", "Section 232", "Section 338", "counter-tariffs", "tariff remission", "export diversification"]
READ = 12

f = Fig()

EVENTS = [  # (day of 2026 from 1 Jan, date, label, kind)
    (95, "6 Apr", "US metal tariffs move to the full value of goods", "us"),
    (204, "24 Jul", "10% Section 301 tariff (CUSMA goods exempt)", "us"),
    (233, "22 Aug", "50% Section 338 tariff on listed goods", "us"),
    (250, "8 Sep", "Canada's counter-tariffs on about $20B of US goods", "ca"),
    (257, "15 Sep", "Section 338 now stacks on Section 232", "us"),
    (271, "29 Sep", "US import bans on some dairy, alcohol, sugar goods", "us"),
    (312, "9 Nov", "Canadian tariff relief extended to June 2028", "ca"),
    (365, "1 Jan 2027", "Scheduled: US furniture 30%, cabinets 50%", "sched"),
    (365, "1 Jan 2027", "Threatened: 50% on vehicles, parts, steel", "threat"),
]


def fig_timeline():
    w, h = 760, 500
    s = svg_open(w, h, "Canada-US tariff measures in 2026 and scheduled or threatened changes for 1 January 2027")
    ax, y0, y1 = 130, 30, 430                       # vertical time axis, 1 Mar 2026 (top) to 1 Jan 2027 (bottom)
    Y = lambda d: y0 + (d - 60) / (365 - 60) * (y1 - y0)
    s += rect(ax - 3, Y(60), 6, Y(365) - Y(60), C["light"], 3)
    for d, m in [(60, "Mar 2026"), (121, "May"), (182, "Jul"), (244, "Sep"), (305, "Nov"), (365, "Jan 2027")]:
        s += line(ax - 10, Y(d), ax - 4, Y(d), C["grey"], 1.2) + txt(ax - 16, Y(d) + 4, m, 12, C["mute"], "end", "600")
    col = {"us": C["red"], "ca": C["navy"], "sched": C["amber"], "threat": C["amber"]}
    last, seen = -99, set()
    for d, date, lab, kind in EVENTS:
        yd = Y(d)
        ly = max(yd, last + 22)                    # labels stack 22 units apart; each dot stays at its true date
        last = ly
        hollow = kind == "threat"
        r = 6
        if d in seen:                              # second event on the same day: dot drawn beside the first
            cx = ax + 14
        else:
            cx = ax
        seen.add(d)
        s += f'<path d="M{cx + r + 2:.1f},{yd:.1f} L{ax + 26:.1f},{yd:.1f} L{ax + 34:.1f},{ly:.1f} L{ax + 42:.1f},{ly:.1f}" fill="none" stroke="{col[kind]}" stroke-width="1.2"/>'
        s += circle(cx, yd, r, "#fff" if hollow else col[kind], col[kind] if hollow else "#fff", 2.5 if hollow else 2)
        s += txt(ax + 48, ly + 4.5, f"<tspan font-weight='700'>{date}</tspan>   {lab}", 13, C["ink"])
    for k, (lab, c, hol) in enumerate((("US measure", C["red"], False), ("Canadian measure", C["navy"], False),
                                         ("Scheduled change", C["amber"], False), ("Threatened, not proclaimed", C["amber"], True))):
        s += circle(48 + k * 175, 486, 6, "#fff" if hol else c, c if hol else "none", 2 if hol else 0) + txt(60 + k * 175, 490, lab, 12)
    return s + "</svg>"


def fig_exporters():
    w, h = 760, 170
    s = svg_open(w, h, "Canadian goods-exporting enterprises by destination, 2024")
    x0, x1, y = 20, 740, 46
    us_only, both = 65.9, 85.7 - 65.9
    other = 100 - 85.7
    W = x1 - x0
    segs = [(us_only, C["red"], "US only"), (both, C["blue"], "US and other markets"), (other, C["teal"], "Other markets only")]
    x = x0
    for v, col, lab in segs:
        wv = W * v / 100
        s += rect(x, y, wv, 46, col, 0) + txt(x + wv / 2, y + 29, f"{v:.1f}%", 15, "#fff", "middle", "700")
        x += wv
    lx = x0
    for v, col, lab in segs:                       # legend row below the bar, so labels never collide
        s += rect(lx, 112, 14, 14, col, 2) + txt(lx + 20, 124, lab, 13, C["ink"], "start", "600")
        lx += 40 + len(lab) * 8
    s += txt(x0, 28, "Share of Canada's 48,036 goods-exporting enterprises, 2024", 12.5, C["mute"])
    s += txt(x0, 156, "85.7% sold to the United States; only 34.1% sold anywhere else.", 13, C["ink"], "start", "600")
    return s + "</svg>"


T_REGIMES = f.table(
    ["US measure", "Products", "Rate", "Does CUSMA protect you?"],
    [["Section 301 (since 24 July)" + cite("bc_tariff"), "Most goods", "10%", "<b>Yes</b>, if the good qualifies under CUSMA and you claim it"],
     ["Section 232, steel, aluminum, copper" + cite("tcs_faq"), "Metals and listed products that contain them", "15% to 50% on the full value; 10% if at least 85% US metal; exempt under 15% metal by weight", "No"],
     ["Section 232, vehicles and parts" + cite("tcs_faq", "pwc_232"), "Cars, light and heavy trucks; parts", "25%", "Partly: CUSMA vehicles pay only on non-US content; CUSMA-qualifying parts are currently outside the duty"],
     ["Section 232, wood" + cite("lv_wood"), "Softwood lumber; upholstered furniture; kitchen cabinets and vanities", "10%; 25% rising to 30%; 25% rising to 50% on 1 January 2027", "No"],
     ["Section 338 (since 22 August)" + cite("pwc_338", "wh_338", "dwt_338"), "About 550 listed lines at launch, well beyond dairy, alcohol and vehicles; lists amended on 15 September and 30 October", "50%, added to other tariffs; since 15 September also on top of Section 232 where applicable" + cite("tcs_faq"), "<b>No</b>: applies whatever the CUSMA status"],
     ["Section 338 import bans (since 29 September)" + cite("tcs_faq"), "Motorcycles, alcoholic beverages, dairy ingredients and whey, molasses and sugar-processing products, non-alcoholic beer", "Banned", "<b>No</b>"]],
    "The layers of US tariffs on Canadian goods at the end of 2026. Rates and lists change often: check your own tariff lines before quoting.",
    num_cols=[], cls="prose", foot="Softwood lumber also pays separate US anti-dumping and countervailing duties. Summary for orientation only, not customs advice.")

T_CHINA = f.table(
    ["Product", "Chinese tariff status, end of 2026"],
    [["Canola meal, peas", "100% tariff suspended until the end of 2028" + cite("china_ext")],
     ["Lobster, crab", "25% tariff suspended until the end of 2028" + cite("china_ext")],
     ["Canola oil", "100% tariff still applies" + cite("china_oil")],
     ["Canola seed", "Tariffs still apply" + cite("china_oil")]],
    "Where the Canada–China thaw stands for the main affected farm and seafood exports.", num_cols=[])

CALC = calc(
    "Calculator: how much could US tariffs cost you?",
    "Estimate the US duty on your sales and how much of it lands on your margin. The US importer of record pays the duty, "
    "but many Canadian suppliers end up sharing it through price cuts. Use your own tariff-line review for the shares. The 10% Section 301 tariff is applied to the non-CUSMA share of all sales, since it adds to the other tariffs.",
    [("parts", "Machinery parts maker, $5M US sales"), ("food", "Food processor, $2M US sales"), ("wood", "Cabinet maker, $3M US sales")],
    slider("us", "Annual sales to US customers", 0.1, 30, 0.1, 5, fmt="m") +
    slider("gm", "Gross margin on those sales", 5, 60, 1, 28, fmt="pct") +
    slider("s338", "Share on a Section 338 list only (50%)", 0, 100, 1, 20, fmt="pct") +
    slider("s232", "Share under Section 232 only", 0, 100, 1, 30, fmt="pct") +
    slider("sboth", "Share under both, stacked since 15 September", 0, 100, 1, 0, fmt="pct") +
    slider("r232", "Average Section 232 rate", 0, 50, 1, 25, fmt="pct") +
    slider("nc", "Share of all US sales not CUSMA-qualified (10%)", 0, 100, 1, 10, fmt="pct") +
    slider("ab", "Share of the duty you absorb through price", 0, 100, 5, 40, fmt="pct"),
    kpi("o_duty", "US duty on your sales per year", "paid by the importer of record") + kpi("o_rate", "Average duty rate on your US sales", "shares over 100% are scaled down") +
    kpi("o_ab", "Cost to you per year", "the share you absorb") + kpi("o_gm", "Gross margin on US sales after absorbing it"))

BODY = f"""
<p class="lead">For most Canadian SMEs the question is no longer "are there tariffs?" but "which tariff applies to this product, at what rate, and who pays it?" In 2026 the US layered several different tariff regimes on Canadian goods, and CUSMA, the Canada–United States–Mexico Agreement, now protects against only some of them.</p>
<p>This is Part 2 of a six-part series. {plink(1, 'Part 1')} set out the 2026 economy. This part explains the tariff layers, Canada's response and the relief available, where trade is shifting, and how to check your own exposure. {plink(4, 'Part 4')} then looks at which sectors gain and which are squeezed.</p>

{stats([("50%", "Section 338 tariff", "listed goods, since 22 Aug"),
        ("~$20B", "US goods hit by Canada's counter-tariffs", "after the list was trimmed"),
        ("15–50%", "US metal tariffs", "on full value since April"),
        ("30 Jun 2028", "Canadian relief", "extended on 9 Nov"),
        ("65.9%", "Exporters selling only to the US", "2024"),
        ("1 Jan 2027", "Next scheduled US change", "furniture and cabinets")])}

<h2>The year in tariffs</h2>
{f.figure(fig_timeline(), f"Canada–US tariff measures in 2026 and the changes scheduled or threatened for 1 January 2027. The threatened increase on vehicles, parts and steel had not been formally proclaimed when this article was written.{cite('tcs_faq', 'bc_tariff', 'pwc_338', 'ey_counter', 'fin_tariff', 'lv_wood', 'us_jan27')}")}
<p>Three things changed the picture for SMEs. In April, US tariffs on steel, aluminum and copper moved from the metal content of a product to its full value, at rates from 15% to 50%{cite('tcs_faq')}. In July, a 10% tariff under Section 301 took effect, but goods that qualify under CUSMA are exempt{cite('bc_tariff')}. Then on 22 August, after talks collapsed, a 50% tariff under Section 338 took effect on a long list of Canadian goods{cite('pwc_338')}. In September the US went further: from 15 September, Section 338 duties apply on top of Section 232 duties where both cover a product, and from 29 September some products are banned outright{cite('tcs_faq')}.</p>

<h2>The tariff layers, and what CUSMA still protects</h2>
{T_REGIMES}
<p>The most important point for an exporter is in the last column. CUSMA still shields qualifying goods from the general 10% tariff, so documenting origin and actually claiming the preference on every shipment still matters. But CUSMA does nothing against the sector tariffs under Section 232 or the list-based tariffs under Section 338. The White House was explicit that Section 338 duties apply to covered goods whether or not they originate under the agreement{cite('wh_338')}.</p>
<h3>Section 338: not just dairy, alcohol and cars</h3>
<p>The three Section 338 proclamations were framed as responses to Canadian policies on dairy, alcohol and vehicles, but the lists reach much further: chemicals, prepared food and beverages, plastics, metal items and more{cite('cov_338')}, covering about $20 billion of Canadian goods a year{cite('dwt_338')}. Many SMEs that never sell a car or a bottle of wine have products on these lists. The lists have also been amended since August, most recently with effect from 30 October, so check the current annexes, not a summary from the summer.</p>
<h3>Stacking and bans</h3>
<p>Two September changes matter for the most exposed exporters. Goods covered by Section 232 were originally exempt from Section 338; since 15 September the two apply together where both cover a product. And since 29 September the US has banned imports of motorcycles, alcoholic beverages, dairy ingredients and whey products, molasses and sugar-processing products, and non-alcoholic beer{cite('tcs_faq')}. For those products the question is no longer price but market access.</p>
<h3>Metals: read the fine print</h3>
<p>A blanket "50% on steel" is too coarse for quoting. Under the April rules, the rate on covered goods ranges from 15% to 50% of full value; goods with at least 85% US-origin metal pay a reduced 10%; and goods with less than 15% metal content by weight are exempt{cite('tcs_faq')}. For a fabricator, the tariff line and the metal content of each product decide the rate.</p>
<h3>Vehicles and parts are not the same</h3>
<p>Vehicles that qualify under CUSMA pay the 25% tariff only on their non-US content, and CUSMA-qualifying auto parts are currently outside that duty{cite('tcs_faq', 'pwc_232')}. A parts supplier should not apply the vehicle rate to all of its revenue. That could change: in August the US President said tariffs on all Canadian cars, trucks, parts and steel would rise to 50% on 1 January 2027{cite('us_jan27')}. Until an implementing order is published, treat that as a threat to plan for, not the current rate.</p>
<h3>Scheduled changes for 1 January</h3>
<p>Separately, two increases are already scheduled under the wood tariffs: upholstered furniture goes from 25% to 30% and kitchen cabinets and vanities from 25% to 50% on 1 January 2027{cite('lv_wood')}. Cabinet and furniture makers selling into the US should build these into 2027 quotes now.</p>

<h2>Canada's response and the relief for importers</h2>
<p>Ottawa matched the Section 338 tariffs "dollar for dollar". From 8 September, Canadian counter-tariffs of 15%, 25% or 50% apply to US-origin goods, each rate matching the corresponding US rate{cite('ey_counter')}. The list, first announced as covering C$27.6 billion of imports, was trimmed from 874 to 629 tariff items by removing fish and seafood, and now targets about $20 billion of goods{cite('gowling')}.</p>
<p>Counter-tariffs raise costs for Canadian firms that buy US inputs, so relief matters. On 9 November the government extended its general remission of counter-tariffs by one year, to {D.REMISSION_TO}, and widened it to non-steel goods used in mining, quarrying and oil and gas extraction and to goods used by public education entities. At the same time it began phasing out relief on some goods that Canadian producers can supply{cite('fin_tariff', 'ghy_rem')}. Eligibility depends on the product and how it is used, so a remission that applied to one input may not apply to another.</p>
{callout('Importers: check relief line by line', '<p>For each US input, record the tariff classification, country of origin, the counter-tariff that applies and whether your end use qualifies for remission. Relief on some goods ends on fixed dates, starting 1 December 2026. Get a dated landed-cost calculation before you commit to a fixed-price order.</p>', 'warn')}

<h2>Where trade is shifting</h2>
<p>Canada is working to sell more outside the US, but for most exporting SMEs the starting point is a heavy dependence on one market. In 2024, 85.7% of Canada's goods-exporting enterprises sold to the United States, and for 65.9% it was their only export market, the highest share since 2003{cite('sc_exporters')}.</p>
{f.figure(fig_exporters(), f"Canadian goods-exporting enterprises by destination, 2024.{cite('sc_exporters')}")}
<h3>China: a partial thaw</h3>
<p>Relations with China improved in 2026. In November the two countries extended to the end of 2028 China's suspension of tariffs on canola meal, peas, lobster and crab, and Canada extended its tariff waivers on certain Chinese steel and aluminum products not made in Canada{cite('china_ext')}. The thaw is partial: the 100% tariff on canola oil and duties on canola seed remain{cite('china_oil')}.</p>
{T_CHINA}
<h3>New agreements in Asia</h3>
<p>On 14 November Canada concluded negotiations on a free trade agreement with the Philippines and substantially concluded talks with the 11-member ASEAN bloc, a market of nearly 700 million people. Both are aimed at signature in 2027{cite('pm_asean')}. They open doors for 2027 and beyond, but they will not change an SME's sales in the next few months.</p>

{CALC}

<h2>How to check your own exposure</h2>
<ol>
<li><b>List your products by tariff line.</b> For every product you sell to the US, find its US tariff classification and check it against the current Section 232 and Section 338 lists. Do the same for your US inputs against Canada's counter-tariff list.</li>
<li><b>Confirm CUSMA origin on every eligible shipment</b> and make sure the preference is claimed. It is still worth 10% on qualifying goods.</li>
<li><b>Work out the metal content</b> of any product near the Section 232 thresholds: under 15% by weight, or at least 85% US metal, changes the rate.</li>
<li><b>Agree who bears the duty.</b> Review contracts and price lists with US customers: who is importer of record, and how are tariff changes shared?</li>
<li><b>Price the January risk.</b> Run your 2027 quotes with and without the threatened 50% rate if you supply vehicles, parts or steel, and build the scheduled furniture and cabinet increases into your price list.</li>
<li><b>Diversify where the margin works.</b> A new market helps only if shipping, certification, distribution and service costs leave an acceptable margin. Our <a href="../funding.html#match">Funding Match</a> lists export and diversification programs.</li>
</ol>

<h2>Key takeaways</h2>
<ul>
<li>US tariffs now come in layers. CUSMA still protects qualifying goods from the general 10% tariff, but not from the Section 232 sector tariffs, the 50% Section 338 tariffs or the import bans.</li>
<li>Section 338 lists reach far beyond dairy, alcohol and cars. Check your tariff lines, not the headlines.</li>
<li>Metal tariffs depend on metal content; vehicles and parts are treated differently.</li>
<li>Since September, Section 338 stacks on Section 232 where both apply, and some dairy, alcohol and sugar products are banned.</li>
<li>Scheduled for 1 January 2027: furniture to 30%, cabinets and vanities to 50%. Threatened: 50% on vehicles, parts and steel.</li>
<li>Canadian relief from counter-tariffs runs to {D.REMISSION_TO} but is product- and use-specific, with some relief ending sooner.</li>
<li>Two-thirds of goods exporters sell only to the US; new agreements with ASEAN and the Philippines are a 2027 opportunity, not a quick fix.</li>
</ul>
<p><b>Next:</b> {plink(3, 'Part 3, Budget 2026')} looks at the federal budget's capital push, the proposed Productivity Mega Deduction and what they mean for SME investment.</p>
"""

SCRIPT = """
const presets={parts:{us:5,gm:28,s338:20,s232:30,sboth:0,r232:25,nc:10,ab:40},food:{us:2,gm:30,s338:60,s232:0,sboth:0,r232:0,nc:5,ab:50},wood:{us:3,gm:32,s338:0,s232:80,sboth:0,r232:30,nc:5,ab:50}};
function update(){const U=val('us')*1e6,g=val('gm')/100,r=val('r232')/100,nc=val('nc')/100,ab=val('ab')/100;
 let a=val('s338')/100,b=val('s232')/100,c=val('sboth')/100;const tot=a+b+c;if(tot>1){a/=tot;b/=tot;c/=tot;}
 const duty=U*(a*0.5+b*r+c*(0.5+r)+nc*0.10); const cost=duty*ab; const gmNew=(U*g-cost)/U;
 put('o_duty',fmt.money(duty),duty>0?'bad':'good');put('o_rate',fmt.pct(duty/U),'');put('o_ab',fmt.money(cost),cost>0?'bad':'good');put('o_gm',fmt.pct(gmNew),gmNew<g?'bad':'good');}
wireCalc(update,presets);
"""
