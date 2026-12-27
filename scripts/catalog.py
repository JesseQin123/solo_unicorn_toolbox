"""Merge public GitHub stars into the bilingual catalog. No network access here."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- review:start -->"
END = "<!-- review:end -->"

# These are suggestions only. Never reclassify an existing human choice.
RULES = [
    (r"trading|quantitat|stock.market|financial.data", "finance-career", "finance"),
    (r"\bfde\b|forward.deployed|job.search|interview", "finance-career", "career"),
    (r"knowledge.graph|graph.rag|ontology|graphrag|retrieval.augmented|\brag\b|agent.memory", "rag-kg-memory", None),
    (r"browser.automation|computer.use|playwright|web.automation", "browser-automation", None),
    (r"video|motion.graphics|animation", "multimedia", "video"),
    (r"audio|speech|voice|\btts\b", "multimedia", "audio"),
    (r"image.generation|text.to.image|diffusion.model", "multimedia", "image"),
    (r"pdf|slide.deck|powerpoint|document.parsing", "multimedia", "documents-slides"),
    (r"awesome[- ]|curated.list", "tutorials", "awesome-lists"),
    (r"tutorial|course|curriculum", "tutorials", "llm-en"),
    (r"scrap(er|ing)|crawler|crawling", "crawler-publish", "crawler"),
    (r"mcp.server|agent.skill|\bskills?\b", "skills-mcp", None),
    (r"multi.agent|orchestrat", "ai-agents", "multi-orchestration"),
    (r"agent|harness", "ai-agents", "generic"),
    (r"react.component|design.system|\bui.kit\b", "frontend", "components"),
    (r"database|analytics|postgres", "backend-infra", "databases-analytics"),
    (r"llm|inference|embedding|machine.learning", "backend-infra", "ai-toolkit"),
]


def provisional(repo):
    terms = " ".join([repo["full_name"], repo.get("description") or "",
                      *(repo.get("topics") or [])])
    for pattern, cat, sub in RULES:
        if re.search(pattern, terms, re.I):
            break
    else:
        cat, sub = "misc", None
    # Empty zh falls back to upstream description until editorial review.
    return dict(category=cat, subcategory=sub, zh="", provisional=True)


def merge(stars, manifest, events):
    by_name = {r["full_name"].casefold(): r.copy() for r in stars}
    by_id = {r["id"]: r for r in by_name.values() if r.get("id")}
    output = manifest.copy()
    for event in events:
        raw = event["repo"]
        if raw.get("private") is not False or raw.get("visibility", "public") != "public":
            continue
        name, rid = raw["full_name"], raw["id"]
        if not rid or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", name):
            raise ValueError("Missing ID or invalid repository name")
        key = name.casefold()
        current = by_name.get(key)
        if current and current.get("id") not in (None, rid):
            raise ValueError(f"Name reused by a different ID: {name}. Review before merging.")
        item = by_id.get(rid, current)
        if current and item is not current:
            raise ValueError(f"Conflicting name and ID: {name}")
        if item is None:
            item = {"full_name": name}
        previous = item["full_name"]
        if previous != name:
            if name in output:
                raise ValueError(f"Conflicting classifications for {name}")
            by_name.pop(previous.casefold())
            item["aliases"] = sorted((set(item.get("aliases", [])) | {previous}) - {name})
            if previous in output:
                output[name] = output.pop(previous)
        for k in ("id", "full_name", "html_url", "description", "language", "topics",
                  "stargazers_count", "homepage", "archived", "pushed_at"):
            if k in raw:
                item[k] = raw[k]
        timestamps = [d for d in (item.get("starred_at"), event.get("starred_at")) if d]
        if timestamps:
            item["starred_at"] = min(timestamps)
        by_id[rid] = by_name[key] = item
    for repo in by_name.values():
        name = repo["full_name"]
        if name not in output:
            output[name] = provisional(repo)
    return sorted(by_name.values(), key=lambda r: r["full_name"].casefold()), output


def review_queue(inbox, manifest):
    if inbox.count(START) != 1 or inbox.count(END) != 1 or inbox.index(START) > inbox.index(END):
        raise ValueError("Missing or duplicate review markers in inbox.md")
    left, rest = inbox.split(START)
    right = rest.split(END)[1]
    names = sorted((n for n, m in manifest.items() if m.get("provisional")), key=str.casefold)
    lines = [f"- https://github.com/{n}  — {manifest[n]['category']}" for n in names]
    return left + START + "\n" + ("\n".join(lines) or "_暂无待复核项目 · No pending reviews._") + "\n" + END + right


def write(path, value):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(value, encoding="utf-8")
    tmp.replace(path)


def main():
    star_path = ROOT / "data/stars.json"
    manifest_path = ROOT / "data/manifest.json"
    inbox_path = ROOT / "inbox.md"
    events = [e for page in json.load(sys.stdin) for e in page]
    stars, manifest = merge(json.loads(star_path.read_text()), json.loads(manifest_path.read_text()), events)
    inbox = review_queue(inbox_path.read_text(), manifest)
    write(star_path, json.dumps(stars, ensure_ascii=False, indent=2) + "\n")
    write(manifest_path, json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
    write(inbox_path, inbox)
    print(f"{len(stars)} canonical entries, {sum(bool(v.get('provisional')) for v in manifest.values())} to review")


if __name__ == "__main__":
    main()
