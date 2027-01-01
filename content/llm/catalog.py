"""Model catalogue for the LLM leaderboard: which models are listed, and how source names map to them.

Each entry: id, display name, developer, tier, aliases (names as benchmarks write them; matched after normalising
case, dots, dashes and a trailing reasoning-effort / date label), and the vendor record names to take specs and price from
(content/llm/raw/vendor.models.json, first match wins per field, so list the primary source first).

snapshots (optional): the only snapshot dates accepted for this entry (rows dated otherwise are rejected).
dated_only (optional): rows that do not name an accepted snapshot are rejected too (they are for an earlier build).
show_snapshot (optional): show the snapshot date in the setting label.

Tier = the model's place in its developer's current line-up:
  Frontier       - the developer's most capable generally offered model(s)
  Mid-size       - a cheaper general model one step down
  Small and fast - the developer's small, low-cost or edge model
"""

F, M, S = "Frontier", "Mid-size", "Small and fast"

CATALOG = [
    # OpenAI
    dict(id="gpt-6-3-astra", name="GPT-6.3 Astra", dev="OpenAI", tier=F, aliases=["GPT-6.3 Astra", "gpt-6.3-astra", "OpenAI: GPT-6.3 Astra"], vendor=["GPT-6.3 Astra"]),
    dict(id="gpt-ada", name="GPT-Ada", dev="OpenAI", tier=F, aliases=["GPT-Ada", "gpt-ada"], vendor=["GPT-Ada"]),
    dict(id="gpt-6-2-astra", name="GPT-6.2 Astra", dev="OpenAI", tier=F, aliases=["GPT-6.2 Astra", "gpt-6.2-astra", "OpenAI: GPT-6.2 Astra"], vendor=["GPT-6.2 Astra", "gpt-6.2-astra"]),
    dict(id="gpt-6-2-sol", name="GPT-6.2 Sol", dev="OpenAI", tier=F, aliases=["GPT-6.2 Sol", "gpt-6.2-sol", "OpenAI: GPT-6.2 Sol"], vendor=["GPT-6.2 Sol", "gpt-6.2-sol"]),
    dict(id="gpt-6-astra", name="GPT-6 Astra", dev="OpenAI", tier=F, aliases=["GPT-6 Astra", "gpt-6-astra"], vendor=["GPT-6 Astra"]),
    dict(id="gpt-6-1-sol", name="GPT-6.1 Sol", dev="OpenAI", tier=F, aliases=["GPT-6.1 Sol", "gpt-6.1-sol"], vendor=["GPT-6.1 Sol"]),
    dict(id="gpt-6-1-terra", name="GPT-6.1 Terra", dev="OpenAI", tier=M, aliases=["GPT-6.1 Terra", "gpt-6.1-terra"], vendor=["GPT-6.1 Terra"]),
    dict(id="gpt-6-luna", name="GPT-6 Luna", dev="OpenAI", tier=S, aliases=["GPT-6 Luna", "gpt-6-luna"], vendor=["GPT-6 Luna"]),
    dict(id="gpt-oss-120b", name="gpt-oss-120b", dev="OpenAI", tier=M, aliases=["gpt-oss-120b", "OpenAI: gpt-oss-120b"], vendor=["gpt-oss-120b", "OpenAI: gpt-oss-120b"]),
    dict(id="gpt-oss-20b", name="gpt-oss-20b", dev="OpenAI", tier=S, aliases=["gpt-oss-20b", "OpenAI: gpt-oss-20b"], vendor=["gpt-oss-20b", "OpenAI: gpt-oss-20b"]),
    # Anthropic
    dict(id="claude-fable-5-2", name="Claude Fable 5.2", dev="Anthropic", tier=F, aliases=["Claude Fable 5.2", "Fable 5.2", "claude-fable-5-2", "claude-fable-5.2"], vendor=["Claude Fable 5.2"]),
    dict(id="claude-mythos-5-2", name="Claude Mythos 5.2", dev="Anthropic", tier=F, aliases=["Claude Mythos 5.2", "Mythos 5.2", "claude-mythos-5-2"], vendor=["Claude Mythos 5.2"]),
    dict(id="claude-opus-5-6", name="Claude Opus 5.6", dev="Anthropic", tier=F, aliases=["Claude Opus 5.6", "Opus 5.6", "claude-opus-5-6", "claude-opus-5.6"], vendor=["Claude Opus 5.6"]),
    dict(id="claude-sonnet-5-6", name="Claude Sonnet 5.6", dev="Anthropic", tier=M, aliases=["Claude Sonnet 5.6", "Sonnet 5.6", "claude-sonnet-5-6", "claude-sonnet-5.6"], vendor=["Claude Sonnet 5.6"]),
    dict(id="claude-opus-5-5", name="Claude Opus 5.5", dev="Anthropic", tier=F, aliases=["Claude Opus 5.5", "Opus 5.5", "claude-opus-5-5", "claude-opus-5.5"], vendor=["Claude Opus 5.5"]),
    dict(id="claude-sonnet-5-5", name="Claude Sonnet 5.5", dev="Anthropic", tier=M, aliases=["Claude Sonnet 5.5", "Sonnet 5.5", "claude-sonnet-5-5", "claude-sonnet-5.5"], vendor=["Claude Sonnet 5.5"]),
    dict(id="claude-haiku-5-5", name="Claude Haiku 5.5", dev="Anthropic", tier=S, aliases=["Claude Haiku 5.5", "Haiku 5.5", "claude-haiku-5-5", "claude-haiku-5.5"], vendor=["Claude Haiku 5.5"]),
    # Google
    dict(id="gemini-4-carbon", name="Gemini 4 Carbon", dev="Google", tier=F, aliases=["Gemini 4 Carbon", "gemini-4-carbon"], vendor=["Gemini 4 Carbon"]),
    dict(id="gemini-4-neon", name="Gemini 4 Neon", dev="Google", tier=F, aliases=["Gemini 4 Neon", "gemini-4-neon", "Google: Gemini 4 Neon"], vendor=["Gemini 4 Neon", "gemini-4-neon"]),
    dict(id="gemini-helium", name="Gemini Helium", dev="Google", tier=M, aliases=["Gemini Helium", "Gemini 4 Helium", "gemini-helium", "Google: Gemini Helium"], vendor=["Gemini Helium"]),
    dict(id="gemini-4-hydrogen", name="Gemini 4 Hydrogen", dev="Google", tier=M, aliases=["Gemini 4 Hydrogen", "gemini-4-hydrogen"], vendor=["Gemini 4 Hydrogen"]),
    dict(id="gemini-3-8-flash", name="Gemini 3.8 Flash", dev="Google", tier=M, aliases=["Gemini 3.8 Flash", "gemini-3.8-flash"], vendor=["Gemini 3.8 Flash"]),
    dict(id="gemini-3-5-flash-lite", name="Gemini 3.5 Flash-Lite", dev="Google", tier=S, aliases=["Gemini 3.5 Flash-Lite", "gemini-3.5-flash-lite"], vendor=["Gemini 3.5 Flash-Lite"]),
    dict(id="gemma-4-31b", name="Gemma 4 31B", dev="Google", tier=S, aliases=["Gemma 4 31B", "gemma-4-31b-it", "Google: Gemma 4 31B"], vendor=["gemma-4-31B-it", "Google: Gemma 4 31B"]),
    dict(id="gemma-4-26b-a4b", name="Gemma 4 26B A4B", dev="Google", tier=S, aliases=["Gemma 4 26B A4B", "gemma-4-26b-a4b-it", "Google: Gemma 4 26B A4B"], vendor=["gemma-4-26B-A4B-it", "Google: Gemma 4 26B A4B "]),
    # xAI
    dict(id="grok-4-7", name="Grok 4.7", dev="xAI", tier=F, aliases=["Grok 4.7", "grok-4.7", "grok-4-7"], vendor=["Grok 4.7"]),
    # Meta
    dict(id="muse-wonder", name="Muse Wonder", dev="Meta", tier=F, aliases=["Muse Wonder", "Muse Wonder 1.0", "muse-wonder"], vendor=["Muse Wonder"]),
    dict(id="muse-spark-1-3", name="Muse Spark 1.3", dev="Meta", tier=M, aliases=["Muse Spark 1.3", "muse-spark-1.3"], vendor=["Muse Spark 1.3"]),
    dict(id="muse-ember-1-1", name="Muse Ember 1.1", dev="Meta", tier=S, aliases=["Muse Ember 1.1", "muse-ember-1.1", "muse-ember-1-1"], vendor=["Muse Ember 1.1"]),
    dict(id="muse-ember", name="Muse Ember", dev="Meta", tier=S, aliases=["Muse Ember 1.0", "Muse Ember", "muse-ember"], vendor=["Muse Ember"]),
    dict(id="muse-spark-open", name="Muse Spark Open", dev="Meta", tier=M, aliases=["Muse Spark Open", "Muse-Spark-Open-816B-A42B", "Meta: Muse Spark Open"], vendor=["Muse Spark Open", "Meta: Muse Spark Open"]),
    dict(id="muse-glimmer-1-5", name="Muse Glimmer 1.5", dev="Meta", tier=S, aliases=["Muse Glimmer 1.5", "Muse-Glimmer-1.5-30B", "Muse Glimmer 1.5 30B", "Meta: Muse Glimmer 1.5"], vendor=["Muse-Glimmer-1.5-30B", "Meta: Muse Glimmer 1.5"]),
    dict(id="muse-glimmer-30b", name="Muse Glimmer 30B", dev="Meta", tier=S, aliases=["Muse Glimmer", "Muse Glimmer 30B", "Muse-Glimmer-30B", "Meta: Muse Glimmer 30B"], vendor=["Muse Glimmer-30B", "Meta: Muse Glimmer 30B"]),
    # Mistral
    dict(id="mistral-large-4", name="Mistral Large 4", dev="Mistral AI", tier=F, aliases=["Mistral Large 4", "mistral-large-4", "Mistral-Large-4-1T-A52B"], vendor=["Mistral Large 4"]),
    dict(id="mistral-5-flash", name="Mistral 5 Flash", dev="Mistral AI", tier=M, aliases=["Mistral 5 Flash", "Mistral 5 Flash Preview", "mistral-5-0-flash", "mistral-5-flash"], vendor=["Mistral 5 Flash"]),
    dict(id="mistral-5-nano", name="Mistral 5 Nano", dev="Mistral AI", tier=S, aliases=["Mistral 5 Nano", "Mistral 5 Nano Preview", "mistral-5-0-nano", "mistral-5-nano"], vendor=["Mistral 5 Nano"]),
    dict(id="mistral-small-4", name="Mistral Small 4", dev="Mistral AI", tier=S, aliases=["Mistral Small 4", "mistral-small-4", "Mistral-Small-4-119B-2603", "mistral-small-2603"], vendor=["Mistral Small 4"]),
    # Cohere
    dict(id="command-a-plus", name="Command A+", dev="Cohere", tier=F, aliases=["Command A+", "command-a-plus", "command-a-plus-05-2026"], vendor=["command-a-plus-05-2026", "CohereLabs/command-a-plus-05-2026-bf16", "Command A+"]),
    # Amazon
    dict(id="nova-2-pro", name="Amazon Nova 2 Pro", dev="Amazon", tier=F, aliases=["Amazon Nova 2 Pro", "Nova 2 Pro", "nova-2-pro"], vendor=["Amazon Nova 2 Pro (Preview)"]),
    dict(id="amazon-ergo-1-0", name="Amazon Ergo 1.0", dev="Amazon", tier=F, aliases=["Amazon Ergo 1.0", "Amazon Ergo-1.0", "Amazon Ergo", "ergo-1.0", "Ergo 1.0", "Ergo", "amazon.ergo-1.0", "Amazon: Ergo 1.0", "amazon-ergo"], vendor=["Amazon Ergo-1.0", "Amazon Ergo 1.0", "amazon.ergo-1.0", "Amazon Ergo", "Ergo"]),
    dict(id="nova-2-lite", name="Amazon Nova 2 Lite", dev="Amazon", tier=S, aliases=["Amazon Nova 2 Lite", "Nova 2 Lite", "nova-2-lite"], vendor=["Nova 2 Lite", "Amazon Nova 2 Lite"]),
    # DeepSeek
    dict(id="deepseek-v4-pro", name="DeepSeek V4 Pro", dev="DeepSeek", tier=F, aliases=["DeepSeek V4 Pro", "DeepSeek-V4-Pro", "deepseek-v4-pro"], vendor=["DeepSeek-V4-Pro-0813", "deepseek-v4-pro (DeepSeek-V4-Pro-0813)"], snapshots=["0813", "20260813"], dated_only=True),
    dict(id="deepseek-v4-1-flash", name="DeepSeek V4.1 Flash", dev="DeepSeek", tier=M, aliases=["DeepSeek V4.1 Flash", "DS-V4.1-Flash", "DeepSeek-V4.1-Flash", "deepseek-flash"], vendor=["DeepSeek-V4.1-Flash-1214"], snapshots=["1214", "20261214"], dated_only=True),
    # Alibaba
    dict(id="qwen4-max", name="Qwen4-Max", dev="Alibaba (Qwen)", tier=F, aliases=["Qwen4-Max", "Qwen4 Max", "Qwen 4 Max", "qwen4-max", "Qwen: Qwen4 Max"], vendor=["Qwen4-Max", "qwen4-max", "Qwen: Qwen4 Max"]),
    dict(id="qwen3-8-max", name="Qwen3.8-Max", dev="Alibaba (Qwen)", tier=F, aliases=["Qwen3.8-Max", "Qwen3.8 Max", "qwen3.8-max"], vendor=["Qwen3.8-Max"], show_snapshot=True),
    dict(id="qwen3-8-flash-next", name="Qwen3.8-Flash-Next", dev="Alibaba (Qwen)", tier=S, aliases=["Qwen3.8-Flash-Next", "Qwen3.8 Flash Next"], vendor=["Qwen3.8-Flash-Next"]),
    dict(id="qwen3-8-27b", name="Qwen3.8 27B", dev="Alibaba (Qwen)", tier=S, aliases=["Qwen3.8 27B", "Qwen3.8-27B", "qwen3.8-27b"], vendor=["Qwen3.8-27B", "qwen3.8-27b"]),
    dict(id="qwen4-35b-a3b", name="Qwen4-35B-A3B", dev="Alibaba (Qwen)", tier=S, aliases=["Qwen4-35B-A3B", "Qwen4 35B A3B", "qwen4-35b-a3b", "Qwen: Qwen4 35B A3B"], vendor=["Qwen4-35B-A3B", "qwen4-35b-a3b"]),
    # Moonshot
    dict(id="kimi-k3-2-flash", name="Kimi K3.2 Flash", dev="Moonshot AI", tier=M, aliases=["Kimi K3.2 Flash", "Kimi-K3.2-Flash", "kimi-k3.2-flash"], vendor=["Kimi K3.2 Flash"]),
    dict(id="kimi-k3-1-pro", name="Kimi K3.1 Pro", dev="Moonshot AI", tier=F, aliases=["Kimi K3.1 Pro", "Kimi-K3.1-Pro", "kimi-k3.1-pro"], vendor=["Kimi-K3.1-Pro", "kimi-k3.1-pro"]),
    # Z.ai
    dict(id="glm-5-3", name="GLM-5.3", dev="Z.ai", tier=F, aliases=["GLM-5.3", "GLM 5.3", "glm-5.3"], vendor=["GLM-5.3"]),
    dict(id="glm-5-4", name="GLM-5.4", dev="Z.ai", tier=F, aliases=["GLM-5.4", "GLM 5.4", "glm-5.4", "Z.ai: GLM 5.4"], vendor=["GLM-5.4", "glm-5.4"]),
    dict(id="glm-5-3-flash", name="GLM-5.3-Flash", dev="Z.ai", tier=S, aliases=["GLM-5.3-Flash", "GLM 5.3 Flash"], vendor=["GLM-5.3-Flash"]),
    # MiniMax
    dict(id="minimax-m3-1-flash", name="MiniMax-M3.1-Flash", dev="MiniMax", tier=M, aliases=["MiniMax-M3.1-Flash", "MiniMax M3.1 Flash", "MiniMax-M3.1"], vendor=["MiniMax-M3.1-Flash"]),
    dict(id="minimax-m3", name="MiniMax-M3", dev="MiniMax", tier=F, aliases=["MiniMax-M3", "MiniMax M3"], vendor=["MiniMax-M3"]),
    dict(id="minimax-m4", name="MiniMax M4", dev="MiniMax", tier=F, aliases=["MiniMax M4", "MiniMax-M4", "minimax-m4", "MiniMax: MiniMax M4"], vendor=["MiniMax-M4", "MiniMax M4"]),
    # NVIDIA
    dict(id="nemotron-3-ultra", name="Nemotron 3 Ultra", dev="NVIDIA", tier=F, aliases=["N-3-Ultra 550B-A55B", "Nemotron 3 Ultra", "Nemotron 3 Ultra 550B A55B", "NVIDIA-Nemotron-3-Ultra-550B-A55B", "NVIDIA: Nemotron 3 Ultra"], vendor=["NVIDIA-Nemotron-3-Ultra-550B-A55B", "NVIDIA: Nemotron 3 Ultra"]),
    dict(id="nemotron-3-5-super-vl", name="Nemotron 3.5 Super VL", dev="NVIDIA", tier=M, aliases=["Nemotron 3.5 SuperGA BF16", "Nemotron 3.5 Super VL", "NVIDIA-Nemotron-3.5-Super-VL-120B-A12B", "Nemotron-3.5-Super-VL-120B-A12B", "NVIDIA: Nemotron 3.5 Super VL"], vendor=["NVIDIA-Nemotron-3.5-Super-VL-120B-A12B", "NVIDIA: Nemotron 3.5 Super VL"]),
    dict(id="nemotron-3-5-lightning", name="Nemotron 3.5 Lightning", dev="NVIDIA", tier=S, aliases=["Nemotron 3.5 Lightning", "NVIDIA-Nemotron-3.5-Lightning-30B-A3B", "Nemotron-3.5-Lightning-30B-A3B-BF16", "NVIDIA: Nemotron 3.5 Lightning"], vendor=["NVIDIA-Nemotron-3.5-Lightning-30B-A3B", "NVIDIA: Nemotron 3.5 Lightning"]),
    # Others
    dict(id="phi-4-reasoning-vision", name="Phi-4-reasoning-vision 15B", dev="Microsoft", tier=S, aliases=["Phi-4-reasoning-vision-15B", "Phi-4 reasoning vision"], vendor=["Phi-4-reasoning-vision-15B"]),
    dict(id="granite-4-2-8b", name="Granite 4.2 8B", dev="IBM", tier=S, aliases=["8B Dense", "Granite 4.2 8B", "granite-4.2-8b", "IBM: Granite 4.2 8B"], vendor=["granite-4.2-8b", "IBM: Granite 4.2 8B"]),
    dict(id="mimo-v2-6-pro", name="MiMo-V2.6-Pro", dev="Xiaomi", tier=F, aliases=["MiMo-V2.6-Pro", "MiMo V2.6 Pro", "MiMo-V2.6-Pro-RL", "Xiaomi: MiMo-V2.6-Pro"], vendor=["MiMo-V2.6-Pro-RL", "Xiaomi: MiMo-V2.6-Pro"]),
    dict(id="step-5", name="Step 5", dev="StepFun", tier=F, aliases=["Step 5", "step-5", "StepFun: Step 5"], vendor=["step-5", "StepFun: Step 5"]),
    dict(id="step-5-preview", name="Step 5 Preview", dev="StepFun", tier=F, aliases=["Step 5 Preview", "Step-5-Preview", "StepFun: Step 5 Preview"], vendor=["Step-5-Preview", "step-5-preview", "StepFun: Step 5 Preview"]),
    dict(id="hy4", name="Tencent Hy4", dev="Tencent", tier=F, aliases=["Tencent Hy4", "Hy4", "Tencent: Hy4"], vendor=["Tencent: Hy4"]),
    dict(id="hy4-1-flash", name="Tencent Hy4.1 Flash", dev="Tencent", tier=S, aliases=["Tencent Hy4.1 Flash", "Hy4.1 Flash", "Tencent: Hy4.1 flash"], vendor=["Hy4.1-flash", "Tencent: Hy4.1 flash"]),
    dict(id="inkling", name="Inkling", dev="Thinking Machines Lab", tier=F, aliases=["Inkling", "Thinking Machines: Inkling"], vendor=["Inkling", "Thinking Machines: Inkling"]),
    dict(id="inkling-2-small", name="Inkling 2 Small", dev="Thinking Machines Lab", tier=S, aliases=["Inkling 2 Small", "Thinking Machines: Inkling 2 Small"], vendor=["Inkling 2 Small", "Thinking Machines: Inkling 2 Small"]),
    dict(id="inkling-2-mini", name="Inkling 2 Mini", dev="Thinking Machines Lab", tier=S, aliases=["Inkling 2 Mini", "Thinking Machines: Inkling 2 Mini", "inkling-2-mini"], vendor=["Inkling 2 Mini", "Thinking Machines: Inkling 2 Mini"]),
    dict(id="beam-1-0", name="Beam 1.0", dev="Reflection AI", tier=F, aliases=["Beam 1.0", "Beam", "Beam-1.0-501B-A23B", "Reflection: Beam 1.0 501B A23B"], vendor=["Beam-1.0-501B-A23B", "Reflection: Beam 1.0 501B A23B"]),
    dict(id="subq-savant-1-5", name="SubQ Savant 1.5", dev="Subquadratic", tier=F, aliases=["SubQ Savant 1.5", "subq-savant-1.5"], vendor=["SubQ Savant 1.5"]),
    dict(id="ling-3-3-flash", name="Ling 3.3 Flash", dev="inclusionAI (Ant Group)", tier=M, aliases=["Ling 3.3 Flash", "Ling-3.3-flash", "inclusionAI: Ling 3.3 Flash"], vendor=["Ling-3.3-flash", "Ling 3.3 Flash"]),
    dict(id="ling-3-2-flash", name="Ling 3.2 Flash", dev="inclusionAI (Ant Group)", tier=M, aliases=["Ling 3.2 Flash", "Ling-3.2-flash", "inclusionAI: Ling 3.2 Flash"], vendor=["Ling-3.2-flash", "inclusionAI: Ling 3.2 Flash"]),
    dict(id="ling-3-1-flash", name="Ling 3.1 Flash", dev="inclusionAI (Ant Group)", tier=M, aliases=["Ling 3.1 Flash", "Ling-3.1-flash", "inclusionAI: Ling 3.1 Flash"], vendor=["Ling-3.1-flash-1019", "Ling-3.1-flash"], snapshots=["1019"], show_snapshot=True),
]
