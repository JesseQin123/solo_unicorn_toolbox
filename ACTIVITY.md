# How to read the activity snapshot · 活跃度说明

[English catalog](README.md) · [中文目录](README.zh-CN.md) · [Activity data](data/activity.json) · [Rules](scripts/priority.py)

This is a reading order for a public collection. Stars measure attention. Commits show changes on one branch. Neither measures adoption, safety, quality or permission to redistribute.

## Measurement

- The end date in the data file is inclusive, in UTC. The first snapshot ends on 2026-12-26. Its 7-day window starts on December 20 and its 28-day window on November 29. Stars were read at collection time and can change independently.
- Each row uses the upstream default branch at collection time. The latest column links to the observed head through the cutoff. The public [GitHub commits endpoint](https://docs.github.com/en/rest/commits/commits#list-commits) supplies the history. A push on another branch does not count. Both total columns include merges, bots and documentation.
- For filtering, inspect up to the most recent 600 commits in the 28-day window. Counts beyond that limit are paginated totals. Exclude merge commits and accounts tagged as bots or matching common bot names from the filtered sample. The resulting sample can still include automation. It is not a count of humans or features.
- Filtered commits and distinct authors are lower bounds for large repositories. Days count distinct dates with a qualifying commit. If all 600 recent commits cover fewer than four eligible dates, check up to ten additional commits at the end of each earlier week for one additional qualifying date per week. Those checks affect days only.
- A and B require at least 20 commits in 28 days and 3 in 7 days. The filtered sample needs 10 and 1 respectively, spanning at least four dates. A requires at least 10,000 stars when sampled. B includes smaller projects meeting the same activity test.
- C means other recent activity. R means no commits for 28 days. D indicates an archived repository, an explicit status note below or 90 days without a commit. The question mark denotes a missing or unverified snapshot. Stable documentation, books and finished libraries can remain useful even when quiet.

## Upstream status notes

These manual overrides take precedence over raw commit volume. Recheck the upstream README when changing them.

| Project | Reason |
|---|---|
| [Microsoft GraphRAG](https://github.com/microsoft/graphrag#readme) | Maintenance mode |
| [Khoj](https://github.com/khoj-ai/khoj#readme) | Maintenance mode |
| [FlashProve](https://github.com/anthropics/FlashProve#readme) | Research release, not maintained |
| [Anthropic prompting tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial#readme) | Upstream retired this teaching material |
| [OpenDuet](https://github.com/CopilotKit/OpenDuet#readme) | Development moved to OpenBot |
| [WeChat article exporter](https://github.com/wechat-article/wechat-article-exporter#readme) | Upstream ended maintenance |
| [EchoTrace](https://github.com/ycccccccy/echotrace#readme) | Upstream ended maintenance |
| [Haliax](https://github.com/marin-community/haliax#readme) | Development moved to the Marin repository |
| [Video Autopilot](https://github.com/Hao0321/video-autopilot-kit#readme) | Retired by its author |

## 中文说明

活跃度反映默认分支上的开发节奏。Star 代表历史关注度，无法据此推断付费用户、商业价值或产品可靠性。已归档、维护受限和长期安静的项目仍保留在原分类中。资料类内容请结合适用版本判断。

- 按 UTC 完整自然日计算，最近 7 天包含在 28 天内。原始总量包含合并、机器人和文档修改。使用提交者时间，不用仓库最后推送时间代替提交量。
- 对最近最多 600 条做去合并及可识别机器人过滤。超过 600 条时仍以分页核对原始总数，过滤后数量、作者数和活跃天数是下限。高度集中的样本另查前三周，每周最多补证一天。自动化账号仍可能漏识别。
- 首次核对把 1,046 条历史名称归为 990 组，旧名保存在 aliases 字段。原缓存没有编号，历史名称若被复用仍可能产生误差。15 组当时无法核实，保留旧记录并标记问号。无法访问不等于已删除。
- 周同步按仓库编号合并两个公开来源。新增项目先按关键词获得初步分类，标 △ 并进入待复核队列。请勿将无许可、限制性许可或涉及其他模型及素材的项目视为可直接商业分发。请回到各上游项目核对。

## Refresh

Weekly sync and activity sampling have different costs. Weekly sync rebuilds both catalogs from public stars. It does not run a full activity scan. The dated activity snapshot stays fixed until a maintainer refreshes it.

For a separate refresh, sync the public accounts first. With sufficient authenticated GitHub API quota run the following from the project root.

```sh
python3 scripts/refresh-activity.py
python3 scripts/build-readme.py
python3 -m unittest discover -s tests
```

Review all changes before committing. See [GitHub licensing guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) before adapting code.
