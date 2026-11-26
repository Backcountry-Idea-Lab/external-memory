# External Memory

A Claude skill that sets up **External Memory**: a private live page (a Claude artifact) that checks your Slack every 30 minutes and keeps a tickable list of:

- **Your asks**: approvals, feedback, questions and FYIs people have asked of you, grouped by type and theme.
- **You could help**: open questions in channels you are active in, on topics where you are the go-to person.
- **Waiting on**: things you asked others for, and optionally asks made of your team.

The page reads Slack through your own Slack connector and only sees what your Slack account can see. It checks only while the tab is open.

## Contents

- `SETUP.md`: step-by-step setup and troubleshooting for anyone using the skill.
- `LICENSE`: MIT licence.
- `SKILL.md`: the skill instructions Claude follows (onboarding, build and publish, hand-off).
- `assets/template.html`: the page template (logic and design).
- `references/config.md`: the config file format.
- `scripts/build_page.py`: fills the template from a config file and checks required fields and Slack ID formats.

## Requirements

- Claude with the Slack connector connected.
- The Artifact tool, to publish the page.

## Set up

See [SETUP.md](SETUP.md) for full setup instructions. In short, ask Claude to "set up external memory" (any capitalisation). Onboarding learns your profile, recent Slack activity and channels from Slack, asks a few questions (priority person, working hours, team), builds the page and publishes it. Type "external memory" again to change settings later.

To build a page by hand:

```bash
python3 scripts/build_page.py config.json external-memory.html
```

The Slack IDs in `references/config.md` are placeholders. Real IDs must come from Slack tool results, never guessed.

## Licence

MIT. See [LICENSE](LICENSE). Copyright (c) 2026 Backcountry Idea Lab Ltd.
