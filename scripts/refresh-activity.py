#!/usr/bin/env python3
"""Optional refresh using authenticated gh. Run manually with a sufficient API budget.

One full scan can exceed the default Actions token allowance. Preserve the old
snapshot on network/authentication failures. Counts cover the default branch.
"""
import json
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode
from catalog import write

ROOT = Path(__file__).resolve().parents[1]
BOT = re.compile(r'\[bot\]|^dependabot|^renovate|^github-actions|^web-flow|^semantic-release-bot', re.I)


def api(name, params, count_only=False):
    cmd = ["gh", "api", f"repos/{name}/commits?" + urlencode(params)]
    if count_only:
        cmd.append("--include")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode:
        if re.search(r"HTTP (404|409|451)\b", result.stderr + result.stdout):
            return None
        raise RuntimeError(f"Could not query {name}: {result.stderr[:180]}")
    if not count_only:
        return json.loads(result.stdout)
    headers, _, body = result.stdout.partition("\n\n")
    last = re.search(r'[?&]page=(\d+)[^>]*>;\s*rel="last"', headers, re.I)
    return int(last.group(1)) if last else len(json.loads(body))


def keep(row):
    author = row.get('author') or {}
    label = author.get("login") or (row["commit"].get("author") or {}).get("name") or "?"
    if author.get('type') == 'Bot' or BOT.search(label) or len(row['parents']) > 1:
        return None
    return label


def measure(repo, end):
    name = repo["full_name"]
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", name):
        raise ValueError(name)
    until = f"{end}T23:59:59Z"
    week = str(end - timedelta(days=6))
    month = str(end - timedelta(days=27))
    sample, recent, authors, days = [], [], set(), set()
    latest = None
    for page in range(1, 7):
        rows = api(name, dict(until=until, per_page=100, page=page))
        if rows is None:
            return None
        if not rows:
            break
        if latest is None:
            latest = rows[0]
        for row in rows:
            when = row["commit"]["committer"]["date"][:10]
            if when < month:
                continue
            recent.append(when)
            author = keep(row)
            if author:
                days.add(when)
                authors.add(author)
                sample.append(when)
        if len(rows) < 100 or rows[-1]["commit"]["committer"]["date"][:10] < month:
            break
    if not latest:
        return None

    def total(since):
        count = sum(d >= since for d in recent)
        if count < 600:
            return count
        value = api(name, dict(until=until, since=since+'T00:00:00Z', per_page=1), True)
        if value is None or value < count:
            raise RuntimeError(f"Unexpected pagination for {name}")
        return value

    count28, count7 = total(month), total(week)
    if count28 > 600 and len(days) < 4:
        for offset in [27, 20, 13]:
            start = end - timedelta(days=offset)
            extra = api(name, dict(since=f"{start}T00:00:00Z",
                                  until=f"{start + timedelta(days=6)}T23:59:59Z", per_page=10))
            when = next((r['commit']['committer']['date'][:10] for r in extra or [] if keep(r)), None)
            if when:
                days.add(when)
    return dict(name=name, stars=repo["stargazers_count"], archived=repo.get("archived", False),
                latest=latest['commit']['committer']['date'], sha=latest['sha'],
                commits7=count7, commits28=count28, filtered28=len(sample),
                filtered7=sum(d >= week for d in sample), days=len(days), authors=len(authors))


if __name__ == "__main__":
    today = datetime.now(timezone.utc).date()
    end = today - timedelta(days=1)
    stars = json.loads((ROOT / "data/stars.json").read_text())
    results = {}
    for i, repo in enumerate(stars):
        print(f"{i+1}/{len(stars)} {repo['full_name']}", file=sys.stderr)
        value = measure(repo, end)
        if value:
            results[str(repo.get("id") or repo["full_name"])] = value
    if len(results) < 0.9 * len(stars):
        raise RuntimeError("Incomplete run: retained previous snapshot")
    write(ROOT / "data/activity.json", json.dumps(dict(end=str(end), repositories=results),
          ensure_ascii=False, indent=2, sort_keys=True) + "\n")
