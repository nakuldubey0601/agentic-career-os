# Schedule

Agents share one browser and your accounts, so they run **one after another, never at the same time**. Times are in your timezone and inside the hours your laptop and browser are on (set in `my/rules.md`). Start a few minutes off the hour (e.g. 10:03) to avoid busy scheduler slots.

| Time (example) | Agent | Frequency |
|---|---|---|
| 10:03 | content-studio | daily, or 3–5×/week |
| 11:07 | engagement | daily |
| 12:13 | job-scout → resume-tailor → application-desk | daily (Jobs engine on) |
| 14:37 | lead-finder | Mon/Wed/Fri (Clients engine on) |
| 16:07 | engagement | daily |
| 17:43 | chief-of-staff | daily |
| 18:07 | engagement | optional third session |
| Tue/Fri 15:13 | brand-analytics | twice a week |
| Fri 18:30 | work-logger | weekly |
| 1st of month | offer-builder (review), growth-coach | monthly |
| After setup, then quarterly | profile-optimizer | on demand |
| On demand | setup-interviewer, proposal-writer, resume-tailor for a pasted job | when needed |

## How to schedule
- **Claude scheduled tasks:** create one task per row with the prompt "Run the <skill> skill from Agentic Career OS. Follow AGENTS.md." If your app offers "require this computer" (so the run can use your browser), switch it on for every task that uses the browser.
- **Claude Code / cron:** run `claude -p "Run the <skill> skill. Follow AGENTS.md."` from the repo folder on a schedule (cron, launchd, Task Scheduler). Keep the browser open and signed in.

## Tips from running this daily
- If a run finishes in seconds, it usually couldn't reach the browser. Make sure the laptop is awake and the browser open.
- Too many approvals? Switch the engine to `batch` so you approve once a day in the brief.
- Number the agents in run order in your scheduler so the list reads like your day.
