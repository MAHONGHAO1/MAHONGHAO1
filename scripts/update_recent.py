"""Rewrite the RECENT_UPDATES block in the profile README from live GitHub data.

Run by .github/workflows/update-readme.yml on a schedule. Safe to run locally:

    python scripts/update_recent.py

It only rewrites README.md when the release/commit items actually change, so an
idle day never produces timestamp-only bot commits.
"""

from __future__ import annotations

import json
import os
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

REPOS = [
    "MAHONGHAO1/Embodied-AI-Data-Processing-Platform",
    "MAHONGHAO1/agent-shared-workspace",
]
START = "<!-- RECENT_UPDATES:START -->"
END = "<!-- RECENT_UPDATES:END -->"
FOOTER_RE = re.compile(r"^（\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}\s+UTC\s+自动刷新；.*）$")
README = Path(__file__).resolve().parent.parent / "README.md"


def fetch(url: str, token: str | None = None) -> object:
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "profile-recent-updates",
            **({"Authorization": f"Bearer {token}"} if token else {}),
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def first_line(text: str, limit: int = 90) -> str:
    for line in (text or "").splitlines():
        line = line.strip().lstrip("#").strip()
        if line and not line.startswith("[!"):
            return line[:limit] + ("…" if len(line) > limit else "")
    return ""


def build_items(token: str | None = None) -> tuple[list[str], int]:
    lines: list[str] = []
    successes = 0
    for repo in REPOS:
        short = repo.split("/", 1)[1]
        try:
            releases = fetch(f"https://api.github.com/repos/{repo}/releases?per_page=3", token)
            commits = fetch(f"https://api.github.com/repos/{repo}/commits?per_page=3", token)
            successes += 1
        except Exception as exc:
            lines.append(f"- `{short}` 取数失败：{exc}")
            continue

        if releases:
            for item in releases[:2]:
                published = (item.get("published_at") or "")[:10]
                note = first_line(item.get("body", ""))
                suffix = f" — {note}" if note else ""
                lines.append(
                    f"- {published} · [{short} {item.get('tag_name')}]({item.get('html_url')}){suffix}"
                )
        else:
            lines.append(f"- `{short}` 还没有发布过 release")

        for item in commits[:2]:
            detail = item.get("commit") or {}
            date = (detail.get("author") or {}).get("date", "")[:10]
            message = first_line(detail.get("message", ""), 80)
            lines.append(f"  - {date} · [{message}]({item.get('html_url')})")
    return lines, successes


def _normalize_body(raw_block: str) -> list[str]:
    cleaned: list[str] = []
    for line in raw_block.splitlines():
        stripped = line.strip()
        if FOOTER_RE.match(stripped):
            continue
        cleaned.append(line.rstrip())
    while cleaned and not cleaned[-1]:
        cleaned.pop()
    while cleaned and not cleaned[0]:
        cleaned.pop(0)
    return cleaned


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN") or None
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        raise SystemExit(f"README 缺少标记 {START} / {END}")

    pattern = re.compile(re.escape(START) + r"(.*?)" + re.escape(END), re.DOTALL)
    match = pattern.search(text)
    assert match is not None

    new_lines, successes = build_items(token)
    if successes == 0:
        print("所有仓库取数失败，保留现有内容，跳过写入")
        return 0

    old_body = _normalize_body(match.group(1))
    new_body = _normalize_body("\n".join(new_lines))
    if new_body == old_body:
        print("内容没有变化，跳过写入")
        return 0

    footer = (
        f"（{datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} 自动刷新；"
        f"刷新脚本 `scripts/update_recent.py`）"
    )
    block = "\n".join([*new_body, "", footer])
    updated = pattern.sub(f"{START}\n{block}\n{END}", text, count=1)
    README.write_text(updated, encoding="utf-8")
    print(f"已更新 RECENT_UPDATES，共 {len(new_body)} 行")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
