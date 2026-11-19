![banner](docs/banner.png)

# VAN7 Storage

![Catalog banner](assets/banner.svg)

Public catalog of **2,476 tools** across **121 categories** for AI agents and automation.

![Items](https://img.shields.io/badge/items-2476-blue) ![Categories](https://img.shields.io/badge/categories-121-green) ![No login](https://img.shields.io/badge/no%20login-needed-brightgreen) ![AI-readable](https://img.shields.io/badge/AI--readable-JSON-blue)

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
| 🤖 [AI & Agents](catalog/ai.md) | AI models, agents, APIs, MCP servers and agentic toolkits. | 707 | 13 | [catalog/ai.md](catalog/ai.md) | [catalog/ai.json](catalog/ai.json) |
| ⚙️ [Automation](catalog/auto.md) | Automation, browsers, self-hosted tools and scraping. | 126 | 6 | [catalog/auto.md](catalog/auto.md) | [catalog/auto.json](catalog/auto.json) |
| 💼 [Business](catalog/biz.md) | Business, crypto, payments, trading, marketing and jobs. | 258 | 10 | [catalog/biz.md](catalog/biz.md) | [catalog/biz.json](catalog/biz.json) |
| 💬 [Communications](catalog/chat.md) | Messengers, clients, mailing, bots and temporary email. | 80 | 6 | [catalog/chat.md](catalog/chat.md) | [catalog/chat.json](catalog/chat.json) |
| 🎨 [Design](catalog/design.md) | 3D, animations, fonts, icons, maps and UI tools. | 125 | 7 | [catalog/design.md](catalog/design.md) | [catalog/design.json](catalog/design.json) |
| 💻 [Development](catalog/dev.md) | Development tools, APIs, editors, package managers and terminals. | 202 | 7 | [catalog/dev.md](catalog/dev.md) | [catalog/dev.json](catalog/dev.json) |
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

[AI Agents / AI & Agents](catalog/ai.md#ai-agents) (160) · [API & MCP / AI & Agents](catalog/ai.md#api--mcp) (143) · [Defense / Hacking](catalog/hack.md#defense) (115) · [Skills / AI & Agents](catalog/ai.md#skills) (94) · [Trading / Business](catalog/biz.md#trading) (89) · [Developer Tools / Development](catalog/dev.md#developer-tools) (78) · [Editors / Development](catalog/dev.md#editors) (66) · [Monitoring / Infrastructure](catalog/infra.md#monitoring) (62) · [Cloud / Infrastructure](catalog/infra.md#cloud) (62) · [Marketing & SEO / Business](catalog/biz.md#marketing--seo) (62) · [Traffic & Firewall / Networks & Hardware](catalog/net.md#traffic--firewall) (52) · [Self-hosted Tools / Automation](catalog/auto.md#self-hosted-tools) (51)

## Recently added

- [Grafana Alloy](https://github.com/grafana/alloy) - Open source OpenTelemetry Collector distribution with built-in Prometheus pipelines and support for metrics, logs, traces and profiles; single binary; successor to Promtail.
- [Grafana Pyroscope](https://github.com/grafana/pyroscope) - Continuous profiling database from Grafana: stores and queries CPU, memory and other profiles at scale; v2 writes profiles straight to object storage; integrates with Grafana dashboards.
- [Apache Bench](https://httpd.apache.org/docs/2.4/programs/ab.html) - ab: classic command-line load testing and benchmarking tool from Apache HTTP server: sends concurrent requests and reports throughput, latency percentiles and failures.
- [Litestar](https://github.com/litestar-org/litestar) - High-performance opinionated ASGI framework for Python focused on APIs: fast data validation, dependency injection, ORM integration, auth primitives and plugins.
- [MRTG](https://oss.oetiker.ch/mrtg/) - Multi Router Traffic Grapher: classic tool monitoring traffic load on network links via SNMP, generating HTML pages with live PNG graphs; ancestor of Cacti.
- [Zipkin](https://zipkin.io/) - Distributed tracing system: collects timing data to troubleshoot latency in service architectures; jump from trace ID in logs, query by service, operation, tags and duration.
- [Claude Octopus](https://github.com/nyldn/claude-octopus) - Claude Code extension that runs multiple AI models against the same task: 12 provider integrations (Codex, Copilot, Ollama, Grok and more) with consensus gates that flag disagreements before you ship.
- [AgentDB](https://github.com/ruvnet/agentdb) - Self-learning vector memory for agents: single-file container holding vectors, indexes, learning state and audit trail; improves up to 36% from feedback; runs in Node, browser, edge, offline.
- [IBM Aspera CLI](https://github.com/IBM/aspera-cli) - ascli: open-source automation CLI for IBM Aspera with MCP server: high-speed FASP transfers, packages, file management and admin across Faspex, HSTS, Node, Shares and Orchestrator.
- [Unity Biome MCP](https://github.com/german-krasnikov/unity-biome-mcp) - MCP server for the Unity Editor with 160 tools: inspect scenes, edit GameObjects, manage assets, animation and VFX, run playtests and capture results from any MCP client; Unity 6.
- [Gemini Web2API Go](https://github.com/zexadev/gemini-web2api-go) - Self-hosted proxy turning the free Gemini web app into an OpenAI-compatible API and native Gemini endpoint, with MCP tools; no API key; cookie and proxy pools, admin dashboard; Go.
- [ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) - Local video editor for coding agents: 42 FFmpeg tools with a machine-readable contract plus MCP server for Claude Code, Cursor and Codex; cut, captions, reframe, loudness, exports.
- [Thermite](https://github.com/iammrduncan/thermite) - Open-source autoresearch harness: AI agents run experiments in a loop for hours on your machines toward one metric; a hidden judge keeps only confirmed wins; dashboard with REST API and MCP.
- [Ultrasearch](https://alexandria.firecrawl.dev/go/ultrasearch) - Firecrawl Alexandria search that answers with data instead of links: stock news, people and company lookup for your AI agent via the Firecrawl connector, MCP or CLI.
- [treg Jobs API](https://treg.to/jobs-api) - Job data API for agents: search open roles across Greenhouse, Lever and Ashby boards, rank fit against a resume, find the hiring manager and check posted pay; pay per call plus open source.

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

Last updated: 2026-11-18
