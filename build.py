"""Build the Vhargh'zu site (docs/) and assemble the Claude Code skill (skill/vharghzu/)
from the markdown in content/. Run:  python build.py

Needs: python-markdown (pip install markdown). The downloadable PDF also needs Edge;
if Edge is missing the site still builds and the PDF step is skipped with a warning.
"""
import pathlib, shutil, datetime, subprocess, tempfile, sys
import markdown

ROOT = pathlib.Path(__file__).resolve().parent
CONTENT = ROOT / "content"
DOCS = ROOT / "docs"
SKILL = ROOT / "skill" / "vharghzu"

# md file -> (output html, nav label)
PAGES = [
    ("overview.md",  "index.html",     "Home"),
    ("PRIMER.md",    "primer.html",    "Learn"),
    ("LEXICON.md",   "lexicon.html",   "Lexicon"),
    ("GLOSSARY.md",  "glossary.html",  "Glossary"),
    ("READALONG.md", "readalong.html", "Read-along"),
]

CSS = """
:root{
  --ink:#2a2622; --soft:#5a4a2a; --line:#d8d2c4; --accent:#b9a77c;
  --bg:#faf8f3; --panel:#f0eee8; --max:860px;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:Georgia,'Iowan Old Style',serif;font-size:18px;line-height:1.6;}
a{color:#7a6a3c;text-decoration:none}
a:hover{text-decoration:underline}
nav.top{position:sticky;top:0;z-index:10;background:rgba(250,248,243,.95);
  backdrop-filter:blur(6px);border-bottom:1px solid var(--line);}
nav.top .wrap{max-width:var(--max);margin:0 auto;padding:.6rem 1.1rem;
  display:flex;gap:.3rem 1.1rem;flex-wrap:wrap;align-items:baseline;
  font-family:'Segoe UI',system-ui,sans-serif;font-size:.95rem}
nav.top .brand{font-weight:700;letter-spacing:.02em;margin-right:.4rem}
nav.top a{color:var(--soft)}
nav.top a.active{color:var(--ink);border-bottom:2px solid var(--accent)}
nav.top .gh{margin-left:auto}
main{max-width:var(--max);margin:0 auto;padding:2.2rem 1.2rem 5rem}
h1{font-size:2.4rem;line-height:1.1;margin:.2em 0 .5em}
h2{font-size:1.5rem;margin:2.2rem 0 .7rem;padding-bottom:.25rem;border-bottom:1px solid var(--line)}
h3{font-size:1.2rem;margin:1.6rem 0 .4rem}
h2 a.headerlink,h3 a.headerlink{opacity:0;margin-left:.35rem;font-size:.8em;text-decoration:none}
h2:hover a.headerlink,h3:hover a.headerlink{opacity:.5}
hr{border:none;border-top:1px solid var(--line);margin:2.4rem 0}
em{color:var(--soft)}
code{background:var(--panel);padding:.08em .35em;border-radius:4px;font-size:.9em}
table{border-collapse:collapse;width:100%;margin:1rem 0 1.6rem;font-size:.92rem}
th,td{border:1px solid var(--line);padding:.42rem .6rem;text-align:left;vertical-align:top}
th{background:var(--panel);font-family:'Segoe UI',system-ui,sans-serif;font-size:.85rem;letter-spacing:.02em}
tr:nth-child(even) td{background:rgba(240,238,232,.4)}
blockquote{margin:1.1rem 0;padding:.6rem 0 .6rem 1.1rem;border-left:3px solid var(--accent);
  color:var(--soft)}
blockquote em{color:var(--ink)}
blockquote + blockquote{margin-top:-.4rem;color:var(--ink)}
.hero{font-size:1.15rem;color:var(--soft)}
footer{max-width:var(--max);margin:0 auto;padding:2rem 1.2rem 3rem;border-top:1px solid var(--line);
  color:var(--soft);font-size:.88rem;font-family:'Segoe UI',system-ui,sans-serif}
@media (max-width:600px){body{font-size:16px}h1{font-size:1.9rem}}
@media (prefers-color-scheme:dark){
  :root{--ink:#e8e2d6;--soft:#b9ab8c;--line:#3a352c;--accent:#b9a77c;
    --bg:#1c1a16;--panel:#262219}
  a{color:#cbb988}
  nav.top{background:rgba(28,26,22,.95)}
}
"""

def nav(active):
    links = [f'<a href="{out}"{" class=\"active\"" if out==active else ""}>{label}</a>'
             for _, out, label in PAGES]
    links.append('<a class="gh" href="https://github.com/g3rtg3rt/vharghzu">GitHub &#x2197;</a>')
    return ('<nav class="top"><div class="wrap">'
            '<span class="brand">Vhargh&#39;zu</span>' + "".join(links) + '</div></nav>')

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="Vhargh'zu, a poetic constructed language for the inner world.">
<link rel="stylesheet" href="style.css">
</head>
<body>
{nav}
<main>
{body}
</main>
<footer>
Vhargh&#39;zu &mdash; the voice of what is kept inside. A poetic language by Gert Nelen.
&middot; <a href="https://github.com/g3rtg3rt/vharghzu">Source &amp; Claude Code skill</a>
</footer>
</body>
</html>
"""

def build_site():
    DOCS.mkdir(parents=True, exist_ok=True)
    (DOCS / "style.css").write_text(CSS, encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    md = markdown.Markdown(extensions=["tables","sane_lists","nl2br","toc","attr_list"])
    for src, out, label in PAGES:
        md.reset()
        text = (CONTENT / src).read_text(encoding="utf-8")
        title = "Vhargh'zu" if out == "index.html" else f"{label} &mdash; Vhargh'zu"
        html = TEMPLATE.format(title=title, nav=nav(out), body=md.convert(text))
        (DOCS / out).write_text(html, encoding="utf-8")
        print("  wrote docs/" + out)

SKILL_FILES = ["LEXICON.md","PRIMER.md","GLOSSARY.md","READALONG.md","check_lexicon.py"]
def build_skill():
    SKILL.mkdir(parents=True, exist_ok=True)
    for f in SKILL_FILES:
        shutil.copy2(CONTENT / f, SKILL / f)
        print("  skill/vharghzu/" + f)
    # SKILL.md is authored in content/SKILL.md
    shutil.copy2(CONTENT / "SKILL.md", SKILL / "SKILL.md")
    print("  skill/vharghzu/SKILL.md")

def build_pdf():
    edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    if not pathlib.Path(edge).exists():
        print("  (Edge not found; skipping PDF)"); return
    src = (CONTENT / "LEXICON.md").read_text(encoding="utf-8")
    pcss = ("@page{size:A4;margin:18mm 16mm}"
            "body{font-family:Georgia,serif;font-size:10.5pt;line-height:1.45;color:#222}"
            "h1{font-size:23pt}h2{font-size:15pt;border-bottom:1px solid #bbb;padding-bottom:1mm}"
            "table{border-collapse:collapse;width:100%;font-size:9.5pt}"
            "th,td{border:1px solid #ccc;padding:1.2mm 2mm;text-align:left;vertical-align:top}"
            "th{background:#f0eee8}tr{break-inside:avoid}"
            "blockquote{margin:3mm 0 4mm 4mm;padding-left:4mm;border-left:2px solid #b9a77c}")
    m = markdown.Markdown(extensions=["tables","nl2br","sane_lists"])
    html = f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><style>{pcss}</style></head><body>{m.convert(src)}</body></html>"
    out = DOCS / "assets" / "Vharghzu-LEXICON.pdf"
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        page = pathlib.Path(tmp) / "lex.html"; page.write_text(html, encoding="utf-8")
        subprocess.run([edge,"--headless","--disable-gpu","--no-pdf-header-footer",
            f"--user-data-dir={tmp}\\p", f"--print-to-pdf={out}", page.as_uri()],
            check=True, timeout=120, capture_output=True)
    ok = out.exists() and out.read_bytes()[:5] == b"%PDF-"
    print(f"  docs/assets/Vharghzu-LEXICON.pdf  {'ok' if ok else 'FAILED'}  {out.stat().st_size if out.exists() else 0} bytes")

if __name__ == "__main__":
    print("site:");  build_site()
    print("skill:"); build_skill()
    print("pdf:");   build_pdf()
    print("done.")
