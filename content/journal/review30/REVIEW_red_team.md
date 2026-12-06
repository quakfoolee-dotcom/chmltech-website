# Red-team review: "Can AI Be as Creative as Humans? A Review and Critique of Relative and Statistical Creativity"

Reviewed file: `content/journal/can-ai-be-as-creative-as-humans-a-review-and-critique-of-relative-and-statistical-creativity.json` (numbering taken from the JSON).
Source paper: Wang et al., arXiv:2401.01623v4 (PDF in uploads, 19 pp.; page numbers below are the PDF's printed page numbers).
Date of check: 2026-12-06.

## Summary verdict

**Not ready to publish. Fix 4 blockers, 7 majors and 17 minors first.** All of them can be fixed in the text; none needs the argument rebuilt.

The math holds up. All six equations match the paper or follow correctly from it. Every derived number checks: the Table 2 sample sizes (150 / 600 / 1,665 / 3,745), the 9H and 19H thresholds, 18.4 nats per token and about 3,700 nats per creation, ln|Q| ≈ 3.9 × 10^11, and δ^-2·Q ≈ 3.9 × 10^13. Claim (a) holds: the Markov step in Theorem 1 is redundant because L is binary. So does (c), Eq. (5). Eq. (4) is right in expectation.

All 21 references exist, and 20 of 21 have correct metadata. Ref 21's URL is a broken internal link, and ref 18 should be updated to its ICLR 2025 version.

The problems are elsewhere:
- **Two false statements about the paper:** the "Corrollary" typo does not appear in it, and the paper has no "Theorem 3".
- **One claim contradicted by later work:** generalization bounds are said to be "vacuous at the scale of current models", but peer-reviewed results since 2024 give non-vacuous bounds up to LLaMA2-70B.
- **Some critiques go further than the paper's math supports.** The "unknown entropy" requirement can be removed, because the proof works for any r(c) ≤ τ + H. The memorization claim ("scores best on Eq. (3)") is wrong as stated.
- **Several citing sentences are overstated:** Jiang et al.; "published since" for 2023 studies.

## Blockers

### B1. Ref 21 URL is a broken internal link
- **Article text (ref 21):** `"url": "https://www.chmltech.com/post/evaluating-ai-agents-why-public-benchmarks-mislead-and-how-to-build-your-own-evaluation"`
- **Problem:** The live post's slug is `evaluating-ai-agents-why-benchmarks-mislead-and-how-to-build-your-own-evaluation`, with no "public-":
  - its file is `content/journal/evaluating-ai-agents-why-benchmarks-mislead-and-how-to-build-your-own-evaluation.json`;
  - its built page is `post/evaluating-ai-agents-why-benchmarks-mislead-and-how-to-build-your-own-evaluation.html`;
  - 13 other links on the site use the correct slug.
  - No `post/...why-public-benchmarks...html` page and no redirect exist, so the link returns a 404.

  The title, volume and issue (105(10)) are correct.
- **Fix:** change the URL to `https://www.chmltech.com/post/evaluating-ai-agents-why-benchmarks-mislead-and-how-to-build-your-own-evaluation`, in both the JSON and `build30.py` line 352. Then rebuild the HTML.

### B2. "Vacuous at the scale of current models" is contradicted by peer-reviewed work
- **Article text, in four places:**
  - Abstract: "the training result rests on generalization bounds that are vacuous at the scale of current models"
  - §4.7: "Norm-based and information-theoretic bounds fare no better in practice"
  - §4.8 callout: "a training bound that is vacuous at current scale"
  - §8: "The training result rests on generalization bounds that are vacuous at the scale of current models"
  - The Fig. 1 alt text, "C5 known generalization bounds are vacuous at model scale", makes the same claim.
- **Problem:**
  - Lotfi et al. obtained non-vacuous generalization bounds for LLMs: "Non-Vacuous Generalization Bounds for Large Language Models", ICML 2024, PMLR 235 (https://proceedings.mlr.press/v235/lotfi24a.html, arXiv:2312.17173).
  - Lotfi, Kuang, Amos, Goldblum, Finzi & Wilson, "Unlocking Tokens as Data Points for Generalization Bounds on Larger Language Models" (NeurIPS 2024; https://arxiv.org/abs/2407.18158), report "non-vacuous generalization bounds for LLMs as large as LLaMA2-70B".
  - These are compression-based bounds on token-level loss, so the review's narrower point survives. The counting bound ln|Q| that the review computes is vacuous, and no published bound covers the creator-conditional, 1/r-weighted loss in Corollary 3. But the blanket claim is false.
  - None of refs 12–14 addresses information-theoretic bounds such as Kawaguchi et al. 2023, which is the one the paper lists. "Information-theoretic bounds fare no better" is therefore unsupported.
- **Fix:**
  - §4.7, replace the sentence beginning "Norm-based and information-theoretic bounds…" with: "Capacity- and norm-based bounds have a poor record for deep networks: deep networks fit random labels, which defeats explanations based on model-class capacity alone [12]; in a large controlled study many proposed complexity measures, including several norm-based ones, failed to predict generalization [13]; and uniform-convergence bounds can be provably vacuous in constructed overparameterized settings [14]. Compression-based PAC-Bayes bounds have recently been made non-vacuous for language models up to 70 billion parameters [new ref], but they bound token-level loss on the pretraining distribution, not the creator-conditional, entropy-weighted loss of Corollary 3."
  - Abstract, replace the quoted clause with: "the training result rests on a placeholder complexity term for which no non-vacuous bound on the paper's creativity loss exists."
  - §8, replace with: "The training result rests on a placeholder complexity term; the simplest instance the paper offers is vacuous at current model sizes, and no published bound covers the paper's creativity loss."
  - Callout: "…plus a training bound whose complexity term has not been instantiated for the paper's loss."
  - Fig. 1 alt text, C5: "C5 no non-vacuous bound exists for the paper's creativity loss".
  - Add the reference (verified, NeurIPS 2024): Lotfi, S., Kuang, Y., Amos, B., Goldblum, M., Finzi, M., & Wilson, A. G. (2024). Unlocking tokens as data points for generalization bounds on larger language models. *Advances in Neural Information Processing Systems, 37*. https://arxiv.org/abs/2407.18158. It must be inserted at its first-citation position in §4.7, which renumbers refs 15 onward.

### B3. The "Corrollary" typo does not exist in v4
- **Article text (§4.8, bullet 3):** "there are typographical errors (\"Corrollary\", \"metirc\")"
- **Problem:** The full v4 text extracted from the PDF contains "Corollary" 11 times, "corollary" once, "corollaries" twice, and no "Corrollary". "metirc" is real (p. 8, "let's define the following metirc E3"). The review states a typo in the paper that is not there.
- **Fix:** "there are typographical errors (for example \"metirc\" for \"metric\" on p. 8, and \"is δ-creativity\" where \"is δ-creative\" is meant)". This also folds in minor m5.

### B4. The paper has no "Theorem 3"
- **Article text (§4.3):** "Theorems 2 and 3 replace a judgment (could an evaluator tell these apart?) with a quantity (is the KL divergence below τ?)."
- **Problem:** The paper has Theorems 1–2, Corollaries 1–3 and Assumptions 1–2 (pp. 5–9). The likelihood/KL results are Theorem 2, Corollary 2 and Corollary 3; the last two use Assumption 2, not Assumption 1. Possibly a pre-renumbering leftover.
- **Fix:** "Theorem 2 and Corollaries 2 and 3 replace a judgment (could an evaluator tell these apart?) with a quantity (is the KL divergence below τ?). All of the connection between likelihood and creativity sits in Assumption 1 and its prompt-conditioned form, Assumption 2, and the paper neither defines…"

## Major

### M1. "Requires the unknown entropy" overstates the paper's dependence on H; the authors' obvious rebuttal is missing
- **Article text:**
  - Abstract: "and it requires that entropy, which the paper itself calls unknown."
  - §4.5: "Computing E1 requires both that entropy for every sampled creator and the threshold τ."
  - §8: "and requires that entropy, which is unknown."
  - Table 1, Theorem 2 row: "known entropy H"
  - Table 5: "Weighted by unknown entropy"
- **Problem:**
  - In the proof of Theorem 2 (Appendix A.2, pp. 16–17), the hinge bound holds "for any r(c) > 0". The first term vanishes whenever A ≤ 0, that is, whenever r(c) ≤ τ + H[p(·|c)].
  - The paper picks the largest admissible r(c), τ + H, but any smaller weight is also valid. Since H ≥ 0 for a pmf, the choice r(c) = τ is always valid, and so is any known lower bound on H.
  - With r(c) = τ, E1 becomes (1/τ) times the plain held-out negative log-likelihood, and no entropy is needed. Only τ remains unknown.
  - The authors would make exactly this reply. Including it makes the critique stronger, not weaker. With r = τ, a perfect model scores E[H]/τ in expectation, so passing needs τ > H/δ (10H at δ = 0.10 instead of 9H). The floor critique in §4.4 survives, and in a slightly worse form.
  - Note too that "which the paper itself calls unknown" applies to the distribution p(·|c), not explicitly to its entropy (p. 6: "authentic (yet unknown) distribution of creations").
- **Fix:**
  - Abstract: "…unless τ is more than nine times the creator's own entropy for δ = 0.10; the weighting the paper uses needs that entropy, the creator's distribution being, in the paper's words, unknown, and the entropy-free variant that the proof also allows only raises the floor."
  - §4.5, after "…and the threshold τ.", add: "The proof would also accept any smaller weight, for example r(c) = τ, which needs no entropy; but then a perfect model scores H/τ in expectation and the threshold must exceed H/δ, ten times the creator's entropy at δ = 0.10. Removing the entropy therefore trades one unknown for a higher floor, and τ is unknown either way."
  - Table 1: change "known entropy H" to "an entropy term H (or a lower bound on it)".
  - §8: "…and as specified requires that entropy, or else a still larger threshold."

### M2. The memorization critique is wrong as stated, and it ignores the hypothetical-creator design
- **Article text:**
  - §4.6: "A model that reproduces a creator's known works, given only that creator's name and background, is perfectly indistinguishable from that creator and scores best on Eq. (3)."
  - Abstract: "The framework has no novelty term, so memorized or interpolated work passes"
- **Problem:**
  - Eq. (3) is evaluated on works x_i ~ p(·|c_i) (p. 6). A model that puts its mass on a creator's known works has a large KL divergence to p(·|c) whenever the creator could have produced other works. It then scores badly on any work outside the memorized set, so it does not "score best". It scores best only if the evaluation works are themselves memorized, which is test contamination: the independence point the review makes in §4.2.
  - Definition 1 is stated for "a plausible, yet non-existent human creator" (p. 5), and I[c] "purposely omits" the creator's works and may be synthetic (p. 4). Copying cannot reproduce works that a non-existent creator never made. The authors would raise this immediately.
  - The valid point is narrower: the statistical proxies (E0, E1), which are computed on real creators, cannot detect copying or close pastiche, and nothing in the framework rewards novelty.
- **Fix:**
  - §4.6, replace the sentence with: "Definition 1 avoids the most direct form of copying by using non-existent creators, but the tests that make it usable do not: E0 and E1 are computed on real creators, and a model that has memorized the evaluation works, or can retrieve them from a famous creator's name, scores well on both without creating anything. Close pastiche of existing creators also passes, because nothing in the metric rewards distance from known work."
  - Abstract: "The framework has no novelty term, so on its practical tests memorized evaluation works and close pastiche pass".

### M3. arXiv revision count is wrong
- **Article text (§1):** "The paper was posted to arXiv in January 2024 and revised four times that month; this review is based on version 4."
- **Problem:** arXiv submission history (https://arxiv.org/abs/2401.01623v4): v1 on 3 Jan 2024, v2 on 5 Jan, v3 on 12 Jan, v4 on 25 Jan. Four versions means three revisions. No v5 exists (https://arxiv.org/abs/2401.01623v5 returns 404).
- **Fix:** "The paper was posted to arXiv on 3 January 2024 and revised three times that month; this review is based on version 4 (25 January 2024), the latest."

### M4. "Published since / after the paper" includes studies that predate it, and contradicts §4.8
- **Article text:**
  - §5: "Studies published since, which use human judges rather than a likelihood proxy, give a mixed picture"
  - Table 4 caption: "Empirical studies published after the paper, read through the relative framing."
- **Problem:**
  - Koivisto & Grassini was published 14 Sep 2023 (Crossref), before arXiv v1 on 3 Jan 2024. §4.8 itself uses [15] as evidence of literature "already appearing" before the paper.
  - Chakrabarty et al. (arXiv:2309.14556, Sep 2023) and Kirk et al. (arXiv:2310.06452, Oct 2023) were also public before the paper.
- **Fix:**
  - §5: "Studies that test AI creativity against human judges, most of them published shortly before or after the paper, give a mixed picture…"
  - Table 4 caption: "Empirical studies of AI creativity from 2023–2024, read through the relative framing."

### M5. Jiang et al. [13] is overstated
- **Article text (§4.7):** "a large study found most proposed complexity measures fail to predict generalization [13]"
- **Problem:** The abstract (https://arxiv.org/abs/1912.02178) reports "surprising failures of some measures as well as promising measures for further research". The paper finds several norm-based measures poorly or negatively correlated and sharpness/PAC-Bayes measures the most predictive. It does not say "most fail".
- **Fix:** "in a large controlled study of more than 40 complexity measures, many, including several norm-based ones, failed to predict generalization, while sharpness-based measures were the most promising [13]". This wording is already in the B2 replacement.

### M6. The practitioner advice presents an unsupported empirical claim as the paper's finding
- **Article text (§7, bullet 3):** "Its one actionable training finding translates directly into practice: output fits better when the model receives the brief, the audience, the constraints and the history behind a piece"
- **Problem:** The paper's recommendation (Remark 7, p. 10; Section 5) is about training data: preserving the generative conditions in the training loss. It contains no experiment, and it says nothing about prompting at inference time. "Translates directly" and "output fits better" are stated as fact with no citation.
- **Fix:** "<strong>Give context, in the spirit of the paper's recommendation.</strong> The paper's advice concerns training data, but its logic suggests a practical analogue: give the model the brief, the audience, the constraints and the history behind a piece, not only a request for \"something creative\", and test whether that improves fit in your own blind comparisons."

### M7. The entropy magnitude behind "thousands of nats" is uncited
- **Article text (§4.4):** "Entropy here is that of an entire creation, which for a poem or a short story runs to hundreds or thousands of nats. Theorem 2 can therefore only ever certify a model against an evaluator who cannot distinguish distributions that differ by thousands of nats"
- **Problem:** This number carries the "very weak evaluator" conclusion, but it is given without source or derivation. It is plausible: about 1–3 nats per token times 10^2–10^3 tokens. But it is the conditional entropy given the creator's full record, which could be lower. SPEC requires every numerical claim to be cited or derived.
- **Fix:** "Entropy here is that of an entire creation. At an assumed one to three nats per token, a rough range consistent with the per-token losses of current language models on human text, a creation of a few hundred tokens carries hundreds of nats or more, so Theorem 2 can only certify a model against an evaluator who cannot distinguish distributions that differ by roughly ten times that." Alternatively, cite a source for per-token entropy of human text.

## Minor

**m1. Chakrabarty et al. [17] wording**
- Article (§5): "and no model's judgments agreed with the experts'"
- Source abstract (arXiv:2309.14556): "none of the LLMs positively correlate with the expert assessments".
- Fix: "and when used as automatic judges, none of the models' assessments correlated positively with the experts' [17]".

**m2. Lovelace test is stated backwards**
- Article (§4.1): "the Lovelace test, which asks whether the system's designers can explain how it produced its output [6]"
- The test is passed when the designer H "cannot account for how A produced o" (abstract, https://link.springer.com/article/10.1023/A:1011206622741). The authors also argue that the Turing test "cultivates tricksters", not literally that it "cannot test creativity".
- Fix: "Bringsjord, Bello and Ferrucci argued that the imitation game rewards trickery rather than origination, and proposed instead the Lovelace test, which a system passes only if its designers cannot explain how it produced its output [6]."

**m3. Table 1 attributions**
- Row "Theorem 2, Corollary 2" lists "Assumption 1", but Corollary 2 uses Assumption 2 (p. 8). Fix: "Assumption 1 (Assumption 2 for Corollary 2)".
- Row "Assumption 1" says "Not justified or measured". The paper gives an intuitive motivation (p. 6: "Intuitively, the evaluator L is unable to discern … if the KL divergence … remains minimal"). Fix: "Motivated by intuition only; not measured".

**m4. Corollary 3 description drops the 2δ^-1 factor**
- Article (§2.4): "bounds the creativity loss of a trained model by its training-set score plus a generalization term √(Q(δ/2)/(δ²n))"
- Eq. (6) of the paper (p. 9) is L < 2δ^-1·E[q_S] + O(√(δ^-2 Q(δ/2)/n)).
- Fix: "by 2/δ times its training-set score plus a generalization term of order √(Q(δ/2)/(δ²n))".

**m5. "δ appears as an adjective" has the problem reversed**
- The paper uses the noun "δ-creativity" where the adjective "δ-creative" is needed, for example "M is δ-creativity" (pp. 5, 7, 8).
- Fix: covered by the B3 replacement, or write: "the noun \"δ-creativity\" is used where the adjective \"δ-creative\" is meant".

**m6. Kirk et al. [20] description**
- §5: "preference fine-tuning, which most deployed models receive, improves generalization while reducing output diversity"
- Table 4: "Same base model before and after preference tuning"
- Problem: Kirk et al. compare RLHF with SFT policies built from two base models. They find that "RLHF generalises better than SFT to new inputs" but "significantly reduces output diversity compared to SFT". "Most deployed models" is not in the source (it says "some of the most widely deployed").
- Fix, §5: "And fine-tuning with reinforcement learning from human feedback, used in several of the most widely deployed models, generalizes better than supervised fine-tuning but significantly reduces output diversity [20]."
- Fix, Table 4: "SFT and RLHF policies from the same base models".

**m7. Ref 18 venue**
- The study was published at ICLR 2025 (https://iclr.cc/virtual/2025/poster/29961).
- Fix: "Si, C., Yang, D., & Hashimoto, T. (2025). Can LLMs generate novel research ideas? A large-scale human study with 100+ NLP researchers. *International Conference on Learning Representations (ICLR)*." Keep the arXiv URL. Update the Table 4 entry to "Si et al. 2025".

**m8. Independence condition: the authors' reply is not acknowledged**
- Article (§4.2): "The bound has a condition the paper does not state at Theorem 1: the sampled creators must be independent of the model."
- Theorem 1 treats q as fixed, with creators drawn i.i.d. from D_C (p. 5). The paper handles a model that depends on its training sample separately, through Corollary 3.
- Fix: "Theorem 1 treats the model as fixed, which implicitly requires that the sampled creators be independent of it (the paper treats training-sample dependence separately, in Corollary 3). If the evaluation creators, or text describing them and their works, were in the training data, Hoeffding's inequality does not apply and the bound fails."

**m9. §2.3 says the weights are the entropy itself**
- Article: "weighted by each creator's entropy". The weight is 1/(τ + H).
- Fix: "with each creator's term divided by τ plus that creator's entropy".

**m10. §4.5 sentence on M does not follow**
- Article: "the bound is about 18 nats per token, or about 3,700 nats per creation, so n scales with the square of M/r_min…"
- The scaling comes from Eq. (6), not from the M estimate. Also, with τ > 9H, r_min is at least about 10H_min, so M/r_min can be of order 1, and the sample size is not then the binding problem.
- Fix: "…the bound is about 18 nats per token, or about 3,700 nats per creation. By Eq. (6), n scales with the square of M/r_min, a ratio that cannot be evaluated without τ and the creators' entropies, which are the unknowns above."

**m11. Related-work criticism ignores the paper's introduction**
- Article (§4.8, bullet 4): the paper does "not [survey] the empirical creativity literature".
- The paper does cite Terwiesch & Ulrich (2023), MBA students versus ChatGPT, and Franceschelli & Musolesi (2023) in its introduction (pp. 1–2).
- Fix: "The related-work section surveys style transfer and controllable generation; apart from two citations in the introduction, it does not engage the empirical creativity literature that was already appearing, such as divergent-thinking comparisons of humans and chatbots [15]."

**m12. Abstract precision**
- "unless τ is at least nine times the creator's own entropy" should be "more than nine times… (in expectation)", because the condition is strict and Eq. (4) is an expectation.
- See M1 for the "which the paper itself calls unknown" fix.

**m13. Fig. 1 alt text gives 600 without its condition**
- Alt text: "C2 … needing 600 rated creators at delta 0.10". The 600 holds only when E0 = 0.05 (Table 2).
- Fix: "C2 Theorem 1 is a held-out test bound, needing for example 600 rated creators at delta 0.10 if the observed error is 0.05". Also update C4 per M1 and C5 per B2.

**m14. Missing counter-argument in §4.1**
- The authors could reply that creators who broke with their period are themselves draws from D_C. A conditional model that matches p(·|c) for such a creator would match their tendency to break norms.
- Suggest adding after "…scores as outliers.": "The authors could reply that such creators are themselves draws from 𝒟<sub>C</sub>, so a model that matched their conditional distributions would reproduce their departures too; but a test sample of a few hundred creators will contain few of them, and the pass rate in Definition 1 is dominated by typical creators."

**m15. Nagarajan & Kolter [14] scope**
- "can be provably vacuous for overparameterized networks" should be "can be provably vacuous in constructed overparameterized settings, even when the implicit bias of gradient descent is taken into account". This is covered by the B2 replacement.

**m16. Ref 17 metadata**
- Add the page range from Crossref: "…*Proceedings of the CHI Conference on Human Factors in Computing Systems*, 1–34."

**m17. "No peer-reviewed version was found" is accurate, but give its basis**
- I checked DBLP and OpenReview (which list only the CoRR 2024 record), OpenAlex (arXiv only), the project page and web search. No ICML, NeurIPS, ICLR or TMLR version was found as of 2026-12-06.
- Fix: "As of December 2026, no peer-reviewed version is listed in DBLP, OpenReview or OpenAlex."

## Checks that passed (no change needed)

**Math**
- **(a)** For binary L, Pr[L = 1] = E[L]. Markov's inequality with a = 1 is a tautology. The paper's Markov line (p. 16) adds nothing, so the claim is correct.
- **(b)** E[E1] = E_c[(H + KL)/(τ + H)]: cross-entropy equals H plus KL, and this holds for the ω-window factorization too, since that is still a normalized pmf. The inequality ≥ E_c[H/(τ + H)] is correct. So are the thresholds: τ > H(1 − δ)/δ gives 9H at δ = 0.10 and 19H at δ = 0.05. Table 3 is consistent.
- **(c)** Eq. (5) is correct, since L = 1 implies KL ≥ τ under Assumption 1, and then Markov applies. I also checked that, per creator, (H + KL)/(τ + H) ≥ KL/τ exactly when τ ≥ KL. So Eq. (5) is at least as tight wherever the bound is below 1. The claim that the hinge causes the floor holds.
- **(d)** Table 2: 149.79 → 150, 599.15 → 600, 1664.30 → 1665, 3744.67 → 3745. All correct.
- **(e)** ln(10^8) = 18.42 nats per token, and × 200 = 3,684 ≈ 3,700. Correct.
- **(f)** 70 × 10^9 × 8 × ln 2 = 3.88 × 10^11 nats. × 100 = 3.9 × 10^13 ≈ 4 × 10^13. Q(δ/2) adds only ln 20. Correct.
- Eq. (1), (2), (3) and (6) match Definition 1, Theorem 1, Eq. (2) and Theorem 2 of the paper (pp. 5–7).

**Paper statements**
- The abstract quote is a faithful paraphrase (p. 1).
- 11 authors, and the affiliations listed are correct (p. 1).
- Turing is cited as "(2009) … Springer" (p. 15).
- "authentic (yet unknown) distribution" (p. 6).
- Remark 4 (p. 7) and Appendix B.2 smoothing (p. 19) are described correctly.
- The Limitations section (p. 11) is described accurately.
- The thought experiment (p. 2) is described accurately.
- "Without marginalizing out the generative conditions" (pp. 1, 9) is quoted correctly.
- Corollary 3 merges the confidence over S and over z̄ under one δ, and E[q_S] and Ẽ[q_S] in Eq. (6) are undefined (p. 9). Both observations are correct.

## Reference-by-reference table

| Ref | Exists | Metadata correct | Citing claim supported | Note |
|---|---|---|---|---|
| 1 Runco & Jaeger 2012 | Y | Y | Y | Crossref: CRJ 24(1) 92–96. "Original and effective" is the standard definition. |
| 2 Boden 1998 | Y | Y | Y | AI 103(1–2) 347–356. "Novel, surprising, and valuable"; combinational, exploratory, transformational. Grouping combinational with "within an existing space" is loose but acceptable. |
| 3 Wang et al. 2024 | Y | Y | Mostly | v4 metadata correct. See B3, B4, M1, M2, M3 and m3–m5, m8, m11 for claims about it. |
| 4 Turing 1950 | Y | Y | Y | Mind 59(236) 433–460. |
| 5 Amabile 1982 | Y | Y | Y | JPSP 43(5) 997–1013. Consensual definition correctly described. |
| 6 Bringsjord et al. 2001 | Y | Y | Partly | M&M 11(1) 3–27. Lovelace test is stated backwards (m2). |
| 7 Hoeffding 1963 | Y | Y | Y | JASA 58(301) 13–30. |
| 8 Theis et al. 2016 | Y | Y | Y | Log-likelihood and sample quality are "largely independent… when the data is high-dimensional". |
| 9 Somepalli et al. 2023 | Y | Y | Y | CVPR 2023, 6048–6058. Replication found; the paper does cite it (p. 2). |
| 10 Carlini et al. 2021 | Y | Y | Y | USENIX Security 2021; authors correct. |
| 11 Sajjadi et al. 2018 | Y | Y | Y | NeurIPS 2018. Precision and recall described correctly. |
| 12 Zhang et al. 2017 | Y | Y | Partly | Random labels defeat model-family capacity and regularization explanations. Does not address information-theoretic bounds (B2). |
| 13 Jiang et al. 2020 | Y | Y | N (overstated) | "Failures of some measures"; not "most" (M5). |
| 14 Nagarajan & Kolter 2019 | Y | Y | Y (scope) | Vacuous in constructed settings (m15). |
| 15 Koivisto & Grassini 2023 | Y | Y | Y | Sci Rep 13, 13601. n = 256, AUT, best humans "matched or exceed". Predates the paper (M4). |
| 16 Hubert et al. 2024 | Y | Y | Y | Sci Rep 14, 3440. N = 151; GPT-4 "more original and elaborate" when controlling for fluency. |
| 17 Chakrabarty et al. 2024 | Y | Y (add pp. 1–34) | Partly | 14 TTCW tests and "3–10X less" are correct. Use the "none positively correlate" wording (m1). |
| 18 Si et al. 2024 | Y | Partly (now ICLR 2025) | Y | "More novel (p < 0.05)… slightly weaker on feasibility" (m7). |
| 19 Doshi & Hauser 2024 | Y | Y | Y | Sci Adv 10(28) eadn5290. Individual creativity up, collective diversity down. |
| 20 Kirk et al. 2024 | Y | Y | Partly | Compares RLHF with SFT; "most deployed models" is unsupported (m6). |
| 21 Lee 2026 | Y | Title/vol Y; URL N | Y | Broken slug (B1). |

Blocked during verification: WebFetch of doi.org links for refs 15 and 16 was refused for lack of approval. Their abstracts were checked instead through PMC (ref 15) and the nature.com PDF (ref 16). Crossref, arXiv, DBLP, OpenReview and OpenAlex were reached directly.
