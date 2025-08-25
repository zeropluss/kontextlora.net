#!/usr/bin/env python3
import json
import os

# Read the selected games data
with open('selected_games.json', 'r', encoding='utf-8') as f:
    games = json.load(f)

# Create individual game HTML files
for game in games:
    slug = game['slug']
    filename = f"games/{slug}.html"
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("")  # Empty file for now, will be filled later with actual content

# Create blog article files
blog_topics = [
    "ultimate-guide-online-gaming-2024",
    "best-puzzle-games-brain-training", 
    "mobile-vs-desktop-gaming-pros-cons",
    "history-evolution-browser-games",
    "top-educational-games-kids-adults",
    "gaming-addiction-healthy-habits", 
    "future-html5-gaming-technology",
    "classic-arcade-games-modern-adaptations",
    "multiplayer-browser-games-social-gaming",
    "beginner-guide-different-game-genres"
]

for topic in blog_topics:
    filename = f"blog/{topic}.html"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("")  # Empty file for now, will be filled later with actual content

print(f"Created {len(games)} game pages and {len(blog_topics)} blog articles")