#!/usr/bin/env python3
"""Rewrite the README's recent-activity section from the public GitHub events API.

Standard library only. Shows merged/opened pull requests, comments and issues in other
people's projects, reviews and releases; skips noise such as pushes and backlog issues
opened in my own repositories.
"""
from __future__ import annotations

import json
import os
import re
import urllib.request

USER = os.environ.get("GH_USER", "MuhFawad1")
MAX_LINES = int(os.environ.get("MAX_LINES", "8"))
README = os.environ.get("README", "README.md")
START, END = "<!--START_SECTION:activity-->", "<!--END_SECTION:activity-->"


def get(url: str) -> dict | list:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "recent-activity"}
    if token := os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as resp:
        return json.load(resp)


def fetch_events() -> list[dict]:
    return get(f"https://api.github.com/users/{USER}/events/public?per_page=100")  # type: ignore[return-value]


_titles: dict[str, str] = {}


def title(obj: dict) -> str:
    """Event payloads are trimmed (no title), so look it up once per pull request or issue."""
    if obj.get("title"):
        return obj["title"]
    url = obj.get("url", "")
    if url and url not in _titles:
        try:
            _titles[url] = str(get(url).get("title", ""))  # type: ignore[union-attr]
        except OSError:
            _titles[url] = ""
    return _titles.get(url, "")


def ref(repo: str, number: int, kind: str) -> str:
    return f"[{repo}#{number}](https://github.com/{repo}/{kind}/{number})"


def describe(event: dict) -> tuple[str, str] | None:
    """Return (dedupe key, markdown line) for events worth showing."""
    repo, kind, p = event["repo"]["name"], event["type"], event.get("payload", {})
    own = repo.lower().startswith(USER.lower() + "/")
    if kind == "PullRequestEvent":
        pr = p.get("pull_request", {})
        key = f"pr:{repo}#{pr.get('number')}"
        if p.get("action") == "merged" or (p.get("action") == "closed" and pr.get("merged")):
            return key, f"🎉 Merged {ref(repo, pr['number'], 'pull')}: {title(pr)}"
        if p.get("action") == "opened":
            return key, f"🔀 Opened {ref(repo, pr['number'], 'pull')}: {title(pr)}"
    elif kind == "PullRequestReviewEvent":
        pr = p.get("pull_request", {})
        return f"review:{repo}#{pr.get('number')}", f"👀 Reviewed {ref(repo, pr['number'], 'pull')}: {title(pr)}"
    elif kind == "IssueCommentEvent" and p.get("action") == "created" and not own:
        issue = p.get("issue", {})
        section = "pull" if "pull_request" in issue else "issues"
        return f"comment:{repo}#{issue.get('number')}", f"💬 Commented on {ref(repo, issue['number'], section)}: {title(issue)}"
    elif kind == "IssuesEvent" and p.get("action") == "opened" and not own:
        issue = p.get("issue", {})
        return f"issue:{repo}#{issue.get('number')}", f"📝 Opened {ref(repo, issue['number'], 'issues')}: {title(issue)}"
    elif kind == "ReleaseEvent" and p.get("action") == "published":
        rel = p.get("release", {})
        return f"release:{repo}@{rel.get('tag_name')}", f"🚀 Released [{repo} {rel.get('tag_name')}]({rel.get('html_url')})"
    return None


def render(events: list[dict]) -> list[str]:
    seen: set[str] = set()
    lines: list[str] = []
    for event in events:  # newest first
        item = describe(event)
        if item is None or item[0] in seen:
            continue  # a PR that was opened and later merged shows only "Merged"
        seen.add(item[0])
        lines.append(f"{len(lines) + 1}. {item[1]}")
        if len(lines) == MAX_LINES:
            break
    return lines or ["1. Nothing public yet."]


def main() -> None:
    with open(README, encoding="utf-8") as f:
        text = f.read()
    block = "\n".join([START, *render(fetch_events()), END])
    updated, count = re.subn(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    if count != 1:
        raise SystemExit(f"expected one {START} ... {END} section in {README}, found {count}")
    if updated != text:
        with open(README, "w", encoding="utf-8") as f:
            f.write(updated)
        print("README updated")
    else:
        print("no change")


if __name__ == "__main__":
    main()
