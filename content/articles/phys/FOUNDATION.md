# Physical AI series: shared foundation (V1, December 23, 2026)

Nine agents write nine articles at the same time. This file is the contract that makes them read as one series. Read it all first.

## The series
Chmltech Insights articles (chmltech.com), author Quak Foo Lee, for **owners and managers of Canadian small and mid-sized manufacturers, and plant engineers**. They are smart and busy and are not roboticists. The promise: *what is real, what it costs, what to do first*, with every claim labelled by its evidence.

Three journal papers on the site already cover this field in academic depth. **The series is the plain-language, practical companion: do not restate the papers, link to them for depth** (`P.journal("j1")`). Text versions to read:
- j1 `/tmp/physical-ai-foundations-.txt` (foundations, sim-to-real) for Parts 1-3
- j2 `/tmp/physical-ai-in-process-p.txt` (process plants, inspection, manipulation, control) for Parts 4-6
- j3 `/tmp/safety-reliability-and-e.txt` (safety, reliability, economics) for Parts 7-9

## Shared vocabulary (use these words, with these meanings)
- **Physical AI**: a system that senses the real world, decides with a learned model, and acts through machinery, in a loop. If it only looks (a camera that flags defects for a person) it is not Physical AI in this series; if it only repeats a fixed program it is not either.
- **Traditional automation**: fixed program, known part, known position. **Digital twin**: a live model of an asset; it informs, it does not act. **AI agent**: software that acts in software.
- **Learned policy** (first use: "learned policy, the trained model that decides each movement"). **VLA**: vision-language-action model. **World model**: a learned model that predicts what happens next. **Sim-to-real gap**: the drop in performance between simulation and site.
- **Intervention**: a person has to help. **Intervention share**: share of a person's time spent helping while the robot runs.
- **Operating domain**: the parts, places, lighting, speeds and people the system is meant for.
- Mobile robot = AMR. "Humanoid" = two arms and two legs. "Quadruped" = four-legged. Spell out each acronym once per article.

## Evidence badges (the series' signature)
`P.ev(stage, who)`: stage = `production` (doing routine paid work at a site), `pilot` (real site, limited time or scope), `announced`, `research` (lab or paper). who = `user` (the operating company says so), `independent` (a third party measured or a journalist/researcher reported it first-hand), `vendor` (the supplier says so). Put a badge on each named deployment. Never upgrade: a signed contract is not production; a news story repeating a press release is still `vendor`. Part 7 owns the full explanation; other parts give it one sentence and link Part 7.

## One example shop
A 45-person metal fabricator in Vancouver (cutting, bending, welding, machining, finishing), two 8-hour shifts, 250 days, labour CA$40 an hour all-in. Call it "the example shop"; no name. All numbers come from `pmodel.py`. Part 6 uses a small process plant in Vancouver instead ("the example plant").

## Who owns what (say it once, in one part; elsewhere one sentence and a link)
| Part | Owns | Leaves to others |
|---|---|---|
| 1 | Definition, sense-decide-act loop, differences from automation / twin / agent, why now, a "is this Physical AI?" test | How it learns (2), evidence (7) |
| 2 | How policies learn: demonstration, trial and error, VLA, world models, data, speed; what to ask a vendor about training | Simulation gap (3) |
| 3 | Simulation, synthetic data, sim-to-real gap, why demos fail, site acceptance test design (rule of three), per-step compounding | Payback (9) |
| 4 | Which shop task fits: tending, welding, bin picking, finishing, assembly, inspection-and-act; the fit scorecard | Moving material (5), prices (9) |
| 5 | AMR vs autonomous forklift vs humanoid for moves; floor, traffic, integration conditions | Warehouse automation payback (link the existing post automation-roi-for-sme-warehouses-robots-pick-to-light-and-vertical-lifts), prices (9) |
| 6 | Inspection robots in process plants: rounds, confined space, gas, thermal; hazardous areas; drones rules in Canada | Learned process control (link j2) |
| 7 | The evidence: named deployments, hours, parts, limits, what is unknown; how to read a claim | |
| 8 | Hazards, ISO 10218:2025, collaborative work, ISO/CD 25785-1, Canadian duties (CSA Z434, WorkSafeBC), cybersecurity, who is responsible, pre-purchase checklist | |
| 9 | All prices, buy/lease/wait, payback model, funding pointers, 90-day pilot with go/no-go gates | |
**No part except 9 states prices or payback periods.** No part except 7 lists deployments at length (max three named examples elsewhere).

## Verified facts anyone may use (keys are in `P.SHARED`)
- `statcan`: robotics adoption in Canada, **2022**: small enterprises (10-99 employees) 1.6%, medium (100-249) 5.3%, large (250+) 9.1%; manufacturing 8.4%; all surveyed industries 2.0%. Obstacles rated high: recruiting qualified staff 25.2%, low return or long payback 21.4%, lack of training 20.2%. Always say "2022". North and West regions 0.9%, Ontario 3.0%.
- `ifr26`: 603,307 industrial robots installed in 2025 (+11%); operational stock 5,079,078 (+9%). `euronews` (citing IFR): only about 7,000 humanoids sold worldwide in 2025 for industrial and professional use.
- `figbmw` (vendor): Figure 02 at BMW Spartanburg: 11 months, 1,250+ hours, 90,000+ parts loaded; then retired. `bmw03` (user): BMW says it supported 30,000+ X3s over **ten** months, sheet-metal loading for welding. Say "about ten to eleven months" or give both.
- `tmmc`, `tmmcams`: Toyota Motor Manufacturing Canada signed a robots-as-a-service agreement for Digit on Feb 19, 2026 after a year-long pilot; reported as seven robots at Woodstock, Ontario. The signing is confirmed; results are not published.
- `digit5` (vendor): 100,000 totes moved at GXO, about 98% on-task accuracy.
- `fp`: F&P Manufacturing (Tottenham, Ontario) runs Autonomique's software on semi-humanoid robots assembling chassis and suspension parts, described as beyond pilot; no output or cost figures published.
- `iso1`, `iso2`: both parts of ISO 10218 reissued in 2025. `iso25785`: committee draft; comment period closed July 8, 2026; **not a published standard**.
Verify anything else yourself on the web, preferring primary sources (company, regulator, standards body, peer-reviewed paper). If you cannot verify it, leave it out. Never invent a number, quote or source. Paraphrase; no quotation longer than 14 words and at most one per source.

## Voice
Plain Canadian English (labour, centre, but "program"). Short sentences, concrete nouns, "you". Lead each section with its point. No hype, no filler, no em dashes, no rhetorical-question chains, no "not X but Y" flourishes, no bolded run-in on every bullet. Say plainly when the honest answer is "wait" or "nobody has published this". Tables where the reader compares; prose otherwise. Do not mention BDC, Chmltech clients or Burnaby. No sales pitch.
**1,500 to 2,200 words** (build.py prints the count). Parts must not share one skeleton: open with the thing that matters for your part (a scene, a decision, a number, a failed demo), and vary the section order.

Must have, in some order: opening that says what the reader will be able to decide; the content; one interactive figure; one or two static SVG figures or tables; "What to do this month" or equivalent with three to five actions; `P.takeaway(...)`; `P.series_list(n)`; `@@SOURCES@@`; `P.NOTE`.

## Technical contract
You are in the site repo, `/home/claude/quakfoolee-dotcom/chmltech-website`. Write ONLY these files (N = your part):
- `content/articles/phys/pN.py`: `import pcommon as P, pmodel as M`; `SOURCES = {"key": (title, url)}` for your own sources with keys prefixed `pN_`; `META = dict(desc=<=155 chars, cats=[...], tags=[6-8], related=[two or three part numbers], journal=["j1"])`; `def body(): return f"""{P.CSS}<link rel="stylesheet" href="../assets/css/physN.css"> ... """`. cats: `["artificial-intelligence", "operational-efficiency"]`; Part 6 `["process-engineering", "artificial-intelligence"]`.
- `assets/js/physN.js` and `assets/css/physN.css` (all selectors under `.phN`; all ids start `phN-`). Load the script with `<script src="../assets/js/physN.js" defer></script>` at the end of the body, or `P.js3d("physN")` when it uses three.js r128.
Do not edit any other file, do not run git, do not touch insights.html. Mention other parts as `P.link(n)`; `P.cite("key")` after the claim it supports.
Build and check: `python3 content/articles/phys/build.py N && python3 content/articles/phys/check.py N`. Then **Read your screenshots** and fix what you see. Two CPU cores are shared by nine agents: run the check a handful of times, not dozens.
Numbers computed in text must come from Python in pN.py (pmodel), not typed by hand, and the JS must give the same values.

### Figures
- Interactive figure: `<figure class="ph-fig phN" id="phN">` with `.ph-box`, `.ph-stagebox`, `.ph-panel`, `.ph-btn`, `.ph-cells`, `.ph-say` from phys.css; or a light `.oee-calc` calculator with `.oee-tiles` (see `assets/css/oee.css`, `content/articles/cyber_part2_article.py`). Good 3D reference: `assets/js/wh3d8.js` with its markup in `content/articles/wh8_articles.py`.
- If it animates: plays and loops by itself, **no play/pause buttons**; stops touring when the reader picks something and resumes after a minute; respects prefers-reduced-motion; runs only when on screen; canvas DPR capped at 2. Keyboard-usable buttons with aria-pressed; canvas/SVG has an aria-label; `aria-live="polite"` on the explanation. Works at 390 px wide. A no-WebGL fallback for 3D.
- Static figures: `P.fig(P.svg(label, w, h, inner), n, caption)`, full text-column width. The owner has corrected arrows many times: **right-angle connectors only, box edge to box edge, the line ends at the midpoint of the arrowhead's flat back, no arrowhead on a corner, no line crossing a box or a label, no overlapping text.** Text at least 12 px in a 760-wide viewBox. No "drawn by the author" lines.
- Colours: P.NAVY, BLUE, GREEN, GREEND, ORANGE, PURPLE, RED, MUTED. Do not rely on colour alone.
- Generic machines only: no brand's robot likeness, logo or product look.
- Number figures and tables from 1 in reading order; every table has `P.cap(n, "...")` above it.

## Report back (short)
Word count; the interactive figure in one line; each own source with what it supports and whether you opened the page or only saw a search snippet; anything you could not verify; anything another part must agree with.

## Corrections (V1.1, from Part 7's source check; these override anything above)
- BMW itself confirms the Figure 02 figures (`bmwlej`: about 1,250 hours, 90,000+ parts, ten months) and calls it a **pilot**: label pilot/user, never "in production". Figure 03: announced/user. Leipzig: announced/user.
- Digit at GXO: production/vendor. Digit at Toyota Canada: pilot/user (contract signed; start of the contracted work not confirmed). F&P with Autonomique: production/vendor.
- DHL Stretch: production/user. Conagra Spot: pilot/user. AB InBev Leuven Spot: production/vendor. Suncor haul trucks: production/user. Amazon stowing arms: pilot/user.
- Look-only robots: Part 6 states whether an inspection robot counts as Physical AI (it does when it decides its own movement with a learned model; a fixed camera does not).
