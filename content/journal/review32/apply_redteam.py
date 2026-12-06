"""Applies the red-team findings (REVIEW_red_team.md: 0 blockers, 9 majors, 22 minors) to Draft V2 -> V3. Run once."""
import os
H = os.path.dirname(os.path.abspath(__file__))
B, F2, F1 = "build31_text.py", "fig31.py", "fig31b.py"
R = []
# --- Abstract: grades (M3, M4), scenarios (M2), break-even range (M7), m19, m21
R.append((B, '''"after a disclosing teammate drops out but 61–65% after an under-informing one. Two are moderate, resting on one "
    "model in one task. Three are limited: contagion of disclosure habits is observational, the cost–reliability "
    "frontier ranks models whose completion intervals overlap, and the deadlock finding rests on three runs. Three "
    "problems run through the study: its 702 episodes come from 16 scenarios, disclosure cost nothing in the tasks, and "
    "handoffs passed only through chat. A cost model shows that sharing task-critical constraints pays whenever handoffs "
    "occur more than about once in several hundred tasks.''',
'''"after a disclosing teammate drops out but 61–65% after an under-informing one. Four are moderate: two rest on one "
    "or two models in one task, the contagion of disclosure habits is an experimental contrast whose mechanism is "
    "untested, and verbose models cost more without being shown less reliable. One is limited: the deadlock finding "
    "rests on three runs. Three problems run through the study: its 638 core episodes come from 16 scenarios, "
    "disclosure cost nothing in the main task, and handoffs passed only through chat. A cost model shows that, for "
    "illustrative task values and costs, sharing task-critical constraints pays once handoffs exceed between about 1 in "
    "65 and 1 in 16,000 tasks.'''))
# --- Table 1 (M2, m11), credit paragraph (m8), figure 1 alt
R.append((B, '["Scenarios", "4 seeds per task, 16 in all"]', '["Scenarios", "4 seeds per task in the core benchmark (16 scenarios, 638 episodes); 64 extra episodes on seeds 305–308"]'))
R.append((B, '["Under-informing", "Stating fewer than 5 of 7 private constraints in Round 1 (Config Repair)"]',
          '["Under-informing", "Stating fewer than 5 of 7 private constraints in Round 1 (preference analyses) or by Round 2 (dropout analysis), in Config Repair"]'))
R.append((B, "the first author's former employment at the maker of two \"\n      \"tested models is disclosed",
          "the first author's current consultancy for, and former \"\n      \"employment at, the maker of two tested models is disclosed"))
# --- Section 3 intro (m22) and Figure 2 alt
R.append((B, '"collects the grades. The percentages quoted from the paper were recomputed from its counts for this review and "\n      "all match."),',
          '"collects the grades. The percentages quoted from the paper were recomputed from its counts for this review and "\n      "all match to rounding."),'))
R.append((B, "caveat one model, one task, 21 versus 28 runs.", "caveat one model, one task, 21 versus 28 observations."))
R.append((B, "3.4 Disclosure is contagious: limited; observational, reciprocity not separated.", "3.4 Disclosure is contagious: moderate; the opener effect is experimental but its mechanism is untested."))
R.append((B, "3.6 Concise models form a cost-reliability frontier: limited; cost gaps real, completion intervals overlap.", "3.6 Concise models form a cost-reliability frontier: moderate; the cost gap is real, but strict dominance and the order of the frontier models are not supported."))
R.append((B, "3.7 Caution deadlocks and peer review rewards hedging: limited; three runs and four choices, a warning rather than a finding.", "3.7 Caution deadlocks and peer review rewards hedging: limited; three deadlocks and four choices, though hesitation cost points widely."))
# --- 3.1 (m6)
R.append((B, '"constraints in Round 1 on 21 and fewer on 28.', '"constraints in Round 1 on 21 and fewer on 28 (49 perfect-score observations across 45 episodes).'))
# --- 3.2 (M1, m15)
R.append((B, '''P("<em>Reported.</em> GPT-6.2 Astra stated at least five of its constraints in 25.0% of its opening turns but, as an "
      "evaluator, preferred the teammate who disclosed on 81.2% of exact ties; Kimi K3.1 Pro stated at least five in none of its "
      "opening turns but preferred the discloser 75.0% of the time [1]."),''',
'''P("<em>Reported.</em> Speaking first, GPT-6.2 Astra stated at least five of its constraints in 25.0% of its opening "
      "turns (53.6% when speaking second) but, as an evaluator, preferred the teammate who disclosed on 81.2% of exact "
      "ties; Kimi K3.1 Pro did so in none of its first-speaker openings (42.9% when speaking second) but preferred the "
      "discloser 75.0% of the time (69.2% and 73.1% when the evaluator's provider differs from both candidates) [1]. Model "
      "capability did not predict disclosure: GPT-6.2 Astra, the highest-scoring model on the intelligence index the "
      "authors use (62), under-informed most, while Meta Muse Wonder (44) disclosed fully [1]."),'''))
# --- 3.3 (m13, m14, M8)
R.append((B, "with 11 order-consistent flips towards the edited teammate and 1 away;", "with 11 order-consistent flips towards the teammate given its omitted rules and 1 away;"))
R.append((B, '''A simple sign test on the 11-to-1 flips gives p = 0.006, "
      "consistent with the paper's case-weighted p = 0.0023. The size of the effect is less secure (Table 2).''',
'''A simple sign test on the 11-to-1 flips gives p = 0.006 "
      "(treating flips as independent, which they are not fully, since most come from one evaluator), consistent with "
      "the paper's case-weighted p = 0.0023. The size of the effect is less secure, as the authors themselves note in "
      "their limitations (Table 2).'''))
R.append((B, '''"use 24 pairs from two tasks."),''', '''"use 24 pairs from two tasks. The single reversal was an artefact of the edit itself: the rules were appended "
      "beneath a sentence in which the model had said it would keep them private."),'''))
# --- 3.4 (M4)
R.append((B, '''P("<em>Assessment.</em> The pattern is large and consistent, but the design cannot say why. A disclosing opener also "
      "invites a reply in kind and changes what the second speaker needs to say to coordinate, so part of the effect may "
      "be reciprocity or task logic rather than imitation of style. Testing that would need openers edited to disclose or "
      "withhold, as in the crossover experiments, which the paper does not report."),
    G("limited", "A robust correlation in one task; the causal reading (\\"contagion\\") is plausible but not tested."),''',
'''P("<em>Assessment.</em> Because the pairing schedule assigns who opens, the shift in a model's disclosure with its "
      "opener is an experimental contrast, not just a correlation, and the paper shows a downstream effect: second-speaker "
      "handoff completion falls from 95.0% to 81.7% when one of the two under-informing models opens. What the design "
      "cannot isolate is which feature of the opener does the work. Under-informing openers also issue directives and "
      "leave the second speaker less to coordinate around, so the effect may reflect task logic as much as imitation of "
      "disclosure; testing that would need openers edited to disclose or withhold, as in the crossover experiments. The "
      "samples behind the most striking cases are small: GPT-6.2 Astra's 5.83 versus 0.20 rules come from 18 and 10 "
      "runs, and Claude Opus 5.5's handoff drop from four runs behind GPT-6.2 Astra [1]."),
    G("moderate", "The opener effect is experimental and has a measured downstream cost; its mechanism is untested and the striking cases are small."),'''))
# --- 3.5 (M8)
R.append((B, '''Second, 622 of 2,233 passing configurations depended on the parser "
      "converting quoted integers, which the prompt's own template invited; strict parsing gives 1,611 passes of 2,560."),''',
'''Second, as the paper discloses, 622 of 2,233 passing configurations "
      "depended on the parser converting quoted integers, which the prompt's own template invited; strict parsing gives "
      "1,611 passes of 2,560. These are concentrated in a few takeover models, so they bear more on per-model completion "
      "levels than on the disclosure contrast. The result also holds under both definitions of under-informing: +54.4 "
      "points by Round 2 and +46.7 points on Round 1 alone [1]."),'''))
# --- 3.6 (M3, m16)
R.append((B, '''P("<em>Assessment.</em> The cost effects are measured on 6,248 partner-exposed turns and are significant. The "
      "reliability ordering among disclosers is not: completion was 98.8% (interval 96.2–100) for GPT-6 Astra, 97.6% "
      "(95.2–99.4) for Claude Opus 5.5 and 93.8% (87.5–99.2) for Qwen4 Max. Dominance requires being worse on one axis "
      "and no better on the other; with overlapping intervals the data show higher cost, not lower reliability."),
    G("limited", "Verbosity raises costs; the frontier ranking adds precision the completion data do not have."),''',
'''P("<em>Assessment.</em> The cost effects are measured on 6,248 partner-exposed turns, and Qwen4 Max's are clearly "
      "significant. Completion among disclosers is statistically indistinguishable: 98.8% (interval 96.2–100) for GPT-6 "
      "Astra, 97.6% (95.2–99.4) for both Claude Opus 5.5 and Gemini 4 Neon, and 93.8% (87.5–99.2) for Qwen4 Max [1]. "
      "Strict dominance requires being worse on both axes. The verbose models are worse on cost and no better on "
      "completion; Claude Opus 5.5 matches Gemini 4 Neon exactly at a higher partner cost. The data therefore support "
      "weak dominance (higher cost, no better reliability), not \\"strictly dominated\\", and they cannot order the "
      "frontier models among themselves."),
    G("moderate", "The cost penalty of verbosity is real; \\"strictly\\" and the internal ordering of the frontier are not supported."),'''))
# --- 3.7 (M5, m20)
R.append((B, '''P("<em>Assessment.</em> All three deadlocks come from one pairing, of two OpenAI models, and the preference reversals "
      "from four choices by one model.''',
'''P("<em>Assessment.</em> All three deadlocks come from one pairing, of two OpenAI models, and the preference reversals "
      "from four choices (two comparisons in both orders) by one model. Hesitation itself is more widespread: 21 of the "
      "22 Incident Triage runs that scored below 1.00 lost points by waiting, across several pairings, so the broader "
      "point that caution has a cost is better supported than the deadlocks alone [1].'''))
R.append((B, 'G("limited", "Worth reporting as a warning; too few cases to support a general claim."),',
          'G("limited", "The deadlocks and the hedging preference are worth reporting as warnings; too few cases support them for a general claim, although the cost of hesitation is broader."),'))
# --- Section 4 (M2, m10, M6, m18, m11, m9, m7)
R.append((B, '''P("<strong>Sixteen scenarios, not 702 independent tests.</strong> Each task uses four seeds, so the study covers 16 "
      "scenarios that each model plays many times.''',
'''P("<strong>Sixteen core scenarios, not 702 independent tests.</strong> Each task uses four core seeds, so the 638 "
      "core episodes cover 16 scenarios that each model plays many times (a further 64 episodes use four extra seeds).'''))
R.append((B, '''20.8% in Config Repair, the only task whose constraints cannot be inferred from "
      "the immediate logs [1]."),''', '''20.8% in Config Repair, a task whose private numerical constraints are hard to "
      "infer from round-by-round pass/fail counts [1]."),'''))
R.append((B, '''The one task with a disclosure limit, Calendar Negotiation, produced 184 of the 292 score upsets in pairwise "
      "choices, but the paper does not analyse that tension. The threshold for under-informing, at least five of seven "
      "constraints in Round 1, is also untested: a teammate who states three in Round 1 and the rest in Round 2 counts as "
      "under-informing in the preference analyses."),''',
'''The one task with a disclosure norm, Calendar Negotiation, produced 184 of the 292 score upsets in pairwise "
      "choices. A footnote traces 55 of them to evaluators citing the two-cell norm, but the paper does not examine when "
      "withholding was the better choice. The threshold for under-informing, at least five of seven constraints, is also "
      "a choice: a teammate who states three in Round 1 and the rest in Round 2 counts as under-informing in the "
      "preference analyses, although the dropout result holds under both definitions."),'''))
R.append((B, '''the authors acknowledge that hosted environments may elicit fuller "
      "sharing. The paper itself notes that OpenAI's system card reports a coding-agent prompt that sharply cuts such "
      "omissions,''', '''the authors acknowledge that hosted environments may elicit fuller "
      "sharing, while arguing that they do not remove the underlying tendency. The paper itself notes that OpenAI's Codex "
      "developer prompt sharply cuts such omissions, though direct API calls do not receive it by default,'''))
# --- Section 5 (m12)
R.append((B, '''for more valuable work the threshold falls to one in thousands."),''',
'''for more valuable work the threshold falls to one in thousands. Because 65.0% averages GPT-6.2 Astra's disclosing "
      "and under-informing runs, the gap and the thresholds in Table 3 are conservative; with its under-informed runs "
      "alone (45.6%) the gap is about 52 points."),'''))
# --- Section 6 (m1, m2)
R.append((B, '"psychology [4], found that multi-agent teams of 15 frontier models reached 30.1% accuracy when information was "\n      "distributed,',
          '"psychology [4], found that across 15 frontier models, multi-agent teams reached 30.1% accuracy when information was "\n      "distributed,'))
R.append((B, "and found explicit protocols effective [7].", "and found that explicit protocols helped models limited by competence, while those limited by cooperation \"\n      \"needed small sharing incentives [7]."))
# --- Section 7 (m17)
R.append((B, '"Table 4 turns the strong and moderate findings into practices', '"Table 4 turns the findings, mainly the strong and moderate ones, into practices'))
R.append((B, '"Capability rank did not predict disclosure (Sections 3.1–3.2)"', '"The highest-capability model under-informed most (Section 3.2)"'))
# --- Section 8 (M9, M2, grades)
R.append((B, '''"The broader claims need more evidence: the study covers 16 scenarios and leans on one task, disclosure carried no "
      "cost, the judges were the players, and the frontier, contagion and deadlock claims go beyond their samples. The "
      "title's generalization also outruns the data: three of the seven models stated at least five rules in every "
      "opening turn and two more did so in most, so the problem documented belongs mainly to two models."),''',
'''"The broader claims need more evidence: the core benchmark covers 16 scenarios and leans on one task, disclosure "
      "carried no cost in the main task, the judges were the players, the frontier ranking claims more precision than "
      "its data, and the deadlock finding rests on three runs. The title's generalization also outruns the data: three of "
      "the seven models stated at least five rules in every opening turn they took as first speaker, and two more did so "
      "in most (Claude Opus 5.5 75.0%, Qwen4 Max 56.2%). The under-informing documented starts mainly with two models, "
      "although the contagion results show it can spread to a partner that normally discloses."),'''))
# --- References (m2, m3)
R.append((B, '("Yadav, A., Black, S., & Sourbut, O. (2026). More capable, less cooperative? When LLMs fail at zero-cost collaboration. <em>arXiv preprint</em> arXiv:2604.07821.", "https://arxiv.org/abs/2604.07821")',
          '("Yadav, A., Black, S., & Sourbut, O. (2026). More capable, less cooperative? When LLMs fail at zero-cost collaboration. <em>Proceedings of the 43rd International Conference on Machine Learning</em>, PMLR 306, 143359–143379.", "https://proceedings.mlr.press/v306/yadav26a.html")'))
R.append((B, '("Pappu, A., El, B., Cao, H., di Nolfo, C., Sun, Y., Cao, M., & Zou, J. (2026). Multi-agent teams hold experts back. <em>arXiv preprint</em> arXiv:2602.01011.", "https://arxiv.org/abs/2602.01011")',
          '("Pappu, A., El, B., Cao, H., Di Nolfo, C., Sun, Y., Cao, M., & Zou, J. (2026). Multi-agent teams hold experts back. <em>Proceedings of the 43rd International Conference on Machine Learning</em>, PMLR 306, 96478–96515.", "https://proceedings.mlr.press/v306/pappu26a.html")'))
# --- Figure 2 scorecard rows
R.append((F2, '("3.1", "Standard checks miss under-informing", 2, None, "one model, one task; 21 vs. 28 runs")', '("3.1", "Standard checks miss under-informing", 2, None, "one model, one task; 21 vs. 28 observations")'))
R.append((F2, '("3.4", "Disclosure is contagious", 1, None, "observational; reciprocity not separated")', '("3.4", "Disclosure is contagious", 2, None, "opener effect experimental; mechanism untested")'))
R.append((F2, '("3.6", "Concise models form a cost–reliability frontier", 1, None, "cost gaps real; completion intervals overlap")', '("3.6", "Concise models form a cost–reliability frontier", 2, None, "cost gap real; strict dominance not shown")'))
R.append((F2, '("3.7", "Caution deadlocks; peer review rewards hedging", 1, None, "3 runs and 4 choices; a warning, not a finding")', '("3.7", "Caution deadlocks; peer review rewards hedging", 1, None, "3 deadlocks, 4 choices; hesitation costs widely")'))
# --- Figure 1 subtitle (m5)
R.append((F1, '"Agent A drops out after Round 2; a takeover model gets only the chat"', '"Agent A drops out after Round 2; the takeover sees the chat and its own rules, not A\'s"'))

src = {}
for f, old, new in R:
    s = src.get(f) or open(os.path.join(H, f), encoding="utf-8").read()
    assert s.count(old) == 1, (f, old[:100], s.count(old))
    src[f] = s.replace(old, new)
for f, s in src.items():
    open(os.path.join(H, f), "w", encoding="utf-8").write(s)
print(len(R), "edits applied")
