# VAN7 Storage

![Catalog banner](assets/banner.svg)

Public catalog of **3,003 tools** across **122 categories** for AI agents and automation.

![Items](https://img.shields.io/badge/items-3003-blue) ![Categories](https://img.shields.io/badge/categories-122-green) ![No login](https://img.shields.io/badge/no%20login-needed-brightgreen) ![AI-readable](https://img.shields.io/badge/AI--readable-JSON-blue)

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
| 🤖 [AI & Agents](catalog/ai.md) | AI models, agents, APIs, MCP servers and agentic toolkits. | 817 | 14 | [catalog/ai.md](catalog/ai.md) | [catalog/ai.json](catalog/ai.json) |
| ⚙️ [Automation](catalog/auto.md) | Automation, browsers, self-hosted tools and scraping. | 154 | 6 | [catalog/auto.md](catalog/auto.md) | [catalog/auto.json](catalog/auto.json) |
| 💼 [Business](catalog/biz.md) | Business, crypto, payments, trading, marketing and jobs. | 328 | 10 | [catalog/biz.md](catalog/biz.md) | [catalog/biz.json](catalog/biz.json) |
| 💬 [Communications](catalog/chat.md) | Messengers, clients, mailing, bots and temporary email. | 87 | 6 | [catalog/chat.md](catalog/chat.md) | [catalog/chat.json](catalog/chat.json) |
| 🎨 [Design](catalog/design.md) | 3D, animations, fonts, icons, maps and UI tools. | 134 | 7 | [catalog/design.md](catalog/design.md) | [catalog/design.json](catalog/design.json) |
| 💻 [Development](catalog/dev.md) | Development tools, APIs, editors, package managers and terminals. | 223 | 7 | [catalog/dev.md](catalog/dev.md) | [catalog/dev.json](catalog/dev.json) |
| 📱 [Devices](catalog/devices.md) | Android, emulators, operating systems and VMs. | 80 | 4 | [catalog/devices.md](catalog/devices.md) | [catalog/devices.json](catalog/devices.json) |
| 🎮 [Games](catalog/games.md) | Game claimers, libraries, mods and servers. | 54 | 4 | [catalog/games.md](catalog/games.md) | [catalog/games.json](catalog/games.json) |
| 🛡️ [Hacking](catalog/hack.md) | Security, penetration testing and defensive tools. | 340 | 6 | [catalog/hack.md](catalog/hack.md) | [catalog/hack.json](catalog/hack.json) |
| 🖥️ [Infrastructure](catalog/infra.md) | Cloud, databases, hosting, monitoring and VPS tools. | 227 | 6 | [catalog/infra.md](catalog/infra.md) | [catalog/infra.json](catalog/infra.json) |
| 📚 [Knowledge](catalog/edu.md) | Knowledge, courses, research, libraries and collections. | 117 | 6 | [catalog/edu.md](catalog/edu.md) | [catalog/edu.json](catalog/edu.json) |
| 🌍 [Life](catalog/life.md) | Moldova, sports and travel tools. | 35 | 3 | [catalog/life.md](catalog/life.md) | [catalog/life.json](catalog/life.json) |
| 🎬 [Media](catalog/media.md) | Images, OCR, video editing, compression and downloads. | 98 | 5 | [catalog/media.md](catalog/media.md) | [catalog/media.json](catalog/media.json) |
| 📡 [Networks & Hardware](catalog/net.md) | Networks, hardware monitoring, remote access and Wi-Fi tools. | 109 | 4 | [catalog/net.md](catalog/net.md) | [catalog/net.json](catalog/net.json) |
| 🕵️ [OSINT](catalog/osint.md) | Open-source intelligence and reconnaissance tools. | 158 | 12 | [catalog/osint.md](catalog/osint.md) | [catalog/osint.json](catalog/osint.json) |
| 🪟 [Windows](catalog/win.md) | Windows activators, cleanup and tuning tools. | 42 | 3 | [catalog/win.md](catalog/win.md) | [catalog/win.json](catalog/win.json) |


## Top subcategories

[AI Agents / AI & Agents](catalog/ai.md#ai-agents) (175) · [API & MCP / AI & Agents](catalog/ai.md#api--mcp) (154) · [Pentest / Hacking](catalog/hack.md#pentest) (146) · [Defense / Hacking](catalog/hack.md#defense) (124) · [Skills / AI & Agents](catalog/ai.md#skills) (106) · [Trading / Business](catalog/biz.md#trading) (105) · [Developer Tools / Development](catalog/dev.md#developer-tools) (93) · [Editors / Development](catalog/dev.md#editors) (70) · [Cloud / Infrastructure](catalog/infra.md#cloud) (69) · [Traffic & Firewall / Networks & Hardware](catalog/net.md#traffic--firewall) (68) · [Marketing & SEO / Business](catalog/biz.md#marketing--seo) (68) · [Monitoring / Infrastructure](catalog/infra.md#monitoring) (62)

## Recently added

- [AIRecon](https://github.com/pikpikcu/airecon) - Autonomous security agent pairing a local Ollama model with a Kali Linux Docker sandbox and a Textual TUI to automate pentesting and bug bounty reconnaissance offline.
- [MimVox](https://github.com/tarpetos/mimvox) - Clones your voice locally and reads any text in 60+ languages, or dubs videos into another language in your own voice, with Whisper and TTS running offline on your computer.
- [mcpfs](https://github.com/openai/mcpfs) - OpenAI developer demo that exposes MCP servers as a read-only filesystem via FUSE or virtio-fs, so resources open in normal Unix tools and each tool runs as a shell command.
- [Collaborator](https://github.com/collabs-inc/collab-public) - Place to create with coding agents: a shared workspace for Claude Code, Codex CLI and terminal agents where people and multiple agents work in the same project together.
- [Claude Explore](https://claude.ai/explore) - Gallery of what people build with Claude: browse artifacts, try them in the browser and clone them as a starting point for your own project.
- [CrapFixer](https://github.com/builtbybel/Crapfixer) - One-click Windows 11 cleanup that removes preinstalled junk apps, turns off the ads and data collection Windows leaves behind, and undoes almost any change.
- [London Strategic Edge Terminal](https://londonstrategicedge.com/terminal/) - Free trading terminal with professional charting tools, market intelligence and machine learning analysis in the browser, without a paid subscription.
- [homedroid](https://github.com/xmas-fernandes/homedroid) - Turns an old Android phone into a no-root home server: SSH, web hosting, Jellyfin with hardware transcoding, Immich, qBittorrent, Home Assistant and a dashboard.
- [Skills CLI](https://github.com/vercel-labs/skills) - Package manager for the open agent skills ecosystem: npx skills search and find skills by keyword, install them from GitHub into your agent and update them in place.
- [Find Skills](https://github.com/vercel-labs/skills/tree/main/skills/find-skills) - Agent skill that teaches your assistant when and how to search the skills registry, so it finds and offers an installable skill instead of writing tools from scratch.
- [Web Quality Skills](https://github.com/addyosmani/web-quality-skills) - Agent Skills by Addy Osmani for web quality audits: Lighthouse and Core Web Vitals, performance traces, WCAG accessibility, SEO and best practices for any stack.
- [Agentic Attack Detections](https://github.com/ThreatDefence/agentic-attack-detections) - Detection rules, hunting queries, IOCs and randomized cloud decoys for AI agent attack frameworks (ARTEX, PentAGI, HexStrike, Strix and more): KQL, Sigma, Suricata, Zeek, YARA and STIX 2.1.
- [treg (OpenRouter for Tools)](https://github.com/superdesigndev/treg) - OpenRouter for agent tools: one base URL and token to call thousands of pay-per-call endpoints (SEO, social, enrichment, scraping, media) plus team keys, skills and CLIs via CLI and MCP.
- [Dexter-1](https://github.com/Steelman-Labs/dexter) - Dexter-1: Steelman Labs 0.8B vision-language-action model for computer use; server, macOS client and Claude Code/Codex/Pi plugins drive mouse move, clicks, drag and scroll in any GUI.
- [Hugging Face Papers](https://huggingface.co/papers) - Hugging Face Daily Papers: trending AI research papers curated daily, weekly and monthly by AK and the community, with upvotes, discussions and an optional email digest of trending papers.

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

Last updated: 2026-12-12
