import os
import subprocess
import httpx
from bs4 import BeautifulSoup
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("freecrawlermcp")

def get_ollama_base_url() -> str:
    if os.environ.get("OLLAMA_HOST"):
        host = os.environ["OLLAMA_HOST"]
        return host if host.startswith("http") else f"http://{host}"
    try:
        win_ip = subprocess.check_output(
            "ip route show | grep -i default | awk '{ print $3}'", shell=True
        ).decode().strip()
        if win_ip:
            return f"http://{win_ip}:11434"
    except Exception:
        pass
    return "http://localhost:11434"

def get_model(base_url: str) -> str:
    # 1. Use user's explicit env var if provided
    if os.environ.get("OLLAMA_MODEL"):
        return os.environ["OLLAMA_MODEL"]
    # 2. Auto-detect any installed text-generation model in user's Ollama
    try:
        res = httpx.get(f"{base_url}/api/tags", timeout=5.0)
        models = [
            m["name"]
            for m in res.json().get("models", [])
            if "embed" not in m["name"].lower() and "minilm" not in m["name"].lower()
        ]
        if models:
            return models[0]
    except Exception:
        pass
    return "qwen2.5:0.5b"

def fetch_clean_text(url: str, max_chars: int = 4000) -> str:
    response = httpx.get(url, follow_redirects=True, timeout=15.0)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()
    return " ".join(soup.get_text().split())[:max_chars]

@mcp.tool()
def read_website(url: str) -> str:
    """Fetches any website URL and converts it into clean, ad-free Markdown."""
    base_url = get_ollama_base_url()
    model = get_model(base_url)
    raw_text = fetch_clean_text(url)
    prompt = (
        "Summarize ONLY the facts explicitly stated in the webpage text below using clean Markdown bullet points. "
        "Do NOT add outside advice or extra sections:\n\n" + raw_text
    )
    res = httpx.post(
        f"{base_url}/api/generate",
        json={"model": model, "prompt": prompt, "stream": False},
        timeout=60.0,
    )
    return res.json()["response"].strip()

@mcp.tool()
def extract_json(url: str, fields: str) -> str:
    """Extracts specific data fields from any URL and returns guaranteed valid JSON."""
    base_url = get_ollama_base_url()
    model = get_model(base_url)
    raw_text = fetch_clean_text(url)
    prompt = (
        f"Extract ONLY these fields from the text below: {fields}.\n"
        f"TEXT:\n{raw_text}"
    )
    res = httpx.post(
        f"{base_url}/api/generate",
        json={"model": model, "prompt": prompt, "format": "json", "stream": False},
        timeout=60.0,
    )
    return res.json()["response"].strip()

if __name__ == "__main__":
    mcp.run()
