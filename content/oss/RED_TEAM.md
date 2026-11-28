# Red team brief — Chmltech open-source model leaderboard (snapshot 2026-11-28)

You are an independent checker. Five research agents built `/home/claude/osllm/merged/models_merged.json` (325 open-weight models, 48 benchmarks; schema in `/home/claude/osllm/BRIEF.md`). Fact disagreements between agents are in `/home/claude/osllm/merged/conflicts.json`. Raw source snapshots are under `/home/claude/osllm/research/raw/` and `/home/claude/osllm/raw/`.

Assume the data contains errors. Your job is to find them by going back to the PRIMARY source yourself (Hugging Face API/model card/LICENSE file, the benchmark maintainer's own board or data file), never by trusting the agents' raw snapshots or notes. The workspace shell can reach huggingface.co (API and raw files), ollama.com and openrouter.ai directly; use WebFetch/WebSearch for other sites. Today is 2026-11-28; don't rely on memory for which models exist.

Rules the page follows (check compliance too):
- Only official developer repos (no fine-tunes, merges, re-uploads).
- Scores only from the benchmark maintainer's own board/data (developer self-reported numbers are notes only). Each score must map to the right model/checkpoint.
- license_class: ok = commercial use without special conditions; cond = commercial with conditions (user caps, revenue caps, use policies, attribution-naming, regional exclusions); no = non-commercial/research or no licence stated.

DO NOT edit models_merged.json or any research file. Write your findings to the file named in your assignment, as JSON:
```json
{"checker":"...","checked":<int items checked>,"findings":[
  {"repo":"org/name","field":"<field or scores.<bench>>","current":<value in merged>,"correct":<value you found or null to delete>,"evidence_url":"...","severity":"high|medium|low","note":"one line"}],
 "missing_models":[ /* full BRIEF-schema model objects, only for the coverage checker */ ],
 "summary":"short paragraph"}
```
Severity: high = wrong licence class, wrong model mapped to a score, score value off, non-official repo, params off by >10%; medium = wrong date by >2 weeks, wrong context, missing major fact; low = cosmetic. Report only real problems; verify each before reporting. Save the file incrementally. End with a short report: counts by severity and the most important problems.
