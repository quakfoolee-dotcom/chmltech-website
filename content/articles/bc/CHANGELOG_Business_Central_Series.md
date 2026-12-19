# Business Central series: changelog

## Draft V1 (17 December 2026, not yet published)
- Plan: eight parts (decided 16 Dec 2026): 1 fit and cost, 2 automation stack, 3 Copilot features, 4 agents,
  5 Power Automate, 6 MCP and custom agents, 7 integrations, 8 governance, cost and ROI. Audience: owners choosing an ERP
  and companies already on Business Central. Chmltech is not a Microsoft partner or reseller (disclosure line in every
  Sources box). Categories: ERP, Artificial Intelligence.
- Parts 1-4 drafted: sources in `content/articles/bc/p1.py` ... `p4.py`, shared helpers `bc/bcommon.py`,
  builder `content/articles/bc_articles.py`. Styles reuse `assets/css/econ.css`; the Part 4 Payables Agent cost
  calculator is `assets/js/bc4.js` (needs `econ.js`). Swim lane PNGs: `assets/media/bc/part4-*.png`.
- Worked example across the series: Coastline Supply, an illustrative (composite) 30-person Vancouver distributor.
- Facts checked 16 December 2026 against Microsoft Learn, Microsoft pricing and licensing pages, the 3 December 2026
  Copilot Credit licensing update (task-complexity billing from January 2027) and vendor pricing pages.
- `content/gen/series_nav.py`: a series now shows its declared length ("of") while parts are still unpublished, and
  the last published part shows "Coming next · Part n" instead of "Series complete". No existing series changes.

## Draft V2 (17 December 2026, not yet published): red team fixes
Four independent reviewers (one per part) checked every cited source, the arithmetic, figures and calculator.
Reports: 1 Critical in Part 3, 1 Critical in Part 4, about 20 Major and 35 Minor findings across the four parts; all confirmed findings fixed.
- Part 1: Canadian list prices added (CAD 108.50 / 149.20 / 10.90, Microsoft Canada); first-year budget now in CAD
  (CAD 61,178–125,978 before agent usage; US-sourced ranges converted at 1.44); QuickBooks CAD 255 labelled as the price
  Intuit takes into effect in March/April 2027; agent usage line added (see Part 4); implementation band explained
  (12 full users); decision tree's "No" branch now "compare widely" and caption asks for a competing quote even on "Yes";
  fairer QuickBooks wording; NetSuite/Acumatica pricing basis corrected; edition-mixing wording matched to the source;
  v29 Microsoft Copilot residency wording corrected; three close paraphrases rewritten; "composite" -> "fictional";
  "three to six times" -> "roughly three to seven times" (matches the example).
- Part 2: "four free layers" softened (Power Automate in app context; Copilot under fair-use terms); agent designer
  status updated (public preview, GA planned 2027, roadmap RM578068); base Copilot claim now cited to Microsoft;
  bank matching row starts with built-in "Match Automatically"; Teams row points to the free Business Central app for
  Teams first; layer 6 cost now includes the Copilot Studio licence; MCP write access and user-permission wording
  tightened; job queue/email wording matched to source; job counts and Coastline totals corrected; one $5,000 threshold.
- Part 3: "Chat with Copilot" replaced by Microsoft Copilot (production-ready preview since v29); Canada data-path
  figure, takeaway and prose now separate built-in features (US processing) from Microsoft Copilot (Microsoft 365
  terms); Microsoft's 2025 in-country processing pledge for Canada added; Quebec Law 25 assessment note with a
  not-legal-advice line; analysis assist GA date tied to the enhanced release; fair-use caveat; sandbox trial step fixed;
  selected-features caption; sales line suggestions description; calculator boilerplate removed (no calculator here).
- Part 4: credit prices now cited to Microsoft Copilot Studio licensing (US$0.01; 25,000 credits for US$200/month
  billed annually, no rollover); Sales Order Agent GA since November 2025 and every outgoing email approved by a person;
  multiple Sales Order Agents dated July 2026; Azure Document Intelligence cited to the release plan; the agent never
  posts; confidence level and PO matching described and dated correctly; internal-only mailbox with AP forwarding
  (Figure 4 redrawn); Figure 2 redrawn with the confirmation approval and order release; spend controls cited to the
  billing and capacity-pack pages; free 50-invoice trial added; worked example now shows net CAD 1,477/month and how the
  calculator treats exceptions; small-office example labelled 90 credits (about CAD 14/month below break-even).
- Builder: calculator note and noscript line only on parts with a calculator; swim lane text enlarged, legend built in.

## Draft V3 (17 December 2026, not yet published): in-depth rewrite
Owner feedback on V2: "too light"; Part 3 to show production use of Copilot, not a trial; one distributor and one
manufacturer side by side. Each part now runs about 3,850–4,250 words.
- All parts: second fictional example added, Harbourline Fabrication (40-person Vancouver metal fabricator,
  Premium, 15 full users + 25 Team Members), next to Coastline Supply (30-person distributor, Essentials).
- Part 1: fit signals table; what Essentials vs Premium cover (costing methods, manufacturing, MRP limits,
  warehouse); Canadian specifics (sales tax, GIFI, payments, payroll not built in, French); QuickBooks Online and
  Desktop migration (what moves and what does not); 20-week implementation figure; three-year cost model for both
  companies with a stacked bar figure; three-year cost calculator; partner questions; risk table.
- Part 2: configured examples per layer with step-by-step builds (cost adjustment job queue, vendor bank-account
  approval workflow, instant Power Automate flow to Teams, read-only MCP stock look-up); failure-mode table;
  governance matrix; cost per layer; interactive "which layer should own this job?" chooser; both companies mapped.
- Part 3: rewritten around ten production use cases (bank reconciliation, quote lines from email, Shopify marketing
  text, collections summaries, analysis assist for the owner and the planner, item substitutions, e-document
  matching, Microsoft Copilot how-to; autofill and number series left for later), each card with who, steps,
  limits and status; prompt library; admin activation table; time estimator with presets for both companies;
  Canadian data section kept; rollout order.
- Part 4: supervision (Tasks pane, Needs Attention, review), Sales Order Agent settings and limits, Payables Agent
  setup step by step, Expense Agent, exceptions playbook, security (cross-prompt injection, five defences), current and
  January 2027 credit tables, packs vs pay-as-you-go example, weekly KPIs (illustrative chart), readiness checklist and
  90-day rollout; links to full-size swim lane PNGs. Harbourline starts with the Payables Agent only.

### Draft V3 red team fixes (17 December 2026)
Four new independent reviewers (one per part). Findings: Part 1 ready after fixes (5 Major, 11 Minor); Part 2 publishable
after fixes (6 Major, 10 Minor); Part 3 not ready (2 Critical, 7 Major, 13 Minor); Part 4 not ready (1 Critical, 4 Major,
14 Minor). All arithmetic re-derived correct in every part. All findings applied except where noted.
- Part 1: QuickBooks migration moves on-hand quantities (table corrected); capacity limit restated (MRP infinite capacity,
  rough-cut loading exists, no detailed scheduler); warehouse cited to Microsoft (partner source dropped); Device licences
  for shop-floor output noted (Team Members cannot post output); implementation-band choice explained; calculator presets
  explained (CAD 194k / 296k middle case); timeline 18 weeks to go-live, hypercare to the first month-end; payroll and
  Payables Agent cited to Microsoft; costing-method rule, 2027 QuickBooks price caption, price-table citations, year-one
  support assumption, French (Canada) Copilot coverage listed, "itemized".
- Part 2: bank-detail workflow rewritten with Microsoft's actual responses (revert/hold, create, send; approved/rejected
  steps; discard on rejection), Approver Type/Direct Approver, and a warning that the Vendor Bank Account card may not be
  covered (test in sandbox; permissions or an AppSource app); figure redrawn. MCP steps now include API Tools, Discover
  Read-Only Objects off, Active, and naming the configuration in Copilot Studio. Chooser: no default answer, approval +
  Outlook stays Layer 2, scheduled + other app = scheduled flow. Coastline table and totals reconciled; job queue codeunit
  2846 and same category; "included today" instead of "fair use"; four flow types; business-events trigger preview;
  agent designer GA April 2027 (roadmap); MCP billing wording; licensing caveat; trial-mode wording removed.
- Part 3: autofill is a production-ready preview (status rule rewritten: decide on the check, not the label);
  e-document matching dropped (Microsoft deprecated it in favour of the Payables Agent) and replaced by use case 8, weekly
  output and scrap by work centre at Harbourline; Suggest sales lines / Insert / CSV-only / variant code not supported;
  marketing text Create draft, fr-CA support, Sync Item Marketing Text; Summarize fr-CA; Canada in-country Microsoft 365
  Copilot moved to 2027; calculator note (3 of 10 use cases; Harbourline has no email quotes, now about 20 h); admin table
  adds Create product information; Law 25 note covers Business Central online itself; card first-row styling fixed.
- Part 4: Sales Order Agent PDF limit is 20 MB / 50 pages and 15 lines (5 MB / 10 pages is the Payables Agent's);
  prompt-injection claim re-sourced to Microsoft's MSRC blog; Defender detection marked public preview; trial moves to paid
  mode by itself after 50 invoices; exceptions playbook corrected (non-PDF files, size limits, more than 10 attachments);
  credit memos, blocked new vendors, Full Access/Send As, pre-purchase plan added; en-CA locale conflict noted; mailbox
  fraud-check labelled as Chmltech's view; KPI chart data and caption aligned; swim lane: agent finalizes, staff post.
- Builder: tables and figures now numbered in reading order on every page.

## Draft V4, Part 2 only (18 December 2026)
- The bank-detail control no longer depends on a sandbox test the owner cannot run. Account numbers sit on the Vendor Bank
  Account card, which has no standard Business Central approval template (Microsoft's own bank-account approval is in
  Dynamics 365 Finance, a different product; AppSource apps add it to Business Central). The build is now: lock the card with
  a permission set; add a vendor bank approval app (example listing about US$266 a year per company), tested by the partner
  in a sandbox at installation; set up its workflow, approvers and notifications; standard field-change approval for fields
  on the vendor card; call-back rule. Coastline table, callout and figure caption updated; two sources added.

## V5.148 published (17 December 2026)
Parts 1–4 live on chmltech.com (website PR #101).

## Part 5 Draft V1 (18 December 2026, not yet published)
"Power Automate and Business Central: Five Flows Every SME Should Build, Step by Step" (about 4,200 words).
- Six ground rules (service account, solution-aware flows, co-owners, environment and company, licence in app context,
  error handling); trigger chooser table; Try/Catch error-handling figure.
- Five flows built step by step: new vendor/customer alert; purchase order approval in Teams and Outlook (before/after
  swim lanes, PNGs); credit limit exceeded alert (business event, preview); Monday overdue receivables digest
  (agedAccountsReceivables API); Harbourline material received (business event Purchase receipt posted).
- Limits table, failure modes, flow register, payback calculator (three presets), twelve-week rollout.
- Part 2: Coastline's PO approval row now notes the move to a Teams approval flow in Part 5.
- Builder: swim lane legend label can be set per part ("Power Automate" in Part 5).

### Part 5 red team fixes (18 December 2026)
One independent reviewer: ready after fixes (7 Major, 15 Minor; calculator and limits verified correct). Applied:
- Flow 1: no "created by" in the API (message now asks); Get url (V3) needs page 26 or 21; bulk imports over 1,000
  records in 30 seconds don't trigger flows.
- Flow 2: threshold moved into the trigger's header condition; template name corrected (link removed, it redirects);
  Teams, Outlook and mobile approvals cited to Microsoft's approvals docs; no longer claims Business Central keeps
  the approval history (status changes in BC; who approved is in the Power Automate approvals history; log it to
  SharePoint); swim lane box updated.
- Flow 3: honest timing (the event fires on a posted invoice, after shipment at a distributor; keep the
  order-entry Credit Warnings on, now cited); no "category" field on the connector trigger; permission set worded
  as Microsoft's business events guidance; salesperson mapping; inspect the event payload first.
- Flow 5: reads posted receipts and receipt lines; production order link needs a small custom API from the partner.
- Register adds Harbourline's flows 2 and 4; ownership, failure-email, approver and "replaces" wording corrected;
  gender-neutral; Part 4's closing line now matches Part 5.

## Part 5 Draft V2 (18 December 2026): second red team
A fresh independent reviewer: publishable after fixes (3 Major, 20 Minor; arithmetic, limits and register verified).
- PO approval: the purchase order moves from Pending Approval to Released (there is no "Approved" status); after swim
  lane reordered (status changes, then the buyer sends the released PO); Business Central's Flow entries list records
  each request and its status, while the approver's name and comment are kept in full in the Power Automate
  approvals history (SharePoint log advice kept); threshold entered as >=5000 in the header condition, in the order's
  currency; three largest lines read from the workflow purchase document lines; first-to-respond, template name and
  mobile app now cited to the right Microsoft pages.
- Harbourline BOM-change instant flow added as a variant of flow 1 (Part 2 links to it).
- Flow 1: no creation time in the API (message uses the run time); payment terms read via paymentTermsId; Get url
  page numbers cited; bulk-import caveat narrowed. Flow 5: receipt ID to purchaseReceipts / receiptLines mapping;
  production order link field depends on setup.
- Trigger, ground-rule, limits (Dynamics 365 licences 40,000/day; transition period from April 2027) and flow-type
  wording corrected; orphaned flows "can fail"; rollout puts the Monday digest before the credit-limit pilot;
  duplicated preview/approval text trimmed. Part 2 now writes CAD 5,000.

## Parts 6–8 Draft V1 (19 December 2026, not yet published)
- Part 6, "Business Central MCP Server: Connecting Copilot Studio, Claude and Your Own AI Agents Safely" (~4,100 words):
  MCP server explained (one endpoint, Entra sign-in, user's own permissions); three ways to build (agent designer,
  Copilot Studio, any MCP client); jobs-fit table; configuration settings and step-by-step build; configurations for
  both companies; Copilot Studio connection with before/after swim lanes (PNGs); instructions and a test set;
  Harbourline's estimating agent in two stages; Claude/ChatGPT connection via Entra app registration; write access
  only to drafts; risk table; telemetry; running-cost calculator; 90-day rollout.
- Part 7, "Business Central Integration Patterns: Shopify, WMS, CRM, EDI, Banking and Power BI for SMEs" (~3,850 words):
  system-of-record table; integration map; patterns table; point-to-point vs hub; integration users; limits table;
  API load calculator; Shopify Connector setup with before/after swim lanes (PNGs); 3PL, CRM, EDI and e-documents,
  banking, Power BI apps; Harbourline's integrations; effort ranges; failures; six go-live tests; 12-month plan.
- Part 8, "Business Central AI Governance, Cost and ROI" (~3,650 words): RACI; one-page AI policy; admin controls;
  credit budget worked example; Canadian legal context; whole-layer monthly model for both companies; capture-rate
  bar chart; ROI calculator; monthly review agenda; training; partner agreement checklist; KPI scorecard; risk
  register; 12-month roadmap; series summary.

### Parts 6–8 red team fixes (19 December 2026)
Three independent reviewers (interrupted by several session restarts, resumed from saved transcripts).
- Part 6 (ready after fixes; 4 Major, 11 Minor): make the narrowest configuration the default (the built-in default reads
  every eligible API); Copilot Studio tool connection set to end-user credentials, not the maker's; estimating
  configuration adds purchase order lines and posted purchase invoices; a second custom API for production history;
  reps' configuration adds purchase orders; prompt-injection example and defence corrected; agent designer GA wording;
  packs billed annually; maker licence; server names tools; Financials.ReadWrite.All; telemetry wording; swim lane labels.
- Part 7 (not ready, now fixed; 1 Critical, 3 Major, 11 Minor): API load calculator divided a day by 96 instead of 288
  five-minute windows (all per-5-minute figures were 3x too high; text corrected); virtual-table user rule; Q3 plan no
  longer builds an API Part 5 already had; Shopify setting "Auto Create Sales Documents" and location mapping; before
  swim lane matches Part 2 (CSV export); webhooks only for some entities; uncited claims softened; bank formats wording;
  effort total 85–175 h; WMS/3PL, CRM and banking sections deepened.
- Part 8 (pass with revisions; 3 Major, 17 Minor): credit tables reconciled with stated FX (1.44); 110 credits labelled as
  the January 2027 mid-range; packs billed annually; data-movement off disables Copilot and agents in Canada; BC and
  Alberta PIPA added; Bill C-36 at second reading; capture rate labelled as Chmltech's term with 50% explained; price
  sensitivity sentence; fictional outcomes reworded as expectations; Entra consent row corrected.
- Publishing note: set LIVE = {1..8} in bcommon.py when Parts 5–8 go live, so series boxes and links update.
