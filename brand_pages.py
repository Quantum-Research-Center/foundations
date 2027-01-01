"""Apply the center's branding after Pages collects the studies and redirects."""
import re
import sys
from pathlib import Path

from build_problems import FAVICON, LOGO, LOGO_CSS

BAR = ('<link rel="stylesheet" href="/assets/project-bar.css">'
       '<script src="/assets/project-bar.js" data-project="Quantum foundations"></script>')


def brand_page(page, site, *, add_bar=True):
    root = "../" * len(page.parent.relative_to(site).parts)
    original = text = page.read_text(encoding="utf-8")
    head = []
    for template in (FAVICON, LOGO_CSS):
        tag = template.format(root=root)
        if tag not in text:
            head.append(tag)
    # Redirects keep the local logo without loading the full site navigation.
    if add_bar and not re.search(r'http-equiv=["\']?refresh', text, re.I) and BAR not in text:
        head.append(BAR)
    if head:
        if "</head>" not in text:
            raise ValueError(f"Missing </head> in {page}")
        text = text.replace("</head>", "\n".join(head) + "\n</head>", 1)

    if 'class="site-logo"' not in text:
        crumbs = '<nav class="crumbs wrap">'
        if crumbs in text:
            text = text.replace(crumbs, crumbs + LOGO, 1)
        else:
            text, count = re.subn(r"<body\b[^>]*>", lambda m: m[0] + crumbs + LOGO + "</nav>", text, count=1)
            if not count:
                raise ValueError(f"Missing body in {page}")
    if text != original:
        page.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    site = Path(sys.argv[1])
    for page in site.rglob("*.html"):
        brand_page(page, site)
