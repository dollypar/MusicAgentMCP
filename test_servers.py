#!/usr/bin/env python3
"""
Simple test script to check each MCP server individually
"""

import subprocess
import sys
import os
import time

def test_server(server_name: str, server_path: str):
    """Test a single server"""
    print(f"\n🧪 Testing {server_name}...")
    print("-" * 40)
    
    # Check if file exists
    if not os.path.exists(server_path):
        print(f"❌ File not found: {server_path}")
        return False
    
    # Test syntax
    try:
        result = subprocess.run([
            sys.executable, "-m", "py_compile", server_path
        ], capture_output=True, text=True, timeout=5)
        
        if result.returncode == 0:
            print(f"✅ Syntax check passed")
        else:
            print(f"❌ Syntax error: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Syntax check failed: {e}")
        return False
    
    # Try to run the server briefly
    try:
        print(f"🔄 Starting {server_name}...")
        process = subprocess.Popen([
            sys.executable, server_path
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        
        # Wait a moment to see if it starts successfully
        time.sleep(2)
        
        # Check if process is still running
        if process.poll() is None:
            print(f"✅ {server_name} is running (PID: {process.pid})")
            process.terminate()
            process.wait(timeout=5)
            return True
        else:
            stdout, stderr = process.communicate()
            print(f"❌ {server_name} failed to start")
            if stderr:
                print(f"   Error: {stderr.strip()}")
            return False
            
    except Exception as e:
        print(f"❌ Failed to start {server_name}: {e}")
        return False

def main():
    """Test all servers"""
    print("🎵 Testing MCP Servers")
    print("=" * 50)
    
    servers = [
        ("Filesystem Server", "servers/filesystem_server.py"),
        ("MusicBrainz Server", "servers/musicbrainz_server.py"),
        ("OpenRouter Server", "servers/openrouter_server.py"),
        ("Spotify Server", "servers/spotify_server.py")
    ]
    
    working_servers = []
    
    for server_name, server_path in servers:
        if test_server(server_name, server_path):
            working_servers.append(server_name)
    
    print(f"\n📊 Summary:")
    print(f"✅ Working servers: {len(working_servers)}")
    print(f"❌ Failed servers: {len(servers) - len(working_servers)}")
    
    if working_servers:
        print(f"\n✅ Working servers:")
        for server in working_servers:
            print(f"   • {server}")
    
    if len(working_servers) < len(servers):
        print(f"\n❌ Failed servers:")
        for server_name, _ in servers:
            if server_name not in working_servers:
                print(f"   • {server_name}")

if __name__ == "__main__":
    main()


