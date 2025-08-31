import os
import sys
import subprocess
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv

load_dotenv()

app = FastMCP("spotify-server")

SPOTIFY_CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
SPOTIFY_CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")

@app.tool()
def search_spotify_track(query: str, limit: int = 5) -> str:
    """Search for tracks on Spotify."""
    if not SPOTIFY_CLIENT_ID or not SPOTIFY_CLIENT_SECRET:
        return "Error: Spotify credentials not found in environment variables"
    
    try:
        # Use the existing spotify-mcp implementation
        result = subprocess.run([
            sys.executable, "-m", "spotify_mcp", "search", "track", query, "--limit", str(limit)
        ], capture_output=True, text=True, cwd="spotify-mcp")
        
        if result.returncode == 0:
            return result.stdout
        else:
            return f"Error searching Spotify: {result.stderr}"
    except Exception as e:
        return f"Error: {str(e)}"

@app.tool()
def search_spotify_artist(query: str, limit: int = 5) -> str:
    """Search for artists on Spotify."""
    if not SPOTIFY_CLIENT_ID or not SPOTIFY_CLIENT_SECRET:
        return "Error: Spotify credentials not found in environment variables"
    
    try:
        result = subprocess.run([
            sys.executable, "-m", "spotify_mcp", "search", "artist", query, "--limit", str(limit)
        ], capture_output=True, text=True, cwd="spotify-mcp")
        
        if result.returncode == 0:
            return result.stdout
        else:
            return f"Error searching Spotify: {result.stderr}"
    except Exception as e:
        return f"Error: {str(e)}"

@app.tool()
def search_spotify_album(query: str, limit: int = 5) -> str:
    """Search for albums on Spotify."""
    if not SPOTIFY_CLIENT_ID or not SPOTIFY_CLIENT_SECRET:
        return "Error: Spotify credentials not found in environment variables"
    
    try:
        result = subprocess.run([
            sys.executable, "-m", "spotify_mcp", "search", "album", query, "--limit", str(limit)
        ], capture_output=True, text=True, cwd="spotify-mcp")
        
        if result.returncode == 0:
            return result.stdout
        else:
            return f"Error searching Spotify: {result.stderr}"
    except Exception as e:
        return f"Error: {str(e)}"

@app.tool()
def play_spotify_track(track_uri: str) -> str:
    """Play a track on Spotify using its URI."""
    if not SPOTIFY_CLIENT_ID or not SPOTIFY_CLIENT_SECRET:
        return "Error: Spotify credentials not found in environment variables"
    
    try:
        result = subprocess.run([
            sys.executable, "-m", "spotify_mcp", "play", "track", track_uri
        ], capture_output=True, text=True, cwd="spotify-mcp")
        
        if result.returncode == 0:
            return f"✅ Now playing track: {track_uri}"
        else:
            return f"Error playing track: {result.stderr}"
    except Exception as e:
        return f"Error: {str(e)}"

@app.tool()
def get_current_playing() -> str:
    """Get information about the currently playing track on Spotify."""
    if not SPOTIFY_CLIENT_ID or not SPOTIFY_CLIENT_SECRET:
        return "Error: Spotify credentials not found in environment variables"
    
    try:
        result = subprocess.run([
            sys.executable, "-m", "spotify_mcp", "current"
        ], capture_output=True, text=True, cwd="spotify-mcp")
        
        if result.returncode == 0:
            return result.stdout
        else:
            return f"Error getting current track: {result.stderr}"
    except Exception as e:
        return f"Error: {str(e)}"

@app.tool()
def pause_spotify() -> str:
    """Pause the currently playing track on Spotify."""
    if not SPOTIFY_CLIENT_ID or not SPOTIFY_CLIENT_SECRET:
        return "Error: Spotify credentials not found in environment variables"
    
    try:
        result = subprocess.run([
            sys.executable, "-m", "spotify_mcp", "pause"
        ], capture_output=True, text=True, cwd="spotify-mcp")
        
        if result.returncode == 0:
            return "✅ Spotify playback paused"
        else:
            return f"Error pausing: {result.stderr}"
    except Exception as e:
        return f"Error: {str(e)}"

@app.tool()
def resume_spotify() -> str:
    """Resume playback on Spotify."""
    if not SPOTIFY_CLIENT_ID or not SPOTIFY_CLIENT_SECRET:
        return "Error: Spotify credentials not found in environment variables"
    
    try:
        result = subprocess.run([
            sys.executable, "-m", "spotify_mcp", "resume"
        ], capture_output=True, text=True, cwd="spotify-mcp")
        
        if result.returncode == 0:
            return "✅ Spotify playback resumed"
        else:
            return f"Error resuming: {result.stderr}"
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    app.run()   # ✅ MCP server runs
