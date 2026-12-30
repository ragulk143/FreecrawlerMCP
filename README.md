<div align="center">

# 🕷️ FreecrawlerMCP

**Turn any live website into clean Markdown or strict JSON for your AI agents—locally, privately, and for \$0.**
[![DOI](https://zenodo.org/badge/github/1512294170.svg)](https://doi.org/10.5281/zenodo.25653431)
[![M8ven Score](https://m8ven.ai/badge/mcp/ragulk143/freecrawlermcp)](https://m8ven.ai/mcp/ragulk143/freecrawlermcp?s=readme)
[![PyPI version](https://shields.io)](https://pypi.org)
[![Python 3.10+](https://shields.io)](https://python.org)
[![MCP v2](https://shields.io)](https://modelcontextprotocol.io)
[![Ollama](https://shields.io)](https://ollama.com)
[![License: MIT](https://shields.io)](https://opensource.org)


*A lightweight (< 15 MB), zero-API-key alternative to **Firecrawl** and **Jina Reader** powered by the Model Context Protocol and Ollama.*

</div>

---

## 💡 Why FreecrawlerMCP?

AI coding assistants and desktop agents (Claude Desktop, Cursor, Cline, OpenClaw) need live web context—reading documentation, checking changelogs, or extracting structured data. Commercial scraping APIs charge **\$16–\$99/month** and send your browsing data to third-party servers.

**FreecrawlerMCP** runs 100% on your machine:

| Feature | Commercial Web APIs | 🕷️ FreecrawlerMCP |
| :--- | :--- | :--- |
| **Monthly Cost** | \$16 – \$99 / mo | **\$0 (Forever Free)** |
| **API Keys Required** | Yes | **None** |
| **Privacy** | Cloud-processed | **100% Local via Ollama** |
| **Footprint** | Heavy SDKs / Cloud infra | **< 15 MB (Pure Python)** |
| **Model Setup** | Locked to vendor models | **Auto-detects your Ollama models** |

---
<img width="936" height="912" alt="Screenshot 2026-12-26 135634" src="https://github.com/user-attachments/assets/3faa83ad-69cf-424a-8f3c-625e5409219c" />


## ⚙️ How It Works

```text
  [ AI Agent: Claude / Cursor / Cline ]
                   │
                   ▼  (MCP Tool Call: read_website / extract_json)
        ┌─────────────────────┐
        │   FreecrawlerMCP    │  1. Fetches raw HTML via HTTPX
        │  (freecrawlermcp)   │  2. Strips scripts, ads & navbars (BS4)
        └──────────┬──────────┘  3. Auto-detects installed Ollama model
                   │
                   ▼  (Local HTTP API)
        ┌─────────────────────┐
        │   Local Ollama      │  Converts text → Clean Markdown
        │  (0.5B to 70B+ LLM) │  or Schema-Enforced JSON
        └─────────────────────┘
```

---

## 🛠️ Available MCP Tools

### 1. `read_website(url: str)`
Fetches any URL, strips DOM noise (`<script>`, `<style>`, `<nav>`, `<footer>`), and distills the core content into clean, factual Markdown notes without hallucinations.

### 2. `extract_json(url: str, fields: str)`
Scrapes a webpage and uses Ollama's native JSON-mode constraint to extract requested fields (e.g., `"title, pricing, release_date"`) into guaranteed-valid JSON.

---

## ⚡ Quick Start

### Prerequisites
1. **[Ollama](https://ollama.com)** installed and running locally with at least one chat model pulled:
   ```bash
   ollama pull qwen2.5:0.5b   # Ultra-fast, lightweight (400 MB) — or use llama3.2, mistral, etc.
   ```
2. **Python 3.10+** or **[`uv`](https://astral.sh)**.

### Install via `pip`
```bash
pip install freecrawlermcp
```

### Connect to Claude Desktop, Cursor, or Cline
Add this snippet to your MCP configuration file (`claude_desktop_config.json` or `.cursor/mcp.json`):

```json
{
  "mcpServers": {
    "freecrawlermcp": {
      "command": "uvx",
      "args": ["freecrawlermcp"]
    }
  }
}
```

*(If using `pip` instead of `uvx`, set `"command": "freecrawlermcp"` with no `args`.)*

---

## 💬 Usage in Chat

Once connected, interact with your AI agent normally and paste any link:

- **Summarize Documentation:**
  > *"Read `https://modelcontextprotocol.io` and summarize the core architecture."*
- **Structured Data Extraction:**
  > *"Extract `company_name, tagline, core_products` as JSON from `https://ollama.com`."*
- **Research & Comparison:**
  > *"Fetch `https://python.org` and list the latest Python release highlights."*

---

## 🔧 Environment Variables (Optional)

FreecrawlerMCP works out of the box with zero configuration—including **automatic WSL2-to-Windows host bridging** and **automatic Ollama model detection**. To override defaults:

| Variable | Description | Default |
| :--- | :--- | :--- |
| `OLLAMA_MODEL` | Pin a specific Ollama model tag | Auto-detects first non-embedding model |
| `OLLAMA_HOST` | Custom Ollama server URL | `http://localhost:11434` (auto-bridges WSL2) |

---

## 🧪 Local Development & Testing

```bash
git clone https://github.com
cd FreecrawlerMCP
pip install -r requirements.txt
python3 test.py
```

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.
