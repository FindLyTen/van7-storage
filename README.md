# VAN7 Storage

![Catalog banner](assets/banner.svg)

Public catalog of **2,977 tools** across **122 categories** for AI agents and automation.

![Items](https://img.shields.io/badge/items-2977-blue) ![Categories](https://img.shields.io/badge/categories-122-green) ![No login](https://img.shields.io/badge/no%20login-needed-brightgreen) ![AI-readable](https://img.shields.io/badge/AI--readable-JSON-blue)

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
| 🤖 [AI & Agents](catalog/ai.md) | AI models, agents, APIs, MCP servers and agentic toolkits. | 804 | 14 | [catalog/ai.md](catalog/ai.md) | [catalog/ai.json](catalog/ai.json) |
| ⚙️ [Automation](catalog/auto.md) | Automation, browsers, self-hosted tools and scraping. | 152 | 6 | [catalog/auto.md](catalog/auto.md) | [catalog/auto.json](catalog/auto.json) |
| 💼 [Business](catalog/biz.md) | Business, crypto, payments, trading, marketing and jobs. | 327 | 10 | [catalog/biz.md](catalog/biz.md) | [catalog/biz.json](catalog/biz.json) |
| 💬 [Communications](catalog/chat.md) | Messengers, clients, mailing, bots and temporary email. | 87 | 6 | [catalog/chat.md](catalog/chat.md) | [catalog/chat.json](catalog/chat.json) |
| 🎨 [Design](catalog/design.md) | 3D, animations, fonts, icons, maps and UI tools. | 134 | 7 | [catalog/design.md](catalog/design.md) | [catalog/design.json](catalog/design.json) |
| 💻 [Development](catalog/dev.md) | Development tools, APIs, editors, package managers and terminals. | 223 | 7 | [catalog/dev.md](catalog/dev.md) | [catalog/dev.json](catalog/dev.json) |
| 📱 [Devices](catalog/devices.md) | Android, emulators, operating systems and VMs. | 78 | 4 | [catalog/devices.md](catalog/devices.md) | [catalog/devices.json](catalog/devices.json) |
| 🎮 [Games](catalog/games.md) | Game claimers, libraries, mods and servers. | 54 | 4 | [catalog/games.md](catalog/games.md) | [catalog/games.json](catalog/games.json) |
| 🛡️ [Hacking](catalog/hack.md) | Security, penetration testing and defensive tools. | 339 | 6 | [catalog/hack.md](catalog/hack.md) | [catalog/hack.json](catalog/hack.json) |
| 🖥️ [Infrastructure](catalog/infra.md) | Cloud, databases, hosting, monitoring and VPS tools. | 227 | 6 | [catalog/infra.md](catalog/infra.md) | [catalog/infra.json](catalog/infra.json) |
| 📚 [Knowledge](catalog/edu.md) | Knowledge, courses, research, libraries and collections. | 113 | 6 | [catalog/edu.md](catalog/edu.md) | [catalog/edu.json](catalog/edu.json) |
| 🌍 [Life](catalog/life.md) | Moldova, sports and travel tools. | 35 | 3 | [catalog/life.md](catalog/life.md) | [catalog/life.json](catalog/life.json) |
| 🎬 [Media](catalog/media.md) | Images, OCR, video editing, compression and downloads. | 98 | 5 | [catalog/media.md](catalog/media.md) | [catalog/media.json](catalog/media.json) |
| 📡 [Networks & Hardware](catalog/net.md) | Networks, hardware monitoring, remote access and Wi-Fi tools. | 108 | 4 | [catalog/net.md](catalog/net.md) | [catalog/net.json](catalog/net.json) |
| 🕵️ [OSINT](catalog/osint.md) | Open-source intelligence and reconnaissance tools. | 157 | 12 | [catalog/osint.md](catalog/osint.md) | [catalog/osint.json](catalog/osint.json) |
| 🪟 [Windows](catalog/win.md) | Windows activators, cleanup and tuning tools. | 41 | 3 | [catalog/win.md](catalog/win.md) | [catalog/win.json](catalog/win.json) |


## Top subcategories

[AI Agents / AI & Agents](catalog/ai.md#ai-agents) (173) · [API & MCP / AI & Agents](catalog/ai.md#api--mcp) (153) · [Pentest / Hacking](catalog/hack.md#pentest) (145) · [Defense / Hacking](catalog/hack.md#defense) (124) · [Trading / Business](catalog/biz.md#trading) (104) · [Skills / AI & Agents](catalog/ai.md#skills) (103) · [Developer Tools / Development](catalog/dev.md#developer-tools) (93) · [Editors / Development](catalog/dev.md#editors) (70) · [Cloud / Infrastructure](catalog/infra.md#cloud) (69) · [Traffic & Firewall / Networks & Hardware](catalog/net.md#traffic--firewall) (68) · [Marketing & SEO / Business](catalog/biz.md#marketing--seo) (68) · [Monitoring / Infrastructure](catalog/infra.md#monitoring) (62)

## Recently added

- [Session](https://getsession.org/) - Private messenger with no phone number and no metadata: messages are routed through an onion network and stored on decentralised nodes, not a central server.
- [Briar](https://briarproject.org/) - Peer-to-peer messenger that syncs directly over Tor, Wi-Fi or Bluetooth, so chats keep working when the internet is down and no server holds your data.
- [Gajim](https://gajim.org/) - Free XMPP desktop client with OMEMO end-to-end encryption, group chats, file transfer, plugins and a built-in key management UI for multiple accounts.
- [Profanity](https://profanity-im.github.io/) - Console-based XMPP client for the terminal with OMEMO encryption, vim-like key bindings and plugins in C and Python, built for people who live in tmux.
- [Prosody](https://prosody.im/) - Lightweight XMPP server written in Lua: a single config file, runs on a tiny VPS and supports OMEMO, multi-user chat, HTTP upload and external components.
- [ejabberd](https://www.ejabberd.im/) - Erlang-based XMPP server used by WhatsApp early on: clustering, MQTT and SIP support, a web admin panel and a long record in production deployments.
- [Cheat Engine](https://www.cheatengine.org/) - Open-source memory scanner and debugger for Windows: find and edit values in running games, with Lua scripting, speedhack and pointer scanning tools.
- [ArtMoney](https://www.artmoney.ru/) - Windows game memory editor that scans for values like money or health and changes them on the fly, saving and reloading cheat tables per game or emulator.
- [Strata](https://github.com/redstone-md/Strata) - Read-only disk forensics for old drives: maps live, deleted and orphaned files, partitions, browser and registry traces, and hunts Bitcoin keys or seeds with on-chain checks.
- [Hunyuan 3D](https://3d.hunyuan.tencent.com/) - Tencent Hunyuan 3D creation engine: text-to-3D, image-to-3D, sketch-to-3D, animated and textured models generated in the browser from the Hunyuan 3D models.
- [BunDeck](https://github.com/mikelgmh/BunDeck) - Free local-first Stream Deck alternative for Windows, macOS and Linux: a button grid on the desktop or in the browser that fires macros, scripts, OBS and Home Assistant actions.
- [Alexandria Growth Teardown](https://alexandria.firecrawl.dev/go/growth-teardown) - Firecrawl Alexandria teardown that reverse-engineers how a company grew: the traffic, search, ads and funding moves behind each jump, readable inside ChatGPT or Claude.
- [Maltrail](https://github.com/stamparm/maltrail) - Malicious traffic detection: a Rust libpcap sensor matches domains, URLs, IP pairs and User-Agents against 1.5M+ trails, logging hits through a Python reporting server.
- [SkillDeck](https://github.com/crossoverJie/SkillDeck) - Native macOS SwiftUI app for managing AI coding-agent skills: browse skills.sh and ClawHub, import from GitHub, symlink into 15 agents and edit SKILL.md with live preview.
- [Forma](https://github.com/wrong-nebula/forma) - Pure-Rust headless 3D modeling engine built for AI agents: declarative Forma-Pipe language, manifold CSG booleans, CLI, WASM and MCP server, exporting GLB, STL, STEP and 3MF.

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

Last updated: 2026-12-04
