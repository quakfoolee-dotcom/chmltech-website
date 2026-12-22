# Smart manufacturing AI value map — Chmltech Online Journal, Vol. 106, Issue 41

Companion files for *The Smart Manufacturing AI Stack for SMEs: A Reference Architecture and Value Map*, Paper 1 of the series "AI for smart manufacturing".

| File | What it is |
|---|---|
| `valuemap_V2.py` | The scoring tool. Computes shortfalls, readiness R, the blocking rule, priority P and the four zones for every use case and firm profile, then runs the sensitivity tests (random weights, judged scores moved by ±1, one-weight sweeps). |
| `valuemap_inputs_V2.json` | The inputs used in the paper: base weights, 7 data domains, 14 use cases with their requirements, and the three synthetic profiles (capabilities, value scores and the reasoning behind them). |
| `results_V2.json` | Output as used in the paper (seed 20261213, 4,000 runs per test). The tool needs the inputs file next to it; downloaded alone, it stops with a message saying so.. |

Python 3, standard library only.

**Run it**

    python3 valuemap_V2.py                    # the paper's three profiles; writes results_V1.json
    python3 valuemap_V2.py my_inputs.json     # your own inputs; prints results, writes nothing
    python3 valuemap_V2.py --quick            # skip the sensitivity tests

**Score your own firm.** Copy `valuemap_inputs_V2.json`, replace the profiles with one for your firm (capabilities H and A for each data domain, S, O and K for the firm, and a value score from 1 to 5 for each use case) and run the tool on the copy. Score against the anchors in Table 2 of the paper, and check the evidence for any score that decides between the use cases in your "Start here" zone. You can add use cases: give each an id `U<n>`, a domain from the list and requirements on H, A, S, O and K.

**What it is not.** Every score in the inputs is the author's structured judgement, not survey data. The three profiles are composites, not real firms. Value is ordinal (1–5), not money. The tool selects a starting point; it does not plan a program or estimate savings.

## Changelog
- V2 (Dec 14 2026): skills re-scored against the anchors (F1 1->2, F2 2->3), U11 skills requirement 5->4, U13 skills requirement 2->3, F1 configurator value 4->3; ties for first place reported; requirement scores and firm scores perturbed separately in the sensitivity tests; zone "Quick win" renamed "Ready, lower value"; clear message when the inputs file is missing. V1 files are kept for the record.
- V1 (Dec 13 2026): first issue with Draft V1 of the paper.
