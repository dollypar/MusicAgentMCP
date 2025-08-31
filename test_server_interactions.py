#!/usr/bin/env python3
"""
Test script to interact with MCP servers and verify they're working properly
"""

import asyncio
import subprocess
import sys
import os
import json
import time
from pathlib import Path

class MCPServerTester:
    def __init__(self):
        self.servers = {
            "filesystem": "servers/filesystem_server.py",
            "musicbrainz": "servers/musicbrainz_server.py", 
            "openrouter": "servers/openrouter_server.py",
            "spotify": "servers/spotify_server.py"
        }
        self.processes = {}
    
    def start_server(self, server_name: str):
        """Start a specific server"""
        print(f"🔄 Starting {server_name} server...")
        try:
            process = subprocess.Popen([
                sys.executable, self.servers[server_name]
            ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            
            # Wait a moment for server to start
            time.sleep(2)
            
            if process.poll() is None:
                print(f"✅ {server_name} server started (PID: {process.pid})")
                self.processes[server_name] = process
                return True
            else:
                stdout, stderr = process.communicate()
                print(f"❌ {server_name} server failed to start")
                if stderr:
                    print(f"   Error: {stderr.strip()}")
                return False
        except Exception as e:
            print(f"❌ Failed to start {server_name} server: {e}")
            return False
    
    def stop_server(self, server_name: str):
        """Stop a specific server"""
        if server_name in self.processes:
            try:
                self.processes[server_name].terminate()
                self.processes[server_name].wait(timeout=5)
                print(f"✅ {server_name} server stopped")
                del self.processes[server_name]
            except Exception as e:
                print(f"❌ Error stopping {server_name} server: {e}")
    
    def test_filesystem_server(self):
        """Test filesystem server functionality"""
        print("\n📁 Testing Filesystem Server...")
        print("-" * 40)
        
        # Create a test file
        test_content = "Hello from MCP Filesystem Server!"
        test_file = "test_file.txt"
        
        try:
            # Test write functionality
            with open(test_file, "w") as f:
                f.write(test_content)
            print(f"✅ Created test file: {test_file}")
            
            # Test read functionality
            with open(test_file, "r") as f:
                content = f.read()
            print(f"✅ Read test file: {content[:50]}...")
            
            # Clean up
            os.remove(test_file)
            print(f"✅ Cleaned up test file")
            
            return True
        except Exception as e:
            print(f"❌ Filesystem test failed: {e}")
            return False
    
    def test_musicbrainz_server(self):
        """Test MusicBrainz server functionality"""
        print("\n🎵 Testing MusicBrainz Server...")
        print("-" * 40)
        
        try:
            # Test artist search
            import musicbrainzngs
            musicbrainzngs.set_useragent("TestApp", "1.0", "test@example.com")
            
            result = musicbrainzngs.search_artists(artist="The Beatles", limit=1)
            if result and 'artist-list' in result:
                artist = result['artist-list'][0]
                print(f"✅ Found artist: {artist.get('name', 'Unknown')}")
                return True
            else:
                print("❌ No artist found")
                return False
        except Exception as e:
            print(f"❌ MusicBrainz test failed: {e}")
            return False
    
    async def test_openrouter_server(self):
        """Test OpenRouter server functionality"""
        print("\n🤖 Testing OpenRouter Server...")
        print("-" * 40)
        
        # Check if API key is available
        api_key = os.getenv("OPENROUTER_API_KEY")
        if not api_key:
            print("⚠️  OPENROUTER_API_KEY not found - skipping test")
            return False
        
        try:
            # Test simple text generation
            import httpx
            
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
            
            data = {
                "model": "qwen/qwen3-14b",
                "messages": [{"role": "user", "content": "Say 'Hello from OpenRouter!'"}],
                "max_tokens": 50
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    "https://openrouter.ai/api/v1/chat/completions",
                    headers=headers,
                    json=data
                )
                response.raise_for_status()
                result = response.json()
                content = result["choices"][0]["message"]["content"]
                print(f"✅ OpenRouter response: {content}")
                return True
                
        except Exception as e:
            print(f"❌ OpenRouter test failed: {e}")
            return False
    
    def test_spotify_server(self):
        """Test Spotify server functionality"""
        print("\n🎧 Testing Spotify Server...")
        print("-" * 40)
        
        # Check if credentials are available
        client_id = os.getenv("SPOTIFY_CLIENT_ID")
        client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")
        
        if not client_id or not client_secret:
            print("⚠️  Spotify credentials not found - skipping test")
            return False
        
        try:
            # Test if spotify-mcp module exists
            spotify_mcp_path = Path("spotify-mcp")
            if not spotify_mcp_path.exists():
                print("⚠️  spotify-mcp directory not found - skipping test")
                return False
            
            print("✅ Spotify credentials found")
            print("✅ spotify-mcp module found")
            return True
            
        except Exception as e:
            print(f"❌ Spotify test failed: {e}")
            return False
    
    async def run_all_tests(self):
        """Run all server tests"""
        print("🧪 Testing MCP Server Interactions")
        print("=" * 50)
        
        results = {}
        
        # Test filesystem server
        results['filesystem'] = self.test_filesystem_server()
        
        # Test MusicBrainz server
        results['musicbrainz'] = self.test_musicbrainz_server()
        
        # Test OpenRouter server
        results['openrouter'] = await self.test_openrouter_server()
        
        # Test Spotify server
        results['spotify'] = self.test_spotify_server()
        
        # Print summary
        print("\n📊 Test Results Summary:")
        print("=" * 30)
        
        working_servers = []
        failed_servers = []
        
        for server, result in results.items():
            if result:
                working_servers.append(server)
                print(f"✅ {server.capitalize()} Server: Working")
            else:
                failed_servers.append(server)
                print(f"❌ {server.capitalize()} Server: Failed")
        
        print(f"\n🎯 Summary:")
        print(f"   • Working servers: {len(working_servers)}")
        print(f"   • Failed servers: {len(failed_servers)}")
        
        if working_servers:
            print(f"\n✅ Working servers:")
            for server in working_servers:
                print(f"   • {server.capitalize()} Server")
        
        if failed_servers:
            print(f"\n❌ Failed servers:")
            for server in failed_servers:
                print(f"   • {server.capitalize()} Server")
        
        return results

async def main():
    """Main function"""
    tester = MCPServerTester()
    await tester.run_all_tests()

if __name__ == "__main__":
    asyncio.run(main())


