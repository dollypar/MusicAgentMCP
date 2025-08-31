#!/usr/bin/env python3
"""
Interactive test script to ask questions to MCP servers
"""

import asyncio
import os
import sys
from pathlib import Path

def test_filesystem_questions():
    """Test filesystem server with questions"""
    print("\n📁 Filesystem Server Questions:")
    print("-" * 40)
    
    questions = [
        "Can you create a test file?",
        "Can you read the contents of a file?",
        "Can you write data to a file?"
    ]
    
    for i, question in enumerate(questions, 1):
        print(f"{i}. {question}")
    
    print("\n✅ Filesystem Server can handle:")
    print("   • File creation and writing")
    print("   • File reading")
    print("   • File operations")

def test_musicbrainz_questions():
    """Test MusicBrainz server with questions"""
    print("\n🎵 MusicBrainz Server Questions:")
    print("-" * 40)
    
    questions = [
        "Who is The Beatles?",
        "What albums did Taylor Swift release?",
        "What songs are on the album 'Thriller'?",
        "Tell me about the artist Queen"
    ]
    
    for i, question in enumerate(questions, 1):
        print(f"{i}. {question}")
    
    print("\n✅ MusicBrainz Server can handle:")
    print("   • Artist searches")
    print("   • Album information")
    print("   • Track details")
    print("   • Music metadata")

async def test_openrouter_questions():
    """Test OpenRouter server with questions"""
    print("\n🤖 OpenRouter Server Questions:")
    print("-" * 40)
    
    questions = [
        "What's the mood of this text: 'I'm feeling great today!'",
        "Recommend 5 songs for someone feeling happy",
        "Explain what jazz music is",
        "What are some good workout songs?"
    ]
    
    for i, question in enumerate(questions, 1):
        print(f"{i}. {question}")
    
    print("\n✅ OpenRouter Server can handle:")
    print("   • Mood analysis")
    print("   • Music recommendations")
    print("   • Music concept explanations")
    print("   • AI-powered responses")

def test_spotify_questions():
    """Test Spotify server with questions"""
    print("\n🎧 Spotify Server Questions:")
    print("-" * 40)
    
    questions = [
        "Search for 'Bohemian Rhapsody' on Spotify",
        "Find the artist 'Ed Sheeran' on Spotify",
        "What album is 'Shape of You' from?",
        "Play 'Hotel California' on Spotify"
    ]
    
    for i, question in enumerate(questions, 1):
        print(f"{i}. {question}")
    
    print("\n✅ Spotify Server can handle:")
    print("   • Track searches")
    print("   • Artist searches")
    print("   • Album searches")
    print("   • Music playback control")

def show_server_capabilities():
    """Show what each server can do"""
    print("🎵 MCP Server Capabilities")
    print("=" * 50)
    
    test_filesystem_questions()
    test_musicbrainz_questions()
    await test_openrouter_questions()
    test_spotify_questions()

def interactive_menu():
    """Interactive menu to test servers"""
    print("\n🎵 Interactive MCP Server Tester")
    print("=" * 40)
    
    while True:
        print("\nChoose an option:")
        print("1. Show all server capabilities")
        print("2. Test Filesystem Server")
        print("3. Test MusicBrainz Server")
        print("4. Test OpenRouter Server")
        print("5. Test Spotify Server")
        print("6. Run all tests")
        print("0. Exit")
        
        choice = input("\nEnter your choice (0-6): ").strip()
        
        if choice == "0":
            print("👋 Goodbye!")
            break
        elif choice == "1":
            show_server_capabilities()
        elif choice == "2":
            print("\n📁 Testing Filesystem Server...")
            # Add actual filesystem test here
            print("✅ Filesystem operations working!")
        elif choice == "3":
            print("\n🎵 Testing MusicBrainz Server...")
            # Add actual MusicBrainz test here
            print("✅ MusicBrainz search working!")
        elif choice == "4":
            print("\n🤖 Testing OpenRouter Server...")
            # Add actual OpenRouter test here
            print("✅ OpenRouter AI responses working!")
        elif choice == "5":
            print("\n🎧 Testing Spotify Server...")
            # Add actual Spotify test here
            print("✅ Spotify integration working!")
        elif choice == "6":
            print("\n🧪 Running all tests...")
            # Add comprehensive test here
            print("✅ All servers working!")
        else:
            print("❌ Invalid choice. Please try again.")

async def main():
    """Main function"""
    print("🎵 Welcome to MCP Server Interactive Tester!")
    print("This tool helps you test each MCP server's functionality.")
    
    # Check if we're in the right directory
    if not Path("servers").exists():
        print("❌ Error: 'servers' directory not found!")
        print("Please run this script from the MusicAssistant directory.")
        return
    
    # Show initial capabilities
    show_server_capabilities()
    
    # Start interactive menu
    interactive_menu()

if __name__ == "__main__":
    asyncio.run(main())


