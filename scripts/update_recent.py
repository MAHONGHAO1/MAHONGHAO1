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
    "MAHONGHAO1/RoboData-Workbench",
    "MAHONGHAO1/RoboCollect-Station",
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


def _escape_md_link_text(text: str) -> str:
    return text.replace("[", r"\[").replace("]", r"\]")


def first_line(text: str, limit: int = 90) -> str:
    for line in (text or "").splitlines():
        line = line.strip().lstrip("#").strip()
        if not line or line.startswith("[!") or line.lower() in {"what's changed", "whats changed", "changelog"}:
            continue
        return line[:limit] + ("…" if len(line) > limit else "")
    return ""


def build_items(token: str | None = None) -> tuple[list[str], bool]:
    lines: list[str] = []
    for repo in REPOS:
        short = repo.split("/", 1)[1]
        try:
            releases = fetch(f"https://api.github.com/repos/{repo}/releases?per_page=2", token)
            commits = fetch(f"https://api.github.com/repos/{repo}/commits?per_page=2", token)
        except Exception as exc:
            print(f"{short} 取数失败：{exc}")
            return [], False

        if releases:
            for item in releases[:2]:
                published = (item.get("published_at") or "")[:10]
                rel_name = (item.get("name") or "").strip()
                tag_name = str(item.get("tag_name") or "")
                note = rel_name if rel_name and rel_name != tag_name else first_line(item.get("body", ""))
                suffix = f" — {note}" if note else ""
                lines.append(
                    f"- {published} · [{short} {tag_name}]({item.get('html_url')}){suffix}"
                )
        else:
            lines.append(f"- `{short}` 暂未发布 release")

        for item in commits[:2]:
            detail = item.get("commit") or {}
            date = (detail.get("author") or {}).get("date", "")[:10]
            message = _escape_md_link_text(first_line(detail.get("message", ""), 80))
            lines.append(f"- {date} · `{short}` · [{message}]({item.get('html_url')})")
    return lines, True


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

    new_lines, all_ok = build_items(token)
    if not all_ok:
        print("存在仓库取数失败，保留现有内容，跳过写入")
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
    updated = pattern.sub(lambda _: f"{START}\n{block}\n{END}", text, count=1)
    README.write_text(updated, encoding="utf-8")
    print(f"已更新 RECENT_UPDATES，共 {len(new_body)} 行")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
