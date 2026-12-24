"""Build open-source-llm-leaderboard.html, the open-source LLM leaderboard (menu: AI > Open-Source Models), V5.86.

Data: content/oss/models_final.json (open-weight Hugging Face models: research + red team of 2026-11-28, refreshed 2026-12-24).
Rebuild the data:  python3 -I content/oss/scripts/merge_all.py && python3 -I content/oss/scripts/apply_redteam.py && python3 -I content/oss/scripts/refresh_2026_12_24.py
Page settings (tabs, benchmark per tab, use-case cards, hardware presets): content/oss/config.py
Page body: content/oss/body.html. Script: assets/js/os-llm.js. Styles: assets/css/os-llm.css (on top of llm.css).
Header, footer and head come from llm-leaderboard.html so they stay identical to the rest of the site.
The dataset is embedded as <script type="application/json" id="os-data">.

Run from the site root:  python3 content/gen/os_llm_page.py .   then  python3 content/gen/seo_pass.py .
"""
import calendar, html, json, os, re, sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
sys.path.insert(0, os.path.join(ROOT, "content", "gen"))
sys.path.insert(0, os.path.join(ROOT, "content", "oss"))
import assetver
import nav_ai_dropdown
from config import TABS, BENCH_TAB, DEFAULT_BENCH, CARDS, HW, DEFAULT_HW, EUROPE, PANEL_BENCH, PANEL_FIRST, NO_BENCH

SITE = "https://www.chmltech.com"
FNAME = "open-source-llm-leaderboard.html"
URL = f"{SITE}/open-source-llm-leaderboard"
esc = lambda s: html.escape(str(s), quote=True)

CFIX = {"USA": "United States", "Portugal (EU consortium)": "Portugal", "Czech Republic": "Czechia"}
DFIX = {"Alibaba Qwen": "Alibaba (Qwen)", "Alibaba (AIDC / Ovis team)": "Alibaba (Ovis)", "Alibaba (Ovis team)": "Alibaba (Ovis)",
        "Alibaba Tongyi (FunAudioLLM)": "Alibaba (Tongyi Lab)", "Baidu (PaddlePaddle)": "Baidu", "Baidu (Qianfan)": "Baidu",
        "Cohere Labs": "Cohere", "Fish Audio (OpenAudio)": "Fish Audio", "Hugging Face (distil-whisper)": "Hugging Face",
        "Microsoft (E5 team)": "Microsoft", "MyShell.ai / MIT": "MyShell.ai", "OpenBMB / ModelBest": "OpenBMB (ModelBest)",
        "OpenBMB (ModelBest / Tsinghua)": "OpenBMB (ModelBest)", "SberDevices (ai-sage)": "Sber (SaluteDevices)",
        "Tencent (KaLM team)": "Tencent", "sentence-transformers (UKP / Hugging Face)": "Sentence Transformers (Hugging Face)",
        "AI4Bharat (IIT Madras)": "AI4Bharat", "AI4Bharat / Hugging Face": "AI4Bharat",
        "EuroLLM consortium (Unbabel, IST Lisbon, Edinburgh and partners)": "EuroLLM consortium"}


def region(c):
    if c in ("United States", "Canada"): return "North America"
    if c == "China": return "China"
    if c in EUROPE: return "Europe"
    return "Other"


def tabs_of(m):
    t, ty = set(m["tasks"]), m.get("type")
    out = []
    if "chat" in t and ty != "asr": out.append("chat")
    if "code" in t: out.append("code")
    if ty in ("embedding", "multimodal-embedding"): out.append("embed")
    if ty == "reranker": out.append("rerank")
    if "vision" in t and ty not in ("document-ocr", "embedding", "multimodal-embedding", "asr"): out.append("vision")
    if ty == "document-ocr": out.append("ocr")
    if ty == "asr": out.append("asr")
    if ty == "tts": out.append("tts")
    if ty == "translation" or "translate" in t: out.append("translate")
    if ty == "svg": out.append("svg")
    return out


def r1(x, nd=1):
    return None if x is None else round(float(x), nd)


def dataset():
    src = json.load(open(os.path.join(ROOT, "content", "oss", "models_final.json"), encoding="utf-8"))
    B = {}
    for b in src["benchmarks"]:
        if b["id"] not in BENCH_TAB: continue
        B[b["id"]] = dict(n=b["name"], mt=b.get("maintainer", ""), me=b.get("measures", ""), hb=bool(b.get("higher_better", True)),
                          u=b.get("unit", "") or "", url=b.get("url", ""), asof=str(b.get("as_of", "")), tab=BENCH_TAB[b["id"]], cv=b.get("caveat", ""))
    M = []
    for m in src["models"]:
        tb = tabs_of(m)
        if not tb: continue
        c = CFIX.get(m.get("country") or "", m.get("country") or "")
        sc = []
        for s in m["scores"]:
            if s["bench"] not in B or s.get("value") is None: continue
            det = "; ".join(str(s[k]) for k in ("variant", "setting", "scaffold", "board_entry", "note") if s.get(k))
            sc.append([s["bench"], s["value"], s.get("source_url") or "", str(s.get("as_of") or ""), det[:220]])
        coc = m.get("ollama_cloud_only")
        o = dict(id=m["id"], n=m["name"], r=m["hf_repo"], d=DFIX.get(m["developer"], m["developer"]), c=c, rg=region(c), t=tb,
                 rel=(m.get("released") or "")[:10], rq=m.get("released_quality", "repo"),
                 p=r1(m.get("params_total_b"), 2), a=r1(m.get("params_active_b"), 2), ctx=m.get("context_tokens"),
                 lc=m["license_class"], ln=m.get("license_name") or m.get("license_id") or "", lnote=m.get("license_note") or "",
                 lurl=m.get("license_url") or "", g=bool(m.get("gated")), dl=m.get("hf_downloads_30d") or 0, lk=m.get("hf_likes") or 0,
                 ol=m.get("ollama") or (coc if isinstance(coc, str) else ""), olc=bool(coc) and (coc is True or not m.get("ollama")), q4=r1(m.get("gguf_q4_gb"), 1),
                 pin=m.get("hosted_price_in"), pout=m.get("hosted_price_out"), pv=m.get("hosted_provider") or "",
                 lg=bool(m.get("legacy")), rs=m.get("reasoning") or "", ty=m.get("type") or "", s=sc)
        if m.get("added") and m["added"] == src["as_of"] and (m.get("type") not in ("translation", "svg") or (m.get("released") or "") >= "2026-11"):  # older models of the two new types are not "new"
            o["nw"] = 1
        if m.get("added") and m.get("notes"): o["nt"] = m["notes"]  # hand-written notes only; older notes are internal research notes
        for k, kk in (("embed_dims", "dims"), ("max_tokens", "mx"), ("languages", "lang"), ("realtime", "rt"), ("voice_cloning", "vc"), ("video", "vid")):
            if m.get(k) not in (None, "", []): o[kk] = m[k]
        M.append(o)
    return dict(asof=src.get("as_of", "2026-11-28"), B=B, M=M, tabs=[list(t) for t in TABS], def_bench=DEFAULT_BENCH,
                cards=[list(c) for c in CARDS], hw=[list(h) for h in HW], def_hw=DEFAULT_HW, panel_bench=PANEL_BENCH, panel_first=PANEL_FIRST, no_bench=NO_BENCH)


def shell():
    s = assetver.strip(open(os.path.join(ROOT, "llm-leaderboard.html"), encoding="utf-8").read())
    head, rest = s.split('<main id="main">', 1)
    foot = rest.split("</main>", 1)[1]
    head = head.replace(' aria-current="page"', "")
    head = head.replace('<link rel="stylesheet" href="assets/css/llm.css">', '<link rel="stylesheet" href="assets/css/llm.css">\n<link rel="stylesheet" href="assets/css/os-llm.css">')
    foot = re.sub(r'<script src="assets/js/llm(?:-studio)?\.js" defer></script>\n?', "", foot)
    foot = foot.replace('<script src="assets/js/main.js" defer></script>', '<script src="assets/js/main.js" defer></script>\n<script src="assets/js/os-llm.js" defer></script>')
    return head, foot


def meta(head, title, desc):
    full = f"{title} | Chmltech"
    head = re.sub(r"<title>.*?</title>", f"<title>{esc(full)}</title>", head, count=1)
    for pat in (r'(<meta name="description" content=")[^"]*', r'(<meta property="og:description" content=")[^"]*'):
        head = re.sub(pat, lambda m: m.group(1) + esc(desc), head, count=1)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + esc(full), head, count=1)
    head = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + URL, head, count=1)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + URL, head, count=1)
    n = len(json.load(open(os.path.join(ROOT, "assets", "data", "ai-tools.json"), encoding="utf-8"))["tools"])
    return nav_ai_dropdown.OLD_DD.sub(lambda m: nav_ai_dropdown.markup("", "os", n), head, count=1)


def build():
    D = dataset()
    M, B = D["M"], D["B"]
    n, n_dev, n_b = len(M), len({m["d"] for m in M}), len(B)
    n_sc = sum(len(m["s"]) for m in M)
    n_ok = sum(1 for m in M if m["lc"] == "ok")
    y, mo, dd = D["asof"].split("-")
    date_h = f"{calendar.month_name[int(mo)]} {int(dd)}, {y}"
    new = [m for m in M if m.get("nw")]
    lab, seen, items = {t[0]: t[1] for t in TABS}, set(), []
    for t in ("chat", "code", "vision", "ocr", "embed", "rerank", "asr", "tts", "translate", "svg"):
        L = sorted((m for m in new if m["id"] not in seen and t in m["t"]), key=lambda m: -m["lk"])
        seen |= {m["id"] for m in L}
        if L: items.append(f"<li><strong>{esc(lab[t])}:</strong> " + ", ".join(f'<a href="https://huggingface.co/{esc(m["r"])}" rel="noopener">{esc(m["n"])}</a>' for m in L) + "</li>")
    assert len(seen) == len(new)
    body = open(os.path.join(ROOT, "content", "oss", "body.html"), encoding="utf-8").read()
    for k, v in dict(N_MODELS=n, N_DEV=n_dev, N_BENCH=n_b, N_SCORES=f"{n_sc:,}", N_OK=n_ok, DATE=date_h, N_NEW=len(new), N_ADD=sum(m.get("added") == D["asof"] for m in json.load(open(os.path.join(ROOT, "content", "oss", "models_final.json"), encoding="utf-8"))["models"]), N_TR=sum("translate" in m["t"] for m in M), N_SVG=sum("svg" in m["t"] for m in M), NEW_LIST="".join(items)).items():
        body = body.replace("{{" + k + "}}", str(v))
    assert "{{" not in body, "unfilled placeholder in body.html"
    data = json.dumps(D, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    body += f'\n<script type="application/json" id="os-data">{data}</script>'
    ld = {"@context": "https://schema.org", "@type": "Dataset", "name": "Chmltech open-source LLM leaderboard",
          "description": "Open-weight AI models on Hugging Face with licences, memory needs and independent benchmark results, each with its source.",
          "dateModified": D["asof"], "creator": {"@type": "Organization", "name": "Chmltech Ltd."}, "url": URL}
    body += f'\n<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    desc = (f"Compare {n} open-weight AI models from Hugging Face: chat, coding, embeddings, vision, OCR, speech and translation. "
            "Independent benchmark scores, GPU memory needed, licences and Ollama availability.")
    head, foot = shell()
    head = meta(head, "Open-Source LLM Leaderboard: Hugging Face Models You Can Run", desc)
    open(os.path.join(ROOT, FNAME), "w", encoding="utf-8").write(head + '<main id="main">\n' + body + "\n</main>" + foot)
    print(f"{FNAME}: {n} models, {n_dev} developers, {n_b} benchmarks, {n_sc} results")


if __name__ == "__main__":
    build()
