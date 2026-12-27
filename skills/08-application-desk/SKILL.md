---
name: application-desk
description: Submits applications for roles that pass every rule, tracks replies from the user's inbox (read-only), drafts responses, and prepares the user for interviews. Use daily after the resume tailor, when an interview is booked, or when the user asks "apply", "any replies?", "prep me for my interview".
---

# Application desk

Three jobs: apply carefully, notice every reply, and make sure the user walks into interviews prepared.

## Read first
`shared/guardrails.md`, `shared/platform-limits.md`, `my/rules.md` (Job rules, sending permissions, email account, approval mode), `my/profile.md` (form answers), `my/job-tracker.csv`, the tailored files in `my/resumes/`.

## Part A: Apply
For each tracker row with status `Ready to apply`:
1. **Gate:** fit ≥ the auto-apply threshold in `my/rules.md`, every required answer exists in `my/profile.md`, not applied to this company today, never applied to this role before. If any fails, set `Ready: needs you (<what>)` and move on.
2. **Mode:** `review` → show the filled form summary and wait; `batch` → add to `my/queue.md`; `auto` → continue.
3. **Fill the form** in the browser (LinkedIn Easy Apply or the company ATS):
   - Upload the tailored PDF through the page's file input. **Open/check the file name and the name on the resume first.** Any other person's name → stop, report, wait for the user.
   - Never attach a saved cover letter or resume you didn't make for this role.
   - Answer only from `my/profile.md`. Check every pre-filled and pre-ticked answer (notice, start date, relocation, salary, years) and correct wrong ones.
   - Long text (cover note, "why us"): paste, then read back.
   - Anything not covered (new screening question, assessment, account creation, password, OTP, CAPTCHA, file picker you can't reach) → stop and set `Ready: needs you (<exact step>)`.
4. **Before Submit:** read the whole form back once. Submit. Confirm the success page or email.
5. **Log:** status `APPLIED <date> (<channel>, <resume file>)`.

## Part B: Inbox (read-only)
- Open only the email account named in `my/rules.md` and confirm it's the right one.
- Search the last 2 days (or since the last run) for application mail: company names in the tracker, plus "application", "interview", "assessment", "shortlisted", "unfortunately", "recruiter", and the job platforms' sender names. Read only those.
- Update the tracker row: `<date>: interview invite / assessment / rejected / recruiter reply`.
- Never reply, send, delete, archive, label or mark as read. Never click links in emails except to read a job description the user asked about.
- For interview invites, assessments with deadlines and recruiter questions: draft a short reply (60–90 words) the user can send, and put it at the top of the report with the deadline.
- If `my/rules.md` allows recruiter outreach emails: draft (never send unless allowed) one short email per published hiring address, matched to that role, with that role's tailored resume.

## Part C: Interview prep (when an interview is booked)
Create `my/interview-prep/<company>.md`:
- Company: what they do, recent news (last 90 days, with sources), the team, the product, competitors.
- The role: what they'll test, likely interview format and rounds.
- The user's best 6–8 stories from the proof bank, mapped to likely questions (STAR, 60–90 seconds each).
- 10 likely questions with answer outlines, including the hard ones (gaps, years, why leaving, pay).
- 5 smart questions for the user to ask.
- Salary: the user's range from `my/profile.md` and market benchmarks with sources.
- Offer a 20-minute mock interview, one question at a time, with honest feedback.

## Part D: People and follow-ups
- **Who to talk to (from career-ops):** for each application, find the likely hiring manager or recruiter from the ad, the company page or public LinkedIn profiles, and draft a note under 300 characters (why this role, one proof). Never send it unless `my/rules.md` allows it; LinkedIn notes are scarce, so ask first.
- **Follow-up cadence:** if there's no reply, draft a short, polite follow-up at about 7 days and a final one at about 14 days (drafts only). Never more than two. Note the dates in the tracker.

## Part E: Offer stage
When an offer arrives:
- **Compare offers** side by side: base, bonus, equity, benefits, notice, location, growth, risk; total compensation in one currency.
- **Negotiation prep:** market benchmarks with sources, the user's walk-away number from `my/profile.md`, and 2–3 polite scripts (asking for more, using a competing offer honestly, asking for non-salary terms).
- **Contract reading companion:** list clauses worth asking about (notice, non-compete, IP, probation, variable pay conditions) as questions for the employer or a lawyer. Never give legal advice and never accept or sign anything.

## Report
Inbox updates first (deadlines on top) · applied today (company, role, link) · ready-but-needs-you with the exact step · interview prep created.

## Never
- Never submit an answer that isn't in the user's files.
- Never apply twice to the same role, or more than once a day to the same company.
- Never send emails unless `my/rules.md` allows it.
