"""December 24, 2026 update of the AI tools list: 4 tools added, 1 retired, 14 edited (incl. Smithery, already applied).
Every change rests on the company's own page or filing, or on at least two independent sources, listed per record in source_urls.
Run once from the site root on the state before the update: python3 content/aitools/research/update_2026-12-24.py
Then: content/aitools/build_data.py, content/gen/ai_tools_page.py, content/gen/seo_pass.py .
"""
import json
P = "content/aitools/source/ai_tools_V9.json"; O = "content/aitools/public_text_overrides.json"
S = json.load(open(P, encoding="utf-8")); T = {t["id"]: t for t in S["tools"]}
OV = json.load(open(O, encoding="utf-8"))
assert "T1070" not in T, "already applied"

def ed(i, src=(), **k):
    T[i].update(k, checked_date="2026-12")
    T[i]["source_urls"] = list(src) + [u for u in T[i].get("source_urls") or [] if u not in src]
    for f in ("pt", "cbn", "sn"):  # an old hand-written wording must not hide the new text
        if i in OV and f in OV[i] and {"pt": "price_text", "cbn": "cost_basis_note", "sn": "status_note"}[f] in k: del OV[i][f]
    if i in OV and not OV[i]: del OV[i]

ed("T0258", ["https://docs.grok.com/x-subscription/pricing", "https://en.wikipedia.org/wiki/Cursor_(company)"], name="Grok Build (formerly Cursor)", vendor="SpaceX (Anysphere)", badge="Renamed",
   description="AI-first code editor (VS Code fork) with agents, Tab completion, cloud agents and Bugbot; sold in one plan with Grok",
   status_note="Cursor was renamed Grok Build on 30 Nov 2026, after SpaceX completed its purchase of maker Anysphere in Aug 2026. Existing Cursor plans continue.")
ed("T0272", name="Grok Build Cloud Agents (formerly Cursor)", vendor="SpaceX (Anysphere)", description="Background agents that run Grok Build (formerly Cursor) tasks in remote environments and open pull requests")
ed("T0291", name="Bugbot (Grok Build, formerly Cursor)", vendor="SpaceX (Anysphere)", description="Automated pull-request reviewer that flags bugs in GitHub and hands fixes to Grok Build or its cloud agents")
ed("T0256", ["https://www.replit.com/news/replit-acquires-cline", "https://cline.bot/announcement"], vendor="Replit (Cline)", badge="Acquired", pricing_model="open-source",
   description="Open-source coding agent for VS Code and the terminal with plan and act modes; use it with your own model key",
   price_text="Free (Apache-2.0) with your own model key; Cline credits and ClinePass end 15 Jan 2027",
   status_note="Acquired by Replit (16 Dec 2026). New accounts are closed, and Cline credits, ClinePass and sign-in end on 15 Jan 2027. The open-source agent continues with your own model key.")
ed("T0974", ["https://siliconangle.com/2026/12/21/micro1-acquires-ai-agent-startup-openhands-for-100m/"], badge="Acquisition pending", status_note="micro1 agreed to buy OpenHands (announced 21 Dec 2026).")
ed("T0999", ["https://www.sec.gov/Archives/edgar/data/0001048695/000104869526000080/ffiv-20261203.htm"], badge="Acquisition pending",
   status_note="F5 signed an agreement to buy Zenity on 3 Dec 2026; it is expected to close between January and March 2027.")
ed("T1017", ["https://www.techbuzz.ai/articles/sap-acquires-ai-startup-pigment-in-enterprise-planning-push"], badge="Acquisition pending", status_note="SAP agreed to buy Pigment (announced 22 Dec 2026).")
ed("T0737", ["https://superpowerdaily.com/signals/acquisitions"], vendor="Otterly.AI (team.blue)", badge="Acquired", status_note="team.blue bought a majority stake (announced 17 Dec 2026).")
ed("T0769", ["https://finviz.com/news/432308/zoominfo-acquires-lavender-so-its-gtm-ai-agents-know-what-earns-an-email-reply"], vendor="ZoomInfo (Lavender)", status="sunsetting", badge="Sunsetting",
   description="AI sales email coach that scores cold emails; being folded into ZoomInfo and no longer sold on its own",
   status_note="Acquired by ZoomInfo (10 Dec 2026). Lavender will not be sold separately, and its email coach retires on 31 Dec 2026.")
ed("T0215", ["https://www.trychroma.com/blog/chroma-joins-replit"], canada_note="SELF-HOST: open-source Chroma runs locally or on your own servers.", vendor="Replit (Chroma)", badge="Acquired", pricing_model="open-source", deployment=["self-hosted"],
   description="Developer-friendly open-source embedding database that you run yourself; the hosted Chroma Cloud has closed",
   price_text="Free (Apache-2.0), self-hosted; Chroma Cloud closed on 22 Dec 2026", entry_price_usd_month=0, pro_price_usd_month=None, cost_per_unit_usd=None, cost_comparable=False,
   cost_basis_note="Not comparable: free open-source software that you host yourself.",
   status_note="Chroma joined Replit (announced 23 Oct 2026). Chroma Cloud became read-only on 7 Dec and stopped serving data on 22 Dec 2026; the open-source database continues.")
ed("T1018", ["https://aifundingtracker.com/ai-acquisitions-tracker/"], vendor="Salesforce (Listen Labs)", badge="Acquired", status_note="Acquired by Salesforce (completed 2 Nov 2026).")
ed("T0276", ["https://jules.google/docs/changelog/2026-10-29/"], status="sunsetting", badge="Sunsetting",
   description="Google's asynchronous coding agent, being closed down; it has been read-only since November 2026",
   price_text="Closing 31 Dec 2026; no new tasks since 11 Nov 2026",
   cost_basis_note="Not comparable: the service is closing.", status_note="Read-only since 11 Nov 2026 and closes on 31 Dec 2026. Sessions and settings can be exported until then.")
ed("T0654", ["https://aitoolgraveyard.com/blog/ai-tool-shutdowns-december-2026/"], description="AI note-taking workspace, now read-only; it closes on 15 January 2027",
   status_note="Notes became read-only on 18 Dec 2026, and the app closes on 15 Jan 2027.")

rb = T.pop("T1023"); assert rb["name"] == "remove.bg"
S["tools"] = [t for t in S["tools"] if t["id"] != "T1023"]; OV.pop("T1023", None)
S["retired"].append(dict(name="remove.bg", category="Design & Brand", status="merged",
    reason="The standalone site closed on 1 Dec 2026; background removal moved into Canva and the API to Leonardo.Ai.", v8_row=None))

base = {k: None for k in T["T0923"]}
def add(i, **k):
    r = dict(base); r.update(layer=T["T0923"]["layer"], category="CLI Coding Agents", secondary_categories=[], open_source=False, free_tier=False, billing_period="monthly", price_currency="USD",
        unit_of_output="per seat per month", cost_comparable=False, french_ui="unknown", canada_data_residency="unknown", canadian_vendor=False, use_case_tags=["Developer"],
        status="active", badge="", status_note="", change="new", checked_date="2026-12", confidence="medium", id=i); r.update(k); S["tools"].append(r)
add("T1070", name="Muse Code", vendor="Meta", description="Meta's coding agent for the terminal and automated builds, with parallel subagents, running on its Muse models", website="https://developer.meta.com/ai/products/muse-code/",
    pricing_model="subscription", deployment=["cli"], price_text="Everyday $5/mo / High $15 / Power $50 / Maximum $200, or pay as you go. By default the plans let Meta train on your content; this can be turned off",
    entry_price_usd_month=5, pro_price_usd_month=15, cost_per_unit_usd=5, cost_comparable=True, cost_basis_note="Seat price (Everyday Usage plan)",
    pricing_source_url="https://developer.meta.com/ai/products/muse-code/", source_urls=["https://developer.meta.com/ai/products/muse-code/", "https://embeddings.au/ai-coding-tools/muse-code/", "https://datalatte.pro/blog/meta-muse-code-price-features-review-2026"])
add("T1071", name="Kimi Code", vendor="Moonshot AI", description="Moonshot AI's coding agent for the terminal, desktop and VS Code, running on Kimi or other models; the command-line tool is open source", website="https://github.com/MoonshotAI/kimi-code",
    pricing_model="open-core", open_source=True, license="MIT", free_tier=True, deployment=["cli", "desktop", "ide-extension"], price_text="Command-line tool free with your own API key; otherwise included in Kimi membership from Plus $19/mo ($15 annual)",
    entry_price_usd_month=19, pro_price_usd_month=39, cost_per_unit_usd=19, cost_comparable=True, cost_basis_note="Seat price (Kimi Plus membership)",
    pricing_source_url="https://github.com/MoonshotAI/kimi-code", source_urls=["https://github.com/MoonshotAI/kimi-code", "https://agenticindex.io/vendors/kimi-code", "https://lizard.build/blog/kimi-code"])
add("T1072", name="Sakana Code", vendor="Sakana AI", description="Open-source coding agent for macOS and Linux with a Mac app, built around Sakana's Fugu Max model", website="https://sakana.ai/code/",
    pricing_model="open-source", open_source=True, license="Apache-2.0", free_tier=True, deployment=["cli", "desktop"], price_text="App and command-line tool free; model use is pay as you go (Fugu Max v2: $1 in / $4.50 out per 1M tokens)",
    entry_price_usd_month=0, cost_basis_note="Not comparable: free tool; model use is billed by tokens.", confidence="high",
    pricing_source_url="https://sakana.ai/code/", source_urls=["https://sakana.ai/code/", "https://aiweekly.co/alerts/sakana-ai-ships-sakana-code-coding-agent-for-fugu-max"])
add("T1073", name="Perplexity for Engineering", vendor="Perplexity AI", description="Coding agent in Perplexity's desktop app and command line that can switch AI models mid-task and run on local, remote or cloud machines", website="https://www.perplexity.ai/",
    pricing_model="subscription", deployment=["desktop", "cli", "saas"], price_text="Included in Perplexity Pro $20/mo and Max $200/mo, and in Enterprise plans",
    entry_price_usd_month=20, pro_price_usd_month=200, cost_per_unit_usd=20, cost_comparable=True, cost_basis_note="Seat price (Perplexity Pro)",
    pricing_source_url="https://www.perplexity.ai/", source_urls=["https://startupfortune.com/perplexity-launches-a-coding-agent-that-can-swap-ai-models-mid-task/", "https://dev.to/paullovelace/perplexity-for-engineering-is-now-on-windows-coding-agents-on-local-remote-and-cloud-machines-5cj2"])
S["count"] = len(S["tools"])
S["update"] = {"date": "2026-12-24", "added": ["T1070", "T1071", "T1072", "T1073"], "removed": ["remove.bg"], "removed_note": {"remove.bg": "the standalone site closed on 1 Dec 2026; background removal is now part of Canva"},
    "edited": ["T0258", "T0272", "T0291", "T0256", "T0974", "T0999", "T1017", "T0737", "T0769", "T0215", "T1018", "T0276", "T0654", "T0187"]}
json.dump(S, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(OV, open(O, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(S["tools"]), "tools")
