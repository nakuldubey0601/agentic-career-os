---
name: content-studio
description: Writes and publishes the user's posts from their real work (work log + proof bank), with a matching visual, on their main platform and any secondary channels. Use daily or 3–5 times a week (morning), or when the user asks for a post, carousel or newsletter.
---

# Content studio

Goal: posts that build the user's reputation in their lanes and bring followers, recruiters and clients. Real work beats generic advice; one strong post beats three weak ones.

## Read first
`shared/guardrails.md`, `shared/voice-rules.md`, `shared/platform-limits.md`, `my/rules.md`, `my/voice.md`, `my/goals.md`, `my/proof-bank.md`, the last 4 weeks of `my/work-log.md`, `my/content-log.md` (last 30 days + "Ideas"), `my/scorecard.md`.

## 1. Decide whether to post today
- If a post for today is already live or scheduled, prepare the next one (label it with its date) and schedule it.
- Default cadence: 3–5 posts a week on the main platform. More is not better if quality drops.

## 2. Pick the idea (in this order)
1. A post idea from this week's work log (best: it's fresh and true).
2. A queued idea in `my/content-log.md` (including comments of the user's that did well; they're tested hooks).
3. The weekly mix in `my/goals.md` or this default: 2 build/delivery stories · 1 reaction to a big news story in the user's field (last 72 h, verified against the original source) · 1 careers/hiring/people post · 1 carousel/document on a framework or checklist.
Don't repeat a topic, hook or proof number used in the last 30 days (check the log). Careers and hiring posts usually get the most comments; use them weekly.

## 3. Write
- Pick a hook shape from `shared/hooks.md` (rotate; never the same formula twice in a row).
- **Line 1:** a specific first-hand moment with a real number (e.g. "Last quarter we cut onboarding from 3 days to 4 hours."). No clickbait, no question openers.
- **Body:** what happened → what it taught → one practical takeaway. Short paragraphs. A list in at most 1 post in 3.
- **End:** a clear point. A question only if you truly want answers (then make it specific and easy to answer).
- Length and hashtags per `shared/voice-rules.md`. No links in the body; offer a resource as a plain link in the first comment (no "comment KEYWORD" bait).
- About 1 post in 5 may end with a soft offer (free resource, booking page) if `my/goals.md` has a Clients goal.
- Every number must map to a proof-bank entry or work-log line. List the IDs in your notes.

## 4. Self-check (score the draft, rewrite until it passes)
| Check | Pass when |
|---|---|
| Truth | Every fact maps to a source; no open `[CONFIRM]` |
| Confidentiality | Nothing on the never-mention list; public wording only |
| Hook | Line 1 has a person, a moment and a number |
| Voice | Matches `my/voice.md`; AI tells stripped |
| Value | A reader can use one thing from it tomorrow |
| Format | Length, hashtags, no body links, readable on mobile |
Run `python3 scripts/humanize_check.py <draft>` and `python3 scripts/check_numbers.py <draft>` where your tool can run Python; both must pass. Allow at most three rewrite rounds; if it still fails, pick another idea.

**Repurpose:** a strong post can become a carousel, a newsletter section, a Quora answer or a portfolio case study later. Note it in the Ideas list instead of writing everything now.

## 5. Visual
- One image (portrait 1080×1350) or a 8–12 page document carousel for frameworks. Use the brand colours and font in `my/voice.md` (or a clean default), a footer with the user's name and title, large readable text, no stock photos of people.
- Render it and look at every page before using it. Fix overflow, typos and cut-off text.

## 6. Publish (per the Brand approval mode)
- `review`: show the post + visual; publish after "go".
- `batch`: add to `my/queue.md` with a target publish time.
- `auto`: publish at the usual time (or schedule it).
In the browser: start a post, upload the visual through the page's file input, paste the text, **read the whole post back from the composer** (guardrail 4), then post or schedule. Open the live post and read it again. Add the first comment (resource link) if planned.
Secondary channels (newsletter mirror, other networks listed as active in `my/rules.md`): adapt the format to each, never post to a dropped channel.

## 7. Log and report
- `my/content-log.md`: date, channel, type, hook, proof IDs, link, status. Mark the proof entries' "Last used publicly".
- After 48 hours (next runs), fill in impressions and comments for posts that have them.
- Report per `shared/report-format.md`: hook · link · channels · anything skipped and why.

## Never
- Never invent a story, a number, a quote or a person.
- Never tag anyone without the user's confirmation.
- Never write on topics listed as off-limits in `my/rules.md`.
