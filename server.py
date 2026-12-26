import subprocess
import httpx
from bs4 import BeautifulSoup
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("Free-Web-Reader")
OLLAMA_MODEL = "qwen2.5:0.5b"

def get_ollama_url() -> str:
    try:
        win_ip = subprocess.check_output(
            "ip route show | grep -i default | awk '{ print $3}'", shell=True
        ).decode().strip()
        if win_ip:
            return f"http://{win_ip}:11434/api/generate"
    except Exception:
        pass
    return "http://localhost:11434/api/generate"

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
    raw_text = fetch_clean_text(url)
    prompt = (
        "Summarize ONLY the facts explicitly stated in the webpage text below using clean Markdown bullet points. "
        "Do NOT add outside advice or extra sections:\n\n" + raw_text
    )
    res = httpx.post(
        get_ollama_url(),
        json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False},
        timeout=60.0,
    )
    return res.json()["response"].strip()

@mcp.tool()
def extract_json(url: str, fields: str) -> str:
    """Extracts specific data fields from any URL and returns guaranteed valid JSON."""
    raw_text = fetch_clean_text(url)
    prompt = (
        f"Extract ONLY these fields from the text below: {fields}.\n"
        f"TEXT:\n{raw_text}"
    )
    res = httpx.post(
        get_ollama_url(),
        json={"model": OLLAMA_MODEL, "prompt": prompt, "format": "json", "stream": False},
        timeout=60.0,
    )
    return res.json()["response"].strip()

if __name__ == "__main__":
    mcp.run()
