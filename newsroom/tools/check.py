"""Check Newsroom episodes: python3 newsroom/tools/check.py newsroom/S1/*.md"""
import re, sys, pathlib

bad = 0
for p in sys.argv[1:]:
    text = pathlib.Path(p).read_text(encoding="utf-8")
    lines = text.splitlines()
    issues, nums, scenes, prev = [], [], [], None
    for tag in "title season ep place skill daily level summary expressions".split():
        if not re.search(rf"^@{tag}\b", text, re.M):
            issues.append(f"missing @{tag}")
    for i, l in enumerate(lines):
        if l.startswith("## "):
            scenes.append(set())
        m = re.match(r"^(\d{3})\. ([A-Z][A-Z .'-]*): (\S.*)", l)
        if not m:
            if re.match(r"^\d+\.", l):
                issues.append(f"bad turn format: {l[:40]}")
            continue
        n, who, en = m.groups()
        nums.append(int(n))
        if who == prev:
            issues.append(f"{n}: same speaker twice ({who})")
        prev = who
        if scenes:
            scenes[-1].add(who)
        if len(en.split()) > 35:
            issues.append(f"{n}: over 35 words")
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        if not re.match(r"^    \S", nxt) or not re.search(r"[가-힣]", nxt):
            issues.append(f"{n}: missing Korean line")
    if not 130 <= len(nums) <= 150 or nums != list(range(1, len(nums) + 1)):
        issues.append(f"turns {len(nums)}, need 130-150 numbered in order")
    if not 8 <= len(scenes) <= 12:
        issues.append(f"scenes {len(scenes)}, need 8-12")
    issues += [f"scene {k}: fewer than 2 speakers" for k, s in enumerate(scenes, 1) if len(s) < 2]
    ex = re.findall(r"^- \[(?:A2|B1|B2|C1)\]\[(?:제안|반박|사과|항의|예약|협상|인터뷰|정정|일상)\] ", text, re.M)
    if len(ex) < 12:
        issues.append(f"tagged expressions {len(ex)}, need 12+")
    print(f"{p}: " + ("OK" if not issues else "; ".join(issues)) + f" ({len(nums)} turns)")
    bad += bool(issues)
sys.exit(1 if bad else 0)
