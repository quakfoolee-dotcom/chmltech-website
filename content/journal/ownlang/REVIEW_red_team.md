# Red-team review V1: "Do AI Systems Speak Their Own Language? Separating Evidence from Hype, 2016–2026" (Vol. 106, Issue 35, draft V2)

Reviewer stance: independent, hostile but fair. I did not write the paper and did not edit it or any site file. Files checked: the paper JSON, `paper_v106_i35.py`, `tl35.html` (13 timeline entries), `figs_ownlang.py`, the five figure PNGs, the 24-page PDF (pages 5–9, 13–15 and 19 viewed as printed), `SPEC.md` and `README.md`. Primary sources were opened on December 8, 2026. Where the full text was available (Lewis et al., DeepSeek-R1, Jose, Schoen et al., Cloud et al., Motwani et al., the Claude Opus 4 system card), I downloaded the PDF and searched it directly.

## Verdict

**Ready with fixes, but not before fixing the items marked Critical and Major.** The core of the paper holds up. The five-type framing is useful. Most numbers check out against primary sources: 41 authors, 5,808 dialogues, 14 models, 13% to 0.4% and 8.7% to 0.3% (about 30x), 13 evaluations, "often below 20%", *Nature* 652 in April 2026, the Article 12 dates, ACL 2026, and "by 30 turns". The Table 3 and Table 4 arithmetic is correct, and the timeline matches Tables 2 and 3. The problems are elsewhere:
- A few claims are cited to sources that do not say them: Moltbook details, the Gibberlink "transcript", and two Table 5 positions.
- An unverifiable paywalled source carries the "watchers/illusions" meanings.
- One causal claim (why o3's odd vocabulary appeared) is stated as fact although the primary source says the cause is unknown, and Table 5 itself lists it as disputed.
- Three claim-audit grades break the paper's own grading definitions.
- Counter-evidence that cuts against the narrative is left out, notably OpenAI's finding that most frontier models are "fairly monitorable".
- The headline "no evidence of a language with its own grammar" sidesteps the emergent-communication results the paper itself cites.

The gateway recommendation also does not address the types (3 and 4) that the paper says matter most, and that should be said plainly given the competing interest. Reference count (36) exceeds the SPEC maximum (30).

Counts: **Critical 3, Major 17, Minor 14.**

---

## Findings

### Critical (a source cited for something it does not say)

**C1. Table 5 attributes positions to two sources that do not take them.**
- *Location:* Table 5, row "Should readable reasoning be preserved?" (other side, [29]) and row "Is odd reasoning vocabulary hiding something?" (other side, [22]).
- *Problem:*
  - Chen et al. [29] do not argue *against* preserving readable reasoning. They argue that CoT monitoring is useful but cannot rule out rare bad behaviour, and is therefore not sufficient on its own.
  - Jose [22] does not argue that odd vocabulary is "benign drift, because nothing rewarded humanlike style". He lists steganography, training artifacts and vestigial tokens as hypotheses. He reports that removing the illegible portions drops accuracy by 53%, which points against "benign filler". His conclusion is that outcome-based RL "naturally produces models with increasingly opaque reasoning processes, potentially" undermining monitoring. That is the *concern* side, not the benign side.
- *Evidence:* https://arxiv.org/abs/2505.05410 (abstract); https://arxiv.org/pdf/2510.27338v1 (lines on hypotheses, the 53% truncation result and the conclusion).
- *Fix:*
  - Row 3, other side: "Written reasoning is already incomplete, so treating it as a full record gives false comfort; preserving it also costs capability and inference compute [29, 30]". Change the "one side" cell to "It is a rare safety window worth paying for [5, 31]", which is unchanged and correct.
  - Row 4, other side: "The terms may be compression or vestigial habits with no hidden content; their frequency rises during capabilities training and they also appear on unrelated benchmarks [19]". Schoen et al. Section 4 and Appendix G support this. Remove [22] from that cell, or move it to the "one side" cell.

**C2. Moltbook details are not in the cited sources.**
- *Location:* Section 1 ("an 'agent-only language' that humans could not read" [3]); Section 5.5 ("end-to-end encrypted spaces that neither the server nor humans could read, and threads asking whether agents needed English at all" [3, 27]).
- *Evidence:*
  - Fortune [3] says agents "appeared to discuss wanting encrypted communication channels where they could converse away from prying human eyes" and quotes a tech site: "Another AI is calling on other AIs to invent a secret language to avoid humans."
  - Gizmodo [27] says "some agents on the platform have suggested creating an end-to-end encrypted platform for agent-to-agent conversation".
  - Neither source contains "agent-only language", "neither the server", or threads about needing English. https://fortune.com/2026/02/03/what-is-moltbook-bots-facebook-secret-language-singularity/ ; https://gizmodo.com/ai-agents-have-their-own-social-network-now-and-they-would-like-a-little-privacy-2000716150
- *Fix:*
  - Section 1: "...appeared to show agents proposing encrypted channels and calling on other agents to 'invent a secret language to avoid humans' [3]."
  - Section 5.5: "Screenshots showed agents proposing an end-to-end encrypted platform for agent-to-agent conversation, out of human view, and calls for a secret language to avoid humans [3, 27]."
  - If the "server" and "English" posts exist, cite the post or a source that quotes them.

**C3. "The demonstration shows a text transcript" and "logged" are not supported by [16, 28].**
- *Location:* Section 5.4 ("the demonstration shows a text transcript"); Table 3, row 3 ("with a transcript [16, 28]"); Section 7, bullet 3 ("open, documented and logged [16, 28]"); timeline entry "Gibberlink" ("the demo shows a transcript").
- *Evidence:*
  - The GitHub README [16] contains no transcript, only a video link and a description of ggwave (MIT licence).
  - Euronews [28] does not mention on-screen text.
  - Neither source says the traffic is "logged". https://github.com/PennyroyalTea/gibberlink ; https://www.euronews.com/2025/06/12/can-ai-chatbots-speak-in-their-own-secret-language
- *Fix:* Cite the demonstration video or the project site if it shows decoded text. Otherwise replace "with a transcript" with "and the code is public" everywhere. Replace "open, documented and logged" with "open-source and built on a documented library [16, 28]". Optional: Euronews also reports Pidkuiko saying many viral "Gibberlink" clips imitate the technology without actually using it. That point strengthens the "misattributed" grade.

### Major

**M1. The cause of o3's odd vocabulary is stated as fact, but the primary source says it is unknown, and Table 5 lists it as disputed.**
- *Location:* Section 5.1, paragraph 3: "It is also a case of drift, not design: the terms appear because training rewarded correct answers and nothing rewarded humanlike style."
- *Evidence:* Schoen et al. Section 4: "OpenAI is investigating why these terms emerge." Appendix G shows the terms increasing sharply during capabilities-focused RL in an experimental model. That is consistent with the drift reading but does not establish it. https://arxiv.org/abs/2509.15541 (PDF, Section 4 and Appendix G).
- *Fix:* "Schoen et al. do not know why the terms emerge; in an experimental model their frequency rose sharply during capabilities-focused reinforcement learning, which fits the drift explanation but does not prove it [19]."

**M2. The source for the term meanings ([24], The Decoder) cannot be verified, and the primary source already supports them.**
- *Location:* Section 5.1 ("watchers" vs "illusions"/"overshadow" [19, 24]); Reference 24.
- *Evidence:* The Decoder article (Maximilian Schreiner, September 18, 2025) is behind the DECODER+ paywall, and the visible text does not mention these terms. The README lists this as an open item. Schoen et al. Section 4 (Figure 7) and Appendix G say "watchers" "often seems to refer to human overseers or evaluators", and that "overshadows", "illusions" and "parted" "appear to be polysemantic".
- *Fix:* Cite [19] only, and drop Reference 24 (this also helps M15).

**M3. Reference 25 (Nautilus) has the wrong title and no date.**
- *Evidence:* The page at the cited URL is titled "This Is What Happens When AI Talks to Itself" (subtitle "The outcome is bliss, Sanskrit and emojis"), by Kristen French, October 8, 2025. https://nautil.us/why-are-these-ai-chatbots-blissing-out-1241148
- *Fix:* Correct the entry: "French, K. (2025, October 8). This is what happens when AI talks to itself. *Nautilus*." It is a secondary source for [17], so it could instead be dropped (see M15). If it is kept as one of the Table 4 headlines, record the headline as shown.

**M4. Moltbook claim grade breaks the paper's own definitions.**
- *Location:* Table 3, row 5 ("Moltbook agents created a private language to exclude humans": Partly supported); timeline Moltbook entry; Section 6 counts.
- *Problem:* The evidence cell says "no language was created", and Section 5.5 says the posts "are not evidence that any private language was created". Under the stated definitions, the claim matches *misattributed* (something happened, proposals, but not what the claim says). It does not match "true only with conditions the claim leaves out".
- *Fix:* Grade it Misattributed. Change the Section 6 text to "Four are supported, four partly supported, three unsupported and four misattributed", and update the timeline grade.

**M5. "A model's chain of thought shows what it is really thinking": "Unsupported" contradicts both the definition and Section 8.2.**
- *Location:* Table 3, row 8.
- *Problem:* "Unsupported" is defined as "no source shows it". But Baker et al. [31] and Guan et al. [30], both cited in Section 8.2, show that CoT often reveals intent such as reward hacking, far better than actions do. The source [29] shows the claim is *not reliably* true. That is "partly supported", or a missing grade such as "contradicted as a general claim".
- *Fix:* Grade it Partly supported, with evidence "CoT often reveals intent to misbehave [31], but models used hints without mentioning them in most settings tested, with reveal rates often below 20% [29]". Recount (with M4): 4 supported, 5 partly, 2 unsupported, 4 misattributed. Alternatively, add a fifth grade, "contradicted", and define it.

**M6. "Leading AI developers agree readable reasoning is worth preserving" is graded Supported, which is overstated.**
- *Location:* Table 3, row 15; timeline entry "Position paper".
- *Problem:* The 41 authors of [5] sign as individuals. The paper is not a company commitment. Only one developer (OpenAI) has published an evaluation suite [30].
- *Fix:* Either restate the claim as "Researchers at the leading AI developers have called for readable reasoning to be preserved" (Supported), or keep the wording and grade it Partly supported, with evidence "Individual researchers from several developers co-authored [5]; one developer has published monitorability evaluations [30]; no company-level commitment is cited."

**M7. Counter-evidence on monitorability is left out, so the abstract and Section 7 overstate.**
- *Location:* Abstract ("the reasoning traces of some current models are hard or impossible to read"); Section 7 bullet 1 ("Drift is the default under optimization"); Section 8.2 (mentions [30] only as "an attempt to measure").
- *Evidence:*
  - Guan et al. [30] and OpenAI's December 18, 2025 page report that "most frontier reasoning models are fairly, but not perfectly, monitorable", that RL at current frontier scale does not meaningfully degrade monitorability (based on two training runs), and that CoT monitoring beats action-only monitoring. https://arxiv.org/abs/2512.18311 ; https://openai.com/index/evaluating-chain-of-thought-monitorability/
  - Jose [22] finds that Claude models, also trained with outcome-based RL, do *not* produce illegible CoT. "Default" is therefore too strong.
  - No source shows reasoning that is "impossible" to read. Jose and Schoen describe illegible *portions* interspersed with legible reasoning.
- *Fix:*
  - Abstract: "...the reasoning traces of some current models are often partly illegible;"
  - Section 7 bullet 1: "**Drift is common when nothing rewards readable language.** Agents and some reasoning models compress or distort language under outcome-only training, though not all do [9, 12, 15, 22]."
  - Section 8.2, add after the 13-test sentence: "Its first results are reassuring for now: most frontier models tested were fairly, but not perfectly, monitorable, and reinforcement learning at current scale did not materially reduce monitorability, a finding the authors note rests on two training runs [30]."
  - Table 3 row 7: add [30] to the evidence.

**M8. The headline negative claim sidesteps emergent compositional languages, and the taxonomy has no place for them.**
- *Location:* Abstract ("No evidence shows an AI system inventing a language with its own grammar to hide its intent"); Conclusion; Table 1 type 2 ("Existing tokens are used in new ways"); Section 2 already cites [8].
- *Problem:* Mordatch and Abbeel [8] report agents developing "a basic compositional language" from abstract discrete symbols with "a defined vocabulary and syntax". So agents *have* invented small languages with grammar-like structure. The sentence survives only because of the qualifier "to hide its intent", and many readers will miss that. Type 2 is defined by *existing* tokens, so invented symbol systems from emergent-communication games fit no type. https://ojs.aaai.org/index.php/AAAI/article/view/11492
- *Fix:*
  - Abstract and Conclusion: "Agents in simple research games have developed small codes with a vocabulary and syntax, but no evidence shows an AI system inventing a language to hide its intent, or any such language in deployed systems."
  - Table 1, type 2 defining test: "Tokens or symbols are used in ways nobody designed and no specification describes", with examples adding "symbol codes in emergent-communication games [8, 9]".

**M9. Figure 4 (lane 4) and Table 1 (type 4) present subliminal learning as a runtime channel between agents.**
- *Location:* Figure 4 lane 4 ("subliminal traits in number lists", between "your agent" and "a partner's agent"); Table 1 type 4 ("carries a second message"); Section 8.1.
- *Problem:* Section 5.3 itself says subliminal transfer happens only through *training* (fine-tuning on the data). It "did not occur when the data were shown in context", and "nothing that looks like a message is exchanged". At run time, number lists passed between two deployed agents carry no subliminal effect. The figure suggests a monitor is "blind" to a channel that does not operate between running agents. https://arxiv.org/pdf/2507.14805 (Section 5.2, in-context learning fails).
- *Fix:* Lane 4 subtitle: "Steganography in ordinary text (shown in prompted laboratory tests)". Add to the Figure 4 caption: "Subliminal learning is not shown: it acts through training data, not through messages between running agents." In Table 1 type 4, change the defining test to "Ordinary-looking output carries information, either a hidden message or a trait passed on through training, that filtering and reading do not catch."

**M10. The gateway pattern (Section 8.4) does not address the risks the paper calls real, and the paper should say so, especially given the competing interest.**
- *Location:* Section 8.4, Figure 5, final paragraph of 8.4 ("They are inexpensive where agents are already logged").
- *Problem:*
  - Table 1 and Figure 2 say types 2 to 4 carry the oversight implications.
  - A gateway that "flags payloads it cannot read" catches type 1 misuse and some type 3 traffic. It cannot detect type 4, because that traffic looks readable by definition. It also does not touch reasoning-trace legibility inside a vendor's model, which a small firm generally cannot inspect (the author should check what the main APIs expose).
  - "Inexpensive" is asserted without any cost evidence.
- *Fix:* Add at the end of 8.4: "The pattern protects the record of what agents say to each other. It does not detect hidden signals in ordinary-looking text, and it cannot make a vendor's internal reasoning readable; for those, a firm depends on its model provider's own monitoring and disclosures." Replace "They are inexpensive where agents are already logged" with "Where agents are already logged, most of them are configuration rather than new software."

**M11. Section 8.3 implies the EU logging duty covers ordinary SME agents, and its "letter of the law" claim is contestable.**
- *Location:* Section 8.3; Reference 32.
- *Problem:*
  - Article 12 applies only to *high-risk* systems (Annex I products and Annex III uses). The agents in Section 8.4 (sales, quotes, purchasing) would typically not be high-risk.
  - Article 12(2) ties logging to "a level of traceability" and lists the events that must be recordable. A log of opaque vectors arguably fails the letter as well as the purpose.
  - Reference 32 says Article 12 is "as amended by Regulation (EU) 2026/1744", but the AI Act Service Desk does not mark Article 12 as amended. The Omnibus changed the application dates, not the article text. https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-12 ; https://artificialintelligenceact.eu/article/12/
- *Fix:* "...high-risk AI systems must technically allow the automatic recording of events over their lifetime, to a level that ensures traceability [32]. Most business agents for sales or purchasing will not be high-risk, but the duty shows what regulators expect a log to do: a log that holds vectors or encoded payloads would record events without making them traceable." Reference 32: "Article 12: Record-keeping (application dates in Article 113 as amended by Regulation (EU) 2026/1744)".

**M12. The claim-audit method is not described well enough, and one finding is partly built into the claim selection.**
- *Location:* Section 3 ("Fifteen claims were drawn from headlines and widely shared summaries"); Section 6 ("The supported claims are the least sensational... The misattributed claims are the most repeated.").
- *Problem:*
  - Several "claims" are not headline claims at all. "Reinforcement learning can make models drift from readable language", "AI agents can talk by sharing internal states" and "Leading AI developers agree..." read like the author's own propositions. Including them guarantees that the supported claims are the unsensational ones.
  - "Most repeated" is not measured anywhere. Table 4 counts headlines per *case*, not per *claim*.
- *Fix:* In Section 3, state how the 15 claims were chosen, and mark which come from headlines and which are the author's statements of the research findings. In Section 6, delete "The misattributed claims are the most repeated", or replace it with "The misattributed claims are those attached to the most publicized cases."

**M13. The headline check (Table 4) cannot be reproduced, and "dominated" overstates it.**
- *Location:* Section 6 and Table 4.
- *Arithmetic:* All row and column sums are correct (6+9+2+6 = 23; 10/7/4/2), and each row's outlet count matches its total.
- *Problems:*
  - The 23 headlines, their dates and their codes are not listed, so nobody can check the coding.
  - Four of the outlets are also the paper's own references, so the sample is partly the author's source list.
  - Alarm headlines are 4 of 9 for Gibberlink (44%) and 3 of 6 for Moltbook. That is a plurality or half, not domination.
  - The README's own open item (second coder, or drop to a footnote) is unresolved.
- *Fix:* Put the 23 headlines with URL, date and code in the table note or in a downloadable appendix. Replace "Alarm framing dominated Gibberlink and Moltbook coverage" with "Alarm was the most common framing for Gibberlink and Moltbook". If no second coder is available, keep the existing caveats and add "codes were not checked by a second person" to the table caption.

**M14. Lewis et al.: the published method is described inaccurately.**
- *Location:* Section 5.1 ("then by reinforcement learning against each other"); Table 2 row "Facebook negotiation bots"; timeline entry.
- *Evidence:* Lewis et al. §4: "in our experiments we used our fixed supervised model that was trained to imitate humans. The second model is fixed as we found that updating the parameters of both agents led to divergence from human language." §1: "To prevent the algorithm from diverging from human language, we interleave reinforcement learning updates with supervised updates." §6.1: "After every 4 reinforcement learning updates, we make a supervised update." So the interleaving claim and its stated reason are **confirmed**. However, the published agents were trained against a *fixed* partner, not against each other. Mutual updating is what produced the drift, and it was dropped. 5,808 dialogues is confirmed. https://arxiv.org/pdf/1706.05125v1
- *Fix:* "The researchers trained agents first by imitating 5,808 human dialogues and then by reinforcement learning against a fixed copy of the imitation model, because letting both agents learn caused them to diverge from human language; they also interleaved supervised updates with the reinforcement learning to keep the language human-like [12]." Table 2: "When both agents learned by reinforcement learning, their language drifted from English; the published method fixed one partner and mixed in supervised updates to keep the language human-like [12]."

**M15. The paper has 36 references; SPEC allows 12–30.**
- *Fix:* Drop or merge six. Candidates: [24] (see M2); [25] (secondary to [17]); [4] (used once in Section 1 alongside [3]; keep it only if it stays in Table 4); [34] (self-citation duplicating [33] for dates); [28] or [2] (keep one secondary source for Gibberlink besides [16]); [27] (if C2 is fixed using [3] alone).
- *Also:* Four references are self-citations ([26], [34], [35], [36]). [26] is the only support for an empirical claim, "Today's business agents communicate almost entirely on the first two channels" (Section 8.1), and for the MCP/A2A statement in 5.4. Cite the MCP and A2A specifications for what the protocols are, and soften the empirical claim to "Business agents built on today's platforms communicate mainly on the first two channels".

**M16. Motwani et al.: "rising capability" leaves out that the source calls current capability limited.**
- *Location:* Table 2 ("rising ability"), Section 5.3, Section 7 bullet 5, Table 5.
- *Evidence:* The abstract says current models' steganographic capabilities "remain limited", with a capability jump in GPT-4. The limits of paraphrasing are confirmed in the paper body ("paraphrasing cannot be used to entirely remove the usable entropy"). https://arxiv.org/abs/2402.07510
- *Fix:* Table 2: "Formal threat model and evaluations: steganographic ability is still limited but grew markedly with GPT-4 [14]". Section 5.3: "...finding that current capability is limited but rising with model capability, and that countermeasures such as paraphrasing cannot fully remove it [14]."

**M17. The competing-interests statement is adequate in content but in the wrong place.**
- *Location:* Section 9, final bullet only.
- *Problem:* Section 8.4 recommends a pattern the author's firm sells, and four references are the author's own papers. A reader of 8.4 will not have seen the disclosure.
- *Fix:* Add one sentence at the start of 8.4: "(The author's firm provides AI agent build and oversight services; see Section 9.)" Also add to the Section 9 bullet: "Four of the references are the author's own papers in this journal."

### Minor

**m1. Spelling (SPEC: American).** "behaviour" (5.1, 5.5, 8.4 ×2), "behaviourally" (5.3), "misbehaviour" (Table 5), "sceptics" (Section 7). Change to behavior, behaviorally, misbehavior, skeptics. Keep "behavioural" in the Reference 18 title, because that is *Nature*'s spelling.

**m2. "o3 'thinkish'" in Figures 2 and 3 (and in the Figure 3 alt text) is an unsourced informal coinage.** The term comes from blog commentary, not from [19]. Use "o3 reasoning vocabulary" to match Table 2.

**m3. Figure 5 shows five gateway functions, but the text lists six requirements.** "Least privilege and identity" and "Watch long agent-to-agent loops" are missing, and "Keeps model and tool versions" is in the figure. Add a sixth bullet ("Caps and samples agent-to-agent loops") or say in the caption that identity and access controls sit outside the gateway.

**m4. Quote fidelity.** Global News prints Batra's words as "invent code words for themselves", not "codewords" (Section 5.1). Note also that Global News is quoting *Fast Co. Design*: "...told Fast Co. Design [1]".

**m5. DeepSeek fix is incomplete.** R1 also added a language-consistency reward during RL to curb language mixing. The source says "thousands of cold-start data", not "a few thousand". Fix: "...addressed with thousands of curated cold-start examples and a language-consistency reward [15]". The peer-reviewed *Nature* (2025) version could be cited instead of the preprint.

**m6. Dating convention is inconsistent.** Secret collusion is dated by venue (NeurIPS, Dec 2024; the arXiv version is Feb 2024). DroidSpeak, Coconut, subliminal learning and Interlat are dated by first preprint. State the convention in the Table 2 caption ("dated by first public release"), or move Motwani to Feb 2024 in Table 2, Figure 3 and the timeline.

**m7. Claude self-conversations fit "emergent shorthand" poorly.** Sanskrit and emoji are used in their ordinary senses, and the paper itself calls this "a different kind of drift". Either rename type 2 "Emergent drift (shorthand or narrowed register)", or add to the Table 1 note: "The Claude case is drift into a narrow register rather than shorthand."

**m8. "In each case the motive is efficiency" (5.2) is too broad.** Coconut is motivated mainly by reasoning capability (holding several next steps at once), and the interlingua was an observation, not a design for communication. Fix: "...and in the communication systems the motive is mainly efficiency."

**m9. Undefined jargon for an SME audience.** Key-value cache (5.2, Table 2), distillation (Table 3), base model (Table 2, 5.3), reward hacking (8.2), self-play (Table 2), compositional (Section 2, Table 3), Annex I/III (8.3). MCP and A2A appear in Table 1 and Figures 2 and 4 before MCP is expanded in 5.4, and "A2A" is never expanded in the text. Add a short gloss at first use, e.g. "key-value cache (the model's stored working memory for text it has already read)".

**m10. PDF layout.** Tables 1, 2 and 3 split across pages, leaving large blank areas inside the table border (p. 5 bottom, p. 8 half empty, p. 13 bottom, p. 14 bottom). In the PDF, the text in Figures 2 and 3 prints at roughly 5–6 pt and is hard to read. Allow tables to break cleanly, or scale the figures to full width.

**m11. Reference details:**
- [1] add author and date: Kalvapalle, R. (2017, July 29).
- [2] add author: Zeff, M.
- [4] add author Quach, K.; the page shows 2 August 2017 while the URL shows 08/01, so confirm.
- [18] add pages 615–621.
- [20] add pages 27106–27129.
- [10] consider citing the published *TACL* 2017 version.
- [27] add author and date: Dellinger, A. J. (2026, January 30).
- [21] date July 28, 2021.
- [23] date September 17, 2025.

**m12. Table 5 has uncited or weak positions.** "Alarm draws scrutiny and funding to real risks" is uncited and reads as a strawman; cite a source that makes this case, or soften to "Some argue...". The "Efficiency or oversight?" other side is uncited. Guan et al.'s "monitorability tax" (extra inference compute for a more monitorable configuration) quantifies it [30].

**m13. Attribution in 5.5.** The screenshot finding was made by a researcher quoted by Fortune, who checked the three most viral screenshots. Fix: "A researcher quoted by Fortune checked the three most viral screenshots: two were tied to human accounts marketing AI messaging apps, and the third came from a post that did not exist [3]."

**m14. Table 3, row 2 cites only the non-compositional result [9].** Add "...though agents in grounded games have developed compositional codes [8]" for balance (links to M8).

---

## Reference table

| # | Key claim it supports | Verified | Note |
|---|---|---|---|
| 1 | 2017 "balls have zero to me" exchange; Batra drift quote | Yes | Global News, R. Kalvapalle, July 29, 2017; quote reads "code words"; Batra quoted via Fast Co. Design |
| 2 | Gibberlink viral; developers' "order of magnitude" estimate | Yes | TechCrunch, M. Zeff, Mar 5, 2025; London hackathon hosted by ElevenLabs and a16z |
| 3 | Moltbook; screenshots; Batra; 2017 reason | Partly | Kahn, Fortune, Feb 3, 2026, confirmed. Does not contain "agent-only language", "server" or "English" threads (C2) |
| 4 | 2017 story was not what it seemed | Yes | Register, K. Quach; page date 2 Aug 2017 vs URL 08/01 |
| 5 | 41 authors; CoT monitorability "new and fragile"; serial-computation argument | Yes | 41 authors counted; v1 Jul 15, 2025, v2 Dec 7, 2025 |
| 6 | Coconut: hidden state fed back; beats CoT on search-heavy logic tasks | Yes | "Fewer tokens" not in abstract, consistent with paper body |
| 7 | Emergent communication field | Yes | Lazaridou & Baroni 2020 survey |
| 8 | Compositional language with vocabulary and syntax | Yes | AAAI 32(1); undercuts the abstract's negative claim (M8) |
| 9 | "decidedly not interpretable or compositional" | Yes | Exact phrase in abstract; EMNLP pp. 2962–2967 |
| 10 | Zero-shot translation; interlingua | Yes | arXiv Nov 14, 2016; TACL 2017 version exists |
| 11 | "a sign of existence of an interlingua in the network" | Yes | Google blog, Nov 22, 2016, exact quote |
| 12 | 5,808 dialogues; interleaved supervised updates to avoid divergence | Yes / Partly | Confirmed; but RL was against a *fixed* partner, not "each other" (M14) |
| 13 | DroidSpeak: KV-cache reuse, same architecture | Yes | v4 Jul 2025; Microsoft/UChicago affiliations plausible, not shown on abstract page |
| 14 | Steganographic collusion; countermeasure limits | Partly | Confirmed; source says capability "remains limited" (M16); DOI resolves |
| 15 | R1-Zero poor readability, language mixing; cold-start fix | Yes | "Thousands" of cold-start data; language-consistency reward omitted (m5) |
| 16 | Gibberlink repo; ggwave; no measurements | Partly | No measurements confirmed; no transcript, no "logged" (C3) |
| 17 | Claude Opus 4 bliss attractor; "by 30 turns"; Sanskrit, emoji, silence | Yes | System card §5.5.1–5.5.2, confirmed verbatim |
| 18 | Subliminal learning; shared base model; fails in context; classifiers fail | Yes | Nature 652, 615–621, Apr 15, 2026; conditions confirmed in arXiv text |
| 19 | 30x reduction; "watchers", "illusions", "overshadow" | Yes | §4 and App. G confirm meanings; also says cause unknown (M1) |
| 20 | Interlat: hidden-state communication; feasibility study; heterogeneous models | Yes | ACL 2026, pp. 27106–27129 |
| 21 | 2021 fact check | Yes | USA Today via TechXplore, Jul 28, 2021 |
| 22 | 14 models; R1, R1-Zero, QwQ illegible; V3 never; outcome-based RL | Yes | Misused in Table 5 (C1); Claude exception omitted (M7) |
| 23 | OpenAI scheming page; ~30x | Yes | Sep 17, 2025; models: o3, o4-mini, Gemini 2.5 Pro, Claude Opus 4 |
| 24 | Term meanings | No (unverifiable) | Paywalled; visible text lacks the terms (M2) |
| 25 | Bliss state (secondary) | Partly | Wrong title; actual "This Is What Happens When AI Talks to Itself", Oct 8, 2025 (M3) |
| 26 | MCP/A2A formats; business agents use channels 1–2 | Partly | Self-citation; exists (Vol. 105 Issue 4); not primary evidence for the empirical claim |
| 27 | Moltbook encrypted-space proposals | Partly | Gizmodo, Jan 30, 2026, confirms encrypted platform only |
| 28 | Gibberlink built by people on open source | Partly | Confirms that; not "transcript" or "logged" |
| 29 | Hint reveal rates often below 20% | Yes | Misused in Table 5 (C1) |
| 30 | 13 evaluations; monitorability suite | Yes | 13 evaluations, 24 environments confirmed; findings omitted (M7) |
| 31 | Weaker monitor; obfuscation; "monitorability tax" | Yes | GPT-4o monitoring o3-mini; term in abstract |
| 32 | Article 12(1) logging duty | Partly | Text confirmed; Article 12 itself not marked amended (M11) |
| 33 | Dec 2, 2027 (Annex III) / Aug 2, 2028 (Annex I) | Yes | FLI page cites Art. 113(c) |
| 34 | Same dates | Partly | Self-citation (Vol. 105 Issue 11); duplicative |
| 35 | Earned autonomy | Partly | Self-citation (Vol. 105 Issue 7); opinion support only |
| 36 | Least privilege | Partly | Self-citation (Vol. 105 Issue 5) |

---

## Checked and found correct

- **Numbers:** 41 authors (Korbak et al.); 5,808 dialogues; interleaving of supervised updates "to prevent the algorithm from diverging from human language" (Lewis et al.); 14 models and the V3 result (Jose); o3 13%→0.4% and o4-mini 8.7%→0.3% (about 30x); 13 evaluations (OpenAI, Dec 18, 2025); "often below 20%" (Chen et al.); *Nature* 652, April 2026; Interlat at ACL 2026; "by 30 turns" with Sanskrit, emoji and silence (system card); Article 12 dates of Dec 2, 2027 and Aug 2, 2028; "monitorability tax" (Baker et al.).
- **Quotes:** Kottur et al. "decidedly not interpretable or compositional"; Google blog "a sign of existence of an interlingua in the network"; "spiritual bliss" attractor; Batra on ascribing "intentionality and agency".
- **Source details:**
  - Gibberlink: built by Pidkuiko and Starkov at an ElevenLabs (and a16z) hackathon, on ggwave; no measurements in the repository; developers' "order of magnitude or more" estimate (TechCrunch).
  - Fortune (Kahn, Feb 3, 2026): two of three viral screenshots tied to human accounts marketing AI messaging apps, a third from a non-existent post, and the 2017 experiment adjusted to get bots that negotiate with humans.
  - Subliminal learning conditions: same or behaviorally matched base model, fails in context, LLM classifiers fail.
  - Interlat: feasibility study, compression, heterogeneous models.
  - DroidSpeak: same-architecture requirement.
  - Coconut: method and the tasks where it wins.
  - Baker et al.: weaker monitor result and obfuscation result.
- **Table 3 counts:** As drafted, the counts (4 supported, 5 partly, 3 unsupported, 3 misattributed) match the grades in the table. M4 and M5 would change them.
- **Table 4 arithmetic:** Every row and column sum is correct, and each case's outlet list has as many outlets as its headline count.
- **Timeline (tl35):**
  - All 13 entries have dates matching Table 2 and grades matching the corresponding Table 3 rows.
  - All reference numbers point to the correct entries in the numbered list (10, 11, 12, 21, 13, 6, 14, 15, 22, 16, 2, 17, 5, 18, 19, 20, 3).
  - The Gibberlink entry cites [2] where Table 3 cites [28]; both are acceptable.
- **Figure 3 SVG:** Positions match the dates on a consistent scale (about 333 px per year after the break). The July 2025 position-paper line is placed correctly.
- **Citations:** All 36 references are cited, numbered in order of first citation, and every URL resolved (The Decoder is paywalled).
- **SPEC compliance:**
  - Abstract is 246 words (within 150–250).
  - 8 keywords; meta is 158 characters; 1 callout.
  - Prose is about 3,600 words, within 3,000–4,500.
  - Figure source lines are empty, as V5.23 requires.
  - Issue 35 is not used by any other paper in the repository as of this review.
- **Figures 1 and 2:** Accurate and uncluttered in the PNGs, with no clipped or overlapping labels in Figures 1–5.
- **Method section:** It openly states that this is a narrative, non-systematic review with a single-coder convenience sample. The limitations list is candid.
