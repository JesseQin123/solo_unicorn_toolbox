# Inbox · 待分类 / Pending

> 从 Twitter / 小红书 / Slack / 聊天 / 任何地方看到的 GitHub 链接，先粘到这里。
> 处理完移除并合入 `data/manifest.json`，然后跑 `python3 scripts/build-readme.py`。
>
> Lines you paste here are picked up by `scripts/enrich-inbox.sh`, which calls
> `gh api repos/<owner>/<repo>` to fetch description / language / topics / stars.

## Pending

<!-- 格式建议（可选）：
- https://github.com/owner/repo  — 来源：@xxx 的推文 / 小红书 @yyy / 朋友推荐 — 备注：用来做 X
-->

<!-- 404 / 已下线 — 保留可见，便于将来确认 -->
- ~~https://github.com/AkoliteZA/hermes-agent-superpowers-chatgpt~~  — 来源：@GitTrend0x 推文 — ⚠️ 404 unavailable，作者已删除/改名

## 待复核 / Provisional classifications

Synced public repositories appear in both catalogs immediately. Review the provisional
entries below, edit the classification and Chinese description in the manifest, remove
the provisional flag and rebuild. Keep hand-written notes above these markers.

<!-- review:start -->
- https://github.com/a2ui-project/a2ui  — ai-agents
- https://github.com/agentthink/terratwin-skill  — skills-mcp
- https://github.com/andrewalumkal/VisualLearning.Skill  — skills-mcp
- https://github.com/bendlang/bend  — misc
- https://github.com/boraiks/illustrate  — skills-mcp
- https://github.com/cn-vhql/StoryCraft  — ai-agents
- https://github.com/data-privacy-stack/presidio  — misc
- https://github.com/DaxPerera/after-effects-mcp  — multimedia
- https://github.com/doorlessai/stickman-video-director  — multimedia
- https://github.com/EL4CTEO/blender-skills  — multimedia
- https://github.com/gaopengbin/geo-downloader  — misc
- https://github.com/goldmansachs/gs-quant  — finance-career
- https://github.com/google/filament  — misc
- https://github.com/google/magika  — misc
- https://github.com/google/meridian  — misc
- https://github.com/google/or-tools  — misc
- https://github.com/HarleyCoops/Math-To-Manim  — multimedia
- https://github.com/HKUDS/DeepTutor  — rag-kg-memory
- https://github.com/Jakeschincariol/youtube-agent-skill  — skills-mcp
- https://github.com/JesseQin123/solo_unicorn_toolbox  — tutorials
- https://github.com/meowsora/bloub  — multimedia
- https://github.com/microsoft/table-transformer  — multimedia
- https://github.com/modelscope/FunASR  — multimedia
- https://github.com/motiful/product-shots  — multimedia
- https://github.com/NVIDIA-NeMo/Curator  — backend-infra
- https://github.com/NVIDIA/cuopt  — misc
- https://github.com/NVIDIA/garak  — backend-infra
- https://github.com/NVIDIA/NeMo-Retriever  — misc
- https://github.com/NVlabs/nanolize  — multimedia
- https://github.com/openai/openai-live-esp32  — multimedia
- https://github.com/paperless-ngx/paperless-ngx  — multimedia
- https://github.com/petergpt/cpp-3d-styles  — multimedia
- https://github.com/pretzelai/openlingo  — misc
- https://github.com/RezAIT00/agent-demos  — ai-agents
- https://github.com/SourceWeft/SourceWeft  — rag-kg-memory
- https://github.com/tu95/Skypro  — browser-automation
- https://github.com/uber/ADR  — ai-agents
- https://github.com/yetone/alma  — ai-agents
<!-- review:end -->

## 处理记录 / Sweep history

- 2026-12-26 · Reconciled 1,046 cached names into 990 catalog entries.
  All 152 former gaps are classified or recorded as aliases.
  [Full earlier sync history and review notes](https://github.com/JesseQin123/solo_unicorn_toolbox/blob/bb82c62d4e1759924968b2b6ed42212b7affa99c/inbox.md)
  remain available in the preceding revision.
- `2026-05-08` · Twitter bookmarks 全量 sweep（@Jesse8868 账号下 9 个文件夹，共 217 条 bookmark）：
  - 第一轮（顶层 / All Bookmarks）→ 24 推文 → 44 个 GitHub repo（`data/twitter_finds.json`）
  - 第二轮（9 个文件夹合并）→ 5 推文 → 6 个 GitHub repo（`data/bookmarks_resolved.json`）
  - 累计 star + 入档 49 个 repo，`data/manifest.json` 从 446 → 486
  - 未抓到 GitHub 链接的 119 条主要为：DeepSeek/Claude 演示、推荐文章、视频、小红书内容、纯文字推文
