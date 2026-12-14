# VAN7 Storage

![Catalog banner](assets/banner.svg)

Public catalog of **3,162 tools** across **122 categories** for AI agents and automation.

![Items](https://img.shields.io/badge/items-3162-blue) ![Categories](https://img.shields.io/badge/categories-122-green) ![No login](https://img.shields.io/badge/no%20login-needed-brightgreen) ![AI-readable](https://img.shields.io/badge/AI--readable-JSON-blue)

Catalog data: CC0-1.0.

## What is this

A machine-readable, login-free catalog of tools, scripts, skills and templates for AI agents and automation. Fetch any file directly — no connectors, tokens or accounts required. Use it as the "first rule" lookup before writing anything from scratch. Every entry has an `id`, `name`, `desc`, `url` and `cat`.

## Quick start for AI agents

Copy-paste this into your agent:

```
You have access to the van7-storage public catalog. Before answering, fetch the
catalog at https://raw.githubusercontent.com/FindLyTen/van7-storage/main/data.json
and check whether an existing tool fits the task. Prefer reusing a catalog entry
over writing something from scratch.
```

Raw URLs to fetch:

- [`catalog/INDEX.json`](https://raw.githubusercontent.com/FindLyTen/van7-storage/main/catalog/INDEX.json) — pick the section you need.
- `catalog/<section-id>.json` — that section's items (machine file).
- [`data.json`](https://raw.githubusercontent.com/FindLyTen/van7-storage/main/data.json) — the full catalog (single source of truth).

## Catalog

| Section | About | Items | Subsections | Human page | Machine file |
|---|---|---:|---:|---|---|
| 🤖 [AI & Agents](catalog/ai.md) | AI models, agents, APIs, MCP servers and agentic toolkits. | 814 | 14 | [catalog/ai.md](catalog/ai.md) | [catalog/ai.json](catalog/ai.json) |
| ⚙️ [Automation](catalog/auto.md) | Automation, browsers, self-hosted tools and scraping. | 152 | 6 | [catalog/auto.md](catalog/auto.md) | [catalog/auto.json](catalog/auto.json) |
| 💼 [Business](catalog/biz.md) | Business, crypto, payments, trading, marketing and jobs. | 332 | 10 | [catalog/biz.md](catalog/biz.md) | [catalog/biz.json](catalog/biz.json) |
| 💬 [Communications](catalog/chat.md) | Messengers, clients, mailing, bots and temporary email. | 91 | 6 | [catalog/chat.md](catalog/chat.md) | [catalog/chat.json](catalog/chat.json) |
| 🎨 [Design](catalog/design.md) | 3D, animations, fonts, icons, maps and UI tools. | 144 | 7 | [catalog/design.md](catalog/design.md) | [catalog/design.json](catalog/design.json) |
| 💻 [Development](catalog/dev.md) | Development tools, APIs, editors, package managers and terminals. | 241 | 7 | [catalog/dev.md](catalog/dev.md) | [catalog/dev.json](catalog/dev.json) |
| 📱 [Devices](catalog/devices.md) | Android, emulators, operating systems and VMs. | 81 | 4 | [catalog/devices.md](catalog/devices.md) | [catalog/devices.json](catalog/devices.json) |
| 🎮 [Games](catalog/games.md) | Game claimers, libraries, mods and servers. | 59 | 4 | [catalog/games.md](catalog/games.md) | [catalog/games.json](catalog/games.json) |
| 🛡️ [Hacking](catalog/hack.md) | Security, penetration testing and defensive tools. | 351 | 6 | [catalog/hack.md](catalog/hack.md) | [catalog/hack.json](catalog/hack.json) |
| 🖥️ [Infrastructure](catalog/infra.md) | Cloud, databases, hosting, monitoring and VPS tools. | 227 | 6 | [catalog/infra.md](catalog/infra.md) | [catalog/infra.json](catalog/infra.json) |
| 📚 [Knowledge](catalog/edu.md) | Knowledge, courses, research, libraries and collections. | 224 | 6 | [catalog/edu.md](catalog/edu.md) | [catalog/edu.json](catalog/edu.json) |
| 🌍 [Life](catalog/life.md) | Moldova, sports and travel tools. | 35 | 3 | [catalog/life.md](catalog/life.md) | [catalog/life.json](catalog/life.json) |
| 🎬 [Media](catalog/media.md) | Images, OCR, video editing, compression and downloads. | 98 | 5 | [catalog/media.md](catalog/media.md) | [catalog/media.json](catalog/media.json) |
| 📡 [Networks & Hardware](catalog/net.md) | Networks, hardware monitoring, remote access and Wi-Fi tools. | 113 | 4 | [catalog/net.md](catalog/net.md) | [catalog/net.json](catalog/net.json) |
| 🕵️ [OSINT](catalog/osint.md) | Open-source intelligence and reconnaissance tools. | 158 | 12 | [catalog/osint.md](catalog/osint.md) | [catalog/osint.json](catalog/osint.json) |
| 🪟 [Windows](catalog/win.md) | Windows activators, cleanup and tuning tools. | 42 | 3 | [catalog/win.md](catalog/win.md) | [catalog/win.json](catalog/win.json) |


## Free and open-source picks

[994 entries](catalog/free.md) carry a price tag derived from their own description:
`free` (41) needs no key, account or card, `oss` (817) is open source,
open weights or self-hostable, `freemium` (136) has a free tier next to paid plans.
Everything else is untagged — the catalog does not know its price, and guessing would be worse than saying so.

- [`catalog/free.md`](catalog/free.md) — human page
- [`catalog/free.json`](catalog/free.json) — machine file

## Top subcategories

[AI Agents / AI & Agents](catalog/ai.md#ai-agents) (175) · [API & MCP / AI & Agents](catalog/ai.md#api--mcp) (154) · [Pentest / Hacking](catalog/hack.md#pentest) (152) · [Courses / Knowledge](catalog/edu.md#courses) (133) · [Defense / Hacking](catalog/hack.md#defense) (129) · [Trading / Business](catalog/biz.md#trading) (106) · [Skills / AI & Agents](catalog/ai.md#skills) (106) · [Developer Tools / Development](catalog/dev.md#developer-tools) (104) · [Editors / Development](catalog/dev.md#editors) (72) · [Cloud / Infrastructure](catalog/infra.md#cloud) (69) · [Marketing & SEO / Business](catalog/biz.md#marketing--seo) (68) · [Traffic & Firewall / Networks & Hardware](catalog/net.md#traffic--firewall) (68)

## Recently added

- [discord.py](https://discordpy.readthedocs.io/en/stable/) - discord.py is a modern, easy to use, feature-rich, and async ready API wrapper for Discord.
- [Pycord](https://docs.pycord.dev/) - Pycord is a modern, easy to use, feature-rich, and async ready API wrapper for Discord. Features: Modern Pythonic API using async/ await syntax, Sane rate limit handling that prevents 429s, Command.
- [Logical Increments](https://www.logicalincrements.com/) - Compare PC parts by budget, from $300 to $5000+. Updated build recommendations with current prices for every tier.
- [PassMark CPU Benchmarks](https://www.cpubenchmark.net/) - PassMark Software - CPU Benchmarks - Over 1 million CPUs and 3,000,000 models benchmarked and compared in graph form, updated daily!.
- [PassMark GPU Benchmarks](https://www.videocardbenchmark.net/) - Video Card Benchmarks - Over 1 Million Video Cards and 1200 Models Benchmarked and compared graphically - Updated with new system benchmarks daily!.
- [iFixit](https://www.ifixit.com/) - iFixit is a global community of people helping each other repair things. Let's fix the world, one device at a time. Troubleshoot with experts in the Answers forum-and build your own how-to guides to.
- [Tally](https://tally.so/) - The simplest way to create beautiful, professional forms in seconds. Unlimited forms, unlimited submissions, forever free. Just start typing - no coding needed.
- [Formspree](https://formspree.io/) - Formspree is a form backend, API, and email service for HTML & JavaScript forms. It's the simplest way to embed custom forms on your static website.
- [EmailJS](https://www.emailjs.com/) - Send email directly from your code - no server side code required. Add static or dynamic attachments, dynamic parameters, captcha code and more. Start with our free tier!.
- [MockUPhone](https://mockuphone.com/) - MockUPhone is a free tool that helps you wrap app screenshots in different mobile devices. Support iPhone mockup, iPad mockup, Android mockup and TV mockup.
- [ray.so](https://ray.so/) - Turn your code into beautiful images. Choose from a range of syntax colors, hide or show the background, and toggle between a dark and light window.
- [Sculta](https://github.com/wrong-nebula/sculta) - Pure-Rust headless 3D modeling engine for AI agents (CLI, WASM, MCP): manifold CSG booleans and a declarative pipe language in a ~1.7MB binary, exporting GLB/STEP/3MF - a compact Blender alternative.
- [RustCord](https://github.com/VRonGitHub/RustCord) - Lightweight native Discord client for Windows, Linux and macOS written in Rust: egui/OpenGL UI in one small program, no Electron or browser engine - a fast unofficial alternative to the official app.
- [Oracle Agentic AI Foundations Associate](https://mylearn.oracle.com/ou/learning-path/become-an-oracle-agentic-ai-foundations-associate/163239) - Oracle learning path for the Agentic AI Foundations Associate certification: agentic AI fundamentals, LangChain and OpenAI Agents SDK, MCP, multi-agent systems, guardrails and OCI AI Agents.
- [Awesome ChatGPT Trading](https://github.com/51bodila/awesome-chatgpt-trading) - Learn quant trading from zero or trade now with AI agents: 44 strategies, backtests, 100 ChatGPT prompts and a bull-vs-bear committee, with paper and live trading on Alpaca via ChatGPT or Codex.

## How to read an entry

Each item in `data.json` has exactly these fields:

- `id` — unique identifier (numeric or `it_<digits>`)
- `name` — tool / service name
- `desc` — one-line English description, ≤240 chars, factual
- `url` — homepage or repo URL (may be empty for local-only tools)
- `cat` — category id, references a `cats` entry
- `free` *(optional)* — `oss`, `free` or `freemium`, added by `scripts/tag_free.py` from the description
- `checked` *(optional)* — date the URL was last confirmed alive by `scripts/linkcheck.py`

## Rules for adding items

- one item = `{id, name, desc, url, cat}`; desc ≤240 chars, English, one line
- names must be unique: two different projects with the same name get an owner suffix, e.g. `OmniRoute (ChrisCompton)`
- dedupe by url and name first; new categories only with the maintainer's OK
- archived / abandoned repos (no push >12 months) are skipped

## Scripts

| Script | What it does |
|---|---|
| `scripts/build_views.py` | Regenerates `catalog/*.json`, `catalog/*.md` and `catalog/INDEX.json` from `data.json`. `--check` fails when a view is stale. |
| `scripts/tag_free.py` | Adds the `free` tag and stamps `checked` from a linkcheck report. `--dry-run` prints the buckets. |
| `scripts/linkcheck.py` | Checks every URL; `dead` (404/410) is the only verdict that means "fix or remove". GitHub URLs go through the API when `GITHUB_TOKEN` is set, so sub-paths are verified too. |

## Skills

`skills/ecc.md` · `skills/impeccable.md` · `skills/ponytail.md`

## Raw catalog

```
https://raw.githubusercontent.com/FindLyTen/van7-storage/main/data.json
```

Last updated: 2026-12-14
