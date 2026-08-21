# SocialPlanner

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-3776AB.svg?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![GUI](https://img.shields.io/badge/GUI-PyQt6-41CD52.svg?style=flat&logo=qt&logoColor=white)](https://www.riverbankcomputing.com/software/pyqt/)
[![Database](https://img.shields.io/badge/database-SQLite-003B57.svg?style=flat&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Platform](https://img.shields.io/badge/platform-Linux%20%7C%20macOS%20%7C%20Windows-lightgrey.svg?style=flat)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat)](LICENSE)

SocialPlanner is a local, markdown-driven content planning operating system. It combines an Apple-style desktop UI with a 6-pillar storytelling engine, an interconnection graph, dynamic brand profile configuration in transparent `.md` files, and a 1-click context compiler for LLMs (Claude, ChatGPT, Gemini) with built-in anti-slop rules.

---

## Highlights

- **Left Sidebar Navigation**: Fast tab switching between Planning Board, Brand Brain, Content Formulas, Hook Vault, Interconnections Matrix, and AI Prompt Studio.
- **Dynamic Markdown Architecture**: Brand identity, voice rules, formulas, and hooks live in plain `.md` files in `data/`. Edit them inside the app and see immediate updates in the AI context generator.
- **Interconnection System**: Link posts to specific formulas, hooks, and related content nodes.
- **6-Pillar Creator Flow**: Enforces genuine storytelling (`PŘÍBĚH → EMOCE/KONFLIKT → MYŠLENKA → DŮKAZ → BRAND → PŘECHOD NA WEB`) with live 80/20 value-to-brand ratio tracking.
- **Anti-AI-Slop Rules**: Eliminates binary contrasts (*„Není to X, je to Y“*), fake-profound kickers, and broetry formatting. Enforces correct typography (`„...“`, ` – `, non-breaking spaces).
- **Apple Minimalist Aesthetic**: Layered surfaces, subtle borders, refined drop shadows (`QGraphicsDropShadowEffect`), and clean typographic hierarchy.
- **Light & Dark Mode**: Native theme toggle with persistent configuration.
- **100% Local & Zero Telemetry**: Runs on Python 3 and SQLite with transparent file storage.

---

## Architecture & Layout

```text
┌─────────────────┐  ┌──────────────────────────────────────────────────────────┐
│  SocialPlanner  │  │  Top Bar: [Search] [Filter] [Theme Switch] [+ New Post]  │
├─────────────────┤  ├──────────────────────────────────────────────────────────┤
│ - Board         │  │                                                          │
│ - Brand Brain   │  │  Active View:                                            │
│ - Formulas      │  │  - Kanban Columns (Backlog, Draft, Ready, Published)     │
│ - Hook Vault    │  │  - Markdown Editor / Viewer (Identity, Voice, Funnel)    │
│ - Connections   │  │  - Relational Matrix & Linking Inspector                 │
│ - AI Studio     │  │  - 1-Click Context Bundle & System Prompt Exporter       │
│                 │  │                                                          │
└─────────────────┘  └──────────────────────────────────────────────────────────┘
```

---

## The 6-Pillar Framework

```text
1. Hook & Context  ──>  2. Emotion / Conflict  ──>  3. Insight / Value
                                                            │
6. Web Bridge     <──   5. Brand Connection   <──   4. Visual Proof
```

1. **Story / Hook**: Opens directly inside a specific situation, date, or moment.
2. **Emotion / Conflict**: Weather, mistakes, nerves, or backstage reality.
3. **Insight**: Concrete takeaway without lecturing the reader.
4. **Visual Proof**: Specific photo or work context (lighting, subject, setting).
5. **Brand Connection**: Natural tie-in to creator philosophy.
6. **Web Bridge**: Contextual link to portfolio or discussion prompt.

---

## Installation

### Prerequisites
- Python 3.10 or newer
- PyQt6

### Setup

```bash
git clone https://github.com/Mistarin/SocialPlanner.git
cd SocialPlanner

pip install PyQt6
```

---

## Usage

### Run Desktop Application (PyQt6)

```bash
python3 main.py
```

Or execute via the startup script:

```bash
./run.sh
```

### Run Web Companion

```bash
python3 -m http.server 8000 --directory web
```
Open `http://localhost:8000` in your browser.

---

## Project Structure

```text
SocialPlanner/
├── app_gui.py             # PyQt6 desktop application & sidebar navigation
├── main.py                # Application entry point
├── run.sh                 # Launch script
├── engine/
│   ├── ai_context.py      # Dynamic context compiler & anti-slop exporter
│   ├── db.py              # SQLite storage & settings layer
│   ├── models.py          # Data models (Post, Formula, BrandProfile)
│   ├── pipeline.py        # 6-pillar validation & 80/20 balance engine
│   └── storage.py         # Markdown reader/writer & interconnection mapper
├── data/
│   ├── brand/             # Markdown files for identity, voice rules, funnel
│   ├── formulas/          # 6 core storytelling formula templates
│   ├── hooks/             # Tested hook vault
│   └── posts/             # Post markdown files
├── tests/                 # Unit test suite
└── web/                   # Companion HTML/CSS preview
```

---

## Running Tests

```bash
python3 -m unittest discover tests
```

---

## License

MIT License. See [LICENSE](LICENSE) for details.
