"""Build one PDF per talk-show season: python3 tools/build_talkshow_pdf.py"""
import pathlib, re, subprocess, tempfile
from build_pdf import CSS, ROOT, OUT, inline, ep_key

SEASONS = [
    ("시즌1_Second_Act", 1, "Second Act", "인생 2막 · 진행자 Grace Miller · 난이도 B1–B2"),
    ("시즌2_I_Was_There", 2, "I Was There", "그날 거기 있었습니다 · 진행자 Daniel Brooks · 난이도 B2–C1"),
]
EXTRA_CSS = """
body { word-break: keep-all; }
table { border-collapse: collapse; width: 100%; font-size: 9pt; margin-bottom: 3mm; }
th, td { border: 1px solid #ddd; padding: 1.2mm 2mm; text-align: left; }
th { background: #f6f3ec; }
tr { page-break-inside: avoid; }
h4 { font-size: 10.5pt; margin: 4mm 0 1.5mm; page-break-after: avoid; }
"""


def render(path):
    lines = path.read_text(encoding="utf-8").split("\n")
    out, rows, items = [], [], []
    kicker = title = ""
    info, in_info = [], True

    def flush():
        if rows:
            cells = [[inline(c.strip()) for c in r.strip("|").split("|")] for r in rows
                     if not re.match(r"^\|[-| :]+\|$", r)]
            head, *body = cells
            out.append("<table><tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>" +
                       "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in body) +
                       "</table>")
            rows.clear()
        if items:
            out.append('<ul class="notes">' + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
            items.clear()

    i = 0
    while i < len(lines):
        l = lines[i]
        m = re.match(r"^(\d{3})\. ([A-Z][A-Z .'-]*): (.*)$", l)
        if not l.startswith("|") and rows or not l.startswith("- ") and items:
            flush()
        if l.startswith("# "):
            kicker = l[2:]
        elif l.startswith("## ") and not title:
            title = l[3:]
        elif l.startswith("## "):
            in_info = False
            out.append(f"<h3>{inline(l[3:])}</h3>")
        elif l.startswith("### "):
            out.append(f"<h4>{inline(l[4:])}</h4>")
        elif l.startswith("> - ") and in_info:
            info.append(l[4:])
        elif m:
            ko = re.sub(r"^[^:]{1,25}:\s*", "", lines[i + 1].strip())
            out.append(f'<div class="turn"><div class="num">{m[1]}</div><div>'
                       f'<div class="en"><b>{inline(m[2])}</b>{inline(m[3])}</div>'
                       f'<div class="ko">{inline(ko)}</div></div></div>')
            i += 1
        elif l.startswith("|"):
            rows.append(l)
        elif l.startswith("- "):
            items.append(l[2:])
        elif l.strip() and not l.startswith((">", "---")):
            out.append(f"<p>{inline(l)}</p>")
        i += 1
    flush()
    head = (f'<section class="ep"><div class="ep-head"><div class="kicker">{inline(kicker)}</div>'
            f'<h2>{inline(title)}</h2></div><div class="info">' +
            "".join(f"<div>{inline(x)}</div>" for x in info) + "</div>")
    return title, head + "\n".join(out) + "</section>"


def main():
    OUT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for folder, n, name, sub in SEASONS:
            files = sorted((ROOT / "토크쇼" / folder).glob("*화_*.md"), key=ep_key)
            toc, eps = [], []
            for f in files:
                title, body = render(f)
                toc.append(f"<li><span>{ep_key(f)}화</span>{inline(title)}</li>")
                eps.append(body)
            src = pathlib.Path(tmp) / f"s{n}.html"
            src.write_text(f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>{CSS}{EXTRA_CSS}</style></head><body>
<div class="cover"><div class="series">영어 토크쇼 대화극 · 시즌 {n}</div><h1>{name}</h1><div class="sub">{sub}</div>
<div class="meta">{len(files)}화 · 화당 100턴 · 영한 대역</div></div>
<div class="toc"><h2>차례</h2><ol>{''.join(toc)}</ol></div>
{''.join(eps)}</body></html>""", encoding="utf-8")
            dst = OUT / f"TalkShow_시즌{n}_{name.replace(' ', '_')}.pdf"
            subprocess.run(["node", str(ROOT / "tools" / "render_pdf.js"), str(src), str(dst), name], check=True)
            print(dst)


if __name__ == "__main__":
    main()
