import musicbrainzngs
from mcp.server.fastmcp import FastMCP

# === MCP SERVER APPROACH ===
app = FastMCP("musicbrainz-server")

musicbrainzngs.set_useragent("MusicAssistantApp", "1.0", "youremail@example.com")

@app.tool()
def search_artist(name: str) -> dict:
    """Search for an artist by name."""
    return musicbrainzngs.search_artists(artist=name, limit=1)

@app.tool()
def search_album(name: str) -> dict:
    """Search for an album by name."""
    return musicbrainzngs.search_releases(release=name, limit=1)

@app.tool()
def search_track(name: str) -> dict:
    """Search for a track by name."""
    return musicbrainzngs.search_recordings(recording=name, limit=1)


# === FASTAPI APPROACH (OPTIONAL) ===
# If you want to serve HTTP endpoints, uncomment below

# from fastapi import FastAPI
# fastapi_app = FastAPI()

# @fastapi_app.get("/artist")
# async def artist(query: str, limit: int = 10, fmt: str = "json"):
#     return musicbrainzngs.search_artists(artist=query, limit=limit)

# @fastapi_app.get("/album")
# async def album(query: str, limit: int = 10, fmt: str = "json"):
#     return musicbrainzngs.search_releases(release=query, limit=limit)

# @fastapi_app.get("/track")
# async def track(query: str, limit: int = 10, fmt: str = "json"):
#     return musicbrainzngs.search_recordings(recording=query, limit=limit)


if __name__ == "__main__":
    # Run MCP server (used by AI assistants)
    app.run()   # ✅ MCP server is active now

    # Run FastAPI server (if you want HTTP APIs instead of MCP)
    # import uvicorn
    # uvicorn.run(fastapi_app, host="0.0.0.0", port=8000)   # 👈 Commented out

    # ✅ New required line
    # import uvicorn
    # uvicorn.run("musicbrainz_server:fastapi_app", host="127.0.0.1", port=8001, reload=True)
