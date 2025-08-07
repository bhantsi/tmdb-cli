#!/bin/bash
# TMDB CLI Demo Script
# This script demonstrates all the new features

echo "🎬 TMDB CLI Enhanced Features Demo"
echo "=================================="
echo ""

echo "1. 🔍 Basic Search (still works as before)"
./tmdb search "inception" | head -20
echo ""

echo "2. 📈 Trending Movies"
./tmdb trending --type week | head -15
echo ""

echo "3. 🎯 Movie Recommendations by Genre"
./tmdb recommend --genre "action" | head -20
echo ""

echo "4. 🎯 Movie Recommendations based on Inception"
./tmdb recommend --movie-id 27205 | head -20
echo ""

echo "5. 📋 Current Watchlist Status"
./tmdb watchlist
echo ""

echo "6. 🎬 Interactive Browser Help"
./tmdb browse --help
echo ""

echo "7. 📚 All Available Commands"
./tmdb --help
echo ""

echo "🎉 Demo Complete!"
echo ""
echo "💡 Try these interactive commands:"
echo "   ./tmdb browse              # Interactive movie browser"
echo "   ./tmdb browse --category top_rated  # Browse top rated movies"
echo "   ./tmdb watchlist           # Manage your personal watchlist"
echo "   ./tmdb recommend --genre horror     # Get horror movie recommendations"
