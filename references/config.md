# External Memory config

`scripts/build_page.py` reads one JSON file with this shape. Only `user.id` and `user.name` are required; everything else has a sensible default.

```json
{
  "title": "External Memory",
  "user": {
    "id": "U0123ABCD",
    "name": "Sam",
    "fullName": "Sam Rivera",
    "role": "Head of Product"
  },
  "company": "Acme",
  "timezone": "Europe/Stockholm",
  "hours": { "start": 7, "end": 18 },
  "everyMinutes": 30,
  "vip": { "id": "U0456EFGH", "name": "Priya", "label": "CEO, Sam's manager" },
  "team": [
    { "id": "U0789IJKL", "name": "Alex Chen" },
    { "id": "U0ABCMNOP", "name": "Jo Berg" }
  ],
  "teamRule": "anyone whose Slack title says they are a product manager",
  "trackTeamAsks": true,
  "topics": ["pricing", "roadmap", "product naming", "user research"],
  "channels": [["C0123QRST", "product-launch"], ["C0456UVWX", "pricing"]],
  "themeExamples": ["Q4 launch", "Hiring", "Pricing", "IT"]
}
```

| Field | What it does | Default |
|---|---|---|
| `title` | Product name, shown in the tab and the heading. Always "External Memory". | `External Memory` |
| `user.id` | The person's Slack user ID. Every search is built around it. | required |
| `user.name` | First name, used in Claude's instructions ("You asked…"). | required |
| `user.fullName`, `user.role`, `company` | Context so Claude judges what counts as their ask. | empty |
| `timezone` | IANA zone for dates, "since Mon 6 Oct" tags and working hours. | `America/New_York` |
| `hours.start` / `hours.end` | Local hours (0–24) when automatic checks run. "Check now" always works. `0`/`24` means all day. | all day |
| `everyMinutes` | How often the page checks Slack while it is open (minimum 10). | 30 |
| `vip` | One person whose asks are always 🔥 High (usually their manager). Their own messages are also searched for asks to the team. Leave out if none. | none |
| `team` | People on their team. Used to file asks made of the team under "Waiting on". | empty |
| `teamRule` | Optional plain-language rule for team members not listed. | none |
| `trackTeamAsks` | Show asks others made of the team under "Waiting on". Needs `team`. | true |
| `topics` | Areas where they are the go-to person. Drives "You could help". | generic |
| `channels` | Up to ~25 `[channel ID, name]` pairs read for "You could help" and team asks. | none |
| `themeExamples` | Example group labels so Claude's themes match their world. | generic |

Slack IDs: users start with `U` or `W`, channels with `C` (public) or `G` (private). Get them from `slack_search_users`, `slack_search_channels`, or the `Channel:`/`From:` lines of search results. Never guess an ID.
