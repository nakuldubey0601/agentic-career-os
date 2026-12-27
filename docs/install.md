# Install in your tool

The kit is plain markdown: skills (`skills/*/SKILL.md`), shared rules (`shared/`), templates and guides. Any AI tool that can read files can use it; tools that can also use a browser and run on a schedule can run it on autopilot.

| Tool | Reads skills | Uses a browser | Runs on a schedule |
|---|---|---|---|
| Claude (web/desktop app) | ✅ Skills | ✅ Claude in Chrome | ✅ Scheduled tasks |
| Claude Code | ✅ | ✅ via Chrome extension or Playwright MCP | ✅ via cron / launchd / Task Scheduler |
| Cursor | ✅ via rules | ✅ via a browser MCP | ⚠️ manual or external cron |
| Codex CLI, Gemini CLI, OpenCode, Windsurf | ✅ via AGENTS.md | ✅ via a browser MCP | ⚠️ external cron |
| ChatGPT / other chat apps | ⚠️ paste or upload files into a Project/GPT | depends on the app | depends on the app |

## Claude (recommended for non-coders)
1. Download the repo ZIP and unzip it.
2. Create a **Project** called "Career OS". Add `AGENTS.md`, everything in `shared/`, `templates/`, `docs/` and your industry pack to the Project's files.
3. Add each folder in `skills/` as a skill (Customize → Skills → Upload). Upload the folder or a ZIP of it.
4. Install **Claude in Chrome** (or use your app's built-in browser) and sign in to LinkedIn, your email and your job/freelance sites yourself.
5. In the Project, say **"set me up"**.
6. Create scheduled tasks from `SCHEDULE.md`. If your app offers "require this computer", switch it on for tasks that use the browser.

## Claude Code
```bash
git clone https://github.com/<owner>/agentic-career-os.git
cd agentic-career-os
claude
> set me up
```
- `CLAUDE.md` points Claude to `AGENTS.md`. To use the skills from any folder, copy or symlink them: `cp -r skills/* ~/.claude/skills/`.
- Browser: Claude in Chrome, or a Playwright MCP server.
- Schedule: `claude -p "Run the engagement skill. Follow AGENTS.md."` from cron (see `SCHEDULE.md`).

## Cursor
1. Open the repo folder in Cursor. The rule in `.cursor/rules/career-os.mdc` loads `AGENTS.md` for every chat.
2. Add a browser MCP server (e.g. Playwright MCP) in Cursor settings for web tasks.
3. In the chat: "set me up", then "run the content-studio skill", etc. Use an external scheduler if you want runs while you're away.

## Codex CLI, Gemini CLI, OpenCode, Windsurf
They read `AGENTS.md` from the repo root. Open the folder, start the CLI, say "set me up". Add a browser MCP for web tasks.

## ChatGPT or other chat apps
Upload `AGENTS.md`, `shared/`, `templates/` and the skill files you need to a Project/custom GPT, and ask it to follow `AGENTS.md`. Without a browser tool, use it for writing (posts, resumes, proposals) and do the clicking yourself.

## Keep your data private
Your personal files live in `my/`, which is git-ignored. Even so: **use a private copy, not a public fork**, once you start adding your data. GitHub forks of public repos are always public. To get updates, add this repo as `upstream` and pull from it.
```bash
git clone https://github.com/<owner>/agentic-career-os.git my-career-os
cd my-career-os && git remote rename origin upstream
# optional: push to your own PRIVATE repo
```

## After install
Run setup, then read `SETUP.md` for the first week. Check `docs/safety.md` once so you know what the agents will and won't do.
