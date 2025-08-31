import subprocess
import time

# Commands for servers (skipping OpenRouter since no API key)
servers = {
    "musicbrainz": "python -m uvicorn servers.musicbrainz_server:app --reload --port 8001",
    "spotify": "python -m uvicorn servers.spotify_server:app --reload --port 8002",
    "filesystem": "python -m uvicorn servers.filesystem_server:app --reload --port 8003",
    "main": "python -m uvicorn main:app --reload --port 8000",
}

processes = {}

try:
    for name, cmd in servers.items():
        print(f"🚀 Starting {name} server...")
        processes[name] = subprocess.Popen(cmd, shell=True)
        time.sleep(2)  # small delay so logs don’t clash

    print("\n✅ All servers (except OpenRouter) are running! Press CTRL+C to stop.\n")

    while True:
        time.sleep(1)

except KeyboardInterrupt:
    print("\n🛑 Stopping all servers...")
    for name, proc in processes.items():
        proc.terminate()
    print("✅ All servers stopped.")
