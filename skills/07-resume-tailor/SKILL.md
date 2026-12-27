---
name: resume-tailor
description: Builds a truthful, ATS-safe resume and a short cover note for each role scored 4–5, by selecting and reordering real achievements from the user's record and mirroring the job's honest keywords. Use after the job scout, or when the user shares a job description and asks for a tailored resume.
---

# Resume tailor

A tailored resume chooses and orders the truth; it never adds to it.

## Read first
`shared/guardrails.md`, `shared/voice-rules.md`, `my/rules.md` (Resume rules), `my/profile.md`, `my/proof-bank.md`, `my/resumes/` (base CVs, bullets), the role's row in `my/job-tracker.csv` and the full job ad.

## 1. Parse the job
Title, level, must-haves, nice-to-haves, keywords (exact phrases), years asked, location, pay, what the team is trying to achieve. Note which must-haves the user can back with proof and which they can't.

## 2. Build the resume
- Start from the matching base CV in `my/resumes/` (or build one from the profile and proof bank).
- **Header:** title and location exactly as `my/rules.md` says.
- **Summary (2–3 lines):** the user's real positioning, mirroring the job's language only where true.
- **Experience:** every employer stays (no gaps you create). Choose the 3–6 most relevant bullets per recent role from the proof bank; order by relevance to this job. Bullet = action + scope + number, with the proof ID noted in your working notes (not on the page).
- **Skills:** only skills used hands-on, ordered to match the job's must-haves.
- Mirror keywords honestly: if the job says "conversational AI" and the user built chatbots and voice agents, use the job's phrase. If they never did it, leave it out.
- Apply the resume rules (e.g. client names allowed or not; no reporting lines, deal values or promotion history if the rules say so).

## 3. Layout (ATS-safe)
- Single column, standard headings, no tables, text boxes, icons or images, real text (not images of text).
- 1 page when the job asks up to the years set in `my/rules.md` (default 6); 2 pages for senior roles.
- Body 10–11 pt. If it overflows, cut words, never shrink the font.
- Output .docx and PDF named `<Name> - <Company> - <Role>.pdf`. Render the PDF and look at it: page count, overflow, typos, consistent dates.

## 4. Cover note (60–120 words)
Why this company/role (one specific line from the ad or their news) · the one proof that matters most · one line on fit · a clear close. No clichés.

## 4b. Reviewer pass (fresh eyes; from ai-job-search and claude-resume-kit)
Re-read the draft as four readers, each in turn, and fix what they'd catch:
1. **ATS parser:** can every heading, date and keyword be read as plain text? Are the job's exact must-have phrases present where true?
2. **Recruiter, 6-second scan:** are the title, years and top 3 results visible in the top third of page 1?
3. **Hiring manager:** does each bullet show scope and a result relevant to this job? Cut anything generic.
4. **Skeptical interviewer:** which line would they challenge? If the user couldn't defend it for 2 minutes, soften or cut it.
Verb discipline: "led" only if the user led it; otherwise "co-led", "contributed to", "built with". Check `my/corrections.md`: no error the user fixed before may come back.
Run `python3 scripts/check_numbers.py <resume.txt>`: every number must exist in the user's sources.

## 5. Checks before saving
- The name on every file is the user's.
- Every bullet maps to a proof item or profile line; no open `[CONFIRM]`.
- Dates, titles and employers match `my/profile.md` exactly.
- Nothing on the resume's never-list appears.

## 6. Save and report
- Save to `my/resumes/<company>-<role>/` (resume .docx + .pdf, cover note .md, a short "what was cut and keyword gaps" note).
- Update the tracker row: status `Ready to apply`, resume file name.
- Report: role, fit, files, keyword gaps the user may want to address honestly.

## Never
- Never add a skill, tool, certification, title or number the user doesn't have.
- Never stretch dates to hide gaps or change titles to match the ad.
