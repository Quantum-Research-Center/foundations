"""Build one page per map node, grouped in a folder per branch, from claims.json,
results.json and directions.json, and refresh the data inside the map (index.html).

  problems/index.html                  all branches
  problems/<branch>/index.html         the nodes of one branch
  problems/<branch>/<node-id>.html     problem, what is known, what it does not say, research directions

Two nodes are connected when the page of one cites a source that the other rests on.

Maths in the JSON files is TeX between \\( and \\), set by MathJax on every page; plain() gives its text form for
<title>. The build stops at maths outside TeX.

Run from the repository root:  python3 build_problems.py
"""
import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "problems"

STATUS = {
    "established": ("Established", "Proved, derived or demonstrated, with a source."),
    "partial": ("Partial", "Settled in some cases, or only under extra assumptions."),
    "conjectured": ("Conjectured", "Stated as a conjecture, not proved in general."),
    "open": ("Open", "Posed as an unresolved question."),
    "contested": ("Contested", "Answers exist but rest on interpretation; no consensus."),
    "claimed": ("Claimed", "A recent result, not yet fully absorbed or checked."),
    "refuted": ("No-go", "Shown impossible, or the naive statement is false."),
}
CATS = {
    "numbers": "Numbers & spaces",
    "geometry": "Inner product & distance",
    "states": "States & observables",
    "measurement": "Measurement & probability",
    "composition": "Composition & correlation",
    "dynamics": "Dynamics & information",
    "reconstructions": "Reconstructions & tests",
}
# Folder for each branch; index.html keeps the same table to build links from the map.
FOLDERS = {
    "numbers": "numbers-and-spaces",
    "geometry": "inner-product-and-distance",
    "states": "states-and-observables",
    "measurement": "measurement-and-probability",
    "composition": "composition-and-correlation",
    "dynamics": "dynamics-and-information",
    "reconstructions": "reconstructions-and-tests",
}


def page_path(c):
    """Path of a node's page, relative to problems/."""
    return f"{FOLDERS[c['category']]}/{c['id']}.html"


SIGNS = {"eta": "η", "pi": "π", "varepsilon": "ε", "psi": "ψ", "Psi": "Ψ", "phi": "φ", "Phi": "Φ", "rho": "ρ",
         "sigma": "σ", "tau": "τ", "mu": "μ", "kappa": "κ", "alpha": "α", "beta": "β", "hbar": "ℏ", "ell": "ℓ",
         "le": "≤", "ge": "≥", "ne": "≠", "approx": "≈", "sim": "~", "times": "×", "cdot": "·", "pm": "±",
         "otimes": "⊗", "to": "→", "langle": "⟨", "rangle": "⟩", "dagger": "†", "infty": "∞", "lambda": "λ",
         "gamma": "γ", "Gamma": "Γ", "delta": "δ", "Delta": "Δ", "epsilon": "ε", "theta": "θ", "Theta": "Θ",
         "Lambda": "Λ", "nu": "ν", "xi": "ξ", "Sigma": "Σ", "chi": "χ", "omega": "ω", "Omega": "Ω", "Pi": "Π",
         "varphi": "φ", "leq": "≤", "geq": "≥", "neq": "≠", "ll": "≪", "gg": "≫", "equiv": "≡", "cong": "≅",
         "propto": "∝", "mapsto": "↦", "oplus": "⊕", "circ": "°", "partial": "∂", "nabla": "∇", "sum": "∑",
         "prod": "∏", "int": "∫", "subset": "⊂", "subseteq": "⊆", "cap": "∩", "cup": "∪", "dots": "…", "ldots": "…",
         "cdots": "…", "left": "", "right": "", "quad": " ", "displaystyle": "", "in": "∈", "notin": "∉",
         "sqrt": "√", "vee": "∨", "wedge": "∧", "perp": "⊥", "bigoplus": "⊕", "bigotimes": "⊗", "ce": "", "vec": "", "hat": "",
         "bar": "", "tilde": "", "big": "", "mathbf": "", "mathfrak": "", "mathcal": "", "mathbb": "", "mathrm": ""}
TEX = re.compile(r"\\\(.*?\\\)")
# What must not stand outside TeX: mathematical symbols, Greek letters, raised and lowered digits, fractions, single-letter variables.
BARE = re.compile(r"[√∑∏∫∇⊗⊕≤≥≠≈∈∞∂†±×°ℏħΑ-ω²³¹⁰-₟⟨⟩‖^]|[<>]=|->|\$|\b\d/\d|(?<![\w’'.-])[b-gj-ln-rt-z](?!\.?[\w’'-])")
# The maths setting of quantumresearch.center.
MATHJAX = ('<script defer src="https://quantumresearch.center/assets/mathjax-config.js"></script>'
           '<script defer src="https://quantumresearch.center/assets/vendor/mathjax/tex-svg.js"></script>')


def esc(s):
    return html.escape(str(s if s is not None else ""), quote=True)


def plain(s):
    """Text form of a string with TeX in it, where HTML cannot go: \\(1/\\sqrt2\\) -> 1/√2. index.html has the same function."""
    def math(m):
        t = re.sub(r"(\\[A-Za-z]+)(?=\\)", r"\1 ", m[1])  # \in\mathcal H: a macro ends where the next begins
        t = re.sub(r"\\[td]?frac ?(\d)(\w)", r"\1/\2", t)
        t = re.sub(r"\\[td]?frac ?\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2", t)
        t = re.sub(r"\\sqrt ?\{?(\w+)\}?", r"√\1", t)
        t = re.sub(r"\\(?:ce|text|mathrm|mathbb|mathbf|mathcal|mathsf|operatorname) ?\{?([\w*]+)\}?", r"\1", t)
        t = re.sub(r"\\([A-Za-z]+) ?", lambda n: SIGNS.get(n[1], n[1]), t).replace("^*", "*")
        return re.sub(r"[\\{}_$]", "", re.sub(r"\\[,;]", " ", t))
    return re.sub(r"\\\((.*?)\\\)", math, str(s))


def bare_maths(data, place=""):
    """(where, the words around it) for each text with maths that MathJax would not set."""
    if isinstance(data, str):
        found = BARE.search(TEX.sub(lambda m: " " * len(m[0]), data))
        if found:
            yield place, data[max(0, found.start() - 25):found.end() + 25]
    elif isinstance(data, (dict, list)):
        for k, v in data.items() if isinstance(data, dict) else enumerate(data):
            if k not in ("url", "venue", "authors", "key", "id", "paper"):
                name = v.get("id") or v.get("key") or k if isinstance(v, dict) else k
                yield from bare_maths(v, f"{place}/{name}")


def mark(status, r=5):
    """Inline SVG status mark, matching the map's legend."""
    s, c = r, "var(--ink)"
    shapes = {
        "established": f'<circle r="{s}" style="fill:{c}"/>',
        "partial": f'<circle r="{s}" style="fill:var(--bg);stroke:{c}" stroke-width="1.4"/>'
                   f'<path d="M0,-{s} A{s},{s} 0 0 1 0,{s} Z" style="fill:{c}"/>',
        "conjectured": f'<circle r="{s}" style="fill:var(--bg);stroke:var(--accent)" stroke-width="1.6" stroke-dasharray="2 2"/>',
        "open": f'<circle r="{s}" style="fill:var(--bg);stroke:var(--accent)" stroke-width="2.2"/>',
        "contested": f'<path d="M0,-{s*1.2}L{s*1.2},0L0,{s*1.2}L-{s*1.2},0Z" '
                     f'style="fill:var(--bg);stroke:var(--accent)" stroke-width="1.6"/>',
        "claimed": f'<rect x="-{s*.8}" y="-{s*.8}" width="{s*1.6}" height="{s*1.6}" '
                   f'style="fill:var(--bg);stroke:var(--accent)" stroke-width="1.6"/>',
        "refuted": f'<path d="M-{s*.8},-{s*.8}L{s*.8},{s*.8}M{s*.8},-{s*.8}L-{s*.8},{s*.8}" '
                   f'style="stroke:{c};fill:none" stroke-width="1.8"/>',
    }
    w = 2 * r + 6
    return (f'<svg width="{w}" height="{w}" viewBox="{-r-3} {-r-3} {w} {w}" aria-hidden="true">'
            f'{shapes.get(status, "")}</svg>')


def status_pill(status):
    name = STATUS[status][0]
    return f'<span class="st st-{status}">{mark(status)} {name}</span>'


def cite(p):
    title = f"<i>{esc(p['title'])}</i>"
    if p.get("url"):
        title = f'<a href="{esc(p["url"])}" target="_blank" rel="noopener">{title}</a>'
    return f"{esc(p['authors'])} ({esc(p['year'])}). {title}. {esc(p['venue'])}"


# The center's logo, a link to its home page; the first item in the navigation of every page.
LOGO = ('<a class="site-logo" href="https://quantumresearch.center/">'
        '<svg class="logo-mark" viewBox="0 0 100 100" aria-hidden="true" focusable="false"><rect x="10" y="41" width="2.4" height="18" rx="1.2" opacity=".35"/><rect x="19.5" y="35" width="4" height="30" rx="2" opacity=".6"/><rect x="31" y="28" width="6.5" height="44" rx="3.25"/>'
        '<rect x="45" y="20" width="10" height="60" rx="5" class="logo-peak"/><rect x="62.5" y="28" width="6.5" height="44" rx="3.25"/><rect x="76.5" y="35" width="4" height="30" rx="2" opacity=".6"/><rect x="87.6" y="41" width="2.4" height="18" rx="1.2" opacity=".35"/></svg>'
        '<span class="logo-word"><span class="logo-name">Quantum</span> <span class="logo-sub">Research Center</span></span></a>')

FAVICON = '<link rel="icon" href="{root}assets/icon.svg" type="image/svg+xml">'
LOGO_CSS = '<link rel="stylesheet" href="{root}assets/logo.css">'

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Literata:opsz,wght@7..72,400;7..72,600&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="{css}">
""" + "\n".join((FAVICON, LOGO_CSS, MATHJAX)) + """
</head>
<body>
"""


def connect(claims, results):
    """Connected nodes of each node, in both directions, in the order of claims.json."""
    joined = {c["id"]: set() for c in claims}
    for c in claims:
        cited = set(c["papers"]).union(*(r["papers"] for r in results[c["id"]]["results"]))
        for o in claims:
            if o is not c and cited & set(o["papers"]):
                joined[c["id"]].add(o["id"])
                joined[o["id"]].add(c["id"])
    return {c["id"]: [o["id"] for o in claims if o["id"] in joined[c["id"]]] for c in claims}


def node_page(c, res, dirs, papers, by_id, related, questions):
    refs = list(c["papers"])

    def ref(keys):
        out = ""
        for k in keys:
            if k not in refs:
                refs.append(k)
            i = refs.index(k) + 1
            out += f'<sup><a href="#ref-{i}">[{i}]</a></sup>'
        return out

    cat = CATS[c["category"]]
    out = [HEAD.format(title=esc(plain(c["label"])) + " · Quantum foundations", css="../style.css", root="../../")]
    out.append('<nav class="crumbs wrap">' + LOGO +
               f'<a href="../../index.html?node={esc(c["id"])}">← Show on the map</a>'
               '<a href="../index.html">All problems</a>'
               f'<a href="index.html">{esc(cat)}</a></nav>')
    out.append('<header class="mast wrap">')
    out.append(f'<div class="eyebrow">{esc(cat)}</div>')
    out.append(f'<h1>{esc(c["label"])}</h1>')
    out.append(f'<p class="claim">{esc(c["title"])}{ref(c["papers"])}</p>')
    out.append(f'<div class="meta-row">{status_pill(c["status"])}'
               f'<span class="hint">{esc(STATUS[c["status"]][1])}</span></div>')
    toc = [("problem", "The problem"), ("known", "What is known"), ("limits", "What it does not say"),
           ("directions", "Research directions")]
    out.append('<nav class="toc" aria-label="On this page">' +
               "".join(f'<a href="#{k}">{v}</a>' for k, v in toc) + '</nav>')
    out.append('</header><main class="wrap page">')

    out.append('<section id="problem"><h2>The problem</h2>')
    out.append(f'<p class="lede">{esc(res["overview"])}</p>')
    q = c["question"]
    out.append(f'<p class="note"><span class="lbl">The question behind it</span> '
               f'{esc(questions[str(q)])} (<a href="../../questions.md">questions.md</a>, section {q})</p></section>')

    out.append('<section id="known"><h2>What is known</h2><ul class="res">')
    out += [f'<li>{esc(r["text"])}{ref(r["papers"])}</li>' for r in res["results"]]
    out.append('</ul></section>')

    out.append(f'<section id="limits"><h2>What it does not say</h2><p>{esc(c["limits"])}</p></section>')

    out.append('<section id="directions"><h2>Research directions</h2><ol class="dirs">')
    out += [f'<li><p>{esc(x)}</p></li>' for x in dirs]
    out.append('</ol></section>')

    if related:
        out.append('<section><h2>Connected problems</h2><ul class="rel">')
        for r in related:
            rc = by_id[r]
            out.append(f'<li><a href="../{page_path(rc)}">{mark(rc["status"], 4)}<span>{esc(rc["label"])}</span>'
                       f'<small>{esc(CATS[rc["category"]])}</small></a></li>')
        out.append('</ul></section>')

    if refs:
        out.append('<section><h2>Sources</h2><ol class="srcs">')
        out += [f'<li id="ref-{i}">{cite(papers[k])}</li>' for i, k in enumerate(refs, 1)]
        out.append('</ol></section>')

    out.append('</main><footer class="wrap">A status summarises what the cited literature proves or claims. It is not a '
               'verdict on interpretation.</footer>')
    out.append('</body>\n</html>\n')
    return "\n".join(out)


def node_list(lst, prefix):
    out = ['<ul class="list">']
    for c in lst:
        out.append(f'<li><a href="{prefix}{esc(c["id"])}.html">{mark(c["status"], 4)}'
                   f'<span><b>{esc(c["label"])}</b>{esc(c["title"])}</span></a></li>')
    out.append('</ul>')
    return out


def branch_page(cat, lst):
    name = CATS[cat]
    out = [HEAD.format(title=f"{esc(name)} · Quantum foundations", css="../style.css", root="../../")]
    out.append('<nav class="crumbs wrap">' + LOGO + '<a href="../../index.html">← Back to the map</a>'
               '<a href="../index.html">All problems</a></nav>')
    out.append(f'<header class="mast wrap"><div class="eyebrow">Branch</div><h1>{esc(name)}</h1>'
               f'<div class="meta-row"><span class="hint">{len(lst)} problems</span></div></header>')
    out.append('<main class="wrap page"><section>')
    out += node_list(lst, "")
    out.append('</section></main></body>\n</html>\n')
    return "\n".join(out)


def index_page(claims):
    out = [HEAD.format(title="Problems · Quantum foundations", css="style.css", root="../")]
    out.append('<nav class="crumbs wrap">' + LOGO + '<a href="../index.html">← Back to the map</a></nav>')
    out.append('<header class="mast wrap"><div class="eyebrow">Frontier map · Mathematical foundations of quantum information</div>'
               '<h1>Problems</h1><p class="claim">One page per node on the map: the problem, what is known, '
               'what it does not say, and research directions to take next.</p>'
               f'<div class="meta-row"><span class="hint">{len(claims)} pages in {len(CATS)} branches</span></div></header>')
    out.append('<main class="wrap page">')
    for k, name in CATS.items():
        lst = [c for c in claims if c["category"] == k]
        if not lst:
            continue
        out.append(f'<section><h2><a href="{FOLDERS[k]}/index.html">{esc(name)}</a> '
                   f'<span class="hint">{len(lst)}</span></h2>')
        out += node_list(lst, f"{FOLDERS[k]}/")
        out.append('</section>')
    out.append('</main></body>\n</html>\n')
    return "\n".join(out)


CSS = """:root{
  --bg:#f5f6f8; --panel:#ffffff; --ink:#191b24; --muted:#5d6273; --line:#d9dce4;
  --accent:#4338ca; --accent-soft:#e7e6fb;
  --f-display:"Literata", Georgia, "Times New Roman", serif;
  --f-body:"Inter", system-ui, -apple-system, "Segoe UI", sans-serif;
  --f-mono:"JetBrains Mono", ui-monospace, "SFMono-Regular", Menlo, monospace;
}
@media (prefers-color-scheme: dark){:root{
  --bg:#12131a; --panel:#1a1c25; --ink:#e7e8ef; --muted:#9aa0b3; --line:#2c2f3c;
  --accent:#a5a0ff; --accent-soft:#2a2850; color-scheme:dark}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--f-body);font-size:15px;line-height:1.6}
a{color:var(--accent)}
a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.wrap{max-width:860px;margin:0 auto;padding-inline:max(18px,env(safe-area-inset-left,0px))}
.crumbs{display:flex;gap:18px;padding-top:18px;font-size:13px}
.crumbs a{text-decoration:none}
header.mast{padding-block:18px 20px;border-bottom:1px solid var(--line)}
.eyebrow{font-family:var(--f-mono);font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
h1{font-family:var(--f-display);font-weight:600;font-size:clamp(26px,4vw,36px);margin:4px 0 6px;line-height:1.2;text-wrap:balance;letter-spacing:-.01em}
.claim{color:var(--muted);margin:0;max-width:68ch;font-size:16px}
.meta-row{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;margin-top:12px}
.hint{font-size:13px;color:var(--muted)}
.st{display:inline-flex;align-items:center;gap:6px;font-family:var(--f-mono);font-size:11px;text-transform:uppercase;letter-spacing:.08em;border:1px solid var(--line);background:var(--panel);border-radius:999px;padding:2px 10px 2px 6px}
.page section{padding-block:22px;border-bottom:1px solid var(--line)}
.page h2{font-family:var(--f-display);font-weight:600;font-size:20px;margin:0 0 10px}
.lede{font-size:16px;margin:0;max-width:70ch}
.rel{list-style:none;margin:0;padding:0;display:grid;gap:6px}
.srcs{margin:0;padding-left:24px;display:grid;gap:6px}
.res{list-style:none;margin:0;padding:0}
.res li{padding-block:10px;border-top:1px solid var(--line);max-width:72ch}
.res li:first-child{border-top:0;padding-top:0}
sup{line-height:0}
sup a{text-decoration:none;font-size:11px;padding-left:1px}
.rel a{display:inline-grid;grid-template-columns:14px auto auto;gap:8px;align-items:center;text-decoration:none;color:var(--ink)}
.rel a:hover span{color:var(--accent)}
.srcs li{font-size:14px}
footer{padding-block:20px 36px;color:var(--muted);font-size:12px}
.toc{display:flex;flex-wrap:wrap;gap:4px 16px;margin-top:14px;font-size:13px}
.toc a{text-decoration:none}
.page section p{max-width:72ch}
.page h2 a{color:inherit;text-decoration:none}
.page h2 a:hover{color:var(--accent)}
.note{border-left:2px solid var(--accent);padding-left:12px;margin:16px 0 0}
.lbl{display:block;font-family:var(--f-mono);font-size:11px;text-transform:uppercase;letter-spacing:.1em;color:var(--muted)}
.dirs{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:12px;counter-reset:d}
.dirs li{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:12px 16px 12px 48px;position:relative;counter-increment:d}
.dirs li::before{content:counter(d);position:absolute;left:16px;top:12px;font-family:var(--f-mono);font-size:13px;color:var(--accent)}
.dirs p{margin:4px 0}
.rel small{color:var(--muted);font-size:12px;margin-left:6px}
.list{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.list a{display:grid;grid-template-columns:14px 1fr;gap:10px;align-items:start;text-decoration:none;color:var(--ink);font-size:14px;line-height:1.45}
.list a svg{margin-top:3px}
.list b{display:block;font-weight:600}
.list a span{color:var(--muted)}
.list a b{color:var(--ink)}
.list a:hover b{color:var(--accent)}
/* A formula wider than a narrow screen scrolls in its own line (the class is set by the site's MathJax configuration) */
.wide-inline{display:inline-block;max-width:100%;overflow-x:auto;overflow-y:hidden}
"""


def refresh_map(d, joined):
    """Rewrite the line of index.html that holds the map's data."""
    data = {"questions": d["questions"], "papers": d["papers"],
            "claims": [{**c, "related": joined[c["id"]]} for c in d["claims"]]}
    line = "const DATA = " + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";"
    page = ROOT / "index.html"
    text, n = re.subn(r"^const DATA = .*$", lambda m: line, page.read_text(), flags=re.M)
    if n != 1:
        raise SystemExit("could not find the data line in index.html")
    page.write_text(text)


def check(d, results, dirs):
    """Stop before anything is written if the three files do not fit together."""
    ids = [c["id"] for c in d["claims"]]
    keys = {p["key"] for p in d["papers"]}
    bad = [f"repeated id: {i}" for i in sorted({i for i in ids if ids.count(i) > 1})]
    for c in d["claims"]:
        i = c["id"]
        if c["category"] not in FOLDERS or c["status"] not in STATUS or str(c["question"]) not in d["questions"]:
            bad.append(f"{i}: unknown category, status or question")
        if i not in results or i not in dirs:
            bad.append(f"{i}: missing from results.json or directions.json")
            continue
        cited = set(c["papers"]).union(*(r["papers"] for r in results[i]["results"]))
        bad += [f"{i}: unknown source {k}" for k in sorted(cited - keys)]
    bad += [f"{i}: not in claims.json" for i in sorted((set(results) | set(dirs)) - set(ids))]
    bad += [f"{name}{where}: maths outside \\( \\): {text!r}" for name, data in (("claims", d), ("results", results), ("directions", dirs)) for where, text in bare_maths(data)]
    if bad:
        raise SystemExit("\n".join(bad))


def main():
    d, results, dirs = (json.loads((ROOT / f).read_text()) for f in ("claims.json", "results.json", "directions.json"))
    check(d, results, dirs)
    papers = {p["key"]: p for p in d["papers"]}
    by_id = {c["id"]: c for c in d["claims"]}
    joined = connect(d["claims"], results)

    # Rebuild problems/ from scratch so renamed or removed nodes leave no stale pages.
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    (OUT / "style.css").write_text(CSS)
    for cat, folder in FOLDERS.items():
        lst = [c for c in d["claims"] if c["category"] == cat]
        (OUT / folder).mkdir()
        (OUT / folder / "index.html").write_text(branch_page(cat, lst))
        for c in lst:
            i = c["id"]
            (OUT / page_path(c)).write_text(node_page(c, results[i], dirs[i], papers, by_id, joined[i], d["questions"]))
    (OUT / "index.html").write_text(index_page(d["claims"]))
    refresh_map(d, joined)
    print(f"wrote {len(d['claims'])} pages in {len(FOLDERS)} folders and refreshed the map; "
          f"{sum(map(len, joined.values())) // 2} connections")


if __name__ == "__main__":
    main()
