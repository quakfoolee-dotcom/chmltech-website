# Vol. 106, Issue 29: From SOP to Working Agent (quote-request agent)

Source and records for the paper `post/from-sop-to-working-agent-building-a-quote-request-agent-for-a-small-fabrication-shop`.

- `content/journal/<slug>.json` is the source of the page (rendered by `content/gen/add_journal_paper.py <slug>`).
- Figures: `content/journal/figures/<slug>/fig1.svg` … `fig4.svg`, drawn by `figs.py` (right-angle connectors).
- `to_json.py` converted the reviewed draft page into the JSON; `trim.py` brought it within the journal limits
  (4,745 words incl. abstract, 247-word abstract, 8 keywords). Edit the JSON directly from now on.
- `print29.py` prints the PDF with `print_pdf.py` settings, letting long tables split across pages.
- Download: `assets/journal/code/chmltech-quote-agent.zip` (reference build: MCP server, rules and pricing engine,
  agent runner, 26 test requests, 21 unit tests, evaluator).
- Reviews: `REVIEW_reference_check.md`, `REVIEW_red_team_round1.md`, `REVIEW_red_team_round2.md`.
