# 🧠 Agent Mem

> A research agent that actually *remembers you*.

Most AI agents wake up with amnesia every single session. You tell them your name, your preferences, your ongoing projects — and the moment the chat ends, poof, it's gone. **Agent Mem** fixes that.

This is a deep research agent built on [`deepagents`](https://github.com/langchain-ai/deepagents) that reads and writes its own memory to disk. Ask it to research something today, come back tomorrow, and it'll still know who you are — because it wrote that down last time.

---

## ✨ What it does

- 🔍 **Researches like a pro** — uses [Tavily](https://tavily.com) web search to dig up real, current information instead of guessing from stale training data.
- 📝 **Writes polished reports** — not just a wall of search results, but an actual synthesized answer.
- 🧠 **Remembers across sessions** — persists notes to a real file (`agent_memory/AGENTS.md`) on disk, so context survives restarts.
- ⚡ **Powered by Gemini 2.5 Flash** — fast, cheap, and capable enough for iterative research loops.
- 🗂️ **Smart memory routing** — everyday conversation stays ephemeral (in-thread state), while anything filed under `/memories/` gets durably written to your filesystem.

---

## 🏗️ How it works

The magic is in how memory is wired up using `deepagents`' `CompositeBackend`:

```python
backend=CompositeBackend(
    default=StateBackend(),         # regular chat stays in-thread, nothing saved
    routes={
        "/memories/": FilesystemBackend(
            root_dir="./agent_memory",  # a real folder, right next to your code
            virtual_mode=True,
        ),
    },
)
```

Think of it like a librarian with two desks:

| Path | Backend | Lifespan |
|------|---------|----------|
| everything else | `StateBackend` | 🫧 gone when the thread ends |
| `/memories/*` | `FilesystemBackend` | 💾 written to disk, survives forever |

The agent is told at boot to check `/memories/AGENTS.md` — a living notes file where it jots down things like your name, preferences, and anything worth remembering for next time.

```
agent_memory/
└── AGENTS.md   # the agent's diary about you
```

---

## 🚀 Getting started

### 1. Install dependencies

This project uses [`uv`](https://docs.astral.sh/uv/) for fast, reproducible Python environments.

```bash
uv sync
```

Requires **Python 3.14+** (see `.python-version`).

### 2. Set up your secrets

Create a `.env` file in the project root:

```bash
GOOGLE_API_KEY=your-gemini-api-key
TAVILY_API_KEY=your-tavily-api-key
```

### 3. Run the agent

```bash
uv run agent.py
```

By default it'll fire off a test message ("Hey what's my name") and stream the response straight to your terminal — a quick way to prove memory is actually working.

---

## 🧰 Project layout

```
Agent_mem/
├── agent.py          # agent definition + entrypoint
├── tools.py          # tavily_search + a tidy stream-printer
├── agent_memory/
│   └── AGENTS.md      # persistent memory file (the agent writes here)
├── pyproject.toml    # deps, managed by uv
└── uv.lock
```

---

## 🛠️ Tools available to the agent

| Tool | What it's for |
|------|----------------|
| `tavily_search` | Searches the live web — general, news, or finance topics — with configurable result count and raw content inclusion |
| `print_clean` | Nicely formats streamed agent messages, handling both plain-string and structured (Gemini-style) content blocks |

---

## 🔮 Ideas for where this could go

- Give it more tools (calendars, notion pages, code search — the `notion-client` dependency is already sitting in `pyproject.toml` waiting to be used 👀)
- Swap in a different model provider — the `deepagents` abstraction makes this close to a one-line change
- Add a proper CLI or chat loop instead of the single hardcoded test prompt
- Let the agent maintain multiple memory files (per-project, per-topic) instead of one big notebook

---

## 📄 License

No license file yet — treat this as a personal / experimental project until one is added.
