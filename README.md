# VAN7 Storage

![Catalog banner](assets/banner.svg)

Public catalog of **2,579 tools** across **122 categories** for AI agents and automation.

![Items](https://img.shields.io/badge/items-2579-blue) ![Categories](https://img.shields.io/badge/categories-122-green) ![No login](https://img.shields.io/badge/no%20login-needed-brightgreen) ![AI-readable](https://img.shields.io/badge/AI--readable-JSON-blue)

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
| 🤖 [AI & Agents](catalog/ai.md) | AI models, agents, APIs, MCP servers and agentic toolkits. | 762 | 14 | [catalog/ai.md](catalog/ai.md) | [catalog/ai.json](catalog/ai.json) |
| ⚙️ [Automation](catalog/auto.md) | Automation, browsers, self-hosted tools and scraping. | 133 | 6 | [catalog/auto.md](catalog/auto.md) | [catalog/auto.json](catalog/auto.json) |
| 💼 [Business](catalog/biz.md) | Business, crypto, payments, trading, marketing and jobs. | 267 | 10 | [catalog/biz.md](catalog/biz.md) | [catalog/biz.json](catalog/biz.json) |
| 💬 [Communications](catalog/chat.md) | Messengers, clients, mailing, bots and temporary email. | 80 | 6 | [catalog/chat.md](catalog/chat.md) | [catalog/chat.json](catalog/chat.json) |
| 🎨 [Design](catalog/design.md) | 3D, animations, fonts, icons, maps and UI tools. | 132 | 7 | [catalog/design.md](catalog/design.md) | [catalog/design.json](catalog/design.json) |
| 💻 [Development](catalog/dev.md) | Development tools, APIs, editors, package managers and terminals. | 207 | 7 | [catalog/dev.md](catalog/dev.md) | [catalog/dev.json](catalog/dev.json) |
| 📱 [Devices](catalog/devices.md) | Android, emulators, operating systems and VMs. | 73 | 4 | [catalog/devices.md](catalog/devices.md) | [catalog/devices.json](catalog/devices.json) |
| 🎮 [Games](catalog/games.md) | Game claimers, libraries, mods and servers. | 52 | 4 | [catalog/games.md](catalog/games.md) | [catalog/games.json](catalog/games.json) |
| 🛡️ [Hacking](catalog/hack.md) | Security, penetration testing and defensive tools. | 194 | 6 | [catalog/hack.md](catalog/hack.md) | [catalog/hack.json](catalog/hack.json) |
| 🖥️ [Infrastructure](catalog/infra.md) | Cloud, databases, hosting, monitoring and VPS tools. | 219 | 6 | [catalog/infra.md](catalog/infra.md) | [catalog/infra.json](catalog/infra.json) |
| 📚 [Knowledge](catalog/edu.md) | Knowledge, courses, research, libraries and collections. | 108 | 6 | [catalog/edu.md](catalog/edu.md) | [catalog/edu.json](catalog/edu.json) |
| 🌍 [Life](catalog/life.md) | Moldova, sports and travel tools. | 35 | 3 | [catalog/life.md](catalog/life.md) | [catalog/life.json](catalog/life.json) |
| 🎬 [Media](catalog/media.md) | Images, OCR, video editing, compression and downloads. | 83 | 5 | [catalog/media.md](catalog/media.md) | [catalog/media.json](catalog/media.json) |
| 📡 [Networks & Hardware](catalog/net.md) | Networks, hardware monitoring, remote access and Wi-Fi tools. | 88 | 4 | [catalog/net.md](catalog/net.md) | [catalog/net.json](catalog/net.json) |
| 🕵️ [OSINT](catalog/osint.md) | Open-source intelligence and reconnaissance tools. | 120 | 12 | [catalog/osint.md](catalog/osint.md) | [catalog/osint.json](catalog/osint.json) |
| 🪟 [Windows](catalog/win.md) | Windows activators, cleanup and tuning tools. | 26 | 3 | [catalog/win.md](catalog/win.md) | [catalog/win.json](catalog/win.json) |


## Top subcategories

[AI Agents / AI & Agents](catalog/ai.md#ai-agents) (167) · [API & MCP / AI & Agents](catalog/ai.md#api--mcp) (150) · [Defense / Hacking](catalog/hack.md#defense) (113) · [Skills / AI & Agents](catalog/ai.md#skills) (99) · [Trading / Business](catalog/biz.md#trading) (89) · [Developer Tools / Development](catalog/dev.md#developer-tools) (83) · [Editors / Development](catalog/dev.md#editors) (66) · [Marketing & SEO / Business](catalog/biz.md#marketing--seo) (64) · [Cloud / Infrastructure](catalog/infra.md#cloud) (63) · [Monitoring / Infrastructure](catalog/infra.md#monitoring) (62) · [Traffic & Firewall / Networks & Hardware](catalog/net.md#traffic--firewall) (56) · [Self-hosted Tools / Automation](catalog/auto.md#self-hosted-tools) (53)

## Recently added

- [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/) - Classic Python library for parsing HTML and XML: navigates, searches and extracts data from markup, forgiving of broken pages.
- [Diffbot](https://www.diffbot.com/) - Knowledge-graph and extraction API: turns web pages into structured article, product, person and company data at scale.
- [Amazon Textract](https://aws.amazon.com/textract/) - AWS OCR service that extracts text, forms and tables from scanned documents and PDFs, with queries and signature detection.
- [Apache Tika](https://tika.apache.org/) - Content detection and extraction toolkit: pulls text and metadata out of 1000+ file formats such as PDF, Office, images and archives.
- [Gradio](https://github.com/gradio-app/gradio) - Build and share machine learning apps in Python: turn a function into a web UI with inputs, outputs and sharing links; the standard for model demos.
- [PEFT](https://github.com/huggingface/peft) - Parameter-efficient fine-tuning library: LoRA, QLoRA, adapters and prompt tuning that train large models on small GPUs while keeping quality.
- [Accelerate](https://github.com/huggingface/accelerate) - Launch, train and run PyTorch models on any device or distributed setup: mixed precision including fp8, FSDP and DeepSpeed with minimal code changes.
- [HF Datasets](https://github.com/huggingface/datasets) - Library and hub of ready-to-use datasets for AI models, with fast memory-mapped loading, streaming and efficient data manipulation tools.
- [Tokenizers](https://github.com/huggingface/tokenizers) - Fast state-of-the-art tokenizers for research and production: BPE, WordPiece and Unigram implementations in Rust with Python bindings.
- [LeRobot](https://github.com/huggingface/lerobot) - End-to-end learning for real-world robotics: datasets, pretrained policies, simulation environments and hardware integrations to make robot AI accessible.
- [Candle](https://github.com/huggingface/candle) - Minimalist ML framework for Rust: run models like LLMs, Whisper and image pipelines natively with GPU support and no Python runtime.
- [Lighteval](https://github.com/huggingface/lighteval) - All-in-one toolkit for evaluating LLMs across multiple backends with reproducible benchmark suites and custom task definitions.
- [hf CLI](https://github.com/huggingface/huggingface_hub) - Official CLI and Python client for the Hugging Face Hub: download and upload models and datasets, manage repos, spaces and cache from the terminal.
- [HF Inference Providers](https://huggingface.co/docs/inference-providers) - One API for inference across many providers on the Hugging Face Hub: route requests to the cheapest or fastest backend with a single token.
- [HF Jobs](https://huggingface.co/docs/huggingface_hub/guides/jobs) - Run scripts and batch jobs on Hugging Face infrastructure with managed GPUs: schedule training, evaluation or data jobs without own servers.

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
