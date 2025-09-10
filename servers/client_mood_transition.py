import socket
import json

HOST = "127.0.0.1"
PORT = 65432

def main():
    current_mood = input("Enter your current mood (e.g., sad, angry, bored): ")
    target_mood = input("Enter your desired mood (e.g., happy, calm, energetic): ")
    region = input("Optional - Enter industry/region (e.g., Bollywood, Hollywood) or leave blank for default (Bollywood): ")
    try:
        size = int(input("Optional - number of tracks (default 30): ") or 30)
    except ValueError:
        size = 30

    request = {
        "current_mood": current_mood,
        "target_mood": target_mood,
        "region": region,
        "size": size
    }

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        s.sendall(json.dumps(request).encode())
        data = s.recv(8192)

    response = json.loads(data.decode())
    playlist_url = response.get("playlist_url", "")

    if playlist_url:
        print("\n🎶 Your Transition Playlist is ready!")
        print("👉 Open it here:", playlist_url)
    else:
        print("\nNo playlist could be created. Please try again.")

if __name__ == "__main__":
    main()
