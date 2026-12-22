# Red-team review: "The Forward Deployed Engineer" (paper_V1.txt)
Reviewed Dec 22, 2026. Own scripts and a copy of the author's script in /tmp/rt. Random sample seed 20261222. No repo file changed.
"Desc." = distinct descriptions; "section" = candidate section.

## Verdict
Do not publish as is. The counts reproduce exactly and the arithmetic is sound, but three published findings are wrong: the evaluation figure (14%, should be about 23%), the Canadian-dollar pay sentence (nine postings, not five, starting at CA$115,000, not CA$145,000), and the description of the sample as "engineering" roles with managers and bankers removed (it still holds 12 internships and several sales, finance and maintenance roles). Title advice omits Ontario, where most of the Canadian postings with a city are. The advice also never reconciles an 8-19 month roadmap with its own five-year median. All of this can be fixed in text plus one rerun.

## CRITICAL

### C1. "Only 14% named AI evaluation" is a keyword artefact (abstract, 3.2, Fig. 2 and alt, Table 2 logic, conclusion)
The rule matches "evals" and phrases such as "evaluation framework". It misses "evaluation", "evaluations" and "evaluating agents" standing alone. I read every section containing "evaluat" (or a benchmark term) that the rule scored 0: 13 clearly ask for AI evaluation:
Cohere (Agentic Platform Japan), OpenAI x4 (Legal, Financial Services, Cyber, Life Sciences London), Parloa ("evaluations and guardrails"), Cognite ("tool use, retrieval, evaluation"), Databricks x2, Snorkel, Turing Staff, Palantir AI x2 (ML basics). Two others (Exa sales evaluations, MongoDB) are correctly 0.
Corrected: 35 of 155 = **23%** (employer average 23%, not 17%). In my sample: precision 9/9, recall 9/13.
Embarrassment: the paper says few ads ask for evaluation "yet OpenAI's openings" value it, citing [7]. That very posting names evaluation in its candidate section and is coded 0. So are the Cognite [10] and Turing [11] postings that the paper cites.
Fix: extend the rule, e.g. add `evaluat(?:ion|ions|e|ing)` within about 80 characters of llm|agent|model|ai|guardrail|retrieval|behavior, then hand-check all hits.
- Abstract: "46% named an AI skill, and about 23% named AI evaluation."
- 3.2: "First, only about one candidate section in four names evaluation, the practice of testing an AI system against defined cases. OpenAI's openings ask for it and judge success by production adoption ... Without evaluation nobody can show that a deployment works [8], so a candidate who can do it well stands out."
- Delete "It is a skill that few ads ask for and good employers need."
- Fig. 2 bar, diamond and alt: 23 / 23; bar order changes (above containers and retrieval).

### C2. Canadian-dollar pay sentence is false (3.4)
Text: "Five advertised pay in Canadian dollars, from CA$145,000 at the bottom of a senior Databricks role in Toronto to CA$385,000".
Raw feeds: **nine** of the 14 do:
| Employer | Openings | CA$ range |
|---|---|---|
| Cohere | 3 | 175,000-385,000 (2); 215,000-385,000 (1) |
| Camunda | 3 | 139,200-228,900 (2); 167,000-274,700 (1) |
| Databricks Toronto, senior | 1 | 145,000-217,600 |
| MongoDB Toronto | 1 | 158,000-220,000 |
| Sardine (US/Canada) | 1 | **115,000-170,000** |
Causes: the money() regex does not accept "C$139,200 to C$228,900", and the Ashby one-line summary hides the Canadian tier ("Multiple Ranges"). A tenth, Cohere Inference, has a Canada tier of 185K-415K shown with a plain "$", so its currency is unclear.
Also: "The highest ranges came with conditions" holds for two of the three CA$385,000 roles. Cohere Infrastructure Specialist (Canada) states no clearance and no travel percentage.
Fix: "Nine advertised pay in Canadian dollars, from CA$115,000 at the bottom of a Sardine integrations role to CA$385,000 at the top of three Cohere roles. Two of those three came with conditions: they serve the public sector from Ottawa and expect 20 to 40% travel, and one requires eligibility for a Top Secret clearance [9]."

### C3. The sample is not what the paper says it is (3.1, abstract, title)
Text: "Removing managers, product managers, bankers, researchers and other non-engineering titles left 339 engineering openings."
- **12 of the 339 are internships**, all Palantir. The filter excludes `\bintern\b` but not "Internship". Cresta's Toronto intern was excluded, so treatment is inconsistent.
- Still included: Harvey "Forward Deployed Finance Engineer" x2 ("former investment professionals"; asks for 3+ years on a buyout fund's investment team); AssemblyAI "Onboarding" x2 (the ad says no engineering title is needed and calls the hire a seller first); Zip "AI FDE" x2 (4+ years in-house procurement); Celonis "Lead Value Engineer" (value selling). Borderline: Cognite "Pre-Sales/Forward Deployed", Outreach (professional services), other Celonis roles, Neon (partner engineering).
- The travel sentence "One defense role goes to 80% of the year" is Anduril Air Defense: a field role climbing towers to maintain radars, generators and hydraulics. It is not software.
- Missed: 24 titles use "FDE" or "Forward Deployment" without "forward deployed". Ten are engineering roles (Databricks x2, CoreWeave x2, SambaNova x2, SingleStore, MongoDB, Snorkel, Anduril).
Effect without the 12 internships: 327 openings, 164 desc., 57 employers, 151 sections (55 employers). Python 69%, communication 56%, TypeScript/JavaScript 49%, cloud 38%, integration 40%, LLM 37%, agents 32%, degree 24%, any AI skill 48% (75% of full text). Years unchanged (median 5; 18/63/24/10). Pay unchanged. **Median travel falls from 50% to 40%** (67 desc.; 33, or 49%, reach 50%).
Fix (preferred): change `\bintern\b` to `\bintern(ship)?\b`, drop the seven roles above, rerun and restate every number. Minimum fix: "Removing managers, product managers, bankers, researchers and most other non-engineering titles left 339 openings at 57 employers. The title is applied loosely: these include 12 Palantir internships and a few sales, finance, procurement and field-maintenance roles that carry the FDE title." Replace "engineering openings" throughout with "openings", and drop the 80% sentence.

## MAJOR - data

### M1. The most common requirement is left out of Figure 2
The author's own CSV has "req: Direct work with customers" = **80%** (employer average 87%), above Python. "Java, C++, Go, Rust or Scala" = **43%** (would rank fifth). Both are omitted without a word while the text says "Python leads".
Fix: add both bars, or add to 3.2: "Two broader codes are not charted: 80% of candidate sections mention customers or clients at all, and 43% name Java, C++, Go, Rust or Scala." Change to "Among specific skills, Python leads at 70%".

### M2. "Named" is read as "required"
About two-thirds of the 108 Python mentions (roughly 74, by regex and my reading) list Python as one option ("such as Python, Java, C++ ... or similar"). Only about 22% of sections ask for Python in its own right. The candidate section also includes bonus and nice-to-have lines (Zip: "Bonus: Python or SQL scripting"). The caption says "Requirements named".
Fix: caption "Skills and conditions named, required or preferred". Text: "About two-thirds of the Python mentions give it as one of several acceptable languages, so strong skill in a comparable language often qualifies." The same applies to "so many FDEs are expected to work on both the back end and the interface": change to "which suggests that many".

### M3. Communication is undercounted, and its rank is wording-dependent
The rule needs the string "communicat". Hand-read misses that clearly ask for it: Cohere, Legora, Anthropic Japan, AssemblyAI Partnerships, Cloudflare x3, Databricks Sr. Staff. Strict correction: 93/155 = **60%** (employer average 68%, above Python's 65%). Sample precision 11/11, recall 11/14. About 18 Palantir ads also ask for work with "technical and non-technical" people.
Fix: "Communication is second at 55% by keyword, and nearer 60% when paraphrases are read by hand." Also replace "ahead of every other technical skill" (communication is not one) with "ahead of every technical skill except Python".

### M4. No accuracy check is reported
Add a validation sentence. My figures (seed 20261222; 30 desc., 26 with a section), precision / recall:
| Rule | Precision | Recall |
|---|---|---|
| Python | 15/15 | 15/15 |
| Communication | 11/11 | 11/14 |
| Evaluation | 9/9 | 9/13 |
| Any AI skill | 16/16 | 16/16 (two borderline) |
| Customer-facing background | 14/14 | about 14/19 |
| Degree | 4/4 | 4/4; Palantir's "preferred fields" lines not counted |
| Minimum years | 21/21 | 21/21 |
| Travel (yes/no) | 15/15 | 15/16 (Cloudflare "on-site presence") |
Outside the sample, Harvey's "3+ years" and "travel 2-3+ times per month", and Anduril's "embedded onsite ... at least 50%", are also missed.
Also, 13 desc. have "no recognizable section" only because the regex fails on their headings (OpenAI SF, Snowflake x3, Scale x3, Turing AI, Reducto, Invisible x2, Nebius, Watershed). Neon's section is cut before its real requirements. Say "that the rules could locate".

### M5. Merging hides seniority (3.1)
85% is Jaccard overlap of words of four or more letters across the whole posting, boilerplate included; only the first posting's text is coded. Fourteen merged groups contain different minimum years. One Databricks group of 12 runs from FDE to Staff (6, 7, 8 years); one Palantir group mixes regular, new-graduate and internship ads. The effect on skills is small: from .75 to .95 the count runs 149-207, Python 69-71%, communication 54-58%, TypeScript 48-53%, evaluation 12-15%, median years 5.
Fix: add "Merging at 75% or 95% overlap instead changes the count to 149 or 207 descriptions but moves these shares by no more than about three points. Merged groups sometimes mix levels, and the first posting's wording stands for the group."

### M6. Pay: "Most figures are base salary" is not established; Figure 3 merges tiers
By stated wording, of 105 desc.: base explicit about 30; on-target earnings or commission-inclusive at least 8 (Harvey 75/25 split, Notion, Tennr x2, Zip, AssemblyAI x2, Cloudflare Principal); Databricks 6 say base or on-target depending on role; more than half do not say. The median midpoint holds: excluding variable-pay ads it is still US$215,000; per opening (n=175) US$210,000; per employer US$216,750. No monthly intern pay leaked in.
Seventeen desc. merge several ranges (by location or level), widening the bars. **Cohere's bar (140-415) uses its Canada tier**; its US tiers are 150-325 and 140-295, so plot 140-325, midpoint 232.5. Neon's $80-125K is a Seoul job; AssemblyAI's Singapore range is also mixed in.
"which explains why its midpoint is above ... US$174,000" is overclaimed: that source uses January-October 2025 postings, does not state US-only, and mixes in 30% relabeled sales roles.
Fix: "About three in ten of these ads say the figure is base salary, nearly one in ten include commission, and most do not say." and "This may be because the sample leans toward well-funded AI firms, because the earlier postings date from January to October 2025, or because the methods differ." Add to the Fig. 3 caption: "Bars combine locations and levels; a few include variable pay."
Fig. 3 alt is misleading: the highest figures are OpenAI (445) and Snowflake (437), not Anthropic (405). Append: "The highest single figures are OpenAI at 445 and Snowflake at 437 thousand."

### M7. "Centered on Toronto and Ottawa"
City mentions: Toronto 6 (Baseten, Cohere x2, Databricks x2, MongoDB); Ottawa 3 (**all Cohere**); Montreal 3 (Baseten, Cohere, Databricks); Vancouver 2 (both Cohere). Six are Canada-wide or remote with no city (Camunda x3, Cresta, Sardine, Cohere Inference). "Well paid" also ignores Sardine.
Fix: "In this sample the Canadian market is small. Toronto is named most often, all three Ottawa listings are Cohere's, and six openings are open to Canada without naming a city."

### M8. Travel wording
"Median upper limit" is wrong for seven desc. that state a minimum: Snowflake x6 ("at least 25%") and C3 AI (at least 60%). "Required or expected in 60%" counts "occasional", "may be required" and "preferred".
Fix: "Travel is mentioned as part of the job in 60% of descriptions. Of the 69 that give a figure, the highest figure stated has a median of 50%". With internships removed: 67 and 40%.

### M9. Board and job counts include a duplicate
Helsing's Ashby and Greenhouse feeds are the same 152 jobs. Correct: **136 firms' boards, 19,738 jobs**. No FDE title is affected. The denominator is also missing: the script tries 253 distinct board addresses (104 Ashby, 106 Greenhouse, 43 Lever), some of them the same firm.
Fix: "The script tried 253 board addresses; 136 distinct boards had live openings, 19,738 in total."

## MAJOR - method claims

### M10. The purposive sample is not disclosed where readers will see it
The abstract says "57 employers, collected from public job-board feeds". That the author picked the firms, mostly US AI vendors, appears only in 3.1 and 8. The section title is "What Employers Ask For", and most readers are Canadian SMEs.
Fix: abstract "It analyzes 339 live FDE openings from 57 employers, mostly US AI and software firms chosen by the author ...; the percentages describe that sample, not the market." Section 3 title: "What 57 Employers Ask For: 339 Openings".

### M11. Overclaims
- "The surest preparation is to ship two or three small systems" -> "On this evidence, a sensible preparation is ..." Nothing here tests preparation.
- "the reliable method is unglamorous" -> "the best-supported method is unglamorous". The paper itself says no study covers FDEs.
- "The openings ask for people who ... can be trusted alone with a customer" -> "and can work directly with customers" (not measured).
- "This paper answers both questions from evidence that can be checked" -> "as far as possible from evidence that can be checked, and labels the author's own judgment".
- "A small or mid-sized buyer will usually stop at the second question" -> "Many small or mid-sized buyers will stop".

## MAJOR - logic and advice

### M12. The roadmap ignores the paper's own experience data
Section 3.3: median minimum five years, with 97 of 115 asking for three or more. Section 4.3 then gives 8 to 19 months of part-time study with no warning. A plant engineer could spend 19 months and still fail most screens.
Fix, after the Figure 4 paragraph: "The roadmap builds skills and evidence; it does not replace the years many ads ask for. In this sample 97 of the 115 ads that state a minimum ask for three years or more. A candidate without software experience should expect a step in between, such as an internal automation role, an integration or solutions engineering job, or a vendor that accepts industry years."
The "advantage" of process engineers rests on one ad (Cognite), based in Houston or Phoenix. Add: "This is one employer's ad, for a US location, so a Canadian applicant would also need the right to work there."

### M13. Domain knowledge is scored but never tested
Table 4 gives it 10% (20% for industrial roles). Table 2 names a test ("a conversation with someone who does the job"). No step in Table 3 includes it, and no table links steps to criteria.
Fix: Table 3 step 4 becomes "An interviewer plays an executive whose pilot has failed; a person who does the job asks two questions about the work" | "Discovery, communication, domain knowledge". Add a "Scored in" column to Table 4: production 2, 3; AI and evaluation 2, 3; discovery 2, 4; communication 2, 4; data and security 2, 3, 5; domain 4; ownership 5, 6.

### M14. The process does not follow the cited evidence
The paper reports structured interviews at .42 and work samples at .33, then spends 4 of 6 candidate hours on the work sample and its review, and draws most of the technical 55% of weight from it. Job knowledge tests (.40, second in Fig. 6) are never discussed.
Fix, in 5.4: "The work sample takes most of the time although structured interviews now rank higher, because the ads ask for production code and an interview cannot show it. An employer that cannot spare the time should keep steps 1, 3 (on code the candidate already has) and 5."

### M15. The work sample is unpaid, over-scoped and internally inconsistent
Three hours for a working tool, tests, held-out evaluation and a memo, built from three months of dirty records and a dozen procedures, is not realistic; people who overrun gain an advantage. "Paid if longer" sits beside a note about people who cannot do unpaid work. "A strong candidate asks what a failure costs" has no channel in a take-home. Unpaid work that has real use can also be claimed as wages (BC and Ontario employment standards; uncertain, depends on facts).
Fix: Table 3 "3 h limit, paid at a flat rate". Text: "Pay every candidate the same flat fee, use invented data and a problem you do not need solved, never use the result, give a contact who answers questions within a day, and stop at three hours. Reduce the task to one of the two sources if a colleague cannot finish it in that time. Offer the same task as a scheduled live session." The time adds up correctly: 0.5 + 3 + 1 + 0.75 + 0.75 = 6.0 h.

### M16. The scorecard has no decision rule and half its anchors
Arithmetic is right (weights = 100; 74 and 81; S from 20 to 100). But a total of 74 is given no meaning, only scores 1 and 5 are described although 5.3 says anchored scales are what makes an interview structured, and it is unclear whether the floor applies to the average or to any interviewer. Averages can hide a 2.
Fix: "Agree before interviewing on the total needed to make an offer; 70 is a starting point, not a tested cut-off. The floor applies to the average, but any single score of 2 or less on a floor criterion must be discussed. Write an anchor for a score of 3 before the first interview."
Raising domain to 20 "in proportion" gives 22.2, 17.8, 13.3, 13.3, 8.9, 4.4. Give usable weights: "22, 18, 13, 13, 9, 20 and 5".

## MAJOR - Canadian law and practice (general knowledge plus two regulator pages; have a lawyer confirm)

### M17. Ontario title rules are missing, though most city-specific openings are there
Section 6.1 covers only BC and notes Alberta's change. PEO's policy on unlicensed persons (https://www.peo.on.ca/sites/default/files/2025-08/unlicensed-persons-title-policy.pdf) says they may not use "engineer" unless another Ontario law authorizes it, but may use "engineering" in a title, except combined with words such as "specialist" or "consultant"; enforcement starts with a warning. Quebec reserves "ingénieur" and "engineer" (general knowledge; confirm with the OIQ). An Ontario employer reading this paper would think it is a BC issue.
Fix: "The issue is not limited to British Columbia. Professional Engineers Ontario states that unlicensed people may not use "engineer" in a title unless another law allows it, although "engineering" is generally permitted [new ref]. Quebec also reserves the title. Check the province where the person works." Abstract: "In British Columbia, Ontario and Quebec the word 'engineer' in the title needs particular care."

### M18. BC title advice puts readers at risk
(a) EGBC's FAQ says the duty follows the person using the title even when the employer assigned it. **Candidates** are never told, though half the paper coaches them to become "FDEs". (b) Putting "forward deployed engineering" in the description "so that searches still find it" reads as a workaround and is given as safe with no source. (c) "Hire a registered professional" is incomplete: registrants must work within their competence, and a firm that practices engineering may need an EGBC permit to practice. A chemical P.Eng. using the title for software work is not automatically safe.
Fix (b): "Whether the ad may describe the work as 'forward deployed engineering' is a question to put to the regulator first." Add (a): "The duty falls on the person as well as the employer, so a candidate in British Columbia should check before using the title on a resume or profile." Add (c): "A registered professional must still practice within their competence, and a firm that practices engineering may itself need a permit."

### M19. Contractor and fixed-term advice omits the main risks
Figure 5 and 5.1 send most SMEs to "a fixed-term contract" or "contract first, then review". Missing: a fixed-term *employment* contract ended early without a valid termination clause can leave the employer owing the rest of the term (Ontario case law; BC courts can reach similar results); dependent contractors may be owed notice; Ontario bans most non-compete clauses; misclassification brings back CPP, EI, tax and employment standards claims.
Fix, a Table 5 row: "Ending the contract | Ending a fixed term early can cost the balance of the term if the termination clause is missing or invalid; some contractors are owed notice | Have a lawyer draft the term, termination, confidentiality and non-solicitation clauses. Ontario bans most non-competes."

### M20. Missing rules that an FDE role triggers
- **Work permits and cross-border work**: Canadian FDEs sent to US customers, or foreign hires in Canada, may need status before travel. Top practical gap.
- **Federal privacy law**: PIPEDA usually applies when personal information crosses provincial or national borders and in federally regulated sectors. Quebec's Law 25 requires a privacy impact assessment before transfer outside Quebec. The table has only BC's PIPA.
- **Overtime and travel time**: BC and Ontario have narrow exemptions for some technology professionals; they do not cover every FDE (uncertain; confirm).
- **References**: get written consent, do not contact a current employer without it, and allow a substitute where a customer is under a non-disclosure agreement.
- **Safety and insurance**: site orientation, workers' compensation coverage and errors-and-omissions cover for work in a customer's plant.
Fix: one table row each or a sentence: "Also check work permits before any cross-border assignment, federal privacy law and Quebec's Law 25 when data leaves the province, overtime and travel-time rules, workers' compensation and liability insurance at customer sites, and written consent before calling references."

### M21. Human rights text is too thin for the process proposed
Two sentences. It omits the duty to accommodate, and disability or family status as grounds touched by a 25-50% travel rule, evening take-homes and role plays; accent and "communication" scoring as a national-origin risk (this criterion has a knock-out floor); and clearance or citizenship rules (15% of sections mention them).
Fix: "Score what is said, not accent. Before rejecting someone over travel, consider whether the duty to accommodate disability or family status applies. Ask for citizenship or clearance only where the contract requires it."

## MINOR
1. "Two companies called Neon": the ad cited is Neon, the **game-payments** firm (Seoul; Korean required), not the Postgres company many readers will assume. Write "Neon, a payments platform for game publishers," in 4.5 and label Fig. 3 "Neon (payments, Seoul)".
2. "fraud warnings ... raised the count for communication from 55% to 77%": the CSV gives 80% of all desc. and 81% of the 155. Use 81%, or explain 77%.
3. Fig. 2 "Degree (often 'or equivalent')": 19 of 48 is 40%. Write "sometimes". 29% / 48 / 19 reproduce.
4. Table 5, Ontario: the exemption also applies when the **top** of a range exceeds CA$200,000, and the 45 days run from the last interview. BC pay row is fine.
5. 4.5: "the role in Section 2.2's second group" is hard to follow -> "suggest a sales role under a new name".
6. Fig. 5: "Contract first, then review" has no trigger; the same box colour as the questions makes it look like one. It asks for 25-50% travel although some Snowflake, Palantir and Databricks ads ask 20% or less.
7. Roadmap: process engineers get the longest field practice (5 months) though 4.2 says plant knowledge is their advantage. Explain or cut.
8. Table 2 lists nine competencies and Table 4 seven criteria, with no mapping.
9. Unsourced or strong sentences: "interview guides are written by people who sell interview coaching" (add "often", or cite; Chmltech also sells training); "Heavy travel wears people out"; "Work done for one customer becomes debt unless a product team absorbs it"; "because employers suspect the sales role under a new title"; "a portfolio that exposes a former employer's records disqualifies its owner" -> "can disqualify". "The second is the better programmer and the wrong hire" -> "is not ready for this job".
10. 2.2: "judged 60% to be builders" is one blog's classification; 2.3's "as Section 2.2 shows" -> "suggests". [6] is a weak source; say it is unaudited.
11. "Movement between field and product roles is common at Palantir [1]": a 2019 company blog -> "Palantir reported in 2019 that...".
12. "Three points keep this in proportion", "just as real" and "History suggests humility" are padding.
13. No defamatory statement found. Ranking named firms by pay is fair only with the location and variable-pay caveat (Neon, Outreach, Harvey).

## CHECKED AND CORRECT
- Script reruns to an identical CSV. My own count: 137 non-empty feeds, 19,890 jobs, 433 titles, 339, 57, 168, 155 (55 employers). See M9 and C3 for what the counts mean.
- All 94 excluded titles read: none is a clear mistake, apart from the inconsistent intern and three Lovable "Engineering Lead" posts (debatable).
- Palantir 29 and Databricks 14 desc.; 46% / 73% any AI skill; 115 desc. with years, median 5, bands 18/63/24/10; travel 60%, 69, 35; pay n = 105, 43 employers, US$175K / 250K / 215K. All reproduce.
- 14 Canadian openings, the seven employers and "two at Cohere named Vancouver" are right. New-graduate titles come from Palantir and C3 AI.
- Turing, Neon, Cognite and Cohere descriptions match the ads. The $174K, 60/30/10 and 45%/22% match reference [4]. The EGBC title statement matches its FAQ. Ontario's thresholds match the province's guide.
- Eq. 1, both worked examples, weights, roadmap sums (8, 12, 11, 19) and the six-hour total are right. Section, table and figure references resolve.
- All six figures render cleanly at 780 px with no overlap or clipping. Fig. 1, 4, 5 and 6 match their alt text.
- Not checked: bibliographic accuracy (other reviewer), the May 2025 BC amendments, and points marked uncertain.
