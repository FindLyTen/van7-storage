# VAN7 Storage

![Catalog banner](assets/banner.svg)

Public catalog of **2,445 tools** across **121 categories** for AI agents and automation.

![Items](https://img.shields.io/badge/items-2445-blue) ![Categories](https://img.shields.io/badge/categories-121-green) ![No login](https://img.shields.io/badge/no%20login-needed-brightgreen) ![AI-readable](https://img.shields.io/badge/AI--readable-JSON-blue)

Catalog data: CC0-1.0.

## What is this

A machine-readable, login-free catalog of tools, scripts, skills and templates for AI agents and automation. Fetch any file directly — no connectors, tokens or accounts required. Use it as the "first rule" lookup before writing anything from scratch. Every entry has an `id`, `name`, `desc`, `url` and `cat`.

## Quick start for AI agents

Copy-paste this into your agent:

```
You have access to the van7_storage public catalog. Before answering, fetch the
catalog at https://raw.githubusercontent.com/FindLyTen/van7_storage/main/data.json
and check whether an existing tool fits the task. Prefer reusing a catalog entry
over writing something from scratch.
```

Raw URLs to fetch:

- [`catalog/INDEX.json`](https://raw.githubusercontent.com/FindLyTen/van7_storage/main/catalog/INDEX.json) — pick the section you need.
- `catalog/<section-id>.json` — that section's items (machine file).
- [`data.json`](https://raw.githubusercontent.com/FindLyTen/van7_storage/main/data.json) — the full catalog (single source of truth).

## Catalog

| Section | About | Items | Subsections | Human page | Machine file |
|---|---|---:|---:|---|---|
| 🤖 [AI & Agents](catalog/ai.md) | AI models, agents, APIs, MCP servers and agentic toolkits. | 695 | 13 | [catalog/ai.md](catalog/ai.md) | [catalog/ai.json](catalog/ai.json) |
| ⚙️ [Automation](catalog/auto.md) | Automation, browsers, self-hosted tools and scraping. | 125 | 6 | [catalog/auto.md](catalog/auto.md) | [catalog/auto.json](catalog/auto.json) |
| 💼 [Business](catalog/biz.md) | Business, crypto, payments, trading, marketing and jobs. | 257 | 10 | [catalog/biz.md](catalog/biz.md) | [catalog/biz.json](catalog/biz.json) |
| 💬 [Communications](catalog/chat.md) | Messengers, clients, mailing, bots and temporary email. | 79 | 6 | [catalog/chat.md](catalog/chat.md) | [catalog/chat.json](catalog/chat.json) |
| 🎨 [Design](catalog/design.md) | 3D, animations, fonts, icons, maps and UI tools. | 124 | 7 | [catalog/design.md](catalog/design.md) | [catalog/design.json](catalog/design.json) |
| 💻 [Development](catalog/dev.md) | Development tools, APIs, editors, package managers and terminals. | 199 | 7 | [catalog/dev.md](catalog/dev.md) | [catalog/dev.json](catalog/dev.json) |
| 📱 [Devices](catalog/devices.md) | Android, emulators, operating systems and VMs. | 73 | 4 | [catalog/devices.md](catalog/devices.md) | [catalog/devices.json](catalog/devices.json) |
| 🎮 [Games](catalog/games.md) | Game claimers, libraries, mods and servers. | 52 | 4 | [catalog/games.md](catalog/games.md) | [catalog/games.json](catalog/games.json) |
| 🛡️ [Hacking](catalog/hack.md) | Security, penetration testing and defensive tools. | 191 | 6 | [catalog/hack.md](catalog/hack.md) | [catalog/hack.json](catalog/hack.json) |
| 🖥️ [Infrastructure](catalog/infra.md) | Cloud, databases, hosting, monitoring and VPS tools. | 211 | 6 | [catalog/infra.md](catalog/infra.md) | [catalog/infra.json](catalog/infra.json) |
| 📚 [Knowledge](catalog/edu.md) | Knowledge, courses, research, libraries and collections. | 101 | 6 | [catalog/edu.md](catalog/edu.md) | [catalog/edu.json](catalog/edu.json) |
| 🌍 [Life](catalog/life.md) | Moldova, sports and travel tools. | 35 | 3 | [catalog/life.md](catalog/life.md) | [catalog/life.json](catalog/life.json) |
| 🎬 [Media](catalog/media.md) | Images, OCR, video editing, compression and downloads. | 73 | 5 | [catalog/media.md](catalog/media.md) | [catalog/media.json](catalog/media.json) |
| 📡 [Networks & Hardware](catalog/net.md) | Networks, hardware monitoring, remote access and Wi-Fi tools. | 83 | 4 | [catalog/net.md](catalog/net.md) | [catalog/net.json](catalog/net.json) |
| 🕵️ [OSINT](catalog/osint.md) | Open-source intelligence and reconnaissance tools. | 121 | 12 | [catalog/osint.md](catalog/osint.md) | [catalog/osint.json](catalog/osint.json) |
| 🪟 [Windows](catalog/win.md) | Windows activators, cleanup and tuning tools. | 26 | 3 | [catalog/win.md](catalog/win.md) | [catalog/win.json](catalog/win.json) |


## Top subcategories

[AI Agents / AI & Agents](catalog/ai.md#ai-agents) (156) · [API & MCP / AI & Agents](catalog/ai.md#api--mcp) (142) · [Defense / Hacking](catalog/hack.md#defense) (115) · [Skills / AI & Agents](catalog/ai.md#skills) (93) · [Trading / Business](catalog/biz.md#trading) (89) · [Developer Tools / Development](catalog/dev.md#developer-tools) (75) · [Editors / Development](catalog/dev.md#editors) (66) · [Marketing & SEO / Business](catalog/biz.md#marketing--seo) (62) · [Cloud / Infrastructure](catalog/infra.md#cloud) (60) · [Monitoring / Infrastructure](catalog/infra.md#monitoring) (58) · [Traffic & Firewall / Networks & Hardware](catalog/net.md#traffic--firewall) (52) · [Self-hosted Tools / Automation](catalog/auto.md#self-hosted-tools) (50)

## Recently added

- [vectorbt](https://github.com/polakowo/vectorbt) - Vectorized backtesting library for Python; open source, works with pandas and crypto/exchange data.
- [backtrader](https://github.com/mementum/backtrader) - Python backtesting framework for trading strategies; open source, supports brokers and data feeds.
- [TensorTrade](https://github.com/tensortrade-org/tensortrade) - Open-source framework for reinforcement-learning trading agents; Python, own exchange connection required.
- [IFM Console](https://ifm.ai) - IFM platform for hosted foundation models: create API keys and call models via api.ifm.ai; open-weight research models.
- [OrcaRouter](https://orcarouter.ai) - One AI gateway for adaptive LLM routing and governance: 200+ models, zero token markup, privacy-first inference; API key.
- [Nous Portal](https://nousresearch.com) - Nous Research portal for open AI models and agents (Hermes); open-source model access, research and training platform.
- [MonkeyCode](https://monkeycode-ai.com) - All-in-one AI development platform for work and code: agent tasks, cloud dev environments, model choice, team collaboration; open source and self-hostable.
- [Zro](https://zro.moonmath.ai) - Private, zero-retention inference endpoint for coding agents; OpenAI-compatible API, multi-region, open-source serving stack.
- [Command Code](https://commandcode.ai) - Coding agent CLI for open models that continuously learns your coding taste; installs via npm as `cmd`.
- [beatapi](https://beatapi.io) - One API key for AI agents: access to 70+ models, 1,000+ data APIs and web tools via MCP or REST, with capability search.
- [Alysis Code](https://alysiscode.com) - Open-source, multi-model coding agent CLI and desktop app; sandboxed by default, bring your own model or run locally.
- [UnoRouter](https://unorouter.com) - One key for 233+ AI models through a single OpenAI-compatible API; chat, agents and coding clients; free and paid models.
- [Respan](https://www.respan.ai) - Open-source AI gateway to route, monitor and evaluate every agent run; observability, traces and red-teaming through one API.
- [Coarena](https://coarena.ai) - Computer-use AI benchmark and model leaderboard with a free OpenAI/Anthropic-compatible Model API; one key for any Coarena model.
- [NotebookLM](https://notebooklm.google.com) - Google's AI research notebook: ground notes and audio overviews in your own sources and files; built on Gemini models.

## How to read an entry

Each item in `data.json` has exactly these fields:

- `id` — unique identifier (numeric or `it_<digits>`)
- `name` — tool / service name
- `desc` — one-line English description, ≤200 chars, factual
- `url` — homepage or repo URL (may be empty for local-only tools)
- `cat` — category id, references a `cats` entry

## Rules for adding items

- one item = `{id, name, desc, url, cat}`; desc ≤200 chars, English, one line
- dedupe by url and name first; new categories only with the maintainer's OK
- archived / abandoned repos (no push >12 months) are skipped

## Skills

`skills/ecc.md` · `skills/impeccable.md` · `skills/ponytail.md`

## Raw catalog

```
https://raw.githubusercontent.com/FindLyTen/van7_storage/main/data.json
```

Last updated: 2026-11-15
