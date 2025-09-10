import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

# Replace with your actual credentials from Spotify Developer Dashboard
CLIENT_ID = "82d1d2a52d274b4ea7eb6980876d2f65"
CLIENT_SECRET = "992f01feec684da6957f8a32d1da2e0c"

spotify = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET
))

results = spotify.search(q="happy Bollywood", type="playlist", limit=5, market="IN")
print(results)
