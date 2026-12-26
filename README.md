# 🕷️ freecrawlermcp

A lightweight, **0-cost local alternative to Firecrawl & Jina Reader** built on the **Model Context Protocol (MCP)** and **Ollama**. Give Claude Desktop, Cursor, Cline, or any MCP-compatible AI agent the ability to scrape live websites into clean Markdown or guaranteed-valid JSON—without monthly API fees.

## ✨ Features
- **`read_website(url)`**: Strips ads, scripts, and navigation clutter, converting any live webpage into clean, factual Markdown.
- **`extract_json(url, fields)`**: Uses Ollama's native JSON mode to extract targeted data fields directly into strict JSON.
- **Zero-Config Model Detection**: Automatically detects whatever model you already have installed in Ollama (or override with `OLLAMA_MODEL`).
- **Ultra-Lightweight (< 15 MB)**: Zero heavy ML runtimes—works out of the box even with lightweight 0.5B models.

## 🚀 Quick Start

1. **Install directly from GitHub:**
   ```bash
   pip install git+https://github.com
   ```

2. **Connect to Claude Desktop / Cursor (`mcp_config.json`):**
   ```json
   {
     "mcpServers": {
       "freecrawlermcp": {
         "command": "freecrawlermcp"
       }
     }
   }
   ```
   *(Optional: Pass `"env": {"OLLAMA_MODEL": "qwen2.5:0.5b"}` to pin a specific Ollama model.)*
