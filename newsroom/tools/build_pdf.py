"""Build newsroom/pdf/Newsroom_S<n>.pdf: python3 newsroom/tools/build_pdf.py [season|all]"""
import html, pathlib, re, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
CSS = """
@page { size: A4; margin: 18mm 17mm 20mm 17mm; }
body { font-family: 'NanumBarunGothic','NanumGothic',sans-serif; font-size: 10pt; line-height: 1.45; color: #1d1d1f; }
.cover { height: 250mm; display: flex; flex-direction: column; justify-content: center; text-align: center; page-break-after: always; }
.cover h1 { font-size: 28pt; margin: 6mm 0; color: #1f3a5f; }
section { page-break-before: always; }
h2 { font-size: 19pt; color: #1f3a5f; margin: 0 0 3mm; }
h3 { font-size: 11.5pt; border-bottom: 1px solid #ccd; margin: 6mm 0 2mm; page-break-after: avoid; }
.info { background: #eef2f8; border-left: 3px solid #1f3a5f; padding: 3mm 4mm; font-size: 8.8pt; }
.turn { display: grid; grid-template-columns: 9mm 1fr; column-gap: 2mm; margin-bottom: 2.2mm; page-break-inside: avoid; }
.num { color: #aaa; font-size: 8pt; }
.en { font-size: 10.6pt; } .en b { color: #1f3a5f; font-size: 8.6pt; margin-right: 1.2mm; }
.ko { color: #666; font-size: 9pt; }
.stage { color: #888; font-size: 8.8pt; margin: 1mm 0 2.5mm 11mm; }
ul { font-size: 9pt; padding-left: 4.5mm; }
"""
e = lambda s: html.escape(s, quote=False)


def episode(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    meta, expr, body = {}, [], []
    for i, l in enumerate(lines):
        turn = re.match(r"^(\d{3})\. ([A-Z][A-Z .'-]*): (.*)", l)
        tag = re.match(r"^@(\w+) ?(.*)", l)
        if tag:
            meta[tag[1]] = tag[2]
        elif l.startswith("- ["):
            expr.append(f"<li>{e(l[2:])}</li>")
        elif l.startswith("## "):
            body.append(f"<h3>{e(l[3:])}</h3>")
        elif l.startswith(">"):
            body.append(f'<div class="stage">{e(l.lstrip("> "))}</div>')
        elif turn:
            body.append(f'<div class="turn"><div class="num">{turn[1]}</div><div><div class="en"><b>{e(turn[2])}</b>'
                        f'{e(turn[3])}</div><div class="ko">{e(lines[i + 1].strip())}</div></div></div>')
    title = f"{meta['ep']}화 · {meta['title']}"
    info = "".join(f"<div><b>{k}</b> {e(meta[t])}</div>" for t, k in
                   (("place", "장소"), ("skill", "말하기 기술"), ("daily", "일상 장면"), ("level", "수준"), ("summary", "줄거리")))
    return title, (f'<section><h2>{e(title)}</h2><div class="info">{info}</div><h3>핵심 표현</h3>'
                   f'<ul>{"".join(expr)}</ul>{"".join(body)}</section>')


season = sys.argv[1] if len(sys.argv) > 1 else "1"
seasons = [str(n) for n in range(1, 7)] if season == "all" else [season]
toc, body, count = [], [], 0
for n in seasons:
    eps = [episode(p) for p in sorted((ROOT / f"S{n}").glob("ep*.md"))]
    count += len(eps)
    toc.append(f"<h3>시즌 {n}</h3>" + "".join(f"<p>{e(t)}</p>" for t, _ in eps))
    body += [b for _, b in eps]
label = "전체 시즌 1–6" if season == "all" else f"시즌 {season}"
doc = (f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><div class="cover">'
       f'<h1>The Newsroom at Lantern Radio</h1><div>랜턴 라디오 뉴스룸 · {label} · {count}화 · 영한 대역</div></div>'
       f'<section><h2>차례</h2>{"".join(toc)}</section>{"".join(body)}')
out = ROOT / "pdf" / ("Newsroom_S1-S6.pdf" if season == "all" else f"Newsroom_S{season}.pdf")
out.parent.mkdir(exist_ok=True)
js = """const {chromium}=require('playwright');(async()=>{const [s,d]=process.argv.slice(1);const b=await chromium.launch();
const p=await b.newPage();await p.goto('file://'+s);await p.pdf({path:d,preferCSSPageSize:true,displayHeaderFooter:true,
headerTemplate:'<span></span>',footerTemplate:'<div style="width:100%;text-align:center;font-size:8px;color:#999"><span class="pageNumber"></span></div>'});
await b.close();})();"""
with tempfile.TemporaryDirectory() as tmp:
    src = pathlib.Path(tmp) / "s.html"
    src.write_text(doc, encoding="utf-8")
    subprocess.run(["node", "-e", js, str(src), str(out)], check=True)
print(out)
