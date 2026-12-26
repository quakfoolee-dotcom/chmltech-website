"""Figures for "Frontier AI Model Families in 2026: A Literature Review of Fifteen Labs' Release Lineages,
Modalities and Market Positioning" (Vol. 106, Issue 45, revised). V7, Dec 26 2026: releases to 26 Dec added, red-team fixes (see modelfam/README.md).
Evidence status as of 26 Dec 2026. Data are written to data/modelfam/*.csv by this script.
Run: python3 -I modelfam_figs.py   (writes content/journal/figures/<slug>/fig1a, fig1b, fig2..fig4.svg)"""
import csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator
import datetime as dt
from style import *
import style
style.OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")

SLUG = "frontier-ai-model-families-in-2026-a-literature-review-of-eight-labs-release-lineages-modalities-and-market-positioning"
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "modelfam"); os.makedirs(D, exist_ok=True)
INK2 = "#4A5568"
LABS = ["Alibaba", "Amazon", "Anthropic", "Apple", "Cohere", "DeepSeek", "Google DeepMind", "Meta", "Microsoft",
        "Mistral AI", "Moonshot AI", "NVIDIA", "OpenAI", "SpaceXSI", "Zhipu AI"]   # alphabetical throughout
LC = {"Alibaba": "#E07A3A", "Amazon": "#B7791F", "Anthropic": "#8C5A2B", "Apple": "#7F1D1D", "Cohere": "#C026D3",
      "DeepSeek": "#4F46E5", "Google DeepMind": "#0B6FA4", "Meta": "#6B4FA0", "Microsoft": "#138A7E", "Mistral AI": "#DC2626",
      "Moonshot AI": "#0891B2", "NVIDIA": "#4D7F12", "OpenAI": "#0B2A5A", "SpaceXSI": "#5A6372", "Zhipu AI": "#65A30D"}
MK = {"Alibaba": "o", "Amazon": "<", "Anthropic": "s", "Apple": ">", "Cohere": "p", "DeepSeek": "*", "Google DeepMind": "^",
      "Meta": "v", "Microsoft": "P", "Mistral AI": "d", "Moonshot AI": "H", "NVIDIA": "D", "OpenAI": "X", "SpaceXSI": "h", "Zhipu AI": "8"}

def wcsv(name, head, rows):
    with open(os.path.join(D, name + ".csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(head); w.writerows(rows)

# ------------------------------------------------------------------ Figure 1: lineages
C, N, A = "released", "official name differs", "announced or preview"
FAM = {
 "Alibaba": [("Text LLM", [("Qwen 2.5", C), ("3", C), ("3.5", C), ("3.8", C), ("4", C)]),
             ("Image + video", [("Wan 2.1", C), ("Wan 3.0", C), ("HappyWan", C), ("Qwen-Image 3.0", C)]),
             ("Audio", [("Qwen-Audio 3.0", C), ("3.1", C)]),
             ("World", [("HappyOyster 1", C), ("1.5", C)])],
 "Amazon": [("Nova text", [("Nova 1", C), ("Nova 2 Lite", C), ("Nova 2 Pro", A)]),
            ("Ergo (open)", [("Ergo", C)]),
            ("Speech", [("Nova Sonic", C), ("Nova 2 Sonic", C), ("Nova 2.5 Sonic", C)]),
            ("Image + video", [("Canvas§", C), ("Reel§", C), ("Nova 2 Omni", A)])],
 "Apple": [("On-device", [("AFM 2024", C), ("AFM 2025", C), ("3 Core", C), ("3 Core Adv.", C)]),
           ("Private Cloud", [("AFM 2024", C), ("AFM 2025", C), ("3 Cloud", C), ("3 Cloud Pro", C)]),
           ("Image", [("ADM 3 Cloud", C)])],
 "Cohere": [("Command (*open)", [("R+*", C), ("A*", C), ("A Vision*", C), ("A Reasoning*", C), ("A+*", C)]),
            ("Embed + rerank", [("Rerank 3.5", C), ("Embed 4", C)]),
            ("Speech-to-text", [("Transcribe*", C), ("Transcribe 2*", C)]),
            ("Aya (research)", [("Expanse", C), ("Vision", C)])],
 "DeepSeek": [("Text LLM (open)", [("V3", C), ("R1", C), ("V3.1", C), ("V3.2", C), ("V4 Preview", C), ("V4-Pro", C), ("V4.1-Flash", C)]),
              ("Image (open)", [("Janus-Pro", C)]),
              ("Speech API", [("TTS + ASR", C)])],
 "Anthropic": [("Haiku", [("3", C), ("3.5", C), ("4.5", C), ("5.5", C)]),
               ("Sonnet", [("3.5", C), ("4", C), ("4.5", C), ("5", C), ("5.5", C), ("5.6", C)]),
               ("Opus", [("3", C), ("4", C), ("4.5", C), ("5", C), ("5.5", C), ("5.6", C)]),
               ("Fable / Mythos", [("Preview", A), ("5", C), ("5.1", C), ("5.2", C)])],
 "Google DeepMind": [("Gemini", [("2.5", C), ("3", C), ("3.8", C)]),
                     ("Gemini tiers", [("Argon‡", C), ("Carbon", C), ("Hydrogen", C), ("Neon", C), ("Helium", C)]),
                     ("Gemma (open)", [("2", C), ("3", C), ("4", C)]),
                     ("Image + video", [("Veo 3.1", C), ("Omni 1.2 Flash", N), ("Nano Banana 3", C)]),
                     ("Audio", [("Lyria 3.5", C), ("Lyria 4", C), ("Gemini 4 Audio", C), ("Transcribe 1", C), ("Live 1", C)]),
                     ("World", [("Genie 2", C), ("3", C), ("4", C)])],
 "Meta": [("Llama (open)", [("2", C), ("3", C), ("4", C)]),
          ("Muse (closed)", [("Spark", C), ("Spark 1.3", C), ("Wonder", A), ("Ember", C), ("Ember 1.1", C)]),
          ("Muse (open)", [("Glimmer", C), ("Spark Open", C), ("Glimmer 1.5", C)]),
          ("Image + video", [("Muse Image", C), ("Image 2", C), ("Video 2", C)]),
          ("Speech", [("Voice Transcribe", C), ("Realtime Voice", C)])],
 "Microsoft": [("Reasoning", [("MAI-1", C), ("Thinking-1", C)]),
               ("Code", [("Code-1-Flash", N), ("Code 2", C)]),
               ("Image", [("MAI-Image-1", C), ("2", C), ("2.5", C), ("2.7", C)]),
               ("Audio", [("Voice 1", C), ("Voice 2", C), ("Realtime 1", C), ("Transcribe 2.5", A)])],
 "Mistral AI": [("Large (open)", [("2", C), ("3", C), ("4", C)]),
                ("Mistral 5 (open)", [("5 Nano", A), ("5 Flash", A)]),
                ("Medium (*open)", [("3", C), ("3.5*", C)]),
                ("Small (open)", [("Small 3", C), ("Ministral 3", C), ("Small 4", C)]),
                ("Speech (*open)", [("Voxtral*", C), ("Transcribe 2", C), ("TTS*", C), ("Voxtral 3.1", A)])],
 "Moonshot AI": [("Kimi (*open)", [("K2*", C), ("K2.5*", C), ("K2.6*", C), ("K3*", C), ("K3.1 Pro*", C), ("K3.2 Flash", C)]),
                 ("Vision + audio (open)", [("Kimi-VL", C), ("Kimi-Audio", C)])],
 "NVIDIA": [("Text LLM (open)", [("Llama Nemotron", C), ("Nemotron 3", C), ("3.5", C), ("4 (2027)", A)]),
            ("Speech", [("Nemotron Speech", C)]),
            ("World", [("Cosmos 1", C), ("Predict 2.5", N), ("3", C)]),
            ("Robotics", [("GR00T N1", C), ("N1.7", C), ("GR00T 2", A)]),
            ("Driving", [("Alpamayo 1", C), ("1.5", C), ("2 Edge", C)])],
 "OpenAI": [("Text LLM", [("GPT-3.5", C), ("4o", C), ("5", C), ("5.5", C), ("5.6", C), ("Ada", A)]),
            ("GPT-6 tiers†", [("Luna 6", C), ("Terra 6.1", C), ("Sol 6.2", C), ("Astra 6.3", C)]),
            ("Image + video", [("DALL·E 3", C), ("Sora 2", C), ("GPT Image 2.6", C)]),
            ("Audio", [("Voice Mode", C), ("Realtime 2.1", C), ("GPT-Live", N)])],
 "SpaceXSI": [("Text LLM", [("Grok 2", C), ("3", C), ("4", C), ("4.6", C), ("4.7", C)]),
              ("Image + video", [("Aurora", C), ("Imagine Video 1.5", C), ("Image 2.0", C)]),
              ("Audio", [("Voice 1.0", C), ("2.0", C), ("3", C)])],
 "Zhipu AI": [("GLM (open)", [("4.5", C), ("4.7", C), ("5", C), ("5.1", C), ("5.2", C), ("5.3", C), ("5.4", C)]),
              ("Vision (*open)", [("4.5V*", C), ("5V-Turbo", C)]),
              ("Image + video (open)", [("CogVideoX", C), ("CogView4", C), ("GLM-Image", C)])],
}
wcsv("fig1_lineage_nodes", ["lab", "family_row", "label", "status"],
     [(lab, r, l.replace("\n", " "), s) for lab in LABS for r, nodes in FAM[lab] for l, s in nodes])
cnt = {s: sum(1 for lab in LABS for _, n in FAM[lab] for _, t in n if t == s) for s in (C, N, A)}
print("fig1 nodes", sum(cnt.values()), cnt)

def crowded(nodes):
    """True when neighbouring labels would collide at 9.8 pt in a half-width panel (~0.075 in per character)."""
    k = len(nodes)
    if k < 2: return False
    gap = 2.30 / (k - 1)
    return any((len(a[0]) + len(b[0])) / 2 * 0.075 + 0.08 > gap for a, b in zip(nodes, nodes[1:]))
def panel(ax, lab):
    rows = FAM[lab]; n = len(rows); col = LC[lab]
    ax.set_xlim(0, 1); ax.set_ylim(-0.8, n + 0.15); ax.axis("off")
    ax.add_patch(plt.Rectangle((0, -0.75), 1, n + 0.82, fill=False, ec="#C9D3DF", lw=0.8))
    ax.text(0.02, n - 0.22, lab, fontsize=12, fontweight="bold", color=col, va="center")
    for i, (cat, nodes) in enumerate(rows):
        y = n - 1 - i - 0.2
        ax.text(0.02, y, cat, fontsize=10, color=INK2, va="center")
        k = len(nodes); xs = [0.38 + 0.47 * j / max(k - 1, 1) for j in range(k)] if k > 1 else [0.38]
        ax.plot([0.35, xs[-1]], [y, y], color=col, lw=1.3, alpha=0.5, zorder=1)
        for j, (xx, (l, s)) in enumerate(zip(xs, nodes)):
            if s == C: kw = dict(marker="o", ms=7, mfc=col, mec=col)
            elif s == N: kw = dict(marker="o", ms=8, mfc="white", mec=col, mew=2.0)
            else: kw = dict(marker="o", ms=7, mfc="white", mec="#8A94A6", mew=1.2)
            ax.plot([xx], [y], ls="none", zorder=3, **kw)
            below = crowded(nodes) and j % 2 == 1          # dense rows: alternate labels above and below the line
            ax.text(xx, y - 0.19 if below else y + 0.19, l, fontsize=9.8, ha="center", va="top" if below else "bottom",
                    color="#6B7280" if s == A else NAVY, style="italic" if s == A else "normal")
LEG = [Line2D([], [], marker="o", ls="none", ms=7, mfc=INK2, mec=INK2, label="Released"),
       Line2D([], [], marker="o", ls="none", ms=8, mfc="white", mec=INK2, mew=2, label="Released; official name differs from common usage (Table 2)"),
       Line2D([], [], marker="o", ls="none", ms=7, mfc="white", mec="#8A94A6", label="Announced, preview or invitation only (italic)")]
def lineage(labs, name, foot):
    pairs = [labs[i:i + 2] for i in range(0, len(labs), 2)]
    hr = [max(len(FAM[l]) + (0.4 if any(crowded(nd) for _, nd in FAM[l]) else 0) for l in p) + 1.0 for p in pairs]
    fig = plt.figure(figsize=(10, 0.505 * sum(hr) + 0.9))
    gs = GridSpec(len(pairs), 2, figure=fig, height_ratios=hr, hspace=0.03, wspace=0.04, left=0.01, right=0.99,
                  top=1 - 0.55 / fig.get_figheight(), bottom=(0.50 if "\n" in foot else 0.32) / fig.get_figheight())
    for r, p in enumerate(pairs):
        for c, lab in enumerate(p): panel(fig.add_subplot(gs[r, c]), lab)
    fig.legend(handles=LEG, loc="upper center", ncol=3, fontsize=9.5, bbox_to_anchor=(0.5, 1.0), handletextpad=0.3, columnspacing=1.6)
    fig.text(0.01, 0.06 / fig.get_figheight(), foot, fontsize=9, color=INK2)
    f = save(fig, SLUG, name)
    # tall figure: lift the stylesheet's 520 px height cap for this one SVG (inline style wins over journal.css)
    _s = open(f).read(); open(f, "w").write(_s.replace("<svg ", '<svg style="max-height:none" ', 1))
lineage(LABS[:8], "fig1a", "Releases in order, not to time scale.  * Open weights (some under non-commercial terms).  ‡ API requests routed to Carbon from December 15, 2026.\n"
        "§ Retired September 30, 2026.  Status as of December 26, 2026.")
lineage(LABS[8:], "fig1b", "Releases in order, not to time scale.  * Open weights.  † Latest version of each tier; the tiers run in parallel.  "
        "Status as of December 26, 2026.")

# ------------------------------------------------------------------ Figure 2: output modalities
COLS = ["Text", "Image", "Video", "Music", "Speech /\nrealtime", "World\nmodel", "Robotics", "Driving"]
# 2 = released first-party family; 1 = preview or announced only; 0 = none in this catalogue
MOD = {"Alibaba": [2, 2, 2, 0, 2, 2, 0, 0], "Amazon": [2, 1, 0, 0, 2, 0, 0, 0], "Anthropic": [2, 0, 0, 0, 0, 0, 0, 0],
       "Apple": [2, 2, 0, 0, 0, 0, 0, 0], "Cohere": [2, 0, 0, 0, 0, 0, 0, 0], "DeepSeek": [2, 2, 0, 0, 2, 0, 0, 0],
       "Mistral AI": [2, 0, 0, 0, 2, 0, 0, 0], "Moonshot AI": [2, 0, 0, 0, 2, 0, 0, 0], "Zhipu AI": [2, 2, 2, 0, 0, 0, 0, 0],
       "Google DeepMind": [2, 2, 2, 2, 2, 2, 0, 0], "Meta": [2, 2, 2, 0, 2, 0, 0, 0],
       "Microsoft": [2, 2, 0, 0, 2, 0, 0, 0], "NVIDIA": [2, 0, 0, 0, 2, 2, 2, 2],
       "OpenAI": [2, 2, 2, 0, 2, 0, 0, 0], "SpaceXSI": [2, 2, 2, 0, 2, 0, 0, 0]}
OPEN = {"Amazon": 1, "Apple": 0, "Cohere": 1, "DeepSeek": 1, "Mistral AI": 1, "Moonshot AI": 1, "Zhipu AI": 1, "Alibaba": 1, "Anthropic": 0, "Google DeepMind": 1, "Meta": 1, "Microsoft": 0, "NVIDIA": 1, "OpenAI": 0, "SpaceXSI": 0}
BASIS = {"Amazon": "Nova 2 Lite, Ergo; Nova 2 Omni in preview; Nova 2.5 Sonic (Nova Canvas and Reel retired Sep 30, 2026)",
         "Apple": "AFM 3 Core and Cloud; ADM 3 Cloud image model", "Cohere": "Command A+ (Transcribe outputs text)",
         "DeepSeek": "V4-Pro, V4.1-Flash; Janus-Pro; text-to-speech API", "Mistral AI": "Mistral Large 4; Voxtral TTS",
         "Moonshot AI": "Kimi K3.1 Pro, K3.2 Flash; Kimi-Audio (speech output)", "Zhipu AI": "GLM-5.4; GLM-Image; CogVideoX",
         "Alibaba": "Qwen4; Qwen-Image 3.0; Wan 3.0, HappyWan; Qwen-Audio 3.1; HappyOyster 1.5", "Anthropic": "Claude (text output only)",
         "Google DeepMind": "Gemini 4 tiers and Helium; Nano Banana 3; Veo 3.1, Omni 1.2 Flash; Lyria 4; Gemini 4 Audio, Gemini Live 1; Genie 4",
         "Meta": "Muse Spark/Wonder/Ember; Muse Image 2; Muse Video 2; Muse Realtime Voice", "Microsoft": "MAI-Thinking-1, MAI Code 2; MAI-Image-2.7; MAI-Voice-2, MAI Realtime 1",
         "NVIDIA": "Nemotron 3 and 3.5; Nemotron Speech; Cosmos 3; GR00T N1.7; Alpamayo 1.5 / 2 Edge",
         "OpenAI": "GPT-6; GPT Image 2.6; Sora 2; gpt-realtime-2.1, GPT-Live", "SpaceXSI": "Grok 4.7; Imagine Image 2.0; Imagine Video 1.5; Grok Voice 3"}
wcsv("fig2_output_modalities", ["lab"] + [c.replace("\n", " ") for c in COLS] + ["count_released", "current_open_weights", "basis"],
     [[lab] + MOD[lab] + [sum(v == 2 for v in MOD[lab]), OPEN[lab], BASIS[lab]] for lab in LABS])
print("fig2 counts", {lab: sum(v == 2 for v in MOD[lab]) for lab in LABS})
fig, ax = plt.subplots(figsize=(9.6, 7.0)); ax.grid(False)
for i, lab in enumerate(LABS):
    for j, v in enumerate(MOD[lab]):
        if v == 2: ax.plot(j, i, "s", ms=17, mfc=BLUE, mec=BLUE)
        elif v == 1: ax.plot(j, i, "s", ms=17, mfc="white", mec=GREY, mew=1.2)
        else: ax.plot(j, i, ".", ms=4, color="#C8D1DC")
    ax.text(8.0, i, "open weights" if OPEN[lab] else "—", fontsize=9.5, va="center", ha="left", color=GREEN_D if OPEN[lab] else GREY)
ax.set_xticks(range(len(COLS))); ax.set_xticklabels(COLS, fontsize=9.5)
ax.set_yticks(range(len(LABS))); ax.set_yticklabels([f"{l}  ({sum(v == 2 for v in MOD[l])})" for l in LABS])
ax.xaxis.tick_top(); ax.tick_params(length=0)
for s in ax.spines.values(): s.set_visible(False)
ax.set_xlim(-0.6, 9.3); ax.set_ylim(len(LABS) - 0.5, -0.6)
ax.axvline(7.6, color="#C9D3DF", lw=0.8)
ax.text(8.0, -0.95, "Open-weight\nmodel in catalog", fontsize=9.5, ha="left", va="bottom", color=NAVY)
h = [Line2D([], [], marker="s", ls="none", ms=10, mfc=BLUE, mec=BLUE, label="Released first-party model family"),
     Line2D([], [], marker="s", ls="none", ms=10, mfc="white", mec=GREY, label="Preview or announced only"),
     Line2D([], [], marker=".", ls="none", ms=5, color="#C8D1DC", label="None in this catalog")]
ax.legend(handles=h, loc="upper center", bbox_to_anchor=(0.45, -0.01), ncol=3, fontsize=9.5)
save(fig, SLUG, "fig2")

# ------------------------------------------------------------------ Figure 3: release timeline (text models)
T = [("OpenAI", "GPT-4o", "2024-05-13", 0), ("OpenAI", "GPT-5", "2025-08-07", 0), ("OpenAI", "GPT-5.5", "2026-04-23", 0),
     ("OpenAI", "GPT-5.6", "2026-07-09", 0), ("OpenAI", "GPT-6 Astra", "2026-09-03", 0), ("OpenAI", "GPT-6.1 Terra", "2026-10-26", 0),
     ("OpenAI", "GPT-6.2 Astra/Sol", "2026-11-17", 0), ("OpenAI", "GPT-6.3 Astra", "2026-12-11", 0),
     ("Anthropic", "Claude 3", "2024-03-04", 0), ("Anthropic", "Claude 3.5 Sonnet", "2024-06-20", 0), ("Anthropic", "Claude 4", "2025-05-22", 0),
     ("Anthropic", "Claude 4.5", "2025-10-15", 0), ("Anthropic", "Mythos Preview", "2026-04-07", 0), ("Anthropic", "Fable 5", "2026-06-09", 0),
     ("Anthropic", "Opus 5", "2026-07-24", 0), ("Anthropic", "Fable 5.1", "2026-09-01", 0), ("Anthropic", "Claude 5.5 family", "2026-09-22", 0),
     ("Anthropic", "Fable 5.2", "2026-11-09", 0), ("Anthropic", "Opus and Sonnet 5.6", "2026-12-21", 0),
     ("Google DeepMind", "Gemma 2", "2024-06-27", 1), ("Google DeepMind", "Gemini 2.5", "2025-03-25", 0), ("Google DeepMind", "Gemma 3", "2025-03-12", 1),
     ("Google DeepMind", "Gemini 3", "2025-11-18", 0), ("Google DeepMind", "Gemma 4", "2026-04-02", 1), ("Google DeepMind", "Gemini 3.8", "2026-09-02", 0),
     ("Google DeepMind", "Gemini 4 Argon", "2026-10-13", 0), ("Google DeepMind", "Gemini 4 Carbon", "2026-11-10", 0), ("Google DeepMind", "Gemini 4 Hydrogen", "2026-11-12", 0), ("Google DeepMind", "Gemini 4 Neon", "2026-11-18", 0), ("Google DeepMind", "Gemini Helium", "2026-12-18", 0),
     ("NVIDIA", "Llama Nemotron", "2025-03-18", 1), ("NVIDIA", "Nemotron 3", "2026-03-16", 1), ("NVIDIA", "Nemotron 3.5", "2026-08-11", 1),
     ("SpaceXSI", "Grok-2", "2024-08-13", 1), ("SpaceXSI", "Grok 3", "2025-02-17", 0), ("SpaceXSI", "Grok 4", "2025-07-09", 0),
     ("SpaceXSI", "Grok 4.6", "2026-08-12", 0), ("SpaceXSI", "Grok 4.7", "2026-09-21", 0),
     ("Meta", "Llama 2", "2023-07-18", 1), ("Meta", "Llama 3", "2024-04-18", 1), ("Meta", "Llama 4", "2025-04-05", 1), ("Meta", "Muse Spark", "2026-04-08", 0),
     ("Meta", "Muse Glimmer", "2026-08-15", 1), ("Meta", "Muse Spark 1.3", "2026-09-02", 0), ("Meta", "Muse Wonder", "2026-10-12", 0), ("Meta", "Muse Spark Open", "2026-10-15", 1), ("Meta", "Muse Ember", "2026-11-09", 0), ("Meta", "Muse Glimmer 1.5", "2026-12-18", 1),
     ("Microsoft", "MAI-1-preview", "2025-08-28", 0), ("Microsoft", "MAI-Thinking-1", "2026-06-02", 0), ("Microsoft", "MAI Code 2", "2026-11-17", 0),
     ("Alibaba", "Qwen2.5", "2024-09-19", 1), ("Alibaba", "Qwen3", "2025-04-29", 1), ("Alibaba", "Qwen3.5", "2026-02-15", 1),
     ("Alibaba", "Qwen3.8", "2026-08-03", 1), ("Alibaba", "Qwen4-Max", "2026-11-16", 0), ("Alibaba", "Qwen4-35B-A3B", "2026-12-04", 1),
     ("Amazon", "Nova 1", "2024-12-03", 0), ("Amazon", "Nova 2 Lite", "2025-12-02", 0), ("Amazon", "Ergo", "2026-12-01", 1),
     ("Apple", "AFM 2024", "2024-06-10", 0), ("Apple", "AFM 2025", "2025-06-09", 0), ("Apple", "AFM 3", "2026-06-08", 0),
     ("Cohere", "Command R+", "2024-04-04", 1), ("Cohere", "Command A", "2025-03-13", 1), ("Cohere", "Command A Reasoning", "2025-08-21", 1), ("Cohere", "Command A+", "2026-05-20", 1),
     ("DeepSeek", "V3", "2024-12-26", 1), ("DeepSeek", "R1", "2025-01-20", 1), ("DeepSeek", "V3.1", "2025-08-21", 1), ("DeepSeek", "V3.2", "2025-12-01", 1),
     ("DeepSeek", "V4 Preview", "2026-04-24", 1), ("DeepSeek", "V4-Pro GA", "2026-08-13", 1), ("DeepSeek", "V4.1-Flash", "2026-09-10", 1),
     ("Mistral AI", "Large 2", "2024-07-24", 1), ("Mistral AI", "Medium 3", "2025-05-07", 0), ("Mistral AI", "Large 3", "2025-12-02", 1),
     ("Mistral AI", "Small 4", "2026-03-16", 1), ("Mistral AI", "Medium 3.5", "2026-04-28", 1), ("Mistral AI", "Large 4 (weights)", "2026-10-29", 1),
     ("Mistral AI", "Mistral 5 preview", "2026-12-17", 1),
     ("Moonshot AI", "Kimi K2", "2025-07-11", 1), ("Moonshot AI", "Kimi K2.5", "2026-01-27", 1), ("Moonshot AI", "Kimi K2.6", "2026-04-20", 1),
     ("Moonshot AI", "Kimi K3", "2026-07-16", 1), ("Moonshot AI", "Kimi K3.1 Pro", "2026-10-23", 1), ("Moonshot AI", "Kimi K3.2 Flash", "2026-12-22", 0),
     ("Zhipu AI", "GLM-4.5", "2025-07-28", 1), ("Zhipu AI", "GLM-4.7", "2025-12-22", 1), ("Zhipu AI", "GLM-5", "2026-02-12", 1), ("Zhipu AI", "GLM-5.1", "2026-04-07", 1),
     ("Zhipu AI", "GLM-5.2", "2026-06-16", 1), ("Zhipu AI", "GLM-5.3", "2026-08-18", 1), ("Zhipu AI", "GLM-5.4", "2026-11-23", 1)]
wcsv("fig3_text_model_releases", ["lab", "model", "date", "open_weights"], T)
yr = lambda s: (lambda d: d.year + (d.timetuple().tm_yday - 1) / 365.25)(dt.date.fromisoformat(s))
# interval between successive major releases in 2026, per lab (months)
gap = {}
for lab in LABS:
    ds = sorted(dt.date.fromisoformat(d) for l, m, d, o in T if l == lab and d.startswith("2026"))
    gap[lab] = (round(sum((b - a).days for a, b in zip(ds, ds[1:])) / max(len(ds) - 1, 1) / 30.4, 1) if len(ds) > 1 else None, len(ds))
print("2026 releases and mean interval (months):", gap)
fig, ax = plt.subplots(figsize=(9.6, 7.4)); ax.grid(axis="y", visible=False)
for i, lab in enumerate(LABS):
    rows = sorted((r for r in T if r[0] == lab), key=lambda r: r[2])
    ax.plot([2023.45, 2027.0], [i, i], color="#E6ECF3", lw=0.8, zorder=0)
    prev = None; flip = 1
    for l, m, d, o in rows:
        dd = dt.date.fromisoformat(d); yy = i
        if prev is not None and (dd - prev).days < 25: flip = -flip; yy = i + 0.16 * flip
        else: flip = 1
        prev = dd
        if o: ax.plot(yr(d), yy, MK[lab], ms=7, mfc="white", mec=LC[lab], mew=1.6, zorder=3)
        else: ax.plot(yr(d), yy, MK[lab], ms=7, color=LC[lab], zorder=3)
    ax.text(yr(rows[-1][2]) + 0.05, i, rows[-1][1], fontsize=9, va="center", color=NAVY)
ax.set_yticks(range(len(LABS))); ax.set_yticklabels(LABS); ax.set_ylim(len(LABS) - 0.5, -0.9)
ax.set_xticks([2024, 2025, 2026, 2027]); ax.xaxis.set_minor_locator(NullLocator()); ax.set_xlim(2023.45, 2027.45)
ax.axvspan(2026, 2027, color="#F4F1EA", zorder=-1)
ax.set_xlabel("Release date"); ax.tick_params(axis="y", length=0); ax.spines["left"].set_visible(False)
h = [Line2D([], [], marker="o", ls="none", ms=7, color=INK2, label="Closed (API or app only); marker shape identifies the lab"),
     Line2D([], [], marker="o", ls="none", ms=7, mfc="white", mec=INK2, mew=1.6, label="Open weights published")]
ax.legend(handles=h, loc="lower left", fontsize=9.5, ncol=2, bbox_to_anchor=(0.0, 0.995))
save(fig, SLUG, "fig3")

# ------------------------------------------------------------------ Figure 4: API list prices
P = [("OpenAI", "GPT-6.3 Astra", 8, 40), ("OpenAI", "GPT-6.2 Sol", 2, 10), ("OpenAI", "GPT-6.1 Terra", 1, 5), ("OpenAI", "GPT-6 Luna", 0.10, 0.50),
     ("Anthropic", "Claude Fable 5.2", 8, 40), ("Anthropic", "Claude Opus 5.6", 4, 20), ("Anthropic", "Claude Sonnet 5.6", 2, 10), ("Anthropic", "Claude Haiku 5.5", 0.10, 0.50),
     ("Google DeepMind", "Gemini 4 Carbon", 4, 20), ("Google DeepMind", "Gemini 4 Neon", 3, 15), ("Google DeepMind", "Gemini Helium", 1.5, 7.5),
     ("SpaceXSI", "Grok 4.7", 2, 6), ("Amazon", "Ergo", 1, 3), ("DeepSeek", "DeepSeek V4-Pro", 1.32, 3.96), ("DeepSeek", "DeepSeek V4.1-Flash", 0.30, 1.20),
     ("Mistral AI", "Mistral Large 4", 0.70, 2.10), ("Mistral AI", "Mistral 5 Flash", 0.21, 0.60), ("Moonshot AI", "Kimi K3.1 Pro", 2, 10), ("Moonshot AI", "Kimi K3.2 Flash", 0.30, 1.20),
     ("Meta", "Muse Wonder", 4, 20), ("Meta", "Muse Ember 1.1", 0.07, 0.35), ("Alibaba", "Qwen4-Max", 1.5, 4.5), ("Zhipu AI", "GLM-5.4", 1.40, 4.40)]
wcsv("fig4_api_list_prices", ["lab", "model", "input_usd_per_m", "output_usd_per_m"], P)
# models sharing a price point are offset sideways so each lab's marker stays visible
from collections import defaultdict
grp = defaultdict(list)
for p in P: grp[(p[2], p[3])].append(p)
fig, ax = plt.subplots(figsize=(9.6, 5.6))
ax.plot([0.05, 52], [0.25, 260], ":", color="#AAB4C2", lw=1, zorder=1)
ax.plot([0.05, 60], [0.10, 120], "--", color="#AAB4C2", lw=1, zorder=1)
ax.text(14, 95, "output = 5 × input", fontsize=9, color=INK2, ha="right")
ax.text(10.5, 12.5, "output = 2 × input", fontsize=9, color=INK2, ha="left")
LBL = {"GPT-6.3 Astra": (10.5, 52, "left"), "Claude Fable 5.2": (11.5, 28, "left"), "Claude Opus 5.6": (2.9, 34, "right"), "Muse Wonder": (5.8, 21, "left"),
       "Gemini 4 Carbon": (1.5, 25, "right"), "Gemini 4 Neon": (2.5, 19, "right"), "GPT-6.2 Sol": (0.30, 14.5, "left"),
       "Claude Sonnet 5.6": (0.30, 10.6, "left"), "Gemini Helium": (0.62, 7.8, "right"), "MAI-Thinking-1": (3.7, 9.2, "left"),
       "Grok 4.7": (3.7, 6.4, "left"), "GPT-6.1 Terra": (0.62, 6.0, "right"), "GPT-6 Luna": (0.06, 0.95, "left"),
       "Claude Haiku 5.5": (0.15, 0.36, "left"), "Muse Ember 1.1": (0.055, 0.22, "left"), "Mistral 5 Flash": (0.27, 0.48, "left"),
       "Kimi K3.2 Flash": (0.25, 1.75, "right"), "Qwen4-Max": (0.60, 3.9, "right"), "DeepSeek V4-Pro": (2.3, 2.6, "left"),
       "Ergo": (1.6, 1.9, "left"), "DeepSeek V4.1-Flash": (0.42, 0.9, "left"), "Mistral Large 4": (0.55, 2.6, "right"),
       "Kimi K3.1 Pro": (3.0, 11.8, "left"), "GLM-5.4": (2.6, 4.6, "left")}
for (xi, yo), ps in grp.items():
    k = len(ps)
    for j, (lab, m, i_, o) in enumerate(ps):
        x = xi * (1.12 ** (j - (k - 1) / 2))
        ax.plot(x, o, MK[lab], ms=8, color=LC[lab], zorder=3)
        tx, ty, ha = LBL[m]
        ax.annotate(m, (x, o), xytext=(tx, ty), fontsize=9, ha=ha, va="center", color=NAVY,
                    arrowprops=dict(arrowstyle="-", color="#9AA8BA", lw=0.6, shrinkA=1, shrinkB=4))
ax.set_xscale("log"); ax.set_yscale("log")
fmt = FuncFormatter(lambda v, p: f"${v:g}")
ax.xaxis.set_major_locator(FixedLocator([0.1, 0.3, 1, 3, 10, 30])); ax.xaxis.set_major_formatter(fmt); ax.xaxis.set_minor_locator(NullLocator())
ax.yaxis.set_major_locator(FixedLocator([0.1, 0.3, 1, 3, 10, 30, 100])); ax.yaxis.set_major_formatter(fmt); ax.yaxis.set_minor_locator(NullLocator())
ax.set_xlim(0.05, 40); ax.set_ylim(0.09, 120)
ax.set_xlabel("Input price (USD per million tokens, log scale)"); ax.set_ylabel("Output price (USD per million tokens, log scale)")
labs4 = [l for l in LABS if any(p[0] == l for p in P)]
ax.legend(handles=[Line2D([], [], marker=MK[l], ls="none", ms=7, color=LC[l], label=l) for l in labs4], loc="lower right", fontsize=9.5, ncol=2)
save(fig, SLUG, "fig4")
# ------------------------------------------------------------------ Table 6 data: flagship against a newer, cheaper tier
wcsv("tab6_tier_vs_flagship", ["lab", "flagship", "setting", "index", "input_usd", "output_usd", "usd_per_index_task", "cheaper_model", "setting", "index", "input_usd", "output_usd", "usd_per_index_task"],
     [("Alibaba", "Qwen4-Max", "single", 39.4, 1.50, 4.50, 3.65, "Qwen4-35B-A3B", "xhigh", 24.0, 0.06, 0.36, 0.69),
      ("Anthropic", "Claude Fable 5.2", "max", 61.9, 8, 40, 32.67, "Claude Opus 5.6", "max", 65.2, 4, 20, 11.54),
      ("Google DeepMind", "Gemini 4 Carbon", "high", 55.3, 4, 20, 8.75, "Gemini 4 Neon", "xhigh", 59.4, 3, 15, 7.54),
      ("Meta", "Muse Wonder (preview)", "max", 40.3, 4, 20, 8.32, "Muse Ember 1.1", "max", 37.4, 0.07, 0.35, 0.09),
      ("Mistral AI", "Mistral Large 4", "high", 24.4, 0.70, 2.10, 2.77, "Mistral 5 Flash (preview)", "max", 36.7, 0.21, 0.60, 0.97),
      ("Moonshot AI", "Kimi K3.1 Pro", "max", 43.2, 2, 10, 4.55, "Kimi K3.2 Flash (API not open)", "max", 43.7, 0.30, 1.20, 1.64),
      ("OpenAI", "GPT-6.3 Astra", "max", 61.5, 8, 40, 8.71, "GPT-6.2 Sol", "max", 53.8, 2, 10, 1.14),
      ("Zhipu AI", "GLM-5.4", "max", 37.2, 1.40, 4.40, 6.57, "GLM-5.3-Flash", "max", 25.9, 0.15, 0.50, 0.81)])
print("figures written to", os.path.join(style.OUT, SLUG))
