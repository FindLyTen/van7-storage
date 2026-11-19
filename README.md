# VAN7 Storage

![Catalog banner](assets/banner.svg)

Public catalog of **2,531 tools** across **122 categories** for AI agents and automation.

![Items](https://img.shields.io/badge/items-2531-blue) ![Categories](https://img.shields.io/badge/categories-122-green) ![No login](https://img.shields.io/badge/no%20login-needed-brightgreen) ![AI-readable](https://img.shields.io/badge/AI--readable-JSON-blue)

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
| 🤖 [AI & Agents](catalog/ai.md) | AI models, agents, APIs, MCP servers and agentic toolkits. | 741 | 14 | [catalog/ai.md](catalog/ai.md) | [catalog/ai.json](catalog/ai.json) |
| ⚙️ [Automation](catalog/auto.md) | Automation, browsers, self-hosted tools and scraping. | 128 | 6 | [catalog/auto.md](catalog/auto.md) | [catalog/auto.json](catalog/auto.json) |
| 💼 [Business](catalog/biz.md) | Business, crypto, payments, trading, marketing and jobs. | 260 | 10 | [catalog/biz.md](catalog/biz.md) | [catalog/biz.json](catalog/biz.json) |
| 💬 [Communications](catalog/chat.md) | Messengers, clients, mailing, bots and temporary email. | 80 | 6 | [catalog/chat.md](catalog/chat.md) | [catalog/chat.json](catalog/chat.json) |
| 🎨 [Design](catalog/design.md) | 3D, animations, fonts, icons, maps and UI tools. | 132 | 7 | [catalog/design.md](catalog/design.md) | [catalog/design.json](catalog/design.json) |
| 💻 [Development](catalog/dev.md) | Development tools, APIs, editors, package managers and terminals. | 203 | 7 | [catalog/dev.md](catalog/dev.md) | [catalog/dev.json](catalog/dev.json) |
| 📱 [Devices](catalog/devices.md) | Android, emulators, operating systems and VMs. | 73 | 4 | [catalog/devices.md](catalog/devices.md) | [catalog/devices.json](catalog/devices.json) |
| 🎮 [Games](catalog/games.md) | Game claimers, libraries, mods and servers. | 52 | 4 | [catalog/games.md](catalog/games.md) | [catalog/games.json](catalog/games.json) |
| 🛡️ [Hacking](catalog/hack.md) | Security, penetration testing and defensive tools. | 193 | 6 | [catalog/hack.md](catalog/hack.md) | [catalog/hack.json](catalog/hack.json) |
| 🖥️ [Infrastructure](catalog/infra.md) | Cloud, databases, hosting, monitoring and VPS tools. | 218 | 6 | [catalog/infra.md](catalog/infra.md) | [catalog/infra.json](catalog/infra.json) |
| 📚 [Knowledge](catalog/edu.md) | Knowledge, courses, research, libraries and collections. | 106 | 6 | [catalog/edu.md](catalog/edu.md) | [catalog/edu.json](catalog/edu.json) |
| 🌍 [Life](catalog/life.md) | Moldova, sports and travel tools. | 35 | 3 | [catalog/life.md](catalog/life.md) | [catalog/life.json](catalog/life.json) |
| 🎬 [Media](catalog/media.md) | Images, OCR, video editing, compression and downloads. | 81 | 5 | [catalog/media.md](catalog/media.md) | [catalog/media.json](catalog/media.json) |
| 📡 [Networks & Hardware](catalog/net.md) | Networks, hardware monitoring, remote access and Wi-Fi tools. | 83 | 4 | [catalog/net.md](catalog/net.md) | [catalog/net.json](catalog/net.json) |
| 🕵️ [OSINT](catalog/osint.md) | Open-source intelligence and reconnaissance tools. | 120 | 12 | [catalog/osint.md](catalog/osint.md) | [catalog/osint.json](catalog/osint.json) |
| 🪟 [Windows](catalog/win.md) | Windows activators, cleanup and tuning tools. | 26 | 3 | [catalog/win.md](catalog/win.md) | [catalog/win.json](catalog/win.json) |


## Top subcategories

[AI Agents / AI & Agents](catalog/ai.md#ai-agents) (163) · [API & MCP / AI & Agents](catalog/ai.md#api--mcp) (147) · [Defense / Hacking](catalog/hack.md#defense) (113) · [Skills / AI & Agents](catalog/ai.md#skills) (98) · [Trading / Business](catalog/biz.md#trading) (89) · [Developer Tools / Development](catalog/dev.md#developer-tools) (79) · [Editors / Development](catalog/dev.md#editors) (66) · [Marketing & SEO / Business](catalog/biz.md#marketing--seo) (64) · [Monitoring / Infrastructure](catalog/infra.md#monitoring) (62) · [Cloud / Infrastructure](catalog/infra.md#cloud) (62) · [Traffic & Firewall / Networks & Hardware](catalog/net.md#traffic--firewall) (52) · [Self-hosted Tools / Automation](catalog/auto.md#self-hosted-tools) (52)

## Recently added

- [Pabbly](https://www.pabbly.com/) - Affordable automation and marketing platform: multi-step workflows, email marketing and subscription billing, with lifetime pricing instead of subscriptions.
- [MongoDB Atlas Vector Search](https://www.mongodb.com/products/platform/atlas-vector-search) - Vector search inside MongoDB Atlas: store embeddings next to operational data and run semantic queries from one unified index.
- [DSPy](https://github.com/stanfordnlp/dspy) - Framework for programming language models instead of prompting them: declarative modules and automatic prompt optimization, from Stanford NLP.
- [Unstructured](https://github.com/Unstructured-IO/unstructured) - Open-source toolkit that turns messy documents such as PDF, DOCX, HTML and images into clean structured data for RAG and LLM pipelines.
- [MCP Registry](https://github.com/modelcontextprotocol/registry) - Community-driven registry service for Model Context Protocol servers: publish, discover and install MCP servers in a standard way.
- [Streamlit](https://streamlit.io/) - Python framework for data and AI apps: turn scripts into shareable web apps in minutes, positioned as an agent-native app framework.
- [Midjourney](https://www.midjourney.com/) - AI image generation service known for strong artistic quality: prompt-based creation, style references and an editor, via web and Discord.
- [InVideo](https://invideo.io/) - AI video creation and editing platform: turn scripts or prompts into narrated videos with stock footage, avatars and templates.
- [CAMEL](https://github.com/camel-ai/camel) - Multi-agent framework for research and production: role-playing agents, society simulations and studies of agent collaboration and data generation.
- [Corey Haines Marketing Skills](https://github.com/coreyhaines31/marketingskills) - Marketing skills for Claude Code and AI agents: CRO, copywriting, SEO, analytics and growth engineering, packaged as reusable Agent Skills.
- [Claude SEO](https://github.com/AgriciDaniel/claude-seo) - Universal SEO skill for Claude Code: 26 sub-skills and 19 sub-agents covering technical SEO, E-E-A-T, schema, GEO/AEO, agent readiness, backlinks and local SEO.
- [Claude Ads](https://github.com/AgriciDaniel/claude-ads) - Paid-media operations skill for Claude Code across 12 ad platforms: Google, Meta, YouTube, LinkedIn, TikTok, Microsoft, Apple, Amazon, Reddit, Pinterest, Snapchat and X.
- [Ryze Marketing Skills](https://github.com/irinabuht12-oss/marketing-skills) - 49 free marketing skills for Claude Code and claude.ai: Google Ads, Meta Ads, SEO and AI visibility, plus the Ryze Google Ads and Meta Ads MCP servers.
- [Instagram Agent Skill](https://github.com/Jakeschincariol/instagram-agent-skill) - Thirteen Claude skills that run an Instagram account: Reels from 26 scored hook formulas, viral research, caption linting and a humanizer; free, MIT.
- [MotionSites Claude Skill](https://github.com/Motionsites-AI/claude-skill) - Free Claude skill from MotionSites that makes the agent build award-level, cinematic landing pages with motion instead of generic AI layouts.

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

Last updated: 2026-11-19
