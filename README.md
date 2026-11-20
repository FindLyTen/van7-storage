# VAN7 Storage

![Catalog banner](assets/banner.svg)

Public catalog of **2,633 tools** across **122 categories** for AI agents and automation.

![Items](https://img.shields.io/badge/items-2633-blue) ![Categories](https://img.shields.io/badge/categories-122-green) ![No login](https://img.shields.io/badge/no%20login-needed-brightgreen) ![AI-readable](https://img.shields.io/badge/AI--readable-JSON-blue)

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
| 🤖 [AI & Agents](catalog/ai.md) | AI models, agents, APIs, MCP servers and agentic toolkits. | 796 | 14 | [catalog/ai.md](catalog/ai.md) | [catalog/ai.json](catalog/ai.json) |
| ⚙️ [Automation](catalog/auto.md) | Automation, browsers, self-hosted tools and scraping. | 139 | 6 | [catalog/auto.md](catalog/auto.md) | [catalog/auto.json](catalog/auto.json) |
| 💼 [Business](catalog/biz.md) | Business, crypto, payments, trading, marketing and jobs. | 267 | 10 | [catalog/biz.md](catalog/biz.md) | [catalog/biz.json](catalog/biz.json) |
| 💬 [Communications](catalog/chat.md) | Messengers, clients, mailing, bots and temporary email. | 80 | 6 | [catalog/chat.md](catalog/chat.md) | [catalog/chat.json](catalog/chat.json) |
| 🎨 [Design](catalog/design.md) | 3D, animations, fonts, icons, maps and UI tools. | 132 | 7 | [catalog/design.md](catalog/design.md) | [catalog/design.json](catalog/design.json) |
| 💻 [Development](catalog/dev.md) | Development tools, APIs, editors, package managers and terminals. | 210 | 7 | [catalog/dev.md](catalog/dev.md) | [catalog/dev.json](catalog/dev.json) |
| 📱 [Devices](catalog/devices.md) | Android, emulators, operating systems and VMs. | 73 | 4 | [catalog/devices.md](catalog/devices.md) | [catalog/devices.json](catalog/devices.json) |
| 🎮 [Games](catalog/games.md) | Game claimers, libraries, mods and servers. | 52 | 4 | [catalog/games.md](catalog/games.md) | [catalog/games.json](catalog/games.json) |
| 🛡️ [Hacking](catalog/hack.md) | Security, penetration testing and defensive tools. | 195 | 6 | [catalog/hack.md](catalog/hack.md) | [catalog/hack.json](catalog/hack.json) |
| 🖥️ [Infrastructure](catalog/infra.md) | Cloud, databases, hosting, monitoring and VPS tools. | 226 | 6 | [catalog/infra.md](catalog/infra.md) | [catalog/infra.json](catalog/infra.json) |
| 📚 [Knowledge](catalog/edu.md) | Knowledge, courses, research, libraries and collections. | 108 | 6 | [catalog/edu.md](catalog/edu.md) | [catalog/edu.json](catalog/edu.json) |
| 🌍 [Life](catalog/life.md) | Moldova, sports and travel tools. | 35 | 3 | [catalog/life.md](catalog/life.md) | [catalog/life.json](catalog/life.json) |
| 🎬 [Media](catalog/media.md) | Images, OCR, video editing, compression and downloads. | 85 | 5 | [catalog/media.md](catalog/media.md) | [catalog/media.json](catalog/media.json) |
| 📡 [Networks & Hardware](catalog/net.md) | Networks, hardware monitoring, remote access and Wi-Fi tools. | 89 | 4 | [catalog/net.md](catalog/net.md) | [catalog/net.json](catalog/net.json) |
| 🕵️ [OSINT](catalog/osint.md) | Open-source intelligence and reconnaissance tools. | 120 | 12 | [catalog/osint.md](catalog/osint.md) | [catalog/osint.json](catalog/osint.json) |
| 🪟 [Windows](catalog/win.md) | Windows activators, cleanup and tuning tools. | 26 | 3 | [catalog/win.md](catalog/win.md) | [catalog/win.json](catalog/win.json) |


## Top subcategories

[AI Agents / AI & Agents](catalog/ai.md#ai-agents) (173) · [API & MCP / AI & Agents](catalog/ai.md#api--mcp) (151) · [Defense / Hacking](catalog/hack.md#defense) (114) · [Skills / AI & Agents](catalog/ai.md#skills) (99) · [Trading / Business](catalog/biz.md#trading) (89) · [Developer Tools / Development](catalog/dev.md#developer-tools) (85) · [Cloud / Infrastructure](catalog/infra.md#cloud) (68) · [Editors / Development](catalog/dev.md#editors) (67) · [Marketing & SEO / Business](catalog/biz.md#marketing--seo) (64) · [Monitoring / Infrastructure](catalog/infra.md#monitoring) (62) · [Local Models / AI & Agents](catalog/ai.md#local-models) (58) · [Traffic & Firewall / Networks & Hardware](catalog/net.md#traffic--firewall) (56)

## Recently added

- [Helm](https://github.com/helm/helm) - The Kubernetes package manager: package cluster resources as charts, template them per environment and manage releases and rollbacks.
- [Flux](https://github.com/fluxcd/flux2) - GitOps continuous delivery for Kubernetes: reconciles cluster state from Git and OCI artifacts with automatic drift correction.
- [Cloudflare KV](https://developers.cloudflare.com/kv/) - Global low-latency key-value store for Workers: read-heavy config and session data replicated across Cloudflare's edge network.
- [Cloudflare Queues](https://developers.cloudflare.com/queues/) - Message queue with guaranteed delivery for Workers: decouple producers and consumers, batch messages and retry failures.
- [Cloudflare Durable Objects](https://developers.cloudflare.com/durable-objects/) - Stateful serverless primitives: single-instance coordination, storage and WebSockets for AI agents and real-time apps on the edge.
- [ClickHouse](https://clickhouse.com/) - Open columnar database for real-time analytics: very fast aggregation over billions of rows, used for logs, metrics and product telemetry.
- [LiteFS](https://github.com/superfly/litefs) - FUSE filesystem that replicates SQLite databases across a cluster of machines, giving read replicas and failover for SQLite apps.
- [Dokploy](https://github.com/dokploy/dokploy) - Self-hosted alternative to Vercel, Netlify and Heroku: deploy Docker apps and databases with Git integration, TLS and monitoring.
- [CapRover](https://github.com/caprover/caprover) - Scalable PaaS on top of Docker and nginx: one-click apps, automatic HTTPS, clustering and a CLI, a Heroku-like server you own.
- [Cloudflared](https://github.com/cloudflare/cloudflared) - Cloudflare Tunnel client: expose local services without opening ports or a public IP, with Zero Trust access policies.
- [Wrangler](https://github.com/cloudflare/workers-sdk) - CLI for Cloudflare Workers: scaffold, run locally, test and deploy Workers, Pages and bindings from the terminal.
- [tiktoken](https://github.com/openai/tiktoken) - Fast BPE tokeniser used with OpenAI models: count tokens and split text accurately for context budgeting and cost estimation.
- [Cloudflare Turnstile](https://developers.cloudflare.com/turnstile/) - CAPTCHA-free human verification widget: privacy-preserving bot checks that stay invisible to most visitors, with server-side validation.
- [Llama Guard](https://github.com/meta-llama/PurpleLlama) - Meta's Llama Guard and PurpleLlama tools: input and output safeguarding models that classify prompts and responses as safe or unsafe.
- [Google AI Studio](https://aistudio.google.com/) - Google's playground and API console for Gemini: prototype prompts, test multimodal inputs, tune models and export API keys.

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

Last updated: 2026-11-20
