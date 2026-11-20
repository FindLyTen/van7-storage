# VAN7 Storage

![Catalog banner](assets/banner.svg)

Public catalog of **2,860 tools** across **122 categories** for AI agents and automation.

![Items](https://img.shields.io/badge/items-2860-blue) ![Categories](https://img.shields.io/badge/categories-122-green) ![No login](https://img.shields.io/badge/no%20login-needed-brightgreen) ![AI-readable](https://img.shields.io/badge/AI--readable-JSON-blue)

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
| ⚙️ [Automation](catalog/auto.md) | Automation, browsers, self-hosted tools and scraping. | 148 | 6 | [catalog/auto.md](catalog/auto.md) | [catalog/auto.json](catalog/auto.json) |
| 💼 [Business](catalog/biz.md) | Business, crypto, payments, trading, marketing and jobs. | 279 | 10 | [catalog/biz.md](catalog/biz.md) | [catalog/biz.json](catalog/biz.json) |
| 💬 [Communications](catalog/chat.md) | Messengers, clients, mailing, bots and temporary email. | 82 | 6 | [catalog/chat.md](catalog/chat.md) | [catalog/chat.json](catalog/chat.json) |
| 🎨 [Design](catalog/design.md) | 3D, animations, fonts, icons, maps and UI tools. | 132 | 7 | [catalog/design.md](catalog/design.md) | [catalog/design.json](catalog/design.json) |
| 💻 [Development](catalog/dev.md) | Development tools, APIs, editors, package managers and terminals. | 219 | 7 | [catalog/dev.md](catalog/dev.md) | [catalog/dev.json](catalog/dev.json) |
| 📱 [Devices](catalog/devices.md) | Android, emulators, operating systems and VMs. | 75 | 4 | [catalog/devices.md](catalog/devices.md) | [catalog/devices.json](catalog/devices.json) |
| 🎮 [Games](catalog/games.md) | Game claimers, libraries, mods and servers. | 52 | 4 | [catalog/games.md](catalog/games.md) | [catalog/games.json](catalog/games.json) |
| 🛡️ [Hacking](catalog/hack.md) | Security, penetration testing and defensive tools. | 335 | 6 | [catalog/hack.md](catalog/hack.md) | [catalog/hack.json](catalog/hack.json) |
| 🖥️ [Infrastructure](catalog/infra.md) | Cloud, databases, hosting, monitoring and VPS tools. | 226 | 6 | [catalog/infra.md](catalog/infra.md) | [catalog/infra.json](catalog/infra.json) |
| 📚 [Knowledge](catalog/edu.md) | Knowledge, courses, research, libraries and collections. | 111 | 6 | [catalog/edu.md](catalog/edu.md) | [catalog/edu.json](catalog/edu.json) |
| 🌍 [Life](catalog/life.md) | Moldova, sports and travel tools. | 35 | 3 | [catalog/life.md](catalog/life.md) | [catalog/life.json](catalog/life.json) |
| 🎬 [Media](catalog/media.md) | Images, OCR, video editing, compression and downloads. | 93 | 5 | [catalog/media.md](catalog/media.md) | [catalog/media.json](catalog/media.json) |
| 📡 [Networks & Hardware](catalog/net.md) | Networks, hardware monitoring, remote access and Wi-Fi tools. | 99 | 4 | [catalog/net.md](catalog/net.md) | [catalog/net.json](catalog/net.json) |
| 🕵️ [OSINT](catalog/osint.md) | Open-source intelligence and reconnaissance tools. | 150 | 12 | [catalog/osint.md](catalog/osint.md) | [catalog/osint.json](catalog/osint.json) |
| 🪟 [Windows](catalog/win.md) | Windows activators, cleanup and tuning tools. | 26 | 3 | [catalog/win.md](catalog/win.md) | [catalog/win.json](catalog/win.json) |


## Top subcategories

[AI Agents / AI & Agents](catalog/ai.md#ai-agents) (173) · [API & MCP / AI & Agents](catalog/ai.md#api--mcp) (153) · [Pentest / Hacking](catalog/hack.md#pentest) (143) · [Defense / Hacking](catalog/hack.md#defense) (124) · [Skills / AI & Agents](catalog/ai.md#skills) (99) · [Developer Tools / Development](catalog/dev.md#developer-tools) (91) · [Trading / Business](catalog/biz.md#trading) (89) · [Editors / Development](catalog/dev.md#editors) (70) · [Cloud / Infrastructure](catalog/infra.md#cloud) (68) · [Marketing & SEO / Business](catalog/biz.md#marketing--seo) (67) · [Monitoring / Infrastructure](catalog/infra.md#monitoring) (62) · [Traffic & Firewall / Networks & Hardware](catalog/net.md#traffic--firewall) (59)

## Recently added

- [pestudio](https://www.winitor.com) - Static analysis tool for Windows executables: imports, strings, resources, entropy and indicators of malicious behaviour.
- [PE-bear](https://github.com/hasherezade/pe-bear) - Portable Executable reversing tool with a friendly GUI for inspecting headers, sections and imports of Windows binaries.
- [CFF Explorer](https://ntcore.com/explorer-suite) - Suite for editing PE files: inspect and modify headers, imports, resources and .NET metadata of Windows executables.
- [Xplico](https://www.xplico.org) - Network forensic analysis tool that reconstructs emails, HTTP, VoIP and other protocols from captured pcap files.
- [Spokeo](https://www.spokeo.com) - People search engine that links a name, phone, email or address to public records, profiles and contact details.
- [Pipl](https://pipl.com) - Identity resolution service that turns fragmented data into profiles for fraud prevention and investigations.
- [WHOIS](https://who.is) - Domain lookup service showing registration data, RDAP records, DNS, hosting and ownership history for any domain.
- [GeoSpy](https://geospy.ai) - AI photo geolocation that estimates where an image was taken, used by investigators and analysts to place pictures.
- [EPIEOS](https://epieos.com/) - Email and phone OSINT: reveals linked Google account data, reviews, calendars and breaches for an address.
- [BreachDirectory](https://breachdirectory.org/) - Checks whether an email, username or phone appears in known data breaches and shows which leaked fields are exposed.
- [That's Them](https://thatsthem.com/) - Free people search by name, phone, email or address, returning public records, addresses and related profiles.
- [osint.rocks](https://osint.rocks/) - Collection of OSINT lookup tools in one page: email, phone, username, domain and image queries.
- [UserSearch](https://usersearch.org/) - Searches a username across hundreds of social networks, forums and dating sites and shows where the account exists.
- [Intelius](https://www.intelius.com/) - People search service with background reports, phone and address history and public record lookups.
- [TruePeopleSearch](https://www.truepeoplesearch.com/) - Free US people search by name, phone or address with relatives, past addresses and public record links.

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
