# Page configuration: tabs, benchmark-to-tab map, default rankings, use-case cards, hardware presets.
TABS = [
  # id, label, short description
  ("chat",   "Chat and reasoning", "General assistants and reasoning models"),
  ("code",   "Coding",             "Coding agents and code completion"),
  ("embed",  "Embeddings",         "Turn text or pages into vectors for document search (RAG)"),
  ("rerank", "Rerankers",          "Re-order search results so the best passages come first"),
  ("vision", "Vision",             "Read images, screenshots, charts and video"),
  ("ocr",    "Document OCR",       "Turn scanned pages, forms and PDFs into text and tables"),
  ("asr",    "Speech to text",     "Transcribe audio and meetings"),
  ("tts",    "Text to speech",     "Generate natural voices, some with voice cloning"),
  ("translate","Translation",      "Models built only for translating between languages"),
  ("svg",    "Image to SVG",       "Redraw a logo, icon or picture as editable vector code"),
]
BENCH_TAB = {
  "aa_index":"chat","aa_index_502":"chat","aa_gpqa":"chat","aa_hle":"chat","arena_text":"chat","eci":"chat","lb_overall":"chat","lb_reasoning":"chat",
  "lb_data":"chat","lb_research":"chat","lb_long":"chat","vals_index":"chat","vectara_halluc":"chat",
  "aa_coding":"code","tbench":"code","aa_tb41":"code","aa_tb21":"code","aa_tbhard":"code","aa_lcb":"code","lb_coding":"code",
  "arena_webdev":"code","swebench_verified":"code","aider_polyglot":"code",
  "mteb_multi_v2":"embed","mteb_multi_v2_retrieval":"embed","mteb_eng_v2":"embed","mteb_eng_v2_retrieval":"embed","vidore_v3_1":"embed",
  "vidore_v3_1_rerank":"rerank","agentset_rerank_elo":"rerank",
  "arena_vision":"vision","aa_mmmu_pro":"vision","oc_vlm_official":"vision","oc_vlm_academic":"vision",
  "arena_vision_ocr":"ocr","arena_document":"ocr","ocrbench_v2_en":"ocr","ocrbench_v2_cn":"ocr","olmocr_bench":"ocr","omnidocbench":"ocr",
  "oasr_en_wer":"asr","oasr_en_rtfx":"asr","oasr_multi_er":"asr","oasr_longform_wer":"asr",
  "tts_arena_v2_elo":"tts","aa_speech_arena_elo":"tts","otts_en_wer":"tts","otts_en_utmos":"tts","otts_en_clone_sim":"tts",
}
# Types with no neutral benchmark: listed by downloads, with the reason shown in the explorer
NO_BENCH = {
 "translate": "No independent board gives these models one overall score: the main yearly test, WMT, ranks systems separately for each language pair. Models are listed by downloads. Test a short list on your own documents and languages.",
 "svg": "No independent board ranks these models yet. The scores in circulation come from the developers' own tests, so they are not used here. Models are listed by downloads."}
DEFAULT_BENCH = {"chat":"aa_index","code":"arena_webdev","embed":"mteb_multi_v2","rerank":"vidore_v3_1_rerank",
  "vision":"aa_mmmu_pro","ocr":"omnidocbench","asr":"oasr_en_wer","tts":"aa_speech_arena_elo"}
# Use-case cards: title, description, tab, bench, extra filter
CARDS = [
  ("General chat and assistants","Everyday questions, drafting and summarising, judged by people in blind side-by-side votes.","chat","arena_text",None),
  ("Hard reasoning, maths and science","Graduate-level and frontier exam questions that need multi-step reasoning.","chat","aa_hle",None),
  ("Coding agents","Agents that work in the terminal: read a codebase, run commands, fix and test. Official Terminal-Bench board.","code","tbench",None),
  ("Web and app builders","Turn a description into a working web page or small app, judged by the people who asked.","code","arena_webdev",None),
  ("Small models for laptops and phones","Chat models of 10 billion parameters or fewer, ranked on graduate-level science questions.","chat","aa_gpqa","small"),
  ("Fewest made-up facts","How often a model adds facts that are not in the document it was asked to summarise. Lower is better.","chat","vectara_halluc",None),
  ("Document search (RAG)","Embedding models that find the right passage in your documents, in many languages.","embed","mteb_multi_v2_retrieval",None),
  ("Rerankers","Re-order the passages a search returns so the best ones reach the model first.","rerank","vidore_v3_1_rerank",None),
  ("Images, charts and screenshots","Answering questions about pictures, judged by people in blind votes.","vision","arena_vision",None),
  ("Document OCR and parsing","Turning PDFs, scans and forms into text, tables and formulas.","ocr","omnidocbench",None),
  ("Speech to text","English transcription accuracy across nine test sets. Lower error is better.","asr","oasr_en_wer",None),
  ("Text to speech","Voice quality, judged by listeners in blind side-by-side votes.","tts","aa_speech_arena_elo",None),
]
# Hardware presets: (group, label, usable GB for model weights + cache)
HW = [
 ("Laptop and desktop GPUs","6 GB laptop GPU (RTX 4050)",6),
 ("Laptop and desktop GPUs","8 GB GPU (RTX 4060, 5060)",8),
 ("Laptop and desktop GPUs","12 GB GPU (RTX 5070, 3060)",12),
 ("Laptop and desktop GPUs","16 GB GPU (RTX 5070 Ti, 5080)",16),
 ("Laptop and desktop GPUs","24 GB GPU (RTX 4090, 3090)",24),
 ("Laptop and desktop GPUs","32 GB GPU (RTX 5090)",32),
 ("Laptop and desktop GPUs","2 × 24 GB GPUs (48 GB)",48),
 ("Workstation","48 GB GPU (RTX 6000 Ada)",48),
 ("Workstation","96 GB GPU (RTX PRO 6000)",96),
 ("Workstation","2 × 96 GB GPUs",192),
 ("Mac (unified memory, about 75% usable by the GPU)","Mac with 16 GB (~12 GB usable)",12),
 ("Mac (unified memory, about 75% usable by the GPU)","Mac with 24 GB (~18 GB usable)",18),
 ("Mac (unified memory, about 75% usable by the GPU)","Mac with 36 GB (~27 GB usable)",27),
 ("Mac (unified memory, about 75% usable by the GPU)","Mac with 48 GB (~36 GB usable)",36),
 ("Mac (unified memory, about 75% usable by the GPU)","Mac with 64 GB (~48 GB usable)",48),
 ("Mac (unified memory, about 75% usable by the GPU)","Mac with 128 GB (~96 GB usable)",96),
 ("Mac (unified memory, about 75% usable by the GPU)","Mac Studio with 256 GB (~192 GB usable)",192),
 ("Mac (unified memory, about 75% usable by the GPU)","Mac Studio with 512 GB (~384 GB usable)",384),
 ("AI mini PCs","AMD Ryzen AI Max+ 395, 128 GB (96 GB usable)",96),
 ("AI mini PCs","NVIDIA DGX Spark, 128 GB (~115 GB usable)",115),
 ("CPU only (slow, but works for small models)","PC with 16 GB RAM, no GPU (~10 GB usable)",10),
 ("CPU only (slow, but works for small models)","PC with 32 GB RAM, no GPU (~24 GB usable)",24),
 ("CPU only (slow, but works for small models)","PC with 64 GB RAM, no GPU (~52 GB usable)",52),
 ("Servers","80 GB GPU (H100, A100)",80),
 ("Servers","141 GB GPU (H200)",141),
 ("Servers","2 × 80 GB GPUs",160),
 ("Servers","4 × 80 GB GPUs",320),
 ("Servers","8 × 80 GB GPUs (HGX server)",640),
 ("Servers","8 × 141 GB GPUs (H200 server)",1128),
]
DEFAULT_HW = 2  # 12 GB
EUROPE = {"France","Germany","Switzerland","Portugal","Netherlands","United Kingdom","Italy","Spain","Finland","Poland","Sweden","Norway","Denmark","Belgium","Austria","Ireland","Czechia","Greece","European Union","EU","Portugal/EU"}
# Panel fallback order: first benchmark where at least 3 fitting models (or all ranked) have results
# "Can I run it?" ranks chat on Arena Text: few small models have an AA Index result, so the default there could pick a weak one
PANEL_FIRST = {"chat":"arena_text"}
PANEL_BENCH = {"chat":["aa_index","aa_gpqa","arena_text"],"code":["tbench","lb_coding","arena_webdev","aa_tb41"],
  "vision":["aa_mmmu_pro","arena_vision"],"ocr":["omnidocbench","arena_vision_ocr","ocrbench_v2_en"]}
