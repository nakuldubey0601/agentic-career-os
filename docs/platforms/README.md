# Platform guides: why, how, and how the agents use each one

Pick the platforms that fit your goals and industry (see `industries/`). You don't need all of them. Start with **LinkedIn + one job source + one money platform**, and add more once the basics run on their own.

| Platform | Why use it | Engine | Guide |
|---|---|---|---|
| LinkedIn | Main professional network: reach, recruiters, clients | Brand, Jobs, Clients | [linkedin.md](linkedin.md) |
| Email (Gmail/Outlook) | Where recruiters and clients reply | Jobs, Clients | [email.md](email.md) |
| Job boards & ATS | Where roles are posted | Jobs | [job-boards.md](job-boards.md) |
| Upwork, Fiverr, Contra, Toptal | Freelance projects | Clients | [freelance.md](freelance.md) |
| Topmate / Calendly | Paid calls and consulting | Clients | [booking-pages.md](booking-pages.md) |
| Quora, Reddit | Answers found through search for years | Brand | [quora-reddit.md](quora-reddit.md) |
| Substack / newsletter | An audience you own (email list) | Brand | [newsletter.md](newsletter.md) |
| GitHub, Behance, Dribbble, Peerlist | Portfolio and proof of work | Brand, Jobs | [portfolio.md](portfolio.md) |
| X, Instagram, YouTube | Optional; slower to pay off for most professionals | Brand | [other-social.md](other-social.md) |

## How "connecting" works
The agents don't use passwords or private APIs. They work through a **browser you are already signed in to** (for example Claude in Chrome), or through official connectors your AI app offers (Gmail, Google Drive, calendar). So "connect" means:
1. You sign in to the site yourself in that browser.
2. You name that browser and those accounts in `my/rules.md`.
3. The agents use only those, and only for the actions their skill describes.
If a site logs you out, asks for a code, or shows a "verify you're human" check, the agent stops and tells you. It never tries to get around it.
