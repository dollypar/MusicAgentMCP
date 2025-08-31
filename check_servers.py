#!/usr/bin/env python3
"""
Script to check the status of running MCP servers
"""

import subprocess
import psutil
import sys

def check_server_status():
    """Check which MCP servers are currently running"""
    print("🔍 Checking MCP Server Status...")
    print("=" * 40)
    
    # Get all Python processes
    python_processes = []
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            if proc.info['name'] == 'python.exe':
                cmdline = proc.info['cmdline']
                if cmdline and len(cmdline) > 1:
                    # Check if it's running one of our server scripts
                    script_name = cmdline[1]
                    if 'server' in script_name.lower():
                        python_processes.append({
                            'pid': proc.info['pid'],
                            'script': script_name,
                            'status': 'Running'
                        })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    
    if python_processes:
        print("✅ Running MCP Servers:")
        for proc in python_processes:
            print(f"   • PID {proc['pid']}: {proc['script']}")
    else:
        print("❌ No MCP servers are currently running")
    
    print("\n📊 System Information:")
    print(f"   • Total Python processes: {len([p for p in psutil.process_iter() if p.name() == 'python.exe'])}")
    print(f"   • MCP server processes: {len(python_processes)}")

def test_individual_servers():
    """Test each server individually"""
    print("\n🧪 Testing Individual Servers...")
    print("=" * 40)
    
    servers = [
        ("Filesystem Server", "servers/filesystem_server.py"),
        ("MusicBrainz Server", "servers/musicbrainz_server.py"),
        ("OpenRouter Server", "servers/openrouter_server.py"),
        ("Spotify Server", "servers/spotify_server.py")
    ]
    
    for server_name, server_path in servers:
        print(f"\nTesting {server_name}...")
        try:
            # Try to import the server module to check for syntax errors
            result = subprocess.run([
                sys.executable, "-c", f"import sys; sys.path.append('.'); exec(open('{server_path}').read())"
            ], capture_output=True, text=True, timeout=10)
            
            if result.returncode == 0:
                print(f"   ✅ {server_name} - Syntax OK")
            else:
                print(f"   ❌ {server_name} - Error: {result.stderr.strip()}")
        except subprocess.TimeoutExpired:
            print(f"   ⚠️  {server_name} - Timeout (may be running)")
        except Exception as e:
            print(f"   ❌ {server_name} - Exception: {e}")

if __name__ == "__main__":
    check_server_status()
    test_individual_servers()


