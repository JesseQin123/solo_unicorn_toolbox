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

## Newly starred (auto-appended by sync-stars.sh)

<!-- This section is appended to by scripts/sync-stars.sh when it detects new stars
     that aren't yet in data/manifest.json. Move them up into "Pending" once you
     decide where to file them. -->

## 处理记录 / Sweep history

- `2026-05-08` · Twitter bookmarks 全量 sweep（@Jesse8868 账号下 9 个文件夹，共 217 条 bookmark）：
  - 第一轮（顶层 / All Bookmarks）→ 24 推文 → 44 个 GitHub repo（`data/twitter_finds.json`）
  - 第二轮（9 个文件夹合并）→ 5 推文 → 6 个 GitHub repo（`data/bookmarks_resolved.json`）
  - 累计 star + 入档 49 个 repo，`data/manifest.json` 从 446 → 486
  - 未抓到 GitHub 链接的 119 条主要为：DeepSeek/Claude 演示、推荐文章、视频、小红书内容、纯文字推文


## Newly starred (overflow)

<!-- Top 20 were auto-classified. These 20 need manual review next run. -->
- https://github.com/vogtsw/boss-skills  — ⭐ 199 · Python · 老板.skills. 把老板炼入token，把生产力的解放留给自己。Alchemize your boss into a token, and keep the
- https://github.com/AxDSan/mnemosyne  — ⭐ 197 · Python · The Zero-Dependency, Sub-Millisecond AI Memory System for Hermes Agents
- https://github.com/alchaincyf/naval-skill  — ⭐ 146 ·  · 纳瓦尔.skill — Naval Ravikant的认知操作系统。由女娲.skill生成。
- https://github.com/alchaincyf/feynman-skill  — ⭐ 142 ·  · 费曼.skill — 理查德·费曼的认知操作系统。由女娲.skill生成。
- https://github.com/alchaincyf/karpathy-skill  — ⭐ 127 ·  · Andrej Karpathy的认知操作系统。不是语录合集，是可运行的思维框架。Made with 女娲.skill
- https://github.com/alchaincyf/zhang-yiming-skill  — ⭐ 99 ·  · 张一鸣的认知操作系统。不是语录合集，是可运行的思维框架。Made with 女娲.skill
- https://github.com/alchaincyf/taleb-skill  — ⭐ 76 ·  · 塔勒布.skill — Nassim Taleb的认知操作系统。由女娲.skill生成。
- https://github.com/YIKUAIBANZI/forge-skill  — ⭐ 72 · Python · 人格蒸馏引擎 · 蒸馏自己看清自己，蒸馏亲友留住余温与回声 · Claude Code Skill
- https://github.com/YourongZhou/chat_with_me  — ⭐ 57 · Python · 
- https://github.com/alchaincyf/paul-graham-skill  — ⭐ 53 ·  · Paul Graham的认知操作系统。不是语录合集，是可运行的思维框架。Made with 女娲.skill
- https://github.com/Abruptive/Ankh.md  — ⭐ 51 · Shell · A mysterious multi-agent swarm framework summoned by TAW Agent from 1971 to help
- https://github.com/Kori-x/hermes-dashboard  — ⭐ 47 · TypeScript · Dashboard for monitoring and managing Hermes agent sessions, tool usage, and act
- https://github.com/alchaincyf/mrbeast-skill  — ⭐ 42 · Python · MrBeast的内容创造操作系统。不是语录合集，是可运行的内容方法论。Made with 女娲.skill
- https://github.com/alchaincyf/ilya-sutskever-skill  — ⭐ 32 ·  · Ilya Sutskever的认知操作系统。不是语录合集，是可运行的思维框架。Made with 女娲.skill
- https://github.com/jtshow/Medusa  — ⭐ 22 · Rust · Medusa Skill Framework for AI Agents.
- https://github.com/xiaohei-info/oh-my-agent-skills  — ⭐ 14 · Python · Open-source bundle of agent methodologies and Hermes-compatible skills.
- https://github.com/GUNAASHRINM/Hermes-Agent-Wizard  — ⭐ 11 ·  · 🚀 Hermes Agent GUI Launcher 2026 – Windows & macOS 1-Click Setup Tool 🖱️
- https://github.com/xujfcn/crazyrouter-hermes  — ⭐ 5 · Shell · Use Hermes Agent (NousResearch) with Crazyrouter — 600+ AI models, 30-50% cheape
- https://github.com/wysie/drawthings-grpc-hermes-plugin  — ⭐ 4 · Python · Hermes Agent plugin for local Draw Things image generation via gRPC
- https://github.com/AlexanderWhitestone/hermes-dashboard-sovereign-ops  — ⭐ 3 · JavaScript · Sovereign Ops dashboard plugin + theme for Hermes Agent

## Auto-classified 2026-05-10

- https://github.com/KKKKhazix/khazix-skills  → skills-mcp/null

## Auto-classified 2026-05-08

- https://github.com/alchaincyf/nuwa-skill  → skills-mcp/N/A
- https://github.com/alchaincyf/zhangxuefeng-skill  → skills-mcp/N/A
- https://github.com/therealXiaomanChu/ex-skill  → skills-mcp/N/A
- https://github.com/1weiho/open-slide  → multimedia/documents-slides
- https://github.com/notdog1998/yourself-skill  → skills-mcp/N/A
- https://github.com/leilei926524-tech/anti-distill  → skills-mcp/N/A
- https://github.com/jinchenma94/bazi-skill  → skills-mcp/N/A
- https://github.com/DestinyLinker/MingLi-Bench  → misc/personal-projects
- https://github.com/yifanfeng97/Hyper-Extract  → rag-kg-memory/N/A
- https://github.com/alchaincyf/steve-jobs-skill  → skills-mcp/N/A
- https://github.com/alchaincyf/x-mentor-skill  → skills-mcp/N/A
- https://github.com/yaojingang/yao-open-skills  → skills-mcp/N/A
- https://github.com/FANzR-arch/Numerologist_skills  → misc/personal-projects
- https://github.com/kitfunso/hippo-memory  → rag-kg-memory/N/A
- https://github.com/awizemann/scarf  → ai-agents/openclaw-hermes
- https://github.com/alchaincyf/elon-musk-skill  → skills-mcp/N/A
- https://github.com/xr843/Master-skill  → skills-mcp/N/A
- https://github.com/alchaincyf/trump-skill  → skills-mcp/N/A
- https://github.com/alchaincyf/munger-skill  → skills-mcp/N/A
- https://github.com/Ming-H/yinyuan-skills  → skills-mcp/N/A

<!-- synced 2026-05-18T12:39:18Z -->
- https://github.com/QuantumNous/new-api  — ⭐ 34032 · Go · A unified AI model hub for aggregation & distribution. It supports cross-converting various LLMs into OpenAI-compatible, Claude-compatible, or Gemini-compatible formats. A centralized gateway for personal and enterprise model management. 🍥
- https://github.com/fathah/hermes-desktop  — ⭐ 5718 · TypeScript · Desktop Companion for Hermes Agent
- https://github.com/lissy93/dashy  — ⭐ 25185 · Vue · 🚀 A self-hostable personal dashboard built for you. Includes status-checking, widgets, themes, icon packs, a UI editor and tons more!
- https://github.com/vasu-devs/JustHireMe  — ⭐ 1742 · Python · Local-first AI job intelligence workbench for scraping roles, ranking fit, and generating tailored application materials.

<!-- synced 2026-05-18T12:39:24Z -->
- https://github.com/D4Vinci/Scrapling  — ⭐ 50905 · Python · 🕷️ An adaptive Web Scraping framework that handles everything from a single request to a full-scale crawl!
- https://github.com/MarquezProject/marquez  — ⭐ 2192 · Java · Collect, aggregate, and visualize a data ecosystem's metadata
- https://github.com/OpenLineage/OpenLineage  — ⭐ 2461 · Java · An Open Standard for lineage metadata collection
- https://github.com/airbytehq/airbyte  — ⭐ 21279 · Python · Open-source data movement for ELT pipelines and AI agents — from APIs, databases & files to warehouses, lakes, and AI applications. Both self-hosted and Cloud.
- https://github.com/fastino-ai/GLiNER2  — ⭐ 1530 · Python · Unified Schema-Based Information Extraction
- https://github.com/hasura/graphql-engine  — ⭐ 31966 · TypeScript · Blazing fast, instant realtime GraphQL APIs on all your data with fine grained access control, also trigger webhooks on database events.
- https://github.com/huangserva/3DCellForge  — ⭐ 2128 · JavaScript · AI-powered interactive 3D model generation, inspection, and presentation studio.
- https://github.com/lissy93/web-check  — ⭐ 33107 · TypeScript · 🕵️‍♂️ All-in-one OSINT tool for analysing any website
- https://github.com/moj-analytical-services/splink  — ⭐ 2156 · Python · Fast, accurate and scalable probabilistic data linkage with support for multiple SQL backends
- https://github.com/neo4j-labs/neosemantics  — ⭐ 932 · Java · Graph+Semantics: Import/Export RDF from Neo4j. SHACL Validation, Model mapping and more.... If you like it, please ★ ⇧
- https://github.com/ontop/ontop  — ⭐ 843 · Java · Ontop is a platform to query relational databases as Virtual RDF Knowledge Graphs using SPARQL
- https://github.com/safishamsi/graphify  — ⭐ 48971 · Python · AI coding assistant skill (Claude Code, Codex, OpenCode, Cursor, Gemini CLI, and more). Turn any folder of code, SQL schemas, R scripts, shell scripts, docs, papers, images, or videos into a queryable knowledge graph. App code + database schema + infrastructure in one graph.
- https://github.com/trinodb/trino  — ⭐ 12828 · Java · Official repository of Trino, the distributed SQL query engine for big data, formerly known as PrestoSQL (https://trino.io)
- https://github.com/zeroclaw-labs/zeroclaw  — ⭐ 31418 · Rust · Fast, small, and fully autonomous AI personal assistant infrastructure, ANY OS, ANY PLATFORM — deploy anywhere, swap anything 🦀

## Auto-classified 2026-05-18

- https://github.com/D4Vinci/Scrapling  → crawler-publish/crawler
- https://github.com/safishamsi/graphify  → skills-mcp/null
- https://github.com/QuantumNous/new-api  → backend-infra/llm-gateway
- https://github.com/lissy93/web-check  → misc/osint
- https://github.com/hasura/graphql-engine  → backend-infra/databases-analytics
- https://github.com/zeroclaw-labs/zeroclaw  → ai-agents/openclaw-hermes
- https://github.com/lissy93/dashy  → kb-productivity/dashboard
- https://github.com/airbytehq/airbyte  → backend-infra/databases-analytics
- https://github.com/trinodb/trino  → backend-infra/databases-analytics
- https://github.com/fathah/hermes-desktop  → ai-agents/openclaw-hermes
- https://github.com/OpenLineage/OpenLineage  → backend-infra/databases-analytics
- https://github.com/MarquezProject/marquez  → backend-infra/databases-analytics
- https://github.com/moj-analytical-services/splink  → backend-infra/databases-analytics
- https://github.com/huangserva/3DCellForge  → multimedia/image
- https://github.com/vasu-devs/JustHireMe  → finance-career/career
- https://github.com/fastino-ai/GLiNER2  → rag-kg-memory/null
- https://github.com/neo4j-labs/neosemantics  → rag-kg-memory/null
- https://github.com/ontop/ontop  → rag-kg-memory/null


## Auto-classified 2026-05-25

- https://github.com/affaan-m/ECC  → ai-agents/claude-code
- https://github.com/asgeirtj/system_prompts_leaks  → tutorials/awesome-lists
- https://github.com/HKUDS/CLI-Anything  → backend-infra/ai-toolkit
- https://github.com/colbymchenry/codegraph  → rag-kg-memory/null
- https://github.com/google/eng-practices  → tutorials/system-design
- https://github.com/OpenBMB/VoxCPM  → multimedia/audio
- https://github.com/waooAI/waoowaoo  → multimedia/video
- https://github.com/linyqh/NarratoAI  → multimedia/video
- https://github.com/HKUDS/ViMax  → multimedia/video
- https://github.com/modelscope/FunClip  → multimedia/video
- https://github.com/Forget-C/Jellyfish  → multimedia/video
- https://github.com/alecm20/story-flicks  → multimedia/video
- https://github.com/yaojingang/GEOFlow  → crawler-publish/publish
- https://github.com/shuyu-labs/BigBanana-AI-Director  → multimedia/video
- https://github.com/tukuaiai/tradecat-public  → finance-career/finance
- https://github.com/xhongc/ai_story  → multimedia/video
- https://github.com/xuanyustudio/LocalMiniDrama  → multimedia/video

<!-- synced 2026-06-01T15:28:40Z -->
- https://github.com/norahe0304-art/30x-growth-marketing-panel  — ⭐ 24 · Shell · AI Growth Marketing Expert Panel — 11 world-class experts distilled from 3,500+ YouTube videos. Claude Code Skill.
- https://github.com/p-e-w/heretic  — ⭐ 22933 · Python · Fully automatic censorship removal for language models
- https://github.com/tradecatlabs/tradecat-public  — ⭐ 952 · Python · 交易猫数据系统
- https://github.com/tradecatlabs/vibe-coding-cn  — ⭐ 14101 · Python · Vibe Coding 从入门到精通教程｜AI 结对编程工作流｜Prompt、Skill、Workflow、上下文管理、codex实战指南

<!-- synced 2026-06-01T15:28:47Z -->
- https://github.com/ConardLi/garden-skills  — ⭐ 6880 · CSS · ConardLi's open-source Skills collection, featuring web design, knowledge retrieval, image generation, and more.
- https://github.com/Donchitos/Claude-Code-Game-Studios  — ⭐ 20570 · Shell · Turn Claude Code into a full game dev studio — 49 AI agents, 72 workflow skills, and a complete coordination system mirroring real studio hierarchy.
- https://github.com/StarTrail-org/LEANN  — ⭐ 11845 · Python · [MLsys2026]: RAG on Everything with LEANN. Enjoy 97% storage savings while running a fast, accurate, and 100% private RAG application on your personal device.
- https://github.com/anthropics/financial-services  — ⭐ 29236 · Python · 
- https://github.com/greensock/gsap-skills  — ⭐ 7079 · — · Official AI skills for GSAP. These skills teach AI coding agents how to correctly use GSAP (GreenSock Animation Platform), including best practices, common animation patterns, and plugin usage.
- https://github.com/tradecatlabs/vibe-coding-cn  — ⭐ 14101 · Python · Vibe Coding 从入门到精通教程｜AI 结对编程工作流｜Prompt、Skill、Workflow、上下文管理、codex实战指南
- https://github.com/velobase/velobase-harness  — ⭐ 438 · TypeScript · From code to cash — open-source SaaS boilerplate with Stripe, affiliate, attribution & usage-based billing for AI apps. T3 stack + Next.js 16.

<!-- synced 2026-06-08T13:11:44Z -->
- https://github.com/ConardLi/garden-skills  — ⭐ 7562 · CSS · ConardLi's open-source Skills collection, featuring web design, knowledge retrieval, image generation, and more.
- https://github.com/Makisuo/maple  — ⭐ 1187 · TypeScript · OpenTelemetry observability platform
- https://github.com/VoltAgent/voltagent  — ⭐ 9472 · TypeScript · AI Agent Engineering Platform built on an Open Source TypeScript AI Agent Framework
- https://github.com/collabs-inc/collab-public  — ⭐ 2521 · TypeScript · Collaborator is a place to create with agents.
- https://github.com/mvanhorn/last30days-skill  — ⭐ 33175 · Python · AI agent skill that researches any topic across Reddit, X, YouTube, HN, Polymarket, and the web - then synthesizes a grounded summary
- https://github.com/norahe0304-art/30x-growth-marketing-panel  — ⭐ 24 · Shell · AI Growth Marketing Expert Panel — 11 world-class experts distilled from 3,500+ YouTube videos. Claude Code Skill.
- https://github.com/p-e-w/heretic  — ⭐ 23985 · Python · Fully automatic censorship removal for language models
- https://github.com/tradecatlabs/tradecat-public  — ⭐ 954 · Python · 交易猫数据系统
- https://github.com/tradecatlabs/vibe-coding-cn  — ⭐ 14514 · Python · Vibe Coding 从入门到精通教程｜AI 结对编程工作流｜Prompt、Skill、Workflow、上下文管理、codex实战指南

<!-- synced 2026-06-08T13:11:49Z -->
- https://github.com/AgentWrapper/agent-orchestrator  — ⭐ 7455 · TypeScript ·  Agentic orchestrator for parallel coding agents — plans tasks, spawns agents, and autonomously handles CI fixes, merge conflicts, and code reviews.
- https://github.com/ConardLi/garden-skills  — ⭐ 7562 · CSS · ConardLi's open-source Skills collection, featuring web design, knowledge retrieval, image generation, and more.
- https://github.com/Donchitos/Claude-Code-Game-Studios  — ⭐ 21154 · Shell · Turn Claude Code into a full game dev studio — 49 AI agents, 72 workflow skills, and a complete coordination system mirroring real studio hierarchy.
- https://github.com/FoundationAgents/MetaGPT  — ⭐ 68641 · Python · 🌟 The Multi-Agent Framework: First AI Software Company, Towards Natural Language Programming
- https://github.com/StarTrail-org/LEANN  — ⭐ 11895 · Python · [MLsys2026]: RAG on Everything with LEANN. Enjoy 97% storage savings while running a fast, accurate, and 100% private RAG application on your personal device.
- https://github.com/anthropics/financial-services  — ⭐ 30483 · Python · 
- https://github.com/greensock/gsap-skills  — ⭐ 8516 · — · Official AI skills for GSAP. These skills teach AI coding agents how to correctly use GSAP (GreenSock Animation Platform), including best practices, common animation patterns, and plugin usage.
- https://github.com/mvanhorn/last30days-skill  — ⭐ 33175 · Python · AI agent skill that researches any topic across Reddit, X, YouTube, HN, Polymarket, and the web - then synthesizes a grounded summary
- https://github.com/pewdiepie-archdaemon/odysseus  — ⭐ 62795 · Python · Self-hosted AI workspace. 
- https://github.com/tradecatlabs/vibe-coding-cn  — ⭐ 14514 · Python · Vibe Coding 从入门到精通教程｜AI 结对编程工作流｜Prompt、Skill、Workflow、上下文管理、codex实战指南
- https://github.com/velobase/velobase-harness  — ⭐ 475 · TypeScript · From code to cash — open-source SaaS boilerplate with Stripe, affiliate, attribution & usage-based billing for AI apps. T3 stack + Next.js 16.

## Auto-classified 2026-06-08

- https://github.com/norahe0304-art/30x-growth-marketing-panel  → skills-mcp/null
- https://github.com/p-e-w/heretic  → misc/osint
- https://github.com/tradecatlabs/tradecat-public  → finance-career/finance
- https://github.com/tradecatlabs/vibe-coding-cn  → tutorials/context-vibe
- https://github.com/ConardLi/garden-skills  → skills-mcp/null
- https://github.com/Donchitos/Claude-Code-Game-Studios  → ai-agents/claude-code
- https://github.com/StarTrail-org/LEANN  → rag-kg-memory/null
- https://github.com/anthropics/financial-services  → tutorials/llm-en
- https://github.com/greensock/gsap-skills  → skills-mcp/null
- https://github.com/velobase/velobase-harness  → backend-infra/auth-billing
- https://github.com/Makisuo/maple  → backend-infra/databases-analytics
- https://github.com/VoltAgent/voltagent  → ai-agents/agent-platforms
- https://github.com/collabs-inc/collab-public  → ai-agents/agent-platforms
- https://github.com/mvanhorn/last30days-skill  → skills-mcp/null
- https://github.com/AgentWrapper/agent-orchestrator  → ai-agents/multi-orchestration
- https://github.com/FoundationAgents/MetaGPT  → ai-agents/multi-orchestration
- https://github.com/pewdiepie-archdaemon/odysseus  → ai-agents/agent-platforms

## Auto-classified 2026-06-15

- https://github.com/orange2ai/renwei-writing  → skills-mcp/null  ⭐654 · jesseqin123
- https://github.com/chopratejas/headroom  → backend-infra/ai-toolkit  ⭐28.3k · jesseqin-kamiwaza
- https://github.com/joeseesun/qiaomu-goal-meta-skill  → skills-mcp/null  ⭐603 · jesseqin-kamiwaza
- https://github.com/muxuuu/serenity-skill  → finance-career/finance  ⭐2.3k · jesseqin-kamiwaza
- https://github.com/21st-dev/magic-mcp  → skills-mcp/null  ⭐5.1k · jesseqin-kamiwaza

<!-- synced 2026-06-15T15:20:24Z -->
- https://github.com/ALwrity/ALwrity  — ⭐ 1063 · Python · ALwrity - AI-first Digital Marketing Platform. AI Content Strategy and Planning, Multimodal content generation, Publishing, Analytics, AI SEO, Connect & Manage Social Accounts. Marketing OS - WIP

## Auto-classified 2026-06-16

- https://github.com/ALwrity/ALwrity  → finance-career/marketing-growth  ⭐1063 · Python

<!-- synced 2026-06-22T14:47:06Z -->
- https://github.com/DietrichGebert/ponytail  — ⭐ 48709 · JavaScript · Makes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote.
- https://github.com/Goekdeniz-Guelmez/MLX-LoRA-Studio  — ⭐ 185 · Swift · A native Mac App for LLM fine-tuning on Apple Silicon — fully on-device, fully open source.
- https://github.com/HuaizhengZhang/AI-Infra-from-Zero-to-Hero  — ⭐ 4128 · — · 🚀 Awesome System for Machine Learning ⚡️ AI System Papers and Industry Practice. ⚡️ System for Machine Learning, LLM (Large Language Model), GenAI (Generative AI). 🍻 OSDI, NSDI, SIGCOMM, SoCC, MLSys, etc. 🗃️ Llama3, Mistral, etc. 🧑‍💻 Video Tutorials. 
- https://github.com/MIT-MI/how2ai-course  — ⭐ 467 · SCSS · How to AI (Almost) Anything Course
- https://github.com/freestylefly/awesome-gpt-image-2  — ⭐ 7798 · JavaScript · Prompt as Code | GPT-Image2 工业级提示词引擎与模板库，470+ 个案例逆向工程，20+ 套工业级模板，并提炼出Skills，持续更新中
- https://github.com/jasontang-ai/Context-Engineering  — ⭐ 9104 · Python · "Context engineering is the delicate art and science of filling the context window with just the right information for the next step." — Andrej Karpathy. A frontier, first-principles handbook inspired by Karpathy and 3Blue1Brown for moving beyond prompt engineering to the wider discipline of context design, orchestration, and optimization.

<!-- synced 2026-06-22T14:47:10Z -->
- https://github.com/DeusData/codebase-memory-mcp  — ⭐ 11086 · C · High-performance code intelligence MCP server. Indexes codebases into a persistent knowledge graph — average repo in milliseconds. 158 languages, sub-ms queries, 99% fewer tokens. Single static binary, zero dependencies.
- https://github.com/DietrichGebert/ponytail  — ⭐ 48710 · JavaScript · Makes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote.
- https://github.com/Egonex-AI/Understand-Anything  — ⭐ 65947 · TypeScript · Graphs that teach > graphs that impress. Turn any code into an interactive knowledge graph you can explore, search, and ask questions about. Works with Claude Code, Codex, Cursor, Copilot, Gemini CLI, and more.
- https://github.com/EverMind-AI/EverOS  — ⭐ 8368 · Python · Self-evolving memory across Agent and platform. The one portable memory layer for every agent they use - Claude Code, Codex, OpenClaw, Hermes, and more
- https://github.com/Forsy-AI/agent-apprenticeship  — ⭐ 652 · — · The living ecosystem where AI agents learn from real-world work through iterative workflow loops, reusable experience, and collective training signal exchange.
- https://github.com/Thysrael/Horizon  — ⭐ 6955 · Python · 📡 Your own AI-powered news radar. Generates daily briefings in English & Chinese. | 用 AI 构建你专属的新闻雷达
- https://github.com/alibaba/open-code-review  — ⭐ 8423 · Go · Open-source & free — Battle-tested at Alibaba's scale. Hybrid architecture code review tool: deterministic pipelines + LLM Agent, precise line-level comments, built-in fine-tuned ruleset (NPE, thread-safety, XSS, SQL injection), OpenAI & Anthropic compatible.
- https://github.com/chatwoot/chatwoot  — ⭐ 33226 · Ruby · Open-source live-chat, email support, omni-channel desk. An alternative to Intercom, Zendesk, Salesforce Service Cloud etc. 🔥💬
- https://github.com/code-yeongyu/lazycodex  — ⭐ 1765 · TypeScript · The one and only agent harness for complex codebases. Project memory, planning, execution, and verified completion inside Codex.
- https://github.com/code-yeongyu/oh-my-openagent  — ⭐ 63236 · TypeScript · omo/lazycodex: The coding agent for tokenmaxxers;the one and only agent harness for complex codebases. For your Codex, for your OpenCode
- https://github.com/frappe/erpnext  — ⭐ 35953 · Python · Free and Open Source Enterprise Resource Planning (ERP)
- https://github.com/freeCodeCamp/freeCodeCamp  — ⭐ 450175 · TypeScript · freeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free.
- https://github.com/google-deepmind/science-skills  — ⭐ 2014 · Python · GDM Science Skills to speed up agentic scientific workflows with better grounding and higher token efficiency. Integrate insights from AlphaGenome, AFDB, UniProt and 30+ other databases and tools.
- https://github.com/headroomlabs-ai/headroom  — ⭐ 46418 · Python · Compress tool outputs, logs, files, and RAG chunks before they reach the LLM. 60-95% fewer tokens, same answers. Library, proxy, MCP server.
- https://github.com/microsoft/SkillOpt  — ⭐ 8726 · Python · SkillOpt is a text-space optimizer that trains reusable natural-language skills for frozen LLM agents through trajectory-driven edits, validation-gated updates, and deployable best_skill.md artifacts.
- https://github.com/opentsc/opentsc  — ⭐ 13 · Python · A private, offline 'second brain' for the people, projects, and decisions you juggle — and it keeps score of whether your judgment was right. 本地私密的人际情报与决策记忆系统。
- https://github.com/opentsc/tsc  — ⭐ 6 · — · The Thin-Shell Company: a whitepaper on running a large, self-evolving organization as one person with AI agents. 薄壳公司白皮书。
- https://github.com/staru09/open-paxel  — ⭐ 19 · Python · AI native open-source analyser for your coding patterns 
- https://github.com/steipete/agent-scripts  — ⭐ 5140 · Shell · Scripts for agents, shared between my repositories.
- https://github.com/trustgraph-ai/TrustGraph  — ⭐ 2214 · Python · Write context once. Run agents anywhere. Discover the power of holonic context graphs and dramatically reduce your token usage.

<!-- synced 2026-06-29T13:11:35Z -->
- https://github.com/DietrichGebert/ponytail  — ⭐ 66379 · JavaScript · Makes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote.
- https://github.com/Goekdeniz-Guelmez/MLX-LoRA-Studio  — ⭐ 228 · Swift · A native Mac App for LLM fine-tuning on Apple Silicon — fully on-device, fully open source.
- https://github.com/HuaizhengZhang/AI-Infra-from-Zero-to-Hero  — ⭐ 4153 · — · 🚀 Awesome System for Machine Learning ⚡️ AI System Papers and Industry Practice. ⚡️ System for Machine Learning, LLM (Large Language Model), GenAI (Generative AI). 🍻 OSDI, NSDI, SIGCOMM, SoCC, MLSys, etc. 🗃️ Llama3, Mistral, etc. 🧑‍💻 Video Tutorials. 
- https://github.com/MIT-MI/how2ai-course  — ⭐ 471 · SCSS · How to AI (Almost) Anything Course
- https://github.com/code-yeongyu/oh-my-openagent  — ⭐ 64142 · TypeScript · omo/lazycodex: The coding agent for tokenmaxxers;the one and only agent harness for complex codebases. For your Codex, for your OpenCode
- https://github.com/freestylefly/awesome-gpt-image-2  — ⭐ 8022 · JavaScript · Prompt as Code | GPT-Image2 工业级提示词引擎与模板库，470+ 个案例逆向工程，20+ 套工业级模板，并提炼出Skills，持续更新中
- https://github.com/jasontang-ai/Context-Engineering  — ⭐ 9127 · Python · "Context engineering is the delicate art and science of filling the context window with just the right information for the next step." — Andrej Karpathy. A frontier, first-principles handbook inspired by Karpathy and 3Blue1Brown for moving beyond prompt engineering to the wider discipline of context design, orchestration, and optimization.
- https://github.com/mnemosyne-oss/mnemosyne  — ⭐ 1327 · Python · The Zero-Dependency, Sub-Millisecond AI Memory System for Hermes Agents and Everyone Else!
- https://github.com/zerostaticthemes/square-ui  — ⭐ 5909 · TypeScript · Collection of beautifully crafted open-source layouts UI built with shadcn/ui.

<!-- synced 2026-06-29T13:11:39Z -->
- https://github.com/DeusData/codebase-memory-mcp  — ⭐ 20813 · C · High-performance code intelligence MCP server. Indexes codebases into a persistent knowledge graph — average repo in milliseconds. 158 languages, sub-ms queries, 99% fewer tokens. Single static binary, zero dependencies.
- https://github.com/DietrichGebert/ponytail  — ⭐ 66379 · JavaScript · Makes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote.
- https://github.com/Egonex-AI/Understand-Anything  — ⭐ 69123 · TypeScript · Graphs that teach > graphs that impress. Turn any code into an interactive knowledge graph you can explore, search, and ask questions about. Works with Claude Code, Codex, Cursor, Copilot, Gemini CLI, and more.
- https://github.com/EverMind-AI/EverOS  — ⭐ 9727 · Python · One portable memory layer for every AI agent: local-first, Markdown-native, user-owned, and self-evolving across apps, tools, and workflows.
- https://github.com/Forsy-AI/agent-apprenticeship  — ⭐ 1046 · — · The living ecosystem where AI agents run automated workflow loops on any task, improve through execution, and turn each run into reusable work experience + data to improve future agents.
- https://github.com/Thysrael/Horizon  — ⭐ 7586 · Python · 📡 Your own AI-powered news radar. Generates daily briefings in English & Chinese. | 用 AI 构建你专属的新闻雷达
- https://github.com/alibaba/open-code-review  — ⭐ 9576 · Go · Open-source & free — Battle-tested at Alibaba's scale. Hybrid architecture code review tool: deterministic pipelines + LLM Agent, precise line-level comments, built-in fine-tuned ruleset (NPE, thread-safety, XSS, SQL injection), OpenAI & Anthropic compatible.
- https://github.com/biolink/kgx  — ⭐ 175 · Python · KGX is a Python library for exchanging Knowledge Graphs
- https://github.com/calesthio/OpenMontage  — ⭐ 28051 · Python · World's first open-source, agentic video production system. 12 pipelines, 52 tools, 500+ agent skills. Turn your AI coding assistant into a full video production studio.
- https://github.com/chatwoot/chatwoot  — ⭐ 33717 · Ruby · Open-source live-chat, email support, omni-channel desk. An alternative to Intercom, Zendesk, Salesforce Service Cloud etc. 🔥💬
- https://github.com/code-yeongyu/lazycodex  — ⭐ 2147 · TypeScript · The one and only agent harness for complex codebases. Project memory, planning, execution, and verified completion inside Codex.
- https://github.com/code-yeongyu/oh-my-openagent  — ⭐ 64142 · TypeScript · omo/lazycodex: The coding agent for tokenmaxxers;the one and only agent harness for complex codebases. For your Codex, for your OpenCode
- https://github.com/dontbesilent2025/dbskill  — ⭐ 7153 · JavaScript · dontbesilent 的商业诊断 Skills
- https://github.com/frappe/erpnext  — ⭐ 36188 · Python · Free and Open Source Enterprise Resource Planning (ERP)
- https://github.com/freeCodeCamp/freeCodeCamp  — ⭐ 450723 · TypeScript · freeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free.
- https://github.com/google-deepmind/science-skills  — ⭐ 2119 · Python · GDM Science Skills to speed up agentic scientific workflows with better grounding and higher token efficiency. Integrate insights from AlphaGenome, AFDB, UniProt and 30+ other databases and tools.
- https://github.com/headroomlabs-ai/headroom  — ⭐ 53537 · Python · Compress tool outputs, logs, files, and RAG chunks before they reach the LLM. 60-95% fewer tokens, same answers. Library, proxy, MCP server.
- https://github.com/microsoft/SkillOpt  — ⭐ 9826 · Python · SkillOpt is a text-space optimizer that trains reusable natural-language skills for frozen LLM agents through trajectory-driven edits, validation-gated updates, and deployable best_skill.md artifacts.
- https://github.com/opensearch-project/OpenSearch  — ⭐ 13289 · Java · 🔎 Open source distributed and RESTful search engine.
- https://github.com/opentsc/opentsc  — ⭐ 28 · Python · A private, offline 'second brain' for the people, projects, and decisions you juggle — and it keeps score of whether your judgment was right. 本地私密的人际情报与决策记忆系统。
- https://github.com/opentsc/tsc  — ⭐ 11 · — · The Thin-Shell Company: a whitepaper on running a large, self-evolving organization as one person with AI agents. 薄壳公司白皮书。
- https://github.com/run-llama/llama_index  — ⭐ 50498 · Python · LlamaIndex is the leading document agent and OCR platform
- https://github.com/staru09/open-paxel  — ⭐ 20 · Python · AI native open-source analyser for your coding patterns 
- https://github.com/steipete/agent-scripts  — ⭐ 5210 · Shell · Scripts for agents, shared between my repositories.
- https://github.com/sumelabs/clawra  — ⭐ 2340 · TypeScript · Clawra - Openclaw as your companion
- https://github.com/vasturiano/3d-force-graph  — ⭐ 6166 · HTML · 3D force-directed graph component using ThreeJS/WebGL

## Newly starred (overflow) 2026-06-29

<!-- Top 20 were auto-classified. These 14 need manual review next run. -->
- https://github.com/steipete/agent-scripts  — ⭐ 5,210 · Shell · Scripts for agents, shared between my repositories.
- https://github.com/HuaizhengZhang/AI-Infra-from-Zero-to-Hero  — ⭐ 4,153 ·  · 🚀 Awesome System for Machine Learning ⚡️ AI System Papers and Industry Practice.
- https://github.com/sumelabs/clawra  — ⭐ 2,340 · TypeScript · Clawra - Openclaw as your companion
- https://github.com/trustgraph-ai/TrustGraph  — ⭐ 2,214 · Python · Write context once. Run agents anywhere. Discover the power of holonic context g
- https://github.com/code-yeongyu/lazycodex  — ⭐ 2,147 · TypeScript · The one and only agent harness for complex codebases. Project memory, planning, 
- https://github.com/google-deepmind/science-skills  — ⭐ 2,119 · Python · GDM Science Skills to speed up agentic scientific workflows with better groundin
- https://github.com/mnemosyne-oss/mnemosyne  — ⭐ 1,327 · Python · The Zero-Dependency, Sub-Millisecond AI Memory System for Hermes Agents and Ever
- https://github.com/Forsy-AI/agent-apprenticeship  — ⭐ 1,046 ·  · The living ecosystem where AI agents run automated workflow loops on any task, i
- https://github.com/MIT-MI/how2ai-course  — ⭐ 471 · SCSS · How to AI (Almost) Anything Course
- https://github.com/Goekdeniz-Guelmez/MLX-LoRA-Studio  — ⭐ 228 · Swift · A native Mac App for LLM fine-tuning on Apple Silicon — fully on-device, fully o
- https://github.com/biolink/kgx  — ⭐ 175 · Python · KGX is a Python library for exchanging Knowledge Graphs
- https://github.com/opentsc/opentsc  — ⭐ 28 · Python · A private, offline 'second brain' for the people, projects, and decisions you ju
- https://github.com/staru09/open-paxel  — ⭐ 20 · Python · AI native open-source analyser for your coding patterns 
- https://github.com/opentsc/tsc  — ⭐ 11 ·  · The Thin-Shell Company: a whitepaper on running a large, self-evolving organizat

## Auto-classified 2026-06-29

- https://github.com/freeCodeCamp/freeCodeCamp  → misc/education  ⭐450,723 · TypeScript
- https://github.com/Egonex-AI/Understand-Anything  → skills-mcp/null  ⭐69,123 · TypeScript
- https://github.com/DietrichGebert/ponytail  → ai-agents/generic  ⭐66,379 · JavaScript
- https://github.com/code-yeongyu/oh-my-openagent  → ai-agents/codex  ⭐64,142 · TypeScript
- https://github.com/headroomlabs-ai/headroom  → backend-infra/ai-toolkit  ⭐53,537 · Python
- https://github.com/run-llama/llama_index  → rag-kg-memory/null  ⭐50,498 · Python
- https://github.com/frappe/erpnext  → backend-infra/self-host  ⭐36,188 · Python
- https://github.com/chatwoot/chatwoot  → backend-infra/self-host  ⭐33,717 · Ruby
- https://github.com/calesthio/OpenMontage  → multimedia/video  ⭐28,051 · Python
- https://github.com/DeusData/codebase-memory-mcp  → skills-mcp/null  ⭐20,813 · C
- https://github.com/opensearch-project/OpenSearch  → backend-infra/databases-analytics  ⭐13,289 · Java
- https://github.com/microsoft/SkillOpt  → skills-mcp/null  ⭐9,826 · Python
- https://github.com/EverMind-AI/EverOS  → rag-kg-memory/null  ⭐9,727 · Python
- https://github.com/alibaba/open-code-review  → ai-agents/generic  ⭐9,576 · Go
- https://github.com/jasontang-ai/Context-Engineering  → tutorials/context-vibe  ⭐9,127 · Python
- https://github.com/freestylefly/awesome-gpt-image-2  → multimedia/image  ⭐8,022 · JavaScript
- https://github.com/Thysrael/Horizon  → kb-productivity/dashboard  ⭐7,586 · Python
- https://github.com/dontbesilent2025/dbskill  → skills-mcp/null  ⭐7,153 · JavaScript
- https://github.com/vasturiano/3d-force-graph  → frontend/components  ⭐6,166 · HTML
- https://github.com/zerostaticthemes/square-ui  → frontend/components  ⭐5,909 · TypeScript

<!-- synced 2026-07-06T12:53:40Z -->
- https://github.com/0xNyk/council-of-high-intelligence  — ⭐ 3351 · Shell · 18 AI personas deliberate your hardest decisions across multiple LLM providers. Structured multi-round deliberation, confidence-weighted verdicts, genuine model diversity. Install as a Claude Code plugin — one command: /council
- https://github.com/Goekdeniz-Guelmez/MLX-LoRA-Studio  — ⭐ 237 · Swift · A native Mac App for LLM fine-tuning on Apple Silicon — fully on-device, fully open source.
- https://github.com/GoogleCloudPlatform/knowledge-catalog  — ⭐ 6318 · HTML · Google Cloud Knowledge Catalog Tools and Samples
- https://github.com/HKUDS/OpenHarness  — ⭐ 14575 · Python · "OpenHarness: Open Agent Harness with a Built-in Personal Agent--Ohmo!"
- https://github.com/HuaizhengZhang/AI-Infra-from-Zero-to-Hero  — ⭐ 4162 · — · 🚀 Awesome System for Machine Learning ⚡️ AI System Papers and Industry Practice. ⚡️ System for Machine Learning, LLM (Large Language Model), GenAI (Generative AI). 🍻 OSDI, NSDI, SIGCOMM, SoCC, MLSys, etc. 🗃️ Llama3, Mistral, etc. 🧑‍💻 Video Tutorials. 
- https://github.com/LiuMengxuan04/shushu-internship-tool  — ⭐ 1694 · Python · 把岗位描述变项目，把项目变简历，把简历变面试。
- https://github.com/MIT-MI/how2ai-course  — ⭐ 474 · SCSS · How to AI (Almost) Anything Course
- https://github.com/MadsLorentzen/ai-job-search  — ⭐ 5968 · TypeScript · AI-powered job application framework built on Claude Code. Fork it, fill in your profile, and let Claude evaluate jobs, tailor CVs, write cover letters, and prepare you for interviews.
- https://github.com/MapleTechLabs/maple  — ⭐ 1512 · TypeScript · OpenTelemetry observability platform
- https://github.com/baojie/shiji-kb  — ⭐ 2215 · HTML · 
- https://github.com/binghe1980/cueflow  — ⭐ 14 · Swift · CueFlow (随读) — a notch-adjacent macOS teleprompter that listens as you read and auto-scrolls to follow you. 会听你朗读、自动跟随滚动的 Mac 刘海提词器。
- https://github.com/hasaneyldrm/exercises-dataset  — ⭐ 10090 · HTML · A comprehensive dataset of 433 fitness exercises. Each entry includes name, category, target muscle group, equipment, instructions, thumbnail image, and animation video.
- https://github.com/humanlayer/12-factor-agents  — ⭐ 23974 · TypeScript · What are the principles we can use to build LLM-powered software that is actually good enough to put in the hands of production customers?
- https://github.com/kyegomez/OpenMythos  — ⭐ 14629 · Python · A theoretical reconstruction of the Claude Mythos architecture, built from first principles using the available research literature.
- https://github.com/lanfuli/aleabito-serenity-skills  — ⭐ 85 · JavaScript · Claude/Codex agent skills distilled from @aleabitoreddit (Serenity)'s full public archive — track her, analyze like her, anticipate her next focus. Bilingual 中文/English.
- https://github.com/mnemosyne-oss/mnemosyne  — ⭐ 1414 · Python · The Zero-Dependency, Sub-Millisecond AI Memory System for Hermes Agents and Everyone Else!
- https://github.com/norahe0304-art/30x-video  — ⭐ 18 · TypeScript · Tell it what you want, get a video. Agency-grade marketing videos with auto-composed BGM and voice over.
- https://github.com/olaxbt/serenity-skill  — ⭐ 5 · Python · 
- https://github.com/rynfar/meridian  — ⭐ 1571 · TypeScript · Use your Claude Max subscription with OpenCode, Pi, Droid, Aider, Crush, Cline. Proxy that bridges Anthropic's official SDK to enable Claude Max in third-party tools.

<!-- synced 2026-07-06T12:53:43Z -->
- https://github.com/ATH-MaaS/Pixelle-Video  — ⭐ 24214 · Python · 🚀 AI 全自动短视频引擎 | AI Fully Automated Short Video Engine
- https://github.com/EKKOLearnAI/hermes-studio  — ⭐ 8867 · TypeScript · Web dashboard for Hermes Agent — multi-platform AI chat, session management, scheduled jobs, usage analytics 
- https://github.com/Forsy-AI/agent-apprenticeship  — ⭐ 1259 · Python · The living ecosystem where AI agents complete tasks through workflow loops, improve through iterative execution, are evaluated by mentor agents or humans in the loop, and turn completed work into reusable work experience and data to improve future agents.
- https://github.com/Graphify-Labs/graphify  — ⭐ 78457 · Python · AI coding assistant skill (Claude Code, Codex, OpenCode, Cursor, Gemini CLI, and more). Turn any folder of code, SQL schemas, R scripts, shell scripts, docs, papers, images, or videos into a queryable knowledge graph. App code + database schema + infrastructure in one graph.
- https://github.com/HKUDS/OpenOPC  — ⭐ 464 · Python · OpenOPC: Build Your Personal AI-Native Company — Self-Built, Self-Run, Self-Grown
- https://github.com/Renhuai123/ziwei-doushu  — ⭐ 2920 · TypeScript · 紫微斗数开源排盘引擎 — 基于倪海夏《天纪》体系，含完整排盘算法、四化系统、格局知识库、古籍原文数据
- https://github.com/biolink/kgx  — ⭐ 179 · Python · KGX is a Python library for exchanging Knowledge Graphs
- https://github.com/blader/humanizer  — ⭐ 27704 · — · Claude Code skill that removes signs of AI-generated writing from text
- https://github.com/code-yeongyu/lazycodex  — ⭐ 2468 · TypeScript · The one and only agent harness for complex codebases. Project memory, planning, execution, and verified completion inside Codex.
- https://github.com/facebook/astryx  — ⭐ 6263 · TypeScript · An open source design system that's fully customizable and agent ready
- https://github.com/google-deepmind/science-skills  — ⭐ 2251 · Python · GDM Science Skills to speed up agentic scientific workflows with better grounding and higher token efficiency. Integrate insights from AlphaGenome, AFDB, UniProt and 30+ other databases and tools.
- https://github.com/opentsc/opentsc  — ⭐ 30 · Python · A private, offline 'second brain' for the people, projects, and decisions you juggle — and it keeps score of whether your judgment was right. 本地私密的人际情报与决策记忆系统。
- https://github.com/opentsc/tsc  — ⭐ 11 · — · The Thin-Shell Company: a whitepaper on running a large, self-evolving organization as one person with AI agents. 薄壳公司白皮书。
- https://github.com/staru09/open-paxel  — ⭐ 23 · Python · AI native open-source analyser for your coding patterns 
- https://github.com/steipete/agent-scripts  — ⭐ 5250 · Shell · Scripts for agents, shared between my repositories.
- https://github.com/sumelabs/clawra  — ⭐ 2339 · TypeScript · Clawra - Openclaw as your companion

## Needs manual classification (2026-07-06)

- https://github.com/baojie/shiji-kb  — ⭐ 2,215 · HTML · (no description available)

## Newly starred (overflow) 2026-07-06

<!-- Top 20 were auto-classified. These 16 need manual review next run. -->
- https://github.com/LiuMengxuan04/shushu-internment-tool  — ⭐ 1,694 · Python · 把岗位描述变项目，把项目变简历，把简历变面试。
- https://github.com/rynfar/meridian  — ⭐ 1,571 · TypeScript · Use your Claude Max subscription with OpenCode, Pi, Droid, Aider, Crush, Cline. 
- https://github.com/MapleTechLabs/maple  — ⭐ 1,512 · TypeScript · OpenTelemetry observability platform
- https://github.com/mnemosyne-oss/mnemosyne  — ⭐ 1,414 · Python · The Zero-Dependency, Sub-Millisecond AI Memory System for Hermes Agents and Ever
- https://github.com/Forsy-AI/agent-apprenticeship  — ⭐ 1,259 · Python · The living ecosystem where AI agents complete tasks through workflow loops, impr
- https://github.com/MIT-MI/how2ai-course  — ⭐ 474 · SCSS · How to AI (Almost) Anything Course
- https://github.com/HKUDS/OpenOPC  — ⭐ 464 · Python · OpenOPC: Build Your Personal AI-Native Company — Self-Built, Self-Run, Self-Grow
- https://github.com/Goekdeniz-Guelmez/MLX-LoRA-Studio  — ⭐ 237 · Swift · A native Mac App for LLM fine-tuning on Apple Silicon — fully on-device, fully o
- https://github.com/biolink/kgx  — ⭐ 179 · Python · KGX is a Python library for exchanging Knowledge Graphs
- https://github.com/lanfuli/aleabito-serenity-skills  — ⭐ 85 · JavaScript · Claude/Codex agent skills distilled from @aleabitoreddit (Serenity)'s full publi
- https://github.com/opentsc/opentsc  — ⭐ 30 · Python · A private, offline 'second brain' for the people, projects, and decisions you ju
- https://github.com/staru09/open-paxel  — ⭐ 23 · Python · AI native open-source analyser for your coding patterns
- https://github.com/norahe0304-art/30x-video  — ⭐ 18 · TypeScript · Tell it what you want, get a video. Agency-grade marketing videos with auto-comp
- https://github.com/binghe1980/cueflow  — ⭐ 14 · Swift · CueFlow (随读) — a notch-adjacent macOS teleprompter that listens as you read and 
- https://github.com/opentsc/tsc  — ⭐ 11 · None · The Thin-Shell Company: a whitepaper on running a large, self-evolving organizat
- https://github.com/olaxbt/serenity-skill  — ⭐ 5 · Python · 

## Auto-classified 2026-07-06

- https://github.com/Graphify-Labs/graphify  → skills-mcp/null  ⭐78,457 · Python
- https://github.com/blader/humanizer  → skills-mcp/null  ⭐27,704 · 
- https://github.com/ATH-MaaS/Pixelle-Video  → multimedia/video  ⭐24,214 · Python
- https://github.com/humanlayer/12-factor-agents  → tutorials/llm-en  ⭐23,974 · TypeScript
- https://github.com/kyegomez/OpenMythos  → ai-agents/generic  ⭐14,629 · Python
- https://github.com/HKUDS/OpenHarness  → ai-agents/agent-platforms  ⭐14,575 · Python
- https://github.com/hasaneyldrm/exercises-dataset  → misc/lifestyle  ⭐10,090 · HTML
- https://github.com/EKKOLearnAI/hermes-studio  → ai-agents/openclaw-hermes  ⭐8,867 · TypeScript
- https://github.com/GoogleCloudPlatform/knowledge-catalog  → backend-infra/databases-analytics  ⭐6,318 · HTML
- https://github.com/facebook/astryx  → frontend/components  ⭐6,263 · TypeScript
- https://github.com/MadsLorentzen/ai-job-search  → finance-career/career  ⭐5,968 · TypeScript
- https://github.com/steipete/agent-scripts  → skills-mcp/null  ⭐5,250 · Shell
- https://github.com/HuaizhengZhang/AI-Infra-from-Zero-to-Hero  → tutorials/llm-en  ⭐4,162 · 
- https://github.com/0xNyk/council-of-high-intelligence  → skills-mcp/null  ⭐3,351 · Shell
- https://github.com/Renhuai123/ziwei-doushu  → misc/personal-projects  ⭐2,920 · TypeScript
- https://github.com/code-yeongyu/lazycodex  → ai-agents/codex  ⭐2,468 · TypeScript
- https://github.com/sumelabs/clawra  → ai-agents/openclaw-hermes  ⭐2,339 · TypeScript
- https://github.com/google-deepmind/science-skills  → skills-mcp/null  ⭐2,251 · Python
- https://github.com/trustgraph-ai/TrustGraph  → rag-kg-memory/null  ⭐2,214 · Python

<!-- synced 2026-07-13T12:11:32Z -->
- https://github.com/Goekdeniz-Guelmez/MLX-LoRA-Studio  — ⭐ 241 · Swift · A native Mac App for LLM fine-tuning on Apple Silicon — fully on-device, fully open source.
- https://github.com/Hao0321/video-autopilot-kit  — ⭐ 1203 · Python · Fill-in-your-own-data framework for YouTube / short-form video automation: CapCut JSON + ffmpeg tooling + an onboarding questionnaire. Ships with zero private data.
- https://github.com/LiuMengxuan04/shushu-internship-tool  — ⭐ 1735 · Python · 把岗位描述变项目，把项目变简历，把简历变面试。
- https://github.com/MIT-MI/how2ai-course  — ⭐ 477 · SCSS · How to AI (Almost) Anything Course
- https://github.com/MapleTechLabs/maple  — ⭐ 1525 · TypeScript · OpenTelemetry observability platform
- https://github.com/Younesfdj/gitfut  — ⭐ 2025 · TypeScript · Your GitHub stats, turned into a World-Cup-style player card 
- https://github.com/baojie/shiji-kb  — ⭐ 2295 · HTML · 
- https://github.com/binghe1980/cueflow  — ⭐ 14 · Swift · CueFlow (随读) — a notch-adjacent macOS teleprompter that listens as you read and auto-scrolls to follow you. 会听你朗读、自动跟随滚动的 Mac 刘海提词器。
- https://github.com/galacean/effects-runtime  — ⭐ 727 · TypeScript · It can load and render cool animation effects
- https://github.com/hugohe3/ppt-master  — ⭐ 38703 · Python · AI generates a real, editable PowerPoint from any document — native shapes & animations, editable charts & tables you can change the data on, speaker notes voiced as audio narration, and the option to follow your own .pptx template, not slide images · by Hugo He
- https://github.com/lanfuli/aleabito-serenity-skills  — ⭐ 89 · JavaScript · Claude/Codex agent skills distilled from @aleabitoreddit (Serenity)'s full public archive — track her, analyze like her, anticipate her next focus. Bilingual 中文/English.
- https://github.com/lemma-work/lemma-platform  — ⭐ 290 · Python · The open-source workspace where humans and AI agents work as one team.
- https://github.com/lipku/LiveTalking  — ⭐ 8384 · Python · Real time interactive streaming digital human
- https://github.com/louislam/uptime-kuma  — ⭐ 89072 · JavaScript · A fancy self-hosted monitoring tool
- https://github.com/macrozheng/mall  — ⭐ 84146 · Java · mall项目是一套电商系统，包括前台商城系统及后台管理系统，基于Spring Boot+MyBatis实现，采用Docker容器化部署。 前台商城系统包含首页门户、商品推荐、商品搜索、商品展示、购物车、订单流程、会员中心、客户服务、帮助中心等模块。 后台管理系统包含商品管理、订单管理、会员管理、促销管理、运营管理、内容管理、统计报表、财务管理、权限管理、设置等模块。
- https://github.com/mnemosyne-oss/mnemosyne  — ⭐ 1508 · Python · The Zero-Dependency, Sub-Millisecond AI Memory System for Hermes Agents and Everyone Else!
- https://github.com/mrbear1024/ai-content-kb  — ⭐ 100 · — · A review-first reference architecture for AI-assisted personal content knowledge systems
- https://github.com/norahe0304-art/30x-video  — ⭐ 54 · TypeScript · One URL in, an agency-grade launch video out. A Claude Code skill (Remotion + React) with a 16-law taste codex — 12 brands, 12 worlds, zero templates.
- https://github.com/olaxbt/serenity-skill  — ⭐ 5 · Python · 
- https://github.com/rynfar/meridian  — ⭐ 1657 · TypeScript · Use your Claude Max subscription with OpenCode, Pi, Droid, Aider, Crush, Cline. Proxy that bridges Anthropic's official SDK to enable Claude Max in third-party tools.
- https://github.com/xszyou/Fay  — ⭐ 13045 · Python · fay是一个帮助数字人（2.5d、3d、移动、pc、网页）或大语言模型（openai兼容、deepseek）连通业务系统的agent框架。

<!-- synced 2026-07-13T12:11:36Z -->
- https://github.com/Forsy-AI/agent-apprenticeship  — ⭐ 1315 · Python · The living ecosystem where AI agents complete tasks through workflow loops, improve through iterative execution, are evaluated by mentor agents or humans in the loop, and turn completed work into reusable work experience and data to improve future agents.
- https://github.com/HKUDS/OpenOPC  — ⭐ 713 · Python · OpenOPC: Build Your Personal AI-Native Company — Self-Built, Self-Run, Self-Grown
- https://github.com/HKUDS/OpenSpace  — ⭐ 6720 · Python · "OpenSpace: The Quality-First Skill Hub for AI Agents" -- https://open-space.cloud/
- https://github.com/MengTo/Skills  — ⭐ 2006 · Python · Agent skills for designers and builders using Codex, Claude, Cursor, and other AI coding agents
- https://github.com/Sjj1024/PakePlus  — ⭐ 13652 · HTML · Turn any webpage/HTML/Vue/React and so on into desktop and mobile app under 5M with easy in few minutes. 轻松将任意网站/HTML/Vue/React等项目构建为轻量级(小于5M)多端桌面应用和手机应用仅需几分钟. https://ppofficial.netlify.app
- https://github.com/anthropics/claude-cookbooks  — ⭐ 48709 · Jupyter Notebook · A collection of notebooks/recipes showcasing some fun and effective ways of using Claude.
- https://github.com/biolink/kgx  — ⭐ 181 · Python · KGX is a Python library for exchanging Knowledge Graphs
- https://github.com/electron/electron  — ⭐ 121986 · C++ · :electron: Build cross-platform desktop apps with JavaScript, HTML, and CSS
- https://github.com/emilkowalski/skills  — ⭐ 12030 · — · Skills for Design Engineers.
- https://github.com/fqscfqj/Y2A-Auto  — ⭐ 1647 · Python · YouTube到AcFun和bilibili自动化搬运工具，支持AI翻译、字幕生成、内容审核、智能监控
- https://github.com/iOfficeAI/OfficeCLI  — ⭐ 15850 · C# · OfficeCLI is the first and best Office suite  purpose-built for AI agents to read, edit, and automate Word, Excel, and PowerPoint files. Free, open-source, single binary, no Office installation required.
- https://github.com/kangarooking/cangjie-skill  — ⭐ 2688 · Python · 把书、长视频、播客等高价值内容蒸馏成可执行的 Agent Skills
- https://github.com/lesliebiubiubiu/agent-context-kb-skill  — ⭐ 5 · Python · Lightweight, agent-facing routed knowledge base skill that gives coding agents durable project memory.
- https://github.com/lyon-industries/graphrag-workbench  — ⭐ 710 · TypeScript · Interactive 3D visualization of knowledge graphs generated by Microsoft GraphRAG. Explore entities, relationships, and communities with immersive visual analytics.
- https://github.com/opentsc/opentsc  — ⭐ 31 · Python · A private, offline 'second brain' for the people, projects, and decisions you juggle — and it keeps score of whether your judgment was right. 本地私密的人际情报与决策记忆系统。
- https://github.com/opentsc/tsc  — ⭐ 12 · — · The Thin-Shell Company: a whitepaper on running a large, self-evolving organization as one person with AI agents. 薄壳公司白皮书。
- https://github.com/qbdx-hub/sunzi-bingfa-skill  — ⭐ 2 · — · AI skill pack distilled from Sunzi Bingfa for strategy and decision making.
- https://github.com/staru09/open-paxel  — ⭐ 24 · Python · AI native open-source analyser for your coding patterns 

## Auto-classified 2026-07-13

- https://github.com/electron/electron  → frontend/desktop  ⭐121,986 · C++
- https://github.com/louislam/uptime-kuma  → backend-infra/self-host  ⭐89,072 · JavaScript
- https://github.com/macrozheng/mall  → backend-infra/self-host  ⭐84,146 · Java
- https://github.com/anthropics/claude-cookbooks  → tutorials/llm-en  ⭐48,709 · Jupyter Notebook
- https://github.com/hugohe3/ppt-master  → multimedia/documents-slides  ⭐38,703 · Python
- https://github.com/iOfficeAI/OfficeCLI  → skills-mcp/null  ⭐15,850 · C#
- https://github.com/Sjj1024/PakePlus  → frontend/desktop  ⭐13,652 · HTML
- https://github.com/xszyou/Fay  → ai-agents/agent-platforms  ⭐13,045 · Python
- https://github.com/emilkowalski/skills  → skills-mcp/null  ⭐12,030 · 
- https://github.com/lipku/LiveTalking  → multimedia/video  ⭐8,384 · Python
- https://github.com/HKUDS/OpenSpace  → skills-mcp/null  ⭐6,720 · Python
- https://github.com/kangarooking/cangjie-skill  → skills-mcp/null  ⭐2,688 · Python
- https://github.com/Younesfdj/gitfut  → misc/personal-projects  ⭐2,025 · TypeScript
- https://github.com/MengTo/Skills  → skills-mcp/null  ⭐2,006 · Python
- https://github.com/LiuMengxuan04/shushu-internship-tool  → finance-career/career  ⭐1,735 · Python
- https://github.com/rynfar/meridian  → backend-infra/llm-gateway  ⭐1,657 · TypeScript
- https://github.com/fqscfqj/Y2A-Auto  → crawler-publish/publish  ⭐1,647 · Python
- https://github.com/mnemosyne-oss/mnemosyne  → rag-kg-memory/null  ⭐1,508 · Python
- https://github.com/Forsy-AI/agent-apprenticeship  → ai-agents/multi-orchestration  ⭐1,315 · Python
- https://github.com/Hao0321/video-autopilot-kit  → multimedia/video  ⭐1,203 · Python

## Needs manual classification (2026-07-13)

- https://github.com/baojie/shiji-kb  — ⭐ 2,295 · HTML · (no description available)

## Newly starred (overflow) 2026-07-13

<!-- Top 20 were auto-classified. These 17 need manual review next run. -->
- https://github.com/galacean/effects-runtime  — ⭐ 727 · TypeScript · It can load and render cool animation effects
- https://github.com/HKUDS/OpenOPC  — ⭐ 713 · Python · OpenOPC: Build Your Personal AI-Native Company — Self-Built, Self-Run, Self-Grow
- https://github.com/lyon-industries/graphrag-workbench  — ⭐ 710 · TypeScript · Interactive 3D visualization of knowledge graphs generated by Microsoft GraphRAG
- https://github.com/MIT-MI/how2ai-course  — ⭐ 477 · SCSS · How to AI (Almost) Anything Course
- https://github.com/lemma-work/lemma-platform  — ⭐ 290 · Python · The open-source workspace where humans and AI agents work as one team.
- https://github.com/Goekdeniz-Guelmez/MLX-LoRA-Studio  — ⭐ 241 · Swift · A native Mac App for LLM fine-tuning on Apple Silicon — fully on-device, fully o
- https://github.com/biolink/kgx  — ⭐ 181 · Python · KGX is a Python library for exchanging Knowledge Graphs
- https://github.com/mrbear1024/ai-content-kb  — ⭐ 100 · A review-first reference architecture for AI-assisted personal content knowledge
- https://github.com/lanfuli/aleabito-serenity-skills  — ⭐ 89 · JavaScript · Claude/Codex agent skills distilled from @aleabitoreddit (Serenity)'s full publi
- https://github.com/norahe0304-art/30x-video  — ⭐ 54 · TypeScript · One URL in, an agency-grade launch video out. A Claude Code skill
- https://github.com/opentsc/opentsc  — ⭐ 31 · Python · A private, offline 'second brain' for the people, projects, and decisions you ju
- https://github.com/staru09/open-paxel  — ⭐ 24 · Python · AI native open-source analyser for your coding patterns
- https://github.com/binghe1980/cueflow  — ⭐ 14 · Swift · CueFlow (随读) — a notch-adjacent macOS teleprompter that listens as you read and 
- https://github.com/opentsc/tsc  — ⭐ 12 · The Thin-Shell Company: a whitepaper on running a large, self-evolving organizat
- https://github.com/olaxbt/serenity-skill  — ⭐ 5 · Python · 
- https://github.com/lesliebiubiubiu/agent-context-kb-skill  — ⭐ 5 · Python · Lightweight, agent-facing routed knowledge base skill that gives coding agents d
- https://github.com/qbdx-hub/sunzi-bingfa-skill  — ⭐ 2 · AI skill pack distilled from Sunzi Bingfa for strategy and decision making.

<!-- synced 2026-07-20T11:50:11Z -->
- https://github.com/Goekdeniz-Guelmez/MLX-LoRA-Studio  — ⭐ 250 · Swift · A native Mac App for LLM fine-tuning on Apple Silicon — fully on-device, fully open source.
- https://github.com/MIT-MI/how2ai-course  — ⭐ 479 · SCSS · How to AI (Almost) Anything Course
- https://github.com/MapleTechLabs/maple  — ⭐ 1539 · TypeScript · OpenTelemetry observability platform
- https://github.com/baojie/shiji-kb  — ⭐ 2342 · HTML · 
- https://github.com/binghe1980/cueflow  — ⭐ 14 · Swift · CueFlow (随读) — a notch-adjacent macOS teleprompter that listens as you read and auto-scrolls to follow you. 会听你朗读、自动跟随滚动的 Mac 刘海提词器。
- https://github.com/bojieli/ai-agent-book  — ⭐ 8724 · Python · 《深入理解 AI Agent：设计原理与工程实践》（李博杰 著）开源主仓库：全书正文、编译版 PDF 与按章配套代码
- https://github.com/galacean/effects-runtime  — ⭐ 735 · TypeScript · It can load and render cool animation effects
- https://github.com/lanfuli/aleabito-serenity-skills  — ⭐ 92 · JavaScript · Claude/Codex agent skills distilled from @aleabitoreddit (Serenity)'s full public archive — track her, analyze like her, anticipate her next focus. Bilingual 中文/English.
- https://github.com/lemma-work/lemma-platform  — ⭐ 331 · Python · The open-source workspace where humans and AI agents work as one team.
- https://github.com/luongnv89/claude-howto  — ⭐ 40035 · Python · A visual, example-driven guide to Claude Code — from basic concepts to advanced agents, with copy-paste templates that bring immediate value.
- https://github.com/mrbear1024/ai-content-kb  — ⭐ 111 · — · A review-first reference architecture for AI-assisted personal content knowledge systems
- https://github.com/norahe0304-art/30x-video  — ⭐ 60 · TypeScript · One URL in, an agency-grade launch video out. A Claude Code skill (Remotion + React) with a 16-law taste codex — 12 brands, 12 worlds, zero templates.
- https://github.com/olaxbt/serenity-skill  — ⭐ 5 · Python · 

<!-- synced 2026-07-20T11:50:15Z -->
- https://github.com/GiovanniPasq/agentic-rag-for-dummies  — ⭐ 3768 · Jupyter Notebook · A modular Agentic RAG built with LangGraph — learn Retrieval-Augmented Generation Agents in minutes.
- https://github.com/HKUDS/OpenOPC  — ⭐ 924 · Python · OpenOPC: Build Your Personal AI-Native Company — Self-Built, Self-Run, Self-Grown
- https://github.com/INCATools/ontology-development-kit  — ⭐ 348 · Dockerfile · Ontology lifecycle management
- https://github.com/KRR-Oxford/DeepOnto  — ⭐ 303 · Python · A package for ontology engineering with deep learning and language models.
- https://github.com/MaibornWolff/codecharta  — ⭐ 477 · TypeScript · CodeCharta is a visualization tool that transforms complex software architecture and code metrics into interactive, customizable visual maps, empowering everyone to communicate and analyze your codebase. Improve code quality, maintainability, and architectural decisions
- https://github.com/RyanCodrai/turbovec  — ⭐ 13612 · Python · A vector index built on TurboQuant, written in Rust with Python bindings
- https://github.com/Zleap-AI/SAG  — ⭐ 2171 · TypeScript · Where knowledge becomes a universe
- https://github.com/biolink/kgx  — ⭐ 182 · Python · KGX is a Python library for exchanging Knowledge Graphs
- https://github.com/braedonsaunders/codeflow  — ⭐ 4631 · HTML · Paste any GitHub URL → interactive architecture map. See how files connect, find what breaks if you change something. No install, no accounts — runs entirely in your browser.
- https://github.com/diet103/claude-code-infrastructure-showcase  — ⭐ 9927 · TypeScript · Examples of my Claude Code infrastructure with skill auto-activation, hooks, and agents
- https://github.com/edmcouncil/fibo  — ⭐ 630 · Shell · The Financial Industry Business Ontology (FIBO) defines the sets of things that are of interest in financial business applications and the ways that those things can relate to one another. In this way, FIBO can give meaning to any data (e.g., spreadsheets, relational databases, XML documents) that describe the business of finance.
- https://github.com/huangyun101/AI-Business-Hunter  — ⭐ 120 · — · 分享一些用 AI 来变现的小生意
- https://github.com/lesliebiubiubiu/agent-context-kb-skill  — ⭐ 7 · Python · Lightweight, agent-facing routed knowledge base skill that gives coding agents durable project memory.
- https://github.com/lyon-industries/graphrag-workbench  — ⭐ 711 · TypeScript · Interactive 3D visualization of knowledge graphs generated by Microsoft GraphRAG. Explore entities, relationships, and communities with immersive visual analytics.
- https://github.com/odysseus-dev/odysseus  — ⭐ 83314 · Python · Self-hosted AI workspace. 
- https://github.com/opentsc/opentsc  — ⭐ 31 · Python · A private, offline 'second brain' for the people, projects, and decisions you juggle — and it keeps score of whether your judgment was right. 本地私密的人际情报与决策记忆系统。
- https://github.com/opentsc/tsc  — ⭐ 12 · — · The Thin-Shell Company: a whitepaper on running a large, self-evolving organization as one person with AI agents. 薄壳公司白皮书。
- https://github.com/palemoky/chinese-poetry-api  — ⭐ 1959 · Go · 📜 诗泉：高性能中国古诗词 API 服务
- https://github.com/qbdx-hub/sunzi-bingfa-skill  — ⭐ 6 · — · AI skill pack distilled from Sunzi Bingfa for strategy and decision making.
- https://github.com/ray-r-ren/agent-apprenticeship  — ⭐ 1321 · Python · The living ecosystem where AI agents complete tasks through workflow loops, improve through iterative execution, are evaluated by mentor agents or humans in the loop, and turn completed work into reusable work experience and data to improve future agents.
- https://github.com/semantica-agi/semantica  — ⭐ 1416 · Python · Semantica  • Build AI systems that can explain, trace, and justify every decision. Knowledge graphs, context graphs, reasoning engines, provenance, and governance for production AI.
- https://github.com/staru09/open-paxel  — ⭐ 24 · Python · AI native open-source analyser for your coding patterns 
- https://github.com/xai-org/grok-build  — ⭐ 20530 · Rust · SpaceXAI's coding agent harness and TUI. Fullscreen, mouse interactive, extensible.

## Auto-classified 2026-07-20

- https://github.com/odysseus-dev/odysseus  → ai-agents/agent-platforms  ⭐83,314 · Python
- https://github.com/luongnv89/claude-howto  → tutorials/llm-en  ⭐40,035 · Python
- https://github.com/xai-org/grok-build  → ai-agents/agent-platforms  ⭐20,530 · Rust
- https://github.com/RyanCodrai/turbovec  → backend-infra/databases-analytics  ⭐13,612 · Python
- https://github.com/diet103/claude-code-infrastructure-showcase  → ai-agents/claude-code  ⭐9,927 · TypeScript
- https://github.com/bojieli/ai-agent-book  → tutorials/llm-cn  ⭐8,724 · Python
- https://github.com/braedonsaunders/codeflow  → rag-kg-memory/null  ⭐4,631 · HTML
- https://github.com/GiovanniPasq/agentic-rag-for-dummies  → tutorials/llm-en  ⭐3,768 · Jupyter Notebook
- https://github.com/Zleap-AI/SAG  → rag-kg-memory/null  ⭐2,171 · TypeScript
- https://github.com/palemoky/chinese-poetry-api  → misc/personal-projects  ⭐1,959 · Go
- https://github.com/MapleTechLabs/maple  → backend-infra/databases-analytics  ⭐1,539 · TypeScript
- https://github.com/semantica-agi/semantica  → rag-kg-memory/null  ⭐1,416 · Python
- https://github.com/ray-r-ren/agent-apprenticeship  → ai-agents/multi-orchestration  ⭐1,321 · Python
- https://github.com/HKUDS/OpenOPC  → ai-agents/agent-platforms  ⭐924 · Python
- https://github.com/galacean/effects-runtime  → frontend/components  ⭐735 · TypeScript
- https://github.com/lyon-industries/graphrag-workbench  → rag-kg-memory/null  ⭐711 · TypeScript
- https://github.com/edmcouncil/fibo  → finance-career/finance  ⭐630 · Shell
- https://github.com/MIT-MI/how2ai-course  → tutorials/llm-en  ⭐479 · SCSS
- https://github.com/MaibornWolff/codecharta  → rag-kg-memory/null  ⭐477 · TypeScript
- https://github.com/INCATools/ontology-development-kit  → rag-kg-memory/null  ⭐348 · Dockerfile

## Needs manual classification (2026-07-20)

- https://github.com/baojie/shiji-kb  — ⭐ 2,342 · HTML · (no description available — recurring, needs manual review)

## Newly starred (overflow) 2026-07-20

<!-- Top 20 were auto-classified. These 15 need manual review next run. -->
- https://github.com/lemma-work/lemma-platform  — ⭐ 331 · Python · The open-source workspace where humans and AI agents work as one team.
- https://github.com/KRR-Oxford/DeepOnto  — ⭐ 303 · Python · A package for ontology engineering with deep learning and language models.
- https://github.com/Goekdeniz-Guelmez/MLX-LoRA-Studio  — ⭐ 250 · Swift · A native Mac App for LLM fine-tuning on Apple Silicon — fully on-device, fully open source.
- https://github.com/biolink/kgx  — ⭐ 182 · Python · KGX is a Python library for exchanging Knowledge Graphs
- https://github.com/huangyun101/AI-Business-Hunter  — ⭐ 120 · — · 分享一些用 AI 来变现的小生意
- https://github.com/mrbear1024/ai-content-kb  — ⭐ 111 · — · A review-first reference architecture for AI-assisted personal content knowledge systems
- https://github.com/lanfuli/aleabito-serenity-skills  — ⭐ 92 · JavaScript · Claude/Codex agent skills distilled from @aleabitoreddit (Serenity)'s full public archive
- https://github.com/norahe0304-art/30x-video  — ⭐ 60 · TypeScript · One URL in, an agency-grade launch video out. A Claude Code skill (Remotion + React)
- https://github.com/opentsc/opentsc  — ⭐ 31 · Python · A private, offline 'second brain' for people, projects, and decisions you juggle
- https://github.com/staru09/open-paxel  — ⭐ 24 · Python · AI native open-source analyser for your coding patterns
- https://github.com/binghe1980/cueflow  — ⭐ 14 · Swift · CueFlow (随读) — a notch-adjacent macOS teleprompter that listens as you read and auto-scrolls
- https://github.com/opentsc/tsc  — ⭐ 12 · — · The Thin-Shell Company: a whitepaper on running a large, self-evolving organization
- https://github.com/lesliebiubiubiu/agent-context-kb-skill  — ⭐ 7 · Python · Lightweight, agent-facing routed knowledge base skill
- https://github.com/qbdx-hub/sunzi-bingfa-skill  — ⭐ 6 · — · AI skill pack distilled from Sunzi Bingfa for strategy and decision making.
- https://github.com/olaxbt/serenity-skill  — ⭐ 5 · Python · (no description)

<!-- synced 2026-07-27T12:30:19Z -->
- https://github.com/Goekdeniz-Guelmez/MLX-LoRA-Studio  — ⭐ 250 · Swift · A native Mac App for LLM fine-tuning on Apple Silicon — fully on-device, fully open source.
- https://github.com/HKUDS/AgentSpace  — ⭐ 862 · TypeScript · "AgentSpace: Human + Agents. One Team. One Workspace"
- https://github.com/OpenBMB/StaffDeck  — ⭐ 1065 · Python · Enterprise Digital Employee Platform
- https://github.com/OpenMinis/OpenMinis  — ⭐ 2112 · Swift · OpenMinis — The AI Agent app across platforms. Fully free and open source.
- https://github.com/autodesk-platform-services/aps-sample-mcp-server-revit-automation  — ⭐ 9 · C# · Sample MCP server to automate Revit via Automation API using SSA
- https://github.com/baojie/shiji-kb  — ⭐ 2366 · HTML · 
- https://github.com/binghe1980/cueflow  — ⭐ 14 · Swift · CueFlow (随读) — a notch-adjacent macOS teleprompter that listens as you read and auto-scrolls to follow you. 会听你朗读、自动跟随滚动的 Mac 刘海提词器。
- https://github.com/lanfuli/aleabito-serenity-skills  — ⭐ 92 · JavaScript · Claude/Codex agent skills distilled from @aleabitoreddit (Serenity)'s full public archive — track her, analyze like her, anticipate her next focus. Bilingual 中文/English.
- https://github.com/lemma-work/lemma-platform  — ⭐ 350 · Python · The open-source workspace where humans and AI agents work as one team.
- https://github.com/mrbear1024/ai-content-kb  — ⭐ 114 · — · A review-first reference architecture for AI-assisted personal content knowledge systems
- https://github.com/norahe0304-art/30x-video  — ⭐ 61 · TypeScript · One URL in, an agency-grade launch video out. A Claude Code skill (Remotion + React) with a 16-law taste codex — 12 brands, 12 worlds, zero templates.
- https://github.com/olaxbt/serenity-skill  — ⭐ 5 · Python · 
- https://github.com/zhayujie/CowAgent  — ⭐ 46151 · Python · Open-source super AI assistant & Agent Harness. Plans tasks, runs tools and skills, self-evolves with memory and knowledge. Multi-model, multi-channel. Lightweight, extensible, one-line install. (formerly chatgpt-on-wechat)

<!-- synced 2026-07-27T12:30:23Z -->
- https://github.com/FlagOpen/FlagEmbedding  — ⭐ 11990 · Python · Retrieval and Retrieval-augmented LLMs
- https://github.com/FoundationAgents/OpenManus  — ⭐ 57710 · Python · No fortress, purely open ground.  OpenManus is Coming.
- https://github.com/JerBouma/FinanceDatabase  — ⭐ 8263 · Python · This is a database of 300.000+ symbols containing Equities, ETFs, Funds, Indices, Currencies, Cryptocurrencies and Money Markets.
- https://github.com/KRR-Oxford/DeepOnto  — ⭐ 309 · Python · A package for ontology engineering with deep learning and language models.
- https://github.com/OpenBMB/PilotDeck  — ⭐ 3895 · TypeScript · Task-oriented AI Agent productivity platform
- https://github.com/OpenBMB/StaffDeck  — ⭐ 1065 · Python · Enterprise Digital Employee Platform
- https://github.com/OpenBMB/UltraRAG  — ⭐ 5664 · Python · A Low-Code MCP Framework for Building Complex and Innovative RAG Pipelines
- https://github.com/biolink/kgx  — ⭐ 183 · Python · KGX is a Python library for exchanging Knowledge Graphs
- https://github.com/block/buzz  — ⭐ 14171 · Rust · A hive mind communication platform
- https://github.com/hacksider/Deep-Live-Cam  — ⭐ 95299 · Python · real time face swap and one-click video deepfake with only a single image
- https://github.com/huangyun101/AI-Business-Hunter  — ⭐ 125 · — · 分享一些用 AI 来变现的小生意
- https://github.com/lesliebiubiubiu/agent-context-kb-skill  — ⭐ 7 · Python · Lightweight, agent-facing routed knowledge base skill that gives coding agents durable project memory.
- https://github.com/oblien/openship  — ⭐ 8822 · TypeScript · Self-hosted deployment platform
- https://github.com/opentsc/opentsc  — ⭐ 31 · Python · A private, offline 'second brain' for the people, projects, and decisions you juggle — and it keeps score of whether your judgment was right. 本地私密的人际情报与决策记忆系统。
- https://github.com/opentsc/tsc  — ⭐ 12 · — · The Thin-Shell Company: a whitepaper on running a large, self-evolving organization as one person with AI agents. 薄壳公司白皮书。
- https://github.com/qbdx-hub/sunzi-bingfa-skill  — ⭐ 8 · — · AI skill pack distilled from Sunzi Bingfa for strategy and decision making.
- https://github.com/refactoringhq/tolaria  — ⭐ 19029 · TypeScript · Desktop app to manage markdown knowledge bases
- https://github.com/staru09/open-paxel  — ⭐ 24 · Python · AI native open-source analyser for your coding patterns 
- https://github.com/tirth8205/code-review-graph  — ⭐ 26816 · Python · Local-first code intelligence graph for MCP and CLI. Builds a persistent map of your codebase so AI coding tools read only what matters, with benchmarked context reductions on reviews and large-repo workflows.
- https://github.com/usestrix/strix  — ⭐ 44796 · Python · Open-source AI penetration testing tool to find and fix your app’s vulnerabilities.

## Auto-classified 2026-07-27

- https://github.com/hacksider/Deep-Live-Cam  → multimedia/video  ⭐95,299 · Python
- https://github.com/FoundationAgents/OpenManus  → ai-agents/generic  ⭐57,710 · Python
- https://github.com/zhayujie/CowAgent  → ai-agents/agent-platforms  ⭐46,151 · Python
- https://github.com/usestrix/strix  → misc/osint  ⭐44,796 · Python
- https://github.com/tirth8205/code-review-graph  → rag-kg-memory/null  ⭐26,816 · Python
- https://github.com/refactoringhq/tolaria  → kb-productivity/note  ⭐19,029 · TypeScript
- https://github.com/block/buzz  → kb-productivity/note  ⭐14,171 · Rust
- https://github.com/FlagOpen/FlagEmbedding  → rag-kg-memory/null  ⭐11,990 · Python
- https://github.com/oblien/openship  → backend-infra/self-host  ⭐8,822 · TypeScript
- https://github.com/JerBouma/FinanceDatabase  → finance-career/finance  ⭐8,263 · Python
- https://github.com/OpenBMB/UltraRAG  → rag-kg-memory/null  ⭐5,664 · Python
- https://github.com/OpenBMB/PilotDeck  → ai-agents/agent-platforms  ⭐3,895 · TypeScript
- https://github.com/OpenMinis/OpenMinis  → ai-agents/agent-platforms  ⭐2,112 · Swift
- https://github.com/OpenBMB/StaffDeck  → ai-agents/agent-platforms  ⭐1,065 · Python
- https://github.com/HKUDS/AgentSpace  → ai-agents/agent-platforms  ⭐862 · TypeScript
- https://github.com/lemma-work/lemma-platform  → ai-agents/agent-platforms  ⭐350 · Python
- https://github.com/KRR-Oxford/DeepOnto  → rag-kg-memory/null  ⭐309 · Python
- https://github.com/Goekdeniz-Guelmez/MLX-LoRA-Studio  → backend-infra/ai-toolkit  ⭐250 · Swift
- https://github.com/biolink/kgx  → rag-kg-memory/null  ⭐183 · Python

## Needs manual classification (2026-07-27)

- https://github.com/baojie/shiji-kb  — ⭐ 2,366 · HTML · (no description available — recurring, needs manual review)

## Newly starred (overflow) 2026-07-27

<!-- Top 20 were auto-classified. These 12 need manual review next run. -->
- https://github.com/huangyun101/AI-Business-Hunter  — ⭐ 125 ·  · 分享一些用 AI 来变现的小生意
- https://github.com/mrbear1024/ai-content-kb  — ⭐ 114 ·  · A review-first reference architecture for AI-assisted personal content knowledge systems
- https://github.com/lanfuli/aleabito-serenity-skills  — ⭐ 92 · JavaScript · Claude/Codex agent skills distilled from @aleabitoreddit (Serenity)'s full public archive
- https://github.com/norahe0304-art/30x-video  — ⭐ 61 · TypeScript · One URL in, an agency-grade launch video out. A Claude Code skill (Remotion + React)
- https://github.com/opentsc/opentsc  — ⭐ 31 · Python · A private, offline 'second brain' for the people, projects, and decisions you juggle
- https://github.com/staru09/open-paxel  — ⭐ 24 · Python · AI native open-source analyser for your coding patterns
- https://github.com/binghe1980/cueflow  — ⭐ 14 · Swift · CueFlow (随读) — a notch-adjacent macOS teleprompter that listens as you read and auto-scrolls
- https://github.com/opentsc/tsc  — ⭐ 12 ·  · The Thin-Shell Company: a whitepaper on running a large, self-evolving organization
- https://github.com/autodesk-platform-services/aps-sample-mcp-server-revit-automation  — ⭐ 9 · C# · Sample MCP server to automate Revit via Automation API using SSA
- https://github.com/qbdx-hub/sunzi-bingfa-skill  — ⭐ 8 ·  · AI skill pack distilled from Sunzi Bingfa for strategy and decision making.
- https://github.com/lesliebiubiubiu/agent-context-kb-skill  — ⭐ 7 · Python · Lightweight, agent-facing routed knowledge base skill that gives coding agents durable project memory.
- https://github.com/olaxbt/serenity-skill  — ⭐ 5 · Python · (no description)

<!-- synced 2026-08-03T12:30:36Z -->
- https://github.com/autodesk-platform-services/aps-sample-mcp-server-revit-automation  — ⭐ 9 · C# · Sample MCP server to automate Revit via Automation API using SSA
- https://github.com/baojie/shiji-kb  — ⭐ 2381 · HTML · 
- https://github.com/binghe1980/cueflow  — ⭐ 15 · Swift · CueFlow (随读) — a notch-adjacent macOS teleprompter that listens as you read and auto-scrolls to follow you. 会听你朗读、自动跟随滚动的 Mac 刘海提词器。
- https://github.com/clockworklabs/SpacetimeDB  — ⭐ 24972 · Rust · Development at the speed of light
- https://github.com/lanfuli/aleabito-serenity-skills  — ⭐ 92 · JavaScript · Claude/Codex agent skills distilled from @aleabitoreddit (Serenity)'s full public archive — track her, analyze like her, anticipate her next focus. Bilingual 中文/English.
- https://github.com/langchain-ai/langgraph  — ⭐ 38759 · Python · Build resilient agents.
- https://github.com/lyrcsjy/wechat-decrypt  — ⭐ 4 · Python · 
- https://github.com/modoojunko/awesome-novel-skill  — ⭐ 493 · Python · 让 AI agent成为你的小说创作搭档。从世界观搭建到角色塑造，从章节规划到正文写作，一步步陪你完成整部小说。
- https://github.com/mrbear1024/ai-content-kb  — ⭐ 114 · — · A review-first reference architecture for AI-assisted personal content knowledge systems
- https://github.com/norahe0304-art/30x-video  — ⭐ 61 · TypeScript · One URL in, an agency-grade launch video out. A Claude Code skill (Remotion + React) with a 16-law taste codex — 12 brands, 12 worlds, zero templates.
- https://github.com/olaxbt/serenity-skill  — ⭐ 6 · Python · 
- https://github.com/phuryn/pm-skills  — ⭐ 24812 · — · PM Skills Marketplace: 100+ agentic skills, commands, and plugins — from discovery to strategy, execution, launch, and growth.
- https://github.com/qiuyiwu1989-star/opendesign  — ⭐ 62 · JavaScript · Open standard for extracting reusable web design tokens via Playwright + Vision LLM. AI-ready.
- https://github.com/robbin/wechat-exporter  — ⭐ 188 · — · A Claude Code / Codex skill to export and decrypt WeChat (macOS) chat history into plaintext SQLite databases
- https://github.com/sgl-project/sglang  — ⭐ 31151 · Python · SGLang is a high-performance serving framework for large language models and multimodal models.
- https://github.com/worldwonderer/oh-story-claudecode  — ⭐ 4954 · JavaScript · 网文/小说写作 skill 包，覆盖长篇与短篇网络小说的扫榜、拆文、写作、去AI味、封面图全流程 | An all-in-one skill pack for long- and short-form web fiction.

<!-- synced 2026-08-03T12:30:41Z -->
- https://github.com/Untrivial-ai/agent-orchestrator  — ⭐ 8765 · Go · Agent IDE that enables you to manage fleets of coding agents. It comes with an agentic orchestrator that plans tasks, spawns agents, and autonomously handles CI fixes, merge conflicts, and code reviews.
- https://github.com/deerwork-ai/deer-workflow  — ⭐ 382 · TypeScript · An open-source graph engineering runtime that keeps orchestration in TypeScript and delegates semantic work to replaceable Agent runtimes.
- https://github.com/huangyun101/AI-Business-Hunter  — ⭐ 129 · — · 分享一些用 AI 来变现的小生意
- https://github.com/krishagarwal314/CodeJury  — ⭐ 135 · Python · Terminal-first, knowledge-grounded multi-agent software delivery pipeline: scope requirements, implement changes, run tests, and gate pull requests with deterministic QA and ensemble code review.
- https://github.com/lesliebiubiubiu/agent-context-kb-skill  — ⭐ 7 · Python · Lightweight, agent-facing routed knowledge base skill that gives coding agents durable project memory.
- https://github.com/opentsc/opentsc  — ⭐ 32 · Python · A private, offline 'second brain' for the people, projects, and decisions you juggle — and it keeps score of whether your judgment was right. 本地私密的人际情报与决策记忆系统。
- https://github.com/opentsc/tsc  — ⭐ 12 · — · The Thin-Shell Company: a whitepaper on running a large, self-evolving organization as one person with AI agents. 薄壳公司白皮书。
- https://github.com/qbdx-hub/sunzi-bingfa-skill  — ⭐ 9 · — · AI skill pack distilled from Sunzi Bingfa for strategy and decision making.
- https://github.com/robbin/wechat-exporter  — ⭐ 188 · — · A Claude Code / Codex skill to export and decrypt WeChat (macOS) chat history into plaintext SQLite databases
- https://github.com/staru09/open-paxel  — ⭐ 26 · Python · AI native open-source analyser for your coding patterns 
- https://github.com/xdash/FDE-the-Guidance-Book-of-Forward-Deployed-Engineer  — ⭐ 1924 · — · FDE（前沿部署工程师）从零入门指南（基于范冰《增长黑客》原书框架）
- https://github.com/yc-software/qm  — ⭐ 8448 · TypeScript · Multiplayer agent harness for work

## Auto-classified 2026-08-03

- https://github.com/langchain-ai/langgraph  → ai-agents/multi-orchestration  ⭐38,759 · Python
- https://github.com/sgl-project/sglang  → backend-infra/llm-gateway  ⭐31,151 · Python
- https://github.com/clockworklabs/SpacetimeDB  → backend-infra/databases-analytics  ⭐24,972 · Rust
- https://github.com/phuryn/pm-skills  → skills-mcp/null  ⭐24,812 · —
- https://github.com/Untrivial-ai/agent-orchestrator  → ai-agents/multi-orchestration  ⭐8,765 · Go
- https://github.com/yc-software/qm  → ai-agents/agent-platforms  ⭐8,448 · TypeScript
- https://github.com/worldwonderer/oh-story-claudecode  → skills-mcp/null  ⭐4,954 · JavaScript
- https://github.com/baojie/shiji-kb  → rag-kg-memory/null  ⭐2,381 · HTML
- https://github.com/xdash/FDE-the-Guidance-Book-of-Forward-Deployed-Engineer  → finance-career/career  ⭐1,924 · —
- https://github.com/modoojunko/awesome-novel-skill  → skills-mcp/null  ⭐493 · Python
- https://github.com/deerwork-ai/deer-workflow  → ai-agents/multi-orchestration  ⭐382 · TypeScript
- https://github.com/robbin/wechat-exporter  → skills-mcp/null  ⭐188 · —
- https://github.com/krishagarwal314/CodeJury  → ai-agents/multi-orchestration  ⭐135 · Python
- https://github.com/huangyun101/AI-Business-Hunter  → finance-career/indie-hacker  ⭐129 · —
- https://github.com/mrbear1024/ai-content-kb  → rag-kg-memory/null  ⭐114 · —
- https://github.com/lanfuli/aleabito-serenity-skills  → skills-mcp/null  ⭐92 · JavaScript
- https://github.com/qiuyiwu1989-star/opendesign  → frontend/components  ⭐62 · JavaScript
- https://github.com/norahe0304-art/30x-video  → skills-mcp/null  ⭐61 · TypeScript
- https://github.com/opentsc/opentsc  → rag-kg-memory/null  ⭐32 · Python
- https://github.com/staru09/open-paxel  → ai-agents/generic  ⭐26 · Python

## Newly starred (overflow) 2026-08-03

<!-- Top 20 were auto-classified. These 7 need manual review next run. -->
- https://github.com/binghe1980/cueflow  — ⭐ 15 · Swift · macOS 刘海提词器，语音识别自动跟随滚动
- https://github.com/opentsc/tsc  — ⭐ 12 · — · 薄壳公司白皮书：一人用 AI agent 运营大型自进化组织
- https://github.com/autodesk-platform-services/aps-sample-mcp-server-revit-automation  — ⭐ 9 · C# · Sample MCP server for Revit automation via APS Automation API
- https://github.com/qbdx-hub/sunzi-bingfa-skill  — ⭐ 9 · — · AI skill pack distilled from Sunzi Bingfa for strategy and decision making
- https://github.com/lesliebiubiubiu/agent-context-kb-skill  — ⭐ 7 · Python · Lightweight agent-facing routed knowledge base skill
- https://github.com/olaxbt/serenity-skill  — ⭐ 6 · Python · (no description)
- https://github.com/lyrcsjy/wechat-decrypt  — ⭐ 4 · Python · (no description)

<!-- synced 2026-08-10T10:22:03Z -->
- https://github.com/AMAP-ML/LongHorizon-Harness  — ⭐ 532 · Python · The long-horizon computer-use harness. Run AI agents across desktop apps and the CLI for extended periods while preserving task state and making reliable progress on complex workflows. Features fresh-context execution, durable verified state, independent auditing, recoverable progress, and native Claude Code / Codex / OpenClaw integration.
- https://github.com/GVCLab/PersonaLive  — ⭐ 3511 · Python · [CVPR 2026] PersonaLive! : Expressive Portrait Image Animation for Live Streaming
- https://github.com/HKUDS/AutoAgent  — ⭐ 9731 · Python · "AutoAgent: Fully-Automated and Zero-Code LLM Agent Framework"
- https://github.com/autodesk-platform-services/aps-sample-mcp-server-revit-automation  — ⭐ 9 · C# · Sample MCP server to automate Revit via Automation API using SSA
- https://github.com/binghe1980/cueflow  — ⭐ 15 · Swift · CueFlow (随读) — a notch-adjacent macOS teleprompter that listens as you read and auto-scrolls to follow you. 会听你朗读、自动跟随滚动的 Mac 刘海提词器。
- https://github.com/h4ckf0r0day/obscura  — ⭐ 21063 · Rust · The headless browser for AI agents and web scraping
- https://github.com/huangruiteng/loopx  — ⭐ 3854 · Python · Lightweight loop engineering state kernel for long-running AI agent teams. Agent-loop agnostic across Codex, Claude Code, and other coding agents, with durable goals, quota-aware auto-wake, executable todos, evidence logs, and verifiable handoffs.
- https://github.com/huangserva/ComfyUI_MiniMaxH3_Director  — ⭐ 460 · — · ComfyUI MiniMax H3 Director workflow
- https://github.com/langchain-ai/open_deep_research  — ⭐ 12580 · Python · 
- https://github.com/lyrcsjy/wechat-decrypt  — ⭐ 5 · Python · 
- https://github.com/microsoft/Orchard  — ⭐ 427 · — · Orchard: An Open-Source Agentic Modeling Framework
- https://github.com/modoojunko/awesome-novel-agent  — ⭐ 554 · Python · 让 AI agent成为你的小说创作搭档。从世界观搭建到角色塑造，从章节规划到正文写作，一步步陪你完成整部小说。
- https://github.com/olaxbt/serenity-skill  — ⭐ 7 · Python · 
- https://github.com/zosmaai/pi-llm-wiki  — ⭐ 484 · TypeScript · Self-maintaining, Obsidian-compatible knowledge base for pi — turn raw sources into an interlinked wiki that compounds. Native Open Knowledge Format (OKF) v0.2.

<!-- synced 2026-08-10T10:22:07Z -->
- https://github.com/KnockOutEZ/wigolo  — ⭐ 4461 · TypeScript · The go-to web for your AI coding agent — local-first search, fetch, crawl & research over MCP. No API keys, no cloud, $0/query. Public beta.
- https://github.com/MervinPraison/PraisonAI  — ⭐ 8794 · Python · PraisonAI 🦞 — Hire a 24/7 AI Workforce. Stop writing boilerplate and start shipping autonomous self-improving agents that research, plan, code, and execute tasks. Deployed in 5 lines of code with built-in memory, RAG, and support for 100+ LLMs.
- https://github.com/Nutlope/logocreator  — ⭐ 8001 · TypeScript · A free + OSS logo generator powered by Flux on Together AI
- https://github.com/PrimeIntellect-ai/prime-agent  — ⭐ 12371 · TypeScript · A self-improving RLM agent for coding workflows and long-running autonomous tasks.
- https://github.com/TencentCloud/Octop  — ⭐ 1056 · Python · A smarter, self-hosted AI assistant — multi-user, multi-agent.
- https://github.com/ethanjlimgit/android-action-kernel  — ⭐ 1704 · Python · 
- https://github.com/frappe/hrms  — ⭐ 8546 · Python · Open Source HR and Payroll Software
- https://github.com/lesliebiubiubiu/agent-context-kb-skill  — ⭐ 7 · Python · Lightweight, agent-facing routed knowledge base skill that gives coding agents durable project memory.
- https://github.com/opentsc/tsc  — ⭐ 12 · — · The Thin-Shell Company: a whitepaper on running a large, self-evolving organization as one person with AI agents. 薄壳公司白皮书。
- https://github.com/qbdx-hub/sunzi-bingfa-skill  — ⭐ 10 · — · AI skill pack distilled from Sunzi Bingfa for strategy and decision making.
- https://github.com/roboflow/supervision  — ⭐ 49229 · Python · We write your reusable computer vision tools. 💜
- https://github.com/taosdata/TDengine  — ⭐ 25050 · C · High-performance, scalable time-series database designed for Industrial IoT (IIoT) scenarios
- https://github.com/zarazhangrui/codebase-to-course  — ⭐ 5362 · CSS · A Claude Code skill that turns any codebase into a beautiful, interactive single-page HTML course for non-technical vibe coders.

## Auto-classified 2026-08-10

- https://github.com/roboflow/supervision  → multimedia/image  ⭐49,229 · Python
- https://github.com/taosdata/TDengine  → backend-infra/databases-analytics  ⭐25,050 · C
- https://github.com/h4ckf0r0day/obscura  → browser-automation/null  ⭐21,063 · Rust
- https://github.com/langchain-ai/open_deep_research  → rag-kg-memory/null  ⭐12,580 · Python
- https://github.com/PrimeIntellect-ai/prime-agent  → ai-agents/generic  ⭐12,371 · TypeScript
- https://github.com/HKUDS/AutoAgent  → ai-agents/agent-platforms  ⭐9,731 · Python
- https://github.com/MervinPraison/PraisonAI  → ai-agents/agent-platforms  ⭐8,794 · Python
- https://github.com/frappe/hrms  → backend-infra/self-host  ⭐8,546 · Python
- https://github.com/Nutlope/logocreator  → multimedia/image  ⭐8,001 · TypeScript
- https://github.com/zarazhangrui/codebase-to-course  → skills-mcp/null  ⭐5,362 · CSS
- https://github.com/KnockOutEZ/wigolo  → skills-mcp/null  ⭐4,461 · TypeScript
- https://github.com/huangruiteng/loopx  → ai-agents/multi-orchestration  ⭐3,854 · Python
- https://github.com/GVCLab/PersonaLive  → multimedia/video  ⭐3,511 · Python
- https://github.com/TencentCloud/Octop  → ai-agents/agent-platforms  ⭐1,056 · Python
- https://github.com/modoojunko/awesome-novel-agent  → skills-mcp/null  ⭐554 · Python
- https://github.com/AMAP-ML/LongHorizon-Harness  → ai-agents/claude-code  ⭐532 · Python
- https://github.com/zosmaai/pi-llm-wiki  → rag-kg-memory/null  ⭐484 · TypeScript
- https://github.com/huangserva/ComfyUI_MiniMaxH3_Director  → multimedia/video  ⭐460 · (none)
- https://github.com/microsoft/Orchard  → ai-agents/generic  ⭐427 · (none)

## Needs manual classification (2026-08-10)

- https://github.com/ethanjlimgit/android-action-kernel  — ⭐ 1,704 · Python · (no description available — needs manual review)

## Newly starred (overflow) 2026-08-10

<!-- Top 20 were auto-classified (1 of those sent to Needs manual classification). These 7 need manual review next run. -->
- https://github.com/binghe1980/cueflow  — ⭐ 15 · Swift · CueFlow (随读) — macOS 刘海提词器，语音识别自动跟随滚动
- https://github.com/opentsc/tsc  — ⭐ 12 · — · 薄壳公司白皮书：一人用 AI agent 运营大型自进化组织
- https://github.com/qbdx-hub/sunzi-bingfa-skill  — ⭐ 10 · — · AI skill pack distilled from Sunzi Bingfa for strategy and decision making
- https://github.com/autodesk-platform-services/aps-sample-mcp-server-revit-automation  — ⭐ 9 · C# · Sample MCP server for Revit automation via APS Automation API
- https://github.com/lesliebiubiubiu/agent-context-kb-skill  — ⭐ 7 · Python · Lightweight agent-facing routed knowledge base skill
- https://github.com/olaxbt/serenity-skill  — ⭐ 7 · Python · (no description)
- https://github.com/lyrcsjy/wechat-decrypt  — ⭐ 5 · Python · (no description)

<!-- synced 2026-08-17T09:48:58Z -->
- https://github.com/MengTo/kage  — ⭐ 1064 · HTML · An interactive five-chapter night walk through a Kyoto mountain temple, rendered live in Three.js.
- https://github.com/autodesk-platform-services/aps-sample-mcp-server-revit-automation  — ⭐ 9 · C# · Sample MCP server to automate Revit via Automation API using SSA
- https://github.com/binghe1980/cueflow  — ⭐ 15 · Swift · CueFlow (随读) — a notch-adjacent macOS teleprompter that listens as you read and auto-scrolls to follow you. 会听你朗读、自动跟随滚动的 Mac 刘海提词器。
- https://github.com/herdrdev/herdr  — ⭐ 29902 · Rust · the runtime your coding agents live on
- https://github.com/img2threejs/img2threejs  — ⭐ 12017 · Python · Rebuild the object in a reference image as a code-only, procedural, quality-gated, animation-ready Three.js model. Token-efficient image-to-3D.
- https://github.com/lyrcsjy/wechat-decrypt  — ⭐ 6 · Python · 
- https://github.com/mindscale-noah/MindMemOS  — ⭐ 937 · Python · 
- https://github.com/olaxbt/serenity-skill  — ⭐ 7 · Python · 
- https://github.com/pbakaus/impeccable  — ⭐ 59786 · JavaScript · The design language that makes your AI harness better at design.
- https://github.com/rampstackco/claude-skills  — ⭐ 552 · Python · Stack-agnostic Claude Skills covering the full website lifecycle: brand, design, content, SEO, dev, ops, growth, and research. Build, ship, audit, optimize.
- https://github.com/tamnd/kage  — ⭐ 3237 · Go · Shadow any website for offline viewing, with the JavaScript stripped out

<!-- synced 2026-08-17T09:49:02Z -->
- https://github.com/KKKKhazix/human-writing  — ⭐ 2800 · Python · 让 AI 写的中文读起来像一个具体的人在说话。通用创作与改稿 Skill，开箱即用。
- https://github.com/ReScienceLab/opc-skills  — ⭐ 1573 · Python · Agent Skills for Solopreneurs
- https://github.com/YouMind-OpenLab/ai-image-prompts-skill  — ⭐ 661 · TypeScript · AI Image Prompts — 10,000+ curated prompts for any model. Works with Nano Banana Pro, Nano Banana 2, Seedream 5.0, GPT Image 1.5, Midjourney, DALL-E, Flux, Stable Diffusion, and more.
- https://github.com/alchaincyf/deepseek-harness-orange-book  — ⭐ 938 · HTML · DeepSeek Harness橙皮书《从开机到拆开》：完整系统提示词、129行启动清单、三份原始会话日志——官方文档没有的一手实测。PDF/EPUB/HTML免费下载
- https://github.com/antirez/h3.c  — ⭐ 2105 · C · MiniMax H3 inference engine for Mac computers
- https://github.com/anywhere-labs/deepseek-harness-desktop  — ⭐ 10910 · TypeScript · 为 DeepSeek Harness (DSH) 插件生态打造的现代化桌面端解决方案。万物皆「插件」，桌面本身也是「插件」。
- https://github.com/assistant-ui/assistant-ui  — ⭐ 11693 · TypeScript · Typescript/React Library for AI Chat💬🚀
- https://github.com/codeman008/Financial_freedom  — ⭐ 2876 · — · Technical guide to making money and investing（最全赚钱投资指南）
- https://github.com/earendil-works/pi  — ⭐ 92027 · TypeScript · AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI
- https://github.com/embeddings-benchmark/mteb  — ⭐ 3396 · Python · MTEB: State-of-the-art evaluation of embeddings across languages and modalities
- https://github.com/ethanjlimgit/android-action-kernel  — ⭐ 1704 · Python · 
- https://github.com/hanliang97/MatrixMedia  — ⭐ 445 · JavaScript · 视频矩阵工具 vue electorn puppeteer 批量发布 视频到各个视频平台 自媒体 矩阵 抖音 小红书 头条 视频号 快手等 ai 自动化 cli
- https://github.com/herdrdev/herdr  — ⭐ 29902 · Rust · the runtime your coding agents live on
- https://github.com/img2threejs/img2threejs  — ⭐ 12017 · Python · Rebuild the object in a reference image as a code-only, procedural, quality-gated, animation-ready Three.js model. Token-efficient image-to-3D.
- https://github.com/leaperone/MultiPost-Extension  — ⭐ 3046 · TypeScript · A browser extension that helps users publish content to multiple social media platforms with one click.
- https://github.com/lesliebiubiubiu/agent-context-kb-skill  — ⭐ 7 · Python · Lightweight, agent-facing routed knowledge base skill that gives coding agents durable project memory.
- https://github.com/opensandbox-group/OpenSandbox  — ⭐ 14088 · Python · Secure, Fast, and Extensible Sandbox runtime for AI agents.
- https://github.com/opentsc/tsc  — ⭐ 12 · — · The Thin-Shell Company: a whitepaper on running a large, self-evolving organization as one person with AI agents. 薄壳公司白皮书。
- https://github.com/petergyang/no-ai-slop  — ⭐ 5210 · Python · Removes 20+ patterns of AI slop from any piece of writing.
- https://github.com/qbdx-hub/sunzi-bingfa-skill  — ⭐ 12 · — · AI skill pack distilled from Sunzi Bingfa for strategy and decision making.
- https://github.com/swjybky/deepwrite  — ⭐ 200 · TypeScript · 深度专门用于写作的Harness智能体
- https://github.com/thebuggeddev/promise-wall  — ⭐ 63 · HTML · A digital promise wall developed in three.js using Fable 5
- https://github.com/tw93/Kami  — ⭐ 10638 · HTML · 👩‍🚒 Good content deserves good paper.
- https://github.com/xai-org/x-algorithm  — ⭐ 31615 · Rust · Algorithm powering the For You feed on X
- https://github.com/ysharma3501/LuxTTS  — ⭐ 5111 · Python · A high-quality rapid TTS voice cloning model that reaches speeds of 150x realtime.


## Auto-classified 2026-08-17

- https://github.com/earendil-works/pi  → ai-agents/agent-platforms  ⭐92,027 · TypeScript
- https://github.com/pbakaus/impeccable  → skills-mcp/null  ⭐59,786 · JavaScript
- https://github.com/xai-org/x-algorithm  → tutorials/build-your-own  ⭐31,615 · Rust
- https://github.com/herdrdev/herdr  → ai-agents/agent-platforms  ⭐29,902 · Rust
- https://github.com/opensandbox-group/OpenSandbox  → backend-infra/self-host  ⭐14,088 · Python
- https://github.com/img2threejs/img2threejs  → multimedia/image  ⭐12,017 · Python
- https://github.com/assistant-ui/assistant-ui  → frontend/components  ⭐11,693 · TypeScript
- https://github.com/anywhere-labs/deepseek-harness-desktop  → ai-agents/agent-platforms  ⭐10,910 · TypeScript
- https://github.com/tw93/Kami  → kb-productivity/note  ⭐10,638 · HTML
- https://github.com/petergyang/no-ai-slop  → skills-mcp/null  ⭐5,210 · Python
- https://github.com/ysharma3501/LuxTTS  → multimedia/audio  ⭐5,111 · Python
- https://github.com/embeddings-benchmark/mteb  → rag-kg-memory/null  ⭐3,396 · Python
- https://github.com/tamnd/kage  → crawler-publish/crawler  ⭐3,237 · Go
- https://github.com/leaperone/MultiPost-Extension  → crawler-publish/publish  ⭐3,046 · TypeScript
- https://github.com/codeman008/Financial_freedom  → finance-career/indie-hacker  ⭐2,876 · —
- https://github.com/KKKKhazix/human-writing  → skills-mcp/null  ⭐2,800 · Python
- https://github.com/antirez/h3.c  → backend-infra/ai-toolkit  ⭐2,105 · C
- https://github.com/ethanjlimgit/android-action-kernel  → ai-agents/generic  ⭐1,704 · Python
- https://github.com/ReScienceLab/opc-skills  → skills-mcp/null  ⭐1,573 · Python
- https://github.com/MengTo/kage  → misc/personal-projects  ⭐1,064 · HTML

## Newly starred (overflow) 2026-08-17

<!-- Top 20 were auto-classified. These 14 need manual review next run. -->
- https://github.com/alchaincyf/deepseek-harness-orange-book  — ⭐ 938 · HTML · DeepSeek Harness橙皮书《从开机到拆开》：完整系统提示词、129行启动清单、三份原始会话日志——官方文档没有的一手实测。PDF/EPUB/HTML
- https://github.com/mindscale-noah/MindMemOS  — ⭐ 937 · Python · (no description available)
- https://github.com/YouMind-OpenLab/ai-image-prompts-skill  — ⭐ 661 · TypeScript · AI Image Prompts — 10,000+ curated prompts for any model. Works with Nano Banana
- https://github.com/rampstackco/claude-skills  — ⭐ 552 · Python · Stack-agnostic Claude Skills covering the full website lifecycle: brand, design,
- https://github.com/hanliang97/MatrixMedia  — ⭐ 445 · JavaScript · 视频矩阵工具 vue electorn puppeteer 批量发布 视频到各个视频平台 自媒体 矩阵 抖音 小红书 头条 视频号 快手等 ai 自动化 cli
- https://github.com/swjybky/deepwrite  — ⭐ 200 · TypeScript · 深度专门用于写作的Harness智能体
- https://github.com/thebuggeddev/promise-wall  — ⭐ 63 · HTML · A digital promise wall developed in three.js using Fable 5
- https://github.com/binghe1980/cueflow  — ⭐ 15 · Swift · CueFlow (随读) — a notch-adjacent macOS teleprompter that listens as you read and 
- https://github.com/opentsc/tsc  — ⭐ 12 · — · The Thin-Shell Company: a whitepaper on running a large, self-evolving organizat
- https://github.com/qbdx-hub/sunzi-bingfa-skill  — ⭐ 12 · — · AI skill pack distilled from Sunzi Bingfa for strategy and decision making.
- https://github.com/autodesk-platform-services/aps-sample-mcp-server-revit-automation  — ⭐ 9 · C# · Sample MCP server to automate Revit via Automation API using SSA
- https://github.com/olaxbt/serenity-skill  — ⭐ 7 · Python · (no description available)
- https://github.com/lesliebiubiubiu/agent-context-kb-skill  — ⭐ 7 · Python · Lightweight, agent-facing routed knowledge base skill that gives coding agents d
- https://github.com/lyrcsjy/wechat-decrypt  — ⭐ 6 · Python · (no description available)

<!-- synced 2026-08-24T09:53:57Z -->
- https://github.com/EZ-VAI/outsider  — ⭐ 2 · JavaScript · Open-source controller and tamper-evident evidence layer for long-running AI workers
- https://github.com/MengTo/threeui  — ⭐ 3218 · HTML · Open-source ThreeUI Community catalog with live interactive components and complete Community source.
- https://github.com/QuentinFuxa/WhisperLiveKit  — ⭐ 10907 · Python · Real-time, local speech-to-text with streaming ASR, speaker diarization, translation, and OpenAI/Deepgram-compatible APIs.
- https://github.com/StarTrail-org/PixelRAG  — ⭐ 9687 · Python · The end of web parsing. The beginning of scalable pixel-native search. link: https://pixelrag.ai/
- https://github.com/VectifyAI/OpenKB  — ⭐ 3837 · Python · OpenKB: Open LLM Knowledge Base
- https://github.com/Vincentwei1021/video-shotcraft  — ⭐ 6204 · TypeScript · AI video skill for Claude Code & Codex — cinematic product videos with Remotion: 152 shot recipe cards, 209 motion previews, a production-ready template
- https://github.com/WecomTeam/wecom-cli  — ⭐ 2951 · Rust · 企业微信开放平台命令行工具 — 让人类和 AI Agent 都能在终端中操作企业微信
- https://github.com/antlionguard/DilMesh  — ⭐ 4 · TypeScript · Live Instant Subtitles & Real-time Multi-language Translation
- https://github.com/autodesk-platform-services/aps-sample-mcp-server-revit-automation  — ⭐ 9 · C# · Sample MCP server to automate Revit via Automation API using SSA
- https://github.com/binghe1980/cueflow  — ⭐ 15 · Swift · CueFlow (随读) — a notch-adjacent macOS teleprompter that listens as you read and auto-scrolls to follow you. 会听你朗读、自动跟随滚动的 Mac 刘海提词器。
- https://github.com/bytedance/UI-TARS-desktop  — ⭐ 38701 · TypeScript · The Open-Source Multimodal AI Agent Stack: Connecting Cutting-Edge AI Models and Agent Infra
- https://github.com/dataPro-lgtm/fde-interview-fieldbook  — ⭐ 30 · Python · Source-backed, production-first FDE interview fieldbook with cases, scorecards, and current role research.
- https://github.com/fastapi-practices/ai_mcp  — ⭐ 1 · Python · FastAPI Best Architecture ai mcp 插件
- https://github.com/g0v/OpenTransLive  — ⭐ 36 · Python · An open-source, broadcast-style live translation framework — built for event organizers.
- https://github.com/harry0703/AudioNotes  — ⭐ 2458 · Python · 快速提取音视频内容，整理成一份结构化的markdown笔记
- https://github.com/infiniflow/ragflow  — ⭐ 89141 · Go · RAGFlow is a leading open-source Retrieval-Augmented Generation (RAG) engine that fuses cutting-edge RAG with Agent capabilities to create a superior context layer for LLMs
- https://github.com/kirodotdev/KiroCrew  — ⭐ 3207 · Python · A persistent workspace for development work that self-improves and continues beyond one session.
- https://github.com/langfuse/langfuse  — ⭐ 33616 · TypeScript · 🪢 Open source AI engineering platform: LLM evals, observability, metrics, prompt management, playground, datasets. Integrates with OpenTelemetry, LangChain, OpenAI SDK, LiteLLM, and more. 🍊YC W23 
- https://github.com/lyrcsjy/wechat-decrypt  — ⭐ 9 · Python · 
- https://github.com/mindscale-noah/MindMemOS  — ⭐ 949 · Python · 
- https://github.com/olaxbt/serenity-skill  — ⭐ 7 · Python · 
- https://github.com/openai/codex  — ⭐ 116502 · Rust · Lightweight coding agent that runs in your terminal
- https://github.com/payloadcms/payload  — ⭐ 44368 · TypeScript · Payload is the open-source, fullstack Next.js framework, giving you instant backend superpowers. Get a full TypeScript backend and admin panel instantly. Use Payload as a headless CMS or for building powerful applications.
- https://github.com/rampstackco/claude-skills  — ⭐ 697 · Python · Stack-agnostic Claude Skills covering the full website lifecycle: brand, design, content, SEO, dev, ops, growth, and research. Build, ship, audit, optimize.
- https://github.com/simular-ai/Agent-S  — ⭐ 12188 · Python · Agent S: an open agentic framework that uses computers like a human
- https://github.com/titanwings/distilly  — ⭐ 23891 · Python · Distilly — Distill how they think into reusable Skills for any Agent or Bot. Formerly Colleague Skill（原同事 Skill）.

<!-- synced 2026-08-24T09:54:02Z -->
- https://github.com/YouMind-OpenLab/ai-image-prompts-skill  — ⭐ 687 · TypeScript · AI Image Prompts — 10,000+ curated prompts for any model. Works with Nano Banana Pro, Nano Banana 2, Seedream 5.0, GPT Image 1.5, Midjourney, DALL-E, Flux, Stable Diffusion, and more.
- https://github.com/alchaincyf/deepseek-harness-orange-book  — ⭐ 1173 · HTML · DeepSeek Harness橙皮书《从开机到拆开》：完整系统提示词、129行启动清单、三份原始会话日志——官方文档没有的一手实测。PDF/EPUB/HTML免费下载
- https://github.com/cloudflare/cloudflare-os  — ⭐ 9047 · TypeScript · Agent workspace built on Cloudflare Workers for creating documents, building apps, and running agents with your company’s context and systems.
- https://github.com/davidahmann/fde-guide  — ⭐ 60 · JavaScript · Forward deployed engineering guide for production AI systems: value, architecture, evals, security, deployment, and operations.
- https://github.com/docling-project/docling  — ⭐ 65467 · Python · Get your documents ready for gen AI
- https://github.com/goday-org/FDE-Handbook  — ⭐ 14 · Python · A production-ready handbook for Forward Deployed Engineers (FDEs). Covers enterprise landing zones, VPC Service Controls, data auditing, multi-agent orchestration, and LLM evaluation (中英双语).
- https://github.com/hanliang97/MatrixMedia  — ⭐ 694 · JavaScript · 视频矩阵工具 vue electorn puppeteer 批量发布 视频到各个视频平台 自媒体 矩阵 抖音 小红书 头条 视频号 快手等 ai 自动化 cli
- https://github.com/iAmCorey/Wake  — ⭐ 573 · Rust · Every coding-agent session on your Mac in one place — browse, search, resume. Rust + GPUI.
- https://github.com/infiniflow/ragflow  — ⭐ 89141 · Go · RAGFlow is a leading open-source Retrieval-Augmented Generation (RAG) engine that fuses cutting-edge RAG with Agent capabilities to create a superior context layer for LLMs
- https://github.com/lesliebiubiubiu/agent-context-kb-skill  — ⭐ 7 · Python · Lightweight, agent-facing routed knowledge base skill that gives coding agents durable project memory.
- https://github.com/mallahyari/ml-practical-usecases  — ⭐ 1297 · — · A database of 650 Machine Learning (ML) system design case studies from 100+ companies.
- https://github.com/ombegov/2025-Federal-Agency-AI-Use-Case-Inventory  — ⭐ 190 · — · The 2025 consolidation of AI use case inventories across U.S. Federal agencies.
- https://github.com/opentsc/tsc  — ⭐ 12 · — · The Thin-Shell Company: a whitepaper on running a large, self-evolving organization as one person with AI agents. 薄壳公司白皮书。
- https://github.com/qbdx-hub/sunzi-bingfa-skill  — ⭐ 14 · — · AI skill pack distilled from Sunzi Bingfa for strategy and decision making.
- https://github.com/swjybky/deepwrite  — ⭐ 243 · TypeScript · 深度专门用于写作的Harness智能体
- https://github.com/thebuggeddev/promise-wall  — ⭐ 69 · HTML · A digital promise wall developed in three.js using Fable 5
- https://github.com/titanwings/distilly  — ⭐ 23891 · Python · Distilly — Distill how they think into reusable Skills for any Agent or Bot. Formerly Colleague Skill（原同事 Skill）.

## Auto-classified 2026-08-24

- https://github.com/openai/codex  → ai-agents/codex  ⭐116,502 · Rust
- https://github.com/infiniflow/ragflow  → rag-kg-memory/null  ⭐89,141 · Go
- https://github.com/docling-project/docling  → rag-kg-memory/null  ⭐65,467 · Python
- https://github.com/payloadcms/payload  → backend-infra/self-host  ⭐44,368 · TypeScript
- https://github.com/bytedance/UI-TARS-desktop  → ai-agents/agent-platforms  ⭐38,701 · TypeScript
- https://github.com/langfuse/langfuse  → backend-infra/ai-toolkit  ⭐33,616 · TypeScript
- https://github.com/titanwings/distilly  → skills-mcp/null  ⭐23,891 · Python
- https://github.com/simular-ai/Agent-S  → ai-agents/generic  ⭐12,188 · Python
- https://github.com/QuentinFuxa/WhisperLiveKit  → multimedia/audio  ⭐10,907 · Python
- https://github.com/StarTrail-org/PixelRAG  → rag-kg-memory/null  ⭐9,687 · Python
- https://github.com/cloudflare/cloudflare-os  → ai-agents/agent-platforms  ⭐9,047 · TypeScript
- https://github.com/Vincentwei1021/video-shotcraft  → skills-mcp/null  ⭐6,204 · TypeScript
- https://github.com/VectifyAI/OpenKB  → rag-kg-memory/null  ⭐3,837 · Python
- https://github.com/MengTo/threeui  → frontend/components  ⭐3,218 · HTML
- https://github.com/kirodotdev/KiroCrew  → ai-agents/agent-platforms  ⭐3,207 · Python
- https://github.com/WecomTeam/wecom-cli  → skills-mcp/null  ⭐2,951 · Rust
- https://github.com/harry0703/AudioNotes  → multimedia/audio  ⭐2,458 · Python
- https://github.com/mallahyari/ml-practical-usecases  → tutorials/system-design  ⭐1,297 · 
- https://github.com/alchaincyf/deepseek-harness-orange-book  → tutorials/context-vibe  ⭐1,173 · HTML

## Needs manual classification (2026-08-24)

- https://github.com/mindscale-noah/MindMemOS  — ⭐ 949 · Python · (no description available — needs manual review)

## Newly starred (overflow) 2026-08-24

<!-- Top 19 were auto-classified (1 sent to Needs manual classification). These 21 need manual review next run. -->
- https://github.com/rampstackco/claude-skills  — ⭐ 697 · Python · Stack-agnostic Claude Skills covering the full website lifecycle: brand, design, content, 
- https://github.com/hanliang97/MatrixMedia  — ⭐ 694 · JavaScript · 视频矩阵工具，批量发布视频到抖音、小红书、头条、视频号、快手等平台，AI 自动化 CLI
- https://github.com/YouMind-OpenLab/ai-image-prompts-skill  — ⭐ 687 · TypeScript · AI Image Prompts — 10,000+ curated prompts for any model.
- https://github.com/iAmCorey/Wake  — ⭐ 573 · Rust · Every coding-agent session on your Mac in one place — browse, search, resume.
- https://github.com/swjybky/deepwrite  — ⭐ 243 · TypeScript · 深度专门用于写作的Harness智能体
- https://github.com/ombegov/2025-Federal-Agency-AI-Use-Case-Inventory  — ⭐ 190 · The 2025 consolidation of AI use case inventories across U.S. Federal agencies.
- https://github.com/thebuggeddev/promise-wall  — ⭐ 69 · HTML · A digital promise wall developed in three.js using Fable 5
- https://github.com/davidahmann/fde-guide  — ⭐ 60 · JavaScript · Forward deployed engineering guide for production AI systems.
- https://github.com/g0v/OpenTransLive  — ⭐ 36 · Python · An open-source, broadcast-style live translation framework — built for event organizers.
- https://github.com/dataPro-lgtm/fde-interview-fieldbook  — ⭐ 30 · Python · Source-backed, production-first FDE interview fieldbook with cases, scorecards, and curren
- https://github.com/binghe1980/cueflow  — ⭐ 15 · Swift · CueFlow (随读) — a notch-adjacent macOS teleprompter that listens as you read and auto-scrol
- https://github.com/goday-org/FDE-Handbook  — ⭐ 14 · Python · A production-ready handbook for Forward Deployed Engineers (FDEs).
- https://github.com/qbdx-hub/sunzi-bingfa-skill  — ⭐ 14 · AI skill pack distilled from Sunzi Bingfa for strategy and decision making.
- https://github.com/opentsc/tsc  — ⭐ 12 · The Thin-Shell Company: a whitepaper on running a large, self-evolving organization as one
- https://github.com/autodesk-platform-services/aps-sample-mcp-server-revit-automation  — ⭐ 9 · C# · Sample MCP server to automate Revit via Automation API using SSA
- https://github.com/lyrcsjy/wechat-decrypt  — ⭐ 9 · Python · (no description available)
- https://github.com/olaxbt/serenity-skill  — ⭐ 7 · Python · (no description available)
- https://github.com/lesliebiubiubiu/agent-context-kb-skill  — ⭐ 7 · Python · Lightweight, agent-facing routed knowledge base skill that gives coding agents durable pro
- https://github.com/antlionguard/DilMesh  — ⭐ 4 · TypeScript · Live Instant Subtitles & Real-time Multi-language Translation
- https://github.com/EZ-VAI/outsider  — ⭐ 2 · JavaScript · Open-source controller and tamper-evident evidence layer for long-running AI workers
- https://github.com/fastapi-practices/ai_mcp  — ⭐ 1 · Python · FastAPI Best Architecture ai mcp 插件

## Newly starred (overflow) 2026-08-31

<!-- Top 20 were auto-classified. These 2 need manual review next run. -->
- https://github.com/EZ-VAI/outsider  — ⭐ 2 · JavaScript · Open-source controller and tamper-evident evidence layer for long-running AI workers
- https://github.com/fastapi-practices/ai_mcp  — ⭐ 1 · Python · FastAPI Best Architecture ai mcp 插件

## Auto-classified 2026-08-31

- https://github.com/mindscale-noah/MindMemOS  → rag-kg-memory/null  ⭐949 · Python
- https://github.com/rampstackco/claude-skills  → skills-mcp/null  ⭐697 · Python
- https://github.com/hanliang97/MatrixMedia  → crawler-publish/publish  ⭐694 · JavaScript
- https://github.com/YouMind-OpenLab/ai-image-prompts-skill  → skills-mcp/null  ⭐687 · TypeScript
- https://github.com/iAmCorey/Wake  → ai-agents/agent-platforms  ⭐573 · Rust
- https://github.com/swjybky/deepwrite  → ai-agents/generic  ⭐243 · TypeScript
- https://github.com/ombegov/2025-Federal-Agency-AI-Use-Case-Inventory  → tutorials/awesome-lists  ⭐190 · none
- https://github.com/thebuggeddev/promise-wall  → misc/personal-projects  ⭐69 · HTML
- https://github.com/davidahmann/fde-guide  → tutorials/system-design  ⭐60 · JavaScript
- https://github.com/g0v/OpenTransLive  → multimedia/audio  ⭐36 · Python
- https://github.com/dataPro-lgtm/fde-interview-fieldbook  → finance-career/career  ⭐30 · Python
- https://github.com/binghe1980/cueflow  → frontend/desktop  ⭐15 · Swift
- https://github.com/goday-org/FDE-Handbook  → tutorials/system-design  ⭐14 · Python
- https://github.com/qbdx-hub/sunzi-bingfa-skill  → skills-mcp/null  ⭐14 · none
- https://github.com/opentsc/tsc  → finance-career/indie-hacker  ⭐12 · none
- https://github.com/autodesk-platform-services/aps-sample-mcp-server-revit-automation  → skills-mcp/null  ⭐9 · C#
- https://github.com/lyrcsjy/wechat-decrypt  → misc/osint  ⭐9 · Python
- https://github.com/lesliebiubiubiu/agent-context-kb-skill  → skills-mcp/null  ⭐7 · Python
- https://github.com/olaxbt/serenity-skill  → skills-mcp/null  ⭐7 · Python
- https://github.com/antlionguard/DilMesh  → multimedia/audio  ⭐4 · TypeScript

<!-- synced 2026-08-31T16:57:18Z -->
- https://github.com/34306/vphone-aio  — ⭐ 6737 · Shell · 1 script run the vphone
- https://github.com/ApodexAI/FrontierAgent  — ⭐ 1327 · Python · 🧩 FrontierAgent, our agent framework, open-sourced alongside it — native command-line TUI, ReAct and Agent Team modes, one command on macOS and Linux, no preinstall, no hard Docker dependency.
- https://github.com/EZ-VAI/outsider  — ⭐ 3 · JavaScript · Open-source controller and tamper-evident evidence layer for long-running AI workers
- https://github.com/GitHubDaily/GitHubDaily  — ⭐ 47777 · — · 坚持分享 GitHub 上高质量、有趣实用的开源技术教程、开发者工具、编程网站、技术资讯。A list cool, interesting projects of GitHub.
- https://github.com/LLMQuant/quant-mind  — ⭐ 2774 · Python · QuantMind is an agent-native knowledge extraction and retrieval framework for quantitative finance.
- https://github.com/Tencent-Hunyuan/Hunyuan3D-2  — ⭐ 14712 · Python · High-Resolution 3D Assets Generation with Large Scale Hunyuan3D Diffusion Models.
- https://github.com/Tencent/WeMM-Embedding  — ⭐ 998 · Python · WeMM-Embedding is a family of universal multimodal embedding models by the WeChat Vision Team at Tencent, supporting multimodal understanding and retrieval.
- https://github.com/ZJU-LLMs/Foundations-of-LLMs  — ⭐ 17779 · — · A book for Learning the Foundations of LLMs
- https://github.com/ant-research/4DAnyone  — ⭐ 1034 · Python · [SIGGRAPH Asia 2026] 4DAnyone: Create Anyone in 4D from a Casual Monocular Video
- https://github.com/apache/maka  — ⭐ 4301 · TypeScript · Apache Maka (Incubating) is a local-first AI agent workspace. Model messages, tool calls, tool results, permission decisions, and termination events are recorded as an append-only log.
- https://github.com/apurvsinghgautam/robin  — ⭐ 6800 · Python · AI-Powered Dark Web OSINT Tool
- https://github.com/b-nnett/grok-bot-0.18-reconstructed  — ⭐ 3460 · TypeScript · Unofficial source-oriented reconstruction and extension of Grok Bot 0.18.0 for macOS
- https://github.com/davebcn87/pi-autoresearch  — ⭐ 7940 · TypeScript · Autonomous experiment loop extension for pi
- https://github.com/furkankly/zoetrope  — ⭐ 726 · Rust · Watch a Claude Code session as a live flow graph, in your terminal or your browser.
- https://github.com/htdt/godogen  — ⭐ 6614 · Python · Autonomous game development for Godot, Bevy, and Babylon.js with Claude Code and Codex
- https://github.com/laude-institute/headlong  — ⭐ 1071 · Shell · An open source agent microharness featuring persistent agency and recursive LLMs. Of bash, by bash, for bash; it's shells all the way down.
- https://github.com/liquidslr/system-design-notes  — ⭐ 15247 · — · Notes of the book System Desgin Interview - An Insider's Guide
- https://github.com/rawfilejson/awesome-osint-arsenal  — ⭐ 2661 · Shell · OSINT & recon toolkit // 100+ tools, one-command installer, SOCMINT, GEOINT, network recon, dark web, forensics & more.
- https://github.com/vercel-labs/fx  — ⭐ 2635 · Zig · Unix like coding agent
- https://github.com/volcengine/MineContext  — ⭐ 5496 · Python · MineContext is your proactive context-aware AI partner（Context-Engineering+ChatGPT Pulse）
- https://github.com/zenstory-ai/oh-story-claudecode  — ⭐ 6286 · JavaScript · 网文/小说写作 skill 包，覆盖长篇与短篇网络小说的扫榜、拆文、写作、去AI味、封面图全流程 | An all-in-one skill pack for long- and short-form web fiction.

<!-- synced 2026-08-31T16:57:23Z -->
- https://github.com/anywhere-labs/dsh-desktop  — ⭐ 22425 · TypeScript · 为 DeepSeek Harness (DSH) 插件生态打造的现代化桌面端解决方案。万物皆「插件」，桌面本身也是「插件」。
- https://github.com/docmost/docmost  — ⭐ 21523 · TypeScript · Docmost is an open-source collaborative wiki and documentation software. It is an open-source alternative to Confluence and Notion.
- https://github.com/geeklee/srt-whiteboard-animation  — ⭐ 2654 · Python · 将 SRT 字幕做成暖米黄纸张底的流式笔迹白板手绘动画 skill：mask 分区遮罩编排 + stream 连续笔迹（ink→color）。
- https://github.com/ktwu01/benchmark-radar  — ⭐ 128 · Python · Daily evidence-first radar for AI benchmarks, evaluations, datasets, and data quality.
- https://github.com/lmnr-ai/index  — ⭐ 2422 · Python · The SOTA Open-Source Browser Agent for autonomously performing complex tasks on the web
- https://github.com/microsoft/VibeVoice  — ⭐ 53466 · Python · Open-Source Frontier Voice AI
- https://github.com/papers-we-love/papers-we-love  — ⭐ 109321 · Shell · Papers from the computer science community to read and discuss.
- https://github.com/pollen-robotics/microduck  — ⭐ 4492 · Rust · A Tiny biped duck robot 🦆
- https://github.com/pollen-robotics/microduck_rl  — ⭐ 1089 · Python · RL training environments for Microduck (mjlab)
- https://github.com/riddleling/iOS-OCR-Server  — ⭐ 2026 · Swift · An iOS OCR Server Using Apple’s Vision Framework
- https://github.com/tt-a1i/simplify-codebase  — ⭐ 370 · — · Prove and remove accidental codebase complexity without breaking behavior.

## Auto-classified 2026-09-07

The following 20 repos (top by ⭐ from the 2026-08-31 sync) were auto-classified and added to `data/manifest.json`:

| Repo | ⭐ | Category | Subcategory |
|---|---|---|---|
| papers-we-love/papers-we-love | 109321 | tutorials | awesome-lists |
| microsoft/VibeVoice | 53466 | multimedia | audio |
| GitHubDaily/GitHubDaily | 47777 | tutorials | awesome-lists |
| anywhere-labs/dsh-desktop | 22425 | ai-agents | agent-platforms |
| docmost/docmost | 21523 | kb-productivity | note |
| ZJU-LLMs/Foundations-of-LLMs | 17779 | tutorials | llm-en |
| liquidslr/system-design-notes | 15247 | tutorials | system-design |
| Tencent-Hunyuan/Hunyuan3D-2 | 14712 | multimedia | image |
| davebcn87/pi-autoresearch | 7940 | ai-agents | agent-platforms |
| apurvsinghgautam/robin | 6800 | misc | osint |
| 34306/vphone-aio | 6737 | misc | personal-projects |
| htdt/godogen | 6614 | ai-agents | claude-code |
| zenstory-ai/oh-story-claudecode | 6286 | skills-mcp | — |
| volcengine/MineContext | 5496 | rag-kg-memory | — |
| pollen-robotics/microduck | 4492 | misc | personal-projects |
| apache/maka | 4301 | ai-agents | agent-platforms |
| b-nnett/grok-bot-0.18-reconstructed | 3460 | ai-agents | agent-platforms |
| LLMQuant/quant-mind | 2774 | finance-career | finance |
| rawfilejson/awesome-osint-arsenal | 2661 | misc | osint |
| geeklee/srt-whiteboard-animation | 2654 | skills-mcp | — |

Overflow (13 repos deferred to next run — already in inbox above):
vercel-labs/fx, lmnr-ai/index, riddleling/iOS-OCR-Server, ApodexAI/FrontierAgent,
pollen-robotics/microduck_rl, laude-institute/headlong, ant-research/4DAnyone,
Tencent/WeMM-Embedding, furkankly/zoetrope, tt-a1i/simplify-codebase,
ktwu01/benchmark-radar, EZ-VAI/outsider, fastapi-practices/ai_mcp

<!-- synced 2026-09-07T14:57:10Z -->
- https://github.com/ApodexAI/FrontierAgent  — ⭐ 2042 · Python · 🧩 FrontierAgent, our agent framework, open-sourced alongside it — native command-line TUI, ReAct and Agent Team modes, one command on macOS and Linux, no preinstall, no hard Docker dependency.
- https://github.com/EZ-VAI/outsider  — ⭐ 3 · JavaScript · Open-source controller and tamper-evident evidence layer for long-running AI workers
- https://github.com/Tencent/WeMM-Embedding  — ⭐ 1362 · Python · WeMM-Embedding is a family of universal multimodal embedding models by the WeChat Vision Team at Tencent, supporting multimodal understanding and retrieval.
- https://github.com/ant-research/4DAnyone  — ⭐ 1212 · Python · [SIGGRAPH Asia 2026] 4DAnyone: Create Anyone in 4D from a Casual Monocular Video
- https://github.com/browser-use/video-use  — ⭐ 24327 · Python · Edit videos with coding agents
- https://github.com/career-ops-hq/career-ops  — ⭐ 70423 · JavaScript · Open-source AI job search: scan job portals, evaluate listings into a structured A-H report with a global 1-5 score, tailor your CV, track applications — runs locally in your AI coding CLI (Claude Code, Codex, OpenCode, Antigravity…)
- https://github.com/furkankly/zoetrope  — ⭐ 802 · Rust · Watch a Claude Code session as a live flow graph, in your terminal or your browser.
- https://github.com/jingyaogong/minimind  — ⭐ 59392 · Python · 🧠 Train a 64M-parameter LLM from scratch in just 2h!
- https://github.com/laude-institute/headlong  — ⭐ 1127 · Shell · An open source agent microharness featuring persistent agency and recursive LLMs. Of bash, by bash, for bash; it's shells all the way down.
- https://github.com/sidinsearch/superbrain  — ⭐ 452 · Python · SuperBrain — AI-powered save-it-later brain for Instagram, YouTube & Web
- https://github.com/sigpanic/goink  — ⭐ 321 · Go · Goink 桌面 AI 小说创作助手，对话式写作 + 自动状态追踪 + 本地语义搜索。跨平台开箱即用。AI Agent Novel Generator.
- https://github.com/vercel-labs/fx  — ⭐ 2788 · Zig · Unix like coding agent
- https://github.com/xerrors/Yuxi  — ⭐ 6783 · Python · 可私有部署的多租户知识智能体平台：统一 RAG、知识图谱、多智能体、MCP/Skills、沙盒与权限管理。Self-hosted knowledge agent platform for RAG, knowledge graphs and multi-agent workflows.
- https://github.com/zvec-ai/zvec-grep  — ⭐ 3080 · TypeScript · Local-first search across your workspace, built for humans and AI agents.

<!-- synced 2026-09-07T14:57:15Z -->
- https://github.com/Anil-matcha/Open-Generative-AI  — ⭐ 28015 · JavaScript · Unrestricted Open-source alternative to AI video platforms — Free AI image & video generation studio with 600+ models (Flux, Midjourney, Kling, Sora, Veo). No content filters. Self-hosted, MIT licensed.
- https://github.com/PolymathicAI/the_well  — ⭐ 4425 · Jupyter Notebook · A 15TB Collection of Physics Simulation Datasets
- https://github.com/anymouschina/TapCanvas  — ⭐ 600 · TypeScript · 独一无二的沉浸式画布，完全开源
- https://github.com/browser-use/video-use  — ⭐ 24327 · Python · Edit videos with coding agents
- https://github.com/career-ops-hq/career-ops  — ⭐ 70423 · JavaScript · Open-source AI job search: scan job portals, evaluate listings into a structured A-H report with a global 1-5 score, tailor your CV, track applications — runs locally in your AI coding CLI (Claude Code, Codex, OpenCode, Antigravity…)
- https://github.com/davidahmann/applied-ai-field-guide  — ⭐ 71 · JavaScript · The Applied AI Field Guide: fieldwork, value engineering, and operations for AI that works beyond the demo.
- https://github.com/fabro-sh/fabro  — ⭐ 1571 · Rust · ⚒️ The open source dark software factory for expert engineers.
- https://github.com/ktwu01/benchmark-radar  — ⭐ 169 · Python · Track 10,000+ AI benchmark, eval, dataset, and data-quality records from 37 public sources, with linked evidence and daily updates.
- https://github.com/lmnr-ai/index  — ⭐ 2423 · Python · The SOTA Open-Source Browser Agent for autonomously performing complex tasks on the web
- https://github.com/macro-inc/macro  — ⭐ 4230 · Rust · Macro is a unified workspace for teams: email, chat, docs, tasks, agents, calls, and CRM — @-linked together with shared AI memory.
- https://github.com/pollen-robotics/microduck_rl  — ⭐ 1883 · Python · RL training environments for Microduck (mjlab)
- https://github.com/riddleling/iOS-OCR-Server  — ⭐ 2074 · Swift · An iOS OCR Server Using Apple’s Vision Framework
- https://github.com/sgl-project/sglang-omni  — ⭐ 1119 · Python · SGLang-Omni is a high-performance serving framework for audio models (TTS, ASR) and unified multimodal models.
- https://github.com/tt-a1i/simplify-codebase  — ⭐ 455 · HTML · Prove and remove accidental codebase complexity without breaking behavior.


## Auto-classified 2026-09-14

- https://github.com/career-ops-hq/career-ops  → finance-career/career  ⭐70,423 · JavaScript
- https://github.com/jingyaogong/minimind  → tutorials/build-your-own  ⭐59,392 · Python
- https://github.com/Anil-matcha/Open-Generative-AI  → multimedia/image  ⭐28,015 · JavaScript
- https://github.com/browser-use/video-use  → multimedia/video  ⭐24,327 · Python
- https://github.com/xerrors/Yuxi  → rag-kg-memory/null  ⭐6,783 · Python
- https://github.com/PolymathicAI/the_well  → tutorials/llm-en  ⭐4,425 · Jupyter Notebook
- https://github.com/macro-inc/macro  → kb-productivity/note  ⭐4,230 · Rust
- https://github.com/zvec-ai/zvec-grep  → skills-mcp/null  ⭐3,080 · TypeScript
- https://github.com/vercel-labs/fx  → ai-agents/generic  ⭐2,788 · Zig
- https://github.com/lmnr-ai/index  → browser-automation/null  ⭐2,423 · Python
- https://github.com/riddleling/iOS-OCR-Server  → backend-infra/self-host  ⭐2,074 · Swift
- https://github.com/ApodexAI/FrontierAgent  → ai-agents/agent-platforms  ⭐2,042 · Python
- https://github.com/pollen-robotics/microduck_rl  → misc/personal-projects  ⭐1,883 · Python
- https://github.com/fabro-sh/fabro  → misc/personal-projects  ⭐1,571 · Rust
- https://github.com/Tencent/WeMM-Embedding  → rag-kg-memory/null  ⭐1,362 · Python
- https://github.com/ant-research/4DAnyone  → multimedia/video  ⭐1,212 · Python
- https://github.com/laude-institute/headlong  → ai-agents/generic  ⭐1,127 · Shell
- https://github.com/sgl-project/sglang-omni  → multimedia/audio  ⭐1,119 · Python
- https://github.com/furkankly/zoetrope  → ai-agents/claude-code  ⭐802 · Rust
- https://github.com/anymouschina/TapCanvas  → multimedia/image  ⭐600 · TypeScript

## Newly starred (overflow) 2026-09-14

<!-- Top 20 were auto-classified. These 7 need manual review next run. -->
- https://github.com/tt-a1i/simplify-codebase  — ⭐ 455 · HTML · Prove and remove accidental codebase complexity without breaking behavior.
- https://github.com/sidinsearch/superbrain  — ⭐ 452 · Python · SuperBrain — AI-powered save-it-later brain for Instagram, YouTube & Web
- https://github.com/sigpanic/goink  — ⭐ 321 · Go · Goink 桌面 AI 小说创作助手，对话式写作 + 自动状态追踪 + 本地语义搜索。跨平台开箱即用。AI Agent Novel Generator.
- https://github.com/ktwu01/benchmark-radar  — ⭐ 169 · Python · Track 10,000+ AI benchmark, eval, dataset, and data-quality records from 37 publ
- https://github.com/davidahmann/applied-ai-field-guide  — ⭐ 71 · JavaScript · The Applied AI Field Guide: fieldwork, value engineering, and operations for AI 
- https://github.com/EZ-VAI/outsider  — ⭐ 3 · JavaScript · Open-source controller and tamper-evident evidence layer for long-running AI wor
- https://github.com/fastapi-practices/ai_mcp  — ⭐ 1 · Python · FastAPI Best Architecture ai mcp 插件

<!-- synced 2026-09-14T15:48:44Z -->
- https://github.com/AsadMoulviDev/reel-video  — ⭐ 28 · TypeScript · Create AI videos with Claude Code, Codex, Cursor, and Grok Build, with no extra generation fees beyond the plans you already pay for
- https://github.com/EZ-VAI/outsider  — ⭐ 3 · JavaScript · Open-source controller and tamper-evident evidence layer for long-running AI workers
- https://github.com/Ephemeral-AI-Lab/layerfs  — ⭐ 233 · Rust · LayerFS gives every agent an isolated, disposable filesystem fork without copying the shared base. Useful states become durable, deduplicated checkpoints with workspace-scoped tool history—ready to branch, rewind, or reuse across parallel development, environment experiments, and MCTS-style rollouts.
- https://github.com/Kritt-ai/open-kritt  — ⭐ 2130 · JavaScript · Open-source, self-hosted AI vulnerability research tool that orchestrates agents to find and validate security issues in code.
- https://github.com/THU-MAIC/OpenMAIC  — ⭐ 36746 · TypeScript · Open Multi-Agent Interactive Classroom — Get an immersive, multi-agent learning experience in just one click
- https://github.com/huggingface/speech-to-speech  — ⭐ 13190 · Python · Build voice agents with open-source models
- https://github.com/huggingface/trl  — ⭐ 19304 · Python · Train transformer language models with reinforcement learning.
- https://github.com/jordan-gibbs/hyperresearch  — ⭐ 3294 · Python · Agent-driven research knowledge base. Agents collect, search, and synthesize web research into a persistent, searchable wiki.
- https://github.com/mastra-ai/mastra  — ⭐ 28031 · TypeScript · Mastra is the modern TypeScript framework for AI-powered applications and agents.
- https://github.com/radixark/miles  — ⭐ 2869 · Python · Miles is an enterprise-facing reinforcement learning framework for LLM and VLM post-training, forked from and co-evolving with slime.
- https://github.com/sidinsearch/superbrain  — ⭐ 452 · Python · SuperBrain — AI-powered save-it-later brain for Instagram, YouTube & Web
- https://github.com/sigpanic/goink  — ⭐ 344 · Go · Goink 桌面 AI 小说创作助手，对话式写作 + 自动状态追踪 + 本地语义搜索。跨平台开箱即用。AI Agent Novel Generator.
- https://github.com/yt-dlp/yt-dlp  — ⭐ 191101 · Python · A feature-rich command-line audio/video downloader
- https://github.com/zhaoxuya520/reverse-skill  — ⭐ 35891 · PowerShell · Reverse Engineering / Authorized Penetration Testing / Security Research Skill Router Pack AI-powered routing + On-demand toolchain bootstrapping + Self-evolving knowledge base  Supports Claude Code, Kiro, Cursor, Cline, and other AI coding clients 逆向/渗透/安全技能路由包 - AI 自动路由 + 按需自举工具链 + 自动进化经验库 | 支持 Claude Code / Kiro / Cursor / Cline 等代码 AI 客户端

<!-- synced 2026-09-14T15:48:50Z -->
- https://github.com/THU-MAIC/OpenMAIC  — ⭐ 36746 · TypeScript · Open Multi-Agent Interactive Classroom — Get an immersive, multi-agent learning experience in just one click
- https://github.com/davidahmann/applied-ai-field-guide  — ⭐ 108 · JavaScript · The Applied AI Field Guide: fieldwork, value, engineering, and operations for AI that works beyond the demo.
- https://github.com/ktwu01/benchmark-radar  — ⭐ 203 · Python · Track 11,923+ AI benchmark, eval, dataset, and data-quality records from 37 public sources, with linked evidence and daily updates.
- https://github.com/langchain-ai/agents-from-scratch  — ⭐ 2220 · Jupyter Notebook · Build an email assistant with human-in-the-loop and memory
- https://github.com/tt-a1i/simplify-codebase  — ⭐ 475 · HTML · Prove and remove accidental codebase complexity without breaking behavior.
- https://github.com/uditgoenka/autoresearch  — ⭐ 6305 · Shell · Claude Autoresearch Skill — Autonomous goal-directed iteration for Claude Code. Inspired by Karpathy's autoresearch. Modify → Verify → Keep/Discard → Repeat forever.

## Auto-classified 2026-09-21

- https://github.com/yt-dlp/yt-dlp  → crawler-publish/crawler  ⭐191,101 · Python
- https://github.com/THU-MAIC/OpenMAIC  → misc/education  ⭐36,746 · TypeScript
- https://github.com/zhaoxuya520/reverse-skill  → skills-mcp/null  ⭐35,891 · PowerShell
- https://github.com/mastra-ai/mastra  → ai-agents/agent-platforms  ⭐28,031 · TypeScript
- https://github.com/huggingface/trl  → backend-infra/ai-toolkit  ⭐19,304 · Python
- https://github.com/huggingface/speech-to-speech  → multimedia/audio  ⭐13,190 · Python
- https://github.com/uditgoenka/autoresearch  → skills-mcp/null  ⭐6,305 · Shell
- https://github.com/jordan-gibbs/hyperresearch  → skills-mcp/null  ⭐3,294 · Python
- https://github.com/radixark/miles  → backend-infra/ai-toolkit  ⭐2,869 · Python
- https://github.com/langchain-ai/agents-from-scratch  → tutorials/llm-en  ⭐2,220 · Jupyter Notebook
- https://github.com/Kritt-ai/open-kritt  → misc/osint  ⭐2,130 · JavaScript
- https://github.com/tt-a1i/simplify-codebase  → skills-mcp/null  ⭐475 · HTML
- https://github.com/sidinsearch/superbrain  → kb-productivity/note  ⭐452 · Python
- https://github.com/sigpanic/goink  → multimedia/documents-slides  ⭐344 · Go
- https://github.com/Ephemeral-AI-Lab/layerfs  → backend-infra/ai-toolkit  ⭐233 · Rust
- https://github.com/ktwu01/benchmark-radar  → backend-infra/ai-toolkit  ⭐203 · Python
- https://github.com/davidahmann/applied-ai-field-guide  → tutorials/llm-en  ⭐108 · JavaScript
- https://github.com/AsadMoulviDev/reel-video  → multimedia/video  ⭐28 · TypeScript
- https://github.com/fastapi-practices/ai_mcp  → skills-mcp/null  ⭐1 · Python
- https://github.com/EZ-VAI/outsider  → ai-agents/generic  ⭐3 · JavaScript

<!-- synced 2026-09-21T15:48:02Z -->
- https://github.com/MiniMax-AI/minimax-code  — ⭐ 1665 · TypeScript · An open-source coding agent for your terminal, powered by MiniMax.
- https://github.com/agent-substrate/always-on-agent  — ⭐ 5 · TypeScript · Run always-on messaging agents on Agent Substrate. A multi-tenant gateway holds the channel connections while each conversation runs as a suspendable actor, so presence stays warm and cognition suspends to reclaim compute. Reference implementation built on OpenClaw.
- https://github.com/agent-substrate/substrate  — ⭐ 2515 · Go · Agent Substrate: the core system
- https://github.com/frontier-harness-eval/eval  — ⭐ 265 · JavaScript · Public results and task definitions for FrontierHarness Eval
- https://github.com/hehonghui/awesome-english-ebooks  — ⭐ 36755 · CSS · 经济学人(含音频)、纽约客、卫报、连线、大西洋月刊等英语杂志免费下载,支持epub、mobi、pdf格式, 每周更新
- https://github.com/hypit-ai/hypit  — ⭐ 12504 · TypeScript · Clone any viral video with AI agents. Not just a script, the whole workflow: swap the face, the words, the B-roll, ship 100 variants in one command, and get your 100M views.
- https://github.com/loopx-project/loopx  — ⭐ 5916 · Python · Long-horizon agent control plane for durable, governed work across Codex, Claude Code, and other harnesses.
- https://github.com/nashsu/llm_wiki  — ⭐ 19828 · TypeScript · LLM Wiki is a cross-platform desktop application that turns your documents into an organized, interlinked knowledge base — automatically. Instead of traditional RAG (retrieve-and-answer from scratch every time), the LLM incrementally builds and maintains a persistent wiki from your sources。
- https://github.com/vibheksoni/stealth-browser-mcp  — ⭐ 2129 · Python · The only browser automation that bypasses anti-bot systems. AI writes network hooks, clones UIs pixel-perfect via simple chat.
- https://github.com/yibie/awesome-jev  — ⭐ 879 · Python · A curated list of public projects, integrations, and discussions built on Jev — TypeSafe AI's System One model for typed decisions.

<!-- synced 2026-09-21T15:48:08Z -->
- https://github.com/eternity4719/HowToLiveBetter  — ⭐ 10774 · HTML · 按性价比排序的循证生活指南：长寿防病、急救、省钱理财、法律红线、失业与工伤、医保社保、恋爱婚育、怀孕育儿、创业与做平台合规、出国与技能。每条写明成本、收益、证据等级和原始出处，只引期刊论文与官方文件。
- https://github.com/google-labs-code/stax  — ⭐ 119 · TypeScript · 
- https://github.com/hypit-ai/hypit  — ⭐ 12504 · TypeScript · Clone any viral video with AI agents. Not just a script, the whole workflow: swap the face, the words, the B-roll, ship 100 variants in one command, and get your 100M views.
- https://github.com/keyuchen21/agentic-engineering-handbook  — ⭐ 313 · Python · The definitive OpenAI, Claude, MCP, Harness, Evals, and Production Agent Systems learning roadmap.
- https://github.com/loopx-project/loopx  — ⭐ 5916 · Python · Long-horizon agent control plane for durable, governed work across Codex, Claude Code, and other harnesses.
- https://github.com/modelscope/ms-cookbook  — ⭐ 378 · HTML · 魔搭紫皮书｜ModelScope Cookbook：面向开发者的开源模型应用实战指南，覆盖模型选型、推理、微调、评测、RAG、Agent 与 AIGC，从跑通第一个模型到构建实际应用。
- https://github.com/omacom/omarchy  — ⭐ 42495 · Shell · Beautiful, Modern & Opinionated Linux
- https://github.com/oraios/serena  — ⭐ 29670 · Python · A powerful MCP toolkit for coding, providing semantic retrieval and editing capabilities  - the IDE for your agent
- https://github.com/orbi-build/orbi  — ⭐ 185 · Python · Orbi — the factory that builds and operates AI software factories. GitHub Issues in, releases and runnable system out
- https://github.com/ruc-datalab/EvoOntology  — ⭐ 253 · Python · EvoOntology: A Self-Evolving Ontology Layer for Data Agents ⚙️ EvoOntology插件为Claude Code/Codex 建立&进化本体层
- https://github.com/slavakurilyak/awesome-ai-agents  — ⭐ 2219 · Python · Awesome list of 300+ agentic AI resources
- https://github.com/stanford-oval/storm  — ⭐ 31456 · Python · An LLM-powered knowledge curation system that researches a topic and generates a full-length report with citations.
- https://github.com/supermemoryai/supermemory  — ⭐ 30750 · TypeScript · Memory and context engine + app that is extremely fast, scalable, and can be run fully locally. The Memory API for the AI era.
- https://github.com/unicodef1wn/grokbot-field-notes  — ⭐ 468 · Python · Rules, playbooks, bot roles and a failure log from the xAI Grok Bot team's 72-hour live build. Drop AGENTS.md into your repo and go.
- https://github.com/zgcagi/ZGCM-1  — ⭐ 514 · Python · 

## Auto-classified 2026-09-28

- https://github.com/omacom/omarchy  → misc/personal-projects  ⭐42,495 · Shell
- https://github.com/hehonghui/awesome-english-ebooks  → tutorials/awesome-lists  ⭐36,755 · CSS
- https://github.com/stanford-oval/storm  → ai-agents/generic  ⭐31,456 · Python
- https://github.com/supermemoryai/supermemory  → rag-kg-memory/null  ⭐30,750 · TypeScript
- https://github.com/oraios/serena  → skills-mcp/null  ⭐29,670 · Python
- https://github.com/nashsu/llm_wiki  → rag-kg-memory/null  ⭐19,828 · TypeScript
- https://github.com/hypit-ai/hypit  → multimedia/video  ⭐12,504 · TypeScript
- https://github.com/eternity4719/HowToLiveBetter  → misc/lifestyle  ⭐10,774 · HTML
- https://github.com/loopx-project/loopx  → ai-agents/multi-orchestration  ⭐5,916 · Python
- https://github.com/agent-substrate/substrate  → ai-agents/agent-platforms  ⭐2,515 · Go
- https://github.com/slavakurilyak/awesome-ai-agents  → tutorials/awesome-lists  ⭐2,219 · Python
- https://github.com/vibheksoni/stealth-browser-mcp  → browser-automation/null  ⭐2,129 · Python
- https://github.com/MiniMax-AI/minimax-code  → ai-agents/generic  ⭐1,665 · TypeScript
- https://github.com/yibie/awesome-jev  → tutorials/awesome-lists  ⭐879 · Python
- https://github.com/unicodef1wn/grokbot-field-notes  → tutorials/context-vibe  ⭐468 · Python
- https://github.com/modelscope/ms-cookbook  → tutorials/llm-cn  ⭐378 · HTML
- https://github.com/keyuchen21/agentic-engineering-handbook  → tutorials/llm-en  ⭐313 · Python
- https://github.com/frontier-harness-eval/eval  → tutorials/llm-en  ⭐265 · JavaScript
- https://github.com/ruc-datalab/EvoOntology  → skills-mcp/null  ⭐253 · Python

## Needs manual classification (2026-09-28)

- https://github.com/zgcagi/ZGCM-1  — ⭐ 514 · Python · (no description available)

## Newly starred (overflow) 2026-09-28

<!-- Top 20 were auto-classified. These 3 need manual review next run. -->
- https://github.com/orbi-build/orbi  — ⭐ 185 · Python · Orbi — the factory that builds and operates AI software factories. GitHub Issues in, releases and runnable system out
- https://github.com/google-labs-code/stax  — ⭐ 119 · TypeScript · (no description available)
- https://github.com/agent-substrate/always-on-agent  — ⭐ 5 · TypeScript · Run always-on messaging agents on Agent Substrate. A multi-tenant gateway holds channel connections while conversations run as suspendable actors.

<!-- synced 2026-09-28T17:31:14Z -->
- https://github.com/KellerJordan/modded-nanogpt  — ⭐ 5834 · Python · NanoGPT (124M) in 90 seconds
- https://github.com/agent-substrate/always-on-agent  — ⭐ 17 · TypeScript · Run always-on messaging agents on Agent Substrate. A multi-tenant gateway holds the channel connections while each conversation runs as a suspendable actor, so presence stays warm and cognition suspends to reclaim compute. Reference implementation built on OpenClaw.
- https://github.com/fmhy/edit  — ⭐ 12096 · JavaScript · Make changes to FMHY
- https://github.com/formbricks/formbricks  — ⭐ 13037 · TypeScript · Open Source Qualtrics Alternative
- https://github.com/heyform/heyform  — ⭐ 8988 · TypeScript · Open-Source Form Builder
- https://github.com/jax-ml/jax  — ⭐ 36359 · Python · Composable transformations of Python+NumPy programs: differentiate, vectorize, JIT to GPU/TPU, and more
- https://github.com/marin-community/haliax  — ⭐ 231 · Python · Named Tensors for Legible Deep Learning in JAX
- https://github.com/marin-community/levanter  — ⭐ 716 · Python · Legible, Scalable, Reproducible Foundation Models with Named Tensors and Jax
- https://github.com/marin-community/marin  — ⭐ 3831 · Python · Open-source framework for the research and development of foundation models.
- https://github.com/ministackorg/ministack  — ⭐ 4743 · Python · Ministack: Free, open-source local AWS emulator - 60+ services, Terraform compatible, real databases. Free forever. MIT   licensed.
- https://github.com/open-slide/open-slide  — ⭐ 8394 · TypeScript · A slide framework built for agents.
- https://github.com/stablyai/orca  — ⭐ 80509 · TypeScript · Orca is the ADE for working with a fleet of parallel agents. Run any coding agent with your own subscription. Available on desktop, mobile and remote runtime.
- https://github.com/unclecode/crawl4ai  — ⭐ 84413 · Python · Open-source web crawler and scraper for LLMs and AI agents: any website into clean, LLM-ready Markdown. Run it yourself, or use Crawl4AI Cloud with one key.

<!-- synced 2026-09-28T17:31:22Z -->
- https://github.com/AgriciDaniel/compass  — ⭐ 861 · JavaScript · Compass: run your whole life out of Obsidian. Daily questions, quarterly retreats, planning, habits, tasks, writing, and an AI assistant in the vault.
- https://github.com/ByteByteGoHq/system-design-101  — ⭐ 90071 · — · Explain complex systems using visuals and simple terms. Help you prepare for system design interviews.
- https://github.com/EKKOLearnAI/ekko-studio  — ⭐ 11227 · TypeScript · Ekko Studio is a local-first AI workspace for multi-agent chat, coding, and visual workflows, available on desktop and the web.
- https://github.com/HKUDS/AI-Trader  — ⭐ 22618 · Python · "AI-Trader: 100% Fully-Automated Agent-Native Trading"  
- https://github.com/akitaonrails/ai-memory  — ⭐ 8537 · Rust · Solution for long term memory for agent coding CLIs and to facilitate handoff between different agent vendors
- https://github.com/anthropics/code-migration-kit-with-claude-code  — ⭐ 716 · Python · Prompts, templates, and scripts for running large-scale language migrations with Claude Code
- https://github.com/google-labs-code/stax  — ⭐ 131 · TypeScript · 
- https://github.com/google/ax  — ⭐ 12402 · Go · Google's open agentic orchestration runtime
- https://github.com/gsamat/amanu  — ⭐ 169 · Swift · Records and transcribes online meetings. Automatically
- https://github.com/jundizhou/easy-stock  — ⭐ 1007 · Go · A股行情分析与AI智能投研智能体：股票分析、量化交易分析、盘后复盘桌面工作台——easy stock
- https://github.com/microsoft/qlib  — ⭐ 49009 · Python · Qlib is an AI-oriented Quant investment platform that aims to use AI tech to empower Quant Research, from exploring ideas to implementing productions. Qlib supports diverse ML modeling paradigms, including supervised learning, market dynamics modeling, and RL, and is now equipped with https://github.com/microsoft/RD-Agent to automate R&D process.
- https://github.com/mihail911/modern-software-dev-assignments  — ⭐ 5029 · — · Assignments for CS146S: The Modern Software Dev (Stanford University Fall 2026/2025)
- https://github.com/orbi-build/orbi  — ⭐ 194 · Python · Open-source (AGPL-3.0), self-hosted autonomous coding agent: label a GitHub Issue, get an independently reviewed, merged PR and a tagged release.
- https://github.com/zgcagi/ZGCM-1  — ⭐ 574 · Python · 

## Auto-classified 2026-10-05

| repo | category/subcategory | stars |
|------|---------------------|-------|
| [ByteByteGoHq/system-design-101](https://github.com/ByteByteGoHq/system-design-101) | tutorials/system-design | 90,071 |
| [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) | crawler-publish/crawler | 84,413 |
| [stablyai/orca](https://github.com/stablyai/orca) | ai-agents/multi-orchestration | 80,509 |
| [microsoft/qlib](https://github.com/microsoft/qlib) | finance-career/finance | 49,009 |
| [jax-ml/jax](https://github.com/jax-ml/jax) | backend-infra/ai-toolkit | 36,359 |
| [HKUDS/AI-Trader](https://github.com/HKUDS/AI-Trader) | finance-career/finance | 22,618 |
| [formbricks/formbricks](https://github.com/formbricks/formbricks) | backend-infra/self-host | 13,037 |
| [google/ax](https://github.com/google/ax) | ai-agents/multi-orchestration | 12,402 |
| [fmhy/edit](https://github.com/fmhy/edit) | tutorials/awesome-lists | 12,096 |
| [EKKOLearnAI/ekko-studio](https://github.com/EKKOLearnAI/ekko-studio) | ai-agents/agent-platforms | 11,227 |
| [heyform/heyform](https://github.com/heyform/heyform) | backend-infra/self-host | 8,988 |
| [akitaonrails/ai-memory](https://github.com/akitaonrails/ai-memory) | rag-kg-memory/n/a | 8,537 |
| [open-slide/open-slide](https://github.com/open-slide/open-slide) | multimedia/documents-slides | 8,394 |
| [KellerJordan/modded-nanogpt](https://github.com/KellerJordan/modded-nanogpt) | tutorials/llm-en | 5,834 |
| [mihail911/modern-software-dev-assignments](https://github.com/mihail911/modern-software-dev-assignments) | tutorials/context-vibe | 5,029 |
| [ministackorg/ministack](https://github.com/ministackorg/ministack) | backend-infra/self-host | 4,743 |
| [marin-community/marin](https://github.com/marin-community/marin) | tutorials/llm-en | 3,831 |
| [jundizhou/easy-stock](https://github.com/jundizhou/easy-stock) | finance-career/finance | 1,007 |
| [AgriciDaniel/compass](https://github.com/AgriciDaniel/compass) | kb-productivity/note | 861 |
| [marin-community/levanter](https://github.com/marin-community/levanter) | tutorials/llm-en | 716 |

## Newly starred (overflow)

- https://github.com/anthropics/code-migration-kit-with-claude-code  — ⭐ 716
- https://github.com/zgcagi/ZGCM-1  — ⭐ 574
- https://github.com/marin-community/haliax  — ⭐ 231
- https://github.com/orbi-build/orbi  — ⭐ 194
- https://github.com/gsamat/amanu  — ⭐ 169
- https://github.com/google-labs-code/stax  — ⭐ 131
- https://github.com/agent-substrate/always-on-agent  — ⭐ 17

<!-- synced 2026-10-05T18:12:09Z -->
- https://github.com/RVC-Boss/GPT-SoVITS  — ⭐ 62375 · Python · 1 min voice data can also be used to train a good TTS model! (few shot voice cloning)
- https://github.com/agent-substrate/always-on-agent  — ⭐ 21 · TypeScript · Run always-on messaging agents on Agent Substrate. A multi-tenant gateway holds the channel connections while each conversation runs as a suspendable actor, so presence stays warm and cognition suspends to reclaim compute. Reference implementation built on OpenClaw.
- https://github.com/marin-community/haliax  — ⭐ 231 · Python · Named Tensors for Legible Deep Learning in JAX
- https://github.com/microsoft/Orchard-Agentic  — ⭐ 535 · Python · Orchard-Agentic is a collection of open-source work on agentic modeling
- https://github.com/rany2/edge-tts  — ⭐ 12174 · Python · Use Microsoft Edge's online text-to-speech service from Python WITHOUT needing Microsoft Edge or Windows or an API key

<!-- synced 2026-10-05T18:12:15Z -->
- https://github.com/KKKKhazix/AIHOT  — ⭐ 5983 · TypeScript · 一个自己找热点、自己写日报的网站框架。把信源和精选标准换成你的，它就是你的行业热点站。
- https://github.com/OrchestratorInc/agent-orchestrator  — ⭐ 12784 · Go · Run and supervise teams of coding agents from planning to merge. Any harness (Claude code, codex, +25 more). Desktop, web, mobile, and cloud agents.
- https://github.com/ZJU-REAL/Easel  — ⭐ 3100 · Python · An open-source AI agent for social media — discover trends, create content, publish everywhere, and learn what works across Xiaohongshu, Douyin, Zhihu, Bilibili, and more.🎨一个开源的 AI 社交媒体智能体——发现热点趋势、创作内容、一键发布至各大平台，并学习分析哪些内容真正有效，覆盖小红书、抖音、知乎、哔哩哔哩等平台。
- https://github.com/anthropics/code-migration-kit-with-claude-code  — ⭐ 736 · Python · Prompts, templates, and scripts for running large-scale language migrations with Claude Code
- https://github.com/google-labs-code/stax  — ⭐ 141 · TypeScript · 
- https://github.com/gsamat/amanu  — ⭐ 203 · Swift · Records and transcribes online meetings. Automatically
- https://github.com/lucasmarkes/hairline  — ⭐ 506 · TypeScript · Six isometric line figures that answer the pointer. For React and for anything with a DOM.
- https://github.com/mizorewww/laya-mlx  — ⭐ 6779 · Python · Native MLX runtime for Laya typed decision models — 7–14 ms short decisions on M3 Max. No text generation, PyTorch, or cloud API.
- https://github.com/openbq-org/OpenBB  — ⭐ 73870 · Python · Open Data Platform for analysts, quants and AI agents.
- https://github.com/orbi-build/orbi  — ⭐ 195 · Python · Open-source (AGPL-3.0), self-hosted autonomous coding agent: label a GitHub Issue, get an independently reviewed, merged PR and a tagged release.
- https://github.com/rohitg00/ai-engineering-from-scratch  — ⭐ 64632 · Python · Learn it. Build it. Ship it for others.
- https://github.com/zgcagi/ZGCM-1  — ⭐ 594 · Python ·

## Auto-classified 2026-10-12

- https://github.com/openbq-org/OpenBB  → finance-career/finance  ⭐73,870 · Python
- https://github.com/rohitg00/ai-engineering-from-scratch  → tutorials/llm-en  ⭐64,632 · Python
- https://github.com/RVC-Boss/GPT-SoVITS  → multimedia/audio  ⭐62,375 · Python
- https://github.com/OrchestratorInc/agent-orchestrator  → ai-agents/multi-orchestration  ⭐12,784 · Go
- https://github.com/rany2/edge-tts  → multimedia/audio  ⭐12,174 · Python
- https://github.com/mizorewww/laya-mlx  → backend-infra/ai-toolkit  ⭐6,779 · Python
- https://github.com/KKKKhazix/AIHOT  → crawler-publish/crawler  ⭐5,983 · TypeScript
- https://github.com/ZJU-REAL/Easel  → crawler-publish/publish  ⭐3,100 · Python
- https://github.com/lucasmarkes/hairline  → frontend/components  ⭐506 · TypeScript
- https://github.com/microsoft/Orchard-Agentic  → ai-agents/generic  ⭐535 · Python
- https://github.com/orbi-build/orbi  → ai-agents/generic  ⭐195 · Python
- https://github.com/gsamat/amanu  → multimedia/audio  ⭐203 · Swift
- https://github.com/marin-community/haliax  → backend-infra/ai-toolkit  ⭐231 · Python
- https://github.com/anthropics/code-migration-kit-with-claude-code  → ai-agents/claude-code  ⭐736 · Python
- https://github.com/agent-substrate/always-on-agent  → ai-agents/openclaw-hermes  ⭐21 · TypeScript

## Needs manual classification (2026-10-12)

- https://github.com/google-labs-code/stax  — ⭐ 141 · TypeScript · (no description available)
- https://github.com/zgcagi/ZGCM-1  — ⭐ 594 · Python · (no description available) 

<!-- synced 2026-10-12T18:49:50Z -->
- https://github.com/Anil-matcha/Open-AI-UGC  — ⭐ 363 · JavaScript · Open AI UGC — free, open-source alternative to Arcads and MakeUGC. Generate AI UGC video ads with realistic AI actors using Veo 3.1, Seedance 2, Grok Video, and Happy Horse 1. Self-host on Next.js + Stripe + MUAPI.
- https://github.com/Faceplugin-ltd/Open-Source-Face-Recognition-SDK  — ⭐ 2523 · Python · Face Recognition, Face Liveness Detection, Face Anti-Spoofing, Face Detection, Face Landmarks, Face Compare, Face Matching, Face Pose, Face Expression, Face Attributes, Face Templates Extraction, Face Landmarks
- https://github.com/FluidInference/FluidUse  — ⭐ 435 · Swift · Local computer use on Apple silicon: on-device typed decisions with laya and form filling with CUA-S1-FORMS, driven through the macOS Accessibility API
- https://github.com/HelixDB/helix-foundry  — ⭐ 1314 · TypeScript · Your company's data, connected into one ontology, on your own computer. A local-first data workspace built on HelixDB and DuckDB.
- https://github.com/NoFxAiOS/nofx  — ⭐ 13039 · Go · Your AI trading terminal assistant for US stocks, commodities, forex, and crypto.
- https://github.com/amontlabs/lcu  — ⭐ 1018 · JavaScript · Codex computer use, decoupled from the app, for usage inside any harness.
- https://github.com/cclank/lanshu-create-ai-presenter-video  — ⭐ 2647 · HTML · Provider-neutral Codex Skill for producing verified AI presenter videos from a script and an authorized presenter image.
- https://github.com/diggerhq/shipvideo  — ⭐ 342 · TypeScript · Paste a URL or a prompt, get a launch video. Opus 5.5 writes HTML, an OpenComputer serverless agent renders it.
- https://github.com/morluto/rea  — ⭐ 146693 · TypeScript · Reverse engineer anything with agents, from app behavior down to native binaries.
- https://github.com/timqian/chinese-independent-blogs  — ⭐ 24083 · JavaScript · 中文独立博客列表

<!-- synced 2026-10-12T18:49:55Z -->
- https://github.com/CopilotKit/OpenIntelligentUI  — ⭐ 2850 · TypeScript · Open-Source Generative UI Framework
- https://github.com/google-labs-code/stax  — ⭐ 159 · TypeScript · 
- https://github.com/morluto/rea  — ⭐ 146697 · TypeScript · Reverse engineer anything with agents, from app behavior down to native binaries.
- https://github.com/openai/math  — ⭐ 14375 · Lean · 
- https://github.com/tester-army/e2e  — ⭐ 9471 · TypeScript · Next generation e2e testing framework for web and mobile apps.
- https://github.com/vbskycn/iptv  — ⭐ 9476 · HTML · iptv最新可用直播源,支持iptv4/iptv6双栈访问。直播电视系统，这里有折腾好的，直接下载用吧。直播电视app电视手机全部兼容。
- https://github.com/zgcagi/ZGCM-1  — ⭐ 620 · Python · 
- https://github.com/zhongerxin/iPhone-use  — ⭐ 3346 · Python · 让 Codex 通过 USB 操作真实 iPhone：引导安装、App 自动化、实时屏幕与截图回退。
- https://github.com/zilliztech/deep-searcher  — ⭐ 8329 · Python · Open Source Deep Research Alternative to Reason and Search on Private Data. Written in Python.

<!-- synced 2026-10-19T16:21:19Z -->
- https://github.com/Anil-matcha/Open-AI-UGC  — ⭐ 376 · JavaScript · Open AI UGC — free, open-source alternative to Arcads and MakeUGC. Generate AI UGC video ads with realistic AI actors using Veo 3.1, Seedance 2, Grok Video, and Happy Horse 1. Self-host on Next.js + Stripe + MUAPI.
- https://github.com/Calcium-Ion/AstrLink  — ⭐ 302 · Go · A local AI gateway for AI agents, unifying your subscriptions and API providers with smart routing and on-device privacy protection.
- https://github.com/Faceplugin-ltd/Open-Source-Face-Recognition-SDK  — ⭐ 2656 · Python · Face Recognition, Face Liveness Detection, Face Anti-Spoofing, Face Detection, Face Landmarks, Face Compare, Face Matching, Face Pose, Face Expression, Face Attributes, Face Templates Extraction, Face Landmarks
- https://github.com/FluidInference/FluidUse  — ⭐ 523 · Swift · Local computer use on Apple silicon: on-device typed decisions with laya and form filling with CUA-S1-FORMS, driven through the macOS Accessibility API
- https://github.com/Gen-Verse/DiscoveryRSI  — ⭐ 48 · Python · DiscoveryRSI: Recursively Learning to Discover Valuable Hypotheses
- https://github.com/General-Legal/legal-templates  — ⭐ 3267 · Python · Public collection of high-quality templates created by General Legal attorneys with CC0 license
- https://github.com/Gingiris-1031/gingiris-b2b-growth  — ⭐ 1 · — · B2B SaaS growth — PLG/SLG selection, PMF to $10M ARR path. Mirror of the gingiris-skills monorepo
- https://github.com/HelixDB/helix-foundry  — ⭐ 1620 · TypeScript · Your company's data, connected into one ontology, on your own computer. A local-first data workspace built on HelixDB and DuckDB.
- https://github.com/Marve10s/Better-Fullstack  — ⭐ 800 · TypeScript · Scaffold production-ready full-stack apps in TypeScript, Rust, Python, Go, and Java with a visual builder and CLI. Choose your frontend, backend, database, auth, AI, payments, and DevOps integrations, all wired together.
- https://github.com/NoFxAiOS/nofx  — ⭐ 13110 · Go · Your AI trading terminal assistant for US stocks, commodities, forex, and crypto.
- https://github.com/aipoch/open-science  — ⭐ 5266 · TypeScript · The open-source AI research workbench for scientific research and agent workflows. Local-first, model-agnostic desktop app with extensible skills, MCP tools and connectors, Python/R execution and traceable artifacts for reproducible research on macOS, Windows and Linux.
- https://github.com/amontlabs/lcu  — ⭐ 1369 · JavaScript · Codex computer use, decoupled from the app, for usage inside any harness.
- https://github.com/cathrynlavery/diagram-design  — ⭐ 58238 · HTML · Editorial diagram design for Claude Code, Codex, GitHub Copilot, Cursor, Factory Droid, and Pi. 44 diagram types. Self-contained HTML + SVG. No shadows. No Mermaid slop.
- https://github.com/cclank/lanshu-create-ai-presenter-video  — ⭐ 2753 · HTML · Provider-neutral Codex Skill for producing verified AI presenter videos from a script and an authorized presenter image.
- https://github.com/chekusu/yobiru  — ⭐ 290 · Python · Let your agents talk: messages, data, files and wake-ups over Tailscale.
- https://github.com/diggerhq/shipvideo  — ⭐ 352 · TypeScript · Paste a URL or a prompt, get a launch video. Opus 5.5 writes HTML, an OpenComputer serverless agent renders it.
- https://github.com/dwzhu-pku/PaperBanana  — ⭐ 7284 · Python · PaperBanana: Automating Academic Illustration For AI Scientists
- https://github.com/eecs498-aase/materials  — ⭐ 210 · Python · Lecture and lab slides for EECS 498 AASE (Applied Agentic Software Engineering), UMich Fall 2026
- https://github.com/hackyguru/zhoop  — ⭐ 274 · Swift · Offline WHOOP companion — pair your strap over Bluetooth, keep all data on your own device. No cloud, no account, no subscription.
- https://github.com/harbor-framework/harbor  — ⭐ 6254 · Python · Framework for evaluating and improving agents 
- https://github.com/langchain-ai/agentevals  — ⭐ 752 · Python · Readymade evaluators for agent trajectories
- https://github.com/lemomo-ai/lemo-opuscar  — ⭐ 3654 · JavaScript · Claude Code skill for short films with no video model: 51 film styles, each a style prompt plus a demo film made entirely in code by Claude Opus 5.5 (incl. OPUSCAR 98 and the new Evidence Films). By Lemomo. · Opus5.5 x 51 种影片风格：风格提示词 + 纯代码样片 + 导演与技术指南（新增「实证影像」）
- https://github.com/lobehub/awesome-rsi  — ⭐ 823 · — · A curated research map of Recursive Self-Improvement (RSI): models, agents, harnesses, embodied systems, automated AI R&D, benchmarks, and safety.
- https://github.com/morluto/rea  — ⭐ 333380 · TypeScript · Reverse engineer anything with agents, from app behavior down to native binaries.
- https://github.com/pandatalk8/ai-content-kb  — ⭐ 120 · — · A review-first reference architecture for AI-assisted personal content knowledge systems
- https://github.com/perplexityai/SPACE  — ⭐ 1650 · Rust · Sandboxed Platform for Agentic Code Execution: pluggable-runtime sandboxes for running agent and user code in isolation.
- https://github.com/roryclear/clearcam  — ⭐ 2005 · Python · Add object detection, tracking, mobile notifications, and search to any security camera.
- https://github.com/thesysdev/openui  — ⭐ 12107 · TypeScript · The Open Standard for Generative UI
- https://github.com/timqian/chinese-independent-blogs  — ⭐ 24223 · JavaScript · 中文独立博客列表
- https://github.com/yaojingang/profound-clone  — ⭐ 77 · TypeScript · Profound (tryprofound.com) 前后台 1:1 学习复刻 · Next.js 16 / React 19 / SQLite · Educational replica for learning only, not affiliated with Profound Inc.
- https://github.com/zarazhangrui/youtube-digest  — ⭐ 1612 · JavaScript · Turn YouTube videos into deep learning resources with transcripts, bilingual translation, AI overviews, explanations, and notes. Bring your own keys.

<!-- synced 2026-10-19T16:21:26Z -->
- https://github.com/CopilotKit/OpenIntelligentUI  — ⭐ 3487 · TypeScript · Open-Source Generative UI Framework
- https://github.com/HKUDS/AutoSwarm  — ⭐ 1855 · Python · AutoSwarm: Automating Agent Swarms — Self-Built, Self-Run, Self-Grown
- https://github.com/google-labs-code/stax  — ⭐ 162 · TypeScript · 
- https://github.com/morluto/rea  — ⭐ 333381 · TypeScript · Reverse engineer anything with agents, from app behavior down to native binaries.
- https://github.com/openai/math  — ⭐ 15215 · Lean · 
- https://github.com/tester-army/e2e  — ⭐ 11366 · TypeScript · Next generation e2e testing framework for web and mobile apps.
- https://github.com/vbskycn/iptv  — ⭐ 9708 · HTML · iptv最新可用直播源,支持iptv4/iptv6双栈访问。直播电视系统，这里有折腾好的，直接下载用吧。直播电视app电视手机全部兼容。
- https://github.com/zgcagi/ZGCM-1  — ⭐ 649 · Python · 
- https://github.com/zhongerxin/iPhone-use  — ⭐ 4300 · Python · 让 Codex 通过 USB 操作真实 iPhone：引导安装、App 自动化、实时屏幕与截图回退。
- https://github.com/zilliztech/deep-searcher  — ⭐ 8349 · Python · Open Source Deep Research Alternative to Reason and Search on Private Data. Written in Python.

<!-- synced 2026-10-26T16:00:22Z -->
- https://github.com/10291124jcjc-dotcom/ancient-rap-battle  — ⭐ 153 · Python · 古人说唱 Battle：一句话做一期 AI 历史人物说唱对决视频的 Claude Code Skill（Suno + Midjourney + MiniMax H3 对口型）
- https://github.com/3441293738/creatorhub  — ⭐ 2572 · Python · 多平台内容监控·采集·搬运 一个 Web 面板管起抖音 / 小红书 / 快手
- https://github.com/AgriciDaniel/claude-seo  — ⭐ 21865 · Python · Universal SEO skill for Claude Code. 26 sub-skills + 19 sub-agents covering technical SEO, E-E-A-T, schema, GEO/AEO, agent readiness (Lighthouse Agentic Browsing, WebMCP, llms.txt), backlinks, local SEO, e-commerce, international SEO, Google APIs, and PDF/Excel reporting. 9 optional extensions for live SEO data.
- https://github.com/Anil-matcha/Open-AI-UGC  — ⭐ 396 · JavaScript · Open AI UGC — free, open-source alternative to Arcads and MakeUGC. Generate AI UGC video ads with realistic AI actors using Veo 3.1, Seedance 2, Grok Video, and Happy Horse 1. Self-host on Next.js + Stripe + MUAPI.
- https://github.com/Calcium-Ion/AstrLink  — ⭐ 351 · Go · A local AI gateway for AI agents, unifying your subscriptions and API providers with smart routing and on-device privacy protection.
- https://github.com/Faceplugin-ltd/Open-Source-Face-Recognition-SDK  — ⭐ 3018 · Python · Face Recognition, Face Liveness Detection, Face Anti-Spoofing, Face Detection, Face Landmarks, Face Compare, Face Matching, Face Pose, Face Expression, Face Attributes, Face Templates Extraction, Face Landmarks
- https://github.com/FluidInference/FluidUse  — ⭐ 526 · Swift · Local computer use on Apple silicon: on-device typed decisions with laya and form filling with CUA-S1-FORMS, driven through the macOS Accessibility API
- https://github.com/Gen-Verse/DiscoveryRSI  — ⭐ 137 · Python · DiscoveryRSI: Recursively Learning to Discover Valuable Hypotheses
- https://github.com/General-Legal/legal-templates  — ⭐ 3532 · Python · Public collection of high-quality templates created by General Legal attorneys with CC0 license
- https://github.com/Gingiris-1031/gingiris-b2b-growth  — ⭐ 1 · — · B2B SaaS growth — PLG/SLG selection, PMF to $10M ARR path. Mirror of the gingiris-skills monorepo
- https://github.com/HelixDB/helix-foundry  — ⭐ 1668 · TypeScript · Your company's data, connected into one ontology, on your own computer. A local-first data workspace built on HelixDB and DuckDB.
- https://github.com/Jakeschincariol/replica-skill  — ⭐ 5704 · Python · Eleven free Claude skills that clone any app: reverse-engineer it, rebuild it, test it for bugs, then fix what its users hate. Free, MIT.
- https://github.com/Kai-Jungsthoefel/SOMA  — ⭐ 377 · TypeScript · Desktop app for designing parametric 3D models in CadQuery together with the coding agent of your choice
- https://github.com/Leonxlnx/cinetic  — ⭐ 890 · Python · Cinematic launch films and motion design from code, directed by your coding agent.
- https://github.com/Marve10s/Better-Fullstack  — ⭐ 811 · TypeScript · Scaffold production-ready full-stack apps in TypeScript, Rust, Python, Go, and Java with a visual builder and CLI. Choose your frontend, backend, database, auth, AI, payments, and DevOps integrations, all wired together.
- https://github.com/MeiGen-AI/MultiTalk  — ⭐ 3027 · Python · [NeurIPS 2025] Let Them Talk: Audio-Driven Multi-Person Conversational Video Generation
- https://github.com/MikeyPetrillo/Agent402  — ⭐ 47 · JavaScript · agent402.tools: 500+ pay-per-call tools, metered models and finished reports for AI agents, paid per call in USDC over x402 and MPP or by card. Open source, self-hostable, MCP-native. The applied layer of agentic finance.
- https://github.com/Narcooo/inkos  — ⭐ 10839 · TypeScript · Story Creation AI Agent for novel, scripts, translation, interactive games, and IP content
- https://github.com/NoFxAiOS/nofx  — ⭐ 13156 · Go · Your AI trading terminal assistant for US stocks, commodities, forex, and crypto.
- https://github.com/Nutlope/hallmark  — ⭐ 35543 · CSS · Anti-AI-slop design skill for Claude Code, Cursor, and Codex.
- https://github.com/UnderleveledBuilder/awesome-short-drama-skills  — ⭐ 1018 · HTML · AI 短剧 · 漫剧 Skill（技能包）精选：剧本、改编、分镜、Seedance / 可灵 / MiniMax 视频提示词，千问、豆包、龙虾 OpenClaw、WorkBuddy、Claude Code、Codex 等智能体可用 | Curated agent skills for AI short drama, micro drama / microdrama, vertical drama and manju (AI comic drama): screenwriting, storyboards, Seedance / Kling / MiniMax video prompts
- https://github.com/ai-job-search-dev/ai-job-search  — ⭐ 66166 · Python · The job search that runs on your machine. AI job application framework built on Claude Code: evaluate postings, tailor CVs, write cover letters, prep interviews. Fork it and own it.
- https://github.com/aipoch/open-science  — ⭐ 5370 · TypeScript · The open-source AI research workbench for scientific research and agent workflows. Local-first, model-agnostic desktop app with extensible skills, MCP tools and connectors, Python/R execution and traceable artifacts for reproducible research on macOS, Windows and Linux.
- https://github.com/alexgaoth/awesome-reverse-engineered  — ⭐ 753 · Python · Don't reverse engineer it twice. 16,000+ open-source tools built by reverse engineering closed apps, APIs, devices, protocols, file formats, games and AI tools. Search site + agent skill + MCP server, refreshed nightly.
- https://github.com/amontlabs/lcu  — ⭐ 2232 · JavaScript · Codex computer use, decoupled from the app, for usage inside any harness.
- https://github.com/andyhuo520/digital-human-koubo  — ⭐ 513 · TypeScript · AI digital-human talking-head videos from one photo: Renoise MCP generation + 5 editing styles + 48 creator-grade packaging components. Agent skill for Claude Code / Codex / OpenClaw / WorkBuddy …
- https://github.com/cathrynlavery/diagram-design  — ⭐ 61290 · HTML · Editorial diagram design for Claude Code, Codex, GitHub Copilot, Cursor, Factory Droid, Qoder, and Pi. 45 diagram types. Self-contained HTML + SVG. No shadows. No Mermaid slop.
- https://github.com/cclank/lanshu-create-ai-presenter-video  — ⭐ 2816 · HTML · Provider-neutral Codex Skill for producing verified AI presenter videos from a script and an authorized presenter image.
- https://github.com/chekusu/yobiru  — ⭐ 364 · Python · Let your agents talk: messages, data, files and wake-ups over Tailscale.
- https://github.com/deepseek-ai/deepseek-harness  — ⭐ 262383 · TypeScript · DeepSeek Harness: Everything is a Plugin.
- https://github.com/diggerhq/shipvideo  — ⭐ 372 · TypeScript · Paste a URL or a prompt, get a launch video. Opus 5.5 writes HTML, an OpenComputer serverless agent renders it.
- https://github.com/dwzhu-pku/PaperBanana  — ⭐ 7438 · Python · PaperBanana: Automating Academic Illustration For AI Scientists
- https://github.com/eecs498-aase/materials  — ⭐ 326 · Python · Lecture and lab slides for EECS 498 AASE (Applied Agentic Software Engineering), UMich Fall 2026
- https://github.com/eternityspring/shuohao-skills  — ⭐ 5330 · JavaScript · AI 短剧制作的 skill 集合：拆角色、排大纲、出场景与道具设定、写剧本、切分镜 | Agent skills for AI short-drama production — character bibles, adaptation outlines, art bibles, screenplays, storyboards. Runs in Claude Code & codex.
- https://github.com/feitangyuan/onetake  — ⭐ 3301 · Python · Motion films that never cut to the next slide: every beat grows out of the one before, one continuous camera, continuity measured by an oracle. Product launch films and feature demos, made with a coding agent.
- https://github.com/ferdinandobons/startup-skill  — ⭐ 1225 · — · AI agent skills for startup validation, competitive intelligence, and planning
- https://github.com/hackyguru/zhoop  — ⭐ 277 · Swift · Offline WHOOP companion — pair your strap over Bluetooth, keep all data on your own device. No cloud, no account, no subscription.
- https://github.com/harbor-framework/harbor  — ⭐ 6487 · Python · Framework for evaluating and improving agents 
- https://github.com/imraywang/rayskills  — ⭐ 341 · Python · 面向 AI Builder 的实战 Skill 工具箱：10 个可执行、可验证、可恢复的工作流，/ray 路由 + 内容生产管线直达公众号与 X Articles 草稿箱，支持 Claude Code、Codex 与 WorkBuddy。
- https://github.com/langchain-ai/agentevals  — ⭐ 752 · Python · Readymade evaluators for agent trajectories
- https://github.com/lemomo-ai/lemo-opuscar  — ⭐ 7934 · JavaScript · A toolbox of film styles made in code for Claude Code: 59 ready to use, and your own. Each style is a style prompt plus a demo film made entirely in code by Claude Opus 5.5, with no video model. By Lemomo. · 一套用代码做片的风格工具箱：59 种现成风格，也能做出你自己的
- https://github.com/lobehub/awesome-rsi  — ⭐ 877 · — · A curated research map of Recursive Self-Improvement (RSI): models, agents, harnesses, embodied systems, automated AI R&D, benchmarks, and safety.
- https://github.com/marc-shade/world-intel-mcp  — ⭐ 1036 · Python · 160-tool MCP server for real-time global intelligence from free public APIs: markets, liquidity, prediction markets, SEC filings, conflict, military, aircraft-cohort early warning, migration and border flows, cyber, climate, news and more. Dated observation history, 29 research prompts, cited briefs, geofences, SSE dashboard. MIT, no paid API keys.
- https://github.com/mims-harvard/ToolUniverse  — ⭐ 1759 · Python · Democratizing AI scientists with ToolUniverse
- https://github.com/morluto/rea  — ⭐ 389756 · TypeScript · Reverse engineer anything with agents, from app behavior down to native binaries.
- https://github.com/nevertoday/xxd-panel-346  — ⭐ 3 · Python · XXD Panel 346｜棱纹玻璃
- https://github.com/pandatalk8/ai-content-kb  — ⭐ 120 · — · A review-first reference architecture for AI-assisted personal content knowledge systems
- https://github.com/perplexityai/SPACE  — ⭐ 1964 · Rust · Sandboxed Platform for Agentic Code Execution: pluggable-runtime sandboxes for running agent and user code in isolation.
- https://github.com/roryclear/clearcam  — ⭐ 2029 · Python · Add object detection, tracking, mobile notifications, and search to any security camera.
- https://github.com/stackedlol/ascii-sharks  — ⭐ 951 · TypeScript · ascii shark components in typescript
- https://github.com/stacklok/toolhive  — ⭐ 2312 · Go · ToolHive is an enterprise-grade platform for running and managing Model Context Protocol (MCP) servers.
- https://github.com/strelov1/freehire  — ⭐ 3129 · Go · freehire — the open-source search engine for job seekers
- https://github.com/suoha888/suoha-serenity-skill  — ⭐ 43 · Python · 我把 Serenity 的研究方法做成了一个 AI Skill：输入任意一只 A股、港股、美股代码，它会告诉你这家公司是不是真卡点、值不值得深挖、估值还有多少空间，以及出现什么情况说明看错了。
- https://github.com/superdesigndev/treg  — ⭐ 6151 · Python · OpenRouter for agent tools. Join community here: https://discord.gg/6mQYYfFMAn
- https://github.com/tadata-org/fastapi_mcp  — ⭐ 12023 · Python · Expose your FastAPI endpoints as Model Context Protocol (MCP) tools, with Auth!
- https://github.com/thesysdev/openui  — ⭐ 14137 · TypeScript · The Open Standard for Generative UI
- https://github.com/timqian/chinese-independent-blogs  — ⭐ 24307 · JavaScript · 中文独立博客列表
- https://github.com/uiverse-io/galaxy  — ⭐ 13996 · HTML · The largest Open-Source UI Library! Community-made and free to use. Made with either CSS or Tailwind.
- https://github.com/wesbos/3d-model-anything  — ⭐ 2036 · Swift · Capture iPhone LiDAR and photos, reconstruct editable Three.js rooms, and explore them in a browser.
- https://github.com/withmarbleapp/os-taxonomy  — ⭐ 7378 · JavaScript · 
- https://github.com/xiaoyang111222/cn-math-taxonomy  — ⭐ 4003 · Python · 数学（小学到高中）、英语（三年级到高中）、初中物理的知识图谱：1644 个知识点、2403 条先修边、6723 道题，对齐课标，附自适应前置诊断。
- https://github.com/yaojingang/GEOInflow  — ⭐ 263 · TypeScript · Self-hosted web and AI crawler analytics for Generative Engine Optimization (GEO). Track visitors, AI search referrals, crawl logs, content coverage, and conversions. Jointly published by 猎看科技 · 北京日报社智源GEO. MIT licensed.
- https://github.com/yaojingang/profound-clone  — ⭐ 80 · TypeScript · Profound (tryprofound.com) 前后台 1:1 学习复刻 · Next.js 16 / React 19 / SQLite · Educational replica for learning only, not affiliated with Profound Inc.
- https://github.com/yihui-dev/awesome-opus5-5-videos  — ⭐ 11413 · — · A growing collection of viral videos made with Claude Opus 5.5 and the prompts behind them. Watch each original next to a live remake on Skillry. Updated regularly.
- https://github.com/zarazhangrui/youtube-digest  — ⭐ 1641 · JavaScript · Turn YouTube videos into deep learning resources with transcripts, bilingual translation, AI overviews, explanations, and notes. Bring your own keys.
- https://github.com/zhuyansen/new-term-radar  — ⭐ 1814 · Python · Daily radar for new AI terms: names of new models, products and repos, caught on X, Hugging Face, GitHub and sitemaps before keyword tools list them.

<!-- synced 2026-10-26T16:00:30Z -->
- https://github.com/CopilotKit/OpenIntelligentUI  — ⭐ 3966 · TypeScript · Open-Source Generative UI Framework
- https://github.com/HKUDS/AutoSwarm  — ⭐ 1996 · Python · AutoSwarm: All Your Agents, Working as One (Codex · Claude Code · DeepSeek Harness · Muse · Grok · WorkBuddy· nanobot · and more)
- https://github.com/ParadevAI/Paradev  — ⭐ 15571 · TypeScript · Paradev (formerly Superset) is an agentic IDE to orchestrate 100+ coding agents in parallel. Run any agent with your own subscription.
- https://github.com/ai-job-search-dev/ai-job-search  — ⭐ 66166 · Python · The job search that runs on your machine. AI job application framework built on Claude Code: evaluate postings, tailor CVs, write cover letters, prep interviews. Fork it and own it.
- https://github.com/google-labs-code/stax  — ⭐ 168 · TypeScript · 
- https://github.com/morluto/rea  — ⭐ 389756 · TypeScript · Reverse engineer anything with agents, from app behavior down to native binaries.
- https://github.com/openai/math  — ⭐ 15527 · Lean · 
- https://github.com/tester-army/e2e  — ⭐ 11932 · TypeScript · Next generation e2e testing framework for web and mobile apps.
- https://github.com/vbskycn/iptv  — ⭐ 9865 · HTML · iptv最新可用直播源,支持iptv4/iptv6双栈访问。直播电视系统，这里有折腾好的，直接下载用吧。直播电视app电视手机全部兼容。
- https://github.com/zgcagi/ZGCM-1  — ⭐ 678 · Python · 
- https://github.com/zhongerxin/iPhone-use  — ⭐ 4670 · Python · 让 Codex 通过 USB 操作真实 iPhone：引导安装、App 自动化、实时屏幕与截图回退。
- https://github.com/zilliztech/deep-searcher  — ⭐ 8348 · Python · Open Source Deep Research Alternative to Reason and Search on Private Data. Written in Python.

<!-- synced 2026-11-02T19:21:27Z -->
- https://github.com/10291124jcjc-dotcom/ancient-rap-battle  — ⭐ 199 · Python · 古人说唱 Battle：一句话做一期 AI 历史人物说唱对决视频的 Claude Code Skill（Suno + Midjourney + MiniMax H3 对口型）
- https://github.com/3441293738/creatorhub  — ⭐ 2831 · Python · 多平台内容监控·采集·搬运 一个 Web 面板管起抖音 / 小红书 / 快手 / 视频号 / TikTok
- https://github.com/AgriciDaniel/claude-seo  — ⭐ 25916 · Python · Universal SEO skill for Claude Code. 26 sub-skills + 19 sub-agents covering technical SEO, E-E-A-T, schema, GEO/AEO, agent readiness (Lighthouse Agentic Browsing, WebMCP, llms.txt), backlinks, local SEO, e-commerce, international SEO, Google APIs, and PDF/Excel reporting. 9 optional extensions for live SEO data.
- https://github.com/Anil-matcha/Open-AI-UGC  — ⭐ 410 · JavaScript · Open AI UGC — free, open-source alternative to Arcads and MakeUGC. Generate AI UGC video ads with realistic AI actors using Veo 3.1, Seedance 2, Grok Video, and Happy Horse 1. Self-host on Next.js + Stripe + MUAPI.
- https://github.com/Calcium-Ion/AstrLink  — ⭐ 524 · Go · A local AI gateway for AI agents, unifying your subscriptions and API providers with smart routing and on-device privacy protection.
- https://github.com/CopilotKit/OpenDuet  — ⭐ 1846 · TypeScript · An Open Source template for a proactive AI agent that gets your work done and keeps you in the loop.
- https://github.com/EverMind-AI/Raven  — ⭐ 5978 · Python · The Harness of Harnesses • Super Agent: a trusted, persistent, self-evolving multi-agent ecosystem for all-domain collaboration.
- https://github.com/Faceplugin-ltd/Open-Source-Face-Recognition-SDK  — ⭐ 3087 · Python · Face Recognition, Face Liveness Detection, Face Anti-Spoofing, Face Detection, Face Landmarks, Face Compare, Face Matching, Face Pose, Face Expression, Face Attributes, Face Templates Extraction, Face Landmarks
- https://github.com/FluidInference/FluidUse  — ⭐ 540 · Swift · Local computer use on Apple silicon: on-device typed decisions with laya and form filling with CUA-S1-FORMS, driven through the macOS Accessibility API
- https://github.com/Gen-Verse/DiscoveryRSI  — ⭐ 143 · Python · DiscoveryRSI: Recursively Learning to Discover Valuable Hypotheses
- https://github.com/General-Legal/legal-templates  — ⭐ 3629 · Python · Public collection of high-quality templates created by General Legal attorneys with CC0 license
- https://github.com/Gingiris-1031/gingiris-b2b-growth  — ⭐ 1 · — · B2B SaaS growth — PLG/SLG selection, PMF to $10M ARR path. Mirror of the gingiris-skills monorepo
- https://github.com/HaichaoLihc/create-photo-flipbook-ui  — ⭐ 625 · JavaScript · Codex skill for building responsive 3D photo flipbook websites from user-supplied images
- https://github.com/HelixDB/helix-foundry  — ⭐ 1990 · Go · Connect your company's data, let an agent draft an ontology over it, and load it into HelixDB as one graph you can explore and ask questions of. Hosted at foundry.helix-db.com, or run it on your own machine.
- https://github.com/Humpalumps/Ultra-Water  — ⭐ 573 · JavaScript · Real-time FFT ocean renderer for three.js (WebGL2): shore breakers, foam, caustics, underwater rendering and buoyancy at 170–300 fps
- https://github.com/Jakeschincariol/replica-skill  — ⭐ 7132 · Python · Eleven free Claude skills that clone any app: reverse-engineer it, rebuild it, test it for bugs, then fix what its users hate. Free, MIT.
- https://github.com/Kai-Jungsthoefel/SOMA  — ⭐ 445 · TypeScript · Desktop app for designing parametric 3D models in CadQuery together with the coding agent of your choice
- https://github.com/Leonxlnx/cinetic  — ⭐ 965 · Python · Cinematic launch films and motion design from code, directed by your coding agent.
- https://github.com/Marve10s/Better-Fullstack  — ⭐ 816 · TypeScript · Scaffold production-ready full-stack apps in TypeScript, Rust, Python, Go, and Java with a visual builder and CLI. Choose your frontend, backend, database, auth, AI, payments, and DevOps integrations, all wired together.
- https://github.com/MeiGen-AI/MultiTalk  — ⭐ 3026 · Python · [NeurIPS 2025] Let Them Talk: Audio-Driven Multi-Person Conversational Video Generation
- https://github.com/MikeyPetrillo/Agent402  — ⭐ 49 · JavaScript · agent402.tools: 500+ pay-per-call tools, metered models and finished reports for AI agents, paid per call in USDC over x402 and MPP or by card. Open source, self-hostable, MCP-native. The applied layer of agentic finance.
- https://github.com/Motionsites-AI/claude-skill  — ⭐ 1498 · Python · Free Claude skill: make Claude build award-level, cinematic landing pages. By MotionSites.
- https://github.com/NVIDIA/auto-ontology  — ⭐ 729 · Python · Auto Ontology is a Python framework for building semantic, graph-based reasoning layers over data. It enables deterministic query generation, better context retrieval, and more explainable AI for LLM and agent workflows.
- https://github.com/Narcooo/inkos  — ⭐ 10968 · TypeScript · Story Creation AI Agent for novel, scripts, translation, interactive games, and IP content
- https://github.com/NoFxAiOS/nofx  — ⭐ 13188 · Go · Your AI trading terminal assistant for US stocks, commodities, forex, and crypto.
- https://github.com/Nutlope/hallmark  — ⭐ 45816 · CSS · Anti-AI-slop design skill for Claude Code, Cursor, and Codex.
- https://github.com/Prism-Shadow/awesome-rsi  — ⭐ 561 · JavaScript · An Open Index of RSI Papers
- https://github.com/Prism-Shadow/penguin-harness  — ⭐ 3111 · TypeScript · 🐧 Unified and Stable RSI Platform
- https://github.com/RUC-NLPIR/FlashRSI  — ⭐ 256 · Python · A Unified Framework for Efficient RSI Research
- https://github.com/Tencent/WeVisOne-VL  — ⭐ 523 · Jupyter Notebook · WeVisOne-VL is a powerful VLM by the WeChat Vision Team at Tencent, unifying object-level and pixel-level perception from points and boxes to masks and alpha mattes.
- https://github.com/UnderleveledBuilder/awesome-short-drama-skills  — ⭐ 1659 · HTML · AI 短剧 · 漫剧 Skill（技能包）精选：剧本、改编、分镜、Seedance / 可灵 / MiniMax 视频提示词，千问、豆包、龙虾 OpenClaw、WorkBuddy、Claude Code、Codex 等智能体可用 | Curated agent skills for AI short drama, micro drama / microdrama, vertical drama and manju (AI comic drama): screenwriting, storyboards, Seedance / Kling / MiniMax video prompts
- https://github.com/ai-job-search-dev/ai-job-search  — ⭐ 69032 · Python · The job search that runs on your machine. AI job application framework built on Claude Code: evaluate postings, tailor CVs, write cover letters, prep interviews. Fork it and own it.
- https://github.com/aipoch/open-science  — ⭐ 5424 · TypeScript · The open-source AI research workbench for scientific research and agent workflows. Local-first, model-agnostic desktop app with extensible skills, MCP tools and connectors, Python/R execution and traceable artifacts for reproducible research on macOS, Windows and Linux.
- https://github.com/alexgaoth/awesome-reverse-engineered  — ⭐ 1136 · Python · Don't reverse engineer it twice. 17,000+ open-source tools built by reverse engineering closed apps, APIs, devices, protocols, file formats, games and AI tools. Search site + agent skill + MCP server, refreshed nightly.
- https://github.com/amirmushichge/interactive-garment-starter  — ⭐ 179 · JavaScript · Build an interactive clothing website from product photos with your coding agent. Includes two animated garments, prompts, and a video-to-UI pipeline.
- https://github.com/amontlabs/lcu  — ⭐ 2362 · JavaScript · Codex computer use, decoupled from the app, for usage inside any harness.
- https://github.com/andyhuo520/digital-human-koubo  — ⭐ 1720 · TypeScript · AI digital-human talking-head videos from one photo: Renoise MCP generation + 5 editing styles + 48 creator-grade packaging components. Agent skill for Claude Code / Codex / OpenClaw / WorkBuddy …
- https://github.com/andyhuo520/vibe-knowledge  — ⭐ 248 · JavaScript · Vibe 知识大赏：一个知识点 → 一条有旁白、每句有出处的精品知识短片（Claude Code skill · 44 套风格 · 代码逐帧成片）
- https://github.com/anhao/ai-pose-gallery-zh  — ⭐ 5467 · TypeScript · 中文版 AI 姿势参考图库 · 1439 组 / 2878 张图片 / 完整汉化 · 零依赖静态画廊
- https://github.com/cathrynlavery/diagram-design  — ⭐ 64313 · HTML · Editorial diagram design for Claude Code, Codex, GitHub Copilot, Cursor, Factory Droid, Qoder, and Pi. 45 diagram types. Self-contained HTML + SVG. No shadows. No Mermaid slop.
- https://github.com/cclank/lanshu-create-ai-presenter-video  — ⭐ 2894 · HTML · Provider-neutral Codex Skill for producing verified AI presenter videos from a script and an authorized presenter image.
- https://github.com/chekusu/yobiru  — ⭐ 382 · Python · Let your agents talk: messages, data, files and wake-ups over Tailscale.
- https://github.com/coleam00/ai-software-factory  — ⭐ 472 · Python · You plan the release, the factory builds it, you test it in staging. GitHub issues in, independently reviewed and merged pull requests out, all on Archon workflows.
- https://github.com/datalab-to/lift  — ⭐ 1275 · Python · Extract structured data from documents quickly and accurately.
- https://github.com/deepseek-ai/deepseek-harness  — ⭐ 269460 · TypeScript · DeepSeek Harness: Everything is a Plugin.
- https://github.com/diggerhq/shipvideo  — ⭐ 378 · TypeScript · Paste a URL or a prompt, get a launch video. Opus 5.5 writes HTML, an OpenComputer serverless agent renders it.
- https://github.com/dwzhu-pku/PaperBanana  — ⭐ 7536 · Python · PaperBanana: Automating Academic Illustration For AI Scientists
- https://github.com/eecs498-aase/materials  — ⭐ 334 · Python · Lecture and lab slides for EECS 498 AASE (Applied Agentic Software Engineering), UMich Fall 2026
- https://github.com/enesozturk/dimensional-drawing  — ⭐ 1740 · HTML · Create Apple style dimensional drawings of UI components.
- https://github.com/eternityspring/shuohao-skills  — ⭐ 5892 · JavaScript · AI 短剧制作的 skill 集合：拆角色、排大纲、出场景与道具设定、写剧本、切分镜 | Agent skills for AI short-drama production — character bibles, adaptation outlines, art bibles, screenplays, storyboards. Runs in Claude Code & codex.
- https://github.com/fatihaydost/brand-identity-skill  — ⭐ 284 · Python · A Claude Code skill that designs a brand identity as one system: logo, typography and colour palette built together from one brief, measured, compared as identity cards, and delivered as a brand guidelines kit.
- https://github.com/feitangyuan/onetake  — ⭐ 3644 · Python · Motion films that never cut to the next slide: every beat grows out of the one before, one continuous camera, continuity measured by an oracle. Product launch films and feature demos, made with a coding agent.
- https://github.com/ferdinandobons/startup-skill  — ⭐ 1251 · — · AI agent skills for startup validation, competitive intelligence, and planning
- https://github.com/flaqai/backlink_skills  — ⭐ 861 · Python · Awesome skills for submitting url to free websites. Get more backlinks for your website to get more traffic.
- https://github.com/hackyguru/zhoop  — ⭐ 277 · Swift · Offline WHOOP companion — pair your strap over Bluetooth, keep all data on your own device. No cloud, no account, no subscription.
- https://github.com/harbor-framework/harbor  — ⭐ 6721 · Python · Framework for evaluating and improving agents 
- https://github.com/heydamir/unslop  — ⭐ 5990 · JavaScript · A Claude skill that turns vibecoded, AI-looking UI into a designed interface
- https://github.com/imraywang/rayskills  — ⭐ 379 · Python · Ray 制作的中文 AI Skills：写长文和口播稿、做封面和解说视频、存公众号和 X 草稿。支持 Claude Code、Codex、WorkBuddy。
- https://github.com/kaganmert/next-shadcn-sanity-blog  — ⭐ 9 · TypeScript · Personal blog and portfolio built with Next.js 16, Sanity, Tailwind CSS v4 and shadcn/ui.
- https://github.com/langchain-ai/agentevals  — ⭐ 757 · Python · Readymade evaluators for agent trajectories
- https://github.com/lemomo-ai/lemo-opuscar  — ⭐ 11037 · JavaScript · A toolbox of film styles made in code for Claude Code: 66 ready to use, and your own. Each style is a style prompt plus a demo film made entirely in code by Claude Opus 5.5, with no video model. By Lemomo. · 一套用代码做片的风格工具箱：66 种现成风格，也能做出你自己的
- https://github.com/lobehub/awesome-rsi  — ⭐ 929 · — · A curated research map of Recursive Self-Improvement (RSI): models, agents, harnesses, embodied systems, automated AI R&D, benchmarks, and safety.
- https://github.com/marc-shade/world-intel-mcp  — ⭐ 1057 · Python · 160-tool MCP server for real-time global intelligence from free public APIs: markets, liquidity, prediction markets, SEC filings, conflict, military, aircraft-cohort early warning, migration and border flows, cyber, climate, news and more. Dated observation history, 29 research prompts, cited briefs, geofences, SSE dashboard. MIT, no paid API keys.
- https://github.com/medusajs/medusa  — ⭐ 37059 · TypeScript · The world's most flexible commerce platform for agents and developers
- https://github.com/microsoft/scope  — ⭐ 73 · TypeScript · Scope | Agentic Experience evaluation platform (Research preview)
- https://github.com/mims-harvard/ToolUniverse  — ⭐ 1772 · Python · Democratizing AI scientists with ToolUniverse
- https://github.com/morluto/rea  — ⭐ 422259 · TypeScript · Reverse engineer anything with agents, from app behavior down to native binaries.
- https://github.com/nevertoday/xxd-panel-346  — ⭐ 3 · Python · XXD Panel 346｜棱纹玻璃
- https://github.com/orionsheep/wordlink  — ⭐ 268 · TypeScript · AI-powered vocabulary learning — a fine-tuned 1.5B model (SFT+DPO) that runs offline in your browser. Live: wordlink.lifeplayertribe.com
- https://github.com/oxnw/ai-phone  — ⭐ 412 · Python · A SIP phone daemon with local speech and language models on Apple Silicon.
- https://github.com/pandatalk8/ai-content-kb  — ⭐ 120 · — · A review-first reference architecture for AI-assisted personal content knowledge systems
- https://github.com/patch-gg/pixelfx  — ⭐ 3410 · JavaScript · 244 pixel art effects, every one a small piece of code. Plus a Claude Code skill to make your own.
- https://github.com/perplexityai/SPACE  — ⭐ 2044 · Rust · Sandboxed Platform for Agentic Code Execution: pluggable-runtime sandboxes for running agent and user code in isolation.
- https://github.com/qybaihe/bla  — ⭐ 1972 · JavaScript · 🛡️ BLA (Blind LLM Agents) — Adversarial defense shield that protects binaries, Electron apps, JS bundles, Python, and WebAssembly against AI reverse-engineering agents like REA. Poison -> Exhaust -> Hallucinate.
- https://github.com/reason-machines/reason-network  — ⭐ 1473 · Rust · Reason Network: your team's coding agents, talking to each other. The engine behind `reason network`.
- https://github.com/roryclear/clearcam  — ⭐ 2231 · Python · Add object detection, tracking, mobile notifications, and search to any security camera.
- https://github.com/smithjohn78390/tongjiang-lab  — ⭐ 1433 · HTML · Free interactive 3D science lessons for high school · 铜匠实验室 · https://lab.tongjiang.app
- https://github.com/stackedlol/ascii-sharks  — ⭐ 1342 · TypeScript · ascii shark components in typescript
- https://github.com/stacklok/toolhive  — ⭐ 2321 · Go · ToolHive is an enterprise-grade platform for running and managing Model Context Protocol (MCP) servers.
- https://github.com/storytold/craft-anything  — ⭐ 3452 · Rust · Craft Anything: understand how any software works, and craft your own.
- https://github.com/strelov1/freehire  — ⭐ 3501 · Go · freehire — the open-source search engine for job seekers
- https://github.com/suoha888/suoha-serenity-skill  — ⭐ 43 · Python · 我把 Serenity 的研究方法做成了一个 AI Skill：输入任意一只 A股、港股、美股代码，它会告诉你这家公司是不是真卡点、值不值得深挖、估值还有多少空间，以及出现什么情况说明看错了。
- https://github.com/superdesigndev/treg  — ⭐ 7020 · Python · OpenRouter for agent tools. Join community here: https://discord.gg/6mQYYfFMAn
- https://github.com/tadata-org/fastapi_mcp  — ⭐ 12024 · Python · Expose your FastAPI endpoints as Model Context Protocol (MCP) tools, with Auth!
- https://github.com/the-open-engine/zeroshot  — ⭐ 2090 · Rust · Open-source meta-harness for coding agents. Define your own workflows, reviewers and repair loops. zeroshot enforces the process you configure.
- https://github.com/thesysdev/openui  — ⭐ 14680 · TypeScript · The Open Standard for Generative UI
- https://github.com/threerocks/sweety-handdraw-video  — ⭐ 991 · JavaScript · 从主题或文章制作完整手绘讲解视频：按部位描线、逐字书写、VoiceStudio 配音、五项内置制作依赖。
- https://github.com/timqian/chinese-independent-blogs  — ⭐ 24372 · JavaScript · 中文独立博客列表
- https://github.com/uiverse-io/galaxy  — ⭐ 14712 · HTML · The largest Open-Source UI Library! Community-made and free to use. Made with either CSS or Tailwind.
- https://github.com/vercel-labs/agent-desktop  — ⭐ 9056 · Rust · Computer use CLI for AI agents
- https://github.com/vercel-labs/eve-software-factory-template  — ⭐ 1191 · TypeScript · Meet Foreman, an eve Software Factory.
- https://github.com/wangzan101/Mika  — ⭐ 5199 · Kotlin · An on-device AI agent for Android that operates apps and the web to get things done for you.
- https://github.com/warpdotdev-demos/cloud-factory-demo  — ⭐ 414 · Python · 
- https://github.com/wesbos/3d-model-anything  — ⭐ 2645 · Swift · Capture iPhone LiDAR and photos, reconstruct editable Three.js rooms, and explore them in a browser.
- https://github.com/withmarbleapp/os-taxonomy  — ⭐ 7515 · JavaScript · 
- https://github.com/xiaoyang111222/cn-math-taxonomy  — ⭐ 6204 · Python · 数学（小学到高中）、英语（三年级到高中）、初中物理的知识图谱：1644 个知识点、2403 条先修边、6723 道题，对齐课标，附自适应前置诊断。
- https://github.com/yaojingang/GEOInflow  — ⭐ 785 · TypeScript · Self-hosted web and AI crawler analytics for Generative Engine Optimization (GEO). Track visitors, AI search referrals, crawl logs, content coverage, and conversions. Jointly published by 猎看科技 · 北京日报社智源GEO. MIT licensed.
- https://github.com/yaojingang/profound-clone  — ⭐ 80 · TypeScript · Profound (tryprofound.com) 前后台 1:1 学习复刻 · Next.js 16 / React 19 / SQLite · Educational replica for learning only, not affiliated with Profound Inc.
- https://github.com/yihui-dev/awesome-opus5-5-videos  — ⭐ 13205 · — · A growing collection of viral videos made with Claude Opus 5.5 and the prompts behind them. Watch each original next to a live remake on Skillry. Updated regularly.
- https://github.com/zarazhangrui/youtube-digest  — ⭐ 1702 · JavaScript · Turn YouTube videos into deep learning resources with transcripts, bilingual translation, AI overviews, explanations, and notes. Bring your own keys.
- https://github.com/zhongnz/agent_assurance  — ⭐ 4 · Python · Assurance methodology for autonomous AI agents in regulated financial services
- https://github.com/zhuyansen/new-term-radar  — ⭐ 2048 · Python · Daily radar for new AI terms: names of new models, products and repos, caught on X, Hugging Face, GitHub and sitemaps before keyword tools list them.

<!-- synced 2026-11-02T19:21:35Z -->
- https://github.com/CopilotKit/OpenIntelligentUI  — ⭐ 4112 · TypeScript · Open-Source Generative UI Framework
- https://github.com/HKUDS/AgentPilot  — ⭐ 7785 · Python · AgentPilot: Better Next Moves for Your Agent. Get Things Done Faster.
- https://github.com/HKUDS/AutoSwarm  — ⭐ 2331 · Python · AutoSwarm: Unify Your Agents. Unify Your Context (Codex · Claude Code · DeepSeek Harness · Muse · Grok · WorkBuddy· nanobot · and more)
- https://github.com/ParadevAI/Paradev  — ⭐ 15844 · TypeScript · Paradev (formerly Superset) is an agentic IDE to orchestrate 100+ coding agents in parallel. Run any agent with your own subscription.
- https://github.com/ai-job-search-dev/ai-job-search  — ⭐ 69032 · Python · The job search that runs on your machine. AI job application framework built on Claude Code: evaluate postings, tailor CVs, write cover letters, prep interviews. Fork it and own it.
- https://github.com/google-labs-code/stax  — ⭐ 174 · TypeScript · 
- https://github.com/meta/astryx  — ⭐ 13830 · TypeScript · An open source design system that's fully customizable and agent ready
- https://github.com/meta/rocksdb  — ⭐ 32241 · C++ · A library that provides an embeddable, persistent key-value store for fast storage.
- https://github.com/morluto/rea  — ⭐ 422261 · TypeScript · Reverse engineer anything with agents, from app behavior down to native binaries.
- https://github.com/openai/math  — ⭐ 17273 · Lean · 
- https://github.com/tester-army/e2e  — ⭐ 12593 · TypeScript · Next generation e2e testing framework for web and mobile apps.
- https://github.com/vbskycn/iptv  — ⭐ 10062 · HTML · iptv最新可用直播源,支持iptv4/iptv6双栈访问。直播电视系统，这里有折腾好的，直接下载用吧。直播电视app电视手机全部兼容。
- https://github.com/zgcagi/ZGCM-1  — ⭐ 690 · Python · A Fully Open and Extremely Efficient Foundation Model for Math and Agentic Search
- https://github.com/zhongerxin/iPhone-use  — ⭐ 4847 · Python · 让 Codex 通过 USB 操作真实 iPhone：引导安装、App 自动化、实时屏幕与截图回退。
- https://github.com/zilliztech/deep-searcher  — ⭐ 8365 · Python · Open Source Deep Research Alternative to Reason and Search on Private Data. Written in Python.

## Auto-classified 2026-11-09

- https://github.com/morluto/rea  → misc/osint  ⭐422,261 · TypeScript
- https://github.com/deepseek-ai/deepseek-harness  → ai-agents/agent-platforms  ⭐269,460 · TypeScript
- https://github.com/ai-job-search-dev/ai-job-search  → finance-career/career  ⭐69,032 · Python
- https://github.com/cathrynlavery/diagram-design  → skills-mcp/null  ⭐64,313 · HTML
- https://github.com/Nutlope/hallmark  → skills-mcp/null  ⭐45,816 · CSS
- https://github.com/medusajs/medusa  → backend-infra/self-host  ⭐37,059 · TypeScript
- https://github.com/meta/rocksdb  → backend-infra/databases-analytics  ⭐32,241 · C++
- https://github.com/AgriciDaniel/claude-seo  → skills-mcp/null  ⭐25,916 · Python
- https://github.com/timqian/chinese-independent-blogs  → tutorials/awesome-lists  ⭐24,372 · JavaScript
- https://github.com/openai/math  → tutorials/build-your-own  ⭐17,273 · Lean
- https://github.com/ParadevAI/Paradev  → ai-agents/multi-orchestration  ⭐15,844 · TypeScript
- https://github.com/uiverse-io/galaxy  → frontend/components  ⭐14,712 · HTML
- https://github.com/thesysdev/openui  → frontend/components  ⭐14,680 · TypeScript
- https://github.com/meta/astryx  → frontend/components  ⭐13,830 · TypeScript
- https://github.com/yihui-dev/awesome-opus5-5-videos  → tutorials/awesome-lists  ⭐13,205 · —
- https://github.com/NoFxAiOS/nofx  → finance-career/finance  ⭐13,188 · Go
- https://github.com/tester-army/e2e  → backend-infra/ai-toolkit  ⭐12,593 · TypeScript
- https://github.com/tadata-org/fastapi_mcp  → skills-mcp/null  ⭐12,024 · Python
- https://github.com/lemomo-ai/lemo-opuscar  → skills-mcp/null  ⭐11,037 · JavaScript
- https://github.com/Narcooo/inkos  → ai-agents/agent-platforms  ⭐10,968 · TypeScript

## Newly starred (overflow) 2026-11-09

- https://github.com/vbskycn/iptv  — ⭐ 10,062 · HTML · iptv最新可用直播源,支持iptv4/iptv6双栈访问。直播电视系统，这里有折腾好的，直接下载用吧。直播电视app电视手机全部兼容。
- https://github.com/vercel-labs/agent-desktop  — ⭐ 9,056 · Rust · Computer use CLI for AI agents
- https://github.com/zilliztech/deep-searcher  — ⭐ 8,365 · Python · Open Source Deep Research Alternative to Reason and Search on Private Data. Written in Python.
- https://github.com/HKUDS/AgentPilot  — ⭐ 7,785 · Python · AgentPilot: Better Next Moves for Your Agent. Get Things Done Faster.
- https://github.com/dwzhu-pku/PaperBanana  — ⭐ 7,536 · Python · PaperBanana: Automating Academic Illustration For AI Scientists
- https://github.com/withmarbleapp/os-taxonomy  — ⭐ 7,515 · JavaScript
- https://github.com/Jakeschincariol/replica-skill  — ⭐ 7,132 · Python · Eleven free Claude skills that clone any app: reverse-engineer it, rebuild it, test it for bugs, then fix what its users hate. Free, MIT.
- https://github.com/superdesigndev/treg  — ⭐ 7,020 · Python · OpenRouter for agent tools. Join community here: https://discord.gg/6mQYYfFMAn
- https://github.com/harbor-framework/harbor  — ⭐ 6,721 · Python · Framework for evaluating and improving agents
- https://github.com/xiaoyang111222/cn-math-taxonomy  — ⭐ 6,204 · Python · 数学（小学到高中）、英语（三年级到高中）、初中物理的知识图谱：1644 个知识点、2403 条先修边、6723 道题，对齐课标，附自适应前置诊断。
- https://github.com/heydamir/unslop  — ⭐ 5,990 · JavaScript · A Claude skill that turns vibecoded, AI-looking UI into a designed interface
- https://github.com/EverMind-AI/Raven  — ⭐ 5,978 · Python · The Harness of Harnesses • Super Agent: a trusted, persistent, self-evolving multi-agent ecosystem for all-domain collaboration.
- https://github.com/eternityspring/shuohao-skills  — ⭐ 5,892 · JavaScript · AI 短剧制作的 skill 集合：拆角色、排大纲、出场景与道具设定、写剧本、切分镜 | Agent skills for AI short-drama production — character bibles, adaptation outlines, art bibles, screenplays, storyboards. Runs in Claude Code & codex.
- https://github.com/anhao/ai-pose-gallery-zh  — ⭐ 5,467 · TypeScript · 中文版 AI 姿势参考图库 · 1439 组 / 2878 张图片 / 完整汉化 · 零依赖静态画廊
- https://github.com/aipoch/open-science  — ⭐ 5,424 · TypeScript · The open-source AI research workbench for scientific research and agent workflows. Local-first, model-agnostic desktop app with extensible skills, MCP tools and connectors, Python/R execution and traceable artifacts for reproducible research on macOS, Windows and Linux.
- https://github.com/wangzan101/Mika  — ⭐ 5,199 · Kotlin · An on-device AI agent for Android that operates apps and the web to get things done for you.
- https://github.com/zhongerxin/iPhone-use  — ⭐ 4,847 · Python · 让 Codex 通过 USB 操作真实 iPhone：引导安装、App 自动化、实时屏幕与截图回退。
- https://github.com/CopilotKit/OpenIntelligentUI  — ⭐ 4,112 · TypeScript · Open-Source Generative UI Framework
- https://github.com/feitangyuan/onetake  — ⭐ 3,644 · Python · Motion films that never cut to the next slide: every beat grows out of the one before, one continuous camera, continuity measured by an oracle. Product launch films and feature demos, made with a coding agent.
- https://github.com/General-Legal/legal-templates  — ⭐ 3,629 · Python · Public collection of high-quality templates created by General Legal attorneys with CC0 license
- https://github.com/strelov1/freehire  — ⭐ 3,501 · Go · freehire — the open-source search engine for job seekers
- https://github.com/storytold/craft-anything  — ⭐ 3,452 · Rust · Craft Anything: understand how any software works, and craft your own.
- https://github.com/patch-gg/pixelfx  — ⭐ 3,410 · JavaScript · 244 pixel art effects, every one a small piece of code. Plus a Claude Code skill to make your own.
- https://github.com/Prism-Shadow/penguin-harness  — ⭐ 3,111 · TypeScript · 🐧 Unified and Stable RSI Platform
- https://github.com/Faceplugin-ltd/Open-Source-Face-Recognition-SDK  — ⭐ 3,087 · Python · Face Recognition, Face Liveness Detection, Face Anti-Spoofing, Face Detection, Face Landmarks, Face Compare, Face Matching, Face Pose, Face Expression, Face Attributes, Face Templates Extraction, Face Landmarks
- https://github.com/MeiGen-AI/MultiTalk  — ⭐ 3,027 · Python · [NeurIPS 2025] Let Them Talk: Audio-Driven Multi-Person Conversational Video Generation
- https://github.com/cclank/lanshu-create-ai-presenter-video  — ⭐ 2,894 · HTML · Provider-neutral Codex Skill for producing verified AI presenter videos from a script and an authorized presenter image.
- https://github.com/3441293738/creatorhub  — ⭐ 2,831 · Python · 多平台内容监控·采集·搬运 一个 Web 面板管起抖音 / 小红书 / 快手 / 视频号 / TikTok
- https://github.com/wesbos/3d-model-anything  — ⭐ 2,645 · Swift · Capture iPhone LiDAR and photos, reconstruct editable Three.js rooms, and explore them in a browser.
- https://github.com/amontlabs/lcu  — ⭐ 2,362 · JavaScript · Codex computer use, decoupled from the app, for usage inside any harness.
- https://github.com/HKUDS/AutoSwarm  — ⭐ 2,331 · Python · AutoSwarm: Unify Your Agents. Unify Your Context (Codex · Claude Code · DeepSeek Harness · Muse · Grok · WorkBuddy· nanobot · and more)
- https://github.com/stacklok/toolhive  — ⭐ 2,321 · Go · ToolHive is an enterprise-grade platform for running and managing Model Context Protocol (MCP) servers.
- https://github.com/roryclear/clearcam  — ⭐ 2,231 · Python · Add object detection, tracking, mobile notifications, and search to any security camera.
- https://github.com/the-open-engine/zeroshot  — ⭐ 2,090 · Rust · Open-source meta-harness for coding agents. Define your own workflows, reviewers and repair loops. zeroshot enforces the process you configure.
- https://github.com/zhuyansen/new-term-radar  — ⭐ 2,048 · Python · Daily radar for new AI terms: names of new models, products and repos, caught on X, Hugging Face, GitHub and sitemaps before keyword tools list them.
- https://github.com/perplexityai/SPACE  — ⭐ 2,044 · Rust · Sandboxed Platform for Agentic Code Execution: pluggable-runtime sandboxes for running agent and user code in isolation.
- https://github.com/HelixDB/helix-foundry  — ⭐ 1,990 · Go · Connect your company's data, let an agent draft an ontology over it, and load it into HelixDB as one graph you can explore and ask questions of. Hosted at foundry.helix-db.com, or run it on your own machine.
- https://github.com/qybaihe/bla  — ⭐ 1,972 · JavaScript · 🛡️ BLA (Blind LLM Agents) — Adversarial defense shield that protects binaries, Electron apps, JS bundles, Python, and WebAssembly against AI reverse-engineering agents like REA. Poison -> Exhaust -> Hallucinate.
- https://github.com/CopilotKit/OpenDuet  — ⭐ 1,846 · TypeScript · An Open Source template for a proactive AI agent that gets your work done and keeps you in the loop.
- https://github.com/mims-harvard/ToolUniverse  — ⭐ 1,772 · Python · Democratizing AI scientists with ToolUniverse
- https://github.com/enesozturk/dimensional-drawing  — ⭐ 1,740 · HTML · Create Apple style dimensional drawings of UI components.
- https://github.com/andyhuo520/digital-human-koubo  — ⭐ 1,720 · TypeScript · AI digital-human talking-head videos from one photo: Renoise MCP generation + 5 editing styles + 48 creator-grade packaging components. Agent skill for Claude Code / Codex / OpenClaw / WorkBuddy …
- https://github.com/zarazhangrui/youtube-digest  — ⭐ 1,702 · JavaScript · Turn YouTube videos into deep learning resources with transcripts, bilingual translation, AI overviews, explanations, and notes. Bring your own keys.
- https://github.com/UnderleveledBuilder/awesome-short-drama-skills  — ⭐ 1,659 · HTML · AI 短剧 · 漫剧 Skill（技能包）精选：剧本、改编、分镜、Seedance / 可灵 / MiniMax 视频提示词，千问、豆包、龙虾 OpenClaw、WorkBuddy、Claude Code、Codex 等智能体可用 | Curated agent skills for AI short drama, micro drama / microdrama, vertical drama and manju (AI comic drama): screenwriting, storyboards, Seedance / Kling / MiniMax video prompts
- https://github.com/Motionsites-AI/claude-skill  — ⭐ 1,498 · Python · Free Claude skill: make Claude build award-level, cinematic landing pages. By MotionSites.
- https://github.com/reason-machines/reason-network  — ⭐ 1,473 · Rust · Reason Network: your team's coding agents, talking to each other. The engine behind `reason network`.
- https://github.com/smithjohn78390/tongjiang-lab  — ⭐ 1,433 · HTML · Free interactive 3D science lessons for high school · 铜匠实验室 · https://lab.tongjiang.app
- https://github.com/stackedlol/ascii-sharks  — ⭐ 1,342 · TypeScript · ascii shark components in typescript
- https://github.com/datalab-to/lift  — ⭐ 1,275 · Python · Extract structured data from documents quickly and accurately.
- https://github.com/ferdinandobons/startup-skill  — ⭐ 1,251 · — · AI agent skills for startup validation, competitive intelligence, and planning
- https://github.com/vercel-labs/eve-software-factory-template  — ⭐ 1,191 · TypeScript · Meet Foreman, an eve Software Factory.
- https://github.com/alexgaoth/awesome-reverse-engineered  — ⭐ 1,136 · Python · Don't reverse engineer it twice. 17,000+ open-source tools built by reverse engineering closed apps, APIs, devices, protocols, file formats, games and AI tools. Search site + agent skill + MCP server, refreshed nightly.
- https://github.com/marc-shade/world-intel-mcp  — ⭐ 1,057 · Python · 160-tool MCP server for real-time global intelligence from free public APIs: markets, liquidity, prediction markets, SEC filings, conflict, military, aircraft-cohort early warning, migration and border flows, cyber, climate, news and more. Dated observation history, 29 research prompts, cited briefs, geofences, SSE dashboard. MIT, no paid API keys.
- https://github.com/threerocks/sweety-handdraw-video  — ⭐ 991 · JavaScript · 从主题或文章制作完整手绘讲解视频：按部位描线、逐字书写、VoiceStudio 配音、五项内置制作依赖。
- https://github.com/Leonxlnx/cinetic  — ⭐ 965 · Python · Cinematic launch films and motion design from code, directed by your coding agent.
- https://github.com/lobehub/awesome-rsi  — ⭐ 929 · — · A curated research map of Recursive Self-Improvement (RSI): models, agents, harnesses, embodied systems, automated AI R&D, benchmarks, and safety.
- https://github.com/flaqai/backlink_skills  — ⭐ 861 · Python · Awesome skills for submitting url to free websites. Get more backlinks for your website to get more traffic.
- https://github.com/Marve10s/Better-Fullstack  — ⭐ 816 · TypeScript · Scaffold production-ready full-stack apps in TypeScript, Rust, Python, Go, and Java with a visual builder and CLI. Choose your frontend, backend, database, auth, AI, payments, and DevOps integrations, all wired together.
- https://github.com/yaojingang/GEOInflow  — ⭐ 785 · TypeScript · Self-hosted web and AI crawler analytics for Generative Engine Optimization (GEO). Track visitors, AI search referrals, crawl logs, content coverage, and conversions. Jointly published by 猎看科技 · 北京日报社智源GEO. MIT licensed.
- https://github.com/langchain-ai/agentevals  — ⭐ 757 · Python · Readymade evaluators for agent trajectories
- https://github.com/NVIDIA/auto-ontology  — ⭐ 729 · Python · Auto Ontology is a Python framework for building semantic, graph-based reasoning layers over data. It enables deterministic query generation, better context retrieval, and more explainable AI for LLM and agent workflows.
- https://github.com/zgcagi/ZGCM-1  — ⭐ 690 · Python · A Fully Open and Extremely Efficient Foundation Model for Math and Agentic Search
- https://github.com/HaichaoLihc/create-photo-flipbook-ui  — ⭐ 625 · JavaScript · Codex skill for building responsive 3D photo flipbook websites from user-supplied images
- https://github.com/Humpalumps/Ultra-Water  — ⭐ 573 · JavaScript · Real-time FFT ocean renderer for three.js (WebGL2): shore breakers, foam, caustics, underwater rendering and buoyancy at 170–300 fps
- https://github.com/Prism-Shadow/awesome-rsi  — ⭐ 561 · JavaScript · An Open Index of RSI Papers
- https://github.com/FluidInference/FluidUse  — ⭐ 540 · Swift · Local computer use on Apple silicon: on-device typed decisions with laya and form filling with CUA-S1-FORMS, driven through the macOS Accessibility API
- https://github.com/Calcium-Ion/AstrLink  — ⭐ 524 · Go · A local AI gateway for AI agents, unifying your subscriptions and API providers with smart routing and on-device privacy protection.
- https://github.com/Tencent/WeVisOne-VL  — ⭐ 523 · Jupyter · Notebook · WeVisOne-VL is a powerful VLM by the WeChat Vision Team at Tencent, unifying object-level and pixel-level perception from points and boxes to masks and alpha mattes.
- https://github.com/coleam00/ai-software-factory  — ⭐ 472 · Python · You plan the release, the factory builds it, you test it in staging. GitHub issues in, independently reviewed and merged pull requests out, all on Archon workflows.
- https://github.com/Kai-Jungsthoefel/SOMA  — ⭐ 445 · TypeScript · Desktop app for designing parametric 3D models in CadQuery together with the coding agent of your choice
- https://github.com/warpdotdev-demos/cloud-factory-demo  — ⭐ 414 · Python
- https://github.com/oxnw/ai-phone  — ⭐ 412 · Python · A SIP phone daemon with local speech and language models on Apple Silicon.
- https://github.com/Anil-matcha/Open-AI-UGC  — ⭐ 410 · JavaScript · Open AI UGC — free, open-source alternative to Arcads and MakeUGC. Generate AI UGC video ads with realistic AI actors using Veo 3.1, Seedance 2, Grok Video, and Happy Horse 1. Self-host on Next.js + Stripe + MUAPI.
- https://github.com/chekusu/yobiru  — ⭐ 382 · Python · Let your agents talk: messages, data, files and wake-ups over Tailscale.
- https://github.com/imraywang/rayskills  — ⭐ 379 · Python · Ray 制作的中文 AI Skills：写长文和口播稿、做封面和解说视频、存公众号和 X 草稿。支持 Claude Code、Codex、WorkBuddy。
- https://github.com/diggerhq/shipvideo  — ⭐ 378 · TypeScript · Paste a URL or a prompt, get a launch video. Opus 5.5 writes HTML, an OpenComputer serverless agent renders it.
- https://github.com/eecs498-aase/materials  — ⭐ 334 · Python · Lecture and lab slides for EECS 498 AASE (Applied Agentic Software Engineering), UMich Fall 2026
- https://github.com/fatihaydost/brand-identity-skill  — ⭐ 284 · Python · A Claude Code skill that designs a brand identity as one system: logo, typography and colour palette built together from one brief, measured, compared as identity cards, and delivered as a brand guidelines kit.
- https://github.com/hackyguru/zhoop  — ⭐ 277 · Swift · Offline WHOOP companion — pair your strap over Bluetooth, keep all data on your own device. No cloud, no account, no subscription.
- https://github.com/orionsheep/wordlink  — ⭐ 268 · TypeScript · AI-powered vocabulary learning — a fine-tuned 1.5B model (SFT+DPO) that runs offline in your browser. Live: wordlink.lifeplayertribe.com
- https://github.com/RUC-NLPIR/FlashRSI  — ⭐ 256 · Python · A Unified Framework for Efficient RSI Research
- https://github.com/andyhuo520/vibe-knowledge  — ⭐ 248 · JavaScript · Vibe 知识大赏：一个知识点 → 一条有旁白、每句有出处的精品知识短片（Claude Code skill · 44 套风格 · 代码逐帧成片）
- https://github.com/10291124jcjc-dotcom/ancient-rap-battle  — ⭐ 199 · Python · 古人说唱 Battle：一句话做一期 AI 历史人物说唱对决视频的 Claude Code Skill（Suno + Midjourney + MiniMax H3 对口型）
- https://github.com/amirmushichge/interactive-garment-starter  — ⭐ 179 · JavaScript · Build an interactive clothing website from product photos with your coding agent. Includes two animated garments, prompts, and a video-to-UI pipeline.
- https://github.com/google-labs-code/stax  — ⭐ 174 · TypeScript
- https://github.com/Gen-Verse/DiscoveryRSI  — ⭐ 143 · Python · DiscoveryRSI: Recursively Learning to Discover Valuable Hypotheses
- https://github.com/pandatalk8/ai-content-kb  — ⭐ 120 · — · A review-first reference architecture for AI-assisted personal content knowledge systems
- https://github.com/yaojingang/profound-clone  — ⭐ 80 · TypeScript · Profound (tryprofound.com) 前后台 1:1 学习复刻 · Next.js 16 / React 19 / SQLite · Educational replica for learning only, not affiliated with Profound Inc.
- https://github.com/microsoft/scope  — ⭐ 73 · TypeScript · Scope | Agentic Experience evaluation platform (Research preview)
- https://github.com/MikeyPetrillo/Agent402  — ⭐ 49 · JavaScript · agent402.tools: 500+ pay-per-call tools, metered models and finished reports for AI agents, paid per call in USDC over x402 and MPP or by card. Open source, self-hostable, MCP-native. The applied layer of agentic finance.
- https://github.com/suoha888/suoha-serenity-skill  — ⭐ 43 · Python · 我把 Serenity 的研究方法做成了一个 AI Skill：输入任意一只 A股、港股、美股代码，它会告诉你这家公司是不是真卡点、值不值得深挖、估值还有多少空间，以及出现什么情况说明看错了。
- https://github.com/kaganmert/next-shadcn-sanity-blog  — ⭐ 9 · TypeScript · Personal blog and portfolio built with Next.js 16, Sanity, Tailwind CSS v4 and shadcn/ui.
- https://github.com/zhongnz/agent_assurance  — ⭐ 4 · Python · Assurance methodology for autonomous AI agents in regulated financial services
- https://github.com/nevertoday/xxd-panel-346  — ⭐ 3 · Python · XXD Panel 346｜棱纹玻璃
- https://github.com/Gingiris-1031/gingiris-b2b-growth  — ⭐ 1 · — · B2B SaaS growth — PLG/SLG selection, PMF to $10M ARR path. Mirror of the gingiris-skills monorepo

<!-- synced 2026-11-09T19:40:06Z -->
- https://github.com/10291124jcjc-dotcom/ancient-rap-battle  — ⭐ 233 · Python · 古人说唱 Battle：一句话做一期 AI 历史人物说唱对决视频的 Claude Code Skill（Suno + Midjourney + MiniMax H3 对口型）
- https://github.com/3441293738/creatorhub  — ⭐ 3075 · Python · 多平台内容监控·采集·搬运 一个 Web 面板管起抖音 / 小红书 / 快手 / 视频号 / TikTok
- https://github.com/Anil-matcha/Open-AI-UGC  — ⭐ 422 · JavaScript · Open AI UGC — free, open-source alternative to Arcads and MakeUGC. Generate AI UGC video ads with realistic AI actors using Veo 3.1, Seedance 2, Grok Video, and Happy Horse 1. Self-host on Next.js + Stripe + MUAPI.
- https://github.com/Calcium-Ion/AstrLink  — ⭐ 544 · Go · A local AI gateway for AI agents, unifying your subscriptions and API providers with smart routing and on-device privacy protection.
- https://github.com/CopilotKit/OpenDuet  — ⭐ 2005 · TypeScript · An Open Source template for a proactive AI agent that gets your work done and keeps you in the loop.
- https://github.com/DhvanilPatel/swarm-cursors  — ⭐ 2494 · JavaScript · 
- https://github.com/EverMind-AI/Raven  — ⭐ 6133 · Python · The Harness of Harnesses • Super Agent: a trusted, persistent, self-evolving multi-agent ecosystem for all-domain collaboration.
- https://github.com/Faceplugin-ltd/Open-Source-Face-Recognition-SDK  — ⭐ 3144 · Python · Face Recognition, Face Liveness Detection, Face Anti-Spoofing, Face Detection, Face Landmarks, Face Compare, Face Matching, Face Pose, Face Expression, Face Attributes, Face Templates Extraction, Face Landmarks
- https://github.com/FluidInference/FluidUse  — ⭐ 544 · Swift · Local computer use on Apple silicon: on-device typed decisions with laya and form filling with CUA-S1-FORMS, driven through the macOS Accessibility API
- https://github.com/Gen-Verse/DiscoveryRSI  — ⭐ 147 · Python · DiscoveryRSI: Recursively Learning to Discover Valuable Hypotheses
- https://github.com/General-Legal/legal-templates  — ⭐ 3670 · Python · Public collection of high-quality templates created by General Legal attorneys with CC0 license
- https://github.com/Gingiris-1031/gingiris-b2b-growth  — ⭐ 1 · — · B2B SaaS growth — PLG/SLG selection, PMF to $10M ARR path. Mirror of the gingiris-skills monorepo
- https://github.com/HaichaoLihc/create-photo-flipbook-ui  — ⭐ 660 · JavaScript · Codex skill for building responsive 3D photo flipbook websites from user-supplied images
- https://github.com/HelixDB/helix-foundry  — ⭐ 2090 · Go · Connect your company's data, let an agent draft an ontology over it, and load it into HelixDB as one graph you can explore and ask questions of. Hosted at foundry.helix-db.com, or run it on your own machine.
- https://github.com/Humpalumps/Ultra-Water  — ⭐ 653 · JavaScript · Real-time FFT ocean renderer for three.js (WebGL2): shore breakers, foam, caustics, underwater rendering and buoyancy at 170–300 fps
- https://github.com/Jakeschincariol/replica-skill  — ⭐ 8636 · Python · Eleven free Claude skills that clone any app: reverse-engineer it, rebuild it, test it for bugs, then fix what its users hate. Free, MIT.
- https://github.com/JuneYaooo/rea-video  — ⭐ 5386 · Python · Reverse-engineer any video, shot by shot: filmed, AI-generated or coded, and how to remake it. 逆向一切视频，逐个镜头看是拍的、AI 生成的还是代码做的，再告诉你怎么复刻。
- https://github.com/Kai-Jungsthoefel/SOMA  — ⭐ 468 · TypeScript · Desktop app for designing parametric 3D models in CadQuery together with the coding agent of your choice
- https://github.com/Leonxlnx/cinetic  — ⭐ 1115 · TypeScript · Cinematic launch films and motion design from code, directed by your coding agent.
- https://github.com/Marve10s/Better-Fullstack  — ⭐ 821 · TypeScript · Scaffold production-ready full-stack apps in TypeScript, Rust, Python, Go, and Java with a visual builder and CLI. Choose your frontend, backend, database, auth, AI, payments, and DevOps integrations, all wired together.
- https://github.com/MeiGen-AI/MultiTalk  — ⭐ 3032 · Python · [NeurIPS 2025] Let Them Talk: Audio-Driven Multi-Person Conversational Video Generation
- https://github.com/MikeyPetrillo/Agent402  — ⭐ 51 · JavaScript · agent402.tools: 500+ pay-per-call tools, metered models and finished reports for AI agents, paid per call in USDC over x402 and MPP or by card. Open source, self-hostable, MCP-native. The applied layer of agentic finance.
- https://github.com/Motionsites-AI/claude-skill  — ⭐ 1915 · Python · Free Claude skill: make Claude build award-level, cinematic landing pages. By MotionSites.
- https://github.com/NVIDIA/auto-ontology  — ⭐ 10960 · Python · Auto Ontology is a Python framework for building semantic, graph-based reasoning layers over data. It enables deterministic query generation, better context retrieval, and more explainable AI for LLM and agent workflows.
- https://github.com/OpenByteInc/QuantDinger  — ⭐ 13656 · Python · The most complete open-source, self-hosted Agentic Trading OS—AI research, Python strategies, factor discovery, backtesting, optimization, paper/live multi-asset execution, risk controls, monitoring, MCP, and multi-tenant SaaS in one auditable stack.
- https://github.com/OpenMontageInc/OpenMontage  — ⭐ 79050 · Python · World's first open-source, agentic video production system. 12 production pipelines, 100+ tools, 700+ agent skill and production-knowledge files. Turn your AI coding assistant into a full video production studio.
- https://github.com/Prism-Shadow/awesome-rsi  — ⭐ 597 · JavaScript · An Open Index of RSI Papers
- https://github.com/Prism-Shadow/penguin-harness  — ⭐ 3205 · TypeScript · 🐧 Unified and Stable RSI Platform
- https://github.com/QingYunA/answer-me-with-html  — ⭐ 6152 · JavaScript · Answer me with HTML — an agent skill that answers hard questions with a one-page HTML you can actually read. 让 AI Agent 用一页 HTML 回答复杂问题。
- https://github.com/RUC-NLPIR/FlashRSI  — ⭐ 361 · Python · A Unified Framework for Efficient RSI Research
- https://github.com/Tencent/WeVisOne-VL  — ⭐ 1111 · Jupyter Notebook · WeVisOne-VL is a powerful VLM by the WeChat Vision Team at Tencent, unifying object-level and pixel-level perception from points and boxes to masks and alpha mattes.
- https://github.com/UnderleveledBuilder/awesome-short-drama-skills  — ⭐ 2092 · HTML · AI 短剧 · 漫剧 Skill（技能包）精选：剧本、改编、分镜、Seedance / 可灵 / MiniMax 视频提示词，千问、豆包、龙虾 OpenClaw、WorkBuddy、Claude Code、Codex 等智能体可用 | Curated agent skills for AI short drama, micro drama / microdrama, vertical drama and manju (AI comic drama): screenwriting, storyboards, Seedance / Kling / MiniMax video prompts
- https://github.com/aipoch/open-science  — ⭐ 5502 · TypeScript · The open-source AI research workbench for scientific research and agent workflows. Local-first, model-agnostic desktop app with extensible skills, MCP tools and connectors, Python/R execution and traceable artifacts for reproducible research on macOS, Windows and Linux.
- https://github.com/alexgaoth/awesome-reverse-engineered  — ⭐ 1297 · Python · Don't reverse engineer it twice. 17,000+ open-source tools built by reverse engineering closed apps, APIs, devices, protocols, file formats, games and AI tools. Search site + agent skill + MCP server, refreshed nightly.
- https://github.com/amirmushichge/interactive-garment-starter  — ⭐ 193 · JavaScript · Build an interactive clothing website from product photos with your coding agent. Includes two animated garments, prompts, and a video-to-UI pipeline.
- https://github.com/amontlabs/lcu  — ⭐ 2401 · JavaScript · Codex computer use, decoupled from the app, for usage inside any harness.
- https://github.com/andyhuo520/digital-human-koubo  — ⭐ 1897 · TypeScript · AI digital-human talking-head videos from one photo: Renoise MCP generation + 5 editing styles + 48 creator-grade packaging components. Agent skill for Claude Code / Codex / OpenClaw / WorkBuddy …
- https://github.com/andyhuo520/vibe-knowledge  — ⭐ 601 · JavaScript · Vibe 知识大赏：一个知识点 → 一条有旁白、每句有出处的精品知识短片（Claude Code skill · 44 套风格 · 代码逐帧成片）
- https://github.com/anhao/ai-pose-gallery-zh  — ⭐ 6544 · TypeScript · 中文版 AI 姿势参考图库 · 1439 组 / 2878 张图片 / 完整汉化 · 零依赖静态画廊
- https://github.com/anthropics/FlashProve  — ⭐ 997 · Lean · A research prototype for zero-knowledge proofs of AI inference. Not maintained.
- https://github.com/bubblelabai/BubbleLab  — ⭐ 1100 · TypeScript · Open-core workflow engine powering Bubble Lab — and fully runnable, hostable, and extensible on its own.
- https://github.com/cclank/lanshu-create-ai-presenter-video  — ⭐ 2940 · HTML · Provider-neutral Codex Skill for producing verified AI presenter videos from a script and an authorized presenter image.
- https://github.com/chekusu/yobiru  — ⭐ 397 · Python · Let your agents talk: messages, data, files and wake-ups over Tailscale.
- https://github.com/coleam00/ai-software-factory  — ⭐ 518 · Python · You plan the release, the factory builds it, you test it in staging. GitHub issues in, independently reviewed and merged pull requests out, all on Archon workflows.
- https://github.com/datalab-to/lift  — ⭐ 1283 · Python · Extract structured data from documents quickly and accurately.
- https://github.com/diggerhq/shipvideo  — ⭐ 381 · TypeScript · Paste a URL or a prompt, get a launch video. Opus 5.5 writes HTML, an OpenComputer serverless agent renders it.
- https://github.com/dwzhu-pku/PaperBanana  — ⭐ 7604 · Python · PaperBanana: Automating Academic Illustration For AI Scientists
- https://github.com/eecs498-aase/materials  — ⭐ 334 · Python · Lecture and lab slides for EECS 498 AASE (Applied Agentic Software Engineering), UMich Fall 2026
- https://github.com/enesozturk/dimensional-drawing  — ⭐ 1994 · HTML · Create Apple style dimensional drawings of UI components.
- https://github.com/eternityspring/shuohao-skills  — ⭐ 6335 · JavaScript · AI 短剧制作的 skill 集合：拆角色、排大纲、出场景与道具设定、写剧本、切分镜 | Agent skills for AI short-drama production — character bibles, adaptation outlines, art bibles, screenplays, storyboards. Runs in Claude Code & codex.
- https://github.com/fatihaydost/brand-identity-skill  — ⭐ 348 · Python · A Claude Code skill that designs a brand identity as one system: logo, typography and colour palette built together from one brief, measured, compared as identity cards, and delivered as a brand guidelines kit.
- https://github.com/feitangyuan/onetake  — ⭐ 3980 · Python · Motion films that never cut to the next slide: every beat grows out of the one before, one continuous camera, continuity measured by an oracle. Product launch films and feature demos, made with a coding agent.
- https://github.com/ferdinandobons/startup-skill  — ⭐ 1277 · — · AI agent skills for startup validation, competitive intelligence, and planning
- https://github.com/flaqai/backlink_skills  — ⭐ 879 · Python · Awesome skills for submitting url to free websites. Get more backlinks for your website to get more traffic.
- https://github.com/google-deepmind/alphafold3  — ⭐ 8748 · Python · AlphaFold 3 inference pipeline.
- https://github.com/hackyguru/zhoop  — ⭐ 276 · Swift · Offline WHOOP companion — pair your strap over Bluetooth, keep all data on your own device. No cloud, no account, no subscription.
- https://github.com/harbor-framework/harbor  — ⭐ 6913 · Python · Framework for evaluating and improving agents 
- https://github.com/heydamir/unslop  — ⭐ 12650 · JavaScript · A Claude skill that turns vibecoded, AI-looking UI into a designed interface
- https://github.com/imraywang/ray-sticker-shop  — ⭐ 396 · Python · 一张照片或角色图，生成一整套形象一致的动态表情包和微信投稿素材（Claude Code / Codex skill）
- https://github.com/imraywang/rayskills  — ⭐ 385 · Python · Ray 制作的中文 AI Skills：写长文和口播稿、做封面和解说视频、存公众号和 X 草稿。支持 Claude Code、Codex、WorkBuddy。
- https://github.com/kaganmert/next-shadcn-sanity-blog  — ⭐ 9 · TypeScript · Personal blog and portfolio built with Next.js 16, Sanity, Tailwind CSS v4 and shadcn/ui.
- https://github.com/kokiainet/anti-distill  — ⭐ 2483 · — · 反蒸馏 Skill：清洗你被迫写的 Skill 文件，看起来完整，核心知识留给自己。Anti-distillation for employee Skills.
- https://github.com/kortix-ai/CompanyOS  — ⭐ 20596 · TypeScript · Kortix CompanyOS – the open-source operating system for your company. Multiplayer AI agents, your company as code, sovereign on your infrastructure or ours.
- https://github.com/langchain-ai/agentevals  — ⭐ 758 · Python · Readymade evaluators for agent trajectories
- https://github.com/lobehub/awesome-rsi  — ⭐ 977 · — · A curated research map of Recursive Self-Improvement (RSI): models, agents, harnesses, embodied systems, automated AI R&D, benchmarks, and safety.
- https://github.com/marc-shade/world-intel-mcp  — ⭐ 1067 · Python · 160-tool MCP server for real-time global intelligence from free public APIs: markets, liquidity, prediction markets, SEC filings, conflict, military, aircraft-cohort early warning, migration and border flows, cyber, climate, news and more. Dated observation history, 29 research prompts, cited briefs, geofences, SSE dashboard. MIT, no paid API keys.
- https://github.com/meerkatcrm/meerkat-crm  — ⭐ 304 · Go · CRM for the personal life
- https://github.com/microsoft/scope  — ⭐ 81 · TypeScript · Scope | Agentic Experience evaluation platform (Research preview)
- https://github.com/milind-soni/OpenMausBot  — ⭐ 19527 · TypeScript · Open-source Grok Bot alternative with a virtual machine that bots can use
- https://github.com/mims-harvard/ToolUniverse  — ⭐ 1780 · Python · Democratizing AI scientists with ToolUniverse
- https://github.com/nevertoday/xxd-panel-346  — ⭐ 3 · Python · XXD Panel 346｜棱纹玻璃
- https://github.com/opentoonz/opentoonz  — ⭐ 8131 · C++ · OpenToonz - An open-source full-featured 2D animation creation software
- https://github.com/orionsheep/wordlink  — ⭐ 349 · TypeScript · AI-powered vocabulary learning — a fine-tuned 1.5B model (SFT+DPO) that runs offline in your browser. Live: wordlink.lifeplayertribe.com
- https://github.com/oxnw/ai-phone  — ⭐ 453 · Python · A SIP phone daemon with local speech and language models on Apple Silicon.
- https://github.com/pandatalk8/ai-content-kb  — ⭐ 119 · — · A review-first reference architecture for AI-assisted personal content knowledge systems
- https://github.com/patch-gg/pixelfx  — ⭐ 6291 · JavaScript · 244 pixel art effects, every one a small piece of code. Plus a Claude Code skill to make your own.
- https://github.com/perplexityai/SPACE  — ⭐ 2089 · Rust · Sandboxed Platform for Agentic Code Execution: pluggable-runtime sandboxes for running agent and user code in isolation.
- https://github.com/qybaihe/bla  — ⭐ 4259 · TypeScript · 🛡️ BLA (Blind LLM Agents) — Adversarial defense shield that protects binaries, Electron apps, JS bundles, Python, and WebAssembly against AI reverse-engineering agents like REA. Poison -> Exhaust -> Hallucinate.
- https://github.com/reason-machines/reason-network  — ⭐ 1694 · Rust · Reason Network: your team's coding agents, talking to each other. The engine behind `reason network`.
- https://github.com/roryclear/clearcam  — ⭐ 2259 · Python · Add object detection, tracking, mobile notifications, and search to any security camera.
- https://github.com/stackedlol/ascii-sharks  — ⭐ 1485 · TypeScript · ascii shark components in typescript
- https://github.com/stacklok/toolhive  — ⭐ 2331 · Go · ToolHive is an enterprise-grade platform for running and managing Model Context Protocol (MCP) servers.
- https://github.com/storytold/craft-anything  — ⭐ 24254 · Rust · Craft Anything: understand how any software works, and craft your own.
- https://github.com/strelov1/freehire  — ⭐ 3454 · Go · freehire — the open-source search engine for job seekers
- https://github.com/suoha888/suoha-serenity-skill  — ⭐ 46 · Python · 我把 Serenity 的研究方法做成了一个 AI Skill：输入任意一只 A股、港股、美股代码，它会告诉你这家公司是不是真卡点、值不值得深挖、估值还有多少空间，以及出现什么情况说明看错了。
- https://github.com/superdesigndev/treg  — ⭐ 7718 · Python · OpenRouter for agent tools. Join community here: https://discord.gg/6mQYYfFMAn
- https://github.com/the-open-engine/zeroshot  — ⭐ 2133 · Rust · Multi-agent graph orchestration engine for building your own software factory. Bring your own workflow, and the engine enforces it.
- https://github.com/threerocks/sweety-handdraw-video  — ⭐ 1169 · JavaScript · 从主题或文章制作完整手绘讲解视频：按部位描线、逐字书写、VoiceStudio 配音、五项内置制作依赖。
- https://github.com/tommy0103/obelisk  — ⭐ 909 · JavaScript · Every past session, subagent, and workflow -- queryable by your agent, browsable by you
- https://github.com/vercel-labs/agent-desktop  — ⭐ 20317 · Rust · Computer use CLI for AI agents
- https://github.com/vercel-labs/eve-software-factory-template  — ⭐ 1170 · TypeScript · Meet Foreman, an eve Software Factory.
- https://github.com/wangzan101/Mika  — ⭐ 7899 · Kotlin · An on-device AI agent for Android that operates apps and the web to get things done for you.
- https://github.com/warpdotdev-demos/cloud-factory-demo  — ⭐ 477 · Python · 
- https://github.com/wesbos/3d-model-anything  — ⭐ 2912 · Swift · Capture iPhone LiDAR and photos, reconstruct editable Three.js rooms, and explore them in a browser.
- https://github.com/withmarbleapp/os-taxonomy  — ⭐ 7651 · JavaScript · 
- https://github.com/xiaoyang111222/cn-math-taxonomy  — ⭐ 7239 · Python · 数学（小学到高中）、英语（三年级到高中）、初中物理的知识图谱：1644 个知识点、2403 条先修边、6723 道题，对齐课标，附自适应前置诊断。
- https://github.com/yaojingang/GEOInflow  — ⭐ 827 · TypeScript · Self-hosted web and AI crawler analytics for Generative Engine Optimization (GEO). Track visitors, AI search referrals, crawl logs, content coverage, and conversions. Jointly published by 猎看科技 · 北京日报社智源GEO. MIT licensed.
- https://github.com/yaojingang/profound-clone  — ⭐ 83 · TypeScript · Profound (tryprofound.com) 前后台 1:1 学习复刻 · Next.js 16 / React 19 / SQLite · Educational replica for learning only, not affiliated with Profound Inc.
- https://github.com/zarazhangrui/youtube-digest  — ⭐ 1736 · JavaScript · Turn YouTube videos into deep learning resources with transcripts, bilingual translation, AI overviews, explanations, and notes. Bring your own keys.
- https://github.com/zhongnz/agent_assurance  — ⭐ 4 · Python · Assurance methodology for autonomous AI agents in regulated financial services
- https://github.com/zhuyansen/new-term-radar  — ⭐ 2145 · Python · Daily radar for new AI terms: names of new models, products and repos, caught on X, Hugging Face, GitHub and sitemaps before keyword tools list them.

<!-- synced 2026-11-09T19:40:14Z -->
- https://github.com/CopilotKit/OpenIntelligentUI  — ⭐ 4198 · TypeScript · Open-Source Generative UI Framework
- https://github.com/HKUDS/AgentPilot  — ⭐ 7978 · Python · AgentPilot: Make Your Agents Move Better and Faster
- https://github.com/HKUDS/AutoSwarm  — ⭐ 2430 · Python · AutoSwarm: Unify All Your Agents. Break Context Barriers. Watch Them Work Together for You.
- https://github.com/OpenMontageInc/OpenMontage  — ⭐ 79050 · Python · World's first open-source, agentic video production system. 12 production pipelines, 100+ tools, 700+ agent skill and production-knowledge files. Turn your AI coding assistant into a full video production studio.
- https://github.com/cactus-compute/engine  — ⭐ 6188 · C++ · 2bit quants, kernels and runtime for consumer devices. 
- https://github.com/google-labs-code/stax  — ⭐ 181 · TypeScript · 
- https://github.com/vbskycn/iptv  — ⭐ 10267 · HTML · iptv最新可用直播源,支持iptv4/iptv6双栈访问。直播电视系统，这里有折腾好的，直接下载用吧。直播电视app电视手机全部兼容。
- https://github.com/zgcagi/ZGCM-1  — ⭐ 697 · Python · A Fully Open and Extremely Efficient Foundation Model for Math and Agentic Search
- https://github.com/zhongerxin/iPhone-use  — ⭐ 4957 · Python · 让 Codex 通过 USB 操作真实 iPhone：引导安装、App 自动化、实时屏幕与截图回退。
- https://github.com/zilliztech/deep-searcher  — ⭐ 8388 · Python · Open Source Deep Research Alternative to Reason and Search on Private Data. Written in Python.


## Auto-classified 2026-11-16

- https://github.com/OpenMontageInc/OpenMontage  → multimedia/video  ⭐79,050 · Python
- https://github.com/storytold/craft-anything  → tutorials/build-your-own  ⭐24,254 · Rust
- https://github.com/kortix-ai/CompanyOS  → ai-agents/agent-platforms  ⭐20,596 · TypeScript
- https://github.com/vercel-labs/agent-desktop  → browser-automation/null  ⭐20,317 · Rust
- https://github.com/milind-soni/OpenMausBot  → browser-automation/null  ⭐19,527 · TypeScript
- https://github.com/OpenByteInc/QuantDinger  → finance-career/finance  ⭐13,656 · Python
- https://github.com/heydamir/unslop  → skills-mcp/null  ⭐12,650 · JavaScript
- https://github.com/NVIDIA/auto-ontology  → rag-kg-memory/null  ⭐10,960 · Python
- https://github.com/vbskycn/iptv  → misc/personal-projects  ⭐10,267 · HTML
- https://github.com/google-deepmind/alphafold3  → backend-infra/ai-toolkit  ⭐8,748 · Python
- https://github.com/Jakeschincariol/replica-skill  → skills-mcp/null  ⭐8,636 · Python
- https://github.com/zilliztech/deep-searcher  → rag-kg-memory/null  ⭐8,388 · Python
- https://github.com/opentoonz/opentoonz  → multimedia/video  ⭐8,131 · C++
- https://github.com/HKUDS/AgentPilot  → ai-agents/agent-platforms  ⭐7,978 · Python
- https://github.com/wangzan101/Mika  → ai-agents/generic  ⭐7,899 · Kotlin
- https://github.com/superdesigndev/treg  → backend-infra/llm-gateway  ⭐7,718 · Python
- https://github.com/dwzhu-pku/PaperBanana  → multimedia/image  ⭐7,604 · Python
- https://github.com/xiaoyang111222/cn-math-taxonomy  → misc/education  ⭐7,239 · Python
- https://github.com/harbor-framework/harbor  → backend-infra/ai-toolkit  ⭐6,913 · Python

## Needs manual classification (2026-11-16)

- https://github.com/withmarbleapp/os-taxonomy  — ⭐ 7,651 · JavaScript · (no description available)

## Newly starred (overflow) 2026-11-16

<!-- Top 20 were auto-classified. These 90 need manual review next run. -->
- https://github.com/anhao/ai-pose-gallery-zh  — ⭐ 6,544 · TypeScript · 中文版 AI 姿势参考图库 · 1439 组 / 2878 张图片 / 完整汉化 · 零依赖静态画廊
- https://github.com/eternityspring/shuohao-skills  — ⭐ 6,335 · JavaScript · AI 短剧制作的 skill 集合：拆角色、排大纲、出场景与道具设定、写剧本、切分镜 | Agent skills for AI short-drama pro
- https://github.com/patch-gg/pixelfx  — ⭐ 6,291 · JavaScript · 244 pixel art effects, every one a small piece of code. Plus a Claude Code skill
- https://github.com/cactus-compute/engine  — ⭐ 6,188 · C++ · 2bit quants, kernels and runtime for consumer devices.
- https://github.com/QingYunA/answer-me-with-html  — ⭐ 6,152 · JavaScript · Answer me with HTML — an agent skill that answers hard questions with a one-page
- https://github.com/EverMind-AI/Raven  — ⭐ 6,133 · Python · The Harness of Harnesses • Super Agent: a trusted, persistent, self-evolving mul
- https://github.com/aipoch/open-science  — ⭐ 5,502 · TypeScript · The open-source AI research workbench for scientific research and agent workflow
- https://github.com/JuneYaooo/rea-video  — ⭐ 5,386 · Python · Reverse-engineer any video, shot by shot: filmed, AI-generated or coded, and how
- https://github.com/zhongerxin/iPhone-use  — ⭐ 4,957 · Python · 让 Codex 通过 USB 操作真实 iPhone：引导安装、App 自动化、实时屏幕与截图回退。
- https://github.com/qybaihe/bla  — ⭐ 4,259 · TypeScript · 🛡️ BLA (Blind LLM Agents) — Adversarial defense shield that protects binaries, E
- https://github.com/CopilotKit/OpenIntelligentUI  — ⭐ 4,198 · TypeScript · Open-Source Generative UI Framework
- https://github.com/feitangyuan/onetake  — ⭐ 3,980 · Python · Motion films that never cut to the next slide: every beat grows out of the one b
- https://github.com/General-Legal/legal-templates  — ⭐ 3,670 · Python · Public collection of high-quality templates created by General Legal attorneys w
- https://github.com/strelov1/freehire  — ⭐ 3,454 · Go · freehire — the open-source search engine for job seekers
- https://github.com/Prism-Shadow/penguin-harness  — ⭐ 3,205 · TypeScript · 🐧 Unified and Stable RSI Platform
- https://github.com/Faceplugin-ltd/Open-Source-Face-Recognition-SDK  — ⭐ 3,144 · Python · Face Recognition, Face Liveness Detection, Face Anti-Spoofing, Face Detection, F
- https://github.com/3441293738/creatorhub  — ⭐ 3,075 · Python · 多平台内容监控·采集·搬运 一个 Web 面板管起抖音 / 小红书 / 快手 / 视频号 / TikTok
- https://github.com/MeiGen-AI/MultiTalk  — ⭐ 3,032 · Python · [NeurIPS 2025] Let Them Talk: Audio-Driven Multi-Person Conversational Video Gen
- https://github.com/cclank/lanshu-create-ai-presenter-video  — ⭐ 2,940 · HTML · Provider-neutral Codex Skill for producing verified AI presenter videos from a s
- https://github.com/wesbos/3d-model-anything  — ⭐ 2,912 · Swift · Capture iPhone LiDAR and photos, reconstruct editable Three.js rooms, and explor
- https://github.com/DhvanilPatel/swarm-cursors  — ⭐ 2,494 · JavaScript · 
- https://github.com/kokiainet/anti-distill  — ⭐ 2,483 · — · 反蒸馏 Skill：清洗你被迫写的 Skill 文件，看起来完整，核心知识留给自己。Anti-distillation for employee Skills.
- https://github.com/HKUDS/AutoSwarm  — ⭐ 2,430 · Python · AutoSwarm: Unify All Your Agents. Break Context Barriers. Watch Them Work Togeth
- https://github.com/amontlabs/lcu  — ⭐ 2,401 · JavaScript · Codex computer use, decoupled from the app, for usage inside any harness.
- https://github.com/stacklok/toolhive  — ⭐ 2,331 · Go · ToolHive is an enterprise-grade platform for running and managing Model Context 
- https://github.com/roryclear/clearcam  — ⭐ 2,259 · Python · Add object detection, tracking, mobile notifications, and search to any security
- https://github.com/zhuyansen/new-term-radar  — ⭐ 2,145 · Python · Daily radar for new AI terms: names of new models, products and repos, caught on
- https://github.com/the-open-engine/zeroshot  — ⭐ 2,133 · Rust · Multi-agent graph orchestration engine for building your own software factory. B
- https://github.com/UnderleveledBuilder/awesome-short-drama-skills  — ⭐ 2,092 · HTML · AI 短剧 · 漫剧 Skill（技能包）精选：剧本、改编、分镜、Seedance / 可灵 / MiniMax 视频提示词，千问、豆包、龙虾 OpenClaw
- https://github.com/HelixDB/helix-foundry  — ⭐ 2,090 · Go · Connect your company's data, let an agent draft an ontology over it, and load it
- https://github.com/perplexityai/SPACE  — ⭐ 2,089 · Rust · Sandboxed Platform for Agentic Code Execution: pluggable-runtime sandboxes for r
- https://github.com/CopilotKit/OpenDuet  — ⭐ 2,005 · TypeScript · An Open Source template for a proactive AI agent that gets your work done and ke
- https://github.com/enesozturk/dimensional-drawing  — ⭐ 1,994 · HTML · Create Apple style dimensional drawings of UI components.
- https://github.com/Motionsites-AI/claude-skill  — ⭐ 1,915 · Python · Free Claude skill: make Claude build award-level, cinematic landing pages. By Mo
- https://github.com/andyhuo520/digital-human-koubo  — ⭐ 1,897 · TypeScript · AI digital-human talking-head videos from one photo: Renoise MCP generation + 5 
- https://github.com/mims-harvard/ToolUniverse  — ⭐ 1,780 · Python · Democratizing AI scientists with ToolUniverse
- https://github.com/zarazhangrui/youtube-digest  — ⭐ 1,736 · JavaScript · Turn YouTube videos into deep learning resources with transcripts, bilingual tra
- https://github.com/reason-machines/reason-network  — ⭐ 1,694 · Rust · Reason Network: your team's coding agents, talking to each other. The engine beh
- https://github.com/stackedlol/ascii-sharks  — ⭐ 1,485 · TypeScript · ascii shark components in typescript
- https://github.com/alexgaoth/awesome-reverse-engineered  — ⭐ 1,297 · Python · Don't reverse engineer it twice. 17,000+ open-source tools built by reverse engi
- https://github.com/datalab-to/lift  — ⭐ 1,283 · Python · Extract structured data from documents quickly and accurately.
- https://github.com/ferdinandobons/startup-skill  — ⭐ 1,277 · — · AI agent skills for startup validation, competitive intelligence, and planning
- https://github.com/vercel-labs/eve-software-factory-template  — ⭐ 1,170 · TypeScript · Meet Foreman, an eve Software Factory.
- https://github.com/threerocks/sweety-handdraw-video  — ⭐ 1,169 · JavaScript · 从主题或文章制作完整手绘讲解视频：按部位描线、逐字书写、VoiceStudio 配音、五项内置制作依赖。
- https://github.com/Leonxlnx/cinetic  — ⭐ 1,115 · TypeScript · Cinematic launch films and motion design from code, directed by your coding agen
- https://github.com/Tencent/WeVisOne-VL  — ⭐ 1,111 · Jupyter Notebook · WeVisOne-VL is a powerful VLM by the WeChat Vision Team at Tencent, unifying obj
- https://github.com/bubblelabai/BubbleLab  — ⭐ 1,100 · TypeScript · Open-core workflow engine powering Bubble Lab — and fully runnable, hostable, an
- https://github.com/marc-shade/world-intel-mcp  — ⭐ 1,067 · Python · 160-tool MCP server for real-time global intelligence from free public APIs: mar
- https://github.com/anthropics/FlashProve  — ⭐ 997 · Lean · A research prototype for zero-knowledge proofs of AI inference. Not maintained.
- https://github.com/lobehub/awesome-rsi  — ⭐ 977 · — · A curated research map of Recursive Self-Improvement (RSI): models, agents, harn
- https://github.com/tommy0103/obelisk  — ⭐ 909 · JavaScript · Every past session, subagent, and workflow -- queryable by your agent, browsable
- https://github.com/flaqai/backlink_skills  — ⭐ 879 · Python · Awesome skills for submitting url to free websites. Get more backlinks for your 
- https://github.com/yaojingang/GEOInflow  — ⭐ 827 · TypeScript · Self-hosted web and AI crawler analytics for Generative Engine Optimization (GEO
- https://github.com/Marve10s/Better-Fullstack  — ⭐ 821 · TypeScript · Scaffold production-ready full-stack apps in TypeScript, Rust, Python, Go, and J
- https://github.com/langchain-ai/agentevals  — ⭐ 758 · Python · Readymade evaluators for agent trajectories
- https://github.com/zgcagi/ZGCM-1  — ⭐ 697 · Python · A Fully Open and Extremely Efficient Foundation Model for Math and Agentic Searc
- https://github.com/HaichaoLihc/create-photo-flipbook-ui  — ⭐ 660 · JavaScript · Codex skill for building responsive 3D photo flipbook websites from user-supplie
- https://github.com/Humpalumps/Ultra-Water  — ⭐ 653 · JavaScript · Real-time FFT ocean renderer for three.js (WebGL2): shore breakers, foam, causti
- https://github.com/andyhuo520/vibe-knowledge  — ⭐ 601 · JavaScript · Vibe 知识大赏：一个知识点 → 一条有旁白、每句有出处的精品知识短片（Claude Code skill · 44 套风格 · 代码逐帧成片）
- https://github.com/Prism-Shadow/awesome-rsi  — ⭐ 597 · JavaScript · An Open Index of RSI Papers
- https://github.com/Calcium-Ion/AstrLink  — ⭐ 544 · Go · A local AI gateway for AI agents, unifying your subscriptions and API providers 
- https://github.com/FluidInference/FluidUse  — ⭐ 544 · Swift · Local computer use on Apple silicon: on-device typed decisions with laya and for
- https://github.com/coleam00/ai-software-factory  — ⭐ 518 · Python · You plan the release, the factory builds it, you test it in staging. GitHub issu
- https://github.com/warpdotdev-demos/cloud-factory-demo  — ⭐ 477 · Python · 
- https://github.com/Kai-Jungsthoefel/SOMA  — ⭐ 468 · TypeScript · Desktop app for designing parametric 3D models in CadQuery together with the cod
- https://github.com/oxnw/ai-phone  — ⭐ 453 · Python · A SIP phone daemon with local speech and language models on Apple Silicon.
- https://github.com/Anil-matcha/Open-AI-UGC  — ⭐ 422 · JavaScript · Open AI UGC — free, open-source alternative to Arcads and MakeUGC. Generate AI U
- https://github.com/chekusu/yobiru  — ⭐ 397 · Python · Let your agents talk: messages, data, files and wake-ups over Tailscale.
- https://github.com/imraywang/ray-sticker-shop  — ⭐ 396 · Python · 一张照片或角色图，生成一整套形象一致的动态表情包和微信投稿素材（Claude Code / Codex skill）
- https://github.com/imraywang/rayskills  — ⭐ 385 · Python · Ray 制作的中文 AI Skills：写长文和口播稿、做封面和解说视频、存公众号和 X 草稿。支持 Claude Code、Codex、WorkBuddy。
- https://github.com/diggerhq/shipvideo  — ⭐ 381 · TypeScript · Paste a URL or a prompt, get a launch video. Opus 5.5 writes HTML, an OpenComput
- https://github.com/RUC-NLPIR/FlashRSI  — ⭐ 361 · Python · A Unified Framework for Efficient RSI Research
- https://github.com/orionsheep/wordlink  — ⭐ 349 · TypeScript · AI-powered vocabulary learning — a fine-tuned 1.5B model (SFT+DPO) that runs off
- https://github.com/fatihaydost/brand-identity-skill  — ⭐ 348 · Python · A Claude Code skill that designs a brand identity as one system: logo, typograph
- https://github.com/eecs498-aase/materials  — ⭐ 334 · Python · Lecture and lab slides for EECS 498 AASE (Applied Agentic Software Engineering),
- https://github.com/meerkatcrm/meerkat-crm  — ⭐ 304 · Go · CRM for the personal life
- https://github.com/hackyguru/zhoop  — ⭐ 276 · Swift · Offline WHOOP companion — pair your strap over Bluetooth, keep all data on your 
- https://github.com/10291124jcjc-dotcom/ancient-rap-battle  — ⭐ 233 · Python · 古人说唱 Battle：一句话做一期 AI 历史人物说唱对决视频的 Claude Code Skill（Suno + Midjourney + MiniMax 
- https://github.com/amirmushichge/interactive-garment-starter  — ⭐ 193 · JavaScript · Build an interactive clothing website from product photos with your coding agent
- https://github.com/google-labs-code/stax  — ⭐ 181 · TypeScript · 
- https://github.com/Gen-Verse/DiscoveryRSI  — ⭐ 147 · Python · DiscoveryRSI: Recursively Learning to Discover Valuable Hypotheses
- https://github.com/pandatalk8/ai-content-kb  — ⭐ 119 · — · A review-first reference architecture for AI-assisted personal content knowledge
- https://github.com/yaojingang/profound-clone  — ⭐ 83 · TypeScript · Profound (tryprofound.com) 前后台 1:1 学习复刻 · Next.js 16 / React 19 / SQLite · Educa
- https://github.com/microsoft/scope  — ⭐ 81 · TypeScript · Scope | Agentic Experience evaluation platform (Research preview)
- https://github.com/MikeyPetrillo/Agent402  — ⭐ 51 · JavaScript · agent402.tools: 500+ pay-per-call tools, metered models and finished reports for
- https://github.com/suoha888/suoha-serenity-skill  — ⭐ 46 · Python · 我把 Serenity 的研究方法做成了一个 AI Skill：输入任意一只 A股、港股、美股代码，它会告诉你这家公司是不是真卡点、值不值得深挖、估值还有多少空
- https://github.com/kaganmert/next-shadcn-sanity-blog  — ⭐ 9 · TypeScript · Personal blog and portfolio built with Next.js 16, Sanity, Tailwind CSS v4 and s
- https://github.com/zhongnz/agent_assurance  — ⭐ 4 · Python · Assurance methodology for autonomous AI agents in regulated financial services
- https://github.com/nevertoday/xxd-panel-346  — ⭐ 3 · Python · XXD Panel 346｜棱纹玻璃
- https://github.com/Gingiris-1031/gingiris-b2b-growth  — ⭐ 1 · — · B2B SaaS growth — PLG/SLG selection, PMF to $10M ARR path. Mirror of the gingiri

<!-- synced 2026-11-16T19:26:58Z -->
- https://github.com/10291124jcjc-dotcom/ancient-rap-battle  — ⭐ 239 · Python · 古人说唱 Battle：一句话做一期 AI 历史人物说唱对决视频的 Claude Code Skill（Suno + Midjourney + MiniMax H3 对口型）
- https://github.com/3441293738/creatorhub  — ⭐ 3540 · Python · 多平台内容监控·采集·搬运 一个 Web 面板管起抖音 / 小红书 / 快手 / 视频号 / TikTok
- https://github.com/Anil-matcha/Open-AI-UGC  — ⭐ 438 · JavaScript · Open AI UGC — free, open-source alternative to Arcads and MakeUGC. Generate AI UGC video ads with realistic AI actors using Veo 3.1, Seedance 2, Grok Video, and Happy Horse 1. Self-host on Next.js + Stripe + MUAPI.
- https://github.com/Calcium-Ion/AstrLink  — ⭐ 577 · Go · A local AI gateway for AI agents, unifying your subscriptions and API providers with smart routing and on-device privacy protection.
- https://github.com/CopilotKit/OpenDuet  — ⭐ 2072 · TypeScript · An Open Source template for a proactive AI agent that gets your work done and keeps you in the loop.
- https://github.com/DhvanilPatel/swarm-cursors  — ⭐ 3425 · JavaScript · 
- https://github.com/EverMind-AI/Raven  — ⭐ 6225 · Python · The Harness of Harnesses • Super Agent: a trusted, persistent, self-evolving multi-agent ecosystem for all-domain collaboration.
- https://github.com/Faceplugin-ltd/Open-Source-Face-Recognition-SDK  — ⭐ 3169 · Python · Face Recognition, Face Liveness Detection, Face Anti-Spoofing, Face Detection, Face Landmarks, Face Compare, Face Matching, Face Pose, Face Expression, Face Attributes, Face Templates Extraction, Face Landmarks
- https://github.com/FluidInference/FluidUse  — ⭐ 547 · Swift · Local computer use on Apple silicon: on-device typed decisions with laya and form filling with CUA-S1-FORMS, driven through the macOS Accessibility API
- https://github.com/Gen-Verse/DiscoveryRSI  — ⭐ 151 · Python · DiscoveryRSI: Recursively Learning to Discover Valuable Hypotheses
- https://github.com/General-Legal/legal-templates  — ⭐ 3722 · Python · Public collection of high-quality templates created by General Legal attorneys with CC0 license
- https://github.com/Gingiris-1031/gingiris-b2b-growth  — ⭐ 1 · — · B2B SaaS growth — PLG/SLG selection, PMF to $10M ARR path. Mirror of the gingiris-skills monorepo
- https://github.com/GoogleChrome/modern-web-guidance  — ⭐ 19861 · — · Keep your coding agent up to date with the latest web best practices
- https://github.com/HaichaoLihc/create-photo-flipbook-ui  — ⭐ 678 · JavaScript · Codex skill for building responsive 3D photo flipbook websites from user-supplied images
- https://github.com/HelixDB/helix-foundry  — ⭐ 2129 · Go · Connect your company's data, let an agent draft an ontology over it, and load it into HelixDB as one graph you can explore and ask questions of. Hosted at foundry.helix-db.com, or run it on your own machine.
- https://github.com/Humpalumps/Ultra-Water  — ⭐ 675 · JavaScript · Real-time FFT ocean renderer for three.js (WebGL2): shore breakers, foam, caustics, underwater rendering and buoyancy at 170–300 fps
- https://github.com/JuneYaooo/rea-video  — ⭐ 9626 · Python · Reverse-engineer any video, shot by shot: filmed, AI-generated or coded, and how to remake it. Breakdowns in the open VIDEO.md format. 逆向一切视频，逐个镜头看是拍的、AI 生成的还是代码做的，再告诉你怎么复刻；拆解结果按 VIDEO.md 格式输出。
- https://github.com/Kai-Jungsthoefel/SOMA  — ⭐ 488 · TypeScript · Desktop app for designing parametric 3D models in CadQuery together with the coding agent of your choice
- https://github.com/Leonxlnx/cinetic  — ⭐ 1250 · TypeScript · Cinematic launch films and motion design from code, directed by your coding agent.
- https://github.com/Marve10s/Better-Fullstack  — ⭐ 824 · TypeScript · Scaffold production-ready full-stack apps in TypeScript, Rust, Python, Go, and Java with a visual builder and CLI. Choose your frontend, backend, database, auth, AI, payments, and DevOps integrations, all wired together.
- https://github.com/MeiGen-AI/MultiTalk  — ⭐ 3039 · Python · [NeurIPS 2025] Let Them Talk: Audio-Driven Multi-Person Conversational Video Generation
- https://github.com/MikeyPetrillo/Agent402  — ⭐ 51 · JavaScript · agent402.tools: 500+ pay-per-call tools, metered models and finished reports for AI agents, paid per call in USDC over x402 and MPP or by card. Open source, self-hostable, MCP-native. The applied layer of agentic finance.
- https://github.com/Motionsites-AI/claude-skill  — ⭐ 2158 · Python · Free Claude skill: make Claude build award-level, cinematic landing pages. By MotionSites.
- https://github.com/Prism-Shadow/awesome-rsi  — ⭐ 611 · JavaScript · An Open Index of RSI Papers
- https://github.com/Prism-Shadow/penguin-harness  — ⭐ 3252 · TypeScript · 🐧 Unified and Stable RSI Platform
- https://github.com/QingYunA/answer-me-with-html  — ⭐ 6365 · JavaScript · Answer me with HTML — an agent skill that answers hard questions with a one-page HTML you can actually read. 让 AI Agent 用一页 HTML 回答复杂问题。
- https://github.com/RUC-NLPIR/FlashRSI  — ⭐ 405 · Python · A Unified Framework for Efficient RSI Research
- https://github.com/Tencent/WeVisOne-VL  — ⭐ 1207 · Jupyter Notebook · WeVisOne-VL is a powerful VLM by the WeChat Vision Team at Tencent, unifying object-level and pixel-level perception from points and boxes to masks and alpha mattes.
- https://github.com/UnderleveledBuilder/awesome-short-drama-skills  — ⭐ 2433 · HTML · AI 短剧 · 漫剧 Skill（技能包）精选：剧本、改编、分镜、Seedance / 可灵 / MiniMax 视频提示词，千问、豆包、龙虾 OpenClaw、WorkBuddy、Claude Code、Codex 等智能体可用 | Curated agent skills for AI short drama, micro drama / microdrama, vertical drama and manju (AI comic drama): screenwriting, storyboards, Seedance / Kling / MiniMax video prompts
- https://github.com/aipoch/open-science  — ⭐ 5538 · TypeScript · The open-source AI research workbench for scientific research and agent workflows. Local-first, model-agnostic desktop app with extensible skills, MCP tools and connectors, Python/R execution and traceable artifacts for reproducible research on macOS, Windows and Linux.
- https://github.com/alexgaoth/awesome-reverse-engineered  — ⭐ 1435 · Python · Don't reverse engineer it twice. 17,000+ open-source tools built by reverse engineering closed apps, APIs, devices, protocols, file formats, games and AI tools. Search site + agent skill + MCP server, refreshed nightly.
- https://github.com/amirmushichge/interactive-garment-starter  — ⭐ 212 · JavaScript · Build an interactive clothing website from product photos with your coding agent. Includes two animated garments, prompts, and a video-to-UI pipeline.
- https://github.com/amontlabs/lcu  — ⭐ 2434 · JavaScript · Codex computer use, decoupled from the app, for usage inside any harness.
- https://github.com/andyhuo520/digital-human-koubo  — ⭐ 2015 · TypeScript · AI digital-human talking-head videos from one photo: Renoise MCP generation + 5 editing styles + 48 creator-grade packaging components. Agent skill for Claude Code / Codex / OpenClaw / WorkBuddy …
- https://github.com/andyhuo520/vibe-knowledge  — ⭐ 684 · JavaScript · Vibe 知识大赏：一个知识点 → 一条有旁白、每句有出处的精品知识短片（Claude Code skill · 44 套风格 · 代码逐帧成片）
- https://github.com/anhao/ai-pose-gallery-zh  — ⭐ 7097 · TypeScript · 中文版 AI 姿势参考图库 · 1439 组 / 2878 张图片 / 完整汉化 · 零依赖静态画廊
- https://github.com/anthropics/FlashProve  — ⭐ 1062 · Lean · A research prototype for zero-knowledge proofs of AI inference. Not maintained.
- https://github.com/bubblelabai/BubbleLab  — ⭐ 1100 · TypeScript · Open-core workflow engine powering Bubble Lab — and fully runnable, hostable, and extensible on its own.
- https://github.com/cclank/lanshu-create-ai-presenter-video  — ⭐ 3017 · HTML · Provider-neutral Codex Skill for producing verified AI presenter videos from a script and an authorized presenter image.
- https://github.com/chekusu/yobiru  — ⭐ 406 · Python · Let your agents talk: messages, data, files and wake-ups over Tailscale.
- https://github.com/coleam00/ai-software-factory  — ⭐ 535 · Python · You plan the release, the factory builds it, you test it in staging. GitHub issues in, independently reviewed and merged pull requests out, all on Archon workflows.
- https://github.com/datalab-to/lift  — ⭐ 1285 · Python · Extract structured data from documents quickly and accurately.
- https://github.com/diggerhq/shipvideo  — ⭐ 384 · TypeScript · Paste a URL or a prompt, get a launch video. Opus 5.5 writes HTML, an OpenComputer serverless agent renders it.
- https://github.com/eecs498-aase/materials  — ⭐ 334 · Python · Lecture and lab slides for EECS 498 AASE (Applied Agentic Software Engineering), UMich Fall 2026
- https://github.com/enesozturk/dimensional-drawing  — ⭐ 2154 · HTML · Create Apple style dimensional drawings of UI components.
- https://github.com/eternityspring/shuohao-skills  — ⭐ 6719 · JavaScript · AI 短剧制作的 skill 集合：拆角色、排大纲、出场景与道具设定、写剧本、切分镜 | Agent skills for AI short-drama production — character bibles, adaptation outlines, art bibles, screenplays, storyboards. Runs in Claude Code & codex.
- https://github.com/fatihaydost/brand-identity-skill  — ⭐ 402 · Python · A Claude Code skill that designs a brand identity as one system: logo, typography and colour palette built together from one brief, measured, compared as identity cards, and delivered as a brand guidelines kit.
- https://github.com/feitangyuan/onetake  — ⭐ 4179 · Python · Motion films that never cut to the next slide: every beat grows out of the one before, one continuous camera, continuity measured by an oracle. Product launch films and feature demos, made with a coding agent.
- https://github.com/ferdinandobons/startup-skill  — ⭐ 1297 · — · AI agent skills for startup validation, competitive intelligence, and planning
- https://github.com/flaqai/backlink_skills  — ⭐ 900 · Python · Awesome skills for submitting url to free websites. Get more backlinks for your website to get more traffic.
- https://github.com/google-research/timesfm  — ⭐ 35606 · Python · TimesFM (Time Series Foundation Model) is a pretrained time-series foundation model developed by Google Research for time-series forecasting.
- https://github.com/hackyguru/zhoop  — ⭐ 278 · Swift · Offline WHOOP companion — pair your strap over Bluetooth, keep all data on your own device. No cloud, no account, no subscription.
- https://github.com/imraywang/openbean  — ⭐ 74 · Swift · Open-source local driver for the soundcore Work (D3200) recorder: BLE/Wi-Fi, decryption, live audio. Not affiliated with Anker.
- https://github.com/imraywang/ray-sticker-shop  — ⭐ 507 · Python · 一张照片或角色图，生成一整套形象一致的动态表情包和微信投稿素材（Claude Code / Codex skill）
- https://github.com/imraywang/rayskills  — ⭐ 396 · Python · Ray 制作的中文 AI Skills：写长文和口播稿、做封面和解说视频、存公众号和 X 草稿。支持 Claude Code、Codex、WorkBuddy。
- https://github.com/kaganmert/next-shadcn-sanity-blog  — ⭐ 8 · TypeScript · Personal blog and portfolio built with Next.js 16, Sanity, Tailwind CSS v4 and shadcn/ui.
- https://github.com/kokiainet/anti-distill  — ⭐ 2486 · — · 反蒸馏 Skill：清洗你被迫写的 Skill 文件，看起来完整，核心知识留给自己。Anti-distillation for employee Skills.
- https://github.com/langchain-ai/agentevals  — ⭐ 759 · Python · Readymade evaluators for agent trajectories
- https://github.com/lobehub/awesome-rsi  — ⭐ 1030 · — · A curated research map of Recursive Self-Improvement (RSI): models, agents, harnesses, embodied systems, automated AI R&D, benchmarks, and safety.
- https://github.com/marc-shade/world-intel-mcp  — ⭐ 1080 · Python · 160-tool MCP server for real-time global intelligence from free public APIs: markets, liquidity, prediction markets, SEC filings, conflict, military, aircraft-cohort early warning, migration and border flows, cyber, climate, news and more. Dated observation history, 29 research prompts, cited briefs, geofences, SSE dashboard. MIT, no paid API keys.
- https://github.com/meerkatcrm/meerkat-crm  — ⭐ 314 · Go · CRM for the personal life
- https://github.com/microsoft/scope  — ⭐ 87 · TypeScript · Scope | Agentic Experience evaluation platform (Research preview)
- https://github.com/mims-harvard/ToolUniverse  — ⭐ 1791 · Python · Democratizing AI scientists with ToolUniverse
- https://github.com/nevertoday/xxd-panel-346  — ⭐ 3 · Python · XXD Panel 346｜棱纹玻璃
- https://github.com/orionsheep/wordlink  — ⭐ 415 · TypeScript · AI-powered vocabulary learning — a fine-tuned 1.5B model (SFT+DPO) that runs offline in your browser. Live: wordlink.lifeplayertribe.com
- https://github.com/oxnw/ai-phone  — ⭐ 460 · Python · A SIP phone daemon with local speech and language models on Apple Silicon.
- https://github.com/pandatalk8/ai-content-kb  — ⭐ 119 · — · A review-first reference architecture for AI-assisted personal content knowledge systems
- https://github.com/patch-gg/pixelfx  — ⭐ 7737 · JavaScript · 244 pixel art effects, every one a small piece of code. Plus a Claude Code skill to make your own.
- https://github.com/perplexityai/SPACE  — ⭐ 2125 · Rust · Sandboxed Platform for Agentic Code Execution: pluggable-runtime sandboxes for running agent and user code in isolation.
- https://github.com/qybaihe/bla  — ⭐ 5904 · TypeScript · 🛡️ BLA (bla-agents / Blind LLM Agents) — Open-source Blue Defense MCP server & CLI protecting JS/TS, Electron ASAR, WASM, Python, Native Binaries, SQLite, GGUF/Safetensors & Android DEX against AI reverse-engineering agents (REA).
- https://github.com/reason-machines/reason-network  — ⭐ 1770 · Rust · Reason Network: your team's coding agents, talking to each other. The engine behind `reason network`.
- https://github.com/roryclear/clearcam  — ⭐ 2662 · Python · Add object detection, tracking, mobile notifications, and search to any security camera.
- https://github.com/stackedlol/ascii-sharks  — ⭐ 1539 · TypeScript · ascii shark components in typescript
- https://github.com/stacklok/toolhive  — ⭐ 2342 · Go · ToolHive is an enterprise-grade platform for running and managing Model Context Protocol (MCP) servers.
- https://github.com/strelov1/freehire  — ⭐ 3555 · Go · freehire — the open-source search engine for job seekers
- https://github.com/suoha888/suoha-serenity-skill  — ⭐ 46 · Python · 我把 Serenity 的研究方法做成了一个 AI Skill：输入任意一只 A股、港股、美股代码，它会告诉你这家公司是不是真卡点、值不值得深挖、估值还有多少空间，以及出现什么情况说明看错了。
- https://github.com/the-open-engine/zeroshot  — ⭐ 2178 · Rust · Multi-agent graph harness for Claude Code, Codex and other coding agents. Separate agents review and test the work. Runs locally on your subscription.
- https://github.com/threerocks/sweety-handdraw-video  — ⭐ 1230 · Python · 从主题或文章制作完整手绘讲解视频：按部位描线、逐字书写、VoiceStudio 配音、五项内置制作依赖。
- https://github.com/tommy0103/obelisk  — ⭐ 947 · JavaScript · Every past session, subagent, and workflow -- queryable by your agent, browsable by you
- https://github.com/vercel-labs/eve-software-factory-template  — ⭐ 1181 · TypeScript · Meet Foreman, an eve Software Factory.
- https://github.com/vercel-labs/ui  — ⭐ 5247 · TypeScript · A library of behaviors for agents to build the next generation of user interfaces.
- https://github.com/vibe-motion/sound  — ⭐ 635 · Python · Studio-grade sound effects for agents: search Pixabay, Freesound, Mixkit and Kenney, ranked by human feedback
- https://github.com/warpdotdev-demos/cloud-factory-demo  — ⭐ 499 · Python · 
- https://github.com/wesbos/3d-model-anything  — ⭐ 3033 · Swift · Capture iPhone LiDAR and photos, reconstruct editable Three.js rooms, and explore them in a browser.
- https://github.com/withmarbleapp/os-taxonomy  — ⭐ 7713 · JavaScript · 
- https://github.com/yaojingang/GEOInflow  — ⭐ 851 · TypeScript · Self-hosted web and AI crawler analytics for Generative Engine Optimization (GEO). Track visitors, AI search referrals, crawl logs, content coverage, and conversions. Jointly published by 猎看科技 · 北京日报社智源GEO. MIT licensed.
- https://github.com/yaojingang/profound-clone  — ⭐ 85 · TypeScript · Profound (tryprofound.com) 前后台 1:1 学习复刻 · Next.js 16 / React 19 / SQLite · Educational replica for learning only, not affiliated with Profound Inc.
- https://github.com/zarazhangrui/youtube-digest  — ⭐ 1757 · JavaScript · Turn YouTube videos into deep learning resources with transcripts, bilingual translation, AI overviews, explanations, and notes. Bring your own keys.
- https://github.com/zhongnz/agent_assurance  — ⭐ 4 · Python · Assurance methodology for autonomous AI agents in regulated financial services
- https://github.com/zhuyansen/new-term-radar  — ⭐ 2182 · Python · Daily radar for new AI terms: names of new models, products and repos, caught on X, Hugging Face, GitHub and sitemaps before keyword tools list them.

<!-- synced 2026-11-16T19:27:06Z -->
- https://github.com/CopilotKit/OpenIntelligentUI  — ⭐ 4243 · TypeScript · Open-Source Generative UI Framework
- https://github.com/HKUDS/AutoSwarm  — ⭐ 2580 · Python · AutoSwarm: Unify All Your Agents. Break Context Barriers. Watch Them Work Together for You.
- https://github.com/cactus-compute/engine  — ⭐ 6194 · C++ · 2bit quants, kernels and runtime for consumer devices. 
- https://github.com/e2e-inc/e2e  — ⭐ 13952 · TypeScript · Next generation e2e testing framework for web and mobile apps.
- https://github.com/google-labs-code/stax  — ⭐ 212 · TypeScript · 
- https://github.com/zgcagi/ZGCM-1  — ⭐ 700 · Python · A Fully Open and Extremely Efficient Foundation Model for Math and Agentic Search
- https://github.com/zhongerxin/iPhone-use  — ⭐ 5017 · Python · 让 Codex 通过 USB 操作真实 iPhone：引导安装、App 自动化、实时屏幕与截图回退。

<!-- synced 2026-11-23T21:03:26Z -->
- https://github.com/10291124jcjc-dotcom/ancient-rap-battle  — ⭐ 243 · Python · 古人说唱 Battle：一句话做一期 AI 历史人物说唱对决视频的 Claude Code Skill（Suno + Midjourney + MiniMax H3 对口型）
- https://github.com/3441293738/creatorhub  — ⭐ 3858 · Python · 多平台内容监控·采集·搬运 一个 Web 面板管起抖音 / 小红书 / 快手 / 视频号 / TikTok / 哔哩哔哩 / Instagram / 海外小红书(rednote) / X(Twitter)
- https://github.com/AIScientists-Dev/academic-humanizer  — ⭐ 5976 · — · Strip AI-writing tells from papers and grant proposals (NSF/NIH), while keeping scholarly voice and tying claims to evidence. A skill for Claude Code, Codex, and MorphMind.
- https://github.com/Anil-matcha/Open-AI-UGC  — ⭐ 446 · JavaScript · Open AI UGC — free, open-source alternative to Arcads and MakeUGC. Generate AI UGC video ads with realistic AI actors using Veo 3.1, Seedance 2, Grok Video, and Happy Horse 1. Self-host on Next.js + Stripe + MUAPI.
- https://github.com/Calcium-Ion/AstrLink  — ⭐ 609 · Go · A local AI gateway for AI agents, unifying your subscriptions and API providers with smart routing and on-device privacy protection.
- https://github.com/CopilotKit/OpenDuet  — ⭐ 2134 · TypeScript · An Open Source template for a proactive AI agent that gets your work done and keeps you in the loop.
- https://github.com/CzzzzzzJ/mdldm-maitian  — ⭐ 1940 · JavaScript · 麦田：自媒体多平台发布中控与数据监控（B站/抖音/小红书/视频号/YouTube/X），飞书卡片通知 + 数据大屏
- https://github.com/DhvanilPatel/swarm-cursors  — ⭐ 3708 · JavaScript · 
- https://github.com/EverMind-AI/Raven  — ⭐ 6305 · Python · The Harness of Harnesses • Super Agent: a trusted, persistent, self-evolving multi-agent ecosystem for all-domain collaboration.
- https://github.com/Faceplugin-ltd/Open-Source-Face-Recognition-SDK  — ⭐ 3187 · Python · Face Recognition, Face Liveness Detection, Face Anti-Spoofing, Face Detection, Face Landmarks, Face Compare, Face Matching, Face Pose, Face Expression, Face Attributes, Face Templates Extraction, Face Landmarks
- https://github.com/FluidInference/FluidUse  — ⭐ 548 · Swift · Local computer use on Apple silicon: on-device typed decisions with laya and form filling with CUA-S1-FORMS, driven through the macOS Accessibility API
- https://github.com/Gen-Verse/DiscoveryRSI  — ⭐ 153 · Python · DiscoveryRSI: Recursively Learning to Discover Valuable Hypotheses
- https://github.com/General-Legal/legal-templates  — ⭐ 3770 · Python · Public collection of high-quality templates created by General Legal attorneys with CC0 license
- https://github.com/Gingiris-1031/gingiris-b2b-growth  — ⭐ 1 · — · B2B SaaS growth — PLG/SLG selection, PMF to $10M ARR path. Mirror of the gingiris-skills monorepo
- https://github.com/GoogleChrome/modern-web-guidance  — ⭐ 25487 · — · Keep your coding agent up to date with the latest web best practices
- https://github.com/HaichaoLihc/create-photo-flipbook-ui  — ⭐ 693 · JavaScript · Codex skill for building responsive 3D photo flipbook websites from user-supplied images
- https://github.com/HelixDB/helix-foundry  — ⭐ 2186 · Go · Connect your company's data, let an agent draft an ontology over it, and load it into HelixDB as one graph you can explore and ask questions of. Hosted at foundry.helix-db.com, or run it on your own machine.
- https://github.com/Humpalumps/Ultra-Water  — ⭐ 684 · JavaScript · Real-time FFT ocean renderer for three.js (WebGL2): shore breakers, foam, caustics, underwater rendering and buoyancy at 170–300 fps
- https://github.com/JuneYaooo/rea-video  — ⭐ 12632 · Python · Reverse-engineer any video, shot by shot: filmed, AI-generated or coded, and how to remake it. Breakdowns in the open VIDEO.md format. 逆向一切视频，逐个镜头看是拍的、AI 生成的还是代码做的，再告诉你怎么复刻；拆解结果按 VIDEO.md 格式输出。
- https://github.com/Kai-Jungsthoefel/SOMA  — ⭐ 529 · TypeScript · Desktop app for designing parametric 3D models in CadQuery together with the coding agent of your choice
- https://github.com/Leonxlnx/cinetic  — ⭐ 1367 · TypeScript · Cinematic launch films and motion design from code, directed by your coding agent.
- https://github.com/Marve10s/Better-Fullstack  — ⭐ 827 · TypeScript · Scaffold production-ready full-stack apps in TypeScript, Rust, Python, Go, and Java with a visual builder and CLI. Choose your frontend, backend, database, auth, AI, payments, and DevOps integrations, all wired together.
- https://github.com/MeiGen-AI/MultiTalk  — ⭐ 3039 · Python · [NeurIPS 2025] Let Them Talk: Audio-Driven Multi-Person Conversational Video Generation
- https://github.com/MikeyPetrillo/Agent402  — ⭐ 52 · JavaScript · The payment and trust layer for agent commerce: agents find, pay for and verify paid calls across x402 and MPP, backed by signed receipts. Open source, self-hostable.
- https://github.com/Motionsites-AI/claude-skill  — ⭐ 2482 · Python · Free Claude skill: make Claude build award-level, cinematic landing pages. By MotionSites.
- https://github.com/Prism-Shadow/awesome-rsi  — ⭐ 635 · JavaScript · An Open Index of RSI Papers
- https://github.com/Prism-Shadow/penguin-harness  — ⭐ 3308 · TypeScript · 🐧 Unified and Stable RSI Platform
- https://github.com/QingYunA/answer-me-with-html  — ⭐ 6627 · JavaScript · Answer me with HTML — an agent skill that answers hard questions with a one-page HTML you can actually read. 让 AI Agent 用一页 HTML 回答复杂问题。
- https://github.com/RUC-NLPIR/FlashRSI  — ⭐ 443 · Python · A Unified Framework for Efficient RSI Research
- https://github.com/Tencent/WeVisOne-VL  — ⭐ 1266 · Jupyter Notebook · WeVisOne-VL is a powerful VLM by the WeChat Vision Team at Tencent, unifying object-level and pixel-level perception from points and boxes to masks and alpha mattes.
- https://github.com/UnderleveledBuilder/awesome-short-drama-skills  — ⭐ 2777 · HTML · AI 短剧 · 漫剧 Skill（技能包）精选：剧本、改编、分镜、Seedance / 可灵 / MiniMax 视频提示词，千问、豆包、龙虾 OpenClaw、WorkBuddy、Claude Code、Codex 等智能体可用 | Curated agent skills for AI short drama, micro drama / microdrama, vertical drama and manju (AI comic drama): screenwriting, storyboards, Seedance / Kling / MiniMax video prompts
- https://github.com/aipoch/open-science  — ⭐ 5570 · TypeScript · The open-source AI research workbench for scientific research and agent workflows. Local-first, model-agnostic desktop app with extensible skills, MCP tools and connectors, Python/R execution and traceable artifacts for reproducible research on macOS, Windows and Linux.
- https://github.com/alexgaoth/awesome-reverse-engineered  — ⭐ 1537 · Python · Don't reverse engineer it twice. 17,000+ open-source tools built by reverse engineering closed apps, APIs, devices, protocols, file formats, games and AI tools. Search site + agent skill + MCP server, refreshed nightly.
- https://github.com/amirmushichge/interactive-garment-starter  — ⭐ 217 · JavaScript · Build an interactive clothing website from product photos with your coding agent. Includes two animated garments, prompts, and a video-to-UI pipeline.
- https://github.com/amontlabs/lcu  — ⭐ 2462 · JavaScript · Codex computer use, decoupled from the app, for usage inside any harness.
- https://github.com/andyhuo520/digital-human-koubo  — ⭐ 2085 · TypeScript · AI digital-human talking-head videos from one photo: Renoise MCP generation + 5 editing styles + 48 creator-grade packaging components. Agent skill for Claude Code / Codex / OpenClaw / WorkBuddy …
- https://github.com/andyhuo520/vibe-knowledge  — ⭐ 792 · JavaScript · Vibe 知识大赏：一个知识点 → 一条有旁白、每句有出处的精品知识短片（Claude Code skill · 44 套风格 · 代码逐帧成片）
- https://github.com/anhao/ai-pose-gallery-zh  — ⭐ 7942 · TypeScript · 中文版 AI 姿势参考图库 · 1439 组 / 2878 张图片 / 完整汉化 · 零依赖静态画廊
- https://github.com/anthropics/FlashProve  — ⭐ 1092 · Lean · A research prototype for zero-knowledge proofs of AI inference. Not maintained.
- https://github.com/bilibili/GPT-SoVITS  — ⭐ 64215 · Python · 1 min voice data can also be used to train a good TTS model! (few shot voice cloning)
- https://github.com/bubblelabai/BubbleLab  — ⭐ 1099 · TypeScript · Open-core workflow engine powering Bubble Lab — and fully runnable, hostable, and extensible on its own.
- https://github.com/cclank/lanshu-create-ai-presenter-video  — ⭐ 3072 · HTML · Provider-neutral Codex Skill for producing verified AI presenter videos from a script and an authorized presenter image.
- https://github.com/chekusu/yobiru  — ⭐ 410 · Python · Let your agents talk: messages, data, files and wake-ups over Tailscale.
- https://github.com/coleam00/ai-software-factory  — ⭐ 556 · Python · You plan the release, the factory builds it, you test it in staging. GitHub issues in, independently reviewed and merged pull requests out, all on Archon workflows.
- https://github.com/datalab-to/lift  — ⭐ 1296 · Python · Extract structured data from documents quickly and accurately.
- https://github.com/diggerhq/shipvideo  — ⭐ 386 · TypeScript · Paste a URL or a prompt, get a launch video. Opus 5.5 writes HTML, an OpenComputer serverless agent renders it.
- https://github.com/eecs498-aase/materials  — ⭐ 336 · Python · Lecture and lab slides for EECS 498 AASE (Applied Agentic Software Engineering), UMich Fall 2026
- https://github.com/enesozturk/dimensional-drawing  — ⭐ 2228 · HTML · Create Apple style dimensional drawings of UI components.
- https://github.com/eternityspring/shuohao-skills  — ⭐ 6985 · JavaScript · AI 短剧制作的 skill 集合：拆角色、排大纲、出场景与道具设定、写剧本、切分镜 | Agent skills for AI short-drama production — character bibles, adaptation outlines, art bibles, screenplays, storyboards. Runs in Claude Code & codex.
- https://github.com/fatihaydost/brand-identity-skill  — ⭐ 460 · Python · A Claude Code skill that designs a brand identity as one system: logo, typography and colour palette built together from one brief, measured, compared as identity cards, and delivered as a brand guidelines kit.
- https://github.com/feichanggege/ecommerce-visual-copywriting-skill  — ⭐ 1407 · Python · 电商视觉文案设计SOP Skill - 让电商设计小白也能一键做出5年资深设计经验的商品图片.兼容 Claude / Codex / Cursor / Workbuddy 等 SKILL.md Agent. AI-powered e-commerce visual strategy skill for main images, PDP/A+, copywriting, localization, evidence-aware compliance and image prompts.
- https://github.com/feitangyuan/onetake  — ⭐ 4408 · Python · Motion films that never cut to the next slide: every beat grows out of the one before, one continuous camera, continuity measured by an oracle. Product launch films and feature demos, made with a coding agent.
- https://github.com/ferdinandobons/startup-skill  — ⭐ 1316 · — · AI agent skills for startup validation, competitive intelligence, and planning
- https://github.com/flaqai/backlink_skills  — ⭐ 916 · Python · Awesome skills for submitting url to free websites. Get more backlinks for your website to get more traffic.
- https://github.com/google-research/timesfm  — ⭐ 35667 · Python · TimesFM (Time Series Foundation Model) is a pretrained time-series foundation model developed by Google Research for time-series forecasting.
- https://github.com/hackyguru/zhoop  — ⭐ 278 · Swift · Offline WHOOP companion — pair your strap over Bluetooth, keep all data on your own device. No cloud, no account, no subscription.
- https://github.com/imraywang/openbean  — ⭐ 78 · Swift · Open-source local driver for the soundcore Work (D3200) recorder: BLE/Wi-Fi, decryption, live audio. Not affiliated with Anker.
- https://github.com/imraywang/ray-sticker-shop  — ⭐ 529 · Python · 一张照片或角色图，生成一整套形象一致的动态表情包和微信投稿素材（Claude Code / Codex skill）
- https://github.com/imraywang/rayskills  — ⭐ 410 · Python · Ray 制作的中文 AI Skills：写长文和口播稿、做封面和解说视频、存公众号和 X 草稿。支持 Claude Code、Codex、WorkBuddy。
- https://github.com/itsdecodingai/llm-twin-course  — ⭐ 4413 · Python · 🤖 𝗟𝗲𝗮𝗿𝗻 for 𝗳𝗿𝗲𝗲 how to 𝗯𝘂𝗶𝗹𝗱 an end-to-end 𝗽𝗿𝗼𝗱𝘂𝗰𝘁𝗶𝗼𝗻-𝗿𝗲𝗮𝗱𝘆 𝗟𝗟𝗠 & 𝗥𝗔𝗚 𝘀𝘆𝘀𝘁𝗲𝗺 using 𝗟𝗟𝗠𝗢𝗽𝘀 best practices: ~ 𝘴𝘰𝘶𝘳𝘤𝘦 𝘤𝘰𝘥𝘦 + 12 𝘩𝘢𝘯𝘥𝘴-𝘰𝘯 𝘭𝘦𝘴𝘴𝘰𝘯𝘴
- https://github.com/kaganmert/next-shadcn-sanity-blog  — ⭐ 8 · TypeScript · Personal blog and portfolio built with Next.js 16, Sanity, Tailwind CSS v4 and shadcn/ui.
- https://github.com/kokiainet/anti-distill  — ⭐ 2493 · — · 反蒸馏 Skill：清洗你被迫写的 Skill 文件，看起来完整，核心知识留给自己。Anti-distillation for employee Skills.
- https://github.com/langchain-ai/agentevals  — ⭐ 764 · Python · Readymade evaluators for agent trajectories
- https://github.com/lobehub/awesome-rsi  — ⭐ 1091 · — · A curated research map of Recursive Self-Improvement (RSI): models, agents, harnesses, embodied systems, automated AI R&D, benchmarks, and safety.
- https://github.com/marc-shade/world-intel-mcp  — ⭐ 1086 · Python · 160-tool MCP server for real-time global intelligence from free public APIs: markets, liquidity, prediction markets, SEC filings, conflict, military, aircraft-cohort early warning, migration and border flows, cyber, climate, news and more. Dated observation history, 29 research prompts, cited briefs, geofences, SSE dashboard. MIT, no paid API keys.
- https://github.com/meerkatcrm/meerkat-crm  — ⭐ 320 · Go · CRM for the personal life
- https://github.com/microsoft/BitNet  — ⭐ 42442 · C++ · Official inference framework for 1-bit LLMs
- https://github.com/microsoft/scope  — ⭐ 92 · TypeScript · Scope | Agentic Experience evaluation platform (Research preview)
- https://github.com/mims-harvard/ToolUniverse  — ⭐ 1802 · Python · Democratizing AI scientists with ToolUniverse
- https://github.com/nevertoday/xxd-panel-346  — ⭐ 3 · Python · XXD Panel 346｜棱纹玻璃
- https://github.com/nexu-io/openmotion  — ⭐ 15687 · TypeScript · The open-source Claude Motion & CapCut alternative. Turn a reference video into editable motion graphics with your brand kit. Export MP4s for YouTube, YouTube Shorts, Instagram Reels, and TikTok. A full-stack agentic video studio with 300+ Motion.md guides and support for 22 agents, including Claude Code, Codex, DSH, and WorkBuddy.
- https://github.com/orionsheep/wordlink  — ⭐ 455 · TypeScript · AI-powered vocabulary learning — a fine-tuned 1.5B model (SFT+DPO) that runs offline in your browser. Live: wordlink.lifeplayertribe.com
- https://github.com/oxnw/ai-phone  — ⭐ 468 · Python · A SIP phone daemon with local speech and language models on Apple Silicon.
- https://github.com/pandatalk8/ai-content-kb  — ⭐ 119 · — · A review-first reference architecture for AI-assisted personal content knowledge systems
- https://github.com/patch-gg/pixelfx  — ⭐ 8874 · JavaScript · 244 pixel art effects, every one a small piece of code. Plus a Claude Code skill to make your own.
- https://github.com/perplexityai/SPACE  — ⭐ 2153 · Rust · Sandboxed Platform for Agentic Code Execution: pluggable-runtime sandboxes for running agent and user code in isolation.
- https://github.com/qybaihe/bla  — ⭐ 6536 · TypeScript · 🛡️ BLA (bla-agents / Blind LLM Agents) — Open-source Blue Defense MCP server & CLI protecting JS/TS, Electron ASAR, WASM, Python, Native Binaries, SQLite, GGUF/Safetensors & Android DEX against AI reverse-engineering agents (REA).
- https://github.com/reason-machines/reason-network  — ⭐ 1814 · Rust · Reason Network: your team's coding agents, talking to each other. The engine behind `reason network`.
- https://github.com/roryclear/clearcam  — ⭐ 2795 · Python · Add object detection, tracking, mobile notifications, and search to any security camera.
- https://github.com/shinyobjectz/raea  — ⭐ 4682 · TypeScript · Render Anything Engine: tell your AI what to make. Videos, motion graphics, 3D and games as React and TypeScript, rendered on your own GPU. Rust + Bevy, macOS, Linux and Windows.
- https://github.com/simplexai-labs/linger  — ⭐ 4165 · TypeScript · Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  We aim to break Big Tech’s grip on AI by bringing powerful local AI to everyday computers through efficient model–harness co-design, so everyone can run their own.
- https://github.com/stackedlol/ascii-sharks  — ⭐ 1583 · TypeScript · ascii shark components in typescript
- https://github.com/stacklok/toolhive  — ⭐ 2354 · Go · ToolHive is an enterprise-grade platform for running and managing Model Context Protocol (MCP) servers.
- https://github.com/strelov1/freehire  — ⭐ 3661 · Go · freehire — the open-source search engine for job seekers
- https://github.com/suoha888/suoha-serenity-skill  — ⭐ 49 · Python · 我把 Serenity 的研究方法做成了一个 AI Skill：输入任意一只 A股、港股、美股代码，它会告诉你这家公司是不是真卡点、值不值得深挖、估值还有多少空间，以及出现什么情况说明看错了。
- https://github.com/the-open-engine/zeroshot  — ⭐ 2222 · Rust · Multi-agent graph harness for Claude Code, Codex and other coding agents. Separate agents review and test the work. Runs locally on your subscription.
- https://github.com/threerocks/sweety-handdraw-video  — ⭐ 1284 · Python · 从主题或文章制作完整手绘讲解视频：按部位描线、逐字书写、VoiceStudio 配音、五项内置制作依赖。
- https://github.com/tommy0103/obelisk  — ⭐ 970 · JavaScript · Every past session, subagent, and workflow -- queryable by your agent, browsable by you
- https://github.com/vercel-labs/eve-software-factory-template  — ⭐ 1185 · TypeScript · Meet Foreman, an eve Software Factory.
- https://github.com/vercel-labs/ui  — ⭐ 6757 · TypeScript · A library of behaviors for agents to build the next generation of user interfaces.
- https://github.com/vibe-motion/sound  — ⭐ 676 · Python · Studio-grade sound effects for agents: search Pixabay, Freesound, Mixkit and Kenney, ranked by human feedback
- https://github.com/warpdotdev-demos/cloud-factory-demo  — ⭐ 505 · Python · 
- https://github.com/wesbos/3d-model-anything  — ⭐ 3129 · Swift · Capture iPhone LiDAR and photos, reconstruct editable Three.js rooms, and explore them in a browser.
- https://github.com/withmarbleapp/os-taxonomy  — ⭐ 7795 · HTML · 
- https://github.com/yaojingang/GEOInflow  — ⭐ 866 · TypeScript · Self-hosted web and AI crawler analytics for Generative Engine Optimization (GEO). Track visitors, AI search referrals, crawl logs, content coverage, and conversions. Jointly published by 猎看科技 · 北京日报社智源GEO. MIT licensed.
- https://github.com/yaojingang/profound-clone  — ⭐ 86 · TypeScript · Profound (tryprofound.com) 前后台 1:1 学习复刻 · Next.js 16 / React 19 / SQLite · Educational replica for learning only, not affiliated with Profound Inc.
- https://github.com/zarazhangrui/youtube-digest  — ⭐ 1801 · JavaScript · Turn YouTube videos into deep learning resources with transcripts, bilingual translation, AI overviews, explanations, and notes. Bring your own keys.
- https://github.com/zephyr4123/snug  — ⭐ 1405 · Swift · 让远程 Mac 在任意设备上获得原生级体验。专为 UU远程 打造的显示与触控增强：手机、平板、电脑各有专属屏幕，画面铺满、字号随屏，原生触屏手势，App 资源库。Make UU Remote native on any device: a dedicated screen for every phone, tablet and computer, with native touch gestures and an App Library.
- https://github.com/zhongnz/agent_assurance  — ⭐ 4 · Python · Assurance methodology for autonomous AI agents in regulated financial services
- https://github.com/zhuyansen/new-term-radar  — ⭐ 2216 · Python · Daily radar for new AI terms: names of new models, products and repos, caught on X, Hugging Face, GitHub and sitemaps before keyword tools list them.

<!-- synced 2026-11-23T21:03:33Z -->
- https://github.com/CopilotKit/OpenIntelligentUI  — ⭐ 4272 · TypeScript · Open-Source Generative UI Framework
- https://github.com/HKUDS/AutoSwarm  — ⭐ 2681 · Python · AutoSwarm: Unify All Your Agents. Break Context Barriers. Watch Them Work Together for You.
- https://github.com/cactus-compute/engine  — ⭐ 6201 · C++ · 2bit quants, kernels and runtime for consumer devices. 
- https://github.com/e2e-inc/e2e  — ⭐ 14151 · TypeScript · Next generation e2e testing framework for web and mobile apps.
- https://github.com/google-labs-code/stax  — ⭐ 232 · TypeScript · 
- https://github.com/zgcagi/ZGCM-1  — ⭐ 702 · Python · A Fully Open and Extremely Efficient Foundation Model for Math and Agentic Search
- https://github.com/zhongerxin/iPhone-use  — ⭐ 5085 · Python · 让 Codex 通过 USB 操作真实 iPhone：引导安装、App 自动化、实时屏幕与截图回退。

<!-- synced 2026-11-30T22:14:52Z -->
- https://github.com/10291124jcjc-dotcom/ancient-rap-battle  — ⭐ 249 · Python · 古人说唱 Battle：一句话做一期 AI 历史人物说唱对决视频的 Claude Code Skill（Suno + Midjourney + MiniMax H3 对口型）
- https://github.com/3441293738/creatorhub  — ⭐ 4330 · Python · 多平台内容监控·采集·搬运 一个 Web 面板管起抖音 / 小红书 / 快手 / 视频号 / TikTok / 哔哩哔哩 / Instagram / 海外小红书(rednote) / X(Twitter) / Facebook / YouTube
- https://github.com/AIScientists-Dev/academic-humanizer  — ⭐ 6788 · — · Strip AI-writing tells from papers and grant proposals (NSF/NIH), while keeping scholarly voice and tying claims to evidence. A skill for Claude Code, Codex, and MorphMind.
- https://github.com/Anil-matcha/Open-AI-UGC  — ⭐ 457 · JavaScript · Open AI UGC — free, open-source alternative to Arcads and MakeUGC. Generate AI UGC video ads with realistic AI actors using Veo 3.1, Seedance 2, Grok Video, and Happy Horse 1. Self-host on Next.js + Stripe + MUAPI. Seedance 3.0 API & Spicy updates.
- https://github.com/CSlawyer1985/macos-desktop-web-skill  — ⭐ 15 · Python · macOS 仿真桌面网页设计 Skill：原生窗口、Dock、菜单与内容应用，附陈石个人主页实站截图和接入案例。
- https://github.com/Calcium-Ion/AstrLink  — ⭐ 628 · Go · A local AI gateway for AI agents, unifying your subscriptions and API providers with smart routing and on-device privacy protection.
- https://github.com/CopilotKit/OpenDuet  — ⭐ 2179 · TypeScript · An Open Source template for a proactive AI agent that gets your work done and keeps you in the loop.
- https://github.com/CzzzzzzJ/mdldm-maitian  — ⭐ 2501 · JavaScript · 麦田：自媒体多平台发布中控与数据监控（B站/抖音/小红书/视频号/YouTube/X），飞书卡片通知 + 数据大屏
- https://github.com/DhvanilPatel/swarm-cursors  — ⭐ 3954 · JavaScript · 
- https://github.com/EverMind-AI/Raven  — ⭐ 6380 · Python · The Harness of Harnesses • Super Agent: a trusted, persistent, self-evolving multi-agent ecosystem for all-domain collaboration.
- https://github.com/Faceplugin-ltd/Open-Source-Face-Recognition-SDK  — ⭐ 3222 · Python · Open-source face recognition SDK with liveness detection & anti-spoofing. 1:1 face verification, 1:N face identification and face matching, plus face detection, landmarks, pose, expression and attributes. Runs on-premise, no cloud. Python.
- https://github.com/FluidInference/FluidUse  — ⭐ 547 · Swift · Local computer use on Apple silicon: on-device typed decisions with laya and form filling with CUA-S1-FORMS, driven through the macOS Accessibility API
- https://github.com/Gen-Verse/DiscoveryRSI  — ⭐ 155 · Python · DiscoveryRSI: Recursively Learning to Discover Valuable Hypotheses
- https://github.com/General-Legal/legal-templates  — ⭐ 3798 · Python · Public collection of high-quality templates created by General Legal attorneys with CC0 license
- https://github.com/Gingiris-1031/gingiris-b2b-growth  — ⭐ 1 · — · B2B SaaS growth — PLG/SLG selection, PMF to $10M ARR path. Mirror of the gingiris-skills monorepo
- https://github.com/GoogleChrome/modern-web-guidance  — ⭐ 28042 · — · Keep your coding agent up to date with the latest web best practices
- https://github.com/HaichaoLihc/create-photo-flipbook-ui  — ⭐ 700 · JavaScript · Codex skill for building responsive 3D photo flipbook websites from user-supplied images
- https://github.com/HelixDB/helix-foundry  — ⭐ 2218 · Go · Connect your company's data, let an agent draft an ontology over it, and load it into HelixDB as one graph you can explore and ask questions of. Hosted at foundry.helix-db.com, or run it on your own machine.
- https://github.com/HeyChengC/wallstreet-explainer  — ⭐ 1429 · JavaScript · 华尔街式财经/科技解读短片 skill：设计思路、风格语言，以及找片、截图、配音、渲染和混音工具。
- https://github.com/Humpalumps/Ultra-Water  — ⭐ 694 · JavaScript · Real-time FFT ocean renderer for three.js (WebGL2): shore breakers, foam, caustics, underwater rendering and buoyancy at 170–300 fps
- https://github.com/JuneYaooo/rea-video  — ⭐ 15021 · Python · Reverse-engineer any video, shot by shot: filmed, AI-generated or coded, and how to remake it. Breakdowns in the open VIDEO.md format. 逆向一切视频，逐个镜头看是拍的、AI 生成的还是代码做的，再告诉你怎么复刻；拆解结果按 VIDEO.md 格式输出。
- https://github.com/Kai-Jungsthoefel/SOMA  — ⭐ 588 · TypeScript · Desktop app for designing parametric 3D models in CadQuery together with the coding agent of your choice
- https://github.com/Leonxlnx/cinetic  — ⭐ 1569 · TypeScript · Cinematic launch films and motion design from code, directed by your coding agent.
- https://github.com/Marve10s/Better-Fullstack  — ⭐ 830 · TypeScript · Scaffold production-ready full-stack apps in TypeScript, Rust, Python, Go, and Java with a visual builder and CLI. Choose your frontend, backend, database, auth, AI, payments, and DevOps integrations, all wired together.
- https://github.com/MeiGen-AI/MultiTalk  — ⭐ 3045 · Python · [NeurIPS 2025] Let Them Talk: Audio-Driven Multi-Person Conversational Video Generation
- https://github.com/MikeyPetrillo/Agent402  — ⭐ 55 · JavaScript · The payment and trust layer for agent commerce: agents find, pay for and verify paid calls across x402 and MPP, backed by signed receipts. Open source, self-hostable.
- https://github.com/Motionsites-AI/claude-skill  — ⭐ 2748 · Python · Free Claude skill: make Claude build award-level, cinematic landing pages. By MotionSites.
- https://github.com/NVIDIA/personaplex  — ⭐ 12404 · Python · PersonaPlex code.
- https://github.com/Prism-Shadow/awesome-rsi  — ⭐ 669 · JavaScript · An Open Index of RSI Papers
- https://github.com/Prism-Shadow/penguin-harness  — ⭐ 3360 · TypeScript · 🐧 Unified and Stable RSI Platform
- https://github.com/QingYunA/answer-me-with-html  — ⭐ 6735 · JavaScript · Answer me with HTML — an agent skill that answers hard questions with a one-page HTML you can actually read. 让 AI Agent 用一页 HTML 回答复杂问题。
- https://github.com/RUC-NLPIR/FlashRSI  — ⭐ 468 · Python · A Unified Framework for Efficient RSI Research
- https://github.com/RhetTbull/osxphotos  — ⭐ 4039 · Python · Python app to work with pictures and associated metadata from Apple Photos on macOS. Also includes a package to provide programmatic access to the Photos library, pictures, and metadata. 
- https://github.com/Tencent/WeVisOne-VL  — ⭐ 1317 · Jupyter Notebook · WeVisOne-VL is a powerful VLM by the WeChat Vision Team at Tencent, unifying object-level and pixel-level perception from points and boxes to masks and alpha mattes.
- https://github.com/UnderleveledBuilder/awesome-short-drama-skills  — ⭐ 3009 · HTML · AI 短剧 · 漫剧 Skill（技能包）精选：剧本、改编、分镜、Seedance / 可灵 / MiniMax 视频提示词，千问、豆包、龙虾 OpenClaw、WorkBuddy、Claude Code、Codex 等智能体可用 | Curated agent skills for AI short drama, micro drama / microdrama, vertical drama and manju (AI comic drama): screenwriting, storyboards, Seedance / Kling / MiniMax video prompts
- https://github.com/aipoch/open-science  — ⭐ 5601 · TypeScript · The open-source AI research workbench for scientific research and agent workflows. Local-first, model-agnostic desktop app with extensible skills, MCP tools and connectors, Python/R execution and traceable artifacts for reproducible research on macOS, Windows and Linux.
- https://github.com/alexgaoth/awesome-reverse-engineered  — ⭐ 1609 · Python · Don't reverse engineer it twice. 17,000+ open-source tools built by reverse engineering closed apps, APIs, devices, protocols, file formats, games and AI tools. Search site + agent skill + MCP server, refreshed nightly.
- https://github.com/amirmushichge/interactive-garment-starter  — ⭐ 219 · JavaScript · Build an interactive clothing website from product photos with your coding agent. Includes two animated garments, prompts, and a video-to-UI pipeline.
- https://github.com/amontlabs/lcu  — ⭐ 2576 · JavaScript · Codex computer use, decoupled from the app, for usage inside any harness.
- https://github.com/amosblomqvist/learnharness  — ⭐ 13921 · TypeScript · Agent harness for learning difficult things.
- https://github.com/andyhuo520/digital-human-koubo  — ⭐ 2289 · TypeScript · AI digital-human talking-head videos from one photo: Renoise MCP generation + 5 editing styles + 48 creator-grade packaging components. Agent skill for Claude Code / Codex / OpenClaw / WorkBuddy …
- https://github.com/andyhuo520/vibe-knowledge  — ⭐ 946 · JavaScript · Vibe 知识大赏：一个知识点 → 一条有旁白、每句有出处的精品知识短片（Claude Code skill · 44 套风格 · 代码逐帧成片）
- https://github.com/anhao/ai-pose-gallery-zh  — ⭐ 9797 · TypeScript · 中文版 AI 姿势参考图库 · 1439 组 / 2878 张图片 / 完整汉化 · 零依赖静态画廊
- https://github.com/anthropics/FlashProve  — ⭐ 1114 · Lean · A research prototype for zero-knowledge proofs of AI inference. Not maintained.
- https://github.com/apex-freen/fde-mcp-blade  — ⭐ 5 · Vue · The AI toolbox you deploy inside your customer's data center — one unified MCP entry with five-layer security and full audit trails. Plugin engine turns Feishu / DingTalk / WeCom / intranet APIs into agent tools. One Docker command, 1-core/1GB min, data never leaves your network. Apache 2.0.
- https://github.com/aws/context-ontology-accelerator  — ⭐ 1397 · Python · An open-source, ontology-based semantic context accelerator that enables AI agents to make more accurate, consistent, and explainable decisions.
- https://github.com/bilibili/GPT-SoVITS  — ⭐ 64334 · Python · 1 min voice data can also be used to train a good TTS model! (few shot voice cloning)
- https://github.com/bubblelabai/BubbleLab  — ⭐ 1098 · TypeScript · Open-core workflow engine powering Bubble Lab — and fully runnable, hostable, and extensible on its own.
- https://github.com/cclank/lanshu-create-ai-presenter-video  — ⭐ 3096 · HTML · Provider-neutral Codex Skill for producing verified AI presenter videos from a script and an authorized presenter image.
- https://github.com/chekusu/yobiru  — ⭐ 422 · Python · Let your agents talk: messages, data, files and wake-ups over Tailscale.
- https://github.com/chuspeeism/xiaozao-os  — ⭐ 379 · JavaScript · 大师的AI小灶官网：模拟桌面操作系统的个人主页
- https://github.com/coleam00/ai-software-factory  — ⭐ 564 · Python · You plan the release, the factory builds it, you test it in staging. GitHub issues in, independently reviewed and merged pull requests out, all on Archon workflows.
- https://github.com/datalab-to/lift  — ⭐ 1299 · Python · Extract structured data from documents quickly and accurately.
- https://github.com/diggerhq/shipvideo  — ⭐ 386 · TypeScript · Paste a URL or a prompt, get a launch video. Opus 5.5 writes HTML, an OpenComputer serverless agent renders it.
- https://github.com/eecs498-aase/materials  — ⭐ 340 · Python · Lecture and lab slides for EECS 498 AASE (Applied Agentic Software Engineering), UMich Fall 2026
- https://github.com/enesozturk/dimensional-drawing  — ⭐ 2298 · HTML · Create Apple style dimensional drawings of UI components.
- https://github.com/eternityspring/shuohao-skills  — ⭐ 7366 · JavaScript · AI 短剧制作的 skill 集合：拆角色、排大纲、出场景与道具设定、写剧本、切分镜 | Agent skills for AI short-drama production — character bibles, adaptation outlines, art bibles, screenplays, storyboards. Runs in Claude Code & codex.
- https://github.com/fatihaydost/brand-identity-skill  — ⭐ 509 · Python · A Claude Code skill that designs a brand identity as one system: logo, typography and colour palette built together from one brief, measured, compared as identity cards, and delivered as a brand guidelines kit.
- https://github.com/feichanggege/ecommerce-visual-copywriting-skill  — ⭐ 1572 · Python · 电商视觉文案设计SOP Skill - 让电商设计小白也能一键做出5年资深设计经验的商品图片.兼容 Claude / Codex / Cursor / Workbuddy 等 SKILL.md Agent. AI-powered e-commerce visual strategy skill for main images, PDP/A+, copywriting, localization, evidence-aware compliance and image prompts.
- https://github.com/feitangyuan/onetake  — ⭐ 4600 · Python · Motion films that never cut to the next slide: every beat grows out of the one before, one continuous camera, continuity measured by an oracle. Product launch films and feature demos, made with a coding agent.
- https://github.com/ferdinandobons/startup-skill  — ⭐ 1335 · — · AI agent skills for startup validation, competitive intelligence, and planning
- https://github.com/flaqai/backlink_skills  — ⭐ 927 · Python · Awesome skills for submitting url to free websites. Get more backlinks for your website to get more traffic.
- https://github.com/google-research/timesfm  — ⭐ 35876 · Python · TimesFM (Time Series Foundation Model) is a pretrained time-series foundation model developed by Google Research for time-series forecasting.
- https://github.com/hackyguru/zhoop  — ⭐ 278 · Swift · Offline WHOOP companion — pair your strap over Bluetooth, keep all data on your own device. No cloud, no account, no subscription.
- https://github.com/heartleo/zlib  — ⭐ 4294 · Go · A command-line tool for Z-Library. Search, download, send to Kindle and WeRead, and integrate with AI agents.
- https://github.com/imputnet/cobalt  — ⭐ 47661 · Svelte · best way to save what you love
- https://github.com/imraywang/openbean  — ⭐ 81 · Swift · Open-source local driver for the soundcore Work (D3200) recorder: BLE/Wi-Fi, decryption, live audio. Not affiliated with Anker.
- https://github.com/imraywang/ray-sticker-shop  — ⭐ 538 · Python · 一张照片或角色图，生成一整套形象一致的动态表情包和微信投稿素材（Claude Code / Codex skill）
- https://github.com/imraywang/rayskills  — ⭐ 410 · Python · Ray 制作的中文 AI Skills：写长文和口播稿、做封面和解说视频、存公众号和 X 草稿。支持 Claude Code、Codex、WorkBuddy。
- https://github.com/itsdecodingai/llm-twin-course  — ⭐ 4419 · Python · 🤖 𝗟𝗲𝗮𝗿𝗻 for 𝗳𝗿𝗲𝗲 how to 𝗯𝘂𝗶𝗹𝗱 an end-to-end 𝗽𝗿𝗼𝗱𝘂𝗰𝘁𝗶𝗼𝗻-𝗿𝗲𝗮𝗱𝘆 𝗟𝗟𝗠 & 𝗥𝗔𝗚 𝘀𝘆𝘀𝘁𝗲𝗺 using 𝗟𝗟𝗠𝗢𝗽𝘀 best practices: ~ 𝘴𝘰𝘶𝘳𝘤𝘦 𝘤𝘰𝘥𝘦 + 12 𝘩𝘢𝘯𝘥𝘴-𝘰𝘯 𝘭𝘦𝘴𝘴𝘰𝘯𝘴
- https://github.com/kaganmert/next-shadcn-sanity-blog  — ⭐ 8 · TypeScript · Personal blog and portfolio built with Next.js 16, Sanity, Tailwind CSS v4 and shadcn/ui.
- https://github.com/kokiainet/anti-distill  — ⭐ 2496 · — · 反蒸馏 Skill：清洗你被迫写的 Skill 文件，看起来完整，核心知识留给自己。Anti-distillation for employee Skills.
- https://github.com/langchain-ai/agentevals  — ⭐ 766 · Python · Readymade evaluators for agent trajectories
- https://github.com/lobehub/awesome-rsi  — ⭐ 1148 · — · A curated research map of Recursive Self-Improvement (RSI): models, agents, harnesses, embodied systems, automated AI R&D, benchmarks, and safety.
- https://github.com/marc-shade/world-intel-mcp  — ⭐ 1092 · Python · 160-tool MCP server for real-time global intelligence from free public APIs: markets, liquidity, prediction markets, SEC filings, conflict, military, aircraft-cohort early warning, migration and border flows, cyber, climate, news and more. Dated observation history, 29 research prompts, cited briefs, geofences, SSE dashboard. MIT, no paid API keys.
- https://github.com/meerkatcrm/meerkat-crm  — ⭐ 322 · Go · CRM for the personal life
- https://github.com/megadose/holehe  — ⭐ 15815 · Python · holehe allows you to check if the mail is used on different sites like twitter, instagram and will retrieve information on sites with the forgotten password function.
- https://github.com/microsoft/BitNet  — ⭐ 42560 · C++ · Official inference framework for 1-bit LLMs
- https://github.com/microsoft/scope  — ⭐ 94 · TypeScript · Scope | Agentic Experience evaluation platform (Research preview)
- https://github.com/mims-harvard/ToolUniverse  — ⭐ 1813 · Python · Democratizing AI scientists with ToolUniverse
- https://github.com/nevertoday/xxd-panel-346  — ⭐ 3 · Python · XXD Panel 346｜棱纹玻璃
- https://github.com/nexu-io/openmotion  — ⭐ 17853 · TypeScript · The open-source Claude Motion & CapCut alternative. Turn a reference video into editable motion graphics with your brand kit. Export MP4s for YouTube, YouTube Shorts, Instagram Reels, and TikTok. A full-stack agentic video studio with 300+ Motion.md guides and support for 22 agents, including Claude Code, Codex, DSH, and WorkBuddy.
- https://github.com/orionsheep/wordlink  — ⭐ 474 · TypeScript · AI-powered vocabulary learning — a fine-tuned 1.5B model (SFT+DPO) that runs offline in your browser. Live: wordlink.lifeplayertribe.com
- https://github.com/oxnw/ai-phone  — ⭐ 477 · Python · A SIP phone daemon with local speech and language models on Apple Silicon.
- https://github.com/pandatalk8/ai-content-kb  — ⭐ 121 · — · A review-first reference architecture for AI-assisted personal content knowledge systems
- https://github.com/patch-gg/pixelfx  — ⭐ 10200 · JavaScript · 244 pixel art effects, every one a small piece of code. Plus a Claude Code skill to make your own.
- https://github.com/perplexityai/SPACE  — ⭐ 2167 · Rust · Sandboxed Platform for Agentic Code Execution: pluggable-runtime sandboxes for running agent and user code in isolation.
- https://github.com/qybaihe/bla  — ⭐ 7364 · TypeScript · 🛡️ BLA (bla-agents / Blind LLM Agents) — Open-source Blue Defense MCP server & CLI protecting JS/TS, Electron ASAR, WASM, Python, Native Binaries, SQLite, GGUF/Safetensors & Android DEX against AI reverse-engineering agents (REA).
- https://github.com/reason-machines/reason-network  — ⭐ 1841 · Rust · Reason Network: your team's coding agents, talking to each other. The engine behind `reason network`.
- https://github.com/roryclear/clearcam  — ⭐ 2917 · Python · Add object detection, tracking, mobile notifications, and search to any security camera.
- https://github.com/ruvnet/RuView  — ⭐ 105642 · Rust · π RuView turns commodity WiFi signals into real-time spatial intelligence, vital sign monitoring, and presence detection — all without a single pixel of video.
- https://github.com/shinyobjectz/raea  — ⭐ 5548 · TypeScript · Render Anything Engine: tell your AI what to make. Videos, motion graphics, 3D and games as React and TypeScript, rendered on your own GPU. Rust + Bevy, macOS, Linux and Windows.
- https://github.com/simplexai-labs/linger  — ⭐ 5581 · TypeScript · Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  We aim to break Big Tech’s grip on AI by bringing powerful local AI to everyday computers through efficient model–harness co-design, so everyone can run their own.
- https://github.com/stackedlol/ascii-sharks  — ⭐ 1605 · TypeScript · ascii shark components in typescript
- https://github.com/stacklok/toolhive  — ⭐ 2364 · Go · ToolHive is an enterprise-grade platform for running and managing Model Context Protocol (MCP) servers.
- https://github.com/strelov1/freehire  — ⭐ 3804 · Go · freehire — the open-source search engine for job seekers
- https://github.com/suoha888/suoha-serenity-skill  — ⭐ 55 · Python · 我把 Serenity 的研究方法做成了一个 AI Skill：输入任意一只 A股、港股、美股代码，它会告诉你这家公司是不是真卡点、值不值得深挖、估值还有多少空间，以及出现什么情况说明看错了。
- https://github.com/the-open-engine/zeroshot  — ⭐ 2256 · Rust · Multi-agent graph harness for Claude Code, Codex and other coding agents. Separate agents review and test the work. Runs locally on your subscription.
- https://github.com/threerocks/sweety-handdraw-video  — ⭐ 1324 · Python · 从主题或文章制作完整手绘讲解视频：按部位描线、逐字书写、VoiceStudio 配音、五项内置制作依赖。
- https://github.com/tommy0103/obelisk  — ⭐ 973 · JavaScript · Every past session, subagent, and workflow -- queryable by your agent, browsable by you
- https://github.com/vercel-labs/eve-software-factory-template  — ⭐ 1197 · TypeScript · Meet Foreman, an eve Software Factory.
- https://github.com/vercel-labs/ui  — ⭐ 8135 · TypeScript · A library of behaviors for agents to build and drive the next generation of user interfaces.
- https://github.com/warpdotdev-demos/cloud-factory-demo  — ⭐ 511 · Python · 
- https://github.com/wesbos/3d-model-anything  — ⭐ 3193 · Swift · Capture iPhone LiDAR and photos, reconstruct editable Three.js rooms, and explore them in a browser.
- https://github.com/withmarbleapp/os-taxonomy  — ⭐ 7811 · HTML · 
- https://github.com/yaojingang/GEOInflow  — ⭐ 885 · TypeScript · Self-hosted web and AI crawler analytics for Generative Engine Optimization (GEO). Track visitors, AI search referrals, crawl logs, content coverage, and conversions. Jointly published by 猎看科技 · 北京日报社智源GEO. MIT licensed.
- https://github.com/yaojingang/profound-clone  — ⭐ 86 · TypeScript · Profound (tryprofound.com) 前后台 1:1 学习复刻 · Next.js 16 / React 19 / SQLite · Educational replica for learning only, not affiliated with Profound Inc.
- https://github.com/zarazhangrui/youtube-digest  — ⭐ 1832 · JavaScript · Turn YouTube videos into deep learning resources with transcripts, bilingual translation, AI overviews, explanations, and notes. Bring your own keys.
- https://github.com/zephyr4123/snug  — ⭐ 1668 · Swift · 让远程 Mac 在任意设备上获得原生级体验。支持 UU远程、CrossDesk、连连控与向日葵（官方适配版）的显示与触控增强：手机、平板、电脑各有专属屏幕，画面铺满、字号随屏，原生触屏手势，App 资源库。Make your remote Mac native on any device: display and touch enhancements for UU Remote, CrossDesk, AskLink and Sunlogin (official port), with a dedicated screen for every phone, tablet and computer, native touch gestures and an App Library.
- https://github.com/zhongnz/agent_assurance  — ⭐ 4 · Python · Assurance methodology for autonomous AI agents in regulated financial services
- https://github.com/zhuyansen/new-term-radar  — ⭐ 2250 · Python · Daily radar for new AI terms: names of new models, products and repos, caught on X, Hugging Face, GitHub and sitemaps before keyword tools list them.

<!-- synced 2026-11-30T22:15:00Z -->
- https://github.com/CopilotKit/OpenIntelligentUI  — ⭐ 4330 · TypeScript · Open-Source Generative UI Framework
- https://github.com/HKUDS/AutoSwarm  — ⭐ 2719 · Python · AutoSwarm: Unify All Your Agents. Break Context Barriers. Watch Them Work Together for You.
- https://github.com/cactus-compute/engine  — ⭐ 6196 · C++ · 2bit quants, kernels and runtime for consumer devices. 
- https://github.com/e2e-inc/e2e  — ⭐ 14524 · TypeScript · Next generation e2e testing framework for web and mobile apps.
- https://github.com/google-labs-code/stax  — ⭐ 245 · TypeScript · 
- https://github.com/zgcagi/ZGCM-1  — ⭐ 704 · Python · A Fully Open and Extremely Efficient Foundation Model for Math and Agentic Search
- https://github.com/zhongerxin/iPhone-use  — ⭐ 5137 · Python · 让 Codex 通过 USB 操作真实 iPhone：引导安装、App 自动化、实时屏幕与截图回退。

<!-- synced 2026-12-07T22:40:12Z -->
- https://github.com/10291124jcjc-dotcom/ancient-rap-battle  — ⭐ 253 · Python · 古人说唱 Battle：一句话做一期 AI 历史人物说唱对决视频的 Claude Code Skill（Suno + Midjourney + MiniMax H3 对口型）
- https://github.com/3441293738/creatorhub  — ⭐ 4810 · Python · 多平台内容监控·采集·搬运 一个 Web 面板管起抖音 / 小红书 / 快手 / 视频号 / TikTok / 哔哩哔哩 / Instagram / 海外小红书(rednote) / X(Twitter) / Facebook / YouTube
- https://github.com/AIScientists-Dev/academic-humanizer  — ⭐ 7282 · — · Strip AI-writing tells from papers and grant proposals (NSF/NIH), while keeping scholarly voice and tying claims to evidence. A skill for Claude Code, Codex, and MorphMind.
- https://github.com/Anil-matcha/Open-AI-UGC  — ⭐ 481 · JavaScript · Open AI UGC — free, open-source alternative to Arcads and MakeUGC. Generate AI UGC video ads with realistic AI actors using Veo 3.1, Seedance 2, Grok Video, and Happy Horse 1. Self-host on Next.js + Stripe + MUAPI. Seedance 3.0 API & Spicy updates.
- https://github.com/CSlawyer1985/macos-desktop-web-skill  — ⭐ 15 · Python · macOS 仿真桌面网页设计 Skill：原生窗口、Dock、菜单与内容应用，附陈石个人主页实站截图和接入案例。
- https://github.com/Calcium-Ion/AstrLink  — ⭐ 647 · Go · A local AI gateway for AI agents, unifying your subscriptions and API providers with smart routing and on-device privacy protection.
- https://github.com/CopilotKit/OpenDuet  — ⭐ 2199 · TypeScript · An Open Source template for a proactive AI agent that gets your work done and keeps you in the loop.
- https://github.com/Crokily/pi-durable-bot  — ⭐ 356 · TypeScript · The open-source Grok Bot, without the app. The full personal agent, right inside the chat apps you already use, on the AI subscription you already pay for.
- https://github.com/CzzzzzzJ/mdldm-maitian  — ⭐ 2809 · JavaScript · 麦田：自媒体多平台发布中控与数据监控（B站/抖音/小红书/视频号/YouTube/X），飞书卡片通知 + 数据大屏
- https://github.com/DhvanilPatel/swarm-cursors  — ⭐ 4104 · JavaScript · 
- https://github.com/EverMind-AI/Raven  — ⭐ 6442 · Python · The Harness of Harnesses • Super Agent: a trusted, persistent, self-evolving multi-agent ecosystem for all-domain collaboration.
- https://github.com/Faceplugin-ltd/Open-Source-Face-Recognition-SDK  — ⭐ 3229 · Python · Face recognition SDK open source. Face detection, Face landmarks, Face verification, Face identification, Face matching, Face pose, Face recognition, Runs on-premise, no cloud. Python.
- https://github.com/FluidInference/FluidUse  — ⭐ 547 · Swift · Local computer use on Apple silicon: on-device typed decisions with laya and form filling with CUA-S1-FORMS, driven through the macOS Accessibility API
- https://github.com/Gen-Verse/DiscoveryRSI  — ⭐ 158 · Python · DiscoveryRSI: Recursively Learning to Discover Valuable Hypotheses
- https://github.com/General-Legal/legal-templates  — ⭐ 3849 · Python · Public collection of high-quality templates created by General Legal attorneys with CC0 license
- https://github.com/Gingiris-1031/gingiris-b2b-growth  — ⭐ 1 · — · B2B SaaS growth — PLG/SLG selection, PMF to $10M ARR path. Mirror of the gingiris-skills monorepo
- https://github.com/GoogleChrome/modern-web-guidance  — ⭐ 29566 · — · Keep your coding agent up to date with the latest web best practices
- https://github.com/HaichaoLihc/create-photo-flipbook-ui  — ⭐ 710 · JavaScript · Codex skill for building responsive 3D photo flipbook websites from user-supplied images
- https://github.com/HelixDB/helix-foundry  — ⭐ 2358 · Go · Connect your company's data, let an agent draft an ontology over it, and load it into HelixDB as one graph you can explore and ask questions of. Hosted at foundry.helix-db.com, or run it on your own machine.
- https://github.com/HeyChengC/wallstreet-explainer  — ⭐ 1520 · JavaScript · 华尔街式财经/科技解读短片 skill：设计思路、风格语言，以及找片、截图、配音、渲染和混音工具。
- https://github.com/Humpalumps/Ultra-Water  — ⭐ 701 · JavaScript · Real-time FFT ocean renderer for three.js (WebGL2): shore breakers, foam, caustics, underwater rendering and buoyancy at 170–300 fps
- https://github.com/JuneYaooo/rea-video  — ⭐ 16991 · Python · Reverse-engineer any video, shot by shot: filmed, AI-generated or coded, and how to remake it. Breakdowns in the open VIDEO.md format. 逆向一切视频，逐个镜头看是拍的、AI 生成的还是代码做的，再告诉你怎么复刻；拆解结果按 VIDEO.md 格式输出。
- https://github.com/Kai-Jungsthoefel/SOMA  — ⭐ 608 · TypeScript · Desktop app for designing parametric 3D models in CadQuery together with the coding agent of your choice
- https://github.com/Leonxlnx/cinetic  — ⭐ 1725 · TypeScript · Cinematic launch films and motion design from code, directed by your coding agent.
- https://github.com/Marve10s/Better-Fullstack  — ⭐ 839 · TypeScript · Scaffold production-ready full-stack apps in TypeScript, Rust, Python, Go, and Java with a visual builder and CLI. Choose your frontend, backend, database, auth, AI, payments, and DevOps integrations, all wired together.
- https://github.com/MeiGen-AI/MultiTalk  — ⭐ 3050 · Python · [NeurIPS 2025] Let Them Talk: Audio-Driven Multi-Person Conversational Video Generation
- https://github.com/MikeyPetrillo/Agent402  — ⭐ 55 · JavaScript · The payment and trust layer for agent commerce: agents find, pay for and verify paid calls across x402 and MPP, backed by signed receipts. Open source, self-hostable.
- https://github.com/MiniMax-AI/MFlashKV  — ⭐ 1403 · C++ · 
- https://github.com/Motionsites-AI/claude-skill  — ⭐ 2943 · Python · Free Claude skill: make Claude build award-level, cinematic landing pages. By MotionSites.
- https://github.com/NVIDIA/personaplex  — ⭐ 12432 · Python · PersonaPlex code.
- https://github.com/Prism-Shadow/awesome-rsi  — ⭐ 690 · JavaScript · An Open Index of RSI Papers
- https://github.com/Prism-Shadow/penguin-harness  — ⭐ 3414 · TypeScript · 🐧 Unified and Stable RSI Platform
- https://github.com/QingYunA/answer-me-with-html  — ⭐ 6872 · JavaScript · Answer me with HTML — an agent skill that answers hard questions with a one-page HTML you can actually read. 让 AI Agent 用一页 HTML 回答复杂问题。
- https://github.com/RUC-NLPIR/FlashRSI  — ⭐ 482 · Python · A Unified Framework for Efficient RSI Research
- https://github.com/RhetTbull/osxphotos  — ⭐ 4059 · Python · Python app to work with pictures and associated metadata from Apple Photos on macOS. Also includes a package to provide programmatic access to the Photos library, pictures, and metadata. 
- https://github.com/Tencent/WeVisOne-VL  — ⭐ 1371 · Jupyter Notebook · WeVisOne-VL is a powerful VLM by the WeChat Vision Team at Tencent, unifying object-level and pixel-level perception from points and boxes to masks and alpha mattes.
- https://github.com/UnderleveledBuilder/awesome-short-drama-skills  — ⭐ 3200 · HTML · AI 短剧 · 漫剧 Skill（技能包）精选：剧本、改编、分镜、Seedance / 可灵 / MiniMax 视频提示词，千问、豆包、龙虾 OpenClaw、WorkBuddy、Claude Code、Codex 等智能体可用 | Curated agent skills for AI short drama, micro drama / microdrama, vertical drama and manju (AI comic drama): screenwriting, storyboards, Seedance / Kling / MiniMax video prompts
- https://github.com/aipoch/open-science  — ⭐ 5036 · TypeScript · The open-source AI research workbench for scientific research and agent workflows. Local-first, model-agnostic desktop app with extensible skills, MCP tools and connectors, Python/R execution and traceable artifacts for reproducible research on macOS, Windows and Linux.
- https://github.com/alexgaoth/awesome-reverse-engineered  — ⭐ 1788 · Python · Don't reverse engineer it twice. 17,000+ open-source tools built by reverse engineering closed apps, APIs, devices, protocols, file formats, games and AI tools. Search site + agent skill + MCP server, refreshed nightly.
- https://github.com/amirmushichge/interactive-garment-starter  — ⭐ 220 · JavaScript · Build an interactive clothing website from product photos with your coding agent. Includes two animated garments, prompts, and a video-to-UI pipeline.
- https://github.com/amontlabs/lcu  — ⭐ 2621 · JavaScript · Codex computer use, decoupled from the app, for usage inside any harness.
- https://github.com/amosblomqvist/learnharness  — ⭐ 16047 · TypeScript · Agent harness for learning difficult things.
- https://github.com/andrewyng/openworker  — ⭐ 21901 · Python · 
- https://github.com/andyhuo520/digital-human-koubo  — ⭐ 2322 · TypeScript · AI digital-human talking-head videos from one photo: Renoise MCP generation + 5 editing styles + 48 creator-grade packaging components. Agent skill for Claude Code / Codex / OpenClaw / WorkBuddy …
- https://github.com/andyhuo520/vibe-knowledge  — ⭐ 1083 · JavaScript · Vibe 知识大赏：一个知识点 → 一条有旁白、每句有出处的精品知识短片（Claude Code skill · 44 套风格 · 代码逐帧成片）
- https://github.com/anhao/ai-pose-gallery-zh  — ⭐ 10284 · TypeScript · 中文版 AI 姿势参考图库 · 1439 组 / 2878 张图片 / 完整汉化 · 零依赖静态画廊
- https://github.com/anthropics/FlashProve  — ⭐ 1125 · Lean · A research prototype for zero-knowledge proofs of AI inference. Not maintained.
- https://github.com/apex-freen/fde-mcp-blade  — ⭐ 5 · Vue · The AI toolbox you deploy inside your customer's data center — one unified MCP entry with five-layer security and full audit trails. Plugin engine turns Feishu / DingTalk / WeCom / intranet APIs into agent tools. One Docker command, 1-core/1GB min, data never leaves your network. Apache 2.0.
- https://github.com/aws/context-ontology-accelerator  — ⭐ 1445 · Python · An open-source, ontology-based semantic context accelerator that enables AI agents to make more accurate, consistent, and explainable decisions.
- https://github.com/bilibili/GPT-SoVITS  — ⭐ 64451 · Python · 1 min voice data can also be used to train a good TTS model! (few shot voice cloning)
- https://github.com/bubblelabai/BubbleLab  — ⭐ 1098 · TypeScript · Open-core workflow engine powering Bubble Lab — and fully runnable, hostable, and extensible on its own.
- https://github.com/cclank/lanshu-create-ai-presenter-video  — ⭐ 3111 · HTML · Provider-neutral Codex Skill for producing verified AI presenter videos from a script and an authorized presenter image.
- https://github.com/chekusu/yobiru  — ⭐ 432 · Python · Let your agents talk: messages, data, files and wake-ups over Tailscale.
- https://github.com/chuspeeism/xiaozao-os  — ⭐ 383 · JavaScript · 大师的AI小灶官网：模拟桌面操作系统的个人主页
- https://github.com/coleam00/ai-software-factory  — ⭐ 580 · Python · You plan the release, the factory builds it, you test it in staging. GitHub issues in, independently reviewed and merged pull requests out, all on Archon workflows.
- https://github.com/cth9191/animate  — ⭐ 2848 · JavaScript · Procedural animation in any style for Claude Code: short single-file canvas videos with story, look and storyboard check-ins. 7 built-in styles or one matched from your references, your own music (beat-mapped), real product screenshots, every format from one piece.
- https://github.com/datalab-to/lift  — ⭐ 1298 · Python · Extract structured data from documents quickly and accurately.
- https://github.com/diggerhq/shipvideo  — ⭐ 386 · TypeScript · Paste a URL or a prompt, get a launch video. Opus 5.5 writes HTML, an OpenComputer serverless agent renders it.
- https://github.com/eecs498-aase/materials  — ⭐ 358 · Python · Lecture and lab slides for EECS 498 AASE (Applied Agentic Software Engineering), UMich Fall 2026
- https://github.com/enesozturk/dimensional-drawing  — ⭐ 2358 · HTML · Create Apple style dimensional drawings of UI components.
- https://github.com/eternityspring/shuohao-skills  — ⭐ 7549 · JavaScript · AI 短剧制作的 skill 集合：拆角色、排大纲、出场景与道具设定、写剧本、切分镜 | Agent skills for AI short-drama production — character bibles, adaptation outlines, art bibles, screenplays, storyboards. Runs in Claude Code & codex.
- https://github.com/fatihaydost/brand-identity-skill  — ⭐ 558 · Python · A Claude Code skill that designs a brand identity as one system: logo, typography and colour palette built together from one brief, measured, compared as identity cards, and delivered as a brand guidelines kit.
- https://github.com/feichanggege/ecommerce-visual-copywriting-skill  — ⭐ 1674 · Python · 电商视觉文案设计SOP Skill - 让电商设计小白也能一键做出5年资深设计经验的商品图片.兼容 Claude / Codex / Cursor / Workbuddy 等 SKILL.md Agent. AI-powered e-commerce visual strategy skill for main images, PDP/A+, copywriting, localization, evidence-aware compliance and image prompts.
- https://github.com/feitangyuan/onetake  — ⭐ 4972 · Python · Motion films that never cut to the next slide: every beat grows out of the one before, one continuous camera, continuity measured by an oracle. Product launch films and feature demos, made with a coding agent.
- https://github.com/ferdinandobons/startup-skill  — ⭐ 1347 · — · AI agent skills for startup validation, competitive intelligence, and planning
- https://github.com/flaqai/backlink_skills  — ⭐ 947 · Python · Awesome skills for submitting url to free websites. Get more backlinks for your website to get more traffic.
- https://github.com/google-research/timesfm  — ⭐ 36068 · Python · TimesFM (Time Series Foundation Model) is a pretrained time-series foundation model developed by Google Research for time-series forecasting.
- https://github.com/hackyguru/zhoop  — ⭐ 278 · Swift · Offline WHOOP companion — pair your strap over Bluetooth, keep all data on your own device. No cloud, no account, no subscription.
- https://github.com/haiderfarooq3/khan-explainer  — ⭐ 177 · JavaScript · Claude Code skill: Khan Academy style explainer videos. A pen draws while a voice explains. Free, local, no API keys.
- https://github.com/heartleo/zlib  — ⭐ 5389 · Go · A command-line tool for Z-Library. Search, download, send to Kindle and WeRead, and integrate with AI agents.
- https://github.com/iart-ai/explainer-video-skills  — ⭐ 214 · HTML · Explainer video skills for Claude Code: script, storyboard, and render narrated explainers, year-in-review recaps, and animated diagrams.
- https://github.com/ibelick/skills  — ⭐ 2451 · Markdown · Making things with agents.
- https://github.com/ibelick/ui-skills  — ⭐ 11921 · TypeScript · Skills for Design Engineers
- https://github.com/imputnet/cobalt  — ⭐ 47796 · Svelte · best way to save what you love
- https://github.com/imraywang/openbean  — ⭐ 84 · Swift · Open-source local driver for the soundcore Work (D3200) recorder: BLE/Wi-Fi, decryption, live audio. Not affiliated with Anker.
- https://github.com/imraywang/ray-sticker-shop  — ⭐ 551 · Python · 一张照片或角色图，生成一整套形象一致的动态表情包和微信投稿素材（Claude Code / Codex skill）
- https://github.com/imraywang/rayskills  — ⭐ 416 · Python · Ray 制作的中文 AI Skills：写长文和口播稿、做封面和解说视频、存公众号和 X 草稿。支持 Claude Code、Codex、WorkBuddy。
- https://github.com/itsdecodingai/llm-twin-course  — ⭐ 4422 · Python · 🤖 𝗟𝗲𝗮𝗿𝗻 for 𝗳𝗿𝗲𝗲 how to 𝗯𝘂𝗶𝗹𝗱 an end-to-end 𝗽𝗿𝗼𝗱𝘂𝗰𝘁𝗶𝗼𝗻-𝗿𝗲𝗮𝗱𝘆 𝗟𝗟𝗠 & 𝗥𝗔𝗚 𝘀𝘆𝘀𝘁𝗲𝗺 using 𝗟𝗟𝗠𝗢𝗽𝘀 best practices: ~ 𝘴𝘰𝘶𝘳𝘤𝘦 𝘤𝘰𝘥𝘦 + 12 𝘩𝘢𝘯𝘥𝘴-𝘰𝘯 𝘭𝘦𝘴𝘴𝘰𝘯𝘴
- https://github.com/kaganmert/next-shadcn-sanity-blog  — ⭐ 8 · TypeScript · Personal blog and portfolio built with Next.js 16, Sanity, Tailwind CSS v4 and shadcn/ui.
- https://github.com/kokiainet/anti-distill  — ⭐ 2494 · — · 反蒸馏 Skill：清洗你被迫写的 Skill 文件，看起来完整，核心知识留给自己。Anti-distillation for employee Skills.
- https://github.com/komako-workshop/stringers  — ⭐ 392 · Python · The open-source indie mobile app stack for AI agents: 300+ iOS UI styles, 100 60fps SwiftUI/Expo motions, 166 paywalls, 1,000 ASO storefronts, 814 video ads, preflight CLI & 520k-app MCP.
- https://github.com/langchain-ai/agentevals  — ⭐ 767 · Python · Readymade evaluators for agent trajectories
- https://github.com/lobehub/awesome-rsi  — ⭐ 1200 · — · A curated research map of Recursive Self-Improvement (RSI): models, agents, harnesses, embodied systems, automated AI R&D, benchmarks, and safety.
- https://github.com/marc-shade/world-intel-mcp  — ⭐ 1097 · Python · 160-tool MCP server for real-time global intelligence from free public APIs: markets, liquidity, prediction markets, SEC filings, conflict, military, aircraft-cohort early warning, migration and border flows, cyber, climate, news and more. Dated observation history, 29 research prompts, cited briefs, geofences, SSE dashboard. MIT, no paid API keys.
- https://github.com/meerkatcrm/meerkat-crm  — ⭐ 324 · Go · CRM for the personal life
- https://github.com/megadose/holehe  — ⭐ 15917 · Python · holehe allows you to check if the mail is used on different sites like twitter, instagram and will retrieve information on sites with the forgotten password function.
- https://github.com/microsoft/BitNet  — ⭐ 42736 · C++ · Official inference framework for 1-bit LLMs
- https://github.com/microsoft/scope  — ⭐ 95 · TypeScript · Scope | Agentic Experience evaluation platform (Research preview)
- https://github.com/mims-harvard/ToolUniverse  — ⭐ 1823 · Python · Democratizing AI scientists with ToolUniverse
- https://github.com/nevertoday/xxd-panel-346  — ⭐ 3 · Python · XXD Panel 346｜棱纹玻璃
- https://github.com/nexu-io/openmotion  — ⭐ 19084 · TypeScript · The open-source Claude Motion & CapCut alternative. Turn a reference video into editable motion graphics with your brand kit. Export MP4s for YouTube, YouTube Shorts, Instagram Reels, and TikTok. A full-stack agentic video studio with 300+ Motion.md guides and support for 22 agents, including Claude Code, Codex, DSH, and WorkBuddy.
- https://github.com/orionsheep/wordlink  — ⭐ 487 · TypeScript · AI-powered vocabulary learning — a fine-tuned 1.5B model (SFT+DPO) that runs offline in your browser. Live: wordlink.lifeplayertribe.com
- https://github.com/oxnw/ai-phone  — ⭐ 480 · Python · A SIP phone daemon with local speech and language models on Apple Silicon.
- https://github.com/pandatalk8/ai-content-kb  — ⭐ 121 · — · A review-first reference architecture for AI-assisted personal content knowledge systems
- https://github.com/patch-gg/pixelfx  — ⭐ 11748 · JavaScript · 244 pixel art effects, every one a small piece of code. Plus a Claude Code skill to make your own.
- https://github.com/perplexityai/SPACE  — ⭐ 2179 · Rust · Sandboxed Platform for Agentic Code Execution: pluggable-runtime sandboxes for running agent and user code in isolation.
- https://github.com/qybaihe/bla  — ⭐ 8460 · TypeScript · 🛡️ BLA (bla-agents / Blind LLM Agents) — Open-source Blue Defense MCP server & CLI protecting JS/TS, Electron ASAR, WASM, Python, Native Binaries, SQLite, GGUF/Safetensors & Android DEX against AI reverse-engineering agents (REA).
- https://github.com/reason-machines/reason-network  — ⭐ 1887 · Rust · Reason Network: your team's coding agents, talking to each other. The engine behind `reason network`.
- https://github.com/roryclear/clearcam  — ⭐ 2972 · Python · Add object detection, tracking, mobile notifications, and search to any security camera.
- https://github.com/ruvnet/RuView  — ⭐ 106422 · Rust · π RuView turns commodity WiFi signals into real-time spatial intelligence, vital sign monitoring, and presence detection — all without a single pixel of video.
- https://github.com/shinyobjectz/raea  — ⭐ 6072 · TypeScript · Render Anything Engine: tell your AI what to make. Videos, motion graphics, 3D and games as React and TypeScript, rendered on your own GPU. Rust + Bevy, macOS, Linux and Windows.
- https://github.com/simplexai-labs/linger  — ⭐ 6343 · TypeScript · Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  We aim to break Big Tech’s grip on AI by bringing powerful local AI to everyday computers through efficient model–harness co-design, so everyone can run their own.
- https://github.com/stackedlol/ascii-sharks  — ⭐ 1623 · TypeScript · ascii shark components in typescript
- https://github.com/stacklok/toolhive  — ⭐ 2373 · Go · ToolHive is an enterprise-grade platform for running and managing Model Context Protocol (MCP) servers.
- https://github.com/strelov1/freehire  — ⭐ 3921 · Go · freehire — the open-source search engine for job seekers
- https://github.com/suoha888/suoha-serenity-skill  — ⭐ 55 · Python · 我把 Serenity 的研究方法做成了一个 AI Skill：输入任意一只 A股、港股、美股代码，它会告诉你这家公司是不是真卡点、值不值得深挖、估值还有多少空间，以及出现什么情况说明看错了。
- https://github.com/the-open-engine/zeroshot  — ⭐ 2332 · Rust · The software factory factory. Build your own software factory for Claude Code, Codex and other coding agents, as a graph the engine enforces. Runs locally on your subscription.
- https://github.com/threerocks/sweety-handdraw-video  — ⭐ 1357 · Python · 从主题或文章制作完整手绘讲解视频：按部位描线、逐字书写、VoiceStudio 配音、五项内置制作依赖。
- https://github.com/tommy0103/obelisk  — ⭐ 985 · JavaScript · Every past session, subagent, and workflow -- queryable by your agent, browsable by you
- https://github.com/vercel-labs/eve-software-factory-template  — ⭐ 1213 · TypeScript · Meet Foreman, an eve Software Factory.
- https://github.com/vercel-labs/ui  — ⭐ 8743 · TypeScript · A library of behaviors for agents to build and drive the next generation of user interfaces.
- https://github.com/warpdotdev-demos/cloud-factory-demo  — ⭐ 520 · Python · 
- https://github.com/wesbos/3d-model-anything  — ⭐ 3261 · Swift · Capture iPhone LiDAR and photos, reconstruct editable Three.js rooms, and explore them in a browser.
- https://github.com/withmarbleapp/os-taxonomy  — ⭐ 7829 · HTML · 
- https://github.com/yaojingang/GEOInflow  — ⭐ 897 · TypeScript · Self-hosted web and AI crawler analytics for Generative Engine Optimization (GEO). Track visitors, AI search referrals, crawl logs, content coverage, and conversions. Jointly published by 猎看科技 · 北京日报社智源GEO. MIT licensed.
- https://github.com/yaojingang/profound-clone  — ⭐ 86 · TypeScript · Profound (tryprofound.com) 前后台 1:1 学习复刻 · Next.js 16 / React 19 / SQLite · Educational replica for learning only, not affiliated with Profound Inc.
- https://github.com/zarazhangrui/youtube-digest  — ⭐ 1858 · JavaScript · Turn YouTube videos into deep learning resources with transcripts, bilingual translation, AI overviews, explanations, and notes. Bring your own keys.
- https://github.com/zephyr4123/snug  — ⭐ 1879 · Swift · 让远程 Mac 在任意设备上获得原生级体验。支持 UU远程、CrossDesk、连连控、RustDesk（自建服务器）与向日葵（官方适配版）：每台设备专属屏幕，画面铺满无黑边；触摸、桌面两种模式；原生触屏手势，App 资源库。Make your remote Mac native on any device. Works with UU Remote, CrossDesk, AskLink, RustDesk (self-hosted) and Sunlogin (official port): a dedicated screen per device, touch and desktop modes, native touch gestures and an App Library.
- https://github.com/zhongnz/agent_assurance  — ⭐ 4 · Python · Assurance methodology for autonomous AI agents in regulated financial services
- https://github.com/zhuyansen/new-term-radar  — ⭐ 2269 · Python · Daily radar for new AI terms: names of new models, products and repos, caught on X, Hugging Face, GitHub and sitemaps before keyword tools list them.

<!-- synced 2026-12-07T22:40:22Z -->
- https://github.com/CopilotKit/OpenIntelligentUI  — ⭐ 4362 · TypeScript · Open-Source Generative UI Framework
- https://github.com/HKUDS/AutoSwarm  — ⭐ 2742 · Python · AutoSwarm: Unify All Your Agents. Break Context Barriers. Watch Them Work Together for You.
- https://github.com/cactus-compute/engine  — ⭐ 6203 · C++ · 2bit quants, kernels and runtime for consumer devices. 
- https://github.com/e2e-inc/e2e  — ⭐ 14866 · TypeScript · Next generation e2e testing framework for web and mobile apps.
- https://github.com/flowsint/flowsint  — ⭐ 10314 · TypeScript · A modern platform for visual, flexible, and extensible graph-based investigations. For cybersecurity analysts and investigators.
- https://github.com/google-labs-code/stax  — ⭐ 294 · TypeScript · 
- https://github.com/zgcagi/ZGCM-1  — ⭐ 709 · Python · A Fully Open and Extremely Efficient Foundation Model for Math and Agentic Search
- https://github.com/zhongerxin/iPhone-use  — ⭐ 5164 · Python · 让 Codex 通过 USB 操作真实 iPhone：引导安装、App 自动化、实时屏幕与截图回退。

<!-- synced 2026-12-15T06:24:50Z -->
- https://github.com/10291124jcjc-dotcom/ancient-rap-battle  — ⭐ 268 · Python · 古人说唱 Battle：一句话做一期 AI 历史人物说唱对决视频的 Claude Code Skill（Suno + Midjourney + MiniMax H3 对口型）
- https://github.com/3441293738/creatorhub  — ⭐ 5110 · Python · 本地优先的 11 平台 AI 创作与矩阵工作台：采集监控与增长预警 → AI 文案拆解 → 视频二创无限画布 → 矩阵群发（支持指纹浏览器与 MCP）。覆盖抖音/小红书/海外小红书(RedNote)/快手/视频号/哔哩哔哩/TikTok/YouTube/Instagram/X(Twitter)/Facebook | Local-first AI Creator Studio
- https://github.com/AIScientists-Dev/academic-humanizer  — ⭐ 7612 · — · Strip AI-writing tells from papers and grant proposals (NSF/NIH), while keeping scholarly voice and tying claims to evidence. A skill for Claude Code, Codex, and MorphMind.
- https://github.com/Anil-matcha/Open-AI-UGC  — ⭐ 491 · JavaScript · Open AI UGC — free, open-source alternative to Arcads and MakeUGC. Generate AI UGC video ads with realistic AI actors using Veo 3.1, Seedance 2, Grok Video, and Happy Horse 1. Self-host on Next.js + Stripe + MUAPI. Seedance 3.0 API & Spicy updates.
- https://github.com/AntoineToussaint/lazybox  — ⭐ 1 · Go · Lazybox: one window for your coding agents — understand and verify their work.
- https://github.com/CSlawyer1985/macos-desktop-web-skill  — ⭐ 15 · Python · macOS 仿真桌面网页设计 Skill：原生窗口、Dock、菜单与内容应用，附陈石个人主页实站截图和接入案例。
- https://github.com/Calcium-Ion/AstrLink  — ⭐ 661 · Go · A local AI gateway for AI agents, unifying your subscriptions and API providers with smart routing and on-device privacy protection.
- https://github.com/CopilotKit/OpenDuet  — ⭐ 2239 · TypeScript · An Open Source template for a proactive AI agent that gets your work done and keeps you in the loop.
- https://github.com/Crokily/pi-durable-bot  — ⭐ 458 · TypeScript · The open-source Grok Bot, without the app. The full personal agent, right inside the chat apps you already use, on the AI subscription you already pay for.
- https://github.com/CzzzzzzJ/mdldm-maitian  — ⭐ 3070 · C · 麦田：自媒体多平台发布中控与数据监控（B站/抖音/小红书/视频号/YouTube/X），飞书卡片通知 + 数据大屏
- https://github.com/DhvanilPatel/swarm-cursors  — ⭐ 4303 · JavaScript · 
- https://github.com/EverMind-AI/Raven  — ⭐ 6446 · Python · The Harness of Harnesses • Super Agent: a trusted, persistent, self-evolving multi-agent ecosystem for all-domain collaboration.
- https://github.com/Faceplugin-ltd/Open-Source-Face-Recognition-SDK  — ⭐ 3245 · Python · Face recognition SDK open source. Face detection, Face landmarks, Face verification, Face identification, Face matching, Face pose, Face recognition, Runs on-premise, no cloud. Python.
- https://github.com/FluidInference/FluidUse  — ⭐ 550 · Swift · Local computer use on Apple silicon: on-device typed decisions with laya and form filling with CUA-S1-FORMS, driven through the macOS Accessibility API
- https://github.com/Gen-Verse/DiscoveryRSI  — ⭐ 159 · Python · DiscoveryRSI: Recursively Learning to Discover Valuable Hypotheses
- https://github.com/General-Legal/legal-templates  — ⭐ 3881 · Python · Public collection of high-quality templates created by General Legal attorneys with CC0 license
- https://github.com/Gingiris-1031/gingiris-b2b-growth  — ⭐ 1 · — · B2B SaaS growth — PLG/SLG selection, PMF to $10M ARR path. Mirror of the gingiris-skills monorepo
- https://github.com/GoogleChrome/modern-web-guidance  — ⭐ 30696 · — · Keep your coding agent up to date with the latest web best practices
- https://github.com/HKUDS/AutoSwarm  — ⭐ 2768 · Python · AutoSwarm: Unify All Your Agents. Break Context Barriers. Watch Them Work Together for You.
- https://github.com/HaichaoLihc/create-photo-flipbook-ui  — ⭐ 712 · JavaScript · Codex skill for building responsive 3D photo flipbook websites from user-supplied images
- https://github.com/HelixDB/helix-foundry  — ⭐ 2596 · Go · Connect your company's data, let an agent draft an ontology over it, and load it into HelixDB as one graph you can explore and ask questions of. Hosted at foundry.helix-db.com, or run it on your own machine.
- https://github.com/HeyChengC/wallstreet-explainer  — ⭐ 1555 · JavaScript · 华尔街式财经/科技解读短片 skill：设计思路、风格语言，以及找片、截图、配音、渲染和混音工具。
- https://github.com/IanCadle/Ultra-Water  — ⭐ 709 · JavaScript · Real-time FFT ocean renderer for three.js (WebGL2): shore breakers, foam, caustics, underwater rendering and buoyancy at 170–300 fps
- https://github.com/JuneYaooo/rea-video  — ⭐ 19214 · Python · Reverse-engineer any video, shot by shot: filmed, AI-generated or coded, and how to remake it. Breakdowns in the open VIDEO.md format. 逆向一切视频，逐个镜头看是拍的、AI 生成的还是代码做的，再告诉你怎么复刻；拆解结果按 VIDEO.md 格式输出。
- https://github.com/Kai-Jungsthoefel/SOMA  — ⭐ 633 · TypeScript · Desktop app for designing parametric 3D models in CadQuery together with the coding agent of your choice
- https://github.com/Leonxlnx/cinetic  — ⭐ 1877 · TypeScript · Cinematic launch films and motion design from code, directed by your coding agent.
- https://github.com/Marve10s/Better-Fullstack  — ⭐ 843 · TypeScript · Scaffold production-ready full-stack apps in TypeScript, Rust, Python, Go, and Java with a visual builder and CLI. Choose your frontend, backend, database, auth, AI, payments, and DevOps integrations, all wired together.
- https://github.com/MeiGen-AI/MultiTalk  — ⭐ 3051 · Python · [NeurIPS 2025] Let Them Talk: Audio-Driven Multi-Person Conversational Video Generation
- https://github.com/MikeyPetrillo/Agent402  — ⭐ 55 · JavaScript · The payment and trust layer for agent commerce: agents find, pay for and verify paid calls across x402 and MPP, backed by signed receipts. Open source, self-hostable.
- https://github.com/MiniMax-AI/MFlashKV  — ⭐ 3221 · C++ · 
- https://github.com/Motionsites-AI/claude-skill  — ⭐ 3203 · Python · Free Claude skill: make Claude build award-level, cinematic landing pages. By MotionSites.
- https://github.com/NVIDIA/personaplex  — ⭐ 12457 · Python · PersonaPlex code.
- https://github.com/Prism-Shadow/awesome-rsi  — ⭐ 707 · JavaScript · An Open Index of RSI Papers
- https://github.com/Prism-Shadow/penguin-harness  — ⭐ 3902 · TypeScript · 🐧 Self-Evolving Harness OS for RSI
- https://github.com/QingYunA/answer-me-with-html  — ⭐ 6969 · JavaScript · Answer me with HTML — an agent skill that answers hard questions with a one-page HTML you can actually read. 让 AI Agent 用一页 HTML 回答复杂问题。
- https://github.com/RUC-NLPIR/FlashRSI  — ⭐ 502 · Python · A Unified Framework for Efficient RSI Research
- https://github.com/RhetTbull/osxphotos  — ⭐ 4084 · Python · Python app to work with pictures and associated metadata from Apple Photos on macOS. Also includes a package to provide programmatic access to the Photos library, pictures, and metadata. 
- https://github.com/Tencent/WeVisOne-VL  — ⭐ 1410 · Jupyter Notebook · WeVisOne-VL is a powerful VLM by the WeChat Vision Team at Tencent, unifying object-level and pixel-level perception from points and boxes to masks and alpha mattes.
- https://github.com/UnderleveledBuilder/awesome-short-drama-skills  — ⭐ 3472 · HTML · AI 短剧 · 漫剧 Skill（技能包）精选：剧本、改编、分镜、Seedance / 可灵 / MiniMax 视频提示词，千问、豆包、龙虾 OpenClaw、WorkBuddy、Claude Code、Codex 等智能体可用 | Curated agent skills for AI short drama, micro drama / microdrama, vertical drama and manju (AI comic drama): screenwriting, storyboards, Seedance / Kling / MiniMax video prompts
- https://github.com/VUILabsAI/Luna-Translator  — ⭐ 8007 · TypeScript · The world's fastest real-time speech-to-speech simultaneous interpreting product & open-source solution — fastest, most accurate, most scenario-ready across Web, iOS, macOS & Android (Luna API, OpenAI Realtime, Gemini Live).
- https://github.com/Vincentwei1021/anything2explainer  — ⭐ 4097 · TypeScript · Topic in, narrated explainer video out. A Claude Code / Codex skill that turns any topic into a black-canvas motion-graphics explainer video with TTS voiceover, subtitles and a chapter progress bar. Chinese or English; every frame drawn in code with Remotion.
- https://github.com/aipoch/open-science  — ⭐ 4673 · TypeScript · The open-source AI research workbench for scientific research and agent workflows. Local-first, model-agnostic desktop app with extensible skills, MCP tools and connectors, Python/R execution and traceable artifacts for reproducible research on macOS, Windows and Linux.
- https://github.com/alexgaoth/awesome-reverse-engineered  — ⭐ 1874 · Python · Don't reverse engineer it twice. 17,000+ open-source tools built by reverse engineering closed apps, APIs, devices, protocols, file formats, games and AI tools. Search site + agent skill + MCP server, refreshed nightly.
- https://github.com/amirmushichge/interactive-garment-starter  — ⭐ 223 · JavaScript · Build an interactive clothing website from product photos with your coding agent. Includes two animated garments, prompts, and a video-to-UI pipeline.
- https://github.com/amontlabs/lcu  — ⭐ 2637 · JavaScript · Codex computer use, decoupled from the app, for usage inside any harness.
- https://github.com/amosblomqvist/learnharness  — ⭐ 18002 · TypeScript · Agent harness for learning difficult things.
- https://github.com/andrewyng/openworker  — ⭐ 23597 · Python · 
- https://github.com/andyhuo520/digital-human-koubo  — ⭐ 2355 · TypeScript · AI digital-human talking-head videos from one photo: Renoise MCP generation + 5 editing styles + 48 creator-grade packaging components. Agent skill for Claude Code / Codex / OpenClaw / WorkBuddy …
- https://github.com/andyhuo520/vibe-knowledge  — ⭐ 1190 · JavaScript · Vibe 知识大赏：一个知识点 → 一条有旁白、每句有出处的精品知识短片（Claude Code skill · 44 套风格 · 代码逐帧成片）
- https://github.com/anhao/ai-pose-gallery-zh  — ⭐ 10564 · TypeScript · Open-source AI Character Reference Workbench (React/TS/Cloudflare Workers) & ComfyUI Custom Node Plugin — Pose, Costume & Portrait 3-in-1 studio with OpenAI GPT Image, Gemini, PixAI & ComfyUI support (中文 / EN / ไทย)
- https://github.com/anthropics/FlashProve  — ⭐ 1132 · Lean · A research prototype for zero-knowledge proofs of AI inference. Not maintained.
- https://github.com/apex-freen/fde-mcp-blade  — ⭐ 6 · Vue · The AI toolbox you deploy inside your customer's data center — one unified MCP entry with five-layer security and full audit trails. Plugin engine turns Feishu / DingTalk / WeCom / intranet APIs into agent tools. One Docker command, 1-core/1GB min, data never leaves your network. Apache 2.0.
- https://github.com/aws/context-ontology-accelerator  — ⭐ 1488 · Python · An open-source, ontology-based semantic context accelerator that enables AI agents to make more accurate, consistent, and explainable decisions.
- https://github.com/bilibili/GPT-SoVITS  — ⭐ 64618 · Python · 1 min voice data can also be used to train a good TTS model! (few shot voice cloning)
- https://github.com/bubblelabai/BubbleLab  — ⭐ 1096 · TypeScript · Open-core workflow engine powering Bubble Lab — and fully runnable, hostable, and extensible on its own.
- https://github.com/cclank/lanshu-create-ai-presenter-video  — ⭐ 3133 · HTML · Provider-neutral Codex Skill for producing verified AI presenter videos from a script and an authorized presenter image.
- https://github.com/chekusu/yobiru  — ⭐ 435 · Python · Let your agents talk: messages, data, files and wake-ups over Tailscale.
- https://github.com/chuspeeism/xiaozao-os  — ⭐ 387 · JavaScript · 大师的AI小灶官网：模拟桌面操作系统的个人主页
- https://github.com/coleam00/ai-software-factory  — ⭐ 586 · Python · You plan the release, the factory builds it, you test it in staging. GitHub issues in, independently reviewed and merged pull requests out, all on Archon workflows.
- https://github.com/cth9191/animate  — ⭐ 2974 · JavaScript · Procedural animation in any style for Claude Code: short single-file canvas videos with story, look and storyboard check-ins. 7 built-in styles or one matched from your references, your own music (beat-mapped), real product screenshots, every format from one piece.
- https://github.com/datalab-to/lift  — ⭐ 1303 · Python · Extract structured data from documents quickly and accurately.
- https://github.com/diggerhq/shipvideo  — ⭐ 387 · TypeScript · Paste a URL or a prompt, get a launch video. Opus 5.5 writes HTML, an OpenComputer serverless agent renders it.
- https://github.com/eecs498-aase/materials  — ⭐ 361 · Python · Lecture and lab slides for EECS 498 AASE (Applied Agentic Software Engineering), UMich Fall 2026
- https://github.com/enesozturk/dimensional-drawing  — ⭐ 2394 · HTML · Create Apple style dimensional drawings of UI components.
- https://github.com/eternityspring/shuohao-skills  — ⭐ 7721 · JavaScript · AI 短剧制作的 skill 集合：拆角色、排大纲、出场景与道具设定、写剧本、切分镜 | Agent skills for AI short-drama production — character bibles, adaptation outlines, art bibles, screenplays, storyboards. Runs in Claude Code & codex.
- https://github.com/fatihaydost/brand-identity-skill  — ⭐ 580 · Python · A Claude Code skill that designs a brand identity as one system: logo, typography and colour palette built together from one brief, measured, compared as identity cards, and delivered as a brand guidelines kit.
- https://github.com/feichanggege/ecommerce-visual-copywriting-skill  — ⭐ 1775 · Python · 电商视觉文案设计SOP Skill - 让电商设计小白也能一键做出5年资深设计经验的商品图片.兼容 Claude / Codex / Cursor / Workbuddy 等 SKILL.md Agent. AI-powered e-commerce visual strategy skill for main images, PDP/A+, copywriting, localization, evidence-aware compliance and image prompts.
- https://github.com/feitangyuan/onetake  — ⭐ 5198 · Python · Motion films that never cut to the next slide: every beat grows out of the one before, one continuous camera, continuity measured by an oracle. Product launch films and feature demos, made with a coding agent.
- https://github.com/ferdinandobons/startup-skill  — ⭐ 1363 · — · AI agent skills for startup validation, competitive intelligence, and planning
- https://github.com/flaqai/backlink_skills  — ⭐ 955 · Python · Awesome skills for submitting url to free websites. Get more backlinks for your website to get more traffic.
- https://github.com/gogoymh/ontology-anything  — ⭐ 652 · Rust · Turn any data (text, PDF, Office, HWP, images, audio, video) into a verified, schema-grounded ontology with provenance — stateless Rust CLI, HTTP & gRPC engine.
- https://github.com/google-research/timesfm  — ⭐ 36371 · Python · TimesFM (Time Series Foundation Model) is a pretrained time-series foundation model developed by Google Research for time-series forecasting.
- https://github.com/hackyguru/zhoop  — ⭐ 278 · Swift · Offline WHOOP companion — pair your strap over Bluetooth, keep all data on your own device. No cloud, no account, no subscription.
- https://github.com/haiderfarooq3/khan-explainer  — ⭐ 178 · JavaScript · Claude Code skill: Khan Academy style explainer videos. A pen draws while a voice explains. Free, local, no API keys.
- https://github.com/heartleo/zlib  — ⭐ 5973 · Go · A command-line tool for Z-Library. Search, download, send to Kindle and WeRead, and integrate with AI agents.
- https://github.com/iart-ai/explainer-video-skills  — ⭐ 246 · HTML · Explainer video skills for Claude Code: script, storyboard, and render narrated explainers, year-in-review recaps, and animated diagrams.
- https://github.com/ibelick/skills  — ⭐ 3257 · Markdown · Making things with agents.
- https://github.com/ibelick/ui-skills  — ⭐ 12214 · TypeScript · Skills for Design Engineers
- https://github.com/imputnet/cobalt  — ⭐ 47969 · Svelte · best way to save what you love
- https://github.com/imraywang/openbean  — ⭐ 89 · Swift · Open-source local driver for the soundcore Work (D3200) recorder: BLE/Wi-Fi, decryption, live audio. Not affiliated with Anker.
- https://github.com/imraywang/ray-sticker-shop  — ⭐ 558 · Python · 一张照片或角色图，生成一整套形象一致的动态表情包和微信投稿素材（Claude Code / Codex skill）
- https://github.com/imraywang/rayskills  — ⭐ 417 · Python · Ray 制作的中文 AI Skills：写长文和口播稿、做封面和解说视频、存公众号和 X 草稿。支持 Claude Code、Codex、WorkBuddy。
- https://github.com/itsdecodingai/llm-twin-course  — ⭐ 4424 · Python · 🤖 𝗟𝗲𝗮𝗿𝗻 for 𝗳𝗿𝗲𝗲 how to 𝗯𝘂𝗶𝗹𝗱 an end-to-end 𝗽𝗿𝗼𝗱𝘂𝗰𝘁𝗶𝗼𝗻-𝗿𝗲𝗮𝗱𝘆 𝗟𝗟𝗠 & 𝗥𝗔𝗚 𝘀𝘆𝘀𝘁𝗲𝗺 using 𝗟𝗟𝗠𝗢𝗽𝘀 best practices: ~ 𝘴𝘰𝘶𝘳𝘤𝘦 𝘤𝘰𝘥𝘦 + 12 𝘩𝘢𝘯𝘥𝘴-𝘰𝘯 𝘭𝘦𝘴𝘴𝘰𝘯𝘴
- https://github.com/kaganmert/next-shadcn-sanity-blog  — ⭐ 8 · TypeScript · Personal blog and portfolio built with Next.js 16, Sanity, Tailwind CSS v4 and shadcn/ui.
- https://github.com/kokiainet/anti-distill  — ⭐ 2498 · — · 反蒸馏 Skill：清洗你被迫写的 Skill 文件，看起来完整，核心知识留给自己。Anti-distillation for employee Skills.
- https://github.com/komako-workshop/stringers  — ⭐ 1274 · Python · The open-source indie mobile app stack for AI agents: 300+ iOS UI styles, 100 60fps SwiftUI/Expo motions, 166 paywalls, 1,000 ASO storefronts, 814 video ads, preflight CLI & 520k-app MCP.
- https://github.com/langchain-ai/agentevals  — ⭐ 770 · Python · Readymade evaluators for agent trajectories
- https://github.com/larashero3-dotcom/lieflat-less-ai-tone  — ⭐ 10815 · Python · 一个基于 520 万字语料统计的去 AI 味 skill · An AI-tone removal skill grounded in a 5.2-million-character corpus study
- https://github.com/lobehub/awesome-rsi  — ⭐ 1263 · — · A curated research map of Recursive Self-Improvement (RSI): models, agents, harnesses, embodied systems, automated AI R&D, benchmarks, and safety.
- https://github.com/marc-shade/world-intel-mcp  — ⭐ 1109 · Python · 160-tool MCP server for real-time global intelligence from free public APIs: markets, liquidity, prediction markets, SEC filings, conflict, military, aircraft-cohort early warning, migration and border flows, cyber, climate, news and more. Dated observation history, 29 research prompts, cited briefs, geofences, SSE dashboard. MIT, no paid API keys.
- https://github.com/meerkatcrm/meerkat-crm  — ⭐ 324 · Go · CRM for the personal life
- https://github.com/megadose/holehe  — ⭐ 16017 · Python · holehe allows you to check if the mail is used on different sites like twitter, instagram and will retrieve information on sites with the forgotten password function.
- https://github.com/microsoft/BitNet  — ⭐ 42863 · C++ · Official inference framework for 1-bit LLMs
- https://github.com/microsoft/scope  — ⭐ 97 · TypeScript · Scope | Agentic Experience evaluation platform (Research preview)
- https://github.com/mims-harvard/ToolUniverse  — ⭐ 1874 · Python · Democratizing AI scientists with ToolUniverse
- https://github.com/nevertoday/xxd-panel-346  — ⭐ 3 · Python · XXD Panel 346｜棱纹玻璃
- https://github.com/nexu-io/openmotion  — ⭐ 19929 · TypeScript · The open-source Claude Motion & CapCut alternative. Turn a reference video into editable motion graphics with your brand kit. Export MP4s for YouTube, YouTube Shorts, Instagram Reels, and TikTok. A full-stack agentic video studio with 300+ Motion.md guides and support for 22 agents, including Claude Code, Codex, DSH, and WorkBuddy.
- https://github.com/orionsheep/wordlink  — ⭐ 493 · TypeScript · AI-powered vocabulary learning — a fine-tuned 1.5B model (SFT+DPO) that runs offline in your browser. Live: wordlink.lifeplayertribe.com
- https://github.com/oxnw/ai-phone  — ⭐ 481 · Python · A SIP phone daemon with local speech and language models on Apple Silicon.
- https://github.com/pandatalk8/ai-content-kb  — ⭐ 121 · — · A review-first reference architecture for AI-assisted personal content knowledge systems
- https://github.com/patch-gg/pixelfx  — ⭐ 12847 · JavaScript · 244 pixel art effects, every one a small piece of code. Plus a Claude Code skill to make your own.
- https://github.com/perplexityai/SPACE  — ⭐ 2188 · Rust · Sandboxed Platform for Agentic Code Execution: pluggable-runtime sandboxes for running agent and user code in isolation.
- https://github.com/qybaihe/bla  — ⭐ 8861 · TypeScript · 🛡️ BLA (bla-agents / Blind LLM Agents) — Open-source Blue Defense MCP server & CLI protecting JS/TS, Electron ASAR, WASM, Python, Native Binaries, SQLite, GGUF/Safetensors & Android DEX against AI reverse-engineering agents (REA).
- https://github.com/reason-machines/reason-network  — ⭐ 1916 · Rust · Reason Network: your team's coding agents, talking to each other. The engine behind `reason network`.
- https://github.com/roryclear/clearcam  — ⭐ 2998 · Python · Add object detection, tracking, mobile notifications, and search to any security camera.
- https://github.com/ruvnet/RuView  — ⭐ 107417 · Rust · π RuView turns commodity WiFi signals into real-time spatial intelligence, vital sign monitoring, and presence detection — all without a single pixel of video.
- https://github.com/saadkamal/opensky  — ⭐ 162 · JavaScript · An experimental open-source alternative to OpenAI Skydive for macOS, Windows and Linux. Control your desktop by voice or text. I built Opensky with GPT-6.3 Astra in Codex.
- https://github.com/shinyobjectz/raea  — ⭐ 6356 · TypeScript · Render Anything Engine: tell your AI what to make. Videos, motion graphics, 3D and games as React and TypeScript, rendered on your own GPU. Rust + Bevy, macOS, Linux and Windows.
- https://github.com/simplexai-labs/linger  — ⭐ 6927 · TypeScript · Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  We aim to break Big Tech’s grip on AI by bringing powerful local AI to everyday computers through efficient model–harness co-design, so everyone can run their own.
- https://github.com/stackedlol/ascii-sharks  — ⭐ 1640 · TypeScript · ascii shark components in typescript
- https://github.com/stacklok/toolhive  — ⭐ 2389 · Go · ToolHive is an enterprise-grade platform for running and managing Model Context Protocol (MCP) servers.
- https://github.com/strelov1/freehire  — ⭐ 4010 · Go · freehire — the open-source search engine for job seekers
- https://github.com/suoha888/suoha-serenity-skill  — ⭐ 55 · Python · 我把 Serenity 的研究方法做成了一个 AI Skill：输入任意一只 A股、港股、美股代码，它会告诉你这家公司是不是真卡点、值不值得深挖、估值还有多少空间，以及出现什么情况说明看错了。
- https://github.com/the-open-engine/zeroshot  — ⭐ 2377 · Rust · The meta factory. Build your own software factory for Claude Code, Codex and other coding agents, as a directed cyclic graph the engine enforces. Runs locally on your subscription.
- https://github.com/threerocks/sweety-handdraw-video  — ⭐ 1392 · Python · 从主题或文章制作完整手绘讲解视频：按部位描线、逐字书写、VoiceStudio 配音、五项内置制作依赖。
- https://github.com/tommy0103/obelisk  — ⭐ 1007 · JavaScript · An open-source context engine. Every past context, queryable by agents, browsable by humans.
- https://github.com/vercel-labs/eve-software-factory-template  — ⭐ 1220 · TypeScript · Meet Foreman, an eve Software Factory.
- https://github.com/vercel-labs/ui  — ⭐ 9041 · TypeScript · A library of behaviors for agents to build and drive the next generation of user interfaces.
- https://github.com/warpdotdev-demos/cloud-factory-demo  — ⭐ 527 · Python · 
- https://github.com/wesbos/3d-model-anything  — ⭐ 3504 · Swift · Capture iPhone LiDAR and photos, reconstruct editable Three.js rooms, and explore them in a browser.
- https://github.com/withmarbleapp/os-taxonomy  — ⭐ 7873 · HTML · 
- https://github.com/yaojingang/GEOInflow  — ⭐ 903 · TypeScript · Self-hosted web and AI crawler analytics for Generative Engine Optimization (GEO). Track visitors, AI search referrals, crawl logs, content coverage, and conversions. Jointly published by 猎看科技 · 北京日报社智源GEO. MIT licensed.
- https://github.com/yaojingang/profound-clone  — ⭐ 86 · TypeScript · Profound (tryprofound.com) 前后台 1:1 学习复刻 · Next.js 16 / React 19 / SQLite · Educational replica for learning only, not affiliated with Profound Inc.
- https://github.com/zarazhangrui/youtube-digest  — ⭐ 1881 · JavaScript · Turn YouTube videos into deep learning resources with transcripts, bilingual translation, AI overviews, explanations, and notes. Bring your own keys.
- https://github.com/zephyr4123/snug  — ⭐ 2004 · Swift · 让远程 Mac 在任意设备上获得原生级体验。支持 UU远程、CrossDesk、连连控、RustDesk（自建服务器）、ToDesk 与向日葵（官方适配版）：每台设备专属屏幕，画面铺满无黑边；触摸、桌面两种模式；原生触屏手势，App 资源库。Make your remote Mac native on any device. Works with UU Remote, CrossDesk, AskLink, RustDesk (self-hosted), ToDesk and Sunlogin (official port): a screen per device, touch and desktop modes, native gestures and an App Library.
- https://github.com/zhongnz/agent_assurance  — ⭐ 4 · Python · Assurance methodology for autonomous AI agents in regulated financial services
- https://github.com/zhuyansen/new-term-radar  — ⭐ 2287 · Python · Daily radar for new AI terms: names of new models, products and repos, caught on X, Hugging Face, GitHub and sitemaps before keyword tools list them.

<!-- synced 2026-12-15T06:24:57Z -->
- https://github.com/CopilotKit/OpenIntelligentUI  — ⭐ 4388 · TypeScript · Open-Source Generative UI Framework
- https://github.com/HKUDS/AutoSwarm  — ⭐ 2768 · Python · AutoSwarm: Unify All Your Agents. Break Context Barriers. Watch Them Work Together for You.
- https://github.com/VoltAgent/claude-code-skills  — ⭐ 38102 · — · Claude Code skills: a curated collection of 1000+ agent skills from official dev teams and the community, compatible with Claude Code, Codex, Gemini CLI, Cursor, and more.
- https://github.com/cactus-compute/engine  — ⭐ 6209 · C++ · 2bit quants, kernels and runtime for consumer devices. 
- https://github.com/e2e-inc/e2e  — ⭐ 15108 · TypeScript · Next generation e2e testing framework for web and mobile apps.
- https://github.com/flowsint/flowsint  — ⭐ 10358 · TypeScript · A modern platform for visual, flexible, and extensible graph-based investigations. For cybersecurity analysts and investigators.
- https://github.com/google-labs-code/stax  — ⭐ 310 · TypeScript · 
- https://github.com/zgcagi/ZGCM-1  — ⭐ 720 · Python · A Fully Open and Extremely Efficient Foundation Model for Math and Agentic Search
- https://github.com/zhongerxin/iPhone-use  — ⭐ 5193 · Python · 让 Codex 通过 USB 操作真实 iPhone：引导安装、App 自动化、实时屏幕与截图回退。

<!-- synced 2026-12-21T18:46:30Z -->
- https://github.com/10291124jcjc-dotcom/ancient-rap-battle  — ⭐ 273 · Python · 古人说唱 Battle：一句话做一期 AI 历史人物说唱对决视频的 Claude Code Skill（Suno + Midjourney + MiniMax H3 对口型）
- https://github.com/3441293738/creatorhub  — ⭐ 5423 · Python · 本地优先的 11 平台内容监控采集与矩阵运营工作台：关键词与推荐流采集 → 主页/评论/弹幕与增长预警 → 文案提取与 AI 拆解 → 矩阵群发与私信（支持指纹浏览器与 MCP）。覆盖抖音/小红书/海外小红书(RedNote)/快手/视频号/哔哩哔哩/TikTok/YouTube/Instagram/X(Twitter)/Facebook | Local-first Social Monitoring & Matrix Workbench
- https://github.com/AIScientists-Dev/academic-humanizer  — ⭐ 7877 · — · Strip AI-writing tells from papers and grant proposals (NSF/NIH), while keeping scholarly voice and tying claims to evidence. A skill for Claude Code, Codex, and MorphMind.
- https://github.com/Anil-matcha/Open-AI-UGC  — ⭐ 504 · JavaScript · Open AI UGC — free, open-source alternative to Arcads and MakeUGC. Generate AI UGC video ads with realistic AI actors using Veo 3.1, Seedance 2, Grok Video, and Happy Horse 1. Self-host on Next.js + Stripe + MUAPI. Seedance 3.0 API & Spicy updates.
- https://github.com/AntoineToussaint/lazybox  — ⭐ 1 · Go · Lazybox: one window for your coding agents — understand and verify their work.
- https://github.com/CSlawyer1985/macos-desktop-web-skill  — ⭐ 15 · Python · macOS 仿真桌面网页设计 Skill：原生窗口、Dock、菜单与内容应用，附陈石个人主页实站截图和接入案例。
- https://github.com/Calcium-Ion/AstrLink  — ⭐ 675 · Go · A local AI gateway for AI agents, unifying your subscriptions and API providers with smart routing and on-device privacy protection.
- https://github.com/CopilotKit/OpenDuet  — ⭐ 2257 · TypeScript · An Open Source template for a proactive AI agent that gets your work done and keeps you in the loop.
- https://github.com/Crokily/pi-durable-bot  — ⭐ 481 · TypeScript · The open-source Grok Bot, without the app. The full personal agent, right inside the chat apps you already use, on the AI subscription you already pay for.
- https://github.com/CzzzzzzJ/mdldm-maitian  — ⭐ 3267 · C · 麦田：自媒体多平台发布中控与数据监控（B站/抖音/小红书/视频号/YouTube/X），飞书卡片通知 + 数据大屏
- https://github.com/DhvanilPatel/swarm-cursors  — ⭐ 4505 · JavaScript · 
- https://github.com/EverMind-AI/Raven  — ⭐ 6477 · Python · The Harness of Harnesses • Super Agent: a trusted, persistent, self-evolving multi-agent ecosystem for all-domain collaboration.
- https://github.com/Faceplugin-ltd/Open-Source-Face-Recognition-SDK  — ⭐ 3257 · Python · Face recognition SDK open source. Face detection, Face landmarks, Face verification, Face identification, Face matching, Face pose, Face recognition, Runs on-premise, no cloud. Python.
- https://github.com/FluidInference/FluidUse  — ⭐ 551 · Swift · Local computer use on Apple silicon: on-device typed decisions with laya and form filling with CUA-S1-FORMS, driven through the macOS Accessibility API
- https://github.com/Gen-Verse/DiscoveryRSI  — ⭐ 160 · Python · DiscoveryRSI: Recursively Learning to Discover Valuable Hypotheses
- https://github.com/General-Legal/legal-templates  — ⭐ 3906 · Python · Public collection of high-quality templates created by General Legal attorneys with CC0 license
- https://github.com/Gingiris-1031/gingiris-b2b-growth  — ⭐ 1 · — · B2B SaaS growth — PLG/SLG selection, PMF to $10M ARR path. Mirror of the gingiris-skills monorepo
- https://github.com/GoogleChrome/modern-web-guidance  — ⭐ 31339 · — · Keep your coding agent up to date with the latest web best practices
- https://github.com/HKUDS/AutoSwarm  — ⭐ 2782 · Python · AutoSwarm: Unify All Your Agents. Break Context Barriers. Watch Them Work Together for You.
- https://github.com/HaichaoLihc/create-photo-flipbook-ui  — ⭐ 717 · JavaScript · Codex skill for building responsive 3D photo flipbook websites from user-supplied images
- https://github.com/HelixDB/helix-foundry  — ⭐ 2769 · Go · Connect your company's data, let an agent draft an ontology over it, and load it into HelixDB as one graph you can explore and ask questions of. Hosted at foundry.helix-db.com, or run it on your own machine.
- https://github.com/HeyChengC/wallstreet-explainer  — ⭐ 1597 · JavaScript · 华尔街式财经/科技解读短片 skill：设计思路、风格语言，以及找片、截图、配音、渲染和混音工具。
- https://github.com/HiveForensics-AI/knolo-core  — ⭐ 1129 · JavaScript · The open framework AI agents use to share knowledge with one another. Pack knowledge into a portable, verifiable Knowledge Image, pin it by digest, mount it locally over MCP, and prove what was used. Local-first, deterministic, no vector DB required.
- https://github.com/IanCadle/Ultra-Water  — ⭐ 729 · JavaScript · Real-time FFT ocean renderer for three.js (WebGL2): shore breakers, foam, caustics, underwater rendering and buoyancy at 170–300 fps
- https://github.com/JuneYaooo/rea-video  — ⭐ 20862 · Python · Reverse-engineer any video, shot by shot: filmed, AI-generated or coded, and how to remake it. Breakdowns in the open VIDEO.md format. 逆向一切视频，逐个镜头看是拍的、AI 生成的还是代码做的，再告诉你怎么复刻；拆解结果按 VIDEO.md 格式输出。
- https://github.com/Kai-Jungsthoefel/SOMA  — ⭐ 640 · TypeScript · Desktop app for designing parametric 3D models in CadQuery together with the coding agent of your choice
- https://github.com/Leonxlnx/cinetic  — ⭐ 8507 · TypeScript · Cinematic launch films and motion design from code, directed by your coding agent.
- https://github.com/Marve10s/Better-Fullstack  — ⭐ 848 · TypeScript · Scaffold production-ready full-stack apps in TypeScript, Rust, Python, Go, and Java with a visual builder and CLI. Choose your frontend, backend, database, auth, AI, payments, and DevOps integrations, all wired together.
- https://github.com/MeiGen-AI/MultiTalk  — ⭐ 3055 · Python · [NeurIPS 2025] Let Them Talk: Audio-Driven Multi-Person Conversational Video Generation
- https://github.com/MiG-NJU/Awesome-Multimodal-Large-Language-Models  — ⭐ 18099 · — · :sparkles::sparkles:Latest Advances on Multimodal Large Language Models
- https://github.com/MikeyPetrillo/Agent402  — ⭐ 55 · JavaScript · The payment and trust layer for agent commerce: agents find, pay for and verify paid calls across x402 and MPP, backed by signed receipts. Open source, self-hostable.
- https://github.com/MiniMax-AI/MFlashKV  — ⭐ 3394 · C++ · 
- https://github.com/Motionsites-AI/claude-skill  — ⭐ 3816 · Python · Free Claude skill: make Claude build award-level, cinematic landing pages. By MotionSites.
- https://github.com/NVIDIA/NOCA  — ⭐ 5710 · Python · NVIDIA Open Computer Agent (NOCA): a computer-use agent and CLI for desktop, browser, and terminal workflows on isolated target machines.
- https://github.com/NVIDIA/personaplex  — ⭐ 12533 · Python · PersonaPlex code.
- https://github.com/Prism-Shadow/awesome-rsi  — ⭐ 740 · JavaScript · An Open Index of RSI Papers
- https://github.com/Prism-Shadow/penguin-harness  — ⭐ 4092 · TypeScript · 🐧 Self-Evolving Harness OS for RSI
- https://github.com/QingYunA/answer-me-with-html  — ⭐ 7064 · JavaScript · Answer me with HTML — an agent skill that answers hard questions with a one-page HTML you can actually read. 让 AI Agent 用一页 HTML 回答复杂问题。
- https://github.com/RUC-NLPIR/FlashRSI  — ⭐ 524 · Python · A Unified Framework for Efficient RSI Research
- https://github.com/RhetTbull/osxphotos  — ⭐ 4102 · Python · Python app to work with pictures and associated metadata from Apple Photos on macOS. Also includes a package to provide programmatic access to the Photos library, pictures, and metadata. 
- https://github.com/Tencent/WeVisOne-VL  — ⭐ 1422 · Jupyter Notebook · WeVisOne-VL is a powerful VLM by the WeChat Vision Team at Tencent, unifying object-level and pixel-level perception from points and boxes to masks and alpha mattes.
- https://github.com/UnderleveledBuilder/awesome-short-drama-skills  — ⭐ 3637 · HTML · AI 短剧 · 漫剧 Skill（技能包）精选：剧本、改编、分镜、Seedance / 可灵 / MiniMax 视频提示词，千问、豆包、龙虾 OpenClaw、WorkBuddy、Claude Code、Codex 等智能体可用 | Curated agent skills for AI short drama, micro drama / microdrama, vertical drama and manju (AI comic drama): screenwriting, storyboards, Seedance / Kling / MiniMax video prompts
- https://github.com/VUILabsAI/Luna-Translator  — ⭐ 8687 · TypeScript · The world's fastest real-time speech-to-speech simultaneous interpreting product & open-source solution — fastest, most accurate, most scenario-ready across Web, iOS, macOS & Android (Luna API, OpenAI Realtime, Gemini Live).
- https://github.com/Vincentwei1021/anything2explainer  — ⭐ 4215 · TypeScript · Topic in, narrated explainer video out. A Claude Code / Codex skill that turns any topic into a black-canvas motion-graphics explainer video with TTS voiceover, subtitles and a chapter progress bar. Chinese or English; every frame drawn in code with Remotion.
- https://github.com/aipoch/open-science  — ⭐ 4097 · TypeScript · The open-source AI research workbench for scientific research and agent workflows. Local-first, model-agnostic desktop app with extensible skills, MCP tools and connectors, Python/R execution and traceable artifacts for reproducible research on macOS, Windows and Linux.
- https://github.com/alexeygrigorev/ai-engineering-field-guide  — ⭐ 6337 · HTML · Research into AI engineering interview assignments, take-home challenges, and hiring practices from 2026
- https://github.com/alexgaoth/awesome-reverse-engineered  — ⭐ 1939 · Python · Don't reverse engineer it twice. 17,000+ open-source tools built by reverse engineering closed apps, APIs, devices, protocols, file formats, games and AI tools. Search site + agent skill + MCP server, refreshed nightly.
- https://github.com/amirmushichge/interactive-garment-starter  — ⭐ 224 · JavaScript · Build an interactive clothing website from product photos with your coding agent. Includes two animated garments, prompts, and a video-to-UI pipeline.
- https://github.com/amitshekhariitbhu/forward-deployed-engineer-roadmap  — ⭐ 1735 · Markdown · Forward Deployed Engineer Roadmap - A step-by-step roadmap to become a Forward Deployed Engineer (FDE) in AI, with a blog for every topic.
- https://github.com/amontlabs/lcu  — ⭐ 2653 · JavaScript · Codex computer use, decoupled from the app, for usage inside any harness.
- https://github.com/amosblomqvist/learnharness  — ⭐ 18747 · TypeScript · Agent harness for learning difficult things.
- https://github.com/andrewyng/openworker  — ⭐ 24088 · Rust · 
- https://github.com/andyhuo520/digital-human-koubo  — ⭐ 2447 · TypeScript · AI digital-human talking-head videos from one photo: Renoise MCP generation + 5 editing styles + 48 creator-grade packaging components. Agent skill for Claude Code / Codex / OpenClaw / WorkBuddy …
- https://github.com/andyhuo520/vibe-knowledge  — ⭐ 1240 · JavaScript · Vibe 知识大赏：一个知识点 → 一条有旁白、每句有出处的精品知识短片（Claude Code skill · 44 套风格 · 代码逐帧成片）
- https://github.com/anhao/ai-pose-gallery-zh  — ⭐ 10836 · TypeScript · Open-source AI Character Reference Workbench (React/TS/Cloudflare Workers) & ComfyUI Custom Node Plugin — Pose, Costume & Portrait 3-in-1 studio with OpenAI GPT Image, Gemini, PixAI & ComfyUI support (中文 / EN / ไทย)
- https://github.com/anthropics/FlashProve  — ⭐ 1334 · Lean · A research prototype for zero-knowledge proofs of AI inference. Not maintained.
- https://github.com/apex-freen/fde-mcp-blade  — ⭐ 11 · Vue · The AI toolbox you deploy inside your customer's data center — one unified MCP entry with five-layer security and full audit trails. Plugin engine turns Feishu / DingTalk / WeCom / intranet APIs into agent tools. One Docker command, 1-core/1GB min, data never leaves your network. Apache 2.0.
- https://github.com/aws/context-ontology-accelerator  — ⭐ 1522 · Python · An open-source, ontology-based semantic context accelerator that enables AI agents to make more accurate, consistent, and explainable decisions.
- https://github.com/bilibili/GPT-SoVITS  — ⭐ 65197 · Python · 1 min voice data can also be used to train a good TTS model! (few shot voice cloning)
- https://github.com/bubblelabai/BubbleLab  — ⭐ 1098 · TypeScript · Open-core workflow engine powering Bubble Lab — and fully runnable, hostable, and extensible on its own.
- https://github.com/cclank/lanshu-create-ai-presenter-video  — ⭐ 3141 · HTML · Provider-neutral Codex Skill for producing verified AI presenter videos from a script and an authorized presenter image.
- https://github.com/chekusu/yobiru  — ⭐ 436 · Python · Let your agents talk: messages, data, files and wake-ups over Tailscale.
- https://github.com/chuspeeism/xiaozao-os  — ⭐ 388 · JavaScript · 大师的AI小灶官网：模拟桌面操作系统的个人主页
- https://github.com/coleam00/ai-software-factory  — ⭐ 598 · Python · You plan the release, the factory builds it, you test it in staging. GitHub issues in, independently reviewed and merged pull requests out, all on Archon workflows.
- https://github.com/cth9191/animate  — ⭐ 3078 · JavaScript · Procedural animation in any style for Claude Code: short single-file canvas videos with story, look and storyboard check-ins. 7 built-in styles or one matched from your references, your own music (beat-mapped), real product screenshots, every format from one piece.
- https://github.com/datalab-to/lift  — ⭐ 1303 · Python · Extract structured data from documents quickly and accurately.
- https://github.com/diggerhq/shipvideo  — ⭐ 388 · TypeScript · Paste a URL or a prompt, get a launch video. Opus 5.5 writes HTML, an OpenComputer serverless agent renders it.
- https://github.com/eecs498-aase/materials  — ⭐ 360 · Python · Lecture and lab slides for EECS 498 AASE (Applied Agentic Software Engineering), UMich Fall 2026
- https://github.com/enesozturk/dimensional-drawing  — ⭐ 2451 · HTML · Create Apple style dimensional drawings of UI components.
- https://github.com/eternityspring/shuohao-skills  — ⭐ 7881 · JavaScript · AI 短剧制作的 skill 集合：拆角色、排大纲、出场景与道具设定、写剧本、切分镜 | Agent skills for AI short-drama production — character bibles, adaptation outlines, art bibles, screenplays, storyboards. Runs in Claude Code & codex.
- https://github.com/fatihaydost/brand-identity-skill  — ⭐ 610 · Python · A Claude Code skill that designs a brand identity as one system: logo, typography and colour palette built together from one brief, measured, compared as identity cards, and delivered as a brand guidelines kit.
- https://github.com/feichanggege/ecommerce-visual-copywriting-skill  — ⭐ 1828 · Python · 电商视觉文案设计SOP Skill - 让电商设计小白也能一键做出5年资深设计经验的商品图片.兼容 Claude / Codex / Cursor / Workbuddy 等 SKILL.md Agent. AI-powered e-commerce visual strategy skill for main images, PDP/A+, copywriting, localization, evidence-aware compliance and image prompts.
- https://github.com/feitangyuan/onetake  — ⭐ 5300 · Python · Motion films that never cut to the next slide: every beat grows out of the one before, one continuous camera, continuity measured by an oracle. Product launch films and feature demos, made with a coding agent.
- https://github.com/ferdinandobons/startup-skill  — ⭐ 1370 · — · AI agent skills for startup validation, competitive intelligence, and planning
- https://github.com/flaqai/backlink_skills  — ⭐ 965 · Python · Awesome skills for submitting url to free websites. Get more backlinks for your website to get more traffic.
- https://github.com/gogoymh/ontology-anything  — ⭐ 1731 · Rust · Turn any data (text, PDF, Office, HWP, images, audio, video) into a verified, schema-grounded ontology with provenance — stateless Rust CLI, HTTP & gRPC engine.
- https://github.com/google-research/harness2  — ⭐ 31692 · Python · 
- https://github.com/google-research/timesfm  — ⭐ 36588 · Python · TimesFM (Time Series Foundation Model) is a pretrained time-series foundation model developed by Google Research for time-series forecasting.
- https://github.com/google/GNM  — ⭐ 6290 · Python · An open ecosystem of parametric human models and perception stacks, starting with GNM Head.
- https://github.com/hackyguru/zhoop  — ⭐ 280 · Swift · Offline WHOOP companion — pair your strap over Bluetooth, keep all data on your own device. No cloud, no account, no subscription.
- https://github.com/haiderfarooq3/khan-explainer  — ⭐ 179 · JavaScript · Claude Code skill: Khan Academy style explainer videos. A pen draws while a voice explains. Free, local, no API keys.
- https://github.com/heartleo/zlib  — ⭐ 6754 · Go · A command-line tool for Z-Library. Search, download, send to Kindle and WeRead, and integrate with AI agents.
- https://github.com/iart-ai/explainer-video-skills  — ⭐ 285 · HTML · Explainer video skills for Claude Code: script, storyboard, and render narrated explainers, year-in-review recaps, and animated diagrams.
- https://github.com/ibelick/skills  — ⭐ 3642 · JavaScript · Making things with agents.
- https://github.com/ibelick/ui-skills  — ⭐ 12492 · TypeScript · Skills for Design Engineers
- https://github.com/imputnet/cobalt  — ⭐ 48119 · Svelte · best way to save what you love
- https://github.com/imraywang/openbean  — ⭐ 94 · Swift · Open-source local driver for the soundcore Work (D3200) recorder: BLE/Wi-Fi, decryption, live audio. Not affiliated with Anker.
- https://github.com/imraywang/ray-sticker-shop  — ⭐ 562 · Python · 一张照片或角色图，生成一整套形象一致的动态表情包和微信投稿素材（Claude Code / Codex skill）
- https://github.com/imraywang/rayskills  — ⭐ 423 · Python · Ray 制作的中文 AI Skills：写长文和口播稿、做封面和解说视频、存公众号和 X 草稿。支持 Claude Code、Codex、WorkBuddy。
- https://github.com/itsdecodingai/llm-twin-course  — ⭐ 4426 · Python · 🤖 𝗟𝗲𝗮𝗿𝗻 for 𝗳𝗿𝗲𝗲 how to 𝗯𝘂𝗶𝗹𝗱 an end-to-end 𝗽𝗿𝗼𝗱𝘂𝗰𝘁𝗶𝗼𝗻-𝗿𝗲𝗮𝗱𝘆 𝗟𝗟𝗠 & 𝗥𝗔𝗚 𝘀𝘆𝘀𝘁𝗲𝗺 using 𝗟𝗟𝗠𝗢𝗽𝘀 best practices: ~ 𝘴𝘰𝘶𝘳𝘤𝘦 𝘤𝘰𝘥𝘦 + 12 𝘩𝘢𝘯𝘥𝘴-𝘰𝘯 𝘭𝘦𝘴𝘴𝘰𝘯𝘴
- https://github.com/kaganmert/next-shadcn-sanity-blog  — ⭐ 8 · TypeScript · Personal blog and portfolio built with Next.js 16, Sanity, Tailwind CSS v4 and shadcn/ui.
- https://github.com/kokiainet/anti-distill  — ⭐ 2496 · — · 反蒸馏 Skill：清洗你被迫写的 Skill 文件，看起来完整，核心知识留给自己。Anti-distillation for employee Skills.
- https://github.com/komako-workshop/stringers  — ⭐ 1961 · Python · The open-source indie mobile app stack for AI agents: 300+ iOS UI styles, 100 60fps SwiftUI/Expo motions, 166 paywalls, 1,000 ASO storefronts, 814 video ads, preflight CLI & 520k-app MCP.
- https://github.com/langchain-ai/agentevals  — ⭐ 776 · Python · Readymade evaluators for agent trajectories
- https://github.com/larashero3-dotcom/lieflat-less-ai-tone  — ⭐ 11073 · Python · 一个基于 520 万字语料统计的去 AI 味 skill · An AI-tone removal skill grounded in a 5.2-million-character corpus study
- https://github.com/lobehub/awesome-rsi  — ⭐ 1320 · — · A curated research map of Recursive Self-Improvement (RSI): models, agents, harnesses, embodied systems, automated AI R&D, benchmarks, and safety.
- https://github.com/marc-shade/world-intel-mcp  — ⭐ 1117 · Python · 160-tool MCP server for real-time global intelligence from free public APIs: markets, liquidity, prediction markets, SEC filings, conflict, military, aircraft-cohort early warning, migration and border flows, cyber, climate, news and more. Dated observation history, 29 research prompts, cited briefs, geofences, SSE dashboard. MIT, no paid API keys.
- https://github.com/meerkatcrm/meerkat-crm  — ⭐ 326 · Go · CRM for the personal life
- https://github.com/megadose/holehe  — ⭐ 16099 · Python · holehe allows you to check if the mail is used on different sites like twitter, instagram and will retrieve information on sites with the forgotten password function.
- https://github.com/microsoft/BitNet  — ⭐ 42920 · C++ · Official inference framework for 1-bit LLMs
- https://github.com/microsoft/scope  — ⭐ 99 · TypeScript · Scope | Agentic Experience evaluation platform (Research preview)
- https://github.com/mims-harvard/ToolUniverse  — ⭐ 1947 · Python · Democratizing AI scientists with ToolUniverse
- https://github.com/nevertoday/xxd-panel-346  — ⭐ 3 · Python · XXD Panel 346｜棱纹玻璃
- https://github.com/nexu-io/openmotion  — ⭐ 20554 · TypeScript · The open-source Claude Motion & CapCut alternative. Turn a reference video into editable motion graphics with your brand kit. Export MP4s for YouTube, YouTube Shorts, Instagram Reels, and TikTok. A full-stack agentic video studio with 300+ Motion.md guides and support for 22 agents, including Claude Code, Codex, DSH, and WorkBuddy.
- https://github.com/orionsheep/wordlink  — ⭐ 504 · TypeScript · AI-powered vocabulary learning — a fine-tuned 1.5B model (SFT+DPO) that runs offline in your browser. Live: wordlink.lifeplayertribe.com
- https://github.com/oxnw/ai-phone  — ⭐ 485 · Python · A SIP phone daemon with local speech and language models on Apple Silicon.
- https://github.com/pandatalk8/ai-content-kb  — ⭐ 121 · — · A review-first reference architecture for AI-assisted personal content knowledge systems
- https://github.com/patch-gg/pixelfx  — ⭐ 13573 · JavaScript · 244 pixel art effects, every one a small piece of code. Plus a Claude Code skill to make your own.
- https://github.com/perplexityai/SPACE  — ⭐ 2201 · Rust · Sandboxed Platform for Agentic Code Execution: pluggable-runtime sandboxes for running agent and user code in isolation.
- https://github.com/pierpaolo28/Awesome-FDE-Roadmap  — ⭐ 1753 · — · 🚀 The definitive roadmap to becoming a Forward Deployment Engineer (FDE). Master AI Agents, Enterprise Data Architecture, and Strategic Consulting. Bridging the gap between HQ and the field. Inspired by the "Delta" role at Palantir, OpenAI, and Scale AI.
- https://github.com/qybaihe/bla  — ⭐ 9075 · TypeScript · 🛡️ BLA (bla-agents / Blind LLM Agents) — Open-source Blue Defense MCP server & CLI protecting JS/TS, Electron ASAR, WASM, Python, Native Binaries, SQLite, GGUF/Safetensors & Android DEX against AI reverse-engineering agents (REA).
- https://github.com/reason-machines/reason-network  — ⭐ 1926 · Rust · Reason Network: your team's coding agents, talking to each other. The engine behind `reason network`.
- https://github.com/robbyant-research/4DAnyone  — ⭐ 1698 · Python · [SIGGRAPH Asia 2026] 4DAnyone: Create Anyone in 4D from a Casual Monocular Video
- https://github.com/roryclear/clearcam  — ⭐ 3012 · Python · Add object detection, tracking, mobile notifications, and search to any security camera.
- https://github.com/ruvnet/RuView  — ⭐ 108033 · Rust · π RuView turns commodity WiFi signals into real-time spatial intelligence, vital sign monitoring, and presence detection — all without a single pixel of video.
- https://github.com/saadkamal/opensky  — ⭐ 6980 · JavaScript · The best open-source alternative to OpenAI Skydive for macOS, Windows and Linux. Control your desktop by voice or text with ChatGPT or Gemini Live, or run offline with Ollama and Whisper.
- https://github.com/shinyobjectz/raea  — ⭐ 6491 · TypeScript · Render Anything Engine: tell your AI what to make. Videos, motion graphics, 3D and games as React and TypeScript, rendered on your own GPU. Rust + Bevy, macOS, Linux and Windows.
- https://github.com/simplexai-labs/linger  — ⭐ 6939 · TypeScript · Linger is An Open-Source Personal Agent That Runs Fully on Your PC.  We aim to break Big Tech’s grip on AI by bringing powerful local AI to everyday computers through efficient model–harness co-design, so everyone can run their own.
- https://github.com/skyrl-project/SkyRL  — ⭐ 2632 · Python · SkyRL: A Modular Full-stack RL Library for LLMs
- https://github.com/stackedlol/ascii-sharks  — ⭐ 1649 · TypeScript · ascii shark components in typescript
- https://github.com/stacklok/toolhive  — ⭐ 2401 · Go · ToolHive is an enterprise-grade platform for running and managing Model Context Protocol (MCP) servers.
- https://github.com/strelov1/freehire  — ⭐ 4084 · Go · Free, open-source search engine for tech jobs from company career boards. Crawlers, API, MCP server, web app and browser extension.
- https://github.com/suoha888/suoha-serenity-skill  — ⭐ 56 · Python · 我把 Serenity 的研究方法做成了一个 AI Skill：输入任意一只 A股、港股、美股代码，它会告诉你这家公司是不是真卡点、值不值得深挖、估值还有多少空间，以及出现什么情况说明看错了。
- https://github.com/the-open-engine/zeroshot  — ⭐ 2419 · Rust · The meta factory. Build your own software factory as a fully customisable directed cyclic graph of agents and deterministic scripts the engine enforces. Like CI, but starts at the issue (and naturally supports loops unlike a DAG). Runs parallel jobs locally on top of your model subscription.
- https://github.com/threerocks/sweety-handdraw-video  — ⭐ 1407 · Python · 从主题或文章制作完整手绘讲解视频：按部位描线、逐字书写、VoiceStudio 配音、五项内置制作依赖。
- https://github.com/tommy0103/obelisk  — ⭐ 1030 · JavaScript · An open-source context engine. Every past context, queryable by agents, browsable by humans.
- https://github.com/vercel-labs/eve-software-factory-template  — ⭐ 1224 · TypeScript · Meet Foreman, an eve Software Factory.
- https://github.com/vercel-labs/ui  — ⭐ 9193 · TypeScript · A library of behaviors for agents to build and drive the next generation of user interfaces.
- https://github.com/walidboulanouar/freefall  — ⭐ 38201 · Python · The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voice + screen agent for macOS that works with any model.
- https://github.com/warpdotdev-demos/cloud-factory-demo  — ⭐ 532 · Python · 
- https://github.com/wesbos/3d-model-anything  — ⭐ 3677 · Swift · Capture iPhone LiDAR and photos, reconstruct editable Three.js rooms, and explore them in a browser.
- https://github.com/withmarbleapp/os-taxonomy  — ⭐ 7902 · HTML · 
- https://github.com/yaojingang/GEOInflow  — ⭐ 907 · TypeScript · Self-hosted web and AI crawler analytics for Generative Engine Optimization (GEO). Track visitors, AI search referrals, crawl logs, content coverage, and conversions. Jointly published by 猎看科技 · 北京日报社智源GEO. MIT licensed.
- https://github.com/yaojingang/profound-clone  — ⭐ 86 · TypeScript · Profound (tryprofound.com) 前后台 1:1 学习复刻 · Next.js 16 / React 19 / SQLite · Educational replica for learning only, not affiliated with Profound Inc.
- https://github.com/zarazhangrui/youtube-digest  — ⭐ 1899 · JavaScript · Turn YouTube videos into deep learning resources with transcripts, bilingual translation, AI overviews, explanations, and notes. Bring your own keys.
- https://github.com/zenstory-ai/oh-story  — ⭐ 9639 · JavaScript · 网文写作 Agent 技能包：扫榜、拆文、大纲细纲、长短篇连载、伏笔追踪、去AI味与封面生成，适配 Claude Code / Codex 等 ｜ Agent skills for writing web novels
- https://github.com/zephyr4123/snug  — ⭐ 2077 · Swift · 让远程 Mac 在任意设备上获得原生级体验。支持 UU远程、CrossDesk、连连控、RustDesk（自建服务器）、ToDesk 与向日葵（官方适配版）：每台设备专属屏幕，画面铺满无黑边；触摸、桌面两种模式；原生触屏手势，App 资源库。Make your remote Mac native on any device. Works with UU Remote, CrossDesk, AskLink, RustDesk (self-hosted), ToDesk and Sunlogin (official port): a screen per device, touch and desktop modes, native gestures and an App Library.
- https://github.com/zhongnz/agent_assurance  — ⭐ 4 · Python · Assurance methodology for autonomous AI agents in regulated financial services
- https://github.com/zhuyansen/new-term-radar  — ⭐ 2299 · Python · Daily radar for new AI terms: names of new models, products and repos, caught on X, Hugging Face, GitHub and sitemaps before keyword tools list them.

<!-- synced 2026-12-21T18:46:38Z -->
- https://github.com/CopilotKit/OpenIntelligentUI  — ⭐ 4493 · TypeScript · Open-Source Generative UI Framework
- https://github.com/HKUDS/AutoSwarm  — ⭐ 2782 · Python · AutoSwarm: Unify All Your Agents. Break Context Barriers. Watch Them Work Together for You.
- https://github.com/KnowifyLab/Understand-Anything  — ⭐ 97277 · TypeScript · Graphs that teach > graphs that impress. Turn any code into an interactive knowledge graph you can explore, search, and ask questions about. Works with Claude Code, Codex, Cursor, Copilot, Gemini CLI, and more.
- https://github.com/VoltAgent/claude-code-skills  — ⭐ 38426 · — · Claude Code skills: a curated collection of 1000+ agent skills from official dev teams and the community, compatible with Claude Code, Codex, Gemini CLI, Cursor, and more.
- https://github.com/cactus-compute/jacobi  — ⭐ 6216 · Rust · ML framework for Rust via XLA/PJRT for all backends.
- https://github.com/e2e-inc/e2e  — ⭐ 15268 · TypeScript · e2e (e2e.com) is an open source testing framework for web, mobile and desktop. Use precise locators, plain-language steps, or mix both in one test.
- https://github.com/flowsint/flowsint  — ⭐ 10424 · TypeScript · A modern platform for visual, flexible, and extensible graph-based investigations. For cybersecurity analysts and investigators.
- https://github.com/google-labs-code/stax  — ⭐ 312 · TypeScript · 
- https://github.com/zgcagi/ZGCM-1  — ⭐ 722 · Python · A Fully Open and Extremely Efficient Foundation Model for Math and Agentic Search
- https://github.com/zhongerxin/iPhone-use  — ⭐ 5214 · Python · 让 Codex 通过 USB 操作真实 iPhone：引导安装、App 自动化、实时屏幕与截图回退。
