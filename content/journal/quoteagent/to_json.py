"""Convert the assembled Paper 2 page (Draft V4) into the site's journal JSON (content/journal/<slug>.json)
plus figure SVGs (content/journal/figures/<slug>/figN.svg), so it publishes through add_journal_paper.py."""
import json, re, sys
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString

REPO = Path("/home/claude/chmltech-website")
W = Path("/home/claude/work")
SLUG = "from-sop-to-working-agent-building-a-quote-request-agent-for-a-small-fabrication-shop"
page = (W / f"{SLUG}.html").read_text()
soup = BeautifulSoup(page, "html.parser")
art = soup.select_one("article.j-paper")

ALLOWED = {"sub", "sup", "em", "strong", "i", "b", "code"}


def inline(el):
    """Inner HTML with citations as plain [n] and only allowed inline tags."""
    out = []
    for c in el.children:
        if isinstance(c, NavigableString):
            out.append(str(c).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
        elif c.name == "a" and "j-cite" in (c.get("class") or []):
            out.append(c.get_text())
        elif c.name in ALLOWED:
            out.append(f"<{c.name}>{inline(c)}</{c.name}>")
        else:
            out.append(inline(c))
    s = "".join(out)
    return re.sub(r"\s+", " ", s).strip()


figdir = REPO / "content/journal/figures" / SLUG
figdir.mkdir(parents=True, exist_ok=True)
sections = []
for sec in art.select("section.j-sec"):
    if "j-refs" in (sec.get("class") or []):
        continue
    h2 = sec.find("h2")
    num = h2.select_one(".j-num").get_text().rstrip(".")
    title = h2.get_text().split(" ", 1)[1].strip()
    blocks = []
    for el in sec.children:
        if isinstance(el, NavigableString) or el is h2:
            continue
        cls = el.get("class") or []
        if el.name == "p":
            blocks.append({"p": inline(el)})
        elif el.name == "h3":
            blocks.append({"h3": inline(el)})
        elif el.name in ("ol", "ul"):
            blocks.append({"list": [inline(li) for li in el.find_all("li", recursive=False)], "ordered": el.name == "ol"})
        elif el.name == "div" and "j-tex" in cls:
            body = el.select_one(".j-eq-body").get_text().strip()
            assert body.startswith("\\[") and body.endswith("\\]")
            n = int(el.select_one(".j-eq-n").get_text().strip("()"))
            blocks.append({"tex": body[2:-2].strip(), "n": n})
        elif el.name == "figure" and "j-code" in cls:
            cap = el.find("figcaption")
            blocks.append({"code": el.find("code").get_text(), "caption": inline(cap)})
        elif el.name == "figure" and "j-table" in cls:
            n = int(el["id"].split("-")[1])
            cap = inline(el.find("figcaption"))
            cap = re.sub(r"^Table \d+\.\s*", "", re.sub(r"^<strong>Table \d+\.</strong>\s*", "", cap))
            head = [inline(th) for th in el.select("thead th")]
            rows, carry = [], None
            for tr in el.select("tbody tr"):
                cells = tr.find_all("td")
                vals = [inline(td) for td in cells]
                if cells and cells[0].get("rowspan"):
                    carry = (vals[0], int(cells[0]["rowspan"]) - 1)
                elif carry and carry[1] > 0 and len(vals) == len(head) - 1:
                    vals = [carry[0]] + vals
                    carry = (carry[0], carry[1] - 1)
                rows.append(vals)
            note = el.select_one(".j-table-note")
            t = {"n": n, "caption": cap, "head": head, "rows": rows}
            if note: t["note"] = inline(note)
            blocks.append({"table": t})
        elif el.name == "figure" and "j-fig" in cls:
            n = int(el["id"].split("-")[1])
            svg = el.find("svg")
            alt = svg.find("title").get_text()
            svg.find("title").decompose()
            for a in ("role", "aria-labelledby"):
                del svg[a]
            (figdir / f"fig{n}.svg").write_text(str(svg))
            cap = inline(el.find("figcaption"))
            cap = re.sub(r"^<strong>Figure \d+\.</strong>\s*", "", cap)
            blocks.append({"fig": {"id": f"fig{n}", "n": n, "alt": alt, "caption": cap, "source": ""}})
        else:
            raise SystemExit(f"unhandled element {el.name} {cls}")
    sections.append({"num": num, "title": title, "blocks": blocks})

refs = []
for li in art.select("section.j-refs li"):
    a = li.find("a")
    url = a["href"]
    a.decompose()
    refs.append({"text": inline(li).strip(), "url": url})

abstract = inline(art.select_one(".j-abstract p"))
keywords = [k.strip() for k in art.select_one(".j-keywords").get_text().split(":", 1)[1].split(";")]
d = {
    "slug": SLUG, "volume": 106, "issue": 29, "published": "2026-12-05", "revised": "2026-12-05",
    "title": "From SOP to Working Agent: Building a Quote-Request Agent for a Small Fabrication Shop, Step by Step",
    "short_title": "From SOP to Working Agent: A Quote-Request Agent",
    "meta": "A quote-request agent for a small fabricator, built step by step: SOP to spec, MCP tools, pricing in code, rules, injection guardrails, red-team tests and payback.",
    "author": {"name": "Quak Foo Lee", "role": "Chief Technology Officer", "org": "Chmltech Ltd.",
               "division": "Division of Artificial Intelligence and Machine Learning", "location": "Vancouver, BC, Canada"},
    "abstract": abstract, "keywords": keywords, "sections": sections, "references": refs, "corrections": [],
    "downloads": [{"file": "chmltech-quote-agent.zip", "label": "Reference build",
                   "note": "MCP server with nine tools, pricing and rules engine, agent runner, system prompt, 26 test requests with answer key, 21 unit tests, evaluator and README (tested on Python 3.13)"}],
}
(REPO / "content/journal" / f"{SLUG}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
print(len(sections), "sections,", len(refs), "refs,", sum(1 for s in sections for b in s["blocks"] if "fig" in b), "figs,",
      sum(1 for s in sections for b in s["blocks"] if "table" in b), "tables,", len(d["meta"]), "meta chars")
