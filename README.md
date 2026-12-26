# 🌐 Free Web-to-Markdown & JSON MCP Server

A lightweight, **0-cost local alternative to Firecrawl & Jina Reader** built on the **Model Context Protocol (MCP)** and **Ollama**. Give Claude Desktop, Cursor, Cline, or any MCP-compatible AI agent the ability to scrape live websites into clean Markdown or guaranteed-valid JSON—without monthly API fees.

## ✨ Features
- **`read_website(url)`**: Strips ads, scripts, and navigation clutter, converting any live webpage into clean, factual Markdown.
- **`extract_json(url, fields)`**: Uses Ollama's native JSON mode to extract targeted data fields directly into strict JSON.
- **Ultra-Lightweight (< 15 MB)**: Zero heavy ML runtimes—runs smoothly even on a 0.5B local model (`qwen2.5:0.5b`).
- **WSL2 Auto-Bridge**: Automatically detects Windows host Ollama instances from WSL2 Linux environments.

## 🚀 Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Test offline with the in-memory MCP client:**
   ```bash
   python3 test.py
   ```

3. **Connect to Claude Desktop / Cursor (`mcp_config.json`):**
   ```json
   {
     "mcpServers": {
       "free-web-reader": {
         "command": "python3",
         "args": ["/absolute/path/to/server.py"]
       }
     }
   }
   ```
