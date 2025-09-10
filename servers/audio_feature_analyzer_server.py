import socket
import json
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
SPOTIFY_CLIENT_ID = os.getenv("SPOTIPY_CLIENT_ID")
SPOTIFY_CLIENT_SECRET = os.getenv("SPOTIPY_CLIENT_SECRET")

if not SPOTIFY_CLIENT_ID or not SPOTIFY_CLIENT_SECRET:
    raise Exception("Spotify credentials not found in environment variables")

# Initialize Spotipy client
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id=SPOTIFY_CLIENT_ID,
    client_secret=SPOTIFY_CLIENT_SECRET
))

HOST = '127.0.0.1'
PORT = 65432

def search_playlists(mood, activity, industry=None, limit=3):
    """
    Returns a list of Spotify playlist URLs based on mood, activity, and optional industry.
    """
    mood = mood.strip().title()
    activity = activity.strip().title()
    industry = industry.strip().title() if industry else ""

    # Generate multiple search queries for better matching
    queries = []
    if industry:
        queries.append(f"{industry} {mood} {activity}")
        queries.append(f"{industry} {activity} {mood}")
        queries.append(f"{industry} {mood}")
        queries.append(f"{industry} {activity}")
    queries.append(f"{mood} {activity}")
    queries.append(f"{mood} songs")
    queries.append(f"{activity} songs")
    queries.append("Bollywood" if not industry else industry)
    
    # Search Spotify playlists
    results = []
    seen_urls = set()
    for q in queries:
        try:
            response = sp.search(q, type='playlist', limit=5)
            playlists = response.get('playlists', {}).get('items', [])
            for pl in playlists:
                url = pl.get('external_urls', {}).get('spotify')
                name = pl.get('name')
                if url and url not in seen_urls:
                    results.append(f"{name} -> {url}")
                    seen_urls.add(url)
                if len(results) >= limit:
                    return results
        except Exception as e:
            print(f"Spotify search error for query '{q}': {e}")

    return results

def handle_request(request_json):
    params = request_json.get("params", {})
    mood = params.get("mood", "").strip()
    activity = params.get("activity", "").strip()
    industry = params.get("industry", "").strip()

    if not mood or not activity:
        return {"error": "Please provide both mood and activity."}

    playlists = search_playlists(mood, activity, industry)
    if not playlists:
        return {"message": "⚠️ No playlists found. Try different mood/activity/industry."}
    return {"playlists": playlists}

def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"🎵 Server running on {HOST}:{PORT} ... Press Ctrl+C to stop.")
        try:
            while True:
                conn, addr = s.accept()
                with conn:
                    print(f"Connected by {addr}")
                    data = conn.recv(4096)
                    if not data:
                        continue
                    try:
                        request_json = json.loads(data.decode())
                        response = handle_request(request_json)
                    except Exception as e:
                        response = {"error": str(e)}
                    conn.sendall(json.dumps(response).encode())
        except KeyboardInterrupt:
            print("\nServer stopped.")

if __name__ == "__main__":
    start_server()
