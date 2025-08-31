from mcp.server.fastmcp import FastMCP

app = FastMCP("filesystem-server")

@app.tool()
def read_file(path: str) -> str:
    """Read the contents of a text file."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

@app.tool()
def write_file(path: str, content: str) -> str:
    """Write content to a text file."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return f"✅ File saved at {path}"

if __name__ == "__main__":
    app.run()   # ✅ MCP server runs
