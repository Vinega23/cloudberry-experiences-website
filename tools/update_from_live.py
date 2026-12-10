"""Refresh this backup from the published Webflow site.

Usage (from the repository root):
    python tools/update_from_live.py

Downloads the published pages, extracts the custom code blocks into
site/ and pages/, and saves a full HTML snapshot in published-snapshot/.
Then review the changes with `git diff` and commit.
"""
import os
import urllib.request

SITE = "https://cloudberry-experiences.webflow.io"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Start markers of each custom code block. If a block's first line is
# changed in Webflow, update its marker here.
SITE_HEAD = "<style>\n  .swiper {"
SITE_FOOT = "<!-- Swiper JS -->"
PAGES = {
    # page folder: (path, head start marker, footer start marker)
    "home": ("/", "<script>\n/* cb-js flag", "<script>\n/* hero load reveal"),
    "experiences": (
        "/experiences",
        "<script>document.documentElement.classList.add('cb-js');</script>",
        "<script>\n/* ------------------------------------------------------------------\n   DIRECT BOOKING",
    ),
}


def fetch(path):
    req = urllib.request.Request(SITE + path, headers={"User-Agent": "cloudberry-backup"})
    with urllib.request.urlopen(req) as r:
        return r.read().decode("utf-8")


def block(text, start, end):
    i = text.index(start)
    j = text.index(end, i)
    return text[i:j].rstrip("\n") + "\n"


def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("updated", rel)


def main():
    site_written = False
    for name, (path, head_mark, foot_mark) in PAGES.items():
        html = fetch(path)
        if not site_written:
            write("site/head.html", block(html, SITE_HEAD, head_mark))
            write("site/footer.html", block(html, SITE_FOOT, foot_mark))
            site_written = True
        write(f"pages/{name}/head.html", block(html, head_mark, "</head>"))
        write(f"pages/{name}/footer.html", block(html, foot_mark, "</body>"))
        snap = "index.html" if path == "/" else path.strip("/") + ".html"
        write(f"published-snapshot/{snap}", html)


if __name__ == "__main__":
    main()
