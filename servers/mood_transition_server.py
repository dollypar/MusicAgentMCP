import socket
import json
import os
import random
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth, SpotifyClientCredentials

# Load environment variables
load_dotenv()

SPOTIPY_CLIENT_ID = os.getenv("SPOTIPY_CLIENT_ID")
SPOTIPY_CLIENT_SECRET = os.getenv("SPOTIPY_CLIENT_SECRET")
SPOTIPY_REDIRECT_URI = os.getenv("SPOTIPY_REDIRECT_URI", "http://localhost:8888/callback")
SPOTIFY_USERNAME = os.getenv("SPOTIFY_USERNAME")  # your Spotify username

if not SPOTIPY_CLIENT_ID or not SPOTIPY_CLIENT_SECRET or not SPOTIFY_USERNAME:
    raise Exception("Spotify credentials or username missing in .env")

# For fetching tracks (client credentials flow)
spotify_fetch = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id=SPOTIPY_CLIENT_ID,
    client_secret=SPOTIPY_CLIENT_SECRET
))

# For creating playlists (requires user auth)
spotify_user = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=SPOTIPY_CLIENT_ID,
    client_secret=SPOTIPY_CLIENT_SECRET,
    redirect_uri=SPOTIPY_REDIRECT_URI,
    scope="playlist-modify-public playlist-modify-private",
    username=SPOTIFY_USERNAME
))

# Server config
HOST = "127.0.0.1"
PORT = 65432
DEFAULT_REGION = "Bollywood"
DEFAULT_MARKET = "IN"


def fetch_tracks(mood, region=DEFAULT_REGION, limit=15):
    """Fetch tracks from Spotify based on mood+region."""
    query = f"{mood} {region}".strip()
    try:
        results = spotify_fetch.search(q=query, type="track", limit=limit, market=DEFAULT_MARKET)
        items = results.get("tracks", {}).get("items", [])
        tracks = []
        for item in items:
            uri = item.get("uri")  # we need Spotify URIs, not URLs
            if uri:
                tracks.append(uri)
        return tracks
    except Exception as e:
        print(f"Error fetching tracks for query '{query}': {e}")
        return []


def build_transition_playlist(current_mood, target_mood, region, size=30):
    """Gradually transition from current_mood to target_mood in one playlist."""
    region = region.strip() if region else DEFAULT_REGION

    current_tracks = fetch_tracks(current_mood, region, limit=size)
    target_tracks = fetch_tracks(target_mood, region, limit=size)

    if not current_tracks:
        current_tracks = fetch_tracks(current_mood, DEFAULT_REGION, limit=size)
    if not target_tracks:
        target_tracks = fetch_tracks(target_mood, DEFAULT_REGION, limit=size)

    playlist = []
    half = size // 2
    playlist.extend(random.sample(current_tracks, min(half, len(current_tracks))))
    playlist.extend(random.sample(target_tracks, min(size - len(playlist), len(target_tracks))))

    playlist = list(dict.fromkeys(playlist))  # remove duplicates
    return playlist


def create_spotify_playlist(username, name, uris):
    """Create a playlist in Spotify and return its URL."""
    playlist = spotify_user.user_playlist_create(user=username, name=name, public=True)
    spotify_user.playlist_add_items(playlist["id"], uris)
    return playlist["external_urls"]["spotify"]


# Start server
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Mood Transition Server listening on {HOST}:{PORT}...")

    while True:
        conn, addr = s.accept()
        with conn:
            print("Connected by", addr)
            try:
                data = conn.recv(4096)
                if not data:
                    continue
                request = json.loads(data.decode())
                current_mood = request.get("current_mood", "")
                target_mood = request.get("target_mood", "")
                region = request.get("region", "")
                size = request.get("size", 30)

                uris = build_transition_playlist(current_mood, target_mood, region, size)

                if uris:
                    playlist_url = create_spotify_playlist(
                        SPOTIFY_USERNAME,
                        f"{current_mood.capitalize()} ➝ {target_mood.capitalize()} Transition",
                        uris
                    )
                    conn.sendall(json.dumps({"playlist_url": playlist_url}).encode())
                else:
                    conn.sendall(json.dumps({"playlist_url": ""}).encode())

            except Exception as e:
                print(f"Error processing request: {e}")
                conn.sendall(json.dumps({"playlist_url": ""}).encode())
