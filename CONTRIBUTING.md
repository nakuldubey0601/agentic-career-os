# Contributing

Ideas that make the agents more honest, safer or more useful are very welcome.

**Before you start:** contributions need the [Contributor Licence Agreement](CLA.md) (tick the box in the pull request). Only the maintainer can merge into `main`, and every pull request runs an automatic guardrail check (`scripts/guard_check.py`) that blocks personal data, removed guardrails or a disabled approval switch.

- **New skill or improvement:** open a PR. Each skill lives in `skills/<nn>-<name>/SKILL.md` with frontmatter (`name`, `description`) and sections: Read first · steps · Report · Never.
- **Platform rule changed?** Update `shared/platform-limits.md` with the date and a source link.
- **Keep the guardrails intact.** PRs that weaken truth-only, confidentiality, read-back, the resume name stop or platform limits won't be merged.
- **Never include personal data** in issues, PRs or examples. Use fictional examples like `examples/example-profile.md`.
- Tell us what worked: results (followers, interviews, clients) with the setup you used help everyone tune their own.
