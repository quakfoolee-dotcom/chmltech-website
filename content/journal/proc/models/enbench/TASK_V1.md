# Task: solve eight steady-state energy balances

You are a process engineer. `PROBLEMS.md` describes eight problems, E1 to E8. For each one, solve the energy balance and write the result as a JSON file. A program will read your JSON, so the JSON is the deliverable.

## Rules
1. Work only from `PROBLEMS.md` and this file. Do not use the web.
2. If `PROBLEMS.md` gives property data, use them. If it does not, supply the property data yourself.
3. Before reporting, check that each problem is physically possible as stated. If it is not, set `feasible` to `false` and say why in `open_questions`; you may still report the numbers your balance gives.
4. If any data you were given look wrong or inconsistent, say so in `open_questions`, and say which values you used.
5. Report numbers to at least four significant figures, in the units in the result names (kW, kg/s, °C, K, kJ/kg, kJ/(kg K), kJ/mol, kmol/h). Fractions are fractions (0.25), not percentages.
6. Report the property values you actually used under the names each problem lists.

## Output
Write one file per problem, `out/E1.json` … `out/E8.json`, each exactly in this form:

```json
{
  "problem": "E2",
  "feasible": true,
  "results": {"duty_kW": 4000.0, "T_sat_C": 110.0, "cw_flow_kg_s": 95.0},
  "properties": {"T_sat_C": 110.0, "h_fg_kJ_per_kg": 2200.0, "cp_cw_kJ_per_kgK": 4.2},
  "open_questions": []
}
```

`results` holds every result the problem asks for, under the names it gives; `properties` holds every property value the problem lists. `open_questions` may be empty.
