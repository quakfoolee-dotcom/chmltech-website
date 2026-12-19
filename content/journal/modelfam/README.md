# Vol. 106, Issue 45 (provisional): Frontier AI Model Families in 2026 (build notes)

Status: published as Vol. 106, Issue 45 (site V5.154; Section 8 revised in V5.155). The issue number is provisional, because Issues 41–44 are reserved for the AI for smart manufacturing drafts.

- `paper_v106_i45.py` writes `content/journal/<slug>.json` (citations as `[@key]`, numbered by `agentic/jmark.number_refs`). Run: `python3 -I paper_v106_i45.py <repo>`.
- `../figure-scripts/modelfam_figs.py` writes `content/journal/figures/<slug>/fig1..fig4.svg` in the journal style (`style.py`) and the chart data to `../figure-scripts/data/modelfam/*.csv`. Fig 1 carries an inline `max-height:none` so the tall lineage chart is not capped at 520 px by `journal.css`.
- Data download: `assets/journal/code/modelfam_data_v106_i45.zip` (the four CSVs).
- Page: slug added to `TOPIC` in `content/gen/journal_pages.py` (artificial-intelligence); then `python3 content/gen/add_journal_paper.py <slug>`.
- PDF: `python3 content/journal/proc/print_pdf.py . <slug> 106 45 <out.pdf>`.

## Changelog
- **V4.1 (2026-12-19)**: Section 8 trimmed to four items ("One reviewer" and "Competing interests and AI assistance" removed at the author's request); "Purposive scope" reworded. Published as site V5.155.
- **V4 (2026-12-19)**: final red-team and reference-check fixes; published as Vol. 106, Issue 45 (site V5.154, PR #107).
- **V3 (2026-12-19)**: rebuilt in the site's journal format. Applies the red-team review and the fact and reference check of V2.
  - **Method**
    - Lab selection stated as purposive, with criteria.
    - Inclusion rule made explicit: lineage releases only.
    - The confirmation percentage is dropped as a finding.
    - Evidence tiers revised: Wikipedia and aggregator sites are Tier 3.
  - **Catalogue**
    - The seven names graded "not confirmed" in V2 were all found in vendor sources: Gemini 4 Audio, Cosmos-Predict2.5/Transfer2.5, Nemotron Speech, Grok Voice 1.0 and 2.0, Muse Image, Muse Video.
    - 106 entries in total: 3 announced or preview, 4 with an official name that differs from common usage.
  - **Facts**
    - xAI is now SpaceXSI (renamed October 2026).
    - Seven of eight labs keep the flagship closed (NVIDIA is the exception).
    - The open–closed gap widened, from 0.5% to 3.3%.
    - Cosmos 3 launched on June 1, 2026, not at the March GTC.
    - GR00T 2 and Nemotron 4 are announced, not released.
    - Gemini 4 Argon traffic has been routed to Carbon since December 15.
    - Muse Spark Open has open weights under the Muse Model License.
    - Qwen 3.8 is under Alibaba's own licence.
    - Carbon had an introductory price until November 30.
    - Arena snapshot of December 17.
  - **Fairness**
    - Labs listed alphabetically.
    - One row per lab in Table 5 (Arena position only).
    - Anthropic-specific wording removed.
    - Figure 4 uses separate markers per lab; prices that could not be sourced (MAI-Thinking-1, Muse Spark Contributor) were removed.
  - **Figures**
    - Fig 2 now scores output modalities only, with robotics and driving as separate columns and open weights shown but not counted.
    - Fig 3 drops the year-count claim and adds GPT-6.2 Astra; each lab has its own colour and marker.
  - **Canada**: PIPEDA cross-border guidance (OPC) and Quebec Law 25, s. 17, added. BDC is not mentioned.
  - **Other labs**: Section 6.6 and Table 7 cover labs outside the scope, without labelling them by country.
  - **Totals**: 30 references. Abstract 245 words; body about 3,400 words.
- **V2 (2026-12-19)**: reframed as independent research; "A Verified" removed from the title.
- **V1 (2026-12-19)**: first draft, framed as a check of an industry infographic.
