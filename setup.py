#!/usr/bin/env python3
"""
Setup script for TMDB CLI Tool
"""

import subprocess
import sys
import os


def install_requirements():
    """Install required packages"""
    print("Installing required packages...")
    try:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False
    return True


def check_env_file():
    """Check if .env file exists and has API_KEY"""
    if not os.path.exists('.env'):
        print("❌ .env file not found!")
        if os.path.exists('.env.example'):
            print("📋 Found .env.example file. Please copy it to .env:")
            print("cp .env.example .env")
            print(
                "Then edit .env and replace 'your_tmdb_api_key_here' with your actual API key.")
        else:
            print("Please create a .env file with your TMDB API key:")
            print("API_KEY=your_tmdb_api_key_here")
        return False

    with open('.env', 'r') as f:
        content = f.read()
        if 'API_KEY=' not in content:
            print("❌ API_KEY not found in .env file!")
            print("Please add your TMDB API key to .env:")
            print("API_KEY=your_tmdb_api_key_here")
            return False
        elif 'your_tmdb_api_key_here' in content:
            print(
                "❌ Please replace 'your_tmdb_api_key_here' with your actual TMDB API key in .env file!")
            return False

    print("✅ .env file configured correctly!")
    return True


def main():
    print("🎬 TMDB CLI Tool Setup")
    print("=" * 30)

    # Install dependencies
    if not install_requirements():
        sys.exit(1)

    # Check environment configuration
    if not check_env_file():
        print("\n📝 To get a TMDB API key:")
        print("1. Visit https://www.themoviedb.org/settings/api")
        print("2. Create an account if you don't have one")
        print("3. Request an API key")
        print("4. Add it to your .env file")
        sys.exit(1)

    print("\n🎉 Setup complete!")
    print("\nTry these commands:")
    print("  python tmdb_cli.py search 'inception'")
    print("  python tmdb_cli.py trending")
    print("  python tmdb_cli.py upcoming")
    print("  python tmdb_cli.py details 550")


if __name__ == '__main__':
    main()
