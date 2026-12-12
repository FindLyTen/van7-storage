# VAN7 Storage

![Catalog banner](assets/banner.svg)

Public catalog of **3,110 tools** across **122 categories** for AI agents and automation.

![Items](https://img.shields.io/badge/items-3110-blue) ![Categories](https://img.shields.io/badge/categories-122-green) ![No login](https://img.shields.io/badge/no%20login-needed-brightgreen) ![AI-readable](https://img.shields.io/badge/AI--readable-JSON-blue)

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
| 🤖 [AI & Agents](catalog/ai.md) | AI models, agents, APIs, MCP servers and agentic toolkits. | 817 | 14 | [catalog/ai.md](catalog/ai.md) | [catalog/ai.json](catalog/ai.json) |
| ⚙️ [Automation](catalog/auto.md) | Automation, browsers, self-hosted tools and scraping. | 154 | 6 | [catalog/auto.md](catalog/auto.md) | [catalog/auto.json](catalog/auto.json) |
| 💼 [Business](catalog/biz.md) | Business, crypto, payments, trading, marketing and jobs. | 329 | 10 | [catalog/biz.md](catalog/biz.md) | [catalog/biz.json](catalog/biz.json) |
| 💬 [Communications](catalog/chat.md) | Messengers, clients, mailing, bots and temporary email. | 87 | 6 | [catalog/chat.md](catalog/chat.md) | [catalog/chat.json](catalog/chat.json) |
| 🎨 [Design](catalog/design.md) | 3D, animations, fonts, icons, maps and UI tools. | 134 | 7 | [catalog/design.md](catalog/design.md) | [catalog/design.json](catalog/design.json) |
| 💻 [Development](catalog/dev.md) | Development tools, APIs, editors, package managers and terminals. | 223 | 7 | [catalog/dev.md](catalog/dev.md) | [catalog/dev.json](catalog/dev.json) |
| 📱 [Devices](catalog/devices.md) | Android, emulators, operating systems and VMs. | 80 | 4 | [catalog/devices.md](catalog/devices.md) | [catalog/devices.json](catalog/devices.json) |
| 🎮 [Games](catalog/games.md) | Game claimers, libraries, mods and servers. | 54 | 4 | [catalog/games.md](catalog/games.md) | [catalog/games.json](catalog/games.json) |
| 🛡️ [Hacking](catalog/hack.md) | Security, penetration testing and defensive tools. | 340 | 6 | [catalog/hack.md](catalog/hack.md) | [catalog/hack.json](catalog/hack.json) |
| 🖥️ [Infrastructure](catalog/infra.md) | Cloud, databases, hosting, monitoring and VPS tools. | 227 | 6 | [catalog/infra.md](catalog/infra.md) | [catalog/infra.json](catalog/infra.json) |
| 📚 [Knowledge](catalog/edu.md) | Knowledge, courses, research, libraries and collections. | 223 | 6 | [catalog/edu.md](catalog/edu.md) | [catalog/edu.json](catalog/edu.json) |
| 🌍 [Life](catalog/life.md) | Moldova, sports and travel tools. | 35 | 3 | [catalog/life.md](catalog/life.md) | [catalog/life.json](catalog/life.json) |
| 🎬 [Media](catalog/media.md) | Images, OCR, video editing, compression and downloads. | 98 | 5 | [catalog/media.md](catalog/media.md) | [catalog/media.json](catalog/media.json) |
| 📡 [Networks & Hardware](catalog/net.md) | Networks, hardware monitoring, remote access and Wi-Fi tools. | 109 | 4 | [catalog/net.md](catalog/net.md) | [catalog/net.json](catalog/net.json) |
| 🕵️ [OSINT](catalog/osint.md) | Open-source intelligence and reconnaissance tools. | 158 | 12 | [catalog/osint.md](catalog/osint.md) | [catalog/osint.json](catalog/osint.json) |
| 🪟 [Windows](catalog/win.md) | Windows activators, cleanup and tuning tools. | 42 | 3 | [catalog/win.md](catalog/win.md) | [catalog/win.json](catalog/win.json) |


## Top subcategories

[AI Agents / AI & Agents](catalog/ai.md#ai-agents) (175) · [API & MCP / AI & Agents](catalog/ai.md#api--mcp) (154) · [Pentest / Hacking](catalog/hack.md#pentest) (146) · [Courses / Knowledge](catalog/edu.md#courses) (132) · [Defense / Hacking](catalog/hack.md#defense) (124) · [Skills / AI & Agents](catalog/ai.md#skills) (106) · [Trading / Business](catalog/biz.md#trading) (105) · [Developer Tools / Development](catalog/dev.md#developer-tools) (93) · [Editors / Development](catalog/dev.md#editors) (70) · [Cloud / Infrastructure](catalog/infra.md#cloud) (69) · [Traffic & Firewall / Networks & Hardware](catalog/net.md#traffic--firewall) (68) · [Marketing & SEO / Business](catalog/biz.md#marketing--seo) (68)

## Recently added

- [NVIDIA Deep Learning Institute](https://www.nvidia.com/en-us/training/self-paced-courses/) - NVIDIA Deep Learning Institute: free short courses from NVIDIA on agentic AI, robotics and Omniverse, 1 to 4 hours each; the GPU company's own training.
- [Practical Deep Learning for Coders](https://course.fast.ai/) - A free course designed for people with some coding experience, who want to learn how to apply deep learning and machine learning to practical problems.
- [VisuAlgo](https://visualgo.net/en/sorting) - VisuAlgo: algorithms run step by step visually - sorting, graphs, trees and more - with your own input; built by a professor at NUS.
- [Learn Git Branching](https://learngitbranching.js.org/) - Learn Git Branching: interactive levels like a game where you type real git commands and watch the commit tree change live; finally makes branching click.
- [TensorFlow Playground](https://playground.tensorflow.org/) - TensorFlow Playground: add neurons, change the learning rate and watch a real neural network learn in your browser; by Google, you literally cannot break it.
- [CNN Explainer](https://poloclub.github.io/cnn-explainer/) - An interactive visualization system designed to help non-experts learn about Convolutional Neural Networks (CNNs).
- [Transformer Explainer](https://poloclub.github.io/transformer-explainer/) - An interactive visualization tool showing you how transformer models work in large language models (LLM) like GPT.
- [The Missing Semester](https://missing.csail.mit.edu/) - Master powerful tools that will make you a more productive computer scientist and programmer.
- [Full Stack Open](https://fullstackopen.com/en/) - Open online course on JavaScript based modern web development by University of Helsinki and Houston Inc.
- [NeetCode](https://neetcode.io/) - Practice coding interviews with structured courses, AI-assisted assessments, head-to-head Versus mode, and 1,000+ problems.
- [LLM Visualization](https://bbycroft.net/llm) - LLM Visualization: a 3D, step-by-step walkthrough of a real GPT - watch every layer turn text into the next word; LLMs finally make sense.
- [CodeCrafters](https://codecrafters.io/) - Build Redis, Git, SQLite, and more from scratch. Advanced programming challenges used by engineers at Google, OpenAI, and Vercel.
- [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) - Generative AI for Beginners: Microsoft's free 21-lesson GitHub course on building with generative AI, from prompts to responsible AI apps.
- [Anthropic Courses](https://github.com/anthropics/courses) - Anthropic Courses: Anthropic's own educational course notebooks on prompt engineering, tool use, RAG and building with the Claude API, runnable on GitHub.
- [LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) - Implement a ChatGPT-like LLM in PyTorch from scratch, step by step - rasbt/LLMs-from-scratch.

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

Last updated: 2026-12-12
