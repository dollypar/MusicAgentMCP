import musicbrainzngs

# Identify your app (MusicBrainz requires this)
musicbrainzngs.set_useragent("MusicAssistantApp", "1.0", "youremail@example.com")

# Test artist search
result = musicbrainzngs.search_artists(artist="Coldplay", limit=1)
print("Artist Search:", result)

# Test album search
result = musicbrainzngs.search_releases(release="Parachutes", limit=1)
print("Album Search:", result)

# Test track search
result = musicbrainzngs.search_recordings(recording="Yellow", limit=1)
print("Track Search:", result)
