# File map: who reads and writes what

All personal files live in `my/` (created from `templates/` by the setup interviewer; never committed).

| File | What it holds | Written by | Read by |
|---|---|---|---|
| `my/profile.md` | Identity, roles, dates, education, skills, form answers (notice, salary, relocation) | setup-interviewer, user | everyone |
| `my/proof-bank.md` | Every true claim with its number and source: projects, results, stories (STAR) | setup-interviewer, work-logger | content, engagement, resume, proposals |
| `my/rules.md` | Never-mention list, public vs resume rules, approval mode per engine, browser/accounts, limits overrides, send permissions | setup-interviewer, user | everyone (above every skill) |
| `my/voice.md` | How the user writes: samples, phrases, dos/don'ts | setup-interviewer | all writing skills |
| `my/goals.md` | Targets: followers, roles, pay, locations, income, dates; Learning section | setup-interviewer, chief-of-staff, growth-coach | everyone |
| `my/work-log.md` | Weekly capture of real work, dated | work-logger | content, resume, offers |
| `my/content-log.md` | Posts: date, channel, text, link, numbers | content-studio, brand-analytics | content, analytics, chief |
| `my/engagement-log.md` | Comments, replies, requests, follows + rolling 7-day count | engagement | engagement, chief |
| `my/job-tracker.csv` | Every role seen: fit, status, link, pay, date | job-scout, application-desk | jobs engine, chief |
| `my/resumes/` | Base CVs and tailored resumes per role | resume-tailor | application-desk |
| `my/resumes/bullets.md` | New resume bullets from the weekly log | work-logger | resume-tailor |
| `my/interview-prep/` | One prep file per booked interview | application-desk | user |
| `my/proposals/` | Proposal drafts per client | proposal-writer | chief-of-staff, user |
| `my/offers.md` | Services the user sells: scope, price, proof | offer-builder | lead-finder, proposal-writer |
| `my/leads.csv` | Prospects, source, fit, status | lead-finder | proposal-writer, chief |
| `my/queue.md` | Items waiting for approval (batch mode) | all engines | chief-of-staff |
| `my/scorecard.md` | Daily/weekly numbers vs goals | brand-analytics, chief-of-staff | chief, content |
| `my/industry.md` | Custom industry pack (if none in `industries/` fits) | setup-interviewer | everyone |
| `my/corrections.md` | Every correction the user made; never repeat a fixed error | chief-of-staff, any agent | all writing skills |
| `my/decisions.md` | Dated decisions the user made; overrides older notes | chief-of-staff, user | everyone |

Precedence when files disagree: `my/decisions.md` (newest first) > `my/rules.md` > `my/profile.md` > everything else.
