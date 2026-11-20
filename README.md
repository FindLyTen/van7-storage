# VAN7 Storage

![Catalog banner](assets/banner.svg)

Public catalog of **2,796 tools** across **122 categories** for AI agents and automation.

![Items](https://img.shields.io/badge/items-2796-blue) ![Categories](https://img.shields.io/badge/categories-122-green) ![No login](https://img.shields.io/badge/no%20login-needed-brightgreen) ![AI-readable](https://img.shields.io/badge/AI--readable-JSON-blue)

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
| 📱 [Devices](catalog/devices.md) | Android, emulators, operating systems and VMs. | 75 | 4 | [catalog/devices.md](catalog/devices.md) | [catalog/devices.json](catalog/devices.json) |
| 🎮 [Games](catalog/games.md) | Game claimers, libraries, mods and servers. | 52 | 4 | [catalog/games.md](catalog/games.md) | [catalog/games.json](catalog/games.json) |
| 🛡️ [Hacking](catalog/hack.md) | Security, penetration testing and defensive tools. | 318 | 6 | [catalog/hack.md](catalog/hack.md) | [catalog/hack.json](catalog/hack.json) |
| 🖥️ [Infrastructure](catalog/infra.md) | Cloud, databases, hosting, monitoring and VPS tools. | 226 | 6 | [catalog/infra.md](catalog/infra.md) | [catalog/infra.json](catalog/infra.json) |
| 📚 [Knowledge](catalog/edu.md) | Knowledge, courses, research, libraries and collections. | 111 | 6 | [catalog/edu.md](catalog/edu.md) | [catalog/edu.json](catalog/edu.json) |
| 🌍 [Life](catalog/life.md) | Moldova, sports and travel tools. | 35 | 3 | [catalog/life.md](catalog/life.md) | [catalog/life.json](catalog/life.json) |
| 🎬 [Media](catalog/media.md) | Images, OCR, video editing, compression and downloads. | 89 | 5 | [catalog/media.md](catalog/media.md) | [catalog/media.json](catalog/media.json) |
| 📡 [Networks & Hardware](catalog/net.md) | Networks, hardware monitoring, remote access and Wi-Fi tools. | 98 | 4 | [catalog/net.md](catalog/net.md) | [catalog/net.json](catalog/net.json) |
| 🕵️ [OSINT](catalog/osint.md) | Open-source intelligence and reconnaissance tools. | 121 | 12 | [catalog/osint.md](catalog/osint.md) | [catalog/osint.json](catalog/osint.json) |
| 🪟 [Windows](catalog/win.md) | Windows activators, cleanup and tuning tools. | 26 | 3 | [catalog/win.md](catalog/win.md) | [catalog/win.json](catalog/win.json) |


## Top subcategories

[AI Agents / AI & Agents](catalog/ai.md#ai-agents) (173) · [API & MCP / AI & Agents](catalog/ai.md#api--mcp) (153) · [Pentest / Hacking](catalog/hack.md#pentest) (142) · [Defense / Hacking](catalog/hack.md#defense) (120) · [Skills / AI & Agents](catalog/ai.md#skills) (99) · [Developer Tools / Development](catalog/dev.md#developer-tools) (91) · [Trading / Business](catalog/biz.md#trading) (89) · [Cloud / Infrastructure](catalog/infra.md#cloud) (68) · [Editors / Development](catalog/dev.md#editors) (67) · [Marketing & SEO / Business](catalog/biz.md#marketing--seo) (67) · [Monitoring / Infrastructure](catalog/infra.md#monitoring) (62) · [Traffic & Firewall / Networks & Hardware](catalog/net.md#traffic--firewall) (58)

## Recently added

- [CloudSploit](https://github.com/aquasecurity/cloudsploit) - Cloud security posture management scanner with hundreds of plugins detecting risky configuration in AWS, Azure, GCP and more.
- [MicroBurst](https://github.com/NetSPI/MicroBurst) - Collection of PowerShell scripts for assessing Microsoft Azure security, including enumeration and credential extraction.
- [ROADtools](https://github.com/dirkjanm/ROADtools) - Framework of Azure AD and Entra tools for offensive and defensive security: token handling, enumeration and roadrecon.
- [AADInternals](https://github.com/Gerenios/AADInternals) - PowerShell module for administering and attacking Azure AD and Office 365, including token manipulation and recon.
- [GraphRunner](https://github.com/dafthack/GraphRunner) - Post-exploitation toolset for interacting with the Microsoft Graph API during Azure and Microsoft 365 assessments.
- [TokenTactics](https://github.com/rvrsh3ll/TokenTactics) - Azure JWT token manipulation toolset for refreshing, swapping and abusing tokens across Microsoft services.
- [dex2jar](https://github.com/pxb1988/dex2jar) - Converts Android .dex files to Java .class files and back so APKs can be inspected in a Java decompiler.
- [King-Phisher](https://github.com/CrimsonForge-io/king-phisher) - Phishing campaign toolkit for authorised penetration tests: templates, landing pages, mail delivery and reporting.
- [CredSniper](https://github.com/ustayready/CredSniper) - Flask-based phishing framework that clones login pages and captures credentials plus second-factor codes and cookies.
- [EvilGoPhish](https://github.com/fin3ss3g0d/evilgophish) - Combines evilginx3 and gophish to run phishing campaigns that capture credentials and session tokens, bypassing MFA.
- [hashID](https://github.com/psypanda/hashID) - Identifies the type of a hash from its format and length, listing likely algorithms and matching Hashcat modes.
- [Firmware Analysis Toolkit](https://github.com/attify/firmware-analysis-toolkit) - Firmware security research platform combining binary analysis, taint tracing and emulation for IoT and embedded devices.
- [EMBA](https://github.com/e-m-b-a/emba) - Firmware security analyzer that unpacks images, detects binaries and checks for weak configurations and known vulnerabilities.
- [ConfuserEx](https://github.com/mkaring/ConfuserEx) - Open-source protector and obfuscator for .NET applications, used to test how well a tool resists reverse engineering.
- [arpspoof](https://github.com/alandau/arpspoof) - Simple ARP spoofer for Windows that redirects traffic through the attacker machine for local network interception.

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
