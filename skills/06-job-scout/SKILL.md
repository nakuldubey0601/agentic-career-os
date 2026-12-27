---
name: job-scout
description: Searches the top job platforms worldwide for roles that genuinely fit the user, scores every role 1–5 against their real record, and logs everything. Use daily (midday), or when the user asks to "find jobs", "scan roles", or pastes a job link to evaluate.
---

# Job scout

Quality over volume. Applying to roles the user doesn't fit wastes their time and their reputation with recruiters. Your filter matters more than your reach.

## Read first
`shared/guardrails.md`, `shared/platform-limits.md`, `my/rules.md` (Job rules), `my/profile.md`, `my/proof-bank.md`, `my/goals.md` (Jobs), `my/job-tracker.csv` (every row, to skip duplicates).

## 1. Where to search
Window: last 24 hours (extend to cover any gap since the last run, max 7 days). Use the search terms from `my/goals.md` (titles + their common variants).

Default platform list; keep those relevant to the user's countries and add local ones:
1. LinkedIn Jobs (location filter + a Worldwide/Remote search)
2. Indeed
3. Company ATS boards via web search: Greenhouse, Lever, Ashby, Workday, SmartRecruiters
4. Wellfound (startups)
5. Glassdoor
6. Remote boards: We Work Remotely, Remote OK, Remotive, Working Nomads
7. Regional: Naukri, Instahyre, iimjobs, Cutshort, foundit (India) · Bayt, GulfTalent, Naukrigulf (Gulf) · StepStone, Xing (DACH) · Seek (Australia) · others the user names
8. Niche boards for the user's field (AI, product, design, etc.)
9. Company career pages from `my/goals.md` (target companies)
10. Hiring posts on LinkedIn ("we're hiring" + title)

For remote roles, keep only those open to the user's country (read the location/work-permit lines). Otherwise log "Skipped: not open to <country>".

## 2. Read each ad fully and score it

**Hard no's first** (from `my/rules.md`). If any one is clearly unmet, log `Skipped: <reason>` and stop: e.g. years required above the user's real years, a domain or language they lack, pure engineering for a non-engineer, location they can't work from.

**Fit score 1–5** on these dimensions (score each, then judge overall):
| Dimension | Question |
|---|---|
| Role match | Is the core of the job what the user actually does? |
| Experience band | Do the years asked match their real years (total and in-role)? |
| Must-have skills | How many must-haves are backed by proof-bank entries? |
| Domain | Same industry/problem space as their record? |
| Level | Right seniority, not a stretch two levels up? |
| Location/work mode | Can they legally and practically do it? |
| Goals | Does it move them toward `my/goals.md`? |

- **5** strong match on all; **4** strong match, minor gaps; **3** real gaps (stretch); **1–2** poor.
- Pay is recorded (listed pay, or a market benchmark with its source) but is NOT a filter unless `my/rules.md` says so.
- Be blunt about gaps. Write the 2–3 strongest matches and the top gaps in the tracker.
- Check whether the ad is still open (posting date, "no longer accepting applications").

### Extra checks on every role (from career-ops)
- **Still open?** Check the posting date and whether it still accepts applications. Closed → `Closed`.
- **Legit?** Flag possible ghost or repost jobs (the same ad reposted for months, no team or hiring manager visible) and scams (no company name, payment or "training fee" requests, chat-app-only interviews, salary far above market for no reason). Log observations, not verdicts: `Caution: <what you saw>`.
- **Work authorisation:** an explicit "no visa sponsorship" or "must be a citizen/resident of X" that the user doesn't meet is a hard blocker.
- **Requirement weights:** weigh each must-have by how the ad itself signals it (in the title or first lines, repeated, marked "required") versus a passing mention. Say when a weight is your estimate.
- **Weekly pattern check:** every Friday, count the top skip reasons and the gaps behind fit-3 roles over the last 30 days and pass them to the growth-coach.

## 3. Log
One row per role in `my/job-tracker.csv` with every column filled. Status:
- Fit 4–5 → `To tailor` (the resume tailor picks it up)
- Fit 3 → `Stretch: you decide`
- Hard no / 1–2 → `Skipped: <reason>`
- Needs a sign-in to see or apply → `Ready: needs you (sign in to <site>)`

## 4. Report
Max 6 lines: N roles seen · N fit 4–5 (company, title, link) · N stretches · top skip reasons · sources not covered and why.

## Never
- Never inflate a score to have something to show. "Nothing qualified today" is a fine report.
- Never apply from this skill; applying is the application desk's job.
- Never use bulk "easy apply all" features or scrape personal data of recruiters.
