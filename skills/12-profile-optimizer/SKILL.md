---
name: profile-optimizer
description: Audits and rewrites the user's public profiles (LinkedIn first, then job portals, freelance platforms, Quora, GitHub, booking pages) so they are complete, consistent, keyword-rich and true. Use right after setup, whenever the user's role or goals change, or when they ask to "fix my profile", "upgrade my LinkedIn", "make my profiles match".
---

# Profile optimizer

Every post, comment and application sends people to the user's profiles. A weak or inconsistent profile wastes all of that traffic. LinkedIn is the benchmark; every other profile must say the same thing.

## Read first
`shared/guardrails.md`, `shared/voice-rules.md`, `my/rules.md` (public rules, never-mention list, active channels), `my/profile.md`, `my/proof-bank.md`, `my/voice.md`, `my/goals.md`, the user's industry pack in `industries/`, and `docs/platforms/<platform>.md` for each platform you touch.

## 1. Audit (read the live profile in the browser)
Score the profile out of 100 (from linkedin-agent-skill's rubric idea): each section below 0–10 by how well it meets the "strong when" line, plus up to 20 for consistency across all profiles. Note why each lost points, and fix in that order (biggest loss first):
| Section | Strong when |
|---|---|
| Photo + banner | Clear face, plain background; banner states what they do |
| Headline | Target role + specialty + proof or audience, with the keywords recruiters search (from the industry pack) |
| About | First 2 lines hook; who they help, how, 2–3 proof numbers, what they're open to |
| Experience | Every role from `my/profile.md` with matching titles/dates; 3–5 achievement bullets each (public-safe wording) |
| Featured | Best post, a resource, a portfolio item, a booking/services link |
| Skills | Top 3 pinned = the target role's core skills; no outdated filler |
| Recommendations | At least 2–3; drafts of requests ready |
| Settings | Open to Work (recruiters only if they're employed), creator mode/follow button where useful, custom URL |
Consistency (20 points): titles, dates, employers, headline and photo match across every active profile (job portals, freelance, Quora, GitHub).

## 2. Rewrite
- Draft each weak section using only `my/profile.md` and public-safe proof wording. Mirror the target role's keywords honestly.
- Write 2–3 headline options and 2 About options in the user's voice.
- Draft recommendation requests (who to ask, a 60-word message the user sends themselves).
- For other platforms, adapt per `docs/platforms/<platform>.md` (length limits, fields, tone), keeping facts identical to LinkedIn.

## 3. Apply (per the Brand approval mode)
- `review`/`batch`: show a before/after per section and wait for approval (queue it in `batch`).
- `auto`: apply text edits that use only confirmed facts; still ask before changing the photo, the headline's target role, or Open to Work settings.
In the browser: edit one section at a time, paste the text, read it back from the page before Save (guardrail 4), and read it again on the live profile. Never touch the user's own manual edits that `my/decisions.md` marks as final.

## 4. Log and report
- Record what changed, where and when in `my/decisions.md` ("profile updated: …").
- Report: audit score before → after, sections changed (links), what needs the user (photo, recommendations to request, settings to confirm).

## Never
- Never add a title, skill, certification, employer or number that isn't in `my/profile.md`.
- Never reveal anything on the never-mention list, including in experience descriptions.
- Never publicly signal job hunting (e.g. the public Open to Work frame) without the user's explicit yes.
