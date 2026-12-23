"""Build PDFs for THE QUIET LEDGER: one per part plus a combined full-series PDF.

Usage: python3 tools/build_ql_pdf.py [1-5]   (season, default 1)
Output: The_Quiet_Ledger/pdf/ (season 1) or The_Quiet_Ledger/pdf/시즌N/.
Reuses the episode renderer from build_pdf.py.
"""
import pathlib, subprocess, sys, tempfile
from build_pdf import CSS, ep_key, inline, render_episode

ROOT = pathlib.Path(__file__).resolve().parent.parent
SERIES = ROOT / "The_Quiet_Ledger"
SEASONS = {
    1: dict(scripts=SERIES / "대본", out=SERIES / "pdf", label="THE QUIET LEDGER",
            parts={1: "Dark Money (검은돈)", 2: "The Old Firm (옛 회사)",
                   3: "Southie (사우디)", 4: "The Quiet Ledger (조용한 장부)"},
            meta="워싱턴 D.C. 첩보 스릴러 영어 대화문"),
    2: dict(scripts=SERIES / "시즌2_Green_Badge" / "대본", out=SERIES / "pdf" / "시즌2",
            label="THE QUIET LEDGER S2: GREEN BADGE",
            parts={1: "Green Badge (녹색 배지)", 2: "Polygraph (거짓말 탐지기)",
                   3: "Vienna (빈)", 4: "Balance (대차)"},
            meta="CIA 첩보 스릴러 영어 대화문"),
    3: dict(scripts=SERIES / "시즌3_Remote" / "대본", out=SERIES / "pdf" / "시즌3",
            label="THE QUIET LEDGER S3: REMOTE",
            parts={1: "Laptop Farm (노트북 농장)", 2: "Free Zone (자유구역)",
                   3: "E-Resident (전자 영주권)", 4: "Customer 0001 (고객 0001)"},
            meta="원격 침투 첩보 스릴러 영어 대화문"),
    4: dict(scripts=SERIES / "시즌4_Both_Sides" / "대본", out=SERIES / "pdf" / "시즌4",
            label="THE QUIET LEDGER S4: BOTH SIDES OF THE STREET",
            parts={1: "Both Sides (양쪽)", 2: "Straw Men (허수아비)",
                   3: "Innsbruck (인스브루크)", 4: "Passbook (통장)"},
            meta="정치 자금 첩보 스릴러 영어 대화문"),
    5: dict(scripts=SERIES / "시즌5_The_Original" / "대본", out=SERIES / "pdf" / "시즌5",
            label="THE QUIET LEDGER S5: THE ORIGINAL",
            parts={1: "The Fingerprint (지문)", 2: "The Cup (종이컵)",
                   3: "The Glacier (빙하)", 4: "The Original (원본)"},
            meta="헌정 위기 첩보 스릴러 영어 대화문"),
}
SEASON = int(sys.argv[1]) if len(sys.argv) > 1 else 1
CFG = SEASONS[SEASON]
SCRIPTS, OUT, LABEL, PARTS = CFG["scripts"], CFG["out"], CFG["label"], CFG["parts"]
CSS_QL = CSS.replace("#8a6d3b", "#2f4f4f")


def part_html(n):
    files = sorted((SCRIPTS / f"{n}부").glob("*화_*.md"), key=ep_key)
    toc, eps, turns = [], [], 0
    for f in files:
        title, h = render_episode(f)
        turns += h.count('class="turn"')
        toc.append(f"<li><span>{ep_key(f)}화</span>{inline(title)}</li>")
        eps.append(h)
    cover = (f'<div class="cover"><div class="series">{LABEL}</div><h1>{n}부</h1>'
             f'<div class="sub">{PARTS[n]}</div><div class="meta">{CFG["meta"]} · '
             f'{len(files)}화 · {turns:,}턴 · 영한 대역</div></div>')
    return cover + f'<div class="toc"><h2>차례</h2><ol>{"".join(toc)}</ol></div>' + "".join(eps)


def write(tmp, name, body, dst):
    src = pathlib.Path(tmp) / name
    src.write_text(f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>{CSS_QL}</style>'
                   f'</head><body>{body}</body></html>', encoding="utf-8")
    subprocess.run(["node", str(ROOT / "tools" / "render_pdf.js"), str(src), str(dst), LABEL], check=True)
    print(dst)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    stem = "THE_QUIET_LEDGER" if SEASON == 1 else f"THE_QUIET_LEDGER_S{SEASON}"
    with tempfile.TemporaryDirectory() as tmp:
        bodies = {n: part_html(n) for n in PARTS}
        for n, body in bodies.items():
            write(tmp, f"p{n}.html", body,
                  OUT / f"{stem}_{n}부_{PARTS[n].split(' (')[0].replace(' ', '_')}.pdf")
        title = (f'<div class="cover"><div class="series">{LABEL}</div><h1>전체</h1>'
                 f'<div class="sub">1부–4부 · 48화</div><div class="meta">{CFG["meta"]} · 영한 대역</div></div>')
        write(tmp, "all.html", title + "".join(bodies.values()), OUT / f"{stem}_전체_1-4부.pdf")


if __name__ == "__main__":
    main()
