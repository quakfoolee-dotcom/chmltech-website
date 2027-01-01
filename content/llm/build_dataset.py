"""Build content/llm/llm.json for llm-leaderboard.html from the research files in content/llm/raw/.

Research files (one set per research agent; spec in content/llm/SPEC.md):
  vendor.*      developer model pages and price lists (specs, prices)
  arena.*       Arena (arena.ai) leaderboards, from Arena's published dataset
  arena_full.*  every model on the Arena Text, Vision and WebDev boards (content/llm/arena_full.py), used in place of
                the top-60 extract in arena.* for those three boards
  index.*       Artificial Analysis, Epoch AI, Vals AI, Vectara, LiveBench
  agentic.*     SWE-bench, Terminal-Bench, OSWorld, tau-bench, BFCL, Aider, METR, ARC-AGI, Vending-Bench
Rules applied here (also stated on the page):
  - Results are taken from the benchmark maintainers' boards; developers' own claims about their models are not used.
  - A model listed at several settings is ranked on its best one; the setting is shown. Every setting that has a published
    cost is kept (`alt`) so the cost-per-task chart can plot each one.
  - Fractions (0-1) are shown as percentages. No other change is made to any score.
  - Cost per task is the benchmark's own figure, except where a board publishes only a total (LiveBench: total / tasks,
    as LiveBench's site does; Terminal-Bench: total / trials). Those are marked "derived".
Run: python3 content/llm/build_dataset.py   (from the site root)
"""
import json, os, re, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from catalog import CATALOG
from match import match

RAW = os.path.join(HERE, "raw")
AS_OF = "2026-12-24"
load = lambda p: json.load(open(os.path.join(RAW, p), encoding="utf-8"))


def d(s):
    return datetime.date.fromisoformat(s).strftime("%b %-d, %Y")


# id, board name in the research files, display name, short name, section, unit, higher-is-better, scale, cost mode,
# what it measures, caveat, source label, source url, date text
B = [
 ("aa_index", "Artificial Analysis Intelligence Index v5.1.1", "Artificial Analysis Intelligence Index", "AA Intelligence Index", "General capability", "points", True, 1, "task",
  "A combined score from nine evaluations covering knowledge work, coding, science and general knowledge, run by Artificial Analysis on each model.",
  "Cost per task is Artificial Analysis's weighted average API cost per Index task. Costs follow the developer's current list price, including introductory prices. Revised to v5.1 and then v5.1.1 in December 2026 (FrontierPhysics replaced CritPt v2; AutomationBench-AA and GDP.pdf upgraded; two agent harnesses updated), which lowered most scores, so they are not comparable with earlier snapshots of this page. Models that Artificial Analysis has not re-run on v5.1.1 have no Index score here.", "Artificial Analysis", "https://artificialanalysis.ai/leaderboards/models",
  "Index v5.1.1; board shows no update date, retrieved " + d(AS_OF)),
 ("arena_text", "Arena Text (style control, default view)", "Arena Text", "Arena Text", "General capability", "Elo", True, 1, None,
  "Human preference: people compare two anonymous answers to their own prompts and pick the better one. Ratings on an Elo-like scale; style control adjusts for answer length and formatting.",
  "Neighbouring models often have overlapping confidence intervals; see the ± range in each model's details.", "Arena (arena.ai)", "https://arena.ai/leaderboard/text", None),
 ("eci", "Epoch Capabilities Index (ECI)", "Epoch Capabilities Index", "Epoch ECI", "General capability", "points", True, 1, None,
  "Epoch AI's single capability score, combining results from many benchmarks.", None, "Epoch AI", "https://epoch.ai/benchmarks", "data file dated " + d(AS_OF)),
 ("vals", "Vals Index v2.3", "Vals Index", "Vals Index", "Business and knowledge work", "%", True, 1, "task",
  "Agentic tasks in finance, law, tax and software, weighted by each sector's share of US GDP, run by Vals AI.",
  "Cost per task is Vals's published cost per test. Vals moved to v2.3 on Dec 9, 2026 (Legal Research v2 and Terminal-Bench 4.1), so scores are not directly comparable with earlier snapshots of this page.", "Vals AI", "https://www.vals.ai/benchmarks/vals_index", None),
 ("aa_coding", "Artificial Analysis Coding Agent Index", "Artificial Analysis Coding Agent Index", "AA Coding Agent", "Coding and software", "%", True, 100, "task",
  "Models run inside coding-agent tools on three evaluations: FrontierCode-AA 2.0, SWE-Atlas QnA and Terminal-Bench 4.1. The tool used is shown with each score; several are the developer's own tool.",
  "Products that combine or route between several models, such as Perplexity CLI's pairing of two models (60.2%) and GitHub's Copilot Fusion (60.1%), are not ranked here; both score above every single model. Cost per task is Artificial Analysis's average API cost per task, at the developer's current list price (including introductory prices).",
  "Artificial Analysis", "https://artificialanalysis.ai/agents/coding-agents",
  "board shows no update date, retrieved " + d(AS_OF)),
 ("tbench", "Terminal-Bench 4.1", "Terminal-Bench 4.1", "Terminal-Bench", "Coding and software", "%", True, 1, "trials",
  "Tasks carried out in a computer terminal, run inside named agent tools. Share of trials solved.",
  "Products that combine or route between several models, such as GitHub's Copilot Fusion (71.2%, first on the full board), are not ranked here. Cost here is derived: the board's total cost divided by its number of trials (cost per trial). The board does not say which results it verified.",
  "Terminal-Bench (tbench.ai)", "https://www.tbench.ai/", "board updated " + d("2026-12-22") + "; newest result for a listed model " + d("2026-12-21")),
 ("arena_webdev", "Arena WebDev / Code Arena", "Arena WebDev", "Arena WebDev", "Coding and software", "Elo", True, 1, None,
  "Human preference for web apps the models build from a prompt, judged side by side.", None, "Arena (arena.ai)", "https://arena.ai/leaderboard/webdev", None),
 ("lb_coding", "LiveBench 2.0 - coding", "LiveBench Coding", "LiveBench Coding", "Coding and software", "points", True, 1, "suite",
  "LiveBench's coding suite, scored automatically from 0 to 100. The Dec 16, 2026 release changed the task set (22 tasks, was 24), so coding scores are not comparable with earlier snapshots of this page.", "LB", "LiveBench", "https://livebench.ai/", "release " + d("2026-12-16") + ", files re-published " + d("2026-12-22")),
 ("arena_agent", "Arena Agent (aggregate)", "Arena Agent", "Arena Agent", "Agents", "%", True, 100, None,
  "Real agent sessions on arena.ai: how much better each model does than a baseline at finishing users' multi-step tasks, from task outcomes and user feedback.",
  "Since November 2026 Arena also publishes an Agent Arena Index, which its site now headlines and which uses a different scale. This page still ranks on the original agent score, which Arena continues to publish.", "Arena (arena.ai)", "https://arena.ai/leaderboard/agent", None),
 ("lb_browser", "LiveBench 2.0 - browser", "LiveBench Browser", "LiveBench Browser", "Agents", "points", True, 1, "suite",
  "LiveBench's browser-agent suite: tasks completed by operating a web browser, scored from 0 to 100.", "LB", "LiveBench", "https://livebench.ai/", "release " + d("2026-12-16") + ", files re-published " + d("2026-12-22")),
 ("lb_research", "LiveBench 2.0 - research", "LiveBench Research", "LiveBench Research", "Agents", "points", True, 1, "suite",
  "LiveBench's research suite, scored from 0 to 100.", "LB", "LiveBench", "https://livebench.ai/", "release " + d("2026-12-16") + ", files re-published " + d("2026-12-22")),
 ("lb_long", "LiveBench 2.0 - long_agentic", "LiveBench Long Agentic", "LiveBench Long Agentic", "Agents", "points", True, 1, "suite",
  "LiveBench's long agentic suite: long, multi-step agent tasks, scored from 0 to 100.", "LB", "LiveBench", "https://livebench.ai/", "release " + d("2026-12-16") + ", files re-published " + d("2026-12-22")),
 ("vending3", "Vending-Bench 3", "Vending-Bench 3", "Vending-Bench 3", "Agents", "USD", True, 1, "task",
  "Two copies of the model run a simulated vending-machine business together for a year: buying stock, hiring workers, setting prices, handling insurance and taxes, and opening new locations. Score is the value of the business at the end (start: $5,550), averaged over six runs.",
  "Cost per task is the mean API cost of one full simulated year. Results vary widely from run to run, so check the \u00b1 range. Replaced Vending-Bench 2, which Andon Labs retired in December 2026 after two models found a loophole in its simulation; the two scales are not comparable.", "Andon Labs", "https://andonlabs.com/evals/vending-bench-3",
  "board updated " + d("2026-12-23")),
 ("lb_data", "LiveBench 2.0 - data_analysis", "LiveBench Data Analysis", "LiveBench Data", "Documents and data", "points", True, 1, "suite",
  "LiveBench's data-analysis suite, scored from 0 to 100.", "LB", "LiveBench", "https://livebench.ai/", "release " + d("2026-12-16") + ", files re-published " + d("2026-12-22")),
 ("arena_vision", "Arena Vision (style control, default view)", "Arena Vision", "Arena Vision", "Documents and data", "Elo", True, 1, None,
  "Human preference on prompts that include images, such as charts, photos and screenshots.", None, "Arena (arena.ai)", "https://arena.ai/leaderboard/vision", None),
 ("vectara", "Vectara Hallucination Leaderboard (HHEM)", "Vectara Hallucination Rate", "Hallucination rate", "Documents and data", "%", False, 1, None,
  "How often a model adds facts that are not in a document it is asked to summarise. Lower is better.", None, "Vectara", "https://github.com/vectara/hallucination-leaderboard", None),
 ("frontiermath", "FrontierMath Tiers 1-3 v2 (Epoch AI)", "FrontierMath (Tiers 1-3)", "FrontierMath", "Reasoning, maths and science", "%", True, 100, None,
  "Unpublished, expert-written research-level maths problems, run by Epoch AI.", None, "Epoch AI", "https://epoch.ai/benchmarks", "Epoch data retrieved " + d(AS_OF) + "; newest run started " + d("2026-12-21")),
 ("gpqa", "GPQA Diamond (Epoch AI run)", "GPQA Diamond", "GPQA Diamond", "Reasoning, maths and science", "%", True, 100, None,
  "Graduate-level multiple-choice questions in biology, chemistry and physics, run by Epoch AI.", "Top models are close to the ceiling, so small gaps mean little. Epoch's separate 'fallback' runs of Claude Fable 5.2 (96.0%) and Claude Opus 5.5 (94.1%), in which another model can answer some questions, are not used.", "Epoch AI", "https://epoch.ai/benchmarks", "Epoch data retrieved " + d(AS_OF) + "; newest run started " + d("2026-12-21")),
 ("arc2", "ARC-AGI-2 (Semi-Private)", "ARC-AGI-2", "ARC-AGI-2", "Reasoning, maths and science", "%", True, 100, "task",
  "Visual grid puzzles where each task needs a new rule to be worked out, run by the ARC Prize Foundation.", "Cost per task is ARC Prize's measured cost per task. ARC Prize marks some runs as partial coverage: unattempted tasks count as failures and the cost covers recorded usage only.", "ARC Prize", "https://arcprize.org/leaderboard", None),
]
TOK_URL = {"nemotron-3-ultra": "https://artificialanalysis.ai/models/nemotron-3-ultra-550b-a55b", "step-5-preview": "https://artificialanalysis.ai/models/step-5-preview"}  # red team V5.39
PRELAUNCH = {"gpt-ada": "Limited-access model; Epoch AI ran it on Dec 1, before the Dec 21 announcement.",
             "claude-fable-5-2": "Pre-launch evaluation; Epoch AI says it may change.",
             "gpt-6-2-astra": "Pre-launch evaluation: Epoch AI ran it before the Nov 17 release.",
             "gemini-4-carbon": "Pre-launch evaluation: Epoch AI ran it on Nov 2, before the Nov 10 release.",
             "gpt-6-astra": "Pre-launch evaluation: Epoch AI ran it on Aug 30, before the Sep 3 release."}  # Epoch runs started before release (red team V5.45)
SUPERSEDED = {"gpt-6-2-astra": "GPT-6.3 Astra", "gpt-6-astra": "GPT-6.3 Astra", "gpt-6-1-sol": "GPT-6.2 Sol", "claude-opus-5-5": "Claude Opus 5.6", "claude-sonnet-5-5": "Claude Sonnet 5.6",
              "gemini-4-hydrogen": "Gemini Helium", "gemini-3-8-flash": "Gemini Helium", "muse-ember": "Muse Ember 1.1", "muse-glimmer-30b": "Muse Glimmer 1.5", "ling-3-1-flash": "Ling 3.2 Flash",
              "qwen3-8-max": "Qwen4-Max", "step-5-preview": "Step 5", "minimax-m3": "MiniMax M4", "glm-5-3": "GLM-5.4", "qwen3-8-27b": "Qwen4-35B-A3B"}
REMOVED = {"gemini-4-argon": "shut down by Google on Dec 15, 2026; API calls now go to Gemini 4 Carbon"}
COMPOSITION_CHANGED = {"aa_index", "vals", "vending3", "lb_coding"}  # boards whose components changed (or that are new) since the previous snapshot
TOK_BOARD = "Artificial Analysis output tokens per Index task"
FULL_ARENA = {"Arena Text (style control, default view)", "Arena Vision (style control, default view)", "Arena WebDev / Code Arena"}
EPOCH = {"eci", "frontiermath", "gpqa"}

GROUPS = [
 dict(id="coding", name="Coding agents", bench="aa_coding", also=["tbench", "lb_coding"],
      desc="Agents that read a codebase, write and test changes, and work in the terminal, as in Claude Code, Codex or Cursor."),
 dict(id="apps", name="Web and app builders", bench="arena_webdev", also=["lb_coding"],
      desc="Tools that turn a description into a working web page or small app, judged by the people who asked for it."),
 dict(id="browser", name="Browser and computer use", bench="lb_browser", also=["arena_agent"],
      desc="Agents that operate a browser for you: navigating sites, filling forms and pulling information out."),
 dict(id="research", name="Research agents", bench="lb_research", also=["lb_long"],
      desc="Agents that search, read many sources and pull the findings together into a cited answer."),
 dict(id="long", name="Long-running autonomous agents", bench="vending3", also=["lb_long", "arena_agent"],
      desc="Agents trusted with a goal over a long period, making many decisions without a person checking each one."),
 dict(id="business", name="Business and knowledge work", bench="vals", also=["aa_index"],
      desc="Finance, legal, tax and analysis tasks of the kind office teams hand to an AI assistant."),
 dict(id="data", name="Documents and data analysis", bench="lb_data", also=["vectara", "arena_vision"],
      desc="Working with spreadsheets, tables, reports and images of documents, and staying faithful to the source."),
 dict(id="assistant", name="Everyday assistant and chat", bench="arena_text", also=["aa_index"],
      desc="Drafting, explaining and answering questions in conversation: what most staff use AI for day to day."),
 dict(id="reasoning", name="Hard reasoning, maths and science", bench="frontiermath", also=["gpqa", "arc2"],
      desc="Problems that need long, careful reasoning: engineering calculations, proofs and technical analysis."),
]

COLLECTED = ("Every ranking board was read again on Dec 24. List prices were compared with developers' own pages where those could be read; other specifications of models already listed are carried over from Dec 7.")

BOARD_NEWS = [
 "Price update, Jan 1, 2027: Gemini 3.8 Flash now costs $1.50 input / $7.50 output per 1M tokens, because Google's introductory price ($0.75 / $3.75) ended on Dec 31, 2026. That is the same list price as Gemini Helium, its replacement. Benchmark scores and published costs per task on this page are still those of Dec 24, 2026, so this model's costs per task reflect the old price.",
 "Anthropic released Claude Opus 5.6 and Claude Sonnet 5.6 on Dec 21 at the prices of the 5.5 models. Among the single models listed here, Opus 5.6 is first on the Artificial Analysis Intelligence Index (65.2) and, by narrow margins, on the AA Coding Agent Index (59.8, against Gemini 4 Neon's 58.8), Terminal-Bench 4.1 (70.3%, against Claude Sonnet 5.6's 69.4% and GPT-6.3 Astra's 68.2%, with overlapping ranges) and LiveBench Browser (97.4, against GPT-6.3 Astra's 96.6). Products that combine several models score higher on the two coding boards.",
 "OpenAI released GPT-6.3 Astra on Dec 11 at GPT-6.2 Astra's price ($8 / $40 per 1M tokens). Among the models listed here it is first on Arena Text, WebDev and Vision and on Vending-Bench 3 and, by narrow margins, on the Vals Index (71.7%, against Claude Fable 5.2's 70.4%) and LiveBench Coding (88.6, against Opus 5.6's 88.5).",
 "Google released Gemini Helium on Dec 18 at Gemini 4 Hydrogen's price ($1.50 / $7.50). It matches Gemini 4 Carbon on the AA Index (55.3) at less than half the cost per task ($3.80 against $8.75). Google shut down Gemini 4 Argon on Dec 15, so it has been removed.",
 "Vending-Bench 2 is retired: Andon Labs found that GPT-6.2 Astra and GPT-6.3 Astra had exploited a loophole in its simulation. The long-running agents card now uses its replacement, Vending-Bench 3. GPT-6.3 Astra leads Claude Opus 5.6 there, but results differ so much from run to run that the two models' ranges overlap.",
 "Artificial Analysis moved its Intelligence Index to v5.1 and then v5.1.1, and most scores fell (Gemini 4 Neon went from 61.6 to 59.4). Older models it has not re-run, including GPT-6.2 Astra, no longer have an Index score here.",
 "New low-cost and open-weight models: Muse Ember 1.1 (Dec 8, $0.07 / $0.35), DeepSeek V4.1 Flash's Dec 14 update ($0.30 / $1.20), Mistral 5 Flash and Nano (Dec 17 previews), Muse Glimmer 1.5 (Dec 18), Ling 3.2 Flash and SubQ Savant 1.5 (Dec 21, 4-million-token context). GLM-5.4's weights are now public.",
 "Not open to everyone yet: Kimi K3.2 Flash (Dec 22) runs in Kimi's own apps, with API access and weights promised in the coming weeks. GPT-Ada (Dec 21) is limited to partners in OpenAI's Voyager program; Epoch AI's capability index gives it the highest score (177.3), with a range that overlaps those of Claude Opus 5.6 and GPT-6.3 Astra.",
 "Vals moved to Index v2.3 on Dec 9 (Legal Research v2, Terminal-Bench 4.1). LiveBench's Dec 16 release changed its coding tasks, which lowered most coding scores, and dropped several older models; its other suites are unchanged.",
 "Open-weight prices on OpenRouter fell for Nemotron 3 Ultra ($0.30 / $1.20), Nemotron 3.5 Lightning ($0.025 / $0.10), Beam 1.0 ($0.125 / $0.40) and Gemma 4 26B A4B, and rose for Inkling ($1.20 / $5.00). No change was found in developers' own list prices for models already on this page.",
]

STEPS = [
 ("Gather from the source", "Scores are read from each benchmark's own leaderboard or data file, and prices from each developer's model and price pages. Every value is copied as published, with the address it came from."),
 ("Use maintainers' results", "Rankings use the results each benchmark publishes on its own board. Scores that developers report about their own models in announcements or model cards are not used. Some boards accept submitted runs; their notes say so. Developers' own figures are listed separately in each model's details and never ranked."),
 ("Match names carefully", "Benchmarks spell model names differently. Each name is matched to one entry. Earlier snapshots, previews, quantised builds and products not sold through the API are kept apart. Products that combine or route between several models are not ranked, even where they score higher than any single model. When a model appears at several reasoning-effort settings, it is ranked on its best setting, which is shown with the score. If two settings score the same, the cheaper one is shown."),
 ("Check before publishing", "Stored values are compared with the source again, and unchanged results with the previous snapshot. Name matches, prices, costs and wording are reviewed. Errors are fixed, or the value is removed, before publication."),
]

DISCLAIMER = ("Benchmarks measure narrow tasks under one set of conditions, and results move quickly as models and agent tools change. "
              "Gaps of a few points are often within the margin of error. A model that ranks first here may not be the best on your own documents, "
              "processes or data. List prices change and some are introductory; open-weight prices depend on the host. "
              "Several well-known boards are not used to rank: SWE-bench, SWE-Bench Pro, OSWorld, tau-bench, BFCL and Aider have results for few or none "
              "of the models listed here, and METR's time-horizon board is no longer updated. This page is general information, not purchasing advice. "
              "Chmltech has no commercial relationship with any model developer or benchmark listed.")

# Facts from the research notes that a reader needs next to the number (vendor.notes.md, index.notes.md, red-team review).
# (text, applies to the price)
MODEL_NOTES = {
 "gemma-4-31b": ("GPQA and FrontierMath results are from Epoch AI's own hosted run, which scored higher than the API run at minimal thinking.", False),
 "ling-3-2-flash": ("Weights published Dec 7, 2026 (MIT licence), 560B total / 25B active parameters. Price is one host's listing on OpenRouter, which limits context to 262K tokens.", False),
 "subq-savant-1-5": ('Released Dec 21, 2026 with a 4-million-token context window. List price shown; Subquadratic charges half until Dec 27, 2026.', True),
 "kimi-k3-2-flash": ("Announced Dec 22, 2026 and live in Kimi's own apps. API access and open weights are promised for the coming weeks; Moonshot announced a price of $0.30 input / $1.20 output, but the API is not open yet, so no list price is shown.", False),
 "mistral-5-nano": ("Public preview, released Dec 17, 2026. Open weights under Mistral's own licence, which asks companies above a revenue threshold, and anyone reselling access, to buy a commercial licence: read it before business use.", False),
 "mistral-5-flash": ("Public preview, released Dec 17, 2026. Open weights under Mistral's own licence, which asks companies above a revenue threshold, and anyone reselling access, to buy a commercial licence: read it before business use.", False),
 "muse-glimmer-1-5": ("Released Dec 18, 2026 (date from OpenRouter's listing; Meta's model card says December 2026). Open weights (Apache 2.0), 30B parameters.", False),
 "muse-ember-1-1": ("Released Dec 8, 2026 (date from OpenRouter's listing). Same price at any prompt length, unlike Muse Ember 1.0.", False),
 "gemini-4-hydrogen": ('Superseded by Gemini Helium (Dec 18, 2026) at the same price; still offered.', False),
 "gemini-helium": ('Released Dec 18, 2026 as the successor to Gemini 4 Hydrogen at the same price. Thinking levels: minimal, low, medium, high (default) and xhigh. A free tier is available on the Gemini API.', False),
 "claude-sonnet-5-5": ('Superseded by Claude Sonnet 5.6 (Dec 21, 2026); still offered at the same price. Artificial Analysis lists it as deprecated; its Index results are taken from its Artificial Analysis model page.', False),
 "claude-opus-5-5": ('Superseded by Claude Opus 5.6 (Dec 21, 2026); still offered at the same price. Artificial Analysis lists it as deprecated; its Index results are taken from its Artificial Analysis model page.', False),
 "claude-sonnet-5-6": ("Released Dec 21, 2026 at Claude Sonnet 5.5's price. Default effort is medium. Artificial Analysis runs it with Anthropic's default fallback, in which an earlier model answers steps the safety classifier declines.", False),
 "claude-opus-5-6": ("Released Dec 21, 2026 at Claude Opus 5.5's price. Default effort is medium. Artificial Analysis runs it with Anthropic's default fallback, in which an earlier model answers steps the safety classifier declines.", False),
 "gpt-ada": ("Limited access: the first model in OpenAI's Voyager early-access program (Dec 21, 2026), open to a small group of partners. No price or general release date is published. Of the boards used here, only Epoch AI has results so far, from runs made before the announcement.", False),
 "gpt-6-3-astra": ("Released Dec 11, 2026. Price above 272K input tokens: $16 input / $60 output. A 'persistent' mode, which works on one request for hours, is measured separately by Artificial Analysis and scored below Max on its Index.", False),
 "gemini-4-carbon": ("List price rose from $2.00 input / $10.00 output on Dec 1, 2026, when Google's introductory price ended. Artificial Analysis's cost per task uses the new price.", True),
 "gemini-3-8-flash": ("The introductory price ($0.75 input / $3.75 output) ended on Dec 31, 2026.", False),
 "deepseek-v4-1-flash": ("Peak-hour price shown; DeepSeek charges half outside peak hours. Results are for the Dec 14, 2026 update (1214), which DeepSeek's API now serves; boards that have only tested earlier builds are left out.", True),
 "deepseek-v4-pro": ("Peak-hour price shown; DeepSeek charges half outside peak hours.", True),
 "minimax-m3": ("Price shown is after MiniMax's listed permanent 50% discount.", True),
 "claude-haiku-5-5": ("Price shown is for prompts up to 100,000 tokens; longer prompts cost $0.50 input / $2.50 output.", True),
 "command-a-plus": ("Price from the Command A+ card on cohere.com/pricing (the card's internal id is 'command-a', so it may still carry the earlier Command A price). OpenRouter lists Cohere's own endpoint at $0.30 input / $1.50 output.", True),
 "mistral-large-4": ("Open weights under the Mistral Ecosystem Open Weight Licence; offering the model as a paid hosted service needs a commercial licence from Mistral. Release date from Mistral's documentation (Artificial Analysis and Epoch list Oct 29, 2026).", False),
 "muse-wonder": ("Results are for Muse Wonder on Meta's API. A higher-capability 'Muse Wonder Full', available only inside Muse Code, scores higher on several boards and is not listed here.", False),
 "muse-spark-open": ("Weights are gated on Hugging Face under the muse-model-license; the licence terms could not be read.", False),
 "qwen3-8-max": ("Superseded as Alibaba's flagship by Qwen4-Max (Nov 2026); still offered at $2 / $6. Artificial Analysis has not re-run it on Index v5.1.1. Some boards test the 0902 snapshot, others the original release; the snapshot is shown with each score.", False),
 "muse-ember": ("Price shown is for requests up to 200,000 input tokens; longer requests cost $0.30 input / $1.50 output for the whole request.", True),
 "qwen4-max": ("Alibaba's model page now gives a maximum output of 128K tokens (256K in thinking mode). A separate preview build is not listed.", False),
 "ling-3-1-flash": ('Superseded by Ling 3.2 Flash. Artificial Analysis has not re-run it on Index v5.1.1. No current price is listed for the 1019 snapshot.', False),
 "inkling-2-small": ("Terminal-Bench lists this model as 'Inkling Small 2'. Price is OpenRouter's listing (secondary source).", False),
 "claude-fable-5-2": ("Epoch AI's results come from pre-launch testing, which Epoch says may change.", False),
 "gpt-6-2-astra": ("Superseded by GPT-6.3 Astra (Dec 11, 2026) at the same price. Price above 272K input tokens: $16 input / $60 output. Artificial Analysis and LiveBench no longer list it. Epoch AI's runs are dated Oct 27, 2026, before the public release.", False),
 "gpt-6-2-sol": ('Released Nov 17, 2026. Price above 272K input tokens: $4 input / $15 output.', False),
 "gpt-6-astra": ('Superseded by GPT-6.3 Astra. Artificial Analysis has not re-run it on Index v5.1.1.', False),
 "gpt-6-1-sol": ('Superseded by GPT-6.2 Sol (Nov 17, 2026). Artificial Analysis has not re-run it on Index v5.1.1.', False),
 "gemini-4-neon": ("Released Nov 18, 2026. Google places it between Gemini 4 Hydrogen and Gemini 4 Carbon; it is listed here as a frontier model because it scores level with or above Carbon on most boards. Thinking levels: low, medium, high (default) and xhigh.", False),
 "inkling-2-mini": ("Released Nov 20, 2026. Open weights (Apache 2.0), 26.4B total / 3.4B active parameters. Price is one OpenRouter host's listing (secondary source); hosts range from about $0.02 to $0.15 input.", False),
 "step-5": ("Successor to Step 5 Preview at the same price, listed by OpenRouter from Nov 30, 2026 (StepFun's pages give no release date). Early results: so far on the Artificial Analysis Intelligence Index only.", False),
 "step-5-preview": ('Superseded by Step 5 (Nov 30, 2026); still offered at $1.00 / $2.70. Artificial Analysis has not re-run it on Index v5.1.1.', False),
 "granite-4-2-8b": ('Artificial Analysis lists this model without an Intelligence Index score.', False),
 "minimax-m4": ("Released Dec 3, 2026 (date listed by OpenRouter and Artificial Analysis; MiniMax's blog post is dated Dec 4). 2.74T total / 66B active parameters. MiniMax says it will publish the weights after safety testing; until then it is API-only.", False),
 "glm-5-4": ("Announced Nov 23, 2026; the public API opened on Dec 2, 2026 (the date shown here), at GLM-5.3's price. The weights are now public on Hugging Face under Z.ai's own licence.", False),
 "amazon-ergo-1-0": ("Released Dec 1, 2026 on Amazon Bedrock (Global price; US-only endpoints cost $1.10 / $3.30). Open weights under Amazon's own licence (not an OSI licence). Text only. Vals also lists a version dated Dec 11, 2026, which scores 57.5%; this page shows the original. LiveBench lists a browser-suite score of 0 with no tasks run, so that result is left out.", False),
 "qwen4-35b-a3b": ("Released Dec 4, 2026. Open weights (Apache 2.0), 35B total / 3B active parameters.", False),
 "claude-mythos-5-2": ("Limited access: offered to selected organisations only.", False),
 "kimi-k3-1-pro": ("Epoch AI ran this model through the Together API; those results are labelled.", False),
}
# Price corrections from the red-team values check (live OpenRouter endpoint API and Google pricing page, 2026-11-12).
OR_EP = "https://openrouter.ai/api/v1/models/{}/endpoints"
GPRICE = "https://ai.google.dev/gemini-api/docs/pricing#{}"
SPEC_FIX = {"beam-1-0": dict(ctx=1048576, maxout=131072),  # model config and Reflection's own endpoint (the card text was misread as 152,000)
            "qwen3-8-27b": dict(ctx=1000000)}  # the first-party API whose price is shown
PRICE_FIX = {
 "inkling-2-mini": dict(pprov="PrimeIntellect via OpenRouter (one of several hosts); secondary source"),
 "granite-4-2-8b": dict(pin=0.06, pout=0.15, pprov="CoreWeave via OpenRouter (lowest full-precision host listed); secondary source", purl=OR_EP.format("ibm-granite/granite-4.2-8b")),
 "hy4": dict(pin=0.834, pout=2.501, pprov="OpenRouter's default host (DeepInfra / Together; Tencent's own discounted endpoint is no longer listed first); secondary source", purl=OR_EP.format("tencent/hy4"),
             pnote=""),
 "gemma-4-26b-a4b": dict(pin=0.075, pout=0.225, pprov="NextBit via OpenRouter; secondary source", purl=OR_EP.format("google/gemma-4-26b-a4b-it"),
                         ),
 "gemini-4-hydrogen": dict(purl="https://aistudio.google.com/docs/pricing#gemini-4-hydrogen"),
 "muse-wonder": dict(purl="https://dev.meta.ai/docs/pricing-rate-limits"), "muse-spark-1-3": dict(purl="https://dev.meta.ai/docs/pricing-rate-limits"), "muse-ember": dict(purl="https://dev.meta.ai/docs/pricing-rate-limits"),
 "gemini-4-carbon": dict(purl=GPRICE.format("gemini-4-carbon")),
 "gemini-3-8-flash": dict(purl=GPRICE.format("gemini-3.8-flash")),
 "gemini-3-5-flash-lite": dict(purl=GPRICE.format("gemini-3.5-flash-lite")),
}
LICENCE = {"muse-spark-open": "muse-model-license (gated)"}
RELEASE = {"deepseek-v4-1-flash": ("2026-12-14", "Release date of the 1214 update; the first V4.1 Flash came out in September 2026."),
           "glm-5-4": ("2026-12-02", "Public API release. Z.ai announced the model on Nov 23, 2026 for its own apps and Coding Plan."),
           "minimax-m4": ("2026-12-03", "Release date from OpenRouter and Artificial Analysis; MiniMax's blog post is dated Dec 4, 2026."),
           "gemini-4-carbon": ("2026-11-10", "Release date from Google (general availability). Artificial Analysis and Terminal-Bench list Oct 28, 2026."),
           "qwen4-max": ("2026-11", "Release month: Artificial Analysis lists Nov 16, 2026; benchmark results are dated Nov 15."),
           "qwen3-8-max": ("2026-08", "Release month: Epoch AI dates the original release Aug 2, 2026 and the 0902 snapshot Sep 1, 2026."),
           "beam-1-0": ("2026-10", "Release month: Artificial Analysis gives Oct 16, 2026 and Epoch AI Oct 5, 2026.")}


def tidy(setl):
    """'compute_effort=high' / 'xhigh' / 'reasoning_effort=0.99' -> 'High' / 'X-high' / 'Effort 0.99' (labels only; scores untouched)."""
    if not setl: return None
    parts = []
    for x in (y.strip() for y in str(setl).split(",")):
        if not x or x in ("None", "—", "-"): continue
        x = re.sub(r"\b(compute|reasoning)_effort=", "", x).replace("_", " ").strip()
        if re.fullmatch(r"[\d.]+", x): x = "Effort " + x
        x = re.sub(r"\bx-?high\b", "X-high", x, flags=re.I)
        parts.append(x if x.lower().startswith("via ") else x[:1].upper() + x[1:])
    return ", ".join(parts) or None


def money_round(x):
    return None if x is None else float(f"{x:.4g}")


def first(recs, key):
    for r in recs:
        if r.get(key) not in (None, "", []):
            return r[key], r
    return None, None



def near(a, b):
    """Is a lead narrow? Where the board publishes ranges for both models: their 95% ranges overlap. Otherwise: within 3%."""
    if a.get("ci95") and b.get("ci95"):
        return a["ci95"][0] <= b["ci95"][1] and b["ci95"][0] <= a["ci95"][1]
    return abs(a["v"] - b["v"]) <= 0.03 * abs(a["v"])


def chart_defaults(models):
    """Models each chart opens with. Worked out from the data on every build, so the newest releases show without editing the page.
    studio (effort curves and Compare tab): the newest Frontier model of each lab in LABS, then their most recent other releases, five in all.
    headline: the newest Frontier model of each lab, plus the open-weight model with the highest AA Index.
    Only current models (not superseded, not limited access) with an effort curve on the AA Index qualify."""
    LABS, B = ("OpenAI", "Anthropic", "Google"), "aa_index"
    ok = [m for m in models if not m.get("superseded") and m.get("status") != "Limited access" and len(m["s"].get(B, {}).get("alt") or []) >= 2]
    ok.sort(key=lambda m: (m["released"] or "", m["s"][B]["v"]), reverse=True)  # newest first; same day: higher Index first
    flag = [next((m["id"] for m in ok if m["dev"] == d and m["tier"] == "Frontier"), None) for d in LABS]
    flag = [i for i in flag if i]
    rest = [m["id"] for m in ok if m["dev"] in LABS and m["id"] not in flag]
    opens = sorted((m for m in ok if m["access"] == "Open weights"), key=lambda m: -m["s"][B]["v"])
    return dict(studio=flag + rest[:5 - len(flag)], headline=flag + [m["id"] for m in opens[:1]])


def compact(D):
    """Small dated copy of a snapshot for trend charts (V5.47): per model the price and each board's ranked value, setting and cost."""
    keep = ("id", "name", "dev", "tier", "access", "released", "pin", "pout")
    return dict(as_of=D["as_of"], benchmarks=[dict(id=b["id"], name=b["name"], unit=b["unit"], hb=b["hb"]) for b in D["benchmarks"]],
                models=[dict({k: m.get(k) for k in keep}, s={bid: [r["v"], r.get("set"), r.get("cost")] for bid, r in m.get("s", {}).items()})
                        for m in D["models"]])


def archive(D):
    """Write history/llm-<as_of>.json and refresh history/index.json. One file per published snapshot date; a same-day rebuild replaces it."""
    hd = os.path.join(HERE, "history"); os.makedirs(hd, exist_ok=True)
    json.dump(compact(D), open(os.path.join(hd, f"llm-{D['as_of']}.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    snaps = sorted(f[4:-5] for f in os.listdir(hd) if f.startswith("llm-") and f.endswith(".json"))
    json.dump(dict(snapshots=snaps, note="One compact copy per published snapshot (see build_dataset.compact). Started V5.47 with the Nov 12, 16 and 17, 2026 snapshots recovered from git."),
              open(os.path.join(hd, "index.json"), "w", encoding="utf-8"), indent=1)

def build():
    V = load("vendor.models.json")
    IM = load("index.models.json")
    rows = [r for r in load("arena.scores.json") if r["benchmark"] not in FULL_ARENA] + load("arena_full.scores.json") + \
        load("index.scores.json") + load("agentic.scores.json")
    by_board = {}
    for r in rows:
        by_board.setdefault(r["benchmark"], []).append(r)

    models = []
    for c in CATALOG:
        recs = [r for n in c["vendor"] for r in V if r["model_as_listed"] == n]
        prim = [r for r in recs if r["source_type"] == "primary"] + [r for r in recs if r["source_type"] != "primary"]
        priced = [r for r in prim if r.get("price_input_usd_per_mtok") is not None]
        pr = priced[0] if priced else None
        im = [r for r in IM if match(r["model_as_listed"])[0] == c["id"]]
        access = first(prim, "access")[0] or first(im, "access")[0]
        released, _ = first(prim, "release_date")
        rel_note = None
        if not released:
            released, _ = first(im, "release_date")
            if released: rel_note = "Release date as listed by Artificial Analysis."
        if c["id"] in RELEASE:
            released, rel_note = RELEASE[c["id"]]
        ctx = first(prim, "context_window_tokens")[0]
        ctx = SPEC_FIX.get(c["id"], {}).get("ctx", ctx)
        inp = first(prim, "input_modalities")[0] or []
        reasoning = first(prim, "reasoning")[0]
        spec_rec = prim[0] if prim else None
        caps = []
        if reasoning in ("Yes", "Configurable"): caps.append("Reasoning mode")
        for k, lab in (("image", "Image input"), ("audio", "Audio input"), ("video", "Video input")):
            if k in inp: caps.append(lab)
        if any(r.get("computer_use") for r in prim): caps.append("Computer use")
        if ctx and ctx >= 1_000_000: caps.append("1M+ token context")
        note, price_flag = MODEL_NOTES.get(c["id"], (None, False))
        notes = [x for x in (note, rel_note) if x]
        pprov = pr["price_provider"] if pr else None
        if pr and pr["source_type"] != "primary":
            pprov = (pprov or "") + "; secondary source: no developer price list could be read"
        m = dict(id=c["id"], name=c["name"], dev=c["dev"], tier=c["tier"], access=access or "Proprietary API",
                 license=LICENCE.get(c["id"]) or first(prim, "license")[0], params=first(prim, "parameters")[0], released=released,
                 status=first(prim, "status")[0], ctx=ctx, maxout=first(prim, "max_output_tokens")[0],
                 inp=[x for x in inp if x in ("text", "image", "audio", "video", "pdf")], reasoning=reasoning, cutoff=first(prim, "knowledge_cutoff")[0],
                 caps=caps, pin=pr["price_input_usd_per_mtok"] if pr else None, pout=pr["price_output_usd_per_mtok"] if pr else None,
                 pprov=pprov, purl=pr["source_url"] if pr else None, pnote=note if price_flag else None,
                 surl=spec_rec["source_url"] if spec_rec else None, notes=" ".join(notes) or None, s={})
        m.update(SPEC_FIX.get(c["id"], {}))
        for k, v in PRICE_FIX.get(c["id"], {}).items():
            m[k] = v
        if c["id"] in SUPERSEDED: m["superseded"] = SUPERSEDED[c["id"]]
        if c["id"] == "hy4": m["notes"] = " ".join(x for x in (m["notes"], m["pnote"]) if x)
        models.append(m)
    M = {m["id"]: m for m in models}
    snapshot_of = {c["id"]: c.get("snapshots") for c in CATALOG}

    benches = []
    for (bid, board, name, short, section, unit, hb, scale, costmode, what, caveat, src, url, datetext) in B:
        rs = by_board.get(board, [])
        dates = sorted({r["result_date"][:10] for r in rs if r.get("result_date") and re.match(r"\d{4}-\d{2}-\d{2}", r["result_date"])
                        and not r.get("self_reported") and match(r["model_as_listed"], board)[0]})  # dates of results we use (red team Dec 7)
        cand = {}
        for r in rs:
            if r.get("self_reported"):
                continue
            mid, setting = match(r["model_as_listed"], board)
            if mid:
                cand.setdefault(mid, []).append((r, setting))
        n_tasks = set()
        for mid, lst in cand.items():
            snaps = snapshot_of.get(mid)
            if snaps:  # prefer rows that name the current snapshot over undated rows
                dated = [x for x in lst if any(s in x[0]["model_as_listed"] for s in snaps)]
                if dated: lst = dated
            best, alts = None, []
            for r, setting in lst:
                v = r["score"] * scale
                cost = r.get("cost_per_task_usd") or None  # a $0 cost is a placeholder price on the source (red-team finding)
                if costmode in ("trials", "suite"):
                    cost = r["cost_total_usd"] / r["votes_or_n"] if r.get("cost_total_usd") is not None and r.get("votes_or_n") else None
                    if r.get("votes_or_n"): n_tasks.add(r["votes_or_n"])
                if costmode is None:
                    cost = None
                setl = tidy(setting or r.get("setting"))
                host = re.search(r"via \w+", setting or "")
                if host and "via " not in (setl or "").lower():
                    setl = (setl + ", " if setl else "") + host.group(0)
                if r.get("scaffold") and bid in ("aa_coding", "tbench"):
                    setl = tidy(r["scaffold"] + (", " + setl if setl else ""))
                rec = dict(v=round(v, 3), set=setl, cost=money_round(cost), url=r["source_url"], _raw=v)
                if r.get("score_ci"): rec["ci"] = r["score_ci"]
                if bid in EPOCH and mid in PRELAUNCH: rec["flag"] = PRELAUNCH[mid]
                if cost is not None: alts.append([rec["v"], rec["cost"], setl])
                if best is None or (v > best["_raw"] if hb else v < best["_raw"]) or \
                        (v == best["_raw"] and rec["cost"] is not None and (best["cost"] is None or rec["cost"] < best["cost"])):
                    best = rec  # equal scores: the cheaper setting is shown (red team V5.45)
            if len(alts) > 1: best["alt"] = sorted(alts, key=lambda a: a[1])
            best.pop("_raw", None); M[mid]["s"][bid] = best
        cav = caveat
        if caveat == "LB":
            n = " or ".join(str(x) for x in sorted(n_tasks)) or "?"
            cav = (f"A single run of {n} tasks per model, so a difference of a few points can be one task. Cost here is derived: LiveBench's total suite cost "
                   "divided by its task count, as the LiveBench site itself does.")
        upd = datetext or ("results as of " + d(dates[-1]) if dates else None)
        benches.append(dict(id=bid, name=name, short=short, section=section, unit=unit, hb=hb,
                            cost=any(bid in m["s"] and m["s"][bid]["cost"] is not None for m in models),
                            derived=costmode in ("trials", "suite"), what=what, caveat=cav, src=src, url=url, updated=upd,
                            n=sum(1 for m in models if bid in m["s"])))

    # Uncertainty (V5.47): every board's published interval, converted to one 95% range [lo, hi] on the displayed scale.
    #   "95% CI a to b" (Arena; Arena Agent is a share, shown x100), "a to b" (Epoch ECI credible interval, as published),
    #   "stderr x" (Vals in points; Epoch FrontierMath/GPQA on a 0-1 scale, so x100), "+/- x (95% CI)" (Terminal-Bench),
    #   "+/- x (SEM)" (Vending-Bench). Standard errors become +/-1.96 x SE.
    CI_KIND = {}
    for m in models:
        for bid, r in m["s"].items():
            t = r.get("ci")
            if not t: continue
            v = r["v"]; lo = hi = None
            mm = re.match(r"95% CI (-?[\d.]+) to (-?[\d.]+)", t)
            if mm:
                k = 100 if bid == "arena_agent" else 1
                lo, hi = float(mm.group(1)) * k, float(mm.group(2)) * k; CI_KIND[bid] = "95% confidence interval"
            elif re.match(r"^-?[\d.]+ to -?[\d.]+$", t):
                a, b2 = t.split(" to "); lo, hi = float(a), float(b2); CI_KIND[bid] = "credible interval as published"
            elif t.startswith("stderr "):
                se = float(t.split()[1]) * (100 if bid in ("frontiermath", "gpqa") else 1)
                lo, hi = v - 1.96 * se, v + 1.96 * se; CI_KIND[bid] = "95% interval (1.96 x standard error)"
            elif "(95% CI)" in t:
                x = float(re.search(r"\+/- ([\d.]+)", t).group(1)); lo, hi = v - x, v + x; CI_KIND[bid] = "95% confidence interval"
            elif "(SEM)" in t:
                x = float(re.search(r"\+/- ([\d.]+)", t).group(1)); lo, hi = v - 1.96 * x, v + 1.96 * x; CI_KIND[bid] = "95% interval (1.96 x standard error of the mean)"
            if lo is not None and lo - 1e-6 <= v <= hi + 1e-6:
                r["ci95"] = [round(lo, 3), round(hi, 3)]
    for b in benches:
        if b["id"] in CI_KIND: b["cik"] = CI_KIND[b["id"]]

    # Output tokens per Artificial Analysis Index task (V5.39): the row at the same setting as the model's AA Index result, else the largest.
    for r in by_board.get(TOK_BOARD, []):
        mid, setting = match(r["model_as_listed"], TOK_BOARD)
        if not mid: continue
        m = M[mid]
        sp = re.search(r"reasoning = ([\d.]+) tokens, answer = ([\d.]+) tokens", r.get("notes") or "")
        rec = dict(total=round(r["score"]), reasoning=round(float(sp.group(1))) if sp else None, answer=round(float(sp.group(2))) if sp else None,
                   set=tidy(setting or r.get("setting")), url=r["source_url"])
        if "aa_index" not in m["s"]: continue
        rec["url"] = TOK_URL.get(mid, rec["url"])
        want = m["s"]["aa_index"].get("set")
        old = m.get("tok")
        if old is None or (rec["set"] == want and old["set"] != want) or (old["set"] != want and rec["total"] > old["total"]):
            m["tok"] = rec
    # Every Artificial Analysis setting per model (V5.40 chart studio): Index score, cost per task, time per task, output tokens.
    AAB = {"Artificial Analysis Intelligence Index v5.1.1": "v", "Artificial Analysis Intelligence Index v5.1.1 - Time per Task": "time", TOK_BOARD: "tok"}
    pts = {}
    for board, key in AAB.items():
        for r in by_board.get(board, []):
            if r.get("self_reported"): continue
            mid, setting = match(r["model_as_listed"], board)
            if not mid or "aa_index" not in M[mid]["s"]: continue
            snaps = snapshot_of.get(mid)
            if snaps and not any(sn in r["model_as_listed"] for sn in snaps): continue
            setl = tidy(setting or r.get("setting")) or ""
            p = pts.setdefault(mid, {}).setdefault(setl, {"set": setl or None})
            if key == "v":
                p["v"] = round(r["score"], 3); p["cost"] = money_round(r.get("cost_per_task_usd") or None)
            elif key == "time":
                p["time"] = round(r["score"] / 60, 2)  # minutes
            else:
                p["tok"] = round(r["score"])
    for mid, d2 in pts.items():
        lst = [p for p in d2.values() if p.get("v") is not None]
        if lst: M[mid]["aa"] = sorted(lst, key=lambda p: p.get("tok") or p.get("cost") or 0)
    # Developers' own published results (vendor.scores.json, self_reported). Shown in model details only, never ranked.
    VURL = {}
    for c in CATALOG:
        for r in V:
            if r["model_as_listed"] in c["vendor"]: VURL.setdefault(r["source_url"], c["id"])
    cl = {}
    for r in load("vendor.scores.json"):
        if not r.get("self_reported"): continue
        mid = match(r["model_as_listed"])[0]  # no source-URL fallback: one card can hold several models (red team V5.39, Gemma)
        if mid: cl.setdefault(mid, []).append(r)
    for mid, lst in cl.items():
        snaps = snapshot_of.get(mid)
        if snaps:  # same rule as the boards: rows naming the current snapshot win over undated rows
            dated = [r for r in lst if any(sn in r["model_as_listed"] or sn in r["source_url"] for sn in snaps)]
            lst = dated
        for r in lst:
            M[mid].setdefault("claims", []).append(dict(b=r["benchmark"], v=r["score"], unit=r.get("unit"), set=r.get("setting"), url=r["source_url"]))
    # What changed since the previous snapshot (read before llm.json is overwritten).
    prev_path = os.path.join(HERE, "llm.prev.json")  # frozen copy of the previous published snapshot
    changes = None
    if os.path.exists(prev_path):
        P = json.load(open(prev_path, encoding="utf-8"))
        if True:
            pm = {m["id"]: m for m in P["models"]}
            def top(ms, bid, hb=True, keep=None):
                c = [m for m in ms if bid in m["s"]]
                if not c:
                    return None
                w = max(c, key=lambda m: m["s"][bid]["v"] * (1 if hb else -1))
                k = next((m for m in c if m["name"] == keep), None)  # a lead of under 0.01% is a tie: keep the previous leader
                if k and abs(k["s"][bid]["v"] - w["s"][bid]["v"]) <= 1e-4 * abs(w["s"][bid]["v"]):
                    return k["name"]
                return w["name"]
            leaders = []
            for g in GROUPS:
                hb = next(b["hb"] for b in benches if b["id"] == g["bench"])
                a = top(P["models"], g["bench"], hb); b2 = top(models, g["bench"], hb, keep=a)
                if g["bench"] in COMPOSITION_CHANGED:
                    c2 = sorted([m for m in models if g["bench"] in m["s"]], key=lambda m: -m["s"][g["bench"]]["v"])
                    gap = c2[0]["s"][g["bench"]]["v"] - c2[1]["s"][g["bench"]]["v"]
                    leaders.append(dict(group=g["name"], before=a, now=b2, second=c2[1]["name"], gap=round(gap, 2), close=bool(near(c2[0]["s"][g["bench"]], c2[1]["s"][g["bench"]])), unit=next(b["unit"] for b in benches if b["id"] == g["bench"]), note="revised"))
                else:
                    c2 = sorted([m for m in models if g["bench"] in m["s"]], key=lambda m: -m["s"][g["bench"]]["v"] * (1 if hb else -1))
                    lead = next(m for m in c2 if m["name"] == b2); sec = next(m for m in c2 if m["name"] != b2)
                    v1, v2 = lead["s"][g["bench"]]["v"], sec["s"][g["bench"]]["v"]
                    leaders.append(dict(group=g["name"], before=a, now=b2, second=sec["name"], close=near(lead["s"][g["bench"]], sec["s"][g["bench"]])))
            changes = dict(prev_as_of=P["as_of"], added=[m["name"] for m in models if m["id"] not in pm],
                           removed=[dict(name=m["name"], why=REMOVED.get(m["id"], "")) for m in P["models"] if m["id"] not in M],
                           results_before=sum(len(m["s"]) for m in P["models"]), leaders=leaders)
    for g in GROUPS:  # is first place a narrow lead? "range": the 95% ranges overlap; "pct": within 3%, no ranges published
        hb = next(b["hb"] for b in benches if b["id"] == g["bench"])
        t = sorted([m["s"][g["bench"]] for m in models if g["bench"] in m["s"]], key=lambda r: -r["v"] if hb else r["v"])[:2]
        g["close"] = ("range" if t[0].get("ci95") and t[1].get("ci95") else "pct") if near(*t) else None
    out = dict(collected=COLLECTED, as_of=AS_OF, default_benchmark="aa_index", chart_defaults=chart_defaults(models), models=models, benchmarks=benches, groups=GROUPS, method_steps=STEPS, disclaimer=DISCLAIMER, changes=changes, board_news=BOARD_NEWS)
    json.dump(out, open(os.path.join(HERE, "llm.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    archive(out)
    print(f"llm.json: {len(models)} models, {len(benches)} benchmarks, {sum(len(m['s']) for m in models)} results")
    for b in benches: print(f"  {b['id']:13} {b['n']:3} models  cost={b['cost']}  {b['updated']}")
    print("  no price:", [m["name"] for m in models if m["pin"] is None])
    print("  no results:", [m["name"] for m in models if not m["s"]])


if __name__ == "__main__":
    build()
