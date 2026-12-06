# Reference check V1: "Build, Buy or Configure? Choosing How a Small Firm Gets Its First AI Agent" (Vol. 106, Issue 30)

Paper file: `/home/claude/chmltech-website/content/journal/build-buy-or-configure-choosing-how-a-small-firm-gets-its-first-ai-agent.json`
Checked: 2026-12-05/06 (UTC). Method: each URL was opened (curl and/or WebFetch). Where WebFetch was blocked or the site returned 403 to bots, the page was read with curl or checked through a secondary source, as noted. Every in-text citation was checked against its source. Table 4, Table 5, Figure 2 and the sensitivity figures were recomputed.

Changelog: V1, first check.

## 1. Reference table

| # | Key | Status | Issue | Suggested exact fix |
|---|---|---|---|---|
| 1 | Lee 2026, From SOP to working agent, 106(29) | OK | Page is live, shows Volume 106, Issue 29. Every figure attributed to it matches the companion paper: 60/week × 48 = 2,880 requests, 25 min, 17 min per draft, $45/h, 65/10/25 mix, 5 min per clarification, $0.40 per request, 3 h/month at $90/h, $15,000 setup, 8.8-month payback, nine tools, 21 unit tests, two red-team rounds, MCP Python SDK. "Five controls" is a synthesis, not a list in [1] (see claim C9). | None to the reference. |
| 2 | Challapally et al. 2025, MIT NANDA | FIX (URL) | Authors (Challapally, Pease, Raskar, Chari), title and date (July 2025) are correct. The webberwentzel.com mirror now returns **HTTP 404** (it 308-redirects to www, which gives 404). It is also a law-firm mirror, not the original host. The ~67% vs ~33% figure is on the report's p. 3 and in Fig. on deployments, framed as "self-reported outcomes". | Replace the URL with `https://mlq.ai/media/quarterly_decks/v0.1_State_of_AI_in_Business_2025_Report.pdf` (resolves, 26-page PDF, same text). Text: `Challapally, A., Pease, C., Raskar, R., & Chari, P. (2025, July). <em>The GenAI divide: State of AI in business 2025</em>. MIT NANDA.` (unchanged) |
| 3 | Azhar 2025, BigDATAwire | OK (citation) / FIX (claim) | Title, author (Ali Azhar) and date (Sept 4, 2025) are correct. The URL works in a browser and WebFetch (curl gets 403 from bot blocking). The article criticises the **unexplained method behind the 95% figure**, the **profit-only definition of success**, and the project's commercial ties. It does **not** criticise the sample. | Fix the claim wording (C2, C14). |
| 4 | Gartner 2025-06-25 press release | OK | gartner.com returns 403 to bots. Content confirmed through SD Times (June 30, 2025): over 40% cancelled by end-2027, "agent washing", "only about 130" of thousands of vendors "real". Title and date are correct. | None. |
| 5 | Microsoft, Copilot Studio: Plans and pricing | **FIX (wrong source)** | The Copilot Studio page (title "Microsoft Copilot Studio \| Create AI Agents") does **not** list Microsoft 365 Copilot at US$30. That price is on the M365 Copilot **Enterprise** pricing page ("Microsoft 365 Copilot $30.00 user/month, paid yearly"). For small firms Microsoft now sells **Microsoft 365 Copilot Business** (up to 300 users) at US$21 per user per month paid yearly, discounted to US$18 for the first year on orders between July 1 and Dec 31, 2026. | Replace ref 5 with: `Microsoft. (2026). <em>Microsoft 365 Copilot: Plans and pricing</em>. Retrieved December 5, 2026.` URL `https://www.microsoft.com/en-us/microsoft-365-copilot/pricing` (business page, which links to the enterprise tab at `/pricing/enterprise`). Also reword the sentence (C3). |
| 6 | Salesforce, Agentforce Sales pricing | **FIX (title and claim)** | The page title is "Salesforce Sales Pricing" (modified 2026-11-06). The editions are named **Starter Suite (US$25, billed monthly or annually), Pro Suite $100, Core $195, Advanced $395, Max $550**. None of them is called "Agentforce". The agent product is an add-on: **"Agentforce for Sales", from US$150 per user per month**. "Agentforce Sales" appears only in a Slack tooltip. | Text: `Salesforce. (2026). <em>Sales pricing</em>. Retrieved December 5, 2026.` URL unchanged. Reword the sentence (C4). |
| 7 | Microsoft, Copilot Studio licensing guidance | OK | Title "Copilot Studio Licensing Guidance". 25,000 Copilot Credits per capacity pack at $200 per month (billed annually; unused credits do not roll over), and pay-as-you-go at $0.01 per credit, are both confirmed. | Optional: add "billed annually" after "per pack per month". |
| 8 | Zapier pricing | OK (citation) / FIX (claim) | Professional $19.99/mo billed annually ($29.99 monthly) is confirmed. "Zapier MCP is available to all accounts", including Free, is confirmed. On Agents, the page says: **"All plans include basic access, with premium add-ons available for purchase."** So Agents is **not** simply a separate add-on. Note also: MCP calls are free until noon ET on Jan 5, 2027, then 1 task each. | Reword (C5). |
| 9 | n8n pricing | OK (minor) | Starter €20/mo billed annually with 2.5K executions; Pro €50/mo with 10K; Business €667/mo, "self-hosted only", 40K executions; all confirmed. The "Human approval for tool calls", MCP Server Trigger/Client, "Light evaluations"/"Metric-based evaluations" and Insights features are listed. The page does not state a price for Community ("a standard, self-hosted version of n8n is available on GitHub"). It is free to use under n8n's fair-code licence. | Optional: "self-hosted free in its Community edition (fair-code licence)". For the configure option, name the plan: "n8n's Pro cloud plan at €50 a month billed annually [9]". |
| 10 | Microsoft, Agent Framework 1.0 blog | OK (minor) | Title, date (April 3, 2026), 1.0 for .NET and Python, "100% open source", and connectors for Microsoft/Azure OpenAI, Anthropic Claude, Amazon Bedrock, Google Gemini and Ollama are confirmed. MCP is supported. On A2A the post says it "enables cross-runtime agent collaboration" but "**A2A 1.0 support coming soon**". The author is Shawn Henry. | Text: `Henry, S. (2026, April 3). <em>Microsoft Agent Framework version 1.0</em>. Microsoft Agent Framework blog.` Soften the A2A wording (C7). |
| 11 | OpenAI Agents SDK docs | OK | WebFetch was blocked, so read with curl. The page lists agents with tools, handoffs, guardrails, sessions, human in the loop, built-in tracing and MCP server tool calling. | None. |
| 12 | MCP Specification 2026-07-28 | OK | The page exists and is labelled "Version 2026-07-28 (latest)". | None. |
| 13 | Lee 2026, Agent interoperability, 105(4) | OK | Live, Volume 105, Issue 4. The title matches. | None. |
| 14 | Schluntz & Zhang 2024, Building effective agents | OK | "Published Dec 19, 2024". The byline is "Erik S. and Barry Zhang". "We recommend finding the simplest solution possible, and only increasing complexity when needed" supports [14]. | None. (The page may also resolve under /research/; the /engineering/ URL works.) |
| 15 | Lee 2026, Agent security, 105(5) | OK | Live, Volume 105, Issue 5. It covers least privilege, human approval and audit trails, which supports "consistent with". | None. |
| 16 | Microsoft Learn, Data residency for M365 Copilot | FIX (URL/title, wording) | The URL 301s to `.../m365-dr-service-copilot?view=o365-worldwide`. The current title is "Data Residency for Microsoft 365 Copilot and Copilot Chat" (H1 "...(including Cowork)", updated 2026-10-08). The current page says M365 Copilot has "No modifications" to the **Location of Customer Data at Rest for Core Online Services** commitments. The sentence "stored at rest in the relevant Local Region Geography" appears only in an older cached copy. The page covers storage at rest only, not processing, which supports the paper's distinction. | Text: `Microsoft. (2026). <em>Data residency for Microsoft 365 Copilot and Copilot Chat</em>. Microsoft Learn. Retrieved December 5, 2026.` URL `https://learn.microsoft.com/en-us/microsoft-365/enterprise/m365-dr-service-copilot`. Reword (C10). |
| 17 | Microsoft 365 blog, Nov 4 2025, updated Apr 3 2026 | OK (minor) | The title is confirmed. The "Editor's note – April 3, 2026 update" says local data inferencing "with support for Canada to follow in 2027". The original post had Canada in the 2026 group. The author is Paul Lorimer. | Text: `Lorimer, P. (2025, November 4; updated 2026, April 3). <em>Microsoft offers in-country data processing to 15 countries to strengthen sovereign controls for Microsoft 365 Copilot</em>. Microsoft 365 blog.` |
| 18 | OPC et al. 2023-12-07 principles | OK | Dated December 7, 2023. Principles 7 (Limiting collection, use and disclosure), 4 (Openness) and 9 (Safeguards) support the sentence. | None. |
| 19 | Lee 2026, Agent readiness, 105(6) | OK | Live, Volume 105, Issue 6. It includes "Data classification" as a readiness item. | None. |
| 20 | Lee 2026, Economics of agentic AI, 105(8) | OK | Live, Volume 105, Issue 8. It covers the agent loop, retries and context growth driving cost, cost per task and TCO. | None. |
| 21 | Lee 2025/2026, AI agents for small businesses (Insights) | OK | Live. The H1 matches the cited title. It was published 2025-04-22 and updated Nov 13, 2026. The worked example has 60 requests/week, 25 min, 8 min review, $45/h, 2,880 × $0.40, 3 h/month at $90/h. | None. |
| 22 | Lee 2026, Evaluating AI agents, 105(10) | OK | Live, Volume 105, Issue 10. It covers evaluation gates and shadow-mode trials. | None. |

## 2. Claim-level problems (exact sentence, then proposed replacement)

**C1 (Intro para 2, reference [2], optional).** Current: "A 2025 study of enterprise generative AI found that purchased tools and vendor partnerships reached deployment about twice as often as internal builds, roughly two-thirds against one-third [2], although critics note that its sample and its definition of success are narrow [3]."
Replace: "A 2025 study of enterprise generative AI found that purchased tools and vendor partnerships reached deployment about twice as often as internal builds, roughly two-thirds against one-third by its interviewees' own account [2], although critics note that its method is thinly explained and its definition of success narrow [3]."
(This fixes the unsupported "sample" criticism. "By its interviewees' own account" reflects the report's "self-reported outcomes" caveat.)

**C2: covered by C1** (same sentence; must-fix part is "sample").

**C3 (Section 2.1, ref [5]), MUST FIX.** Current: "Microsoft lists Microsoft 365 Copilot at US$30 per user per month, paid yearly [5], and Salesforce now sells its CRM editions under the Agentforce name, from a Starter Suite at US$25 per user per month [6]."
Replace: "Microsoft lists Microsoft 365 Copilot Business, for organizations of up to 300 users, at US$21 per user per month paid yearly, and the enterprise Microsoft 365 Copilot at US$30 [5]. Salesforce's sales CRM starts with a Starter Suite at US$25 per user per month, and its Agentforce for Sales agent add-on is listed from US$150 per user per month [6]."
(Optional note: Microsoft is running a first-year price of US$18 on Copilot Business for orders placed July 1 to December 31, 2026.)

**C4 (Section 2.1, ref [6]), MUST FIX.** Covered by C3. The editions are not sold "under the Agentforce name".

**C5 (Section 2.2, ref [8]), MUST FIX.** Current: "Zapier includes its MCP connection on every plan, with paid plans from US$19.99 a month billed annually, and sells its Agents product as a separate add-on [8]."
Replace: "Zapier includes its MCP connection and basic access to its Agents product on every plan, with premium agent features sold as add-ons, and paid plans from US$19.99 a month billed annually [8]."

**C6 (Table 3, C1 row, Configure cell).** Current: "Yes: connect only the actions the task needs; some builders require human approval for tool calls".
Replace: "Yes: connect only the actions the task needs; some builders offer human approval for tool calls". (n8n *lists* the feature. It is optional, not required.)

**C7 (Section 2.3, ref [10]).** Current: "Microsoft Agent Framework reached version 1.0 in April 2026 as an open-source SDK with support for several model providers and for the MCP and agent-to-agent protocols [10]."
Replace: "Microsoft Agent Framework reached version 1.0 in April 2026 as an open-source SDK with connectors for several model providers, MCP support and agent-to-agent collaboration, with support for version 1.0 of the A2A protocol announced as coming [10]."

**C8 (Section 6.1, Buy bullet, ref [5]).** Current: "...assumed at US$50 per user per month for three users, within the range of published per-user AI add-ons [5]."
Replace: "...assumed at US$50 per user per month for three users, within the range of published per-user AI add-ons, from about US$20 to US$150 [5, 6]." (With the old [5], US$50 was not "within the range" of anything cited.)

**C9 (Section 3.2 and abstract, ref [1]).** Current: "The companion paper found that an agent's safety rests on five controls that do not depend on the model behaving well [1], consistent with this journal's security paper [15]."
Replace: "The companion paper's design rests on controls that do not depend on the model behaving well; this paper groups them into five [1], consistent with this journal's security paper [15]." The companion paper builds all five elements (no send tool, write-step re-checks, original-request checks, full logs, harness hand-off) but does not present them as a list of five. The abstract sentence "the five controls that the companion build paper showed an agent needs" can be softened in the same way: "five controls drawn from the companion build paper".

**C10 (Section 4, ref [16]).** Current: "Microsoft, for example, commits to store the content of Microsoft 365 Copilot interactions at rest in the customer's local region [16], while its April 2026 update says..."
Replace: "Microsoft, for example, includes Microsoft 365 Copilot in its commitments on where customer data are stored at rest, so a Canadian tenant's Copilot content is stored in Canada [16], while its April 2026 update says..." The current page carries Copilot under the Core Online Services data-at-rest commitment and does not use the old "local region" wording. Before publishing, confirm on the "Location of Customer Data at Rest for Core Online Services" page that Canada is a covered geography.

**C11 (Section 2.2, ref [7], optional).** "...capacity packs of 25,000 credits at US$200 per pack per month" could be "...US$200 per pack per month, billed annually, with unused credits not rolling over". This is accurate as written.

**C12 (Section 2.2, ref [9], optional).** "n8n can be self-hosted free in its Community edition" is fine. The pricing page does not state "free", but the software is free under a fair-code licence. If a citable statement is wanted, add the n8n GitHub or Sustainable Use License page.

**C13 (Section 6.1, Configure bullet, ref [9], optional).** "A cloud workflow builder at €50 a month [9]" could become "A cloud workflow builder at €50 a month billed annually, the price of n8n's Pro plan [9]". This makes the source traceable. It also makes clear that 10,000 executions a month covers about 240 requests a month.

**C14 (Section 8 Limits, refs [2, 3]), MUST FIX.** Current: "...and has been criticized for its sample and its definition of success [2, 3]."
Replace: "...rests on self-reported outcomes from 52 interviews and 153 survey responses, and has been criticized for an unexplained method and a narrow definition of success [2, 3]. It also found too little data to quantify hybrid build-buy projects, the arrangement this paper recommends [2]."
(The 52 and 153 figures and "insufficient data" for hybrid come from the report's methodology and deployment chart. Adding the hybrid point is an honest limitation that matters given the paper's recommendation.)

### Uncited claims

No uncited factual claim needs a new citation. The remaining unsourced statements are framing, the author's own assessments (Tables 1, 3, 5, 6) or recommendations. Two could carry a citation if wanted:
- "Most of the software small firms already pay for now advertises agents": add [5, 6] after it.
- "Licence and model prices change, sometimes several times a year" (Section 5): it is supported by the Copilot Business promotion and the Zapier MCP pricing change on Jan 5, 2027, so [5, 8] could be cited.

### Arithmetic check (all OK)

- Table 4 B: buy 7.0 min × 2,880 / 60 × $45 = 15,120. Configure and build: 11.55 min gives 24,948.
- Licences: buy US$50 × 3 × 12 × 1.38 = 2,484. Configure €50 × 12 × 1.60 = 960.
- C3: 18,932 / 26,056 / 28,176. N3: 26,428 / 48,788 / 46,668. Payback: 5.7 / 6.1 / 8.8 months.
- Buy with full fit: N3 = 55,912, payback 2.96 months. This matches "about $55,900" and "about three months".
- "Within about $2,100": the gap is 2,120. "A little over half": 0.54 to 0.57.
- Table 5 S: 59 / 80 / 84.
- Figure 2 end values match Table 4.

### Access notes

- WebFetch was blocked by a permission timeout for Salesforce, OpenAI, MCP, Anthropic and Gartner. All except Gartner were read with curl. Gartner was confirmed through SD Times.
- gartner.com and hpcwire.com return 403 to curl (bot blocking). They are not broken for readers.

## 3. Summary of must-fix items

1. **Ref [5] is the wrong source.** The Copilot Studio page does not carry the US$30 M365 Copilot price. Re-point [5] to the M365 Copilot pricing page and title it "Microsoft 365 Copilot: Plans and pricing". For a small-firm paper, cite Microsoft 365 Copilot Business at US$21 (US$18 first-year promotion in H2 2026), with US$30 as the enterprise price.
2. **Salesforce claim [6] is unsupported.** The editions are not sold "under the Agentforce name". Starter Suite at US$25 is correct. The agent product is the Agentforce for Sales add-on from US$150 per user per month. Change the ref title to "Sales pricing".
3. **Zapier claim [8] is overstated.** Every plan includes basic access to Agents, and only premium agent features are add-ons.
4. **"Sample" criticism [3] is not in the source,** in both the intro and the Limits. The article criticises the unexplained method and the profit-only success definition.
5. **Ref [2] URL is dead (404).** Replace it with the mlq.ai PDF URL. Metadata is correct.
6. **Section 6.1 "within the range of published per-user AI add-ons [5]"** needs [5, 6] and the range (about US$20 to US$150) to support US$50.

Should-fix: soften the A2A wording for Agent Framework [10] (A2A 1.0 is "coming soon"). Change "some builders require human approval" to "offer" in Table 3. Update the [16] URL and title and its "local region" wording. Present the "five controls" as this paper's grouping of the companion paper's controls. Add authors to [10] (Henry, S.) and [17] (Lorimer, P.). Consider noting in the Limits that MIT NANDA had too little data on hybrid build-buy projects.
