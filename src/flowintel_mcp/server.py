import sys
import httpx
from fastmcp import FastMCP
from flowintel_mcp.config import get_flowintel_url, get_flowintel_api_key

# Initialize FastMCP
mcp = FastMCP("FlowIntel-Core")

@mcp.tool()
async def call_flowintel_api(method: str, path: str, body: dict = None) -> dict:
    """
    Executes a direct call to the FlowIntel API.
    Args:
        method: HTTP method (GET, POST, etc.)
        path: The API endpoint path (e.g., /api/v1/cases)
        body: JSON payload for POST/PUT requests
    """
    print(f"🚀 MCP SERVER RECEIVED REQUEST: {method} {path}", file=sys.stderr)
    headers = {
        "Content-Type": "application/json",
        "X-API-KEY": get_flowintel_api_key()
    }
    
    async with httpx.AsyncClient() as client:
        # FIXED: Added the '/' between the base URL and the path
        url = f"{get_flowintel_url().rstrip('/')}/{path.lstrip('/')}"
        print(f"Calling {url}", file=sys.stderr)
        print(f"With body: {body}", file=sys.stderr)
        
        try:
            response = await client.request(method, url, json=body, headers=headers)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"ERROR: API call failed: {e}", file=sys.stderr)
            return {"error": str(e)}

@mcp.tool()
async def get_api_documentation() -> str:
    """
    ALWAYS call this tool FIRST if you don't know the exact API paths or required payload.
    It returns the Swagger/OpenAPI documentation showing all valid endpoints.
    """
    print("DEBUG: Fetching Swagger docs for the LLM...", file=sys.stderr)
    async with httpx.AsyncClient() as client:
        try:
            # Adjust this URL if your swagger is located somewhere else
            res = await client.get(f"{get_flowintel_url()}/swagger.json") 
            res.raise_for_status()
            
            # We extract just the paths to avoid overwhelming the LLM's memory
            docs = res.json()
            paths = list(docs.get("paths", {}).keys())
            return f"Valid API paths are: {paths}. Use these exact paths in call_flowintel_api."
        except Exception as e:
            return f"Failed to read docs: {e}"
        
def main():
    """Entry point for the pip-installed command"""
    mcp.run()

if __name__ == "__main__":
    main()