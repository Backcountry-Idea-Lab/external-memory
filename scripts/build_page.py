#!/usr/bin/env python3
"""Build a personalised External Memory page from the template and a config file.

Usage:
    python3 build_page.py <config.json> <output.html>

The config shape is documented in references/config.md. The script fills the
two placeholders in assets/template.html (__TITLE__ and __CONFIG__), checks the
required fields, and writes a page that is ready to publish with the Artifact tool.
"""
import html
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
TEMPLATE = HERE.parent / "assets" / "template.html"

USER_ID = re.compile(r"^[UW][A-Z0-9]{6,}$")
CHANNEL_ID = re.compile(r"^[CGD][A-Z0-9]{6,}$")


def fail(msg):
    sys.exit("build_page: " + msg)


def main():
    if len(sys.argv) != 3:
        fail("usage: build_page.py <config.json> <output.html>")
    cfg = json.loads(pathlib.Path(sys.argv[1]).read_text())

    user = cfg.get("user") or {}
    if not USER_ID.match(str(user.get("id", ""))):
        fail("user.id must be the person's Slack user ID (starts with U or W)")
    if not user.get("name"):
        fail("user.name (first name) is required")
    cfg.setdefault("title", "External Memory")
    cfg.setdefault("timezone", "America/New_York")
    cfg.setdefault("everyMinutes", 30)
    cfg.setdefault("hours", {"start": 0, "end": 24})
    cfg.setdefault("team", [])
    cfg.setdefault("channels", [])
    cfg.setdefault("topics", [])
    cfg.setdefault("trackTeamAsks", True)

    vip = cfg.get("vip")
    if vip and not USER_ID.match(str(vip.get("id", ""))):
        fail("vip.id must be a Slack user ID, or leave vip out")
    for t in cfg["team"]:
        if not USER_ID.match(str(t.get("id", ""))) or not t.get("name"):
            fail("every team entry needs a name and a Slack user ID: %r" % t)
    for c in cfg["channels"]:
        if not (isinstance(c, list) and len(c) == 2 and CHANNEL_ID.match(str(c[0]))):
            fail('channels must be ["C0123ABCD", "channel-name"] pairs: %r' % (c,))
    h = cfg["hours"]
    if not (0 <= int(h.get("start", 0)) < int(h.get("end", 24)) <= 24):
        fail("hours.start must be before hours.end (0-24)")

    page = TEMPLATE.read_text()
    title = str(cfg["title"]).strip()[:60] or "External Memory"
    # JSON inside a <script>: escape "</" so the config can never close the tag.
    cfg_js = json.dumps(cfg, ensure_ascii=False).replace("</", "<\\/")
    page = page.replace("__TITLE__", html.escape(title))
    page = page.replace("__CONFIG__", cfg_js)
    if "__CONFIG__" in page or "__TITLE__" in page:
        fail("template placeholders were not all filled")
    pathlib.Path(sys.argv[2]).write_text(page)
    print("Wrote", sys.argv[2])


if __name__ == "__main__":
    main()
