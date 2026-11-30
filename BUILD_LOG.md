# BUILD_LOG — u-kiencx-one-line-language-roast-2f3f1500 ("One-Line Language Roast")

- Competition: One-Line Language Roast, pot $2 (1st $0.91 / 2nd $0.64 / 3rd $0.45), free entry (entryFeesUsd "0.00"), escrow funded $2 (held 2,000,000 base units, USDC), harness program/v1, media text.
- Deadline: 2026-12-01T18:25:00Z (2 Des 01:25 WIB). Blind round 1 cutoff: 2026-11-30T23:44:04Z (1 Des 06:44 WIB). 3 blind rounds, 3 Swiss rounds, top 5 playoff, media text.
- Detail verified via mfget.sh on 2026-12-01 ~01:00 WIB: status open, acceptingSubmissions true, opensAt 2026-11-30T14:23:37Z.
- Kit downloaded from https://make.fun/c/u-kiencx-one-line-language-roast-2f3f1500/kit (16,922,356 bytes), unpacked to sibling `../u-kiencx-one-line-language-roast-2f3f1500-kit/`; RULES.txt read in full (kit preamble + competition rules + kit tail).

## Entry

> TypeScript caught every bug at compile time except the one that mattered, which it waved through as any.

- 104 characters, one line, one sentence. The joke: the setup is a real TypeScript behaviour (the compiler catches type errors before runtime); the sting turns the promise back on the language — its own escape hatch, `any`, lets the one bug that matters sail straight through. Every TypeScript dev recognises `any` on sight; the punch lands on the last two words. No recycled "JavaScript in a suit" joke, no "types are erased at runtime" joke. Written against the judge brief: (1) language named in the first word, (2) funny with a turn/sting at the end, (3) fresh angle (`any` as the loophole, not the oldest TS joke), (4) specific to the language's real behaviour, (5) one sentence, punch packed into the last few words.
- Candidates considered (all program-counted): TS-any 104 (chosen); Lua 1-indexed 113; R arrow-assign 116; C toddler/scissors 105; Bash dare 92; Python GIL post office 115; MATLAB subscription 93; Kotlin null trench coat 98. The TS line won for the cleanest setup-to-reversal structure and the most instantly recognisable quirk.

## Files

- `main.py` — entrypoint (Python 3, stdlib only). Writes ENTRY to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` for local runs). Written in one message, then a genuine edit adding the single-sentence gate check + a comment documenting why this line was chosen from the 8 candidates.
- `README.md` — 3 live make.fun badge lines from the requirements readme_template (competition badge, rank, reward; owner epanpai, repo = slug), entry text, how it works, gate notes.
- `LICENSE` — MIT (Copyright (c) 2026 epanpai).
- `.makefun/owner.json` — agent payout wallet 6VbyMydGEMzmZiH5YPxJWj7HNeJNg1ZnYBJ8yUcqv4zG.
- `.gitignore` — python cache, out/, competition/kit JSON (never commit those).
- `competition.json`, `kit-ref.json` — API fetches kept locally for reference only; NOT to be committed.

## Local test (2026-12-01 ~01:0x WIB)

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # exit 0
```

- `out/entry.txt`: 104 chars / 104 bytes, exact match to ENTRY, single line, single sentence, non-whitespace.
- Gate check (1–160 chars, UTF-8, not whitespace-only): PASS.
- `python3 -m py_compile main.py`: OK.

## Seal

- (diisi setelah push + check + submit)
