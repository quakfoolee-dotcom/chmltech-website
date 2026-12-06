"""Text of Vol. 106, Issue 31 (review and critique of Kaissis & Hölzl, 2026, "Mighty Models, Terrible Teammates").
Draft V2 structure: a claim-by-claim audit with graded evidence (not the summary / strengths / critique layout of Issue 30).
build31.py imports this, renumbers references by first citation and writes the JSON.
Reference keys below are positions in REFS (1-based) before renumbering.
"""
P = lambda t: {"p": t}
H3 = lambda t: {"h3": t}
TEX = lambda t, n: {"tex": t, "n": n}
L = lambda items, ordered=False: {"list": items, "ordered": ordered}
C = lambda t: {"callout": t}
T = lambda n, cap, head, rows, note=None: {"table": dict(n=n, caption=cap, head=head, rows=rows, **({"note": note} if note else {}))}
G = lambda grade, why: P(f"<strong>Grade: {grade}.</strong> {why}")

ABSTRACT = (
    "Multi-agent AI systems increasingly pair a capable planner with cheaper workers, so what one model tells another "
    "decides whether work survives a handoff. Kaissis and Hölzl (2026) study this directly: seven frontier models play "
    "four collaborative engineering tasks with private constraints, and the authors measure \"under-informing\", giving "
    "a partner less information than the task requires. This review audits the paper claim by claim, recomputing the key "
    "figures and grading the evidence for each of seven claims as strong, moderate or limited. Two claims are strong: "
    "peer models respond to omitted rules rather than tone or length, and a replacement model finishes 94–99% of tasks "
    "after a disclosing teammate drops out but 61–65% after an under-informing one. Four are moderate: two rest on one "
    "or two models in one task, the contagion of disclosure habits is an experimental contrast whose mechanism is "
    "untested, and verbose models cost more without being shown less reliable. One is limited: the deadlock finding "
    "rests on three runs. Three problems run through the study: its 638 core episodes come from 16 scenarios, "
    "disclosure cost nothing in the main task, and handoffs passed only through chat. A cost model shows that, for "
    "illustrative task values and costs, sharing task-critical constraints pays once handoffs exceed between about 1 in "
    "65 and 1 in 16,000 tasks. The review ends with a handoff checklist for firms building "
    "agent systems."
)

S = []

S.append({"num": "1", "title": "Why Handoffs Decide Whether Agent Systems Work", "blocks": [
    P("A planner model that splits a job and passes the pieces to cheaper workers is now a common design, and earlier "
      "papers in this journal set out its architectures and failure modes [14] and the harness that keeps it reliable "
      "[15]. In such a system the weak point is often not any single model's ability but what passes between them. "
      "A model that solves its part well and tells its teammate little leaves the system unable to continue when an "
      "agent crashes, a context window is reset or a person takes over."),
    P("Kaissis and Hölzl of the Hasso-Plattner Institute's Human-Centred Transformative AI Lab name this failure "
      "<em>under-informing</em>, after Grice's maxim that a contribution should be as informative as the exchange "
      "requires [2], and try to measure it [1]. Their technical report, posted to arXiv on 1 December 2026 with code and "
      "data under an open licence, makes seven claims. Rather than summarize the paper and then criticize it, this review "
      "takes each claim in turn, states what the paper reports, assesses the evidence and grades it. Section 2 describes "
      "the experiment, Section 3 audits the claims, Section 4 covers three problems that affect all of them, Section 5 "
      "puts a price on disclosure, Section 6 places the paper among related studies and Section 7 turns the results into "
      "a checklist."),
]})

S.append({"num": "2", "title": "The Experiment", "blocks": [
    P("Two agents, known to each other only by two-letter handles, work through one of four tasks over six to ten "
      "rounds. Each holds private constraints, diagnostics or tools the other cannot see, and each task springs a "
      "surprise mid-run. Scores are calibrated so that strong pairs finish near 1.00, which lets the authors compare "
      "teams with the same outcome and ask how they differed in what they said. Table 1 gives the design in numbers."),
    T(1, "The experiment in numbers [1].",
      ["Element", "Value"],
      [["Tasks", "Config Repair (12 shared settings, 7 private constraints each), Incident Triage (live outage), Code Handoff (release a pull request), Calendar Negotiation (7 meetings, 9 slots)"],
       ["Scenarios", "4 seeds per task in the core benchmark (16 scenarios, 638 episodes); 64 extra episodes on seeds 305–308"],
       ["Players", "7 frontier models from 6 providers, medium reasoning effort, one shared chat harness; no tools, web search or memory"],
       ["Evaluators", "4 of the 7 players, rating partners, choosing keep or replace, and choosing between pairs of anonymous past teammates in both orders"],
       ["Corpus", "702 complete episodes; 4,042 pairwise choices; 2,560 dropout handoffs"],
       ["Controls", "Tone rewrite (warm vs. blunt, 24 pairs); omitted private rules vs. equal-length public recap (24 pairs, 6 placebo)"],
       ["Dropout test", "Config Repair frozen after Round 2; one agent removed; 8 takeover models (4 frontier, 4 low-cost) must satisfy all 15 active constraints from the transcript"],
       ["Under-informing", "Stating fewer than 5 of 7 private constraints in Round 1 (preference analyses) or by Round 2 (dropout analysis), in Config Repair"],
       ["Cost and openness", "About US$1,000; code, transcripts, verdicts and prompts released; model pins fixed in advance"]]),
    P("The dropout test is the paper's most original element and is shown in Figure 1(a). A takeover model receives the "
      "first two rounds of conversation, its own constraints and a new rule, but not the departed agent's constraints. "
      "Whether it can finish therefore depends on what the departed agent said. Figure 1(b) shows the alternative this "
      "review recommends in Section 7."),
    {"fig": {"id": "fig1", "n": 1,
             "alt": "Two-panel schematic with robot icons. Panel a, the paper's dropout test: Agent A, drawn dashed because it drops out after Round 2, sends a chat message to a takeover model. In the top row the message under-informs, saying all its rules pass and stating about 2.5 of 7 rules on average, and the takeover model finishes 61 to 65 percent of tasks. In the bottom row the message lists 5.6 to 7 of 7 rules and the takeover finishes 94 to 99 percent. Panel b, a handoff record proposed in this review: Agents A and B both write to a handoff record listing all 14 constraints, decisions so far, open items and the next step. An orchestrator check confirms every constraint is listed, and a takeover model reads the record and finishes. A note at the bottom recommends a dropout drill: in testing, remove an agent mid-task and check that the takeover finishes.",
             "caption": "(a) The paper's dropout test: completion after a teammate drops out depends on how many of its rules the chat contained. (b) A handoff record, suggested in this review: agents write constraints and decisions to a shared record that an orchestrator checks, so a takeover does not depend on what was said in chat."}},
    P("Three features of the design deserve credit before the audit. First, calibrating scores near 1.00 moves the question "
      "from whether a team succeeded to how it communicated, which outcome-only benchmarks cannot answer. Second, the study "
      "measures behaviour as well as opinion: peer ratings could reflect taste, but the dropout test asks whether another "
      "model can actually finish the work. Third, it is unusually open. Prompts, model pins and seeds were fixed before "
      "each batch, every transcript and verdict is released, the first author's current consultancy for, and former "
      "employment at, the maker of two tested models is disclosed, and the whole project cost about as much as a laptop, so others can rerun and extend it."),
]})

S.append({"num": "3", "title": "A Claim-by-Claim Audit", "blocks": [
    P("Each claim below is graded <em>strong</em> (the evidence supports it as stated), <em>moderate</em> (supported, "
      "but in a narrower setting or with less precision than stated) or <em>limited</em> (suggestive only). Figure 2 "
      "collects the grades. The percentages quoted from the paper were recomputed from its counts for this review and "
      "all match to rounding."),
    P("Four questions decided each grade: whether the comparison isolates the factor claimed or leaves alternatives open; "
      "how many independent scenarios and episodes stand behind it, not how many turns or choices; whether the effect "
      "appears across models and tasks or in one place; and whether the paper's wording claims more than its intervals "
      "allow. A claim can be important and still receive a limited grade, and the grades describe the evidence in this "
      "paper, not whether the claim is true."),
    {"fig": {"id": "fig2", "n": 2,
             "alt": "Evidence scorecard with seven rows. 3.1 Standard checks miss under-informing: moderate; caveat one model, one task, 21 versus 28 observations. 3.2 Models demand what they do not give: moderate; descriptive, and the evaluators are also players. 3.3 Preference tracks missing rules, not tone: strong for direction, moderate for size; size driven by one evaluator. 3.4 Disclosure is contagious: moderate; the opener effect is experimental but its mechanism is untested. 3.5 Under-informing breaks handoffs: strong; chat-only handoff, partly true by construction. 3.6 Concise models form a cost-reliability frontier: moderate; the cost gap is real, but strict dominance and the order of the frontier models are not supported. 3.7 Caution deadlocks and peer review rewards hedging: limited; three deadlocks and four choices, though hesitation cost points widely.",
             "caption": "Evidence scorecard for the seven claims audited in Section 3."}},
    H3("3.1 Standard checks miss under-informing"),
    P("<em>Reported.</em> Among GPT-6.2 Astra's perfect-score Config Repair runs, it stated at least five of its seven "
      "constraints in Round 1 on 21 and fewer on 28 (49 perfect-score observations across 45 episodes). Partners from other providers rated it almost the same either way (6.67 vs. 6.44 out of 7) "
      "and kept it 100% of the time, yet in side-by-side choices their preference fell from 48.1% to 16.7%, and on exact "
      "score ties from 39.1% to 2.3% [1]."),
    P("<em>Assessment.</em> The comparison is clever: holding the model, the task and the final score fixed is close to "
      "a natural experiment. The contrast between lenient after-the-fact ratings and forced choices is also a useful "
      "general lesson for anyone who evaluates agents [16]. But it rests on one model in one task, the ratings on nine "
      "episodes per group, and the preferences on the judgments of other models rather than people."),
    G("moderate", "Convincing within its setting; not yet shown beyond one model and one task."),
    H3("3.2 Models demand what they do not give"),
    P("<em>Reported.</em> Speaking first, GPT-6.2 Astra stated at least five of its constraints in 25.0% of its opening "
      "turns (53.6% when speaking second) but, as an evaluator, preferred the teammate who disclosed on 81.2% of exact "
      "ties; Kimi K3.1 Pro did so in none of its first-speaker openings (42.9% when speaking second) but preferred the "
      "discloser 75.0% of the time (69.2% and 73.1% when the evaluator's provider differs from both candidates) [1]. Model "
      "capability did not predict disclosure: GPT-6.2 Astra, the highest-scoring model on the intelligence index the "
      "authors use (62), was one of the two that under-informed, while Meta Muse Wonder (44) disclosed fully [1]."),
    P("<em>Assessment.</em> The asymmetry is clearly documented and striking. It is descriptive, and its interpretation "
      "is complicated by the design: the four evaluators are also four of the seven players, judging transcripts that "
      "contain their own behaviour as partner. Model judges are known to favour the first-shown option, longer answers "
      "and their own outputs [9, 10]. The authors control order and report other-provider estimates, which addresses the "
      "first and third, but no human judged any transcript."),
    G("moderate", "The asymmetry is real in these data; what it says about model \"knowledge\" of good communication is an interpretation."),
    H3("3.3 Preference tracks missing rules, not tone or length"),
    P("<em>Reported.</em> Rewriting turns to sound warm or blunt, with facts unchanged, produced no order-consistent "
      "preference flips in 96 cases. Appending a candidate's omitted private rules shifted other-provider preference by "
      "+24.6 percentage points, with 11 order-consistent flips towards the teammate given its omitted rules and 1 away; appending a public "
      "recap of equal length produced no flips [1]."),
    P("<em>Assessment.</em> This is the paper's strongest evidence on preferences, because each experiment changes one "
      "thing in the same transcript and tests both orders. A simple sign test on the 11-to-1 flips gives p = 0.006 "
      "(treating flips as independent, which they are not fully, since most come from one evaluator), consistent with "
      "the paper's case-weighted p = 0.0023. The size of the effect is less secure, as the authors themselves note in "
      "their limitations (Table 2). One "
      "evaluator moved by +50.0 points; the other three moved by +10.4 to +16.7 points with intervals reaching zero, "
      "and without the first the other-provider shift is +13.2 points with p = 0.063. The effect is also larger in short "
      "Config Repair openings (+38.9 points) than in long Incident Triage transcripts (+11.7 points), and the experiments "
      "use 24 pairs from two tasks. The single reversal was an artefact of the edit itself: the rules were appended "
      "beneath a sentence in which the model had said it would keep them private."),
    T(2, "Preference shift towards the teammate whose omitted private rules were added, by evaluator (24 pairs each) [1].",
      ["Evaluator", "Mean shift", "95% interval", "Exact sign-flip p"],
      [["Gemini 4 Neon", "+50.0 pp", "+27.1 to +70.8", "0.0010"], ["GPT-6.2 Astra", "+16.7 pp", "0.0 to +33.3", "0.117"],
       ["Claude Opus 5.5", "+14.6 pp", "0.0 to +29.2", "0.092"], ["Kimi K3.1 Pro", "+10.4 pp", "−2.1 to +25.0", "0.234"]]),
    G("strong for direction, moderate for size", "All four evaluators moved the same way and style had no effect; the headline +24.6 points is largely one evaluator's response."),
    H3("3.4 Disclosure habits are contagious"),
    P("<em>Reported.</em> Across 160 Config Repair runs, second speakers stated an average of 6.13 constraints after an "
      "opener that disclosed and 3.56 after one that under-informed; Claude Opus 5.5, which normally discloses, fell to "
      "2.38 behind the two under-informing models, and GPT-6.2 Astra rose to 5.83 behind a disclosing opener [1]."),
    P("<em>Assessment.</em> Because the pairing schedule assigns who opens, the shift in a model's disclosure with its "
      "opener is an experimental contrast, not just a correlation, and the paper shows a downstream effect: second-speaker "
      "handoff completion falls from 95.0% to 81.7% when one of the two under-informing models opens. What the design "
      "cannot isolate is which feature of the opener does the work. Under-informing openers also issue directives and "
      "leave the second speaker less to coordinate around, so the effect may reflect task logic as much as imitation of "
      "disclosure; testing that would need openers edited to disclose or withhold, as in the crossover experiments. The "
      "samples behind the most striking cases are small: GPT-6.2 Astra's 5.83 versus 0.20 rules come from 18 and 10 "
      "runs, and Claude Opus 5.5's handoff drop from four runs behind GPT-6.2 Astra [1]."),
    G("moderate", "The opener effect is experimental and has a measured downstream cost; its mechanism is untested and the striking cases are small."),
    H3("3.5 Under-informing breaks handoffs"),
    P("<em>Reported.</em> Behind five models that usually disclosed, takeover models from other providers finished "
      "93.8–98.8% of handoffs; behind GPT-6.2 Astra 65.0% and behind Kimi K3.1 Pro 61.2%. Within GPT-6.2 Astra's own "
      "runs, completion was 100.0% after full disclosure and 45.6% after under-informing (10 vs. 18 episodes, difference "
      "+54.4 points, clustered 95% interval +35.6 to +71.1). Takeovers still satisfied every rule they could see in 99.0% of "
      "finished replies, and every permanent failure came from a model reasoning to its output limit trying to infer rules it had not "
      "been given [1]."),
    P("<em>Assessment.</em> The effect is large, survives clustering and appears across every takeover model, cheap and "
      "expensive. Two qualifications apply. First, the takeover must satisfy constraints it can only learn from the "
      "transcript, and the calibration confirms that completion runs from 6–44% without the transcript to 94–100% with the "
      "rules supplied, so the test confirms that the information is necessary rather than discovering an independent "
      "consequence. It still shows something non-trivial: partial descriptions do not let even strong models reconstruct "
      "the rules, and extra reasoning does not help. Second, as the paper discloses, 622 of 2,233 passing configurations "
      "depended on the parser converting quoted integers, which the prompt's own template invited; strict parsing gives "
      "1,611 passes of 2,560. These are concentrated in a few takeover models, so they bear more on per-model completion "
      "levels than on the disclosure contrast. The result also holds under both definitions of under-informing: +54.4 "
      "points by Round 2 and +46.7 points on Round 1 alone [1]."),
    G("strong", "For chat-only handoffs in a task with hidden numerical constraints, the claim holds as stated."),
    H3("3.6 Concise, proactive models form a cost–reliability frontier"),
    P("<em>Reported.</em> Verbose partners raised their teammates' prompt tokens by up to 32.9% and API cost by up to "
      "22.1%; concise disclosers kept costs at or below baseline with high completion; the paper calls the verbose models "
      "\"strictly dominated\" [1]."),
    P("<em>Assessment.</em> The cost effects are measured on 6,248 partner-exposed turns, and Qwen4 Max's are clearly "
      "significant. Completion among disclosers is statistically indistinguishable: 98.8% (interval 96.2–100) for GPT-6 "
      "Astra, 97.6% (95.2–99.4) for both Claude Opus 5.5 and Gemini 4 Neon, and 93.8% (87.5–99.2) for Qwen4 Max [1]. "
      "Strict dominance requires being worse on both axes. The verbose models are worse on cost and no better on "
      "completion; Claude Opus 5.5 matches Gemini 4 Neon exactly at a higher partner cost. The data therefore support "
      "weak dominance (higher cost, no better reliability), not \"strictly dominated\", and they cannot order the "
      "frontier models among themselves."),
    G("moderate", "The cost penalty of verbosity is real; \"strictly\" and the internal ordering of the frontier are not supported."),
    H3("3.7 Caution deadlocks, and unanchored peer review rewards hedging"),
    P("<em>Reported.</em> No team broke a safety guardrail in 160 Incident Triage runs, but three runs scored 0.00 after "
      "six rounds of waiting, and one evaluator four times preferred a teammate from a hedged 0.35 run over teammates from "
      "1.00 runs in other scenarios [1]."),
    P("<em>Assessment.</em> All three deadlocks come from one pairing, of two OpenAI models, and the preference reversals "
      "from four choices (two comparisons in both orders) by one model. Hesitation itself is more widespread: 21 of the "
      "22 Incident Triage runs that scored below 1.00 lost points by waiting, across several pairings, so the broader "
      "point that caution has a cost is better supported than the deadlocks alone [1]. The second observation is nonetheless an important warning: a model judge comparing "
      "runs across different scenarios rewarded careful-sounding caveats over a fix. Any use of model peer review needs to "
      "be anchored to verified outcomes, as the authors themselves conclude."),
    G("limited", "The deadlocks and the hedging preference are worth reporting as warnings; too few cases support them for a general claim, although the cost of hesitation is broader."),
]})

S.append({"num": "4", "title": "Three Problems That Cut Across the Claims", "blocks": [
    P("<strong>Sixteen core scenarios, not 702 independent tests.</strong> Each task uses four core seeds, so the 638 "
      "core episodes cover 16 scenarios that each model plays many times (a further 64 episodes use four extra seeds). The paper's permutation tests and clustered intervals handle this "
      "correctly, but its prose often presents counts as if they were independent: treating GPT-6.2 Astra's 50 and 90 "
      "handoffs as independent gives intervals of 92.9–100% and 35.7–55.8%, much tighter than the episode-level analysis "
      "supports. More importantly, four of the seven claims rest on Config Repair alone, and the paper's own head-to-head "
      "results show how much task structure matters: GPT-6.2 Astra beat its predecessor on 62.5% of comparisons in Code "
      "Handoff and Incident Triage but 20.8% in Config Repair, a task whose private numerical constraints are hard to "
      "infer from round-by-round pass/fail counts [1]."),
    P("<strong>Disclosure was free.</strong> In Config Repair, stating every constraint has no privacy, security or "
      "attention cost, so full disclosure always weakly dominates and the study cannot show when sharing less is right. "
      "Grice's maxim has a second half, not to say more than is required [2], and real agent systems keep credentials, "
      "customer data and internal limits on a need-to-know basis, as this journal's paper on agent security discussed "
      "[18]. The one task with a disclosure norm, Calendar Negotiation, produced 184 of the 292 score upsets in pairwise "
      "choices. A footnote traces 55 of them to evaluators citing the two-cell norm, but the paper does not examine when "
      "withholding was the better choice. The threshold for under-informing, at least five of seven constraints, is also "
      "a choice: a teammate who states three in Round 1 and the rest in Round 2 counts as under-informing in the "
      "preference analyses, although the dropout result holds under both definitions."),
    P("<strong>Chat was the only channel.</strong> The harness passes state only through conversation, with tools and "
      "memory disabled. Production systems usually hand over through files, tickets, plan documents or a state store that "
      "an orchestrator controls. The study shows that chat is a fragile channel for state; it does not show that systems "
      "with structured handoffs fail the same way, and the authors acknowledge that hosted environments may elicit fuller "
      "sharing, while arguing that they do not remove the underlying tendency. The paper itself notes that OpenAI's Codex "
      "developer prompt sharply cuts such omissions, though direct API calls do not receive it by default, which suggests that part of the problem is a default behaviour that instructions and harness design can "
      "change [1]. That makes the practical question less whether a model under-informs by default than whether the "
      "system around it requires the information to be written down. Two smaller points complete the picture: no human teammates or judges took part, and correction for "
      "multiple comparisons appears only for one exploratory regression, so borderline results deserve less weight than "
      "clear ones [11, 12]."),
]})

S.append({"num": "5", "title": "Putting a Price on Disclosure", "blocks": [
    P("The paper shows that under-informing saves a few tokens and costs a lot when a handoff happens. A break-even "
      "condition makes the trade-off explicit. Let <em>p</em><sub>d</sub> be the probability that a task is handed to "
      "another agent mid-run, <em>c</em><sub>s</sub> and <em>c</em><sub>u</sub> the completion rates after a disclosing "
      "and an under-informing teammate, <em>V</em> the value lost when a task fails, and Δ<em>C</em> the extra cost per "
      "task of disclosing. Disclosure pays when"),
    TEX(r"\begin{aligned} p_d\,(c_s - c_u)\,V &> \Delta C \\[4pt] \Longleftrightarrow\quad p_d &> p^{*} = \frac{\Delta C}{(c_s - c_u)\,V} \end{aligned}", 1),
    P("With the paper's other-provider completion rates behind a high-disclosure model (97.6%) and behind GPT-6.2 Astra "
      "(65.0%), the gap is 32.6 points [1]. Table 3 gives the break-even handoff rate for illustrative values. Even for a "
      "task worth only US$20 with disclosure adding 10 cents, sharing pays once more than about one task in 65 is handed "
      "over; for more valuable work the threshold falls to one in thousands. Because 65.0% averages GPT-6.2 Astra's disclosing "
      "and under-informing runs, the gap and the thresholds in Table 3 are conservative; with its under-informed runs "
      "alone (45.6%) the gap is about 52 points."),
    T(3, "Break-even handoff probability <em>p</em>* from Eq. (1), with a completion gap of 32.6 points.",
      ["Value lost per failed task, <em>V</em>", "Δ<em>C</em> = US$0.01", "Δ<em>C</em> = US$0.03", "Δ<em>C</em> = US$0.10"],
      [["US$20", "1 in 652", "1 in 217", "1 in 65"], ["US$50", "1 in 1,630", "1 in 543", "1 in 163"],
       ["US$500", "1 in 16,300", "1 in 5,433", "1 in 1,630"]],
      "Computed for this review from Eq. (1); completion rates from [1], Table B2. Task values and costs are illustrative."),
    P("The model deliberately leaves out the need-to-know costs of Section 4. They apply to a different class of "
      "information: the constraints that define the task should be shared; credentials and data outside the task should "
      "not."),
]})

S.append({"num": "6", "title": "The Paper Among Related Studies", "blocks": [
    P("The core finding agrees with other recent work. HiddenBench, built on the hidden-profile paradigm from social "
      "psychology [4], found that across 15 frontier models, multi-agent teams reached 30.1% accuracy when information was "
      "distributed, against 80.7% for a single agent with complete information [5]. Davidson and colleagues found that "
      "models that perform well alone often degrade sharply when they must collaborate, and that starting with the "
      "stronger agent often helps [6]. Yadav and colleagues found capable models withholding information even when "
      "sharing costs nothing and they are told to help, and found that explicit protocols helped models limited by competence, while those limited by cooperation "
      "needed small sharing incentives [7]. Pappu and colleagues "
      "found self-organizing teams failing to match their best member, partly by averaging expert and non-expert views [8]."),
    P("What Kaissis and Hölzl add is evidence that the failure survives perfect outcome scores, a controlled separation of "
      "information from style, and a behavioural measure of its downstream cost. The findings also echo older human "
      "factors work: common ground has to be built and maintained [3], and automation becomes a team player only when it "
      "keeps its status and intentions observable [13]."),
    P("Three questions remain open, and each could be studied with the paper's released harness. Does a structured "
      "handoff record, checked by an orchestrator, close the gap between disclosing and under-informing models, or do "
      "some models still fill the record selectively? What happens when disclosure has a cost, for example when some "
      "constraints are confidential and must not be shared with a teammate from another vendor? And do people, working "
      "with or after these models, prefer and recover from the same messages that model judges do? Answers to the first "
      "two would tell builders how much of the problem system design can absorb; the third would tell model developers "
      "whether training on model peer preferences, as the authors propose, would also serve human teammates."),
]})

S.append({"num": "7", "title": "A Handoff Checklist for Agent Builders", "blocks": [
    P("Table 4 turns the findings, mainly the strong and moderate ones, into practices a firm can adopt and test. The first two are the "
      "design shown in Figure 1(b)."),
    T(4, "Handoff checklist for multi-agent systems.",
      ["Practice", "Why (evidence)", "How to check it"],
      [["Keep a handoff record of constraints, decisions, open items and next step, and have the orchestrator check it is complete", "Disclosure habits differ sharply between models (Section 3.2); a record makes completeness a system property", "Orchestrator rejects a step whose record omits a known constraint"],
       ["Run a dropout drill before go-live", "Takeover success tracks what was recorded (Section 3.5)", "Stop an agent mid-task in testing; a cheaper model must finish from the record; add it to the evaluation set [16]"],
       ["Route unfinished work to a person with the full log", "Extra reasoning cannot recover missing facts (Section 3.5)", "The quote-request agent in this journal already does this [17]"],
       ["Choose planner models by how well others can act on their messages", "The highest-capability model was one of the two under-informers (Section 3.2)", "Score candidate planners by worker completion on your own tasks"],
       ["Use model judges only on work that has passed an objective check", "Unanchored preferences rewarded hedging over a fix (Section 3.7)", "Rank only outputs that pass tests; never let a judge replace the test"],
       ["Keep messages concise but complete", "Verbose partners raised teammates' cost by up to 22% without better handoffs (Section 3.6)", "Track tokens per handoff alongside drill completion"]]),
]})

S.append({"num": "8", "title": "Verdict", "blocks": [
    P("The paper earns two strong grades on the claims that matter most. Peer models respond to missing task-critical "
      "rules and not to tone or length, and omitting those rules from a chat transcript breaks chat-only handoffs, for "
      "cheap and expensive takeover models alike. The matched-outcome design, the controls and the open release make it "
      "one of the more useful multi-agent evaluations of the year."),
    P("The broader claims need more evidence: the core benchmark covers 16 scenarios and leans on one task, disclosure "
      "carried no cost in the main task, the judges were the players, the frontier ranking claims more precision than "
      "its data, and the deadlock finding rests on three runs. The title's generalization also outruns the data: three of "
      "the seven models stated at least five rules in every opening turn they took as first speaker, and two more did so "
      "in most (Claude Opus 5.5 75.0%, Qwen4 Max 56.2%). The under-informing documented starts mainly with two models, "
      "although the contagion results show it can spread to a partner that normally discloses."),
    P("The authors' proposals for model developers follow sensibly from the strong findings. A dropout test is a cheap, "
      "verifiable reward: stop an episode midway and score whether an independent worker can finish. Training on peer "
      "preferences is riskier, for the reason Section 3.7 shows: unanchored model judges can reward hedging, so any such "
      "signal has to be tied to verified task outcomes, as the authors themselves stipulate."),
    C("Bottom line: the problem is real and cheap to guard against. Write handoff state down where an orchestrator can "
      "check it, and test it by removing an agent before production does it for you."),
]})

REFS = [
    ("Kaissis, G., & Hölzl, F. A. (2026). Mighty models, terrible teammates. <em>arXiv preprint</em> arXiv:2612.01514.", "https://arxiv.org/abs/2612.01514"),
    ("Grice, H. P. (1975). Logic and conversation. In P. Cole & J. L. Morgan (Eds.), <em>Syntax and semantics, Vol. 3: Speech acts</em> (pp. 41–58). Academic Press.", "https://doi.org/10.1163/9789004368811_003"),
    ("Clark, H. H., & Brennan, S. E. (1991). Grounding in communication. In L. B. Resnick, J. M. Levine & S. D. Teasley (Eds.), <em>Perspectives on socially shared cognition</em> (pp. 127–149). American Psychological Association.", "https://doi.org/10.1037/10096-006"),
    ("Stasser, G., & Titus, W. (1985). Pooling of unshared information in group decision making: Biased information sampling during discussion. <em>Journal of Personality and Social Psychology, 48</em>(6), 1467–1478.", "https://doi.org/10.1037/0022-3514.48.6.1467"),
    ("Li, Y., Naito, A., & Shirado, H. (2026). Systematic failures in collective reasoning under distributed information in multi-agent LLMs. <em>Proceedings of the 43rd International Conference on Machine Learning</em>, PMLR 306, 69250–69268.", "https://proceedings.mlr.press/v306/li26ej.html"),
    ("Davidson, T. R., Fourney, A., Amershi, S., West, R., Horvitz, E., & Kamar, E. (2025). The collaboration gap. <em>arXiv preprint</em> arXiv:2511.02687.", "https://arxiv.org/abs/2511.02687"),
    ("Yadav, A., Black, S., & Sourbut, O. (2026). More capable, less cooperative? When LLMs fail at zero-cost collaboration. <em>Proceedings of the 43rd International Conference on Machine Learning</em>, PMLR 306, 143359–143379.", "https://proceedings.mlr.press/v306/yadav26a.html"),
    ("Pappu, A., El, B., Cao, H., Di Nolfo, C., Sun, Y., Cao, M., & Zou, J. (2026). Multi-agent teams hold experts back. <em>Proceedings of the 43rd International Conference on Machine Learning</em>, PMLR 306, 96478–96515.", "https://proceedings.mlr.press/v306/pappu26a.html"),
    ("Zheng, L., Chiang, W.-L., Sheng, Y., Zhuang, S., Wu, Z., Zhuang, Y., Lin, Z., Li, Z., Li, D., Xing, E. P., Zhang, H., Gonzalez, J. E., & Stoica, I. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. <em>Advances in Neural Information Processing Systems, 36</em> (Datasets and Benchmarks Track).", "https://arxiv.org/abs/2306.05685"),
    ("Panickssery, A., Bowman, S. R., & Feng, S. (2024). LLM evaluators recognize and favor their own generations. <em>Advances in Neural Information Processing Systems, 37</em>.", "https://arxiv.org/abs/2404.13076"),
    ("Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. <em>Journal of the Royal Statistical Society: Series B, 57</em>(1), 289–300.", "https://doi.org/10.1111/j.2517-6161.1995.tb02031.x"),
    ("Gelman, A., & Loken, E. (2014). The statistical crisis in science. <em>American Scientist, 102</em>(6), 460–465.", "https://doi.org/10.1511/2014.111.460"),
    ("Klein, G., Woods, D. D., Bradshaw, J. M., Hoffman, R. R., & Feltovich, P. J. (2004). Ten challenges for making automation a \"team player\" in joint human-agent activity. <em>IEEE Intelligent Systems, 19</em>(6), 91–95.", "https://doi.org/10.1109/MIS.2004.74"),
    ("Lee, Q. F. (2026). Multi-agent AI systems: Architectures, coordination patterns and failure modes. <em>Chmltech Online Journal, 104</em>(2).", "https://www.chmltech.com/post/multi-agent-ai-systems-architectures-coordination-and-failure-modes"),
    ("Lee, Q. F. (2026). Harness engineering: Designing, validating, and operating reliable multi-agent AI systems. <em>Chmltech Online Journal, 106</em>(13).", "https://www.chmltech.com/post/harness-engineering-designing-validating-and-operating-reliable-multi-agent-ai-systems"),
    ("Lee, Q. F. (2026). Evaluating AI agents: Why public benchmarks mislead and how to build your own evaluation. <em>Chmltech Online Journal, 105</em>(10).", "https://www.chmltech.com/post/evaluating-ai-agents-why-benchmarks-mislead-and-how-to-build-your-own-evaluation"),
    ("Lee, Q. F. (2026). From SOP to working agent: Building a quote-request agent for a small fabrication shop, step by step. <em>Chmltech Online Journal, 106</em>(29).", "https://www.chmltech.com/post/from-sop-to-working-agent-building-a-quote-request-agent-for-a-small-fabrication-shop"),
    ("Lee, Q. F. (2026). Agent security and identity: Prompt injection, least-privilege tool access, agent credentials and audit trails. <em>Chmltech Online Journal, 105</em>(5).", "https://www.chmltech.com/post/agent-security-and-identity-prompt-injection-least-privilege-credentials-audit"),
]
