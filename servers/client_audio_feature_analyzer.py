import socket
import json

HOST = '127.0.0.1'
PORT = 65432

def call_server(mood, activity, industry=None):
    request = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "get_playlist",
        "params": {
            "mood": mood,
            "activity": activity,
            "industry": industry if industry else ""
        }
    }

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        s.sendall(json.dumps(request).encode())
        data = s.recv(8192)
        response = json.loads(data.decode())
        return response

if __name__ == "__main__":
    mood = input("Enter your mood (any word, e.g., sad, happy, calm, energetic): ").strip()
    activity = input("Enter your activity (any word, e.g., workout, study, relax, party): ").strip()
    industry = input("Optional - Enter industry/region (e.g., Bollywood, Tollywood, Hollywood) or leave blank: ").strip()

    result = call_server(mood, activity, industry)
    
    print("\n🎶 Recommended Playlists:")
    if "playlists" in result:
        for idx, pl in enumerate(result["playlists"], start=1):
            print(f"{idx}. {pl}")
    else:
        print(result.get("message") or result.get("error") or "No results found.")
