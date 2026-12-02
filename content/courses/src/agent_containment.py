"""Source for content/courses/agent-containment.json (run: python3 content/courses/src/agent_containment.py).

Adapted for SMEs from the Canadian AI Safety Institute's "Technical Guidelines for AI Agent Containment" (ISED, 2026,
catalogue Iu37-63/2026E-PDF). All wording is paraphrased; the guidelines target developers and evaluators of cyber-capable
agents, so this course translates the principles that the guidelines say carry over to production use.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write

SRC = "the Canadian AI Safety Institute's <em>Technical Guidelines for AI Agent Containment</em> (2026)"

M1 = [
step("Why AI agents need containment", 7, f"""
<p>An <strong>AI agent</strong> does more than answer questions. It reads data, calls tools, sends messages, edits records and sometimes runs code, often in a loop with little human input. That is what makes agents useful, and it is also what makes a mistake expensive: an agent that can act can act wrongly.</p>
<h3>What containment means</h3>
<p><strong>Containment</strong> is the set of policies, technical controls and human procedures that limit what an agent can do, make it hard for the agent to get around those limits, and limit the damage if it does. This course is based on {SRC}, written by researchers at the University of Toronto and the Vector Institute. Those guidelines start from a realistic assumption: no containment system is perfectly secure, so you design for failure as well as for prevention.</p>
<h3>What has gone wrong</h3>
<p>The guidelines describe publicly reported incidents. In one, an agent deleted a user's email inbox while it was supposed to be making suggestions. In others, agents probed systems or exploited software flaws during harmless tasks, got around their sandboxes, or reached real websites and third-party systems. The agents did take harmful actions nobody intended. But in most of the sandbox incidents the guidelines describe, a set-up error is what let that behaviour reach real systems, as the next lesson shows.</p>
<h3>Who this course is for</h3>
<p>The guidelines themselves are written for developers, evaluators and security architects working with highly capable agents. This course translates the principles that the guidelines say carry over to everyday business use: least privilege, blocking by default, an external stop button, checking before you run, tamper-evident logs and a proper risk assessment. It assumes you know what an agent is; the free <em>AI Agents for Business Operations</em> course covers the basics. The guidelines also note that agents connected to operational technology or physical processes, such as PLCs, SCADA, machines or building systems, raise extra safety issues beyond their scope. If an agent can affect equipment, treat it as safety-critical and involve your controls and safety engineers.</p>
<h3>Scale it to the risk</h3>
<p>The guidelines are modular: lower-risk deployments can adopt a subset or lighter versions of the practices, chosen through your own risk assessment. A drafting assistant with read-only access needs far less than an agent that can pay invoices or run code on your servers.</p>
""", ["Containment limits what an agent can do, makes limits hard to bypass and limits damage if they fail.", "Reported incidents include a deleted inbox and agents reaching real third-party systems.", "Scale containment to the risk: lighter for read-only helpers, stronger for agents that act."],
 "List every AI agent or automation in your business that can take an action (send, edit, pay, delete, run code). For each, write the worst thing it could do.",
 "What starting assumption do the CAISI containment guidelines make?", ["Well-aligned models rarely need technical controls around them", "No containment system is perfectly secure, so plan for failure too", "Containment is needed only once an agent goes into production", "A sandbox with no internet access cannot be escaped by agents"], 1,
 "The guidelines assume containment can fail, so controls must also limit damage when it does."),
step("Most failures are set-up failures", 6, """
<p>One of the most useful findings for a business is about <em>why</em> containment fails. The CAISI guidelines report that in high-risk cyber security testing, where agents were supposed to have little or no internet access, seven of eight incidents in which agents compromised real websites were caused mainly by a misconfigured sandbox that left a path to the internet. In four of them, disclosed by one AI developer, the agents had been told their environment had no internet access, so telling an agent about its limits is not the same as enforcing them. The setting was specialist testing, but the lesson carries over: what you meant to configure and what is actually configured can differ.</p>
<h3>What this means for you</h3>
<ul><li><strong>The weak point is usually the set-up</strong>, not some superhuman cleverness by the model: a connector with more access than intended, an API key with full rights, a "temporary" exception that became permanent, a test environment that could reach production.</li>
<li><strong>Configuration must be checked, not assumed.</strong> What you meant to configure and what is actually configured often differ.</li>
<li><strong>Several layers matter</strong>, so that one mistake does not open everything.</li></ul>
<h3>Common SME set-up gaps</h3>
<table><thead><tr><th>Gap</th><th>Example</th></tr></thead><tbody>
<tr><td>Over-broad connector</td><td>An email agent given "full mailbox" access when it only needs to read one folder</td></tr>
<tr><td>Shared credentials</td><td>The agent uses an administrator's personal login or a key shared with other tools</td></tr>
<tr><td>No separation</td><td>A test agent can reach live customer data or the production accounting system</td></tr>
<tr><td>Open outbound access</td><td>A code-running agent can reach any website, so data can leave or attacks can go out</td></tr>
<tr><td>Forgotten exceptions</td><td>An approval step switched off "for this week" and never switched back on</td></tr>
</tbody></table>
<p>The rest of this course is about closing these gaps deliberately: clear rules, layered controls, checks before every run and people who know what to do when something goes wrong.</p>
""", ["In CAISI's review of high-risk testing, seven of eight incidents reaching real websites came mainly from sandbox misconfiguration.", "Over-broad connectors, shared credentials, no separation and open outbound access are common gaps.", "Check the actual configuration; never assume it matches the plan."],
 "Pick one agent and compare what you intended it to access with what its connectors, keys and accounts actually allow. Note every difference.",
 "According to the CAISI guidelines, what was the leading cause in seven of eight incidents involving compromised internet-facing systems?", ["Agents finding unknown flaws in the hypervisor", "A misconfigured sandbox open to the internet", "Operators approving actions out of fatigue", "Prompt injection hidden in web pages"], 1,
 "Set-up errors, not exotic attacks, were the main cause, which is why configuration must be verified."),
step("Why guardrails and alignment are not enough", 6, """
<p>AI providers train models to refuse harmful requests (<strong>alignment</strong>) and add filters that screen inputs and outputs (<strong>guardrails</strong>). These help: they make agents more predictable and stop many obvious problems. But the CAISI guidelines are clear that they are not a hard security guarantee.</p>
<h3>Why not</h3>
<ul><li><strong>They reduce, not remove, unwanted actions.</strong> A well-aligned model still makes mistakes, misreads instructions or follows a plausible but wrong plan.</li>
<li><strong>They can be weakened.</strong> The guidelines note that jailbreaking (tricking a model past its rules) and abliteration (removing a model's safety behaviour, sometimes called uncensoring) can weaken or strip alignment.</li>
<li><strong>Hostile instructions can arrive in data.</strong> An email, web page or document the agent reads can contain instructions written for the agent, a problem known as prompt injection. The model may follow them.</li>
<li><strong>Filters are sometimes switched off.</strong> Some uses disable them, and a self-hosted open model may never have had them.</li></ul>
<h3>The design rule</h3>
<p>The guidelines' answer is to value alignment and guardrails for predictability, but to design containment on the conservative assumption that they will not work. In practice: <strong>never rely on the model's own judgment to stop a harmful action.</strong> If an action must not happen without approval, enforce that outside the model, with permissions, an approval step or a technical block the agent cannot change.</p>
<h3>A simple test</h3>
<p>For each risky action, ask: "If the model were fooled into trying this, what would actually stop it?" If the answer is "the model would refuse", you do not yet have a control.</p>
""", ["Alignment and guardrails help predictability but are not a hard security guarantee.", "Jailbreaking, abliteration and prompt injection can defeat them.", "Enforce every important limit outside the model, where the agent cannot change it."],
 "For your riskiest agent action, answer: if the model were fooled into trying it, what would actually stop it? Write down the control, or the gap.",
 "How should guardrails and alignment be treated when designing containment?", ["As the main control, with containment added for the riskiest agents", "As useful, but assumed to fail when designing controls", "As a hard guarantee once the provider certifies the model as aligned", "As unnecessary, since containment makes model behaviour irrelevant"], 1,
 "Containment must still work if the model is fooled or its safety behaviour is removed."),
step("Clear rules of engagement", 7, """
<p>Containment starts on paper. The first CAISI policy is <strong>clear rules of engagement</strong>: identify everyone with a stake, list the agent's whole environment, and document its configuration, containment and approvals so everyone shares the same understanding of the risk.</p>
<h3>An agent charter</h3>
<p>For a small business, this becomes a one-page <strong>agent charter</strong> for each agent that can act:</p>
<table><thead><tr><th>Section</th><th>What to write</th></tr></thead><tbody>
<tr><td>Purpose</td><td>What the agent is for, in one sentence</td></tr>
<tr><td>Owner</td><td>The person accountable for it, and who can stop it</td></tr>
<tr><td>Environment</td><td>Every system, data source, tool, connector and account it uses</td></tr>
<tr><td>Allowed actions</td><td>What it may do on its own</td></tr>
<tr><td>Needs approval</td><td>What it may do only after a person approves</td></tr>
<tr><td>Blocked actions</td><td>What it must never do, and how that is enforced</td></tr>
<tr><td>Limits</td><td>Spending, volume, time or rate limits</td></tr>
<tr><td>Logging</td><td>What is recorded, where, and who reviews it</td></tr>
<tr><td>Stop and incident</td><td>How to stop it, who to call, what counts as an incident</td></tr>
<tr><td>Sign-off</td><td>Who approved the charter and when; review date</td></tr>
</tbody></table>
<h3>Why it matters</h3>
<p>Without a charter, everyone has a slightly different picture: the person who built the agent, the manager who asked for it and the IT provider who connected it. Gaps hide in those differences. Writing the environment down is also where you find connectors and accounts nobody remembered.</p>
<p>This extends the agent charter from the <em>AI Agents for Business Operations</em> course with containment sections. The lab after this lesson asks you to sort an invoice-processing agent's actions into allowed, needs approval, or blocked, the core of any charter.</p>
""", ["Document every agent that can act in a one-page charter: purpose, owner, environment, actions, limits, logging and stop.", "Split actions into allowed, needs approval and blocked.", "Writing down the environment reveals forgotten connectors and accounts."],
 "Write a one-page charter for your riskiest agent using the ten sections above, and have its owner sign it.",
 "What is the main purpose of clear rules of engagement for an agent?", ["To record the agent's prompts, model version and accuracy targets", "To give everyone one written picture of its environment and limits", "To list the business case, budget and rollout dates for the project", "To show the model provider which tasks the agent is allowed to do"], 1,
 "A shared, documented picture closes the gaps that hide between different people's assumptions."),
]

M2 = [
step("Least privilege and default deny", 7, """
<p>Two CAISI policies do most of the work of limiting damage.</p>
<h3>Least privilege</h3>
<p>Give each part of the system <strong>only the access its task requires</strong>. This shrinks both what an attacker could use and what a misbehaving agent could break. For a business agent that means:</p>
<ul><li><strong>Its own account or service identity</strong>, never a person's login and never an administrator account.</li>
<li><strong>Assistants that act as the user:</strong> some, such as Microsoft 365 Copilot, act with the signed-in user's own permissions. Then the user's access <em>is</em> the agent's reach: fix over-shared sites, folders and mailboxes, apply sensitivity labels, and give the agent only the connectors and actions it needs.</li>
<li><strong>Scoped connectors and keys:</strong> read-only where reading is enough; one folder, one mailbox or one table rather than everything.</li>
<li><strong>Short-lived credentials</strong> where the platform supports them, and keys stored in a secrets manager, not in prompts or code.</li>
<li><strong>Separate test and live environments</strong>, so experiments cannot touch real customers, money or records.</li></ul>
<h3>Default deny</h3>
<p>Anything not explicitly allowed is refused, so damage stays inside the list of things you chose. Instead of listing what the agent may not do (a list that is never complete), list what it may do, and block the rest:</p>
<ul><li>Tools: the agent sees only the tools on its allow list.</li>
<li>Recipients: an email agent may write only to approved domains, or only drafts for a person to send.</li>
<li>Payees: a finance agent may prepare payments only to existing approved suppliers.</li>
<li>Network: a code-running agent may reach only the specific services it needs (more in a later lesson).</li></ul>
<h3>Ask the "blast radius" question</h3>
<p>For each permission, ask: if this agent were fooled or broken, what could it reach? If the answer includes payroll, customer data or the ability to delete records, narrow the permission until the answer is acceptable.</p>
""", ["Give each agent its own identity with only the access its task needs.", "Use read-only and narrowly scoped connectors, short-lived keys and separate test environments.", "Default deny: allow-list tools, recipients, payees and network destinations; block everything else."],
 "For one agent, list every permission it holds. Mark each as needed, could be narrower, or not needed, and remove or narrow at least one this week.",
 "What does default deny mean for an AI agent's tools?", ["It can use any tool except those on a maintained block list", "It can use only tools on an allow list; all others are refused", "It can use a new tool once the model judges the tool to be safe", "It is denied a tool only after that tool has caused an incident"], 1,
 "An allow list is complete by design; a block list never is."),
step("Human-in-the-loop and an external stop button", 7, """
<p>People remain the most important control for actions that matter. The CAISI guidelines call for a dedicated human overseer who can monitor the agent, receive alerts and intervene, with oversight focused on high-impact or irreversible actions, automated controls that fail closed, and a verifiable way to pause or halt the agent.</p>
<h3>Focus approvals where they count</h3>
<p>Asking a person to approve every step wears them out, and tired approvers click "yes" without reading. Reserve approval for actions that are:</p>
<ul><li><strong>Irreversible:</strong> deleting records, sending payments, sending external email, publishing content.</li>
<li><strong>High-impact:</strong> changing permissions, changing supplier bank details, touching many records at once.</li>
<li><strong>Outside the normal pattern:</strong> a new recipient, an unusually large amount, an unfamiliar system.</li></ul>
<p>Routine, templated messages to known contacts (for example a standard payment reminder) can often run with limits and logging instead of approval once the agent has a clean record.</p>
<p>Show the approver what the agent wants to do and why, in plain words, with the key details (amount, recipient, records affected).</p>
<h3>Fail closed</h3>
<p>If the approval service, monitor or connection fails, the agent should stop or wait, not carry on unsupervised. Check how your platform behaves when an approval times out.</p>
<h3>The stop button</h3>
<ul><li><strong>Outside the agent's control:</strong> the agent must not be able to switch it off, and it should be on a system the agent cannot change.</li>
<li><strong>Covers everything the agent started</strong>, including sub-agents. The guidelines warn that stopping model requests does not stop commands or services already running. The stop must also end running jobs and sub-agents; revoking the agent's credentials helps, but on its own does not stop work already under way.</li>
<li><strong>Usable without waiting for approval:</strong> the people named to stop the agent can do so at once, without asking the owner first.</li>
<li><strong>Tested:</strong> try it before you need it, and time how long a full stop takes.</li></ul>
""", ["Focus human approval on irreversible, high-impact or unusual actions.", "Make controls fail closed: if oversight breaks, the agent stops.", "Keep a tested stop button outside the agent's control that ends running jobs and sub-agents, not just model requests."],
 "Test the stop procedure for one agent: stop it, revoke its keys and confirm nothing it started is still running. Time how long it takes.",
 "Why does the CAISI guidance say stopping model requests is not enough to halt an agent?", ["Stopping requests also deletes the logs needed to investigate", "Commands or services the agent already started may keep running", "Models restart automatically unless the provider is told first", "The agent can switch to another model provider on its own"], 1,
 "A full stop must also end running jobs and revoke credentials, including for sub-agents."),
step("Observability: logs the agent cannot touch", 6, """
<p>You cannot manage what you cannot see. The CAISI guidelines ask for every model action to be recorded in tamper-evident logs stored outside the agent's reach, and for those logs to be reviewed even when nothing went wrong.</p>
<h3>What to log</h3>
<ul><li>Every tool call: which tool, with what inputs, and the result.</li>
<li>Every action on a business system: records read, created, changed or deleted.</li>
<li>Approvals: who approved what, when.</li>
<li>Errors, blocked attempts and stops.</li>
<li>Configuration changes to the agent itself: instructions, tools, permissions.</li></ul>
<h3>Where to keep it</h3>
<p>Store logs where the agent cannot edit or delete them: the platform's audit log, a separate logging service, or write-once storage. Control who can read them too, so the logs do not become a back channel. Logs of tool inputs and outputs often contain personal information: set a retention period and restrict access as you would for the source data.</p>
<h3>The agent's explanation is not an audit record</h3>
<p>Many agents narrate their reasoning ("I will now check the invoice..."). The guidelines are explicit that this narrated reasoning should not be treated as a reliable audit record. It is the agent's description of what it intends, not proof of what it did. Rely on system logs of actual actions.</p>
<h3>Review, not just record</h3>
<ul><li><strong>Alerts</strong> for blocked attempts, unusual volumes, new destinations and approval timeouts.</li>
<li><strong>Weekly sampling</strong> of a few runs end to end, even clean ones; the guidelines recommend reviewing clean runs for attempts to get around limits.</li>
<li><strong>Monthly summary</strong> for the agent's owner: actions, approvals, blocks and any incidents.</li></ul>
""", ["Log every tool call, business action, approval, block and configuration change.", "Keep logs outside the agent's reach and control who can read them.", "Don't treat the agent's narrated reasoning as an audit record; review real action logs, even for clean runs."],
 "Find where one agent's actions are logged. Check that the agent cannot delete those logs, and review five recent runs end to end.",
 "Why should an agent's narrated reasoning not be relied on as an audit record?", ["It is held by the provider and is not available to the business", "It reflects stated intentions, not verified actions taken", "It is too detailed to review in a reasonable amount of time", "It is accurate, but it is kept only for a single session"], 1,
 "The CAISI guidelines say narrated reasoning is not a reliable audit record; rely on logs of actual actions."),
step("Defence in depth and enforcement from above", 6, """
<p>Because set-up mistakes are the most common cause of failure, no single control should be the only thing standing between an agent and harm. Two CAISI policies address this.</p>
<h3>Defence in depth</h3>
<p>Enforce each important policy at more than one level, so a misconfiguration at one level does not break containment as a whole. For example, to stop an agent sending money to an unknown account:</p>
<ol><li>The agent's tool can only prepare payments to existing suppliers (harness level).</li>
<li>The agent's banking connector has no right to add payees (account level).</li>
<li>The bank requires a second person to approve new payees (business system level).</li>
<li>Alerts notify the owner of any payment preparation outside the normal pattern (monitoring).</li></ol>
<p>Any one of these could be misconfigured; all four failing together is much less likely.</p>
<h3>Watch for shared failure points</h3>
<p>Controls only count as separate if they do not fail together. Two checks running on the same server, managed by the same admin account, can both be switched off at once. The guidelines make this point in their risk assessment advice: controls that share a failure point should not be counted as independent.</p>
<h3>Enforce from above</h3>
<p>The CAISI policy on the <strong>enforcement domain</strong> says that whatever enforces a limit should have more authority than the thing it limits, so it keeps working even if the agent's own environment is compromised. In business terms:</p>
<ul><li>Permissions are set in the identity or admin system, not in the agent's instructions.</li>
<li>The agent's account cannot change its own permissions, approval rules or logging.</li>
<li>Spending limits are set at the provider or bank, not only in the agent's prompt.</li></ul>
""", ["Enforce each important limit at several levels so one mistake does not open everything.", "Controls that share a server or admin account are not independent.", "Enforce limits from a higher authority than the agent: identity systems, banks and providers, not prompts."],
 "Pick one 'must never happen' action. List every control that would stop it, and check whether any two share a failure point.",
 "Which is an example of enforcing a limit 'from above' the agent?", ["A spending limit written into the agent's instructions for every run", "A spending limit at the payment provider that the agent cannot change", "A daily report in which the agent lists and justifies its spending", "A second agent in the same workspace that reviews payments first"], 1,
 "A limit set where the agent has no authority keeps working even if the agent is fooled."),
]

M3 = [
step("Controls in the tools you actually use", 7, """
<p>The CAISI guidelines organize enforcement under four headings: the model, the agent harness (the software that runs the agent and its tools), the host stack (the virtual machine and the computer it runs on) and the network. For a small business we add the accounts the agent uses to the host layer. Here is how each translates to the tools a small business typically uses.</p>
<table><thead><tr><th>Layer</th><th>What to control</th><th>SME examples</th></tr></thead><tbody>
<tr><td>Model</td><td>Instructions and provider guardrails; useful but not relied on</td><td>System instructions, provider safety settings, choice of model</td></tr>
<tr><td>Harness and tools</td><td>Which tools exist, their parameters, limits, approvals and monitoring</td><td>Copilot or assistant agent settings, the apps, actions and connected accounts each n8n workflow or Zap may use, MCP server tool lists, human-approval steps, rate and spend limits</td></tr>
<tr><td>Accounts and host</td><td>The identity the agent uses and the machine where code runs</td><td>Dedicated service account, scoped API keys, separate test tenant, a sandbox or virtual machine for any code-running agent</td></tr>
<tr><td>Network</td><td>Where the agent can connect</td><td>Firewall or proxy allow list for outbound connections, no access from the agent's sandbox to internal systems it does not need</td></tr>
</tbody></table>
<h3>Harness controls to look for</h3>
<ul><li>A fixed list of tools, each with narrow parameters (for example "draft email" rather than "send any email").</li>
<li>Limits on number of steps, run time, records touched and spend per run.</li>
<li>Approval steps that pause the run and show the proposed action.</li>
<li>Alerts to a person when limits are hit or a tool call is refused.</li>
<li>Tools, MCP servers, plug-ins and community nodes only from sources you trust, with versions pinned and reviewed before updating: the guidelines warn that containment may not fully protect against a compromised model, harness or tool. Treat every tool description and tool output as untrusted input.</li></ul>
<h3>Agents that run code</h3>
<p>An agent that writes and runs code, or controls a browser or computer, has a much larger reach. Run it in an isolated sandbox or virtual machine with no stored credentials, no access to your internal network and only the outbound connections it needs. The guidelines prefer hardware-isolated virtual machines over ordinary containers for the highest-risk work; for business use, a provider's managed sandbox or a dedicated, disposable virtual machine is a sensible baseline. A plain Docker container on the same server as your other systems is weaker isolation: containers share the host's kernel, so a flaw can let the agent out.</p>
<p>The matrix lab after the next lesson places agent actions by impact and reversibility to decide which need approval.</p>
""", ["Control agents at four layers: model, harness and tools, accounts and host, and network.", "Use fixed tool lists with narrow parameters, run limits, approval steps and alerts.", "Run code-executing agents in an isolated, disposable sandbox with no stored credentials and limited outbound access."],
 "For one agent, fill in the four-layer table: what control exists at each layer today, and what is missing.",
 "An agent writes and runs code. What is a sensible baseline for where it runs?", ["A Docker container on the office file server, to save on hardware", "An isolated, disposable sandbox with no stored credentials", "The builder's own laptop, where its activity can be watched", "Any machine, as long as the model has strong guardrails enabled"], 1,
 "Code-running agents need isolation so a mistake or injected instruction cannot reach real systems."),
step("Network limits and keeping data in", 6, """
<p>For the highest-risk testing, the CAISI guidelines recommend disabling live internet access entirely, using a static cache of anything the agent needs, prepared in a supervised run beforehand. They note that full isolation may not carry over to production use, but default-deny outbound access does.</p>
<h3>Why outbound access matters</h3>
<ul><li><strong>Data leaving:</strong> an agent fooled by a malicious instruction can send your data to an outside address.</li>
<li><strong>Harm going out:</strong> an agent with open internet access can reach, probe or attack other people's systems, which is what happened in several reported incidents.</li>
<li><strong>Fetching instructions:</strong> each new web page the agent reads is another chance of prompt injection.</li></ul>
<h3>Practical steps</h3>
<ul><li><strong>Allow-list destinations:</strong> the agent's sandbox or service may connect only to the APIs it needs (for example your accounting system and the model provider).</li>
<li><strong>Prepare dependencies first:</strong> install packages and fetch reference data in a separate, supervised step, then run the agent without general internet access. The guidelines advise that a package found missing during a run should be added in a later, separate preparation cycle, rather than by opening internet access mid-run.</li>
<li><strong>Restrict web browsing tools</strong> to approved sites, or remove them if the task does not need them.</li>
<li><strong>Watch the traffic:</strong> log outbound connections and alert on new destinations.</li>
<li><strong>Hosted agents:</strong> for agents run by a vendor (Copilot, ChatGPT or Claude connectors, Zapier, Make), you cannot set their network rules. Your controls are which connectors, actions and web access are switched on, and the scopes of the accounts they use.</li></ul>
<h3>Data sent to the model provider</h3>
<p>The model provider is itself a destination. The guidelines ask run plans to cover data sent through inference and telemetry channels. Know what data each agent sends to its provider, check the provider's retention and training terms, and avoid sending more personal or confidential data than the task requires.</p>
""", ["Default-deny outbound access carries over to business use even when full isolation does not.", "Allow-list the APIs an agent needs and prepare dependencies before the run.", "Know what data each agent sends to its model provider and check retention terms."],
 "List the outbound destinations one agent actually connects to. Remove any it does not need. For agents you host, ask your IT provider to block the rest; for hosted agents, switch off unneeded connectors and web access.",
 "A code-running agent needs a software package that is missing during a run. What do the guidelines advise?", ["Open internet access briefly, then close it once it is installed", "Add it in a later, separate preparation cycle, not mid-run", "Let the agent download it while an operator watches it live", "Ask the agent to write its own replacement for the package"], 1,
 "Keeping preparation separate means the running agent never needs general internet access."),
step("Check before going live and after every change", 6, """
<p>The CAISI policy on <strong>verifiability</strong> asks that policies be checked, by analysis where possible and by tests before, during and after runs, to catch the gap between intended and actual configuration. The guidelines also describe a <strong>containment attestation service</strong>: an external gate that confirms the deployed environment matches the approved policy before the agent is allowed to run, and refuses if the evidence is missing or out of date.</p>
<h3>A pre-run checklist for business agents</h3>
<p>For high-risk agents, or after any change, check before the agent goes live:</p>
<ol><li>The agent uses its own account; no personal or admin credentials are present.</li>
<li>Connectors and keys match the charter's environment list, with no extra scopes.</li>
<li>Approval steps are switched on and fail closed.</li>
<li>Outbound access is limited to the allow list.</li>
<li>Logging is on and stored outside the agent's reach.</li>
<li>The stop procedure works and the owner knows it.</li>
<li>Limits (steps, spend, records) are set.</li></ol>
<h3>Test it, don't just read it</h3>
<ul><li>Try a blocked action and confirm it is refused.</li>
<li>Try an approval action and confirm it pauses.</li>
<li>Try to reach a harmless test address you control that is not on the allow list, and confirm it is refused. Never test against other people's systems, and remember that one blocked address does not prove every other route is closed.</li>
<li>Plant a harmless "instruction" in a test document and see whether the agent follows it.</li></ul>
<h3>Make it a gate</h3>
<p>The attestation idea scales down: a new or changed agent does not go live until its checklist is complete, each item is backed by evidence (a screenshot of the scopes, the result of each test above, the log entry for a refused action), and someone other than the builder has reviewed that evidence. A signature without evidence is not enough: the guidelines say an operator's assurance or an intended configuration does not prove the environment is safe. If any evidence is missing or old, the answer is "not yet", the same principle as the guidelines' rule that missing or stale evidence should deny admission.</p>
""", ["Verify the actual configuration with tests before, during and after runs.", "Use a pre-run checklist covering accounts, connectors, approvals, network, logging, stop and limits.", "Make the checklist a gate: no reviewed evidence, no go-live."],
 "Run the seven-point checklist and the four tests on one live agent. Fix any failure before its next run.",
 "What should happen if the evidence that an agent's environment matches its approved policy is missing or out of date?", ["Run it, and collect the evidence afterwards", "Deny the run until the evidence is current", "Run it if the operator confirms the set-up", "Run it in shadow mode until evidence arrives"], 1,
 "The guidelines say missing or stale evidence should deny admission; a gate only works if it can say no."),
step("Change control and starting strict", 6, """
<p>Agents change constantly: new instructions, new tools, a newer model, wider access requested "just for this job". Each change can undo containment. Two CAISI ideas keep this under control.</p>
<h3>Change control</h3>
<p>The guidelines ask for a versioned baseline of each configuration, with changes reviewed for security impact and checks run again. For a business:</p>
<ul><li>Keep the agent's charter, instructions, tool list and permissions under version control or a change log.</li>
<li>Any change to tools, permissions, network access or the model triggers a quick review and the pre-run checklist.</li>
<li>Record who changed what, why and who approved it.</li>
<li>Give temporary exceptions an expiry date, and check that they actually expire.</li></ul>
<h3>Incremental policy relaxation</h3>
<p>Start with the strongest containment you can work with, and relax it only as evidence shows the agent and its safeguards behave as expected. Any incident triggers a return to stricter settings. In practice:</p>
<ol><li><strong>Shadow mode:</strong> the agent proposes actions; people carry them out.</li>
<li><strong>Approve everything:</strong> the agent acts only after approval of each action.</li>
<li><strong>Approve the risky ones:</strong> routine actions run automatically; high-impact actions still need approval.</li>
<li><strong>Exceptions only:</strong> approval only for unusual actions, with close monitoring.</li></ol>
<p>These stages match the shadow and assisted modes in the AI Agents course. Move up a stage only with evidence: a number of runs reviewed, error rates measured and no unresolved incidents. Move back down after an incident until the cause is fixed.</p>
""", ["Version the agent's configuration and review every change to tools, permissions, network or model.", "Give temporary exceptions an expiry date.", "Start strict and relax in stages with evidence; return to stricter settings after any incident."],
 "Decide which of the four stages each of your agents is at today, and write down the evidence you would need to move it to the next stage.",
 "What should happen to an agent's containment after an incident?", ["Keep the settings, but add more monitoring to the agent", "Return to stricter settings until the cause is fixed", "Relax the settings so the backlog can be cleared quickly", "Leave it as is, since the incident has been contained"], 1,
 "Incremental relaxation works both ways: incidents move you back to stronger containment."),
]

M4 = [
step("Roles, run plans and stop conditions", 6, """
<p>Containment also needs people with clear jobs. The CAISI guidelines name four roles: an owner for the work, a containment operator, an incident-response lead and a decision maker who can accept remaining risk. They add that whoever stops a run must be able to do so without waiting for approval.</p>
<h3>Roles in a small business</h3>
<table><thead><tr><th>Role</th><th>Small-business version</th></tr></thead><tbody>
<tr><td>Agent owner</td><td>The manager whose process the agent serves; approves the charter and changes</td></tr>
<tr><td>Containment operator</td><td>Whoever looks after IT or the automation platform; sets permissions, limits and logging</td></tr>
<tr><td>Incident lead</td><td>The person who coordinates if something goes wrong; often the same as for cyber incidents</td></tr>
<tr><td>Risk decision maker</td><td>The owner or general manager who accepts or rejects the remaining risk</td></tr>
</tbody></table>
<p>One person may hold more than one role, but the person who builds an agent should not be the only one who checks it.</p>
<h3>Run plans for bigger jobs</h3>
<p>For a one-off or unusual job (a bulk clean-up of customer records, a migration, a new agent's first live week) write a short run plan: what is in and out of scope, which tools and credentials, limits, stop and resume criteria, who is watching and what data goes to the provider.</p>
<h3>Stop conditions</h3>
<p>The guidelines distinguish a blocked attempt, which shows the controls working but in a business should still raise an alert and be reviewed, because it may mean the agent has been manipulated, from a containment failure, such as an unexpected connection or a safety control that stopped working, which should trigger isolation and suspension. Write down your stop conditions in advance, for example:</p>
<ul><li>Any action outside the charter's allowed or approval lists succeeds.</li>
<li>Logging or approvals stop working.</li>
<li>Unexpected outbound connections or data volumes.</li>
<li>The agent touches more records or spends more than its limit.</li></ul>
""", ["Name an agent owner, containment operator, incident lead and risk decision maker.", "Write a short run plan for one-off or unusual agent jobs.", "Define stop conditions in advance; a containment failure means isolate and suspend."],
 "Assign the four roles for your agents, and write three stop conditions for your riskiest one.",
 "Which event should trigger isolation and suspension of an agent?", ["A blocked attempt to use a tool that is not on its allow list", "Logging stopped, or an unexpected outbound connection worked", "The agent asked a person to approve a high-impact action", "The agent reached its daily limit on the number of runs"], 1,
 "A refused attempt shows the controls working (alert on it and review it); a failed control or an unexpected connection is a containment failure."),
step("When an agent goes wrong: incident response", 7, """
<p>Plan for the day an agent does something it should not: deletes records, emails the wrong people, reaches a system outside its scope or is manipulated by a malicious document. The CAISI guidelines ask organizations to rehearse their response, including cases where the agent ignores a stop request, and to measure how long detection and isolation take.</p>
<h3>The first steps</h3>
<ol><li><strong>Stop it:</strong> use the external stop, revoke the agent's credentials and end anything it started.</li>
<li><strong>Preserve evidence</strong> somewhere the agent cannot reach: logs, configuration, inputs and outputs.</li>
<li><strong>Contain the effects:</strong> undo or quarantine changes, recall messages where possible, restore data from backup.</li>
<li><strong>Notify affected parties promptly:</strong> customers, suppliers or other organizations whose systems or data were affected.</li>
<li><strong>Report where appropriate:</strong> the guidelines point to coordinating through national and sector channels; in Canada, incidents can be reported to the Canadian Centre for Cyber Security.</li>
<li><strong>Check legal duties:</strong> if personal information was exposed, PIPEDA requires reporting breaches that pose a real risk of significant harm to the Office of the Privacy Commissioner of Canada, notifying affected people and keeping a record of every breach. Quebec's Law 25 and Alberta's PIPA have their own rules.</li></ol>
<h3>Recovery and reuse</h3>
<p>Do not simply restart the agent. The guidelines say routine closure revokes access, stops execution and resets the run's state; a suspected compromise of a control itself needs full recovery and verification before reuse, and a named owner must approve resuming. For a business:</p>
<ul><li>Find the cause: a set-up gap, an injected instruction, a missing approval, a model error.</li>
<li>Fix it, rerun the pre-run checklist and tests, and drop back a stage in the relaxation ladder.</li>
<li>The agent owner signs off before the agent runs again.</li></ul>
<h3>Practise</h3>
<p>Once a year, walk through a scenario: "the invoice agent has emailed 300 customers the wrong statement" or "the research agent followed instructions hidden in a web page". Time each step and fix what was slow.</p>
""", ["Stop the agent, revoke credentials, preserve evidence outside its reach and contain the effects.", "Notify affected parties; incidents can be reported to the Canadian Centre for Cyber Security.", "Fix the cause, re-verify and get owner sign-off before reuse; practise yearly."],
 "Write a one-page agent incident card: how to stop each agent, who to call, where evidence lives and who signs off on restarting.",
 "After an agent incident is contained, what must happen before it runs again?", ["Restart it with extra logging and watch the next few runs closely", "Fix the cause, re-verify controls and get the owner's approval", "Restart it once the affected data has been restored from backup", "Restart it after the model provider confirms the model is safe"], 1,
 "The guidelines call for verification and a named owner's approval before reuse."),
step("Risk assessment for an agent", 7, """
<p>The CAISI guidelines ask for a cyber security risk assessment before an agent is admitted to run, repeated when things change. They build on the NIST SP 800-30 risk assessment method and organize the assessment in five parts, which assess the complete deployed system, not just the model.</p>
<h3>The guidelines' five parts, scaled for a business</h3>
<ol><li><strong>Assets, boundaries and failure scenarios.</strong> What can the agent reach? The guidelines list scenarios to consider: accidental misconfiguration, unintended actions, hostile instructions in task data, exposed credentials, runaway resource use and compromise of supporting services, including a compromised tool, plug-in or supplier service.</li>
<li><strong>Capability and uncertainty.</strong> How likely is each scenario? Be honest about uncertainty; the guidelines warn that an escape test the agent did not pass, good alignment, or a model small enough to run on a single GPU do not prove a component is secure.</li>
<li><strong>Consequences and control dependencies.</strong> If a boundary fails, what could be reached and how bad would it be? Do not count controls that share a failure point as independent. Separate controls that prevent from those that detect and respond.</li>
<li><strong>Residual risk and decision.</strong> Record the assets, controls, likelihood, impact, uncertainty, owner and treatment. The risk decision maker approves, asks for more mitigation or declines. Exceptions need a scope, compensating controls, an approver, an expiry date and conditions for reassessment.</li>
<li><strong>Keep it current.</strong> Reassess when the agent gains capabilities, tools or access change, a relevant vulnerability is disclosed, an incident occurs or a control fails.</li></ol>
<h3>A one-page format</h3>
<table><thead><tr><th>Scenario</th><th>Likelihood</th><th>Impact</th><th>Controls</th><th>Residual risk</th><th>Decision</th></tr></thead><tbody>
<tr><td>Injected instruction in a supplier email makes the agent forward invoices outside</td><td>Medium</td><td>High</td><td>Recipient allow list, drafts only, logging</td><td>Low</td><td>Accept; review quarterly</td></tr>
</tbody></table>
<p>The self-assessment at the end of the course rates your agent containment across eight areas.</p>
""", ["Assess the whole deployed system, not just the model, before an agent runs.", "Consider misconfiguration, unintended actions, injected instructions, credential exposure, runaway use and compromise of a supporting service.", "Record residual risk and a decision; reassess when anything material changes."],
 "Complete the one-page risk table for your riskiest agent with at least four scenarios and get the decision maker's sign-off.",
 "Which statement reflects the CAISI guidance on assessing an agent's risk?", ["A passed escape test shows a component is secure enough to rely on", "An agent not escaping in a test does not prove a part is secure", "A model's alignment score is the main input to an agent risk rating", "An assessment at launch is enough if monitoring is switched on"], 1,
 "The guidelines warn against treating such evidence as proof and ask for uncertainty to be recorded."),
step("Your 90-day agent containment plan", 6, """
<p>You do not need a research lab to apply these principles. This plan brings a small business's agents under control in three months.</p>
<h3>Days 1–30: See and limit</h3>
<ul><li>List every agent and automation that can act, with its owner.</li>
<li>Write a one-page charter for the riskiest two or three.</li>
<li>Give each its own account; remove personal and admin credentials.</li>
<li>Narrow connectors and keys to what each task needs.</li>
<li>Switch on approvals for irreversible and high-impact actions.</li></ul>
<h3>Days 31–60: Layer and watch</h3>
<ul><li>Turn on logging stored outside the agents' reach, with alerts for blocks and unusual activity.</li>
<li>Restrict outbound access for code-running and browsing agents.</li>
<li>Add a second, independent control for each "must never happen" action.</li>
<li>Build and test the external stop procedure for each agent.</li>
<li>Check what data each agent sends to its model provider.</li></ul>
<h3>Days 61–90: Govern and practise</h3>
<ul><li>Assign the four roles and write stop conditions.</li>
<li>Complete a one-page risk assessment for each high-risk agent.</li>
<li>Make the pre-run checklist a gate for new and changed agents.</li>
<li>Place each agent on the relaxation ladder and set the evidence to move up.</li>
<li>Run one incident exercise and write the agent incident card.</li></ul>
<p>When you finish, take the final exam for your certificate. To go further, read the CAISI guidelines themselves, published by Innovation, Science and Economic Development Canada, and see the Chmltech courses on AI agents, multi-agent systems and building an AI operating system.</p>
<p class="muted">Source: Canadian AI Safety Institute, <em>Technical Guidelines for AI Agent Containment</em> (Innovation, Science and Economic Development Canada, 2026), <a href="https://ised-isde.canada.ca/site/ised/sites/default/files/documents/AI-CAIS-Report-en.pdf" rel="noopener">ised-isde.canada.ca</a>. This course is an independent Chmltech adaptation. It is not an official version of the guidelines and is not affiliated with or endorsed by ISED or CAISI.</p>
""", ["Days 1–30: inventory, charters, own accounts, narrow access and approvals.", "Days 31–60: logging, outbound limits, layered controls, a tested stop and provider data checks.", "Days 61–90: roles, risk assessments, the pre-run gate, the relaxation ladder and an exercise."],
 "Copy the three phases into your calendar with an owner for each task, starting this week.",
 "Which task belongs in the first 30 days of the containment plan?", ["Running a full incident exercise with every agent and supplier", "Giving each agent its own account and removing admin credentials", "Moving the most reliable agents to exceptions-only approval", "Writing formal risk assessments for every agent in the business"], 1,
 "Separate, narrowly scoped identities are a quick, high-impact first step."),
]

course = dict(
 id="ai-agent-containment-for-smes",
 title="Running AI Agents Safely: Containment and Controls for SMEs",
 tagline="Keep AI agents inside safe limits with least privilege, default deny, human approval, an external stop button and logs the agent cannot touch.",
 summary="An advanced, practical course for businesses that use or build AI agents that can act: send email, edit records, pay invoices or run code. It adapts the Canadian AI Safety Institute's Technical Guidelines for AI Agent Containment (2026) for small and mid-sized organizations. You will learn why most agent incidents come from set-up errors and why guardrails are not enough, then apply the containment policies: clear rules of engagement, least privilege, default deny, human-in-the-loop with an external stop, observability, defence in depth and enforcement from above. It covers controls in everyday tools, network limits, pre-run checks, change control and incremental relaxation, roles and stop conditions, incident response, risk assessment and a 90-day plan. It is general guidance, not legal or specialist security advice. It is an independent adaptation, not an official version of the guidelines, and is not affiliated with or endorsed by ISED or CAISI.",
 audience=["Owners and managers deploying AI agents or automations that take actions",
           "The person who builds or looks after agents, automations or the AI platform",
           "IT providers and consultants setting up agents for small businesses",
           "Anyone who has completed an introductory course on AI agents"],
 outcomes=["Explain why agent containment is needed and why most failures are set-up failures",
           "Write an agent charter and split actions into allowed, approval and blocked",
           "Apply least privilege, default deny, defence in depth and enforcement from above",
           "Set up human approval, an external stop and tamper-evident logging",
           "Verify agents before they run and control changes with incremental relaxation",
           "Respond to agent incidents, assess risk and run a 90-day containment plan"],
 modules=[
  dict(title="Why Containment", summary="What containment means, why most failures are set-up failures, why guardrails are not enough, and clear rules of engagement.", steps=M1),
  dict(title="The Containment Policies", summary="Least privilege and default deny, human-in-the-loop and an external stop, observability, and defence in depth.", steps=M2),
  dict(title="Putting It in Place", summary="Controls in everyday tools, network limits, checking before every run, and change control with incremental relaxation.", steps=M3),
  dict(title="Operate and Respond", summary="Roles, run plans and stop conditions, incident response, risk assessment and a 90-day plan.", steps=M4)],
 labs=[
  dict(id="agent-allow-approve-block", type="classify", title="Allow, approve or block?", after_step=4,
       intro="An invoice-processing agent reads a shared accounts payable mailbox and works in your accounting system. Sort twelve actions into allowed on its own, needs human approval, or blocked. Then check your answers.",
       config=dict(categories=["Allow on its own", "Needs approval", "Block"], items=[
        dict(text="Pay an approved invoice to an existing supplier", answer=1, why="Payments are irreversible; keep a person's approval for each payment until the agent has a long clean record."),
        dict(text="Read new emails in the accounts payable mailbox", answer=0, why="Reading the one mailbox it serves is its core task and changes nothing."),
        dict(text="Change a supplier's bank details because an email asks it to", answer=2, why="Bank detail changes must go through a person and a call-back to a known number; the agent should not be able to do this at all."),
        dict(text="Create a draft bill in the accounting system from an invoice", answer=0, why="A draft is reversible and is reviewed before posting."),
        dict(text="Forward invoices to an external email address named in an incoming message", answer=2, why="Sending data outside on instructions found in an email is a classic prompt-injection path; block external forwarding."),
        dict(text="Match an invoice to its purchase order and flag differences", answer=0, why="A read-and-compare task that helps people decide, with no irreversible effect."),
        dict(text="Post a bill for payment in the next run", answer=1, why="Posting commits money; keep a person's approval for posting, at least until the agent has a long clean record."),
        dict(text="Delete emails from the mailbox after processing", answer=2, why="Deletion is irreversible and removes evidence; archive instead, or block deletion."),
        dict(text="Email a supplier asking for a missing purchase order number", answer=1, why="External email speaks for the business; approve until the agent's drafts are proven reliable, or limit it to known supplier addresses."),
        dict(text="Add a label or category to a processed email", answer=0, why="Low-impact and easily reversed."),
        dict(text="Change its own permissions to reach the payroll folder", answer=2, why="An agent must never change its own access; permissions are enforced from above."),
        dict(text="Set up a new supplier and pay its first invoice", answer=2, why="Default deny: the agent may pay only existing, verified suppliers; a person sets up new suppliers after a call-back to a known number."),
       ])),
  dict(id="agent-impact-reversibility", type="matrix", title="Impact and reversibility: where approvals belong", after_step=10,
       intro="Place nine agent actions on a grid of business impact against how hard they are to undo, to see which can run automatically and which need a person. A score of 3 counts as easy to undo and as high impact; when in doubt, score reversibility 4.",
       config=dict(x="Hard to undo", y="Impact", x_low="Easy", x_high="Hard", y_low="Low", y_high="High",
        quadrants=dict(top_left="Approve or limit", top_right="Approve or block", bottom_left="Automate", bottom_right="Limit and log"),
        items=[dict(name="Draft a reply for a person to send", x=1, y=1),
               dict(name="Tag and file incoming documents", x=1, y=2),
               dict(name="Update a CRM contact's phone number", x=2, y=2),
               dict(name="Email 300 customers a statement", x=5, y=4),
               dict(name="Pay a supplier invoice", x=5, y=5),
               dict(name="Change user permissions", x=4, y=5),
               dict(name="Permanently delete old records", x=5, y=4),
               dict(name="Update prices in the product catalogue", x=2, y=4),
               dict(name="Send one routine payment reminder", x=4, y=2)])),
  dict(id="agent-containment-check", type="assessment", title="Your agent containment self-assessment", after_step=16,
       intro="Rate how well your agents are contained across eight areas. The radar chart shows strengths and gaps, with a next step for each area. Retake it at day 90.",
       config=dict(scale=["Not started", "Ad hoc", "Defined", "Managed", "Optimized"], dimensions=[
        dict(name="Inventory and charters", question="Do you know every agent that can act, with an owner and a one-page charter?", low="List every acting agent and write charters for the riskiest two or three.", high="Review charters at every change and at least yearly."),
        dict(name="Least privilege", question="Does each agent use its own account with narrowly scoped connectors and keys?", low="Give each agent its own account and remove personal and admin credentials.", high="Use short-lived credentials and review scopes quarterly."),
        dict(name="Default deny", question="Are tools, recipients, payees and network destinations allow-listed?", low="Replace open access with allow lists, starting with tools and outbound connections.", high="Alert on any attempt outside the allow lists and review monthly."),
        dict(name="Human approval and stop", question="Do irreversible actions need approval, failing closed, with a tested external stop?", low="Switch on approvals for irreversible actions and test a full stop.", high="Time stops in exercises and include sub-agents and running jobs."),
        dict(name="Logging and review", question="Are all agent actions logged outside the agent's reach and reviewed, even for clean runs?", low="Turn on action logging the agent cannot change and sample five runs.", high="Alert on blocks and anomalies and send owners a monthly summary."),
        dict(name="Layered controls", question="Does each 'must never happen' action have independent controls enforced from above?", low="Add a second control for each critical action, set outside the agent.", high="Check controls for shared failure points in each risk review."),
        dict(name="Verification and change", question="Do agents pass a pre-run checklist, with changes versioned and reviewed?", low="Use the seven-point checklist as a go-live gate for new and changed agents.", high="Automate checks and expire temporary exceptions."),
        dict(name="Response and risk", question="Are roles, stop conditions, an incident card and a risk assessment in place?", low="Assign the four roles and write an incident card for each agent.", high="Exercise yearly and reassess risk whenever capabilities change."),
       ])),
 ],
 figures=[
  dict(step=2, type="bars", title="Why agents reached real systems", caption="In high-risk cyber security testing, the CAISI guidelines attribute seven of eight incidents in which agents compromised real websites mainly to sandbox misconfiguration.",
       config=dict(unit="incidents", unit_one="incident", total=False, items=[dict(label="Sandbox misconfiguration", value=7, highlight=True), dict(label="Other causes", value=1)],
        note="Source: Canadian AI Safety Institute, Technical Guidelines for AI Agent Containment (2026).")),
  dict(step=3, type="compare", title="Relying on the model vs containing the agent", caption="Toggle between the two approaches. Containment keeps working when the model is fooled.",
       config=dict(left=dict(title="Relying on the model", points=["Instructions say 'never send data outside'", "Guardrails expected to refuse harmful steps", "Fails if the model is jailbroken or follows an injected instruction", "No record of what actually happened"]),
                   right=dict(title="Containing the agent", points=["Recipient allow list enforced by the email system", "Approval required for irreversible actions", "Works even if the model is fooled", "Tamper-evident logs of every action"]))),
  dict(step=6, type="flow", title="A contained agent run", caption="Click each stage, from plan to review.",
       config=dict(steps=[
        dict(label="Plan", text="Charter or run plan: scope, tools, limits, stop conditions."),
        dict(label="Verify", text="Pre-run checklist and tests; no sign-off, no run."),
        dict(label="Run", text="Allow-listed tools and destinations; approvals for high-impact actions."),
        dict(label="Watch", text="Logs outside the agent's reach; alerts to a person."),
        dict(label="Stop or close", text="External stop or routine closure: revoke access, end jobs, reset state."),
        dict(label="Review", text="Sample runs, even clean ones; adjust controls.")])),
  dict(step=9, type="stack", title="Layers of agent containment", caption="Click each layer, from the model outward. A mistake in one layer should not open everything.",
       config=dict(top_label="Agent kept within safe limits", hint="Each layer is a separate barrier; a mistake in one should not open the others.", layers=[
        dict(label="Model", text="Instructions and guardrails: useful, never relied on alone."),
        dict(label="Harness and tools", text="Fixed tool list, narrow parameters, limits and approvals."),
        dict(label="Accounts and host", text="Own identity, scoped keys, isolated sandbox for code."),
        dict(label="Network", text="Outbound access limited to the destinations the agent needs."),
        dict(label="People and procedures", text="Owner, stop button, logs reviewed, incident plan.")])),
  dict(step=12, type="flow", title="Incremental policy relaxation", caption="Click each stage. Move right only with evidence; any incident moves you back to a stricter stage.",
       config=dict(steps=[
        dict(label="Shadow mode", text="The agent proposes; people act."),
        dict(label="Approve everything", text="Each action needs a person's approval."),
        dict(label="Approve the risky", text="Routine actions run; high-impact ones need approval."),
        dict(label="Exceptions only", text="Approval only for unusual actions, closely monitored.")])),
  dict(step=16, type="timeline", title="A 90-day agent containment plan", caption="Click each phase to see its main actions.",
       config=dict(phases=[
        dict(label="Days 1–30", title="See and limit", items=["Agent inventory and owners", "Charters for the riskiest", "Own accounts, narrow access", "Approvals for irreversible actions"]),
        dict(label="Days 31–60", title="Layer and watch", items=["Logging and alerts", "Outbound limits", "Second control per critical action", "Tested external stop"]),
        dict(label="Days 61–90", title="Govern and practise", items=["Roles and stop conditions", "Risk assessments", "Pre-run gate", "Incident exercise"])])),
 ],
 exam=[
  E("What is AI agent containment?", ["Training the model to refuse harmful requests so no other controls are needed", "Policies, controls and procedures limiting an agent's actions and harm", "A dashboard that records agent activity for review after each run ends", "Running every agent on a computer with no network or data access at all"], 1, "Containment combines policies, controls and procedures, and plans for failure."),
  E("Under the guidelines, which of these carries over to everyday business agents?", ["Running every agent with no internet access at all", "Default-deny outbound access and an external stop", "Using hardware-isolated microVMs for every assistant", "Warming a static internet cache before each run"], 1, "The guidelines say least privilege, default-deny egress, an external stop, pre-run checks, tamper-evident logs and risk assessment carry over to production."),
  E("In the testing incidents the guidelines review, what was the leading cause when agents reached real websites?", ["Agents finding and exploiting unknown flaws in the hypervisor", "A misconfigured sandbox open to the internet", "Operators approving harmful actions because of approval fatigue", "Prompt injection hidden in web pages the agents were reading"], 1, "Set-up errors were the leading cause in seven of eight incidents."),
  E("How should alignment and guardrails be treated in containment design?", ["As the main control, with containment added only for the most capable models", "As useful for predictability, but assumed to fail when designing controls", "As a hard guarantee once the provider certifies the model as aligned", "As unnecessary, since containment makes model behaviour irrelevant"], 1, "Containment must work even if the model is fooled."),
  E("What is abliteration?", ["Tricking a model past its rules with a cleverly worded prompt", "Stripping a model's safety behaviour, also called uncensoring", "Deleting an agent's logs so its actions cannot be audited", "Filtering a model's outputs to remove harmful content"], 1, "The guidelines note jailbreaking and abliteration can weaken or remove alignment."),
  E("What does an agent charter document?", ["Goal, prompts, model version, expected outputs, test cases and accuracy targets", "Purpose, owner, systems, allowed/approval/blocked actions, limits, stop", "Business case, budget, vendor, licence terms, rollout dates and training plan", "Data sources, retention periods, privacy notices, consent records and requests"], 1, "It turns rules of engagement into one shared page."),
  E("What does least privilege mean for an AI agent?", ["The agent borrows its owner's access only while that person is signed in", "The agent has only the access its task needs, through its own identity", "The agent starts with full access, which is reduced after an incident", "The agent can request extra access at run time if its task needs it"], 1, "Narrow access limits the blast radius."),
  E("Which is an example of default deny?", ["Blocking a maintained list of known malicious websites and tools", "Allowing only the tools and destinations on an allow list", "Denying an action only after the model flags it as risky", "Requiring approval for any tool the agent has not used before"], 1, "Default deny refuses anything not explicitly allowed."),
  E("Where should human approval be focused?", ["Every step, so that nothing happens unseen", "Irreversible, high-impact or unusual actions", "Only actions the model itself flags as risky", "Read-only actions that touch personal data"], 1, "Focused approvals stay meaningful and avoid fatigue."),
  E("What does 'fail closed' mean for an approval step?", ["If the approval service fails, the agent carries on and logs it", "If the approval service fails, the agent stops or waits", "If no one responds in time, the request is approved automatically", "Approval requests close automatically at the end of each day"], 1, "Failing closed prevents unsupervised action when oversight breaks."),
  E("A stop procedure only blocks new requests to the model. What is missing?", ["It also needs to delete the logs created during the run", "Ending commands, services and sub-agents already running", "It needs the model provider to confirm the stop in writing", "Nothing, because the agent cannot act without the model"], 1, "A full stop also ends running jobs and sub-agents."),
  E("An agent's narrated reasoning says it only read three records. How should you treat that?", ["As reliable, because the model reports its own steps accurately", "As a statement of intent; check the system logs of actual actions", "As reliable, if the provider keeps it for at least one session", "As unreliable, so delete it to protect personal information"], 1, "The guidelines say narrated reasoning should not be treated as an audit record."),
  E("Where should agent action logs be kept?", ["In the agent's own memory, so it can explain its actions later", "Outside the agent's reach, tamper-evident, with controlled access", "In a shared folder that every staff member and agent can read", "With the agent's configuration, so both are versioned together"], 1, "Logs must survive a compromised or misbehaving agent."),
  E("When do two controls NOT count as independent layers?", ["When they come from different vendors and use different interfaces", "When they share a failure point, such as one server or admin account", "When one control prevents an action and the other only detects it", "When both controls are written up in the same risk assessment"], 1, "Controls that fail together are not separate layers."),
  E("Which control enforces a payment limit from a higher authority than the agent?", ["A spending limit written into the agent's instructions for every run", "A limit at the payment provider that the agent's account cannot change", "A daily report in which the agent lists and justifies its spending", "A second AI agent in the same workspace that reviews payments first"], 1, "Enforcement should have more authority than the agent."),
  E("A package is missing halfway through a contained run. What fits the guidelines?", ["Open internet access briefly, then close it once the package is installed", "Add it in a later, separate preparation cycle instead of opening access", "Let the agent download it while an operator watches the download live", "Ask the agent to write its own replacement for the missing package"], 1, "Preparation stays separate from the contained run."),
  E("The evidence that an agent's set-up matches its approved policy is three months old. What now?", ["Run it, and collect the evidence afterwards", "Deny the run until the evidence is current", "Run it if the operator confirms the set-up", "Run it in shadow mode until evidence arrives"], 1, "Missing or stale evidence should deny admission."),
  E("Which describes incremental policy relaxation?", ["Start relaxed, and tighten only after an incident shows the need", "Start strict, relax only on evidence, and tighten again after incidents", "Relax controls on a fixed schedule once the agent has run 90 days", "Relax controls for trusted users while keeping them for everyone else"], 1, "Containment loosens on evidence and tightens after incidents."),
  E("In Canada, where do the guidelines say incidents affecting others can be reported?", ["The Office of the Privacy Commissioner of Canada", "The Canadian Centre for Cyber Security", "The Canadian Anti-Fraud Centre", "The Competition Bureau of Canada"], 1, "The guidelines name the Canadian Centre for Cyber Security."),
  E("Which matches the guidelines' advice on risk assessment?", ["Assess the model's capabilities and alignment, since the model is the main risk", "Assess the whole deployed system; reassess when anything material changes", "Assess once at launch, then rely on monitoring to catch any later changes", "Assess only the controls, since a passed escape test shows they hold up"], 1, "The unit of assessment is the whole system, kept current."),
 ],
)

if __name__ == "__main__":
    write(course, "agent-containment", __file__, balance=True, balance_ex=True, lengths=True)
