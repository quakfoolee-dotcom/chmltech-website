# Red-team review V1: "Build, Buy or Configure? Choosing How a Small Firm Gets Its First AI Agent" (Vol. 106, Issue 30)

Reviewer stance: hostile but fair. The paper was not edited. Sources checked: the paper JSON, `paper_v106_i30.py`, `routes.json`, `figs_p1.py`, the three PNGs, the draft PDF (17 pp.), the Paper 2 JSON, and the Paper 2 code package (`/home/claude/work/quote-agent`). All arithmetic was recomputed independently in Python. I also spot-checked vendor facts on the web (December 2026).

## 0. Arithmetic verdict (summary)

Every number in Table 4, the payback values, the Figure 2 end values, the $55,900 / about 3 months sensitivity, the Table 5 scores and the "$2,100" and "a little over half" claims is **arithmetically correct**. The problems are in the assumptions, in consistency with Paper 2, and in the logic that links the numbers to the recommendation.

| Quantity | Paper | Recomputed |
|---|---|---|
| B Buy = 2880 x (0.65x10 + 0.10x5)/60 x 45 | 15,120 | 15,120 |
| B Configure/Build (11.55 min) | 24,948 | 24,948 |
| Buy licence US$50 x 3 x 12 x 1.38 | 2,484 | 2,484 |
| Configure platform EUR50 x 12 x 1.60 | 960 | 960 |
| Model 2880 x 0.40 | 1,152 | 1,152 |
| Upkeep 2 h / 3 h x 12 x 90 | 2,160 / 3,240 | 2,160 / 3,240 |
| C3 Buy / Conf / Build | 18,932 / 26,056 / 28,176 | same |
| N3 Buy / Conf / Build | 26,428 / 48,788 / 46,668 | same |
| Payback Eq. (3) | 5.7 / 6.1 / 8.8 | 5.73 / 6.12 / 8.76 |
| Buy fully fitted: N3, payback | 55,900; about 3 mo | 55,912; 2.96 mo |
| Conf minus Build N3 | about $2,100 | 2,120 |
| Buy / Conf, Buy / Build | a little over half | 0.54, 0.57 |
| Table 5 S, Eq. (1) | 59 / 80 / 84 | 59.0 / 80.0 / 84.0 |

Eq. (2) and Eq. (3) are dimensionally sound: CAD + 3 x CAD/yr over 3 years gives CAD, and 12 x CAD / (CAD/yr) gives months. They are applied consistently with Table 4: Build has C_plat = 0 with platform folded into model use, and Buy has C_model = 0. Paper 2's Table 11 has the same 8.8-month Build payback.

---

## MUST FIX

### M1. The paper attributes "five controls" to Paper 2, but Paper 2 never defines them
- **Where:** Abstract ("the five controls that the companion build paper showed an agent needs"); Section 3.2 ("The companion paper found that an agent's safety rests on five controls"); Table 3 caption; Conclusions ("The five controls of Table 3").
- **Problem:** Paper 2 contains no list of five controls and no C1 to C5 labels. A text search of the Paper 2 JSON finds no "five controls" and no "C1". The controls are a reasonable synthesis of Paper 2's design rules: no send tool, write tools re-check rules and price, checks on the original request, logging, and the harness fallback. But "found" and "showed an agent needs" overstate what Paper 2 says. Paper 2 tested one build. It did not show that every agent needs these controls. The synthesis also drops a control Paper 2 stresses: the **least-privilege service account**, which can read the inbox but not send (Paper 2, Section 5).
- **Fix:** Abstract: "...whether a route lets the firm enforce five controls drawn from the companion build paper, from having no tool that can send to checking the original request on the server." Section 3.2: "The companion paper's build relies on controls that do not depend on the model behaving well [1], consistent with this journal's security paper [15]. This paper groups them as five controls, C1 to C5 (Table 3)." Also consider adding to C1 "...and no credential that can" (see S8).

### M2. Table 3 and Section 2.3 overstate what Paper 2 achieved
- **Where:** Table 3, Build column (C1 to C3 "Yes"); Section 2.3 ("...a harness and 21 tests before it could be trusted with drafts, and two rounds of independent review found weaknesses that the first version missed").
- **Evidence from Paper 2:** The abstract says "each round of fixes narrowed that gap without closing it". The Limits section says "Rules partly see the model's version... can still produce a draft that should have been escalated". Table 9 reports "Live model on the answer key: **Not yet run**". The reviewer was "an AI agent with no part in writing either". The second round found weaknesses in the *second* version, not only the first.
- **Fixes:**
  - Table 3, Build: C1 "Yes, if built"; C2 "Yes, if built"; C3 "Yes, if built; narrows but does not close the gap between the email and the model's reading [1]". This also removes the odd asymmetry with C4/C5, which already say "Yes, if built".
  - Section 2.3 replacement: "The companion paper's reference build needed a pricing engine, a rules engine, checks on the original request, a harness and 21 unit tests before it was ready for a shadow trial, and two rounds of independent red-team review, by an AI agent, found weaknesses in its first two versions; each round of fixes narrowed the gap without closing it [1]."

### M3. The scoring method picks Build, the paper recommends the hybrid, and the stated reason fails the arithmetic
- **Where:** Section 6.2 ("Build scores highest, but only because the weights assume the skills can be found").
- **Evidence:** Build already scores 2 on skills. Lowering it to 1 gives Build **82**, still above Configure's 80. Doubling the skills weight to 20 and setting portability and time-to-value weights to 0 gives Build 80 and Configure 79. Skills are not the reason Build wins. Other one-point judgments change the result more than skills do:
  - **Three-year value** is scored Configure 5 and Build 4. The two values are $2,120 apart (4%), and the text itself calls that gap "well inside the uncertainty". Scoring both 5 gives Build **87** against Configure 80.
  - **Process fit** is scored Configure 4 and Build 5. Yet the cost model gives Configure "Full fit: a draft saves 17 minutes", the same as Build. Scoring Configure 5 for consistency gives **84 against 84**.
  - The hybrid that is actually recommended (a builder plus an owned rules server) is not a scored column.
- **Fix (choose one, state it, and show the numbers):**
  - (a) Add a fourth column, "Configure + own server (hybrid)", and score it. Set its skills score to reflect the code in the rules server: the Paper 2 engine plus server is about 620 lines, plus 318 lines of tests.
  - (b) Make the scores consistent with the cost model: Configure fit 5, and three-year value 5 for both. Then state: "Configure and build tie on the default weights (84 each); the deciding questions are practical..."
  - (c) Keep the scores and replace the sentence with: "Build scores highest, by 4 points, a margin smaller than a one-point change in any heavily weighted score. For a 40-person shop with no developer..."
  - Delete "only because the weights assume the skills can be found" in every option.

### M4. The rule-out rule is stated three different ways, and a strict reading eliminates Configure
- **Where:** Section 3.1 ("a route scoring 1 on control should be ruled out"); Section 3.2 ("one that fails C1 is not [ready]"); Conclusions ("A route that cannot provide them [the five controls] is ruled out, whatever its demonstration shows").
- **Problem:** Under the Conclusions wording, plain Configure (Table 3: C2 and C3 "Partly") and Buy (C3 "No") are both ruled out, and only Build survives. That contradicts the recommendation. Under the Section 3.1 wording, Buy, which scores 2 on control, survives.
- **Fix:** Use one rule everywhere: "A route that fails C1 is ruled out. A route that cannot provide C2 and C3 itself is acceptable only if its write step calls a server the firm owns that does." Replace the Conclusions bullet with: "**Test control before features.** A route that can send, approve or discount on its own is ruled out; the rule checks a route lacks can be added through a small server the firm owns."

### M5. Wrong citation for the Microsoft 365 Copilot price, and the SMB price is outdated
- **Where:** Section 2.1 ("Microsoft lists Microsoft 365 Copilot at US$30 per user per month, paid yearly [5]"); Section 6.1 ("within the range of published per-user AI add-ons [5]").
- **Problems:**
  - (a) Ref [5] is titled "Microsoft Copilot Studio: Plans and pricing" and its URL is the Copilot Studio page, not the Microsoft 365 Copilot plan page. In the build script, the key `m365` points to the Copilot Studio URL.
  - (b) Microsoft launched **Microsoft 365 Copilot Business at US$21 per user per month** for SMBs in December 2025 (Microsoft 365 blog, 2 Dec 2025: "For just USD21 per user per month, Copilot Business..."). A paper for small firms that quotes only the US$30 enterprise price is out of date and unfair to the Buy route.
  - (c) One price cannot support "within the range". A range needs both ends cited.
- **Fix:** Replace ref [5] with the Microsoft 365 Copilot plans page and add the Copilot Business announcement. New text: "Microsoft lists Microsoft 365 Copilot Business, for smaller organizations, at US$21 per user per month and the enterprise plan at US$30, both paid yearly [5, 5a]." For Section 6.1, either cite a top-of-range source, or reword: "assumed at US$50 per user per month for three users, above the published Microsoft 365 Copilot prices to allow for a vertical add-on". Effect on the model: at US$21, Buy's licence is 1,043 CAD/yr and N3 is about 30,750. The conclusion does not change.

### M6. The Buy option is assumed to reproduce the 65/10/25 route mix it has no way to enforce
- **Where:** Section 6.1 Buy bullet; Table 4 note.
- **Problem:** Buy "cannot apply the shop's own pricing rules". Table 3 says it rarely enforces C2 and does not enforce C3. Yet B_Buy credits it with the same 25% escalations and 10% clarifications as the rules-based routes, with 0 and 5 minutes saved. Without the rules, either nothing is escalated, in which case the estimator must check every draft against the rules and review time rises, or the estimator triages by hand. The option is also not shown to pass C1, and by Section 3.2's own test an option that fails C1 should not be costed at all.
- **Fix:** Add to the Buy bullet: "It is assumed to pass C1 (drafts only, released by a person). Because it cannot apply the routing rules, the estimator screens every draft for escalation conditions; the 10 minutes saved per draft is net of that screening." Also give the break-even: **Buy matches Configure's three-year net benefit only if a draft saves 15.3 minutes** (computed). That is a more useful number than the dotted line.

### M7. "Fit decides value" is an input to the model, but the paper presents it as a finding
- **Where:** Abstract ("Process fit, not licence price, decides the result"); Figure 2 caption ("Fit, not price, separates the outcomes"); Conclusions bullet 1.
- **Problem:** The 10-versus-17-minute gap is assumed, so the conclusion is built into the inputs. Fit also counts twice in Table 5: once as Process fit (weight 20) and again through Three-year value (weight 15), which is driven by the same minutes. One assumption therefore drives 35% of the weight.
- **Fix:** Abstract: "In this illustrative case the difference in minutes saved per draft, an assumption the firm should measure, outweighs the difference in licence price." Figure 2 caption: "...With these assumptions, the minutes saved per draft separate the outcomes more than licence price does." Add one sentence to Section 6.2 noting the double count, or define Three-year value as excluding fit.

---

## SHOULD FIX

### S1. The Configure costs favour the hybrid
- **Where:** Section 6.1 Configure bullet; Table 4.
- **Problem:** Configure includes "a small rules and pricing server owned by the shop". That server is most of what Paper 2's $15,000 paid for: the pricing engine, rules engine, original-request checks and tests. Yet Configure's setup is $10,000, its upkeep (3 h/month) equals Build's even though it has two systems to maintain (builder plus server), and the server's hosting is not costed, while Build's $0.40 is "including hosting".
- **Computation:**
  - Configure minus Build N3 = (15,000 - 10,000) - 3 x 960 = **2,120**. So **Configure beats Build only if its setup is more than $2,880 cheaper**, given equal upkeep.
  - At Configure setup $15,000 and upkeep 4 h/month, N3 = **40,548**, about $6,100 below Build.
- **Fix:** State the break-even in the text: "Configure finishes ahead only because its setup is assumed $5,000 lower; if the saving is under about $2,900 (three years of builder fees), build finishes ahead." Also state whether the $0.40 per request covers hosting the rules server in Configure. Better still, add a line for it (for example $20/month, CAD 240/yr).

### S2. Table 3 is unfair to Buy, and "cannot" is too absolute
- **Where:** Table 3, Buy C2 ("Rarely: the firm cannot add its own checks inside the vendor's agent"). The cell says both "Rarely" and "cannot".
- **Problem:** Several built-in agent platforms let the firm add its own actions that call external APIs or flows. Salesforce Agentforce custom actions can call Flow or Apex. Microsoft 365 Copilot agents can be extended with API actions and connectors through Copilot Studio. A custom action can therefore call the firm's own rules server, which is exactly the hybrid. The line between Buy and Configure also blurs: Copilot Studio is filed under Configure but extends a Buy product.
- **Fix:**
  - C2, Buy: "Sometimes: possible where the vendor allows custom actions or webhooks that call the firm's own server; often limited to higher plans".
  - C3, Buy: "Rarely, unless a custom action calls the firm's own server".
  - Add to the note: "The line between buy and configure is blurring: several suites now include a builder (for example Copilot Studio with Microsoft 365 Copilot)." In Figure 1, the dashed arrow from Buy to Hybrid already implies this. Make the table match the figure.

### S3. The decision tree does not match the text or the recommendation
- **Where:** Figure 3 (fig2.png) and Section 7.
- **Problems:**
  - (a) The **core-process question (Q4) is asked only when existing software has no agent.** A shop whose existing agent does not fit (Q2 = no) is never asked whether the process is core. Paper 2 says faster quotes win work, so quoting probably *is* core.
  - (b) **Build bypasses the maintenance question.** Yet Section 2.3 ("who maintains the code when the partner has moved on") and Section 6.2 ("who will maintain the agent in year two") call maintenance the deciding question.
  - (c) The "Wait" leaf says "or buy only what fits", but it is reached only after the firm has found that what it could buy does *not* fit.
  - (d) The Buy leaf does not offer "buy plus own server", although Figure 1 shows Buy, plus the boundary, moving to Hybrid.
  - (e) Q2 ("apply your rules, stay in draft mode and log every step") covers C1, C2 and C4 but not C3 or C5.
- **Fix:** Route Q2 = no to Q4. Route Q4 = yes to Q3 as well, so that maintenance is asked before both Build and Configure, with Q3 = yes leading to Build if the process is core and Configure otherwise. Relabel Wait: "Wait: document the procedure and clean the data; revisit in six months or when a product passes the control test". Optionally relabel the Buy leaf "Buy (add your rules server if it can call one): pilot in draft mode". Update the alt text to match.

### S4. The Canadian data section omits the governing laws and the jurisdiction question
- **Where:** Section 4.
- **Problems:**
  - (a) No statute is named. For a Vancouver shop, **BC's PIPA** governs most of its handling of personal information, and PIPEDA governs cross-border commercial transfers. Alberta has a substantially similar PIPA.
  - (b) **Quebec's Law 25** requires a privacy impact assessment before personal information is communicated outside Quebec. Any firm with Quebec customers or staff must know this.
  - (c) Storage location is not the same as legal jurisdiction. Data stored in Canada by a US-headquartered provider can still be subject to foreign legal process.
  - (d) There is no "not legal advice" line.
- **Accuracy check:** The storage-versus-processing point is stated accurately. The Microsoft blog's 3 April 2026 editor's note does say local inferencing for Canada will "follow in 2027". The blog calls this "local inferencing", while the paper says "in-country processing". Align the term.
- **Suggested insertion after paragraph 2:** "Canadian private-sector privacy law (PIPEDA, and the substantially similar laws of British Columbia, Alberta and Quebec) generally allows personal information to be processed outside Canada, but the firm remains accountable for it, must protect it by contract and should tell people it may be processed abroad. Quebec's law additionally requires a privacy impact assessment before personal information leaves the province. Storage location is also not the same as jurisdiction: a provider based outside Canada may be subject to its home country's legal orders. Public-sector and some commercial customers impose stricter residency terms by contract. This section is general information, not legal advice."

### S5. Notation clash: C_3 (three-year cost) against C3 (control 3)
- **Where:** Eq. (2), Table 4 ("Three-year cost C3, Eq. (2)"), against Table 3 and Section 3.2 ("C2 and C3").
- **Problem:** In the PDF text layer and in plain reading, "C3" means both a control and a cost.
- **Fix:** Rename the cost to K_3 or TCO_3, and update Eq. (2), the N_3 definition and the Table 4 row.

### S6. Time to value is missing from the cost model
- **Where:** Eq. (2) and (3), Figure 2.
- **Problem:** All three curves start earning at month 0. In practice Build takes longer to deliver than Configure, and Configure longer than Buy, and every route has a 2 to 4 week shadow trial with no savings.
- **Computation:** With a fixed 36-month horizon from the decision, a 3-month build gives Build N3 of about 41,500. A 2-month configure gives Configure about 45,500. Buy with 0.5 months gives about 26,000.
- **Fix:** Add a sentence: "The model starts savings at month 0; each month of delivery and shadow trial costs about (B - running cost)/12, roughly $1,700 for configure or build and $900 for buy." Or add a delivery-delay term to Eq. (3).

### S7. "Buy pays back fastest" is a near-tie
- **Where:** Section 6.1, paragraph after Table 4.
- **Fix:** "Buy and configure pay back in about six months (5.7 and 6.1) and build in about nine..."

### S8. The C1 test and the pitfalls miss credentials and connector scopes
- **Where:** Section 3.2, test paragraph; Section 5 pitfalls.
- **Problem:** In builders and suites, the connector's OAuth grant often bundles read and send (mail "modify" or "send" scopes). An agent with no visible send action may still hold a token that can send. Paper 2 relies on a read-only service account. Paper 1 never says so.
- **Fix:** In the C1 test, add: "...and check the permissions of the account or connector the agent uses: it should be able to read the inbox but not send from it, as in the companion build [1]." Add the same as a vendor question in Table 6, for example as part of question 1.

### S9. The tampering and fallback tests are not explained for non-code routes
- **Where:** Section 3.2.
- **Problem:** Paper 2 calls `create_draft_quote` directly, "as a fully compromised model would". An SME owner on a builder will not know how to do that.
- **Fix:** "For C2 and C3, send the firm's server (or the builder's write step, via its test or webhook URL) a request that should be escalated, with one field changed, and confirm the draft is refused [1]. For C5, run the trial with an invalid model API key and confirm the request reaches a person."

### S10. Missing competing-interest statement, and heavy self-citation
- **Where:** No disclosure section. 7 of 22 references are the author's own: [1], [13], [15], [19], [20], [21], [22].
- **Problem:** The recommendation (rent the agent, own a small server, usually through "a partner") describes a service the author's firm offers. Without a disclosure, a hostile reader will call it an advertisement.
- **Fix:** Add "Competing interests: The author's firm, Chmltech Ltd., provides AI consulting and implementation services, including agent builds. No vendor named in this paper was consulted or paid for inclusion." Consider adding one or two independent sources on build versus buy or TCO.
- **Basis:** Background knowledge about the author's firm, not anything stated in the paper.

### S11. The Salesforce price may mislead
- **Where:** Section 2.1 ("Salesforce now sells its CRM editions under the Agentforce name, from a Starter Suite at US$25 per user per month [6]").
- **Problem:** Read next to "agents", this implies an agent for US$25. Agent actions on Salesforce are, to my knowledge, metered separately (Flex Credits, per action) and may need higher editions. Please re-verify on [6].
- **Fix:** "...from a Starter Suite at US$25 per user per month, with agent use typically metered separately by action or credit [6]."

### S12. Build-route overclaims
- **Where:** Section 2.3 ("a firm that builds its tools once is not tied to one framework or model"); Introduction ("Most of the software small firms already pay for now advertises agents"); Section 2.4 ("the few hundred lines that matter").
- **Fixes:**
  - "...is much less tied to one framework or model, although client support for MCP features and authentication still varies".
  - "Much of the software...".
  - "...keeps code to the rules and pricing server, about 600 lines in the companion package, plus its tests". Measured: `quote_engine.py` 414 + `server.py` 205 lines; tests 318.

---

## NICE TO HAVE

1. **Figure 1 (fig1.png):**
   - The Hybrid box is drawn at the same effort as Configure (x = 430 to 630) and slightly *above* Build on control (y = 52 against Build's 64). That implies the hybrid gives more control than a build, at no extra effort. Shift Hybrid right of Configure and to the same height as Build or slightly lower.
   - The alt text says "dashed arrows from buy and configure labelled add the boundary", but only the Configure arrow carries the label. Either label both or change the alt text to "...with dashed arrows from buy and configure; the configure arrow is labelled add the boundary".
2. **Figure 2 (fig3.png):**
   - Values match Table 4 and the alt text: 26.4k, 48.8k, 46.7k, 55.9k, and starts at -5k, -10k, -15k.
   - Consider marking the payback crossings (5.7, 6.1, 8.8 months), and noting in the caption that the lines assume full savings from month 0 (see S6).
   - Work-folder hygiene: fig2.png and fig3.png and their internal SVG ids (`fig-2` is the tree, `fig-3` is the cash chart) are swapped relative to the paper's numbering. The website copies in `content/journal/figures/<slug>/` are correctly mapped (fig2.svg is the cash chart, fig3.svg is the tree). Rename the work files to prevent a future mix-up.
3. **PDF layout:** Table 4 breaks across pages 10 and 11, leaving the payback row orphaned and an empty-looking row at the foot of page 10. Keep the table together.
4. **MIT NANDA figure:** "roughly two-thirds against one-third" follows press coverage. The phrase widely reported from the report, "internal builds succeed only one-third as often", is ambiguous, and the report measures "success" and "deployment" differently. Suggested wording: "about twice as often (roughly 67% against 33%, as widely reported)". The reference URL is a law firm's hosted copy (webberwentzel.com). Prefer the MIT NANDA source or note "copy hosted by".
5. **Metering details worth one clause:** Zapier MCP tool calls consume plan tasks. Built-in agents may draw on metered credits beyond the per-user licence, so "included in licence" in Table 4 is an assumption and should say so. "Paid yearly" licences mean an annual commitment, so a firm should trial before committing. n8n Community edition is under a "sustainable use" licence, not an OSI open-source licence (fine for internal business use).
6. **Missing SME pitfalls (add a short list in Section 5 or 7):**
   - Staff adoption: the estimator must trust and actually review drafts, and a reviewer who rubber-stamps defeats C1.
   - Annual-commitment and minimum-seat or edition requirements: Copilot needs a qualifying plan, and some agent add-ons need higher CRM editions.
   - Who is liable for a wrong quote.
   - Employees running agents on personal accounts (shadow AI).
   - Backups and exports of builder workflows.
   - Prompts sent from a builder to a third-party model under a separate data agreement (bring-your-own key).
7. **Jargon:** Define on first use "shadow trial", "answer key", "webhook", "escalation", "execution" (n8n's billing unit) and "credits". The paper uses them assuming readers know Paper 2.
8. **Currency labelling:** Section 6 mixes "$" and "CAD". Add "(all $ figures CAD unless marked US$ or EUR)" once in Section 6.1.
9. **Upkeep rate:** The paper uses $90/h for upkeep against $45/h for estimator time, correctly from Paper 2. Say why in one clause: "partner or skilled time".
10. **Exchange rates:** 1.38 CAD/USD and 1.60 CAD/EUR are applied correctly. Label them "December 2026, rounded" and note that a ±10% FX move changes Buy's three-year cost by about ±$745 and Configure's by about ±$290, which is immaterial.
11. **Vendor-fact re-verification before publication:** Copilot Studio (25,000 credits for US$200 per pack per month; US$0.01 per credit pay-as-you-go), Zapier (from US$19.99/month annual), n8n (EUR20 Starter annual, 2,500 executions; EUR667 Business self-hosted), Microsoft Agent Framework 1.0 date, and Salesforce Starter US$25. I verified only the Microsoft 365 Copilot price items (M5) and the Canada processing timeline (correct).

---

## Paper 2 consistency checklist

| Item | Paper 1 | Paper 2 | Status |
|---|---|---|---|
| Volume | 2,880/yr; 60/wk x 48 | 60/wk x 48 = 2,880 | OK |
| Minutes | 25 before; 17 per draft, 5 per clarification, 0 per escalation | same | OK |
| Route mix | 65/10/25 | 65/10/25 (assumed) | OK |
| Rate | $45/h; upkeep $90/h, 3 h/mo | same | OK |
| Setup / model | $15,000; $0.40 "including hosting" | $15,000; $0.40 "model and platform use" | OK. Use Paper 2's wording |
| Payback (Build) | 8.8 mo | 8.8 mo | OK |
| Nine tools | yes | 9 (6 read, 3 write) | OK |
| 21 tests | "21 tests before it could be trusted with drafts" | 21 unit tests; live model not yet run | **Overclaim (M2)** |
| Two rounds of review | "independent review found weaknesses the first version missed" | AI-agent reviewer; found weaknesses in v1 and v2; gap narrowed, not closed | **Fix wording (M2)** |
| Five controls C1 to C5 | "the companion paper found" | not defined as such | **Misattribution (M1)** |
| Tampering test | escalation request, one field changed, draft refused | 16 one-field tamperings on escalation requests, called directly | OK; explain how to run it without code (S9) |
| Service account (read, not send) | absent | central control | **Add (S8)** |
