#!/usr/bin/env python3
"""Check that every number in a draft also appears in your source files.

Usage:
  python3 scripts/check_numbers.py <draft.txt|.md> [source files...]
Default sources: my/profile.md my/proof-bank.md my/work-log.md

Exit code 1 if any number in the draft is not found in the sources.
Standard library only. Nothing leaves your machine.
"""
import re, sys, pathlib

NUM = re.compile(r"(?<![\w.])(\d[\d,]*(?:\.\d+)?)(\s?(?:%|x|×|k|K|M|lakh|crore|Cr))?")
IGNORE = {str(y) for y in range(1990, 2101)}  # years are checked by date rules, not here

def norm(n):
    return n.replace(",", "").rstrip(".")

def numbers(text):
    out = set()
    for m in NUM.finditer(text):
        n = norm(m.group(1))
        if n and n not in IGNORE and not (len(n) == 1 and n in "0123456789"):
            out.add(n)
    return out

def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    draft = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
    srcs = sys.argv[2:] or ["my/profile.md", "my/proof-bank.md", "my/work-log.md"]
    source_text = ""
    for s in srcs:
        p = pathlib.Path(s)
        if p.exists():
            source_text += p.read_text(encoding="utf-8") + "\n"
        else:
            print(f"note: source not found: {s}")
    known = numbers(source_text)
    missing = sorted(numbers(draft) - known, key=lambda x: float(x) if x.replace('.', '', 1).isdigit() else 0)
    if missing:
        print("NOT FOUND in your sources (check before publishing):")
        for n in missing:
            ctx = re.search(r".{0,40}" + re.escape(n) + r".{0,40}", draft.replace(",", ""))
            print(f"  {n}  ←  …{ctx.group(0).strip() if ctx else ''}…")
        sys.exit(1)
    print("OK: every number in the draft appears in your sources.")

if __name__ == "__main__":
    main()
