# SocialPlanner

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-3776AB.svg?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![GUI](https://img.shields.io/badge/GUI-PyQt6-41CD52.svg?style=flat&logo=qt&logoColor=white)](https://www.riverbankcomputing.com/software/pyqt/)
[![Database](https://img.shields.io/badge/database-SQLite-003B57.svg?style=flat&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Platform](https://img.shields.io/badge/platform-Linux%20%7C%20macOS%20%7C%20Windows-lightgrey.svg?style=flat)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat)](LICENSE)

Local content planning board and creator pipeline designed for **Martin Vision** ([martinvision.cz](https://martinvision.cz)). Built for crafting authentic Threads posts using a 6-pillar storytelling framework and local SQLite storage.

---

## What it does

SocialPlanner organizes social posts into a focused kanban workflow while enforcing clear storytelling rules:

- **6-Pillar Content Builder**: Guides you from hook to story, conflict, visual proof, brand connection, and website bridge.
- **80/20 Balance Inspector**: Live ratio tracking to keep 80% of the post focused on story value and 20% on brand/web transition.
- **Kanban Board**: Drag and drop cards across *Backlog*, *Draft*, *Ready*, and *Published* columns.
- **Prompt Generator**: Produces ready-to-run prompts for LLMs (Claude, ChatGPT, Gemini) using brand voice guidelines, 6 story formulas, and strict anti-slop rules.
- **Typography Engine**: Enforces Czech typography standards (`„...“`, ` – `, non-breaking spaces) and strips out broetry/AI cliches.
- **100% Local**: Runs natively on your machine with SQLite storage. No accounts, telemetry, or remote dependencies required.

---

## The 6-Pillar Framework

Every post follows a concrete narrative progression:

```text
1. Hook & Context  ──>  2. Emotion / Conflict  ──>  3. Insight / Value
                                                            │
6. Web Bridge     <──   5. Brand Connection   <──   4. Visual Proof
```

1. **Story / Hook**: Opens with a specific situation, date, or moment.
2. **Emotion / Conflict**: Weather, mistakes, nerves, or backstage reality.
3. **Insight**: What the moment taught you without lecturing the reader.
4. **Visual Proof**: Specific photo context (lighting, subject, setting).
5. **Brand Connection**: Direct tie-in to why Martin Vision works this way.
6. **Web Bridge**: Natural link to portfolio or discussion question.

---

## Installation

### Prerequisites
- Python 3.10 or newer
- PyQt6

### Setup

```bash
# Clone the repository
git clone https://github.com/Mistarin/SocialPlanner.git
cd SocialPlanner

# Install dependencies
pip install PyQt6
```

---

## Usage

### Run Native Desktop App (PyQt6)

```bash
python3 main.py
```

Or run via the shell script:

```bash
./run.sh
```

### Run Web Preview

SocialPlanner also includes a lightweight browser UI:

```bash
python3 -m http.server 8000 --directory web
```
Then open `http://localhost:8000` in your browser.

---

## Project Structure

```text
SocialPlanner/
├── app_gui.py             # PyQt6 desktop application & Kanban UI
├── main.py                # Entry point
├── run.sh                 # Launch script
├── engine/
│   ├── ai_context.py      # Prompt generator & anti-slop rules
│   ├── db.py              # SQLite storage layer
│   ├── models.py          # Post & Formula data models
│   ├── pipeline.py        # 6-pillar validation & 80/20 ratio engine
│   └── storage.py         # Markdown file reader (vaults, brand, formulas)
├── data/
│   ├── brand/             # Brand voice & funnel guidelines
│   ├── formulas/          # 6 content formula templates
│   ├── hooks/             # Tested hook vault
│   └── posts/             # Sample post markdown files
├── tests/                 # Unit test suite
└── web/                   # HTML/CSS browser preview
```

---

## Running Tests

```bash
python3 -m unittest discover tests
```

---

## License

MIT License. See [LICENSE](LICENSE) for details.
