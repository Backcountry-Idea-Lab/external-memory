# Setting up External Memory

External Memory is a private page that checks your Slack every 30 minutes and keeps a tickable list of the asks people have made of you, things you are waiting on from others, and open questions you could help with. This guide covers installing the skill, running the first setup, and keeping the page working.

## What you need

- A Claude account with the **Slack connector** connected. External Memory reads Slack through your own account, so it can only see what you can see.
- The **Artifact tool** available in your Claude session. It publishes the page.
- Optional: **Python 3** on your computer, only if you want to build the page by hand (see the end of this guide).

## 1. Install the skill

Add the `external-memory` skill to Claude. Either upload this folder as a skill, or copy its contents into your skills folder, following Claude's current instructions for adding a custom skill. Make sure the folder keeps its structure (`SKILL.md`, `assets/`, `references/`, `scripts/`).

If the skill is installed correctly, Claude will follow it when you type "external memory".

## 2. Connect Slack

If Slack isn't connected yet, connect it in your Claude settings, then start setup again. Setup stops early if the Slack tools aren't available, because the page can't work without them.

## 3. Run the setup

In a new chat, type **external memory** (any capitalisation). Claude will:

1. Read your Slack profile and last 14 days of activity. This is quiet and needs no answers from you.
2. Pick the work channels you are most active in (up to about 20) and 4–8 topics you seem to be the go-to person for.
3. Ask a few short questions:
   - **Priority person**: whose asks should always be top priority. Choose "No one in particular" if none.
   - **Working hours**: when checks should run, for example 9am–5pm. Checks start an hour before and stop two hours after.
   - **Team asks**: whether asks made of your team should show under "Waiting on". Only relevant if you manage people. If yes, Claude will ask who is on your team.
4. Build the page and publish it as an artifact with a link.

If you are in a hurry, Claude can use defaults and tell you what it assumed. You can change everything later.

## 4. Open the page and let it access Slack

Open the External Memory link in a browser and keep the tab open. The first time, it asks you to allow Claude and Slack for the page. The page only checks while its tab is open.

Press **Catch up on the last 2 weeks** straight away, next to "Check now", to fill the list with recent history. It takes a few minutes and uses some Claude usage. The button stays for about a day.

## 5. Use the page

- **Your asks**: grouped by type and theme, with 🔥 on high-priority groups. Unticked items carry over until you tick them.
- **You could help**: open questions in channels you are active in.
- **Waiting on**: things you asked of others, and asks made of your team if you turned that on.
- **Ticked off**: items you have finished.
- **Add item**: add anything by hand. Your computer's dictation works in that box.
- **Check now**: run a check straight away.

Tick an item when it is done. "Looks resolved in Slack, tick off?" means the question has already been answered.

## Changing settings later

Type "external memory" in a chat again. Claude can rebuild the page and republish it to the same link, keeping your ticks and items. You can change the team, priority person, working hours, channels or topics.

## Privacy

- The page only sees what your own Slack account can see.
- Message content is not stored in the page configuration. The page fetches everything live, as you.
- The list of ticked and open items is private to you. Sharing the link alone does not share your data.

## Troubleshooting

- **Claude says Slack isn't connected.** Connect the Slack connector in your Claude settings, then type "external memory" again.
- **Claude says it can't publish.** The Artifact tool isn't available in this session. Try a session where it is.
- **The list is empty.** Press Catch up, or check that the page's tab is open during your working hours.
- **Wrong channels or topics.** Type "external memory" and ask Claude to change them.

## Building the page by hand (optional)

You can build the page from a config file on your computer without Claude:

```bash
python3 scripts/build_page.py config.json external-memory.html
```

Write `config.json` using the format in `references/config.md`. Slack user and channel IDs must come from your own Slack, never guessed. Open the built file in a browser, or publish it with your own hosting. It still needs a Slack connection to work.
