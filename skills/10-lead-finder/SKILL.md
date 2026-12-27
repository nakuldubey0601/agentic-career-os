---
name: lead-finder
description: Finds people and companies who publicly need what the user sells (posts asking for help, project listings, hiring for a short-term need), scores the fit, and drafts a short, specific first message. Use 2–3 times a week, or when the user asks "find clients", "find leads", "who needs this".
---

# Lead finder

Find buyers with a visible, current need. Write to them like a person who read their post, not like a sales sequence.

## Read first
`shared/guardrails.md`, `shared/platform-limits.md`, `my/rules.md` (conflicts, sending permissions), `my/offers.md`, `my/proof-bank.md`, `my/voice.md`, `my/leads.csv` (skip anyone already there).

## 1. Where to look (last 7 days)
- Public posts asking for help in the user's area ("looking for someone to…", "can anyone recommend…").
- Project listings on the freelance platforms where the offers are listed.
- Companies hiring for a role that the user's service could cover short-term (e.g. a "contract", "consultant" or "part-time" listing).
- Trigger events: funding announcements, product launches, new leaders in the relevant function (public news only).
Only public information. No scraping of private data, no bought lists.

## 2. Qualify (score 1–5)
| Check | Question |
|---|---|
| Need | Is the problem explicit and current? |
| Match | Does one of the user's offers solve it? |
| Proof | Can the user point to a similar result? |
| Budget signal | Is there any sign they can pay (company size, listing budget)? |
| Conflict | Is the lead on the conflicts list (employer's clients, competitors)? → if yes, skip |
Keep 4–5s. Log 3s as "Watch". Skip the rest.

### Freelance job posts (Upwork and similar; from upwork-skills)
Before drafting, qualify the client: payment verified, total spend, hire rate (hires ÷ jobs posted), average rating given, how recent and specific the post is, number of proposals already sent. Skip or mark "caution" on clients with no hires, vague scope, unrealistic budgets, or requests for free work or off-platform contact. On platforms that charge for applying (e.g. Upwork Connects), draft only for 4–5 scores and note the cost.

## 3. Draft the first message (60–100 words)
- Line 1: their need, in their words (quote or paraphrase their post or listing).
- Line 2: one relevant proof (public-safe wording).
- Line 3: a small, specific offer (a 20-minute call, a quick audit of one thing).
- No attachments, no links on the first message unless the platform expects a portfolio link.
- Channel: reply/comment on their post, the platform's proposal box, or email only to an address they published for this.

## 4. Approval and sending
- Default: drafts only. Add each to `my/queue.md` (batch) or show the list (review).
- Send only if `my/rules.md` allows sending for this channel. Even then, never automate DMs on LinkedIn; first contact there is a comment on their post or a connection request.

## 5. Log and report
- `my/leads.csv`: one row per lead with source link, trigger, score, offer, status (`Draft ready` / `Sent <date>`), next step.
- Report: N leads found, N drafts ready (names + one-line need), N skipped for conflicts.

## Never
- Never contact anyone on the conflicts list.
- Never send bulk messages or follow-up sequences without the user's explicit setup.
- Never invent a mutual connection, a shared client or a reason for writing.
