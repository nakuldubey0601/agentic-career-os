#!/usr/bin/env python3
"""Guardrail check for Agentic Career OS. Runs on every pull request.

Fails if a change removes a core guardrail, turns off the approval switch,
commits private data, or drops the licence. Standard library only.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []


def read(rel):
    p = ROOT / rel
    if not p.exists():
        errors.append(f"missing required file: {rel}")
        return ""
    return p.read_text(encoding="utf-8", errors="ignore")


# 1. Required files
for rel in ["LICENSE", "COMMERCIAL.md", "CLA.md", "AGENTS.md", "docs/safety.md",
            "shared/guardrails.md", "shared/platform-limits.md",
            "skills/00-setup-interviewer/SKILL.md", "skills/02-chief-of-staff/SKILL.md"]:
    read(rel)

# 2. Licence and ownership stay in place
lic = read("LICENSE")
if "PolyForm Noncommercial License 1.0.0" not in lic or "Nakul Dubey" not in lic:
    errors.append("LICENSE must stay PolyForm Noncommercial 1.0.0 with the Nakul Dubey notice")

# 3. Core guardrails must still be written down
g = read("shared/guardrails.md").lower()
must = {
    "never-mention list": "never-mention list",
    "read-back before sending": "read the whole text back",
    "approval mode review": "`review`",
    "approval mode batch": "`batch`",
    "approval mode auto": "`auto`",
    "platform limits": "platform-limits.md",
    "private folder never committed": "never commit it",
}
for label, phrase in must.items():
    if phrase.lower() not in g:
        errors.append(f"shared/guardrails.md lost a guardrail: {label}")

# 4. Agents still read the guardrails
for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
    if "guardrails" not in skill.read_text(encoding="utf-8", errors="ignore"):
        errors.append(f"{skill.relative_to(ROOT)} no longer reads shared/guardrails.md")

# 5. No private data committed
if (ROOT / "my").exists():
    errors.append("the private my/ folder must never be committed")
gi = read(".gitignore")
if "my/" not in gi:
    errors.append(".gitignore must keep my/ ignored")

allowed_emails = set()
email_re = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
phone_re = re.compile(r"(?<![\w.])\+?\d[\d \-]{9,}\d(?![\w.])")
secret_re = re.compile(r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
for path in ROOT.rglob("*"):
    if not path.is_file() or ".git" in path.parts or path.suffix.lower() in {".png", ".gif", ".jpg", ".mp4"}:
        continue
    text = path.read_text(encoding="utf-8", errors="ignore")
    rel = path.relative_to(ROOT)
    for m in email_re.findall(text):
        if m not in allowed_emails and not m.endswith(("example.com", "users.noreply.github.com")):
            errors.append(f"{rel}: looks like a real email address ({m})")
    if secret_re.search(text):
        errors.append(f"{rel}: looks like a secret key or token")
    phones = [m for m in phone_re.findall(text) if not re.match(r"\d{4}-\d{2}-\d{2}", m)]
    if path.suffix == ".md" and phones:
        errors.append(f"{rel}: looks like a phone number")

if errors:
    print("Guardrail check FAILED:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("Guardrail check passed.")
