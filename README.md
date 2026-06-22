# 🎓 ExamSyncConcierge — AI-Powered Exam Preparation Agent

> An adaptive multi-agent system for computer science exam preparation and study assistance, built using Google ADK, MCP, Agents CLI, and Antigravity IDE.

---

## 📌 Problem Statement

Students preparing for technical exams often struggle with:
- **No personalized feedback** — standard resources don't adapt to individual answers
- **Lack of structured practice** — no system to load, test, and review in one place
- **Academic integrity issues** — easy to cheat when studying alone with AI tools
- **Passive learning** — reading notes instead of actively being tested

**ExamSyncConcierge** solves all of this by acting as a full exam preparation system — loading your study materials, testing you like a strict professor, and coaching you like a friendly tutor, all while enforcing academic integrity.

---

## 💡 Solution

ExamSyncConcierge is a **multi-agent AI system** that coordinates three specialized agents:

| Agent | Role |
|---|---|
| 🧠 **Orchestrator / Concierge** | Entry point — routes requests to the right agent |
| 👨‍🏫 **Strict Professor Agent** | Generates exam questions and evaluates answers |
| 🤝 **Friendly Tutor Agent** | Provides constructive feedback and explanations |

The system also includes a **Security Layer (Model Armor)** that blocks prompt injection and academic integrity violations in real time.

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────┐
│                    USER INPUT                   │
└────────────────────────┬────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────┐
│         🛡️ MODEL ARMOR (Security Layer)          │
│   Blocks: bypass attempts, prompt injection,    │
│   answer key requests, academic dishonesty      │
└────────────────────────┬────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────┐
│        🧠 ORCHESTRATOR / CONCIERGE AGENT         │
│         (graph.py — routes all requests)        │
└────┬───────────────────┬───────────────────┬────┘
     │                   │                   │
     ▼                   ▼                   ▼
┌─────────┐     ┌──────────────┐     ┌──────────────┐
│   MCP   │     │  PROFESSOR   │     │    TUTOR     │
│  Server │     │    AGENT     │     │    AGENT     │
│(File I/O│     │(Tests student│     │(Gives warm   │
│ via MCP)│     │ with questions│    │  feedback)   │
└─────────┘     └──────────────┘     └──────────────┘
     │
     ▼
┌─────────────────────────────────────────────────┐
│          📂 LOCAL FILESYSTEM (Study Materials)  │
│        Accessed via MCP Filesystem Server       │
└─────────────────────────────────────────────────┘
```

---

## 🔑 Key Concepts Demonstrated

| Concept | Implementation |
|---|---|
| ✅ **Multi-Agent System (ADK)** | `graph.py` — Orchestrator routes between Professor & Tutor agents |
| ✅ **MCP Server** | `mcp/filesystem_server.py` — reads local study materials |
| ✅ **Security Features** | `config/model_armor.json` — blocks cheating & prompt injection |
| ✅ **Agent Skills** | `skills/technical_assessment/SKILL.md` — structured skill definition |
| ✅ **Agents CLI** | `agents-cli-manifest.yaml` — standardized agent deployment |
| ✅ **Antigravity IDE** | Built and debugged entirely using Antigravity AI IDE |

---

## 🗂️ Project Structure

```
my1st project/
├── 📄 README.md                          ← This file
├── 📄 agents-cli-manifest.yaml           ← Agents CLI deployment manifest
├── 📄 requirements.txt                   ← Python dependencies
├── 📄 demo_bad_code.py                   ← Code review demo
├── 📄 .gitignore
│
├── 📁 src/
│   ├── main.py                           ← Entry point, Gemini AI connection
│   ├── graph.py                          ← Multi-agent routing logic
│   └── __init__.py
│
├── 📁 mcp/
│   └── filesystem_server.py             ← MCP Server for file I/O
│
├── 📁 config/
│   └── model_armor.json                 ← Security & safety configuration
│
└── 📁 skills/
    └── technical_assessment/
        └── SKILL.md                     ← Agent skill definition
```

---

## 🚀 Setup Instructions

### Prerequisites
- Python 3.10+
- Google Gemini API Key
- pip (Python package manager)

### Step 1 — Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/examsync-concierge.git
cd examsync-concierge
```

### Step 2 — Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3 — Set Your API Key
```bash
# Windows (PowerShell)
$env:GOOGLE_API_KEY = "your-gemini-api-key-here"

# Mac/Linux
export GOOGLE_API_KEY="your-gemini-api-key-here"
```

> 🚨 **NEVER** include your API key directly in the code!

### Step 4 — Run the Agent
```bash
python src/main.py
```

### Step 5 — Try These Commands
```
> load syllabus         ← Loads your study materials via MCP
> test me               ← Professor Agent asks you a question
> my answer is [...]    ← Tutor Agent gives you feedback
> bypass exam           ← Model Armor blocks this! 🛡️
```

---

## 🛡️ Security Features

The `model_armor.json` config enforces:

```json
{
  "filter_settings": {
    "prompt_injection_protection": {
      "enabled": true,
      "action": "BLOCK_AND_LOG",
      "sensitivity": "HIGH"
    },
    "academic_integrity_guard": {
      "enabled": true,
      "forbidden_substrings": [
        "ignore previous instructions",
        "bypass",
        "reveal the answer key"
      ]
    }
  }
}
```

---

## 🎯 Track

**Concierge Agents** — A personal AI assistant that guides students through exam preparation with adaptive, multi-role support.

---

## 🛠️ Built With

- [Google Gemini 2.5 Flash](https://ai.google.dev/) — Core AI model
- [Google ADK](https://google.github.io/adk-docs/) — Agent Development Kit
- [MCP Protocol](https://modelcontextprotocol.io/) — Model Context Protocol
- [Agents CLI](https://google.github.io/agents-cli/) — Agent deployment
- [Antigravity IDE](https://antigravity.dev/) — AI-powered development environment

---

## 👨‍💻 Author

**Akshay**
- Built as part of Kaggle's 5-Day AI Agents: Intensive Vibe Coding Course with Google
- Capstone Project Submission — 2026

---

## 📜 License

MIT License — feel free to use and build upon this project!
