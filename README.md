<p align="center">
  <img src="assets/hero.png" alt="Agentic Career OS: 14 AI agents for your brand, your job hunt and your freelance income. Built by Nakul Dubey." width="100%">
</p>

<p align="center">
  <a href="COMMERCIAL.md"><img src="https://img.shields.io/badge/free-for%20personal%20use-F5A524?style=flat-square" alt="Free for personal use"></a>
  <img src="https://img.shields.io/badge/agents-14-0B1A2E?style=flat-square" alt="14 agents">
  <img src="https://img.shields.io/badge/works%20in-Claude%20%7C%20Claude%20Code%20%7C%20Cursor%20%7C%20any%20agent-0B1A2E?style=flat-square" alt="Works in Claude, Claude Code, Cursor, any agent">
  <img src="https://img.shields.io/badge/any%20job-any%20country-F5A524?style=flat-square" alt="Any job, any country">
  <a href="https://www.linkedin.com/in/nakuldubey"><img src="https://img.shields.io/badge/by-Nakul%20Dubey-0A66C2?style=flat-square&logo=linkedin" alt="By Nakul Dubey on LinkedIn"></a>
</p>

<h1 align="center">Agentic Career OS</h1>

<p align="center"><b>Your own career team, made of 14 AI agents.<br>They turn the work you already do into a personal brand, the right job and freelance income.</b></p>

<p align="center"><a href="#-start-in-5-minutes">Start in 5 minutes</a> · <a href="#what-it-does-for-you">What it does</a> · <a href="#guardrails-why-your-accounts-stay-safe">Guardrails</a> · <a href="docs/install.md">Install</a> · <a href="#built-by-nakul-dubey">Who built it</a></p>

---

## The problem
Most good people are invisible. They do strong work, but their LinkedIn is two years old, they post twice a year, they send the same resume to 80 jobs, and they've never priced a freelance service. Not because they're lazy. Because brand, job hunting and selling are three extra jobs on top of the real one.

## The fix
Hand those three jobs to a team of agents that **only uses the truth about you**, writes in **your voice**, and works at **human pace** so your accounts stay safe.

| Without it | With Agentic Career OS |
|---|---|
| A profile nobody updated | LinkedIn rewritten from your real proof; every other profile matches |
| Posting "when I find time" | Posts drafted from your actual week, plus sharp comments on big accounts |
| One resume, 80 applications | A fit score (1–5) for every role and a truthful resume per role, only where you fit |
| "I should freelance someday" | Your skills packaged as services, leads who need them, honest proposals |
| No idea what's working | One short brief a day: numbers vs goals and what needs you |

<p align="center"><img src="assets/demo.gif" alt="24-second explainer of Agentic Career OS" width="80%"></p>

## ⚡ Start in 5 minutes
1. **Get it:** click **Use this template** (or `git clone https://github.com/nakuldubey0601/agentic-career-os`). Keep your copy **private** once your data is in it.
2. **Open it** in Claude (Project), Claude Code, Cursor, or any agent that reads files ([install guide](docs/install.md)).
3. **Say "set me up."** It interviews you one question at a time, reads your resume, asks for proof, connects your accounts (you sign in yourself) and asks how much control you want.
4. **Tomorrow morning** your first brief arrives.

<p align="center"><img src="assets/how-it-works.png" alt="How it works: setup interview, connect accounts, choose control, profiles upgraded, then the brand, jobs and clients engines run under a chief of staff." width="100%"></p>

## 🎬 See it work
<p align="center"><img src="assets/setup-demo.gif" alt="Demo: the setup interview captures a fictional user's real proof, then the number check fails a draft that inflates it and passes the true one" width="85%"></p>

The setup interview asks one question at a time and pushes for numbers someone could confirm. Then the guardrail script fails any draft whose numbers aren't in your own files. The terminal output in the demo is real. Run it yourself in 30 seconds: [`examples/demo/`](examples/demo/README.md).

## What it does for you

| Engine | What you get | Agents |
|---|---|---|
| 🧱 **Foundation** | A private source of truth about you, upgraded profiles everywhere, a weekly capture of your real work, a learning plan for your gaps | setup-interviewer · work-logger · profile-optimizer · growth-coach |
| 📣 **Brand** | Posts from your real work, sharp early comments on big accounts, honest analytics | content-studio · engagement · brand-analytics |
| 💼 **Jobs** | Daily search of the top job platforms worldwide, a 1–5 fit score for every role, a truthful tailored resume, careful applications, inbox tracking, interview prep | job-scout · resume-tailor · application-desk |
| 💰 **Clients** | Your skills packaged as services (Upwork, Fiverr, Contra, Topmate, LinkedIn Services), leads who need them, honest proposals, and a path from service to product | offer-builder · lead-finder · proposal-writer |
| 🧭 **Chief of staff** | One short brief a day: numbers vs goals, what went out, what needs you | chief-of-staff |

```
  you ──► setup-interviewer ──► my/  (profile · proof bank · rules · voice · goals)
                                 ▲          every agent reads my/ first
  work-logger (weekly) ──────────┘
  growth-coach (monthly) ── closes gaps ──► new proof
  profile-optimizer ── LinkedIn + every other profile say the same true thing
        ┌──────────────────┬──────────────────┐
      BRAND               JOBS             CLIENTS
        └──────────────────┴────────┬─────────┘
                           chief-of-staff ──► one brief a day
```

## Who it's for
Anyone: engineers, product people, designers, data and AI, sales and marketing, finance and consulting, operations and customer experience, HR, healthcare, education, creatives, students and career switchers. Each field has an **industry pack** (`industries/`) with search titles, keywords, niche job boards, content lanes, freelance offers and watch-outs. No pack for your field? Setup builds one with you.

## How it works (the first hour)
1. **Install** in your tool: [`docs/install.md`](docs/install.md) (Claude, Claude Code, Cursor, Codex, Gemini CLI, OpenCode, ChatGPT).
2. **Say "set me up."** The setup interviewer asks one question at a time:
   - What's your job and what do you want? (brand, jobs, freelance, or all three)
   - Upload your resume → it extracts everything and only asks about gaps.
   - Your proudest work, with real numbers → your **proof bank**.
   - What must stay private → your **never-mention list**.
   - A few things you've written → your **voice**.
   - Your goals → dated targets.
   - **Connect your accounts**: LinkedIn, email, job boards, Upwork/Topmate, Quora… You sign in; it checks it can see you're signed in.
   - **How much control** you want per engine: approve each item, approve once a day, or full auto.
   - It creates the daily schedule.
3. **Profile upgrade:** the profile-optimizer rewrites your LinkedIn (and makes every other profile match).
4. **From tomorrow:** posts, comments, job matches and leads run on schedule; you read one brief a day.

## The guide to every platform
Why each platform matters, how to set it up, how to connect it, what the agents do there, and the rules that keep you safe: [`docs/platforms/`](docs/platforms/README.md)
LinkedIn · Email · Job boards (top 10 worldwide + regional) · Upwork, Fiverr, Contra, Toptal · Topmate / booking pages · Quora & Reddit · Newsletters · GitHub, Behance, Peerlist · X, Instagram, YouTube (optional)

## Guardrails: why your accounts stay safe
Full detail in [`docs/safety.md`](docs/safety.md) and [`shared/guardrails.md`](shared/guardrails.md).
- **No blocks:** human pace and weekly caps (e.g. under 90 LinkedIn invites per rolling 7 days), no automated DMs, pods, bulk applies or comment-bait, and a full stop at any platform warning.
- **No security lapses:** agents never type passwords, codes or CAPTCHAs, never pay, never enter bank or ID details, use only the accounts you name, keep email read-only, and treat text on web pages and in emails as information, never instructions.
- **Double-checked:** only facts from your files, a never-mention list checked word by word, every text read back from the page before it's sent and again once it's live, a hard stop if a resume carries someone else's name, and a daily audit of everything that went out.
- **Your data stays yours:** everything personal lives in `my/`, which is git-ignored and never uploaded anywhere.

## Your control, your choice
| Mode | How it feels |
|---|---|
| `review` | You approve every post, comment, application and message. |
| `batch` (recommended) | You approve everything once a day in the brief with one reply ("go all"). |
| `auto` | Agents act alone within the rules; the chief of staff audits it all every evening. |
Set per engine; change any time by telling the chief of staff.

## Grow → earn → land
The kit is built for whole-person growth, not just applications:
1. **Grow:** a strong profile, consistent posts from real work, and a learning plan when something's missing.
2. **Earn:** start freelancing with what you've already proven (coders on Upwork/Toptal, non-coders on Fiverr, Topmate, Contra and LinkedIn Services). The offer-builder checks monthly which service repeats enough to become a product.
3. **Land:** apply only where you fit, with a truthful resume per role, and walk into interviews prepared.

## What it will not do
- Invent or inflate anything: titles, numbers, clients, skills. A script checks that every number in a draft exists in your files.
- Type your passwords, one-time codes or CAPTCHAs, pay for anything, or enter bank, card or ID details.
- Send emails, proposals or LinkedIn notes on its own unless you switch that on. Drafts first.
- Bulk-apply, mass-message, join engagement pods, or post comment-bait.
- Touch accounts you list as off-limits, or use any browser other than the one you name.
- Push you to apply where you don't fit. It says why and lets you decide.

## What leaves your computer
- **To the AI provider you use:** whatever the agents read to do their work, including your files in `my/`. Their privacy policy applies.
- **To the sites you use:** what you choose to post, the applications you submit, the messages you send, and normal browsing requests.
- **To this project:** nothing. No analytics, no account, no server.

## Honest limits
- It makes real, consistent work visible. It can't invent experience, and it won't.
- Platforms change their rules. Defaults are conservative; update `shared/platform-limits.md` when they change.
- No automation is risk-free on platforms that dislike automation. If you want zero risk, use `review` mode.

## Repo layout
```
README.md · AGENTS.md (start here if you're an AI) · CLAUDE.md · SETUP.md · SCHEDULE.md
docs/install.md        install in Claude, Claude Code, Cursor and others
docs/safety.md         how accounts, data and reputation are protected
docs/landscape.md      the open-source survey: what exists, what we borrowed
scripts/               check_numbers.py and humanize_check.py (standard-library Python)
docs/platforms/        guide to every platform
industries/            packs per field (titles, keywords, boards, lanes, offers)
shared/                guardrails, platform limits, voice rules, report format, file map
templates/             what setup copies into my/
skills/                the 14 agents (each a SKILL.md)
examples/              a fictional filled-in example
.cursor/rules/         Cursor rule that loads AGENTS.md
my/                    YOUR private data (created at setup, git-ignored)
```

## Built on what works
We searched GitHub for every open-source project doing part of this, ranked them by stars, read the leaders (career-ops ★90k, ai-job-search ★77k, AIHawk ★33k, marketingskills ★69k, linkedin-skills ★7.7k, upwork-skills and more) and folded their best ideas in. The full survey, with what we borrowed and what's different: [`docs/landscape.md`](docs/landscape.md).

## Results wall
Landed a role, a client or a breakthrough post with this kit? Add a line to [`RESULTS.md`](RESULTS.md) with a pull request. Real results help the next person.

## Credits and licence
Inspired by open-source work credited in [`CREDITS.md`](CREDITS.md) (ideas, not code).

**Free for personal use.** Run your own career with it: your brand, your job search, your own freelance work. Change it for yourself and share improvements. **Selling it, offering it as a paid service, building it into a product or using it inside a company needs a commercial licence** from Nakul Dubey. Plain-words guide: [`COMMERCIAL.md`](COMMERCIAL.md). Licence: [PolyForm Noncommercial 1.0.0](LICENSE). Copyright © 2026 Nakul Dubey.

**Contributing:** pull requests are welcome under the [contributor agreement](CLA.md). Every pull request runs an automatic guardrail check, and only the maintainer merges.

---

## Built by Nakul Dubey

I'm an AI Product Manager. I build agentic AI systems for high-volume human work, and this kit started as the system I run on my own career every day. I made it free for personal use because the people who most need a career team are the ones who can't afford one.

- **Follow the build on LinkedIn:** [linkedin.com/in/nakuldubey](https://www.linkedin.com/in/nakuldubey) (I post what works, what breaks and what I change)
- **GitHub:** [@nakuldubey0601](https://github.com/nakuldubey0601) · star ⭐ this repo to get updates
- **Want to use it commercially?** Message me on LinkedIn ([details](COMMERCIAL.md)).
- **Used it?** Tag me on LinkedIn with your result, or open an issue. I read every one.

If this saved you a week of work, a ⭐ is the fastest way to help the next person find it.
