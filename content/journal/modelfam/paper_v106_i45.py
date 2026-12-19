"""Vol. 106, Issue 45 (provisional): Frontier AI Model Families in 2026. Draft V3, Dec 19, 2026.
Writes content/journal/<slug>.json in the site's journal format (content/journal/SPEC.md). Citations as [@key],
numbered by agentic/jmark.number_refs. Run: python3 -I paper_v106_i45.py <repo>
V3 applies the red-team review and the fact and reference check of Draft V2 (see README.md)."""
import json, sys, copy
from pathlib import Path

REPO = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/home/claude/quakfoolee-dotcom/chmltech-website")
sys.path.insert(0, str(REPO / "content/journal/agentic"))
import jmark

SLUG = "frontier-ai-model-families-in-2026-a-literature-review-of-eight-labs-release-lineages-modalities-and-market-positioning"
ISSUE = 45
DATE = "2026-12-19"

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

ABSTRACT = ("Since 2023 the leading AI labs have moved from single flagship models to families of related releases that span text, images, video, audio, simulated worlds and robot control. This review maps those families for eight labs (Alibaba, Anthropic, Google DeepMind, Meta, Microsoft, NVIDIA, OpenAI and SpaceXSI) as of December 2026. A catalogue of 106 lineage releases was compiled from official model catalogues, launch announcements, model cards and press releases, with flagged secondary sources. All 106 are documented; three are announced or in preview rather than released, and four carry official names that differ from the names in common use. The labs are compared on lineage, output modalities, cadence, licensing, prices and leaderboard position. Four patterns stand out. Labs now sell named capability tiers updated on separate schedules. The most active labs released a major text model every one to two months in 2026. Seven of the eight labs keep their flagship closed; open weights come mainly from the tier below, and the measured gap between the best open and closed models widened over the period. Physical AI, meaning world models, robotics and driving, has become a product line in its own right. Access is also subject to state action: in June 2026 a US export-control directive led one lab to suspend two frontier models worldwide for about three weeks. For small and mid-sized firms, the evidence favors choosing models by tier and task, routing work across vendors and keeping a self-hostable open model in reserve.")

# ------------------------------------------------------------------ 1
sec(1, "Introduction",
 P("In 2023 most buyers of artificial intelligence (AI) services could name one flagship model per lab. By the end of 2026 each leading lab sells a family: several capability tiers of a text model, separate models for images, video, music and speech, and in some cases models that simulate physical worlds or control robots and vehicles. New versions arrive within weeks of each other, names change, and models are retired sooner than many procurement cycles run."),
 P("Most practitioners do not follow vendor documentation across eight labs. They rely on news coverage, newsletters and summary graphics, which are useful but fragile: they mix official product names with informal labels, omit intermediate releases and go out of date quickly. For a firm choosing an AI platform, those errors are not cosmetic. They affect which model a team trials, how it judges a vendor's breadth and whether it notices that a model it relies on is being withdrawn."),
 P("This paper has three aims. The first is to map the model families of eight leading labs release by release, with each entry tied to a source and graded by the strength of that source. The second is to synthesize what the literature, most of it vendor documentation and technical press, shows about each lab's lineage, licensing and market positioning as of December 2026. The third is to draw out the structural trends and their implications for small and mid-sized enterprises (SMEs) and industrial users, with Canadian conditions in mind. Section 2 sets out the method, Section 3 presents the catalogue, Section 4 reviews each lab in alphabetical order, Section 5 compares them, Section 6 discusses trends, Section 7 draws implications and Sections 8 and 9 give limitations and conclusions. Evidence is as of December 19, 2026."))

# ------------------------------------------------------------------ 2
sec(2, "Method",
 H("2.1 Scope and lab selection"),
 P("The selection is purposive rather than exhaustive. Six labs were included because each had a flagship text model among the leading entries of the Arena text leaderboard during 2026 or a widely used open-weight family: Alibaba, Anthropic, Google DeepMind, Meta, OpenAI and SpaceXSI (the AI unit of SpaceX, formerly xAI). Two more were included for coverage of the market rather than leaderboard position: NVIDIA, the main publisher of open models for robotics, driving and world simulation, and Microsoft, a major cloud provider building its own model family alongside a partnership with another lab. Labs outside the eight that release competitive models are listed in Table 6 and discussed in Section 6.6."),
 H("2.2 Release catalogue and inclusion rule"),
 P("For each lab, model families were identified by output type (text, image and video, audio and speech, world simulation, robotics, driving) and by named tier within the text line (for example Haiku, Sonnet and Opus). Within each family the catalogue records lineage releases: the first model of each new generation or tier, and the latest version of each tier at the cut-off. Minor point updates, regional variants and fine-tuned derivatives were left out. The rule is applied family by family, so a lab with more tiers has more entries; the counts describe the shape of each lab's line-up, not how much it ships. The catalogue holds 106 entries and is available as a download."),
 H("2.3 Evidence and grading"),
 P("Sources were graded in three tiers. Tier 1 is the lab's own model catalogues, documentation, model cards, launch posts and press releases. Tier 2 is established technical press and independent benchmark operators. Tier 3 is encyclopedia entries and aggregator or review sites, used only where Tiers 1 and 2 were silent. Tier 2 and Tier 3 sources are marked in the reference list. Searches were run from December 1 to 19, 2026 by one reviewer, using each lab's name with each family and model name in a general web search and in the vendor's own catalogue. Each entry was then graded as released, released under an official name that differs from common usage, or announced or in preview only. Independent fact and reference checks and adversarial reviews were run on two earlier drafts. Searching vendors' own catalogues and release notes proved essential: several models that secondary coverage left unclear were documented there."),
 H("2.4 Comparative data"),
 P("For the cross-lab comparison, list prices in US dollars per million input and output tokens at standard context length, context windows, licence terms and leaderboard positions were collected for each lab's current flagship and low-cost tier where a source could be found. A token is a word or part of a word, the unit in which model use is billed; the context window is the amount of text, in tokens, that a model can take in at once. Leaderboard positions are reported with the date of the snapshot, because they changed within days of the cut-off. All figures were drawn from the coded datasets, which accompany the paper."))

# ------------------------------------------------------------------ 3
sec(3, "The Release Catalogue",
 P("Table 1 summarizes the catalogue by lab, and Figure 1 maps it. All 106 entries are documented, most by Tier 1 or Tier 2 sources; Tier 3 sources are flagged in the reference list. Three are announced or in preview rather than released: NVIDIA's Nemotron 4 and GR00T 2, and Meta's Muse Video. Four have official names that differ from the names in common use (Table 2). Several current names that may look informal are official, including OpenAI's Astra, Sol, Terra and Luna tiers [@openai_models], Google's Gemini 4 Argon, Carbon, Hydrogen and Neon [@dm_cards, @fello], Anthropic's Fable and Mythos line [@glasswing, @fable52] and Meta's Muse family [@musespark]."),
 T(1, "Release catalogue by lab (status as of December 19, 2026).",
   ["Lab", "Families", "Lineage releases", "Announced or preview", "Official name differs", "Notes"],
   [["Alibaba", "3", "10", "0", "0", "Flagship closed from Qwen 4; Wan 3.0 closed"],
    ["Anthropic", "4", "18", "0", "0", "Fourth tier (Fable/Mythos) above Opus from 2026"],
    ["Google DeepMind", "6", "19", "0", "1", "Gemini 4 uses element names; Argon traffic routed to Carbon"],
    ["Meta", "3", "9", "1", "0", "Proprietary Muse line plus open Glimmer and Spark Open"],
    ["Microsoft", "4", "11", "0", "1", "First-party MAI line launched 2025–2026"],
    ["NVIDIA", "5", "13", "2", "1", "Open by default; physical-AI families"],
    ["OpenAI", "4", "15", "0", "1", "GPT-6 tiers updated on separate schedules"],
    ["SpaceXSI", "3", "11", "0", "0", "Text models updated roughly monthly from July to September 2026"],
    ["<strong>All labs</strong>", "<strong>32</strong>", "<strong>106</strong>", "<strong>3</strong>", "<strong>4</strong>", ""]],
   "Inclusion rule in Section 2.2: counts reflect the number of families and tiers, not release volume."),
 T(2, "Releases whose official name differs from common usage, and releases not yet generally available.",
   ["Lab", "Name in common use", "Official name or status", "Source"],
   [["OpenAI", "GPT-Live 1.1", "GPT-Live; the API catalogue lists gpt-live-1.2", "[@openai_models]"],
    ["Google DeepMind", "Omni 1.2", "Gemini Omni 1.2 Flash", "[@dm_cards]"],
    ["Microsoft", "MAI Code 1", "MAI-Code-1-Flash", "[@mai_build]"],
    ["NVIDIA", "Cosmos 2.5", "Cosmos-Predict2.5 and Cosmos-Transfer2.5", "[@cosmos25]"],
    ["NVIDIA", "Nemotron 4", "Announced December 1, 2026; first model (Super) due early 2027", "[@nv_dec]"],
    ["NVIDIA", "GR00T 2", "Announced; early access to follow", "[@nv_dec]"],
    ["Meta", "Muse Video", "Previewed July 7, 2026 alongside Muse Image", "[@museimage]"]]),
 FIG(1, "Eight panels, one per lab in alphabetical order, each with horizontal rows for its model families such as text, image and video, audio, world, robotics and driving. Dots along each row mark lineage releases in order. Filled dots are released models; open rings in the lab color are released models whose official name differs from common usage; hollow grey dots with italic labels are announced or preview models: Meta's Muse Video and NVIDIA's Nemotron 4 and GR00T 2.",
     "Model-family lineages of eight AI labs, December 2026. Each row is a family, with releases in order (not to time scale). OpenAI's GPT-6 tiers and Google's Gemini 4 element models have rows of their own; the GPT-6 row shows the latest version of each tier, which run in parallel rather than in sequence. Open rings mark releases whose official name differs from common usage, and grey italic labels mark announced or preview models (Table 2). Data: release catalogue download."))

# ------------------------------------------------------------------ 4
sec(4, "Lab-by-Lab Synthesis",
 H("4.1 Alibaba"),
 P("Alibaba's Qwen language models were published with open weights through Qwen 3.8, whose largest checkpoint was released in August 2026 under Alibaba's own licence rather than Apache 2.0 [@qwen_wiki]. With Qwen 4 the company split the line: Qwen4-Max, released on November 16, 2026, is available only through its cloud service, while Qwen4-35B-A3B followed on December 4 as an open-source release [@qwen_studio]. The suffix means 35 billion parameters in total, of which about 3 billion are active for each token, a mixture-of-experts design that routes each token through a small subset of the network to cut computing cost. The current media models are hosted services: the Wan 3.0 video model, Qwen-Image 3.0 and the Qwen-Audio 3.0 and 3.1 speech models are offered through Alibaba's cloud rather than as downloadable weights [@qwen_studio]."),
 H("4.2 Anthropic"),
 P("Anthropic kept its Haiku, Sonnet and Opus tiers and added a fourth tier above Opus. Claude Mythos Preview was announced on April 7, 2026 and offered only to Project Glasswing partners and invited organizations, a program for finding and fixing software vulnerabilities, because of its capabilities in cyber operations [@glasswing]. On June 9 the line split into Claude Fable 5, generally available with additional safeguards, and the restricted Claude Mythos 5. On June 12, following a US Department of Commerce export-control directive restricting access by foreign nationals, Anthropic suspended both models worldwide [@gtlaw]. The controls were lifted on June 30 and Fable 5 was restored to users globally on July 1 [@anth_redeploy]. Version 5.2 followed on November 9 [@fable52]. Below the Fable tier, Opus 5 and the Claude 5.5 family of Opus, Sonnet and Haiku were released in the second half of 2026 [@anth_price]. All Claude models are proprietary."),
 H("4.3 Google DeepMind"),
 P("Google DeepMind covers the most output types of the eight labs (Figure 2). Gemini 4 replaced the Pro and Flash names with element names. Argon became generally available on October 13, 2026, followed by Carbon on November 10, Hydrogen on November 12 and Neon on November 18 [@dm_cards]. Carbon is positioned as the strongest model, Neon as matching it at high reasoning settings but faster, and Hydrogen as the low-cost tier with a free allowance; from December 15, requests to Argon have been routed to Carbon [@fello]. Gemini 3.8 preceded the Gemini 4 line in September 2026 [@dm_cards]. Gemma 4, released on April 2, 2026 in sizes up to 31 billion parameters, was the first Gemma family under the Apache 2.0 licence, which the Open Source Initiative (OSI) recognizes as an open-source licence [@gemma4]. The media line includes the Veo 3.1 video models, Gemini Omni 1.2 Flash, the Nano Banana 3 image model, the Lyria 4 music model, Gemini 4 Audio for live speech and translation, and the Genie world models [@dm_cards]."),
 H("4.4 Meta"),
 P("After Llama 4 in April 2025, Meta's new models came from Meta Superintelligence Labs. Muse Spark, released on April 8, 2026, was the first of them and the first of a proprietary series [@musespark]. Muse Image followed on July 7, alongside a preview of Muse Video [@museimage]. Open weights continued in a supporting role with Muse Glimmer, a small model under Apache 2.0, in August; Meta's closed frontier model, Muse Wonder, followed on October 12 [@muse_wiki]. On October 15 Meta published the weights of Muse Spark Open, a mixture-of-experts model with 816 billion parameters in total and 42 billion active, under a new Muse Model License that sets commercial conditions, so it is open weight but not open source [@spark_open]."),
 H("4.5 Microsoft"),
 P("Microsoft AI is building its own MAI family alongside its partnership with OpenAI and presents data lineage, meaning no distillation from other labs' models, as a selling point [@mai_build]. Seven models launched on June 2, 2026, among them MAI-Thinking-1, MAI-Code-1-Flash, MAI-Image-2.5 and MAI-Voice-2 [@mai_build]. On November 17 Microsoft added MAI Code 2, MAI-Image-2.7 and MAI Realtime 1, a real-time speech model available to try in its MAI Labs program; it reports that Code 2 approaches frontier coding performance at a fraction of the price, a vendor claim that was not independently checked [@mai_ignite]. All MAI models are proprietary."),
 H("4.6 NVIDIA"),
 P("NVIDIA is the only lab in the set that releases its flagship models with open weights. At its GTC conference on March 16, 2026 it expanded the Nemotron 3 family with new models, the Isaac GR00T N1.7 model for humanoid robots and Alpamayo 1.5 for autonomous driving [@nv_gtc]. Cosmos 3, an open world model that combines visual reasoning with generation of video and robot actions, was launched on May 31 [@cosmos3]; it followed Cosmos-Predict2.5 and Cosmos-Transfer2.5 from October 2025 [@cosmos25]. A streaming speech-recognition model is published as Nemotron Speech under the NVIDIA Open Model License [@nemospeech]. On December 1, 2026 NVIDIA announced the Nemotron 4 family, with its first model due in early 2027, the GR00T 2 robot model with early access to follow, and Alpamayo 2 Edge for industrial vehicles, humanoids, mobile robots and quadrupeds [@nv_dec]."),
 H("4.7 OpenAI"),
 P("After GPT-5 and its point versions, OpenAI moved in 2026 to named tiers: Sol, Terra and Luna, with Astra above them. The tiers are updated separately, so the current line-up mixes version numbers: GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra and GPT-6 Luna [@openai_models]. GPT-6.3 Astra, released on December 11, 2026, processes audio and video natively [@gpt63] and is listed at USD 8 and USD 40 per million input and output tokens through the application programming interface (API), the route by which software calls a model, with a context window of 1.05 million tokens [@openai_models]. Video generation (Sora 2), image generation (GPT Image 2.6), real-time speech (gpt-realtime-2.1) and GPT-Live, a voice model that can listen and speak at the same time, follow their own versioning [@openai_models]. All current OpenAI models are proprietary."),
 H("4.8 SpaceXSI"),
 P("SpaceX absorbed xAI in a deal reported at about USD 1.25 trillion for the combined group; the AI unit was renamed SpaceXAI in July 2026 and SpaceX Super Intelligence (SpaceXSI) in October [@foxbiz]. Grok text models were updated roughly monthly from July to September 2026 [@grokrn]. The flagship, Grok 4.7, released on September 21, is listed at USD 2 and USD 6 per million input and output tokens with a context window of 500,000 tokens [@grokdocs]. The Grok Imagine image and video models are offered through the same API [@grokdocs], and the Grok Voice line was released as version 1.0 in April, 2.0 in July and 3 in October 2026 [@grokrn]. Current Grok models are proprietary."))

# ------------------------------------------------------------------ 5
sec(5, "Cross-Lab Comparison",
 H("5.1 Output modalities"),
 P("Figure 2 scores each lab's released first-party families by what they produce: text, images, video, music, speech, simulated worlds, robot actions and driving actions. Google DeepMind covers six of the eight columns, NVIDIA five, Alibaba, OpenAI and SpaceXSI four, Microsoft three, Meta two and Anthropic one. Inputs are not scored: many text models also read images, documents or audio, and GPT-6.3 Astra processes audio and video natively [@gpt63], so the matrix measures breadth of generation, not breadth of understanding. Availability of open weights is shown beside the matrix and not counted. Breadth is also not quality; the matrix shows which vendor could cover a multimodal workflow alone and which would need a second supplier."),
 FIG(2, "Matrix with eight labs as rows in alphabetical order and eight output columns: text, image, video, music, speech or realtime, world model, robotics and driving. Filled squares mark released first-party families. Google DeepMind has six filled squares, NVIDIA five, Alibaba, OpenAI and SpaceXSI four, Microsoft three, Meta two plus an open square for Muse Video in preview, and Anthropic one. A separate column notes that Alibaba, Google DeepMind, Meta and NVIDIA have a current open-weight model.",
     "Output modalities of released first-party model families, December 2026. A filled square means a released family that generates that output; an open square means a preview or announced model. Input modalities are not scored. The number after each lab counts filled squares; the open-weight column is not counted. The basis for each cell is in the data download."),
 H("5.2 Release cadence"),
 P("Figure 3 places the major text-model releases of each lab on a common time axis. In 2026 Anthropic, Google DeepMind and OpenAI each made six such releases, an average of about 1.4, 1.5 and 1.5 months apart; Alibaba made five, about 2.4 months apart, and Meta four, about 2.1 months apart. Updates to individual tiers came faster still: Google released four Gemini 4 models within about five weeks [@dm_cards, @fello]. Models are also withdrawn sooner: requests to Gemini 4 Argon were routed to its successor 63 days after general availability [@dm_cards, @fello]. A capability ranking taken in one quarter is unlikely to hold in the next."),
 FIG(3, "Timeline from mid-2023 to December 2026 with one row per lab in alphabetical order. Markers show major text-model releases, filled for closed models and hollow for models with published weights; each lab has its own marker shape. The 2026 band is dense for Anthropic, OpenAI, Google DeepMind and Alibaba. Each row ends with a label naming the lab's latest release.",
     "Major text-model releases by lab, mid-2023 to December 19, 2026. Filled markers are closed releases; hollow markers have published weights. The shaded band marks 2026; overlapping markers are separate releases close in time. The set follows the inclusion rule in Section 2.2 and omits point updates, so it shows rhythm rather than total output."),
 H("5.3 Licensing: open and closed weights"),
 P("Seven of the eight labs keep their flagship closed; NVIDIA is the exception (Table 3). Alibaba, Google DeepMind and Meta follow a common pattern of a closed flagship and open models a tier below, while Anthropic, Microsoft, OpenAI and SpaceXSI have no current open-weight models in the catalogue. The Stanford AI Index reports that the gap on the Arena leaderboard between the best closed and the best open model widened from 0.5% of rating in August 2024 to 3.3% in March 2026 [@aiindex]. Open models therefore remain close to the frontier but slightly behind it, which is consistent with open weights now being released mainly below the top tier. The labs' reasons for releasing open models are not documented in the sources reviewed and are not inferred here."),
 T(3, "Closed and open-weight models by lab, current generation (December 2026).",
   ["Lab", "Closed (API or app only)", "Open weights", "Licence of open models"],
   [["Alibaba", "Qwen4-Max, Wan 3.0, Qwen-Image 3.0, Qwen-Audio", "Qwen4-35B-A3B; Qwen 3.x", "Apache 2.0 for many; Alibaba's own licence for Qwen 3.8 [@qwen_wiki]"],
    ["Anthropic", "All Claude, Fable and Mythos models", "None", "—"],
    ["Google DeepMind", "Gemini 4, Omni, Nano Banana, Lyria, Genie", "Gemma 4", "Apache 2.0 [@gemma4]"],
    ["Meta", "Muse Spark, Muse Wonder, Muse Image", "Muse Glimmer; Muse Spark Open; Llama 2–4", "Apache 2.0 (Glimmer); Muse Model License (Spark Open) [@muse_wiki, @spark_open]"],
    ["Microsoft", "All MAI models", "None", "—"],
    ["NVIDIA", "—", "Nemotron 3, Cosmos 3, GR00T N1.7, Alpamayo 1.5 and 2 Edge", "NVIDIA Open Model License and related terms; check each model [@nemospeech]"],
    ["OpenAI", "All GPT-6, image, video and voice models", "None in this catalogue", "—"],
    ["SpaceXSI", "Grok 4.x, Imagine, Grok Voice", "None current", "—"]],
   "Check each model card before use: several open licences restrict commercial scale or use cases."),
 H("5.4 Pricing and context windows"),
 P("Figure 4 and Table 4 show list prices where a source was found. Flagship prices range from USD 2 input and 6 output per million tokens (Grok 4.7) to USD 8 and 40 (GPT-6.3 Astra and Claude Fable 5.2) [@grokdocs, @openai_models, @anth_price]. Most models are priced so that output costs five times input. Price gaps within a family are wider than gaps between vendors at the same tier: OpenAI's line-up spans a factor of 80 from Luna to Astra, while mid-tier models from Anthropic, Google DeepMind and OpenAI differ by at most 1.5 times on input price. Gemini 4 Carbon was offered at an introductory USD 2 and 10 until November 30 before moving to USD 4 and 20 [@fello]. Choosing the tier is therefore a larger cost lever than choosing the vendor. Published context windows are 1.05 million tokens for GPT-6.3 Astra [@openai_models] and 500,000 for Grok 4.7 [@grokdocs]."),
 FIG(4, "Log-log scatter of output price against input price per million tokens, with a marker shape per lab. Most models lie on the line where output costs five times input, from GPT-6 Luna and Claude Haiku 5.5 at 0.10 and 0.50 dollars to GPT-6.3 Astra and Claude Fable 5.2 at 8 and 40 dollars. Grok 4.7 at 2 and 6 dollars lies below the line. Models with identical prices are drawn slightly apart.",
     "API list prices of current tiers, December 2026, in US dollars per million tokens at standard context, both axes logarithmic. Models with identical list prices are offset slightly so each lab's marker is visible. Dotted line: output costs 5 times input; dashed line: 2 times. Long-context surcharges, caching and batch discounts are not shown; labs without published per-token prices for their tiers are omitted."),
 T(4, "List prices and context windows of flagship and low-cost tiers (December 2026).",
   ["Lab", "Flagship", "Price in / out (USD per M tokens)", "Low-cost tier", "Price in / out"],
   [["Alibaba", "Qwen4-Max", "not captured", "Qwen4-35B-A3B", "open weights (self-host)"],
    ["Anthropic", "Claude Fable 5.2", "8 / 40", "Claude Haiku 5.5", "0.10 / 0.50 (prompts up to 100K tokens)"],
    ["Google DeepMind", "Gemini 4 Carbon", "4 / 20 (from December 1)", "Gemini 4 Hydrogen", "1.50 / 7.50 (free tier available)"],
    ["Meta", "Muse Wonder", "not captured", "Muse Spark Open", "open weights (self-host)"],
    ["Microsoft", "MAI-Thinking-1", "not captured", "—", "—"],
    ["NVIDIA", "Nemotron 3", "open weights", "Nemotron 3 (smaller sizes)", "open weights"],
    ["OpenAI", "GPT-6.3 Astra (1.05M context)", "8 / 40", "GPT-6 Luna", "0.10 / 0.50"],
    ["SpaceXSI", "Grok 4.7 (500K context)", "2 / 6", "—", "—"]],
   "Sources: [@anth_price], [@fello], [@openai_models], [@grokdocs]. List prices change often; confirm on the vendor page before budgeting."),
 H("5.5 Leaderboard position"),
 P("Table 5 reports each lab's flagship on the Arena text leaderboard, which converts crowd-sourced pairwise preference votes between anonymous models into a rating. On December 17, 2026 GPT-6.3 Astra ranked first at 1550, Gemini 4 Carbon second at 1527 and the routed Gemini 4 Argon third at 1523; Muse Wonder was fifth at 1513 and Claude Fable 5.2 sixth at 1507 [@arena]. The rating spread among the leaders is small, and positions changed within days of the cut-off as new models entered. Many other benchmark results for these models are reported by the vendors themselves or depend on the test setup, and several well-known reasoning tests are near their ceiling for frontier models, so they are not compared here."),
 T(5, "Arena text leaderboard position of each lab's flagship, snapshot of December 17, 2026.",
   ["Lab", "Flagship", "Arena text rank (rating)"],
   [["Alibaba", "Qwen4-Max", "not captured"], ["Anthropic", "Claude Fable 5.2", "6 (1507)"],
    ["Google DeepMind", "Gemini 4 Carbon", "2 (1527)"], ["Meta", "Muse Wonder", "5 (1513)"],
    ["Microsoft", "MAI-Thinking-1", "not captured"], ["NVIDIA", "Nemotron 3", "not captured"],
    ["OpenAI", "GPT-6.3 Astra", "1 (1550)"], ["SpaceXSI", "Grok 4.7", "not captured"]],
   "Source: [@arena]. \"Not captured\" means no position was found for the model in the snapshot read; Qwen4-Max and MAI-Thinking-1 were not on the board. Re-check the leaderboard on the date of use."))

# ------------------------------------------------------------------ 6
sec(6, "Trends",
 H("6.1 Named tiers replace version numbers"),
 P("OpenAI (Astra, Sol, Terra, Luna), Google DeepMind (Argon, Carbon, Hydrogen, Neon), Meta (Spark, Wonder, Glimmer) and Anthropic (Haiku, Sonnet, Opus, Fable and Mythos) now sell named capability tiers, each updated on its own schedule [@openai_models, @dm_cards, @muse_wiki]. A summary that draws one version line per lab misrepresents how these products are now bought."),
 H("6.2 Faster releases, shorter availability"),
 P("The most active labs released a major text model every one to two months in 2026, and individual tiers were sometimes updated weeks apart (Section 5.2). Withdrawals have sped up too, as the routing of Gemini 4 Argon to Carbon after 63 days shows [@fello]. Procurement and evaluation processes designed around annual model choices will lag."),
 H("6.3 Closed flagships, open middle tiers"),
 P("Alibaba, Google DeepMind and Meta now pair a closed flagship with open models below it, and the measured open-closed gap has widened slightly [@aiindex]. Some open-weight releases come under custom licences, as with Qwen 3.8 and Muse Spark Open [@qwen_wiki, @spark_open], while Gemma 4 moved to Apache 2.0 [@gemma4]. For buyers, \"open\" needs to be read licence by licence."),
 H("6.4 Physical AI as a product line"),
 P("World models (Genie, Cosmos 3), humanoid robot models (GR00T) and driving models (Alpamayo) have moved from research demonstrations to versioned, released families [@dm_cards, @cosmos3, @nv_gtc, @nv_dec]. For manufacturers these families are the most directly relevant to automated guided vehicles, inspection robots and training in simulation, and NVIDIA's are published with open weights."),
 H("6.5 Consolidation and state action"),
 P("Two developments are changing who supplies models and on what terms. SpaceX has absorbed a frontier model developer into a much larger industrial group [@foxbiz]. And a government directive restricting access by foreign nationals led a lab to suspend two commercial frontier models worldwide for about three weeks [@gtlaw, @anth_redeploy]. Vendor risk now includes regulatory and geopolitical risk alongside commercial and technical risk."),
 H("6.6 Beyond the eight labs"),
 P("Several labs outside this review's scope release competitive models, many of them with open weights, and any shortlist for self-hosting should include them (Table 6). Their 2026 line-ups were not catalogued here, and extending the catalogue to cover them is the most useful next step for this work."),
 T(6, "Notable labs outside this review's scope (2026 line-ups not catalogued).",
   ["Lab", "Model families", "Relevance to buyers"],
   [["Amazon", "Nova", "Models offered inside a major cloud platform"], ["Apple", "Apple Foundation Models", "On-device models in a large hardware base"],
    ["Cohere", "Command", "Enterprise focus, with data-sovereignty deployment options"], ["DeepSeek", "V and R series", "Widely used open-weight reasoning models"],
    ["Mistral AI", "Open and commercial models", "Offers both open and hosted models"], ["Moonshot AI", "Kimi", "Open-weight models used for agentic coding"],
    ["Zhipu AI", "GLM", "Open-weight general and coding models"]]))

# ------------------------------------------------------------------ 7
sec(7, "Implications for SMEs and Industrial Users",
 C("Choose a model by tier and task rather than by brand. Build a small evaluation set from your own work and re-run it each quarter. Route work across at least two vendors, and keep a self-hostable open model ready for sensitive data and for continuity if access to a hosted model is withdrawn. Table 7 matches common workloads to tiers."),
 T(7, "Matching typical SME and industrial workloads to model tiers (illustrative).",
   ["Workload", "Suggested tier", "Examples (December 2026)", "Reason"],
   [["Document extraction, classification, email triage", "Low-cost tier", "Claude Haiku 5.5, Gemini 4 Hydrogen, GPT-6 Luna", "High volume; at Anthropic and OpenAI the low-cost tier costs about one-eightieth of the flagship per token, at Google about three-eighths"],
    ["Report drafting, procedures, customer replies", "Mid tier", "Claude Sonnet 5.5, Gemini 4 Neon, GPT-6.2 Sol", "Good writing quality at a quarter to three-quarters of the same vendor's flagship price"],
    ["Engineering analysis, agentic coding (an AI writing and running code over many steps), long tasks", "Frontier tier", "Claude Fable 5.2, Gemini 4 Carbon, GPT-6.3 Astra", "Flagships ranked in the Arena top six on December 17 (Table 5)"],
    ["Confidential or on-premises data", "Open weights, self-hosted", "Qwen4-35B-A3B, Gemma 4, Muse Spark Open, Nemotron 3", "Data stays on site; less exposure to a vendor suspension, though licence terms still apply"],
    ["Robotics, guided vehicles, simulation", "Physical-AI families", "NVIDIA Cosmos 3, GR00T, Alpamayo 2 Edge", "Open models built for embodied tasks"]],
   "Illustrative only; examples within a row are listed alphabetically by lab. Validate on your own tasks, because rankings shift within weeks."),
 P("<strong>Lock-in.</strong> In the author's experience, many model hosts accept requests in a common chat format, which lowers the cost of switching models. Keeping prompts and evaluation sets independent of any one vendor lowers it further. With major releases every one to two months, contracts of a year or more are better written around capability tests than around named models."),
 P("<strong>Data residency in Canada.</strong> Canada's federal private-sector privacy law, the Personal Information Protection and Electronic Documents Act (PIPEDA), does not prohibit transferring personal information to a service provider in another country for processing, but the transferring organization remains accountable for it and should tell individuals that their information may be processed abroad [@opc]. In Quebec, an organization must assess privacy impacts before communicating personal information outside the province [@law25]. Because the region where data is stored need not be the region where requests are processed, firms should check where both take place for each deployment. The Fable 5 suspension showed that export controls in the provider's country can also reach users abroad [@gtlaw]."))

# ------------------------------------------------------------------ 8
sec(8, "Limitations",
 L(["<strong>Purposive scope.</strong> Eight labs were selected by stated criteria; important labs are excluded (Table 6), and robotics models from labs other than NVIDIA were not catalogued.",
    "<strong>One reviewer.</strong> The catalogue was compiled and graded by one person, with a separate fact and reference check and an adversarial review of an earlier draft, but no second independent coder.",
    "<strong>Secondary sources.</strong> Some dates, prices and positioning statements rest on technical press, encyclopedia entries or aggregator sites, flagged as Tier 2 or Tier 3; they should be confirmed on vendor pages before use.",
    "<strong>A fast-moving market.</strong> Several facts changed in the final week before the cut-off, including the top of the Arena leaderboard and the routing of Gemini 4 Argon. Evidence is as of December 19, 2026.",
    "<strong>Prices are list prices.</strong> Cost per task depends on how many tokens a model uses, which varies by model and effort setting; list prices alone do not rank value.",
    "<strong>Competing interests and AI assistance.</strong> The author's firm, Chmltech Ltd., advises clients on AI adoption, including platforms from several of the labs discussed. Literature search, data coding, figure generation and drafting were assisted by Claude Opus 5.5, a model made by Anthropic, one of the labs reviewed; labs are listed alphabetically throughout to avoid ordering effects. The author reviewed the content and is responsible for it."]))

# ------------------------------------------------------------------ 9
sec(9, "Conclusion",
 P("The model families of the eight leading labs can be mapped from public sources with good confidence: every entry in the 106-release catalogue is documented, and the main ambiguities concern names in common use rather than whether models exist. The more important findings are structural. Named tiers have replaced single version lines, major releases arrive every one to two months, seven of eight labs keep their flagship closed while releasing open models a tier below, and physical AI has become a product line of its own. State action has joined commercial and technical change as a source of vendor risk."),
 P("For SMEs and industrial users, the most useful conclusion is not to commit to one vendor. Choose a tier for each task, test regularly on your own work, spread use across vendors and keep an open model ready to self-host. The catalogue, figures and tables here give a December 2026 baseline against which those choices can be revisited."))

sections = copy.deepcopy(S)
refs = jmark.number_refs(sections, {k: {"text": t, "url": u} for k, (t, u) in REFS.items()})
d = {"slug": SLUG, "volume": 106, "issue": ISSUE, "published": DATE, "revised": DATE,
     "article_type": "Literature review",
     "title": "Frontier AI Model Families in 2026: A Literature Review of Eight Labs' Release Lineages, Modalities and Market Positioning",
     "short_title": "Frontier AI Model Families in 2026",
     "meta": "A sourced map of eight AI labs' model families in December 2026: lineages, output modalities, release cadence, licensing, prices and what they mean for SMEs.",
     "author": {"name": "Quak Foo Lee", "role": "Chief Technology Officer", "org": "Chmltech Ltd.",
                "division": "Division of Artificial Intelligence and Machine Learning", "location": "Vancouver, BC, Canada"},
     "abstract": ABSTRACT,
     "keywords": ["large language models", "AI model families", "open weights", "physical AI", "AI procurement", "model licensing", "SMEs", "literature review"],
     "sections": sections, "references": refs, "corrections": [],
     "downloads": [{"file": "modelfam_data_v106_i45.zip", "label": "Release catalogue and chart data",
                    "note": "CSV files behind Figures 1–4 and Tables 1–5, with sources"}],
     "downloads_box": {"title": "Download the data", "note": "Free, no sign-up. The release catalogue and chart data as CSV files.", "button": "Data (CSV)"}}
out = REPO / "content/journal" / f"{SLUG}.json"
out.write_text(json.dumps(d, ensure_ascii=False, indent=1))
print("written", out.name, len(refs), "refs,", jmark.words(sections), "body words,", len(ABSTRACT.split()), "abstract words")
