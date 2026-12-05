# Reference and claim check: "From SOP to Working Agent" (Vol. 106, Issue 29)

Checked 2026-12-05. Internal papers read from `chmltech-website/post/*.html`; external URLs fetched live; package versions checked with `pip index versions`; paper arithmetic recomputed; the code package (`/home/claude/work/chmltech-quote-agent.zip`) was unpacked and its 8 unit tests run (8 passed).

## A. References

| # | Reference | Status | Issue | Suggested correction |
|---|---|---|---|---|
| 1 | Lee 2026, Agent readiness..., 105(6) | OK | Title, vol/issue (105/6, Nov 12 2026) and slug match | none |
| 2 | Lee 2026, Agent security and identity..., 105(5) | OK | Matches (105/5, Nov 12 2026) | none |
| 3 | Lee 2026, Levels of autonomy..., 105(7) | OK | Matches (105/7, Nov 13 2026) | none |
| 4 | Lee 2026, Economics of agentic AI..., 105(8) | OK | Matches (105/8, Nov 13 2026) | none |
| 5 | Lee 2026, Evaluating AI agents..., 105(10) | OK | Matches (105/10, Nov 13 2026) | none |
| 6 | Lee 2026, Agent interoperability standards..., 105(4) | OK | Matches (105/4, Nov 12 2026) | none |
| 7 | Lee 2026, AI agents for small businesses..., Chmltech Insights | FIX (minor) | The post is dated **Apr 22, 2025, updated Nov 13, 2026**, and the related-articles card on this same page shows "Apr 22, 2025". The title and URL are correct. | `Lee, Q. F. (2025, updated 2026).` or `(2025)`. |
| 8 | Schluntz & Zhang (2024, Dec 19), Building effective agents | OK | Authors, date, title and URL are correct | none |
| 9 | OWASP (2025) LLM06:2025 Excessive agency | OK | Title and URL resolve | none |
| 10 | MCP (2026) Specification (version 2026-07-28), URL `/specification/latest` | FIX (minor) | `latest` currently serves 2026-07-28 (its schema link is `schema/2026-07-28`), but the link will move at the next revision. Ref [6] attributes the same specification to the Agentic AI Foundation. | Use `modelcontextprotocol.io/specification/2026-07-28`. Optionally make the author consistent with [6]. |
| 11 | MCP (2026) Migration guide: v1 to v2 | OK | The page title is "Migration Guide: v1 to v2 - MCP Python SDK". It says: "The `FastMCP` class has been renamed to `MCPServer`". | none |
| 12 | Lee 2026, The LLM should not do the arithmetic..., 106(17) | OK | Matches (106/17, Nov 27 2026) | none |
| 13 | Lee 2026, Agents, skills, and harnesses..., 106(12) | OK | Matches (106/12, Nov 21 2026) | none |
| 14 | OWASP (2025) LLM01:2025 Prompt injection | OK | Title and URL resolve. The page lists prompt injection first in the 2025 list. | none |
| 15 | OPC Canada with P/T commissioners (2023, Dec 7), Principles for responsible, trustworthy and privacy-protective generative AI technologies | OK | Title and date (2023-12-07) are correct. The page calls itself a "joint statement" with P/T signature blocks. | none |

**Ordering:** References are numbered in order of first citation ([1]–[7] Introduction, [8] §1, [9] §3.3, [10]–[11] §4.1, [12] §4.3, [13] §4.6, [14] §5.1, [15] §5.3). Every reference is cited, and no citation points to a missing reference. **OK.**

**Link outside the reference list:** The "Code package" link points to `../assets/journal/code/chmltech-quote-agent.zip`. That file is **not in the repo** (`assets/journal/code/` holds only `quote_appendix.py`). Add the zip before publishing, or the download will return 404.

## B. Claim-level issues

1. **Should fix: overstatement and wrong reference** (§7.3)
   > "And faster turnaround on routine quotes often wins work, which is usually worth more than the time saved [4]."

   [4] says labour time is "the easiest benefit to measure but often not the largest" and gives speed examples for AP, maintenance and customer replies. It says nothing about quotes winning work. [7] does say "Faster quotes often win more work".

   Suggested rewording: "And faster turnaround on routine quotes often wins work [7], a benefit that can be larger than the labour saving [4]."

2. **Should fix: rounding** (§7.3)
   > "...and at 50%, 15% and 35% it is 11.6 months."

   Δt = 9.25 min. Benefit = $19,980; net = $15,588; payback = 15,000/15,588 × 12 = **11.55 months, which rounds to 11.5**. The figure 11.6 comes from double rounding.

   Suggested rewording: "...it is 11.5 months." (The 65/10/25 case at 8.8 months and the 80/5/15 case at 7.0 months both check out.)

3. **Minor: count does not match the list** (Table 2)
   > "15 fields: customer, part, material, thickness, blank size, cut length, bends, weld minutes, finish, quantity, tolerance, lead time, certification, drawing present"

   Only 14 items are named. The code's `PartSpec` has 15 fields because blank length and blank width are separate.

   Suggested rewording: replace "blank size" with "blank length, blank width".

4. **Minor: garbled sentence** (§5.1)
   > "It uses three layers, each weaker than the next is strong:"

   Suggested rewording: "It uses three layers, ordered from weakest to strongest:"

5. **Minor: MCP description** (§4.1)
   > "MCP is an open protocol, built on JSON-RPC 2.0 messages, that lets applications expose tools, resources and prompts to language models in a standard way [10]."

   JSON-RPC 2.0 is confirmed. However, the specification says that *servers* offer tools, resources and prompts *to clients*, and that prompts are "templated messages and workflows for users", not for the model.

   Suggested rewording: "...that lets servers offer tools, resources and prompts to AI applications in a standard way [10]."

6. **Minor: slight overstatement** (§1)
   > "...a home-made evaluation in place of public benchmarks [5]"

   [5] keeps public benchmarks for shortlisting and uses the firm's own evaluation for the deployment decision.

   Suggested rewording: "...an evaluation built from the firm's own cases rather than reliance on public benchmarks [5]".

7. **Minor: formula label** (Table 10)
   > "Upkeep (3 h/month × $90/h) −$3,240"

   The total is correct, but the label leaves out ×12 months.

   Suggested rewording: "Upkeep (3 h/month × 12 × $90/h)", matching [7].

8. **Minor: paraphrase is a little loose** (§5.1)
   > "OWASP's mitigations: least privilege, deterministic checks on outputs and human approval for high-risk actions [14]"

   OWASP's item is "define and validate expected output formats" using deterministic code. This is acceptable as worded. If you want to be strict, write "deterministic validation of outputs".

## C. Claims verified as accurate (no change needed)

- **[8], Anthropic:**
  - Workflows are "LLMs and tools are orchestrated through predefined code paths". Agents "dynamically direct their own processes and tool usage".
  - "finding the simplest solution possible".
  - Invest "just as much effort" in the ACI as in HCI.
  - "Poka-yoke your tools. Change the arguments so that it is harder to make mistakes."
- **[9], OWASP LLM06:**
  - The root causes are excessive functionality, permissions and autonomy.
  - The first mitigation is "Minimize extensions", which matches "the first mitigation" in §3.3.
  - §5.2 matches "Minimize extensions/functionality/permissions", "Complete mediation" (authorization in downstream systems) and "Require user approval" (high-impact actions).
- **[14], OWASP LLM01:**
  - Ranked first.
  - "it is unclear if there are fool-proof methods of prevention" matches §5.1.
  - Least privilege and human approval for high-risk actions are both listed.
- **[10], MCP specification:**
  - `latest` uses the 2026-07-28 schema.
  - It states that it "uses JSON-RPC 2.0 messages" and lists Resources, Prompts and Tools.
  - Ref [6] gives the same description.
- **[11], MCP Python SDK:** FastMCP was renamed MCPServer in v2.
- **[15], OPC Canada:**
  - Dated Dec 7, 2023, and joint with the P/T commissioners.
  - The principles cited, "Limiting Collection, Use, and Disclosure", "Openness" and "Safeguards", exist under those names.
- **[7], AI Agents 101:**
  - Inputs: 40-person shop, 60 requests/week, 25 → 8 min, $45/h, 48 weeks.
  - Costs: 2,880 × $0.40 = $1,152, and 3 h/month × 12 × $90 = $3,240.
  - Results: $36,720 saved, $32,328 net, $15,000 set-up and 5.6 months payback all match. "Every request saves 17 minutes" is also correct.
- **[1]:**
  - "SOP is already most of an agent specification".
  - A shadow mode of 2–4 weeks, in which every disagreement is an agent error or an unwritten rule.
  - Data foundations, documented processes and a staged path.
- **[2]:** Identity, least privilege, deterministic authorization and human approval for irreversible actions.
- **[3]:** Per-action autonomy based on reversibility and impact. Reading "a quote commits a price, so a person approves" is a fair application of its Table 2.
- **[4]:** The cost-per-task model.
- **[5]:** "says little" about a firm's own task, and decisions should rest on own-case evaluation.
- **[6]:** MCP as the open integration standard.
- **[12]:** A tool-grounded design for OEE, where the LLM does no arithmetic.
- **[13]:** The harness as the runtime and control layer (loop, logs, approvals).
- **Paper arithmetic:**
  - Eq. (1)–(3) worked example: m = 1.413 kg, C_mat = $2.68, c_u = $11.30, lot cost $700.06, P = $910.08, $18.20/part. All correct.
  - Table 1 sums to 25. Eq. (8) gives 11.55 min, $24,948, $20,556 net and 8.8 months, all correct.
  - Test counts: Table 6 adds to 24 and 11 routine drafts. F = 11 matches `evaluate.py`. The 14-turn limit matches `agent.py`. There are 8 unit tests, and all pass.
- **Uncited facts:**
  - The CWB certifies fabricators to CSA W47.1 (correct).
  - `.example` is reserved by RFC 2606/6761 (correct).
  - 44W is a CSA G40.21 grade, and its density of 7850 kg/m³ is standard.
  - The press brake limit of 12 mm is presented as illustrative (fine).
  - PyPI has `mcp` 2.3.0 and `anthropic` 2.17.0; both are the latest versions and both exist.

## Summary of most important fixes
1. Add `chmltech-quote-agent.zip` to `assets/journal/code/` because the download link currently has no file behind it.
2. §7.3: re-cite "faster quotes win work" to [7] and soften "usually worth more" to "can be larger" [4].
3. §7.3: change the 50/15/35 payback from 11.6 to 11.5 months.
4. Ref [7]: the year should be 2025 (updated 2026). Ref [10]: pin the URL to `/specification/2026-07-28`.
5. Table 2: list "blank length, blank width" so the list has 15 fields. §5.1: fix "each weaker than the next is strong". §4.1: say that servers offer tools, resources and prompts to AI applications.
