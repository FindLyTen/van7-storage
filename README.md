# VAN7 Storage

![Catalog banner](assets/banner.svg)

Public catalog of **2,468 tools** across **121 categories** for AI agents and automation.

![Items](https://img.shields.io/badge/items-2468-blue) ![Categories](https://img.shields.io/badge/categories-121-green) ![No login](https://img.shields.io/badge/no%20login-needed-brightgreen) ![AI-readable](https://img.shields.io/badge/AI--readable-JSON-blue)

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
| 🤖 [AI & Agents](catalog/ai.md) | AI models, agents, APIs, MCP servers and agentic toolkits. | 701 | 13 | [catalog/ai.md](catalog/ai.md) | [catalog/ai.json](catalog/ai.json) |
| ⚙️ [Automation](catalog/auto.md) | Automation, browsers, self-hosted tools and scraping. | 126 | 6 | [catalog/auto.md](catalog/auto.md) | [catalog/auto.json](catalog/auto.json) |
| 💼 [Business](catalog/biz.md) | Business, crypto, payments, trading, marketing and jobs. | 257 | 10 | [catalog/biz.md](catalog/biz.md) | [catalog/biz.json](catalog/biz.json) |
| 💬 [Communications](catalog/chat.md) | Messengers, clients, mailing, bots and temporary email. | 80 | 6 | [catalog/chat.md](catalog/chat.md) | [catalog/chat.json](catalog/chat.json) |
| 🎨 [Design](catalog/design.md) | 3D, animations, fonts, icons, maps and UI tools. | 125 | 7 | [catalog/design.md](catalog/design.md) | [catalog/design.json](catalog/design.json) |
| 💻 [Development](catalog/dev.md) | Development tools, APIs, editors, package managers and terminals. | 201 | 7 | [catalog/dev.md](catalog/dev.md) | [catalog/dev.json](catalog/dev.json) |
| 📱 [Devices](catalog/devices.md) | Android, emulators, operating systems and VMs. | 73 | 4 | [catalog/devices.md](catalog/devices.md) | [catalog/devices.json](catalog/devices.json) |
| 🎮 [Games](catalog/games.md) | Game claimers, libraries, mods and servers. | 52 | 4 | [catalog/games.md](catalog/games.md) | [catalog/games.json](catalog/games.json) |
| 🛡️ [Hacking](catalog/hack.md) | Security, penetration testing and defensive tools. | 191 | 6 | [catalog/hack.md](catalog/hack.md) | [catalog/hack.json](catalog/hack.json) |
| 🖥️ [Infrastructure](catalog/infra.md) | Cloud, databases, hosting, monitoring and VPS tools. | 218 | 6 | [catalog/infra.md](catalog/infra.md) | [catalog/infra.json](catalog/infra.json) |
| 📚 [Knowledge](catalog/edu.md) | Knowledge, courses, research, libraries and collections. | 106 | 6 | [catalog/edu.md](catalog/edu.md) | [catalog/edu.json](catalog/edu.json) |
| 🌍 [Life](catalog/life.md) | Moldova, sports and travel tools. | 35 | 3 | [catalog/life.md](catalog/life.md) | [catalog/life.json](catalog/life.json) |
| 🎬 [Media](catalog/media.md) | Images, OCR, video editing, compression and downloads. | 73 | 5 | [catalog/media.md](catalog/media.md) | [catalog/media.json](catalog/media.json) |
| 📡 [Networks & Hardware](catalog/net.md) | Networks, hardware monitoring, remote access and Wi-Fi tools. | 83 | 4 | [catalog/net.md](catalog/net.md) | [catalog/net.json](catalog/net.json) |
| 🕵️ [OSINT](catalog/osint.md) | Open-source intelligence and reconnaissance tools. | 121 | 12 | [catalog/osint.md](catalog/osint.md) | [catalog/osint.json](catalog/osint.json) |
| 🪟 [Windows](catalog/win.md) | Windows activators, cleanup and tuning tools. | 26 | 3 | [catalog/win.md](catalog/win.md) | [catalog/win.json](catalog/win.json) |


## Top subcategories

[AI Agents / AI & Agents](catalog/ai.md#ai-agents) (159) · [API & MCP / AI & Agents](catalog/ai.md#api--mcp) (142) · [Defense / Hacking](catalog/hack.md#defense) (115) · [Skills / AI & Agents](catalog/ai.md#skills) (93) · [Trading / Business](catalog/biz.md#trading) (89) · [Developer Tools / Development](catalog/dev.md#developer-tools) (77) · [Editors / Development](catalog/dev.md#editors) (66) · [Monitoring / Infrastructure](catalog/infra.md#monitoring) (62) · [Cloud / Infrastructure](catalog/infra.md#cloud) (62) · [Marketing & SEO / Business](catalog/biz.md#marketing--seo) (62) · [Traffic & Firewall / Networks & Hardware](catalog/net.md#traffic--firewall) (52) · [Self-hosted Tools / Automation](catalog/auto.md#self-hosted-tools) (51)

## Recently added

- [Shepherd](https://github.com/shepherd-agents/shepherd) - Runtime substrate for meta-agents: records agent runs as reversible Git-like execution traces to observe, fork, replay and revert; copy-on-write forks and KV-cache reuse; Python, alpha.
- [freeCodeCamp](https://www.freecodecamp.org/) - Free self-paced learning platform: math, programming, web development and computer science with certifications; learn via the site, codebase is open source.
- [Free Programming Books](https://github.com/EbookFoundation/free-programming-books) - Community-maintained list of free learning resources in many languages: programming books, courses, podcasts and interactive tutorials; searchable website; huge GitHub classic.
- [Awesome](https://github.com/sindresorhus/awesome) - Directory of Awesome lists about all kinds of interesting topics: design, education, productivity, security, AI and more; the meta-list to start GitHub resource hunting.
- [System Design Primer](https://github.com/donnemartin/system-design-primer) - Open-source study guide for designing large-scale systems: scalable architecture principles, system design interview prep, flashcards and organized resources; multi-language.
- [Awesome ChatGPT Prompts](https://github.com/f/awesome-chatgpt-prompts) - prompts.chat: the largest open-source AI prompt library, works with ChatGPT, Claude, Gemini, Llama and Mistral; role prompts ready to copy; formerly Awesome ChatGPT Prompts.
- [Awesome Certificates](https://github.com/PanXProject/awesome-certificates) - Curated list of 20,000+ hours of free courses with certificates across IT, computer science, design and business; organized by platform and searchable.
- [Awesome AI Agents](https://github.com/e2b-dev/awesome-ai-agents) - Large curated directory of AI agents by e2b: hundreds of agent projects with descriptions and links across coding, autonomy and automation categories; regularly updated.
- [Grafana Alloy](https://github.com/grafana/alloy) - Open source OpenTelemetry Collector distribution with built-in Prometheus pipelines and support for metrics, logs, traces and profiles; single binary; successor to Promtail.
- [Grafana Pyroscope](https://github.com/grafana/pyroscope) - Continuous profiling database from Grafana: stores and queries CPU, memory and other profiles at scale; v2 writes profiles straight to object storage; integrates with Grafana dashboards.
- [Apache Bench](https://httpd.apache.org/docs/2.4/programs/ab.html) - ab: classic command-line load testing and benchmarking tool from Apache HTTP server: sends concurrent requests and reports throughput, latency percentiles and failures.
- [Litestar](https://github.com/litestar-org/litestar) - High-performance opinionated ASGI framework for Python focused on APIs: fast data validation, dependency injection, ORM integration, auth primitives and plugins.
- [MRTG](https://oss.oetiker.ch/mrtg/) - Multi Router Traffic Grapher: classic tool monitoring traffic load on network links via SNMP, generating HTML pages with live PNG graphs; ancestor of Cacti.
- [Zipkin](https://zipkin.io/) - Distributed tracing system: collects timing data to troubleshoot latency in service architectures; jump from trace ID in logs, query by service, operation, tags and duration.
- [Claude Octopus](https://github.com/nyldn/claude-octopus) - Claude Code extension that runs multiple AI models against the same task: 12 provider integrations (Codex, Copilot, Ollama, Grok and more) with consensus gates that flag disagreements before you ship.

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

Last updated: 2026-11-17
