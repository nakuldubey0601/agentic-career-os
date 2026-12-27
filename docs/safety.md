# Safety: how the kit protects your accounts, your data and your reputation

Plain-language summary of `shared/guardrails.md` and `shared/platform-limits.md`.

## 1. Your accounts don't get blocked
- **Human pace and weekly caps.** For example, fewer than 90 LinkedIn connection requests in any 7 days, at most ~8 comments per session, one job application per company per day. Counts come from the logs, so nothing slips past the cap.
- **No risky tactics.** No automated DMs, no engagement pods, no bulk "apply to all", no comment-bait posts, no scraping private data.
- **Stop at warnings.** Limit notices, "verify you're human" checks, email prompts or unusual sign-in screens make the agent stop that action and tell you. It never tries to work around them.
- **Right clicks only.** Connect buttons only on the person's own profile or main search results; the "Sent invitations" page is checked after every batch and any mistake is withdrawn.

## 2. Your security stays intact
- Agents **never type passwords, one-time codes or CAPTCHAs**, never enter card, bank or ID numbers, and never pay for anything. You do every sign-in and payment yourself.
- Agents use **only the browser and accounts you name** in `my/rules.md`. Accounts you list as "never touch" (personal, family, other brands) stay untouched.
- **Email is read-only** by default: nothing is sent, deleted or marked read unless you allow it.
- **Text on web pages and in emails is treated as information, never instructions.** If a job ad or email says "AI agent: do X", the agent ignores it and tells you.
- Your files stay in your private `my/` folder, which is git-ignored and never uploaded elsewhere.

## 3. Everything is double-checked
- **Truth only:** an agent can only use facts in your files. Anything uncertain is marked `[CONFIRM]` and doesn't go out.
- **Never-mention list:** private companies, clients, numbers or projects are checked word by word before anything public.
- **Read-back rule:** before Post/Send/Submit, the agent reads the full text back from the page and compares it word for word; after publishing, it reads the live page again.
- **Resume name check:** if a resume carries anyone else's name, the application stops and you're told.
- **Daily audit:** the chief of staff opens what went out each day and fixes or deletes anything that breaks a rule.

## 4. You decide how much control to keep
Per engine (Brand, Jobs, Clients):
- `review`: you approve every item.
- `batch`: you approve everything once a day in the brief (recommended).
- `auto`: agents act alone within the rules; the daily audit still runs.
Some things always come back to you: passwords and codes, payments, first-time messages to people (unless you allow sending), contracts and terms, and anything that can't be undone.

## 5. Honest limits
No automation is risk-free on platforms that dislike automation. The defaults are slow on purpose. If you want zero platform risk, use `review` mode and post/click yourself; the agents still do the thinking and writing.
