"""Build one PDF from the 01_en episode files: python3 tools/build_pdf_en.py"""
import html, pathlib, re, subprocess, tempfile, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
ROOT = pathlib.Path(__file__).resolve().parent.parent
import build_pdf as b  # reuse CSS and helpers

CSS = b.CSS + ".layer{font-size:8.5pt;color:#8a6d3b;letter-spacing:.15em;margin:4mm 0 2mm;border-top:1px solid #e5dcc8;padding-top:1.5mm}"

def render(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    out, title, kicker, info, notes, section = [], "", "", [], {}, None
    for i, l in enumerate(lines):
        m = re.match(r'^(\d{3})\. ([A-Z]+): (.*)$', l)
        if l.startswith("# "): kicker = l[2:]
        elif l.startswith("## ") and not title: title = l[3:]
        elif l.startswith("## "): section = l[3:]; notes[section] = []
        elif l.startswith("> - "): info.append(l[4:])
        elif l.startswith("#### 층"):
            out.append(f'<div class="layer">{html.escape(l[5:].split(" — ")[0])}</div>')
        elif m:
            ko = re.sub(r"^[^:]{1,25}:\s*", "", lines[i+1].strip())
            out.append(f'<div class="turn"><div class="num">{m.group(1)}</div><div><div class="en"><b>{m.group(2)}</b>{b.inline(m.group(3))}</div><div class="ko">{b.inline(ko)}</div></div></div>')
        elif section and l.startswith("- "): notes[section].append(f"<li>{b.inline(l[2:])}</li>")
        elif section and l.startswith("**"): notes[section].append(f"</ul><p><b>{b.inline(l.strip('*'))}</b></p><ul class='notes'>")
        elif section and l.startswith("---"): pass
    info_html = "".join(f"<div>{b.inline(x)}</div>" for x in info)
    nt = "".join(f"<h3>{html.escape(s)}</h3><ul class='notes'>{''.join(v)}</ul>" for s, v in notes.items())
    return title, f'<section class="ep"><div class="ep-head"><div class="kicker">{html.escape(kicker)}</div><h2>{html.escape(title)}</h2></div><div class="info">{info_html}</div>{"".join(out)}{nt}</section>'

eps = [render(p) for p in sorted((ROOT/"en").glob(__import__("os").environ.get("EN_GLOB","*/*화_*.md")), key=lambda p: (p.parent.name, b.ep_key(p)))]
toc = "".join(f"<li>{html.escape(t)}</li>" for t, _ in eps)
doc = f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="cover"><div class="series">영어 바이블 + 화별 설계표</div><h1>01_en</h1><div class="sub">{__import__("os").environ.get("EN_SUB","1부–5부 1화 시범본")} · American English</div><div class="meta">각 화 150턴 · 층별 기초·중간·고급·도전</div></div><div class="toc"><h2>목차</h2><ol>{toc}</ol></div>{"".join(h for _, h in eps)}</body></html>'
tmp = pathlib.Path(tempfile.mkdtemp()) / "en.html"; tmp.write_text(doc, encoding="utf-8")
out = ROOT/"pdf"/__import__("os").environ.get("EN_OUT","01_en_1-01_to_5-01.pdf")
subprocess.run(["node", str(ROOT/"tools"/"render_pdf_en.js"), str(tmp), str(out)], check=True)
print(out)
