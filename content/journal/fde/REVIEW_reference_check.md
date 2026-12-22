# Independent reference check: FDE paper V1

Checked December 22, 2026. Result: 18 OK, 11 FIX, 1 CANNOT VERIFY (30 references).

## How sources were read

- Opened directly: [2], [4], [5], [8], [20], [21], [22], [23], [24], [27], [29], the saved job feeds for [7] and [9]-[13] (all six live URLs also return HTTP 200 with matching titles), [17] full text, [18] full text (PDF on co-author F. Morgeson's site).
- Direct download refused (403, or no response for [25]); read through WebFetch, which returned a summary, in most cases marked as a stored copy: [1], [6], [19], [25], [26], [28]. Wording from these is less certain than from a direct read.
- Abstract only: [3], [14], [16], [30]. For [15], the abstract plus the 1998 column in Table 1 of [17]. The full text of [16] was not opened; its figures were confirmed from Table 1 of [17], by the same authors.
- Retractions and corrections: OpenAlex marks none of the seven journal papers as retracted, and Crossref lists no update notice for any of them. Publisher pages were not opened, so an unregistered notice is possible.

## One row per reference

| Ref | Verdict | Citing sentences and evidence | Fix |
|---|---|---|---|
| 1 | CANNOT VERIFY (date, byline); claims OK | Cited: s1 title/idea; s2.1 Devs/Deltas; s2.1 consultants and movement; Table 1 note; s5.7 movement. The page supports "one capability, many customers" and "one customer, many capabilities", both reasons for rejecting the consultant label, and "a lot of movement". It shows no date and no byline. A Pragmatic Engineer article dates quotes from the post to 2019 (secondary evidence only). | See item 12. |
| 2 | OK | s1 title/idea; s2.2 hiring device, prestige. Author, date, title confirmed. Source says prestige and "hiring moat", undervalued staff. It says hundreds of companies hire FDEs. [1] does not support adoption by AI vendors. | Optional: in s1 change "[1, 2]" to "[2, 5]"; [5] names OpenAI, Anthropic, Google, Meta and Microsoft. |
| 3 | OK | s2.1 organizations develop boundary roles linking internal networks to outside information. Abstract matches. Metadata OK (last page not in OpenAlex). The definition in the preceding sentence ("do not share a language") is not in the abstract. | None. |
| 4 | FIX | s2.2 60/30/10; Table 1; s3.3 median about US$174,000; s4.2 45%/22% of 100 profiles. All figures confirmed ($173,816). Live title differs; "explains" in s3.3 is untested. | Items 8, 9. |
| 5 | FIX | s2.3 >1,000% Jan-Aug, >US$188,000 vs about $145,000. Confirmed. Title in the list is cut short. | Item 11. |
| 6 | FIX | s2.3 counts 378 / 6,232 / 35,745 confirmed. Page credited to FourWeekMBA; no publication date; data pulled December 9, 2026. The paper misdescribes the count and says no method is published. | Item 6. |
| 7 | FIX | s3.2 "OpenAI's openings judge success by production adoption, workflow impact and evaluation-driven feedback". The cited ad says workflow efficiency, risk reduction and revenue impact. "Measurable workflow impact" is in most of OpenAI's other FDE ads (general, London, Paris, SF, NYC), not in this one. | Item 10. |
| 8 | OK | s3.2 evaluation. Metadata OK (Vol. 105, Issue 10, November 13, 2026). Source argues evaluation should gate deployment. "Nobody can show" is stronger than the source. | Optional: "and without evaluation a firm has little basis for saying that a deployment works [8]". |
| 9 | FIX | s3.4 Ottawa, 20-40% travel, Top Secret eligibility: confirmed. The sentence built around it is wrong. | Item 2. |
| 10 | OK | s4.2 and s5.7. Customers, industrial-company experience, process engineering, maintenance, P&IDs, Python, React, agents, and the 30/60/90 plan all confirmed. | None. |
| 11 | OK | s4.5 five conversations, 60 and 45 minutes, executive, client: confirmed ("typically five"). | None. |
| 12 | OK | s4.5 take-home, two technical sessions, one hour with head of customer success: confirmed. The process also has a hiring-manager screen and a CEO meeting. This Neon is a game-payments firm and the job is in Seoul. | Optional: "Neon's, for a role in Seoul, includes ...". |
| 13 | OK | s4.5 discovery and defensible strategy: confirmed. | None. |
| 14 | OK | s5.1 114 small businesses; top management support essential, external expertise more critical. Matches abstract closely. | None. |
| 15 | OK | s5.3 .54 work sample, .51 structured interview and cognitive ability; Figure 6 .48 and .38. Confirmed by [17] Table 1. Work samples did have the highest single value, though the 1998 paper is built around general mental ability. | Optional: "gave work sample tests the highest single validity, .54". |
| 16 | OK | s5.3 overcorrection; structured interviews first. Abstract says both. | See item 7 for work samples. |
| 17 | FIX | s5.3 .18-.66 and combined predictors; Figure 6. Confirmed: .42, .40, .33, .31, .19; 80% interval .18 to .66; mean composite validity .47 against .51. Table 1 also gives an updated .23 for cognitive ability and says newer data, not only corrections, changed some estimates. "Data from [15-17]" is right. | Item 7. |
| 18 | OK | s5.3 same questions, anchored scales, trained interviewers. All three are among the 15 components of structure and among the most used. Issue March 2014, online October 2013: 2014 is right. | None. |
| 19 | OK | s6.1 "software engineer", "data engineer", and developer/designer/programmer. Confirmed; no mention of FDE. | None. |
| 20 | FIX | s6.1 bylaws updated January 2025; firms responsible. Confirmed (January 13, 2025; Bylaw 5.12(22)(a)); covers employees and contractors of registrant firms. The document itself is dated November 14, 2025. | Item 4. |
| 21 | OK | s6.1 May 2025 amendments; government may decide; Alberta 2023. Confirmed, p. 4. No newer rule found: the Engineers and Geoscientists Regulation, current to December 15, 2026, was last amended in February 2023, and a June 2026 column says cabinet had not acted. A separate new regulation could not be fully excluded. | None. |
| 22 | FIX | s6.2 every size; Table 5 remote roles. Confirmed. Title is wrong. | Item 11. |
| 23 | OK | s6.2, Table 5. Confirmed: 25 employees, CA$50,000 range, more than CA$200,000 exemption, AI statement, vacancy, Canadian experience, 45 days, 3 years. The 45 days run from the last interview. | Optional: "tell interviewed applicants within 45 days of the last interview whether a decision has been made". |
| 24 | OK | Table 5. SBC 2023, c. 18, ss. 2-3 confirmed. Section 3 excepts publicly accessible pay history. | None. |
| 25 | FIX | Table 5. All factors confirmed; rulings mentioned. Page title is "Contract formed outside of Quebec"; modified December 16, 2025. | Item 11. |
| 26 | OK | Table 5. s. 13(3) employer first owner absent contrary agreement; s. 13(4) written and signed; s. 14.1(2) moral rights waivable, not assignable. | Optional: "a signed written assignment". |
| 27 | OK | Table 5. s. 4(2) and s. 34 confirmed in statute text. | None. |
| 28 | FIX | s7. Five causes confirmed. The 65 were 50 industry practitioners and 15 academics, some of them students. | Item 5. |
| 29 | OK | s7. ServiceNow 63.2% to 79%, Workday 54.1% to 75% (2024). Confirmed. | None. |
| 30 | FIX | s7. Conclusion confirmed. "Everyone believed in" overstates "enthusiastically endorsed in the prescriptive literature". | Item 10. |

## Fixes, most serious first

1. **s6.1, legal advice that may breach the rule it describes (no citation).** Advising employers to put "forward deployed engineering" in the job description is risky. Section 52(3) of the Professional Governance Act covers any "name, title, description" that implies registration or authority to practise, and Bylaw 5.12(22)(a)(ii) repeats it.
   Replace "and put 'forward deployed engineering' in the description so that searches still find it" with: "The restriction also covers descriptions that imply a right to practise engineering [31, s. 52], so check any use of 'engineering' in the ad with the regulator first."
   Add: [31] Province of British Columbia. (2018). Professional Governance Act, SBC 2018, c. 47. https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/18047

2. **s3.4, Canadian pay is miscounted and its conditions are wrong.** Six of the fourteen openings show CA$ pay, not five. The missing one is Sardine's United States/Canada opening at CA$115,000-170,000, which was merged with its EU/UK twin. The Cohere role listed first in Toronto has the same CA$385,000 top and states no clearance or customer travel.
   Replace the two sentences with: "Six advertised pay in Canadian dollars, from CA$115,000 at the bottom of an integrations role at Sardine to CA$385,000 at the top of three Cohere roles. Two of those three come with conditions: they are based in Ottawa, expect 20 to 40% travel and ask for eligibility for a Top Secret clearance, as in [9]."
   Note: Cohere's Inference role also has a "Canada" pay tier of $185,000-415,000 with no currency stated. If that is Canadian dollars, the count is seven and the top is CA$415,000; the new wording should then say so.
   Also check whether the 85% merge hid pay or location details elsewhere.

3. **s6.2, human rights paragraph has no citation.** Section 11 of the BC Code supports it for age and other grounds.
   Add "[32]" after "suggest an age", and: [32] Province of British Columbia. (1996). Human Rights Code, RSBC 1996, c. 210, s. 11. https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/96210_01

4. **[20], wrong date.** Engineers and Geoscientists BC. (2025, November 14). Regulation of firms bulletin: Use of title in registrant firms. (Same URL; its file name still says 2025-01-23.) In the text: "Its bylaws, updated in January 2025, also make registered firms responsible for the titles used by their employees and contractors [20]."

5. **[28], interviewees misdescribed.** "RAND researchers interviewed 65 people, 50 AI practitioners in industry and 15 academics, and found five leading causes: ..." Add the subtitle to the reference: "...how they can succeed: Avoiding the anti-patterns of AI".

6. **[6], s2.3.** "A count of job postings with 'forward deployed' in the title, or 'FDE' with an engineering term, found 378 in 2024, 6,232 in 2025 and 35,745 in the first eleven months of 2026, about six times the same months of 2025 [6]. The sources agree on direction and differ on size, and their published methods are not detailed enough to reconcile them." Reference: replace "(2026, December)" with "(n.d.)" and add "Data as of December 9, 2026."

7. **[16]/[17], s5.3 and Figure 6.** After "work samples fall to .33" add: "Some of the change reflects newer data as well as smaller corrections, and a later update puts cognitive ability lower still, at .23 [17]."

8. **[4], s3.3.** "which explains why its midpoint is above" to "which may explain why its midpoint is above"; the earlier data are also about a year older.

9. **[4], title.** Live title is "What I learned analyzing 1K forward deployed engineer jobs". Chiu, H. (2025, November 18; updated 2026, January 25). What I learned analyzing 1K forward deployed engineer jobs. Bloomberry.

10. **[7] and [30], wording.**
    - [7]: "Yet OpenAI's opening for financial services judges success by production adoption, workflow efficiency, risk reduction, revenue impact and evaluation-driven feedback [7]". Or keep the sentence and cite a general OpenAI FDE ad instead.
    - [30]: "an idea that everyone believed in" to "an idea that practitioners were widely urged to adopt".

11. **Reference-list titles and dates.**
    - [5]: add "—and pays more than $188,000" to the title.
    - [22]: "Pay Transparency Act: Guidance on wage or salary information on job postings."
    - [25]: "Canada Revenue Agency. (2025, December 16). Contract formed outside of Quebec."

12. **[1], date (cannot verify).** Use "Palantir. (n.d.). Dev versus Delta: Demystifying engineering roles at Palantir. Palantir Blog. Retrieved December 22, 2026." Restore 2019 only if the author sees the date on the page.

## Claims with no citation

- s8 "Google, Salesforce and the large consultancies, which also use the title": Google is in [5], a Salesforce FDE director is in [4], and Accenture appears in [4] as an example employer. Cite [4, 5].
- s7 "this review found no controlled study": no search is described. Add what was searched and when, or write "the author is not aware of".
- s1 "interview guides are written by people who sell interview coaching" and s4.5 "Most interview guides are second-hand": no source. Add examples or write "many".
- Table 5 note, "Quebec uses its own test of employment status": no source given; not checked.

## Not checked

The 339-opening statistics were outside this task, apart from the Canadian figures above. The headline counts match the author's saved output file.
