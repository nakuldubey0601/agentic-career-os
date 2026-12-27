# The landscape: what already exists, what we borrowed, what's different

Before building this kit we searched GitHub for every open-source project doing part of the job, ranked them by stars, and read the top ones. Star counts are from GitHub on 27 December 2026. We borrowed **ideas, not code**; every project listed is credited in `CREDITS.md`.

## How we searched
16 GitHub searches sorted by stars, covering: job application agents, job search agents, resume tailoring, interview prep, LinkedIn automation, LinkedIn post generators, LinkedIn skills, social media agents, content creator agents, personal brand agents, Upwork proposals, freelance agents, chief-of-staff agents, Claude skill collections and marketing skills. We then read the READMEs of the leading repo in each category.

## The leaders by category

| Category | Repo | ★ Stars | What it does best |
|---|---|---|---|
| Job search | career-ops-hq/career-ops | 90,959 | Scores each role against your CV, checks the posting is still open, flags ghost jobs and visa blockers, drafts everything; **you press Submit** |
| Job search | ai-job-search-dev/ai-job-search | 77,211 | Self-profiling, fit evaluation, a drafter-reviewer application pipeline, community-owned job-board plugins per country |
| Job applying | feder-cr/Jobs_Applier_AI_Agent (AIHawk) | 32,956 | Finds jobs, fills each company's own form; you read and send (or approve a list once) |
| Marketing skills | coreyhaines31/marketingskills | 68,777 | 40+ marketing skills (copy, SEO, pricing, offers, lead magnets, cold email) |
| Social research | ScrapeCreators/social-media-research-skills | 10,223 | Outlier posts, comment mining, competitor and creator teardowns, trend discovery |
| LinkedIn content | sergebulaev/linkedin-skills | 7,705 | 12 skills: post writer (20 hook formulas), comment drafter, reply handler, humanizer, profile optimizer, story-bank interviewer; approval before posting |
| Creator system | charlie947/social-media-skills | 5,035 | The skills behind a 350k-follower creator: voice and about-me files built from an interview and samples |
| LinkedIn content | Jakeschincariol/linkedin-agent-skill | 4,966 | 11 skills incl. a profile rubric scored /100, 9 comment types, reply triage, and a humanizer that strips invisible characters |
| Resume | Paramchoudhary/ResumeSkills | 3,768 | 20 resume skills: ATS check, bullet writer, salary negotiation, offer comparison, career-changer translator |
| Resume | varunr89/resume-tailoring-skill | 965 | Resume tailoring skill for Claude Code |
| Resume | Charliecl-Lau/HireReady | 386 | Benchmark against documented peers; rewrite only from facts you confirm; you submit |
| Resume | ARPeeketi/claude-resume-kit | 342 | Anti-fabrication: provenance flags, verb discipline, a corrections log, five reader personas critiquing the resume |
| Interview | Hazenix/interview-prep-skills | 278 | Questions generated from each resume line; mock interviews by role |
| Freelance | abullaisi/upwork-skills | 150 | A Top Rated Plus playbook: job qualifier (client-history math, Connects economics), proposals, invitations, profile, mid-contract messages |

## What we borrowed (and where it lives now)

| Idea | From | In this kit |
|---|---|---|
| Fit-first: evaluate before applying; refuse weak fits | career-ops, AIHawk | `06-job-scout` hard no's and 1–5 score |
| Still-open, ghost-job/repost and scam checks; visa/sponsorship as a hard blocker; requirement weights from the JD's own wording | career-ops | `06-job-scout` step 2 |
| Drafter → reviewer pass; reader personas (ATS bot, recruiter, hiring manager, skeptical interviewer) | ai-job-search, claude-resume-kit | `07-resume-tailor` step 5 |
| Provenance flags, verb discipline, corrections log, a code check that every number exists in your proof | claude-resume-kit, career-ops | `my/proof-bank.md`, `my/corrections.md`, `scripts/check_numbers.py` |
| Follow-up cadence, offer comparison, negotiation scripts, contract question list | career-ops, ResumeSkills | `08-application-desk` parts D–E |
| Hiring-manager discovery with a ≤300-character note, never sent automatically | career-ops | `08-application-desk` part B |
| Story bank from an interview that every skill reads | linkedin-skills | `00-setup-interviewer` → `my/proof-bank.md` |
| Voice file from interview + samples | social-media-skills, linkedin-agent-skill | `my/voice.md` |
| Humanizer: AI-tell vocabulary, reveal bridges, staccato stacks, em-dash cap, invisible characters | linkedin-skills, linkedin-agent-skill | `shared/voice-rules.md`, `scripts/humanize_check.py` |
| Hook formulas; 9 comment types; reply triage; following up on threads within 6–24 h | linkedin-skills, linkedin-agent-skill | `shared/hooks.md`, `04-engagement` |
| Profile rubric scored out of 100 | linkedin-agent-skill | `12-profile-optimizer` |
| Outlier posts and comment mining in your niche | social-media-research-skills | `05-brand-analytics` weekly research |
| Upwork job qualifier (client history, Connects), invitation replies, mid-contract messages | upwork-skills | `10-lead-finder`, `11-proposal-writer` |
| Offers, pricing, lead magnets | marketingskills | `09-offer-builder` |
| "What it will not do", "What leaves your computer", a public wall of results | career-ops | `README.md`, `RESULTS.md` |
| Use a private copy, not a public fork, once your data is in it | ai-job-search | `docs/install.md` |

## What's different here
- **Three engines in one system.** The leaders each solve one part: jobs, or LinkedIn, or freelancing. This kit runs brand, jobs and clients from one source of truth, so a project you log on Friday becomes a post, a resume bullet and a sellable offer.
- **It runs your week, not just a task.** Scheduled agents with a chief of staff that audits everything that went out and sends one brief a day.
- **A growth loop.** A growth coach turns repeated rejection reasons into a learning-and-proof plan.
- **Any job, any country.** Industry packs and a platform guide for each channel, not only tech roles.
- **You choose the control level** per engine (review, batch or auto). The leaders mostly fix it at "you press Submit"; our default is `batch`, and full manual review is one setting away.
