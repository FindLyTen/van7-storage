# VAN7 Storage

![Catalog banner](assets/banner.svg)

Public catalog of **2,551 tools** across **122 categories** for AI agents and automation.

![Items](https://img.shields.io/badge/items-2551-blue) ![Categories](https://img.shields.io/badge/categories-122-green) ![No login](https://img.shields.io/badge/no%20login-needed-brightgreen) ![AI-readable](https://img.shields.io/badge/AI--readable-JSON-blue)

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
| 🤖 [AI & Agents](catalog/ai.md) | AI models, agents, APIs, MCP servers and agentic toolkits. | 742 | 14 | [catalog/ai.md](catalog/ai.md) | [catalog/ai.json](catalog/ai.json) |
| ⚙️ [Automation](catalog/auto.md) | Automation, browsers, self-hosted tools and scraping. | 131 | 6 | [catalog/auto.md](catalog/auto.md) | [catalog/auto.json](catalog/auto.json) |
| 💼 [Business](catalog/biz.md) | Business, crypto, payments, trading, marketing and jobs. | 267 | 10 | [catalog/biz.md](catalog/biz.md) | [catalog/biz.json](catalog/biz.json) |
| 💬 [Communications](catalog/chat.md) | Messengers, clients, mailing, bots and temporary email. | 80 | 6 | [catalog/chat.md](catalog/chat.md) | [catalog/chat.json](catalog/chat.json) |
| 🎨 [Design](catalog/design.md) | 3D, animations, fonts, icons, maps and UI tools. | 132 | 7 | [catalog/design.md](catalog/design.md) | [catalog/design.json](catalog/design.json) |
| 💻 [Development](catalog/dev.md) | Development tools, APIs, editors, package managers and terminals. | 204 | 7 | [catalog/dev.md](catalog/dev.md) | [catalog/dev.json](catalog/dev.json) |
| 📱 [Devices](catalog/devices.md) | Android, emulators, operating systems and VMs. | 73 | 4 | [catalog/devices.md](catalog/devices.md) | [catalog/devices.json](catalog/devices.json) |
| 🎮 [Games](catalog/games.md) | Game claimers, libraries, mods and servers. | 52 | 4 | [catalog/games.md](catalog/games.md) | [catalog/games.json](catalog/games.json) |
| 🛡️ [Hacking](catalog/hack.md) | Security, penetration testing and defensive tools. | 194 | 6 | [catalog/hack.md](catalog/hack.md) | [catalog/hack.json](catalog/hack.json) |
| 🖥️ [Infrastructure](catalog/infra.md) | Cloud, databases, hosting, monitoring and VPS tools. | 218 | 6 | [catalog/infra.md](catalog/infra.md) | [catalog/infra.json](catalog/infra.json) |
| 📚 [Knowledge](catalog/edu.md) | Knowledge, courses, research, libraries and collections. | 108 | 6 | [catalog/edu.md](catalog/edu.md) | [catalog/edu.json](catalog/edu.json) |
| 🌍 [Life](catalog/life.md) | Moldova, sports and travel tools. | 35 | 3 | [catalog/life.md](catalog/life.md) | [catalog/life.json](catalog/life.json) |
| 🎬 [Media](catalog/media.md) | Images, OCR, video editing, compression and downloads. | 81 | 5 | [catalog/media.md](catalog/media.md) | [catalog/media.json](catalog/media.json) |
| 📡 [Networks & Hardware](catalog/net.md) | Networks, hardware monitoring, remote access and Wi-Fi tools. | 88 | 4 | [catalog/net.md](catalog/net.md) | [catalog/net.json](catalog/net.json) |
| 🕵️ [OSINT](catalog/osint.md) | Open-source intelligence and reconnaissance tools. | 120 | 12 | [catalog/osint.md](catalog/osint.md) | [catalog/osint.json](catalog/osint.json) |
| 🪟 [Windows](catalog/win.md) | Windows activators, cleanup and tuning tools. | 26 | 3 | [catalog/win.md](catalog/win.md) | [catalog/win.json](catalog/win.json) |


## Top subcategories

[AI Agents / AI & Agents](catalog/ai.md#ai-agents) (163) · [API & MCP / AI & Agents](catalog/ai.md#api--mcp) (147) · [Defense / Hacking](catalog/hack.md#defense) (113) · [Skills / AI & Agents](catalog/ai.md#skills) (99) · [Trading / Business](catalog/biz.md#trading) (89) · [Developer Tools / Development](catalog/dev.md#developer-tools) (80) · [Editors / Development](catalog/dev.md#editors) (66) · [Marketing & SEO / Business](catalog/biz.md#marketing--seo) (64) · [Monitoring / Infrastructure](catalog/infra.md#monitoring) (62) · [Cloud / Infrastructure](catalog/infra.md#cloud) (62) · [Traffic & Firewall / Networks & Hardware](catalog/net.md#traffic--firewall) (56) · [Self-hosted Tools / Automation](catalog/auto.md#self-hosted-tools) (53)

## Recently added

- [dYdX](https://www.dydx.xyz/) - Decentralized perpetuals trading platform: order books and perpetual futures on-chain with self-custody, pro trading tools and API.
- [Jupiter](https://jup.ag/) - Solana's onchain finance hub: token swaps with best routing, perps, lending, DCA and limit orders in one interface with API.
- [Haveno](https://haveno.exchange/) - Decentralized peer-to-peer exchange built on Monero and Tor for private trading without KYC or a central operator.
- [ungoogled-chromium](https://github.com/ungoogled-software/ungoogled-chromium) - Chromium with Google integration removed: no background calls to Google services, hardened defaults, still a normal browser build for desktop.
- [IronFox](https://github.com/ironfox-oss/IronFox) - Privacy-focused hardened Firefox fork for Android with telemetry stripped, built as a user-first browser; read-only mirror of the GitLab repo.
- [Ente](https://ente.com/) - End-to-end encrypted photo storage that is open source and self-hostable: cross-platform apps, 10GB free tier, no plaintext on the server.
- [Monero](https://www.getmonero.org/) - Private untraceable cryptocurrency: ring signatures, stealth addresses and confidential amounts make payments and balances unlinkable by default.
- [Lokinet](https://lokinet.org/) - Onion router built on the LLARP protocol for anonymous internet access: routes traffic through a decentralized relay network instead of Tor.
- [Yggdrasil Network](https://yggdrasil-network.github.io/) - End-to-end encrypted IPv6 overlay network: a decentralized mesh that connects devices and spans worlds without central coordination.
- [Nym Mixnet](https://nym.com/mixnet) - Noise-generating mixnet that shields IP addresses and traffic patterns from network observers; can be integrated into any blockchain, wallet or app.
- [Bisq](https://bisq.network/) - Decentralized bitcoin exchange: open-source desktop app to buy and sell BTC for fiat or altcoins peer-to-peer, no central server and no KYC.
- [PancakeSwap](https://pancake.xyz/) - All-in-one multichain DEX: swap, earn yield, provide liquidity and trade perps across several chains from one interface.
- [Visualizing Git](https://github.com/git-school/visualizing-git) - Interactive visualizer that shows how common Git commands affect the commit graph, making branches, merges and rebase easier to understand.
- [Oh My Git!](https://github.com/git-learning-game/oh-my-git) - Interactive Git learning game: play cards to run real Git commands and see the repository graph change, for beginners and teams.
- [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance-src) - Source of Google Chrome's guidance pack that keeps coding agents up to date with current web platform best practices and APIs.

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
