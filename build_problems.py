"""Build problems/<id>/index.html (one research page per map node) and refresh the map's inline data.

Sources of truth:
  data/map.json          branches, statuses, questions.md sections, sources and nodes
  data/content/*.json    per-node problem statement, known results and follow-up questions

Run from the repository root:  python3 build_problems.py
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "problems"
FRONTIER = ["con", "open", "cont", "clm"]

data = json.loads((ROOT / "data/map.json").read_text())
content = {}
for f in sorted((ROOT / "data/content").glob("*.json")):
    for e in json.loads(f.read_text()):
        content[e["id"]] = e

nodes, S, ST = data["nodes"], data["sources"], data["statuses"]
branch = {b["id"]: b["name"] for b in data["branches"]}
missing = [n["id"] for n in nodes if n["id"] not in content]
if missing:
    raise SystemExit(f"No content for: {', '.join(missing)}")
bad = sorted({s for e in content.values() for r in e["results"] for s in r["sources"] if s not in S})
if bad:
    raise SystemExit(f"Unknown source keys: {', '.join(bad)}")


def esc(s):
    return html.escape(str(s), quote=True)


def mark(st, r=4.6):
    a, k, b = "var(--acc)", "var(--ink)", "var(--bg)"
    shapes = {
        "est": f'<circle r="{r}" fill="{k}"/>',
        "par": f'<circle r="{r}" fill="{b}" stroke="{k}" stroke-width="1.3"/><path d="M0,{-r}A{r},{r} 0 0 1 0,{r}Z" fill="{k}"/>',
        "con": f'<circle r="{r}" fill="{b}" stroke="{a}" stroke-width="1.5" stroke-dasharray="2 1.7"/>',
        "open": f'<circle r="{r}" fill="{b}" stroke="{a}" stroke-width="1.8"/>',
        "cont": f'<path d="M0,{-r*1.25}L{r*1.25},0L0,{r*1.25}L{-r*1.25},0Z" fill="{b}" stroke="{a}" stroke-width="1.6"/>',
        "clm": f'<rect x="{-r*.9}" y="{-r*.9}" width="{r*1.8}" height="{r*1.8}" fill="{b}" stroke="{a}" stroke-width="1.6"/>',
        "nogo": f'<path d="M{-r},{-r}L{r},{r}M{r},{-r}L{-r},{r}" stroke="{k}" stroke-width="1.8"/>',
    }
    return f'<svg width="14" height="14" viewBox="-7 -7 14 14" aria-hidden="true">{shapes[st]}</svg>'


def cite(k):
    s = S[k]
    return f'{esc(s["authors"])} ({s["year"]}). <i>{esc(s["title"])}</i>. {esc(s["venue"])}.'


STYLE = """
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#111315);--ink:light-dark(#15171a,#e9eaec);--mut:light-dark(#5b5f66,#a2a7ae);--rule:light-dark(#e1e3e6,#2c2f34);--soft:light-dark(#f4f5f6,#1a1d21);--acc:light-dark(#0d7680,#5cc0c8)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Inter,system-ui,sans-serif;overflow-x:clip}
main,nav.top,footer{max-width:780px;margin:0 auto;padding-left:max(20px,env(safe-area-inset-left,0px));padding-right:max(20px,env(safe-area-inset-right,0px))}
nav.top{display:flex;flex-wrap:wrap;gap:4px 10px;padding-top:24px;font-size:14px;color:var(--mut)}
a{color:var(--acc);text-underline-offset:2px}
h1,h2{font-family:"Source Serif 4",Georgia,serif;font-weight:600;line-height:1.08}
h1{font-size:clamp(32px,5vw,46px);margin:14px 0 12px}
h2{font-size:24px;margin:40px 0 10px;padding-top:14px;border-top:1px solid var(--rule)}
.pill{display:inline-flex;align-items:center;gap:6px;font-size:14px;color:var(--mut)}
.lede{font-size:19px;margin:0}
.caveat{background:var(--soft);border-radius:8px;padding:14px 16px;margin-top:18px;font-size:16px}
.caveat b{display:block;font-size:14px;color:var(--mut);font-weight:600;margin-bottom:2px}
ul.res{list-style:none;padding:0;margin:0}
ul.res li{padding:12px 0;border-bottom:1px solid var(--rule)}
ul.res li:last-child{border-bottom:0}
sup a{text-decoration:none;font-size:13px;padding:0 1px}
ol.fu{padding-left:24px;margin:0}
ol.fu li{margin:10px 0;padding-left:4px}
ol.fu li::marker{color:var(--acc);font-weight:600}
ol.refs{padding-left:24px;font-size:15px;color:var(--mut)}
ol.refs li{margin:6px 0}
.rel{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:0}
.rel a{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--rule);border-radius:99px;padding:6px 12px;font-size:15px;color:var(--ink);text-decoration:none;min-height:40px}
.rel a:hover{border-color:var(--acc)}
.pn{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px;margin:48px 0 0;padding-top:16px;border-top:1px solid var(--rule);font-size:15px}
.pn a{text-decoration:none}.pn span{display:block;color:var(--mut);font-size:13px}.pn .n{text-align:right}
footer{color:var(--mut);font-size:14px;padding-top:28px;padding-bottom:40px}
table{border-collapse:collapse;width:100%;font-size:15px}
td,th{text-align:left;padding:9px 8px;border-bottom:1px solid var(--rule);vertical-align:top}
th{font-weight:600;font-size:14px;color:var(--mut)}
.scroll{overflow-x:auto}
.katex{font-size:1.05em}
"""

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<style>{style}</style>
</head>
<body>
"""

TAIL = """<footer><p>Part of the <a href="{root}">quantum foundations map</a>. Built from data/map.json and data/content by build_problems.py; statuses summarise the cited literature, not a verdict on interpretation.</p></footer>
<script src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/contrib/auto-render.min.js"></script>
<script>{{try{{renderMathInElement(document.body,{{delimiters:[{{left:"$",right:"$",display:false}}],throwOnError:false}})}}catch(e){{}}}}</script>
</body>
</html>
"""


def page(n, prev, nxt):
    c = content[n["id"]]
    refs = []

    def ref(k):
        if k not in refs:
            refs.append(k)
        i = refs.index(k) + 1
        return f'<sup><a href="#ref-{i}">[{i}]</a></sup>'

    for k in n["sources"]:
        ref(k)
    results = "".join(
        f'<li>{esc(r["text"])}{"".join(ref(k) for k in r["sources"])}</li>' for r in c["results"]
    )
    follow = "".join(f"<li>{esc(q)}</li>" for q in c["followups"])
    related = [m for m in nodes if m["section"] == n["section"] and m["id"] != n["id"]]
    rel = "".join(
        f'<li><a href="../{m["id"]}/">{mark(m["status"])}{esc(m["label"])}</a></li>' for m in related
    )
    st = ST[n["status"]]
    body = f"""<nav class="top" aria-label="Breadcrumb"><a href="../../">Quantum foundations map</a><span>›</span><a href="../">All nodes</a><span>›</span><span>{esc(branch[n["branch"]])}</span></nav>
<main>
<h1>{esc(n["label"])}</h1>
<p class="pill">{mark(n["status"])} {esc(st["name"])} · {esc(st["desc"])}</p>
<p class="lede" style="margin-top:14px">{esc(n["claim"])}{"".join(ref(k) for k in n["sources"])}</p>
<div class="caveat"><b>What it does not say</b>{esc(n["caveat"])}</div>
<p style="font-size:15px;color:var(--mut);margin-top:14px">From questions.md §{n["section"]}: {esc(data["sections"][n["section"]])} · <a href="../../#{n["id"]}">Show on the map</a></p>

<h2>Problem statement</h2>
<p>{esc(c["problem"])}</p>

<h2>Known results</h2>
<ul class="res">{results}</ul>

<h2>Follow-up questions</h2>
<ol class="fu">{follow}</ol>

{f'<h2>Related nodes</h2><ul class="rel">{rel}</ul>' if rel else ""}

{f'<h2>Sources</h2><ol class="refs">{"".join(f"<li id=ref-{i+1}>{cite(k)}</li>" for i, k in enumerate(refs))}</ol>' if refs else ""}

<nav class="pn" aria-label="Neighbouring nodes in this branch">
<div>{f'<a href="../{prev["id"]}/"><span>Previous</span>{esc(prev["label"])}</a>' if prev else ""}</div>
<div class="n">{f'<a href="../{nxt["id"]}/"><span>Next</span>{esc(nxt["label"])}</a>' if nxt else ""}</div>
</nav>
</main>
"""
    return (
        HEAD.format(title=esc(n["label"]) + " · Quantum foundations", desc=esc(n["claim"]), style=STYLE)
        + body
        + TAIL.format(root="../../")
    )


def index_page():
    rows = []
    for b in data["branches"]:
        ns = [n for n in nodes if n["branch"] == b["id"]]
        rows.append(f'<h2>{esc(b["name"])} <span style="color:var(--mut);font-weight:400">· {len(ns)}</span></h2><div class="scroll"><table><thead><tr><th>Node</th><th>Status</th><th>Claim</th></tr></thead><tbody>')
        for n in ns:
            rows.append(
                f'<tr><td><a href="{n["id"]}/">{esc(n["label"])}</a></td><td style="white-space:nowrap">{mark(n["status"])} {esc(ST[n["status"]]["name"])}</td><td>{esc(n["claim"])}</td></tr>'
            )
        rows.append("</tbody></table></div>")
    body = f"""<nav class="top" aria-label="Breadcrumb"><a href="../">Quantum foundations map</a><span>›</span><span>All nodes</span></nav>
<main>
<h1>Every node of the map</h1>
<p class="lede">{len(nodes)} research pages, one per node, each with a problem statement, the known results and follow-up questions.</p>
{"".join(rows)}
</main>
"""
    return HEAD.format(title="All nodes · Quantum foundations", desc="Index of research pages for every node of the quantum foundations map.", style=STYLE) + body + TAIL.format(root="../")


def refresh_map():
    """Rewrite the map's inline data block from data/map.json."""
    j = lambda v: json.dumps(v, ensure_ascii=False)
    block = (
        f'const B={j([[b["id"], b["name"]] for b in data["branches"]])};\n'
        f'const ST={j({k: [v["name"], v["desc"]] for k, v in ST.items()})};\n'
        f"const FR=new Set({j(FRONTIER)});\n"
        f'const SEC={j(data["sections"])};\n'
        f'const S={j({k: [v["year"], v["authors"], v["title"], v["venue"]] for k, v in S.items()})};\n'
        "const D=[\n"
        + ",\n".join(
            j([n["id"], n["branch"], n["label"], n["status"], n["section"], n["claim"], n["caveat"], " ".join(n["sources"])])
            for n in nodes
        )
        + "\n];\n"
    )
    p = ROOT / "index.html"
    h = p.read_text()
    new, k = re.subn(r"const B=\[.*?(?=const N=D\.map)", lambda m: block, h, count=1, flags=re.S)
    if k != 1:
        raise SystemExit("Could not find the data block in index.html")
    p.write_text(new)


OUT.mkdir(exist_ok=True)
for b in data["branches"]:
    ns = [n for n in nodes if n["branch"] == b["id"]]
    for i, n in enumerate(ns):
        d = OUT / n["id"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(page(n, ns[i - 1] if i else None, ns[i + 1] if i + 1 < len(ns) else None))
(OUT / "index.html").write_text(index_page())
refresh_map()
print(f"Wrote {len(nodes)} node pages and problems/index.html; refreshed index.html data.")
