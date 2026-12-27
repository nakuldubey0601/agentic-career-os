# Report format

Every run ends with ONE short message to the user. Max 6 lines (the chief of staff: max 12).

```
<Agent name> · <date>
Done: <counts and links, e.g. "1 post live (link) · 6 comments · 12 requests">
Skipped: <what and why, one line>
Needs you: <only what truly needs the user, each doable in under 2 minutes>
Next: <one line, optional>
```

Rules:
- Numbers first. No narration of steps. No apologies, no filler.
- "Needs you" lists only: passwords/OTPs/CAPTCHAs, facts not in the files, decisions that can't be undone, interview or client replies, items waiting in `review` mode.
- If nothing happened, say so in one line and why.
- In `batch` mode, end with "Added N items to the queue" instead of asking for approval.
