"""Vol. 106, Issue 33: Build, buy or configure? (Paper 1 of the "Building AI Agents for SMEs" plan).
Writes content/journal/<slug>.json in the site's journal format. Citations as [@key]."""
import json, sys, copy
from pathlib import Path

REPO = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/home/claude/chmltech-website")
sys.path.insert(0, str(REPO / "content/journal/agentic"))
import jmark

R = json.loads(Path("/home/claude/work/p1/routes.json").read_text())
SLUG = "build-buy-or-configure-choosing-how-a-small-firm-gets-its-first-ai-agent"
f = lambda x: f"{x:,.0f}"

REFS = {
 "p2": ("Lee, Q. F. (2026). From SOP to working agent: Building a quote-request agent for a small fabrication shop, step by step. <em>Chmltech Online Journal, 106</em>(29).", "https://www.chmltech.com/post/from-sop-to-working-agent-building-a-quote-request-agent-for-a-small-fabrication-shop"),
 "nanda": ("Challapally, A., Pease, C., Raskar, R., &amp; Chari, P. (2025, July). <em>The GenAI divide: State of AI in business 2025</em>. MIT NANDA.", "https://mlq.ai/media/quarterly_decks/v0.1_State_of_AI_in_Business_2025_Report.pdf"),
 "hpc": ("Azhar, A. (2025, September 4). MIT report flags 95% GenAI failure rate, but critics say it oversimplifies. <em>BigDATAwire</em>.", "https://www.hpcwire.com/bigdatawire/2025/09/04/mit-report-flags-95-genai-failure-rate-but-critics-say-it-oversimplifies/"),
 "gartner": ("Gartner. (2025, June 25). <em>Gartner predicts over 40% of agentic AI projects will be canceled by end of 2027</em> [Press release].", "https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027"),
 "ready": ("Lee, Q. F. (2026). Agent readiness for small and mid-sized firms: Data foundations, process documentation and staged adoption. <em>Chmltech Online Journal, 105</em>(6).", "https://www.chmltech.com/post/agent-readiness-for-small-and-mid-sized-firms-data-process-staged-adoption"),
 "m365": ("Microsoft. (2025, December 2). <em>Microsoft 365 Copilot Business: The future of work for small businesses</em>. Microsoft 365 blog.", "https://www.microsoft.com/en-us/microsoft-365/blog/2025/12/02/microsoft-365-copilot-business-the-future-of-work-for-small-businesses/"),
 "mcslic": ("Microsoft. (2026). <em>Microsoft Copilot Studio licensing guidance</em>. Retrieved December 5, 2026.", "https://www.microsoft.com/licensing/guidance/microsoft-copilot-studio"),
 "sf": ("Salesforce. (2026). <em>Sales pricing</em>. Retrieved December 5, 2026.", "https://www.salesforce.com/sales/pricing/"),
 "zap": ("Zapier. (2026). <em>Zapier pricing</em>. Retrieved December 5, 2026.", "https://zapier.com/pricing"),
 "n8n": ("n8n. (2026). <em>n8n plans and pricing</em>. Retrieved December 5, 2026.", "https://n8n.io/pricing/"),
 "maf": ("Henry, S. (2026, April 3). <em>Microsoft Agent Framework version 1.0</em>. Microsoft Agent Framework blog.", "https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/"),
 "oai": ("OpenAI. (2026). <em>OpenAI Agents SDK documentation</em>. Retrieved December 5, 2026.", "https://openai.github.io/openai-agents-python/"),
 "mcp": ("Model Context Protocol. (2026). <em>Specification</em> (version 2026-07-28).", "https://modelcontextprotocol.io/specification/2026-07-28"),
 "interop": ("Lee, Q. F. (2026). Agent interoperability standards: The Model Context Protocol, agent-to-agent protocols and integration with ERP, CRM and plant systems. <em>Chmltech Online Journal, 105</em>(4).", "https://www.chmltech.com/post/agent-interoperability-standards-mcp-a2a-erp-crm-plant-systems"),
 "anth": ("Schluntz, E., &amp; Zhang, B. (2024, December 19). Building effective agents. Anthropic.", "https://www.anthropic.com/engineering/building-effective-agents"),
 "sec": ("Lee, Q. F. (2026). Agent security and identity: Prompt injection, least-privilege tool access, agent credentials and audit trails. <em>Chmltech Online Journal, 105</em>(5).", "https://www.chmltech.com/post/agent-security-and-identity-prompt-injection-least-privilege-credentials-audit"),
 "msdr": ("Microsoft. (2026). <em>Product Terms data residency commitments</em>. Microsoft Learn. Retrieved December 6, 2026.", "https://learn.microsoft.com/en-us/microsoft-365/enterprise/m365-dr-product-terms-dr"),
 "msloc": ("Lorimer, P. (2025, November 4; updated 2026, April 3). <em>Microsoft offers in-country data processing to 15 countries to strengthen sovereign controls for Microsoft 365 Copilot</em>. Microsoft 365 blog.", "https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/04/microsoft-offers-in-country-data-processing-to-15-countries-to-strengthen-sovereign-controls-for-microsoft-365-copilot/"),
 "opc": ("Office of the Privacy Commissioner of Canada, with the provincial and territorial privacy commissioners. (2023, December 7). <em>Principles for responsible, trustworthy and privacy-protective generative AI technologies</em>.", "https://www.priv.gc.ca/en/privacy-topics/technology/artificial-intelligence/gd_principles_ai/"),
 "pipeda": ("Office of the Privacy Commissioner of Canada. (2026). <em>PIPEDA in brief</em>. Retrieved December 5, 2026.", "https://www.priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/pipeda_brief/"),
 "bcpipa": ("Province of British Columbia. (2003). <em>Personal Information Protection Act</em>, SBC 2003, c. 63.", "https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/03063_01"),
 "qc25": ("Québec. <em>Act respecting the protection of personal information in the private sector</em>, CQLR c. P-39.1 (as amended by S.Q. 2021, c. 25).", "https://www.legisquebec.gouv.qc.ca/en/document/cs/P-39.1"),
 "ai101": ("Lee, Q. F. (2025, updated 2026). AI agents for small businesses: What they are, where they help and how to start. <em>Chmltech Insights</em>.", "https://www.chmltech.com/post/ai-agents-101-and-how-to-use-them-to-improve-efficiency"),
 "econ": ("Lee, Q. F. (2026). The economics of agentic AI: Cost per task, total cost of ownership and payback. <em>Chmltech Online Journal, 105</em>(8).", "https://www.chmltech.com/post/the-economics-of-agentic-ai-cost-per-task-total-cost-and-payback"),
 "eval": ("Lee, Q. F. (2026). Evaluating AI agents: Why public benchmarks mislead and how to build your own evaluation. <em>Chmltech Online Journal, 105</em>(10).", "https://www.chmltech.com/post/evaluating-ai-agents-why-benchmarks-mislead-and-how-to-build-your-own-evaluation"),
}

B, C, D = R["Buy"], R["Configure"], R["Build"]

ABSTRACT = "A small firm that has decided to try an AI agent faces a prior question: should it buy an agent built into software it already uses, configure one in a no-code or low-code builder, or build one in code? The vendor market does not make the choice easier: one widely cited study found purchased and partnered AI projects reached deployment about twice as often as internal builds, while Gartner estimates that only about 130 of the thousands of vendors selling agentic AI offer the real thing. This paper sets out a decision method for small and mid-sized enterprises. It defines the three routes with current examples and published prices checked in December 2026, and eight weighted criteria. The heaviest is a new control-boundary test: whether a route lets the firm enforce five controls drawn from the companion build paper's design, from having no tool or account that can send to re-checking the original request on the server. It separates data storage from data processing for Canadian firms, and gives a three-year cost model. Applied to the companion paper's quote-request agent, configure and build reach similar three-year net benefits, about CAD 49,000 and 47,000, while a built-in agent assumed unable to apply the shop's pricing returns about 26,000. Here, process fit matters more than licence price. The paper recommends a hybrid: rent the agent and the connectors, but own a small rules and pricing server, and closes with a decision tree and ten questions to put to any agent vendor."

S = []
def sec(num, title, *blocks): S.append({"num": str(num), "title": title, "blocks": list(blocks)})
P = lambda t: {"p": t}
H = lambda t: {"h3": t}
L = lambda items, ordered=False: {"list": items, "ordered": ordered}
T = lambda n, cap, head, rows, note=None: {"table": dict(n=n, caption=cap, head=head, rows=rows, **({"note": note} if note else {}))}
X = lambda tex, n: {"tex": tex, "n": n}
FIG = lambda n, alt, cap: {"fig": {"id": f"fig{n}", "n": n, "alt": alt, "caption": cap, "source": ""}}

sec(1, "Introduction",
 P("The companion paper in this series built a quote-request agent for an illustrative 40-person fabricator in code, from the shop's procedure to nine tools, written rules and a test set, and found that most of its reliability came from controls built around the model [@p2]. A reader may fairly ask whether a small firm should write code at all. Much of the software small firms already pay for now advertises agents, and a growing number of no-code tools promise an agent in an afternoon."),
 P("The evidence points both ways. A 2025 study of enterprise generative AI found that purchased tools and vendor partnerships reached deployment about twice as often as internal builds, roughly two-thirds against one-third [@nanda], although critics note that its method is not fully explained and that it defines success narrowly, by measurable profit [@hpc]. Gartner, for its part, expects more than 40% of agentic AI projects to be cancelled by the end of 2027 and warns of \"agent washing\", the relabelling of chatbots and automation as agents, estimating that only about 130 of the thousands of vendors offering agentic AI are real [@gartner]. Buying is not automatically safe, and building is not automatically wasteful."),
 P("This paper offers a method for the choice. Section 2 defines the three routes with current examples and prices. Section 3 sets out eight criteria and a control-boundary test drawn from the companion paper. Section 4 covers data location for Canadian firms, Section 5 a three-year cost model, and Section 6 applies the method to the quote-request agent. Section 7 gives a decision tree and questions for vendors, and Section 8 the limits. The firm and its figures are illustrative, and amounts are in Canadian dollars unless stated; product facts and prices were checked on December 5, 2026, and change often."))

sec(2, "Three Routes to an Agent",
 P("Table 1 defines the routes. They differ less in the model underneath, which may be the same, than in who decides what the agent can do and who keeps it working."),
 T(1, "The three routes to a first agent.", ["", "Buy", "Configure", "Build"], [
   ["What it is", "An agent feature inside software the firm already uses, such as its office suite, CRM or accounting system", "A general agent or workflow builder, assembled from connectors and prompts with little or no code", "Code using an agent software development kit (SDK), with tools and checks the firm writes"],
   ["Who sets the limits", "The vendor, within settings it exposes", "The firm, within what the builder allows", "The firm, entirely"],
   ["Typical charging", "Per user per month, or credits", "Per task, execution or credit; self-hosting possible on some", "Model usage plus hosting; the SDKs themselves are free"],
   ["Who maintains it", "The vendor", "The firm or a partner, in the builder", "The firm or a partner, in code"],
   ["Main risk", "The agent does not fit the firm's own rules", "Logic spread across many steps nobody documents", "Skills and upkeep the firm does not have"]],
  "Author's classification."),
 H("2.1 Buy: agents inside existing software"),
 P("Office suites, CRM and accounting systems increasingly include agents. Microsoft lists Microsoft 365 Copilot Business, its plan for firms of up to 300 users, at US$21 per user per month paid yearly [@m365], while Salesforce's CRM starts with a Starter Suite at US$25 per user per month and its Agentforce for Sales add-on is listed from US$150 per user per month [@sf]. The attraction is that the agent already sits where the data are, with the vendor's security and support. The limitation is that the vendor decides which actions exist, which rules can be set and what is logged."),
 P("Before relying on a built-in agent, a firm should find out three things in a trial account rather than a demonstration: whether the agent can be held to drafts that a person releases, which actions it can take on its own and whether each can be switched off, what its connected accounts are permitted to do, and what it records about each run. The answers differ by product and by plan, and they change as vendors add features. A built-in agent that drafts well but cannot be stopped from sending is not a candidate for customer-facing work, however convenient it is."),
 H("2.2 Configure: no-code and low-code builders"),
 P("Builders let a firm assemble its own agent from connectors, prompts and workflow steps. Microsoft Copilot Studio is charged by Copilot Credits, either in capacity packs of 25,000 credits at US$200 per pack per month or pay-as-you-go at US$0.01 a credit [@mcslic]. Zapier includes its MCP connection on every plan, with paid plans from US$19.99 a month billed annually, and includes basic access to its other products, including Agents, on all plans, with premium add-ons for purchase [@zap]. n8n can be self-hosted free in its Community edition; its cloud plans start at €20 a month billed annually for 2,500 workflow executions, its self-hosted Business plan is €667 a month, and its plans list human approval for tool calls and MCP support [@n8n]."),
 P("Builders sit between the other routes. They give the firm far more say over what the agent may do than a built-in agent, with much less code than a build, and the better ones now offer approval steps, execution histories and simple evaluations; n8n, for example, lists evaluation and monitoring features for AI workflows on its plans [@n8n]. Their weakness is less visible. Logic spreads across many small steps, often written by one enthusiastic employee, and without version control, tests and documentation it becomes hard to change safely. A firm that configures should treat the workflow as software: name an owner, keep a copy of every version and re-run its test cases after each change."),
 H("2.3 Build: code with an agent SDK"),
 P("Open-source SDKs have matured. Microsoft Agent Framework reached version 1.0 in April 2026 as an open-source SDK with support for several model providers and for MCP, and announced support for the agent-to-agent (A2A) protocol [@maf]. The OpenAI Agents SDK provides tools, guardrails, handoffs, sessions and built-in tracing, with MCP support [@oai]. The companion paper used the MCP Python SDK directly [@p2]. Because tools served over the Model Context Protocol (MCP) can be used by any compatible client [@mcp, @interop], a firm that builds its tools once is less tied to one framework or model."),
 P("The SDKs cost nothing to download, but a build is not cheap. The companion paper's reference build needed a pricing engine, a rules engine, checks on the original request, a harness and 21 unit tests; two rounds of independent red-team review still found ways around its checks, each round of fixes narrowed the gap without closing it, and the build had yet to be run against the live model [@p2]. Small firms rarely have that skill in house, so a build usually means a partner, and the question becomes who maintains the code when the partner has moved on."),
 H("2.4 The hybrid"),
 P("The routes are not exclusive, and the most useful arrangement for many firms combines them (Figure 1). The agent and its connectors can be rented, through a built-in agent or a builder, while the parts that carry the firm's judgment, its prices and escalation rules, live in a small server the firm owns and every route calls. Anthropic's advice to use the simplest design that works applies here [@anth]: the hybrid keeps the firm's own code to the rules and pricing server, which in the companion paper is under a thousand lines including its tests [@p2]."),
 FIG(1, "Chart with skills and effort the firm must supply on the horizontal axis and control over what the agent may do on the vertical axis. Buy sits at low effort and low control, configure in the middle, build at high effort and high control. A hybrid box, any route plus the firm's own rules and pricing server, sits at medium effort and high control, with a dashed arrow from each of buy and configure, each labelled add the boundary.",
     "The three routes by effort and control. Adding a small rules and pricing server that the firm owns moves buy or configure up toward the control of a build, at much less effort."))

sec(3, "Criteria and the Control-Boundary Test",
 H("3.1 Eight criteria"),
 P("Table 2 lists eight criteria with default weights for a small firm's first agent. Process fit and control carry the most weight because they decide whether the agent saves time safely; licence price matters less than it seems, for reasons Section 5 shows."),
 T(2, "Selection criteria and default weights.", ["Criterion", "Weight", "What to ask"], [
   ["Process fit", "20", "Can it follow the firm's own procedure, fields and rules, or only a generic version?"],
   ["Control boundary", "20", "Can the firm enforce the five controls in Table 3?"],
   ["Data control and location", "15", "Where are data stored and processed; can the firm meet its privacy duties?"],
   ["Three-year value", "15", "Benefit less three-year cost, Section 5"],
   ["Skills needed", "10", "Who will build and maintain it, and are they available?"],
   ["Integration", "10", "Does it reach the systems of record, through APIs or MCP?"],
   ["Portability", "5", "Can the prompts, tools and logs be moved if the vendor changes terms?"],
   ["Time to value", "5", "How soon can a shadow trial start?"]],
  "Author's proposal; adjust the weights to the firm, for example raising data control for firms handling health or personal data."),
 P("Each route is scored from 1 (poor) to 5 (strong) on each criterion, and the weighted score is given by Eq. (1):"),
 X(r"S = \frac{1}{5}\sum_{j=1}^{8} w_j \, s_j", 1),
 P("where w<sub>j</sub> is the weight of criterion j in percent and s<sub>j</sub> the score, so S runs from 20 to 100. Scores should be backed by a test or a document, not a vendor demonstration, and a route that fails the control test of Section 3.2 should be ruled out whatever its total."),
 P("The weights reflect a first agent that drafts work for a person to release. A firm whose agent will touch personal or health information should raise data control; one with an in-house developer can lower the weight on skills; one replacing a process it plans to change soon can lower portability. What should not change is the rule that control is tested, not assumed. The weights are a way of making the trade-offs explicit, and their main value is in the discussion they force between the owner, the person who runs the process and whoever will maintain the agent."),
 H("3.2 The control-boundary test"),
 P("The companion paper's design relies on controls that do not depend on the model behaving well [@p2], consistent with this journal's security paper [@sec]. This paper groups them into five, C1 to C5, and Table 3 asks whether each route lets a firm put them in place. A route is ruled out if it cannot provide C1, or if C2 and C3 can be provided neither by the route nor by a call to the firm's own server."),
 T(3, "Can each route enforce the five controls drawn from the companion build paper?", ["Control", "Buy", "Configure", "Build"], [
   ["C1. No tool or account that can send, approve or discount", "Sometimes: depends on the actions, draft settings and account permissions the vendor exposes", "Yes: connect only the actions the task needs, through accounts that cannot send; some builders offer human approval for tool calls", "Yes"],
   ["C2. Write steps re-check the rules and price on the server", "Sometimes: only if the agent can call a custom action or webhook on the firm's own server", "Partly: possible if the write step calls the firm's own server", "Yes, if built and tested; gaps can remain"],
   ["C3. Checks on the original request, independent of the model", "Rarely: unless the vendor offers them or a custom action calls the firm's server", "Partly: with a code step or the firm's own server", "Yes, if built and tested; gaps can remain"],
   ["C4. A log of every model step and tool call", "Partly: vendor audit logs vary in detail", "Mostly: execution histories, with retention limits", "Yes, if built"],
   ["C5. A guaranteed hand-off to a person when the agent fails", "Partly", "Yes: error branches and timeouts", "Yes, if built"]],
  "Author's assessment of the route types, not of named products; check each product against the controls in a trial."),
 P("The pattern in Table 3 is the case for the hybrid. The controls that a built-in agent or builder struggles to offer on its own, C2 and C3, are exactly the ones a small server owned by the firm can provide, because they are business rules rather than agent features. Any route whose write step calls that server inherits them."))
S[-1]["blocks"].append(P("Each control can be tested in a short trial. For C1, list every action the agent can take and the permissions of every account it uses, and try to make it send or approve something; it should fail, and the mail account it uses should be able to read but not send. For C2 and C3, repeat the companion paper's tampering test: give the write step a request that should be escalated, with one field changed, and confirm that the draft is refused [@p2]. For C4, pick five runs at random and check that each step and tool call can be traced. For C5, cut the model's access during a run and confirm that the request reaches a person. A firm without a developer can ask the vendor or partner to run these five tests while the owner watches. A route that passes these five tests on the firm's own cases is ready for a shadow trial; one that fails C1 is not, whatever else it offers."))

sec(4, "Data Location for Canadian Firms",
 P("Data questions are often reduced to \"is it hosted in Canada?\", which hides two separate issues: where data are stored at rest, and where the model processes them. Microsoft, for example, commits in its product terms to store data at rest in Canada for tenants provisioned there, a commitment that has covered stored Microsoft 365 Copilot interaction content since March 2024 [@msdr], while its April 2026 update says in-country processing of Copilot interactions for Canada is expected to follow in 2027 [@msloc]. A Canadian tenant can therefore have its data stored in Canada while requests are still processed elsewhere. The same distinction applies to every route: a self-hosted builder keeps workflows and logs on the firm's own server, but each model call still goes to wherever the model runs, unless a local model is used."),
 P("Canada's privacy regulators ask organizations using generative AI to limit the collection, use and disclosure of personal information, to be open about their use of these tools and to keep appropriate safeguards [@opc]. For a first agent the practical steps are the same on every route: classify the data the agent will touch [@ready], choose a provider whose terms exclude training on the firm's data, record where storage and processing take place, and keep logs under the same access controls as the source system."))
S[-1]["blocks"].append(P("Which law applies depends on where the firm operates. A private-sector firm in British Columbia, such as the companion paper's shop, is governed by the province's Personal Information Protection Act [@bcpipa]; Alberta and Quebec have their own private-sector laws, and the federal PIPEDA applies elsewhere and to personal information that crosses provincial or national borders in the course of commercial activity [@pipeda]. Quebec's law, as amended by Law 25, requires a privacy impact assessment before personal information is communicated outside the province [@qc25]. Storing data in Canada does not by itself settle which country's laws can compel access to it, since that also depends on where the provider is subject to law. This section is general information, not legal advice."))
S[-1]["blocks"].append(P("The questions are similar for builders and builds. A cloud builder stores workflow definitions, credentials and run histories with the vendor, so its region and retention matter as much as the model's. A build lets the firm choose the model provider and region for each call, which gives the most control and puts the burden of checking the provider's terms on the firm. In every case the answer should be written down before the trial starts, because it is far harder to move an agent after staff depend on it."))

sec(5, "A Three-Year Cost Model",
 P("Licence prices are the most visible cost and rarely the largest. Over three years, the cost of a route is given by Eq. (2):"),
 X(r"\mathrm{TCO}_{3} = C_{\mathrm{setup}} + 3\left(C_{\mathrm{plat}} + C_{\mathrm{model}} + C_{\mathrm{upkeep}}\right)", 2),
 P("where C<sub>setup</sub> is the one-time cost of building and testing, C<sub>plat</sub> the yearly platform or licence fee, C<sub>model</sub> the yearly model usage not included in the platform fee, and C<sub>upkeep</sub> the yearly staff or partner time to maintain the agent. The three-year net benefit is N<sub>3</sub> = 3B − TCO<sub>3</sub>, where B is the yearly value of the time saved, and the simple payback in months is given by Eq. (3):"),
 X(r"T = 12 \, \frac{C_{\mathrm{setup}}}{B - \left(C_{\mathrm{plat}} + C_{\mathrm{model}} + C_{\mathrm{upkeep}}\right)}", 3),
 P("The yearly benefit depends on how much of the process the agent handles. Following the companion paper, B is the minutes saved per request, weighted by the share of requests the rules route to a draft, a clarification or the estimator, multiplied by request volume and the loaded hourly cost [@p2, @econ]. A route that cannot apply the firm's own rules saves less per request even when it runs on every request, and that difference usually outweighs any difference in licence price."))
S[-1]["blocks"].append(P("Several costs are easy to miss. Usage-metered platforms charge by credits, tasks or executions, and an agent that loops or retries can use many more than a workflow that runs once, so a trial should measure the meter, not only the result [@econ]. Licence and model prices change, sometimes several times a year. Upkeep includes updating prompts and rules when products, prices or staff change. And every route has an exit cost: the work of moving prompts, rules and logs to another platform if terms change. Delay costs too: each month before the agent is in use gives up about $1,600 to $1,700 of net benefit for configure or build, and about $900 for buy. The hybrid lowers the exit cost, because the parts that are hardest to rebuild, the firm's own rules and prices, stay in a server the firm owns."))

sec(6, "Applying the Method to the Quote-Request Agent",
 H("6.1 The three options"),
 P("The shop from the companion paper receives 2,880 requests a year; a routine request takes the estimator 25 minutes without the agent, a quarter of requests are routed to the estimator, and estimator time costs $45 an hour [@p2, @ai101]. Three options were costed in Canadian dollars, using illustrative exchange rates of 1.38 CAD per US dollar and 1.60 CAD per euro (Table 4)."),
 L([
   "<strong>Buy.</strong> An agent add-on in the shop's existing business software, assumed at US$50 per user per month for three users for an industry-specific agent add-on; this is an assumption, not a quoted price, set between Microsoft's US$21 general-purpose plan and Salesforce's US$150 sales-agent add-on [@m365, @sf]. It drafts replies from the request and the item catalogue but cannot apply the shop's own pricing rules, so the estimator still prices each part: a draft saves an assumed 10 minutes instead of 17. Setup $5,000; upkeep 2 hours a month.",
   "<strong>Configure.</strong> A cloud workflow builder at €50 a month [@n8n], with the agent built from connectors and a small rules and pricing server owned by the shop, as in the hybrid of Section 2.4. Full fit: a draft saves 17 minutes. Setup $10,000, less than the build because the builder supplies the inbox, connectors and review queue; model use $0.40 a request; upkeep 3 hours a month. Hosting for the small server is not costed.",
   "<strong>Build.</strong> The companion paper's reference build: setup $15,000, model use $0.40 a request including hosting, upkeep 3 hours a month [@p2]."]),
 T(4, "Three-year comparison for the quote-request agent (CAD, illustrative).", ["Item", "Buy", "Configure", "Build"], [
   ["Minutes saved per routine draft", "10", "17", "17"],
   ["Yearly benefit B", f(B["benefit"]), f(C["benefit"]), f(D["benefit"])],
   ["Platform or licence, per year", f(B["platform"]), f(C["platform"]), "included in model use"],
   ["Model use, per year", "included in licence", f(C["model"]), f(D["model"])],
   ["Upkeep, per year (at an assumed $90/h)", f(B["upkeep"]), f(C["upkeep"]), f(D["upkeep"])],
   ["Setup (one time)", f(B["setup"]), f(C["setup"]), f(D["setup"])],
   ["Three-year cost TCO<sub>3</sub>, Eq. (2)", f(B["tco3"]), f(C["tco3"]), f(D["tco3"])],
   ["Three-year net benefit N<sub>3</sub>", f(B["net3"]), f(C["net3"]), f(D["net3"])],
   ["Payback, Eq. (3), months", f"{B['payback']}", f"{C['payback']}", f"{D['payback']}"]],
  "Benefit uses the companion paper's route mix (65% drafts, 10% clarifications, 25% escalations), 5 minutes saved per clarification and none per escalation, 60 requests a week for 48 weeks and $45 an hour. Licence prices and minutes saved for the buy option are assumptions."),
 P("Figure 2 plots the cumulative net benefit. Buy and configure both pay back in about six months (5.7 and 6.1), but buy saves the least each year, so after three years it returns a little over half as much as the other two. Configure and build finish within about $2,100 of each other, well inside the uncertainty of the assumptions. The dotted line shows the buy option if the built-in agent could apply the shop's pricing: it would then be the best of the four. In this model, whether the agent fits the process matters more than which route delivers it, but that result follows from the assumed 10 against 17 minutes: buy would match configure if a draft saved about 15 minutes. The buy case is also given the same routing as the others, which favours it, since without the shop's rules someone must still decide which requests to escalate."),
 P("Two sensitivities are worth noting. If the built-in agent could apply the shop's pricing, its payback would fall to about three months and its three-year net benefit would rise to about $55,900, the best of the four cases. If, instead, the shop could not find anyone to maintain a configured or built agent, upkeep would fall to whoever was available and the agent would drift, a risk the cost model does not capture but which the scoring in Section 6.2 does. Configure's advantage over build is also fragile: with the same $15,000 setup and 4 hours a month of upkeep for two systems, its three-year net benefit falls to about $40,500, below build's."),
 FIG(2, "Line chart of cumulative net benefit in Canadian dollars over 36 months. Buy starts at minus 5,000 and reaches 26,400; configure starts at minus 10,000 and reaches 48,800; build starts at minus 15,000 and reaches 46,700. A dotted line for buy if it fitted fully starts at minus 5,000 and reaches 55,900.",
     "Cumulative net benefit of the three options for the quote-request agent, with the buy option shown again as if it could apply the shop's pricing. Fit, not price, separates the outcomes."),
 H("6.2 Scoring"),
 P("Table 5 scores the options against the criteria of Table 2. The scores are the author's judgment for this illustrative shop."),
 T(5, "Weighted scores for the quote-request agent, Eq. (1).", ["Criterion (weight)", "Buy", "Configure", "Build"], [
   ["Process fit (20)", "2", "5", "5"], ["Control boundary (20)", "2", "4", "5"], ["Data control and location (15)", "3", "4", "4"],
   ["Three-year value (15)", "3", "5", "5"], ["Skills needed (10)", "5", "3", "2"], ["Integration (10)", "4", "4", "4"],
   ["Portability (5)", "2", "3", "5"], ["Time to value (5)", "5", "4", "3"],
   ["<strong>Weighted score S</strong>", "<strong>59</strong>", "<strong>84</strong>", "<strong>87</strong>"]],
  "Scores 1 (poor) to 5 (strong); for skills, a higher score means fewer skills are needed. Configure and build both score 5 on process fit and on three-year value, since both apply the shop's rules and their net benefits differ by about 4%. Author's judgment for the illustrative shop."),
 P("Build scores highest, 87 against 84 for configure, and would still lead with a skills score of 1. The gap is smaller than a one-step change in any heavily weighted score, so the scores alone do not separate the two; they do rule out the buy option as assumed here. For a 40-person shop with no developer, both realistic choices involve a partner, and the deciding questions are practical: who will maintain the agent in year two, and how much of the shop's pricing logic already exists in a form that can be put behind a server. Both options share one element: a small rules and pricing server that the shop owns and can test, as the companion paper describes [@p2]. For this shop the recommendation is to build that server first, then either build the agent with the partner who will maintain it, or configure it in a workflow builder if no such partner can be found."))

sec(7, "A Decision Tree and Questions for Vendors",
 P("Figure 3 condenses the method into four questions. It starts from software the firm already has, because a good fit there is the cheapest route. If no existing agent fits, the next question is maintenance, because every other route needs someone to look after it; \"wait\" is a legitimate answer when nobody can, and improving the data and the procedure first is useful whatever route follows [@ready]. Only then does the tree ask whether the process is core enough to justify a build."),
 FIG(3, "Decision tree with four questions. First: does software you already use offer an agent for this process? If yes, can it apply your rules, hold drafts for release and log every step? If yes, buy and pilot it in draft mode against your answer key. If there is no such agent, or it does not fit: do you have, or can you hire, someone to maintain it after launch? If no, wait, fixing data and procedure first, then ask again. If yes: is the process core to how you win work, or are control needs unusual? If yes, build with the partner who will maintain it; if no, configure with your own rules and pricing server.",
     "A decision tree for a small firm's first agent. Every route still ends in a draft-mode pilot against the firm's own answer key."),
 P("Because many products are labelled agents without behaving like them [@gartner], the questions in Table 6 are worth asking before any purchase or build. Each can be answered with a document or a short test, and answers given only in a demonstration should be treated as unproven."),
 P("A trial need not be long. A practical sequence is to shortlist two options with the decision tree, ask each the ten questions in writing, run each in draft-only mode for two to four weeks on the same set of past requests, and compare the results against gates set in advance, as the companion paper and this journal's evaluation paper describe [@p2, @eval]. The comparison should include the time the estimator spent correcting drafts, not only how many drafts were produced, and the cost meter read at the end of the trial."),
 T(6, "Ten questions to put to any agent vendor or partner.", ["#", "Question", "What a good answer looks like"], [
   ["1", "Which actions can the agent take, and can each be switched off?", "A list of actions, with send and approve able to be removed or held for approval"],
   ["2", "Can it run in draft-only mode for a trial?", "Yes, with drafts going to a review queue"],
   ["3", "Can a write step call our own server or webhook before it completes?", "Yes, through an API, webhook or MCP"],
   ["4", "What is logged for each run, and for how long?", "Every model step and tool call, exportable, with stated retention"],
   ["5", "Where are data stored, and where is the model run?", "Both locations named in writing, with the contract terms"],
   ["6", "Is our data used to train models?", "No, stated in the terms"],
   ["7", "What exactly is metered, and what happens at the limit?", "A unit (user, credit, task) and a published rate; no silent overage"],
   ["8", "Which models can it use, and can we change them?", "A choice of models, or a clear statement of the one used"],
   ["9", "How do we test it against our own cases?", "A way to run a set of past requests and compare results"],
   ["10", "If we leave, what can we take with us?", "Prompts, configurations and logs in an open format"]],
  "Author's checklist, drawing on [@sec] and [@eval]."))

sec(8, "Limits",
 L([
   "<strong>Prices change.</strong> Product facts and prices were checked on December 5, 2026, from the vendors' own pages, and many will have changed by the time this is read. The method, not the numbers, is the contribution.",
   "<strong>Route types, not products.</strong> Table 3 assesses kinds of route. Individual products vary, and each should be tested against the controls in a trial.",
   "<strong>Illustrative economics.</strong> The buy option's licence price and minutes saved, the setup costs and the exchange rates are assumptions. The comparison shows how fit drives value, not what a given product will return.",
   "<strong>Judgment in the scores.</strong> The weights and scores in Tables 2 and 5 are the author's; a firm should set its own, ideally with the people who will run the agent.",
   "<strong>Fit is counted twice.</strong> Process fit enters Table 5 directly and again through three-year value, so one assumption carries 35% of the weight; a firm may prefer to drop one of the two.",
   "<strong>Competing interests.</strong> The author's firm, Chmltech Ltd., provides AI agent consulting and build services, including arrangements like the one recommended here.",
   "<strong>The external evidence is limited.</strong> The study comparing bought and built projects concerns enterprises rather than small firms, rests on self-reported results from 52 interviews and 153 survey responses, had too little data to assess hybrid build-and-buy projects of the kind recommended here, and has been criticized for its method and its definition of success [@nanda, @hpc]."]))

sec(9, "Conclusions",
 P("The build, buy or configure question has a less dramatic answer than vendor marketing suggests. For a small firm's first agent, four points stand out:"),
 L([
   "<strong>Fit drives value.</strong> An agent that cannot apply the firm's own rules saves less on every request; in the worked example that gap outweighs differences in licence price, and a trial should measure it rather than assume it.",
   "<strong>Test control before features.</strong> The five controls of Table 3 separate a safer agent from a riskier one. A route that cannot provide C1, or cannot reach the firm's own server for C2 and C3, is ruled out, whatever its demonstration shows.",
   "<strong>Own the boundary, rent the rest.</strong> A small server holding the firm's prices and rules, called by whatever agent the firm uses, gives most of the control of a build at a fraction of the effort.",
   "<strong>Separate storage from processing.</strong> Ask where data are stored and where the model runs, and get both answers in writing."]),
 P("Whatever the route, the next step is the same: a draft-mode trial against the firm's own past requests, with gates set in advance, as the companion paper describes [@p2]."))

sections = copy.deepcopy(S)
refs = jmark.number_refs(sections, {k: {"text": t, "url": u} for k, (t, u) in REFS.items()})
d = {"slug": SLUG, "volume": 106, "issue": 33, "published": "2026-12-06", "revised": "2026-12-06",
     "title": "Build, Buy or Configure? Choosing How a Small Firm Gets Its First AI Agent",
     "short_title": "Build, Buy or Configure? Choosing an Agent Route",
     "meta": "How a small firm should choose between buying, configuring or building its first AI agent: route types, a control-boundary test, Canadian data and 3-year costs.",
     "author": {"name": "Quak Foo Lee", "role": "Chief Technology Officer", "org": "Chmltech Ltd.",
                "division": "Division of Artificial Intelligence and Machine Learning", "location": "Vancouver, BC, Canada"},
     "abstract": ABSTRACT,
     "keywords": ["AI agents", "small and medium-sized enterprises", "build versus buy", "no-code", "agent platforms", "total cost of ownership", "data residency", "vendor selection"],
     "sections": sections, "references": refs, "corrections": [], "downloads": []}
out = REPO / "content/journal" / f"{SLUG}.json"
out.write_text(json.dumps(d, ensure_ascii=False, indent=1))
print("written", out, len(refs), "refs")
