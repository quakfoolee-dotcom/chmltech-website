"""Vol. 106, Issue 45 (revised): Frontier AI Model Families in 2026. Draft V5.1, Dec 19, 2026: extended from 8 to 15 labs; red-team and fact-check fixes applied.
Writes content/journal/<slug>.json in the site's journal format (content/journal/SPEC.md). Citations as [@key],
numbered by agentic/jmark.number_refs. Run: python3 -I paper_v106_i45.py <repo>
V5 adds Amazon, Apple, Cohere, DeepSeek, Mistral AI, Moonshot AI and Zhipu AI to every section (see README.md).
References: 45, an approved exception to the 30-reference cap in SPEC.md because the catalog covers fifteen labs."""
import json, sys, copy
from pathlib import Path

REPO = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/home/claude/quakfoolee-dotcom/chmltech-website")
sys.path.insert(0, str(REPO / "content/journal/agentic"))
import jmark

SLUG = "frontier-ai-model-families-in-2026-a-literature-review-of-eight-labs-release-lineages-modalities-and-market-positioning"
ISSUE = 45
DATE = "2026-12-19"
REVISED = "2026-12-19"   # set to the day the revision goes live

REFS = {
 "openai_models": ("OpenAI. (2026). <em>Models</em>. OpenAI API documentation. Retrieved December 19, 2026.", "https://developers.openai.com/api/docs/models"),
 "gpt63": ("OpenAI. (2026, December 11). <em>Introducing GPT-6.3 Astra</em>.", "https://openai.com/index/introducing-gpt-6-3-astra/"),
 "anth_redeploy": ("Anthropic. (2026, June 30). <em>Redeploying Claude Fable 5</em>.", "https://www.anthropic.com/news/redeploying-fable-5"),
 "gtlaw": ("Greenberg Traurig. (2026, June). AI company Anthropic suspends access to Claude Fable 5, Claude Mythos 5 following US export control directive [Client alert]. [Tier 2]", "https://gtlaw.com/en/insights/2026/6/ai-company-anthropic-suspends-access-to-claude-fable-5-claude-mythos-5-following-us-export-control-directive"),
 "glasswing": ("Anthropic. (2026, April 7). <em>Project Glasswing</em>.", "https://www.anthropic.com/glasswing"),
 "fable52": ("Anthropic. (2026, November 9). <em>Claude Fable 5.2 and Claude Mythos 5.2</em>.", "https://www.anthropic.com/claude-fable-and-mythos-5-2"),
 "anth_price": ("Anthropic. (2026). <em>Pricing</em>. Claude Platform documentation. Retrieved December 19, 2026.", "https://platform.claude.com/docs/en/about-claude/pricing"),
 "dm_cards": ("Google DeepMind. (2026). <em>Model cards</em> (Gemini 4 Argon, Carbon, Hydrogen, Neon and Audio; Gemini Omni 1.2 Flash; Nano Banana 3; Lyria 4; Genie). Retrieved December 19, 2026.", "https://deepmind.google/models/model-cards/"),
 "fello": ("Fello AI. (2026). <em>Gemini 4 models compared: Argon, Carbon, Hydrogen and Neon</em>. [Tier 3]", "https://felloai.com/gemini-4-models-compared/"),
 "gemma4": ("Google Open Source Blog. (2026, April 2). <em>Gemma 4: Expanding the Gemmaverse with Apache 2.0</em>.", "https://opensource.googleblog.com/2026/03/gemma-4-expanding-the-gemmaverse-with-apache-20.html"),
 "nv_gtc": ("NVIDIA. (2026, March 16). <em>NVIDIA expands open model families to power the next wave of agentic, physical and healthcare AI</em> [Press release].", "https://nvidianews.nvidia.com/news/nvidia-expands-open-model-families-to-power-the-next-wave-of-agentic-physical-and-healthcare-ai"),
 "cosmos3": ("NVIDIA. (2026, May 31). <em>NVIDIA launches Cosmos 3, the open frontier foundation model for physical AI</em> [Press release].", "https://nvidianews.nvidia.com/news/nvidia-launches-cosmos-3-the-open-frontier-foundation-model-for-physical-ai"),
 "cosmos25": ("NVIDIA et al. (2025). <em>World simulation with video foundation models for physical AI</em> (Cosmos-Predict2.5 and Cosmos-Transfer2.5; v2, February 2026). arXiv:2511.00062.", "https://arxiv.org/abs/2511.00062"),
 "nemospeech": ("NVIDIA. (2026). <em>nemotron-speech-streaming-en-0.6b</em> [Model card]. Hugging Face. Retrieved December 19, 2026.", "https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b"),
 "nv_dec": ("NVIDIA. (2026, December 1). <em>NVIDIA open models advance frontier for enterprises and industries</em> [Press release].", "https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries"),
 "foxbiz": ("Fox Business. (2026, October 4). <em>Elon Musk rebrands SpaceXAI following Trump directive</em>. [Tier 2]", "https://www.foxbusiness.com/technology/elon-musk-rebrands-spacexai-following-trump-directive"),
 "grokdocs": ("SpaceXSI. (2026). <em>Models and pricing</em>. Grok API documentation. Retrieved December 19, 2026.", "https://docs.grok.com/developers/models"),
 "grokrn": ("SpaceXSI. (2026). <em>Release notes</em>. Grok API documentation. Retrieved December 19, 2026.", "https://docs.grok.com/developers/release-notes"),
 "musespark": ("Meta. (2026, April 8). <em>Introducing Muse Spark: MSL's first model, purpose-built to prioritize people</em>. Meta Newsroom.", "https://about.fb.com/news/2026/04/introducing-muse-spark-meta-superintelligence-labs/"),
 "museimage": ("Meta AI. (2026, July 7). <em>Introducing Muse Image and Muse Video</em>.", "https://ai.meta.com/blog/introducing-muse-image-muse-video-msl/"),
 "muse_wiki": ("Wikipedia. (2026). <em>Muse (language model)</em>. Retrieved December 19, 2026. [Tier 3]", "https://en.wikipedia.org/wiki/Muse_(language_model)"),
 "spark_open": ("SiliconANGLE. (2026, October 15). <em>Meta releases 816B-parameter Muse Spark Open for coding and agent work</em>. [Tier 2]", "https://siliconangle.com/2026/10/15/meta-releases-816b-parameter-muse-spark-open-for-coding-and-agent-work/"),
 "mai_build": ("Microsoft AI. (2026, June 2). <em>Building a hill-climbing machine: Launching seven new MAI models</em>.", "https://microsoft.ai/news/building-a-hillclimbing-machine-launching-seven-new-mai-models/"),
 "mai_ignite": ("Microsoft AI. (2026, November 17). <em>Microsoft Ignite 2026</em>.", "https://microsoft.ai/news/microsoft-ignite-2026/"),
 "qwen_studio": ("Alibaba Cloud. (2026). <em>Model Studio: Newly released models</em>. Retrieved December 19, 2026.", "https://www.alibabacloud.com/help/en/model-studio/newly-released-models"),
 "qwen_wiki": ("Wikipedia. (2026). <em>Qwen</em>. Retrieved December 19, 2026. [Tier 3]", "https://en.wikipedia.org/wiki/Qwen"),
 "nova2": ("Amazon Web Services. (2025, December 2). <em>Amazon Nova 2 foundation models now available in Amazon Bedrock</em> [What's New].", "https://aws.amazon.com/about-aws/whats-new/2025/12/nova-2-foundation-models-amazon-bedrock"),
 "ergo_gw": ("GeekWire. (2026, December 1). <em>Amazon shifts AI strategy with new open-weights Ergo model and faster Trainium3SR system</em>. [Tier 2]", "https://www.geekwire.com/2026/12/01/amazon-shifts-ai-strategy-with-new-open-weights-ergo-model-and-faster-trainium3sr-system/"),
 "ergo_card": ("Amazon Web Services. (2026). <em>Amazon Ergo 1.0</em> [Model card]. Amazon Bedrock User Guide. Retrieved December 19, 2026.", "https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.md"),
 "apple_afm3": ("Apple Machine Learning Research. (2026, June 8). <em>Introducing the third generation of Apple's foundation models</em>.", "https://machinelearning.apple.com/research/introducing-third-generation-of-apple-foundation-models"),
 "cohere_aplus": ("Cohere. (2026). <em>Command A+</em> [Model documentation]. Retrieved December 19, 2026.", "https://docs.cohere.com/docs/command-a-plus"),
 "ds_v4": ("DeepSeek. (2026, April 24). <em>DeepSeek-V4 Preview release</em> [API news].", "https://api-docs.deepseek.com/news/news260424"),
 "ds_v4pro": ("DeepSeek. (2026, August 13). <em>DeepSeek-V4-Pro general availability</em> [API news].", "https://api-docs.deepseek.com/news/news260813"),
 "ds_v41": ("DeepSeek. (2026, September 10). <em>DeepSeek-V4.1-Flash release</em> [API news].", "https://api-docs.deepseek.com/news/news260910"),
 "ds_price": ("DeepSeek. (2026). <em>Models and pricing</em>. DeepSeek API documentation. Retrieved December 19, 2026.", "https://api-docs.deepseek.com/quick_start/pricing"),
 "mistral_l4": ("Mistral AI. (2026). <em>Mistral Large 4</em> [Model documentation]. Retrieved December 19, 2026.", "https://docs.mistral.ai/models/mistral-large-4-0"),
 "mistral_cl": ("Mistral AI. (2026). <em>Changelogs</em>. Mistral AI documentation. Retrieved December 19, 2026.", "https://docs.mistral.ai/resources/changelogs"),
 "kimi_k31": ("TechNode. (2026, November 5). <em>Moonshot AI releases Kimi K3.1 Pro model weights</em>. [Tier 2]", "https://technode.com/2026/11/05/moonshot-ai-releases-kimi-k3-1-pro-model-weights/"),
 "kimi_price": ("QCode. (2026, October 26). <em>Kimi K3.1 Pro API pricing: official $2 / $10 per MTok</em>. [Tier 3]", "https://qcode.cc/en/kimi-k3-1-pro-api-pricing"),
 "zai_notes": ("Z.ai. (2026). <em>Release notes</em>. Z.ai developer documentation. Retrieved December 19, 2026.", "https://docs.z.ai/release-notes"),
 "glm54": ("OrcaRouter. (2026, December 2). <em>GLM-5.4's API is live at GLM-5.3 prices: $1.40 in, $4.40 out</em>. [Tier 3]", "https://www.orcarouter.ai/blog/glm-5-4-api-live-pricing"),
 "aiindex": ("Stanford Institute for Human-Centered Artificial Intelligence. (2026). <em>The AI Index 2026 Annual Report</em>, Chapter 2: Technical performance. Stanford University.", "https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf"),
 "arena": ("Arena. (2026). <em>Text leaderboard</em>. Snapshot read December 17, 2026. [Tier 2]", "https://arena.ai/leaderboard/text"),
 "opc": ("Office of the Privacy Commissioner of Canada. (2009, January 27). <em>Guidelines for processing personal data across borders</em>.", "https://www.priv.gc.ca/en/privacy-topics/airports-and-borders/gl_dab_090127/"),
 "law25": ("Québec. <em>Act respecting the protection of personal information in the private sector</em>, CQLR c P-39.1, as amended by the Act to modernize legislative provisions as regards the protection of personal information (Law 25), s. 17. Retrieved December 19, 2026.", "https://www.legisquebec.gouv.qc.ca/en/document/cs/P-39.1"),
}

S = []
def sec(num, title, *blocks): S.append({"num": str(num), "title": title, "blocks": list(blocks)})
P = lambda t: {"p": t}
H = lambda t: {"h3": t}
L = lambda items, ordered=False: {"list": items, "ordered": ordered}
T = lambda n, cap, head, rows, note=None: {"table": dict(n=n, caption=cap, head=head, rows=rows, **({"note": note} if note else {}))}
C = lambda t: {"callout": t}
FIG = lambda n, alt, cap, src="": {"fig": {"id": f"fig{n}", "n": n, "alt": alt, "caption": cap, "source": src}}

ABSTRACT = ("Since 2023 the leading AI labs have moved from single flagship models to families of related releases that span text, images, video, audio, simulated worlds and robot control. This review maps those families for fifteen labs (Alibaba, Amazon, Anthropic, Apple, Cohere, DeepSeek, Google DeepMind, Meta, Microsoft, Mistral AI, Moonshot AI, NVIDIA, OpenAI, SpaceXSI and Zhipu AI) as of December 2026. A catalog of 172 lineage releases was compiled from official model catalogs, launch announcements, model cards and press releases, with flagged secondary sources. Five entries are announced or in preview rather than released, and four carry official names that differ from common usage. The labs are compared on lineage, output modalities, cadence, licensing, prices and leaderboard position. Four patterns stand out. Labs sell named capability tiers updated on separate schedules. The most active labs released a major text model every one to two months in 2026. Licensing has split: nine labs keep their flagship closed, while six, including NVIDIA and Amazon, publish their flagship's weights; those with API prices list them at a fraction of the closed flagships' prices. Physical AI, meaning world models, robotics and driving, has become a product line in its own right. Access is also subject to state action: in June 2026 a US export-control directive led one lab to suspend two frontier models worldwide for about three weeks. For small and mid-sized firms, the evidence favors choosing models by tier and task, routing work across vendors and keeping a self-hostable open model in reserve.")

# ------------------------------------------------------------------ 1
sec(1, "Introduction",
 P("<em>Revised December 2026. This edition extends the review from eight to fifteen labs: the catalog, every figure and every table now include Amazon, Apple, Cohere, DeepSeek, Mistral AI, Moonshot AI and Zhipu AI.</em>"),
 P("In 2023 most buyers of artificial intelligence (AI) services could name one flagship model per lab. By the end of 2026 each leading lab sells a family: several capability tiers of a text model, separate models for images, video, music and speech, and in some cases models that simulate physical worlds or control robots and vehicles. New versions arrive within weeks of each other, names change, and models are retired sooner than many procurement cycles run."),
 P("Most practitioners do not follow vendor documentation across fifteen labs. They rely on news coverage, newsletters and summary graphics, which are useful but fragile: they mix official product names with informal labels, omit intermediate releases and go out of date quickly. For a firm choosing an AI platform, those errors are not cosmetic. They affect which model a team trials, how it judges a vendor's breadth and whether it notices that a model it relies on is being withdrawn."),
 P("This paper has three aims. The first is to map the model families of fifteen labs release by release, with each entry tied to a source and graded by the strength of that source. The second is to synthesize what the literature, most of it vendor documentation and technical press, shows about each lab's lineage, licensing and market positioning as of December 2026. The third is to draw out the structural trends and their implications for small and mid-sized enterprises (SMEs) and industrial users, with Canadian conditions in mind. Section 2 sets out the method, Section 3 presents the catalog, Section 4 reviews each lab in alphabetical order, Section 5 compares them, Section 6 discusses trends, Section 7 draws implications and Sections 8 and 9 give limitations and conclusions. Evidence is as of December 19, 2026."))

# ------------------------------------------------------------------ 2
sec(2, "Method",
 H("2.1 Scope and lab selection"),
 P("The selection is purposive rather than exhaustive. Six labs were included because each had a flagship text model among the leading entries of the Arena text leaderboard during 2026 or a widely used open-weight family: Alibaba, Anthropic, Google DeepMind, Meta, OpenAI and SpaceXSI (the AI unit of SpaceX, formerly xAI). Two more were included for coverage of the market rather than leaderboard position: NVIDIA, the main publisher of open models for robotics, driving and world simulation, and Microsoft, a major cloud provider building its own model family alongside a partnership with another lab. Seven more were added in this revision because buyers meet them in practice: Amazon and Apple, whose models are built into a major cloud platform and a large device base; Cohere, which sells to enterprises with private-deployment options; and DeepSeek, Mistral AI, Moonshot AI and Zhipu AI, whose open-weight models are among the most widely used for self-hosting. The first edition covered the first eight labs; the catalog, figures and tables now cover all fifteen."),
 H("2.2 Release catalog and inclusion rule"),
 P("For each lab, model families were identified by output type (text, image and video, audio and speech, world simulation, robotics, driving) and by named tier within the text line (for example Haiku, Sonnet and Opus). Within each family the catalog records lineage releases: the first model of each new generation or tier, and the latest version of each tier at the cut-off. Minor point updates, regional variants and fine-tuned derivatives were left out. The rule is applied family by family, so a lab with more tiers has more entries; the counts describe the shape of each lab's line-up, not how much it ships. The catalog holds 172 entries and is available as a download."),
 H("2.3 Evidence and grading"),
 P("Sources were graded in three tiers. Tier 1 is the lab's own model catalogs, documentation, model cards, launch posts and press releases. Tier 2 is established technical press and independent benchmark operators. Tier 3 is encyclopedia entries and aggregator or review sites, used only where Tiers 1 and 2 were silent. Tier 2 and Tier 3 sources are marked in the reference list. Searches were run from December 1 to 19, 2026 by one reviewer, using each lab's name with each family and model name in a general web search and in the vendor's own catalog. Each entry was then graded as released, released under an official name that differs from common usage, or announced or in preview only. Independent fact and reference checks and adversarial reviews were run on earlier drafts. Searching vendors' own catalogs and release notes proved essential: several models that secondary coverage left unclear were documented there."),
 H("2.4 Comparative data"),
 P("For the cross-lab comparison, list prices in US dollars per million input and output tokens at standard context length, context windows, license terms and leaderboard positions were collected for each lab's current flagship and low-cost tier where a source could be found. A token is a word or part of a word, the unit in which model use is billed; the context window is the amount of text, in tokens, that a model can take in at once. Leaderboard positions are reported with the date of the snapshot, because they changed within days of the cut-off. All figures were drawn from the coded datasets, which accompany the paper."))

# ------------------------------------------------------------------ 3
sec(3, "The Release Catalogue",
 P("Table 1 summarizes the catalog by lab, and Figures 1a and 1b map it. All 172 entries are documented, most by Tier 1 or Tier 2 sources; Tier 3 sources are flagged in the reference list. Five are announced or in preview rather than released: Amazon's Nova 2 Pro and Nova 2 Omni, NVIDIA's Nemotron 4 and GR00T 2, and Meta's Muse Video. Four have official names that differ from the names in common use (Table 2). Several current names that may look informal are official, including OpenAI's Astra, Sol, Terra and Luna tiers [@openai_models], Google's Gemini 4 Argon, Carbon, Hydrogen and Neon [@dm_cards, @fello], Anthropic's Fable and Mythos line [@glasswing, @fable52], Meta's Muse family [@musespark] and Apple's AFM 3 Core, Core Advanced, Cloud and Cloud Pro [@apple_afm3]."),
 T(1, "Release catalog by lab (status as of December 19, 2026).",
   ["Lab", "Families", "Lineage releases", "Announced or preview", "Official name differs", "Notes"],
   [["Alibaba", "3", "10", "0", "0", "Flagship closed from Qwen 4; Wan 3.0 closed"],
    ["Amazon", "4", "10", "2", "0", "Open-weight Ergo added December 2026; Nova 2 Pro and Omni in preview"],
    ["Anthropic", "4", "18", "0", "0", "Fourth tier (Fable/Mythos) above Opus from 2026"],
    ["Apple", "3", "9", "0", "0", "On-device and Private Cloud Compute models; no per-token API"],
    ["Cohere", "4", "10", "0", "0", "Enterprise focus; Command A+ under Apache 2.0"],
    ["DeepSeek", "3", "8", "0", "0", "Open by default; V4-Pro and V4.1-Flash on the API"],
    ["Google DeepMind", "6", "19", "0", "1", "Gemini 4 uses element names; Argon traffic routed to Carbon"],
    ["Meta", "3", "9", "1", "0", "Proprietary Muse line plus open Glimmer and Spark Open"],
    ["Microsoft", "4", "11", "0", "1", "First-party MAI line launched 2025–2026"],
    ["Mistral AI", "4", "10", "0", "0", "Open flagship (Large 4) alongside hosted models"],
    ["Moonshot AI", "2", "7", "0", "0", "Kimi text models published with open weights"],
    ["NVIDIA", "5", "13", "2", "1", "Open by default; physical-AI families"],
    ["OpenAI", "4", "15", "0", "1", "GPT-6 tiers updated on separate schedules"],
    ["SpaceXSI", "3", "11", "0", "0", "Text models updated roughly monthly from July to September 2026"],
    ["Zhipu AI", "3", "12", "0", "0", "Open GLM line; newest flagship, GLM-5.4, hosted only so far"],
    ["<strong>All labs</strong>", "<strong>55</strong>", "<strong>172</strong>", "<strong>5</strong>", "<strong>4</strong>", ""]],
   "Inclusion rule in Section 2.2: counts reflect the number of families and tiers, not release volume."),
 T(2, "Releases whose official name differs from common usage, and releases not yet generally available.",
   ["Lab", "Name in common use", "Official name or status", "Source"],
   [["Amazon", "Nova 2 Pro", "Announced in preview December 2, 2025; general availability not found by the cut-off", "[@nova2]"],
    ["Amazon", "Nova 2 Omni", "Announced in preview December 2, 2025; general availability not found by the cut-off", "[@nova2]"],
    ["OpenAI", "GPT-Live 1.1", "GPT-Live; the API catalog lists gpt-live-1.2", "[@openai_models]"],
    ["Google DeepMind", "Omni 1.2", "Gemini Omni 1.2 Flash", "[@dm_cards]"],
    ["Microsoft", "MAI Code 1", "MAI-Code-1-Flash", "[@mai_build]"],
    ["NVIDIA", "Cosmos 2.5", "Cosmos-Predict2.5 and Cosmos-Transfer2.5", "[@cosmos25]"],
    ["NVIDIA", "Nemotron 4", "Announced December 1, 2026; first model (Super) due early 2027", "[@nv_dec]"],
    ["NVIDIA", "GR00T 2", "Announced; early access to follow", "[@nv_dec]"],
    ["Meta", "Muse Video", "Previewed July 7, 2026 alongside Muse Image", "[@museimage]"]]),
 FIG("1a", "Eight panels, one per lab, for Alibaba, Amazon, Anthropic, Apple, Cohere, DeepSeek, Google DeepMind and Meta, each with horizontal rows for its model families such as text, image and video, audio, world and speech. Dots along each row mark lineage releases in order. Filled dots are released models; an open ring marks Google's Gemini Omni 1.2 Flash, whose official name differs from common usage; hollow grey dots with italic labels are announced or preview models: Amazon's Nova 2 Pro and Nova 2 Omni and Meta's Muse Video.",
     "Model-family lineages, part 1: Alibaba to Meta, December 2026. Each row is a family, with releases in order (not to time scale). Google's Gemini 4 element models have a row of their own. Open rings mark releases whose official name differs from common usage, and grey italic labels mark announced or preview models (Table 2). Data: release catalog download."),
 FIG("1b", "Seven panels for Microsoft, Mistral AI, Moonshot AI, NVIDIA, OpenAI, SpaceXSI and Zhipu AI, laid out as in Figure 1a. Open rings mark Microsoft's MAI-Code-1-Flash, NVIDIA's Cosmos-Predict2.5 and OpenAI's GPT-Live, whose official names differ from common usage; hollow grey dots with italic labels are NVIDIA's announced Nemotron 4 and GR00T 2.",
     "Model-family lineages, part 2: Microsoft to Zhipu AI, December 2026. The GPT-6 row shows the latest version of each OpenAI tier; the tiers run in parallel rather than in sequence. Symbols as in Figure 1a. Data: release catalog download."))

# ------------------------------------------------------------------ 4
sec(4, "Lab-by-Lab Synthesis",
 H("4.1 Alibaba"),
 P("Alibaba's Qwen language models were published with open weights through Qwen 3.8, whose largest checkpoint was released in August 2026 under Alibaba's own license rather than Apache 2.0 [@qwen_wiki]. With Qwen 4 the company split the line: Qwen4-Max, released on November 16, 2026, is available only through its cloud service, while Qwen4-35B-A3B followed on December 4 as an open-source release [@qwen_studio]. The suffix means 35 billion parameters in total, of which about 3 billion are active for each token, a mixture-of-experts design that routes each token through a small subset of the network to cut computing cost. The current media models are hosted services: the Wan 3.0 video model, Qwen-Image 3.0 and the Qwen-Audio 3.0 and 3.1 speech models are offered through Alibaba's cloud rather than as downloadable weights [@qwen_studio]."),
 H("4.2 Amazon"),
 P("Amazon's first-party models are sold through its Bedrock cloud service. The Nova 2 family, announced on December 2, 2025, comprised Nova 2 Lite, a low-cost reasoning model with a context window of one million tokens; Nova 2 Sonic, a speech-to-speech model, succeeded by Nova 2.5 Sonic in October 2026; and Nova 2 Pro and Nova 2 Omni, released in preview, the latter able to generate images as well as text [@nova2]. On December 1, 2026 Amazon added Ergo, its first model with open weights and its most capable generally available model: a mixture-of-experts model with 1.1 trillion parameters in total and 55 billion active, listed on Bedrock at USD 1 and USD 3 per million input and output tokens [@ergo_card]. Amazon bills it as a frontier model, a label it no longer applies to Nova [@ergo_gw]."),
 H("4.3 Anthropic"),
 P("Anthropic kept its Haiku, Sonnet and Opus tiers and added a fourth tier above Opus. Claude Mythos Preview was announced on April 7, 2026 and offered only to Project Glasswing partners and invited organizations, a program for finding and fixing software vulnerabilities, because of its capabilities in cyber operations [@glasswing]. On June 9 the line split into Claude Fable 5, generally available with additional safeguards, and the restricted Claude Mythos 5. On June 12, following a US Department of Commerce export-control directive restricting access by foreign nationals, Anthropic suspended both models worldwide [@gtlaw]. The controls were lifted on June 30 and Fable 5 was restored to users globally on July 1 [@anth_redeploy]. Version 5.2 followed on November 9 [@fable52]. Below the Fable tier, Opus 5 and the Claude 5.5 family of Opus, Sonnet and Haiku were released in the second half of 2026 [@anth_price]. All Claude models are proprietary."),
 H("4.4 Apple"),
 P("Apple's models power its own operating systems rather than a paid API. The third generation of Apple Foundation Models (AFM), announced on June 8, 2026 and custom-built in collaboration with Google, comprises five models: two on-device models, AFM 3 Core with three billion parameters and the more capable AFM 3 Core Advanced, and three server models on Apple's Private Cloud Compute, AFM 3 Cloud, the ADM 3 Cloud image model and AFM 3 Cloud Pro [@apple_afm3]. They succeed the earlier generations of on-device and server models (Figure 1a). No per-token price was found for these models, so Apple is not included in the price comparison. All AFM models are proprietary."),
 H("4.5 Cohere"),
 P("Cohere sells mainly to enterprises. Its Command line runs from Command R+ in 2024 through Command A and its vision and reasoning variants in 2025 (Figure 3), several published with weights under non-commercial terms. Command A+ is a mixture-of-experts model with 218 billion parameters in total and 25 billion active; it reads text and images, is published under Apache 2.0 and is free to try within rate limits, with production use through Cohere's Model Vault service [@cohere_aplus]. Cohere's line-up also includes embedding and reranking models for document search, a speech-recognition model and the Aya research models (Figure 1a)."),
 H("4.6 DeepSeek"),
 P("DeepSeek publishes its models with open weights. After the V3 and R1 models of 2024 and 2025 (Figure 3), the V4 preview of April 24, 2026 introduced V4-Pro, with 1.6 trillion parameters in total, and the smaller V4-Flash, both open-sourced with context windows of one million tokens [@ds_v4]. V4-Pro, the flagship, became generally available on August 13 [@ds_v4pro], and V4.1-Flash followed on September 10 with native image understanding [@ds_v41]. At peak hours the API lists V4-Pro at USD 1.32 and USD 3.96 per million input and output tokens and V4.1-Flash at USD 0.30 and USD 1.20, with half price at other times; the same page lists text-to-speech and speech-recognition services [@ds_price]."),
 H("4.7 Google DeepMind"),
 P("Google DeepMind covers the most output types of the fifteen labs (Figure 2). Gemini 4 replaced the Pro and Flash names with element names. Argon became generally available on October 13, 2026, followed by Carbon on November 10, Hydrogen on November 12 and Neon on November 18 [@dm_cards]. Carbon is positioned as the strongest model, Neon as matching it at high reasoning settings but faster, and Hydrogen as the low-cost tier with a free allowance; from December 15, requests to Argon have been routed to Carbon [@fello]. Gemini 3.8 preceded the Gemini 4 line in September 2026 [@dm_cards]. Gemma 4, released on April 2, 2026 in sizes up to 31 billion parameters, was the first Gemma family under the Apache 2.0 license, which the Open Source Initiative (OSI) recognizes as an open-source license [@gemma4]. The media line includes the Veo 3.1 video models, Gemini Omni 1.2 Flash, the Nano Banana 3 image model, the Lyria 4 music model, Gemini 4 Audio for live speech and translation, and the Genie world models [@dm_cards]."),
 H("4.8 Meta"),
 P("After Llama 4 in April 2025, Meta's new models came from Meta Superintelligence Labs. Muse Spark, released on April 8, 2026, was the first of them and the first of a proprietary series [@musespark]. Muse Image followed on July 7, alongside a preview of Muse Video [@museimage]. Open weights continued in a supporting role with Muse Glimmer, a small model under Apache 2.0, in August; Meta's closed frontier model, Muse Wonder, followed on October 12 [@muse_wiki]. On October 15 Meta published the weights of Muse Spark Open, a mixture-of-experts model with 816 billion parameters in total and 42 billion active, under a new Muse Model License that sets commercial conditions, so it is open weight but not open source [@spark_open]."),
 H("4.9 Microsoft"),
 P("Microsoft AI is building its own MAI family alongside its partnership with OpenAI and presents data lineage, meaning no distillation from other labs' models, as a selling point [@mai_build]. Seven models launched on June 2, 2026, among them MAI-Thinking-1, MAI-Code-1-Flash, MAI-Image-2.5 and MAI-Voice-2 [@mai_build]. On November 17 Microsoft added MAI Code 2, MAI-Image-2.7 and MAI Realtime 1, a real-time speech model available to try in its MAI Labs program; it reports that Code 2 approaches frontier coding performance at a fraction of the price, a vendor claim that was not independently checked [@mai_ignite]. All MAI models are proprietary."),
 H("4.10 Mistral AI"),
 P("Mistral AI offers both open-weight and hosted models. Mistral Large 3 and the small Ministral 3 models were released in December 2025 and Mistral Medium 3.5, also published with weights, in April 2026 [@mistral_cl]. Mistral Large 4, previewed on October 6 and now generally available, has a context window of one million tokens, is published under the Mistral Ecosystem Open Weight License and is listed at USD 0.70 and USD 2.10 per million input and output tokens [@mistral_l4]. The Voxtral line covers speech recognition and, since March 2026, speech generation [@mistral_cl]."),
 H("4.11 Moonshot AI"),
 P("Moonshot AI's Kimi models are published with open weights and are aimed at agentic coding, in which a model writes and runs code over many steps. Kimi K3.1 Pro, its flagship, was released on October 23, 2026 together with a faster Highspeed variant and is listed at USD 2 and USD 10 per million input and output tokens, with the Highspeed variant at twice that [@kimi_price]. Its weights were published on Hugging Face in early November [@kimi_k31]. It followed Kimi K2.6 in April and Kimi K3 in July (Figure 3)."),
 H("4.12 NVIDIA"),
 P("NVIDIA releases all of its models, flagships included, with open weights. At its GTC conference on March 16, 2026 it expanded the Nemotron 3 family with new models, the Isaac GR00T N1.7 model for humanoid robots and Alpamayo 1.5 for autonomous driving [@nv_gtc]. Cosmos 3, an open world model that combines visual reasoning with generation of video and robot actions, was launched on May 31 [@cosmos3]; it followed Cosmos-Predict2.5 and Cosmos-Transfer2.5 from October 2025 [@cosmos25]. A streaming speech-recognition model is published as Nemotron Speech under the NVIDIA Open Model License [@nemospeech]. On December 1, 2026 NVIDIA announced the Nemotron 4 family, with its first model due in early 2027, the GR00T 2 robot model with early access to follow, and Alpamayo 2 Edge for industrial vehicles, humanoids, mobile robots and quadrupeds [@nv_dec]."),
 H("4.13 OpenAI"),
 P("After GPT-5 and its point versions, OpenAI moved in 2026 to named tiers: Sol, Terra and Luna, with Astra above them. The tiers are updated separately, so the current line-up mixes version numbers: GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra and GPT-6 Luna [@openai_models]. GPT-6.3 Astra, released on December 11, 2026, processes audio and video natively [@gpt63] and is listed at USD 8 and USD 40 per million input and output tokens through the application programming interface (API), the route by which software calls a model, with a context window of 1.05 million tokens [@openai_models]. Video generation (Sora 2), image generation (GPT Image 2.6), real-time speech (gpt-realtime-2.1) and GPT-Live, a voice model that can listen and speak at the same time, follow their own versioning [@openai_models]. All current OpenAI models are proprietary."),
 H("4.14 SpaceXSI"),
 P("SpaceX absorbed xAI in a deal reported at about USD 1.25 trillion for the combined group; the AI unit was renamed SpaceXAI in July 2026 and SpaceX Super Intelligence (SpaceXSI) in October [@foxbiz]. Grok text models were updated roughly monthly from July to September 2026 [@grokrn]. The flagship, Grok 4.7, released on September 21, is listed at USD 2 and USD 6 per million input and output tokens with a context window of 500,000 tokens [@grokdocs]. The Grok Imagine image and video models are offered through the same API [@grokdocs], and the Grok Voice line was released as version 1.0 in April, 2.0 in July and 3 in October 2026 [@grokrn]. Current Grok models are proprietary."),
 H("4.15 Zhipu AI"),
 P("Zhipu AI, which operates internationally as Z.ai, has published the weights of most of its GLM models. GLM-5 appeared on February 12, 2026 and was followed by GLM-5.1, 5.2 and 5.3 at intervals of about two months [@zai_notes]. GLM-5.4, the first GLM model built on a looped transformer architecture that passes its layers through the network twice, reached subscribers on November 23 and the API on December 2 at USD 1.40 and USD 4.40 per million input and output tokens, the same as GLM-5.3; its weights had not been published by the cut-off [@glm54]. The line also includes the GLM-5V-Turbo vision model, the GLM-Image generator and the CogVideoX video models (Figure 1b)."))

# ------------------------------------------------------------------ 5
sec(5, "Cross-Lab Comparison",
 H("5.1 Output modalities"),
 P("Figure 2 scores each lab's released first-party families by what they produce: text, images, video, music, speech, simulated worlds, robot actions and driving actions. Google DeepMind covers six of the eight columns, NVIDIA five, Alibaba, OpenAI and SpaceXSI four, DeepSeek, Microsoft and Zhipu AI three, Amazon, Apple, Meta, Mistral AI and Moonshot AI two, and Anthropic and Cohere one. Inputs are not scored: many text models also read images, documents or audio, and GPT-6.3 Astra processes audio and video natively [@gpt63], so the matrix measures breadth of generation, not breadth of understanding. Availability of open weights is shown beside the matrix and not counted. Breadth is also not quality; the matrix shows which vendor could cover a multimodal workflow alone and which would need a second supplier."),
 FIG(2, "Matrix with fifteen labs as rows in alphabetical order and eight output columns: text, image, video, music, speech or realtime, world model, robotics and driving. Filled squares mark released first-party families. Google DeepMind has six filled squares, NVIDIA five, Alibaba, OpenAI and SpaceXSI four, DeepSeek, Microsoft and Zhipu AI three, Amazon, Apple, Meta, Mistral AI and Moonshot AI two, and Anthropic and Cohere one. Open squares mark Amazon's Nova 2 Omni image output and Meta's Muse Video, both in preview. A separate column notes that ten labs have an open-weight model in the catalog; Anthropic, Apple, Microsoft, OpenAI and SpaceXSI do not, although OpenAI and Microsoft publish small open models outside the cataloged families.",
     "Output modalities of released first-party model families, December 2026. A filled square means a released family that generates that output; an open square means a preview or announced model. Input modalities are not scored. The number after each lab counts filled squares; the open-weight column is not counted. The basis for each cell is in the data download."),
 H("5.2 Release cadence"),
 P("Figure 3 places the major text-model releases of each lab on a common time axis. In 2026 Anthropic, Google DeepMind and OpenAI each made six such releases, an average of about 1.4, 1.5 and 1.5 months apart; Zhipu AI made five, about 2.3 months apart, and Alibaba, Meta and Moonshot AI four, about 3.2, 2.1 and 2.9 months apart. Updates to individual tiers came faster still: Google released four Gemini 4 models within about five weeks [@dm_cards, @fello]. Models are also withdrawn sooner: requests to Gemini 4 Argon were routed to its successor 63 days after general availability [@dm_cards, @fello]. A capability ranking taken in one quarter is unlikely to hold in the next."),
 FIG(3, "Timeline from mid-2023 to December 2026 with one row per lab in alphabetical order. Markers show major text-model releases, filled for closed models and hollow for models with published weights; each lab has its own marker shape. The 2026 band is dense for Alibaba, Anthropic, Google DeepMind, OpenAI and Zhipu AI. Each row ends with a label naming the lab's latest release.",
     "Major text-model releases by lab, mid-2023 to December 19, 2026. Filled markers are closed releases; hollow markers have published weights. The shaded band marks 2026; overlapping markers are separate releases close in time. The set follows the inclusion rule in Section 2.2 and omits point updates, so it shows rhythm rather than total output."),
 H("5.3 Licensing: open and closed weights"),
 P("As of the cut-off, nine of the fifteen labs keep their flagship closed (Table 3). Here the flagship is the most capable generally available model. Six publish its weights: Amazon (Ergo), Cohere (Command A+), DeepSeek (V4-Pro), Mistral AI (Mistral Large 4), Moonshot AI (Kimi K3.1 Pro) and NVIDIA (Nemotron 3). Alibaba, Google DeepMind, Meta and Zhipu AI pair a closed flagship with earlier or lower-tier open models; Zhipu has said that GLM-5.4's weights will follow [@glm54]. Anthropic, Apple, Microsoft, OpenAI and SpaceXSI have no open-weight model among the cataloged families, though OpenAI's gpt-oss and Microsoft's Phi small models are open. The Stanford AI Index reports that the gap on the Arena leaderboard between the best closed and the best open model widened from 0.5% of rating in August 2024 to 3.3% in March 2026 [@aiindex]. As of March 2026, then, the best open model trailed the best closed one slightly; the December open flagships were not captured on the leaderboard (Table 5). The labs' reasons for releasing open models are not documented in the sources reviewed and are not inferred here."),
 T(3, "Closed and open-weight models by lab, current generation (December 2026).",
   ["Lab", "Closed (API or app only)", "Open weights", "Licence of open models"],
   [["Alibaba", "Qwen4-Max, Wan 3.0, Qwen-Image 3.0, Qwen-Audio", "Qwen4-35B-A3B; Qwen 3.x", "Apache 2.0 for many; Alibaba's own license for Qwen 3.8 [@qwen_wiki]"],
    ["Amazon", "Nova 2 Lite, Nova 2 Sonic; Nova 2 Pro and Omni in preview", "Ergo", "Amazon's own terms; check before use [@ergo_gw]"],
    ["Anthropic", "All Claude, Fable and Mythos models", "None", "—"],
    ["Apple", "All AFM models", "None", "—"],
    ["Cohere", "Embedding and reranking models", "Command A+; Transcribe", "Apache 2.0 [@cohere_aplus]"],
    ["DeepSeek", "Speech services", "V4 Preview (Pro and Flash); V4.1-Flash; earlier V and R models", "Weights on Hugging Face; check each repository's license [@ds_v41]"],
    ["Google DeepMind", "Gemini 4, Omni, Nano Banana, Lyria, Genie", "Gemma 4", "Apache 2.0 [@gemma4]"],
    ["Meta", "Muse Spark, Muse Wonder, Muse Image", "Muse Glimmer; Muse Spark Open; Llama 2–4", "Apache 2.0 (Glimmer); Muse Model License (Spark Open) [@muse_wiki, @spark_open]"],
    ["Microsoft", "All MAI models", "None in the cataloged families (Phi lies outside them)", "—"],
    ["Mistral AI", "Mistral Medium 3; Voxtral Transcribe 2 batch model", "Mistral Large 4; Large 3; Medium 3.5 (API retired October 31); Ministral 3; Voxtral; Voxtral TTS", "Mistral Ecosystem Open Weight License (Large 4) [@mistral_l4]"],
    ["Moonshot AI", "—", "Kimi K3.1 Pro; K3; K2.x; Kimi-VL; Kimi-Audio", "Model-specific Kimi licenses; check each model card"],
    ["NVIDIA", "—", "Nemotron 3, Cosmos 3, GR00T N1.7, Alpamayo 1.5 and 2 Edge", "NVIDIA Open Model License and related terms; check each model [@nemospeech]"],
    ["OpenAI", "All GPT-6, image, video and voice models", "None in the cataloged families (gpt-oss lies outside them)", "—"],
    ["SpaceXSI", "Grok 4.x, Imagine, Grok Voice", "None current", "—"],
    ["Zhipu AI", "GLM-5.4 (weights not yet published); GLM-5V-Turbo", "GLM-5 to 5.3; GLM-Image", "MIT for recent GLM releases; check each model card"]],
   "Check each model card before use: several open licenses restrict commercial scale or use cases."),
 H("5.4 Pricing and context windows"),
 P("Figure 4 and Table 4 show list prices where a source was found. Flagship prices range from USD 0.70 input and 2.10 output per million tokens (Mistral Large 4) to USD 8 and 40 (GPT-6.3 Astra and Claude Fable 5.2) [@mistral_l4, @openai_models, @anth_price]. The closed models of Anthropic, Google DeepMind and OpenAI are priced so that output costs five times input, and Kimi K3.1 Pro follows the same ratio [@kimi_price]. The open-weight flagships of Amazon, DeepSeek and Mistral AI, like the closed GLM-5.4 and Grok 4.7, sit near three times input, at a fraction of the leading closed flagships' rates [@ergo_card, @ds_price, @mistral_l4, @glm54, @grokdocs]. Price gaps within a family are wider than gaps between vendors at the same tier: OpenAI's line-up spans a factor of 80 from Luna to Astra, while mid-tier models from Anthropic, Google DeepMind and OpenAI differ by at most 1.5 times on input price. Gemini 4 Carbon was offered at an introductory USD 2 and 10 until November 30 before moving to USD 4 and 20 [@fello]. Choosing the tier is therefore a larger cost lever than choosing the vendor. Published context windows are 1.05 million tokens for GPT-6.3 Astra [@openai_models], one million for DeepSeek's models and Mistral Large 4 [@ds_price, @mistral_l4] and 500,000 for Grok 4.7 [@grokdocs]."),
 FIG(4, "Log-log scatter of output price against input price per million tokens, with a marker shape per lab. The closed models of Anthropic, Google DeepMind and OpenAI lie on the line where output costs five times input, from GPT-6 Luna and Claude Haiku 5.5 at 0.10 and 0.50 dollars to GPT-6.3 Astra and Claude Fable 5.2 at 8 and 40 dollars; Kimi K3.1 Pro sits on the same line at 2 and 10. Amazon's Ergo at 1 and 3, DeepSeek V4-Pro at 1.32 and 3.96, Mistral Large 4 at 0.70 and 2.10, GLM-5.4 at 1.40 and 4.40 and Grok 4.7 at 2 and 6 lie near the line where output costs three times input; DeepSeek V4.1-Flash, a low-cost tier, sits at 0.30 and 1.20. Models with identical prices are drawn slightly apart.",
     "API list prices of current tiers, December 2026, in US dollars per million tokens at standard context, both axes logarithmic. Models with identical list prices are offset slightly so each lab's marker is visible. Dotted line: output costs 5 times input; dashed line: 2 times. Long-context surcharges, caching and batch discounts are not shown; labs for which no per-token price was captured (Alibaba, Meta, Microsoft) or which publish none (Apple, Cohere, NVIDIA) are omitted."),
 T(4, "List prices and context windows of flagship and low-cost tiers (December 2026).",
   ["Lab", "Flagship", "Price in / out (USD per M tokens)", "Low-cost tier", "Price in / out"],
   [["Alibaba", "Qwen4-Max", "not captured", "Qwen4-35B-A3B", "open weights (self-host)"],
    ["Amazon", "Ergo", "1 / 3 (Bedrock)", "Nova 2 Lite", "not captured"],
    ["Anthropic", "Claude Fable 5.2", "8 / 40", "Claude Haiku 5.5", "0.10 / 0.50 (prompts up to 100K tokens)"],
    ["Apple", "AFM 3 Cloud Pro", "no per-token price", "AFM 3 Core", "on-device"],
    ["Cohere", "Command A+", "free within rate limits; production via Model Vault", "—", "—"],
    ["DeepSeek", "V4-Pro (1M context)", "1.32 / 3.96 peak; half price off-peak", "V4.1-Flash", "0.30 / 1.20 peak"],
    ["Google DeepMind", "Gemini 4 Carbon", "4 / 20 (from December 1)", "Gemini 4 Hydrogen", "1.50 / 7.50 (free tier available)"],
    ["Meta", "Muse Wonder", "not captured", "Muse Spark Open", "open weights (self-host)"],
    ["Microsoft", "MAI-Thinking-1", "not captured", "—", "—"],
    ["Mistral AI", "Mistral Large 4 (1M context)", "0.70 / 2.10", "Ministral 3", "open weights (self-host)"],
    ["Moonshot AI", "Kimi K3.1 Pro", "2 / 10", "—", "—"],
    ["NVIDIA", "Nemotron 3", "open weights", "Nemotron 3 (smaller sizes)", "open weights"],
    ["OpenAI", "GPT-6.3 Astra (1.05M context)", "8 / 40", "GPT-6 Luna", "0.10 / 0.50"],
    ["SpaceXSI", "Grok 4.7 (500K context)", "2 / 6", "—", "—"],
    ["Zhipu AI", "GLM-5.4 (1M context)", "1.40 / 4.40", "—", "not captured"]],
   "Sources: [@ergo_card], [@anth_price], [@cohere_aplus], [@ds_price], [@fello], [@mistral_l4], [@kimi_price], [@openai_models], [@grokdocs], [@glm54]. List prices change often; confirm on the vendor page before budgeting."),
 H("5.5 Leaderboard position"),
 P("Table 5 reports each lab's flagship on the Arena text leaderboard, which converts crowd-sourced pairwise preference votes between anonymous models into a rating. On December 17, 2026 GPT-6.3 Astra ranked first at 1550, Gemini 4 Carbon second at 1527 and the routed Gemini 4 Argon third at 1523; Muse Wonder was fifth at 1513 and Claude Fable 5.2 sixth at 1507 [@arena]. The rating spread among the leaders is small, and positions changed within days of the cut-off as new models entered. Many other benchmark results for these models are reported by the vendors themselves or depend on the test setup, and several well-known reasoning tests are near their ceiling for frontier models, so they are not compared here."),
 T(5, "Arena text leaderboard position of each lab's flagship, snapshot of December 17, 2026.",
   ["Lab", "Flagship", "Arena text rank (rating)"],
   [["Alibaba", "Qwen4-Max", "not captured"], ["Amazon", "Ergo", "not captured"], ["Anthropic", "Claude Fable 5.2", "6 (1507)"],
    ["Apple", "AFM 3 Cloud Pro", "not listed"], ["Cohere", "Command A+", "not captured"], ["DeepSeek", "V4-Pro", "not captured"],
    ["Google DeepMind", "Gemini 4 Carbon", "2 (1527)"], ["Meta", "Muse Wonder", "5 (1513)"],
    ["Microsoft", "MAI-Thinking-1", "not captured"], ["Mistral AI", "Mistral Large 4", "not captured"], ["Moonshot AI", "Kimi K3.1 Pro", "not captured"],
    ["NVIDIA", "Nemotron 3", "not captured"], ["OpenAI", "GPT-6.3 Astra", "1 (1550)"], ["SpaceXSI", "Grok 4.7", "not captured"], ["Zhipu AI", "GLM-5.4", "not captured"]],
   "Source: [@arena]. \"Not captured\" means no position was found for the model in the snapshot read; Qwen4-Max and MAI-Thinking-1 were not on the board, and Apple's models are not offered for public comparison. Re-check the leaderboard on the date of use."))

# ------------------------------------------------------------------ 6
sec(6, "Trends",
 H("6.1 Named tiers replace version numbers"),
 P("OpenAI (Astra, Sol, Terra, Luna), Google DeepMind (Argon, Carbon, Hydrogen, Neon), Meta (Spark, Wonder, Glimmer) and Anthropic (Haiku, Sonnet, Opus, Fable and Mythos) now sell named capability tiers, each updated on its own schedule [@openai_models, @dm_cards, @muse_wiki]. A summary that draws one version line per lab misrepresents how these products are now bought."),
 H("6.2 Faster releases, shorter availability"),
 P("The most active labs released a major text model every one to two months in 2026, and individual tiers were sometimes updated weeks apart (Section 5.2). Withdrawals have sped up too, as the routing of Gemini 4 Argon to Carbon after 63 days shows [@fello]. Procurement and evaluation processes designed around annual model choices will lag."),
 H("6.3 Closed and open flagships"),
 P("Licensing has split three ways: as of the cut-off, nine labs keep their flagship closed, six publish their flagship's weights, and four of the closed-flagship labs release open models a tier below (Section 5.3); the measured open-closed gap has widened slightly [@aiindex]. Many open-weight releases come under custom licenses, as with Qwen 3.8, Muse Spark Open and Mistral Large 4 [@qwen_wiki, @spark_open, @mistral_l4], while Gemma 4 and Command A+ use Apache 2.0 [@gemma4, @cohere_aplus]. For buyers, \"open\" needs to be read license by license."),
 H("6.4 Physical AI as a product line"),
 P("World models (Genie, Cosmos 3), humanoid robot models (GR00T) and driving models (Alpamayo) have moved from research demonstrations to versioned, released families [@dm_cards, @cosmos3, @nv_gtc, @nv_dec]. For manufacturers these families are the most directly relevant to automated guided vehicles, inspection robots and training in simulation, and NVIDIA's are published with open weights."),
 H("6.5 Consolidation and state action"),
 P("Two developments are changing who supplies models and on what terms. SpaceX has absorbed a frontier model developer into a much larger industrial group [@foxbiz]. And a government directive restricting access by foreign nationals led a lab to suspend two commercial frontier models worldwide for about three weeks [@gtlaw, @anth_redeploy]. Vendor risk now includes regulatory and geopolitical risk alongside commercial and technical risk."),
 H("6.6 Beyond the fifteen labs"),
 P("Other developers, among them MiniMax, Tencent and Xiaomi, also released models in 2026 that rank on public leaderboards [@arena]. Their line-ups were not cataloged here, but a shortlist for self-hosting may include them."))

# ------------------------------------------------------------------ 7
sec(7, "Implications for SMEs and Industrial Users",
 C("Choose a model by tier and task rather than by brand. Build a small evaluation set from your own work and re-run it each quarter. Route work across at least two vendors, and keep a self-hostable open model ready for sensitive data and for continuity if access to a hosted model is withdrawn. Table 6 matches common workloads to tiers."),
 T(6, "Matching typical SME and industrial workloads to model tiers (illustrative).",
   ["Workload", "Suggested tier", "Examples (December 2026)", "Reason"],
   [["Document extraction, classification, email triage", "Low-cost tier", "Claude Haiku 5.5, DeepSeek V4.1-Flash, Gemini 4 Hydrogen, GPT-6 Luna", "High volume; at Anthropic and OpenAI the low-cost tier costs about one-eightieth of the flagship per token, at Google about three-eighths"],
    ["Report drafting, procedures, customer replies", "Mid tier", "Claude Sonnet 5.5, Gemini 4 Neon, GPT-6.2 Sol", "Good writing quality at a quarter to three-quarters of the same vendor's flagship price"],
    ["Engineering analysis, agentic coding (an AI writing and running code over many steps), long tasks", "Frontier tier", "Claude Fable 5.2, Gemini 4 Carbon, Muse Wonder, GPT-6.3 Astra", "Flagships ranked in the Arena top six on December 17 (Table 5)"],
    ["Confidential or on-premises data", "Open weights, self-hosted", "Qwen4-35B-A3B, Ergo, Command A+, Gemma 4, Mistral Large 4, Kimi K3.1 Pro, Nemotron 3", "Data stays on site; less exposure to a vendor suspension, though license terms still apply and the largest models need data-center hardware"],
    ["Robotics, guided vehicles, simulation", "Physical-AI families", "NVIDIA Cosmos 3, GR00T, Alpamayo 2 Edge", "Open models built for embodied tasks"]],
   "Illustrative only; examples within a row are listed alphabetically by lab. Validate on your own tasks, because rankings shift within weeks."),
 P("<strong>Lock-in.</strong> Keeping prompts and evaluation sets independent of any one vendor lowers the cost of switching models. With major releases every one to two months, contracts of a year or more are better written around capability tests than around named models."),
 P("<strong>Data residency in Canada.</strong> Canada's federal private-sector privacy law, the Personal Information Protection and Electronic Documents Act (PIPEDA), does not prohibit transferring personal information to a service provider in another country for processing, but the transferring organization remains accountable for it and should tell individuals that their information may be processed abroad [@opc]. In Quebec, an organization must assess privacy impacts before communicating personal information outside the province [@law25]. Because the region where data is stored need not be the region where requests are processed, firms should check where both take place for each deployment. The Fable 5 suspension showed that export controls in the provider's country can also reach users abroad [@gtlaw]."))

# ------------------------------------------------------------------ 8
sec(8, "Limitations",
 L(["<strong>Purposive scope.</strong> The release catalog covers fifteen labs selected by stated criteria. Other developers that release competitive models (Section 6.6) were not cataloged, nor were robotics models from labs other than NVIDIA.",
    "<strong>Secondary sources.</strong> Some dates, prices and positioning statements rest on technical press, encyclopedia entries or aggregator sites, flagged as Tier 2 or Tier 3; they should be confirmed on vendor pages before use.",
    "<strong>A fast-moving market.</strong> Several facts changed in the final week before the cut-off, including the top of the Arena leaderboard and the routing of Gemini 4 Argon. Evidence is as of December 19, 2026.",
    "<strong>Prices are list prices.</strong> Cost per task depends on how many tokens a model uses, which varies by model and effort setting; list prices alone do not rank value."]))

# ------------------------------------------------------------------ 9
sec(9, "Conclusion",
 P("The model families of fifteen leading labs can be mapped from public sources with good confidence: every entry in the 172-release catalog is documented, and the main ambiguities concern names in common use and preview status rather than whether models exist. The more important findings are structural. Named tiers have replaced single version lines, major releases arrive every one to two months, licensing has split between nine closed flagships and six whose weights are published, as of the cut-off, and physical AI has become a product line of its own. State action has joined commercial and technical change as a source of vendor risk."),
 P("For SMEs and industrial users, the most useful conclusion is not to commit to one vendor. Choose a tier for each task, test regularly on your own work, spread use across vendors and keep an open model ready to self-host. The catalog, figures and tables here give a December 2026 baseline against which those choices can be revisited."))

sections = copy.deepcopy(S)
refs = jmark.number_refs(sections, {k: {"text": t, "url": u} for k, (t, u) in REFS.items()})
d = {"slug": SLUG, "volume": 106, "issue": ISSUE, "published": DATE, "revised": REVISED,
     "article_type": "Literature review",
     "title": "Frontier AI Model Families in 2026: A Literature Review of Fifteen Labs' Release Lineages, Modalities and Market Positioning",
     "short_title": "Frontier AI Model Families in 2026",
     "meta": "A sourced map of fifteen AI labs' model families in December 2026: lineages, output modalities, release cadence, licensing, prices and what they mean for SMEs.",
     "author": {"name": "Quak Foo Lee", "role": "Chief Technology Officer", "org": "Chmltech Ltd.",
                "division": "Division of Artificial Intelligence and Machine Learning", "location": "Vancouver, BC, Canada"},
     "abstract": ABSTRACT,
     "keywords": ["large language models", "AI model families", "open weights", "physical AI", "AI procurement", "model licensing", "SMEs", "literature review"],
     "sections": sections, "references": refs, "corrections": [],
     "downloads": [{"file": "modelfam_data_v106_i45.zip", "label": "Release catalog and chart data",
                    "note": "CSV files behind Figures 1–4 and Tables 1–5, with sources"}],
     "downloads_box": {"title": "Download the data", "note": "Free, no sign-up. The release catalog and chart data as CSV files.", "button": "Data (CSV)"}}
out = REPO / "content/journal" / f"{SLUG}.json"
out.write_text(json.dumps(d, ensure_ascii=False, indent=1))
print("written", out.name, len(refs), "refs,", jmark.words(sections), "body words,", len(ABSTRACT.split()), "abstract words")
