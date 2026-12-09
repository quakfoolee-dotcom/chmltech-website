# Red team report 2: 13 new Agentic Development Environments (T1057–T1069)

Checked 2026-12-09 against each vendor's own site, raw LICENSE/README on raw.githubusercontent.com, and shields.io star counts. github.com itself was blocked from here. I made no edits in /home/claude/chmltech-website.

## Findings ranked by severity

| # | Sev | Tool | Problem | Exact fix |
|---|---|---|---|---|
| 1 | HIGH | Supacode (T1066) | The drawer shows **"Paid subscription · free plan"**. The vendor says "Buy once. Use forever… **No subscription, no automatic renewal**", and the free part is a **trial** of 5 local worktree creations, not a free plan. | `free_tier: false`. `pricing_model`: the schema has no one-time value. Best fix: add a value `one-time` with the label "One-time licence". If the schema can't change, still set free_tier false and use `status_note: "One-time licence, no subscription: $99 for one Mac with a year of updates. The free trial covers 5 local worktrees."` |
| 2 | HIGH | bb (T1063) | The record says there is no product site and the "Visit" button goes to github.com. bb has an official site at **https://getbb.app/** (it links to get-bb/bb, says "Free, open source, and local-first", and offers iPhone and Android apps). | `website: "https://getbb.app/"`, `pricing_source_url: "https://getbb.app/"`, add `"mobile"` to deployment, add https://getbb.app/ to source_urls |
| 3 | HIGH | Kandev (T1069) | The record says there is no product site and the link goes to GitHub. The official site is **https://kandev.ai/** (links to kdlbs/kandev, "Open source. Agent neutral."). | `website: "https://kandev.ai/"`, `pricing_source_url: "https://kandev.ai/"`, add it to source_urls |
| 4 | LOW | Agentastic (T1059) | The site advertises "the iPhone app", but deployment has no `mobile`. | add `"mobile"` to deployment |
| 5 | LOW | Orchestrator.inc (T1060) | The site says it is "formerly Agent Orchestrator (AO)", and the paid plans have a 7-day free trial. Neither is on the card. | `status_note: "Formerly Agent Orchestrator (AO). Local app is free; paid plans add agents that run in the cloud."` (optionally set badge to Renamed) |
| 6 | LOW | Paseo (T1058) | The $15 entry price is for the optional hosted **Hub**, not the app. The card shows "Cost per output $15 per seat per month", so the app looks paid. The note explains it, but the headline figure misleads. | Option: `cost_comparable: false`, `cost_per_unit_usd: null`, `cost_basis_note: "Not comparable: the app is free; $15/seat/mo is the optional hosted Hub for teams."` |
| 7 | LOW | Jean (T1067) | source_urls points to `.../main/LICENSE`, which returns 404. The file is LICENSE.md. The site footer gives the legal vendor as "coolLabs Solutions Kft." | source_urls → `https://raw.githubusercontent.com/coollabsio/jean/main/LICENSE.md`. Optional: `vendor: "coolLabs Solutions Kft. (coolLabs)"` |
| 8 | LOW | Agent of Empires (T1064) | The README says Windows works "only through WSL2". | `status_note: "Needs tmux on macOS or Linux; Windows only through WSL2."` |
| 9 | LOW | T3 Code (T1057) | The README says each thread **can** work in its own worktree, so worktrees are optional. | description: `"Free open-source app to run Claude Code, Codex and other agents side by side, each thread optionally in its own worktree"` (≤120) |
| 10 | DOUBT | OpenChamber (T1062) | It only drives the OpenCode harness (bundled), not the Claude Code or Codex CLIs. However, it calls itself an "agentic development environment" and runs one task on up to 5 models at once, each in its own worktree, with diff review. | Keep it; the current status_note covers the point. |
| 11 | INFO | Maestro (T1065) | No name clash on the page (only MailMaestro, a different product). Outside the page, it shares its name with the Maestro mobile UI-testing framework. Jean and bb have no clashes. | Optional: show the tile name as "Maestro (RunMaestro)" |

No private person's name appears in any public field. evidence_notes were stripped from V9, vendors use "(independent developer)", and LICENSE copyright names were not copied into the records.

## Per-tool verdicts

| Tool | Verdict | Evidence | Notes |
|---|---|---|---|
| T3 Code | OK (minor 9) | https://t3.codes/ ; raw .../pingdotgg/t3code/main/LICENSE | MIT (c) T3 Tools Inc.; 94k stars; no paid plan; macOS/Win/Linux + iOS/Android + web; vendor and free status confirmed |
| Paseo | OK (minor 6) | https://paseo.sh/hub ; raw .../getpaseo/paseo/main/LICENSE | LICENSE is Apache 2.0 (except third-party parts), and the README and site say Apache 2.0. Hub: self-host free, hosted Free $0 (50 runs/mo, 1 seat), **Pro $15 per seat/month**. 28k stars. One maintainer, "no company behind it". |
| Agentastic | OK (minor 4) | https://www.agentastic.dev/ (FAQ), /legal/license | "Free without limits. No sign-up required." "Dev is still in closed development." Licence page: "All rights reserved", so Proprietary is correct. macOS 14+; CLI on macOS/Linux/WSL. Worktree or container per agent. |
| Orchestrator.inc | OK (minor 5) | https://orchestrator.inc/#pricing ; raw .../OrchestratorInc/agent-orchestrator/main/LICENSE | Free $0 local; **Starter $20/mo**, **Pro $40/mo**, Enterprise custom ("Pricing applies to Cloud only"). Apache-2.0. © 2026 Untrivial, Inc. The site links only to OrchestratorInc/agent-orchestrator (16k stars on shields; 15.6k on site). Confirmed the same project. |
| Traycer | OK | https://traycer.ai/pricing ; /about ; raw LICENSE | FAQ: "Sync… $16 per user per month billed yearly, or **$20 per user per month billed monthly**". Free for individuals. MIT (About + LICENSE). Traycer AI, Inc., Walnut Creek CA. Mac/Win/Linux + iOS/Android. |
| OpenChamber | DOUBT on scope (keep) | https://openchamber.dev/ ; README | MIT; 14k stars; no paid tier (the /enterprise page covers policy config only, no prices) |
| bb | ERROR (website) | https://getbb.app/ ; raw .../get-bb/bb/main/LICENSE | MIT; 6.6k stars; free (schema.org price 0); Claude Code/Codex/OpenCode/Grok/Pi/ACP; managed worktrees. Desktop: Apple Silicon stable, Win/Linux alpha. Current status_note is accurate. |
| Agent of Empires | OK (minor 8) | https://www.agent-of-empires.com/ | "Free and open source. MIT licensed." Worktrees + Docker sandbox; TUI + web dashboard on phone; 5.5k stars |
| Maestro | OK | https://runmaestro.ai/ ; raw .../RunMaestro/Maestro/main/LICENSE | AGPL-3.0 (LICENSE, README, site footer). Runs Claude Code/Codex/OpenCode/Droid/Copilot CLI in parallel. 3.7k stars. Identity is consistent between the site and the repo. |
| Supacode | ERROR (pricing_model / free_tier) | https://supacode.sh/ ; raw LICENSE | Prices are correct: Basic $99 one-time (1 Mac, 1 yr updates), Standard $129 (2 Macs), Team $79/seat (min 3), optional $59 renewal. LICENSE is FSL-1.1-ALv2, © 2026 Supabit, LLC. Requires macOS 26. |
| Jean | OK (minor 7) | https://jean.build/ ; raw .../coollabsio/jean/main/LICENSE.md | Apache 2.0. "no paid tiers, no feature gates". Desktop is tested on macOS; Win/Linux need more testing. Mobile web UI. |
| Ghostex | OK | https://ghostex.dev/ ; raw LICENSE, README | MIT. macOS/Win/Linux + iOS/Android. "Let one agent orchestrate the others"; worktrees. 1.9k stars. |
| Kandev | ERROR (website) | https://kandev.ai/ ; raw LICENSE | AGPL-3.0 (LICENSE; npm says AGPL-3.0-only). Kanban + parallel worktrees + review gates. Local, Docker, SSH or cloud runtimes. 1.3k stars. |

## Part 2: Screening (batch_E_screen.json, 197 entries)

The screening holds up overall. I spot-checked these on shields.io:
- **Aperant** (15k stars): last commit June 2026, last release February 2026. Excluding it as inactive is correct.
- **Happy** (25k stars, active): its README covers multi-device/mobile control of Claude Code and Codex, with no worktree or review flow. "Not an ADE" is defensible. It is very notable, though, and may deserve a place in CLI Coding Agents or a mobile companion slot later.
- **agent-deck** (1.4k stars, commit yesterday, release last Sunday): runs Claude Code, Codex, Gemini and OpenCode with worktrees plus Docker sandboxes, much like Agent of Empires. It was cut by the 10-tool cap while Kandev (1.3k) was kept. This is not wrong, because the cap is not purely by stars, but agent-deck should be the first alternate.
- AionUi (35k, no worktree/review) and humanlayer (deprecated per its README) are excluded correctly. No clearly more notable ADE was wrongly dropped.

## Part 3: Page QC (Playwright Chromium, local http.server, ai-tools.html?c=Agentic+Development+Environments)

- The ADE category shows **31 tiles**, and the header count is 31. The filter count "34 tools match" includes secondary listings, which is consistent. All 13 new tiles are present exactly once.
- All 13 drawers open on desktop (1280) and mobile (390). Every one contains **"Checked December 2026"** and the website and price-source links.
- **No console errors**, page errors or failed requests at either size.
- At **390px**: documentElement and body scrollWidth = 390, forced scrollX stays 0, drawer width 352px. **No horizontal scroll.**
- Visible defects confirmed in the drawers: Supacode shows "Paid subscription · free plan" (finding 1). bb and Kandev show "Visit github.com" (findings 2–3).
- Not caused by this batch: the Canada checker table ("50 tools shown") ignores the category filter. This looks like existing design.
