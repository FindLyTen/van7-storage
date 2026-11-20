# VAN7 Storage

![Catalog banner](assets/banner.svg)

Public catalog of **2,744 tools** across **122 categories** for AI agents and automation.

![Items](https://img.shields.io/badge/items-2744-blue) ![Categories](https://img.shields.io/badge/categories-122-green) ![No login](https://img.shields.io/badge/no%20login-needed-brightgreen) ![AI-readable](https://img.shields.io/badge/AI--readable-JSON-blue)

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
| 🤖 [AI & Agents](catalog/ai.md) | AI models, agents, APIs, MCP servers and agentic toolkits. | 798 | 14 | [catalog/ai.md](catalog/ai.md) | [catalog/ai.json](catalog/ai.json) |
| ⚙️ [Automation](catalog/auto.md) | Automation, browsers, self-hosted tools and scraping. | 145 | 6 | [catalog/auto.md](catalog/auto.md) | [catalog/auto.json](catalog/auto.json) |
| 💼 [Business](catalog/biz.md) | Business, crypto, payments, trading, marketing and jobs. | 272 | 10 | [catalog/biz.md](catalog/biz.md) | [catalog/biz.json](catalog/biz.json) |
| 💬 [Communications](catalog/chat.md) | Messengers, clients, mailing, bots and temporary email. | 82 | 6 | [catalog/chat.md](catalog/chat.md) | [catalog/chat.json](catalog/chat.json) |
| 🎨 [Design](catalog/design.md) | 3D, animations, fonts, icons, maps and UI tools. | 132 | 7 | [catalog/design.md](catalog/design.md) | [catalog/design.json](catalog/design.json) |
| 💻 [Development](catalog/dev.md) | Development tools, APIs, editors, package managers and terminals. | 216 | 7 | [catalog/dev.md](catalog/dev.md) | [catalog/dev.json](catalog/dev.json) |
| 📱 [Devices](catalog/devices.md) | Android, emulators, operating systems and VMs. | 74 | 4 | [catalog/devices.md](catalog/devices.md) | [catalog/devices.json](catalog/devices.json) |
| 🎮 [Games](catalog/games.md) | Game claimers, libraries, mods and servers. | 52 | 4 | [catalog/games.md](catalog/games.md) | [catalog/games.json](catalog/games.json) |
| 🛡️ [Hacking](catalog/hack.md) | Security, penetration testing and defensive tools. | 273 | 6 | [catalog/hack.md](catalog/hack.md) | [catalog/hack.json](catalog/hack.json) |
| 🖥️ [Infrastructure](catalog/infra.md) | Cloud, databases, hosting, monitoring and VPS tools. | 226 | 6 | [catalog/infra.md](catalog/infra.md) | [catalog/infra.json](catalog/infra.json) |
| 📚 [Knowledge](catalog/edu.md) | Knowledge, courses, research, libraries and collections. | 111 | 6 | [catalog/edu.md](catalog/edu.md) | [catalog/edu.json](catalog/edu.json) |
| 🌍 [Life](catalog/life.md) | Moldova, sports and travel tools. | 35 | 3 | [catalog/life.md](catalog/life.md) | [catalog/life.json](catalog/life.json) |
| 🎬 [Media](catalog/media.md) | Images, OCR, video editing, compression and downloads. | 89 | 5 | [catalog/media.md](catalog/media.md) | [catalog/media.json](catalog/media.json) |
| 📡 [Networks & Hardware](catalog/net.md) | Networks, hardware monitoring, remote access and Wi-Fi tools. | 92 | 4 | [catalog/net.md](catalog/net.md) | [catalog/net.json](catalog/net.json) |
| 🕵️ [OSINT](catalog/osint.md) | Open-source intelligence and reconnaissance tools. | 121 | 12 | [catalog/osint.md](catalog/osint.md) | [catalog/osint.json](catalog/osint.json) |
| 🪟 [Windows](catalog/win.md) | Windows activators, cleanup and tuning tools. | 26 | 3 | [catalog/win.md](catalog/win.md) | [catalog/win.json](catalog/win.json) |


## Top subcategories

[AI Agents / AI & Agents](catalog/ai.md#ai-agents) (173) · [API & MCP / AI & Agents](catalog/ai.md#api--mcp) (153) · [Defense / Hacking](catalog/hack.md#defense) (118) · [Pentest / Hacking](catalog/hack.md#pentest) (106) · [Skills / AI & Agents](catalog/ai.md#skills) (99) · [Developer Tools / Development](catalog/dev.md#developer-tools) (91) · [Trading / Business](catalog/biz.md#trading) (89) · [Cloud / Infrastructure](catalog/infra.md#cloud) (68) · [Editors / Development](catalog/dev.md#editors) (67) · [Marketing & SEO / Business](catalog/biz.md#marketing--seo) (67) · [Monitoring / Infrastructure](catalog/infra.md#monitoring) (62) · [Local Models / AI & Agents](catalog/ai.md#local-models) (58)

## Recently added

- [Evilginx](https://github.com/kgretzky/evilginx2) - Man-in-the-middle phishing framework that proxies a real login page and captures credentials together with session cookies to bypass MFA.
- [Modlishka](https://github.com/drk1wi/Modlishka) - Reverse proxy phishing tool that relays traffic to the genuine site and harvests credentials and tokens, including 2FA codes.
- [Social-Engineer Toolkit](https://github.com/trustedsec/social-engineer-toolkit) - TrustedSec SET: menu-driven framework for phishing, credential harvesting, payload delivery and social engineering attacks.
- [Cowrie](https://github.com/cowrie/cowrie) - Medium-interaction SSH and Telnet honeypot that logs brute-force attempts, commands and uploaded files from attackers.
- [T-Pot](https://github.com/telekom-security/tpotce) - All-in-one multi honeypot platform that deploys many sensors with Docker, Elasticsearch, Kibana and live attack maps.
- [CrackMapExec](https://github.com/byt3bl33d3r/CrackMapExec) - Swiss army knife for pentesting Windows networks: SMB, WinRM, LDAP and MSSQL spraying, command execution and credential dumping.
- [PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings) - Large list of payloads and bypass techniques for web security, pentesting and CTFs, organised by vulnerability class.
- [HackTricks](https://github.com/HackTricks-wiki/hacktricks) - Wiki of offensive security tricks and techniques from CTFs and real engagements: privesc, pivoting, AD, cloud and web exploitation.
- [SecLists](https://github.com/danielmiessler/SecLists) - Security tester's companion: collection of usernames, passwords, URLs, fuzzing payloads and shells used during assessments.
- [FuzzDB](https://github.com/fuzzdb-project/fuzzdb) - Dictionary of attack patterns and primitives for black-box fault injection and resource discovery, with payloads and regexes.
- [Commando VM](https://github.com/mandiant/Commando-VM) - Mandiant's customisable Windows-based offensive security VM distribution with preinstalled pentesting and red team tooling.
- [Nmap NSE](https://nmap.org/book/nse.html) - Nmap Scripting Engine reference: built-in Lua scripts for service detection, vulnerability checks, brute forcing and discovery.
- [MassDNS](https://github.com/blechschmidt/massdns) - High-performance DNS stub resolver for bulk lookups and subdomain enumeration, able to handle millions of queries per second.
- [Shuffledns](https://github.com/projectdiscovery/shuffledns) - MassDNS wrapper in Go that enumerates valid subdomains by active bruteforce, with wildcard filtering and resolution.
- [Subdominator](https://github.com/RevoltSecurities/Subdominator) - Fast subdomain discovery tool for bug bounty and pentests that aggregates passive sources with minimal impact on the target.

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
