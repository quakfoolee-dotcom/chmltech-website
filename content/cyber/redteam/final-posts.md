# Final red team review: Cybersecurity series, Parts 1 to 8

Reviewer: independent final red team. Date: November 30, 2026. No site files were edited.
Scope: built pages post/<slug>.html (rebuilt 21:00, newer than every source file), content/articles/cyber_common.py and cyber_part1..8_article.py, assets/js/cyber1..8.js, assets/css/cyber.css. Served on localhost:8765.
Screenshots, print PDF and test output are in /tmp/rtf1/ (render.json, inter.json, p*_fig*.png, p3_*_stage1..5.png, p*_check/guide/flags.png, p6_print.pdf).

## Verdict

**Ready to publish once N1 is fixed.** N1 is a one-line CSS fix. The rest are Low and can go in the same pass or later. All 47 earlier findings are fixed or knowingly left open. Two are left open: F17 (Low) and the optional part of F21. One fix is complete but added a small new problem (R21's alt text). No number, date or Canadian government fact I checked is wrong as of November 30, 2026.

## New findings

| ID | Part | Sev | Location | Problem | Evidence | Exact fix |
|---|---|---|---|---|---|---|
| N1 | 5, 8 | Medium | assets/css/cyber.css, rule `@media (max-width:600px){... .cy2-opts{grid-column:2} ...}` | The Part 2 phone rule hits every `.cy2-opts`, including the reused ones in the Part 5 MFA check and the Part 8 decision guide. At 600 px and below it pushes the buttons into a forced second column. In Part 5 the system names squeeze to about 87 px (one word per line). In Part 8 the "No" button is clipped at the card's right edge on the questionnaire question, and "Planning to" wraps inside its pill. | Playwright at 390 px: `.cy5-row` computed grid is `86.6px 184.4px`, although its own 760 px rule says `1fr`. Screenshots /tmp/rtf1/p5_390_check.png and p8_390_guide.png. | In that media rule, change `.cy2-opts{grid-column:2}` to `.cy2-row .cy2-opts{grid-column:2}`. |
| N2 | 4 | Low | cyber_part4_article.py fig_swim() alt text | The box was relabelled for R21 ("4. Supplier states the account details themselves"), but the alt text still says "the supplier confirms the change by phone". | Source lines 48 and 81 | Change to: "If confirmed, 4, the supplier states the account details themselves on the call." |
| N3 | 2 | Low | assets/js/cyber2.js label | Controls 5, 2 and 7 all "Partly", with everything else Yes, scores 85% and shows "Strong baseline. Keep testing it." That conflicts with the article's point that these three remove most of the risk. | inter.json p2_partly: ["85%", "Strong baseline. Keep testing it."] | After the `key` check, add a second check: if any of 5, 2 or 7 is "1", show "Close the gaps in multi-factor, updates or backups first". |
| N4 | 1 | Low | cyber1.js read-out vs article bullet | At the default values the calculator says "The IT and legal bill is 33% of the total". The bullet above it says "The IT bill is about a quarter". Both are correct ($60,000 is 26%; with legal, $75,000 is 33%), but a reader sees two different figures. | inter.json p1_def | Bullet: "<strong>The IT bill is about a quarter of the total</strong> (a third with legal costs). ..." |
| N5 | 8 | Low | cyber_part8_article.py CPCSC para 2 | "required at contract award, not during bidding" is followed by "so complete it before bidding". Without the PSPC detail it reads as a contradiction. | PSPC "How to meet Level 1": provide proof of self-attestation and expiry date "to your CanadaBuys profile, and when you submit a bid". | "The guidance also asks you to record the self-assessment and its expiry date in your CanadaBuys supplier profile and when you submit a bid, so complete it before bidding on a contract that requires it." |
| N6 | 6 | Low | assets/js/cyber6.js printed step 2 | The article (F20 fix) says leave machines switched on. The printed plan only says "Do not wipe or rebuild them." | p6_print.pdf | "<b>Isolate</b>: unplug affected devices from the network but leave them switched on. Do not wipe or rebuild them." |
| N7 | 3 | Low | assets/js/cyber3.js arrow ends | Arrows stop 4 px short of the box face, which leaves a visible gap in front of the arrowheads. Flows end at `NODES.nas.x - 4` (box at 320), and restore lines end at `L.y + L.h + 4` (box bottom at 210). Part 4 uses a 2 px offset. The owner is strict about face-to-face arrows. | p3_1280_stage1.png, stage5.png | `cx = NODES.nas.x - 1`; in stage 5 use `V' + (L.y + L.h + 1)` for both restore paths. |
| N8 | 1-8 | Low | cyber_common.py SOURCES | Two links redirect. They still work, but should point at the final address. `dgcguide` goes to https://dgc-cgn.org/product/practical-guide/ (the right guide page). `opc` goes to https://www.priv.gc.ca/en/privacy-topics/privacy-for-businesses/privacy-breaches-at-your-business/gd_pb_201810/. | curl -sIL | Replace both URLs with the final addresses. |

## Verification of earlier findings

Parts 1 to 4 (R1 to R25):

| ID | Status | Note |
|---|---|---|
| R1 | Fixed | "about a quarter"; wages largest; customers almost as much as the IT bill (60,000 vs 57,600). |
| R2 | Fixed | Alt text order is now wages, then incident response, then customers. |
| R3 | Fixed | Intro and Table 3 now say 15% vs 25%, gap narrowing since 2019. |
| R4 | Fixed | "The most common way in is a known weakness." |
| R5 | Fixed | 84% sentence deleted. |
| R6 | Fixed | "In 2023 only about 22%..." |
| R7 | Fixed | The date was removed from the rto label (no wrong date). |
| R8 | Fixed | Now SC Media on Veeam 2024: "backup repositories targeted in 96% of attacks" confirmed by WebFetch. curl gets a Cloudflare 403 (bot block), but the page loads in a browser. |
| R9 | Fixed | New RCMP URL returns 200. |
| R10 | Fixed (different route) | "every three years" is kept, but now cited to the PSPC news release of April 14, 2026 (cpcscnews), which says Level 2 needs "an external cyber security assessment every three years". "Still being developed" was added. This is consistent with Part 8. |
| R11 | Fixed | "to be required in select defence contracts from summer 2026" |
| R12 | Fixed | Part 2 cites lexpert; `dgsi` points at the CAN/DGSI 104 product page. |
| R13 | Fixed | Alberta, Quebec, and B.C. with no mandatory notification. |
| R14 | Fixed | DMARC quarantine/reject wording, plus the look-alike caveat. |
| R15 | Fixed | All Part 3 flows are orthogonal, from right face to left face. The attack path enters the immutable box's left face. Restore lines are orthogonal into the server's bottom face, and the label is clear of the lines. See N7 for the small gap. |
| R16 | Fixed | "Exposed: updates, multi-factor, backups missing" when any of 5, 2 or 7 is No. See N3 for "Partly". |
| R17 | Fixed | The article paragraph explains version history, and the caption says "can no longer be relied on". |
| R18 | Fixed | Roles corrected. |
| R19 | Fixed | |
| R20 | Fixed | A "Swipe the figure sideways" hint shows on figcaptions at 640 px and below. All figures have min-width above 342 px, so every one does scroll. |
| R21 | Fixed but new problem | Branch now leaves the right vertex; step 4 relabelled. The alt text was not updated (N2). |
| R22 | Fixed | Shield moved to the bottom left, clear of the title. |
| R23 | Fixed | 1010 Mbps shows as "1.01 Gbps". |
| R24 | Fixed | Control 8 is under Protect (figure and alt text). |
| R25 | Fixed | |

Parts 5 to 8 (F1 to F22):

| ID | Status | Note |
|---|---|---|
| F1 | Fixed | Matches GC guideline s. 2.3.1 (modified 2025-05-23). |
| F2 | Fixed | Matches the Cyber Centre page (StatCan 2018 survey, 2017 data). |
| F3 | Fixed | The DGC page reads "Edition 1.1 ... Published 2021, Reaffirmed 2024, Revised 2026". |
| F4 | Fixed | Article and JS both say case by case after checking scope. |
| F5 | Fixed | See N5 for a wording tidy-up. |
| F6 | Fixed | |
| F7 | Fixed | B.C. row adds that PIPEDA can still apply. |
| F8 | Fixed | All "Not used" gives "–" and "No systems marked as in use". |
| F9 | Fixed | 7 of 10 with the core three missing shows the condition-of-cover message. |
| F10 | Fixed | |
| F11 | Fixed | nw columns wrap at 640 px and below. The tallest phone row is now 415 px (was 677). |
| F12 | Fixed | "(partly)" markers plus a note under the table. |
| F13 | Fixed | |
| F14 | Fixed (different route) | Reworded to the future tense ("is to be required"), cited to cpcscnews. |
| F15 | Fixed | |
| F16 | Fixed | Article and JS. |
| F17 | **Not fixed** | "All forms improve security" is still cited only to ITSAP.30.030 (mfaguide). WebFetch confirms that page does not say it. Fix: "All forms improve security,[base] and the Cyber Centre strongly recommends phishing-resistant methods based on the FIDO standard (passkeys and security keys).[mfaguide]" |
| F18 | Fixed | |
| F19 | Fixed | |
| F20 | Fixed | In the article; the printed sheet still lacks it (N6). |
| F21 | Not applied (optional) | Acceptable as is. |
| F22 | Fixed | Hint under the print button. |

## What I checked and found correct

- **Canadian government facts as of Nov 30, 2026.**
  - CPCSC (program overview issued 2026-04-14, modified 2026-09-29): Level 1 is an annual self-assessment of 13 controls. Level 2 is 98 controls, external assessment plus annual affirmation. Level 3 is 130+ controls, assessed by National Defence. Levels 2 and 3 are under development. All 13 IDs and names in Part 8 match exactly.
  - PSPC Level 1 page: required at contract award, not during bidding; the online tool is optional; CMMC is accepted case by case.
  - April 14, 2026 release: required in select defence contracts from summer 2026.
  - CAN/DGSI 104: published 2021, reaffirmed 2024, revised 2026.
  - CyberSecure Canada: voluntary; ISED stopped being the program authority on March 31, 2023.
  - GC MFA guideline and the Cyber Centre's 87% (2017 data) figure both check out.
  - B.C. PIPA still has no mandatory breach notification (Fasken April 2026: only the public-sector FIPPA Bill 9 was proposed). Alberta PIPA reform is still at consultation.
- **Sophos 2025.** 32% / 23% / 19% / 18%; backup recovery at a six-year low.
- **Source links.** All 40 SOURCES entries resolve. Most return 200. canada.ca and sophos.com time out from this sandbox's network, but all were fetched and confirmed with WebFetch. McCarthy returns 429 (rate limit) and SC Media 403 (Cloudflare); both are bot blocks, not dead pages. No 404s and no redirects to a home page.
- **Citations.** Numbered in order of first use on all 8 pages. Each source count equals its unique citation count (6, 13, 6, 8, 7, 7, 5, 11). No orphan sources.
- **Series list, links and consistency.**
  - The series list is correct on every page: 8 parts, the current part in bold with "(this article)" and no self-link, the others linked.
  - Every internal link resolves.
  - No contradictions between parts on CPCSC, CyberSecure Canada, privacy rules or baseline control numbers.
- **Arithmetic.**
  - Part 1: Python and JS agree, $228,651 total and $28,581 per day. Buckets are 29,491 / 66,560 / 60,000 / 15,000 / 57,600. Slider extremes give no NaN or negatives (minimum $66,560 with outside costs at 0; maximum $18.3M).
  - Part 3: Python and JS agree, cloud 59.6 h (2.5 days), local 16.8 h (17 hours), "misses your target by 36 hours", 32 GB per hour. Extremes range from 1 min to 930.9 days.
- **Rendering (Chrome, Playwright, 1280 and 390 px).**
  - No console errors, failed requests or page-level horizontal scroll on any page.
  - Figures were checked visually. Part 1 Fig 1 and 2, Part 2 Fig 1, Part 3 Fig 1, Part 5 ladder and Part 6 seven steps are all readable, with straight or right-angle arrows from face to face and no arrow over a label.
  - Part 4 swim lane: right-angle elbows from face to face. "Confirmed" leaves the right vertex and "Not confirmed" the top vertex. No label overlap.
  - Part 3 animation: all 5 stages render, aria-selected updates, and the captions are correct.
- **Interactives.** All work:
  - Part 1 calculator.
  - Part 2 self-check (all-Yes message, key-control "Exposed" label).
  - Part 3 calculator.
  - Part 4 flags toggle with aria-expanded.
  - Part 5 check (all n/a, all passkey, mixed).
  - Part 6 print: one window.print call; HTML is escaped; only the sheet prints; one page.
  - Part 7 checklist (0, 1, 7, 9 and 10 ticks).
  - Part 8 guide (5 combinations).
- **Writing.** Canadian spelling throughout ("defense" appears only in "U.S. Department of Defense"; "licence" is used as a noun). Vancouver appears and Burnaby does not. Plain English. No copied sentences; quoted fragments are under 15 words.

## Summary

All earlier High and Medium findings are fixed. Of the 47, 44 are fully fixed, 2 Lows are open (F17 and the optional F21), and 1 fix added a small new problem (R21's alt text). There is one new Medium: N1, a CSS rule that squeezes the Part 5 and Part 8 widgets on phones and clips a Part 8 button. There are seven new Lows (N2 to N8). Facts, dates, links, citations, arithmetic and the other interactives check out. Ready to publish after N1; the Lows can go in the same pass.
