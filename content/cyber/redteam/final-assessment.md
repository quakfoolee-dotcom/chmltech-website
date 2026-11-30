# Final red-team review: Cyber Readiness Assessment

Reviewer: independent final red team (did not build the page). Date: 2026-11-30. No site files were edited.

Scope: `cyber-readiness-assessment.html`, `content/gen/cyber_assess_page.py`, `assets/js/cyber-assess.js` (V2 status rules), `assets/css/cyber-assess.css`, `assets/js/main.js` (submit and fallback), `content/worker/chmltech-report-worker.js` (V28).

Evidence is in `/tmp/rtf2/`:
- Logic run: `logic.txt`.
- UI log: `ui_log.txt`.
- Screenshots: `d1280_*`, `m390_*`, `d_res_NN.png`, `m_res_NN.png` and `*_dial0.png`.
- PDFs: `pdf_{best,mixed,unsure,worst}.pdf`, with page renders `pdf_*-N.png`, `hi_*.png` and contact sheets `pdfsheet_*.png`.
- Result and report text: `*_results.txt` and `*_report.txt`.

Test scripts are in `/tmp/rtf2s/` (`logic.py`, `ui.py`, `shots.py`, `pdf.py`).

## Verdict

**Ready to publish after the fixes listed below.** These are N-01 (High) plus the Medium items N-02, N-03 and N-05. N-04 and N-13 should follow within days of launch.

The earlier round's six blockers are resolved. Specifically:
- Key-failure logic now works, and every key question at its worst answer turns its control into a Gap.
- CPCSC false gaps and the "Not sure" masking are fixed.
- Coverage is much better: n1, n2, c5, m2, g5, g6, o4, o5, l1, a7, m1b and ph1b were added.
- The CyberSecure Canada and privacy text is accurate.
- Clarity is masked.

The maths is correct:
- All-best answers give 100, Strong, 14/14, 13/13 and 5/5.
- Baseline-minimum answers give 88, with every control In place.
- All-worst answers give 0 with every control a Gap.
- All "Not sure" answers give 0 with every control Not sure.

There is no NaN or undefined anywhere, and there is no horizontal scroll at 1280 or 390 px.

One status error of the same kind as F-01 remains (N-01): baseline control 3.9 shows In place with no DNS firewall and no separate guest Wi-Fi. Fix it before claiming alignment with the Government of Canada baseline.

## Sources checked (as of 2026-11-30)

| Ref | Source | Relevant content |
|---|---|---|
| S1 | cyber.gc.ca Baseline Cyber Security Controls for SMOs, V1.2 (modified 2020-02-18) | Sections: 1 Introduction, 2 Organizational Controls, 3 Baseline Controls, 4 Summary.<br>OC.1–OC.5.4: OC.1 says "less than 499" while §2.1 says "less than 500" (the source is inconsistent).<br>Titles 3.1–3.13 match the page.<br>BC.3.1: anti-malware that updates and scans. BC.3.2: software firewalls.<br>BC.4.1: default passwords, unneeded features.<br>BC.6.1: "invest in … awareness and training".<br>BC.7.1/7.2: backups encrypted with restricted access; long-term backups **must be offline**.<br>BC.9.1–9.8: firewall, **DNS firewall (9.2)**, VPN 2FA, **WPA2 (9.4)**, **never connect public Wi-Fi to corporate networks (9.5)**, POS isolation, DMARC, email filtering.<br>BC.10.1–10.5: 10.5 says cloud admin accounts use 2FA and **differ from internal administrator accounts**.<br>BC.11.1: OWASP ASVS L1 in the body, "OWASP top 10" in Annex A.<br>BC.13.1/13.2. |
| S2 | PSPC CPCSC Program overview (modified 2026-09-29) | 13 controls; IDs and names match the page exactly, including "Multifactor authentication". Level 1 is an annual self-assessment, launched April 2026. Level 2 has 98 controls; Level 3 has 130+. The controls come from ITSP.10.171. |
| S3 | PSPC "How to meet Level 1" (modified 2026-09-29) | The online tool is optional ("its use is encouraged"). Proof of attestation and its expiry date go to the CanadaBuys profile. "Level 1 self-assessment will be required **at contract award, and not during the bidding process**" (another part of the same page says "when you submit a bid"). MFA is required for privileged accounts and systems holding Specified Information. |
| S4 | PSPC Level 1 criteria (modified 2026-04-22) | 03.05.03 covers privileged **and** non-privileged accounts. 03.10.07 covers enforcing entry and exit points. 03.13.01 covers monitoring external interfaces. 03.14.02 covers malicious-code protection at entry and exit points. |
| S5 | ISED CyberSecure Canada (modified 2025-09-24) | ISED has not been the program authority since 2023-03-31; the page points to the SCC. |
| S6 | Osler, "practical approach … validation programs" | Current edition is CAN/DGSI 104:2021 / Rev 1:2024 (Dec 2024). It has **two levels**, leadership and accountability controls, Annex B risk assessment and Annex C vendor questionnaire. It does **not** mention logging, POS or financial systems. |
| S7 | nhimg.org CyberSecure Canada guide (secondary) | The only public source found for "log management" and "POS and financial systems" as additions in CAN/DGSI 104. |
| S8 | McCarthy Tétrault, 2026 Data Breach Insights Pt 3 (2026-05-07) | PIPEDA: RROSH, report to the OPC, record every breach for 24 months. AB PIPA: report to the Commissioner; notify individuals only when the Commissioner directs. BC PIPA: no mandatory reporting; the Commissioner encourages voluntary reporting. QC: "risk of serious injury"; register of all incidents kept 5 years. |
| S9 | Lawson Lundell (BC Bill 9, 2026) | Amends FOIPPA only (first reading Feb 26, 2026); no change to PIPA breach rules. |
| S10 | DLA Piper (2026-06-17) | Bill C-36 (Protecting Privacy and Consumer Data Act) had first reading June 15, 2026. It would replace PIPEDA Part 1 **if passed**; until then PIPEDA applies. **Watch item.** |

## Findings (new)

| ID | Sev | Location | Problem | Evidence | Exact fix |
|---|---|---|---|---|---|
| N-01 | **High** | `Q.p1` (`f: 2, key: 1, cm: 2`) and `judge()` | Baseline 3.9 shows **In place** when the only edge protection is "A business firewall". That answer means no DNS firewall (BC.9.2) and no separate guest Wi-Fi (BC.9.5). The floor of 2 was set for CPCSC 03.13.01 but is also used for the baseline. WPA2/WPA3 (BC.9.4) is not asked anywhere. | `logic.txt`: `business fw only (no DNS filt, no guest wifi) {"o": 100, "bc": [] …}` (all In place, score 100). | Separate the key floor from the "met" floor. In `judge()`: `if (o[2] < minOf(q)) { fail++; if (keyOf(q) && o[2] < (q.kf != null ? q.kf : minOf(q))) keyfail++; }`. Set `p1: { …, f: 3, kf: 2, key: 1, cm: 2 }`, which gives firewall-only = "Partly in place" for 3.9 and still meets 03.13.01. Change the top option to `['full', 'A business firewall, DNS filtering, WPA2 or WPA3 Wi-Fi and a separate guest Wi-Fi', 3]`. |
| N-02 | Medium | `finish()` L342; `AREAS` L24; generator `AREAS` | (1) F-22 is fixed only in the report text: the UI still shows "**Baseline controls organizational controls**". (2) After F-10 removed `d1.bc`, no "Email and payment fraud" question maps to control 6, yet the label still says "Baseline controls 6, 9" in the UI, the report and the "What it checks" card. | Screenshots `d_res_00.png`, `m_res_00.png`; `logic.txt` "UI area labels". | In `finish()`: `'<small>' + (A.k === 'gov' ? 'Organizational controls' : 'Baseline controls ' + A.ctl) + '</small>'`. Set `pay.ctl = '9'` in JS and `'9'` in the generator's `AREAS` (Email and payment fraud). Optionally set `acc.ctl = '5, 9, 12'` and `sup.ctl = '5, 10, 11, 12'` so they match the mappings (a2b→9, g6→5, g2→12). |
| N-03 | Medium | `makePdf()` `para()` L431–435 | When a paragraph triggers a page break, `room()` → `head()` sets the font to 8.5 pt normal. The first lines on the new page are then drawn in the header font: smaller, and bold is lost on headings. | `hi_best-3.png`: "In place: Endpoint detection with alerts" is visibly smaller than the next bullets. | In `para()`, after `room(lh * lines.length + 1);` add `doc.setFontSize(size); doc.setFont('helvetica', o.bold ? 'bold' : 'normal');`. Do the same after the `room(6)` calls before `textWithLink`, which already set their own size; check them. |
| N-04 | Medium | `privacy.html` vs. FAQ "What happens to my answers?" | The report (all answers plus the PDF) goes through a Cloudflare Worker and is emailed by **Resend**, and Cloudflare Turnstile runs on the form. None of these is named on the privacy page. Web3Forms and Clarity are named. | `grep Resend\|Cloudflare\|Turnstile privacy.html` → none. | Add to privacy.html's processor list: "**Cloudflare** (Turnstile bot check and our report service) and **Resend** (email delivery) process the report you request from our assessment tools, including your answers, to email it to you and to us." |
| N-05 | Medium | Results `#cy-std` CAN/DGSI 104 paragraph; `l1.act.y`; `o5.act.y`; DG labels | "Adds requirements in areas such as leadership, risk assessment, **logging and payment and financial systems**, at two levels" and "CAN/DGSI 104 adds log management". Leadership, risk assessment (Annex B), vendor questionnaire (Annex C) and two levels are publicly supported (S6). Logging and POS/financial systems rest only on a secondary blog (S7). It is a paid standard, so this cannot be verified here. | S6, S7. | Either confirm against a purchased copy of CAN/DGSI 104:2021/Rev 1:2024 and keep the text, or soften it. Results text: "…is built on the baseline controls above and, at two levels, adds requirements such as leadership and accountability, a cyber security risk assessment and supplier security. This is an indicative check of related areas, not a gap assessment against the standard." `l1.act.y`: "Logs show how an attacker got in; log management is a common certification and insurer requirement." Keep the DG rows, labelled "indicative". |
| N-06 | Low | `duties()` L290; FAQ "Is it the official CPCSC self-assessment…" | (1) "complete it before you bid": PSPC says Level 1 is required "at contract award, and not during the bidding process", although the same page also says "when you submit a bid". (2) The FAQ says "usually with the government's online tool"; PSPC says the tool is optional but encouraged. | S3. | duties: "…recorded in your CanadaBuys supplier profile. It is required at contract award; completing it before you bid avoids delays." FAQ: "…suppliers attest that they meet all 13 controls (PSPC's online self-assessment tool is optional but encouraged) and add the proof and expiry date to their CanadaBuys supplier profile." |
| N-07 | Low | `Q.c2` | "Offline **or immutable**" (`yes` = 2, which meets `f: 2`) is accepted for BC.7.2. The baseline says long-term backups **must be offline**. Immutable storage is a reasonable modern equivalent, but this is a reinterpretation, not the baseline as written. | S1 BC.7.2; `logic.txt` "offline-or-immutable, no own login" → 3.7 In place. | Add to the hint: "The Cyber Centre baseline asks for long-term backups to be kept offline; an immutable copy with its own login is a widely used equivalent." Or score an immutable-only copy as 2 and require an offline copy for 3. |
| N-08 | Low | `Q.g6` | BC.10.5 asks that cloud admin accounts **differ from internal administrator accounts**. The question asks about "separate from everyday accounts", which is BC.12.2. | S1. | `q: 'Do cloud admin accounts use multi-factor, and are they separate from your everyday accounts and from your internal (on-site) admin accounts?'` |
| N-09 | Low | `standards()` / `finish()` header "x of 14 in place" | An N/A control ("Not assessed", e.g. 3.11 with no website, or 03.01.22) counts against the total. A fully compliant firm with no website sees "13 of 14" and "12 of 13". | `logic.txt` "all N/A". | `var bcN = S.bc.filter(c => c.st !== 'na').length;` and show `S.bcMet + ' of ' + bcN + ' that apply'`. Do the same for CPCSC and DG in the UI and in `report()`. |
| N-10 | Low | `Q.a2b` `cp: ['03.05.03']`, `bc: [5, 9]` | Online banking MFA is mapped to CPCSC 03.05.03 and baseline 3.9. A bank portal is not part of the CPCSC system scope, and BC.9.3 is VPN 2FA. A firm with full MFA everywhere but no MFA on its bank portal gets a 03.05.03 Gap. | S3, S4, S1. | Split the banking question (`a2c`, `bc: [5]`, no `cp`). Or keep a2b but change the hint to say banking does not count toward CPCSC. Minimum fix: remove `9` from a2b's `bc` only if banking stays in the question. |
| N-11 | Low | `Q.e1` `f: 3, key: 1` | BC.6.1 only says "invest in … awareness and training". "Once, when they start" makes 3.6 a **Gap**. That is above the baseline, against the F-08 principle. | S1 BC.6.1. | `e1: { …, f: 3, kf: 1 }` (requires N-01's `kf`), which gives "Partly in place" rather than Gap. |
| N-12 | Low | Intro `.as-stepline` (generator L~100) | The intro lists 10 steps. The wizard has 12 (13 with Plant): "Your IT" and "Media and premises" are missing. | `ui_log.txt` "Step 1 of 12". | `<li>Your business</li><li>Your IT</li><li>Leadership</li><li>Accounts</li><li>Updates</li><li>Network</li><li>Media and premises</li><li>Backups</li><li>Payments</li><li>People</li><li>Readiness</li><li>Suppliers and AI</li>` |
| N-13 | Medium | Worker V28 L73 (F-19 carry-over) | The hostname check is `if (tv.hostname && …)`, so a siteverify response with no hostname passes. There is still no per-IP or per-recipient rate limit and no PDF content check. The worker can still mail an arbitrary PDF to any address from `reports@mail.chmltech.com`. | Code read. | `if (!tv.hostname \|\| !hosts.includes(tv.hostname)) return json({ ok: false, error: 'verification failed' }, 403, ch);` Add the Cloudflare Rate Limiting binding (`env.RL.limit({ key: ip + '\|' + email })`, 3 per hour), and reject PDFs containing `/JavaScript`, `/Launch` or `/EmbeddedFile`. |
| N-14 | Low | Clarity on this page | `data-clarity-mask="true"` on `#cy` hides text and input values. Clarity still records click positions and heatmaps, and question and option positions are fixed, so answers are inferable from replays. This cannot be confirmed on localhost. | Code read; Clarity masking behaviour. | Preferred: drop `{clarity}` from this page in the generator. Otherwise, after launch, open one Clarity recording of the page and confirm nothing is readable. Then soften the intro "are not stored" to "are scored in your browser and not saved by us". |
| N-15 | Low | `Q.b3` → 03.14.01 (min 3) | "A few, kept off the network or isolated" makes **Flaw remediation** a Gap. Unsupported components are 03.16.02, which is not a Level 1 control, so isolating them is defensible. | S2. | `b3.cm = 1`. |
| N-16 | Low | `Q.p2.act.t` | The action title mentions only card terminals, but the question (and the DG row) also covers banking and payroll computers. | Code. | `t: 'Separate card terminals, point of sale and banking or payroll computers from general office use'`. In `h`, add "use a dedicated computer or browser profile for banking and payroll". |

## Verification of F-01 to F-32

| ID | Status | Evidence |
|---|---|---|
| F-01 | **Fixed, but a new problem (N-01)** | d3 none and d3 filtering only → 3.9 Gap. p2 no → Gap. h1 no → Gap. c2 no → 3.7 Gap. c3 never → Gap. Every `key` question at its worst answer gives a Gap (`logic.txt` "worst …" lines). p1 firewall-only still shows 3.9 In place (N-01). |
| F-02 | Fixed | AV → 03.14.02 In place. Business firewall → 03.13.01 In place. Leavers within a week → 03.01.01 In place. m1/m1b are split and 03.08.03 is mapped only to m1b. b2 is no longer mapped to 03.13.01; h1 → 03.13.01. |
| F-03 | Fixed | Manual updates with EOL unsure → 03.14.01 **Gap**, 3.2 Gap. |
| F-04 | Fixed | The FAQ now says "checks the key requirements of each control, not every sub-requirement" and that some questions go beyond the standards. |
| F-05 | Fixed | The duties text names CAN/DGSI 104 and the SCC, says "plus some additional requirements" and "Ask your customers whether they accept it". The "federal certification" and "recognized answer" wording is gone (grep). |
| F-06 | Fixed (residual N-14) | `data-clarity-mask="true"` is on `#cy`, and the FAQ discloses Clarity masking and the Web3Forms fallback. |
| F-07 | Fixed | The text is province-aware; BC, AB, QC and the PIPEDA wording match S8 (May 2026), and the employee-records caveat appears for `emp` only outside AB/BC/QC. Watch Bill C-36 (S10). |
| F-08 | Fixed | b1 auto, b4 AV and f2 "decided, wrote down why" (= 3) all count as met. The baseline-minimum run shows all In place. |
| F-09 | Fixed | a2 (admin, no N/A) and a2b (remote and banking, with N/A) are split. INS shows "– Not applicable" for N/A, with the visually hidden text "not applicable". |
| F-10 | Fixed | o2→OC; w1 has no bc; b5→[8]; d1 has no bc. Side effect: the pay area label is wrong (N-02). |
| F-11 | Fixed | g4 has a middle option and the OWASP Top 10 wording. g2 and h2 have a "part" option. |
| F-12 | Fixed | No plan column is ever empty in any run. The unknown line plus "Confirm the remaining answers…" appear when more than 3 answers are unknown. The PDF and text match the UI. |
| F-13 | Fixed (minor gap) | ph1 → 03.10.01 and ph1b → 03.10.07. Physical access logs and output devices are not asked (acceptable). |
| F-14 | Fixed | a7 → 03.01.01 and BC 12. Monitoring of account use is still not asked (l1 could also map to 03.01.01). |
| F-15 | Fixed | n1, n2, c5, m2, g5, g6 and o4 were added. Remaining gaps: BC.9.4 (N-01), BC.5.2 and BC.12.4 (minor). |
| F-16 | Fixed | Titles and 3.x numbering match S1, and "Section 2: Organizational controls" matches S1. |
| F-17 | Fixed (claims need N-05) | DG table, l1, o5 and the extended p2 were added; the table is labelled "indicative". |
| F-18 | Fixed (wording N-06) | The FAQ mentions CanadaBuys and SCC accreditation. |
| F-19 | **Partly fixed** | The Turnstile hostname check was added, but it is bypassed when hostname is absent. No rate limit or PDF check (N-13). |
| F-20 | Fixed | The FAQ names the Web3Forms fallback, and privacy.html lists Web3Forms. |
| F-21 | Fixed | `.cy-st.na{color:#5A6475}` (about 5.9:1). |
| F-22 | **Partly fixed** | The report text is fixed, but the UI still shows "Baseline controls organizational controls" and pay shows "6, 9" (N-02). The OT label "7, 9, 12" is correct. |
| F-23 | Fixed | No actions and no unknowns gives the "Keep testing it…" text (the all-best run). |
| F-24 | Fixed | `m_dial0.png` / `d_dial0.png`: no dot at 0. |
| F-25 | Fixed | A long name and company are truncated with "..." inside the navy box (`hi_unsure-1.png`). |
| F-26 | Fixed | The CTA box sits with section 10 in every PDF (3, 5, 6 and 5 pages), with no orphan "Weeks" headings. New font glitch at page breaks (N-03). |
| F-27 | Fixed | Toggling ot changes "Step 2 of 12" to "Step 2 of 13" immediately, and one `aria-current="step"` remains. |
| F-28 | Fixed | Every fieldset with a hint has a valid `aria-describedby`. `#cy-qcount` and `#cy-left` no longer have `aria-live`, and focus goes to `#cy-qcount` on each step. |
| F-29 | Fixed (mostly) | `evaluate`, `judge` and INS guard `!o`. `lab()` for multi-select still dereferences `opt(k,x)[1]`; this is only reachable via the test hook. |
| F-30 | Fixed | ot = 'u' adds "Is any production equipment … connected to a network?" to Things to find out and to the plan's "Find out" line. |
| F-31 | Fixed | "fewer than 500 employees (the Cyber Centre's definition…)" matches S1 §2.1. |
| F-32 | Fixed | "Multifactor authentication" matches S2. |

## Coverage matrix

### Cyber Centre baseline V1.2

Status rule: a key question below its floor gives a Gap; any other question below its floor gives Partly in place.

| Control | Questions (key in bold) | Floors | Adequate | Notes |
|---|---|---|---|---|
| OC (OC.1–OC.5) | o1, o2, o3, o4 (+ emp for OC.1) | 3 each | yes | OC.1 via emp bands (≤499). OC.2 and OC.4 via o4. OC.3 via o3. OC.5.1 and 5.2 via o1. OC.5.4 via o4. OC.5.3 (staffing) is not asked (minor). |
| 3.1 Incident response plan | **f1**, f2, f3 | 2, 2, 1 | yes | 1.1/1.2 via f1 (paper, contacts). 1.3 via f2 (the documented decision now scores 3). |
| 3.2 Automatic patching | **b1**, **b2**, b3 | 2, 3, 3 | yes | 2.1 via b1/b2; 2.2 via b3. |
| 3.3 Security software | **b4**, n2 | 2, 3 | yes | 3.1 AV is enough (F-08); 3.2 via n2. |
| 3.4 Secure configuration | **n1** | 3 | yes | 4.1 is covered. |
| 3.5 Strong authentication | **a1**, **a2**, **a2b**, a5, **g6** | 3 | yes | 5.1 and 5.3 are covered. 5.2 (no forced password changes) is not asked (minor). Banking in a2b is a stretch (N-10). |
| 3.6 Awareness training | **e1**, e2 | 3, 1 | yes (strict) | e1 Gap for one-time training is above the baseline (N-11). |
| 3.7 Backup and encrypt | c1, **c2**, **c3**, c4, c5, h3 | 2, 2, 2, 1, 3, 3 | yes | 7.1 via c1/c3. 7.2 via c2 (offline *or* immutable, N-07) and c5. |
| 3.8 Secure mobility | b5, b6, m2 | 3 | yes | 8.1, 8.3, 8.6 and 8.7 via m2; 8.4 via b5; 8.2 and 8.5 via b6. |
| 3.9 Perimeter defences | **p1**, **p2**, **a2b**, **d3**, **h1**, h2 | 2*, 3, 3, 3, 3, 3 | **partial** | 9.1 via p1; 9.3 via a2b; 9.6 via p2; 9.7/9.8 via d3. **9.2 DNS firewall and 9.5 guest Wi-Fi do not affect the status** (p1 floor 2), and **9.4 WPA2 is not asked** (N-01). |
| 3.10 Cloud and outsourced IT | g1, **g2**, g5, **g6** | 3 | yes | 10.1 and 10.3 via g5; 10.2 via g2/g5; 10.5 via g6 (wording, N-08). 10.4 secure communications is not asked (minor). |
| 3.11 Secure websites | **g4** | 3 | yes | OWASP Top 10 matches Annex A. N/A shows "Not assessed". |
| 3.12 Access control | **a3**, **a4**, a6, a7, **g2**, h2 | 3, 2, 3, 3, 3, 3 | yes | 12.1 and 12.2 via a3; 12.3 via a4/a7. 12.4 is not asked (it is a "consider" item). |
| 3.13 Portable media | **m1**, **m1b** | 3 | yes | 13.1 via m1; 13.2 via m1b. |

### CPCSC Level 1 (minimum is 3 unless shown)

| Control | Questions | Minimum | Adequate | Notes |
|---|---|---|---|---|
| 03.01.01 Account management | a4, a7 | a4 2 | yes | Expired and inactive accounts are covered; monitoring is not. |
| 03.01.02 Access enforcement | a3 | 3 | yes | A least-privilege admin proxy. |
| 03.01.20 Use of external systems | b6, g2 | 3 | yes | "Personal devices with some rules" is a Gap; strict but defensible. |
| 03.01.22 Publicly accessible content | w1 | 3 | yes | |
| 03.05.01 User identification and authentication | a6 | 3 | yes | |
| 03.05.02 Device identification and authentication | b6 | 3 | yes (proxy) | |
| 03.05.03 Multifactor authentication | a1, a2, a2b | 3 | yes | Privileged and non-privileged accounts (S4). The banking element is outside the CPCSC scope (N-10). |
| 03.08.03 Media sanitization | m1b | 3 | yes | |
| 03.10.01 Physical access authorizations | ph1 | 3 | yes | |
| 03.10.07 Physical access control | ph1b | 3 | yes | Logs and output devices are not asked (minor). |
| 03.13.01 Boundary protection | p1, h1 | p1 2 | yes | |
| 03.14.01 Flaw remediation | b1, b2, b3 | b1 2 | yes | b3 "isolated" is a Gap; strict (N-15). |
| 03.14.02 Malicious code protection | b4 | 2 | yes | |

The 13 IDs and names were verified exactly against PSPC (S2).

### CAN/DGSI 104 additions (indicative)

| Row | Questions | Public support |
|---|---|---|
| Leadership and accountability | o5, o1 | yes (S6) |
| Cyber security risk assessment | o3 | yes (S6, Annex B) |
| POS and financial systems separate | p2 | secondary only (S7); see N-05 |
| Log management | l1 | secondary only (S7); see N-05 |
| Supplier and cloud provider security | g5, g2 | yes (S6, Annex C) |
| "Two levels" | text | yes (S6) |

## Accuracy check of regulatory text (as of 2026-11-30)

- **PIPEDA**: the RROSH test, report to the OPC, tell individuals as soon as feasible, record every breach for 24 months. Correct (S8). Bill C-36 is not law (S10); recheck before any later edit.
- **Alberta PIPA**: report without unreasonable delay; the Commissioner can require notification of individuals. Correct (S8). No 2026 amendment found; consultation only.
- **BC PIPA**: no mandatory notification; voluntary reporting is encouraged; PIPEDA can apply across borders. Correct (S8, S9).
- **Quebec Law 25**: promptly notify the CAI and individuals of incidents presenting a risk of serious injury; keep a register. Correct (S8). The register period of 5 years is not stated on the page, which is acceptable.
- **PCI DSS**: the processor contract requires it, and hosted pages or terminals reduce scope. Correct and not overstated.
- **CyberSecure Canada**: run under the SCC, certification by accredited bodies, against CAN/DGSI 104. Correct (S5, S6).
- **CPCSC**: annual self-assessment, 13 controls, CanadaBuys. Correct, apart from the timing and tool wording (N-06).

## Functional, visual and accessibility results

- **Click-through at 1280 and 390 px.** Every step renders, and Next stays disabled until each step is complete.
  - Back keeps answers (6 checked).
  - "None of these" is exclusive both ways: `['none']` → `['emp']`.
  - The step count changes from 12 to 13 when ot = Yes.
  - The last button reads "See my results"; focus moves to `#cy-result`.
  - Start again resets the answers, the name field and the step count.
  - `scrollWidth` equals the viewport at every step and in the results with all `<details>` open; no element overflows.
- **Results screenshots** (`d_res_00`–`04`, `m_res_00`–`07`): the layout is clean and the badges are readable. The insurer checklist uses ✓, ✗ and – with visually hidden text.
- **PDFs.** Sections are numbered 1–10 (best) and 1–12 (unsure, worst) in order. No cut text, no NaN, undefined or null, and the long name and company are truncated correctly. The only defect is the font glitch at page breaks (N-03).
- **Console.** The only errors are Turnstile 110200 on localhost, which is expected.
- **Accessibility.** Fieldset and legend are used for every question, and the hints are linked with `aria-describedby`. The dial has `role="img"` with an `aria-label`. Badge contrast passes AA.

## Summary

Of the 32 earlier findings, 28 are fixed, 3 are partly fixed (F-19 worker hardening, F-22 UI area labels) or fixed with a new issue (F-01, which leads to N-01), and the rest are verified. The page now matches the Cyber Centre baseline V1.2, CPCSC Level 1 (IDs and names exact) and the current privacy laws in BC, AB, QC and federally.

Before publishing:
1. **N-01**: 3.9 is In place without a DNS firewall or guest Wi-Fi separation. Add the `kf` key floor, set `p1.f = 3` and add WPA2/WPA3 to the top option.
2. **N-02**: fix the UI area labels ("Organizational controls"; pay → "9").
3. **N-03**: fix the PDF font reset after a page break.
4. **N-05**: soften or confirm the CAN/DGSI 104 "logging and POS/financial" claims.

Soon after launch: N-04 (name Cloudflare and Resend on the privacy page) and N-13 (fail-closed hostname check and rate limiting in the worker). The Low items are polish.
