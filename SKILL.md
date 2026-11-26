---
name: "external-memory"
description: Sets up External Memory, a personal live page that reads the person's Slack every 30 minutes and keeps a tickable list of what people have asked them for (approvals, feedback, questions, FYIs), what they are waiting on from others, and open questions they could help with. Runs a very short onboarding first to personalise it. Use this skill whenever someone types "external memory" (in any capitalisation, even on its own), asks to set up, run, personalise, rebuild or change their External Memory page, or wants a live Slack asks tracker, a "what do I owe people / who owes me" list, or a to-do page built from their Slack DMs and mentions.
---

# External Memory

External Memory is our product name. Always write it with both words capitalised, and always use it as the page title; don't offer to rename it.

It is a private web page (a claude.ai artifact) that the person keeps open in a browser tab. While it is open it checks their Slack on a schedule, has Claude sort new asks, and shows:

- **Their asks**, grouped by type (To-do for things they add themselves, Approval, Feedback, Question, No action), then by theme, with a 🔥 on high-priority groups. Unticked items carry over until they tick them.
- **You could help**: open questions in channels they're active in, on topics where they are the go-to person.
- **Waiting on**: things they asked others for (Approval, Deliverable, Feedback, Question), plus, optionally, asks other people made of their team.
- **Ticked off**, an **Add item** panel for manual items, a **Check now** button, and a temporary **Catch up** button. Catch up appears on first use ("Catch up on the last 2 weeks") and again whenever they come back after more than 3 days away ("Catch up since …", up to 2 weeks back). It disappears once clicked, or a day after it appeared if they ignore it.

The page is fully built in `assets/template.html`. Your job is to learn about the person, mostly from Slack and with a few quick questions, turn that into a config file, build the page with `scripts/build_page.py`, and publish it. Don't rewrite the template's logic or design.

## Before you start

1. **Slack connector.** The page reads Slack through the person's own Slack connector, and you need it for onboarding too. Check that `slack_search_public_and_private`, `slack_read_channel`, `slack_read_thread`, `slack_read_user_profile`, `slack_search_users` and `slack_search_channels` are available (load them with ToolSearch if they are deferred). If Slack isn't connected, search the connector registry and suggest it, and stop until it is connected; the page can't work without it.
2. **Artifact tool.** Publishing needs the Artifact tool. If this session doesn't have it, say so and stop.
3. **An existing page.** List their artifacts (`Artifact` action `list`) and look for one titled "External Memory". If one exists, ask whether they want to change its settings (rebuild and republish to the same URL, which keeps their ticks and items) or start fresh. To change settings, `read` the artifact, copy the `const CONFIG = {...}` object out of the page as the starting config, apply only what they ask to change, and skip to "Build and publish".

## Onboarding

The goal is a setup that feels effortless. Work out everything you can from Slack yourself and only ask what Slack can't tell you. Tell them up front it takes about a minute.

### Step 1: Learn from Slack (no questions)

Do this quietly; just say you're pulling their Slack profile and recent activity.

1. **Profile.** `slack_read_user_profile` with no user ID gives their user ID, name, full name, title and timezone.
2. **Their recent activity.** Over the last 14 days, search with `slack_search_public_and_private` (sort timestamp, include_context false, response_format detailed, a few pages each):
   - their own messages: filters `from:<@THEIR_ID>`
   - messages to them: filters `to:<@THEIR_ID>`
   - mentions of them: keywords `["<@THEIR_ID>"]`
3. **Channels to watch.** From those results, count the channels (not DMs) where they post or are mentioned. Keep the work channels they're most active in, up to about 20. Leave out social and announcement channels (pets, random, fun, celebrations, all-company announcements and the like). Use the channel IDs exactly as the results show them. These go in `channels`.
4. **Go-to topics.** Read what people ask them about in DMs and mentions, plus what they answer in channels, alongside their title. Distil 4–8 short topics they are clearly the go-to person for (e.g. "brand", "design system", "product naming", "user research"). These go in `topics`.
5. **Theme examples.** Pick 3–5 short labels from what you saw (a current launch or project name, "Hiring", "Budget") for `themeExamples`.
6. **Likely priority people.** Note their manager if the profile shows one, and the two or three people who message them most. You'll offer these in Step 2.

### Step 2: Ask (one round)

Use the AskUserQuestion tool when it is available (recommended option first); otherwise ask in plain text, all at once.

1. **Priority person.** "Whose asks should always be top priority?" Offer the candidates from Step 1.6, plus "No one in particular". This becomes `vip`.
2. **Working hours.** "When are your working hours?" Offer their likely hours from their timezone (e.g. "8am–5pm"), "9am–5pm", "All day", and let them type their own. Automatic checks start an hour before and stop two hours after their working hours, so morning messages are sorted by the time they sit down. "Check now" works any time. This becomes `hours`.
3. **Team asks.** "Should 'Waiting on' also show things people ask your team for?" Yes (recommended if they manage people) or No. This becomes `trackTeamAsks`.

Leave `everyMinutes` at its default of 30. Only change it if they bring it up.

### Step 3: Their team (only if they said yes to team asks)

Ask who's on their team. Accept names, "my direct reports", or a rule like "everyone with designer in their title". Resolve every name with `slack_search_users`, and confirm any name that matches more than one person. A rule goes in `teamRule`, in addition to any names you resolved.

Never guess a Slack ID. Every ID in the config must come from a tool result.

If someone is clearly in a hurry ("just set it up"), use the defaults in Notes, then tell them in one line what you assumed and that they can change it any time by typing "external memory".

## Build and publish

1. Write the config to a JSON file in your scratchpad, using the shape in `references/config.md`. Set `title` to "External Memory". Fill `company` if it is obvious from their profile or email domain.
2. Build the page:
   ```bash
   python3 <skill-dir>/scripts/build_page.py <config.json> <scratchpad>/external-memory.html
   ```
   Fix any error it reports and rerun. The script checks required fields and ID formats.
3. Publish with the Artifact tool:
   - `file_path`: the built HTML
   - `icon`: `"brain"`
   - `description`: "Live Slack asks tracker that checks every 30 minutes, sorts new asks with Claude, and remembers what you've ticked off."
   - `capabilities` (exactly this, with `server` set to the display name of their Slack connector, normally `"Slack"`):
     ```json
     {
       "db": { "rules": [{ "path": "tracker", "read": "owner", "write": "owner" }] },
       "user": {},
       "sample": {},
       "mcp": { "servers": [{ "server": "Slack", "tools": ["slack_search_public_and_private", "slack_read_channel", "slack_read_thread", "slack_read_user_profile"] }] }
     }
     ```
     The `tracker` rule keeps their list private even if they share the link. `sample` lets the page ask Claude to sort messages. `mcp` lets it read Slack as them.
   - When rebuilding an existing page, pass its `url` and leave out `icon` and `capabilities` so its settings and stored items carry over.
4. Check it once: `ArtifactData` action `list`, collection `tracker`, on the new URL. An empty result is expected for a new page; an error means the publish went wrong.

## Hand-off

Tell them, briefly:

- Open External Memory and keep it in a browser tab (pinning the tab works well). The first time, it asks them to allow Slack and Claude for the page.
- Press **Catch up on the last 2 weeks** (next to "Check now") to fill the list with recent history. It takes a few minutes and uses some Claude usage. The button only stays for about a day, so it's best to press it right away. After time off, a "Catch up since …" button appears the same way.
- Tick items as they go. "Looks resolved in Slack, tick off?" means they've already answered it.
- **Add item** adds anything by hand; their Mac's dictation (press the Globe key twice) works in that box.
- In one line, name the topics and the number of channels you picked up from Slack, so they can correct them.
- To change anything later (team, priority person, hours, channels, topics), they can type "external memory" again.

Mention that the page only sees what their Slack account can see, and only checks while the tab is open.

## Notes

- **Defaults** (unattended runs, or someone in a hurry): no priority person, unless their profile names a manager; working hours 8am–5pm in their timezone, which with the padding means checks from 7am to 7pm; every 30 minutes; team asks off; channels and topics from Step 1. State these assumptions when you hand off.
- **Privacy.** Don't put message content into the config or page. The page fetches everything live, as the viewer.
- **Design.** The look (Syne and Work Sans, charcoal text, tangerine checkboxes, 🔥 on a peach circle, light dark mode) is part of the template. If someone asks for a different look, edit the CSS tokens at the top of the built page, not the logic.
