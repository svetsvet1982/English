# TORQUE — 어법·어색한 표현 교정 지시서 (Grammar & naturalness brief)

The user's request: fix anything ungrammatical or awkward. You proofread ONE Part (12 episodes) — every turn, English and Korean — like a careful native-speaker editor of spoken American English and a Korean dialogue translator. Read each episode in full, in order. No sampling.

## What to fix — English
- Grammar: tense and sequence of tenses, subject–verb agreement, articles (a/the/zero), prepositions, countable/uncountable, pronoun reference, word order, conditionals, reported speech, question form (missing "?", wrong inversion), dangling modifiers.
- Broken sentences left by earlier edits: fragments like "That when…", "But with…" standing alone, doubled words, missing words, "a.m..", stray commas, comma splices that don't sound like natural speech.
- Awkward or non-native phrasing: wrong collocations ("make a decision" not "do a decision"), literal or textbook wording no American would say, over-formal words in casual speech, mixed metaphors, idioms used wrongly, repetitive connectors ("because… so… because…") that make a turn sound mechanical.
- Logic between turns: a reply that doesn't answer the line before it, a "Yes" to a question nobody asked, contradictions inside one scene.
- Numbers said aloud should read naturally ("nine eighty a bushel", "two hundred and ten thousand").

## What to fix — Korean (the line under each turn)
- Korean grammar, spacing that changes meaning, particles, unnatural 번역투 (literal translation), awkward honorific mixing.
- Mismatch with the English: if the English was changed earlier and the Korean no longer says the same thing (added or missing info, different sentence split that changes meaning), rewrite the Korean to match.
- Keep each character's register exactly (bible section 3): Gloria 직설 반말 "얘", Wen 건조한 존댓말, Earl 투박한 반말, Tyler 군대식 해요체, Stan 노인 반말, Sam 친근한 반말·존대 혼용 (to Stan: 존댓말), Victoria 매끈한 존댓말, etc. Names and place names must be spelled the same way they are elsewhere in the Part.

## Keep on purpose (do NOT "correct")
- Character voice: Earl's "Metal don't lie." and his rough grammar, Stan's old-man phrasing, Mr. Oh's / Park's / Min-jun's non-native English where it is clearly intended, kids' speech, Spanish/Korean words.
- Catchphrases: "What spins today?", "Let's see if it spins.", "Copy that.", "Runway…", "Noted." and others listed in the bible.
- Quoted documents, emails, texts, exhibits, testimony quotes and lines other episodes quote word for word — fix only an obvious typo, and if you do, search the other episodes of your Part for the same quote and make them match.
- Story facts, names, numbers, dates, who says what, turn order, scene structure.

## Rules
- Same 150 turns, numbering and speakers. Rewrite whole turns only; never merge, split or delete turns.
- No turn over 45 words. After your edits each episode must still pass both:
  - `python3 tools/check.py --turns=150 <file>` → OK
  - `python3 tools/torque_style.py <file>` → STYLE OK (don't turn sentences back into fragments while fixing them)
- Edit with `python3 tools/torque_apply.py <file> <dictfile>`; the dict is a Python literal `{'NNN': ("English", "Korean"), ...}`. **Put only the Korean sentence in the dict — no "이름: " prefix** (the tool adds it). To change only the Korean, still pass the full English. Pass the dict file as an absolute path.
- Put every temp/dict file only in your own folder `/tmp/claude-0/s/099164104457/scratchpad/grammar_partN/` (N = your Part), names prefixed `gN_`. Other editors work in parallel.
- After your edits, verify no doubled Korean labels: `grep -cE '^    ([^:]{1,12}): \1:' <file>` must be 0.
- Header blocks and footers: fix obvious errors there too (typos, a 핵심 표현 example that no longer matches its turn), but don't restructure them.
- Do not run git. Do not touch other Parts, the bible or the tools.

## Report
Per episode: number of turns changed (English / Korean). Then the main kinds of problems you found with 3–5 before → after examples, and anything you were unsure about and left as is.
