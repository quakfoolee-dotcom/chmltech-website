# Research brief: Chmltech open-source LLM leaderboard (snapshot Nov 28, 2026)

Chmltech (Vancouver, BC) is building a "one-stop shop" page for people choosing an open-weight model from Hugging Face to run themselves. Today is **2026-11-28**. Do NOT rely on memory for which models are current — many new models have shipped in 2025–2026. Discover them from live data.

## Access you have
- Shell (Bash) can reach `https://huggingface.co/api/...`, `https://ollama.com`, `https://openrouter.ai/api/v1/models` directly with curl/python. Use them — they are the primary source for facts.
  - Model list: `https://huggingface.co/api/models?author=<org>&sort=downloads&direction=-1&limit=100&full=true`
  - Filter by task: `&pipeline_tag=text-generation` (or `image-text-to-text`, `feature-extraction`, `sentence-similarity`, `text-ranking`, `automatic-speech-recognition`, `text-to-speech`)
  - Trending: `https://huggingface.co/api/models?sort=trendingScore&limit=200&pipeline_tag=...`
  - One model: `https://huggingface.co/api/models/<repo>?expand[]=downloads&expand[]=likes&expand[]=safetensors&expand[]=cardData&expand[]=gated&expand[]=createdAt&expand[]=lastModified&expand[]=config` (`safetensors.total` = parameter count; `cardData.license`; `downloads` = last 30 days).
  - Raw config: `https://huggingface.co/<repo>/raw/main/config.json` (context length, MoE experts).
  - Ollama: `https://ollama.com/library/<name>/tags` (HTML) for tags and file sizes.
  - OpenRouter: `/api/v1/models` JSON has `hugging_face_id` and pricing per token.
- WebSearch / WebFetch for benchmark leaderboards and licence text.
- Existing Chmltech data for cross-check: `/home/claude/site/llm-leaderboard.html` contains a `<script id="llm-data">` JSON with 29 open-weight models and benchmark results with sources (as of 2026-11-17). Reuse its maintainer-published scores where they apply, keeping the source URL.

## Inclusion rules
- Only the developer's **official** repository (e.g. `Qwen/...`, `meta-llama/...`, `deepseek-ai/...`, `openai/...`, `google/...`, `mistralai/...`, `microsoft/...`, `nvidia/...`, `ibm-granite/...`, `allenai/...`, `moonshotai/...`, `zai-org/...`, `MiniMaxAI/...`, `baidu/...`, `tencent/...`, `LiquidAI/...`, `HuggingFaceTB/...`, `CohereLabs/...`, `ServiceNow-AI/...`, etc. — discover others). No community fine-tunes, merges or quantised re-uploads as entries (quant repos may be cited for file sizes).
- List the instruct / chat / release variant people actually run; list a base model only if it is the main release. Size variants of one family each get their own entry (e.g. 4B, 14B, 32B) when they are significant.
- Significant = notable 30-day downloads OR a result on a maintainer leaderboard OR a major 2025–2026 release. Include widely used older models still heavily downloaded, with `"legacy": true`.
- Comprehensive is the goal: aim for the target count in your assignment; more is fine if justified.

## Scores
- Only results published by the **benchmark maintainer** on its own board/data file (Artificial Analysis, LMArena/Arena, LiveBench, Epoch AI, Vals, Terminal-Bench, SWE-bench official board, Aider leaderboard, MTEB leaderboard, Open ASR Leaderboard, TTS Arena, OpenCompass/OpenVLM, OCRBench board, Vectara hallucination board, etc.). Developer self-reported numbers from model cards/blogs are NOT scores; you may put them in `notes` only, labelled "self-reported".
- Every score needs `source_url` and `as_of` (board date or retrieved date). Record the exact benchmark version name.
- If a board is retired/frozen (e.g. HF Open LLM Leaderboard), say so in your report and do not use it as a current ranking.

## Output (write incrementally — save after every ~10 models so work is not lost)
Write `/home/claude/osllm/research/<task>.json`:
```json
{"task":"<task>","retrieved":"2026-11-28","benchmarks":[{"id":"aa_index","name":"...","maintainer":"...","measures":"one plain sentence","higher_better":true,"unit":"","url":"...","as_of":"..."}],
 "models":[{
  "id":"slug","name":"display name","hf_repo":"org/name","developer":"...","country":"",
  "tasks":["chat","code","embed","vision","speech"],
  "released":"YYYY-MM-DD","params_total_b":0.0,"params_active_b":null,"arch":"dense|moe","context_tokens":0,
  "modalities_in":["text"],"modalities_out":["text"],"reasoning":"yes|no|hybrid|n/a",
  "license_id":"apache-2.0","license_name":"Apache 2.0","license_class":"ok|cond|no","license_note":"plain-words summary of any condition (user cap, use policy, non-commercial, attribution)","license_url":"...",
  "gated":false,"hf_downloads_30d":0,"hf_likes":0,
  "ollama":"tag or null","gguf_q4_gb":null,"gguf_q4_source":"repo/file or ollama tag",
  "hosted_price_in":null,"hosted_price_out":null,"hosted_provider":"OpenRouter <provider> or null",
  "scores":[{"bench":"aa_index","value":0,"source_url":"...","as_of":"..."}],
  "legacy":false,"notes":"","sources":["urls"]}]}
```
`license_class`: ok = commercial use allowed without special conditions (Apache, MIT, BSD, OpenRAIL-M permissive…); cond = commercial allowed with conditions (Llama/Gemma/Qwen-research-style terms, user caps, acceptable-use policies, attribution naming requirements); no = non-commercial / research only (CC-BY-NC etc.).

Finish with a short report (in your final message) listing: model count, benchmarks used, boards found retired, gaps (models with no score), and anything uncertain.
