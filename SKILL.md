name: freecrawlermcp
description: Convert live webpages into clean Markdown or strict JSON locally using FreecrawlerMCP and Ollama with zero API keys or cloud costs.
version: 0.1.1
author: ragulk143
repository: https://github.com/ragulk143/FreecrawlerMCP
license: MIT
tags:
• web-scraping
• mcp-server
• ollama
• markdown
• json-extraction
• local-ai

FreecrawlerMCP — Local Zero-API-Key Web Scraper

Use this skill to read live web pages, documentation, or articles and extract structured JSON locally on the user's machine via FreecrawlerMCP and Ollama, without paid scraping APIs or external cloud servers.

1. Environment & Tool Verification

Before scraping a URL, check whether the freecrawlermcp MCP tools (read_website and extract_json) are active in your session:
• If connected: Proceed directly to the workflows below.
• If not connected: Walk the user through a quick local setup:
	1. Confirm Ollama is running locally with at least one chat model installed (for example, ollama pull qwen2.5:0.5b or llama3.2).
	2. Add freecrawlermcp to their MCP client config (claude_desktop_config.json, .cursor/mcp.json, or Cline):json
{
  "mcpServers": {
    "freecrawlermcp": {
      "command": "uvx",
      "args": ["freecrawlermcp"]
    }
  }
}
Use code with caution.
	3. Or install directly with Python: pip install freecrawlermcp.
	4. Point them to the official repository for troubleshooting, custom OLLAMA_MODEL / OLLAMA_HOST settings, and automatic WSL2-to-Windows host bridging: https://github.com/ragulk143/FreecrawlerMCP

2. Core Workflows


A. Webpage to Clean Markdown (read_website)

Trigger this when the user wants to read, summarize, audit, or ask questions about a live URL.
1. Invoke read_website(url="<target_url>").
2. FreecrawlerMCP fetches the page via HTTPX, removes noisy tags (<script>, <style>, <nav>, <footer>), and distills factual Markdown notes using the local Ollama model.
3. Answer the user's request strictly from the returned Markdown without adding unverified claims.

B. Webpage to Structured JSON (extract_json)

Trigger this when the user needs specific data fields extracted from a webpage in strict JSON format.
1. Convert the user's requested attributes into a clean, comma-separated string (for example: "title, price, release_date").
2. Invoke extract_json(url="<target_url>", fields="<comma_separated_fields>").
3. Present the resulting JSON clearly or pass it into the next step of the user's pipeline.

3. Operational Guidelines

• Sequential batching: When processing multiple URLs, run calls sequentially or in small batches to avoid saturating the user's local CPU/GPU running Ollama.
• Performance tuning: For large pages or slower hardware, suggest a compact model (qwen2.5:0.5b) or pinning a preferred model via OLLAMA_MODEL.
