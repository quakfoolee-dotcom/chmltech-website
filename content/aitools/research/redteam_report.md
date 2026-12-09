# Red team review: "Agentic Development Environments" (T1039–T1054) on ai-tools.html

Reviewed 2026-12-09. Sources: vendor homepages, pricing pages and docs fetched live; licences read from raw.githubusercontent.com (the GitHub API was blocked). I edited no file in /home/claude/chmltech-website. Screenshots are in /home/claude/ade_research/shots/. Fetched page text is in /home/claude/ade_research/fetch/.

## Summary, ranked by severity

| # | Severity | Tool / area | Finding |
|---|---|---|---|
| 1 | HIGH | Conductor (T1045) | The claim "Conductor Cloud is shutting down" is out of date. The announcement now shows that sentence struck through (`<del>`) and adds "Plans have changed! We'll still be developing Conductor." The homepage promotes Conductor Cloud (microVMs, multiplayer), and the changelog shows cloud work up to v0.104 (Dec 4, 2026). The wrong text appears in two public places in the drawer: the badge note and "Data in Canada". |
| 2 | HIGH | JetBrains Air (T1053) | The $20 Business "AI seat" is an optional org-wide governance plan (policies, BYOK management, ACP agents, MCP). It is not what a developer pays to use Air. Basic is free, and usage is paid through your own subscription/key or JetBrains AI credits. The drawer shows "Cost per output $20 per seat per month", which feeds the scorecard median. |
| 3 | MEDIUM | Scorecard "Typical entry $20 from 5 prices" | The 5 prices are Polyscope 8.25, Vicoa 12, Paradev 20, Nimbalyst 20 and Air 20. Air's price is wrong (#2). Nimbalyst Teams is "free during beta", so nobody pays its $20 today. With Air removed the median is $16; with Nimbalyst also removed it is $12. |
| 4 | MEDIUM | Canada check | 11 ADE tools were added to the "can keep your data in Canada (self-host)" count. That count went from about 50 to 61 of 99, and the headline uses it. These are local desktop orchestrators: the code and prompts still go to Anthropic, OpenAI and other agent providers, mostly US-hosted. Each canada_note says so, but the headline and the scorecard ("11 self-host") imply Canadian residency. Tools with the same local architecture (Vicoa, Polyscope, AgentsRoom, Conductor local) were marked "unknown", so the treatment is also inconsistent. |
| 5 | MEDIUM | Xum (T1051) | The website URL is out of date: https://mux.coder.com/ redirects to https://xum.cdr.dev/ (so does xum.coder.com). The drawer shows "Visit mux.coder.com". |
| 6 | LOW | DAEX (T1052) | The status note says "iOS app via TestFlight". The README says the iPhone app is on the App Store; TestFlight is only for DAEX Beta. |
| 7 | LOW | Public wording | The badge notes (shown publicly for Renamed/Acquired/Sunsetting tools) contain disambiguation notes written for researchers: "Not Apache Superset (BI)", "Not the Conductor SEO platform", "repo moved from github.com/arul28/ADE to arul28/DAEX", "superset.sh redirects to paradev.com". |
| 8 | LOW | AgentsRoom (T1042) | The vendor field shows a private individual's name and city publicly: "AgentsRoom ([developer], sole proprietor, Paris)". It is accurate (terms page, SIREN [redacted]), but it is unnecessary on an SME page. |
| 9 | LOW | Polyscope (T1054) | `pro_price_usd_month` 24.92 is the Team licence ($299/yr for up to 10 seats), but the unit is "per seat per month". Per seat that is $2.49. |
| 10 | LOW | Nimbalyst (T1048) | The build is out of sync with the source: source V9 `pricing_model` is "freemium" but built ai-tools.json `pm` is "open-core". |
| 11 | LOW | Map tiles | On desktop, "AgentsRoom" breaks mid-word ("AgentsRoo / m"). Renamed tools are cut off to "DAEX (formerly…", "Xum (formerly…", "Paradev (formerly…" and "Conductor (Melty…". Cosmetic only (shots/03_map_ADE_tiles.png). |
| 12 | INFO | Coverage | cmux (Manaflow) and Pragma are clear omissions given that Herdr is included. Antigravity and Codex app should get the category as a secondary. See Part 2. |

---

## Part 1: Fact check per tool

Legend: OK = confirmed on the vendor's own page; ERROR = wrong, with the correction given; DOUBT = defensible but should change.

### T1039 Orca
| Field | Verdict | Evidence / correction |
|---|---|---|
| Exists, current | OK | https://orca.dev/ is live: "The agent development environment… Free and open source for macOS, Windows, and Linux". It now also has "Orca Bots" (jobs from Slack, Linear, GitHub). |
| Website / domain move | OK | https://onorca.dev/ redirects to https://orca.dev/?__orca_moved=1 |
| Vendor | OK | Footer says "Company Stably". The LICENSE copyright holder is Lovecast Inc. |
| ADE | OK | "Run Claude Code, Codex, and any other coding agent in parallel, each in its own worktree." |
| Licence | OK | MIT (raw.githubusercontent.com/stablyai/orca/main/LICENSE) |
| Free tier / price | OK | Free and open source; Enterprise by contact |
| Deployment | OK | desktop (Mac, Win, Linux), mobile (iOS, Android), self-hosted |
| Description | OK | |

### T1040 Herdr
| Field | Verdict | Evidence / correction |
|---|---|---|
| Exists, website, vendor | OK | https://herdr.dev/. Privacy page: "…send to Herdr, Inc." |
| Licence | OK | Apache-2.0 in herdr, herdr-app and herdr-core (raw LICENSE files) |
| Price / free | OK | Site says "Is it free? Yes." |
| Deployment | OK | macOS, Windows, Linux; iPhone, iPad, Android; agents run in herdr-core; SSH |
| ADE? | DOUBT (keep) | It supervises many agents (working/done/blocked status, remote machines, agents starting helper agents) but has no worktree isolation. It meets "runs/supervises several coding agents in parallel". If Herdr stays, cmux should be added for consistency (Part 2). |
| Description | OK | |

### T1041 Vicoa
| Field | Verdict | Evidence / correction |
|---|---|---|
| Exists, website | OK | https://vicoa.ai/ |
| ADE | OK | "Start Claude Code, Codex, Gemini, and 40+ other coding agents side by side, each on its own git worktree" |
| Licence AGPL-3.0 | OK | raw.githubusercontent.com/vicoa-ai/vicoa/main/LICENSE is GNU AGPL v3 |
| Pro $12/user/mo ($9 annual) | OK | https://vicoa.ai/pricing: "$12 per user per month, or $9 per user per month billed yearly ($108 per user per year)". Free tier: 1 remote machine, 10 automations. |
| Deployment | OK | Desktop (Mac, Win, Linux), web, iOS, Android, CLI |
| Description | OK | |

### T1042 AgentsRoom
| Field | Verdict | Evidence / correction |
|---|---|---|
| Exists, website | OK | https://agentsroom.dev/ (v1.318.0, "Last updated: Dec 9, 2026") |
| Price EUR 7.99 | OK | https://agentsroom.dev/pricing: "Pro €7.99/month or €79.90/year"; "Team €15.99/month per seat, from €47.97/month for 3 seats"; Free has 10 agents in parallel |
| Vendor | DOUBT | Accurate per https://agentsroom.dev/terms. Change the public value to `"vendor": "AgentsRoom (independent developer, France)"` and keep the proprietor's name in status_note only. |
| Deployment | OK | macOS, Windows, Linux, iOS, Android |
| ADE | OK | "Run Claude Code, Codex, Antigravity, Cursor… side by side"; worktree per agent; 27 agent CLIs |
| Description | OK | |

### T1043 Emdash
| Field | Verdict | Evidence / correction |
|---|---|---|
| emdash.com / Emdash 2.0 | OK | https://emdash.com/ shows "Coding agents for your whole team… Get early access"; Emdash Classic "still gets fixes, but new development has moved to Emdash 2.0". emdash.sh redirects to emdash.com. |
| Vendor | OK | LICENSE.md: "Copyright 2026 General Action, Inc."; site says "Backed by Y Combinator" |
| Licence | OK | Apache-2.0 |
| "25+ coding agents" | OK | https://emdash.com/classic: "Emdash works with 25+ coding agents" |
| Price | OK | Classic is free; 2.0 has no published price |
| Description | OK | |

### T1044 Paradev (formerly Superset)
| Field | Verdict | Evidence / correction |
|---|---|---|
| Rename | OK | https://paradev.com/: "Superset is now Paradev. Also, we raised an $11.5M seed". superset.sh redirects to paradev.com. |
| Vendor | OK | Footer: "© 2026 Superset Inc." |
| Licence | OK | MIT (paradevai/paradev LICENSE.md, Copyright Superset Inc.) |
| Prices | OK | https://paradev.com/pricing: Free (1 user, local); Pro $20/$16; Team $60/$54; Ultra $200; extra $0.06/GB-hour |
| Platforms | OK | Only "Download for macOS" is offered |
| Badge note wording | DOUBT | Public. Suggested `status_note`: "Superset was renamed Paradev in 2026. macOS app; Linux experimental, no Windows yet." |

### T1045 Conductor
| Field | Verdict | Evidence / correction |
|---|---|---|
| Meta acquisition, Nov 4 2026 | OK | https://www.conductor.build/announcement: "Conductor is joining Meta"; footer "Conductor from Meta © 2026 Meta". Independent coverage dated Nov 4: Axios (https://axios.com/2026/11/04/meta-acquires-ai-coding-startup-conductor), The Next Web, InfoWorld. |
| "Conductor Cloud is shutting down" | **ERROR** | The announcement strikes this sentence through (`<del>`) and says "Plans have changed! We'll still be developing Conductor." The homepage says "A cloud sandbox for every agent. Conductor Cloud runs on isolated microVMs". The Cloud FAQ (https://www.conductor.build/docs/cloud/faq) is current: cloud on Pro/Teams/Enterprise, us-east-1, no extra fee "right now". |
| status_note | ERROR | Correct to: `"status_note": "Acquired by Meta (announced Nov 4, 2026); still developed and sold. Desktop app is macOS only, with an iOS app and API."` |
| canada_note | ERROR | Correct to: `"canada_note": "Local workspaces run on your Mac and send prompts straight to your model provider; Conductor Cloud workspaces run in US sandboxes (us-east-1) and store chat messages on Conductor's servers."` |
| Deployment | ERROR | Add saas: `["desktop","saas","mobile","api"]` |
| Description | DOUBT | It says "Mac app" only, but the homepage now leads with cloud. Suggested (115 chars): "Mac and cloud app running teams of Claude Code, Codex and other agents in parallel worktrees, with review and merge" |
| Vendor / name | DOUBT | Suggested: `"vendor": "Meta (formerly Melty Labs)"`; name "Conductor (coding agents)" or keep "Conductor (Melty Labs)". |
| Price | OK | Pro/Team/Enterprise exist; Team is invite-only; no prices published |
| Licence | OK | Closed source |

### T1046 Vibe Kanban
| Field | Verdict | Evidence / correction |
|---|---|---|
| Bloop shut down Apr 2026 | OK | https://www.vibekanban.com/blog/shutdown, "Goodbye bloop", April 10, 2026: "Today we're shutting down bloop… The Vibe Kanban project will live on, open source and community maintained." The site banner says "Vibe Kanban is sunsetting." |
| Former $30/user/mo Pro | OK | The cloud blog and /pricing show "$30 /user/month" (the pricing page still shows a Subscribe button, which is the vendor's problem) |
| Licence | OK | Apache-2.0 |
| Badge "Sunsetting" | OK | Matches the vendor's own wording. Status "sunsetting" is defensible. |
| Deployment | DOUBT | It is started with `npx vibe-kanban` and runs as a local web app. Suggested `["cli","self-hosted"]` (or keep desktop). |
| Description | OK | |

### T1047 Claude Squad
| Field | Verdict | Evidence |
|---|---|---|
| All fields | OK | https://smtg-ai.github.io/claude-squad/ (footer "Licensed under GNU AGPL v3.0"). The README names Claude Code, Codex, Gemini and Aider and uses git worktrees. Requires tmux and gh. |

### T1048 Nimbalyst
| Field | Verdict | Evidence / correction |
|---|---|---|
| Teams $20/user/mo | OK, but see note | https://nimbalyst.com/pricing/: "Teams Beta $20 / user / month or $200 / user / year. Free during Beta." |
| Crystal successor, deprecated Feb 2026 | OK | The stravu/crystal README says "Deprecated: February 2026"; https://nimbalyst.com/crystal |
| Licence | OK | MIT (Copyright 2024-2026 Nimbalyst Inc.) |
| Platforms | OK | Apple Silicon/Intel Mac, Windows, Linux, iOS companion |
| entry_price / cost_comparable | DOUBT | Nobody pays $20 today. Either set `"entry_price_usd_month": null, "cost_per_unit_usd": null, "cost_comparable": false, "cost_basis_note": "Not comparable: Teams plan ($20/user/mo list) is free during beta; individuals free"`, or keep it and accept that it inflates the scorecard median. |
| Built-file mismatch | ERROR (build) | Source `pricing_model` "freemium" but built `pm` "open-core". Rebuild, or align the source to "open-core" (the build's value suits an MIT app with a paid Teams tier). |

### T1049 Parallel Code
| Field | Verdict | Evidence |
|---|---|---|
| All fields | OK | https://parallelcode.app/: "Each task gets its own git worktree… Free for macOS & Linux… MIT licensed". Agents: Claude Code, Codex CLI, OpenCode, Copilot CLI, Antigravity CLI. LICENSE: Copyright 2026 [developer]. |

### T1050 Sculptor
| Field | Verdict | Evidence |
|---|---|---|
| All fields | OK | https://imbue.com/sculptor/ (updated 30 Apr 2026). README: "desktop app for running coding agents in parallel… experimental research preview"; downloads for Mac (Apple Silicon), Linux and Linux ARM64; container backend experimental. MIT (Copyright 2026 Imbue, Inc.). |

### T1051 Xum (formerly Mux)
| Field | Verdict | Evidence / correction |
|---|---|---|
| Rename | OK | README: "This project was renamed from Mux to Xum after Mux.com raised a trademark concern." Docs page "Mux compatibility" (https://xum.cdr.dev/reference/mux-compatibility) |
| Website | **ERROR** | https://mux.coder.com/ and https://xum.coder.com/ both redirect to https://xum.cdr.dev/. Set `"website": "https://xum.cdr.dev/"` and `"pricing_source_url": "https://xum.cdr.dev/"`; the build's `dom` becomes xum.cdr.dev. |
| Licence | OK | AGPL-3.0, "Copyright (C) 2026 Coder Technologies, Inc." |
| Deployment | OK | macOS, Linux, Windows; VS Code extension; SSH, Docker and Coder runtimes |
| Description | OK | |

### T1052 DAEX (formerly ADE)
| Field | Verdict | Evidence / correction |
|---|---|---|
| Rename / repo | OK | README: "DAEX (formerly ADE)". Both arul28/DAEX and arul28/ADE resolve; LICENSE is AGPL-3.0 © 2025 [developer]. |
| Free | OK | README: "AGPL-3.0. © 2025 [developer]. Free forever."; every account has DAEX Cloud |
| status_note | ERROR | The iPhone app is on the App Store (https://daex.dev/ios); TestFlight is only the Beta track. Correct to: `"status_note": "Renamed from ADE to DAEX in 2026. iPhone app on the App Store; Android coming. Small single-developer project."` |
| Description | OK | |

### T1053 JetBrains Air
| Field | Verdict | Evidence / correction |
|---|---|---|
| Exists, ADE | OK | https://www.jetbrains.com/air/: "Works with… Claude Agent, Codex, Junie, Copilot, OpenCode and any you can connect via ACP"; "Track parallel work" |
| Business $20 per AI seat | **ERROR (misleading)** | https://www.jetbrains.com/help/air/plans-and-pricing.html: "Basic Free… Business $20 per seat per month… Advanced AI governance, access control, and analytics for organizations". On Basic, "all users with AI access can use AI-powered features… within their limit of AI credits". "You can still use your own API key in your IDE on any plan." So a developer pays $0 plus their own model subscription, or JetBrains AI credits at 1 credit = US$1 of provider spend. The $20 seat only buys org-wide governance. |
| Corrections | | `"price_text": "Free to use with your own agent subscription/API key or pay-as-you-go JetBrains AI credits (1 credit = US$1 of model spend); Business governance plan $20 per AI seat/mo; Enterprise on request"`, `"entry_price_usd_month": null`, `"cost_per_unit_usd": null`, `"cost_comparable": false`, `"cost_basis_note": "Not comparable: Air itself is free; you pay for model usage (own subscription or JetBrains AI credits). The $20/seat Business plan adds organization governance, not usage."`, `"pricing_model": "usage"` (or keep freemium) |
| Description | OK | |
| Doubt | DOUBT | Not checked: whether "Air in IDEs" requires a paid JetBrains IDE licence. |

### T1054 Polyscope
| Field | Verdict | Evidence / correction |
|---|---|---|
| Pro $99/yr | OK | The site bundle (getpolyscope.com, PricingTable) has Personal $0, Pro "$99 per year", Team "$299 per year… Includes 10 team seats". FAQ: "Polyscope works with Claude Code, OpenAI Codex, and the Cursor CLI"; "an instant copy-on-write clone of your repo". Vendor Beyond Code confirmed in testimonials. |
| pro_price_usd_month | ERROR (unit) | 24.92 is per 10-seat Team licence, not per seat. Use `"pro_price_usd_month": 2.49` (per seat), or keep 24.92 and say in the note that it is per 10-seat team. Clearer price_text: "Personal free / Pro $99/yr per user / Team $299/yr for up to 10 seats" |
| Deployment | DOUBT | Windows download exists (win32 in the download button). Pro adds "Work from your phone or browser" and "Headless on your own Linux server". Consider `["desktop","self-hosted"]`. |
| Description | OK | |

### Warp (T0922, secondary category only)
OK to list ADE as a secondary category: the record covers Warp's built-in agents plus Factories for running cloud agent fleets. I did not re-check the rest of the record.

### Descriptions
All 16 are 102–117 characters (all within the 120 limit). They are factual, in our own words, and none copies a vendor tagline. The only description to change is Conductor's (see above).

---

## Part 2: Coverage

| Candidate | Recommendation | Evidence |
|---|---|---|
| **cmux** (Manaflow) | **ADD**. It is the closest analogue to Herdr and widely used. | https://cmux.com/: "Free and open source native macOS terminal built on Ghostty… notification rings when agents need attention". https://cmux.com/pricing: Free / Plus $15/mo / Pro $50/mo (cloud VMs, iOS app) / Max $200/mo / Team $60/user/mo / Enterprise. LICENSE (manaflow-ai/cmux): GPL-3.0-or-later, © Manaflow, Inc. Suggested description: "Open-source macOS terminal for running many coding agents, with agent alerts, split panes and paid cloud VMs" |
| **Pragma** | **ADD** | https://pragma-app.sh/: "Run teams of coding agents in parallel. Orchestrate Claude Code, Codex, OpenCode, and 9+ each in their own worktree. macOS, Linux, and Windows." Licence AGPL-3.0 (github.com/pragma-sh/pragma). Mobile companion "Pragma Go" on the App Store. No paid tier seen. |
| Crystal | Do not add | Deprecated Feb 2026, succeeded by Nimbalyst (already noted). |
| Google Antigravity (T0262) | Add ADE as a **secondary** category | https://antigravity.google/: "Antigravity App: Your command center to manage multiple local agents in parallel"; the IDE has an agent manager. |
| OpenAI Codex app (T0277/T0287) | Add ADE as a secondary category on the Codex record that covers the app | https://openai.com/codex/: "Codex runs many agents in parallel". It is first-party, like Cursor's Agents Window, so no separate tile. |
| Claude Code desktop (T0282) | Optional secondary only | The product page mentions parallel work in the desktop/web apps. First-party, so no separate tile. |
| Amp (T0280) | Optional secondary; low confidence | https://ampcode.com/: Mac app with team Spaces; it "left local laptops and git worktrees behind for cloud orbs… multiplayer threads". |
| Bionic | Correctly excluded | The research notes say the only match, LM Studio Bionic, is a single-agent app. |
| Herdr | Keep | It supervises many agents (status, remote machines, agent-to-agent hand-off) but has no worktrees. Say so in the description, or add a status_note line "No worktree isolation". Keeping Herdr makes cmux's absence inconsistent. |

---

## Part 3: Page QC (Playwright with Chromium from /opt/pw-browsers, local http.server on :8765)

| Check | Result | Evidence |
|---|---|---|
| Category in map under Agents & Automation with 16 tiles | PASS | `section.at-cat#cat-agentic-development-environments` inside `section.at-layer.at-l3`; header count 16; 16 unique tiles (shots/02_map_L3_layer.png, 03_map_ADE_tiles.png). Badge dots on Conductor, DAEX, Paradev and Xum (amber) and Vibe Kanban (red). |
| Filter by category | PASS | Ticking the category gives "17 tools match" (16 plus Warp as secondary, under CLI Coding Agents). URL becomes `?c=Agentic+Development+Environments`. The filter's count of 17 matches its hint "Counts include… secondary use" (shots/06_filter_ADE_map.png). |
| Drawer opens, "Checked December 2026" | PASS | Conductor, Polyscope, JetBrains Air, AgentsRoom and Vibe Kanban drawers all end "Checked December 2026 · price source: …" (shots/04_*, 05_*). The content errors are listed in Part 1. |
| Charts render, no console errors | PASS | Ladder (6 svg), scorecard, bubble (13 svg), open-source, Canada (199 svg) and flow all render. Zero console errors or page errors across all runs. ADE is not in the price ladder because it has only 5 USD prices and the ladder needs 6 (expected). Scorecard row: free 100%, open source 75% (12/16), self-host 38%, Canadian 0%, typical entry $20 from 5 prices, Canada 11 of 11 checked, vendor changes 31% (5/16). The $20 is wrong per finding #3. |
| Cost calculator | PASS | "Agentic Development Environments" is selectable (shots/10_costcalc_ADE.png). |
| Mobile 390 px, no horizontal scroll | PASS | documentElement.scrollWidth = body.scrollWidth = 390 at load, at the map, with the drawer open, filtered, and at the scorecard; forced scrollX stays 0. Only the wide `ll-table` (r=644) overflows, and it sits inside its own scroll container (shots/11–14). |
| Tile labels | LOW | "AgentsRoo/m" mid-word break; renamed names cut off (shots/03_map_ADE_tiles.png). Possible fixes: `overflow-wrap:normal; hyphens:auto` on `.at-tn`, or shorter tile labels (e.g. "Paradev", with "formerly Superset" only in the drawer). |
| Ladder caption | LOW | "cheapest paid plan as published in November 2026" now also covers December-checked prices. Suggested: "…as published in November–December 2026". |
| Meta description / banner | OK | Banner: "The Agentic Development Environments category (16 tools) was added and checked in December 2026." Counts (1,004 tools, 51 categories) match the data. |

## Suggested fix list (in order)
1. Conductor: fix status_note, canada_note and deployment (add saas); update the description.
2. JetBrains Air: set entry/cost to null, cost_comparable false, new price_text and cost_basis_note.
3. Nimbalyst: decide whether to price the free-beta Teams plan (recommend null/not comparable); fix the pm mismatch between source and build.
4. Canada: classify local ADE orchestrators consistently. Either mark them all "unknown", with the note "code stays local; prompts go to your agent provider", or keep self-host for all local-first tools including Vicoa, Polyscope, AgentsRoom and Conductor local. Recommended: leave ADE tools out of the "can keep data in Canada" headline count, because the agent provider still receives the code.
5. Xum: change website to https://xum.cdr.dev/.
6. DAEX status_note: App Store, not TestFlight.
7. Polyscope pro price per seat.
8. Rewrite public badge notes without the researcher wording; anonymise the AgentsRoom vendor field.
9. Add cmux and Pragma; add ADE as a secondary category on Google Antigravity and the Codex app.
