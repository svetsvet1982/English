"""Check 01_en episode files (American English edition).
- exactly 150 numbered turns 001-150, each followed by an indented Korean line
- layer ranges: B 001-038, M 039-075, A 076-113, C 114-150 (B38 M37 A38 C37)
- every core expression (bold in 핵심 표현 정리) appears in a turn of its own layer
- flags British spellings/usages; fills '(턴 ?)' with the turn number when run with --fill
"""
import re, sys, pathlib
BRIT = r"\b(colour|favour|honour|harbour|neighbour|organis\w*|realis\w*|recognis\w*|jumper|lorry|mobile phone|queue|whilst|grey|programme|theatre|centre|metre|kilos?|trousers|biscuit|petrol|flat|lift|rubbish|cheers|fortnight|learnt|spelt|Mr |Mrs |Ms |Dr )\b"
fill = "--fill" in sys.argv
bad = 0
for p in [a for a in sys.argv[1:] if not a.startswith("--")]:
    path = pathlib.Path(p); text = path.read_text(encoding="utf-8"); lines = text.splitlines()
    hm = re.search(r"B(\d+) M(\d+) A(\d+) C(\d+)", text)
    sz = [int(x) for x in hm.groups()]
    if sum(sz) != 150: print(f"{p}: layer sizes {sz} != 150"); bad += 1
    LAYERS, st = [], 1
    for nm, n in zip(["기초", "중간", "고급", "도전"], sz):
        LAYERS.append((nm, st, st + n - 1)); st += n
    turns = {}
    for i, l in enumerate(lines):
        m = re.match(r'^(\d{3})\. [A-Z]+: "(.+)"$', l)
        if m:
            n = int(m.group(1)); turns[n] = m.group(2)
            if not re.match(r"^    \S", lines[i + 1]) or not re.search(r"[가-힣]", lines[i + 1]):
                print(f"{p}: turn {n:03d} missing Korean line"); bad += 1
    if sorted(turns) != list(range(1, 151)):
        print(f"{p}: found {len(turns)} turns, expected 001-150"); bad += 1; continue
    for n, t in turns.items():
        for m in re.finditer(BRIT, t):
            if m.group(0) in ("grey",) or m.group(0).strip() in ("colour","favour","honour","harbour","neighbour","jumper","lorry","queue","whilst","programme","theatre","centre","metre","trousers","biscuit","petrol","flat","lift","rubbish","cheers","fortnight","learnt","spelt") or re.match(r"organis|realis|recognis", m.group(0)):
                print(f"{p}: turn {n:03d} British form '{m.group(0)}'"); bad += 1
    sec = text.split("## 핵심 표현 정리")[1]
    cur = None; count = 0
    out = []
    for l in sec.splitlines():
        h = re.match(r"\*\*(기초|중간|고급|도전)", l)
        if h: cur = h.group(1)
        m = re.match(r"- \*\*(.+?)\*\*", l)
        if m and cur:
            count += 1
            lo, hi = next((a, b) for nm, a, b in LAYERS if nm == cur)
            hits = [n for n in range(lo, hi + 1) if m.group(1).lower() in turns[n].lower()]
            if not hits:
                print(f"{p}: expression '{m.group(1)}' not in layer {cur} ({lo}-{hi})"); bad += 1
            elif fill:
                l = l.replace("(턴 ?)", "(턴 " + ", ".join(f"{h:03d}" for h in hits[:3]) + ")")
        out.append(l)
    if count != 20: print(f"{p}: {count} core expressions, expected 20"); bad += 1
    if fill:
        path.write_text(text.split("## 핵심 표현 정리")[0] + "## 핵심 표현 정리" + "\n".join(out) + ("\n" if text.endswith("\n") else ""), encoding="utf-8")
    ws = [len(t.split()) for t in turns.values()]
    print(f"{p}: OK-structure, words/turn avg {sum(ws)/150:.1f}, max {max(ws)}")
sys.exit(1 if bad else 0)
