import asyncio
from mcp.client import Client
from freecrawlermcp import mcp

async def main():
    async with Client(mcp) as client:
        # 1. Verify both tools are registered
        tools = await client.list_tools()
        print("✅ Loaded MCP Tools:", [t.name for t in tools.tools])

        # 2. Test Tool 1: read_website
        print("\n--- Testing read_website ---")
        md_res = await client.call_tool("read_website", {"url": "https://ycombinator.com"})
        print(md_res.content[0].text)

        # 3. Test Tool 2: extract_json
        print("\n--- Testing extract_json ---")
        json_res = await client.call_tool(
            "extract_json",
            {
                "url": "https://ycombinator.com",
                "fields": "page_title, main_purpose, is_production_service"
            }
        )
        print(json_res.content[0].text)

if __name__ == "__main__":
    asyncio.run(main())
