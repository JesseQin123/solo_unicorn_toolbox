#!/usr/bin/env python3
"""
Build README.md (English) and README.zh-CN.md (Chinese) from:
  - data/stars.json      (full GitHub starred metadata)
  - data/categories.json (category tree, bilingual labels)
  - data/manifest.json   (per-repo: category, subcategory, zh description)

Re-run this script after editing manifest.json or categories.json.
"""
from __future__ import annotations
import json
import re
from pathlib import Path
from collections import Counter
from html import escape

from catalog import review_queue, write
from priority import LEVELS, lookup

ROOT = Path(__file__).resolve().parent.parent
STARS = json.loads((ROOT / "data" / "stars.json").read_text())
CATS = json.loads((ROOT / "data" / "categories.json").read_text())["categories"]
MANIFEST = json.loads((ROOT / "data" / "manifest.json").read_text())

ACTIVITY = json.loads((ROOT / "data/activity.json").read_text())
STARS_BY_NAME = {r["full_name"]: r for r in STARS}


def check_coverage():
    names = set(STARS_BY_NAME)
    ids = [r["id"] for r in STARS if r.get("id")]
    categories = {c["id"]: {s["id"] for s in c["subcategories"]} for c in CATS}
    if len({n.casefold() for n in names}) != len(STARS) or len(ids) != len(set(ids)):
        raise ValueError("Duplicate names or repository IDs")
    if names != set(MANIFEST):
        raise ValueError(f"Cache / classification mismatch: {sorted(names ^ set(MANIFEST))[:8]}")
    for name, entry in MANIFEST.items():
        cat, sub = entry["category"], entry.get("subcategory")
        if cat not in categories or (sub is not None and sub not in categories[cat]):
            raise ValueError(f"Invalid category for {name}: {cat}/{sub}")


def priority(name):
    repo = STARS_BY_NAME[name]
    _, tier, _ = lookup(repo, ACTIVITY)
    return ("ABCRD?".index(tier), -repo.get("stargazers_count", 0), name.casefold())


def overview(lang):
    zh = lang == "zh"
    counts = Counter(lookup(r, ACTIVITY)[1] for r in STARS)
    labels = " · ".join(f"{tier} {LEVELS[tier][int(zh)]} **{counts[tier]}**" for tier in LEVELS)
    day = ACTIVITY["end"]
    if zh:
        return [
            f"### 维护活跃度 · {day} UTC\n",
            labels + "\n",
            "按优先级分组，组内按星数降序。7 天和 28 天为截至上列日期的默认分支提交总数。点最近提交日期可查看原始记录。"
            "周同步会更新星数，活跃度单独采样。星数和提交量不能证明实际采用率。\n",
            "A / B 需要 28 天至少 20 次、7 天至少 3 次提交。剔除可识别机器人和合并提交后，样本要求 28 天至少 10 次、"
            "7 天至少 1 次、覆盖至少 4 天。A 的采样星数至少为 10,000。C 为近期有提交的其他项目，R 为 28 天无提交，"
            "D 为已归档、上游声明维护受限或 90 天无提交，? 表示未核实。△ 为待复核的自动分类。"
            "[采样与复核方法](./ACTIVITY.md)\n",
        ]
    return [
        f"### Maintenance activity · {day} UTC\n",
        labels + "\n",
        "Ordered by tier, then stars. The 7d and 28d columns count default-branch commits through the date above. "
        "Latest links to the observed commit. Stars refresh weekly, activity is a separate snapshot. "
        "These signals do not establish adoption.\n",
        "A / B require 20 commits in 28 days and 3 in 7 days. After filtering recognized bots and merge commits, "
        "the sample needs 10 in 28 days, 1 in 7 days and 4 distinct dates. A has at least 10,000 stars at sampling. "
        "C has other recent activity. R has none in 28 days. D covers archived, explicitly maintenance-limited or 90-day quiet projects. "
        "? means unverified. △ marks provisional classifications. [Method and review](./ACTIVITY.md)\n",
    ]


def fmt_stars(n: int) -> str:
    return f"{n:,}"


def slug(text: str) -> str:
    """Match GitHub's github-slugger algorithm: lowercase, space→dash, then strip
    invalid chars (emoji, punctuation) WITHOUT collapsing dashes."""
    s = text.strip().lower()
    s = s.replace(" ", "-")
    # Keep: word chars (incl. unicode letters/digits/_), hyphens, CJK ranges.
    # Strip: emoji, punctuation like & / etc.
    s = re.sub(r"[^\w一-鿿㐀-䶿-]", "", s)
    return s


def topics_cell(topics: list[str], max_n: int = 4) -> str:
    if not topics:
        return ""
    chosen = topics[:max_n]
    return " ".join(f"`{t}`" for t in chosen)


def archived_marker(repo: dict) -> str:
    return " ⚠️" if repo.get("archived") else ""


def repo_link(name: str) -> str:
    return f"[{name}](https://github.com/{name})"


def description_for(name: str, lang: str) -> str:
    repo = STARS_BY_NAME[name]
    desc = (repo.get("description") or "").strip()
    if lang == "en":
        return desc or MANIFEST[name].get("en") or "—"
    # Chinese
    return MANIFEST[name].get("zh") or desc or MANIFEST[name].get("en") or "—"


def build_table(rows: list[str], lang: str) -> str:
    if lang == "en":
        header = "| Repo | Tier | ⭐ | 7d | 28d | Latest | Description | Lang | Topics |\n|---|---|---:|---:|---:|---|---|---|---|"
    else:
        header = "| 仓库 | 优先级 | ⭐ | 7 天 | 28 天 | 最近提交 | 描述 | 语言 | 标签 |\n|---|---|---:|---:|---:|---|---|---|---|"
    return "\n".join([header] + rows)


def assignments_index() -> dict:
    """Return {cat_id: {sub_id_or_None: [full_name, ...]}}, ordered by tier and stars."""
    idx: dict = {}
    for name, m in MANIFEST.items():
        cat = m["category"]
        sub = m.get("subcategory")
        idx.setdefault(cat, {}).setdefault(sub, []).append(name)
    # group by activity tier before comparing stars
    for cat in idx.values():
        for sub_list in cat.values():
            sub_list.sort(key=priority)
    return idx


def build_readme(lang: str) -> str:
    assert lang in ("en", "zh")
    idx = assignments_index()
    out: list[str] = []

    # Header
    n = len(MANIFEST)
    if lang == "en":
        out.append("# Solo Unicorn Toolbox 🛠️\n")
        out.append(
            f"> A bilingual, weekly-synced catalog of **{n} curated GitHub repos** — "
            "AI agents, coding harnesses, RAG, multimedia, tutorials, and more — "
            "aggregated from GitHub stars, Twitter bookmarks, and 小红书.\n"
        )
        out.append(
            "> 中文版本：[README.zh-CN.md](./README.zh-CN.md) · "
            "Maintenance guide: [CLAUDE.md](./CLAUDE.md)\n"
        )
        out.append("### Why this exists\n")
        out.append(
            "I keep finding the same kinds of tools across different platforms "
            "(GitHub, X/Twitter, 小红书) and losing track of them in scattered "
            "bookmarks. This repo is the single index I actually come back to.\n"
        )
        out.append("### What's inside\n")
        out.append(
            f"- **{n} repositories** across 12 categories — see the table of contents below\n"
            "- Stars from two GitHub accounts: `JesseQin123` (personal) + `jesseqin-kamiwaza` (work)\n"
            "- Twitter bookmark sweeps — GitHub URLs hand-picked from threads I save on X\n"
            "- Weekly auto-sync via [`.github/workflows/sync-stars.yml`](.github/workflows/sync-stars.yml)\n"
        )
        out.extend(overview(lang))
        out.append("### How to add an entry\n")
        out.append(
            "Paste a GitHub URL into [`inbox.md`](./inbox.md) → run "
            "`scripts/enrich-inbox.sh` → assign a category in "
            "[`data/manifest.json`](./data/manifest.json) → run "
            "`python3 scripts/build-readme.py`. The full workflow is in "
            "[`CLAUDE.md`](./CLAUDE.md).\n"
        )
        out.append("---\n")
        out.append("## Table of Contents\n")
    else:
        out.append("# Solo Unicorn Toolbox 🛠️\n")
        out.append(
            f"> 一份双语整理的 **{n} 个 GitHub 项目** 目录——AI agents、coding harnesses、"
            "RAG、多媒体、教程等等——汇总自 GitHub stars、Twitter bookmarks 和小红书收藏。\n"
        )
        out.append(
            "> English: [README.md](./README.md) · "
            "维护说明：[CLAUDE.md](./CLAUDE.md)\n"
        )
        out.append("### 为什么做这个\n")
        out.append(
            "同一类工具老是散落在 GitHub、X/Twitter、小红书等不同平台的收藏里，"
            "想找的时候永远翻不到。这个 repo 就是我会真的回头查的那个索引。\n"
        )
        out.append("### 里面有什么\n")
        out.append(
            f"- **共 {n} 个项目**，分布在 12 个大类——见下方目录\n"
            "- 两个 GitHub 账号的 stars：`JesseQin123`（个人）+ `jesseqin-kamiwaza`（工作）\n"
            "- Twitter bookmarks 整理——从我在 X 收藏的推文线程里手动挑出的 GitHub URL\n"
            "- 每周自动同步：[`.github/workflows/sync-stars.yml`](.github/workflows/sync-stars.yml)\n"
        )
        out.extend(overview(lang))
        out.append("### 怎么加新条目\n")
        out.append(
            "把 GitHub URL 粘到 [`inbox.md`](./inbox.md) → 跑 "
            "`scripts/enrich-inbox.sh` → 在 "
            "[`data/manifest.json`](./data/manifest.json) 里写分类 → 跑 "
            "`python3 scripts/build-readme.py`。完整流程见 "
            "[`CLAUDE.md`](./CLAUDE.md)。\n"
        )
        out.append("---\n")
        out.append("## 目录\n")

    # TOC
    for cat in CATS:
        cat_count = sum(len(v) for v in idx.get(cat["id"], {}).values())
        if cat_count == 0:
            continue
        label = cat["en"] if lang == "en" else cat["zh"]
        anchor = slug(f"{cat['emoji']} {label}")
        out.append(f"- [{cat['emoji']} {label} ({cat_count})](#{anchor})")
    out.append("")

    out.append("---\n")

    # Sections
    for cat in CATS:
        sub_index = idx.get(cat["id"], {})
        cat_count = sum(len(v) for v in sub_index.values())
        if cat_count == 0:
            continue
        label = cat["en"] if lang == "en" else cat["zh"]
        out.append(f"## {cat['emoji']} {label}\n")

        # If subcategories defined, render each as ###
        sub_defs = cat.get("subcategories") or []
        sub_id_to_def = {s["id"]: s for s in sub_defs}

        # Order: defined subcats first, then None ("uncategorized in section")
        ordered_sub_ids = [s["id"] for s in sub_defs if s["id"] in sub_index]
        if None in sub_index:
            ordered_sub_ids.append(None)

        for sub_id in ordered_sub_ids:
            names = sub_index[sub_id]
            if not names:
                continue
            if sub_id is not None:
                sdef = sub_id_to_def[sub_id]
                slabel = sdef["en"] if lang == "en" else sdef["zh"]
                out.append(f"### {slabel} ({len(names)})\n")
            elif sub_defs:
                # Uncategorized within a section that has subcats
                slabel = "Other" if lang == "en" else "其他"
                out.append(f"### {slabel} ({len(names)})\n")
            # Build rows
            rows = []
            for name in names:
                repo = STARS_BY_NAME[name]
                lang_field = repo.get("language") or "—"
                star = fmt_stars(repo.get("stargazers_count", 0))
                topics = topics_cell(repo.get("topics") or [])
                desc = description_for(name, lang)
                desc = escape(" ".join(desc.split()), quote=False).replace("|", "\\|")
                desc = desc.replace("[", "\\[").replace("]", "\\]")
                marker = archived_marker(repo) + (" △" if MANIFEST[name].get("provisional") else "")
                item, tier, _ = lookup(repo, ACTIVITY)
                if item:
                    week, month = item["commits7"], item["commits28"]
                    latest = f"[{item['latest'][:10]}](https://github.com/{name}/commit/{item['sha']})"
                else:
                    week = month = latest = "—"
                rows.append(
                    f"| {repo_link(name)}{marker} | {tier} | {star} | {week} | {month} | {latest} | "
                    f"{desc} | {lang_field} | {topics} |"
                )
            out.append(build_table(rows, lang))
            out.append("")

        out.append("")

    # Footer
    out.append("---\n")
    if lang == "en":
        out.append("**Legend**: ⚠️ = repo is archived. Stars are point-in-time. Topic tags are from GitHub.\n")
        out.append("**Maintenance**: Run `scripts/sync-stars.sh` to refresh public stars and both catalogs. Edit `data/manifest.json` to (re)classify or rewrite descriptions, then run `python3 scripts/build-readme.py`.\n")
    else:
        out.append("**图例**：⚠️ = 项目已被原作者 archive。Star 数为某时点快照。Topic 标签来自 GitHub。\n")
        out.append("**维护**：跑 `scripts/sync-stars.sh` 更新公开收藏和双语目录；编辑 `data/manifest.json` 调整分类或重写描述，再跑 `python3 scripts/build-readme.py`。\n")

    return "\n".join(out)


def main() -> None:
    check_coverage()
    inbox = ROOT / "inbox.md"
    write(inbox, review_queue(inbox.read_text(), MANIFEST))
    en = build_readme("en")
    zh = build_readme("zh")
    (ROOT / "README.md").write_text(en)
    (ROOT / "README.zh-CN.md").write_text(zh)
    print(f"Wrote README.md ({len(en):,} chars)")
    print(f"Wrote README.zh-CN.md ({len(zh):,} chars)")
    # Coverage stats per category
    idx = assignments_index()
    print("\nCoverage:")
    for cat in CATS:
        total = sum(len(v) for v in idx.get(cat["id"], {}).values())
        print(f"  {cat['emoji']} {cat['en']:48s} {total:>4d}")
    print(f"  {'TOTAL':>50s}  {len(MANIFEST):>4d}")


if __name__ == "__main__":
    main()
