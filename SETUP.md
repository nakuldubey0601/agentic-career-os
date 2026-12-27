# Setup guide

About 45 minutes the first time. You can stop and resume; the setup interviewer picks up where you left off.

## 1. Gather (5 minutes)
- Your latest resume (PDF or Word) and, if you have it, your LinkedIn profile PDF (LinkedIn → your profile → More → Save to PDF).
- 3–5 things you wrote and liked (posts, emails, messages). These teach the agents your voice.
- A rough list of things you're proud of at each job, with any numbers you remember.
- Anything that must stay private: employer's clients, side projects, deal values.

## 2. Install
**Claude (web/desktop app)**
1. See `docs/install.md` for every tool. In Claude: create a Project (e.g. "Career OS") and add `AGENTS.md`, `shared/`, `templates/`, `docs/` and your industry pack to its files.
2. Add each folder in `skills/` as a skill (Settings/Customize → Skills → upload the folder or its `SKILL.md`).
3. Connect a browser the agent can use (e.g. Claude in Chrome) and sign in to LinkedIn, your email and the job/freelance sites you use. You do every sign-in yourself.

**Claude Code**
1. `git clone <this repo> && cd agentic-career-os && claude`
2. Claude reads `CLAUDE.md` → `AGENTS.md`. Skills are in `skills/` (symlink them into `~/.claude/skills/` if you want them available everywhere).
3. Add a browser tool (e.g. Claude in Chrome or a Playwright MCP) for anything that needs the web.

**Other agents (Codex, Gemini CLI, OpenCode…)**
Point the agent at `AGENTS.md`. The skills are plain markdown and work with any agent that can read files and use a browser.

## 3. Run setup
Say: **"set me up"**. Answer one question at a time. Upload your resume when asked; the interviewer extracts from it and only asks about gaps. At the end you'll have a private `my/` folder with your profile, proof bank, rules, voice and goals.

Choose an approval mode for each engine when asked:
- `review`: approve every item (most control, most reading).
- `batch`: approve everything once a day in the chief of staff's brief (**recommended**).
- `auto`: agents act alone within the rules; the chief of staff checks what went out every evening.

## 4. First week
- Day 0: let the profile-optimizer upgrade LinkedIn and your other profiles.
- Day 1: run content-studio and engagement by hand once each, and read what they produce.
- Day 2–3: schedule work-logger (weekly), content-studio, engagement and chief-of-staff (see `SCHEDULE.md`).
- Day 7: run brand-analytics and adjust.

## 5. Week 2 onward
- Switch on the Jobs engine (job-scout → resume-tailor → application-desk) if you're looking.
- Switch on the Clients engine (offer-builder first, then lead-finder and proposal-writer) if you want freelance income.

## Keeping it healthy
- Answer the work-logger every week. Fresh truth beats clever prompts.
- When something changes (new job, new rule, a channel you drop), tell the chief of staff; it records it in `my/decisions.md` and agents follow it from the next run.
- Review `shared/platform-limits.md` monthly.

## Privacy
`my/` is git-ignored. Don't commit it, don't paste it into public issues, and don't store passwords, card numbers or ID numbers in it.
