"""Quote check for Corner House episodes: italic quotes in the notes sections
(표현 정리 / 낭독 포인트) should appear in the script. Prints CHECK lines for
quotes not found. Partial quotes with "…", "|" pause marks and word lists may
be flagged harmlessly."""
import sys, re
for p in sys.argv[1:]:
    t = open(p, encoding="utf-8").read()
    scr = t.split("## 대본")[1].split("\n---")[0]
    notes = re.sub(r"\*\*", "", t.split("## 표현 정리")[1].split("## 한글 해석")[0])
    flat = re.sub(r"\s+", " ", scr).lower()
    for q in re.findall(r"\*([^*\n]+)\*", notes):
        for part in re.split(r"\s+/\s+", q):
            q2 = re.sub(r"\s*[↗↘]\s*", " ", part).strip()
            q3 = re.sub(r"\(.*?\)", "", q2).strip()
            if re.search(r"[A-Za-z]", q2) and q2.lower() not in flat and q3.lower() not in flat:
                print(f"{p.split('/')[-1]}: CHECK: {q2}")
