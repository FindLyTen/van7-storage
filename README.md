# VAN7 Storage

![Catalog banner](assets/banner.svg)

Public catalog of **2,433 tools** across **121 categories** for AI agents and automation.

![Items](https://img.shields.io/badge/items-2433-blue) ![Categories](https://img.shields.io/badge/categories-121-green) ![No login](https://img.shields.io/badge/no%20login-needed-brightgreen) ![AI-readable](https://img.shields.io/badge/AI--readable-JSON-blue)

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
| 🤖 [AI & Agents](catalog/ai.md) | AI models, agents, APIs, MCP servers and agentic toolkits. | 683 | 13 | [catalog/ai.md](catalog/ai.md) | [catalog/ai.json](catalog/ai.json) |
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

[AI Agents / AI & Agents](catalog/ai.md#ai-agents) (155) · [API & MCP / AI & Agents](catalog/ai.md#api--mcp) (138) · [Defense / Hacking](catalog/hack.md#defense) (115) · [Skills / AI & Agents](catalog/ai.md#skills) (93) · [Trading / Business](catalog/biz.md#trading) (89) · [Developer Tools / Development](catalog/dev.md#developer-tools) (75) · [Editors / Development](catalog/dev.md#editors) (66) · [Marketing & SEO / Business](catalog/biz.md#marketing--seo) (62) · [Cloud / Infrastructure](catalog/infra.md#cloud) (60) · [Monitoring / Infrastructure](catalog/infra.md#monitoring) (58) · [Traffic & Firewall / Networks & Hardware](catalog/net.md#traffic--firewall) (52) · [Self-hosted Tools / Automation](catalog/auto.md#self-hosted-tools) (50)

## Recently added

- [CyLab Academy (picoCTF)](https://cylabacademy.org/) - Carnegie Mellon CyLab cybersecurity academy; free capture-the-flag and training content (picoCTF moved here).
- [RD-Agent](https://github.com/microsoft/rd-agent) - Microsoft open-source R&D agent that automates research-to-code loops with AI; Python, data-driven R&D.
- [FINSABER](https://github.com/waylonli/FINSABER) - Research code and data for KDD 2026 paper on LLM-based financial investing strategies; Python.
- [LuxAlgo](https://www.luxalgo.com/) - Trading indicators and strategies for TradingView and other platforms; paid subscription, own broker required.
- [TradeStation](https://www.tradestation.com/) - Online brokerage platform for stocks, options, futures and crypto; own trading platform and data.
- [MultiCharts](https://www.multicharts.com/) - Desktop trading platform for charting, backtesting and automated trading; paid license, own data feed.
- [Quant Data](https://quantdata.us/) - Real-time options order flow and market data platform; paid subscription for traders.
- [Awesome Quant](https://github.com/wilsonfreitas/awesome-quant) - Curated list of quantitative finance libraries, data sources and resources; GitHub awesome list.
- [Computational Finance Course](https://github.com/LechGrzelak/Computational-Finance-Course) - Course on computational finance with code examples and numerical methods; free open educational material.
- [Financial Models Numerical Methods](https://github.com/cantaro86/Financial-Models-Numerical-Methods) - Numerical methods for financial modeling; course repository with code examples; free/open.
- [hftbacktest](https://github.com/nkaz001/hftbacktest) - High-frequency trading backtesting library in Python/C++; open source, own strategy and market data required.
- [Databento](https://databento.com/) - Market data platform with historical and real-time trading data; pay-per-use API, free tier available.
- [vectorbt](https://github.com/polakowo/vectorbt) - Vectorized backtesting library for Python; open source, works with pandas and crypto/exchange data.
- [backtrader](https://github.com/mementum/backtrader) - Python backtesting framework for trading strategies; open source, supports brokers and data feeds.
- [TensorTrade](https://github.com/tensortrade-org/tensortrade) - Open-source framework for reinforcement-learning trading agents; Python, own exchange connection required.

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
