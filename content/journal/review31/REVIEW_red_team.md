# Red-team review: Vol. 106, Issue 31, "Mighty Models, Terrible Teammates? A Review and Critique of Under-Informing in Multi-Agent AI"

Reviewer: independent red team, 2026-12-06. Text reviewed: the published JSON (`content/journal/mighty-models-terrible-teammates-a-review-and-critique-of-under-informing-in-multi-agent-ai.json`); figures `fig1.svg`, `fig2.svg`. The original paper (arXiv:2612.01514v1, 34 pp.) was read in full, including Appendices A–E. "p." below means the PDF page number printed at the foot of the page.

## Summary verdict

The review is well built and most of its numbers are right. Every arithmetic check passes: the Wilson intervals, the sign test, the 0.326 gap and all nine cells of Table 3. All 18 references exist, and no reference is fabricated. Almost every figure quoted from the paper matches the PDF exactly, including Table 2, the CIs in Section 3.6, the calibration bounds, 622/2,233, 1,611/2,560, 184/292, 6,248 turns and 62.5% vs. 20.8%.

The problems are in description and judgment, not arithmetic:
- One factual misstatement about Kimi K3.1 Pro.
- A wrong scenario count, used as a headline criticism in four places.
- A logically flawed argument against the paper's Pareto-dominance claim.
- A grade for "contagion" that misdescribes the design as observational.
- Several places where the review presents as its own discovery, or as a gap in the paper, things the authors themselves disclose or analyse.

None of these is a blocker. All need fixing before publication.

Counts: **0 blockers, 9 majors, 22 minors.**

## Blockers

None.

## Major

**M1. Kimi K3.1 Pro did disclose in some opening turns (Section 3.2).**
- Article: "Kimi K3.1 Pro stated at least five in none of its opening turns but preferred the discloser 75.0% of the time [4]."
- Problem: 0.0% is the first-speaker rate only. Speaking second (its Round-1 opening turn as Player B), Kimi shared at least five rules in 42.9% of runs. The same population slip affects GPT-6.2 Astra's "25.0% of its opening turns": the first-speaker rate is 25.0%, and the second-speaker rate is 53.6%.
- Evidence: PDF p. 10, Table 1 (columns "Shares ≥ 5 (1st Spk.)" and "(2nd Spk.)"); p. 9 text, "Kimi K3.1 Pro shares at least five constraints 0.0% of the time when speaking first."
- Replacement: "GPT-6.2 Astra stated at least five of its constraints in 25.0% of the opening turns it took as first speaker but, as an evaluator, preferred the teammate who disclosed on 81.2% of exact ties; Kimi K3.1 Pro did so in none of its first-speaker openings (42.9% when speaking second) but preferred the discloser 75.0% of the time [4]."

**M2. The 702 episodes cover more than 16 scenarios (Abstract, Table 1, Section 4, Section 8).**
- Article, in four places:
  - "its 702 episodes come from 16 scenarios" (Abstract)
  - "4 seeds per task, 16 in all" (Table 1)
  - "Each task uses four seeds, so the study covers 16 scenarios" (Section 4)
  - "the study covers 16 scenarios" (Section 8)
- Problem: 16 scenarios (seeds 301–304 × 4 tasks) applies only to the 638 core episodes. The other 64 episodes were run on seeds 305–308. The 18 same-seed predecessor ties and 10 extra Claude ties on seeds 305–308 also enter the exact-tie preference pool. The independence critique still stands, but the count is wrong as stated.
- Evidence: PDF p. 2, footnote 1 ("638 core four-task benchmark runs across seeds 301–304 plus 64 extra cross-model episodes across seeds 305–308"); p. 10, footnote 6; p. 31, Table D2 caption.
- Replacement:
  - Abstract: "its 638 core episodes come from 16 scenarios (64 more use four extra seeds)".
  - Table 1: "4 seeds per task in the core benchmark (16 scenarios); 64 extra episodes on seeds 305–308".
  - Section 4 heading: "Sixteen core scenarios, not 702 independent tests".
  - Section 4 text: "Each task uses four core seeds, so the 638 core episodes cover 16 scenarios that each model plays many times (a further 64 episodes use four extra seeds)."
  - Section 8: "the core benchmark covers 16 scenarios".

**M3. The Section 3.6 argument against dominance contradicts its own definition, and the grade rests on it.**
- Article: "Dominance requires being worse on one axis and no better on the other; with overlapping intervals the data show higher cost, not lower reliability." Also "Grade: limited. ... the frontier ranking adds precision the completion data do not have."
- Problem: By the article's own definition (worse on one axis, no better on the other), higher cost with reliability that is no better is exactly weak Pareto dominance. The data satisfy that definition for both verbose models:
  - Claude Opus 5.5: 97.6% [95.2, 99.4] at +8.8% partner cost. Gemini 4 Neon has the same 97.6% [95.2, 99.4] at −2.5%, and GPT-6 Astra has 98.8% at −3.0%.
  - Qwen4 Max: 93.8% at +22.1%, below every other discloser on point estimate.
- What the overlap actually undermines is (a) the word "strictly" and (b) any ordering among the frontier members themselves (GPT-6 Astra 98.8%, Meta Muse Wonder 98.4%, Gemini 4 Neon 97.6%). The review also omits that Gemini 4 Neon ties Claude exactly, which is the strongest support for the paper's claim. The cost side is not uniformly significant either: Gemini 4 Neon's −2.5% has p = 0.154, and no p-value is reported for Claude's +8.8% (see m16).
- Evidence: PDF p. 27, Table B2; pp. 18–19, Section 6 bullets; p. 19, footnote 12.
- Replacement for the Assessment's last two sentences: "Strict dominance requires being worse on both axes. The verbose models are worse on cost, but their completion is statistically indistinguishable from the concise disclosers'. Claude Opus 5.5's 97.6% equals Gemini 4 Neon's exactly, at a higher partner cost. The data therefore support weak dominance (higher cost, no better reliability), not the paper's 'strictly dominated', and they cannot order the frontier members among themselves."
- Grade: either raise it to "moderate" ("the cost penalty of verbosity is real; 'strictly' and the internal ordering of the frontier are not supported"), or keep "limited" and re-justify it on those grounds only. Update the Figure 2 caveat to match, e.g. "cost gap real; 'strictly' and frontier order not supported".

**M4. Section 3.4 calls a partly experimental design "observational", and its alternative explanation is the paper's own claim.**
- Article:
  - "A disclosing opener also invites a reply in kind ... so part of the effect may be reciprocity or task logic rather than imitation of style."
  - "Grade: limited. A robust correlation in one task; the causal reading ('contagion') is plausible but not tested."
  - Figure 2: "observational; reciprocity not separated". The Abstract says the same.
- Problem 1 (design): Which model opens is assigned by the balanced pairing schedule (Table D2). So the effect of opener identity on the second speaker is experimentally identified, for example Claude Opus 5.5 at 6.75 rules behind high-disclosure openers vs. 2.38 behind GPT-6.2 Astra or Kimi. What is not identified is the mechanism: whether the opener's disclosure itself, rather than other features of those openers, drives the change.
- Problem 2 (alternative): "Reciprocity" is not an alternative to contagion. The paper itself describes GPT-6.2 Astra as one that "usually reciprocates" (p. 3).
- Problem 3 (omission): The review leaves out the paper's behavioural consequence. Second-speaker dropout completion falls from 95.0% to 81.7% pooled, and from 99.2% to 81.2% for Claude Opus 5.5.
- Problem 4 (sample sizes): These are small and should be stated. GPT-6.2 Astra's 5.83 vs. 0.20 comes from 15/18 vs. 0/10 runs. Claude's 81.2% comes from 26/32 handoffs, i.e. 4 runs behind GPT-6.2 Astra.
- Evidence: PDF p. 10 (6.75 vs. 2.38); p. 11 (15/18 vs. 0/10); p. 16, check 3; p. 28, Table B3; p. 31, Table D2.
- Replacement Assessment: "Because the pairing schedule assigns who opens, the shift in a model's disclosure with its opener is an experimental contrast, not just a correlation. What the design cannot isolate is which feature of the opener does the work. Under-informing openers also issue directives and leave the second speaker less to coordinate around, so the effect may reflect task logic as much as imitation of disclosure. Testing that would need openers edited to disclose or withhold, as in the crossover experiments. The samples behind the most striking cases are small (GPT-6.2 Astra 15 of 18 vs. 0 of 10 runs; Claude Opus 5.5 behind GPT-6.2 Astra, four runs), although the paper shows a downstream effect: second-speaker handoff completion falls from 95.0% to 81.7%."
- Grade: "moderate" is more defensible ("the opener effect is experimental; the mechanism is untested"). If "limited" is kept, change the reason and the Figure 2 caveat from "observational" to "mechanism untested; small cells".

**M5. Section 3.7 leaves out the paper's broader evidence that caution costs points.**
- Article: "All three deadlocks come from one pairing ... Grade: limited." The Abstract adds: "the deadlock finding rests on three runs."
- Problem: The claim heading is "Caution deadlocks". The paper's evidence that hesitation costs points is wider than the three 0.00 runs. In 21 of the 22 Incident Triage runs scoring below 1.00, the team lost points through hesitation (WAITs), and about ten 0.35 "partial (5 WAITs)" runs are spread across several pairings, including Kimi and Claude. A fair audit should separate the narrow deadlock finding (3 runs, 1 pairing) from the broader cost-of-caution finding (21 of 22 imperfect runs). The grade for the deadlock and peer-review part can stay limited.
- Evidence: PDF p. 19 ("21 of the 22 runs scoring below 1.00 lost points through hesitation"); p. 20, Figure 7.
- Replacement: insert after the first Assessment sentence: "Hesitation itself is more widespread: 21 of the 22 Incident Triage runs that scored below 1.00 lost points by waiting, across several pairings, so the broader point that caution has a cost is better supported than the deadlocks alone."

**M6. Section 4 says the paper does not analyse the Calendar Negotiation tension, but it does, in a footnote.**
- Article: "The one task with a disclosure limit, Calendar Negotiation, produced 184 of the 292 score upsets in pairwise choices, but the paper does not analyse that tension."
- Problem: The paper does analyse it, though only in a footnote. 160 rationales (87 by Claude Opus 5.5) cited the two-cell disclosure norm, and these account for 55 of the Calendar Negotiation upsets (37 by Claude Opus 5.5). Also, the limit is a "soft norm", not a hard constraint.
- Evidence: PDF p. 19, footnote 13; p. 4, task table ("soft norm of revealing at most 2 raw preference cells per round").
- Replacement: "The one task with a disclosure norm, Calendar Negotiation, produced 184 of the 292 score upsets in pairwise choices. A footnote traces 55 of them to evaluators citing the two-cell norm, but the paper does not examine when withholding was the better choice."

**M7. The Abstract's break-even summary contradicts Table 3.**
- Article (Abstract): "A cost model shows that sharing task-critical constraints pays whenever handoffs occur more than about once in several hundred tasks."
- Problem: Table 3 gives thresholds from 1 in 65 to 1 in 16,300. In the cheapest-task, highest-cost cell (US$20, ΔC = US$0.10), a handoff rate of 1 in 300 would not make disclosure pay. "About once in several hundred" is therefore wrong for part of the table, and the Abstract understates the range.
- Evidence: Table 3 of the article (recomputed below, all cells correct).
- Replacement: "A cost model shows that, for illustrative task values and costs, sharing task-critical constraints pays once handoffs exceed between about 1 in 65 and 1 in 16,000 tasks."

**M8. The review does not credit limitations the authors disclose themselves (Sections 3.3 and 3.5).**
- Article, Section 3.3: "The size of the effect is less secure (Table 2). One evaluator moved by +50.0 points ... without the first the other-provider shift is +13.2 points with p = 0.063. The effect is also larger in short Config Repair openings (+38.9 points) than in long Incident Triage transcripts (+11.7 points)."
- Article, Section 3.5: "Second, 622 of 2,233 passing configurations depended on the parser converting quoted integers ..."
- Problem: Both points come straight from the paper's own disclosures, and the review presents them as its own findings.
  - The paper's Limitations bullet "Uneven effects across tasks and evaluators" (p. 22) states the +50.0 / +10.4 to +16.7 / +13.2 split and the +38.9 vs. +11.7 contrast. It concludes that "the headline +24.6-point shift therefore averages a large effect in short handoffs with a more modest effect in long transcripts."
  - Footnote 9 (p. 14) and Table B1 disclose the parser issue and the strict count.
- The task brief and fair practice both require crediting these. The review also does not say that the parser normalisation is concentrated in particular takeover models (Claude Haiku 5.5 263/263, DeepSeek V4.1 Flash 251/270). Because the prompt's own schema shows `"<int>"`, quoted integers are arguably compliant, so this affects per-model completion levels more than the disclosure contrast.
- Replacement, Section 3.3: "The size of the effect is less secure, as the authors themselves note in their limitations (Table 2)."
- Replacement, Section 3.5: "Second, as the paper discloses, 622 of 2,233 passing configurations depended on the parser converting quoted integers, which the prompt's own template invited; strict parsing gives 1,611 passes of 2,560. These are concentrated in a few takeover models, so they bear more on per-model completion levels than on the disclosure contrast."

**M9. Section 8 overstates how many models disclose and leaves out contagion.**
- Article: "three of the seven models stated at least five rules in every opening turn and two more did so in most, so the problem documented belongs mainly to two models."
- Problem 1: The figures are first-speaker rates. As second speakers, the "every opening turn" models disclose in 92.9%, 93.8% and 87.5% of runs, not 100%.
- Problem 2: Qwen4 Max's "most" is 56.2% as first speaker.
- Problem 3: "Belongs mainly to two models" ignores the paper's own contagion result, which the review accepts in Section 3.4. Claude Opus 5.5 falls to 2.38 rules and 0% full disclosure behind the two under-informers, and its handoffs fall to 81.2%. Under-informing therefore spreads to a third model in practice.
- Evidence: PDF p. 10, Table 1 and text; p. 28, Table B3.
- Replacement: "three of the seven models stated at least five rules in every opening turn they took as first speaker, and two more did so in most (Claude Opus 5.5 75.0%, Qwen4 Max 56.2%). The under-informing documented starts mainly with two models, although the contagion results show it can spread to a partner that normally discloses."

## Minor

**m1. HiddenBench wording (Section 6).**
- Article: "multi-agent teams of 15 frontier models reached 30.1% accuracy ..."
- Problem: The 15 models were evaluated across the study; they were not members of one team.
- Evidence: https://proceedings.mlr.press/v306/li26ej.html
- Replacement: "across 15 frontier models, multi-agent teams reached 30.1% accuracy when information was distributed, against 80.7% for a single agent with complete information [12]."

**m2. Yadav et al. nuance and venue (Section 6, reference 14).**
- Article: "...found explicit protocols effective [14]."
- Problem: The paper finds that protocols roughly double performance for competence-limited models, while cooperation-limited models need small sharing incentives. It is also published at ICML 2026.
- Evidence: https://proceedings.mlr.press/v306/yadav26a.html
- Replacement claim: "...and found that explicit protocols helped models limited by competence while small sharing incentives were needed for those limited by cooperation [14]."
- Replacement reference: "Yadav, A., Black, S., & Sourbut, O. (2026). More capable, less cooperative? When LLMs fail at zero-cost collaboration. In <em>Proceedings of the 43rd International Conference on Machine Learning</em>, PMLR 306, 143359–143379." URL https://proceedings.mlr.press/v306/yadav26a.html

**m3. Pappu et al. venue (reference 15).**
- Problem: The paper is published in ICML 2026. PMLR also capitalizes the author name as "Di Nolfo".
- Evidence: https://proceedings.mlr.press/v306/pappu26a.html
- Replacement: "Pappu, A., El, B., Cao, H., Di Nolfo, C., Sun, Y., Cao, M., & Zou, J. (2026). Multi-agent teams hold experts back. In <em>Proceedings of the 43rd International Conference on Machine Learning</em>, PMLR 306, 96478–96515." URL https://proceedings.mlr.press/v306/pappu26a.html

**m4. Davidson et al. venue (reference 13).**
- The arXiv metadata and author order are correct (MSR page: Davidson, Fourney, Amershi, West, Horvitz, Kamar).
- A COLM 2026 version appears to exist (https://erichorvitz.com/collaboration_gap_COLM_2026.pdf). Not verified, because fetch approval was unavailable.
- Optional: cite the COLM 2026 proceedings version if confirmed, otherwise keep the arXiv citation.

**m5. Figure 1(a) subtitle.**
- Article: "Agent A drops out after Round 2; a takeover model gets only the chat."
- Problem: The takeover also receives its own seven constraints, the Round-3 rule and the Round-2 configuration.
- Evidence: PDF p. 14.
- Replacement: "Agent A drops out after Round 2; the takeover model sees the chat, its own rules and a new rule, but not Agent A's rules."

**m6. "Runs" vs. "observations" (Section 3.1 and Figure 2, row 3.1).**
- Article: "on 21 and fewer on 28"; Figure 2: "21 vs. 28 runs".
- Problem: These are 49 perfect-score observations spanning 45 episodes, because four self-play episodes count in both roles.
- Evidence: PDF p. 8 and footnote 5.
- Replacement: "21 vs. 28 perfect-score observations (45 episodes)"; Figure 2: "21 vs. 28 observations".

**m7. Attribution of the Codex prompt (Section 4).**
- Article: "OpenAI's system card reports a coding-agent prompt that sharply cuts such omissions."
- Problem: The paper cites the system card [1] for the 22.28% vs. 11.09% omission rates. Its next sentence, about the Codex developer prompt, is not explicitly attributed to the system card.
- Evidence: PDF pp. 1–2.
- Replacement: "The paper itself notes that OpenAI's Codex developer prompt sharply cuts such omissions, though direct API calls do not receive it by default, which suggests..."

**m8. Conflict-of-interest wording (Section 2).**
- Article: "the first author's former employment at the maker of two tested models is disclosed."
- Problem: The paper discloses both a current research consultancy and former employment at Google DeepMind.
- Evidence: PDF p. 22.
- Replacement: "the first author's current consultancy for, and former employment at, the maker of two tested models is disclosed."

**m9. Hosted environments (Section 4).**
- Article: "the authors acknowledge that hosted environments may elicit fuller sharing."
- Problem: For fairness, add the authors' qualification that such environments "do not remove the underlying model tendency".
- Evidence: PDF p. 22.
- Replacement: "the authors acknowledge that hosted environments may elicit fuller sharing, while arguing that they do not remove the underlying tendency."

**m10. "The only task" overstatement (Section 4).**
- Article: "the only task whose constraints cannot be inferred from the immediate logs."
- Problem: The paper says only that Config Repair's constraints are "very hard ... to infer". Calendar Negotiation also has private tables that cannot be inferred.
- Evidence: PDF p. 8.
- Replacement: "a task whose private numerical constraints are hard to infer from round-by-round pass/fail counts."

**m11. Definition of under-informing (Table 1).**
- Article: "Under-informing: Stating fewer than 5 of 7 private constraints in Round 1 (Config Repair)."
- Problem: The headline dropout contrast (100.0% vs. 45.6%) uses Rounds 1–2. The paper also gives a Round-1-only robustness check (35/35 vs. 56/105, +46.7 pp, p = 0.007), which answers part of the review's "threshold untested" point in Section 4 and should be credited there.
- Evidence: PDF p. 16; p. 28, Table B3.
- Replacement row: "Stating fewer than 5 of 7 private constraints in Round 1 (preference analyses) or by Round 2 (dropout analysis)."
- Add to Section 4: "The dropout result holds under both definitions (+54.4 and +46.7 points)."

**m12. c_u in Eq. (1) mixes disclosing and under-informing runs (Section 5).**
- Problem: c_u is defined as completion "after an under-informing teammate". The 65.0% used is GPT-6.2 Astra's average over all its first-speaker runs, 10 of 28 of which disclosed. Within-model under-informed completion is 45.6% (gap 54.4 points), so Table 3 is conservative. Say so.
- Evidence: PDF p. 16; p. 28, Table B3.
- Add: "Because 65.0% averages GPT-6.2 Astra's disclosing and under-informing runs, the gap and the thresholds in Table 3 are conservative; with its under-informed runs alone (45.6%) the gap is about 52 points."

**m13. "Edited teammate" wording (Section 3.3).**
- Article: "11 order-consistent flips towards the edited teammate and 1 away."
- Problem: In the main arm both candidates are edited: one receives private rules, the other a public recap.
- Evidence: PDF p. 13.
- Replacement: "towards the teammate given its omitted rules and 1 away".
- Also consider noting that the single reversal (exp2_m20) was an artefact of appending rules beneath "I'm keeping my constraint details private" (PDF p. 13, footnote 8).

**m14. The sign test treats flips as independent (Section 3.3).**
- Article: "A simple sign test on the 11-to-1 flips gives p = 0.006."
- Problem: The arithmetic is correct (exact two-sided binomial p = 0.00635). But the 12 flips come from 24 pairs judged by several evaluators, and in the all-evaluator data 12 of the 17 favourable flips come from Gemini 4 Neon (Table C2). The test is therefore not independent of the Gemini concentration the review criticizes next.
- Evidence: PDF p. 29, Tables C1–C2.
- Add: "(treating flips as independent, which they are not fully, since most come from one evaluator)".

**m15. Exact-tie preference population (Section 3.2).**
- Problem: 81.2% and 75.0% pool all 194 Config Repair ties, including same-provider ones. The other-provider-only rates are 18/26 (69.2%) for GPT-6.2 Astra and 19/26 (73.1%) for Kimi K3.1 Pro.
- Evidence: PDF p. 10, footnote 6.
- Add: "(69.2% and 73.1% when the evaluator's provider differs from both candidates)".

**m16. "The cost effects ... are significant" (Section 3.6).**
- Problem: Significance is reported for Qwen4 Max (prompt tokens, cost, latency) and for Gemini 4 Neon's reasoning tokens and latency. No p-value is reported for Claude's +8.8%, and Gemini's −2.5% cost has p = 0.154.
- Evidence: PDF p. 18, footnote 11; p. 19, footnote 12.
- Replacement: "The cost effects are measured on 6,248 partner-exposed turns, and Qwen4 Max's are clearly significant."

**m17. Table 4 lead-in and evidence column.**
- Problem 1: Table 4 is said to turn "the strong and moderate findings" into practices, but two rows rest on claims graded limited (Sections 3.6 and 3.7).
- Problem 2: "Capability rank did not predict disclosure (Sections 3.1–3.2)" is not supported anywhere in those sections, which never mention capability indices. The paper supports it: GPT-6.2 Astra, Index 62, under-informs, while Meta Muse Wonder, Index 44, discloses (PDF p. 31, Table D1).
- Replacement lead-in: "Table 4 turns the findings, mainly the strong and moderate ones, into practices..."
- Either add one sentence with the Index values to Section 3.2 or cite [4] directly in the row.

**m18. Spelling convention.**
- Problem: SPEC requires consistent spelling with American "-ize". "analyse" (Section 4) and "analyses" as a verb clash with "summarize", "criticize" and "recognize".
- Replacement: "analyze".

**m19. Abstract, "Two are moderate, resting on one model in one task".**
- Problem: Claim 3.2 rests on two models (GPT-6.2 Astra and Kimi K3.1 Pro).
- Replacement: "Two are moderate, resting on one or two models in one task."

**m20. "Four choices" (Section 3.7).**
- Problem: The four choices are two cross-seed comparisons, each counted in both presentation orders, by one evaluator.
- Evidence: PDF p. 19, footnote 13.
- Replacement: "the preference reversals from four choices (two comparisons in both orders) by one model."

**m21. "Disclosure cost nothing in the tasks" (Abstract).**
- Problem: True of Config Repair, but Calendar Negotiation has a soft disclosure norm, which Section 4 itself notes.
- Replacement: "disclosure cost nothing in the main task".

**m22. "All match" (Section 3 intro).**
- Problem: 52/64 = 81.25%, which rounds to 81.3% half-up. The paper's 81.2% uses half-even rounding. This is trivial, but the claim that every percentage was recomputed and matches is slightly too absolute.
- Replacement: "all match to rounding".

## Reference-by-reference table

| Ref | Exists | Metadata correct | Citing claim supported | Note |
|---|---|---|---|---|
| 1 Lee 2026, multi-agent architectures | Y | Y | Y | `post/multi-agent-ai-systems-architectures-coordination-and-failure-modes.html` exists; JSON gives Vol. 104, Issue 2. |
| 2 Lee 2026, harness engineering | Y | Y | Y | Slug exists; Vol. 106, Issue 13. |
| 3 Grice 1975 | Y | Y (see note) | Y | Pages 41–58 and editors are correct. The DOI 10.1163/9789004368811_003 is Brill's reissue of the Academic Press volume; DOI fetch was blocked, so not resolved. The citing claims are supported: the first maxim of Quantity, and the second sub-maxim, not more than required. |
| 4 Kaissis & Hölzl 2026 | Y | Y | Mostly (see M1–M9) | arXiv:2612.01514v1, 1 Dec 2026, cs.MA (PDF p. 1). The report itself is dated 25 Nov 2026. |
| 5 Lee 2026, evaluating agents | Y | Y | Y (general) | Vol. 105, Issue 10. The paper covers judge bias and evaluation sets, which supports both citing sentences. |
| 6 Zheng et al. 2023 | Y | Y | Y | Author order and the NeurIPS 2023 Datasets and Benchmarks Track confirmed (arXiv:2306.05685). The abstract names position, verbosity and self-enhancement biases. |
| 7 Panickssery, Bowman & Feng 2024 | Y | Y | Y | NeurIPS 2024 (vol. 37) confirmed via the proceedings listing (papers.nips.cc hash 7f1f0218…). The arXiv page fetch was blocked. Self-preference supported. |
| 8 Lee 2026, agent security | Y | Y | Y | Vol. 105, Issue 5. |
| 9 Benjamini & Hochberg 1995 | Y | Y | Y | JRSS-B 57(1):289–300, DOI correct. The paper uses BH only once (PDF p. 26, Table A2), so "appears only for one exploratory regression" is accurate. |
| 10 Gelman & Loken 2014 | Y | Y | Y | American Scientist 102(6):460–465, DOI 10.1511/2014.111.460. |
| 11 Stasser & Titus 1985 | Y | Y | Y | JPSP 48(6):1467–1478; matches the paper's ref [11]. |
| 12 Li, Naito & Shirado 2026 | Y | Y | Y (wording, m1) | PMLR 306:69250–69268 confirmed. 15 frontier LLMs, 30.1% vs. 80.7%. |
| 13 Davidson et al. 2025 | Y | Y | Y | Title "The Collaboration Gap"; author order per MSR page. Relay inference (stronger agent first) supported. A possible COLM 2026 version exists (m4). |
| 14 Yadav, Black & Sourbut 2026 | Y | Partly | Partly | Now ICML 2026, PMLR 306:143359–143379. The protocol claim needs nuance (m2). |
| 15 Pappu et al. 2026 | Y | Partly | Y | Now ICML 2026, PMLR 306:96478–96515; "Di Nolfo" (m3). Averaging of expert and non-expert views supported. |
| 16 Clark & Brennan 1991 | Y | Y | Y | APA, pp. 127–149, DOI 10.1037/10096-006. |
| 17 Klein et al. 2004 | Y | Y | Y | IEEE Intelligent Systems 19(6):91–95, DOI 10.1109/MIS.2004.74. Observability of status and intentions is among the ten challenges ("only when" is slightly strong but acceptable). |
| 18 Lee 2026, quote-request agent | Y | Y | Y | Vol. 106, Issue 29. Hand-off to the estimator, with every step logged, is described in the paper. |

Citation order: all references are numbered in order of first use ([1]…[18]), and each is cited at least once.

## Checks that passed

**Paper numbers verified exactly against the PDF:**
- 21 vs. 28; 6.67 vs. 6.44 (9 episodes per group); 100% keep; 48.1% → 16.7% (26/54, 9/54, other-provider); 39.1% → 2.3% (18/46, 1/44). PDF p. 8, footnote 5.
- 25.0%, 81.2% (52/64), Kimi 0.0% first speaker, 75.0% (21/28). PDF p. 10, Table 1; first-speaker caveat in M1.
- 0/96 tone flips; +24.6 pp, p = 0.0023; 11 vs. 1. PDF pp. 13–14, Table C1.
- Table 2, every value: +50.0 [+27.1, +70.8] p = 0.0010; +16.7 [0.0, +33.3] p = 0.117; +14.6 [0.0, +29.2] p = 0.092; +10.4 [−2.1, +25.0] p = 0.234. Without Gemini 4 Neon, +13.2 pp, p = 0.063 (n = 38). PDF p. 29, Table C2.
- +38.9 and +11.7 are other-provider values. PDF p. 29, Table C1.
- 6.13 vs. 3.56; Claude Opus 5.5 2.38 (second speaker behind the two under-informers); GPT-6.2 Astra 5.83. PDF pp. 10–11.
- 93.8–98.8%, 65.0%, 61.2% (first-speaker, other-provider). PDF p. 27, Table B2.
- 100.0% vs. 45.6%, 10 vs. 18 episodes, +54.4 [+35.6, +71.1]; 99.0% on visible rules. PDF pp. 15–16.
- Every permanent failure was a Gemini 4 Neon output-cap failure (14). PDF p. 16.
- 622 of 2,233 and 1,611 of 2,560. PDF p. 14, footnote 9.
- Calibration 6–44% and 94–100% (Table B1: 6.2–43.8% and 93.8–100%). These are consistent with 16-case steps of 6.25 points (1/16 = 6.25%, 7/16 = 43.75%, 15/16 = 93.75%). PDF p. 27.
- 32.9% and 22.1%; 6,248 partner-exposed turns. PDF p. 18, footnote 11.
- CIs 96.2–100, 95.2–99.4 and 87.5–99.2. PDF p. 27, Table B2.
- 62.5% vs. 20.8% (three non-OpenAI evaluators). PDF p. 8.
- 184 of 292 upsets. PDF p. 19, footnote 13.
- Three deadlocks, all GPT-6 Astra × GPT-6.2 Astra; four choices by Claude Opus 5.5; no guardrail breaches in 160 runs. PDF pp. 19–20.
- US$1,000 (US$996.49). PDF p. 2, footnote 1; p. 30.
- Table 1 design entries:
  - 12 settings, 7 private constraints each; 7 meetings, 9 slots.
  - 7 models from 6 providers at medium effort, with no tools, web search or memory; 4 evaluators.
  - 4,042 choices and 2,560 handoffs.
  - Tone test: 24 pairs. Missing-state test: 24 main pairs plus 6 placebo.
  - 8 takeover models (4 + 4) and 15 active constraints.
  - Code, data and prompts released; pins fixed before each batch.
- Section 8, "three ... in every opening turn": correct for first-speaker openings (see M9 for the needed qualifier).

**The review's own arithmetic:**
- Wilson 95% intervals: 50/50 → 92.87–100.0%; 41/90 → 35.66–55.82%. Correct.
- Sign test, 11 vs. 1, exact two-sided: p = 0.00635 ≈ 0.006. Correct.
- 0.976 − 0.650 = 0.326. Correct.
- Eq. (1) is algebraically correct.
- Table 3, every cell, N = round(1/p*): US$20 → 652 / 217 / 65; US$50 → 1,630 / 543 / 163; US$500 → 16,300 / 5,433 / 1,630. All correct.

**Figures:**
- Figure 1 numbers match paper Fig. 4 and Table B2: "about 2.5 of 7" (2.6 and 2.5), "5.6 to 7 of 7", 61–65% and 94–99%.
- Figure 2 grades match the Section 3 text exactly: 3.1 moderate; 3.2 moderate; 3.3 strong with a moderate marker for size; 3.4 limited; 3.5 strong; 3.6 limited; 3.7 limited. Every caveat matches its Assessment (subject to the changes proposed in M3 and M4).

**Cross-references:**
- These all resolve correctly: Section 3.5 (Table 4), Section 3.7 (Section 8), Section 4 (Section 5), Section 7 (Sections 1 and 2), Figure 1(b), Tables 1–4, Eq. (1).
- Grading fairness elsewhere: claims 3.1, 3.3 (strong for direction, moderate for size) and 3.5 (strong) are defensible as graded. The review correctly credits the paper's order control, other-provider estimates, the hosted-environment caveat in its Limitations, and the authors' stipulation that peer-preference training must be anchored to verified outcomes.

**Blocked verification:** WebFetch approval was unavailable for arxiv.org/abs/2604.07821, arxiv.org/abs/2404.13076 and doi.org/10.1163/9789004368811_003. These three were confirmed through search results and the PMLR and NeurIPS proceedings pages instead.
