# Changelog

## V5.204 — 2026-12-30
- **LLM leaderboard refreshed to December 30, 2026.** 74 models, 19 benchmarks, 711 results (was 72 and 694). No benchmark changed version, and no agent card changed leader.
  - Added: Ling 3.3 Flash (replaces Ling 3.2 Flash, now marked superseded) and Tencent Hy4.1 Flash. Both prices are from secondary sources.
  - Kimi K3.2 Flash: the API is open, so its price ($0.30 / $1.20) is shown and it is no longer marked limited access. New LiveBench and GPQA results and an effort curve.
  - Arena WebDev: Claude Opus 5.6 now has a Max result, so GPT-6.3 Astra's lead is narrow. First Arena Text results for Opus 5.6 and Sonnet 5.6.
  - Artificial Analysis changed its cost per task for several models (Gemini 4 Neon $7.54 to $10.81); scores are the same.
- `collect.py`: token counts of models whose Artificial Analysis score and cost are unchanged are carried over with their own date, so their pages need not be read again.
- Not checked: Artificial Analysis pages of unchanged models. No independent red-team review.

## V5.203 — 2026-12-26
- **Two new free courses (44 in total)**, sources in `content/courses/src/`:
  - **Agentic RAG in Business** (`agentic_rag.py`, `_deep.py`, `_figs.py`): examples from retail, online stores, offices, financial institutions and warehouses.
  - **Agentic RAG in Engineering** (`agentic_rag_eng.py`, `_eng_deep.py`, `_eng_figs.py`): examples from all engineering disciplines.
- Each has 19 lessons, "Go deeper" sections, practice problems with worked answers, four labs including a capstone case, an exam bank of 40 questions (20 drawn) and an Excel workbook.
- **Lesson schematics:** 39 new figures. `_schem.py` draws them and stops the build if text leaves its box, labels overlap or a line crosses a label. New `cschem` style in `course.css`, with a swipe hint on phones.
- **Course player:** two new calculators (`agentic_rag_value`, `eng_cross_check`). They ask for missing or impossible inputs.
- Course cards, topic filter, course finder paths (AI Builder, Process Engineering), practice exam links, sitemap and llms.txt updated.
- **Review:** independent red team checks of both courses and all figures, with fixes applied and verified. The last small wording and layout fixes were tested but not reviewed again. Workbooks were tested in LibreOffice, not in Microsoft Excel. Certificate emails for the new courses were not tested.

## V5.202 — 2026-12-26
- **Four new free SME toolkits (wave 2)**, each with a fictional worked example, an emailed one-page plan (PDF) and a free Excel workbook that gives the same numbers as the page:
  - **Investment Business Case** (`investment-business-case-toolkit.html`): cash flows with NPV, IRR, payback and ROI; best, likely and worst cases with a sensitivity chart and break-even benefit; grants, tax credits and a term loan; risks, a go/no-go checklist and a 90-day plan.
  - **Corporate Strategy & Growth** (`corporate-strategy-growth-toolkit.html`): growth goal and gap, a growth-share portfolio matrix, Ansoff growth options ranked, export markets with Canada's trade agreements (as of December 2026), and make, buy or partner.
  - **Strategic Planning & Execution** (`strategic-planning-execution-toolkit.html`): OKRs with Balanced Scorecard tags and a quality check, a KPI tree that finds the biggest lever, a 13-week plan, a meeting rhythm and a quarterly review score. It can bring in priorities from the Business Strategy Toolkit.
  - **Market & Customer** (`market-customer-toolkit.html`): customer segments ranked, a value proposition canvas with a fit check, a pricing check (volume you can lose or must gain), and sales funnel metrics with CAC and lifetime value.
- All four had an independent red-team review before release (maths re-derived, page and workbook compared on new test cases, claims checked, accessibility, robustness and PDF checks).
- The Toolkits menu now lists eight toolkits on every page; related posts got a sidebar card linking to the new toolkits; sitemap, llms.txt and lastmod updated.
- Report worker **V37** (`content/worker/chmltech-report-worker.js`) adds the report kinds `invest`, `growth`, `execplan` and `market`. No new secrets or bindings. Deploy it in Cloudflare for the four emailed reports to work.

## V5.201 — 2026-12-26
- **Journal Vol. 106, Issue 45: two wording corrections.** Section 2.3 now says "Fact and reference checks", and the data download note says that sources are in the paper's reference list, not in the files. No figure, table or result changed; PDF rebuilt.

## V5.200 — 2026-12-26
- **Journal Vol. 106, Issue 45 revised ("Frontier AI Model Families in 2026"): releases through December 26, 2026.** Same issue and URL; the page shows the revision date and what changed.
  - Added: Claude Opus 5.6 and Sonnet 5.6, Gemini Helium, Muse Glimmer 1.5 and Muse Ember, Mistral 5 Nano and Flash, Voxtral 3.1, Kimi K3.2 Flash, GPT-Ada, Muse Image 2, Muse Video 2 and Muse Realtime Voice, HappyWan, HappyOyster 1.5, Gemini Live 1, Nemotron 3.5 and others. The catalog goes from 172 to 197 releases.
  - **Licensing finding corrected:** Zhipu AI published GLM-5.4's weights on December 23, so eight labs keep their flagship closed and seven publish its weights (was nine and six).
  - New Table 6: at four of eight labs compared, a newer, cheaper model scores level with or above the flagship; at the other four the flagship leads. The workload table is now Table 7.
  - Red-team check done before release and its findings fixed.
  - Arena positions as of December 23; more list prices; Figures 1–4, data download and PDF rebuilt.

## V5.199 — 2026-12-26
- **Journal Vol. 106, Issues 50–54: notes in the model downloads reworded.** The notes on the December 22 version now say "after a check of the model and text". No code or result changed. The V5.198 entry below was shortened.

## V5.198 — 2026-12-26
- **Journal Vol. 106, Issues 41–44 and 46–48: the "Use of AI" paragraph was removed** from the end of each paper, on the pages and in the PDFs, at the author's request (Issues 50–54 were done in V5.197). Their related-article cards also picked up newer papers.
- **Issues 50–54: revision notes reworded.** "A second independent review" is now "a further check of the model and text". The same words were changed in the notes of the five model packages; no code or result changed.

## V5.197 — 2026-12-26
- **Journal Vol. 106, Issues 50–54: the "Use of AI" paragraph was removed** from the end of each paper, on the pages and in the PDFs, at the author's request. Nothing else in the papers changed, so the revision dates stay as they were.

## V5.196 — 2026-12-26
- **Three new Chmltech Online Journal papers: Vol. 106, Issues 63–65, three CFD studies checked against published measurements** (Process Engineering; Division of Clean Energy Technology Innovation). Each has a live looping figure with "Compare all", a downloadable model package and a PDF.
  - **Issue 63, "How Evenly Does a Manifold Share Its Flow?"** (`post/how-evenly-does-a-manifold-share-its-flow-cfd-and-a-sizing-rule`): why the last port gets the most flow, a corrected hand model and an area-ratio rule. Port flows checked against measurement; header pressures are CFD only.
  - **Issue 64, "Temperature Swings at a Mixing Tee"** (`post/temperature-swings-at-a-mixing-tee-what-steady-cfd-cannot-see`): averaged CFD and large-eddy simulation of the Vattenfall benchmark. Not a fatigue assessment, and the paper says that it must not be used to clear a tee.
  - **Issue 65, "Cyclone Separator: Pressure Drop, Swirl and Cut Size"** (`post/cyclone-separator-pressure-drop-swirl-and-cut-size-by-hand-and-by-cfd`): formulas and three turbulence models against one measured Stairmand cyclone. The large-eddy pressure drop changes with the mesh (721 and 925 Pa, 773 measured) and is reported as not converged.
  - Two independent reviews of each paper. The published text carries the fixes from the second review; those last edits have not had a third review.
- Live figure engine (`assets/js/gaslive.js`, `assets/css/gaslive.css`): stacked and time-varying cases, share bars, traces and streaks. Issues 57–59 use the same files and were re-tested.
- Sources: `content/journal/proc/paper_v106_i63.py` to `i65.py`, models in `content/journal/proc/models/{manifold,mixtee,cyclone}/` (solved fields not stored), figures in `content/journal/figure-scripts/`.
- Insights finder: the papers join "Check a design with CFD simulation". Listing counts, search titles, sitemap and llms.txt updated.

## V5.195 — 2026-12-26
- **Journal Vol. 106, Issues 51, 53 and 54 revised after a second independent red team.** Each page shows the revision date and says what changed. The results first reported are unchanged; several conclusions were corrected.
  - **Issue 51, forecast accuracy and inventory cost.** Once an order line costs about 50 cents or more, a better forecast is worth as much as a better safety stock rule, so "rule first" no longer holds everywhere. AI forecasts were also run under weeks of cover, where they save 8%, not 3%. At a ten-week lead time gradient boosting's lead over slow smoothing is too small to be sure of. New: 95% ranges, lot sizes per product (`inventory_V3.py`).
  - **Issue 53, product variety.** The plain choice model fails when tastes follow no pattern over size, finish and top, not when two options are judged as a pair; a term for every variant repairs it. One switching rate cuts too much for three reasons, not one. The best number of variants ran from 4 to 55, not 9 to 48 (`checks_V3.py`).
  - **Issue 54, lighter bracket.** The thickness rule now warns about buckling and has a formula for it. Buckling added for a pin that can tilt (1.4 free, 2.3 at one point, 3.6 held flat). A simple search without AI does as well with 25 simulations; the guided search is better from about 40. The free form's saving in steel cost is withdrawn. Simulations confirmed in CalculiX (`checks_V3.py`, `calculix_V3.py`).

## V5.194 — 2026-12-25
- **Journal Vol. 106, Issues 50 and 52 revised after a second independent red team.** Both pages show the revision date and say what changed.
  - **Issue 52, vehicle routing: two conclusions corrected.** Every plan was made and driven again (`routing_V3.py`). Against the best dispatcher found the free solver saves 3%, not 6% (6% against a simpler one), and averages learned from records do cut late deliveries by themselves (3.1% to 2.2%). In the first version the rule of thumb had been planned with driving about 19% too slow, a hidden margin. New: late stops explained by early closing times, a one-line formula with the order size, a few stops handed over between trucks.
  - **Issue 50, demand forecasting: forecasts unchanged.** Wider ranges that allow for repeated products and shared weeks, all averages reported, corrected explanations of two methods that forecast too little, short-history test repeated.
- Journal generator: a paper can carry its own revision note (`revision_note` in `META`).

## V5.193 — 2026-12-24
- **AI Tools Landscape: December 24, 2026 update (1,022 tools).** Covers launches, acquisitions, renames and shutdowns since the November check; not a re-check of every tool.
  - Added 4 coding agents: Muse Code (Meta), Kimi Code, Sakana Code, Perplexity for Engineering.
  - Retired: remove.bg (standalone site closed December 1, moved into Canva).
  - Renamed: Cursor is now Grok Build (with its cloud agents and Bugbot).
  - Acquired: Cline and Chroma (Replit), Listen Labs (Salesforce), Otterly.AI (team.blue, majority), Smithery (Arcade.dev). Pending: OpenHands (micro1), Zenity (F5), Pigment (SAP).
  - Closing: Google Jules (December 31), Lavender's email coach (December 31), Mem (read-only, closes January 15). Chroma Cloud has closed; the open-source database continues.
- Banner now gives the update date, and a new "What changed" list on the page names every tool added, retired or edited. Menu count updated site-wide.

## V5.192 — 2026-12-24
- **AI Tools Landscape: Smithery marked as acquired.** Arcade.dev announced the purchase on August 5, 2026; Smithery's proxy, API, accounts and hosted connections shut down on October 31, and its free public directory stays online. Vendor, description, pricing (now Free) and status updated from both companies' pages. Vendor changes in MCP & Tool Integration go from 4 to 5 of 19 tools.
- The "added later" note names a category only when every tool in it was added later, not when one tool is re-checked.

## V5.191 — 2026-12-24
- **AI Tools Landscape: brand logos.** 674 of 1,019 tools now show their own icon on the map, in the tool details and in search results; the rest keep their initials. Every icon was fetched from the tool's own website and is shown only to identify the product.
- **Logo workflow fixed** (`.github/workflows/ai-logos.yml`): the rebuild step now uses the Python that has Pillow. The fetch script trims empty borders and skips icons that are white, under 24 px, or belong to a documentation host.

## V5.190 — 2026-12-24
- **AI Tools Landscape tidied: about 40% shorter on desktop, 45% on phones.** No tools, prices or findings changed.
  - A section menu (Costs, Compare categories, Canada check, All tools, Vendor risk, Method and FAQ) stays in view. Charts still come before the folded map.
  - Cost charts and the monthly calculator share one card with tabs; so do the scorecard, open source versus paid, and price versus free plans.
  - Scorecard opens on 16 of 51 categories, Canada check on 15 of 50 tools, each with a button for the rest. Retired tools, chart notes and the "how this list changed" chart fold away but stay on the page.
  - Shorter introduction, update line and headings.
- Phones: price chart opens on 12 categories, long category names no longer cut off, and a swipe hint on the scorecard.
- Links to a chart, the calculator or the retired list open the right tab or fold.

## V5.189 — 2026-12-24
- **LLM leaderboard tidied: about half the scrolling.** No scores, prices or rankings changed.
  - A section menu (Best by job, Charts, All models, What changed, Method and sources) stays in view.
  - One chart section with four tabs (effort curves, compare models, ranking bars, token use) replaces three sections; the effort chart was shown twice. It still opens on the newest models. Links to #studio and #tokens still work.
  - The model table opens on the first 15 rows, with a button for the rest. Rows are shorter, and model type is now in the details.
  - Benchmark caveats, the 19-benchmark reference table and release notes fold away but stay on the page. Shorter introduction, agent-card footers and spacing.
- Phones: effort chart drawn at screen width, agent cards show the top three, simpler model rows, benchmark reference stacked, and costs in the details no longer split across two lines.
- Shared explorer links open at the explorer. Chart tabs work with the arrow keys.

## V5.188 — 2026-12-24
- **Open-Source LLM Leaderboard: whole-page tidy.** About 45% shorter on desktop and over 60% shorter on phones; no data removed.
  - Links that stay at the top jump to each section and mark the one in view.
  - Top of page: shorter text, three stats, two buttons. "Can I run it?" shows one compact row per model type, with the memory estimate folded away.
  - Use-case cards: top three (was five), contents aligned across cards, and each model name opens its details in the explorer.
  - Explorer: 20 models at first (10 on phones); on phones, filters fold behind one button and model facts sit in two columns.
  - Method, benchmark changes and the 52-benchmark table fold open; the table is grouped by model type.
- The "Small models" card link no longer states a count that did not match the list it opened.

## V5.187 — 2026-12-24
- **Open-Source LLM Leaderboard: explorer controls tidied.** Model types sit in an even grid of ten; search, ranking and filters are in one panel with aligned columns and labels above each field; checkboxes and "Clear filters" share one row.
- Benchmark description shortened to what it measures plus one source line. "New", "older" and "gated" tags moved next to the developer. Table headers stay on one line.
- Phones and tablets: every value in the model list now has its label (score, parameters, memory and so on).

## V5.186 — 2026-12-24
- **Open-Source LLM Leaderboard: "What changed" now reads as the December 24, 2026 update**, not "Since the November 28 snapshot". All boards checked again.
  - OCRBench v2.2 (2026.12) added for 8 models, with v2 kept as the previous version. MTEB and ViDoRe recomputed from the maintainers' results. New results on Artificial Analysis's coding agent index, GPQA, Terminal-Bench 2.1 and Hard, and LiveCodeBench. TTS Arena ratings updated.
  - 52 benchmarks and 1,231 results (was 50 and 1,177).
  - Five text-in-image boards (Arena Vision OCR, Arena Document, OCRBench) moved to the Vision tab. They were filed under Document OCR, where none of their models appear.
- **Third red-team check: the ten added models, translation scores, and the licences of all 470 models.**
  - Translate Bench scores added for 9 general models (Gemma 4, Qwen3.5, EuroLLM). Gemma 4 31B leads, not Hy-MT3.
  - 15 models moved from free to "with conditions" (use policy or stricter base model): Inkling x4, Muse Glimmer x2, Apertus x2, VibeVoice x2, Harrier 27B and 270M, Maya1, Pocket TTS and Riva Translate.
  - Nemotron 3 licence name and note corrected; notes added for Olmo, Molmo 2, LingSante, llm-jp, Dia, Orpheus and dots.ocr. Hy-MT2 context 8K. Kolibri 1 is now Bienenelfe 1.

## V5.185 — 2026-12-24
- **AI Models charts always open on the latest models.** The chart studio (effort curves and Compare tab) now starts with GPT-6.3 Astra, Claude Opus 5.6, Gemini 4 Neon, Claude Sonnet 5.6 and Gemini Helium; the main score-versus-cost chart starts with the three flagships plus DeepSeek V4.1 Flash. The choice is no longer typed into the page: `chart_defaults()` in `content/llm/build_dataset.py` works it out from release dates on every refresh. Switching the benchmark keeps the same models instead of picking high scorers that may be superseded. No scores or prices changed.

## V5.184 — 2026-12-24
- **Open-Source LLM Leaderboard: red-team check of the translation and image-to-SVG models.** Two independent agents checked all 34; their findings were confirmed at the source for the main items and applied.
  - Licences: OmniSVG 1.1 4B is now non-commercial (its Qwen2.5-VL 3B base allows research only); StarVector 8B and 1B now carry conditions (OpenRAIL-M base models). StarCoder2 15B and Supertonic 3 moved to "with conditions" to match other OpenRAIL models.
  - Context: Hy-MT3 8K (was 256K), PLaMo 3 Translate 32K, Sarvam-Translate 8K, NLLB-200 512, TranslateGemma 2K; missing values filled in for others.
  - Release dates for Hy-MT3, Hy-MT2 and TranslateGemma; image input for Index-Translate 9B; notes and licence notes.
- **Translation now has scores:** Translate Bench v0.1 (one independent developer, all data public) covers 17 of the listed models. The statement that no independent board exists was wrong and has been removed.
- 10 missing models added: PLaMo 3 Translate 31B, 8B and 2B, Index-Translate 35B-A3B preview, Riva Translate 4B v2, CAT-Translate 7B, LMT-60 8B, Command A Translate, Tower+ 2B and dots.mocr-svg. 470 models in total. These ten were read against their cards and licences, not checked by the red team.

## V5.183 — 2026-12-24
- **New Chmltech Online Journal paper: Vol. 106, Issue 67, "From CFD to a Digital Twin: Can One Thermocouple Find the Hidden Hot Spot in a Graphene Oxide Reactor?"** (`post/from-cfd-to-a-digital-twin-can-one-thermocouple-find-the-hidden-hot-spot-in-a-graphene-oxide-reactor`; Process Engineering; Division of Clean Energy Technology Innovation). The companion of Issue 66.
  - A virtual 100 L plant (the frozen CFD flows of Issue 66 plus a C temperature solver) against a 280-ring twin with an extended Kalman filter that sees one thermocouple and the jacket temperatures, over ten scored batches with heat, feed, coolant and mixing faults, scored at cells the filter never sees against a pass rule set beforehand (not an audited pre-registration).
  - Result: P1 accuracy passed (9 of 10 batches); P2 band coverage, P3 location, P4 alarms and P5 robustness failed, so the headline claim does not hold. The twin did well where its flow, heats and fault structure match the plant (thin slurry, heat and coolant faults) and failed when the slurry thickened or the stirrer slowed. All deviations from the plan are disclosed.
  - Live looping figure (truth against twin, "Compare all"), a downloadable model package with the compact truth, the twin's models, a separately written filter that reproduces the study, a clean-unzip number check, and a PDF.
  - One independent review and a confirmation pass; findings fixed. The companion-paper citation now points to Issue 66.
- Sources: `content/journal/proc/paper_v106_i67.py`, model in `content/journal/proc/models/gocfdtwin/` (full CFD truth, flows and cases are not committed), figures from `content/journal/figure-scripts/gocfdtwin_figs.py`, live figure `content/journal/live/gtw.html` with `assets/js/gtw.js` and `assets/css/gtw.css`. Red-team report: `content/cfd/redteam/journal_gocfdtwin.md`.
- Insights finder: the paper joins "Check a design with CFD simulation". Listing counts (307 articles), search titles, sitemap and llms.txt updated.

## V5.182 — 2026-12-24
- **New Chmltech Online Journal paper: Vol. 106, Issue 66, "How Fast Can You Add Permanganate? CFD of Hot Spots in Graphene Oxide Oxidation, from Glassware to Pilot Reactor"** (`post/how-fast-can-you-add-permanganate-cfd-of-hot-spots-in-graphene-oxide-oxidation-from-glassware-to-pilot-reactor`; Process Engineering; Division of Clean Energy Technology Innovation).
  - OpenFOAM v1912 flow and a frozen-flow temperature solver for the permanganate feed and the water quench, from a 255 mL reactor to 1,000 L, calibrated against the one published temperature trace (Le et al. 2023) with a pass band set beforehand. Two of three calibration steps failed, so every scale-up number is a what-if on the published heats, not an operating limit; the paper carries a "not a safety basis" box.
  - Live looping figure (vessel views, the pour, "Compare all"), a downloadable model package with a clean-unzip number check, a what-if feed-time estimator script and a PDF.
  - One independent review and a confirmation pass; findings fixed. Live figure: the chart legend now sits top right on a white panel and a second limit label goes under its line, so neither covers the curves.
  - Issues 63–65 are held for papers still in draft.
- Sources: `content/journal/proc/paper_v106_i66.py`, model in `content/journal/proc/models/gocfd/` (the OpenFOAM cases ship set-up only in the zip), figures from `content/journal/figure-scripts/gocfd_figs.py`, live figure `content/journal/live/gox.html` with `assets/js/gox.js` and `assets/css/gox.css`. Red-team report: `content/cfd/redteam/journal_gocfd.md`.
- Insights finder: the paper joins "Check a design with CFD simulation". Listing counts (306 articles), search titles, sitemap and llms.txt updated.
## V5.181 — 2026-12-24
- **AI Models (LLM leaderboard): fixes from an independent red-team review** (two reviewers; all 689 published results re-read from their sources with no wrong scores). 694 results now.
  - **Wording:** "first" claims now say among the models listed here, with the runner-up, and narrow margins are stated the same way for every developer. Combined or routed systems (Copilot Fusion, Perplexity CLI) are explained as not ranked. The page now says what was read again and what was carried over.
  - **Data:** Mistral Large 4 added to the five LiveBench suites; Gemma 4 31B uses Epoch's own hosted run; DeepSeek V4 Pro's Vectara result removed (undated build); Beam 1.0 and Qwen3.8 27B context windows corrected; Vals effort labels removed because the board no longer states them.
  - **Display:** agent cards mark close first places, limited-access and superseded models, and show ± for Vending-Bench 3; "Best value" is now "Price frontier"; cost chart counts results and models separately; model details no longer clipped on phones (caused by V5.178).

## V5.180 — 2026-12-24
- **Open-Source LLM Leaderboard: two new model types, Translation (28 models) and Image to SVG (6 models).** 460 models in total.
  - Translation: Hy-MT3 and Hy-MT2, TranslateGemma, North Small Translate, Index-Translate, MiLMMT-46, PLaMo 3 Translate, Seed-X, Tower+, Sarvam-Translate, NLLB-200, MADLAD-400 and OPUS-MT English/French.
  - Image to SVG: Unlimited-SVG, StarVector, OmniSVG 1.1 and InternSVG.
  - No independent board gives either type one overall ranking, so they are listed by downloads without scores, and the page says why. Developers' own results are not used.
- The explorer, charts and "Can I run it?" panel handle types without a benchmark.
- Details of the models added in this snapshot show a "Good to know" note (limits, base model, intended use).
- Checked by script against model cards and in a browser; not reviewed by a red team.

## V5.179 — 2026-12-24
- **Open-Source LLM Leaderboard: Chat tab now opens on the Artificial Analysis Intelligence Index** instead of Arena Text, so new models such as DeepSeek V4.1 Flash (1214), GLM-5.4 and Amazon Ergo show first. The "Can I run it?" panel still ranks chat on Arena Text, because few small models have an Index result.
- **Red-team check of the December 24 update** by two independent agents (facts and licences of all 48 new models; 665 scores). Corrections applied:
  - Licence notes: NeuTTS Mini 1 (US$1M revenue limit), Muse Glimmer (Meta usage policy), Caramel-2 and Bienenelfe Mini.
  - Scores: DeepSeek V4 Flash WebDev was from a newer checkpoint, Qwen3.8 27B Arena Text used a duplicate row, Step 5 Preview's Vals score restored, 17 missing results added, notes on results no longer on the Open ASR board.
  - Facts: six Ollama tags, release dates, reasoning modes and 4-bit file sizes; benchmark descriptions and dates.
- **Five more models:** OCRia-1, SenseNova Loop 9B, Raon-1 mini, LingSante 3.1 Flash and EmbeddingGemma Biomed. 53 new since November, 426 in total, 1,160 results.
- **LiveBench release of December 16** now used. Coding and overall scores replaced in full (task set changed); added after the red-team check and verified by script.
- Findings: `content/oss/refresh_2026-12-24/redteam_facts.json` and `redteam_scores.json`.

## V5.178 — 2026-12-24
- **AI Models (LLM leaderboard): data as of Dec 24, 2026** (previous snapshot Dec 7). 72 models (was 61), 19 benchmarks, 689 results (was 653).
  - **Added:** GPT-6.3 Astra, GPT-Ada (limited access), Claude Opus 5.6, Claude Sonnet 5.6, Gemini Helium, Muse Ember 1.1, Muse Glimmer 1.5, Mistral 5 Flash and Nano (previews), Kimi K3.2 Flash (API not open yet, so no price), SubQ Savant 1.5, Ling 3.2 Flash. DeepSeek V4.1 Flash now shows the 1214 update only. **Removed:** Gemini 4 Argon (shut down Dec 15). Replaced models are marked superseded.
  - **Benchmarks:** Vending-Bench 3 replaces the retired Vending-Bench 2 (new id `vending3`). Artificial Analysis Index v5.1.1, Vals Index v2.3 and LiveBench's Dec 16 release are marked not comparable with earlier snapshots. Models not re-run on Index v5.1.1 have no Index score.
  - **Prices:** Nemotron 3 Ultra, Nemotron 3.5 Lightning, Beam 1.0, Inkling and Gemma 4 26B A4B follow OpenRouter's current listing. GLM-5.4 is now open weights.
  - **Method/build:** new `content/llm/collect.py` parses all downloaded boards. A lead counts as narrow when the two models' 95% ranges overlap (within 3% where a board gives no ranges). Method wording on the page no longer mentions research agents: this refresh was collected and checked by script, with no separate red-team review.
  - **Display:** short update strip when many models are added; $0.105-type prices keep three decimals; two-digit ranks no longer split over two lines on phones. Default effort-curve models updated.

## V5.177 — 2026-12-24
- **Open-Source LLM Leaderboard refreshed** (`open-source-llm-leaderboard`, snapshot of December 24, 2026): 48 models added, 421 in total, 1,137 results on 49 boards.
  - New models include Qwen4 35B-A3B, GLM-5.4, DeepSeek V4.1 Flash (1214), Mistral 5 Nano and Flash, Amazon Ergo, Muse Glimmer 1.5, Tencent Hy4.1-flash, Cohere Transcribe 2 and PaddleOCR-VL 1.8.
  - Arena, Artificial Analysis, Terminal-Bench, Epoch, Vals, OmniDocBench, Open ASR and Open TTS boards read again; downloads, likes and OpenRouter prices refreshed for every model. MTEB and ViDoRe were not read again.
  - Artificial Analysis Index v5.1.1 replaces v5.0.2, which is kept as a separate benchmark. Vals v2.3, Open ASR multilingual and Open TTS columns were replaced in full because the maintainers re-scored them.
  - New: "new" tag, "New in this update" filter, "Newest first" sort, sort menu on desktop, "What changed" section and update banner.
  - Fixed: two pairs of models shared an ID; models available only in Ollama's cloud showed "No Ollama".
  - Checked by script against each board and in a browser; no second independent review.
- Data: `content/oss/refresh_2026-12-24/` and `content/oss/scripts/refresh_2026_12_24.py`, run after `merge_all.py` and `apply_redteam.py`.

## V5.176 — 2026-12-23
- **Vol. 106, Issue 60 has a new, clearer title:** "How Strong Is the Evidence for Physical AI? A Review of 41 Published Deployments" (was "Who Checked the Numbers? Grading the Published Evidence on 41 Physical AI Deployments"). The web address, findings and text are unchanged.
- Updated to match: cover, PDF, Insights card, search title, llms.txt, related cards, and the references in Issues 61 and 62 with their PDFs.

## V5.175 — 2026-12-23
- **Three new Chmltech Online Journal papers: Vol. 106, Issues 60–62, companions to the Physical AI series.** Each has a PDF and downloadable data or code.
  - **Issue 60, "Who Checked the Numbers?"** (`post/who-checked-the-numbers-grading-the-published-evidence-on-41-physical-ai-deployments`): 41 published deployments graded on what they report; 16 gave no figure at all.
  - **Issue 61, "Trained in Simulation, Tested Elsewhere"** (`post/trained-in-simulation-tested-elsewhere-how-a-picking-robot-loses-its-skill-and-what-wins-it-back`): a picking experiment run in simulation, with a second, altered simulation standing in for the site. No physical robot was used, and the paper says so.
  - **Issue 62, "Fixed Robot, Mobile Robot or Leased Humanoid?"** (`post/fixed-robot-mobile-robot-or-leased-humanoid-payback-for-one-tote-moving-job-under-uncertainty`): payback for one tote-moving job; 18 of the 24 inputs are the author's judgment and are marked.
  - Reference check and red team on the first drafts. The published text carries the fixes, which have not had a second independent review.
  - Drafts carried the provisional numbers 56 to 58; renumbered because Issues 57 to 59 were published first. Issues 55 and 56 stay held.
- New "Physical AI papers" series on the related cards: the three Vol. 105 papers and these three. The Vol. 105 papers' text is unchanged.
- Sources: `content/journal/proc/paper_v106_i60.py` to `i62.py`, models in `content/journal/proc/models/{evidence,simreal,robotpay}/`, figures in `content/journal/figure-scripts/{evidence,simreal,robotpay}_figs.py` and `schem.py`.
- Insights finder: the three papers join the reading list that holds the Physical AI series. Listing counts (305 articles), search titles, sitemap and llms.txt updated.

## V5.174 — 2026-12-23
- **Four new free courses (42 in total)** for the topics that had the fewest courses. Sources in `content/courses/src/` (`<name>.py` and `<name>_deep.py`):
  - Pricing and Profit Margins for SMEs; Business Strategy and Annual Planning for SMEs (Business & strategy).
  - From Owner-Operator to Leader (Leadership).
  - Managing Capital and Equipment Projects (Project management).
- **Deeper course format.** Same 16 lessons, three labs and six figures as the V5.170 courses, plus: "Go deeper" sections in 10 or 11 lessons, 28 to 30 practice problems with worked answers, a capstone case with model answers, and an Excel workbook (`assets/downloads/Chmltech_*_Workbook.xlsx`).
- **Course player** (`assets/js/course.js`): `case` lab type; exam question bank (`exam_draw`: 20 of 40 questions, five from each module, unseen questions first on a retake); four new calculators.
- **Course pages** (`content/gen/course_page.py`): `deeper`, `practice`, `workbook`, `time_text`, `exam_draw` and `cert_title` fields. The certificate for From Owner-Operator to Leader reads "Owner-Operator to Leader", because the certificate number is made from the title's initials.
- **Fix, all course pages:** the search description no longer stops in the middle of a word.
- **Course finder:** the Owner Essentials path now has the pricing, strategy and leadership courses (Digital Automation for SMEs left this path), and the Improvement Project Leader path has the capital projects course.
- **Review:** each course had two independent red team checks, with fixes applied. The last round of fixes was tested but not reviewed again. Workbooks were tested in LibreOffice, not in Microsoft Excel.

## V5.173 — 2026-12-23
- **Three new Chmltech Online Journal papers: Vol. 106, Issues 57–59, three gas-flow CFD studies checked against theory or published measurements** (Process Engineering; Division of Clean Energy Technology Innovation). Each has a live looping figure with "Compare all", a downloadable model package and a PDF.
  - **Issue 57, "Packed Bed Pressure Drop and Inlet Maldistribution"** (`post/packed-bed-pressure-drop-and-inlet-maldistribution-when-the-inlet-jet-matters`): when the inlet jet matters, from 28 OpenFOAM cases and a one-line rule for a central nozzle.
  - **Issue 58, "Hydrogen Leak in a Ventilated Enclosure: Why Release Height Matters"** (`post/hydrogen-leak-in-a-ventilated-enclosure-why-release-height-matters`): a two-vent formula and CFD against published helium measurements.
  - **Issue 59, "Gas Holdup in a Bubble Column: How Far to Trust Two-Phase CFD"** (`post/gas-holdup-in-a-bubble-column-how-far-to-trust-two-phase-cfd`): four correlations, a force balance and two-phase CFD against published measurements.
  - Two independent reviews of each paper. The published text carries the fixes from the second review; those last edits have not had a third review.
  - Issues 55 and 56 are held for papers still in draft.
- Sources: `content/journal/proc/paper_v106_i57.py` to `i59.py`, models in `content/journal/proc/models/{packedbed,h2vent,bubblecol}/`, figures in `content/journal/figure-scripts/`. The live figures share `assets/js/gaslive.js` and `assets/css/gaslive.css`; their data and markup come from `figure-scripts/gas_live.py`.
- Insights finder: the three papers join "Check a design with CFD simulation". Listing counts (302 articles), search titles, sitemap and llms.txt updated.

## V5.172 — 2026-12-23
- **New nine-part Insights series: "AI Readiness series"**, the hands-on work of getting a small or mid-sized business ready for AI. One fictional example company (Alderlight Fixtures) runs through all nine parts, and each part has an interactive tool:
  - Part 1, "What an AI Readiness Assessment Covers, and What You Should Have at the End" (`post/ai-readiness-preparing-your-organization-for-successful-ai-adoption`; rewrite of a June 2026 post at the same address)
  - Part 2, "Which Type of AI Fits Your Problem?" (`post/which-type-of-ai-fits-your-problem`)
  - Part 3, "Map Your Systems Before You Buy AI" (`post/map-your-systems-before-you-buy-ai`)
  - Part 4, "Is Your Data Good Enough for AI?" (`post/data-strategy-for-ai-building-the-foundation-for-scalable`; rewrite of a June 2026 post at the same address)
  - Part 5, "How to Run an AI Use-Case Workshop" (`post/how-to-run-an-ai-use-case-workshop`)
  - Part 6, "Scoring AI Use Cases" (`post/scoring-ai-use-cases-value-feasibility-and-weights`)
  - Part 7, "Before You Commit: A Risk Check for Your Chosen AI Use Case" (`post/ai-use-case-risk-check-before-you-commit`)
  - Part 8, "Buy AI or Hire a Developer to Build It?" (`post/buy-ai-or-hire-a-developer-to-build-it`)
  - Part 9, "From Chosen Use Case to Plan" (`post/ai-readiness-plan-requirements-cost-and-next-steps`)
  - Each part carries a disclaimer and safe harbour statement, and its tool is masked from Microsoft Clarity (`data-clarity-mask`).
  - Independent reviews of all nine parts, with fixes applied; the final wording of Parts 8 and 9 has not had a second review (`content/articles/air/CHANGELOG_AI_Readiness.md`).
  - Source: `content/articles/air/` (`aircommon.py`, `p1.py` … `p9.py`), builder `content/articles/air_articles.py`; styles `assets/css/air.css`, `air1.css` … `air9.css`; scripts `assets/js/air.js`, `air1.js` … `air9.js`.
- **Fix:** `content/gen/refresh_article.py` updates a rewritten post's card in place on every page. It missed links without `.html` and could lower the article count.
- Insights: the series joins the "AI & Digital" shelf and "Adopt AI in the business". Listing counts (299 articles), search titles, sitemap and llms.txt updated.

## V5.171 — 2026-12-23
- **Courses page, topic filter:** two new topics. "Leadership" holds Frontline Supervisor Essentials, Change Management Foundations, and Stakeholders, Communication and Resistance. "Project management" holds Project Management Fundamentals and Project Leadership for Operational Excellence (moved from Operations).
- Topic label "Cyber Security" is now "Cybersecurity", so all topics use the same capitals.

## V5.170 — 2026-12-23
- **Eight new free courses (38 in total)**, all with one structure: 16 lessons in four modules, three labs (sorting, calculator, five-decision scenario), six figures, a 20-question exam and a one-page plan in the last lesson. Sources in `content/courses/src/`:
  - Root Cause Analysis and Problem Solving; Process Safety and HAZOP Fundamentals; Project Management Fundamentals; Equipment Sizing for Process Engineers; Warehouse Operations and Layout; AI for Operations and Engineering Work; Maintenance and Reliability Basics; Frontline Supervisor Essentials.
- **Course player:** eight new calculators in `assets/js/course.js` (`rca_cost`, `lopa_simple`, `evm_status`, `pump_power_npsh`, `pick_travel_saving`, `ai_task_value`, `maint_value`, `shift_staffing`).
- **Course pages:** lessons with LaTeX equations load KaTeX (`content/gen/course_page.py`). The last lesson links to the next courses (`link_courses()` in `content/courses/src/_common.py`).
- **Course finder:** new goal "Lead a team or shift" with a Team Leader path; Process Engineering, Operations Improver, Inventory and Supply, Improvement Project Leader, Quality Systems and AI Starter paths updated.
- **Practice exams on course pages:** `COURSE_PINS` in `content/gen/exam_hubs.py` names the exams for two courses by hand.
- **Review:** independent red team review of all eight courses (one reviewer each) and fixes applied to all 7 critical and 57 major findings and almost all minor ones. Main areas: BC lockout, work refusal and incident reporting duties; damaged racking; controlled goods; HAZOP worksheets, LOPA credits and missing hazards; reactor accumulation, pump minimum flow and relief; project reserves and lien holdback; food safety of leaking product.

## V5.169 — 2026-12-23
- **Physical AI series: evidence labels redesigned** (Parts 1–7 and 9; Part 8 has none). The coloured boxes in the text looked like buttons and broke up sentences. They are now short notes in brackets after the example, for example "(In production, source: the supplier)", with a coloured dot. A four-line key, "How to read the examples", comes before the first one in Parts 1–6 and 9, and Part 7's table, chart and rules use the same words. No evidence ratings or figures changed; Part 5 now says why the Volvo case counts as a pilot. Code: `ev()` and `key()` in `content/articles/phys/pcommon.py`, styles in `assets/css/phys.css`.

## V5.168 — 2026-12-23
- **New nine-part Insights series: "Physical AI series"**, from theory (Parts 1–3) to use cases (Parts 4–6) and real-world applications (Parts 7–9), with interactive figures (3D models in Parts 2, 3, 5 and 6) and links to the three Physical AI journal papers (Vol. 105, Issues 1–3):
  - Part 1, "What Physical AI Is, and What It Is Not" (`post/what-physical-ai-is-and-what-it-is-not`)
  - Part 2, "How a Robot Learns: Vision-Language-Action and World Models" (`post/how-robots-learn-vision-language-action-and-world-models`)
  - Part 3, "Train in Simulation, Work in Reality: Why Robot Demos Fail on Site" (`post/train-in-simulation-work-in-reality-why-robot-demos-fail-on-site`)
  - Part 4, "Where Physical AI Fits in a Small Factory" (`post/where-physical-ai-fits-in-a-small-factory`)
  - Part 5, "Moving Material: Mobile Robots, Forklifts or Humanoids?" (`post/mobile-robots-forklifts-or-humanoids-moving-material`)
  - Part 6, "Robots That Inspect: Drones, Quadrupeds and Crawlers in Process Plants" (`post/robots-that-inspect-drones-quadrupeds-and-crawlers-in-process-plants`)
  - Part 7, "What Physical AI Deployments Have Actually Delivered" (`post/what-physical-ai-deployments-have-actually-delivered`)
  - Part 8, "Safety, Standards and Cybersecurity Before You Buy a Robot That Learns" (`post/physical-ai-safety-standards-and-cybersecurity-before-you-buy`)
  - Part 9, "Your First Physical AI Project: Cost, Payback and a 90-Day Pilot" (`post/your-first-physical-ai-project-cost-payback-and-a-90-day-pilot`)
  - Draft V1 had an independent reference check, content red team and figure test; the published text is Draft V2 with their corrections (`content/articles/phys/CHANGELOG_Physical_AI_Series.md`). V2 has not had a second independent review.
  - Rechecked on December 23, 2026: Bill C-43 still in House committee, PacifiCan's tariff program still open, the Bank of Canada rate in Part 9, and WorkSafeBC guideline G12.83 (still names the 2014 edition of CSA Z434).
  - Source: `content/articles/phys/` (`pcommon.py` shared foundation, `pmodel.py` numbers, `p1.py` … `p9.py`, `build.py`, `check.py`); styles `assets/css/phys.css`, `phys1.css` … `phys9.css`; scripts `assets/js/phys1.js` … `phys9.js`.
- Insights: the series joins the "AI & Digital" shelf; Parts 1, 4 and 6–9 are in "Apply AI on the plant floor" and Part 5 in "Run a leaner warehouse". Listing counts (292 articles), sitemap and llms.txt updated.

## V5.167 — 2026-12-22
- **Five new Chmltech Online Journal papers: Vol. 106, Issues 50–54, the planning, supply chain and product track of the "AI for smart manufacturing" series** (Division of Artificial Intelligence and Machine Learning). Each has a downloadable Python model, a PDF, a cover and schematic illustrations. Draft V1 had an independent reference check and red team; the published text is Draft V3 with their corrections and 16 added schematics. The corrected versions have not had a second review.
  - **Issue 50, "Do Machine Learning and Pretrained Models Beat Simple Forecasts?"** (`post/do-machine-learning-and-pretrained-models-beat-simple-forecasts-a-test-on-3000-products`): fourteen forecasting methods on 3,000 products of the public M5 data.
  - **Issue 51, "What Is a Better Forecast Worth?"** (`post/what-is-a-better-forecast-worth-accuracy-safety-stock-and-inventory-cost-on-real-sales`): the same forecasts turned into orders, stock and dollars.
  - **Issue 52, "Vehicle Routing for a Small Delivery Fleet"** (`post/vehicle-routing-for-a-small-delivery-fleet-a-better-solver-or-better-stop-times`): a free solver and better stop times on a simulated Metro Vancouver fleet.
  - **Issue 53, "How Many Options Should a Small Manufacturer Offer?"** (`post/how-many-options-should-a-small-manufacturer-offer-the-cost-of-variety-and-what-order-data-can-tell`): the cost of variety and ten ways of choosing the range.
  - **Issue 54, "Designing a Lighter Bracket With Few Simulations"** (`post/designing-a-lighter-bracket-with-few-simulations-what-ai-assisted-design-adds-and-where-it-misleads`): what AI-assisted design adds and where it misleads.
- Insights finder: Issues 50, 51 and 53 join "Reduce inventory without stockouts", Issue 52 "Run a leaner warehouse", Issue 54 "Apply AI on the plant floor". Listing counts (283 articles), sitemap and llms.txt updated.

## V5.166 — 2026-12-22
- **Journal Vol. 106, Issue 49:** the paragraph on how the keyword rules were validated (Section 3.1) is rewritten with recall figures, and Section 6 opens with a legal notice. No results changed. Page and PDF rebuilt.

## V5.165 — 2026-12-22
- **New Chmltech Online Journal paper: Vol. 106, Issue 49, "The Forward Deployed Engineer: How to Become One and How to Hire One, with Evidence from 319 Job Openings"** (`post/the-forward-deployed-engineer-how-to-become-one-and-how-to-hire-one`; Division of Artificial Intelligence and Machine Learning; category Artificial Intelligence). It analyzes 319 live openings at 56 employers read on December 22, 2026, and gives a candidate roadmap, a selection process with a scorecard, and Canadian hiring and title rules. PDF, cover and data download (`fde_postings_v106_i49.zip`) included.
  - Draft V1 had an independent reference check and red team; the published text is Draft V2 with their fixes (reports and changelog in `content/journal/fde/`). V2 has not had a second review.
- Insights finder: the paper follows "AI skills by role" in the "Lead and manage AI in the business" list. Listing counts (278 articles), sitemap and llms.txt updated.

## V5.164 — 2026-12-22
- **Journal Vol. 106, Issue 41: tables easier to read.** Table 2 gives the criterion codes (H, A, S, O, K) their own column; Table 3 names each use case and criterion; Tables 4 and 5 explain their codes. No scores or results changed. Page and PDF rebuilt.

## V5.163 — 2026-12-22
- **Seven new Chmltech Online Journal papers: Vol. 106, Issues 41–44 and 46–48, the plant-floor track of the "AI for smart manufacturing" series** (Division of Artificial Intelligence and Machine Learning; categories Artificial Intelligence and Operational Efficiency). Each has a downloadable Python model, a PDF and a cover, and was checked by a reference check and a red team.
  - **Issue 41, "The Smart Manufacturing AI Stack for SMEs"** (`post/the-smart-manufacturing-ai-stack-for-smes-a-reference-architecture-and-value-map`): a five-layer architecture and a value map of 14 use cases for three example firms.
  - **Issue 42, "Predictive Maintenance When Failures Are Rare"** (`post/predictive-maintenance-when-failures-are-rare-condition-alarms-remaining-life-models-and-fixed-intervals-compared-on-cost`): condition alarms, remaining-life models and fixed intervals compared on cost (NASA C-MAPSS).
  - **Issue 43, "Visual Inspection with Few Defects"** (`post/visual-inspection-with-few-defects-golden-images-anomaly-detection-and-supervised-classifiers-compared-on-cost`): golden images, anomaly detection and supervised classifiers compared on cost (VisA).
  - **Issue 44, "Soft Sensors When Lab Samples Are Few"** (`post/soft-sensors-when-lab-samples-are-few-how-many-lab-results-a-model-needs-and-when-to-recalibrate-it`): how many lab results a model needs and when to recalibrate it (Tennessee Eastman).
  - **Issue 46, "Bayesian Optimization or Designed Experiments?"** (`post/bayesian-optimization-or-designed-experiments-tuning-a-batch-recipe-with-few-trials-and-a-runaway-limit`): tuning a simulated batch recipe with few trials and a runaway limit.
  - **Issue 47, "Cutting the Demand Charge at a Small Plant"** (`post/cutting-the-demand-charge-at-a-small-plant-load-forecasts-battery-peak-shaving-and-power-factor-correction-compared`): load forecasts, battery peak shaving and power factor correction on BC Hydro's rate (UCI steel plant data).
  - **Issue 48, "Keeping Plant AI Alive"** (`post/keeping-plant-ai-alive-what-upkeep-three-models-need-over-three-years-and-what-it-costs`): 25 ways of looking after three plant models, over 1,000 sets of assumptions. The published version followed a second red team; it has not had a third review.
  - Paper A6 of the series is the earlier Issue 23 (hybrid digital twins).
- **Journal PDFs** (`content/journal/proc/print_pdf.py`): headings stay with their text, table rows and the "How to cite" box are not split across pages. Applies to PDFs built from now on.
- Insights finder: the seven papers open the "Apply AI on the plant floor" list, with a new description. Listing counts (277 articles), sitemap and llms.txt updated.

## V5.162 — 2026-12-22
- **Header: the logo no longer gets squeezed** now that the menu has "Toolkits". The logo keeps its full width (`.brand{flex-shrink:0}`), and the menu gaps are tighter: 22px on wide screens; 11px with 14px text from 1121 to 1260px; 9px with 13.5px text and a slightly smaller logo from 981 to 1120px. Checked at every 10px from 981 to 1500px and at 1920px: the logo is never narrower than its natural width, and the menu never runs past the header (`assets/css/styles.css`; asset versions restamped).

## V5.161 — 2026-12-22
- **Four free SME toolkits, each with an interactive tool, an emailed one-page plan (PDF) and a free Excel workbook (download with name and email):**
  - **Business Strategy Toolkit** (`business-strategy-toolkit`; `assets/js/bs-toolkit.js`): PESTLE with Canadian factors, Five Forces, competitor matrix, SWOT, TOWS and a Strategy on a Page (report_kind=strategy).
  - **Digital & AI Adoption Toolkit** (`digital-ai-adoption-toolkit`; `assets/js/ai-adopt-toolkit.js`): links to the Digital Assessment and AI Leadership Scorecard, a readiness check, 34 SME AI use cases scored for value, effort and risk, and a three-pilot plan with guardrails (report_kind=aiadopt).
  - **Operations Excellence Toolkit** (`operations-excellence-toolkit`; `assets/js/ops-toolkit.js`): OEE for up to three lines with the value of a target, an eight-wastes walk and 5-Why root cause, ending in an improvement plan (report_kind=opsex).
  - **Financial Health & Cash Toolkit** (`financial-health-toolkit`; `assets/js/cash-toolkit.js`): cash conversion cycle with targets and the cash each lever frees, an eight-ratio check (rules of thumb, not benchmarks) and a 13-week cash flow (report_kind=cash). Its example is Fraser Precision Fabricators from the Working capital series.
- **Shared code:**
  - pages are built by `content/gen/toolkit_common.py` and one generator per toolkit (`strategy_toolkit_page.py`, `ai_adopt_toolkit_page.py`, `ops_toolkit_page.py`, `cash_toolkit_page.py`; content in `content/toolkits/`);
  - styles in `assets/css/toolkit.css`;
  - workbooks in `assets/downloads/`, with their build scripts in `content/toolkits/`.
- **Toolkits menu:** a "Toolkits" dropdown after "AI" on every page, and "SME toolkits" in the footer's Explore column (`content/gen/nav_toolkits_dropdown.py`).
- **Article links:** 26 related posts (working capital and profitability, OEE and Lean, AI leadership, strategy) get a sidebar card linking to their toolkit (`content/gen/toolkit_links.py`).
- **Report worker V36** (`content/worker/chmltech-report-worker.js`) adds the strategy, aiadopt, opsex and cash report kinds. It must be deployed in Cloudflare for the toolkit emails.
- Every toolkit had independent red-team reviews of the page and the workbook before publishing.
- Sitemap and llms.txt updated.

## V5.157 — 2026-12-20
- **Journal Vol. 106, Issue 45 ("Frontier AI Model Families in 2026"):** revision note removed from the start of Section 1; Figure 1a's footnote set on two lines so the figure fills the column at the same width as Figure 1b. Page and PDF rebuilt.

## V5.156 — 2026-12-19
- **Journal Vol. 106, Issue 45 revised ("Frontier AI Model Families in 2026"): extended from eight to fifteen labs.** Amazon, Apple, Cohere, DeepSeek, Mistral AI, Moonshot AI and Zhipu AI added to every section; title now "…A Literature Review of Fifteen Labs' Release Lineages, Modalities and Market Positioning" (same issue and URL). Catalog of 172 lineage releases; Figure 1 split into 1a and 1b; Figures 2–4 and Tables 1–5 extended; former Table 6 (labs outside scope) replaced by a short note, former Table 7 now Table 6. Licensing finding revised (nine closed flagships, six with published weights). 45 references (approved exception to the 30-reference cap). Red-team and fact/reference-check fixes applied (draft V5.1). Revision note at the top of Section 1; data download and PDF rebuilt (`content/journal/modelfam/paper_v106_i45.py`, `content/journal/figure-scripts/modelfam_figs.py`).

## V5.155 — 2026-12-19
- **Journal Vol. 106, Issue 45 ("Frontier AI Model Families in 2026"), Section 8 Limitations revised:** the "One reviewer" and "Competing interests and AI assistance" items removed; "Purposive scope" reworded to say that other notable labs are discussed in Section 6.6 and Table 6 but were not catalogued release by release. Page and PDF rebuilt (`content/journal/modelfam/paper_v106_i45.py`).

## V5.154 — 2026-12-19
- **New Chmltech Online Journal paper: Vol. 106, Issue 45, "Frontier AI Model Families in 2026: A Literature Review of Eight Labs' Release Lineages, Modalities and Market Positioning"** (`post/frontier-ai-model-families-in-2026-a-literature-review-of-eight-labs-release-lineages-modalities-and-market-positioning`; Division of Artificial Intelligence and Machine Learning, topic artificial-intelligence; Insights goal "Lead and manage AI in the business"). A sourced catalogue of 106 lineage releases across Alibaba, Anthropic, Google DeepMind, Meta, Microsoft, NVIDIA, OpenAI and SpaceXSI (3 announced or preview, 4 with official names that differ from common usage), with comparisons of output modalities, release cadence, licensing, list prices, context windows and Arena position, trends, SME guidance and Canadian privacy notes (OPC cross-border guidelines, Quebec Law 25 s. 17). Four figures drawn in the journal style (`content/journal/figure-scripts/modelfam_figs.py`; Figure 1 lifts the 520 px figure-height cap for itself only), seven tables, 30 references with Tier 2 and Tier 3 sources marked, data download `modelfam_data_v106_i45.zip`, PDF (23 pages). Three red-team rounds and two fact and reference checks; build notes and changelog in `content/journal/modelfam/README.md`. Issue 45 leaves Issues 41–44 for the AI for smart manufacturing papers in review.
- **Journal masthead article type:** a paper can set `article_type` (for example "Literature review"); papers without it keep "Research article" (`content/gen/journal_pages.py`).
- Listing counts (270 articles), sitemap, llms.txt and Insights finder updated.

## V5.152 — 2026-12-18
- **Course finder: the "Leading Change" path now follows your role** (`assets/js/course-finder.js`). Managers and supervisors start with "Stakeholders, Communication and Resistance"; engineers, developers and IT start with "Leading Technology and AI Adoption"; owners and staff start with "Change Management Foundations". Each gets a one-line note explaining the order. Other paths are unchanged.

## V5.151 — 2026-12-18
- **Two new free courses, completing the "Leading change" path** with "Leading Technology and AI Adoption" (V5.149). Both use the fictional Cedarline Windows & Doors case:
  - "Change Management Foundations" (`challenge-page/change-management-foundations`; source `content/courses/src/change_foundations.py`): 12 lessons (what change is, the change curve, roles, Lewin and Kotter, ADKAR® and Bridges, McKinsey 7-S, impact, readiness, change saturation, communication, reinforcement, measures and a one-page change charter), 4 labs (which model helps most, 7-S alignment check, change priority matrix, reorganization simulation), 4 figures, 16-question exam.
  - "Stakeholders, Communication and Resistance" (`challenge-page/stakeholders-communication-and-resistance`; source `content/courses/src/change_stakeholders.py`): 12 lessons (finding stakeholders, power and interest, engagement levels, the core message, channels and timing, listening and rumours, sources of resistance, diagnosis, difficult conversations, equipping managers, recognition, the stakeholder and communication plan), 4 labs (power-interest grid, which channel fits, diagnose the resistance, conversation simulation with a resistant supervisor), 3 figures, 16-question exam.
- **Courses page:** cards for both after "Leading Technology and AI Adoption" (30 free courses; counts on Courses, home page and README); course finder entries (Foundations: Beginner, Business & strategy; Stakeholders: Intermediate, Business & strategy), a new "Leading Change" path (Foundations, Leading Technology and AI Adoption, Stakeholders) and a new finder goal, "Lead people through a change". Sitemap, llms.txt and Course data via `seo_pass.py`.
- **Course player:** scenario lab labels are configurable (`curve_title`, `curve_start`, `curve_you`, `curve_ref`, `outcome_label`); matrix labs can shade any quadrant (`highlight`) and draw a score of 3 just inside the quadrant it counts in, instead of on the midline.
- **Course sources:** `shuffle_keys()` in `content/courses/src/_common.py` places correct answers at seeded-random, evenly used positions (used by the two new courses) instead of a fixed cycle.
- Second red-team review (both courses ready to publish) applied: neutral style for two-group compare figures (`neutral`, optional `kicker` label) so the 7-S and influence figures no longer look like before/after; scenario curves can start at the meter's starting value (`curve_from_start`) and the chart's left margin is wider so "100%" is not clipped on phones; PMBOK® trademark line moved to where it is first named; new exam situations (headset/screen, delay power), story details aligned across the three courses.
- Independent red-team review applied: ambiguous lab items reworded, case timing aligned with the ERP go-live (March), Mendelow (1981, ICIS) and PMBOK® Guide 6th edition sources added, matrix quadrant fixes, duplicate and cue-giving questions rewritten, mobile table header shortened, simulation labels aligned.

## V5.150 — 2026-12-18
- **Site SEO check fixed:** `ChemEverse/` (a separate Astro build, published from its own source and noindex) is now skipped by `content/gen/seo_pass.py` and by the clean-link test in `scripts/site-seo.test.mjs`. The pass had been rewriting ChemEverse's own `.html` links on every run, and the "seo" check on `main` had been failing on them since ChemEverse was added. No page content changes.

## V5.149 — 2026-12-18
- **New free course: "Leading Technology and AI Adoption: Change Management for SMEs"** (`challenge-page/leading-technology-and-ai-adoption`), course 2 of a planned three-course "Leading change" path. 16 lessons in 4 modules (why technology changes stall; plan the change before go-live; train, launch and support; measure and make it stick), 5 labs, 5 figures and a 20-question final exam, with a fictional Vancouver manufacturer (Cedarline Windows & Doors) as the running case. Sources: Hughes (2011) on the 70% myth, Prosci Best Practices 12th edition, Statistics Canada AI use Q2 2026, Kotter (HBR 1995), Prosci ADKAR®, Bridges, Cummings et al. (2016); ADKAR® trademark and non-affiliation line in lesson 3. Source `content/courses/src/change_adoption.py`; hero art `content/courses/art/change-adoption.svg`.
- **Course player:** new lab type `scenario` in `assets/js/course.js` (branching decisions with adoption, trust and spend meters, a projected adoption curve, decision log, outcomes by score, keyboard focus moved to feedback and outcome) and new calculator `adoption_value` (benefit lost to slow or partial adoption and change management payback; optional input maximum). Styles at the end of `assets/css/course.css`.
- Independent red-team review applied before review: Kotter's 1995 step wording, Prosci source link to the 12th edition summary, scenario training timing, "fictional" case labels, scenario focus handling, lesson 3 sources, stronger distractors, calculator edge cases (no cost, zero years, levels capped at 100%), BC PIPA mention, mobile chart labels.
- **Courses page:** new card after "Choosing ERP and Business Software" (28 free courses; counts on Courses, home page and README updated); course finder entry (Intermediate, Digital & automation) added to the "Digital Automation" and "AI Strategy for Leaders" paths; every course page's "More free courses" list includes it. Sitemap, llms.txt and Course structured data via `seo_pass.py`.
- **Generator fix:** `course_page.py`, `add_course.py` and `course_finder.py` now read course links in their clean form (no `.html`), as `seo_pass.py` writes them; before this, re-rendering a course page left its "More free courses" list empty and `add_course.py` could not find the card to insert after.
- Not changed: `seo_pass.py` also rewrites `.html` links inside `ChemEverse/` (an Astro build, noindex); those edits were reverted and left for a separate decision. The SEO test's clean-link check already fails on `main` for the same ChemEverse links.

## V5.147 — 2026-12-12
- **"APIs for Small Businesses" post rewritten with an architecture layer and a new title:** "APIs for Small Businesses: How Systems Connect, How to Wire Them and What to Check" (`post/decoding-the-mysteries-of-api-architecture-a-software-designer-s-guide`; same address, original 25 June 2023 date kept, "Updated Dec 12, 2026"; search title "API Architecture for Small Businesses: How to Wire Systems" in `seo_titles.py`). New sections: "What happens in one API call" (animated Figure 2: request, checks, response and what status codes 200/201, 429 and 5xx tell an integration to do), "Three ways to wire your systems" (interactive Figure 3: point-to-point, hub and spoke (iPaaS) and ERP as the hub, touring on its own with a Compare all view; a fit/cost/owner table and December 2026 entry prices for Zapier, Make, Power Automate and Celigo in US$), "Where AI agents plug in" (animated Figure 4: three layers with MCP servers in the controlled middle layer), a second worked example ("when does a hub pay?", 3-year cost for one to three integrations) and a new checklist row "One owner, one view". About 2,100 words, 9 min read. Source `content/articles/api_arch_article.py` (reuses Figure 1, the styles table and the first example from `v476_articles.py`); script and styles `assets/js/api-arch.js`, `assets/css/api-arch.css` (moving dots and the tour stop for readers who ask for reduced motion). Rebuilt with `refresh_article.py` and `seo_pass.py`.

## V5.146 — 2026-12-10
- **Canada SME outlook series, Parts 1 and 6: clearer data-date note and an "Updated" date.** The "Sources and data dates" box and the closing note now read "Data as of 9 December 2026 for the Bank of Canada rate and 3 December 2026 for all other figures" (was "Data as of 3 December 2026; Bank of Canada rate updated 9 December 2026"). Both posts keep their 3 December publish date and now show "Updated Dec 9, 2026" in the byline (and `dateModified`). New optional per-part `UPDATED` in `content/articles/econ/p*.py`, read by `content/articles/econ_articles.py`. Rebuilt with `add_article.py` and `seo_pass.py`.

## V5.145 — 2026-12-09
- **New Insights article: "Top 10 B.C. Clean Tech to Watch in 2027"** (`post/top-10-bc-clean-tech-to-watch-in-2027`; categories Economy & Outlook and ESG). Three Chmltech rankings of B.C.-headquartered clean tech companies, each with its own weighted rubric, a bar chart, a summary table and a profile per company: ten leaders (Svante first), ten innovators (pH7 Technologies first) and ten next superstars (SenseNet first); no company appears on more than one list. Public sources as of 9 December 2026, linked in the text and listed under Sources. Red-team review applied before publishing: US$ labels, updated facts (federal carbon removal standing offer, Ballard target, XPRIZE results, Trekor Metals, Moment capacity, Ekona pilot), unsupported claims removed or attributed, shared ranks for tied scores, disclosure of Chmltech's engineering work for H2M, and Ostara (now St. Louis-based) replaced by Semios on the superstar list. Source and scores: `content/articles/bc_cleantech_2027_article.py`; rebuilt with `add_article.py` and `seo_pass.py`.

## V5.144 — 2026-12-09
- **AI Tools Landscape: new category "Agentic Development Environments" (ADE).** 31 tools that run several coding agents side by side, such as Orca, Herdr, Vicoa, T3 Code, Paseo, Conductor, Emdash, Paradev, cmux and JetBrains Air, researched from vendor pages and checked by an independent red team. The page now lists 1,019 tools in 51 categories; the AI menu count is updated on every page. Details in `content/aitools/CHANGELOG_AI_Tools.md` (V6).

## V5.143 — 2026-12-09
- **Canada SME outlook series updated for the Bank of Canada decision of 9 December 2026** (policy rate raised 25 basis points to 2.75%, the second increase in a row; next decision 27 January 2027).
  - Part 1 `post/canadian-economy-2026-what-it-means-for-smes`: rate tile (2.75%, raised 9 December), the prices and rates section (October hike to 2.50%, December hike to 2.75% and the Bank's reasons), "What the rate hikes mean in practice" (half a point, $5,000 a year per $1 million borrowed), key points and the description ("two rate hikes").
  - Part 6 `post/canada-sme-outlook-2027`: interest-rate section (next decisions 27 January and 3 March 2027) and the 9 December entry on the "Dates to watch" timeline.
  - Both pages: data note now reads "Data as of 3 December 2026; Bank of Canada rate updated 9 December 2026". New sources `boc_dec` (press release) and `boc_dec_os` (opening statement) in `content/articles/econ/ecommon.py`; `RATE`, `RATE_PREV`, `RATE_NEXT` in `data.py`; per-part `AS_OF` read by `content/articles/econ_articles.py`. Rebuilt with `add_article.py` and `seo_pass.py`.

## V5.142 — 2026-12-09
- **Journal Vol. 106, Issue 40, Figure 1 (E3 waste-heat boiler):** the saturated-steam line now leaves the top of the drum dome; it was drawn beside the dome and did not touch it. Sheet PNG/draw.io downloads, benchmark zip and PDF updated. No result changed.

## V5.141 — 2026-12-08
- **Journal Vol. 106, Issue 40 (energy balances): the problem sheet is now two figures, so the text is legible on the page.** The single four-by-two sheet of E1–E8 displayed at about 55% of its drawn size; it is split into Figure 1 (E1–E4) and Figure 2 (E5–E8), two panels by two, drawn by the new `en_sheet_V2.py` with panel text one size larger, and shown at about 90%. The two sheets lift the journal's 520 px figure height cap inline (only these SVGs; the stylesheet is unchanged). Property errors are now Figure 3 and the converter outlet Figure 4. Downloads: `chmltech-energy-sheet-e1-e4.png/.drawio` and `chmltech-energy-sheet-e5-e8.png/.drawio` replace `chmltech-energy-sheet.png/.drawio`; the benchmark zip adds the V2 script and sheets (V1 kept as the record). PDF reprinted (23 pages). No result changed.

## V5.140 — 2026-12-08
- **Journal "More from the journal" now lists a paper's own series.** New `SERIES` map and `related_slugs()` in `content/gen/journal_pages.py` (used by `add_journal_paper.py` too): a paper in a series shows the other papers of that series, in reading order, under the heading "More from this series" with the series name as the eyebrow, topped up to three with the newest journal papers if the series is shorter; papers in no series keep the three newest other papers. First series: "Claude AI for process design series" (Vol. 106, Issues 37–40); the four pages are regenerated.

## V5.139 — 2026-12-08
- **Four new Chmltech Online Journal papers: Vol. 106, Issues 37–40, the series "Claude AI for PFD, P&ID and mass and energy balance"** (Process Engineering; Division of Artificial Intelligence and Machine Learning). Built as Issues 35–38 and renumbered at integration, because Issues 35 and 36 were published by other papers while these were in review (content unchanged; cross-references between the four papers, drawing title blocks, package READMEs and download files renumbered). Each paper passed two red-team rounds (first round "publish after fixes", every item fixed or declined with a reason; second round confirmed all critical items resolved and the remaining small fixes were applied). Every paper carries an AI-assistance disclosure and a competing-interests statement; archived agent answers and the problem files the agents saw are unchanged, and problems found in them are disclosed in the papers.
  - **Issue 37, "Where AI Fits in Process Design: A Capability Map and an Assurance Gate for PFDs, P&IDs and Mass and Energy Balances."** 18 tasks mapped to four delegation levels; a 15-check gate on a simplified ammonia loop caught 13 of 16 injected errors. E16 (separator at +30 °C) is reported as a physically impossible package that passed because no check covers the approach to equilibrium. Download `chmltech-process-design-assurance-gate.zip` (adds `slip_sweep_V1.py`, `eqcheck_V1.py`); PDF 25 pages.
  - **Issue 38, "From Process Description to PFD: Can Claude Turn a Narrative into a Correct Flowsheet?"** Three models, eight processes, two runs each; 341 of 342 units and every stream right; all 12 deliberate gaps flagged, though only P8 was drawn as if complete. Appendix A: eight PFD sheets, each checked by code that every line runs between the named units. Downloads: benchmark zip, appendix sheets zip, P6 sheet PNG/draw.io, scorer; PDF 22 pages.
  - **Issue 39, "Recycle, Purge and Reaction: Can Claude Solve Coupled Mass Balances Without Code?"** Twelve balances in two sets; 660 of 660 results within tolerance, 119 of 120 problems fully right; each session flagged its gap problem. Download `chmltech-meb-benchmark.zip`, M5 sheet PNG/draw.io; PDF 18 pages.
  - **Issue 40, "Energy Balances and Property Data: Does Claude Know Its Steam Tables?"** Eight energy balances in three conditions; recalled steam and water data within 0.22%; the largest error came from given heat capacities applied outside their range (6 K on a converter outlet). Includes the revised capability map (Table 4). NH3 heat of formation compared against ATcT v1.220 (−45.554 kJ/mol). Download `chmltech-energy-benchmark.zip`, sheet PNG/draw.io; PDF 21 pages.
- **Insights "Start here":** the four papers added to "Apply AI on the plant floor".
- **Journal citation box:** no full stop is added after a title that already ends in "?", "!" or "." (`content/gen/journal_pages.py`).
- Listing counts (260 articles), related-article links, sitemap and llms.txt updated.

## V5.138 — 2026-12-08
- **New Chmltech Online Journal paper: Vol. 106, Issue 36, "Do AI Systems Speak Their Own Language? Separating Evidence from Hype, 2016–2026"** (`post/do-ai-systems-speak-their-own-language-separating-evidence-from-hype-2016-2026`; Division of Artificial Intelligence and Machine Learning, topic artificial-intelligence; Insights goal "Lead and manage AI in the business"). A narrative review with a five-type taxonomy (engineered protocols, emergent shorthand, shared internal representations, hidden signals, stated wishes), twelve cases from 2016 to 2026, a graded audit of fifteen claims (4 supported, 5 partly supported, 2 unsupported, 4 misattributed), a framing check of 23 headlines, a dispute table, and an SME oversight pattern (agent gateway) with its limits stated. Five figures; Figure 3 is a live timeline (`tl36`: plays through the cases in date order with a claim-check card, type filters, click to hold, resumes after a minute, reduced-motion still, swipe on phones; static SVG kept for print). PDF (26 pages). 30 references. Independent red-team review (3 critical, 17 major, 14 minor, all fixed) and reference check in `content/journal/ownlang/` (`REVIEW_red_team.md`, `REVIEW_reference_check.md`). Built as Issue 35 and renumbered because Issue 35 went live earlier the same day (content unchanged).

## V5.137 — 2026-12-08
- **New Chmltech Online Journal paper: Vol. 106, Issue 35, "Can a Physics-Informed Neural Network Replace a CFD Solver? Three Tests Against a Conventional Solver"** (`post/can-a-physics-informed-neural-network-replace-a-cfd-solver-three-tests-against-a-conventional-solver`; Division of Artificial Intelligence and Machine Learning, topics artificial-intelligence and process-engineering, alongside Issues 25 and 28). Paper 8 of the CFD focus. PINNs (PyTorch, CPU only, no GPU, 3 seeds per setting) against finite differences and OpenFOAM v1912 on a 1D boundary layer with an exact solution (Pe 1–200), the Re 100 lid-driven cavity against Ghia et al., and two inverse problems. Findings: at Pe ≤ 50 the PINN is accurate but finite differences match it in a millisecond or two against about 20 s; at Pe 200 it fails or succeeds by seed, and hard boundary conditions or clustered points do not rescue it; on the cavity the PINN stays 9–16% off after about 23 min, while OpenFOAM 32² is more accurate in 0.24 s; in the cavity inverse problem the PINN reaches Re 103.4–111.0 with 64 to 85 times (median 79) the CPU of an OpenFOAM search, whose own 2.3% error comes from the measurement noise. A niche for inverse problems with many unknowns is stated as untested. Live figure `pinn` (five views), PDF (21 pages), model download (`chmltech-pinn-vs-solver.zip`; a clean unzip rebuilds `results.json` byte for byte), appendix script, red-team report `content/cfd/redteam/journal_pinn.md` (fail, then fixes with longer reruns, then a confirmation pass). Built with a provisional number; Issue 35 set at integration (content unchanged). Solver logs in `models/pinn/cases/` are stored gzipped.

## V5.136 — 2026-12-08
- **Paid one-hour sessions retired site-wide.** Chmltech no longer offers the paid one-hour online sessions (Corporate Strategy CA$450, Operational Consulting CA$350, Project Management CA$250).
  - **Courses page:** removed the "Expert sessions — Book a one-hour session" section and its three cards.
  - **Contact page:** removed the three paid-session options from the form's topic list (the Book page lost them in V5.72).
  - **Old service addresses** (`service-page/corporate-strategy`, `operational-consulting`, `project-management`) now redirect to the Book page (free strategy call) instead of the removed Courses anchors.
  - `build_v3.py` no longer adds the section, the form options or the "bookable expert sessions" wording; README updated.

## V5.135 — 2026-12-07
- **New Chmltech Online Journal paper: Vol. 106, Issue 34, "Cavitation in a Globe Valve: CFD Against the Recovery-Factor Method"** (Process Engineering; `post/cavitation-in-a-globe-valve-cfd-against-the-recovery-factor-method`; Division of Clean Energy Technology Innovation, alongside Issues 24, 26, 27 and 31). Paper 3 of the CFD focus. OpenFOAM v1912, axisymmetric: an orifice plate (β = 0.5) checked against ISO 5167-2 (mesh-converged C 0.6032 with a developed inlet, −0.9%, outside ISO's ±0.7%, stated plainly), and a simplified single-seat globe valve trim at full, half and quarter lift (body passages left out). Steady k–ω SST for K_v, pressure recovery and σ_i; interPhaseChangeFoam (Schnerr–Sauer) sweeps of p₂ at p₁ = 500 kPa(a) for choked flow. Findings: F_L = 0.89 ± 2.3% as a first estimate to be confirmed by test (no measured F_L for this trim); steady RANS puts cavitation onset 2.0–3.5 times later in x than the maker's range at full lift, so it is unconservative for onset; K_v moves 3.5% and σ_i 12% with the k–ω discretisation, now stated. Live figure `vlv34` (six views, flow tracers, choking curve), PDF (23 pages), model download (`chmltech-valve-cavitation-cfd-model.zip`; a clean unzip rebuilds `results.json` byte for byte), appendix script, red-team report `content/cfd/redteam/journal_i34.md` (fail, then fixes with reruns, then a confirmation pass). Built as Issue 29 and renumbered to 34 at integration, because Issues 29, 30, 32 and 33 were published by other papers while it was in review (content unchanged).
- **Insights page:** the intro line, search placeholder and count now give the same total as the listing's `data-total` (254); they had drifted 4 behind.

## V5.134 — 2026-12-07
- **AI Models (LLM leaderboard): data as of Dec 7, 2026** (previous published snapshot Nov 17). 61 models (was 55), 19 benchmarks, 653 results (was 530). Every source collected again by four research agents (vendor prices, Arena, index boards, agent boards) and checked by two red-team agents (810 values and every first-party price against live sources: no mismatches; all wording and date findings applied).
  - **Added:** Gemini 4 Neon (Google, $3/$15, Frontier), MiniMax M4 ($0.80/$3.10, Frontier), GLM-5.4 (Z.ai, public API Dec 2, $1.40/$4.40, Frontier), Amazon Ergo 1.0 (open weights, $1/$3, Frontier), Step 5 (StepFun, $1/$2.70, Frontier), Qwen4-35B-A3B (open weights, $0.06/$0.36, Small and fast), Inkling 2 Mini (open weights, $0.06/$0.24, Small and fast). **Removed:** Grok Build 0.1 (retired by xAI Nov 19). **Marked superseded:** Step 5 Preview, MiniMax-M3, GLM-5.3, Qwen3.8 27B; Gemini 4 Argon deprecated (routed to Carbon from Dec 15).
  - **Prices:** Gemini 4 Carbon and Argon $4/$20 (introductory price ended Nov 30); open-weight prices follow OpenRouter's default host (Inkling 2 Small, gpt-oss-120b/20b, Muse Glimmer 30B, Nemotron models, Gemma 4 26B A4B); Tencent Hy4 note updated.
  - **Leaders:** Gemini 4 Neon leads Coding agents, Browser and computer use, and Long-running agents, each by a narrow margin (flagged on the page). Ties shown as joint #1: Arena WebDev (Claude Opus 5.5 = Claude Fable 5.2 at 1,818) and LiveBench Research (Fable 5.2 = Neon at 94.5).
  - **Revised boards:** Artificial Analysis Intelligence Index v5.0.2 and the Vals re-score of Nov 21 are noted as not comparable with earlier snapshots; the What changed section reports a leader that holds after a re-score instead of a false leader change. Arena's new Agent Arena Index is noted; ranking stays on the original agent score.
  - **Method/build:** cards give the same rank to values that are equal as displayed; a lead under 0.01% keeps the previous leader in What changed; removed models are listed with the reason; narrow leads (within 3%) are flagged; benchmark dates come only from results that are ranked; pre-launch flags added for Gemini 4 Carbon and GPT-6 Astra's Epoch runs; LiveBench browser result for Amazon Ergo left out (0 tasks run). Headline effort chart shows GPT-6.2 Astra, GPT-6.2 Sol, Claude Fable 5.2, Gemini 4 Neon and Gemini 4 Carbon. History archive adds the Dec 7 snapshot.
  - Tested in headless Chrome: no console errors; 156 charts pass the label overlap and distance tests.

## V5.133 — 2026-12-07
- **Practice exams: emailed Certificate of Achievement on all 147 exams (Phase 2 rollout of V5.131).** `content/gen/exam_cert.py` now adds the certificate block to every exam in `exam_cats.json`, and `seo_pass.py` runs it on every build, so new exams get certificates automatically. Includes the 2 exams that had no certificate (NPPE Drill Exam I, AI Product Architect Scenario Exam; the latter gets the Chmltech name box at the start of Exam mode) and the 21 exams with their own older certificate designs (now hidden).
  - `assets/js/exam-cert.js`: scoring also covers the 5 exams that draw a random set (`activeQuestions` or `currentQuestions`, options flagged correct, `correctShuffled`, PMP `isCorrect()`); where an exam passes its own count of correct answers to `showResults`, that count is used.
  - Tested in a browser on all 147 exams (real Exam mode buttons and name boxes, email sending simulated): 100% → certificate form with the name carried over; exactly 70% → certificate form; 60% → "Almost there"; Guided / Instant Feedback → "take it in Exam mode". No page errors; older certificates hidden on every exam.

## V5.132 — 2026-12-07
- **Journal PDFs: proper page margins and page numbers on the 38 older papers.** The downloadable PDFs for Vol. 101 to Vol. 106 Issue 18 (all except Vol. 105 Issues 8 and 10) were printed by the older tool with no page margins, so text ran to the paper edge, and had no page numbers (reported on Vol. 105, Issue 2). They are reprinted from their live article pages with the house settings used since Vol. 106 Issue 24: US Letter, margins 0.6 in (0.7 in at the bottom), and a running footer "Chmltech Online Journal · Vol. V, Issue I" with "Page N of M". Long tables split between rows instead of leaving half-empty pages, and the site's "Book a Strategy Call" banner is no longer printed as an extra last page; each PDF now ends with "How to cite this article". Papers are 1 to 4 pages longer because of the margins.
- New `content/journal/reprint_journal_pdfs.py` reprints any journal PDF from the article page that links to it (`--only-missing-page-numbers` picks out PDFs without the footer). Content of the papers is unchanged.


## V5.131 — 2026-12-06
- **Practice exams: emailed Certificate of Achievement (Phase 1 pilot, 3 exams).** New shared script `assets/js/exam-cert.js`, added to an exam by `content/gen/exam_cert.py` (writes `<script id="exam-cert-data">` with the exam id and its `exam_cats.json` title, plus the script tag; idempotent, keeps each file's line endings). Pilot exams: AI Use Case in Finance & Accounting (shared certificate block), Process Analysis Heat Integration (own certificate template) and Psychology of Money (own name box, 10-question exam draw).
  - Exam mode still asks for the name at the start (the page's own name box; a Chmltech one where an exam has none). Name-box text now says Certificate of Achievement, emailed at 70% or more.
  - On results in Exam mode at 70% or more: name (prefilled), email, optional unticked newsletter box, Turnstile, Email me my certificate. Certificate by email only (US Letter PDF, same design as course certificates: "Certificate of Achievement", "has passed the Chmltech exam", score line, "Date passed", CEO and President). After sending: Email it again, Add to LinkedIn, verification link. Below 70%: "Almost there" with the score. Guided / Instant Feedback modes: explains that certificates need Exam mode.
  - Score computed from the page's questions and answers (all 141 standard exams expose them; the 6 others fall back to the results text, checked in Phase 2). Old built-in certificates (`#chmlCertificate`, `#certificate`) hidden, including when printing.
  - Certificate number `CHM-<exam initials>-<yy>-<check code of exam id, name, date and score>`.
- **Report worker V32** (`content/worker/`, deployed by hand): `report_kind=certificate` with `cert_type=exam` reads the exam id and title from the live exam page, requires 70% or more (5–500 questions), recomputes the number, stores kind and score; learner email shows the score; owner copy "Exam certificate issued — …". Verification returns kind and score. Course certificates unchanged.
- **Verify page:** shows the certificate type and, for exams, the score; explanation covers both kinds. **Privacy notice:** course and exam certificates.
- Tested: 3 pilot exams × pass, fail and practice in a browser (real Exam mode buttons and name boxes); worker with the pages' own requests: valid, score below 70%, score changed, fake exam, wrong exam id; course certificates re-checked.

## V5.130 — 2026-12-06
- **Certificate form: removed the empty space under the name and email fields.** In Chrome and Edge at medium window widths (reproduced at 1024 px), the column flexbox around the form sized the name/email row as if the two fields had wrapped onto two lines, leaving about 100 px of blank space above the opt-in box. The form now uses block layout with 14 px spacing (`assets/css/course.css`). Checked at 1024, 1280 and 390 px (fields side by side on the first two, stacked on phones as intended).

## V5.129 — 2026-12-06
- **Course certificates are issued by email only.** The Download PDF and Print buttons are removed from all 27 courses, so every certificate goes to a working email address (the point of the form is to know who finished each course). The on-screen certificate is labelled "Preview · your certificate is emailed as a PDF" and no longer prints (Ctrl+P hides it). After sending, learners still get Email it again, Add to LinkedIn and the verification link. If sending fails, the page asks them to try again in a few minutes or write to info@chmltech.com (no download fallback). Any email address is still accepted (`assets/js/course.js`, `assets/css/course.css`, `content/gen/course_page.py`, `challenge-page/*.html`).

## V5.128 — 2026-12-06
- **Course certificate PDF is now US Letter (landscape)**, the paper most learners in Canada and the US have in their printers. A4 PDFs printed at actual size on Letter paper lost about 9 mm on each side (reported on a real print). The frame sits 16 mm from every edge, so the Letter PDF also prints whole on A4 at actual size (A4 is 18 mm wider but only 6 mm shorter). Layout adjusted to the page: name line, signature row and column spacing (`assets/js/course.js`, `buildPdf`). Checked with the longest course title and a long name, simulated on Letter and A4 paper with a 5 mm unprintable margin. The on-page Print button is unchanged (the browser lays it out to whatever paper the printer reports).

## V5.127 — 2026-12-06
- **Course certificate PDF prints whole on A4 and US Letter.** The downloaded and emailed PDF had its navy frame about 7 mm from the paper edge, so printing cut off a side (inside the printer's unprintable margin, and Letter paper is 18 mm narrower than A4). The frame now sits at least 14 mm from every edge (17 mm left and right); logo, name width, course title width and the signature row moved in to match (`assets/js/course.js`, `buildPdf`). Checked by rendering the longest course title and simulating Letter paper at actual size with a 5 mm unprintable margin. Certificates already emailed keep the old layout; learners can download the new PDF from the course page.

## V5.126 — 2026-12-06
- **Free courses: certificates are now emailed as a PDF, with a public verification page.** Applies to all 27 courses (`assets/js/course.js` player V5.126, markup in `content/gen/course_page.py`, the same markup patched into every `challenge-page/*.html`).
  - The certificate view asks for the full name as it should appear and an email address (any address, work or personal). An optional, unticked box asks for occasional Chmltech insights and new free courses; it is recorded separately from the certificate (CASL express consent). Turnstile bot check (loaded when the learner starts the form) and a honeypot.
  - The page builds the certificate as an A4 landscape PDF with jsPDF (logo, name, course, lessons line, date, signature, certificate number, clickable verify link; about 200 KB). Names outside the PDF's built-in Latin font, for example Chinese names, are drawn as an image so they print correctly.
  - After sending, the learner gets **Download PDF**, **Print**, **Add to LinkedIn** (pre-filled Licences & certifications entry) and a link to the verification page. If sending fails (service down, human check blocked, rate limit), Download and Print are offered anyway so nobody loses a certificate they earned. Changing the name after sending asks for the certificate to be sent again under the new name.
  - Certificate signature title changed from "CEO and Principal Consultant" to "CEO and President" (on-screen certificate, printed and emailed PDF, generators `course_page.py` and `cert_v484.py`). The title elsewhere on the site (About page, homepage, structured data) is unchanged.
- The certificate footer now reads "Verify: chmltech.com/verify-certificate". Certificate numbers are unchanged (same rules as before).
- **New page `verify-certificate`** (`content/gen/verify_cert_page.py`, `assets/js/verify-cert.js`, `assets/css/verify-cert.css`): enter a certificate number (or open `?id=`) to see the name, course, completion date and number. Never shows the email. Explains that the certificate records completion of a self-paced course with an unsupervised online exam, not a licence or accredited qualification. Certificates issued before this release were not recorded.
- **Report worker V31** (`content/worker/chmltech-report-worker.js`, deployed by hand in the Cloudflare editor): `report_kind=certificate` reads the course id and title from the live course page (so no invented courses), recomputes the certificate number and rejects a mismatch, checks the date and PDF, emails the learner (PDF, verify link, LinkedIn link) and a copy to info@chmltech.com marked `[opt-in]` with the consent wording and time when the box was ticked (`CERT_OWNER_COPY=off` turns the copy off), and stores the record in the optional `CERTS` Workers KV binding. New `GET ?verify=ID` returns the stored record. Existing report kinds unchanged (PDF check moved into a shared function).
- Privacy notice: course certificates added (what is collected, the verification page, storage with Cloudflare); last updated December 6, 2026.
- Tested: form validation, successful and failed sending, PDF download (accented and Chinese names), desktop and phone layouts, the verify page (found, not found, malformed), and the worker against the page's own requests (valid; changed name, fake course, wrong course id, future date, bad email, non-PDF all rejected; works without the KV binding; owner copy switch).

## V5.125 — 2026-12-06
- **New Chmltech Online Journal paper: Vol. 106, Issue 33, "Build, Buy or Configure? Choosing How a Small Firm Gets Its First AI Agent"** (Artificial Intelligence; `post/build-buy-or-configure-choosing-how-a-small-firm-gets-its-first-ai-agent`; Division of Artificial Intelligence and Machine Learning). Paper 1 of the "Building AI Agents for SMEs" series plan, companion to Issue 29.
  - Three routes (buy a built-in agent, configure a no-code/low-code builder, build with an SDK) with products and prices checked December 2026; eight weighted criteria (Eq. 1); a control-boundary test (C1–C5, grouped from Issue 29's design); storage vs processing for Canadian data with BC PIPA, PIPEDA and Quebec Law 25; three-year cost model (Eqs. 2–3).
  - Worked example on Issue 29's quote agent: three-year net benefit Buy about $26,400, Configure $48,800, Build $46,700 (CAD, illustrative); scores 59 / 84 / 87; recommendation to own a rules and pricing server and build or configure around it. Decision tree and ten questions for vendors.
  - 3,912 words, 3 figures, 6 tables, 3 equations, 25 references, 19-page PDF. Competing-interests statement included.
- **Reviews:** reference check (dead MIT link replaced; Salesforce, Zapier, Microsoft, Agent Framework and critique wording corrected; all 25 references verified) and red team (arithmetic confirmed; controls attribution, Issue 29 claims, scoring, Buy fairness, decision tree and Canadian law fixed). Reports in `content/journal/buildbuy/`.
- Site: card and listings (253 articles), Insights finder ("Build AI agents and systems", first), `journal_pages.py` topic, `seo_titles.py` title.

## V5.124 — 2026-12-06
- **New Chmltech Online Journal paper: Vol. 106, Issue 32, "Mighty Models, Terrible Teammates? A Review and Critique of Under-Informing in Multi-Agent AI"** (Artificial Intelligence; `post/mighty-models-terrible-teammates-a-review-and-critique-of-under-informing-in-multi-agent-ai`; Division of Artificial Intelligence and Machine Learning). A critical review of Kaissis & Hölzl, arXiv:2612.01514 (2026). Prepared as Issue 31 and renumbered to 32 at integration, after V5.123 published the mesh paper as Issue 31 (content unchanged).
  - Written in a different structure from Issue 30 so the review papers do not read alike: a claim-by-claim audit. The experiment (Table 1, design in numbers; Figure 1, the paper's dropout test and the handoff record this review recommends, robot-icon schematic), then seven claims each with Reported / Assessment / Grade (Figure 2, evidence scorecard): 2 strong, 4 moderate, 1 limited. Then three cross-cutting problems (16 core scenarios, free disclosure, chat-only channel), a cost model for disclosure (Eq. 1; Table 3, break-even handoff rate 1 in 65 to 1 in 16,300), related studies and open questions, a handoff checklist (Table 4) and a Verdict.
  - The paper's percentages recomputed from its counts (all match to rounding); the review's own Wilson intervals, sign test and break-even table checked.
  - 3,565 words, 229-word abstract, 2 figures, 4 tables, 1 equation, 18 references, 16-page PDF.
- **Reviews:** independent red team (references, content, math, grades): 0 blockers, 9 majors, 22 minors, all fixed. Among them: first- vs second-speaker disclosure rates separated; the 638 core episodes (not all 702) come from 16 scenarios; the cost–reliability and contagion claims regraded to moderate with corrected reasoning; limitations the authors disclose are credited; abstract break-even range made consistent with Table 3; two references now cited from ICML 2026. Report `content/journal/review32/REVIEW_red_team.md`; fixes `apply_redteam.py`.
- **Equations fit on phones (all pages with equations).** `assets/js/math.js` now scales a display equation that is wider than its column down to fit, to no less than 55% of its size, and re-fits on resize or rotation; wider ones keep the sideways scroll. Tested on all 63 pages that use it: at 390 px, 82 of 204 equations now scale to fit and 12 still need the scroll; desktop unchanged apart from one over-wide equation that now fits. Asset version re-stamped by `seo_pass.py`.
- Site: card and listings (252 articles), Insights finder ("Build AI agents and systems"), `journal_pages.py` topic, `seo_titles.py` title, sitemap and `llms.txt`. Sources: `content/journal/mighty-models-terrible-teammates-a-review-and-critique-of-under-informing-in-multi-agent-ai.json` built by `content/journal/review32/build32.py` (text in `build32_text.py`); figures `fig32b.py` (Figure 1), `fig32.py` (Figure 2); PDF `print32.py`.

## V5.123 — 2026-12-06
- **New Chmltech Online Journal paper: Vol. 106, Issue 31, "How Fine Does the Mesh Need to Be? Accuracy Against Computing Time in Three Process CFD Cases"** (Process Engineering; `post/how-fine-does-the-mesh-need-to-be-accuracy-against-computing-time-in-three-process-cfd-cases`; Division of Clean Energy Technology Innovation). Paper 4 of the CFD focus: accuracy against CPU time as meshes refine, and how to judge when a mesh is good enough (Richardson extrapolation, observed order, GCI per Celik et al. 2008).
  - Three cases in OpenFOAM v1912 on one core: lid-driven cavity at Re 1,000 (three mesh families, 20² to 320², against Botella & Peyret), the Issue 26 half-pipe jacket on five meshes plus two near-wall ladders, and the Issue 24 stirred reactor re-analysed.
  - Wall-packed cavity meshes reach 1% error in about 2 s of CPU against about 11 s for uniform; first-order upwind is still about 10% off at 320². GCI bands contained the true error in 17 of 18 second-order studies. Jacket and reactor converge far below formal order (GCI with Fs = 3: 13% jacket h, 19% reactor). Near-wall resolution in the thermal sublayer moves the jacket coefficient about 4%. Cost-to-tolerance projections are given as ranges.
  - Live figure `msh31` (accuracy against computing time; per-case views and Compare all). Downloads: PDF (21 pages), model zip with solver logs and a resumable desktop package for finer meshes on the reader's own PC (pending; Section 6 switches to its results once they are added), appendix mesh-study script.
  - 4,211 words, 6 figures, 6 tables, 16 references.
- **Reviews:** independent red team: no blockers, 8 majors and 15 minors, all fixed except one accepted cosmetic PDF item; confirmation pass PASS with reruns. Report `content/cfd/redteam/journal_i30.md` (written while the paper was numbered Issue 30; renumbered to Issue 31 at integration because Issues 29 and 30 were published meanwhile; content unchanged).
- `content/journal/proc/print_pdf.py`: no trailing padding after the citation box, so a paper's PDF no longer ends on a blank page. Affects PDFs regenerated from now on.
- Site: card and listings (251 articles; homepage stat 250+), CFD reading list in the Insights finder, `journal_pages.py` topic, `seo_titles.py` title, sitemap and `llms.txt`.

## V5.122 — 2026-12-05
- **New Chmltech Online Journal paper: Vol. 106, Issue 30, "Can AI Be as Creative as Humans? A Review and Critique of Relative and Statistical Creativity"** (Artificial Intelligence; `post/can-ai-be-as-creative-as-humans-a-review-and-critique-of-relative-and-statistical-creativity`; Division of Artificial Intelligence and Machine Learning). A critical review of Wang et al., arXiv:2401.01623v4 (2024).
  - Summarizes relative and statistical creativity (Definition 1, Theorems 1–2, Corollaries 1–3) and checks every proof. Finds the proofs correct but generic: Theorem 1 is a held-out test bound (150 / 600 / 1,665 / 3,745 creators at t = 0.05, Table 2); the headline claim follows largely from the definition; Assumption 1 (evaluator threshold τ) carries the argument and is never measured.
  - Shows the likelihood test cannot certify a perfect model: expected score H/(τ + H), so passing at δ = 0.10 needs τ > 9H (Table 3); the entropy-free weight r(c) = τ the proof also allows raises this to τ > H/δ. No novelty term; the practical tests cannot detect copying. Corollary 3's complexity term is uninstantiated for the paper's loss (the counting bound needs about 4 × 10<sup>13</sup> samples at 70B parameters; non-vacuous token-level bounds exist but do not cover it).
  - Reads 2023–2025 human-judged studies through the relative framing (Table 4), sets out an operational test (Table 5, Figure 2: held-out creators, blind panel, fidelity, value, diversity and novelty reported separately) and four points for practitioners.
  - 3,895 words, 250-word abstract, 2 figures (argument map with six critiques; icon schematic of the paper's test vs the operational test), 5 tables, 6 equations (Eqs. 3–4 set over several lines so they fit the column), 22 references, 18-page PDF.
- **Reviews:** independent red team (reference and content check): 4 blockers, 7 majors, 17 minors, all fixed (broken internal link, "vacuous at current scale" replaced and Lotfi et al. 2024 added, two misstatements about the paper removed, entropy and memorization critiques narrowed, arXiv history, citation wording). Report `content/journal/review30/REVIEW_red_team.md`; fixes `apply_redteam.py`.
- Site: card and listings (250 articles; homepage stat 250+), Insights finder ("Adopt AI in the business"), `journal_pages.py` topic, `seo_titles.py` title, sitemap and `llms.txt`. Sources: `content/journal/can-ai-be-as-creative-as-humans-a-review-and-critique-of-relative-and-statistical-creativity.json` built by `content/journal/review30/build30.py`; figures `fig30.py`, `fig30b.py`; PDF `print30.py`.

## V5.121 — 2026-12-05
- **Consulting case series, case 2: "Consulting Case Study: Fixing Quote-to-Order at a Branded Merchandise Distributor"** (`post/consulting-case-study-fixing-quote-to-order-at-a-branded-merchandise-distributor`; search title "Quote-to-Order Process Map: A Distributor Case Study"). A composite case (invented company, figures and details; no client data). Theme: connect or consolidate. Written in its own format so cases in the series do not read alike:
  - Opens on the decision (twelve tools, one customer typed six times: connect or replace?), with the at-a-glance panel giving the question and the answer.
  - Figure 1, the lead visual: a tool map. Before, one order snakes through twelve tools (face-to-face connectors, no corners), with the six where the customer is typed in red; after, one business suite and four remaining tools.
  - Figure 2: before and after swim lanes in one tabbed figure (CSS-only tabs, `tabbed()`; both maps print in print view). Before 13 steps with 7 pain points and a Suppliers lane; after (illustrative) 14 steps, 6 automated.
  - Calculator: what retyping costs (orders a month, times typed, minutes, staff cost, error rate, cost per error), `assets/js/cc2.js`, written by the generator, styled with `wc.css`. Defaults reproduce the figures quoted in the text.
  - Connect-or-consolidate decision rules (Table 4) in place of generic security and lessons sections; the shortlist (Make, Zoho One, Odoo) with list prices checked December 2026, annual cost for the example company and vendor links; before/after counts; 10-month roadmap (quote, order, cash); budget; measures. No repeated method table: one sentence names the five steps.
- Independent red team review of case 2 before publication; all findings fixed: Odoo cost shown on the Custom plan (the external API is needed to keep the current accounting connected), Zoho One All Employee price marked as year one; real-engagement details generalized (one-task-per-item wording, packaging, storage revenue, three payment routes now two); repeated captions, rows and the Phase 1 range changed so case 2 does not echo case 1; distributor-specific measures; calculator default explained, limits tightened, singular and decimal display fixed, Canadian dollars stated; tool-map caption "up to twelve tools"; swipe hint for the tool map on phones; tab group labelled for screen readers and focus outline on the active tab only.
- `content/gen/add_article.py`: re-running it for an existing article now refreshes its Insights card (description, read time, search text) instead of leaving the first version.
- Case 1 and case 2 each end with a "More consulting cases" list, built from the series (`more_cases()` in `content/articles/client_cases.py`).
- Generator: `fig_roadmap()` takes phases, months and alt text; a lane whose name starts "Business" is drawn as an automated lane; `--svg DIR` also writes the case 2 swim lanes. Styles for the tabbed figure and the decision-rules table in `assets/css/client-case.css`.

## V5.120 — 2026-12-05
- **New Chmltech Online Journal paper: Vol. 106, Issue 29, "From SOP to Working Agent: Building a Quote-Request Agent for a Small Fabrication Shop, Step by Step"** (Artificial Intelligence; `post/from-sop-to-working-agent-building-a-quote-request-agent-for-a-small-fabrication-shop`; Division of Artificial Intelligence and Machine Learning). Paper 2 of the "Building AI Agents for SMEs" series plan: the hands-on build that the existing agent papers did not cover.
  - Worked example: an illustrative 40-person Vancouver fabricator, 60 quote requests a week (same figures as "AI Agents 101"). SOP to agent specification, nine MCP tools (six read, three write, no send/approve/discount tool), pricing in code (Eqs. 1–3), ten routing rules, nine server-side checks on the original request text, short system prompt, harness with turn limit, logs and fallback.
  - Testing: 21 unit tests (including 16 one-field tampering attacks from two red-team rounds), a 26-request answer key with two prompt injections, a dry run through the real MCP server; go-live gates for routing, escalation recall, injections, field accuracy and price error. A live-model run is stated as not yet done (first step of the shadow trial).
  - Payback recomputed with realistic routing: 8.8 months (5.6 in "AI Agents 101"), sensitivity 7.1 to 11.5 months.
  - 4,745 words, 4 figures (before/after swim lanes, architecture, request flow), 12 tables, 8 equations, 2 listings, 15 references, 28-page PDF. Download `chmltech-quote-agent.zip` (MCP SDK 2.3, tested on Python 3.13).
- **Reviews:** reference check (2 citations corrected) and two independent red-team rounds. Round 1 found that the draft tool trusted the model's part data (one-field tampering produced drafts for escalation cases), invalid inputs, loose material matching and false price warnings; round 2 found the same weakness on the new cases. All fixed in code and the paper's safety wording limited to what the tests show. Reports in `content/journal/quoteagent/`.
- Site: card and listings (248 articles; homepage stat stays 240+), Insights finder ("Build AI agents and systems", first), `journal_pages.py` topic, `seo_titles.py` title. Sources: `content/journal/<slug>.json`, figures `content/journal/figures/<slug>/`, build notes `content/journal/quoteagent/README.md`.

## V5.119 — 2026-12-05
- **Vol. 106, Issue 28 ("Can an AI Agent Set Up and Run a CFD Case?") moved to the Division of Artificial Intelligence and Machine Learning** (was Clean Energy Technology Innovation), matching the other AI agent papers such as Issue 22. Changed in the page, its JSON source and `content/journal/proc/paper_v106_i28.py` (so a rebuild keeps it); PDF `assets/journal/pdf/chmltech-journal-vol106-issue28.pdf` reprinted with `content/journal/proc/print_pdf.py` (21 pages, otherwise unchanged).

## V5.118 — 2026-12-05
- **New Insights series: Consulting case series**, composite case studies drawn from Quak Foo Lee's consulting work. Each case combines patterns seen across many engagements in one kind of business into one invented company, with figures and details changed, so it describes no single client and publishes no client's data; every case says so at the top. Cases follow Chmltech's own five-step method (Map, Diagnose, Choose, Design, Roadmap). Category Business Case Study (also Process Improvement, Digital Technology); series label "Consulting case series" (unnumbered).
  - First case: **"Consulting Case Study: Mapping Order-to-Cash at a Made-to-Order Apparel Maker"** (`post/consulting-case-study-mapping-order-to-cash-at-a-made-to-order-apparel-maker`; search title "Order-to-Cash Process Map: A Manufacturing Case Study" in `seo_titles.py`). Figure 1 three channels converging on one manual bottleneck; Figure 2 before swim lane (12 steps, 7 numbered pain points); Figure 3 illustrative after swim lane (13 steps, 5 automated); Figure 4 12-month roadmap (pilot on one channel, extend, improve). Tables: the five-step method, pain points, a stage-by-stage diagnosis (speed, accuracy, visibility), the software shortlist (Make, Zapier, Odoo) tested on cost at volume, set-up effort, failure behaviour and cost of leaving, with list prices checked December 2026 and links to each vendor's pricing page, before/after counts, budget by phase, and measures to start now. A short security basics section against the public Canadian Centre for Cyber Security baseline controls; lessons.
  - Swim lanes: true right-angle connectors from a box's bottom centre to the next box's top centre, at least a 14 px straight run into every arrowhead, dashed connectors finish with a solid stub, badges inside their lanes, both maps 808 wide so they print at one scale. `--svg DIR` writes standalone SVGs for the PNG exports. Table 1 step labels stay on one line (`cc-method`).
  - Two independent red team reviews before publication. All findings fixed, including: the "after" map labelled illustrative throughout; identifying details and source wording removed; the case retold in Chmltech's own method and criteria (stage diagnosis, the four "living with it" questions for software, own roadmap and budget shape, generic measures and security checklist); the hand-off count corrected to match Figure 2; related reading uses listed posts.
  - Source `content/articles/client_cases.py`; styles `assets/css/client-case.css`. Covers: a cover label starting "Consulting case" uses the network motif (`content/gen/covers.py`), so a case cover does not suggest measured results.

## V5.117 — 2026-12-05
- **New Chmltech Online Journal paper: Vol. 106, Issue 28, "Can an AI Agent Set Up and Run a CFD Case? Fifteen Attempts at Five Problems in OpenFOAM"** (Artificial Intelligence, Process Engineering; `post/can-an-ai-agent-set-up-and-run-a-cfd-case-fifteen-attempts-at-five-problems-in-openfoam`). Paper 7 of the CFD plan. Five plain-language briefs (laminar pipe, lid-driven cavity, backward-facing step, rough pipe for line sizing, half-pipe jacket heat transfer), three independent agent attempts each in OpenFOAM v1912, a scoring rubric fixed before any trial, and an independent reviewer judging from case files and solver logs.
  - Mean 14.73 of 15 (range 13–15), no dangerous errors, three small deductions. The paper's main finding is that the rubric hits its ceiling: T1 has an exact answer, all T2 agents and two of three T3 agents recalled the published benchmark (reported answers were their own computed values), and in T4 every agent reported the Colebrook value because its rough-wall CFD read 11–19% low.
  - T5, the only task with no known target: 5,110 / 5,500 / 5,440 W/m²K and 393 / 356 / 360 Pa/m, spread mainly over whether coil curvature was modelled; the ±10% excellent band equals the reference's own uncertainty, so grades cannot separate the attempts. All three agents wrote their own temperature solver because function objects crash in this install.
  - Limits stated plainly: subjects, reviewer and author are the same model family; no human reviewer; three attempts per task; rule breaches checked from files only; cost recorded for T1 and T5 only. Checklist for engineers and an appendix script (`agentcfd_appendix.py`) that finds skipped solves in OpenFOAM logs.
  - Interactive figure (`content/journal/live/acf28.html`, `assets/js/acf28.js`, `assets/css/acf28.css`): per-task views and Compare all, animating from load and after a pick. 3,813 words, 5 figures, 5 tables, 2 equations, 23 references, 21-page PDF. Download `chmltech-agent-cfd-trial.zip` (briefs, rubric, reference, scorer, scores, reviews with lead's erratum; a clean unzip reproduces `results.json` and `RESULTS.md`).
- **Red team:** independent red-team agent; 4 majors and 17 minors fixed, confirmation pass, and its six follow-ups fixed; report `content/cfd/redteam/journal_i28.md`.
- **Shared journal changes (reach other pages only when they are rebuilt):** `journal_pages.py` now ends a reference link text longer than 80 characters with "…" instead of cutting it (link targets unchanged); `print_pdf.py` keeps a heading on the same page as the text after it.
- Site: card and listings (246 articles; homepage stat stays 240+), CFD reading list, `journal_pages.py` topic, `seo_titles.py` title. Build: `content/journal/proc/paper_v106_i28.py` (added to `build.py`), trial package `content/journal/proc/models/agentcfd/`, figures `content/journal/figure-scripts/agentcfd_figs.py`.

## V5.116 — 2026-12-05
- **New Chmltech Online Journal paper: Vol. 106, Issue 27, "A Flow Solver in the Browser: The Lattice Boltzmann Method Behind the Live CFD Figures"** (Process Engineering; `post/a-flow-solver-in-the-browser-the-lattice-boltzmann-method-behind-the-live-cfd-figures`). Paper 5 of the CFD plan. Explains and tests the D2Q9 TRT engine (`assets/js/cfd-lbm.js`) behind the site's live CFD figures: channel flow (second order), the lid-driven cavity at Re 100 and 1,000, the cylinder wake (drag, recirculation length, shedding), stability limits over 400 flow passes, compressibility, and browser speed.
  - Lid-driven cavity, Re 1,000, u min against Botella & Peyret: +3.15 / +1.11 / +0.51% at 64² / 96² / 128², observed order 2.6–2.7, extrapolated within 0.05%. OpenFOAM is 1.7 times more accurate at 64² and level at 128².
  - **Engine change:** two new options, `lid` (moving top wall) and `magic` (TRT magic parameter). On the top row, the diagonal link from each corner node into the corner bounces back as from a still wall; giving it the lid's momentum made the lid act half a node beyond its ends (first version: +9.90% at 64², order 1.3, kept in the paper as `cavold_*`). With both options unset the engine is byte-identical in behaviour to V5.115: Part 1's `strouhal.js 12 8` with `TEND=200 TAVG=100` reproduces `lift_D12_H8_Re100.json` byte for byte.
  - Interactive Figure (`content/journal/live/lbm27.html`, `assets/js/lbm27.js`, `assets/css/lbm27.css`): cylinder wake, cavity, channel and Compare all, each animating from load and after a pick; the cylinder slider stops at Re 150 (stable for 1,000 passes; Re 160 diverged at about 670); if a run diverges the solver restarts and says so. 4,796 words, 6 figures, 4 tables, 7 equations, 20 references, 21-page PDF. Downloads: `lbm_appendix.js`, `chmltech-lbm-browser-solver.zip` (a clean unzip reproduces `results.json`, 94 runs).
- **Red team:** independent red-team agent; 1 blocker (live figure froze on divergence), 6 majors and 16 minors fixed, the lid-corner flaw found during the fixes corrected in the engine, confirmation pass "ready to publish" and its five follow-ups fixed; report `content/cfd/redteam/journal_i27.md`.
- Site: card and listings (245 articles; homepage stat stays 240+), CFD reading list, `journal_pages.py` topic, `seo_titles.py` title. Build: `content/journal/proc/paper_v106_i27.py` (added to `build.py`), test harness `content/journal/proc/models/lbm/`, figures `content/journal/figure-scripts/lbm_figs.py`.

## V5.115 — 2026-12-04
- **Two new Insights posts (Process Engineering), companions to the Vol. 106 journal papers:**
  - **"When Should You Clean a Heat Exchanger? Fouling, Margin and a Simple Digital Twin"** (`content/articles/when-should-you-clean-a-heat-exchanger-fouling-margin-and-a-simple-digital-twin.json`): what fouling costs, the margin trap (TEMA area 2.1 cleanings a year and C$298k/yr; TEMA + 20% C$77k; 8 m² nearly stops cleaning but the clean shell stalls at low load), four ways to monitor fouling (hybrid within 20% in 14 of 20 runs after a month), forecasting, a seven-step checklist and the downloads. Two tables. Built on Issues 21 and 23.
  - **"Is Your Contingency a Guess? Setting Capital Contingency With Monte Carlo"** (`content/articles/is-your-contingency-a-guess-setting-capital-contingency-with-monte-carlo.json`): what contingency is for, why a flat 10% is overrun 54% of the time, P50 C$110.7M / P80 C$116.4M, the correlation mistake (P80 contingency 8% too low), contingency by estimate class (38%, 27%, 16%, 21% first-of-a-kind), an eight-step method with the AACE 118R-21 scope caution. One table. Built on Issue 20.
  - Covers, Insights cards, sitemap, `llms.txt`, short search titles (`seo_titles.py`), and "Start here" reading-list entries (equipment list after heat exchanger sizing; plant-project list after CAPEX/OPEX estimation).
- **Journal follow-ups, Vol. 106 Issues 19, 20, 22 and 23.**
  - **Issue 23 (hybrid digital twins): new Excel template download**, `assets/journal/code/chmltech-hybrid-twin-template.xlsx` (builder `content/journal/proc/models/twin/build_twin_xlsx.py`). Paste clean records and the current run's records: it learns the Reynolds-number correction to the Gnielinski coefficient, estimates hybrid and physics-only fouling for every record, fits Kern–Seaton over 80 values of τ, and forecasts the hours to the design-case limit, with a linear-growth warning and an optional calendar date. On the paper's appendix plant it learns 0.863 and forecasts 1,618 h against a true 1,650 h (checked against a NumPy recomputation). The limits paragraph mentions it.
  - **Issue 22 (AI agent calculation benchmark):** the Introduction cites the companion study, Issue 16 ("Can an LLM Assess a Factory?"); 24 references.
  - **Issue 20 (cost contingency):** Section 2 states that the burn rate applies only to delay from the listed risk events (schedule growth within normal productivity is already in the indirect and EPCM ranges). No numbers changed.
  - **Issue 19 (critical spares):** the public Excel template no longer carries the internal Changelog sheet.
  - PDFs for Issues 20, 22 and 23 reprinted; changes recorded in each paper's `corrections` list; publication dates unchanged. `content/journal/proc/build.py` accepts an optional `REVISED` per paper.
## V5.113 — 2026-12-04
- **Fix: raw citation code on AI Leadership Parts 9 and 10.** In callouts, three citations showed as text, for example `{cite("gartner_ag")}`, instead of numbered source links. They now show as [2] and [8] links. Part 9's source list now includes the Gartner source it had been missing.
- Guard: `content/articles/ail_articles.py` now stops the build if any page still contains unrendered `{cite(...)}`, `{plink(...)}` or `{CASE}` text. A check of every page on the site found no other cases.

## V5.114 — 2026-12-04
- **New Insights series: Profitability series (5 parts)**, category Financial Management (also tagged Strategy), with the same worked example as the Working capital series: Fraser Precision Fabricators ($10M make-to-order steel fabricator) and Pacific Harbour Supply ($20M MRO distributor).
  - Part 1 `post/revenue-quality-for-smes`: real growth after price, gross profit per employee, customer concentration measured in contribution, repeat revenue.
  - Part 2 `post/gross-margin-bridge-for-smes`: what belongs in COGS, a price-volume-cost gross profit bridge.
  - Part 3 `post/opex-and-operating-leverage-for-smes`: opex per dollar of gross profit, fixed and variable costs, degree of operating leverage.
  - Part 4 `post/normalized-ebitda-for-smes`: normalizing adjustments, how buyers and lenders use EBITDA, illustrative enterprise value, EBITDA to cash.
  - Part 5 `post/contribution-margin-and-break-even-for-smes`: break-even at EBITDA and pre-tax level, the volume a discount needs, contribution per bottleneck hour and per product line.
  - Each part has KaTeX equations, SVG figures, tables and a slider calculator with manufacturer and distributor presets; related articles show the other four parts.
  - Sources: `content/articles/pf_articles.py` with `content/articles/pf/` (`pmodel.py` holds every number; `q1.py` … `q5.py`; `pfcommon.py`). Calculators `assets/js/pf1.js` … `pf5.js` (written by the build). Series changelog: `content/articles/pf/CHANGELOG_Profitability.md`.
  - Independent red team review before publication (finance and numbers; pages and calculators); all findings fixed (margin bridge method, job margins consistent with the company contribution margin, EBITDA vs pre-tax break-even, lender treatment of adjusted EBITDA, enterprise value wording, family payroll tax caveat, a calculator id clash).
- Shared with the Working capital series: `assets/css/wc.css` gains row-header table styles and mobile table captions with a scroll hint; `assets/js/wc.js` gains slider formats for $M with two decimals, $k, margin points and multiples (existing calculators unchanged).
- **Insights "Start here"**: the series sits after the Working capital series on the Strategy & Growth shelf and follows it in the "Improve cash flow and get paid sooner" reading list (`content/insights/finder.json`).

## V5.113 — 2026-12-04
- **Reactor jacket post now shows solved CFD** (equipment sizing series Part 6, `post/sizing-a-reactor-jacket-jacket-types-area-and-cooling-capacity`). The Plain, Dimple and Half-pipe choices show the coolant-side flow solved in Journal Vol. 106, Issue 26: the 3D jacket water speed is the solved speed, and a new "Inside the jacket" panel draws each case (plain and half-pipe: cross-section to scale and a side view with tracers at the solved speed, coloured by speed or temperature; dimple: the plane between the welds with tracers in the solved flow and the local h map) beside a bar chart of the three solved coefficients with the post's value marked. The batch side shows the Issue 24 pitched blade turbine flow (impeller moved to a third of the vessel diameter to match). The internal coil, which neither paper covers, stays schematic and the chip says so. Field file `assets/data/cfd/jacket/post/jacket.json` (107 KB, 23 KB gzipped), loaded as the model nears the screen; built by `content/cfd/jacketpost/make_post_field.py`.
- Caption rewritten (sources, limits: short periodic sections, idealized geometry, dimple unvalidated; tracers at one fifth of real speed; the panel stays at the design flow; heat balance and arrows remain the post's design method). New "CFD check" paragraph and data-sheet row with the paper's h, U and capacity beside the post's (from `results.json`). "Updated Dec 4, 2026".
- **CFD series Part 1:** the note now says both 3D models (agitator and jacket) show solved CFD.
- **Fix found at integration:** the jacket model only animated while its 3D view was on screen, so the "Inside the jacket" panel below it froze once scrolled into view (almost always on phones). It now keeps animating while either part is visible (`assets/js/rx3d.js`); checked in headless Chromium at 1280 and 390 px: 3D view and panel move for every jacket, no console errors.
- `assets/css/oee.css` panel styles (asset version stamp refreshed in the posts that load it).

## V5.112 — 2026-12-04
- **AI Leadership Part 9: both tables now fit inside the article.**
  - Table 5 (Coastline's three order-entry options) has shorter headers and cells. The explanations moved into the caption: monthly cost covers the licence or hosting and support, and trial accuracy is the share of lines read correctly on 200 real purchase orders.
  - The vendor scorecard has its option-name boxes above the table, and the column headers show the names. The table uses fixed column widths, so it fits at 1366, 1024, 768 and 390 px with no sideways scrolling. Phones get smaller cells, and headers break only at spaces or hyphens. Styles: V3 blocks in `assets/css/ail.css`.

## V5.111 — 2026-12-04
- **AI Leadership series, Parts 9 to 11** (optional extras after the core eight), each with an interactive tool:
  - Part 9, choosing AI vendors and partners: ten questions for vendors, privacy accountability (PIPEDA, Quebec s. 17), contract terms, lock-in and exit, and a three-vendor scorecard with must-have criteria.
  - Part 10, responsible AI and customer trust: the lessons of Moffatt v. Air Canada, the rules that apply in December 2026, five commitments, when to disclose AI, handling AI errors, and a customer-facing AI risk check.
  - Part 11, from AI pilots to an AI operating system: why pilots stall, four stages (figure), six building blocks, a 12-month roadmap, and a maturity check.
- The series now has 11 parts on every page: series boxes, previous/next navigation (Part 8 now leads to Part 9), card labels, the scorecard (areas mapped to Parts 9–11), the Insights "Lead and manage AI" goal, the site-wide AI Leadership bands and sidebar card, and the AI menu.
- Fix: `content/gen/series_labels.py` now recognizes clean article links (without `.html`), so series labels on cards refresh again.
- Styles: V2 block at the end of `assets/css/ail.css`. Series changelog and red-team report: `content/articles/ail/`.

## V5.110 — 2026-12-04
- **The site now points to the AI Leadership series.** All links are added on every build by the new `content/gen/ail_links.py` (run from `seo_pass.py`, between `<!--ail-*-->` markers, safe to rerun):
  - **AI articles** (49 posts in the Insights category Artificial Intelligence, journal papers included; not the series itself): a compact "AI Leadership series" card in the sidebar, under the Contents box and above "Work with Chmltech", with "Start with Part 1" and a link to the free scorecard.
  - **Homepage** (between Latest insights and Free training), **AI consulting**, **AI Operating System**, **AI Models**, **Open-Source Models**, **AI Tools Landscape** and **AI practice exams**: a full-width band listing the eight parts as numbered links, with "Start with Part 1" and "Free AI Leadership Scorecard". Each page has its own opening line (for example, on AI Models: "The model is one decision…").
  - **Digital Assessment results**: a "Lead it, not just buy it" card after the AI tools block. The Digital Roadmap PDF's "Next step" section now links the series and the scorecard (`assets/js/assess.js`).
  - **AI menu** on every page: a fourth item, "AI Leadership series" (`content/gen/nav_ai_dropdown.py`).
- Styles: the V5.110 block at the end of `assets/css/styles.css` (`.ail-band`, `.ail-parts`, `.ail-side`, `.ail-da`, `.nav-dd-sep`).

## V5.109 — 2026-12-04
- **In-page links now land below the sticky header**: clicking a source number such as [4], or an entry in an article's contents, scrolled the target under the 85 px header, so the reader landed past it. `html{scroll-padding-top}` (124 px on desktop, 96 px on phones) fixes it site-wide, and the source the reader jumped to is highlighted in pale yellow. V5.109 block at the end of `assets/css/styles.css`.

## V5.108 — 2026-12-04
- **Series navigation, site-wide**: every numbered series article (15 series, 77 articles) now ends with one standard block instead of plain "← Part n / Next: Part n →" links: a progress line ("<Series> · Part n of N") with one dot per part, and two equal cards, "Previous · Part n-1" and "Next · Part n+1" (the next card emphasized; the whole card is the link). Part 1 shows "Start of the series"; the last part shows "Series complete" with a link to Insights. On phones the cards stack with Next first. Generated on every build by `content/gen/series_nav.py` (run from `seo_pass.py`) from the `series` field in `content/articles/*.json`; the old ec-next, oee-next and wc-next blocks are removed from the built pages. Series that had no previous/next links (Cybersecurity, CFD, Inventory, Warehouse and others) now have them.
- **Practice exam blocks as cards** ("Test what you have read" on articles, "Practice exams for this course" on free courses): each exam is a card with an icon chosen from the exam name, the question count and a "Start exam" button; the last card, in a lighter style, opens the category's full exam library. Less empty space above the block. `mini()` in `content/gen/exam_hubs.py`.
- The disclaimer note at the end of the AI Leadership and Canada SME outlook articles now sits in a quiet box above the navigation.
- **Article paragraph alignment**: the opening (lead) paragraph now spans the full text column (it was capped at 620 px, so its right edge did not line up with the rest of the article) and has space below it; paragraphs in the AI Leadership and Canada SME outlook articles now have normal spacing between them (they had none).
- Styles: the V5.108 block at the end of `assets/css/styles.css` (`.sx-*`, `.xc-*`).

## V5.107 — 2026-12-04
- **New Insights series: AI Leadership series (8 parts)**, category Artificial Intelligence (also tagged Strategy), on leading and managing AI in a Canadian SME. One fictional worked example (Coastline Supply, a 25-person Vancouver distributor) runs through every part, and each part has one interactive tool:
  - Part 1 `post/ai-is-a-leadership-decision-not-an-it-project`: the five owner decisions; five-decision check.
  - Part 2 `post/one-page-ai-strategy-for-smes`: priorities to use cases, one-page template; value vs feasibility matrix.
  - Part 3 `post/budgeting-for-ai-real-cost-and-payback-for-smes`: full cost, pricing models, build/buy/partner; payback calculator and stage gates.
  - Part 4 `post/ai-governance-for-small-businesses`: traffic-light data rule, laws that already apply (PIPEDA, Quebec s. 12.1, Ontario ESA AI disclosure, Moffatt); AI policy builder.
  - Part 5 `post/leading-your-people-through-ai-change`: the jobs conversation, champions; ADKAR readiness check.
  - Part 6 `post/ai-skills-by-role-upskill-hire-or-partner`: skills by role, training plan and B.C. Employer Training Grant; upskill, hire or partner helper.
  - Part 7 `post/managing-a-hybrid-team-of-people-and-ai-agents`: five autonomy levels, swim-lane workflow, agent supervision; autonomy picker.
  - Part 8 `post/measuring-ai-kpis-and-the-90-day-review`: four layers of measures, KPI card; 90-day review dashboard.
  - Source `content/articles/ail_articles.py` with `content/articles/ail/` (`ailcommon.py` sources and helpers, `p1.py` … `p8.py`, `CHANGELOG_AI_Leadership.md`). Styles `assets/css/econ.css` + `assets/css/ail.css`; scripts `assets/js/ail1.js` … `ail8.js` (Part 3 also `econ.js`).
  - Two independent red-team reviews (facts and sources; pages and tools), 46 findings, all fixed. Reports in `content/articles/ail/redteam/`.
- **New tool: AI Leadership Readiness Scorecard** `ai-leadership-scorecard` (generator `content/gen/ai_leader_page.py`, script `assets/js/ai-leader.js`): 24 questions in six areas, score by area, top priorities linked to the series, 90-day plan, emailed PDF report (`report_kind=aileader`).
- **Report worker V30** (`content/worker/chmltech-report-worker.js`): adds the `aileader` report type; deployed 4 Dec 2026 (version 0ea55fd6) and confirmed with a live Cyber Readiness report.
- **Insights "Start here"**: new priority "Lead and manage AI in the business" (AI & Digital column, after "Adopt AI in the business") and the AI Leadership series first on the AI & Digital shelf (`content/insights/finder.json`).
- **Cyber Readiness Assessment**: hero stat "13 + OC" now reads "13 + planning" with the label "Cyber Centre baseline controls, plus organizational controls"; the report text and PDF now say "1 question; it scores zero" instead of "1 questions".

## V5.106 — 2026-12-03
- **Insights "Start here", priority "Plan for 2027: economy, tariffs and budget": the reading list now runs Part 1 to Part 6 of the Canada SME outlook series** (Part 6 was listed first, so the list numbers and the "Part n of 6" labels disagreed). The intro adds "Short on time? Part 6 has the plan." Data: `content/insights/finder.json`; rebuilt with `content/gen/insights_finder.py` and `seo_pass.py`.

## V5.105 — 2026-12-03
- **New Insights series: Canada SME outlook series (6 parts)**, in a new category, **Economy & Outlook** (also tagged Strategy & Growth). It turns the 18 Nov 2026 report "Canada's split-screen economy" and its 3 Dec 2026 revised edition into six articles. Every figure carries a numbered source, and each part has a "Data as of 3 December 2026" box.
  - Part 1 `post/canadian-economy-2026-what-it-means-for-smes`: GDP by quarter, forecasts, inflation, the policy rate, jobs, provincial budgets; profit-before-tax calculator.
  - Part 2 `post/us-tariffs-2026-what-canadian-smes-need-to-know`: tariff timeline (Section 232, IEEPA, Section 338 and its stacking, import bans), Canada's counter-tariffs and remission; landed-duty calculator.
  - Part 3 `post/budget-2026-what-it-means-for-canadian-smes`: Budget 2026 measures for SMEs, the Productivity Super-Deduction and Mega Deduction; tax-value-of-investment calculator.
  - Part 4 `post/canadian-sectors-2026-who-gains-and-who-is-squeezed`: interactive sector heatmap (filter and sort).
  - Part 5 `post/canadian-smes-in-2026-financing-ceba-and-ai-adoption`: credit, CEBA, insolvencies and AI adoption; AI payback calculator.
  - Part 6 `post/canada-sme-outlook-2027`: 2027 forecasts and scenarios, decision timeline, a 2027 plan; scenario calculator.
  - Source `content/articles/econ_articles.py` with `content/articles/econ/` (`data.py` holds every number with its source key, `ecommon.py` the sources, citations and figure helpers, `p1.py` … `p6.py` the parts, `CHANGELOG_Canada_SME_Outlook.md`). Styles `assets/css/econ.css`; scripts `assets/js/econ.js` and `econ1.js` … `econ6.js`.
  - New category wiring: `CAT_NAMES` in `content/gen/add_article.py`, the Strategy & Growth group in `assets/js/insights-filter.js`, cover family "economy" (motif `m_split`) in `content/gen/covers.py`, exam hub mapping in `content/gen/exam_hubs.py`.
  - Insights finder: new priority "Plan for 2027: economy, tariffs and budget" (first in Strategy & Growth) and the series on the Strategy & Growth shelf (`content/insights/finder.json`).
  - Two independent red-team reviews (facts against current sources; pages, figures and calculators) before publishing; every finding was fixed. Reports in `content/articles/econ/redteam/`.
  - Note: the Bank of Canada decides on 9 December 2026; Parts 1 and 6 name it as the next decision and need a rate update afterwards.

## V5.104 — 2026-12-03
- **Insights "Or follow a series": the 14 series are shelved in four theme rows**, the same themes as the priority columns above (V5.103): **AI & Digital** (Cybersecurity), **Operations & Quality** (Inventory, Warehouse layout, Warehouse operations, OEE), **Strategy & Growth** (Quote-to-cash, Working capital, Business case series) and **Process Engineering**, numbered 1 to 6 as one project path: FEED, Scale-up, Equipment sizing, CFD, Process safety, Commissioning ("read in this order").
  - Cards are more compact and every series description is now one short line (about 60 characters), so the cards line up. Links unchanged.
  - Data: `series_themes` in `content/insights/finder.json` replaces `series_order` (the build stops if a series on the cards is not in a row, or is in two). Build: `content/gen/insights_finder.py`. Styles: the V5.104 block in `assets/css/insights-finder.css` (4 cards per row; theme label above the cards and 2 per row below 1080 px; 1 per row below 640 px). Rebuilt with `seo_pass.py`. Checked at 1440, 900 and 390 px.

## V5.103 — 2026-12-03
- **Insights "Start here": the 17 priorities are grouped in four theme columns** instead of 17 identical boxes: **AI & Digital** (Adopt AI, Build AI agents, Apply AI on the plant floor, Select an ERP/CRM, Cyber attacks), **Operations & Quality** (Increase output, Reduce inventory, Leaner warehouse, Improve a business process, ISO 9001), **Strategy & Growth** (Cash flow, Funding, Win more customers) and **Process Engineering** (Scale-up, Plant start-up, Equipment sizing, CFD). Theme names and accent colours match the topic groups of the article filter below. Each priority is a plain row with its article count; the selected row is highlighted with a blue bar. Clicking still opens the same reading list under the columns; `#goal-<id>` links unchanged.
  - Data: `themes` in `content/insights/finder.json` (the build stops if a goal is missing from a theme or in two). Build: `content/gen/insights_finder.py`. Styles: the V5.103 block in `assets/css/insights-finder.css` (4 columns, 2 below 1080 px, 1 below 640 px). Rebuilt with `seo_pass.py`. Checked at 1440, 900 and 390 px.

## V5.102 — 2026-12-03
- **Homepage hero buttons on one row:** Book a Strategy Call, **Watch Chmltech Intro** (was "Watch the 15-second intro", now in the middle) and Explore Solutions. The three hero buttons are slightly more compact (15 px text, 18 px side padding, 10 px gap; class `hero-btns`, so other buttons are unchanged). From 981 to 1279 px wide, where the hero text column is narrower, the video button reads "Intro" (screen readers still hear "Watch Chmltech Intro"). Under 640 px the three buttons stack full width in the same order. Styles: the "V5.102 hero buttons" block at the end of `assets/css/styles.css`. Checked at 1920, 1440, 1280, 1279, 1100, 1024, 981, 980, 768, 640, 639 and 390 px.

## V5.101 — 2026-12-03
- **Homepage: 15-second intro video.** A third hero button, "Watch the 15-second intro", opens the video in a dialog (native `<dialog>`; Esc, the × button or a click outside closes it and pauses the video; focus returns to the button). Under the video, "Ready to talk?" with a Book a Strategy Call button, which gets focus when the video ends. The video loads only when opened (`preload="none"`), so the hero's first load is unchanged. Opening it logs a Clarity event, `intro_video_open`.
  - Files: `assets/video/chmltech-intro.webm` (VP9/Opus, 1.0 MB), `chmltech-intro.mp4` (H.264/AAC 720p, 1.3 MB, fallback), `chmltech-intro-poster.jpg`.
  - Script `assets/js/intro-video.js`; styles: the "V5.101 homepage intro video" block at the end of `assets/css/styles.css`.
  - `VideoObject` structured data on the homepage (`data-video="intro"`, separate from the `data-seo` block) so the video can appear in video search results.
  - Rebuilt with `seo_pass.py` (asset version stamps, sitemap lastmod).

## V5.100 — 2026-12-02
- **Working capital series: "Related articles" now shows the other four parts of the series**, in series order, on every part (was only the previous and next part, so Part 1 and Part 5 had a single full-width card). Source: `related` in `content/articles/wc_articles.py`; the five posts rebuilt with `add_article.py`, then `seo_pass.py`.

## V5.99 — 2026-12-02
- **New Insights series: Working capital series (5 parts)**, in a new category, **Financial Management** (also tagged Operational Efficiency). One worked example runs through all five: Fraser Precision Fabricators ($10M make-to-order steel fabricator) and Pacific Harbour Supply ($20M MRO distributor), illustrative Vancouver companies.
  - Part 1 `post/operating-working-capital-for-smes`: operating versus accounting working capital, day counts, the cash cost of growth.
  - Part 2 `post/receivable-days-dso-for-smes`: DSO, best possible DSO and average days delinquent, aging, where the days go.
  - Part 3 `post/inventory-days-and-turnover-for-smes`: DIO, turnover, GMROI, carrying cost, inventory by stage.
  - Part 4 `post/payable-days-dpo-for-smes`: DPO, paying on the due date, negotiated terms, early-payment discount decision.
  - Part 5 `post/cash-conversion-cycle-for-smes`: CCC valued lever by lever, 90-day plan, monthly scorecard.
  - Each part has LaTeX equations (KaTeX), SVG figures, tables and a slider calculator with manufacturer and distributor presets.
  - Sources: `content/articles/wc_articles.py` with `content/articles/wc/` (`model.py` holds every number; `p1.py` … `p5.py`; `wccommon.py`). Styles `assets/css/wc.css`; scripts `assets/js/wc.js` (shared) and `wc1.js` … `wc5.js` (written by the build). Series changelog: `content/articles/wc/CHANGELOG_Working_Capital.md`.
  - Independent red team review before publication (finance and numbers; pages and calculators). All findings fixed, including DSO scope of invoicing delays, purchases-based DPO within agreed terms, BC GST/PST in receivables and payables, no property tax on inventory, carrying cost saving shown as an upper limit, equation overflow, contrast and mobile figures.
- **New category "Financial Management"**: `add_article.py` (`CAT_NAMES`), Insights topic filter under Strategy & Growth (`assets/js/insights-filter.js`), cover family "business" (`covers.py`), exam hub mapping to Business and Finance (`exam_hubs.py`).
- **Insights "Start here"**: the series is on the series shelf after the Quote-to-cash series and leads the "Improve cash flow and get paid sooner" reading list (`content/insights/finder.json`).

## V5.98 — 2026-12-02
- **Courses page: new "Cyber Security" topic filter** (after "Digital & automation"). Cybersecurity and Ransomware Basics, Payment Fraud and Business Email Compromise, and CyberSecure Canada and CPCSC Certification move to it from "Digital & automation" (now 5 courses). Running AI Agents Safely stays under AI. Data: `content/courses/finder.json` (`topics.cyber`); rebuilt with `content/gen/course_finder.py`.

## V5.97 — 2026-12-02
- **Three new free courses (27 in total):**
  - *Payment Fraud and Business Email Compromise for SMEs* (`challenge-page/payment-fraud-and-business-email-compromise.html`; source `content/courses/src/payment_fraud.py`): 16 lessons in 4 modules, 3 labs (classify: normal / call back / fraud; calculator: cost of controls against one loss; self-assessment), 6 figures, 20-question exam.
  - *CyberSecure Canada and CPCSC Certification for SMEs* (`challenge-page/cybersecure-canada-and-cpcsc-certification.html`; source `content/courses/src/cyber_certification.py`): 16 lessons in 4 modules, 3 labs (effort/assurance matrix; classify tasks by Level 1 control group; readiness self-assessment), 6 figures, 20-question exam.
  - *Running AI Agents Safely: Containment and Controls for SMEs* (`challenge-page/ai-agent-containment-for-smes.html`; source `content/courses/src/agent_containment.py`): advanced; 16 lessons in 4 modules adapted from the Canadian AI Safety Institute's *Technical Guidelines for AI Agent Containment* (ISED, 2026), paraphrased; 3 labs (classify: allow / approve / block for an invoice agent; impact-reversibility matrix; containment self-assessment), 6 figures, 20-question exam. Added to the "AI builder" path after Multi-Agent Systems.
- **Independent red team review** of all three courses before publication (reports: `content/cyber/redteam/course-payment-fraud.md`, `course-cyber-certification.md`, `course-agent-containment.md`). Fixes applied:
  - All knowledge checks and exam questions rewritten so the correct option is no longer the longest and every distractor is a plausible misconception; `_common.py` gains `check_lengths()` (build fails if a correct option is clearly the longest, or the longest in more than 40% of questions).
  - Payment fraud: StatCan "method of attack" wording; Verizon figure marked as phishing simulations; "stop most losses" claims removed; sources section added; DMARC wording and figure colours corrected; losses chart moved to lesson 1, six-month caveat, no total; PIPEDA, RCMP (contact the receiving bank) and CAFC phone details; clearer lab items.
  - Certification: CAN/DGSI 104 is listed at no charge ("get", not "buy"); CPCSC timing updated and "check each solicitation"; PSPC scoping guidance (scope must include email, phones, paper, home workspaces and IT provider staff); Level 3 three-yearly assessment; exact Level 1 control names; "specified information" defined; quarterly account review and one-year evidence retention; figure fixes (no "Total", stack caption).
  - Agent containment: incident findings restated in their testing context; OT and physical processes out of scope; supply-chain advice for MCP servers, plug-ins and community nodes; guidance for hosted agents that act with the user's own access; evidence-backed go-live gate; blocked attempts still alerted; non-endorsement notice and source link; relaxation figure now a one-way ladder; layer figure reordered with an independence note.
- **Shared player and figures:** `figures.js` bars gain `total=False` and `unit_one`, stack gains an optional `hint`; calculators clamp negative inputs; lesson tables are keyboard-focusable; matrix lab rows stack on phones under 480 px.
- **Course player:** new `fraud_controls` calculator in `assets/js/course.js`.
- **Course finder:** both courses added (Beginner and Intermediate, Digital & automation); the "Cyber Safe Business" path is now Cybersecurity basics → Payment fraud → Certification.
- **Course sources:** `_common.py` gains `balance_exam()` so exam answers cycle evenly through positions.
- Hero art: `content/courses/art/payment-fraud.svg`, `cyber-certification.svg`, `agent-containment.svg`.

## V5.96 — 2026-12-01
- **Homepage figures updated:** "Insights articles and journal papers" 140+ → 210+ (215 on the Insights page) and "Free practice exam questions" 16,800+ → 17,400+ (about 17,420–17,440 across the 147 exams in `exams/`, counted from each exam's question list; the count matches the stated size in 127 of 128 exams that state one). "300+ Digital Adoption Plans" and "8 industries" (the eight on the Industries page) unchanged.
- `add_article.py` and `add_journal_paper.py` now also keep the homepage's articles figure current (total rounded down to the nearest 10, with "+").

## V5.95 — 2026-12-02
- **New Chmltech Online Journal paper: Vol. 106, Issue 26, "Heat Transfer in Plain, Dimple and Half-Pipe Jackets: CFD Against the Correlations"** (Process Engineering; `post/heat-transfer-in-plain-dimple-and-half-pipe-jackets-cfd-against-the-correlations`). Paper 2 of the CFD plan. Reactor R-101's jacket duty from equipment sizing Part 6 (values imported from `sizing_jacket_article.py`); the coolant side of each jacket solved in OpenFOAM v1912 (k–ω SST, walls resolved to y⁺ ≤ 0.43 on the heated wall) on periodic sections: spiral-baffled plain jacket channel, half-pipe channel and a dimple-jacket unit cell, with temperature solved on the frozen flow; laminar and turbulent-pipe checks.
  - Coolant-side h, finest mesh: plain 1,488 W/m²K (Gnielinski 1,447, +3%), half-pipe 5,801 (5,986, −3%), dimple 5,823 (smooth-channel Gnielinski 4,673, +25%, at 2.8 times the smooth-channel friction). The post assumed 1,000 / 5,000 / 2,500 W/m²K, so it is on the safe side; overall U and cooling capacity (168 / 193 / 195 kW against 154 / 194 / 182 kW) move at most 9% because the vessel side limits U. Unbaffled plain jacket (Lehrer): 762 W/m²K, so the baffle is what makes the post's 1,000 attainable.
  - Uncertainty: about ±10% for the plain and half-pipe channels (GCI 6.1–6.5%; Launder–Sharma changes the half-pipe Nu by 8%); the dimple cell is idealized and unvalidated (two meshes, the coarsest settled into a limit cycle and is excluded; at least ±20%). No published dimple correlation applies to this cell. Curvature was not solved; leaving out the coil factor is conservative.
  - Interactive Figure 6 (`content/journal/live/jkt26.html`, `assets/js/jkt26.js`, `assets/css/jkt26.css`): every view animates from load, a picked jacket or view stays and keeps moving, with a Compare all view. 4,655 words, 8 figures, 6 tables, 4 equations, 28 references, 26-page PDF. Downloads: `jacket_appendix.py` (CFD correction off by default; the dimple ratio is opt-in), `chmltech-reactor-jacket-cfd-model.zip` (reproduces `results.json` from a clean unzip), `chmltech-reactor-jacket-solved-fields.zip`. Solved fields for the jacket post's 3D model in `assets/data/cfd/jacket/` (the post is unchanged for now).
- **Red team:** independent red-team agent; 6 majors and 16 minors fixed (live figure animated only one view; uncertainty, dimple and curvature claims; residual reporting; appendix defaults), confirmation pass PASS, three cosmetic follow-ups fixed; report `content/cfd/redteam/journal_i26.md`. At integration a reference link to Issue 24 that pointed to a non-existent /journal/ path was corrected to /post/ (page and PDF).
- **`print_pdf.py`:** leaves out the site-wide "Test what you have read" exam promo, which otherwise added a page to the PDF when printed from the fully built site.
- Site: card and listings (215 articles, homepage included), CFD reading list, `journal_pages.py` topic, `seo_titles.py` title. Build: `content/journal/proc/paper_v106_i26.py` (added to `build.py`), model `content/journal/proc/models/jacket/` (meshes and solutions git-ignored), figures `content/journal/figure-scripts/jacket_figs.py`.

## V5.94 — 2026-12-01
- **Agitator post now shows solved CFD flow** (equipment sizing series Part 7, `post/sizing-an-agitator-impeller-types-flow-patterns-and-power`). With baffles fitted, Re ≥ 10⁴ and a turbine selected, the 3D model's colours, particles and streamlines come from the OpenFOAM solution in Journal Vol. 106, Issue 24 (steady MRF, k–ε): the average of the plane through a baffle and the plane midway between baffles, bilinear on the 48 × 48 r–z grid, speeds scaled with rpm (turbulent range). Rushton two-loop and axial single-loop patterns come from the data; the anchor, the unbaffled tank and thick liquid keep the schematic field, and the corner chip says "solved CFD" or "schematic". Field file `assets/data/cfd/stirred/post/agitator.json` (132 KB, 27 KB gzipped) loads when the model nears the screen; built by `content/cfd/agitator/make_post_field.py`. Caption rewritten with the source and limits (one averaged cut, frozen rotor, coarse-to-medium mesh, flat-bottomed CFD tank shown in a dished head). Text: a "CFD check" after Step 5 (pitched blade 1.71 kW at 84 rpm against 1.84 kW; Np 1.18, finer meshes towards 1.28) and the paper's Np and Nq for all three turbines, imported from `results.json`; "Updated Dec 1, 2026".
- **CFD series Part 1:** its note now says the agitator model is solved and only the reactor jacket model is still schematic (Paper 2 in progress).
- **Homepage:** "All 159 articles" corrected to 214. `add_article.py` and `add_journal_paper.py` now update `index.html` with every other page.
- **Fix in `add_article.py`:** existing cards were not recognised because `seo_pass.py` strips ".html" from listing links, so re-running it on an existing post added a duplicate card, bumped the counts and added a sitemap entry (the cause of the duplicate Issue 24 card in V5.92), and `add_journal_paper.py` warned falsely that older papers had no card. The lookup now accepts links with or without ".html"; re-running on the agitator post leaves `insights.html` and `sitemap.xml` unchanged. The Insights page's stored total (`data-total`), left at 215 by the V5.92 duplicate, is corrected to 214.

## V5.93 — 2026-12-01
- **Journal Vol. 106, Issue 25, Figure 2 (live surrogate figure):** clicking "Compare all models" or "Gaussian process with 95% band" no longer stops the animation. Choosing a view now keeps the automatic sweep running in that view, and the view stays as chosen instead of alternating every 24 s; only moving a slider pauses the sweep (resumes after 60 s idle), as before. `assets/js/sur25.js`; asset version stamp refreshed by `seo_pass.py`. Checked in headless Chromium: the inputs keep moving after each view click, the slider pauses them, no console errors.

## V5.92 — 2026-12-01
- **New Chmltech Online Journal paper: Vol. 106, Issue 25, "AI Surrogate Models for CFD: Answers in Milliseconds and Where They Fail"** (Division of Artificial Intelligence and Machine Learning; Artificial Intelligence, also Process Engineering; `post/ai-surrogate-models-for-cfd-answers-in-milliseconds-and-where-they-fail`). Paper 6 of the CFD plan, built on Issue 24.
  - Dataset: 54 OpenFOAM cases of the Issue 24 reactor R-101 at its coarse mesh level (steady MRF, k–ε, 90° sector), varying the pitched blade turbine's blade angle (30–60°), D/T (0.25–0.50) and C/T (0.20–0.50): 32 Sobol training points, 8 held-out, an anchor, 4 extrapolations, 8 active-learning picks and an optimum check; 47 settled, 7 rejected and described one by one; 9.7 core-hours.
  - Gaussian process, quadratic response surface and a small neural network against the published values: held-out Np error 5–7% (published 10.5%), Nq 3–4% (12.3%); the ranking of the three is within the GP's hyperparameter spread. GP ±2σ covered 75% (Np) and 86% (Nq) of leave-one-out cases. Worst extrapolation: Nq at D/T 0.55, GP +56% outside its own band. POD field surrogate: median plane error 19% held out, 33% extrapolated.
  - The surrogate's optimum (predicted 1.11 kW, a 15% saving) failed its CFD check: 5–11% more power than the Issue 24 geometry, no saving; the GP's own power band was ±42%. Active learning: inconclusive once kernel and training size are held equal. Coarse-mesh Np about 13% below the Issue 24 extrapolated value, so the surrogate learns the coarse-mesh CFD.
  - Interactive Figure 2: three sliders with the GP prediction and its uncertainty band against the solved cases (`content/journal/live/sur25.html`, `assets/js/sur25.js`, `assets/css/sur25.css`; `build.py` gains a `LIVE` hook). 4,797 words, 7 figures, 3 tables, 4 equations, 23 references, 21-page PDF. Downloads: `surrogate_appendix.py` (predicts from the trained GPs), `chmltech-cfd-surrogate-model.zip` (dataset, scripts, trained models; reproduces the paper's results from a clean unzip).
- **Red team:** independent red-team agent; 1 blocker (Figure 3 paired each CFD value with the wrong prediction), 3 majors and 13 minors fixed; confirmation pass PASS; report `content/cfd/redteam/journal_i25.md`.
- **Issue 24:** Kresta & Wood (1993) reference now carries its DOI (10.1002/cjce.5450710107), confirmed against the McMaster record; page and PDF updated.
- **Build:** `content/journal/proc/paper_v106_i25.py`, model `content/journal/proc/models/surrogate/` (OpenFOAM fields git-ignored), figures `content/journal/figure-scripts/surrogate_figs.py`; new `content/journal/proc/print_pdf.py` renders a journal PDF from the built page (`print_pdf.py <site root> <slug> <volume> <issue>`). Site: card and listings (214 articles), CFD reading list, `journal_pages.py` topic, `seo_titles.py` title. Fixed a duplicate Issue 24 card and sitemap entry left by re-running `add_journal_paper.py` on an existing paper.

## V5.91 — 2026-11-30
- **New Chmltech Online Journal paper: Vol. 106, Issue 24, "CFD of a Stirred Reactor: Three Impellers Against Textbook Power and Pumping Numbers"** (Process Engineering; `post/cfd-of-a-stirred-reactor-three-impellers-against-textbook-power-and-pumping-numbers`). Reactor R-101 from equipment sizing Part 7 (10 m³, T = H = 2.34 m, four T/12 baffles, D = 0.88 m at 84 rpm, water-like liquid; values imported from `sizing_agitator_article.py`) solved in OpenFOAM v1912: steady MRF, standard k–ε with wall functions (realizable k–ε as a check), periodic sectors (180° Rushton, 90° pitched blade and generic four-blade hydrofoil), 194,879–426,298 cells, plus a 72,891 / 198,197 / 503,510-cell mesh study on the pitched blade turbine.
  - Power numbers from impeller torque (wall torque within 0.2% in the main runs): Rushton 5.07, pitched blade 1.18 (extrapolated about 1.28, GCI 8%, not mesh-independent), hydrofoil 0.294. The Rushton is low against thin-disc data at this scale (5.7–6.5 from Bujalski et al.), so its match with the textbook 5.0 is partly coincidence; stated in the paper. Pumping numbers 0.785 / 0.834 / 0.552. Dissipation integral recovers 62–68% of the power, the known k–ε shortfall.
  - For the agitator post: the pitched blade turbine draws 1.71 kW at 84 rpm against the post's 1.84 kW; the 3.0 kW motor stands. Equal-power blend time is the same for every impeller by construction of the correlation, said so.
  - Limits disclosed: frozen rotor, zero-thickness blades and baffles, hubless axial impellers, shaft and frictionless core, blade y+ above the wall-function range, mesh quality per case, surface-dependent Nq.
  - 3,948 words, 6 figures, 7 tables, 4 equations, 23 references, 21-page PDF (`assets/journal/pdf/chmltech-journal-vol106-issue24.pdf`). Downloads: `stirred_appendix.py`, `chmltech-stirred-reactor-cfd-model.zip` (case set-ups, scripts, logs, results), `chmltech-stirred-reactor-solved-fields.zip`. Solved velocity fields for the agitator post's 3D model in `assets/data/cfd/stirred/` (arrays indexed [r][z]); the post itself is unchanged for now.
- **Red team:** independent red-team agent; 7 majors and 15 minors fixed (all text; one post-processing fix moved Nq about 1%), confirmation pass PASS, report `content/cfd/redteam/journal_i24.md`. The Kresta & Wood (1993) DOI could not be confirmed and is left out.
- **Site:** Insights card and journal listings (213 articles), "Check a design with CFD simulation" reading list, `journal_pages.py` topic, `seo_titles.py` title. Build: `content/journal/proc/paper_v106_i24.py` (added to `build.py`, with a per-paper `PUBLISHED` date), model `content/journal/proc/models/stirred/` (meshes and solutions git-ignored; scripts regenerate them), figures `content/journal/figure-scripts/stirred_figs.py`.

## V5.90 — 2026-11-30
- **Cyber Readiness Assessment wording:** an area mapped to one control now reads "Baseline control 7" (singular) on the results screen, in the emailed report and in the "What it checks" cards; areas with several controls keep "Baseline controls 4, 8, 9, 13".
- **Report worker:** V29 deployed, with the `RL` rate limiter binding (2 requests per 60 seconds per IP and email) added in the Cloudflare dashboard.

## V5.89 — 2026-11-30
- **New Insights series: "Cybersecurity series", eight parts (Digital Technology), for owners and managers of Canadian small businesses.** Every figure is cited to its source (numbered citations, sources checked November 2026); worked examples are illustrative.
  - **Part 1, "Why Attackers Target Small Businesses, and What One Bad Week Costs"** (`post/why-attackers-target-small-businesses-and-what-an-incident-costs`): Statistics Canada 2025 survey, Cyber Centre ransomware outlook, Verizon and Sophos figures; six-stage attack chain with the control that breaks each stage; payment fraud; incident cost example and calculator (`assets/js/cyber1.js`).
  - **Part 2, "Cybersecurity for Small Businesses in Canada: The 13 Baseline Controls That Stop Most Attacks"**: the existing post reworked at its address (original 2023 date kept); the controls in plain language, five to do first with ten-minute checks, a 13-control self-check (`cyber2.js`), costs, 90-day plan; CyberSecure Canada now run through the Standards Council of Canada against CAN/DGSI 104. `v473b_articles.py` no longer writes this post.
  - **Part 3, "Backups That Survive Ransomware"**: the 3-2-1-1-0 rule, an animated attack replay that loops and lets readers pick a stage, restore-time calculator (`cyber3.js`), quarterly restore test.
  - **Part 4, "Business Email Compromise and Payment Fraud"**: CAFC figures, the call-back rule as a swim lane, red-flag example email (`cyber4.js`), the first hour after a loss.
  - **Part 5, "Identity and Access"**: MFA methods from weaker to phishing-resistant, MFA coverage check (`cyber5.js`), admin rights, leavers, quarterly access review.
  - **Part 6, "A One-Page Cyber Incident Response Plan"**: seven-step first hours, privacy breach reporting (PIPEDA, Alberta, B.C., Quebec), plan builder that prints only the plan (`cyber6.js`), tabletop exercise.
  - **Part 7, "Cyber Insurance for Canadian Small Businesses"**: IBC and Statistics Canada figures, coverage, underwriting questions mapped to the baseline, readiness check (`cyber7.js`).
  - **Part 8, "CyberSecure Canada, CPCSC and Customer Questionnaires"**: CAN/DGSI 104, CPCSC levels and the 13 Level 1 controls mapped to the baseline, decision guide (`cyber8.js`).
  - Sources: `content/articles/cyber_part1_article.py` … `cyber_part8_article.py`, shared `cyber_common.py`; styles `assets/css/cyber.css`.
- **New page: Cyber Readiness Assessment (`/cyber-readiness-assessment`).** About 55 questions in 12–13 steps, mapped to the Cyber Centre's Baseline Cyber Security Controls for Small and Medium Organizations (V1.2: organizational controls and the 13 controls, official titles), the 13 CPCSC Level 1 controls (ITSP.10.171) and an indicative check of CAN/DGSI 104 additions. Results: score by area, control-by-control status (key requirements must be met), top priorities, things to find out, 90-day plan, insurer checklist, province-specific obligations; PDF report emailed through the report worker (`report_kind=cyber`). Clarity masked on the assessment. Source `content/gen/cyber_assess_page.py`; script `assets/js/cyber-assess.js`; styles `assets/css/cyber-assess.css`.
- **Report worker V29** (`content/worker/chmltech-report-worker.js`): cyber report type; Turnstile hostname check that fails closed when the hostname is missing; rejects PDFs with scripts, launch actions or embedded files; optional rate limit by IP and email through a Cloudflare Rate Limiting binding named `RL` (for example 3 per hour). Deploy before using the cyber report form.
- **Red team:** three rounds of independent review (posts and assessment), the last a pre-publish check; reports in `content/cyber/redteam/` (`final-posts.md`, `final-assessment.md`). Final-round fixes:
  - Assessment: baseline control 3.9 now needs DNS filtering, WPA2/WPA3 Wi-Fi and separate guest Wi-Fi to show In place (firewall only = Partly); a separate key floor (`kf`) so one-time training shows Partly, not Gap; area labels corrected ("Organizational controls"; Email and payment fraud = control 9); counts show controls "that apply"; online banking no longer counted toward CPCSC 03.05.03; isolated end-of-support devices no longer a CPCSC gap; CAN/DGSI 104 text limited to what public sources support; CPCSC timing ("required at contract award") and optional PSPC tool; intro steps match the wizard.
  - PDF: font size and weight restored after a page break.
  - Privacy page names Cloudflare and Resend as processors of emailed reports.
  - Posts: phone layout of the Part 2 self-check, swim lane alt text, arrow end points in the Part 3 animation, Part 6 isolate step wording, two redirected source links updated.
- **Insights:** cards with series label "Cybersecurity series · Part n of 8", series shelf entry, and a new "Start here" list "Protect the business from cyber attacks" (`content/insights/finder.json`).

## V5.88 — 2026-11-29
- **New Insights series: "CFD series", six parts (Process Engineering), published November 29, 2026.** CFD that a process engineer at a small or mid-sized company can use and trust. Every number in the articles comes from a solved simulation or code in `content/cfd/partN/`, traced in each part's `RESULTS.md`. Parts 2–5 were solved in OpenFOAM v1912 (serial, laminar or RANS, 2D or axisymmetric); Part 1 runs a live solver in the reader's browser.
  - **Part 1, "What CFD Is, and When It Is Worth Paying For"** (`post/what-cfd-is-and-when-it-is-worth-paying-for`). Figure 2 is a live D2Q9 lattice Boltzmann solver (new shared engine `assets/js/cfd-lbm.js`: TRT collision, halfway bounce-back, Zou–He inlet, sponge outlet, optional pressure outlet for steady internal flows): cylinder, square, plate and airfoil, Re 10–160, speed or vorticity colour, live Strouhal number and drag, Compare all. Cylinder at Re 100: St 0.182 measured, 0.163 extrapolated to zero blockage, 0.6% from Williamson. Where CFD pays in a process plant, five questions before paying for it, and the series map.
  - **Part 2, "How to Read a CFD Result: Contours, Vectors and Streamlines"**. Laminar backward-facing step at Re 800 (Gartling 1990), 96,000 cells: reattachment 6.09 H against 6.10, upper bubble 4.77–10.51 H against 4.85–10.48, points read from a second-order wall shear. Figure 2 shows the one solution as contours, vectors, streamlines (integrated in the browser) and a draggable line plot, with colour-scale traps; checklist for reading a CFD report.
  - **Part 3, "The Mesh: Why the Same Problem Gives Different Answers"**. Lid-driven cavity at Re 1000 on 20² to 160² meshes against Botella & Peyret (1998): error 17.9% to 0.34%, Richardson extrapolation within 0.04%, GCI 0.5% (Celik et al. 2008); same 1,600 cells placed at the walls 3.0% against 10.0% in the middle; CPU time grows about as cells^1.9.
  - **Part 4, "Turbulence Models in Plain Language"**. Driver & Seegmiller (1985) backward-facing step, NASA TMR set-up, six RANS models on a wall-function mesh: reattachment 5.39 to 6.39 H against 6.26 ± 0.10 measured (16% spread); wall-resolved SST 6.45 and Spalart–Allmaras 6.03, in line with NASA's published values, so the ranking depends on the wall treatment.
  - **Part 5, "Can You Trust It? Checking CFD Against Hand Calculations"**. The 1½-in. line of equipment sizing Part 5: laminar within 0.14% of Hagen–Poiseuille; turbulent rough-wall k–ε 17% below Colebrook (about 3 points from k–ε, the rest from the rough-wall function; smooth wall −3.2%), design value kept at 69 kPa per 100 m; 90° bend r/D 1.5, K = 0.26 with 80 bores downstream, within 1.3% of Rennels & Hudson. Five checks in order, and red flags in a CFD report.
  - **Part 6, "Buy, Outsource or Build: What CFD Costs a Small Company"**. Researched prices checked November 2026 (US dollars unless marked, sources listed; assumptions labelled), SR&ED after Bill C-15 and the Budget 2026 proposals, NRC IRAP; a three-year cost and break-even calculator for buy, cloud, outsource, open source and physical tests only, with presets.
- **Red team.** Each part was checked by an independent red-team agent (numbers rerun, physics, sources, figures in headless Chromium at 1280 and 390 px), fixed and confirmed; reports in `content/cfd/redteam/partN.md`. Notable fixes: Part 4's realizable k–ε had silently stopped solving its k equation (OpenFOAM skips a field whose residual is below tolerance); all cases now set `minIter 1` and the build checks logs for skipped solves. Part 4's final browser check was by the builder only.
- **Insights:** cards in reading order, series label "CFD series · Part n of 6", series shelf entry after Equipment sizing, and a new "Start here" list "Check a design with CFD simulation" (`content/insights/finder.json`). Article counts 205. Sitemap 418 URLs; `llms.txt` updated.
- **Build:** sources `content/articles/cfd_part1_article.py` … `cfd_part6_article.py`; figure markup `content/articles/fig3d/cfd1.html` … `cfd5.html`; scripts `assets/js/cfd-lbm.js`, `cfd1.js` … `cfd6.js`; styles `assets/css/cfd1.css` … `cfd6.css` (linked from each article body); figure data `assets/data/cfd/partN/`; cases, run scripts, logs and results `content/cfd/partN/`; builder brief `content/cfd/BRIEF.md`, red-team brief `content/cfd/RED_TEAM.md`. Then `add_article.py`, `insights_finder.py .`, `seo_pass.py .`.

## V5.87 — 2026-11-29
- **Open-source LLM leaderboard: table headers lined up with their columns.** The explorer and benchmark tables carried the class `stack`, which `styles.css` already uses as a flex column, so each table rendered as a flex box and the header row sized its columns separately from the rows. Renamed to `os-stack`; header and body edges now match within 1px at every width from 1001 to 1920px. The phone card layout now applies at 1000px and below (it was 600px, which left the table wider than its box between 601 and 1024px), every value is labelled with its column name (the labelling script was missing from the published page), and a "Sort by" select replaces the hidden header buttons there.
- **Open-source LLM leaderboard: numbers that no longer read as contradicting each other** (reported: "180 of 373 fit" next to a table of 4).
  - The "Can I run it?" panel says the total is across all eight types, shows how many models of each type fit, and ranks each type's pick on the same benchmark as the explorer, named under the pick. Each row opens the explorer on that type and benchmark with "Fits my hardware" on.
  - "Show every model that fits" clears the other filters and also shows models without a result.
  - Tab badges and "Rank by" counts follow the active filters. The count line says how many matching models have no result on the chosen benchmark, with a "Show them too" link, and the empty table says the same.
  - Memory is rounded the same way for display and for the fit test. Use-case cards follow the chosen precision. The developer filter is kept across tabs.
  - Hardware presets state the memory usable for models; shorter preset and precision labels fit on phones; the memory note lists every multiplier and overhead.
- **Site-wide layout fixes found by the red team:**
  - AI Models page: the chart "Benchmark" select no longer makes the page scroll sideways on phones (`llm.css`).
  - Long display equations and unbroken spreadsheet formulas no longer widen the page on phones; KaTeX's hidden MathML is contained and equation boxes get a little vertical padding so glyphs are not clipped (`styles.css`, `journal.css`).
  - `oee.css`: the full-width table body now applies only to tables without a header row, so a header row added later cannot be misaligned.
  - Process Analysis Case Study exams I–V: the progress bar matches the phone padding; Commercial Scale-Up Calculations exam: the long section tag wraps.
  - All 476 pages fit a 390px screen with no sideways scroll.
- **Checks:** two red-team agents — one for table and layout alignment (all tables on the site, 14 widths, every tab and benchmark, three rounds), one recomputing every count from the data (18 hardware × precision combinations, all panel buttons, 70 random filter combinations, two rounds). All findings fixed.
- **Repo:** `content/oss/__pycache__/` removed from the repository (ignored from now on).

## V5.86 — 2026-11-28
- **New page: Open-Source LLM Leaderboard (`/open-source-llm-leaderboard`, menu: AI ▸ Open-Source Models).** 373 open-weight models on Hugging Face from 94 developers, with 964 benchmark results from 48 maintainer-run boards, snapshot of November 28, 2026. Eight model types: chat and reasoning, coding, embeddings, rerankers, vision, document OCR, speech to text, text to speech.
  - **Can I run it?** 29 hardware presets (6 GB laptop GPU to 8 × H200 server, Macs from 16 to 512 GB, AMD Ryzen AI Max+ 395, DGX Spark, CPU-only) at 4, 8 or 16-bit: how many models fit and the strongest of each type that fits. Memory is the published 4-bit file size where there is one, otherwise parameters × 0.6 / 1.07 / 2 GB per billion, plus room for an 8,000-token conversation.
  - **Best by use case:** 12 cards (general chat, hard reasoning, coding agents, web and app builders, small models, fewest made-up facts, document search, rerankers, images, document OCR, speech to text, text to speech), each with the top five, the best on one 24 GB GPU and the best free for commercial use.
  - **Explorer:** tabs per model type, a benchmark selector, search, filters (licence, size, developer, region, fits my hardware, in Ollama, hide older models), sortable columns and a details row with every score and its source, the licence in plain words, Ollama tag, 4-bit file and hosted price.
  - **Charts:** score versus memory with the best-for-its-size line, score versus downloads, and licences by developer.
  - **Licences** are classed as free for commercial use, commercial with conditions (user or revenue caps, use policies, regional limits) or non-commercial, each with a plain-words summary and a link to the full text.
- **Research and red team.** Five research agents (one per type) used the Hugging Face API, the Ollama library, OpenRouter and each benchmark maintainer's own board or data file; developer self-reported scores are not used. Three independent red-team agents then checked every score (958 results, 48 boards), every conditional or non-commercial licence plus the most downloaded, a random sample of facts, and coverage. Their 105 findings were applied: 11 scores removed (wrong checkpoint or hosted API build), 27 corrected, 3 licence classes changed, 20+ dates and sizes fixed, 49 models added, 1 fine-tune removed. Every change is logged in `content/oss/changes.json`.
- **Site:** the "AI" dropdown on every page has a third item, Open-Source Models (`content/gen/nav_ai_dropdown.py`), and the footer's Explore column links the page. The AI Models page hero links to it. Sitemap now 412 URLs; `llms.txt` updated.
- **Build:** data `content/oss/models_final.json` (from `content/oss/research/*.json` and `content/oss/redteam/*.json` by `content/oss/scripts/merge_all.py` and `apply_redteam.py`); page settings `content/oss/config.py`; body `content/oss/body.html`; generator `content/gen/os_llm_page.py`; script `assets/js/os-llm.js`; styles `assets/css/os-llm.css`. Page changelog: `content/oss/CHANGELOG_OS_LLM.md`.

## V5.85 — 2026-11-27
- **Five new Chmltech Online Journal papers, Volume 106, Issues 19–23: process and operations decisions under uncertainty.** Published November 27, 2026. Each paper has a cover, a PDF (`assets/journal/pdf/chmltech-journal-vol106-issue19.pdf` to `issue23.pdf`, printed with the running footer), an Insights card, a sitemap entry, `llms.txt` line and a place in an Insights "Start here" reading list. Every paper was checked twice by an independent red-team agent (numbers traced to the model outputs, engineering, references, figures) before publication.
  - **Issue 19, "Stocking Critical Spare Parts Under Uncertainty: When ABC Analysis and Safety Stock Formulas Fail"** (Division of Operational Excellence; Inventory Management, also Operational Efficiency). Thirteen critical spares for the 50,000 t/y plant, set by holding cost plus expected lost production with Palm's theorem and a discrete-event simulation over 2,000 scenarios: the cost optimum holds 13 parts worth C$336,000 at C$152,000 a year; a 95% ready-rate rule leaves C$1.3 million a year of lost production. Screening indices, decision map and guide. 5 figures, 5 tables, 4 equations, 20 references. Downloads: `spares_appendix.py`, `chmltech-critical-spares-model.zip`, `chmltech-critical-spares-template.xlsx` (live Palm/EBO calculator).
  - **Issue 20, "Setting Cost Contingency by Monte Carlo: P50, P80 and the Risks Behind Them for a C$100 Million Process Plant"** (Process Engineering, also Operational Efficiency). Correlated estimate ranging of 12 accounts plus eight risk events over 50,000 iterations: P50 C$110.7M, P80 C$116.4M; flat 10% is overrun 54% of the time; independence understates the P80 contingency by 8%; AACE 118R-21 scope stated for the Class 4/5 cases. 5 figures, 5 tables, 4 equations, 20 references. Downloads: `contingency_appendix.py`, `chmltech-cost-contingency-model.zip`, `chmltech-cost-contingency-template.xlsx` (live 5,000-iteration simulation).
  - **Issue 21, "Sizing the Feed Preheater Under Fouling Uncertainty: Area Margin, Cleaning and Condensate Stall"** (Process Engineering). The Issue 8 feed preheater sized against uncertain Kern–Seaton fouling over seasonal operating cases: the TEMA area needs 2.1 cleanings a year (C$298k/yr), TEMA + 20% still C$77k; 8 to 9 m² stops cleaning but the clean shell stalls at low load. 5 figures, 5 tables, 4 equations, 23 references. Downloads: `preheater_appendix.py`, `chmltech-preheater-fouling-model.zip`, `chmltech-preheater-fouling-template.xlsx`.
  - **Issue 22, "Can an AI Agent Do Process Engineering Calculations? A Benchmark of Three Models, With and Without Code"** (Division of Artificial Intelligence and Machine Learning; Artificial Intelligence, also Process Engineering). Claude Haiku, Sonnet and Opus 5.5 on 35 tasks, by reasoning and with Python: 298 of 300 answers within tolerance; design reviews 16 to 20 of 20 depending on the grader; the smallest model missed condensate stall. 3 figures, 3 tables, 23 references. Downloads: `ai_benchmark_grade.py`, `chmltech-ai-agent-calc-benchmark.zip` (tasks, reference code, answers, rubric, run conditions).
  - **Issue 23, "Hybrid Digital Twins for Heat Exchanger Fouling: Physics, Machine Learning and the Combination Tested on a Steam Preheater"** (Process Engineering, also Artificial Intelligence). Four fouling monitors on 20 synthetic plant histories with known truth: the hybrid's fouling RMS error is a tenth of physics-only, and after one month it forecasts the cleaning within 20% in 14 of 20 runs; the comparison's built-in advantages are disclosed. 4 figures, 4 tables, 4 equations, 18 references. Downloads: `twin_appendix.py`, `chmltech-hybrid-twin-model.zip`.
- **Build:** `content/journal/proc/build.py` builds Issues 19–23 from `paper_v106_i19.py` to `paper_v106_i23.py`; models in `content/journal/proc/models/` (`spares`, `contingency`, `preheater`, `aibench`, `twin`); figures from `content/journal/figure-scripts/` (`spares_figs.py`, `cont_figs.py`, `hx_figs.py`, `aibench_figs.py`, `twin_hx_figs.py`, data in `figure-scripts/data/`). Topics in `journal_pages.py`, short search titles in `seo_titles.py`, reading lists in `content/insights/finder.json`. `insights.html` now lists 194 articles.
## V5.84 — 2026-11-27
- **Three new Chmltech Online Journal papers, Volume 106, Issues 16–18: industrial large language models for smart factory assessment and optimization.** Published November 27, 2026 in the Division of Artificial Intelligence and Machine Learning. Each paper has a cover, a PDF (`assets/journal/pdf/chmltech-journal-vol106-issue16.pdf` to `issue18.pdf`), an Insights card and a sitemap entry. All three were checked by a reference agent and red-teamed before publication.
  - **Issue 16, "Can an LLM Assess a Factory? Validating AI-Scored Smart Factory Maturity Against Human Assessors"** (`post/can-an-llm-assess-a-factory-…`). Covers an evidence-first scoring pipeline and a validation design against two human assessors. It includes a simulation of the study (weighted kappa, bias, coverage, non-inferiority power; 300 studies per point, plus a calibration case). Download: `assets/journal/code/llm_assessor_validation_sim.py`.
  - **Issue 17, "The LLM Should Not Do the Arithmetic: A Tool-Grounded Architecture for OEE and KPI Analysis"** (`post/the-llm-should-not-do-the-arithmetic-…`). Tests eight OEE calculation errors on four weeks of data from a composite three-line bottling plant, then sets out a tool-grounded KPI architecture. Downloads:
    - `oee_appendix.py`
    - `chmltech-oee-llm-testset.zip`: dataset, reference and error study, 24-question test set and grader.
  - **Issue 18, "From Plain English to Optimal Schedule: Verifying LLM-Written Scheduling Models"** (`post/from-plain-english-to-optimal-schedule-…`). Uses 30 Monday snapshots of the Vol. 106, Issue 4 plant, a reference CP-SAT model, five dispatching rules and eight hand-injected formulation faults. Four verification gates are tested with and without a warm start, using deterministic solver settings. Downloads:
    - `llm_schedule_gates.py`
    - `chmltech-llm-scheduling-model.zip`
- Model and paper sources: `content/journal/ilm/`. Build: `python3 -I content/journal/ilm/build.py`. Figures: `content/journal/figure-scripts/ilm_figs.py`. Topics added to `TOPIC` in `content/gen/journal_pages.py`.
- **Insights "Start here" panel:**
  - All three papers added to "Use AI in the plant".
  - Issues 18 and 17 added to the production-output list.
  - `content/gen/insights_finder.py` now also reads card links in the clean form without `.html`. `seo_pass.py` strips `.html` from those links, so the script had stopped running on the current `insights.html`.
- Article counts 186 → 189; `sitemap.xml`, `llms.txt` and `content/gen/lastmod.json` updated by `seo_pass.py`.

## V5.83 — 2026-11-27
Free self-paced courses: the final exam now opens only after every lesson is complete (all 24 course pages, through the shared course player).
- **Exam gate.** `assets/js/course.js` checks that lessons 1–N are all marked complete before building the exam. Labs are optional. Learners who already passed keep access to their exam and certificate.
- **Locked state.** In the course outline the exam row shows a lock icon and a lessons-done count (e.g. 12/16) in place of "20 Q", and has `aria-disabled` plus a screen-reader note. The overview's "Go to the final exam" button reads "Final exam: unlocks after all N lessons" while the exam is locked.
- **Exam page guard.** Opening `#exam` or `#certificate` directly (link, bookmark) while locked shows a panel listing the lessons still to complete, a progress bar and a "Continue: lesson N" button, never the questions.
- **Reset** locks the exam again. Progress stays in the browser, so the gate guides learners; it is not a secure lock.
- Cache-busting hashes updated for course.js and course.css on all course pages.

## V5.82 — 2026-11-27
On-site fixes from the November 2026 SEO audit (checked against the live code first; the audit was based on Brave's out-of-date copy of the site, so its schema, meta description, thin-page and technical items were already done).
- **Homepage services grid.** The row of 11 bare "↗" links under "What we do" is now an "All services" grid of 12 cards (Leadership Operating System added), each with a linked heading, a one-line description and a "Learn more" link.
- **Homepage no longer repeats the Solutions page.** The three core service cards and the five approach steps on the homepage have shorter wording of their own; the full text stays on Solutions.
- **Plain email links on every page.** "info [at] chmltech [dot] com" (a `js-mail` link rebuilt by script after load) is now a normal `mailto:info@chmltech.com` link on all 257 pages. Crawlers that do not run scripts (Brave, AI assistants) saw the "[at]" text, and the plain address was already in the JSON-LD on every page. New `content/gen/site_fixes.py`, run by `seo_pass.py`, converts any `js-mail` link it finds, so pages that copy an old header or footer are fixed at the next build. `content/gen/lastmod.py` treats both link forms as the same content, so this did not move any sitemap dates.
- **Solutions structured data:** an `ItemList` of the 12 service pages (each a `Service` provided by Chmltech) on `solutions.html`, built in `seo_pass.py`.
- **Spelling:** Canadian "-ize" throughout: "prioritise" (Solutions), "optimised/optimises/optimisation" and "analyses" (verb) in the Digital Assessment and AI Tools data, fixed in the pages and in `content/assess/*.json` and `content/aitools/source/ai_tools_V9.json`. Titles of cited papers keep their published spelling.
- Sitemap: only Home, Solutions, Digital Assessment and AI Tools take today's date.

## V5.81 — 2026-11-26
- **Practice-exam category hubs (10 new pages).** Search Console listed 119 of the 147 library exams as "Discovered – currently not indexed", and 100 of them had a single link pointing at them (the Training page). New `content/gen/exam_hubs.py`, run by `seo_pass.py` on every build, adds one hub per category at the site root: `/ai-practice-exams`, `/ai-use-case-practice-exams`, `/software-and-sql-practice-exams`, `/cybersecurity-practice-exams`, `/lean-six-sigma-and-iso-9001-practice-exams`, `/chemical-engineering-practice-exams`, `/business-and-economics-practice-exams`, `/operations-practice-exams`, `/critical-thinking-practice-exams`, `/pmp-and-agile-practice-exams`. Each has an introduction, every exam in the category with its description and question count, related free courses, related articles and links to the other nine hubs. Built from `content/gen/exam_cats.json`, so new exams appear on their hub at the next build.
- **Links to the hubs and exams:** Training gets a "Practice exams by subject" row; each of the 24 free courses gets a "Practice exams for this course" block; each of the 186 indexed articles gets a "Test what you have read" block (the matching hub plus the three exams whose names best match the article title, chosen from the article's Insights category). After this release the median library exam has 4 links pointing at it, up from 1. The exam files are not touched.
- Sitemap: 393 → 403 URLs.

## V5.80 — 2026-11-26
- **Sitemap dates now follow real content changes.** Pages other than articles used to take their `<lastmod>` from their last git commit, so every sitewide edit (menu, footer, analytics, the V5.77 link clean-up) moved the date of every page at once: 207 of 393 URLs were dated Nov 23–24. Google re-crawled those pages instead of new ones (62% of Googlebot requests in Search Console's Crawl stats were "Refresh"), while 239 pages sat under "Discovered – currently not indexed". New `content/gen/lastmod.py` fingerprints each page's own content (the `<head>`, header, nav, footer, JSON-LD, Clarity, asset version stamps and `.html`/`./` link forms are left out) and keeps `{page: [fingerprint, date]}` in `content/gen/lastmod.json`; `seo_pass.py` reuses the stored date while the fingerprint is unchanged and gives today's date when it changes. The store was seeded from git history (`python3 content/gen/lastmod.py seed .`). After this release only 5 URLs carry Nov 23–24 dates (AI Tools Landscape, AI Models, Solutions, Distribution & Warehousing, WMS demo showcase), the pages that really changed then. Articles keep their own `dateModified`. Library exams use the same store (they had all been dated Nov 23 by the V5.76 analytics change; now Nov 14, the day they moved to chmltech.com).

## V5.79 — 2026-11-24
- **AI Tools Landscape, list view:** the last column header ("Free · Open · Canada / Compare") was cut off because the table was wider than its frame. Units now wrap under the price, the tool column gives up width, flag chips wrap, and the header sits on two lines. The table now fits without sideways scrolling from 600 px wide up; between 901 and 980 px, beside the filter panel, the Category column is hidden (it stays in the filters and the tool panel). On phones the column shows only the checkbox; each checkbox carries the tool's name for screen readers.
- **AI Tools Landscape, bubble chart:** dots are coloured by layer, in the same five colours as the landscape map's layer headers, with a legend and a colour dot on each layer button. Highlighting a layer keeps its colour and turns the other layers grey.

## V5.78 — 2026-11-24
- **New page: AI Tools Landscape (`/ai-tools`).** 988 current AI tools in 50 categories and 5 layers (foundation models and assistants, builder stack, agents and automation, business functions, creative and media), checked against each vendor's own site in November 2026 and reviewed by an independent red team.
  - **What it costs:** a price ladder of every tool's cheapest paid plan by category, the cost-per-output spread within categories, and a monthly cost calculator.
  - **Compare categories:** a sortable scorecard (free plan, open source, self-hostable, price hidden behind sales, typical price, Canadian companies, Canada hosting, vendor changes), open source versus paid by layer, and a price/free-plan bubble chart that highlights one layer at a time.
  - **Canada check:** tools with documented Canadian hosting (with a mark where it applies only to some plans), self-hosting, a French interface or a Canadian company; unchecked is shown as unchecked, never as "no". Ends with a Digital Assessment call to action.
  - **Landscape map** (collapsed by default; opens on search or filter) with filters, list view, tool drawer and 3-way compare; **vendor changes** by category with the recently retired tools; **method and FAQ** with the list-change flow.
  - Every chart has a PNG download (title, caption, legend) and a data table. Data: `assets/data/ai-tools.json` from `content/aitools/` (see README).
- **Main menu: "AI" dropdown** with AI Models and AI Tools Landscape on every page (desktop: hover or click; phones: expands inside the menu). Markup from `content/gen/nav_ai_dropdown.py`; styles moved into `styles.css`, behaviour into `main.js`. The footer's Explore column links the landscape, and the AI Models hero and the Digital Assessment's AI tools section link to it. `llm_page.py` and `ai_tools_page.py` mark the current page inside the dropdown.
- **Logo workflow** `.github/workflows/ai-logos.yml` (run by hand): fetches each tool's icon from its own website only (redirects off the site, private addresses, non-images and files over 2 MB are refused) and opens a pull request. Until it runs, tiles show monograms.
- `seo_pass.py`: `ai-tools.html` gets sitemap priority 0.9, like AI Models.

## V5.77.1 — 2026-11-23
- **IndexNow script** retries up to three times and logs the response body. The first automatic run got HTTP 403, most likely because it checked the key just after the key file went live. The full-sitemap run afterwards was accepted: HTTP 200 for 392 pages.

## V5.77 — 2026-11-23
- **Internal links now use the clean addresses.** About 10,700 links on 341 pages pointed at `page.html`, while every canonical tag and the sitemap use `/page`. GitHub Pages serves both, so Google saw two addresses per page (Search Console listed 17 pages as "Google chose different canonical"). `seo_pass.py` gained `clean_links`, which runs after the generators and rewrites a link only when its target file exists. `index.html` becomes `./`. The WMS demo app is untouched.
- **IndexNow for Bing:** key file `c3bf155879376468e8bf014cf323cbef.txt` at the root, plus `.github/workflows/indexnow.yml`. After each push to main it waits for Pages to publish, then submits the changed pages that are in `sitemap.xml`. It can also be run by hand to submit the whole sitemap.
- **Tests:** a new `scripts/site-seo.test.mjs` (no `.html` internal links; key file present) runs on every pull request via `site-checks.yml`.

## V5.76 — 2026-11-23
- **Microsoft Clarity now runs only on chmltech.com.** The loader returns straight away on any other host (localhost previews, test servers, the github.io address), so local testing no longer inflates the analytics. Clarity had recorded, for example, 180 sessions on `localhost:8765/digital-assessment.html`. The owner opt-out (`?notrack=on`) is unchanged.
- **`seo_pass.py`:** the loader gained the host check, and the pass now replaces older copies of the loader on every page (`refresh_clarity`, 395 pages updated), so future loader changes reach all pages.
- **Tests:** `scripts/wms-demo.test.mjs` checks that every page carries the host-checked loader.

## V5.75.1 — 2026-11-23
- **WMS demo reset box:** the new design now also applies in the Classic layout, where a more specific dialog rule had kept square corners and the old text colour (harbor-wms PR #9).

## V5.75 — 2026-11-23
- **WMS demo: redesigned "Reset this WMS demo?" box.** It was unstyled browser defaults; now it has:
  - rounded corners, spacing and a soft shadow over a dimmed, blurred page;
  - a reset icon, and the title and text in the demo's colours;
  - two clear buttons. "Keep exploring" is outlined and gets keyboard focus first; "Reset warehouse" is red, so the destructive choice stands out.
  - On phones the buttons stack full width.
  - It respects reduced motion, and the box is labelled for screen readers.
  - Built in harbor-wms (`demo/browser-entry.mjs`, styles in `scripts/build-browser-demo.mjs`).

## V5.74 — 2026-11-23
- **The WMS demo is renamed from Harbor WMS to Chmltech WMS** everywhere visitors see it:
  - the demo's logo, page titles, demo bar, help text, messages and translations;
  - the layout choice, now "Classic workspace" / "Modern workspace";
  - download filenames (`chmltech-wms-…`, `Chmltech-WMS-…`);
  - the sample company, now "Cedar Outdoor";
  - the showcase page `/wms-demo`, its screenshots (now `assets/media/wms-demo/chmltech-wms-*`, retaken with the new branding) and social image;
  - the Solutions, Distribution & Warehousing and Part 7 links. Part 7's note now reads "Chmltech's own WMS is not one of them".
- **Unchanged on purpose:**
  - internal identifiers keep "harbor" (storage keys, the layout value, the language event and the HarborSC/HarborTC font names), so visitors' saved demos and layout choices keep working;
  - the source repository is still `harbor-wms`;
  - the demo address stays `/WMS_demo/`.
- **How:** the rename is a final pass in harbor-wms `scripts/browser-demo-patches.mjs` (`renameProduct`), with a regression test. `content/gen/wms_demo_links.py` now replaces earlier versions of its link blocks, so wording changes reach the rendered pages.

## V5.73 — 2026-11-23
- **New: Harbor WMS demo showcase page** (`/wms-demo`, source `content/gen/wms_demo_page.py`). The indexable entry point for the browser demo:
  - what visitors can try, in eight modules;
  - a 10-minute workflow from receiving to shipping, with links that open the demo at each screen;
  - three screenshots (`assets/media/wms-demo/`);
  - how the demo stores data in the browser;
  - links to warehouse series Part 7, the Digital Assessment and the ERP selection course;
  - FAQ, and SoftwareApplication structured data.

  Title, H1 and description are registered in `seo_keywords.py`.
- **Links to the showcase page** from one shared source, `content/gen/wms_demo_links.py`, applied to the rendered pages and wired into the generators so rebuilds keep them:
  - Solutions: a section before "All solutions" (`build_v3.py`);
  - Distribution & Warehousing: a section after the interactive demo (`industry_pages.py`, `"wms_demo": true` in the industry JSON);
  - warehouse series Part 7: a "Try it yourself" box before Key points (`wh7_articles.py`, regenerated with `add_article.py`).

  Styles: the "V5.73 WMS demo links" block in `styles.css`.
- **WMS demo (`WMS_demo/`), rebuilt from harbor-wms** with `scripts/browser-demo-patches.mjs`:
  - **First load:** Harbor's Chinese fonts load only for Chinese text and the Chinese interfaces; the language menu labels use device fonts. A cold English first load fell from about 16.8 MB to 3.1 MB, with no font requests. Chinese interfaces, document previews and PDF export are unchanged.
  - **Users & backups → Demo data & storage:** explains browser-only saving, Reset, JSON and CSV exports, and that there are no real accounts or server backups. Its buttons (Reset demo, Download demo data, Export catalog, Activity log) all work.
  - **Data & settings:** the browser-storage wording replaces the shared-database text; Restore a backup is removed, and an attempted restore explains why inside the dialog.
  - **Unsupported actions** no longer appear to succeed: creating an account is refused with a message, the Load Chinese examples button is removed, and the server wording on the phone, Purchasing and Classic inventory screens now says data is saved in this browser.
  - **Sample data:** the two manufacturing families are named Travel and Classic gift sets (codes GS-TR-*, GS-CL-*), with plain run references, a fictional supplier name, plain location names and no test codes. Every date in the sample shifts forward by the days since the build each time a visitor starts or resets the demo, so manufacture orders stay due one and two weeks ahead instead of showing as overdue.
  - **Translations:** all new text is translated into Simplified and Traditional Chinese and French.
  - **Search:** every demo page is noindex.
  - **Analytics:** Microsoft Clarity with the `?notrack=on` opt-out. Custom events record demo open, each module opened, every completed action, milestones (PO received, order issued, pick finished, order shipped, units edited), Reset and blocked actions.
- **Red team QC (independent review), all findings addressed:**
  - **Privacy wording:** the showcase and the in-app note no longer say "nothing is sent to a server". They say records stay in the browser and that the site's Microsoft Clarity analytics records screens with record details masked; the showcase links to the Privacy page. The demo's interactive pages carry `data-clarity-mask="True"`.
  - **Inventory reconciliation:** shows an honest note instead of an error on opening, and no longer sends false "blocked" events.
  - **Removed server wording:** the phone-address setup in Barcode station. "Export backup" is now "Download demo data" (`harbor-wms-demo-…json`), and the QuickBooks notes say QuickBooks is disconnected in the demo.
  - **Fixes:** the dashboard's Mobile scanner link is now relative. English documents print, because the Chinese print-font check runs only on Chinese text.
  - **Translations:** the demo bar, reset dialog, help walkthrough and phone note are translated.
  - **Returning visitors:** visitors with an older saved demo get a notice to reset.
  - **Activity log:** shows local times and up to 500 entries.
  - **Date shift:** counts whole 24-hour periods, so sample timestamps never land in the future.
- **`seo_pass.py`:** pages in `WMS_demo/` get only the Clarity loader, never canonical URLs, structured data or sitemap entries. Before this change, a run would have added five demo pages to the sitemap. Rerun `seo_pass.py` after copying a new demo build so Clarity is added again.
- **Wording:** the showcase FAQ no longer says Chmltech does not sell a WMS; it invites a call about using Harbor. Part 7's note now says its four costed options are generic categories, and that Chmltech's own Harbor WMS is not one of them.
- **`/wms_demo/`** (any letter case) forwards to `/WMS_demo/` from `404.html`, keeping the path, query and `#module`. There is no second folder, so the repo has no two names that differ only by case, which would collide on Windows and macOS.
- **Tests:** `scripts/wms-demo.test.mjs` adds checks for analytics, noindex and sitemap exclusion, the font rule, the redirect, and the showcase links in pages and generators.

## V5.72 — 2026-11-22
- **Book page:** removed the "Paid expert sessions" section (Corporate Strategy CA$450, Operational Consulting CA$350, Project Management CA$250, one hour online) and the three paid-session options from the form's topic list. The page's meta and social descriptions, the SEO keyword source and llms.txt now say "Book a free strategy call" only. `build_v3.py` no longer adds the section or the options to the Book page. The Contact page form is unchanged.

## V5.71 — 2026-11-22
- **New: Warehouse layout series, Part 5: "From Layout to Cash: Inventory Turns and a Layout Payback Calculator"** (`/post/from-layout-to-cash-inventory-turns-and-a-layout-payback-calculator`). This completes the five-part series.
  - Shows the three ways a layout turns into cash: running costs, space and inventory.
  - Explains inventory turns and days of stock.
  - Runs a new Layout Lab check: can the dock take the same pallets in more, smaller deliveries? The as-is dock already cannot keep up; the redesigned one can, and so can the as-is dock with a second forklift.
  - Works out the break-even freight per extra delivery: $16 at a 10% cash carrying cost, $41 at 25%.
  - Distributor example: the layout pays back in 4.6–15.3 months on labour and detention alone (ten-day averages). Cycle stock freed: $300K once. Turns: 6.0 → 7.0.
  - Ridgeline example: pays back in 0.9–1.3 months on overtime alone. Turns: 4.00 → 3.95, because the second bin adds stock at the lines.
  - Ends with a one-table summary of the series.
- **Calculator:** `assets/js/wl5.js`.
  - Presets for the distributor (Parts 1–3) and Ridgeline (Part 4); readers can enter their own numbers.
  - Results: cash every year, cash once, payback (layout only and with all moves), cash over 3 years, turns and days of stock, cycle stock freed and break-even freight.
  - Inputs are clamped (blanks and negatives count as zero), and results are announced to screen readers.
- **Engine:** `opt.inTrucks` (the same pallets in more, smaller deliveries) and `opt.forks`. Parts 1–4 results are unchanged.
- **Numbers:** `content/articles/wl5_model.js` writes `wl5_results.json`, which `wl5_articles.py` quotes. `wl4_results.json` was regenerated (numbered-point positions only).
- **Links and lists:**
  - Part 1's mention of Part 5 and Part 4's "Next" now link to Part 5.
  - Part 5 was added to the "Run a leaner warehouse" reading list; the series shelf now shows 5 parts.
- **Red team QC:** two rounds before release, all findings addressed. Among them:
  - the carrying cost now counts only the cash part;
  - the layout-only payback is shown separately;
  - the "covered" and "never" payback states;
  - ten-day averages;
  - the second-forklift check;
  - phone-width equations;
  - calculator edge cases;
  - the Insights panel rebuilt.

## V5.70 — 2026-11-22
- **New: Warehouse layout series, Part 4: "Central Store, Supermarket or Kanban? Feeding the Production Line"** (`/post/central-store-supermarket-or-kanban-feeding-the-production-line`).
  - The plant: Ridgeline Coatings (the fictional Vancouver coatings maker of the ABC posts), with two mixing tanks and two filling lines, fed three ways:
    - from a central store, called when a load runs out;
    - from a line-side supermarket, called when a load runs out;
    - by a kanban milk run, with two bins and a run every 20 minutes.
  - Line minutes lost waiting for material at standard speed: 237 / 118 / 0. Handler hours: 4.3 / 2.4 / 1.9. Kanban holds 2.6× the stock at the lines.
  - One-change-at-a-time model checks show the trigger (calling before a load runs out) removes the waiting wherever material is kept. The supermarket's gain comes mostly from skipping the store's issue booking and part-number layout.
  - Includes milk-run sizing (and the late-card case), overtime cost ($178k a year for the central store, $89k for the supermarket), and supermarket racking for 68 positions.
  - New Figure 1: a plan of the plant with the supermarket highlighted as the one area that changes.
- **Layout Lab:** scenario `s=p4`.
  - Mixers and filling lines in 2D and 3D, with line running/waiting outlines and lamps, and the loads at the line.
  - The supermarket area is shaded, or outlined with dashes where there is none.
  - Part 4 KPI table, legend, model notes, and a "Line speed" slider (50–200%).
  - Engine and Lab script tags now carry `?v=5.70`.
- **Engine:** manufacturer mode (`mstore`, `mside`, `mkanban`) with line starvation, call or card triggers, milk runs and forklift top-ups of the supermarket, plus model-only options for the checks. Parts 1–3 results are unchanged.
- **Numbers:** `content/articles/wl4_model.js` writes `wl4_results.json`, which `wl4_articles.py` quotes.
- **Links:** Part 3's "Next" links to Part 4; Part 4 added to the "Run a leaner warehouse" reading list.
- **Red team QC:** three rounds before release (V1, V2 and V3 samples), all findings addressed.

## V5.69 — 2026-11-22
- **New: Warehouse layout series, Part 3: "Wide, Narrow or Very Narrow Aisles? Warehouse Density Against Access"** (`/post/wide-narrow-or-very-narrow-aisles-warehouse-density-against-access`). The Part 2 U-shape building with 4 m aisles (counterbalance truck), 3 m aisles (reach truck) and 2 m aisles (wire-guided turret truck). At 300 orders a day: 2,640 / 3,360 / 4,080 pallet positions; 18.0 / 17.7 / 17.5 picker-hours; the turret truck waits 9.4 minutes a shift for pickers to leave an aisle, rising to about 40 at 600 orders, when very narrow aisles pick slower than narrow aisles. Costs use published ranges (racking, trucks, superflat floors; USD at 1.42) and Metro Vancouver rent (CBRE Q3 2026 net asking plus additional rent): narrow aisles cost $185–539 an added position and pay back in 0.8–2.3 years against leasing the same space; very narrow aisles $479–1,314 and 2.1–5.8 years, only if the positions would otherwise be leased.
- **Layout Lab:** scenario `s=p3` (`wide`, `redesign` shown as "Narrow aisles", `vna`), with pallet positions and truck waiting in the KPI table, Part 3 numbered points and model notes. KPI headers shorten to "4 m / 3 m / 2 m aisles" on phones.
- **Engine:**
  - new `wide` and `vna` layouts;
  - slow SKUs share faces when SKUs outnumber faces;
  - per-truck put-away and wire-guidance times;
  - a VNA aisle lock (pickers and the turret truck never share an aisle).
  - Parts 1 and 2 results are byte-identical.
- **Numbers:** `content/articles/wl3_model.js` writes `wl3_results.json` (shift, volume sweep, ten seeds and the cost model), quoted by `wl3_articles.py`. Part 2's "Next" links to Part 3; Part 3 added to the "Run a leaner warehouse" reading list.
- **Fixes:**
  - The Part 2 post's contents list had picked up another article's; it is rebuilt.
  - Lab cards no longer overflow at phone width (Part 2 too).
- **Red team QC before release:** 3 high, 2 medium and several minor findings, all addressed:
  - the VNA lock leak at aisle-end cells;
  - the wrong contents lists;
  - phone overflow;
  - VNA costs made consistent with the model;
  - unsupported claims reworded;
  - a weak source replaced.

## V5.68 — 2026-11-21
- **New: Warehouse layout series, Part 2: "U-Shape, Straight-Through or L-Shape? Choosing a Warehouse Flow Pattern"** (`/post/u-shape-straight-through-or-l-shape-choosing-a-warehouse-flow-pattern`). The Part 1 distributor, racks, orders and trucks in three flow patterns: U-shape (the Part 1 redesign), straight-through (receiving on the west wall, shipping on the east) and L-shape (receiving on the south wall toward the corner, shipping on the east). At 300 orders a day picking hardly changes (17.7 / 17.9 / 17.6 picker-hours; within 0.5–2.8% on ten other simulated days). Put-away depends on where receiving sits: 2.15 / 2.24 / 1.91 forklift minutes a pallet, and dock-to-stock of 33 / 38 / 14 minutes. A model-only U-shape with its receiving doors moved to the middle matches the L-shape (1.95 min). Also covered: what the shift does not show (site, dock capacity, separation, growth), rules-of-thumb tables, a five-step check, and what the model leaves out.
- **Layout Lab extended for the series:** `s=p2` in the address (`#embed&s=p2` in the article) opens Part 2's three layouts; without it, the Lab is Part 1 as published.
  - Docks on the south, west or east wall, each with its own yard and lane. Trucks are driven in each wall's frame and back in from the driver's side.
  - Panes, view buttons ("All three" plus one per pattern), fault lists and the KPI table are built for N layouts, with the best value in each row marked.
  - Single views use their own plan extents.
  - Engine (`wl-engine.js`):
    - doors on any wall;
    - new layouts `thru`, `lshape` and the model-only `ucentre`;
    - bench places in a column;
    - Part 1 numbers unchanged (checked field by field).
- **Trucks (both parts):** trucks give way in order (backing, then pulling out, then arriving, then queued). They wait for the last truck at their door to clear and keep first-come order on each lane. New trucks start behind the last one. Each truck is drawn only on its own yard.
- **Fix (Part 1 too):** the fault lists stack on phones again (the column count is now set in CSS instead of an inline style).
- **Numbers:** `content/articles/wl2_model.js` writes `wl2_results.json`, which `wl2_articles.py` quotes. Part 1's "Next" now links to Part 2. Part 2 is added after Part 1 in the "Run a leaner warehouse" reading list.
- **Red team QC before release:** 0 critical, 5 major, 7 minor, all addressed:
  - L-shape redesigned fairly (the first version's penalty came from its rack block and door positions);
  - mobile stacking;
  - truck right of way and queuing;
  - Part 2 wording in the model box and legend;
  - article statements corrected;
  - exact ranges;
  - an unsourced rule of thumb removed;
  - badges repositioned.

## V5.67 — 2026-11-21
- **New: Warehouse layout series, Part 1: "Good Layout, Bad Layout: What Travel and Congestion Cost an SME Warehouse"** (`/post/good-layout-bad-layout-what-travel-and-congestion-cost-an-sme-warehouse`, Operational Efficiency and Inventory Management). The Vancouver distributor of the warehouse operations series in two layouts of about the same racks: as-is (65 m dead-end aisles, random slotting, five shared doors, overflow staging in the main aisle, packing far from the doors) and redesigned (30 m aisles with front and back cross-aisles, fast movers next to packing, U-flow with 3 receiving and 2 shipping doors, separate staging lanes). At 300 orders a day the walk per order falls from 233 to 70 m, picker-hours a day from 32.9 to 17.7 (about $152,000 a year at $40 an hour), give-way stops from 261 to 41 and inbound truck time from 86 to 34 minutes (lower bound), with at least $52,000 a year of detention avoided. Re-slotting alone gives 84% of the picking gain if done first (39% if the aisles are rebuilt first). At the dock the single forklift's long put-away trips are the bottleneck, not the shared doors. Also: the spread over ten other simulated days, six faults with how to spot them, a one-afternoon layout check and what the model leaves out.
- **Warehouse Layout Lab** (`assets/sim/layout-lab.html`, embedded in the article with `#embed`; engine `assets/js/wl-engine.js`, drawing and controls `assets/js/wl-lab.js`, frame sizing `assets/js/wl1.js`). Both layouts run the same shift side by side, in a 2D plan or a 3D view through one shared camera. Pickers, forklifts, a pallet jack and tractor-trailers move on a 1 m grid and give way to each other. Trucks come in with the door on the driver's side, swing out and back in with the trailer straight before it reaches the next doors, then pull out and turn onto the exit lane. The Lab shows a travel heat map on one scale for both floors, whole-shift stop spots, numbered fault points and a KPI table, with sliders for orders a day (150–600) and how concentrated the picks are. It plays on its own and switches 2D/3D every 30 s until the reader picks a view. With reduced motion turned on it shows the floor at 10:30, still.
- **Numbers from the same engine:** `content/articles/wl1_model.js` writes `wl1_results.json`, which `wl1_articles.py` quotes. Rerun both if the engine changes.
- **Red team QC before release:** 3 critical, 9 major and 13 minor findings, all addressed:
  - trucks still on site at 15:00 are now counted;
  - the dock cause is corrected;
  - the slotting share is given both ways;
  - path-search buckets fixed;
  - each picker has its own bench place;
  - vehicles drive round staged pallets;
  - one heat scale for both layouts;
  - old 3D scenes are freed before a rebuild;
  - the frame resizes when "How the model works" opens;
  - label and legend fixes.

  Later fixes from review: tractor-trailer turning and backing, 2D/3D canvases no longer overlapping, 3D framing at every pane size, and both 3D views at the same angle.
- **Insights:** new series shelf entry "Warehouse layout series"; Part 1 heads the "Run a leaner warehouse" reading list (`content/insights/finder.json`).

## V5.66 — 2026-11-21
- **Funding Match no longer estimates dollar amounts** (after an external review of a test report). The funding stack lists programs with what each program publishes (amount and cost share, labelled "Program publishes") instead of calculated "about $X" figures; the combined total, the bar and the 50% default share are gone from the page and the PDF. A note explains that the amount depends on which costs each program accepts and on its stacking rules, worked out in the free review. Intro, results and report disclaimer say Funding Match shortlists programs and does not estimate amounts.
- **Leads:** 44 programs that need something the tool cannot confirm show "Lead – confirm fit" (no fit score) with a program-specific reason first under "Check before you apply", sort after confirmed fits and are kept out of the stack when another program fits: research or consortium partners (Genome Canada GAPP, NSERC, Mitacs, Global Innovation Clusters, NGen, Scale AI, CanExport Innovation, OCI C2C and others), advisor- or invitation-led programs (NRC IRAP, Strategic Response Fund), incentives priced by energy savings, demand reduction or products installed (BC Hydro, FortisBC, Efficiency Manitoba and Nova Scotia, Save on Energy, Hydro-Québec, ÉcoPerformance and others), and student programs.
- **Ranking:** AI-only programs (Regional AI Initiatives, Scale AI) rank lower unless digital/AI is a goal; Biofuels Production Incentive and Canada Growth Fund rank low unless they fit; Strategic Response Fund needs a project of at least $20 million.
- **Directory data:** Strategic Response Fund amount and repayable type, Canada Growth Fund amount text corrected; FortisBC Custom Efficiency rate removed.
- Verified by two red-team reviews (output/code and lead data); reviewer's test case shows no calculated amounts on screen or in the PDF; 6,240-profile run checks no amount or total is produced.

## V5.65 — 2026-11-21
- **"More from the journal" was empty on Vol. 106(10) and 106(12).** Those two pages were built before the newer papers in the batch had cards, so the three related cards had nothing to copy. Both rebuilt; they now show the three newest journal papers. `add_journal_paper.py` now prints a warning when a related card is missing, so a batch is re-run in the right order. No other page had an empty section.

## V5.64 — 2026-11-21
- **Six new journal papers, Vol. 106 Issues 10–15 (AI & Machine Learning): a series on building multi-agent workflows.** 106(10) Sequential and parallel multi-agent workflows; 106(11) Stage-gate orchestration; 106(12) Agents, skills and harnesses; 106(13) Harness engineering; 106(14) AI skills engineering; 106(15) End-to-end multi-agent AI workflows. Each has an interactive Figure 1 (Figure 3 in 106(13)) that loops through its items with no controls, lets readers pick an item, and has a side-by-side "All" view; equations in LaTeX; worked examples set in Vancouver; PDFs; covers. Sources: `content/journal/agentic/paper_v106_i10.py`–`i15.py`, built by `content/journal/agentic/build_v106_mae.py`; figures by `content/journal/figure-scripts/mae_figs.py` (`content/journal/live/mae2.html`–`mae7.html`).
- **Edits from the source articles:** duplicate figures dropped (106(11) original Figures 1–2, 106(12) Figure 2, 106(15) Figure 2); leftover footers removed from static figures; arrows on static figures redrawn so dashed lines meet their arrowheads and solid arrows run box edge to box edge; references checked by research agents (claims matched to what each source supports, stale links repointed, titles and authors corrected, "n.d." for undated pages); 106(11) gate results now use REWORK, matching Table 2.
- **Figure engine (`assets/js/orch5.js`, `assets/css/journal.css`, `content/journal/figure-scripts/orch5.py`):** handles 3–8 items (tab and card grids sized from the item count; compact tabs for 7+); message labels on the dashed lines are drawn above the nodes and placed at the first spot clear of every node, node label and other label, inside the frame; on phones the tab strip scrolls to keep the playing item in view; the focus node is filled in the side-by-side cards and print figure whatever its shape; board label centred when no version shows. Vol. 106(1) and 106(2) rebuilt with the new engine (pages, static figures and PDFs).
- **Red team QC before release:** 3 critical, 9 major and 14 minor findings; all critical and major fixed (an equation that made the 106(13) page scroll sideways on phones, leftover figure footers, label overlaps, phone tab strip, wrong focus nodes, crowded layouts, detached arrows). Checked after the fixes: every step of all eight interactive figures at 1280 px and 390 px with 0 label overlaps and 0 page errors; no sideways scrolling on phones; no KaTeX errors.
- **Insights:** the six cards are on the Insights page (the new filter picks them up under Journal papers → AI & Machine Learning); added to the "Build AI agents and systems" reading list after Vol. 106(2) (`content/insights/finder.json`).

## V5.63 — 2026-11-21
- **Insights filter: "Copy link to this view" removed** from the results line. Filtered views still keep their filters in the address bar (`#format=journal&division=ai`), so a link copied from there opens the same list (`content/gen/build_insights_filter.py`, `assets/js/insights-filter.js`, `assets/css/insights-filter.css`).

## V5.62 — 2026-11-21
- **New Insights filter: a sidebar replaces the 19 category chips.** Format (All, Articles, Journal papers, Case studies, Book reviews), Journal division (AI & Machine Learning, Clean Energy Technology, Operational Excellence; shown when Journal papers is picked), Topic (5 groups with sub-topics: Operations, Improvement & Quality, AI & Digital, Process Engineering, Strategy & Growth), Series, Reading time and Published year. Counts update with every choice; options with no matches are greyed out. Results line with removable filter chips, Clear all and Copy link; a series banner with "Start at Part 1" and part-order sorting; sort by newest, oldest, quick reads or in-depth. Phones and tablets get a "Filters" button (stays at the top while scrolling) that opens a bottom sheet. Filtered views have their own link (`#format=journal&division=ai`); old `#cat=` links from post tags and the "Start here" panel still work and scroll to the list (`assets/js/insights-filter.js`, `assets/css/insights-filter.css`, `content/gen/build_insights_filter.py`).
- **Cards unchanged:** the filter reads format, date, read time, series, part and journal division from the card text, so new articles and papers need nothing extra. Change Management and Project Management are filtered together as "Change & Project Mgmt".
- **Build scripts updated for the new markup:** `add_article.py` and `refresh_article.py` read and raise the article total from `data-total` (the old "All (N)" chip is gone); `insights_finder.py` places the "Start here" panel before the new list section. Re-run `build_insights_filter.py --publish` after changing the filter layout; it is safe to run again.
- **Red team QC before release (2 blockers, 5 majors, 12 minors fixed or closed):** a bad `%` in the address no longer breaks the filter; year options come from the articles (ready for 2027); keyboard focus stays in place after removing a filter or Clear all; the mobile sheet is a proper modal (focus kept inside, page behind inert, Escape and backdrop close it, scroll position restored, closes on rotate to desktop width); the list scrolls below the sticky header; "Link copied" only shows when copying worked; without JavaScript all cards show and the empty filter controls are hidden; greyed options are easier to read. Tested: 276 filter states against an independent model with 0 mismatches, 35 fix checks, axe 0 violations (desktop and mobile sheet), 8 screen widths with no sideways scrolling.

## V5.61 — 2026-11-20
- **Funding page backgrounds now alternate like the Digital Assessment:** wizard on the paper background, program directory on the sand band (same top spacing as the Software Finder band), "Before you apply" back on paper, then the dark call to action. The wizard box has the same 80px gap (56px on small screens) above the sand band (`content/funding/funding_match_page.py`, `assets/css/funding-match.css`).

## V5.60 — 2026-11-20
- **Layout consistency, Digital Assessment and Funding Match intro boxes:** the Digital Assessment box no longer touches the sand-coloured Software Finder band below it (80px space, 56px on small screens, the same gap as on the Funding page; `assets/css/assess.css`). The Funding Match steps now sit on one line like the Digital Assessment's (`assets/css/funding-match.css`), and its eyebrow reads "How it works" like the Digital Assessment's.

## V5.59 — 2026-11-20
- **"Download PDF" removed from the Funding Match and Digital Assessment results.** The emailed report (form below the results) is now the only way to get the PDF, so every report reaches the visitor and info@chmltech.com. A link under each results heading, "Get this as a PDF in your inbox →", jumps to the form (`#fm-report`, `#as-report`); "Start again" stays (`content/funding/funding_match_page.py`, `content/gen/assessment_page.py`, `digital-assessment.html`).
- **Funding Match report fixes after the first live report:** section headings in the PDF now stay with their first program (no heading left alone at the bottom of a page); no more ".;" in "Check before you apply"; Genome Canada GAPP estimate uses its one-third share; the Lytton Business Restart Program (only for businesses in Lytton, B.C.) is now marked as a single-community program and no longer ranks among the top matches for other B.C. businesses (`content/funding/redteam_corrections_v2.json` V559, `assets/js/funding-match.js`).

## V5.58 — 2026-11-20
- **Funding page: Funding Match.** The Funding page now opens with "Start the free funding match" (and "or browse the program directory →"), like the Digital Assessment. Five steps, 14 questions (province and part of Ontario, industry, legal form, employees, revenue, years operating, goals, project cost with an optional exact figure, start date, identity groups, special situations, funding types, cash share, readiness) rank the 408 programs and show: counts by type, a funding stack (up to two grants plus a tax credit, loan and advisory program, non-repayable and repayable amounts shown separately, stacking caps respected), best matches with fit score, "why it fits" and "check before you apply", near misses, programs to watch for the next intake, a readiness checklist, a PDF report and the same email form and 30-minute review offer as the Digital Assessment (`assets/js/funding-match.js`, `assets/css/funding-match.css`, page builder `content/funding/funding_match_page.py`).
- **Eligibility rules for all 408 programs**, checked against official pages and guidelines: auto-extracted rules red-teamed (V2), then Phase 1 research on the remaining 248, a 15% red-team spot-check (0 Critical) and a guidelines re-check (`content/funding/`). Full history: `content/funding/CHANGELOG_Funding_Match.md` (Drafts V1–V4).
- **Directory data:** 23 programs corrected in `content/grants.json` (statuses, deadlines, amounts, eligibility text, one link); directory cards and filter counts refreshed (35 closed programs).
- **Digital Assessment (V28):** "Find funding for this project" links and the report's funding section now open the Funding Match (`funding.html#match`).
- **Forms:** `main.js` sends `report_kind` to the report service and adds the results text to the fallback email. **Report service Version 27** (`content/worker/chmltech-report-worker.js`) words Funding Match emails and signs both reports from Vancouver, BC; deploy it to the `chmltech-report` worker before or with this release.

## V5.57 — 2026-11-18
- **Journal papers: the "Python code" button in the Article box is centred like "Download PDF"** (`content/gen/journal_pages.py` `code_links`, and the seven built pages with code downloads: Vol. 106, Issues 3–9).
## V5.56 — 2026-11-18
- **Chmltech Online Journal, Vol. 106, Issue 9: Choosing the Pump Arrangement Under Uncertainty: Monte Carlo Comparison of Single, Parallel and Variable-Speed Options** (`post/choosing-the-pump-arrangement-under-uncertainty-monte-carlo-comparison-of-single-parallel-and-variable-speed-options.html`), filed under Process Engineering (also Operational Efficiency), Division of Clean Energy Technology Innovation. Builds on Issue 8's reactor feed service: six arrangements (1×100% with spare on a valve or on drives; 2×50% with and without spare, on a valve or on drives) and a lead-VFD/fixed-lag variant over the 20,000 operating cases at normal rate and 50% turndown, then 5,000 economic scenarios with a 20-year discrete-event failure simulation (standby fail-to-start, repairs, lost production, off-region failure penalty) and installed cost. One 100% pump and a spare on drives with no control valve is cheapest in 96% of scenarios (mean life-cycle cost C$344,000 against C$363,000 with a valve; parallel pumps C$452,000 to C$634,000). Sensitivity: curve shape, long turndown, drive-cost break-even (2.3×) and duty size to 50× (parallel pumps on drives compete above about 30 kW with long turndown). Red-teamed (model audit, engineering and references) before publication. 6 figures, 6 tables, 4 equations, 15 references.
- **Downloads:** `assets/journal/code/pump_arrangement_appendix.py`, `chmltech-pump-arrangement-model.zip` (model, the Issue 8 model it imports, appendix script, template builder, results, README; tested from a clean folder) and `chmltech-pump-arrangement-template.xlsx` (all 5,000 scenarios with live life-cycle cost, cheapest option and regret, results checked against the model, calculator, 20,000 cases, sensitivity; about 10 MB).
- **Build:** `content/journal/ops/build.py` builds Issues 3 to 9. Model in `content/journal/ops/models/pumparr/`; figures from `content/journal/figure-scripts/arr_figs.py` with data in `figure-scripts/data/arr/arrangements.json`. Short search title in `seo_titles.py`; listed after Issue 8 in Insights "Start here".
- New cover, PDF `assets/journal/pdf/chmltech-journal-vol106-issue9.pdf`, `insights.html` card (175 articles), `sitemap.xml` and `llms.txt` updated.
## V5.55 — 2026-11-18
- **Vancouver throughout:** the remaining "Burnaby" place names in worked examples now read Vancouver: the delivered-price pitfall in Journal Vol. 106(5) (page, JSON and PDF reprinted), the ISO 9001 scope example, the project charter example and the AI agents worked example (course JSON, `content/courses/src/iso9001.py` and the three regenerated course pages). No other content changed.

## V5.54 — 2026-11-17
- **Chmltech Online Journal, Vol. 106, Issue 8: Sizing Pumps and Control Valves Under Uncertainty: Monte Carlo Design Points for Chemical Plants** (`post/sizing-pumps-and-control-valves-under-uncertainty-monte-carlo-design-points-for-chemical-plants.html`), filed under Process Engineering (also Operational Efficiency), Division of Clean Energy Technology Innovation. Reactor feed pump and flow control valve of a 50,000 t/y chemical plant: 11 correlated inputs (Gaussian copula), 20,000 cases, Colebrook friction, IEC 60534-2-1 valve sizing with Fp iteration and choked/cavitation checks, API 610 motor and design-pressure checks, variable-speed drive and 20-year life-cycle cost. Full stack of worst cases 106.6 m, moderate margins 88.8 m, P95 82.5 m and P99 84.7 m; the P95 pump uses 27% less electricity than the full stack (7.5 kW motor instead of 11 kW, design pressure 11.5 instead of 14.5 barg) and 8% less than moderate margins; as-built coverage 81% to 99% (95% on average). Covers the design stage of a new plant and pump replacement or debottlenecking in an operating plant. Appendix A sets out the Monte Carlo simulation step by step. Red-teamed twice (model audit, engineering and references) before publication. 6 figures, 7 tables, 7 equations, 22 references.
- **Downloads:** `assets/journal/code/pumpvalve_appendix.py`, `chmltech-pump-valve-model.zip` (model, analysis, template builder, results, README; unpacked and run from a clean folder) and `chmltech-equipment-list-template.xlsx` (equipment list with Monte Carlo basis: inputs, all 20,000 cases, live percentiles and pump checks driven by a P90/P95/P99 selector; about 10 MB). The download box reads "Download the model and template" when a paper offers non-Python files.
- **Build:** `content/journal/ops/build.py` now builds Issues 3 to 8; a paper module may set `DIVISION` and `PUBLISHED`. Model in `content/journal/ops/models/pumpvalve/`; figures from the new `content/journal/figure-scripts/pe_figs.py` with data in `figure-scripts/data/pe/pumpvalve.json`. References without a stable public URL (standards, handbooks) are now listed without a link (`journal_pages.py`).
- **Insights "Start here":** the paper follows *Sizing a Line* in "Size and specify process equipment"; the journal strip says the operations and process papers come with their Python models. Short search title in `seo_titles.py`.
- New cover, PDF `assets/journal/pdf/chmltech-journal-vol106-issue8.pdf`, `insights.html` card (174 articles), `sitemap.xml` and `llms.txt` updated.
## V5.53 — 2026-11-17
- **AI Models effort curves: setting labels always next to their dot, never on a line.**
  - Near positions only: centred above the dot, centred below, above/below shifted slightly right or left, beside it, then close diagonals. The far fallback positions (25–35 px away) are removed; left-side labels are right-aligned to the dot so the gap is exact.
  - A label never touches any line (its own model's included), dot or other label. Label widths are measured from the page font instead of estimated. If no near spot is free, the label is left off and the value stays in the black tooltip and the "Show the numbers" table.
  - Dots of different models that sit on top of each other (within 6 px, e.g. Claude Fable 5.2 Low and Gemini 4 Hydrogen X-high, about 2 px apart) share one plain-text label naming both ("Fable 5.2 Low · Hydrogen X-high"), placed before single labels. No extra marks are drawn.
  - Tested in headless Chrome across 84 effort-curve charts (835 labels): every label within 12 px of its dot and touching no line, dot or label; compare and ranking charts still pass; no script errors.
  - Source changes: `assets/js/llm-studio.js`; `llm-leaderboard.html` (asset versions).

## V5.52 — 2026-11-17
- **AI Models effort curves: one tooltip for overlapping points.** When dots sit on top of each other (e.g. Gemini 4 Hydrogen X-high at 53.9 / $3.16 and Claude Fable 5.2 Low at 53.9 / $3.10 per task, about 2 px apart), only one could be hovered. Hovering any dot now lists every point within 12 px in one black tooltip ("2 points here"), each line with the model's colour dot, setting, score and cost; single points keep the normal tooltip. Applies to the headline chart and the studio effort curves, with mouse, keyboard (Tab) and touch.
  - Costs of $1 to $100 in chart tooltips now always show two decimals ($3.10, not $3.1).
  - Checked in headless Chrome: 2 of 18 hit areas in the default view carry the combined tooltip; no script errors; overlap tests pass (72 studio curves, compare grid, 38 ranking charts).
  - Source changes: `assets/js/llm-studio.js`, `assets/css/llm.css`; `llm-leaderboard.html` (asset versions).

## V5.51 — 2026-11-17
- **AI Models charts: labels centred on their dots, and one tooltip only.**
  - Effort-curve setting labels (headline chart and chart studio) are now centred just above their dot, or just below when the space above is taken; side positions are used only when both are blocked (15 of 17 labels centred in the default view).
  - Hovering a point or bar now shows only the black tooltip. The browser's own white tooltip (from hidden SVG `<title>` text on chart points, compare bars and ranking bars) is removed; the same text stays available to screen readers as an `aria-label`. Compare-panel titles show what the benchmark measures in the same black tooltip.
  - Checked in headless Chrome: no `<title>` left in any chart, tooltip shows on hover, no script errors; overlap tests pass (72 studio curves, compare grid, 38 ranking charts).
  - Source changes: `assets/js/llm-studio.js`; `llm-leaderboard.html` (asset versions).

## V5.50 — 2026-11-17
- **Reverted V5.49** at the owner's request: the model-tagged setting labels, the nearest-point label rule and the cost-order footnote made the effort-curve charts harder to read. `assets/js/llm-studio.js` and `llm-leaderboard.html` are restored exactly to V5.48 (same asset version stamp). The Gemini 4 Carbon finding stands: Artificial Analysis publishes Low at $5.22 and Medium at $4.68 per task, so its line correctly steps back to the left.

## V5.49 — 2026-11-17
- **AI Models effort-curve charts: clearer labels and a cost-order footnote** (headline chart and chart studio).
  - Where another model's point is within 44 px, a setting label names its model ("Carbon: Low", "Fable 5.2: High"); the brand word is dropped, and the full name is used if two selected models would share a short name.
  - A label may only sit where its own point is the nearest point, so it can never be read as another model's label (it is left off instead; the value stays in the tooltip and the "Show the numbers" table).
  - Footnote on cost charts: a lower effort setting can cost more per task than a higher one, as published by the benchmark (e.g. Gemini 4 Carbon: Low $5.22 versus Medium $4.68 per task on Artificial Analysis), so the line steps back to the left. Checked against the raw Artificial Analysis rows; the same pattern appears in OpenAI's GPT-6.2 launch chart.
  - Overlap tests still pass (72 studio curves, compare grid, 38 ranking charts); a nearest-point check confirmed every label sits closest to its own model.
  - Source changes: `assets/js/llm-studio.js`; `llm-leaderboard.html` (asset versions).

## V5.48 — 2026-11-17
- **AI Models page: clearer model picker** (headline effort chart, studio effort curves and compare panels). With six models selected, the "+ Add a model" box no longer disappeared silently behind an "Up to six models" note.
  - A hint above the chips: "Compare up to six models (n of 6 selected). Click × on a model to remove it."
  - The add box is always shown; when six are selected it is greyed out and reads "Six models shown: remove one (×) to add another".
  - The × buttons are darker, with a hover state and a "Remove <model>" tooltip.
  - New "Clear all" and "Reset" (back to the default models) links.
  - The headline effort chart now starts with five models (Claude Opus 5.5 dropped from the defaults), so the add box is live on first load.
  - Checked in headless Chrome: add, remove, full, clear and reset all behave as expected, no script errors; overlap tests still pass (72 studio curves, compare grid, 38 ranking charts).
  - Source changes: `assets/js/llm-studio.js` (Picker), `assets/css/llm.css`; `llm-leaderboard.html` (asset versions).

## V5.47 — 2026-11-17
- **AI Models page: richer charts.** Following a review of OpenAI's GPT-6.2 launch charts against ours (research-agent gap analysis), four additions:
  - **Headline effort-curve chart** (new section `#effort`, after the agent cards): Artificial Analysis Intelligence Index against cost per task, output tokens or time per task, one line per model through every reasoning-effort setting (joined Low to Max), every point labelled, log scale on by default, up to six models (defaults: GPT-6.2 Astra and Sol, Claude Fable 5.2 and Opus 5.5, Gemini 4 Carbon and Hydrogen). All developers in full colour (no greyed-out competitors), labelled settings, stated axes. The chart studio's effort curves use the same component (`CurveView`) and now also join points in effort order.
  - **Captions and provenance:** effort-curve and ranking charts show what the benchmark measures; downloaded PNGs carry the description, source and date under the chart; compare-panel titles show the description on hover.
  - **Margins of error:** all 289 published intervals (six formats across Arena, Epoch, Vals, Terminal-Bench and Vending-Bench) converted at build time to one 95% range (`ci95`, kind in `benchmarks[].cik`). Ranking bars and compare panels draw them as whiskers; ranking bars mark models whose range overlaps the leader's as "≈ #1" (e.g. the top seven on the Vals Index are statistically tied). Boards without a published interval say so.
  - **Snapshot archive:** each build writes a compact dated copy to `content/llm/history/` (`llm-<date>.json`, `index.json`); backfilled with the published Nov 12, 16 and 17 snapshots recovered from git, for future trend charts.
  - Checked in headless Chrome at desktop and phone widths: no script errors; overlap tests pass for 72 studio curves, the headline chart at all six axis/scale settings, all 38 ranking charts with whiskers and the compare grid at three and six models.
  - Source changes: `content/llm/build_dataset.py`, `content/llm/llm.json`, new `content/llm/history/`, `content/gen/llm_page.py`, `assets/js/llm-studio.js`, `assets/css/llm.css`; `llm-leaderboard.html`.

## V5.46 — 2026-11-17
- **AI Models page: "What changed" moved and slimmed.** A one-line update banner now sits under the hero ("Updated November 17 · GPT-6.2 Astra and GPT-6.2 Sol added · 530 benchmark results · What changed ↓"), so the agent cards follow straight after the hero. The banner is generated from the data on each refresh (new models, number of new agent-card leaders).
  - The full "What changed" section moved near the end of the page, after the token-use figure and before the method. It has two cards instead of three ("Models", with a one-line note when no agent-card leader changed, and "Benchmark updates"), shows the first three benchmark updates with the rest behind "Show all", and uses a smaller heading.
  - Also fixed a stray closing tag in the section markup.
  - Source changes: `content/gen/llm_page.py` (`update_banner()`, `news()`), `assets/css/llm.css`; `llm-leaderboard.html`.

## V5.45 — 2026-11-17
- **AI Models (LLM leaderboard) refreshed to November 17, 2026: GPT-6.2 Astra and GPT-6.2 Sol added.** 55 models (was 53) and 530 benchmark results (was 515). All four research sets were collected again, then checked by two red-team agents (no blockers left; every new and changed value re-checked against its live source).
  - **New models (released Nov 17, marked as early results):** GPT-6.2 Astra (Frontier, $8 / $40 per 1M tokens, 20% below GPT-6 Astra; $16 / $60 above 272K input) and GPT-6.2 Sol (Frontier, $2 / $10; $4 / $15 above 272K input), both with a 1.05M-token context and 128K maximum output. So far on the Artificial Analysis Intelligence Index (Astra 62.1, Sol 57.3), Vals (67.7% and 66.1%), ARC-AGI-2 (Astra 95.8%, new #1) and, for Astra only, Epoch AI (ECI 174.2 and GPQA Diamond 96.8%, both new #1; FrontierMath 92.6%). Epoch's runs are flagged as pre-launch. Not yet on Arena, LiveBench, Terminal-Bench, Vending-Bench or the AA Coding Agent Index. No agent-card leader changed.
  - **Superseded models:** GPT-6 Astra, GPT-6.1 Sol and Qwen3.8-Max keep their results and now carry a "Superseded" chip (still offered). Artificial Analysis now lists GPT-6 Astra, GPT-6.1 Sol and Gemini 3.8 Flash as deprecated and drops them from its main list; their Index results are taken from its model pages so they are not lost.
  - **Other data changes:** Epoch's capability index (ECI) now comes from Epoch's live `eci_scores.csv` (updated Nov 17, re-estimating 30 listed models slightly); LiveBench added Qwen4-Max (#3 on the documents card); Gemini 4 Hydrogen joined the AA Coding Agent Index; OpenRouter default-host prices changed for gpt-oss-20b, Muse Glimmer 30B and Nemotron 3 Ultra; the Gemma 4 26B A4B host discount ended; Qwen4-Max maximum output is now 131K. Terminal-Bench's new #1, GitHub's Copilot Fusion, is a model router and is excluded.
  - **Method fixes from the red team:** when two settings score the same, the cheaper one is shown (rule written into the method text; previously decided by rounding); FrontierMath and GPQA dates now say when Epoch's data was retrieved; the ARC-AGI-2 note explains partial-coverage runs; the effort-curve note says when settings have no published cost (GPT-6.2 Sol below Max); the effort-curve legend wraps onto a second row with long names; the "What changed" section no longer repeats the Nov 16 coding-index caveat.
  - Source changes: `content/llm/{catalog.py, match.py, build_dataset.py, llm.json, llm.prev.json}`, research files in `content/llm/raw/`, red-team reports in `content/llm/redteam/`, `assets/js/llm.js`, `assets/js/llm-studio.js`, `assets/css/llm.css`; `llm-leaderboard.html`, `sitemap.xml`, `llms.txt`.

## V5.44 — 2026-11-16
- **Journal Vol. 106, Issue 3, Figure 4:** the "Base case 287" label now sits just above the plot, clear of the vertical base-case line. Page and PDF regenerated (`content/journal/figure-scripts/ops_figs.py`).

## V5.43 — 2026-11-16
- **Journal Vol. 106, Issue 5, Figure 3:** the "Total-cost plan" label now sits to the right of its point, inside the plot, instead of overlapping the y-axis. Page and PDF regenerated (`content/journal/figure-scripts/ops2_figs.py`).

## V5.42 — 2026-11-16
- **Chmltech Online Journal, three operations papers** (Vol. 106, Issues 5 to 7), filed under Operational Efficiency, each with a PDF and downloadable Python code. Composite or simulated cases with their models in the repo; each was checked by a red team (model audit and reference check) and revised before publication.
  - **Issue 5: Beyond the Unit Price: Total Landed Cost Optimization for SME Sourcing** (`post/beyond-the-unit-price-total-landed-cost-optimization-for-sme-sourcing.html`, also Inventory Management). Eight purchased parts for a BC windows-and-doors plant from China, Mexico, the US or Canada; a mixed-integer program (PuLP + CBC) with shared containers and per-region supplier costs. Lowest-price plan C$630,100 a year, total-cost plan C$573,600 (9% less, 3.5% without surtaxes); price-plus-freight within 1.4%. Monte Carlo of freight, FX, tariff scenarios and China disruptions (20,000 years); dual sourcing pays on mean cost only above about C$190 per part short. 4 figures, 4 tables, 1 equation, 17 references.
  - **Issue 6: Quoting Lead Times You Can Keep: Due-Date Setting for Make-to-Order Manufacturers** (`post/quoting-lead-times-you-can-keep-due-date-setting-for-make-to-order-manufacturers.html`, also ERP). The Issue 4 plant with a quote hook: fixed ERP quotes need 13.7 days for 95% on time, backlog-plus-work quotes 8.5 days, a fitted formula with the recommended scheduling 7.3 days; spike and load-range stress tests; a worked quote. 2 figures, 4 tables, 1 equation, 12 references.
  - **Issue 7: Forecasting Lumpy Demand: Does Croston Beat a Moving Average?** (`post/forecasting-lumpy-demand-does-croston-beat-a-moving-average.html`, also Inventory Management). Six methods on 5,000 simulated items scored on the stock needed for 95% fill: Croston, SBA and TSB 5% to 6% less than a 13-week moving average; the bootstrap's 14% comes from its long history (a 52-week normal formula saves 14.4%, a 26-week bootstrap nothing); obsolescence test with orders placed after the last sale. 1 figure, 5 tables, 1 equation, 13 references.
- **Downloadable Python code on journal papers** (new `downloads` field, rendered by `content/gen/journal_pages.py` as a "Download the Python code" box under the PDF box, plus a "Python code" button in the side card; hidden in print). Files in `assets/journal/code/`: the appendix scripts of Issues 3 to 7, and full-model zips with README for Issues 5 to 7 (`chmltech-landed-cost-model.zip`, `chmltech-due-date-quoting-model.zip`, `chmltech-intermittent-demand-model.zip`). Each zip was unpacked and run from a clean folder.
- **Correction note on Issue 4** (finite-capacity scheduling): under load-based release with MDD at the welder, the very late orders spend most of their lateness in the release pool, not in the MDD queue (found by the Issue 6 analysis). Callout after the release results; on-time results unchanged; recorded in the paper's `corrections`.
- **Build:** `content/journal/ops/build.py` now builds Issues 3 to 7 and checks that every download exists; paper modules may set `DOWNLOADS`, `CORRECTIONS` and `REVISED`. Models in `content/journal/ops/models/{tlc,quote,forecast}/`; figures from the new `content/journal/figure-scripts/ops2_figs.py` with data in `figure-scripts/data/ops/{tlc,quote,croston}.json`. Short search titles for Issues 5 to 7 in `seo_titles.py`.
- **Insights "Start here":** the quoting paper follows the scheduling paper in "Increase output from existing equipment"; the forecasting paper follows the Monte Carlo safety stock paper, and the landed cost paper follows *Reorder Point and EOQ*, in "Reduce inventory without stockouts". The journal strip mentions the Python models.
- New covers, PDFs `assets/journal/pdf/chmltech-journal-vol106-issue{5,6,7}.pdf` (Issue 4 PDF regenerated with the correction), `insights.html` cards (173 articles), `sitemap.xml` and `llms.txt` updated.

## V5.41 — 2026-11-16
- **Chmltech Online Journal, two operations papers** (Vol. 106, Issues 3 and 4), filed under Operational Efficiency, each with a PDF. Both are composite cases with their models in the repo; each was checked by a red team (model audit and reference check) before publication.
  - **Issue 3: Beyond the Formula: Setting Safety Stock with Monte Carlo Simulation** (`post/beyond-the-formula-setting-safety-stock-with-monte-carlo-simulation.html`, also Inventory Management). Imported-resin case: the textbook formula covers 92.9% of cycles against a 95% target; the Monte Carlo 95th percentile (759 pails) plus an undershoot correction (about 18 pails) gives 777 pails and 95% cycle service across 40 policy runs of 200 years. Cost curve, sensitivity, Excel steps and a 70-line Python appendix. 4 figures, 4 tables, 4 equations, 13 references.
  - **Issue 4: Why the ERP Schedule Fails on the Shop Floor: Finite-Capacity Scheduling Rules for High-Mix Manufacturers** (`post/why-the-erp-schedule-fails-on-the-shop-floor-finite-capacity-scheduling-rules-for-high-mix-manufacturers.html`, also ERP). Windows-and-doors job-shop simulation, 100 runs per rule: FIFO 77% on time, MDD at the welder 90%, load-based release 92%; critical ratio 66%; strict DBR 72%; lateness caps, buffer sizing and spike/breakdown stress tests. 4 figures, 8 tables, 1 equation, 18 references.
- **Journal renderer** (`content/gen/journal_pages.py`): two new block types. `tex` blocks are numbered display equations in LaTeX, typeset with the vendored KaTeX (the CSS and scripts load only on pages that have them); `code` blocks are program listings with a caption (brackets escaped so `[0]` is not read as a citation). Styles in `assets/css/journal.css`, including print rules.
- **New build tool** `content/journal/ops/build.py` (paper modules `paper_v106_i3.py`, `paper_v106_i4.py`; appendix code in `ops/models/`). Figures from `content/journal/figure-scripts/ops_figs.py` with data in `figure-scripts/data/ops/`.
- **Fix: page titles of Vol. 106 papers.** `add_journal_paper.py` copied the shell page's short search title into new papers, so Issues 1 and 2 were titled "Multi-Agent AI Systems: Architectures and Failure Modes" in search results and their PDFs. The shell's search title is now replaced, and `seo_titles.py` has short titles for Issues 1 to 4.
- **Insights "Start here":** the safety stock paper follows *Safety Stock for Manufacturers* in "Reduce inventory without stockouts"; the scheduling paper follows *Production Planning and Scheduling* in "Increase output from existing equipment". The journal strip now mentions operations.
- New covers, PDFs `assets/journal/pdf/chmltech-journal-vol106-issue{3,4}.pdf`, `insights.html` cards (170 articles), `sitemap.xml` and `llms.txt` updated.

## V5.40 — 2026-11-16
- **AI Models (LLM leaderboard) refreshed to November 16, 2026.** 53 models (was 50) and 515 benchmark results (was 473). All four research sets were collected again (developer prices and specs, Arena, Artificial Analysis / Epoch / Vals / LiveBench / Vectara, and the agentic boards), then checked by two red-team agents. Every one of the 515 stored results was re-checked against its live source with no transcription errors.
  - **New models:** Gemini 4 Hydrogen (Google, mid-size, $1.50 / $7.50, released Nov 12), Qwen4-Max (Alibaba, frontier, $1.50 / $4.50) and Inkling 2 Small (Thinking Machines, open weights, $0.30 / $1.00 via OpenRouter). Gemini 4 Hydrogen joins the default score-versus-price Pareto frontier.
  - **New section "What changed":** new models with key scores, changes in agent-card leaders, and benchmark updates since the previous snapshot. The baseline is the frozen previous dataset `content/llm/llm.prev.json`, so re-running the build on the same day does not change it.
  - **New figure "Token use":** output tokens per Artificial Analysis Intelligence Index task for 44 models, split into reasoning and answer tokens, with the Index score beside each bar. Each model's details also show its token figure and link to its source.
  - **Developer-reported results:** each model's details now list the figures developers publish in their own announcements and model cards (e.g. Google's 14 for Gemini 4 Hydrogen), in a collapsed panel labelled "not used for ranking". They never affect ranks or frontiers.
  - **Benchmark changes noted on the page:** the Artificial Analysis Coding Agent Index now uses FrontierCode-AA 2.0 instead of FrontierCode v1.1 under the same name, so its scores are not comparable with Nov 12 (the "What changed" line says so instead of comparing leaders). Terminal-Bench 4.1 added 24 results; Arena WebDev/Agent and Vals updated Nov 15; Epoch Nov 16; LiveBench updated its Nov 6 release in place.
  - **Red-team fixes before publication:** Ling 3.1 Flash results are for the 1019 snapshot, which has no listed price, so no price is shown (it was plotted at the older snapshot's price); Terminal-Bench "Mistral Large 4" (the Preview build) and Epoch's "with fallback" runs are kept apart; Terminal-Bench "Inkling Small 2" matched to Inkling 2 Small; Gemma 4 26B A4B shown at the undiscounted host price with the discount noted; Gemini 4 Hydrogen and Muse price links point to the price pages; Muse Ember long-prompt price noted; Qwen3.8-Max marked as superseded by Qwen4-Max; Gemini Carbon/Argon cost per task noted as using the introductory price (ends Nov 30); tied values on the agent cards share a rank; long raw decimals in confidence intervals rounded.
  - **New: Chart studio** (`#studio`), three chart builders that read the same sourced data, each with a hover tooltip on every point and a PNG download:
    - *Effort curves:* one line per model through its reasoning-effort settings (Low to Max), against cost per task, time per task or output tokens per task on the Artificial Analysis Index, or against cost per task on ARC-AGI-2, the AA Coding Agent Index and Terminal-Bench. Up to six models; defaults to Gemini 4 Hydrogen, Claude Sonnet 5.5 and GPT-6.1 Terra. Non-reasoning modes are left off the curve. Setting labels are placed so they never touch another label, a marker or a line; labels with no free spot are dropped (values stay in the tooltip and the "Show the numbers" table).
    - *Compare models:* up to six models side by side, one panel per benchmark where at least two have a result. Bars start at zero; Arena (Elo-like) boards are drawn as dots on a range axis.
    - *Ranking bars:* any of the 19 benchmarks, top 10/15/25 or all, filtered by access; tied values share a rank; negative scores (Arena Agent) grow left from a zero line.
    - *Download PNG* on every chart on the page, including the explorer's score-versus-cost chart and the token figure. Images carry the title (wrapped when long), the data date and the page address.
    - Data: `llm.json` now holds every Artificial Analysis setting per model (`aa`: score, cost, time and output tokens per task). New script `assets/js/llm-studio.js`. Six-colour series palette checked with the dataviz validator (CVD separation pass); colours stay with a model while it is selected. An automated overlap test of 72 effort-curve charts, the compare grid at three and six models and all 38 ranking charts found no overlapping text.
  - Source changes: `content/llm/{catalog.py, match.py, build_dataset.py}`, `content/gen/llm_page.py`, `assets/js/llm.js`, new `assets/js/llm-studio.js`, `assets/css/llm.css`; research files in `content/llm/raw/`; red-team reports in `content/llm/redteam/{values,method}.md`. `sitemap.xml` and `llms.txt` updated.

## V5.39 — 2026-11-16
- **Insights "Start here": new priority "Run a leaner warehouse"** (15 priorities now), placed after "Reduce inventory without stockouts". It lists the eight parts of the Warehouse operations series in order (about 83 minutes), with a link to all Operational Efficiency articles.
- **"Reduce inventory without stockouts"** gains Part 4, *Phantom Stock*, after the safety stock posts (9 articles).
- **"Select an ERP, CRM or other system"** gains Part 7, *Do We Need a WMS Yet?*, after the ERP vs MRP post, and Part 8, *Automation ROI for SME Warehouses*, replaces the older *The Future of Warehousing* post (9 articles).
- Data: `content/insights/finder.json`; rebuilt with `content/gen/insights_finder.py`.

## V5.38 — 2026-11-16
- **New: Warehouse operations series, Part 8: "Automation ROI for SME Warehouses: Robots, Pick-to-Light and Vertical Lifts"** (`/post/automation-roi-for-sme-warehouses-robots-pick-to-light-and-vertical-lifts`, Operational Efficiency and Digital Technology). Pick-to-light on the 300 fastest shelving locations, two vertical lift modules replacing the shelving, and collaborative mobile robots in the racks (robots as a service, minimum fleet of 3), each costed from published price ranges. At the example's 300 orders a day none pays back within three years (pick-to-light 6.5 years, lifts 4.0 years only if the freed 476 m² is needed, robots never); within three years from about 540, 560 (1,140 without the space) and 830 orders a day. Figure 1 saving against running cost, Figure 3 payback against volume; a series wrap-up table of the low-cost fixes from Parts 1 to 7. Model: `content/articles/wh8_model.py`.
- **3D Figure 2** (`assets/js/wh3d8.js`): manual picking, pick-to-light (lights flash ahead of the picker), vertical lifts (the camera moves in; each tower fetches a tray, slides it to the window facing the reader, the picker lifts an item into a tote, and the tray goes back; the freed floor is green) and mobile robots (robots carry totes to pickers in zones); Compare all 2×2; volumes 150 to 900 and a clickable payback chart; six-stop tour with countdown.

## V5.37 — 2026-11-16
- **New: Part 7: "Do We Need a WMS Yet? When Spreadsheets Stop Scaling"** (`/post/do-we-need-a-wms-yet-when-spreadsheets-stop-scaling`). Paper and a spreadsheet, the ERP module with scanners, a cloud WMS and an enterprise WMS, costed from 50 to 1,200 orders a day (software and devices, floor and office labour, counting, errors at $75, wrong stock records). Paper is cheapest below about 60 orders a day, the ERP module to about 135, a cloud WMS above; the enterprise WMS only beats the cloud WMS at about 2,440. At 300 a day the cloud WMS saves about $129k a year against paper and pays back about 9 months after signing (go-live and a six-week dip counted). Signs you have outgrown spreadsheets, ERP-or-WMS questions, a seven-step roadmap. Model: `wh7_model.py`.
- **3D Figure 2** (`wh3d7.js`): every pallet coloured by its record (right, not yet keyed in, wrong); paper pickers carry pick lists to an office pile keyed in from 14:00, scanner pickers send each pick to the system; pickers drawn solid where seen, as a faint outline behind racks, with a ring on the floor.

## V5.36 — 2026-11-16
- **New: Part 6: "Peak Season Without the Panic: Warehouse Labour Planning"** (`/post/peak-season-without-the-panic-warehouse-labour-planning`). Labour standards by zone from Parts 1 to 5, the year's weekly forecast, and four plans: lean crew plus overtime ($751k, 2,836 late orders, 17 heavy-overtime weeks), crew sized for the peak ($944k, 42% idle), core plus planned temps ($772k) and temps plus a cross-trained crew ($652k, lowest). BC overtime rules; a peak-readiness calendar and skills matrix. Model: `wh6_model.py`.
- **3D Figure 2** (`wh3d6.js`): labour heat map of the five zones hour by hour, core crew and temps as figures, cross-trained crew walking to the busiest zone; any week from the year chart; Compare all.

## V5.35 — 2026-11-16
- **New: Part 5: "Mis-Picks, Mis-Ships and the Real Cost of an Error"** (`/post/mis-picks-mis-ships-and-the-real-cost-of-an-error`). Error types, the 1-10-100 cost of finding an error late ($75 at the customer), and five cumulative steps (pack check, scan at pick, scan at pack, weigh at ship); scan at pack is lowest at about $25k a year. Model: `wh5_model.py`.
- **3D Figure 2** (`wh3d5.js`): the packing line with totes and parcels, checkpoints flashing green or red, and a check scale that visibly weighs each parcel; 22-second tour steps with countdown.

## V5.34 — 2026-11-15
- **New: Part 4: "Phantom Stock: Why Your System Says 40 and the Shelf Says 12"** (`/post/phantom-stock-inventory-accuracy-and-cycle-counting`). Location accuracy, where records go wrong, and an annual count against ABC and fixed-interval cycle counting over one simulated year. Model: `wh4_model.py`.
- **3D Figure 2** (`wh3d4.js`): stock-record accuracy across the racks through the year, phantom pallets outlined in red; three strategies side by side.

## V5.33 — 2026-11-15
- **New: Part 3: "The Dock Door Bottleneck: Receiving, Put-Away and Cross-Docking"** (`/post/the-dock-door-bottleneck-receiving-put-away-and-cross-docking`). Dock-to-stock time, detention and staging overflow; 16 combinations of appointments, scanning, cross-docking and a second forklift. Model: `wh3_model.py`.
- **3D Figure 2** (`wh3d3.js`): a receiving day replay with trucks on wheels queuing in a yard lane without overlapping, doors, staging and put-away.

## V5.32 — 2026-11-15
- **New: Part 2: "Pickers Walk Half the Day: Pick Methods and Pick Paths for SME Warehouses"** (`/post/pickers-walk-half-the-day-pick-methods-and-pick-paths`). Single-order, batch, zone and wave picking with return and S-shape routes, and the picker-hours of each. Figure 1 route diagram with arrowheads clear of the corners and no overlapping legs. Model: `wh2_model.py`.
- **3D Figure 2** (`wh3d2.js`): pick routes traced through the Part 1 racks for each method.

## V5.31 — 2026-11-15
- **New: Warehouse operations series, Part 1: "We're Out of Space, or Are We? Warehouse Cube Utilization and Slotting"** (`/post/were-out-of-space-or-are-we-warehouse-cube-utilization-and-slotting`). Location and cube utilization, and four fixes in one 40,300 sq ft warehouse: new beam heights, combining partial pallets, clearing dead stock and re-slotting by velocity, against leasing more space. Model: `wh_model.py` (shared by the later parts).
- **3D Figure 2** (`wh3d.js`): the pallet-rack zone stepping through the fixes, with a 14 to 18 second tour and countdown.
- **Series set-up:** "Warehouse operations series · Part N of 8" labels on cards and pages; a new shelf entry on Insights ("Or follow a series", after the Inventory series; `content/insights/finder.json`); each part links to the next.

## V5.30 — 2026-11-15
- **AI Operating System diagram V3** (`ai-operating-system.html`, "What is an AI OS?"). The 2D diagram stays (a 3D layered-stack sample was tried and dropped as harder to read), with three changes:
  - **Traceable paths:** hover over, tap or tab to a system and its path lights up through the core to the results it feeds, with the rest dimmed; select a result to see which systems it draws on. A caption under the diagram explains each selection (screen readers hear it too). Click or tap pins a selection; Escape or a click elsewhere clears it.
  - **Core wording matches the six building blocks:** data · knowledge · agents · workflows · dashboards (was knowledge · agents · workflows · memory).
  - **Governance is a dashed ring with a shield around the whole core**, labelled "Security · Governance · Human oversight" along its lower edge, instead of a pill below the core; selecting it explains what it covers.
- Animations still stop for reduced motion, and the moving dots pause when the diagram is off-screen.
- Source: `content/gen/aios_diagram.py` (run `python3 content/gen/aios_diagram.py .` then `seo_pass.py`); it writes the figure, `assets/js/aios.js` and the "AI OS diagram V3" block at the end of `styles.css`. The which-system-feeds-which-result map is `FEEDS` in that file.

## V5.29 — 2026-11-15
- **Patient flow figure redrawn** (Figure 1 in `post/the-power-of-data-how-analytics-is-revolutionizing-healthcare`). The step boxes overlapped the arrows, hiding the arrowheads; boxes are now 104 px wide on a 128 px pitch, so each arrow runs in a 24 px gap with its tip on the next box's left face. The orange dashed feedback line is now a right-angle path (down from "Discharge", across, up) that meets the midpoint of the flat base of a separate orange arrowhead, whose tip touches the bottom face of "Wait for an inpatient bed". Source: `fig_flow()` in `content/articles/v476_articles.py`; only this figure's SVG was replaced in the article JSON.

## V5.28 — 2026-11-15
- **New journal paper, Vol. 106, Issue 2: "Research, Analyze, Draft, Review, Finalize: Engineering a Reliable Five-Agent AI Workflow"** (Multi-Agent AI Engineering series). Stage responsibilities and handoffs (Table 1), evidence-status language (Table 2), defect routing and targeted rework (Table 3), a scorecard (Table 4), an illustrative handoff record (Table 5) and bounded execution steps (Table 6); the benefit model as Eq. (1)–(2); a hypothetical SME Digital Adoption Plan worked example with its sensitivity figure. References were checked by a research agent: [13] replaced (Anthropic, *Demystifying evals for AI agents*), [3] authors added, [6] URL updated, four sentences reworded to match their sources.
- **Figure 1 is interactive:** it loops through the five stages, showing the artifact moving between controller, stage agents and the versioned workspace, including a targeted rework from Review to Analyze; readers can pick a stage, or **All stages** to see the five side by side. Print and the PDF use the static five-column version.
- The figure engine is now shared: `content/journal/figure-scripts/orch5.py` takes any set of models and labels; `rad5.py` uses it for this paper. Nodes may carry a glyph; the "Combines with" label is now set in the markup (`data-label`). Vol. 106, Issue 1 rebuilt with the new markup (no visible change).
- Added to the Insights "Build AI agents and systems" reading list after Vol. 106, Issue 1. PDF: `assets/journal/pdf/chmltech-journal-vol106-issue2.pdf`.

## V5.27 — 2026-11-15
Two older posts rewritten in the current article format and moved to shorter addresses. The old addresses are now redirect stubs (noindex, left out of the sitemap), so existing links and search results land on the new pages; links on other pages and in the article sources point to the new addresses. Original publish dates kept, shown as updated Nov 15, 2026.
- **`/post/innovation-in-small-businesses`** (was `/post/6-mckinsey-principles-to-unlock-creative-thinking-and-innovation`): *Innovation in a Small Business: Six Practices, Cheap Tests and an Idea Log* (about 1,900 words). Six practices (Table 1), the innovation loop (Figure 1), a two-hour idea session built on the brainstorming research (silent writing first; Diehl and Stroebe 1987), a test card with a pass mark, a **calculator for the value of a portfolio of small tests** (`assets/js/bets.js`), a worked example of an engineering firm piloting an audit-preparation service (pilot hours, price and contribution), an idea log, an idea funnel (Figure 2), measures and traps. Original date Nov 3, 2025. Now under Process Improvement and Strategy.
- **`/post/operational-efficiency-in-an-uncertain-economy`** (was `/post/navigating-the-global-economy-in-2025-why-operational-efficiency-matters-more-than-ever`): *Operational Efficiency in an Uncertain Economy: Stress Test Your Business and Lower Break-Even* (about 1,800 words). Pressures as of November 2026 with sources (CPI 3.1% in September; Bank of Canada to 2.5% on Oct 28; US Section 232 and 10% tariffs and the July 2026 CUSMA review; Statistics Canada small business obstacles), efficiency vs resilience, how to stress test profit and break-even, a worked example of a 25-person fabricator ($500k profit falls to a small loss when sales drop 10% and steel, energy and interest rise; a steel surcharge, less waste and a fixed cost review restore $265k), a profit bridge (Figure 1) and break-even chart (Figure 2), a **stress-test calculator** (`assets/js/stress.js`), five moves, a 90-day plan and monthly measures. Original date Apr 9, 2025. Now under Operational Efficiency and Strategy. The "Written in 2025" note for the old post is removed from `update_notes.py`.
- Short search titles for both new addresses in `content/gen/seo_titles.py`. Article count unchanged.
- Source: `content/articles/v527_articles.py`.

## V5.26 — 2026-11-15
- **New: Business case series, teaching cases in the style of a business school case** (Insights, category Business Case Study, 9 posts). Each opens on one decision, gives the facts and exhibits the decision-maker had, sets out the options and discussion questions, and keeps "What happened next" in a closed section so readers can decide first; each ends with lessons for SMEs and public sources.
  1. Costco: 4,000 Products and a Capped Markup (Sinegal and Wall Street, 2004)
  2. Amazon Prime: Betting on Free Two-Day Shipping (Bezos, 2005)
  3. Shopify: Build, Buy or Exit Logistics? (Lütke, 2023)
  4. Apple: From Months of Inventory to Days (Cook, 1998)
  5. Starbucks: Closing Every Store for an Afternoon (Schultz, 2008)
  6. Toyota: How Lean Is Too Lean? (chip stockpiles and the September 2021 cut)
  7. Lululemon: The 2013 Yoga Pants Recall (Day, 2013)
  8. Netflix: Splitting DVD from Streaming (Hastings and Qwikster, 2011)
- Each case has two or three exhibits (tables and simple charts drawn from the reported figures) and links to the related inventory, lean, quality and change management posts.
- **Unnumbered series.** The cases stand alone and more will be added, so they carry no part numbers: cards and article pages show "Business case series", each case ends with a "More cases" list of the others (rebuilt on every build, so a new case appears in all of them), and the "Start here" shelf shows the number of cases with a "Browse all cases" link that opens the Case Study filter.
- Site support for unnumbered series: a `series` field without `part` shows the series name only (`series_label` in `content/gen/add_article.py`); `collections` in `content/insights/finder.json` marks a series as unnumbered for the shelf (`content/gen/insights_finder.py`). The shelf heading now reads "Or follow a series".
- **Tesla case rewritten and added to the series.** The 2023 Tesla business model post (rewritten in V4.78) is now a teaching case, "Tesla Case Study: A Cheaper Car or a Robotaxi?": Musk's early-2024 choice between the $25,000 car and the robotaxi, with 2021–2023 results, the business model canvas (kept as Exhibit 2), the two projects compared, and what followed to Q3 2026 (2024–2025 decline, BYD overtaking Tesla in 2025, Model 3 and Model Y Standard, Robotaxi and Cybercab, the energy business). It keeps its address and original 2023 date, now shown as updated Nov 14, 2026. `content/articles/v478_articles.py` no longer writes its JSON. The series now has 9 cases.
- **Category renamed: "Case Study" is now "Business Case Study"** on the Insights filter, card labels, article tags and covers. The category slug stays `case-study`, so `insights#cat=case-study` links keep working (`CAT_NAMES` in `content/gen/add_article.py`).
- Source: `content/articles/case_studies.py` (writes the nine JSON files; then `add_article.py` for each, `series_labels.py`, `insights_finder.py`, `seo_pass.py`).

## V5.25 — 2026-11-14
- **"First Principles Thinking" rewritten in the current article format** (`post/first-principles-thinking-the-core-of-breakthrough-problem-solving-in-business`, about 2,900 words, 13 min). New title on the page: *First Principles Thinking for Business: A Five-Step Method with Worked Examples*. Original date kept (Oct 19, 2025), shown as updated Nov 14, 2026.
  - What the idea means (Aristotle; mass and energy balance as the engineer's version), analogy vs first principles (Table 1, Figure 1), the battery example with its source, facts / constraints / assumptions (Table 2), the five steps, questions that expose assumptions (Table 3).
  - **Worked example 1:** a snack bar plant blaming ingredient prices; a mass balance finds 9% of ingredients ($216,000 a year) lost in the plant (waterfall, Figure 2; Table 4); three fixes raise yield from 91% to 94.4%, saving about $86,000 a year with an 8-month payback. Saving equation typeset with KaTeX.
  - **Interactive calculator:** material spend, yield today, target yield and project cost give the loss today, the yearly saving, payback and the value of one point of yield (`assets/js/fp.js`; styles from `assets/css/oee.css`).
  - **Worked example 2:** should-cost of a machined bracket quoted at $38.00 ($33.65 as drawn, $27.41 after opening non-critical tolerances and ordering 500 a quarter; Table 5, Figure 3); agreed price $30.00 saves $16,000 a year.
  - Assumptions worth testing, with links to the OEE, quote-to-cash and safety stock posts (Table 6); how it fits with 5 Whys, root cause analysis, zero-based budgeting and benchmarking (Table 7); when not to use it; an assumption log (Table 8); takeaway, sources and related reading.
  - The untraceable client case in the old version is replaced by the two labelled illustrative examples.
- Now filed under **Process Improvement and Strategy** (was Process Improvement, Change Management, Operational Efficiency); counts on Insights updated. New cover drawn.
- Source: `content/articles/first_principles_article.py`.

## V5.24 — 2026-11-14
- **Process documentation article, Figure 1 (swim lane): connectors redrawn as right-angle lines.** Each hand-off now leaves the right face of one step and enters the left face of the next (1 to 2, 2 to 3, 3 to 4, 4 to 5, 6 to 7), in place of the diagonal lines. Steps 5 to 6 and 7 to 8 sit in the same column and stay vertical. Columns are 160 apart (was 140) to make room, so the drawing is 1060 wide (was 960).
- The PNG download `assets/downloads/Chmltech_Swim_Lane_Quote_to_Order.png` is redrawn to match.
- Source: `elbow()` and `swim_svg()` in `content/articles/v473b_articles.py`.

## V5.23 — 2026-11-14
- **"Drawn by the author" removed from every journal paper** (30 figure source lines on 21 papers, pages and PDFs). Lines that only said the author drew the figure are gone; lines that credit other work keep the credit, reworded (for example "After Willison [7].", "Data from Statistics Canada [4].", "Source: the ranges in [7].").
- **Future papers:** the renderer removes the phrase automatically (`clean_source` in `content/gen/journal_pages.py`), and the paper spec and figure guide now say to leave the source empty for the author's own figures. The build scripts and figure placement scripts were updated too, so rebuilding a paper does not bring the phrase back.

## V5.22 — 2026-11-14
- Journal Vol. 106, Issue 1: removed the "Drawn by the author." source line under Figure 2 (page and PDF).

## V5.21 — 2026-11-14
- Journal Vol. 104, Issue 2 ("Multi-Agent AI Systems"), Figure 1: in panel (e) the label "optional verifier stage" ran past the panel's edge; it now sits on two lines inside the panel (`content/journal/figure-scripts/multiagent.py`). The paper's PDF is regenerated to match.

## V5.20 — 2026-11-14
- **New journal paper, Vol. 106, Issue 1: "Multi-Agent AI Orchestration Architectures: Five Coordination Models Compared"** (first paper of the Multi-Agent AI Engineering series). Centralized, hierarchical, mesh, blackboard and contract-net models compared through control, communication, shared state and allocation; a selection method, latency and message-volume models (Eq. 1–2), failure modes and controls, two worked examples, a governed orchestrator control loop (Table 5), proposed task contract fields (Table 6) and evaluation metrics. 15 references; the four uncited in the source draft are now cited where they apply.
- **Figure 1 is the journal's first interactive figure.** It plays through the five models in a continuous loop (messages travel along the links, active nodes pulse, a bar shows time to the next step); readers can pick a model to jump to it, or choose **Compare all** to see the five side by side. No High/Low ratings: properties come from Tables 2 and 3. Print and the PDF use the static five-column version.
- Renderer: a journal figure block may now carry `"live": "<name>"`, which inserts `content/journal/live/<name>.html` and keeps the SVG for print, PDF and no-script (`content/gen/journal_pages.py`).
- The paper is added to the Insights "Build AI agents and systems" reading list, after the Multi-Agent AI Systems paper. PDF: `assets/journal/pdf/chmltech-journal-vol106-issue1.pdf`.
- New files: `content/journal/agentic/paper_v106_i1.py`, `build_v106.py`; `content/journal/figure-scripts/orch5.py` (writes both the live markup and the static SVG); `content/journal/live/orch5.html`; `assets/js/orch5.js`; styles are the "Vol. 106 orch5" block at the end of `assets/css/journal.css`.

## V5.19 — 2026-11-14
- **Two new articles extend the equipment sizing series to seven parts**, both on reactor R-101 and each with an interactive 3D model as Figure 2, shown in the style of a CFD plot (a colour field on the cut plane, streamlines with arrowheads, and particles carried by the flow at its real speed):
  - **Part 6, "Sizing a Reactor Jacket: Jacket Types, Heat Transfer Area and Cooling Capacity"**: plain, dimple and half-pipe jackets, internal coil and external loop compared; overall coefficient built from four resistances (300, 366 and 395 W/m²·K); capacity 154, 182 and 194 kW, 249 kW with a coil; worst-case check and data sheet. The base case reproduces the 139 kW released and 154 kW removed of the scale-up series. The 3D model has jacket type buttons, an internal coil, sliders for addition time, cooling water flow and inlet temperature and agitator speed, a switch to colour by liquid speed or temperature, heat flow arrows through the wall, and two live charts (heat balance, and temperature through the wall).
  - **Part 7, "Sizing an Agitator: Impeller Types, Flow Patterns and Power"**: axial, radial and tangential flow, baffles, Reynolds number, power and pumping, blend time, and a comparison of pitched blade, hydrofoil and Rushton impellers at the same 1.84 kW. The 3D model has four impellers (with an anchor), baffles on or off, speed and viscosity sliders, dye release, a velocity field that responds to all of them (vortex without baffles, cavern in a thick liquid) and a live power number chart.
- Parts 1 to 5 now read "Part n of 7", Part 1's introduction lists all seven, and Part 5 points on to Part 6. The Insights reading list for equipment sizing and the series shelf include the two new parts.
- Illustrative assumptions (stated in the articles and captions): batch side coefficient 800 W/m²·K, jacket side 1,000 / 2,500 / 5,000, 12 mm stainless wall, cooling water 25 °C and 14 m³/h, coil size; impeller 0.88 m at 84 rpm, anchor figures, no-baffle effects and cavern size. The velocity and temperature fields are schematic, not solved simulations.
- New scripts `assets/js/rx3d.js`, `ag3d.js`; styles are the V5.19 block at the end of `assets/css/oee.css`; sources `content/articles/sizing_jacket_article.py` and `sizing_agitator_article.py`.

## V5.18 — 2026-11-14
- **Two new articles extend the equipment sizing series to five parts**, each with an interactive 3D model as Figure 2:
  - **Part 4, "Sizing a Control Valve: Cv, Pressure Drop and Cavitation"** (FV-104 on the P-101 discharge): three flow cases, required Cv 1.87 / 6.31 / 7.87, a 1½-inch globe valve with rated Cv 25 and equal percentage trim (34% / 65% / 70% open), cavitation and choked flow check, failure position and data sheet. The 3D model is a half-cut globe valve with a spring-and-diaphragm actuator: a flow set point slider moves the plug, a trim switch compares linear and equal percentage, and a vapour pressure what-if shows cavitation and flashing, with a live pressure profile chart.
  - **Part 5, "Sizing a Line: Velocity, Pressure Drop and Pipe Schedule"** (the P-101 discharge and suction lines): velocity and pressure drop criteria, Reynolds number, friction factor, fittings as equivalent length, suction line, economics and ASME B31.3 wall thickness. The 3D model is a cut pipe with the velocity profile, speed colours, streamlines and dye: pipe size buttons, a flow slider and a viscosity what-if that takes the flow from turbulent to laminar, with a live friction factor chart.
- **Equations are now typeset as mathematics** in all six equipment articles (pump, heat exchanger, tank, pressure relief, control valve, line). The sources write LaTeX; KaTeX 0.16.11 is vendored in `assets/js/vendor/katex/` and loaded only on pages that carry equations, through `assets/js/math.js`.
- Parts 1 to 3 now read "Part n of 5", Part 1's introduction lists all five parts, and Part 3 points on to Part 4. The Insights "Start here" list for equipment sizing and the series shelf include the two new parts.
- **Pump figure:** the control valve's design opening is now 70%, to agree with the valve sized in Part 4 (it was a 60% placeholder). The design-point readings are unchanged.
- Illustrative assumptions (stated in the articles): valve minimum flow 3.0 m³/h, rated Cv 25, rangeability 50, recovery factor 0.90, critical pressure 41 bar; line guideline ranges, the fittings count, 10 barg design pressure, 138 MPa allowable stress and 1.5 mm corrosion allowance.
- New scripts `assets/js/cv3d.js`, `ln3d.js`, `math.js`; styles are the V5.18 block at the end of `assets/css/oee.css`; sources `content/articles/sizing_valve_article.py` and `sizing_line_article.py`.

## V5.17 — 2026-11-14
- **Four process engineering articles gain an interactive 3D model (each as a new Figure 2).** All are cut open or clear so the inside is visible, can be dragged to turn, and recalculate from the article's own worked example.
  - **Pressure relief basics:** a spring-loaded relief valve cut in half. An overpressure event plays on a loop (1 barg normal, lifts at the 3 barg set pressure, reseats at about 2.8 barg); a pressure slider lets the reader trigger it; a panel compares gas force with spring force.
  - **Sizing a heat exchanger:** E-101 as a U-tube exchanger. Feed is a liquid coloured by temperature with streamlines through the channel; steam is a gas cloud that condenses and drains. Sliders for feed flow, steam pressure and fouling recalculate outlet temperature, duty, LMTD, steam use, condensate temperature and tube velocity (80.0 °C, 208 kW, 90.3 K, 352 kg/h at the design point).
  - **Sizing a pump:** P-101 with a clear front cover and clear piping. Streamlines coloured by pressure run from the suction pipe through the impeller and volute, up the discharge and through the control valve, which is downstream of the pump. Sliders for valve opening, VFD speed, tank level and liquid temperature re-solve the operating point on the article's pump and system curves, with a live chart; cavitation appears when NPSH available falls below NPSH required.
  - **Sizing a tank:** T-101 cut in half with its five level settings. The level is simulated with time speeded up; a tanker delivery falls in as a realistic stream; alarms and trips act as in the article; the liquid is coloured by hydrostatic pressure.
- Illustrative assumptions (stated in each caption): relief valve reseat pressure; toluene's vapour pressure curve for the feed above 20 °C, the NPSH required and power curves, and 3,500 rpm full speed for the pump; a 30 m³ delivery at 30 m³/h for the tank. Streamlines are schematic and part shapes are simplified.
- New scripts `assets/js/psv3d.js`, `hx3d.js`, `pm3d.js`, `tk3d.js`; they use the vendored `assets/js/vendor/three-r128.min.js`, loaded only on these four pages. Styles are the four V5.17 blocks at the end of `assets/css/oee.css`. The figure markup lives in `content/articles/fig3d/` and is inserted by `content/articles/sizing_articles.py`, so regenerating the articles keeps the figures.

## V5.16 — 2026-11-14
- **Insights "Start here": the Chmltech Online Journal is now covered.** Twelve of the 22 journal papers were in no reading list.
  - New priority **"Apply AI on the plant floor"**: Agentic AI in Manufacturing Operations, the three Physical AI papers and Digital Twins in Chemical Process Plants (`insights#goal-plant-ai`).
  - **The EU AI Act for Canadian Businesses** added to "Adopt AI in the business".
  - **Journal strip** under the series shelf: what the journal is, the number of papers (read from the page) and "Browse the journal", which applies the journal filter below. The remaining research papers (model costs, machine learning systems, hydrogen) are reached there.
  - Journal papers in the reading lists carry a **"Research paper"** tag, so a 20-minute paper can be told from a 5-minute article.
- The panel now has 14 priorities and its lists cover 91 of the 146 articles (16 of the 22 journal papers).

## V5.15 — 2026-11-14
- **Insights "Start here": new priority "Size and specify process equipment".** The three Equipment sizing posts (pump, heat exchanger, tank) were not in any reading list. The new list, for engineers, runs: How to Read a PFD and a P&ID; From Pilot Data to a Mass and Energy Balance; Sizing a Pump; Sizing a Heat Exchanger; Sizing a Tank; Pressure Relief Basics; Engineering CAPEX and OPEX Estimation. It links to the FEED and Process Design course and the Process Engineering filter, and can be opened directly at `insights#goal-equipment`.
- The panel now has 13 priorities and its lists cover 85 of the 146 articles. Source: `content/insights/finder.json`.

## V5.14 — 2026-11-14
- **Insights: "Start here" panel.** A new panel sits above the search and topic filters and asks "What is your next business priority?". Twelve priority buttons (for example "Improve cash flow and get paid sooner", "Reduce inventory without stockouts", "Prepare for ISO 9001 certification") each open a reading list of 5 to 8 articles in a suggested order, with read time, topic, series label and the total reading time. Under each list are a link to the matching free course where one exists (8 of 12), the funding finder for the funding list, and a link that applies the topic filter in the list below. The lists cover 82 of the 146 articles.
- **Series shelf.** The eight article series (quote to cash, inventory, OEE, FEED, scale-up, process safety, equipment sizing, commissioning) appear as cards with the number of parts, total minutes, a one-line description and "Start at Part 1".
- No list is open when the page loads. An address ending in `#goal-<id>` (for example `insights#goal-cash`) opens that list, so a list can be linked to. The existing search, filters and article cards are unchanged.
- New files: `content/insights/finder.json` (the priorities and their lists), `content/gen/insights_finder.py` (builds the panel into `insights.html` from that file and the article cards on the page), `assets/css/insights-finder.css`, `assets/js/insights-finder.js`. README: the Pages table and "Adding a new article" now mention the panel.

## V5.13 — 2026-11-14
- **New Insights series: quote to cash (three parts, Operational Efficiency).** The series follows one made-up company, Example Windows Co., and every figure comes from one simulation model.
  - Part 1, **The Quote-to-Cash Process in Manufacturing: Where the Days and the Cash Go** (`post/quote-to-cash-process-in-manufacturing.html`): the eight stages as a swim lane, where the 66 days go, the cash position of one order and five measures to track.
  - Part 2, **Quote-to-Cash Simulation: Run a Window Factory in 3D** (`post/quote-to-cash-simulation-run-a-window-factory-in-3d.html`): the live 3D simulator, a map of the floor, three guided experiments and the model's inputs.
  - Part 3, **Shorten Quote to Cash: What to Fix First and the Payback** (`post/shorten-quote-to-cash-what-to-fix-first.html`): six fixes tested one at a time, an order of work, a payback calculator and a 90-day plan. The calculator starts from two assumptions: a 7% cost of borrowing and a $60,000 project cost.
- **3D factory simulator** (`assets/sim/q2c-factory.html`): a window factory where every tile or frame is one $20,000 order, coloured by where its money is. Eight sliders (quote turnaround, invoice lag, payment terms, late payment, deposit, batch size, changeover, machine uptime), seven one-click scenarios, live results against the baseline. Rotate and zoom the floor, click a machine for its numbers. On phones a finger scrolls the page until "Move view" is tapped. It opens on its own page or inside Part 2, and is marked noindex.
- **Three.js r128 added to the site** (`assets/js/vendor/`, about 630 KB, MIT licence) so the simulator does not depend on an outside service. Only the simulator loads it.
- New script `assets/js/q2c.js` (sizes the simulator frame in Part 2; payback calculator in Part 3). Article source: `content/articles/q2c_articles.py`.
- Arrows in the series figures have a straight run into the arrowhead and meet the midpoint of its flat base; the last run of a dashed connector is solid.
- Insights now lists 146 articles. The "All N articles" button on the home page read 142 and now reads 146. `sitemap.xml` and `llms.txt` include the three posts.

## V5.12 — 2026-11-14
- **"What OEE Really Measures": OEE as a 3D box (new Figure 2).** Inside the "Try it" calculator, OEE is drawn as a volume. The dashed cube is the 15 scheduled hours at ideal speed with no rejects; its width is availability, its depth is performance and its height is quality. Downtime, speed loss and quality loss are coloured slabs cut off the cube, and the blue box that remains is OEE. The box and its side panel (OEE, the three factors, each loss in % and hours) follow the article's existing three sliders; the reader can drag the box to turn it.
- No library: `assets/js/oee3d.js` is a small 2D-canvas perspective renderer. It pauses when off-screen and shows a still frame under `prefers-reduced-motion`. Styles are the V5.12 block at the end of `assets/css/oee.css`. The figure is also in the article source, `content/articles/what-oee-really-measures.json`. The rest of the article is unchanged.

## V5.11 — 2026-11-13
- **Training search box** now reads "Search exams" with no number, so it cannot go out of date when exams are added. The exam count still shows in the hero stat, the "All (N)" chip and the result count beside the search box.

## V5.10 — 2026-11-13
- **Fix: Training search box.** The placeholder still read "Search 145 exams" after the library grew to 147 in V5.9; it and the initial result count now read 147. When adding an exam by hand, update four numbers on `training.html`: the hero stat, the "All (N)" and category chips, the search placeholder and the result count.

## V5.9 — 2026-11-13
- **Training: one library, no duplicates.** The "More free practice: Mock exams, guides and quizzes" section is removed. Of its 25 pages (migrated from Wix), 17 were the same exam as one in the library and 6 were older or shorter versions of a library exam, so each of those old addresses now redirects to the library exam. The map is in `content/gen/exam_redirects.json`.
- **Two exams added to the library** because they existed only in that section: **AI Product Architect Scenario Exam** (AI & Agents, 100 questions) and **NPPE Drill Exam I** (Project & Agile, 100 questions). The library now has **147 exams** and 17,045+ questions; counts updated on Training and Courses.
- The 25 old pages (for example `iso-9001-case-study-exam.html`) stay as redirect pages so old links and search results keep working; their embedded copies in `exams/*.html` are deleted. Links to them from four articles (Atomic Habits review, Psychology of Money review, scale-up Part 1, mass and energy balance) now point straight to the library exams, with sources updated.
- `sitemap.xml`: 370 → 347 URLs (25 redirected pages out, 2 library exams in).

## V5.8 — 2026-11-13
- **Practice exams now open on chmltech.com.** The 145 exams in the Training library were hosted in a separate repository and opened at `quakfoolee-dotcom.github.io/exam-library/...`. They now live in this site under `exams/<category>/` (10 category folders), so visitors stay on `www.chmltech.com`, for example `www.chmltech.com/exams/quality-lean/ISO_9001_Case_Study_Exam_100Q_V3.html`. File names are unchanged.
- **Links updated:** all 145 exam links on `training.html` and the Reactor Design Exam link in the process safety article (`post/what-happens-if-the-cooling-fails-runaway-reactions.html`), with their sources (`content/gen/build_v3.py`, `content/articles/safety_articles.py` and the article JSON). No page links to github.io for an exam any more.
- **Search and analytics:** `content/gen/seo_pass.py` now gives each library exam a canonical URL on chmltech.com, a meta description from the exam catalog (`content/gen/exam_cats.json`) and Microsoft Clarity analytics, and lists it in `sitemap.xml` (225 → 370 URLs) and `llms.txt`. The exam files are otherwise byte-for-byte the originals. The 25 Wix-migrated exam apps in `exams/*.html` keep their existing treatment (not indexed on their own; their wrapper pages are).
- **Old addresses:** each exam in the `exam-library` repository is replaced by a redirect to its new address, so bookmarks and search results keep working.
- Not moved: the `Archive/` folder of the old repository (older exam versions, not linked from the site) and the EOS exam (not listed on Training).

## V5.7 — 2026-11-13
- **Fix: course finder buttons.** The outlined buttons in the course finder ("Browse all courses", "Retake the quiz") turned white-on-white on hover, so their text disappeared. Hover now shows white text on navy (`assets/css/course-finder.css`).
- **Fix: tables.** A site-wide rule styled the first row of every table as a header, so in tables that already have a header row the first data row looked like a second header (shaded and bold). The header style now applies only to tables without a header row (`assets/css/styles.css`). Affects all course lessons and articles with tables; older tables that rely on first-row header styling are unchanged.

## V5.6 — 2026-11-13
- **New free course: Private and Local AI for SMEs** (`challenge-page/private-and-local-ai-for-smes`): 16 lessons in four modules (Why Private AI, Setting Up, Running It Safely, Value and Roadmap) covering the cloud-to-local spectrum, when local AI makes sense, open-weight models and licences, quantization and hardware sizing, Ollama, LM Studio, llama.cpp, Open WebUI and AnythingLLM, choosing models with your own test set, RAG and how to make it accurate, security, privacy, desktop vs team server, limits and the hybrid approach, SME use cases, cost vs cloud, local agents and MCP, and a 90-day pilot; 6 interactive figures; 3 labs (where-should-this-run sort, first-use-case matrix, local vs cloud cost calculator); 20-question exam and certificate. Links to the Insights AnythingLLM and Ollama article. Source: `content/courses/src/local_ai.py`.
- **Course finder:** Intermediate / AI; added to the AI Builder and Cyber Safe Business paths. The site has **24 free courses**.
- **Related free courses** updated on Artificial Intelligence, Business process optimization, Manufacturing, Distribution and warehousing and Professional services pages to include the new courses (sources updated).
- Courses page intro, home-page course card and the Courses search description now cover the new topics.

## V5.5 — 2026-11-13
- **New free course: ISO 9001 and Quality Management Basics** (`challenge-page/iso-9001-quality-management-basics`): 16 lessons in four modules (Foundations; Leadership, Planning and Support; Operation; Evaluate, Improve and Certify) covering the seven quality principles, clause structure and PDCA, context and scope (including the 2024 climate change amendment), policy and objectives, risks and opportunities, competence and documented information, order review, design and suppliers, production and release, nonconformity and corrective action, monitoring, internal audit, management review, continual improvement and certification (accredited certification bodies, SCC in Canada); 6 interactive figures; 3 labs (PDCA sort, quality risk matrix, ISO 9001 readiness self-assessment); 20-question exam and certificate. Source: `content/courses/src/iso9001.py`.
- **Course finder:** Beginner / Operations; new goal answer "Build a quality management system (ISO 9001)" leading to a **Quality Systems** path (ISO 9001 → Lean Six Sigma → Operational Excellence).
- The **ISO 9001 solution page** now lists the ISO 9001 and Lean Six Sigma courses first under Related free courses (source updated in `content/gen/service_pages_v2.py`). The site has **23 free courses**.

## V5.4 — 2026-11-13
- **New free course: Sales and Operations Planning (S&OP) for SMEs** (`challenge-page/sales-and-operations-planning`): 16 lessons in four modules (S&OP Foundations, Demand Planning, Supply Planning, Integrate and Decide) covering planning levels, product families, time fences, the monthly cycle, unconstrained demand plans, accuracy, bias and forecast value added, big customers and new products, rough-cut capacity, level vs chase, materials and suppliers, inventory and backlog targets, the financial view, pre-S&OP scenarios, the executive meeting and a six-cycle roadmap; 6 interactive figures; 3 labs (which-step sort, rough-cut capacity calculator, capacity-gap options matrix); 20-question exam and certificate. Source: `content/courses/src/sop.py`.
- **Course finder:** Intermediate / Operations; added to the Inventory and Supply path after Inventory Management. The site has **22 free courses**.

## V5.3 — 2026-11-13
- **Home page: 3D animated hero.** The static improvement-cycle card is replaced by a live 3D scene: a rotating wireframe globe with data pulses, and an orbit carrying the five stages (Discover, Map, Prioritize, Implement, Measure). The active stage comes to the front every few seconds and a panel below shows its name and description; visitors can click a stage, and the scene tilts with the mouse. Stage names sit beneath their circle; the two stages on the far side go behind the globe with the name above the circle.
- **Figures bar** closing the hero: 300+ Digital Adoption Plans, 8 industries, 140+ Insights articles and journal papers, 16,800+ free practice exam questions (rounded-down figures, so they stay true as content is added).
- No library: `assets/js/hero3d.js` is a small 2D-canvas perspective renderer (about 13 KB). It pauses when off-screen or in a background tab and shows a still frame under `prefers-reduced-motion`. Styles: the "V5.3 homepage 3D hero" block at the end of `assets/css/styles.css`. Headline, slogan, buttons and all sections below the hero are unchanged.

## V5.2 — 2026-11-13
- **New free course: Choosing ERP and Business Software** (`challenge-page/choosing-erp-and-business-software`): 16 lessons in four modules (Do You Need New Software?, Requirements and the Market, Decide and Contract, Implement and Get Value) covering signs of outgrown systems, ERP/CRM/WMS/MES, suite vs best of breed, process mapping, business case, scenario requirements, shortlisting vendors and partners, focused RFPs, scripted demos, weighted scoring, five-year TCO, contract terms, implementation approach, governance, data migration, testing, training, go-live and a roadmap; 6 interactive figures; 3 labs (which-system sort, fit vs cost matrix, TCO calculator); 20-question exam and certificate. Source: `content/courses/src/erp_selection.py`.
- **Course finder:** Intermediate / Digital & automation; added to the Digital Automation path after Digital Automation for SMEs. The site has **21 free courses**.

## V5.1 — 2026-11-13
- **New free course: Data and Dashboards for SMEs** (`challenge-page/data-and-dashboards-for-smes`): 16 lessons in four modules (Foundations, Spreadsheets Done Right, Dashboards, Using Data Well) covering KPIs and KPI trees, data sources and quality, tidy data, XLOOKUP, pivot tables, Power Query, spreadsheet error prevention, dashboard design, chart choice, BI tools and star schemas, automated refresh, data-driven meetings, simple analysis and governance; 6 interactive figures; 3 labs (useful KPI / vanity / unclear sort, which-reports-to-automate matrix, data maturity self-assessment); 20-question exam and certificate. Source: `content/courses/src/data_dashboards.py`.
- **Course finder:** Beginner / Digital & automation; added to the Owner Essentials path. The site has **20 free courses**.

## V5.0 — 2026-11-13
- **New free course: Prompting and AI Productivity for Office Work** (`challenge-page/prompting-and-ai-productivity`): 16 lessons in four modules (Prompting Fundamentals, Everyday Tasks, Quality and Responsibility, Productivity at Scale); 6 interactive figures; 3 labs (judge-the-prompt sort, which-tasks-first matrix, time-saved calculator); 20-question exam and certificate. Source: `content/courses/src/prompting.py`.
- **Course finder:** Beginner / AI; added to the AI Starter path after AI Awareness. The site has **19 free courses**.

## V4.99 — 2026-11-13
- **New free course: Business Basics for Owners: Cash, Costs, Strategy and Sales** (`challenge-page/business-basics-for-owners`): 16 lessons in four modules (Know Your Numbers, Plan and Control, Strategy, Customers and Sales); 6 interactive figures; 3 labs (which financial statement sort, break-even and target profit calculator, eight-area business health check); 20-question exam and certificate. Source: `content/courses/src/business_basics.py`.
- **New calculators** in the course player for this and the next courses: `break_even`, `capacity_gap`, `tco` and `local_ai_cost`.
- Course sources can now balance knowledge-check answer positions automatically (`balance=True` in `content/courses/src/_common.py`).
- **Course finder:** new topic filter **Business & strategy**; new goal answer "Run and grow the business" leading to an **Owner Essentials** path. The site has **18 free courses**.

## V4.98 — 2026-11-13
- **New free course: Cybersecurity and Ransomware Basics for SMEs** (`challenge-page/cybersecurity-and-ransomware-basics-for-smes`): 20 lessons in five modules (The Threat, Core Controls, People/Payments/Partners, Prepare and Respond, Build Your Program) covering how attacks get in, how ransomware unfolds, MFA, patching, ransomware-resistant backups, EDR and least privilege, awareness and reporting culture, payment fraud and BEC, remote work, IT providers and cloud shared responsibility, incident response and the first hours of an attack, the ransom decision, PIPEDA breach reporting, cyber insurance, the Cyber Centre baseline controls, CyberSecure Canada and NIST CSF 2.0, priorities and a 90-day plan; 6 interactive figures; 3 labs (safe / verify / phishing sort, cost of a week offline calculator, eight-area cyber readiness self-assessment); 20-question exam and certificate. Source: `content/courses/src/cybersecurity.py`.
- New `cyber_downtime` calculator in the course player (lost gross margin, idle staff, recovery, total and cost per day).
- **Course finder:** Beginner / Digital & automation; new goal answer "Protect the business from cyber attacks, ransomware and fraud" leading to a **Cyber Safe Business** path (Cybersecurity → AI Awareness → Digital Automation). The site has **17 free courses**.

## V4.97 — 2026-11-13
- **New free course: FEED and Process Design Fundamentals** (`challenge-page/feed-and-process-design`): 20 lessons in five modules (Projects and FEED, Process Definition, Engineering Documents, Safety and Risk, Cost/Schedule and the Decision) covering stage gates, the design basis, balances, PFDs, equipment sizing, utilities and battery limits, P&IDs, control philosophy, Canadian codes and approvals (CSA B51, CRN, ASME, CEC Section 18, provincial engineering regulators), HAZID/HAZOP, relief, layers of protection and SIL, constructability, AACE estimate classes, long-lead procurement, the FEED package and gate review, and the path to start-up; 6 interactive figures; 3 labs (which document decides it? sort, hazard risk matrix, estimate class range calculator); 20-question exam and certificate. Carries an educational-use note (not a substitute for qualified engineering or applicable codes). Links to the Insights FEED, scale-up, HAZOP, relief and commissioning articles. Source: `content/courses/src/feed_process_design.py`.
- **Course finder:** new topic filter **Process engineering**; new goal answer "Build process engineering skills: FEED and plant design" leading to a **Process Engineering** path (FEED → OEE → Lean Six Sigma). The site has **16 free courses**.
- **Related free courses** on solution and industry pages now include the new courses: Lean Six Sigma training, Process improvement, Operational efficiency, Rapid Lean assessment, Manufacturing, Distribution and warehousing, Energy and chemicals, Consumer goods and Natural resources (pages and their sources: `content/gen/service_pages.py`, `content/gen/service_pages_v2.py`, `content/industries/*.json`).
- Courses page intro, home-page course card and the Courses search description now mention Lean Six Sigma, OEE, inventory management and FEED.

## V4.96 — 2026-11-13
- **New free course: OEE: Measuring and Improving Equipment Effectiveness** (`challenge-page/oee-equipment-effectiveness`): 20 lessons in five modules (What OEE Measures, Losses/Benchmarks/Value, Measuring OEE, Improving OEE, Business Case and Sustaining) with one worked example carried through the first module; 6 interactive figures (how OEE builds up, six-loss hours, OEE vs TEEP, daily loss loop, changeover before SMED, 90-day programme); 3 labs (one-shift OEE calculator, which-factor loss sort, OEE gain value and payback calculator); 20-question exam and certificate. Links to the three Insights OEE articles. Source: `content/courses/src/oee.py`.
- **Course finder:** OEE is Intermediate / Operations and sits in the Operations Improver path after Operational Excellence; manufacturing visitors on other paths now get it as their industry tip. The site has **15 free courses**.

## V4.95 — 2026-11-13
- **New free course: Inventory Management for SMEs: Service, Stock and Cash** (`challenge-page/inventory-management-for-smes`): 20 lessons in five modules (Inventory Basics, Classifying Items, Demand and Forecasting, When and How Much to Order, Improve and Sustain); 6 interactive figures (cycle counting loop, ABC value split, real lead time flow, safety stock vs service level, continuous vs periodic review, 90-day plan); 3 labs (why is this stock here? sort, value/variability matrix, safety stock / reorder point / EOQ calculator); 20-question exam and certificate. Lessons link to the Insights inventory, S&OP and MRP articles. Source: `content/courses/src/inventory_management.py` (shared helpers in `content/courses/src/_common.py`).
- **Course finder:** new goal answer "Manage inventory: shortages, excess stock, ordering" leading to a new **Inventory and Supply** path (Inventory Management → Lean Six Sigma → Workflow Automation); distribution and retail visitors now get Inventory Management as their industry tip. The site has **14 free courses**.
- Safety-stock calculator shows the service factor to three decimals (1.645 at 95%).

## V4.94 — 2026-11-13
- **New free course: Lean Six Sigma Foundations: Problem Solving with DMAIC** (`challenge-page/lean-six-sigma-foundations`): 20 lessons in five modules (Foundations, Define and Measure, Analyze, Improve, Control), each with key takeaways, an "Apply it at work" exercise and a knowledge check; 6 interactive figures (DMAIC cycle, order lead-time flow, Pareto of order errors, batch vs flow, controls that hold a gain, 12-week project roadmap); 3 labs (value/necessary/waste sort, DPU/DPMO/sigma calculator, impact/effort solution matrix); 20-question final exam (answers balanced 5/5/5/5) and certificate. Content source: `content/courses/src/lean_six_sigma.py`; illustration: `content/courses/art/lean-six-sigma.svg`.
- The site now has **13 free courses**. Lean Six Sigma is tagged Intermediate / Operations in the course finder and sits in the Operations Improver and Improvement Project Leader paths.
- **New calculators in the course player** (`assets/js/course.js`), for this and the next courses: `sigma` (DPU, yield, DPMO, sigma level), `safety_stock` (z, safety stock, reorder point, EOQ), `oee_value` (value of an OEE gain, payback) and `estimate_range` (cost estimate accuracy by estimate class). Adds an inverse-normal helper.
- **Course page renderer rebuilt in the repository:** `content/gen/course_page.py` renders a course page from its JSON and reproduces all 12 existing course pages byte for byte (`--check` compares with the live page). `content/gen/add_course.py` adds a course card, updates the course counts on Courses, Home and README, refreshes every course's "More free courses" list and rebuilds the course finder.
- **Fix (all matrix labs):** on phones the matrix lab's table was wider than the screen and the page could scroll sideways; the table now scrolls inside its card with readable item names (AI Agents, AI OS, AI Readiness, Digital Automation, Digital Transformation, Workflow Automation, Project Leadership, Multi-Agent Systems and the new course).

## V4.93 — 2026-11-13
- **Course finder on the Courses page:** a "Find your course" card under the hero (hero button "Find your course"). Five one-at-a-time questions (role, goal, AI experience, industry, how much to take on); Next is enabled only after an answer is picked, with Back to change answers.
- **Result:** a named learning path (AI Starter, AI Strategy for Leaders, AI Builder, Digital Automation, Operations Improver, Improvement Project Leader) with a "Start here" course, the next courses in order (the next two if the visitor wants one course; the whole path otherwise), an industry tip where relevant, and a soft "Book a free strategy call" link. New-to-AI visitors get AI Awareness first; visitors who have built AI tools skip the beginner courses; leaders on the operations path start with Operational Excellence.
- Recommended courses get an "In your path" badge in the course list. The answers are kept only in the visitor's browser, so a returning visitor sees their path again (with "Retake the quiz").
- **Filters:** Level (Beginner / Intermediate / Advanced) and Topic (AI / Digital & automation / Operations) chips above the course grid with a "Showing n of 12" count; each course card now shows its level.
- **Analytics:** Microsoft Clarity events `finder_start`, `finder_complete`, `finder_retake`, `finder_start_course`, and tags `finder_path` and `finder_course`, so you can see which paths and courses people pick.
- **Adding a course later:** give it a level and topic in `content/courses/finder.json`, add it to one or more paths, then run `python3 content/gen/course_finder.py .` and `seo_pass.py`. Files: `content/gen/course_finder.py`, `assets/js/course-finder.js`, `assets/css/course-finder.css`.

## V4.92 — 2026-11-13
- **Homepage Improvement cycle card:** a note under step 05, "↻ Back to 01 Discover: the cycle repeats", so the highlighted step reads as the outcome that feeds the next round rather than a selected or current step. Accessible label updated to match.

## V4.91 — 2026-11-13
- **Homepage hero, option B:** diagonal navy-to-blue gradient with a soft highlight behind the Improvement cycle card; "Book a Strategy Call" in logo green with navy text (contrast 6.9:1); lighter outline on "Explore Solutions"; see-through cycle card. Homepage only (`.hero-b` in `assets/css/styles.css`, class added in `index.html`); other navy heroes unchanged.

## V4.90 — 2026-11-13
- **The Art of the Deal vs The Art of War rewritten** as a two-book review (`post/the-art-of-the-deal-vs-the-art-of-war-…`, about 1,800 words): books at a glance, principle tables for each book, a nine-row head-to-head table, where they agree, a figure on when each book's advice fits, six lessons for small businesses, a negotiation preparation sheet, two worked examples (customer price-cut request; BC rent increase), criticisms and verdict. Reviews the books as business advice only. Original date kept (Apr 21, 2025). Source: `content/articles/v490_articles.py`.
- Now filed under **Book Review** and Strategy: Book Review shows 9 articles.

## V4.89 — 2026-11-13
- **Book covers on the reviews:** an "About the book" box at the top of the nine book reviews (Clear Thinking, Atomic Habits, The E-Myth Revisited, The ONE Thing, The Millionaire Fastlane, The Psychology of Money, The Nvidia Way, Predictable Revenue; both books on The Art of the Deal vs The Art of War): cover, title, author, publisher and year, link to the book page, credit line and alt text, plus schema.org Review/Book markup. Added on every build by `content/gen/book_box.py` (called from `seo_pass.py`); styles in `assets/css/styles.css`.
- Covers supplied by Quak Foo Lee, resized to 450 px tall in `assets/media/books/`; where each came from is recorded in `assets/media/books/SOURCES.md`.
- `legacy_fixes.py` ignores the box when comparing posts, so it stays idempotent.

## V4.88 — 2026-11-13
- **Final exam, one question at a time (all 12 courses):** header "Question n of 20", answered count and progress bar; **Next** is disabled until an answer is picked; **Back** to change earlier answers; the last question's button is **Submit exam**. Right/wrong is shown only after submitting: score first, then a full review of all 20 questions (your answer, and the correct answer with its explanation where wrong). An unfinished attempt is saved in the browser, so a reload returns to the same question; Retake starts a fresh shuffled attempt.
- **Fix:** long questions no longer cross the top border of the white question box (the question was a fieldset legend drawn on the border; it is now normal text inside the box).
- Player changes in `assets/js/course.js` (`buildExam`) and `assets/css/course.css`; no change to course content.

## V4.87 — 2026-11-13
- **Course certificates:** wording changed from "has successfully completed the free Chmltech course" to "has successfully completed the Chmltech course" on all 12 courses. The courses themselves are still listed as free on the Courses page.

## V4.86 — 2026-11-13
- **New book review:** `post/clear-thinking-by-shane-parrish-book-review-lessons-and-how-to-apply-them` (Book Review, Strategy): the book's five parts, four defaults, four strengths, safeguards and decision process (1 figure), strengths and weaknesses, six lessons for small businesses, a four-week implementation plan with safeguard rules and a decision-journal template, and two worked examples (replacing a key supplier; replacing the family car). Source: `content/articles/v484_articles.py`. Linked from the other seven book reviews.
- **Fix:** `add_article.py` now sets a new post's `<title>` and og/twitter titles itself, since the shell page has carried a short search title since V4.82.
- Insights now lists 143 articles.

## V4.85 — 2026-11-13
- **Certificate signature:** the italic text placeholder on all 12 course certificates is replaced by a handwritten-style signature image, `assets/img/signature-quak-foo-lee.svg` (option A). It is drawn as vector paths in ink blue, so it prints sharply and needs no web font. Source font: Mrs Saint Delafield (SIL Open Font License), kept in `content/gen/fonts/`; redraw with `content/gen/signature_svg.py`. Applied by `content/gen/cert_v485.py`.

## V4.84 — 2026-11-13
- **Course certificates (all 12 free courses):** "Print or save as PDF" now gives a single landscape page (it printed the certificate four times on four pages). Checked on Letter and A4. Printing a lesson page is no longer blanked out by the certificate print rules.
- **Signature line** added: Quak Foo Lee, CEO and Principal Consultant, Chmltech Ltd.
- **Certificate number** added, e.g. `CHM-LLMBL-26-0M3HW6`: course code from the title, 2-digit year, and a 6-character check code worked out from the course, learner name and completion date. It is a reference number only; nothing is stored on a server, so it cannot be looked up online.
- Footer is now three aligned columns (date · signature · certificate no.); long course titles wrap more evenly.
- Applied by `content/gen/cert_v484.py` (course pages are patched in place; re-running is safe). Player changes in `assets/js/course.js` and `assets/css/course.css`.

## V4.83 — 2026-11-13
- **Unused images removed:** 269 old Wix photos and thumbnails in `assets/media/` that no page, stylesheet or generator references any more (left behind by the V4.71–V4.82 rewrites and new covers). `assets/media` drops from 32 MB to 15 MB. The files remain in git history if ever needed. Internal image links re-checked: none broken.

## V4.82 — 2026-11-13
Last release of the V8 audit plan: every post published before November 2026 is now rewritten, merged, retired or fixed.
- **Last 26 older posts fixed in place** (`content/articles/v482_inplace.py`): about 70 untraceable statistics removed or reworded (kept with a source: Bain/Reichheld on retention, Gallup on engagement, Housel on Buffett); anecdotes with numbers marked illustrative; filler openers and closers rewritten. Added worked examples (first principles, revenue, scenario analysis), three figures (dashboard, OODA vs PDCA, AI readiness scorecard), Google Business Profile steps (local SEO), PPM two-part series notes, book-review cross-links and quiz links, and links to funding, EOS, KPI, OEE, gap analysis and agent-readiness pages.
- **The Nvidia Way** now credits Tae Kim's book (2024) and moves to Book Review, Strategy and AI.
- **Search titles:** `content/gen/seo_titles.py` gives 95 posts a `<title>` under 60 characters; headings and JSON-LD headlines unchanged. Applied by `seo_pass.py`.
- **Covers:** `content/gen/v482_covers.py` replaces the last 26 old Wix photos with subject-family covers (cards, og:image, JSON-LD); the old photo banner on those posts is removed.
- **Alt text** added to the last two body images without one.
- **Figures:** site-wide check for text outside boxes or overlapping; tank level labels separated (`sizing_articles.py`).
- **Fix:** `article_toc.py` no longer adds a blank line to long posts on every build.
- Insights still lists 142 articles; chip counts, date order and links re-checked.

## V4.81.1 — 2026-11-13
- **Lead-to-cash figure:** Invoice and Cash box text wrapped to three lines so it stays inside the boxes (`content/articles/v479_articles.py`).

## V4.81 — 2026-11-13
First 2025 release under the V8 audit plan: posts with untraceable statistics rewritten at their old addresses, original dates kept.
- **Shopify and Lovable** (`how-shopify-and-lovable-are-empowering-…`): what the integration does and does not do, 2026 costs, fit table, launch checklist, alternatives, product-test example; incorrect "recommendations engine" claim removed.
- **Sales process** (`6-essential-steps-to-streamline-and-enhance-your-sales-process`): six steps, stage table with entry rules and measures, qualifying questions, marketing hand-off, weekly pipeline review, worked example. *Why a strong sales process is essential* retired into it.
- **Innovation** (`6-mckinsey-principles-…`): retitled *Six Practices to Build Creative Thinking and Innovation*; unsupported McKinsey attribution removed; idea log, measures, worked example.
- **Operational agility** (`adapting-business-operations-…`): six levers, skills matrix, 90-day plan, demand-swing example, measures.
- **Lean methodology** (`how-to-use-lean-methodology-…`): now JSON-built; five principles, eight wastes, value-added test (from V4.76), waste walk, value stream map figure, office Lean. Do not re-run `v476_inplace.py` LEAN edit.
- **SEO vs GEO**: new section *Using AI tools in your SEO work*; *Boost your search rankings with AI-powered SEO* retired into it.
- **5 steps to integrate AI**: worked distributor order-entry example and link to the agent-readiness guide (`content/articles/v481_inplace.py`).
- Insights now lists 142 articles; chip counts, date order and internal links re-checked. Sources: `content/articles/v481_articles.py`, `content/articles/v481_extra.py`.

## V4.80 — 2026-11-13
Last release for 2021–2023 posts under the V8 audit plan: every post from that period is now rewritten, merged or retired.
- **Manufacturing strategy** (`customization-standardization-and-flexibility-…`): MTS, ATO/CTO, MTO, ETO compared; decoupling point figure; pump example; signs the strategy no longer fits; how to change.
- **Shop-floor communication** (`10-effective-communication-strategies-for-manufacturing-companies`): tiered meetings figure, shift handover checklist, visual management, tier 1 board, moulding example, mistakes.
- **Growing a small online store** (`10-proven-ways-to-boost-traffic-to-your-ecommerce-website`): channels compared, product pages, conversion basics, traffic-versus-conversion example, measurement, repeat customers (CASL), 90-day plan.
- **Gap analysis** (`bridging-the-gap-…`): six-step figure, uses, worked operations example, tools, link to digital adoption plans.
- **Retired:** the ISO 9001:2015 overview into *ISO 9001:2026: what changed from 2015*; *Marketing 4.0 and the customer journey* into the marketing funnel post (new 5A section).
- Insights now lists 144 articles; chip counts and date order re-checked. Sources: `content/articles/v480_articles.py`, `content/articles/v480_extra.py`.

## V4.79 — 2026-11-13
Fourth release of the V8 audit plan: six 2022–2023 posts rewritten or retired.
- **Lead-to-cash** (`introduction-to-leads-to-cash-for-saas-self-serve-model`): rewritten for any business: seven-step figure, leaks and fixes, measures, order-to-cash cash-flow example, self-serve SaaS section, systems.
- **On-premises server or cloud?** (`physical-servers-vs-cloud-servers-…`): comparison, Windows Server 2016 end of support (Jan 12, 2027), five-year cost example (server cheaper by about $14,000; what the cloud premium buys), when local still makes sense, safe migration steps.
- **Predictable Revenue** (`how-to-build-a-predictable-and-scalable-sales-model-…`): rewritten as a book review in our own words; roles figure, small-team lessons, pipeline calculation, what has changed (CASL, AI). Now under Book Review and Sales & Marketing.
- **Retired:** *Alignment of business needs* and *Organizational Performance System* into the goals and scorecards post (new section "Aligning work with what the business needs"); *Navigating change with digital technology* into the change management toolkit (AI section widened to digital technology projects).
- `v473b_inplace.py` anchors now tolerate heading ids added by the contents list.
- Insights now lists 146 articles; chip counts and date order re-checked. Source: `content/articles/v479_articles.py`.

## V4.78 — 2026-11-13
Third release of the V8 audit plan: 2023 digital and marketing posts rewritten in our own words as long-form guides, keeping their original publish dates.
- **Measuring content marketing:** five measurement levels, quarterly review example, monthly scorecard, improving pages that already rank, AI answers, attribution.
- **Choosing a CRM:** requirements checklist, 2026 price ranges, which option fits which business, payback example, data to migrate (CASL note), implementation, AI features.
- **Instagram and social media** (2025 social media post retired into it): where links work in 2026, a social media plan, content that earns clicks, landing pages, UTM measurement, sample month, clinic example.
- **Industrial IoT:** system figure, six uses, compressed-air worked example, examples by industry, costs, connectivity, security.
- **Warehouse automation:** five levels, mobile-robot payback example, distributor roadmap, leasing vs purchase, safety, measures.
- **Tesla case study** (2024 operations post retired into it): business model canvas, operations, 2025 results, what worked and what the decline shows, lessons for SMEs, build-your-own canvas.
- **AI in customer service:** uses by risk, Moffatt v. Air Canada (2024 BCCRT 149), guardrails, email worked example, service measures, tool choices.
- **AI and jobs in Canada:** WEF Future of Jobs 2025, Statistics Canada exposure estimates (figure) and March 2026 AI-use survey, sector table, employer plan, staff questions.
- Insights now lists 149 articles; chip counts and date order re-checked. Sources: `content/articles/v478_articles.py`, `content/articles/v478_extra.py`.

## V4.77 — 2026-11-13
Second release of the V8 audit plan: 2021–2023 process and manufacturing posts rewritten in our own words as long-form guides (about 1,000–1,300 words each plus tables), keeping their original publish dates.
- **How to implement process improvements** (Part 2 retired into Part 1): signs a process needs improving, method selection, project choice, roles, an eight-step project, tools by step, a quote-turnaround example, pitfalls.
- **Kaizen events:** types, team, charter, preparation checklist, five-day agenda (figure) and day-by-day plan, changeover and office examples, facilitator tips, 30-60-90 day check.
- **5S in service businesses:** each step in detail, service examples, an eight-week roll-out, digital 5S, a monthly audit with a worked score.
- **Theory of constraints:** line capacity chart, finding the constraint, five focusing steps in practice, value of an hour at the bottleneck, overtime decision, throughput accounting, TOC vs Lean vs Six Sigma, a service example.
- **Production planning and scheduling:** planning levels (figure), production strategies, load-versus-capacity check, forward and backward scheduling, three scheduling rules compared, set-up sequencing, tools, rush orders, measures.
- **MRP explained:** dependent demand, BOM levels, gross-to-net logic, a worked stool-and-legs netting example, lot-sizing comparison, capacity planning and MRP II, exception messages, implementation steps.
- **ERP vs MRP:** scope figure, comparison, day-to-day differences, five-year cost example ($93,000 vs $249,000), vendor questions, accounting link, data readiness, timelines.
- **Six Sigma tools:** roles and belts, DMAIC figure and deliverables, tools by phase, Pareto, fishbone, DPMO and Cp/Cpk worked examples, control charts, when not to use it.
- **Agile category removed:** it held one post (the PPM maturity article), which stays under Project Management; `insights/categories/agile.html` now redirects to Project Management.
- **Build fixes:** a rewritten post older than every other card is placed at the end of Insights, not the top; the date match no longer spans cards; `legacy_fixes.py` ignores the mobile contents box when comparing articles, so it stays stable after `seo_pass.py`; contents list threshold lowered to 1,000 words (66 articles).
- Insights now lists 151 articles; chip counts and date order re-checked. Sources: `content/articles/v477_articles.py`, `content/articles/v477_extra.py`.

## V4.76 — 2026-11-13
First release of the V8 audit plan: every 2021–2023 post is rewritten in our own words (no original wording kept).
- **Rewritten posts keep their original publish date.** New `content/articles/original_dates.json`; `add_article.apply_dates()` keeps that date as `datePublished` and shows the article JSON's date as "Updated" on the page and as `dateModified`. Insights cards are placed by date (`listing_page`), not at the top; `refresh_article.py` always re-places the card. Original dates restored on the 13 posts rewritten in V4.66–V4.74 (for example 50 KPIs: Apr 1, 2023; Technical SEO: Mar 29, 2023). `legacy_fixes.py` no longer edits JSON-built posts.
- **Seven merges rewritten at the old addresses** (`content/articles/v476_articles.py`): APIs for small businesses (3 posts retired into it; payback example; 1 figure), prompting AI models in 2026 (2 retired; reasoning models; 1 figure), the ten core values of process improvement (Part II retired; credits Boutros and Purdie), healthcare analytics and patient flow (CIHI June 2026 data; 1 figure), the marketing funnel with numbers (1 figure), scorecards and a meeting rhythm (1 figure), business process optimization (order example 6.8 h to 0.9 h; 1 figure).
- **Two posts retired into existing articles with a new section** (`content/articles/v476_inplace.py`): *Identifying Non-Value Added Activities* into the Lean post ("three-question test"); *Revolutionizing Business Operations with AI* into the 5-steps AI post ("where AI helps and the data it needs").
- Insights now lists 152 articles; chip counts and date order re-checked.

## V4.75 — 2026-11-13
- **Contents list on long Insights articles.** New `content/gen/article_toc.py`, run by `seo_pass.py` on every build. Posts with at least 5 main sections and 1,200 words get a Contents card at the top of the right sidebar (sticky on desktop, scrolls inside the card if long) and a collapsible "Contents" box at the top of the article below 1,000 px. Built from the `<h2>` headings (ids added where missing; an `<h2 data-toc-label>` can set the sidebar wording). 35 articles have one.
- **50 KPIs:** the in-text Contents section is removed; the sidebar keeps the KPI counts per section.
- **Change management toolkit:** the original numbered list stays as the introduction; the sidebar adds the comparison table, AI and data section and references.
- **Journal contents lists:** tighter line height and more space between entries, so a heading that wraps reads as one entry.
- Styles in `assets/css/styles.css` (`.a-toc`, `.a-toc-m`) and `assets/css/journal.css`.

## V4.74 — 2026-11-13
Second half of the high-priority rewrites from the older-posts audit (five posts rewritten at their old addresses, two upgraded in place, five retired).
- **Inventory software:** `post/top-10-inventory-management-software-a-comprehensive-comparison-guide` rewritten as *Inventory Management Software for Small Businesses in 2026: 10 Options Compared* (grouped by job: track, sell and ship, make, run the business; November 2026 list prices; TradeGecko removed; worked payback example of about 10 months; 1 figure). Retired into it: *Optimize Your Production Schedule with Katana MRP*.
- **Technical SEO:** `post/what-is-technical-seo-basics-and-10-best-practices` rewritten (crawl to index pipeline, ten practices with where to check each, INP replacing FID, mobile-first indexing, AI Overviews and Google-Extended; 1 figure). Retired into it: *The Ultimate Guide to SEO and Google Search*.
- **Cybersecurity:** `post/cybersecurity-for-small-businesses-tips-and-best-practices` rewritten around the Cyber Centre's 13 baseline controls, with a 90-day plan, CyberSecure Canada, CPCSC Level 1 (April 2026) and PIPEDA breach reporting (1 figure).
- **Process documentation:** `post/essentials-of-effective-process-documentation` rewritten (four documentation levels, six steps, AI drafting with review; swim lane figure of a quote-to-order process, also as a PNG download at `assets/downloads/Chmltech_Swim_Lane_Quote_to_Order.png`). Now also under Process Improvement.
- **50 KPIs:** `post/50-must-track-kpis-for-business-success-from-finance-to-product-development` rewritten with a formula and example for every KPI; corrected ROI (gain, not revenue), NPS (promoters minus detractors), DSO (days) and inventory turnover (COGS); duplicates removed; types of KPIs and a cascade figure added. Retired into it: *Do You Have the Right KPIs Set for Each Team Member?* and *Understanding 12 Types of Key Performance Indicators*.
- **Change management toolkit (in place):** broken contents links repaired, comparison table of the ten models, new section on change in AI and data projects (ADKAR, Kotter, Lewin, McKinsey Influence Model, Nudge theory), dated note. Retired into it: *5 Change Models Every AI & Data Leader Should Know*.
- **Building Effective Quality Management Systems (in place):** section linking the ISO 9001 series, dated note.
- **Leftover photo captions removed:** 18 captions without images in 9 older posts (`legacy_fixes.py`, new `orphan_captions`).
- Insights now lists 164 articles; chip counts re-checked. Sources: `content/articles/v473b_articles.py`, `content/articles/v473b_inplace.py`.

## V4.73 — 2026-11-13
First half of the high-priority rewrites from the older-posts audit (four posts rewritten at their old addresses, three retired).
- **ESG:** `post/esg-frameworks-and-standards` rewritten as *ESG Reporting Frameworks in 2026: A Guide for Canadian Small and Mid-Sized Businesses* (ISSB and TCFD consolidation, CSSB CSDS 1 and 2 and the paused CSA rule, OSFI B-15, EU CSRD Omnibus and the VSME value-chain cap, Competition Act green claims after Bill C-15; 1 figure). Retired into it: *ESG 2022: the transformation of the C-suite* and *What is ESG investing?* (opening and headings followed a syndicated personal-finance article).
- **ERP guide:** `post/the-ultimate-guide-to-choosing-the-right-erp-for-your-business` rewritten as *Choosing and Implementing an ERP for a Small or Mid-Sized Business* (process-first requirements, scripted demos, weighted scorecard, five-year cost example, pitfalls; 1 figure). Retired into it: *Navigating the challenges of ERP implementation*. Now also under Digital Technology.
- **Top 10 ERP:** `post/10-best-erp-systems-for-small-and-medium-sized-enterprises` rewritten with 2026 pricing models and published prices, grouped by company size after an SME-fit check (small: Business Central, SAP Business One, Odoo, MRPeasy, ERPNext; mid-sized: NetSuite, Acumatica, Epicor Kinetic, SYSPRO, DELMIAworks). Infor CloudSuite Industrial and Sage Intacct replaced; new section on Zoho One for very small businesses.
- **GA4:** `post/how-to-measure-your-website-s-performance-using-google-analytics-a-comprehensive-guide` rewritten for Google Analytics 4 (key events, engaged sessions, set-up checklist, six monthly reports, worked example; 1 figure). The V4.71 dated note is removed from `update_notes.py`.
- Insights now lists 169 articles; chip counts re-checked. Source: `content/articles/v473a_articles.py`.

## V4.72 — 2026-11-13
Second release from the older-posts audit: two clusters of overlapping posts merged into one main post each.
- **Operational efficiency:** `post/how-to-increase-operational-efficiency-for-small-business` rewritten as *Operational Efficiency for Small Businesses: A Practical Guide* (four measures, five-step improvement loop, eight wastes, worked order-to-ship example with payback; 2 figures, sources). Merged and retired to redirects: *7 Ways Operational Efficiency Can Help Reduce Costs*, *Boosting Business Success with Operations Efficiency*, *Improving Operational Efficiency: Technology, KPIs and Integration*.
- **AI agents:** `post/ai-agents-101-and-how-to-use-them-to-improve-efficiency` rewritten as *AI Agents for Small Businesses: What They Are, Where They Help and How to Start* (assistants vs workflows vs agents, uses by function, worked quote-request example, guardrails, 90-day plan; 2 figures; Statistics Canada 2026 adoption data; links to the agent journal papers). Merged and retired: *Maximizing Business Efficiency with AI Agents*, *Unlocking the Power of Agentic AI for Small Business*, *How AI Agents Are Revolutionizing Business*.
- Insights now lists 172 articles; chip counts re-checked. `legacy_fixes.py` re-run so "Read next" links and Related cards skip the retired addresses. Source: `content/articles/pillar_articles.py`.

## V4.71 — 2026-11-13
First release from the audit of the 115 Insights posts published before November 2026 (`Chmltech_Old_Posts_Audit_V1.xlsx`, kept outside the repo).
- **Visible errors fixed.**
  - *Top 10 Inventory Management Software:* removed the opening paragraph, which was the AI writing prompt left in by mistake ("In this post, you could list and compare…").
  - *Optimize Your Production Schedule with Katana MRP:* the product name was misspelled "Kanata" (title, heading, description, text and its cards). The address keeps `kanata-mrp` so links still work.
  - *Measure your website with Google Analytics:* dated note at the top (written for Universal Analytics, shut down July 2023; GA4 key events and engagement rate), linking the SEO vs GEO post.
- **Two posts retired to redirects:** *Case Study: Two pf the Keys to Walmart's Success* (106 words around a video lost in the Wix move) → the Tesla business model canvas post; *Five Ways that ESG Creates Value* (closely followed a 2019 McKinsey Quarterly article of the same title) → ESG Frameworks and Standards. Insights now lists 178 articles; chip counts re-checked.
- **Real headings on 52 older posts.** Paragraphs that held only bold text are now `<h2>` (or `<h3>` for labels ending in a colon); posts with `<h3>` but no `<h2>` had them promoted; ALL-CAPS headings set in normal capitals. 361 headings in all.
- **"Read next" links on 113 older posts:** a closing paragraph linking three related articles (TF-IDF similarity, same category first, skipping posts due to be merged) and the matching service page; the two book reviews with exams link their exam. The "Related articles" cards under each post now show the same three articles.
- New script `content/gen/legacy_fixes.py` (safe to re-run); `refresh_article.py --retire` now works when the target is a migrated post with no JSON; GA4 note added to `update_notes.py`.

## V4.70 — 2026-11-13
- **CAPEX/OPEX journal paper is Process Engineering only.** `post/engineering-capex-and-opex-estimation-for-process-plants` (Online Journal 104) drops Operational Efficiency; it keeps Chmltech Online Journal + Process Engineering. Card `data-cats` updated on all 23 pages that show it; the Operational Efficiency chip now reads 41. Persisted in `TOPIC` in `content/gen/journal_pages.py`.
- Decided with the owner: the other multi-category journal papers (Agentic AI in Manufacturing, Physical AI, Digital Twins, the two hydrogen papers) and the Canada 2026 articles (Budget 2026, SR&ED, Clean Hydrogen ITC) keep their extra categories, since they are cross-disciplinary rather than engineering how-to posts. No borderline inventory posts join the Inventory Management filter.
- All 19 chip counts re-checked against the cards (All 180).

## V4.69 — 2026-11-13
- **New Insights filter: Inventory Management (9)**, placed right after Operational Efficiency so readers reach the inventory posts in one click. Tagged posts: the six-part inventory series (ABC Inventory Analysis, ABC Analysis for Manufacturers, Setting Safety Stock, Safety Stock for Manufacturers, Reorder Point and EOQ, Sales and Operations Planning) plus Top 10 Inventory Management Software, Demystifying MRP and The Future of Warehousing. Added as an extra tag, so each card keeps its label and its other filters. The nine article pages link to the new filter in their category tags; `inventory-management` added to `CAT_NAMES` in `add_article.py` and `build_v3.py`, and to the cats in `inventory_articles.py`, `inventory2_articles.py` and the six inventory article JSONs.
- **Process Engineering is now the only category on engineering Insights posts.** The ten FEED, scale-up, PFD/P&ID and process safety posts no longer also appear under Operational Efficiency (47 → 42) or Project Management (10 → 5); Process Engineering stays at 26. The commissioning, sizing and relief posts (V4.68) were already Process Engineering only. Journal papers and the Canada 2026 tax and funding articles keep their existing categories. Cards, related-article cards, the ten article pages' category tags, the article JSONs and `feed_articles.py`, `process_eng_articles.py`, `safety_articles.py` updated so rebuilds keep the change.

## V4.68 — 2026-11-13
- **New Insights series: Commissioning (three articles)**, Process Engineering, on the FEED/scale-up example plant: `post/from-mechanical-completion-to-handover-the-commissioning-sequence` (sequence figure, systemization table), `post/the-pre-startup-safety-review-what-to-check-before-start-up` (PSSR scope from 29 CFR 1910.119(i); the seven E-101 HAZOP actions reviewed with a go/no-go decision), `post/first-run-to-steady-state-start-up-punch-list-and-performance-test` (start-up ramp figure, punch list categories, mass balance closure, yield guarantee with measurement uncertainty). Source: `content/articles/commissioning_articles.py`.
- **New Insights series: Equipment sizing (three articles)** on the feed section T-101 → P-101 → E-101: `post/sizing-a-pump-head-npsh-and-power` (head build-up to the 4.0 barg on the PFD, system curve figure, NPSH, motor), `post/sizing-a-heat-exchanger-duty-lmtd-and-area` (208 kW duty, LMTD 90.3 K, area and tube layout, temperature profile figure), `post/sizing-a-tank-holdup-levels-and-wall-thickness` (holdup, level settings figure, API 650 one-foot method). Source: `content/articles/sizing_articles.py`.
- **New article:** `post/pressure-relief-basics-what-a-psv-protects-against` (overpressure causes, accumulation limits figure, R-101 fire case per API 521, common mistakes). Same source file.
- **Inventory series extended to six parts:** `post/reorder-point-and-eoq-when-to-order-and-how-much` (EOQ for two Ridgeline materials, cost-curve figure, truckload discount test) and `post/sales-and-operations-planning-for-small-manufacturers` (monthly cycle, Ridgeline spring-peak capacity plan figure, measures). Source: `content/articles/inventory2_articles.py`. Parts 1–4 now read "Part n of 6"; Post 4's series list and "Next" line link to the new parts (`inventory_articles.py`).
- **Home page:** "Latest insights" shows Budget 2026, the EU AI Act paper and Commissioning Part 1; the button reads "All 180 articles".
- Insights now lists 180 articles.

## V4.67 — 2026-11-13
- **Five new Chmltech Online Journal papers, Volume 105, Issues 7–11** (published November 13, 2026; Division of Artificial Intelligence and Machine Learning). Each has a cover, a PDF download (`assets/journal/pdf/chmltech-journal-vol105-issue7.pdf` to `issue11.pdf`, printed from the page with the running footer), an Insights card and a sitemap entry:
  - 105(7) *Levels of Autonomy and Human-in-the-Loop Design for AI Agents* (`post/levels-of-autonomy-and-human-in-the-loop-design-for-ai-agents`): 3 figures, 3 tables, 3 equations, 16 references.
  - 105(8) *The Economics of Agentic AI: Cost per Task, Total Cost of Ownership and Payback* (`post/the-economics-of-agentic-ai-cost-per-task-total-cost-and-payback`): 2 figures, 2 tables, 4 equations, 14 references. Filed under Artificial Intelligence and Strategy.
  - 105(9) *Agentic AI in Manufacturing Operations: Use Cases, Architecture and Safety Boundaries* (`post/agentic-ai-in-manufacturing-operations-use-cases-architecture-and-safety-boundaries`): 3 figures, 3 tables, 2 equations, 16 references. Filed under Artificial Intelligence, Process Engineering and Operational Efficiency.
  - 105(10) *Evaluating AI Agents: Why Public Benchmarks Mislead and How to Build Your Own Evaluation* (`post/evaluating-ai-agents-why-benchmarks-mislead-and-how-to-build-your-own-evaluation`): 2 figures, 2 tables, 3 equations, 16 references.
  - 105(11) *The EU AI Act for Canadian Businesses: Scope, Obligations After the Digital Omnibus and a Practical Compliance Path* (`post/the-eu-ai-act-for-canadian-businesses-scope-obligations-and-a-compliance-path`): 2 figures, 3 tables, 1 equation, 15 references. Filed under Artificial Intelligence and Strategy.
  - Sources: `content/journal/agentic/paper_v105_i7.py` to `paper_v105_i11.py`, built and checked by `content/journal/agentic/build_batch2.py`; figures by `content/journal/figure-scripts/agentic2.py`. `jmark.py` gains a `CALLOUT` block (the journal's key-point box; at most three per paper).
- **New Insights article (ISO):** `post/iso-iec-42001-alongside-iso-9001-adding-ai-governance`, *ISO/IEC 42001 Alongside ISO 9001: Adding AI Governance to the Quality System You Already Have* (clause-by-clause comparison, the nine Annex A objectives, EU AI Act status, a 26-week plan as a figure). Source: `content/articles/iso42001_article.py`.
- Insights now lists 171 articles.

## V4.66 — 2026-11-13
- **Older articles fixed or merged (SEO).**
  - `post/boost-your-business-with-cdap-funding-support-for-digital-adoption` rewritten at the same address as *After CDAP: Where Canadian Businesses Find Digital and AI Funding in 2026* (CDAP closed to new applicants on February 19, 2024). Covers LIFT, the Regional AI Initiative, NRC IRAP, SR&ED, Scale AI, Ontario DMAP, Quebec ESSOR and Mitacs, with a "where to start" figure and a LIFT vs RAII table; links to the funding finder. This also covers the proposed "AI funding map" post, so the two do not compete in search.
  - The two SEO vs GEO posts are merged. `post/the-key-differences-between-seo-and-geo-for-enhancing-your-online-presence` is rewritten as *SEO vs GEO: How to Be Found in Google and in AI Answers* (Google's 2025–2026 guidance on AI features, the KDD 2024 GEO paper, an eight-step checklist). `post/understanding-the-differences-between-seo-and-geo-strategies-for-online-success` (which used GEO to mean local search) is now a redirect to it: card removed, counts lowered, sitemap entry removed, links on other pages pointed to the new address.
  - Dated notes at the top of `post/everything-you-need-to-know-about-iso-9001-2015-quality-management-system` (ISO 9001:2026 published; links to the 2026 posts) and the two 2025 posts on tariffs and the global economy (links to the Budget 2026 post).
  - The LIFT article's related-reading link to the CDAP post uses its new title.
- **Three new Insights articles (timely Canadian topics):**
  - `post/canada-budget-2026-what-manufacturers-and-process-plants-should-know` (Strategy, Process Engineering): Productivity Mega Deduction, wider SR&ED, Clean Technology and Clean Electricity ITCs to 2040, Canada Growth Incentive, small business rollover; timeline figure and a deduction-timing chart.
  - `post/sred-for-engineering-and-software-projects-what-changed-in-2026` (Process Engineering, Digital Technology): what changed in 2026, the five questions (figure), engineering and software examples, a worked claim, pre-claim approval.
  - `post/clean-hydrogen-itc-explained-for-plant-owners` (Process Engineering, ESG): carbon intensity tiers and cliffs (figure), the 2034 cut-off (figure), validation and verification.
  - Insights now lists 165 articles.
- **New tools:** `content/gen/refresh_article.py` (rewrite an article at its old address and refresh its cards, or retire one into a redirect) and `content/gen/update_notes.py` (dated notes at the top of older articles). Sources: `content/articles/refresh_articles.py`, `content/articles/canada_2026_articles.py`.

## V4.65 — 2026-11-13
- **Fix: browsers kept old stylesheets after a release.** Pages linked `styles.css`, `main.js` and the other stylesheets and scripts without a version, so returning visitors kept their cached copy; after V4.64 the new card label showed as plain text until the cache expired. Every link to `assets/css/*.css` and `assets/js/*.js` now carries `?v=` plus the first 8 characters of the file's MD5 hash, so the link changes only when the file does. New `content/gen/assetver.py`; `seo_pass.py` stamps all pages as its last step (234 pages). Generators that read an existing page as a template (`add_article.py`, `add_journal_paper.py`, `grants_page.py`, `industry_pages.py`, `llm_page.py`, `projects_page.py`, `service_pages.py`, `journal_pages.py`) remove the versions first so their text replacements still match. The hand-set `oee.css?v=4.45` is replaced by the hash.
- Card label style confirmed as V4.64 (small, uppercase, brand blue).

## V4.64 — 2026-11-13
- **Article cards: one subject label instead of category chips.** Cards on the home page, Insights, the journal listing and the related-article lists on post pages showed every category as a pill chip (up to three stacked), which competed with the title, repeated "Chmltech Online Journal" already shown on the cover and meta line, and started titles at different heights across a row. Each card now shows one small uppercase label with its subject (the first category that is not the journal category), above the series line where there is one. 715 cards in 185 pages updated; `add_article.py` and `build_v3.py` generate the new label. New `.article .cat-label` style in `assets/css/styles.css`. Category filters (`data-cats`) and the full category list on each article page are unchanged.

## V4.63 — 2026-11-13
- **Fix: breadcrumb links on four journal papers.** On Vol. 104(7) and Vol. 105(4)–(6), Home / Insights / Chmltech Online Journal pointed to `post/index.html` and `post/insights.html`, which gave "We could not find that page". `content/gen/add_journal_paper.py` now makes page links in the body relative to `post/`; the four pages are rebuilt. The other journal papers were built by the full pipeline and were not affected.
- **Covers: one motif per subject family.** All 54 generated covers (17 journal papers, 37 Insights articles) are redrawn so that each subject has one recognisable picture: artificial intelligence = circuit traces; process engineering and ESG = process flow sketch; operational efficiency, process improvement, lean and six sigma = performance gauge; ISO, change and project management = target ring with check; digital technology and ERP = node network; strategy, marketing, case studies and book reviews = growth bars. The motif follows an article's first category; journal papers follow their subject category.
  - Journal covers now show the paper's own title (14 older ones showed "Chmltech Online Journal, Volume N, Issue M") and a footer naming the volume and issue.
  - Long titles shrink to fit above the footer (some overlapped it).
  - New `content/gen/covers.py` draws every cover; `add_article.py` and `add_journal_paper.py` use it, so new articles and papers get their family's motif automatically. `content/gen/redraw_covers.py` redraws them all. The cover font (Space Grotesk, SIL Open Font License) is now in `content/gen/fonts/`.
  - Photo cards (109 older articles) are unchanged.

## V4.62 — 2026-11-13
- **Fix: citation links in journal papers now land on the right reference.** Clicking a citation such as [6] scrolled reference 6 to the very top of the window, where the sticky site header covered it, so the first visible entry was the next one (7). In-page targets in journal papers (references, sections, figures, tables and equations) now stop 128 px below the top of the window (`assets/css/journal.css`). Applies to all Chmltech Online Journal papers; tested by clicking references 1, 6 and 12 on two papers at desktop and phone widths.

## V4.61 — 2026-11-12
- **Three new Chmltech Online Journal papers on agentic AI, Volume 105, Issues 4–6** (published November 12, 2026; Division of Artificial Intelligence and Machine Learning):
  - 105(4) *Agent Interoperability Standards: The Model Context Protocol, Agent-to-Agent Protocols and Integration with ERP, CRM and Plant Systems* (`post/agent-interoperability-standards-mcp-a2a-erp-crm-plant-systems`): 2 figures, 5 tables, 2 equations, 14 references. Filed under Artificial Intelligence and Digital Technology.
  - 105(5) *Agent Security and Identity: Prompt Injection, Least-Privilege Tool Access, Agent Credentials and Audit Trails* (`post/agent-security-and-identity-prompt-injection-least-privilege-credentials-audit`): 2 figures, 4 tables, 2 equations, 17 references. Filed under Artificial Intelligence.
  - 105(6) *Agent Readiness for Small and Mid-Sized Firms: Data Foundations, Process Documentation and Staged Adoption* (`post/agent-readiness-for-small-and-mid-sized-firms-data-process-staged-adoption`): 3 figures (including a dot chart of the Statistics Canada capability gap), 4 tables, 2 equations, 12 references. Filed under Artificial Intelligence and Digital Technology.
  - Each has a cover, a PDF download (`assets/journal/pdf/chmltech-journal-vol105-issue4.pdf` to `issue6.pdf`), an Insights card and a sitemap entry. Insights now lists 163 articles.
  - Text written from the reviewed drafts; the editor's notes were removed, figures and equations renumbered in reading order, citations renumbered in order of first use, and a few paragraphs added to reach the journal's 3,000-word minimum (105(4) §6.3; 105(5) §3.5 and §5.4; 105(6) §3.4, §5.3 and §6.5). The JSON tool definition in 105(4) is shown as Table 2, since the journal format has no code blocks.
- **Home page:** "Latest insights" now shows the three agentic AI papers in reading order; the button reads "All 163 articles".
- **New source files:** `content/journal/agentic/` (the three papers as text, a small converter `jmark.py`, and `build.py`, which writes and checks the JSON) and `content/journal/figure-scripts/agentic.py` (the seven figures).
- **Fix:** `content/journal/figure-scripts/style.py` now writes figures to `content/journal/figures/` (it pointed at a folder that no longer exists in this layout).

## V4.60 — 2026-11-12
- **Owner opt-out for analytics:** opening any page with `?notrack=on` turns Microsoft Clarity off for that browser (a confirmation pops up); `?notrack=off` turns it back on. Saved in the browser, so it keeps working when the IP address changes. Built into the Clarity snippet in `seo_pass.py`; tested (loads normally, stops after opt-out, resumes after opt-in).

## V4.60 — 2026-11-12
- **New Insights series: Process safety (three articles)**, in the Process Engineering category with the series label. Insights now lists 160 articles, with 15 under Process Engineering.
  - `post/what-happens-if-the-cooling-fails-runaway-reactions`: adiabatic temperature rise, accumulation, MTSR and the five criticality classes, worked on the 10,000 L reactor from the scale-up series, with a calculator.
  - `post/a-worked-hazop-the-feed-heater-node-by-node`: a HAZOP of the feed heater E-101 with two nodes, worksheets and seven actions, and the P&ID before and after the study.
  - `post/management-of-change-for-small-plants`: what needs MOC, two worked examples (a faster addition and a lower-boiling solvent), a review scaled to risk and a one-page MOC form.
- **New drawings** in `assets/media/pfd-pid/`: `feed-heater-hazop-nodes.svg` (the Rev B P&ID with the two HAZOP nodes) and `feed-heater-pid-revc.svg` (Rev C, with the HAZOP safeguards marked by revision triangles).
- New calculator script `assets/js/runaway.js`. New source file `content/articles/safety_articles.py` writes the three article files.
- Home page: "Latest insights" shows the three process safety articles in reading order; the button reads "All 160 articles".

## V4.59 — 2026-11-12
- **Search keywords on the 31 main pages** (home, Solutions, Industries, the 12 solution and 8 industry pages, About, Training, Courses, Insights, AI Models, Contact, Book, Projects), from the new table `content/gen/seo_keywords.py`, applied by `seo_pass.py`.
  - **Titles** name the service, who it's for and the place, in the words buyers search with ("consulting/consultant", "small businesses", "Vancouver, BC"). Example: "Process Mapping Consultant | Vancouver, BC | Chmltech".
  - **Main headings (H1)** now carry the search phrase, for example "Business process mapping services". The previous heading (the slogan) stays as the line just below it, in a new `.hero-slogan` style; on Training, Courses and Book, where it would repeat the new heading, it is replaced or dropped.
  - **Meta descriptions** rewritten for 26 pages: search phrase first, under 160 characters, ending with what the visitor gets.
  - **Home page:** eyebrow now reads "Vancouver, BC · Serving businesses across Canada"; title "AI & Operations Consulting in Vancouver, BC | Chmltech".
- Checked at 1280px and 390px wide: headings wrap cleanly and nothing overlaps.

## V4.58 — 2026-11-12
- **Analytics: Microsoft Clarity** (project `zcd5uqw2cz`) on all 227 indexable pages, added by `seo_pass.py` (`CLARITY_ID`). Not added to redirect stubs, the 404 page or the embedded exam apps, so visits aren't counted twice.
- **Privacy notice** updated (dated November 12, 2026): names Microsoft Clarity as a service provider, what it measures and that it hides form input; notes Clarity cookies and how to block them; the old "no analytics tracking" line now reads "no advertising or advertising tracking".
- Bing Webmaster Tools verified by DNS CNAME at IONOS (the meta tag from V4.57 stays as a backup).

## V4.57 — 2026-11-12
- **Bing Webmaster Tools verification:** `msvalidate.01` meta tag added to the home page. Keep it, or Bing loses verification.

## V4.56 — 2026-11-12
- **SEO pass across the site** (new script `content/gen/seo_pass.py`; run it after every build).
  - **Canonical URLs** now use the clean address without `.html` (226 pages), matching the sitemap and the old Wix links. Before, the canonical and the sitemap disagreed on every page. `og:url` added to match.
  - **Titles:** 156 article and page titles over 60 characters drop the " | Chmltech Ltd." suffix, so the subject shows in full in search results (the site name comes from the new WebSite data instead). Home page title is now "AI & Operations Consulting for Canadian SMEs | Chmltech Ltd.".
  - **Descriptions:** 58 meta descriptions over 160 characters cut at the last full sentence or word that fits.
  - **Structured data (JSON-LD) on every indexable page:** WebSite and ProfessionalService (Vancouver, serving Canada) with the founder on the home page; AboutPage and Person (with LinkedIn) on About; ContactPage and FAQPage on Contact; Service on the 12 solution and 8 industry pages; Course on the 12 free courses; Quiz on the practice exams; CollectionPage on Insights, Training and Courses; BreadcrumbList below the home page. The 157 article schemas gain image, dateModified, an author link to About and the publisher logo.
  - **Social sharing:** articles are `og:type` article with published and modified times; `twitter:card` added to 70 pages; `og:locale` en_CA.
  - **Article cover images:** alt text is the article title and `fetchpriority="high"` (109 articles), for image search and faster first paint.
  - **Exam apps** (`exams/*.html`, shown inside the exam pages): `noindex, indexifembedded` and a canonical to the page that embeds them, so the full page ranks rather than the bare app.
  - **sitemap.xml** rebuilt from the files: 227 indexable pages, clean URLs, `lastmod` (article dates for articles) and priorities; redirect stubs excluded; `leadership-operating-system` added.
  - **New `llms.txt`:** a plain-text guide to the site's pages and articles for AI search tools.

## V4.55 — 2026-11-12
- **AnythingLLM article, Figure 2:** the dashed green "same database" line now joins the midpoint of the arrowhead's flat top, with a short solid stem, instead of running into the side of the triangle.

## V4.54 — 2026-11-12
- **New Insights article:** *Your Own Private AI Assistant: Building a Local LLM with AnythingLLM and Ollama* (`post/private-ai-assistant-on-your-own-pc-anythingllm-and-ollama.html`). Setup, AI providers, embedding model and max chunk length, vector database, text splitting, workspace retrieval settings, agent skills, accuracy testing and security. 10 inline SVG figures and 11 tables. Filed under Artificial Intelligence and Digital Technology. Insights now lists 157 articles.
- Source `content/articles/anythingllm_article.py` writes the article JSON; page built with `content/gen/add_article.py`.

## V4.53 — 2026-11-12
- **New Chmltech Online Journal paper, Volume 104, Issue 7:** *Score Versus Cost Per Task: Measuring the Returns to Reasoning Effort in Frontier Language Models* (`post/score-versus-cost-per-task-returns-to-reasoning-effort-in-frontier-language-models.html`).
  - Compares benchmark score with measured cost per task at each reasoning-effort setting, using the Vals AI effort study, Cognition's FrontierCode 2.0, ARC-AGI-2 and the Artificial Analysis Intelligence Index, with list prices and Arena as context. Data as of November 11, 2026.
  - 8 figures, 8 tables, 4 equations and 30 references, plus a PDF download (`assets/journal/pdf/chmltech-journal-vol104-issue7.pdf`).
  - Data collected by four research agents and checked by two independent red-team agents (3,573 fields re-verified against the sources; 3 price-data errors and 1 reference title corrected). A separate verifier then checked every number and citation in the paper against the data; its 10 corrections and 14 minor fixes are applied (among them the Epoch AI price-decline range, the ARC-AGI-2 citation, FrontierCode model and step counts, Arena's intervals, and the conditional wording of the Gemini 4 Carbon price change).
  - Fable 5.2 FrontierCode costs use the system-card values; Cognition's data file is 1.25 times higher at every setting, and both series are shown.
  - Filed under Chmltech Online Journal and Artificial Intelligence. Insights now lists 156 articles.
- **Source files:** paper `content/journal/<slug>.json`, built by `content/journal/figure-scripts/build_llmcost_paper.py`; figures `figure-scripts/llmcost.py`; data and the full dataset workbook `figure-scripts/data/llmcost/`.
- **New script `content/gen/add_journal_paper.py`:** publishes one journal paper (page, Insights card and counts, sitemap) without a full rebuild, using `journal_pages.py`. The cover and PDF are made separately.

## V4.52 — 2026-11-12
- **LLM leaderboard: tables no longer cut off on the right.** The leaderboard table was up to 280px wider than its card, so the Released column was clipped. Now it fits at every width:
  - Column headings and price lines wrap. The table has no fixed minimum width.
  - From 901 to 1180px wide, where the filter sidebar leaves little room, Context and Released are hidden (as on phones) and model details stack in one column.
  - On phones, cells are tighter and long names can break.
- Checked at 390, 768, 1000, 1100, 1280 and 1440px on five benchmarks, in both views, with model details open: no table overflows.

## V4.51 — 2026-11-12
- **Menu order:** "AI Models" moved between Courses and Funding on every page, grouping it with the free resources (Training, Insights, Courses). The build script's menu list is updated to match.

## V4.50 — 2026-11-12
- **New page: LLM leaderboard** (`llm-leaderboard.html`, "AI Models" in the menu). A searchable database of 50 current large language models from 22 developers, as of November 12, 2026.
  - **Best by agent type:** nine cards rank the strongest models for coding agents, web and app builders, browser use, research, long-running agents, business work, documents and data, everyday chat, and hard reasoning, each on the independent benchmark closest to that job.
  - **Model explorer:** search and filter by model type, access (API or open weights), capability, developer, price and context window, then rank by any of 19 benchmarks. Each row opens the model's specifications, list price and every result with a link to its source.
  - **Score vs cost:** a Pareto-frontier chart against blended price per million tokens or, where the benchmark publishes it, cost per task (each reasoning-effort setting plotted separately), with the frontier listed in a table.
  - Methodology, benchmark glossary and disclaimer on the page.
- **Data:** 473 benchmark results from Arena, Artificial Analysis, Epoch AI, Vals AI, LiveBench, Terminal-Bench, ARC Prize, Andon Labs (Vending-Bench) and Vectara, plus developer price lists. Collected by four research agents, then checked by two independent red-team agents.
  - The red team re-checked all stored results and prices against the sources. No values were mis-copied. Fixed before publication: missed Terminal-Bench rows (Opus 5.5, Sonnet 5.5), the Muse Code-only "Muse Wonder Full" and the Mistral Large 4 preview kept apart from the API models, earlier DeepSeek snapshots excluded, full Arena boards instead of the top 60, Granite 4.2 8B and Hy4 prices corrected, introductory and peak prices flagged, derived costs labelled, confidence intervals and a pre-launch flag shown, and benchmark descriptions limited to what the sources state.
- **Menu:** "AI Models" added after Funding on every page. Menu labels no longer wrap at narrow desktop widths.
- `sitemap.xml` lists the new page.

## V4.49 — 2026-11-11
- **Process Engineering articles: short table entries stay on one line.** In the PFD and P&ID article, "T, temperature" and the other tag letters no longer break across two lines, and the columns are wider to suit. The same rule was applied to short row labels, short headings and calculations in the scale-up and FEED articles.
- The rule is a `nowrap` helper in `content/articles/feed_articles.py`, set per table. Every table still fits the text column.

## V4.48 — 2026-11-11
- **Four new Process Engineering articles.** Insights now lists 155 articles, with 12 under Process Engineering.
  - **Scale-up series (three parts)**, shown with the series label:
    - `post/scale-up-what-changes-from-lab-to-pilot-to-commercial`: why cooling capacity per cubic metre falls with size, a worked example at 1 L, 100 L and 10,000 L, and a slider calculator with a live chart.
    - `post/what-a-pilot-plant-is-for`: the questions a pilot plant must answer, how large to build it, and the data to collect before shutting it down.
    - `post/from-pilot-data-to-a-mass-and-energy-balance`: a 100 kg pilot batch scaled to a 5,000 t/y plant, with mass balance, energy balance and variable cost per kilogram.
  - `post/how-to-read-a-pfd-and-a-pid`: one heater read on both drawings, covering equipment tags, the stream table, instrument symbols and tags, a control loop, line numbers and review questions.
- **Example drawings:** a PFD of a feed heating section and a P&ID of its heater (Rev B), in `assets/media/pfd-pid/`. Each opens full size when selected.
- New calculator script `assets/js/scaleup.js`. New source file `content/articles/process_eng_articles.py` writes the four article files.
- FEED Part 3 now links to the PFD and P&ID article.
- Home page: "Latest insights" shows the three scale-up articles in reading order; the button reads "All 155 articles".

## V4.47 — 2026-11-11
- **Series articles now show their place in the series**, such as "FEED series · Part 1 of 3", so readers know where to start.
  - On cards: the label sits above the title on the Insights page, the home page and in related articles.
  - On the article page: the label sits above the headline. It replaces the italic "Part 1 of 3 in the … series" line that opened the article text.
  - Covers the ten series articles: FEED (3), OEE (3) and Inventory (4). Titles and web addresses are unchanged.
- An article joins a series through a `series` field (name, part, of) in its `content/articles/<slug>.json`. `content/gen/add_article.py` writes the label on the article page and on new cards; the new `content/gen/series_labels.py` refreshes the label on existing cards across the site.

## V4.46 — 2026-11-11
- **FEED articles: every figure now fills the full width of the text column**, so figures line up with the tables and paragraphs. Each drawing is cropped to its content and scales with the column. The blank margins at the left and right of the seven figures are gone.

## V4.45 — 2026-11-11
- **FEED and OEE articles: every table now fills the full width of the text column.** Narrow tables, such as the estimate classes table, used to stop short and leave a blank gap on the right. They now line up with the paragraphs and figures. Wide tables still scroll sideways on small screens.
- The rule is in `assets/css/oee.css`; the six articles load it as `oee.css?v=4.45` so returning visitors get it without a manual refresh.

## V4.44 — 2026-11-11
- **FEED series: the example plant's capacity is now 50,000 t/y (was 5,000 t/y)**, to suit the $100M cost.
  - Post 2: the worked example, Figure 1 and Table 2 now use a design rate of 6,250 kg/h at 8,000 h/y (7,143, 8,333 and 12,500 kg/h at the shorter schedules). The percentage changes in rate and equipment cost are unchanged.
  - Post 2, design basis summary: capacity and design rate updated; feedstock now arrives by rail car and tank truck, and product ships in bulk as well as in 1,000 kg totes.

## V4.43 — 2026-11-11
- **FEED series: the worked example is now a $100M plant (was $20M).** All derived figures were scaled to match across the three articles.
  - Post 1: estimate ranges by class ($50M to $200M at Class 5, down to $90M to $115M at Class 1), Figure 2, and front-end spend ($2.75M to $4.5M before approval). The small-project example is now $5M (was $2M).
  - Post 3: the estimate build-up (equipment $30M of $100M) in Figure 2 and Table 3. Typical sheet counts raised to 10 to 20 PFDs and 80 to 150 P&IDs for a plant of this size.
- Percentages, accuracy ranges, plant capacity (5,000 t/y) and the design basis example are unchanged.

## V4.42 — 2026-11-11
- **Home page: the "Latest insights" section now shows the three FEED articles**, in reading order, in place of the Physical AI papers.
- The section heading is now "From Chmltech Insights" (was "From the Chmltech journal"), since the articles shown are not journal papers. The button reads "All 151 articles" (was 140).

## V4.41 — 2026-11-11
- **New Insights series: FEED (three articles), the first written for the Process Engineering category.** Insights now lists 151 articles, with 8 under Process Engineering.
  - `post/from-concept-to-construction-five-stages-of-a-process-plant-project`: the five project stages and gates, estimate accuracy by AACE class on a $20M example, and typical front-end spend.
  - `post/the-design-basis-ten-decisions-to-fix-before-engineering-starts`: the ten decisions in a design basis, a worked example of operating hours against design rate and equipment cost, and what a late change affects.
  - `post/what-a-feed-package-contains-and-what-each-document-decides`: the FEED deliverables and what each decides, PFD and P&ID compared, the build-up of a Class 3 estimate, and eight review questions.
- Each article has tables and inline SVG figures (seven figures in all) and links to the other two and to the CAPEX and OPEX journal paper. Links at the foot follow reading order.
- The articles are filed under Process Engineering and Project Management and reuse `assets/css/oee.css` for table and layout styles.
- New source file `content/articles/feed_articles.py` writes the three article files; the pages are built with `content/gen/add_article.py`.

## V4.40 — 2026-11-11
- **Insights: new Process Engineering category.** It has its own filter chip and the address `insights.html#cat=process-engineering` (`insights/categories/process-engineering` redirects to it).
- Five journal papers are now listed under it, in addition to their existing categories: CAPEX and OPEX Estimation for Process Plants, Hydrogen Electrolysis Plants, Solid-State Hydrogen Absorption, Digital Twins in Chemical Process Plants, and Physical AI in Process Plants and Factories.
- The first four show "Process Engineering" as their subject tag on cards across the site. The Physical AI paper keeps its "Artificial Intelligence" tag.
- `process-engineering` added to the category lists in `content/gen/add_article.py`, `build_v3.py` and `journal_pages.py`, so new articles can use it.

## V4.39 — 2026-11-11
- **Projects page: the Plant review card now lists seven scope items, the same number as the FEED card.** The three new items spell out work already in the review: improvement options compared by cost, benefit and payback; a review of safeguards with actions for each hazard; and a list of drawing discrepancies with the corrections needed. Two existing items were made more specific.
- The two engineering cards are now the same height, and the "Related" links sit at the bottom of each card.

## V4.38 — 2026-11-11
- **Projects page: track record revised** against the full list of past projects (372 project folders, 343 completed).
  - The key figures are now 313 completed plans, 340+ completed projects in total, 15 sectors and 6 provinces. The "2022–2025 delivery period" figure was removed.
  - **Plans by sector:** Food & Beverage Manufacturing (8 plans) is now counted under Manufacturing, which rises from 27 to 35. "Other" is now 5 sectors and 37 plans.
  - **"Plans by year" chart removed.** Most plans were delivered in 2023 and 2024, so the chart read as a decline.
  - **"Plans by province" chart replaced with a list of the six provinces, without counts.** The location is known for fewer than half of the plans, so the counts were not reliable.
  - **New card, "Beyond digital adoption":** 29 more completed advisory projects in sales and marketing, leadership and strategic planning. Leadership and Strategic planning link to their solution pages.
- `content/dap_stats.json` now holds only the figures the page shows. `content/gen/projects_page.py` matches the published page.

## V4.37 — 2026-11-11
- **New page: About (`about.html`).** It introduces Chmltech and its CEO and Principal Consultant, Quak Foo Lee:
  - a portrait, a fact list (title, education, credentials, languages, location) and a short biography;
  - four key figures: founded 2008, 300+ Digital Adoption Plans, 1,000+ days without a safety incident at a pilot plant he managed, five publications and one patent;
  - a career timeline of seven entries from 2000 to today. Past employers are described by sector, not by name; only the University of British Columbia is named;
  - education, certifications, publications and the patent;
  - three areas of work and how we work, then the standard call to action.
- **Portrait:** `assets/img/quak-foo-lee.jpg` (864×1080) and `assets/img/quak-foo-lee-432.jpg` for small screens. The background of the original photo was replaced with a defocused brick wall, the colours were warmed and the shirt was darkened.
- **"About" added to the main menu** (before Contact) on all 218 pages that have the menu, and "About Chmltech" added to the footer. The address is in the sitemap.
- **Menu fit:** with nine links, the "Book Online" button wrapped onto two lines on screens between 981 and about 1060 pixels wide. The button now stays on one line, and the menu spacing is slightly tighter between 981 and 1120 pixels (`assets/css/styles.css`).
- New source file `content/gen/about_page.py` writes the page. It copies the header from `contact.html` and the call to action and footer from `ai-operating-system.html`, so run it again after any change to the menu or footer. `content/gen/build_v3.py` now includes About in the menu, footer and sitemap.

## V4.36 — 2026-11-11
- **OEE articles: the links at the foot of each article now follow reading order.** Links back to earlier articles sit on the left and the link to the next article sits on the right.
  - Article 1: "Next: Post 2" moved from the left to the right.
  - Article 3 (the last): "Back to Post 1" was on the right, where a reader expects "next". Both links back now sit together on the left.
- The articles load `oee.css?v=4.36`, so returning visitors get the new layout without a manual refresh.

## V4.35 — 2026-11-11
- **New Insights series: Overall Equipment Effectiveness (three articles).** Insights now lists 148 articles.
  - `post/what-oee-really-measures`: the three OEE factors, the six big losses and a worked example of one day on a packaging line (OEE 73.4%).
  - `post/what-oee-losses-cost`: the same losses in dollars on a $3.0M line, ranked two ways (share of the total loss, and the gain from fixing one factor alone), and what one OEE point is worth.
  - `post/oee-project-payback`: the business case for a $1M project, with payback (3.6 years), ten-year net present value and cash flow after loan payments, plus a table testing margin and OEE gain.
- **Each article has a slider calculator and a live chart** (hours cascade, revenue waterfall, cumulative cash). They run in the visitor's browser with no libraries. Without JavaScript, the tables still show the worked example and a short note explains what is missing.
- Every mention of another article in the series links to it, and each article links to the next. Filed under Operational Efficiency and Process Improvement.
- The example line, its revenue and the project are illustrative, and each article says so. Extra revenue is counted at a 50% contribution margin, not in full.
- New files: `assets/css/oee.css`, `assets/js/oee.js` and the three source files in `content/articles/`, built with `content/gen/add_article.py`.

## V4.34 — 2026-11-11
- **Inventory articles: short table labels stay on one line.** Labels such as "3. Desirable", "Raw material" and "Reorder when 2 remain" no longer break across two lines. The rule covers every table in the four articles: cells of up to 22 characters, and row labels of up to 30 characters in tables with four columns or fewer.
- The three widest tables (the two ranked item lists and the five-item results table) use slightly smaller type and tighter cells so everything fits the page width without sideways scrolling on a desktop screen. On narrow screens they scroll sideways, as before.
- "Post 1" to "Post 4" links no longer split between the word and the number.
- New file `assets/css/article-tables.css`, linked from the four articles.

## V4.33 — 2026-11-11
- **Inventory articles: quantities stay on one line in tables.** A figure and its unit, such as "180,000 kg", no longer breaks across two lines. The same applies to money, percentages and other numeric cells in the four articles.

## V4.32 — 2026-11-11
- **Fixed: the template download box and form could appear unstyled.** A browser that had visited the site before V4.31 kept its saved copy of `styles.css`, which lacked the new form styles: the box text ran together and the form filled the screen with a full-width close button.
- The styles now live in their own file, `assets/css/download.css`, linked from the four inventory articles, so they load whatever copy of `styles.css` the browser holds. They are removed from `styles.css`.

## V4.31 — 2026-11-11
- **The inventory template now downloads through a short form**, like the journal PDFs. The four inventory articles show a "Free Excel template" box; its button asks for name, work email, company (optional) and an updates checkbox, then starts the download.
  - Leads arrive by email with the subject "Inventory template download — Name".
  - Details are remembered in the visitor's own browser, shared with the journal form, so a returning reader downloads in one click. Nothing is stored in the page, and other visitors see empty fields.
  - If the form service can't be reached, the download still starts. Without JavaScript, the button is a plain download link.
- New file `assets/js/download.js`. The form's styles moved into `assets/css/styles.css` so article pages can use them.
- `robots.txt` now excludes `/assets/downloads/` from search engines, as it does the journal PDFs.
- Privacy notice updated to cover template downloads as well as journal downloads.

## V4.30 — 2026-11-11
- **New Insights series: inventory control (four articles).** Insights now lists 145 articles.
  - `post/abc-inventory-analysis`: ABC analysis explained, with a 20-item distributor example and a Pareto chart.
  - `post/setting-safety-stock`: three safety stock methods, reorder points and service levels by ABC class, using three items from the first article.
  - `post/abc-analysis-for-manufacturers`: adds a criticality rating to ABC for raw materials, packaging and spare parts, with a 20-item manufacturer example.
  - `post/safety-stock-for-manufacturers`: safety stock for raw materials (lead time driven) and for spare parts (Poisson method).
- Every mention of another article in the series links to it, and each article links to the next. Filed under Operational Efficiency and Process Improvement.
- **Free Excel template:** `assets/downloads/Chmltech_Inventory_ABC_SafetyStock_Template.xlsx` (workbook V3), linked from all four articles. It holds both worked examples, an ABC classifier, a safety stock calculator and a spare parts calculator. Its figures match the articles.
- The example companies (Northshore Supply and Ridgeline Coatings) are fictional, and each chart caption says the data is illustrative.
- New source file `content/articles/inventory_articles.py`: it computes every table, chart and figure from the example data and writes the four article JSON files, which `content/gen/add_article.py` then builds.

## V4.29 — 2026-11-11
- **New page: Funding finder (`funding.html`).** A searchable directory of 408 government funding programs for Canadian businesses, covering federal programs and all 13 provinces and territories:
  - grants, repayable contributions, loans, tax credits, wage subsidies, vouchers, equity, rebates and advisory services;
  - filters for jurisdiction (choosing a province also shows the federal programs available there, with a toggle), funding type, who can apply, industry, purpose and status (closed programs hidden unless "Show closed programs" is ticked), plus search and three sort orders;
  - filter choices are saved in the page address, so a filtered view can be shared; on phones the filters open in a panel;
  - every program card links to the official program page and shows when it was last checked.
- **How the data was built:** research agents split by jurisdiction collected each program from its official government or agency page. A separate red team then re-checked every record against the official page: 419 records reviewed, 109 corrected and 11 dropped (no official confirmation that they are current, or businesses cannot apply). The data is in `content/grants.json`, last checked November 11, 2026.
- The page carries a disclaimer: information only, confirm on the official page, Chmltech is not affiliated with any program.
- "Funding" added to the main menu, and "Funding finder" to the footer and sitemap.
- New files: `assets/css/grants.css`, `assets/js/grants.js` (no libraries, works without a server), `content/gen/grants_page.py`.

## V4.28 — 2026-11-11
- **Shorter address for the BDC LIFT article.** It moved from `/post/bdc-lift-program-who-qualifies-and-how-to-prepare` to `/post/bdc-lift-program`. The Insights card, the sitemap, the cover files and the source file in `content/articles/` use the new name.
- The old address redirects to the new one, so links shared earlier still work.

## V4.27 — 2026-11-11
- **New Insights article: BDC's LIFT Program: Who Qualifies and How to Prepare.** It covers the two LIFT paths (digital transformation and AI; productivity and digitally enabled equipment), the minimum requirements for each, the Canadian supplier rule, what each plan must contain, how to apply and how to prepare. It includes a decision diagram and four tables. Filed under Digital Technology and Artificial Intelligence. Insights now lists 141 articles.
- **Facts about LIFT** (revenue thresholds, eligible sectors, loan sizes, terms) come from BDC's three program pages as read on 11 November 2026. The launch date, program size and the 2.25% rate come from BetaKit's launch report; BDC's pages do not publish a rate. The article says so and tells readers to confirm terms with BDC.
- The article carries a note that it is general information, that Chmltech does not speak for BDC, and that BDC decides eligibility and approval.
- New build step `content/gen/add_article.py <slug>`: adds one article from `content/articles/<slug>.json` without a full rebuild. It writes the post page, draws the cover and thumbnail, adds the card to `insights.html`, raises the article counts and updates `sitemap.xml`.

## V4.26 — 2026-11-09
- Projects page: removed the footnote under the track-record charts (data basis and the advisory project count). The province chart keeps its "where the location is known" label.
- Commits are now authored as Quak Foo Lee with the GitHub private noreply address.

## V4.25 — 2026-11-09
- **Track record added to the Projects page**, built from the owner's project register:
  - 313 completed Digital Adoption Plans, 2022–2025, across 16 sectors and 6 provinces;
  - charts of plans by sector (top 10, plus "Other"), by year, and by province (shown only where the location is known, 132 plans);
  - a note on how sector and province were assigned, and a line on the 29 completed operations and strategy advisory projects.
- Only aggregate counts are published (`content/dap_stats.json`). No client names, project IDs or advisor names are published.

## V4.24 — 2026-11-09
- **Projects page rebuilt.** The Wix version only held template placeholders: four project names with "I'm a paragraph" text. The new page has:
  - a hero with three figures: 300+ Digital Adoption Plans for Canadian SMEs, FEED engineering in progress, and plant reviews with HAZOP;
  - two featured engineering projects, with clients named by sector only: a commercial-scale FEED study for an advanced materials producer in BC, and an economics, HAZOP and P&ID review for a biodiesel producer;
  - a Digital Adoption section with an interactive timeline of what a plan covers, and six technology areas;
  - a "from plan to results" section that links to related services.
- **Ready for the 300+ plan data:** adding `data/dap_stats.json` (`{"by_sector": {"Manufacturing": 85, ...}, "note": "..."}`) makes the page show a "Plans by sector" chart.

## V4.23 — 2026-11-09
Fixes from the November 2026 site audit.
- **Trademarked methods removed.** The EOS page is replaced by a new Leadership Operating System page built on general management practice. eos.html now redirects to it. The Scaling Up page is rewritten in our own words as "Scaling Your Business", and the coach claims are gone. The EOS practice exam is removed from the training library, which now lists 145 exams.
- **Seven Wix-era solution pages rewritten:** ISO 9001, Leadership Operating System, Scaling Your Business, Project Portfolio Management, Operational Efficiency, Rapid Lean Assessment and Process Mapping. They now match the layout of the other solution pages and include interactive figures (a timeline, a comparison, a cycle, a stack, a flow and a swim lane).
- **Unsupported claims removed:**
  - "Guaranteed" (ISO 9001)
  - "often in excess of 30% improvement to the bottom line" (Rapid Lean Assessment)
  - "maps within 5 days" (Process Mapping)
  - "proven Strategy Realization Model" and "world-class team on Day One" (Project Portfolio Management)
  - The "3:1" return badge is replaced by "Results agreed up front" on all solution and industry pages.
- **Testimonial removed:** the "Dora Bridges, CEO" quote carried over from the Wix template, which appeared on 15 pages, is gone.
- **Bylines:** 22 posts credited to Sophie Maren, Aaron Blake, Lucas Grant or "ESG Consultant" are now credited to Quak Foo Lee.
- **Location:** journal papers now give Vancouver, BC, matching the rest of the site.
- **Typo:** process mapping now names BPMN correctly (Business Process Model and Notation).
- **HTTPS:** HTTPS is now enforced in GitHub Pages, so all http addresses redirect to https.

## V4.22 — 2026-11-09
- **Fixed:** "How APIs Can Revolutionize Your Marketing and Sales Efforts" no longer appears under Book Review. It had no category from Wix, and the automatic keyword rule for Book Review matched a "by Firstname Lastname" phrase in its description. That rule now looks at the title only. The article stays in Sales & Marketing and Digital Technology. Book Review now lists its 5 real book reviews.

## V4.21 — 2026-11-09
- **New ISO 9001 article: Document and Revision Control Under ISO 9001: Keeping the Right Version in Use.** It covers clause 7.5 requirements, documents compared with records, revision schemes, one master copy, documents from customers and other outside sources, records retention, a minimum setup for small businesses, and what auditors check. It includes a document life cycle diagram and four tables. The ISO category now has 10 articles.
- The "More in this series" list on every ISO article now links to it.

## V4.20 — 2026-11-09
- **Eight new ISO 9001 articles in Insights.** The ISO category grows from 1 to 9 articles. Each has a diagram, tables, sources and links to the rest of the series.
  1. ISO 9001:2026: What Changed from 2015 and What It Means for You
  2. Your ISO 9001:2026 Transition Plan: A Step-by-Step Roadmap
  3. ISO 9001 for Small and Mid-Sized Businesses: Getting Certified Without the Paperwork Burden
  4. Internal Audits That Find Real Problems (also in Process Improvement)
  5. Risk-Based Thinking in Practice: Risks, Opportunities and a Register People Use
  6. ISO 9001 and AI: Using AI Tools Inside a Quality System (also in Artificial Intelligence)
  7. One System, Three Standards: Integrating ISO 9001, ISO 14001 and ISO 45001 (also in ESG)
  8. Management Review That Leadership Finds Useful
- **The 2015 article now opens with an update note** pointing to the 2026 edition and the transition plan. Its original text is unchanged.
- **Facts about ISO 9001:2026** (published 16 September 2026; 2015 certificates valid until 30 September 2029; clause changes) come from summaries by DNV, DQS and SGS, cited in each article. The articles say so and advise readers to check the standard and their certification body.
- New source folder `content/articles/` (article JSON, `iso_articles.py`, `iso_figs.py`) and build step `gen/new_articles.py`.

## V4.19 — 2026-11-09
- **Three new Chmltech Online Journal papers on Physical AI (Volume 105).** Each follows the journal format: abstract, numbered sections, equations, tables, three figures, 30 checked references, and a PDF download.

| Issue | Paper | Figures |
|---|---|---|
| 105(1) | Physical AI: Foundations, Architectures and the Simulation-to-Reality Gap | The control stack and its update rates; growth of error with task length; domain randomization (schematic) |
| 105(2) | Physical AI in Process Plants and Factories: Autonomous Inspection, Manipulation and Control | Where each application sits in the plant hierarchy; detection probability against inspection rounds; readiness by use case |
| 105(3) | Safety, Reliability and Economics of Deploying Physical AI | Safety architecture for a learned component; task success against number of steps; NPV against intervention rate |

- **References:** every DOI was checked against Crossref and every arXiv ID against arXiv. Standards and regulations link to the ISO, IEC and EUR-Lex pages.
- **Worked numbers are the author's calculations** and are labelled as illustrative: the inspection-frequency model in 105(2), and the separation distance and cost model (payback 2.5 years, NPV about 235,000 USD in the base case) in 105(3). The readiness levels in 105(2) are the author's assessment.
- **Categories:** all three are in Chmltech Online Journal and Artificial Intelligence; 105(2) is also in Digital Technology. A paper can now be filed under more than one subject.
- **Ordering:** papers published on the same day now list newest volume and issue first.
- Sources: `content/journal/*.json`, figure scripts `content/journal/figure-scripts/physai.py` and `place_physai.py`.

## V4.18 — 2026-11-09
- **Journal has its own category.** The Chmltech Online Journal filter is now `insights.html#cat=chmltech-online-journal` (10 papers). Wix had stored it under the slug `clean-energy`, which didn't fit the AI papers.
  - Old links keep working: `#cat=clean-energy` and `insights/categories/clean-energy.html` both open the journal filter.
  - The paper breadcrumb and "All journal articles" links point to the new category.
- **Each paper is also filed under its subject**, so readers browsing a topic find it:
  - Artificial Intelligence: 103(1), 103(2), 104(1) AI OS, 104(2) multi-agent, 104(3) RAG, 104(6) ML systems
  - ESG: 101(1) solid-state hydrogen, 102(1) electrolysis
  - Operational Efficiency: 104(4) CAPEX and OPEX
  - Digital Technology: 104(5) digital twins

## V4.17 — 2026-11-09
- **Journal PDF downloads with lead capture.** Each Chmltech Online Journal paper has a "Download PDF" button under the abstract and another in the sidebar.
  - The button opens a short form: full name, work email, company (optional), and an unticked "Send me occasional updates" box.
  - On submit, Web3Forms emails the lead to Chmltech with the subject "Journal PDF download — Vol. X, Issue Y — Name". The email lists name, email, company, updates choice, paper and page. The PDF then downloads straight away.
  - The reader's details are remembered in their browser, so the next paper takes one click; each download is still sent as a lead.
  - If the form service can't be reached, the download goes ahead anyway, so a reader is never blocked.
  - The "Print or save as PDF" button is removed. The web version of every paper stays fully public.
- **PDFs:** `gen/journal_pdfs.js` prints each paper to `assets/journal/pdf/chmltech-journal-vol<V>-issue<I>.pdf`, with a running footer showing the journal, volume and issue, and page numbers. `robots.txt` keeps the PDF folder out of search engines.
- **New privacy notice** (`privacy.html`), linked from every page footer and from the download form. It covers the forms, journal downloads, service providers (Web3Forms, GitHub Pages, Google Fonts), browser storage, and how to ask for access, correction or deletion.

## V4.16 — 2026-11-09
- **Figures in all Chmltech Online Journal papers.** After the CAPEX/OPEX pilot (V4.15), the other nine papers now have figures too: 30 across the journal. Each is numbered, captioned, referenced in the text, credited with a source line, and given alt text.

| Paper | Figures |
|---|---|
| 101(1) Solid-state hydrogen | PCT isotherms (schematic); van 't Hoff plot with the DOE delivery window; gravimetric vs volumetric capacity map against DOE targets |
| 102(1) Electrolysis | Polarization curve with stacked losses (representative parameters, passes through the DOE stack point); specific energy consumption vs cell voltage with reference values; plant block diagram with balance of plant |
| 103(1) FrugalGPT / MultiModal-GPT | LLM cascade flow; cost and accuracy results from the paper's Table 2 and HEADLINES case; MultiModal-GPT architecture with LoRA |
| 103(2) ML and DL | Milestone timeline; CNN, LSTM and Transformer block diagrams |
| 104(1) AI Operating Systems | Reference architecture stack; maturity staircase; governed invoice workflow with cost and reliability per step |
| 104(2) Multi-agent AI | Five coordination topologies; token growth from Eq. (2); compounding error with and without a verifier |
| 104(3) RAG | End-to-end pipeline with failure points; worked reciprocal rank fusion example; recall@k and nDCG@k before and after re-ranking |
| 104(4) CAPEX/OPEX | AACE accuracy ranges; six-tenths scaling; CAPEX–OPEX trade-off; Monte Carlo FCI and NPV (V4.15) |
| 104(5) Digital twins | Digital model / shadow / twin; layered twin architecture; data-reconciliation adjustments for both cases in Table 3 |
| 104(6) ML systems design | Life-cycle loop; precision/recall/F<sub>1</sub> vs threshold and PR curve (synthetic data); PSI drift monitoring against alert thresholds (synthetic data) |

- **Sources of the numbers:** every plotted number comes from the paper's own equations, tables or worked examples, or from its cited sources. Qualitative plots are labelled as schematic, and synthetic examples are labelled as synthetic. Diagrams that follow published work are redrawn in the site's style and credited "Adapted from [n]".
- **Scripts:** the drawing and placement scripts are in `content/journal/figure-scripts/` (see its README).

## V4.15 — 2026-11-09
- **Figures in journal papers (pilot).** Journal papers can now include numbered figures. Each one has a caption, a source line, alt text for screen readers, and a reference in the text. The figures are SVG graphics with live text in the site fonts and colours, so they stay sharp at any size and print cleanly in the PDF version. On phones, wide figures keep a readable size and scroll sideways.
- **Engineering CAPEX and OPEX Estimation for Process Plants (Vol. 104, Issue 4)** now has four figures:
  1. AACE estimate-class accuracy ranges (from Table 1).
  2. Capacity-exponent scaling for n = 0.4–1.0, with the worked-example point.
  3. Schematic CAPEX–OPEX trade-off with the optimum ΔT<sub>min</sub>.
  4. Monte Carlo FCI and NPV distributions. The simulation was rebuilt from the paper's stated model and reproduces its published results exactly (NPV $43.0M, IRR 13.6%, FCI P50/P90 182/217, NPV P10/P50/P90 −69/11/87).
- The checker now requires figures to be numbered in order, referred to in the text, given alt text, and backed by their SVG file. Figure sources and the scripts that draw them are in `content/journal/figures/` and `content/journal/figure-scripts/`.

## V4.14 — 2026-11-09
- **Chmltech Online Journal, Volume 104:** six new research papers, published November 9, 2026, in the same research-paper format as the existing four.

| Issue | Title | Words | Equations | Tables | References |
|---|---|---|---|---|---|
| 104(1) | AI Operating Systems: A Reference Architecture and Governance Model for Enterprise AI | 4,100 | 4 | 3 | 26 |
| 104(2) | Multi-Agent AI Systems: Architectures, Coordination Patterns and Failure Modes | 3,550 | 5 | 3 | 28 |
| 104(3) | Retrieval-Augmented Generation: Design, Evaluation and Failure Analysis for Enterprise Knowledge Systems | 3,850 | 8 | 3 | 28 |
| 104(4) | Engineering CAPEX and OPEX Estimation for Process Plants: Methods, Accuracy and Trade-offs | 4,350 | 10 | 3 | 21 |
| 104(5) | Digital Twins in Chemical Process Plants: Architecture, Modeling Approaches and Applications | 3,900 | 8 | 3 | 29 |
| 104(6) | Designing Machine Learning Systems: From Problem Framing to Production Operations | 3,650 | 6 | 3 | 30 |

- **References:** all 162 references were verified against Crossref, arXiv, or the publisher or standards page. An independent spot check of 18 found no mismatches. The worked examples in 104(1), 104(4) and 104(5) use hypothetical data and are labelled as such. The figures in 104(4) and 104(5) were computed in Python.
- **Where they appear:** the new papers show in Insights under "Chmltech Online Journal", on the home page's latest articles, in related-article lists and in the sitemap. Each has a branded Volume 104 cover for cards and social sharing.
- **Builder changes:**
  - `gen/journal_pages.py` now publishes journal papers written directly for this site, not only papers migrated from Wix.
  - New papers show no "Revised" line or revision note.

## V4.13 — 2026-11-09
- **Repeated pictures in Insights articles: full review.** All 122 articles were checked. Each cover was compared with every image in the article body, and each body image with the others. The check uses visual similarity, so it also catches the same picture saved as a different file or crop, which the V3.3 exact-file check missed.
  - **How to Reduce Costs with Proven Process Improvement Strategies:** removed the "Cost Reduction Strategy" image under the cover. It was a second copy of the cover picture.
  - **Change Management Toolkit: The Top 10 Models…:** removed 9 repeats of the same gear icon. The first one stays.
  - No other article repeats a picture. The 20 closest remaining cover/body pairs were checked by eye and are different pictures.
- New post-build step `gen/dedupe_images.py` removes these repeats automatically on every build. It is safe to run twice.

## V4.12 — 2026-11-09
- **Chmltech Online Journal:** all four journal articles were rewritten as full research papers, keeping their original URLs.

| Vol./Issue | Title | Words | Equations | Tables | References |
|---|---|---|---|---|---|
| 103(1) | FrugalGPT and MultiModal-GPT: Advancements in Language Modeling | 3,800 | 8 | 2 | 24 |
| 103(2) | Advancements in Machine Learning and Deep Learning for Intelligent Systems | 3,250 | 7 | 2 | 30 |
| 102(1) | Process Intensification and Efficiency Enhancement in Hydrogen Electrolysis Plants: A Deeper Look | 3,500 | 17 | 2 | 18 |
| 101(1) | Advancements and Challenges in Solid-State Hydrogen Absorption: A Comprehensive Review | 3,950 | 13 | 2 | 27 |

- **New journal layout:**
  - Masthead (journal, volume, issue, "Research article"), the paper title, and an author and affiliation block.
  - Published and revised dates.
  - Abstract box and keywords.
  - Numbered sections and subsections, numbered equations, captioned tables and callouts.
  - Clickable citations that jump to a numbered reference list with DOI or arXiv links.
  - "How to cite this article", a contents sidebar, and a "Print or save as PDF" button with a clean print layout.
  - Scholarly metadata (citation_* meta tags and ScholarlyArticle structured data).
  - A "More from the journal" section.
- **References:** every reference is a real, verified source. A spot check of 12 DOIs through Crossref and 8 arXiv IDs found no mismatches.
- **Technical corrections to the originals** (each paper notes that it is a revised edition):
  - Wrong reactions for LiAlH4, ammonia borane and graphene.
  - The magnesium hydride capacity (7.6 wt%, not 1.2 wt%).
  - The van 't Hoff interpretation.
  - Unsupported nanostructure and graphene figures.
  - Mixed-up alkaline and PEM electrode reactions.
  - The definition of "energy intensification" and the title that used it.
  - The claim that pressurized electrolysis raises production rate.
  - Waste heat recovered "for power".
  - How FrugalGPT and MultiModal-GPT actually work.
  - AlphaGo's training.
  - Random forest interpretability.
  - Overstated "human-level" claims.
- **Insights cards:** the journal cards show the real paper title plus the volume and issue in place of the "Chmltech Online Journal, Volume…" title.
- **Duplicate title covers removed:** the 13 articles whose cover image only repeated the title (including the journal articles) no longer show that image under the page heading. It is still used for social sharing and on the cards.
- **Source files:** paper content is in `content/journal/*.json`, with the format described in `content/journal/SPEC.md`.

## V4.11 — 2026-11-09
- **Email address protection.** The address no longer appears in the page source on any page, so bots that harvest addresses for spam and phishing lists can't scrape it. It used to appear 683 times across 189 pages.
  - Visitors still see and click the real address: the site script rebuilds it in the browser.
  - Without JavaScript, the link reads "info [at] chmltech [dot] com" and opens the contact form.
  - The form email fallback builds the address in code.
  - The Contact page's search description no longer includes the address.
  - The address is spelled out in the README and changelog as well, because the repository is public.

## V4.10 — 2026-11-09
- Rebuilt the Lean Six Sigma Training page (`lean-six-sigma-training.html`) with new writing and design, in the same style as the other rebuilt solution pages.
- **Animated header:** the DMAIC phases light up in turn. During Improve, the process curve narrows inside its spec limits and the out-of-spec defects disappear; Control holds the gain.
- **Two interactive diagrams:**
  - A DMAIC cycle: click each phase to see what participants do and which tools they use.
  - A Lean vs. Six Sigma comparison.
- **New sections:**
  - Overview, and "Signs your team is ready"
  - What the training includes: needs assessment, in-house belt training, live projects, coaching, KPIs, sustaining the gains
  - The toolkit
  - Training levels: White, Yellow, Green and Black Belt; Leadership and Champions; and a link to the free practice exams
  - Typical training projects (illustrative before and after), outcomes, method, and learning by doing
  - Why Chmltech, FAQs, related free courses and related Six Sigma articles
- **Corrections to the old copy:**
  - Removed four references to "Propel", another firm's name left over in the original text.
  - Removed wording written for professional services firms, and the "manufacturing capacity" line.
  - "3:1 return. Guaranteed." now uses the agreed ROI wording, with the results note.
- Solution page section headings can now be set per page (toolkit, training levels, examples, outcomes, method).

## V4.9.4 — 2026-11-09
- Natural Resources header animation: the haul truck now stops under the stockpile bin and takes the whole load before it leaves.
  - Ore falls from the chute into the truck, the bin empties, and the load heaps up in the truck bed in three stages.
  - Once loading is done, the truck drives off forward. The bin refills from the conveyor while the truck is away (12-second loop).
- The "Stockpile" label moved above the bin so the falling ore doesn't cover it.

## V4.9.3 — 2026-11-09
- Cycle diagrams: the green arc is now synchronized with the highlighted (dark blue) stage. It used to spin on its own timer.
  - The arc always spans from the previous stage to the active one.
  - When the cycle advances, the arc slides forward to the next stage, and that stage highlights as the arc arrives.
  - Clicking a stage moves the arc to it and stops the auto-advance.
- This applies to every cycle diagram on the site: AI, Business Process Optimization, Manufacturing, Professional Services and the cycle diagrams in all 12 free courses.

## V4.9.2 — 2026-11-09
- Consumer Goods header animation: the delivery truck now waits at the end of the conveyor while all three parcels are loaded. Each parcel drops into the truck and lights up a parcel icon on its side. When loading is complete, the truck drives off forward and a new truck pulls up for the next cycle (10-second loop).

## V4.9.1 — 2026-11-09
- Natural Resources header animation: the haul truck now drives forward, cab first, from left to right. It used to move backwards.

## V4.9 — 2026-11-09
- Every industry page now has an interactive swim lane process with a fixable bottleneck. It is the first diagram on each page, shown full width.

| Industry | Process | Bottleneck | Rework loop | Fix |
|---|---|---|---|---|
| Energy & Chemicals | Corrective maintenance, request to return to service | Plan and scope job | Clarify the request (incomplete notification) | Notification checklist, standard job plans, priority rules, weekly schedule |
| Natural Resources | Haul truck repair, breakdown to production | Find and issue parts | Expedite missing part (stock-out) | Critical spares with min/max, parts kitting, planned change-outs |
| Manufacturing | A customer order through the plant | Change over the line | First-piece approval (first piece fails) | SMED, standard settings, changeover checklist |
| Health Care | Inpatient discharge, ready to next admission | Write discharge order | Page for the order | Expected discharge date at admission, morning huddle |
| Professional Services | From proposal to paid invoice | Partner review | Rework and resubmit | Review criteria at kickoff, check-ins, delegated sign-off |
| Consumer Goods | A retailer order, from PO to invoice | Confirm available stock | Rush production run | Shared demand plan, SKU rationalization, safety stock |
| Distribution & Warehousing | Order flow through the DC (V4.8) | Pick | Replenish pick face | Velocity slotting, batch picking, min/max replenishment |
| Public Sector | A permit application, start to finish | Department reviews | Request missing info | Completeness checklist, parallel reviews, status visibility |

- The swim lanes replace the single-row process flows on Energy & Chemicals, Health Care, Professional Services and Public Sector. Natural Resources, Manufacturing and Consumer Goods keep their two existing diagrams, shown side by side below the swim lane.
- Status chips use descriptive labels, not numbers.
- Swim lane content is generated by `indgen/swimlanes.py` (not shipped). A layout check stops any connector from running through another step, and the bottleneck's rework step must sit directly above or below it.

## V4.8 — 2026-11-09
- Distribution & Warehousing: the order-flow diagram is now an interactive **swim lane process**.
  - Five lanes show who does each step: Customer, Customer service, Inventory control (WMS), Warehouse floor, and Suppliers and carriers.
  - The 12 steps run from inbound delivery and putaway, through order entry, stock allocation, picking, packing and shipping, to delivery.
- **Before:** orders queue at Pick, which is marked as the bottleneck. A dashed orange "short pick" rework loop runs up to "Replenish pick face" in inventory control and back. Order dots slow down after picking.
- **Fix the bottleneck:** Pick turns green and is marked Fixed, the queue and the rework loop disappear, and the replenish step shows as "Stocked ahead". Orders flow at full speed through packing and shipping. The status chips and the note panel explain the fix: velocity slotting, batch picking by zone, and min/max replenishment. "Show the original process" switches back.
- Click any step to see what happens there.
- On narrow screens, the diagram becomes an ordered list with a lane tag on each step, and the rework loop is indented under Pick.
- Motion is off for visitors who choose reduced motion.
- New reusable `swimlane` diagram type in `assets/js/figures.js`, configured from page data (`content/industries/*.json`), so other pages can use it later.

## V4.7.2 — 2026-11-09
- Fixed doubled labels in the "Typical scenarios" cards on all 8 industry pages. Cards showed "Before: Before: …" and "After: After: …"; each label now appears once. The page builder now strips a repeated label automatically.

## V4.7.1 — 2026-11-09
- Fixed process-flow diagrams where step names touched the box edges (for example "Department reviews" and "Notification" on Public Sector). This affected 6 pages: Public Sector, Energy & Chemicals, Health Care, Professional Services, Distribution & Warehousing and Business Process Optimization.
- On those pages, the flow diagram now gets the full width of the section, with the second diagram below it, instead of sharing a half-width column. Flow boxes have a little more inner room, and long words wrap cleanly.
- Checked every flow step on desktop (1366, 1100 and 900 px) and phone (390 px): all text stays at least 4 px inside its box.

## V4.7 — 2026-11-09
- Redesigned all 8 industry pages with new writing built on the original Chmltech content: Energy & Chemicals, Natural Resources, Manufacturing, Health Care, Professional Services, Consumer Goods, Distribution & Warehousing, and Public Sector.
- Each page has an animated header scene:
  - **Energy & Chemicals:** a process plant with a column, a reactor, flowing pipes and a flare.
  - **Natural Resources:** a mine site with a headframe, an ore conveyor and a haul truck.
  - **Manufacturing:** a production line with a robotic arm, gears and an OEE gauge.
  - **Health Care:** patient flow from check-in to discharge, with a heartbeat line.
  - **Professional Services:** work moving from intake to delivery to billing, with utilization and realization bars.
  - **Consumer Goods:** an order moving through pick, pack and ship to a delivery van.
  - **Distribution & Warehousing:** warehouse racks with a moving forklift and a dock.
  - **Public Sector:** service requests moving from request to review to resolved.
- Each page also has two interactive diagrams (for example, a plant work-order flow with a fixable bottleneck, an OEE loss chart, and a PDCA cycle).
- New sections on each page: overview, signs it's time to act, industry challenges, services, before/after scenarios, outcomes, why Chmltech, FAQs, related free courses, related articles and links to the other industries.
- Claims refined:
  - "3:1 return. Guaranteed." becomes "We aim for a return of at least 3:1 … we agree an ROI target with you", with the results note. This applies to Energy & Chemicals, Natural Resources, Health Care, Professional Services and Public Sector. The one-year timeframe on Natural Resources is removed.
  - Manufacturing's "40% average increase in productivity" becomes measurable productivity gains tracked against your baseline KPIs.
  - "Best in class", "top notch", "proven results", "powerful methodology" and claims about past clients are removed or reworded.
  - Example figures are labelled as examples.

## V4.6 — 2026-11-09
- Fixed headings that showed "&amp;" instead of "&": Energy & Chemicals, and Distribution & Warehousing. The Wix heading text is now decoded before it is re-encoded, and the site was checked for any other double-escaped text.

## V4.5 — 2026-11-09
- Process Improvement page has a new "Why Chmltech" section with refined claims:
  - "Canada's leading Operations Improvement Firm" becomes "A Canadian operations improvement firm".
  - "3:1 ROI, guaranteed" becomes "Built to pay for itself: we aim for a return of at least 3:1". An ROI target is agreed per engagement and tracked on KPIs, with a results disclaimer.

## V4.4 — 2026-11-09
- Rebuilt three solution pages with stronger writeups, each built on the original Chmltech content: Artificial Intelligence, Business Process Optimization and Process Improvement.
- Animated header illustrations:
  - **AI:** a neural network feeding a chat assistant.
  - **BPO:** a tangled process path straightening into a clean flow, with Identify → Analyze → Implement → Monitor.
  - **Process Improvement:** a continuous-improvement staircase with a rising KPI gauge.
- Two interactive diagrams per page:
  - **AI:** idea-to-value cycle and AI foundations stack.
  - **BPO:** 4-step method cycle and a purchase-order approval flow with a fixable bottleneck.
  - **Process Improvement:** Lean program timeline and a report-and-leave vs. embedded-team comparison.
- New sections: overview, signs you need this, services and deliverables, AI use cases and ways to start, before/after real examples, outcomes, Lean and people approach, FAQs, related free courses and related articles.
- New `assets/js/svc.js` renders the diagrams on solution pages.

## V4.3 — 2026-11-09
- Three more free interactive courses:
  - **AI Awareness for Everyone:** 21 lessons, entry level for all staff. Labs: "Fact, myth or it depends?", "Is it safe to share?", AI awareness check.
  - **Digital Automation for SMEs: Building Your Digital Automation Plan:** 23 lessons. Labs: maturity by function, opportunity matrix, business-case calculator. Ends with a written plan.
  - **Multi-Agent Systems for Business:** 22 lessons. Labs: design-fit sort, use-case matrix, token-cost calculator.
- Each has 6 interactive diagrams, an animated header, a 20-question exam and a certificate.
- The site now has 12 free courses, 268 lessons and 36 labs. Courses are listed from entry level (AI Awareness) to advanced, and the Courses and home page descriptions are updated.

## V4.2 — 2026-11-09
- Three new free interactive courses, built the same way as the first six:
  - **AI Agents for Business Operations:** 22 lessons. Labs: agent-fit sort, use-case risk/value matrix, agent readiness assessment.
  - **Building Your AI Operating System:** 24 lessons. Labs: AI OS maturity assessment, prioritization matrix, value calculator.
  - **Large Language Models (LLMs) for Business Leaders:** 21 lessons. Labs: LLM task sort, LLM cost calculator (new), responsible-use readiness assessment.
- Each new course has 6 interactive diagrams, an animated header, a 20-question exam and a certificate. The site now has 9 free courses, 202 lessons and 27 labs.
- New `llm_cost` calculator: requests, tokens and prices give monthly tokens, cost per request and monthly cost. Prices are entered by the learner.
- The AI Operating System solution page links to the new AI OS course. Course lists are ordered with the AI courses first, and each course has its own icon.

## V4.1 — 2026-11-09
- Animated header illustration on each of the six course pages: readiness radar, digital layers, turning gears with a trend line, Gantt chart, automation loop, 5S staircase.
- 37 interactive illustrations inside lessons (6–7 per course), of six types:
  - **Cycle:** auto-advancing stages; click a stage for details.
  - **Process flow:** moving work items, with a queue at the bottleneck and a "Fix the bottleneck" toggle.
  - **Stack:** a layered foundation that builds up; click a layer.
  - **Compare:** a before/after toggle.
  - **Timeline:** a roadmap that reveals phases in sequence.
  - **Bars:** animated comparisons.
- Illustrations are driven by a `figures` list in each course JSON (`content/courses/`) and rendered by `assets/js/figures.js`. A text version is included for search engines and visitors without JavaScript.
- Motion is disabled for visitors who choose reduced motion; flows stack vertically on phones.

## V4.0 — 2026-11-09
- **Six free interactive courses**, rebuilt from scratch: AI Readiness; Digital Transformation & AI Readiness Strategy; Operational Excellence; Project Leadership; Workflow Automation; 5S Mastery. 135 lessons in total (about 48,000 words), keeping each original course's step count.
- Each lesson has key takeaways, an "Apply it at work" exercise and a knowledge check with explanation.
- 18 interactive labs (three per course): self-assessments with radar charts and tailored next steps, 2x2 prioritization and stakeholder matrices, sorting exercises with feedback, and calculators (automation ROI, OEE, earned value, cost of searching).
- 20-question final exam per course (70% pass, unlimited retakes, explanations for wrong answers), unlocking a printable Chmltech certificate of completion.
- Course player: outline sidebar, progress saved in the browser, resume where you left off, mobile-friendly. Course URLs are unchanged (`challenge-page/<id>`).
- Course content is kept as JSON in `content/courses/` for future edits.
- Money values in calculators show negatives as -$X.

## V3.8 — 2026-11-09
- Forms switched from FormSubmit to Web3Forms (fixed access key, no per-page activation). Contact, Book Online and the Insights subscription all deliver through one key.
- Submissions are sent as a simple FormData request (no CORS preflight); the honeypot field is renamed to `botcheck`.

## V3.7 — 2026-11-09
- Forms: always send the page origin (`referrerPolicy` plus a `<meta name="referrer">` tag on every page). FormSubmit rejects submissions without it, which caused "could not be sent" in some browsers.
- Clearer message when a browser's privacy settings block sending, or when a page is opened from a local file.

## V3.6 — 2026-11-09
- Fixed the Insights category filters, search and "Show more", and the same controls on the Training exam library. Filtered-out cards were marked hidden but stayed visible because the card styles overrode the browser's hiding; a global `[hidden]{display:none}` rule fixes it.

## V3.5 — 2026-11-08
- Forms now deliver by email: Contact, Book Online and the Insights subscription post to FormSubmit, which emails info [at] chmltech [dot] com. They no longer depend on the visitor's email app.
- Submission emails use a table layout and a clear subject, with Reply-To set to the visitor's email. The spam honeypot field is renamed to `_honey`.
- Clear on-page messages for sent, not-yet-activated and failed cases; the email draft is offered only when online sending fails.

## V3.4 — 2026-11-08
- New solution: **AI Operating System** (`ai-operating-system.html`). Covers what an AI OS is, the six building blocks, the five-phase build approach, benefits, FAQs and related reading.
- Animated SVG illustration: systems and data flow into the AI OS core, which delivers assistants, automations, KPIs and decisions under a governance layer. Motion is disabled for visitors who choose reduced motion.
- New featured AI OS section on the Solutions page; AI OS added to the solutions grid, the home page solution list, the solution sidebars and the contact form topics.

## V3.3 — 2026-11-08
- Removed duplicate images in 21 articles where the cover photo was repeated inside the article body. No picture now appears twice in an article.

## V3.2 — 2026-11-08
- The 13 Insights articles without a usable photo each get a unique branded cover (logo-ring, dot-grid or circuit pattern, with category and title) in place of the shared placeholder icon. Files are in `assets/media/covers/`.
- Every article now has its own social-sharing image (`og:image`, large Twitter card) instead of the generic logo.

## V3.1 — 2026-11-08
- Primary address is now www.chmltech.com (DNS at IONOS points to GitHub Pages). Added a `CNAME` file.
- Canonical URLs, Open Graph tags, sitemap.xml and robots.txt updated to www.chmltech.com.
- chmltech-consulting.com becomes a forwarding domain (path-preserving redirect to www.chmltech.com).

## V3 — 2026-11-08
- Full migration off Wix: all site content now lives in this repository. Nothing loads from Wix.
- Insights: every published article migrated to `post/<slug>.html`, with images, publish dates, authors, tags, related articles and BlogPosting structured data. The Insights page has search, category filters and "show more".
- Original Wix web addresses preserved. GitHub Pages serves `post/x.html` at `/post/x`, so old links and search results keep working. Retired addresses (`/challenges`, `/book-online`, `/plans-pricing`, `/insights/categories/*`, `/service-page/*`) redirect to their new pages.
- Industries (8) and Solutions (11, including EOS) now have their own pages, using the original Wix page text in place of the V2 placeholder copy.
- Training: the full free practice-exam library (146 exams, 10 categories) with search and filters. Wix-hosted mock exams and tools are self-hosted under `exams/`.
- Courses: the 6 free online programs (`challenge-page/<id>`) and 3 paid one-hour sessions (Corporate Strategy CA$450, Operational Consulting CA$350, Project Management CA$250).
- Book Online lists the paid sessions. Home shows the latest articles plus the free exam and course counts.
- New Projects page. Wix free-library stock images (licensed for Wix sites only) removed.

## V2 — 2026-11-08
- Full multi-page site: Home, Industries, Solutions, Training, Insights, Courses, Book Online, Contact and 404.
- Shared stylesheet with brand tokens (logo navy, blue and green) and a shared script.
- Responsive header with a mobile menu, a sticky top bar and the current page highlighted.
- Contact, booking and newsletter forms ready for Formspree, with an email fallback and a spam honeypot.
- Topic filter on the Insights page.
- Detail sections for all 8 industries and all 10 solutions, linked from the Home page.
- SEO basics: unique titles and descriptions, canonical URLs, Open Graph tags, sitemap.xml and robots.txt.
- Accessibility: skip link, visible focus states, labelled form fields and accessible colour contrast.

## V1 — 2026-11-08
- Single landing page (Chmltech_Landing_Page_V1.html) with the logo and brand palette.
