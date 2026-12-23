"""Check talk-show episodes: turns 001-100 with a Korean line each, three sections split 20/65/15,
10 expression rows, and study-note turn numbers in range."""
import re, sys, pathlib
bad = 0
for p in sys.argv[1:]:
    text = pathlib.Path(p).read_text(encoding="utf-8")
    lines = text.split("\n")
    errs, nums, words, starts = [], [], [], []
    for i, l in enumerate(lines):
        if l.startswith("## ") and l[3:4] in "①②③":
            starts.append(len(nums) + 1)
        m = re.match(r"^(\d{3})\. [A-Z][A-Z .'-]*: (\S.*)", l)
        if m:
            nums.append(int(m.group(1))); words.append(len(m.group(2).split()))
            if not re.match(r"^    \S.*", lines[i + 1]) or not re.search("[가-힣]", lines[i + 1]):
                errs.append(f"turn {m.group(1)}: no Korean line")
    if nums != list(range(1, 101)): errs.append(f"turns={len(nums)}, need 001-100")
    if starts != [1, 21, 86]: errs.append(f"section starts {starts}, need [1, 21, 86]")
    if words and max(words) > 45: errs.append("turn over 45 words")
    note = text.split("## 학습 노트")[-1]
    rows = re.findall(r"^\| (\d+) \|.*\| *([\d, ]+) *\|$", note, re.M)
    if len(rows) != 10: errs.append(f"expression rows={len(rows)}, need 10")
    if "겉뜻과 속뜻" not in note: errs.append("no hidden-meaning section")
    if errs: bad += 1
    print(f"{pathlib.Path(p).name}: " + ("; ".join(errs) if errs else "OK"))
sys.exit(1 if bad else 0)
