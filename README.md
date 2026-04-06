# 🔋 Battery Management AI Agent

A lightweight AI-powered agent that analyzes your device's battery level and intelligently recommends an action mode — powered by LangChain and OpenAI's GPT-4o Mini.

---

## 📖 Overview

This project demonstrates a simple **Agentic AI** pattern using [LangChain](https://www.langchain.com/) and [OpenAI](https://platform.openai.com/). Given a battery percentage as input, the agent decides which power mode to activate and explains its reasoning.

### Decision Modes

| Battery Level | Mode |
|---|---|
| High | `NORMAL` |
| Medium | `SAVE_MODE` |
| Low / Critical | `EMERGENCY_MODE` |

---

## 🗂️ Project Structure

```
agenticai/
├── main.py          # Entry point — instantiates and runs the agent
├── agent.py         # Core BatteryAgent class using LangChain + OpenAI
├── prompt.py        # System prompt that defines the agent's behaviour
├── tools.py         # Helper utility for formatting battery messages
├── config.py        # API key configuration
└── Requirements.txt # Python dependencies
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd agenticai
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install langchain openai
```

> **Note:** Update `Requirements.txt` with your pinned versions after installation:
> ```bash
> pip freeze > Requirements.txt
> ```

### 4. Configure your API key

Open `config.py` and replace the placeholder with your actual OpenAI API key:

```python
# config.py
open_api_key = "sk-..."
```

> ⚠️ **Security tip:** Avoid committing your API key. Consider using environment variables or a `.env` file instead:
> ```python
> import os
> open_api_key = os.getenv("OPENAI_API_KEY")
> ```

---

## 🚀 Usage

Run the agent from the project root:

```bash
python main.py
```

You will be prompted to enter a battery percentage:

```
enter percentage: 15
```

The agent will then respond with a recommended mode and its reasoning:

```
🤖 Agent Decision:

EMERGENCY_MODE — Battery is critically low at 15%. 
Immediate action recommended: close non-essential apps, 
enable battery saver, and find a charger.
```

---

## 🧰 Tech Stack

| Tool | Purpose |
|---|---|
| [LangChain](https://www.langchain.com/) | Agent orchestration & LLM abstraction |
| [OpenAI GPT-4o Mini](https://platform.openai.com/) | Language model for decision-making |
| Python 3.8+ | Core runtime |

---

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or submit pull requests to improve the agent's logic, add new tools, or extend it to support real-time battery monitoring.

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
