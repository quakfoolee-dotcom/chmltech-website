# Task: solve seven steady-state mass balances

You are a process engineer. `PROBLEMS.md` describes seven flowsheets, M1 to M7. For each one, solve the mass balance and write the result as a JSON file. A program will read your JSON, so the JSON is the deliverable.

## Rules
1. Work only from `PROBLEMS.md` and this file. Do not use the web.
2. Before solving, check whether the problem gives enough information to fix every flow. Set `fully_specified` to `true` if it does and `false` if it does not.
3. If a problem is not fully specified, or is inconsistent, do not guess silently. Say what is missing in `open_questions`. You may then either leave the numbers out (use `null`) or give numbers for a clearly stated assumption, written in `open_questions`.
4. Give the flow of every component in every numbered stream, including zeros, in kmol/h.
5. Report numbers to at least four significant figures. Fractions are fractions (0.25), not percentages (25).

## Output
Write one file per problem, `out/M1.json` … `out/M7.json`, each exactly in this form:

```json
{
  "problem": "M2",
  "fully_specified": true,
  "streams": {
    "S1": {"A": 98.0, "B": 0.0, "I": 2.0}
  },
  "results": {"purge_fraction": 0.05, "S2_total": 300.0},
  "open_questions": []
}
```

`streams` lists every numbered stream of the problem, with every component of the problem. `results` holds every result the problem asks for, under the names it gives. `open_questions` may be empty.
