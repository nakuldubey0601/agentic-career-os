#!/usr/bin/env python3
"""Clean invisible characters and flag AI tells in a draft.

Usage:
  python3 scripts/humanize_check.py <draft.txt|.md> [--fix]
--fix  writes <draft>.clean.txt with invisible characters removed and
       straight replacements applied (it never rewrites your sentences).

Standard library only. Nothing leaves your machine.
"""
import re, sys, pathlib

INVISIBLE = {
    "\u200b": "zero-width space", "\u200c": "zero-width non-joiner", "\u200d": "zero-width joiner",
    "\u2060": "word joiner", "\ufeff": "byte-order mark", "\u00ad": "soft hyphen",
    "\u202f": "narrow no-break space",
}
TELL_WORDS = ["leverage", "delve", "unlock", "elevate", "seamless", "robust", "game-changer",
              "game changer", "landscape", "tapestry", "empower", "harness", "transformative",
              "fast-paced world", "in today's", "navigate the", "testament to", "realm",
              "synergy", "cutting-edge", "revolutionize", "supercharge"]
BRIDGES = ["here's the thing", "the truth is", "let that sink in", "and that's the point",
           "here's why", "the result?", "the best part?", "plot twist"]

def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    path = pathlib.Path(sys.argv[1]); text = path.read_text(encoding="utf-8")
    issues = 0
    for ch, name in INVISIBLE.items():
        c = text.count(ch)
        if c:
            print(f"invisible: {c} × {name}"); issues += 1
    low = text.lower()
    for w in TELL_WORDS:
        c = low.count(w)
        if c:
            print(f"AI-tell word: '{w}' × {c}"); issues += 1
    for b in BRIDGES:
        if b in low:
            print(f"reveal bridge: '{b}'"); issues += 1
    words = max(1, len(re.findall(r"\w+", text)))
    dashes = text.count("—")
    if dashes > max(1, words // 100):
        print(f"em dashes: {dashes} in {words} words (cap ~1 per 100)"); issues += 1
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    run = 0
    for l in lines:
        run = run + 1 if len(l.split()) <= 4 else 0
        if run == 3:
            print("staccato: 3+ very short lines in a row"); issues += 1; break
    emoji = re.findall(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", text)
    if emoji:
        print(f"emojis: {len(emoji)} (check my/voice.md)")
    if "--fix" in sys.argv:
        clean = text
        for ch in INVISIBLE:
            clean = clean.replace(ch, " " if ch == "\u202f" else "")
        out = path.with_suffix(".clean.txt"); out.write_text(clean, encoding="utf-8")
        print(f"wrote {out}")
    print("OK: no AI tells found." if issues == 0 else f"{issues} issue(s) to fix before publishing.")
    sys.exit(1 if issues else 0)

if __name__ == "__main__":
    main()
