#!/usr/bin/env python3
import json
import os
from datetime import datetime

# Read the selected games data
with open('selected_games.json', 'r', encoding='utf-8') as f:
    games = json.load(f)

# Game category descriptions for SEO
category_descriptions = {
    'puzzle': 'Challenge your mind with strategic puzzle-solving',
    'platformer': 'Jump, run, and explore in exciting platformer adventures',
    'skibidi-toilet': 'Experience quirky and fun Skibidi-themed gaming',
    'checkers': 'Master the classic strategy board game',
    'brain': 'Enhance your cognitive abilities with brain training',
    'games-for-girls': 'Enjoy creative and fashionable gaming experiences',
    'simulation': 'Experience realistic simulations and crafting',
    'bubble-shooter': 'Pop bubbles in addictive matching games',
    'coloring': 'Express creativity through digital art and coloring',
    'word': 'Expand vocabulary with engaging word puzzles',
    'jumping': 'Test your reflexes in jumping challenges',
    'runner': 'Race through endless running adventures',
    'hyper-casual': 'Quick and fun casual gaming sessions',
    'racing': 'Experience high-speed racing excitement',
    'fashion': 'Explore style and creativity in fashion games',
    'drawing': 'Create art and improve drawing skills',
    'arcade': 'Enjoy classic arcade-style gaming',
    'first-person-shooter': 'Experience intense tactical shooting',
    'casual': 'Relax with easy-to-play casual games',
    'building': 'Build and manage in strategic construction games',
    'match-3': 'Match gems and objects in colorful puzzles'
}

# Related games suggestions (simplified approach)
def get_related_games(current_game, all_games, limit=4):
    related = []
    current_category = current_game['category']
    
    # First, try to find games in the same category
    for game in all_games:
        if game['id'] != current_game['id'] and game['category'] == current_category and len(related) < limit:
            related.append(game)
    
    # If we need more, add games from other categories
    for game in all_games:
        if game['id'] != current_game['id'] and game not in related and len(related) < limit:
            related.append(game)
    
    return related[:limit]

# Generate game page template
def generate_game_page(game, related_games):
    # Clean and format game data
    title = game['title']
    slug = game['slug']
    description = game['description']
    category = game['category']
    category_display = category.replace('-', ' ').title()
    category_desc = category_descriptions.get(category, 'Enjoy this exciting game')
    
    # Create SEO-friendly keywords
    keywords = f"{title}, {category} games, browser games, HTML5 games, free online games, {category_display} gaming"
    
    # Format dimensions for responsive iframe
    width = game.get('width', '800')
    height = game.get('height', '600')
    aspect_ratio = f"{width}:{height}"
    
    # Generate related games HTML
    related_html = ""
    for related in related_games:
        related_html += f'''
        <div class="related-game">
            <a href="{related['slug']}.html">
                <img src="{related['cover_image']}" alt="{related['title']}" loading="lazy">
                <h4>{related['title']}</h4>
                <p>{related['description'][:80]}...</p>
            </a>
        </div>'''
    
    # Generate the complete HTML page
    html_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - Play Free Online | Kontextlora Gaming Hub</title>
    <meta name="description" content="Play {title} free online at Kontextlora. {description[:120]}... Start playing instantly in your browser!">
    <meta name="keywords" content="{keywords}">
    <meta name="author" content="Kontextlora Gaming Hub">
    <meta name="robots" content="index, follow">
    
    <!-- Open Graph Meta Tags -->
    <meta property="og:title" content="{title} - Free Online Game">
    <meta property="og:description" content="{description[:150]}">
    <meta property="og:image" content="{game['cover_image']}">
    <meta property="og:url" content="https://kontextlora.net/games/{slug}.html">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="Kontextlora Gaming Hub">
    
    <!-- Twitter Card Meta Tags -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{title} - Free Online Game">
    <meta name="twitter:description" content="{description[:150]}">
    <meta name="twitter:image" content="{game['cover_image']}">
    
    <!-- Schema.org Structured Data -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "Game",
        "name": "{title}",
        "description": "{description}",
        "image": "{game['cover_image']}",
        "genre": "{category_display}",
        "gamePlatform": ["Web Browser", "HTML5"],
        "operatingSystem": ["Windows", "macOS", "Linux", "iOS", "Android"],
        "applicationCategory": "Game",
        "offers": {{
            "@type": "Offer",
            "price": "0",
            "priceCurrency": "USD"
        }},
        "publisher": {{
            "@type": "Organization",
            "name": "Kontextlora Gaming Hub",
            "url": "https://kontextlora.net"
        }}
    }}
    </script>
    
    <link rel="canonical" href="https://kontextlora.net/games/{slug}.html">
    <link rel="stylesheet" href="../assets/css/main.css">
    <link rel="stylesheet" href="../assets/css/games.css">
    <link rel="stylesheet" href="../assets/css/responsive.css">
</head>
<body>
    <!-- Header -->
    <header class="site-header">
        <nav class="navigation">
            <div class="container">
                <div class="nav-brand">
                    <a href="../index.html">
                        <h1 class="logo">Kontextlora</h1>
                        <span class="tagline">Gaming Hub</span>
                    </a>
                </div>
                <ul class="nav-menu">
                    <li><a href="../index.html">Home</a></li>
                    <li><a href="../index.html#games">Games</a></li>
                    <li><a href="../index.html#categories">Categories</a></li>
                    <li><a href="../blog/">Blog</a></li>
                    <li><a href="../policies/about.html">About</a></li>
                </ul>
                <div class="hamburger">
                    <span></span>
                    <span></span>
                    <span></span>
                </div>
            </div>
        </nav>
    </header>

    <!-- Main Content -->
    <main class="game-page">
        <div class="container">
            <!-- Game Header -->
            <div class="game-header">
                <nav class="breadcrumb">
                    <a href="../index.html">Home</a> &gt; 
                    <a href="../index.html#games">Games</a> &gt; 
                    <a href="../index.html#categories">{category_display} Games</a> &gt; 
                    <span>{title}</span>
                </nav>
                
                <h1 class="game-title">{title}</h1>
                <div class="game-meta">
                    <span class="game-category">{category_display}</span>
                    <span class="game-rating">Rating: {float(game['rating']) * 5:.1f}/5</span>
                    <span class="game-type">Browser Game</span>
                </div>
            </div>

            <!-- Game Container -->
            <div class="game-container">
                <div class="game-wrapper">
                    <div class="game-iframe-container" style="aspect-ratio: {aspect_ratio};">
                        <iframe 
                            src="{game['iframe_url']}" 
                            width="{width}" 
                            height="{height}"
                            frameborder="0" 
                            allowfullscreen
                            title="{title} - Play Online"
                            loading="lazy">
                        </iframe>
                    </div>
                    
                    <div class="game-controls">
                        <button class="btn btn-fullscreen" onclick="toggleFullscreen()">⛶ Fullscreen</button>
                        <button class="btn btn-refresh" onclick="refreshGame()">↻ Restart Game</button>
                    </div>
                </div>

                <!-- Game Information -->
                <div class="game-info">
                    <div class="game-description">
                        <h2>About {title}</h2>
                        <p>{description}</p>
                        
                        <p>Experience the excitement of {category_desc} with {title}, one of the most engaging games in our collection. This premium browser-based game offers smooth gameplay, intuitive controls, and hours of entertainment without any downloads required.</p>
                        
                        <h3>Game Features</h3>
                        <ul class="game-features">
                            <li>✓ Instant play - no downloads or installations needed</li>
                            <li>✓ Compatible with all modern web browsers</li>
                            <li>✓ Responsive design works on desktop, tablet, and mobile</li>
                            <li>✓ High-quality graphics and smooth gameplay</li>
                            <li>✓ Regular updates and improvements</li>
                            <li>✓ Safe and secure gaming environment</li>
                        </ul>
                        
                        <h3>How to Play {title}</h3>
                        <p>Getting started with {title} is simple and straightforward. The game features intuitive controls that are easy to learn but challenging to master. Whether you're a beginner or an experienced player, you'll find the gameplay engaging and rewarding.</p>
                        
                        <p>Use your keyboard and mouse (or touch controls on mobile devices) to interact with the game. The controls are responsive and designed for optimal gaming performance across all devices.</p>
                        
                        <h3>Tips and Strategies</h3>
                        <p>To excel at {title}, consider these helpful tips:</p>
                        <ul>
                            <li>Take time to understand the game mechanics before rushing through levels</li>
                            <li>Practice regularly to improve your skills and reaction time</li>
                            <li>Pay attention to visual and audio cues that can help guide your strategy</li>
                            <li>Don't hesitate to restart if you want to try a different approach</li>
                            <li>Enjoy the experience - gaming should be fun and relaxing!</li>
                        </ul>
                    </div>

                    <div class="game-sidebar">
                        <div class="game-details">
                            <h3>Game Details</h3>
                            <div class="detail-item">
                                <strong>Category:</strong> {category_display}
                            </div>
                            <div class="detail-item">
                                <strong>Platform:</strong> Web Browser (HTML5)
                            </div>
                            <div class="detail-item">
                                <strong>Dimensions:</strong> {width} x {height}
                            </div>
                            <div class="detail-item">
                                <strong>Rating:</strong> {float(game['rating']) * 5:.1f}/5 Stars
                            </div>
                            <div class="detail-item">
                                <strong>Suitable for:</strong> All Ages
                            </div>
                            <div class="detail-item">
                                <strong>Cost:</strong> Free to Play
                            </div>
                        </div>
                        
                        <div class="game-tags">
                            <h3>Game Tags</h3>
                            <div class="tags">
                                <span class="tag">{category_display}</span>
                                <span class="tag">Browser Game</span>
                                <span class="tag">HTML5</span>
                                <span class="tag">Free</span>
                                <span class="tag">No Download</span>
                                <span class="tag">Instant Play</span>
                            </div>
                        </div>

                        <!-- Advertisement Space -->
                        <div class="ad-space">
                            <!-- AdSense ad unit would go here -->
                            <div class="ad-placeholder">
                                <p>Advertisement</p>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Related Games -->
            <section class="related-games">
                <h2>More Games Like {title}</h2>
                <p>If you enjoyed {title}, check out these other exciting games from our collection:</p>
                
                <div class="related-games-grid">
                    {related_html}
                </div>
                
                <div class="more-games-link">
                    <a href="../index.html#games" class="btn btn-secondary">Browse All Games</a>
                </div>
            </section>

            <!-- Game Categories -->
            <section class="category-showcase">
                <h2>Explore {category_display} Games</h2>
                <p>{category_desc} with our curated selection of {category_display.lower()} games. Each game is carefully selected for quality, entertainment value, and engaging gameplay.</p>
                
                <p>Our {category_display.lower()} games collection features diverse titles that cater to different skill levels and preferences. Whether you're looking for a quick gaming session or an extended play experience, you'll find the perfect game to match your mood and available time.</p>
                
                <div class="category-benefits">
                    <h3>Why Choose Our {category_display} Games?</h3>
                    <ul>
                        <li>Curated for quality and entertainment value</li>
                        <li>Optimized for all devices and browsers</li>
                        <li>Regular updates with new titles</li>
                        <li>Safe, secure, and ad-supported gaming environment</li>
                        <li>Community-driven recommendations and reviews</li>
                    </ul>
                </div>
                
                <a href="../index.html#categories" class="btn btn-primary">View All Categories</a>
            </section>
        </div>
    </main>

    <!-- Footer -->
    <footer class="site-footer">
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h3>Popular Games</h3>
                    <ul>
                        <li><a href="join-skibidi-clash-3d-1.html">Join Skibidi Clash 3D</a></li>
                        <li><a href="factory-builder-1.html">Factory Builder</a></li>
                        <li><a href="your-past.html">Your Past</a></li>
                        <li><a href="subway-princess-run-1.html">Subway Princess Run</a></li>
                    </ul>
                </div>
                
                <div class="footer-section">
                    <h3>Game Categories</h3>
                    <ul>
                        <li><a href="../index.html#puzzle-games">Puzzle Games</a></li>
                        <li><a href="../index.html#action-games">Action Games</a></li>
                        <li><a href="../index.html#racing-games">Racing Games</a></li>
                        <li><a href="../index.html#casual-games">Casual Games</a></li>
                    </ul>
                </div>
                
                <div class="footer-section">
                    <h3>Platform</h3>
                    <ul>
                        <li><a href="../policies/about.html">About Us</a></li>
                        <li><a href="../blog/">Gaming Blog</a></li>
                        <li><a href="../policies/contact.html">Contact</a></li>
                        <li><a href="../policies/privacy-policy.html">Privacy Policy</a></li>
                    </ul>
                </div>
                
                <div class="footer-section">
                    <h3>Kontextlora Gaming Hub</h3>
                    <p>Premium browser-based gaming experiences for players worldwide. Play instantly, no downloads required!</p>
                    <p><a href="../index.html">← Return to Gaming Hub</a></p>
                </div>
            </div>
            
            <div class="footer-bottom">
                <p>&copy; 2024 Kontextlora Gaming Hub. All rights reserved.</p>
                <p>Enjoy {title} and explore our complete collection of free online games!</p>
            </div>
        </div>
    </footer>

    <!-- JavaScript -->
    <script src="../assets/js/main.js"></script>
    <script src="../assets/js/games.js"></script>
    
    <script>
        // Game-specific JavaScript
        function toggleFullscreen() {{
            const iframe = document.querySelector('.game-iframe-container iframe');
            if (iframe.requestFullscreen) {{
                iframe.requestFullscreen();
            }} else if (iframe.webkitRequestFullscreen) {{
                iframe.webkitRequestFullscreen();
            }} else if (iframe.mozRequestFullScreen) {{
                iframe.mozRequestFullScreen();
            }}
        }}
        
        function refreshGame() {{
            const iframe = document.querySelector('.game-iframe-container iframe');
            iframe.src = iframe.src;
        }}
        
        // Analytics event tracking
        if (typeof gtag !== 'undefined') {{
            gtag('event', 'game_view', {{
                'game_title': '{title}',
                'game_category': '{category}',
                'custom_map': {{
                    'game_id': '{game["id"]}'
                }}
            }});
        }}
    </script>
</body>
</html>'''
    
    return html_content

# Generate all game pages
print("Generating individual game pages...")
for i, game in enumerate(games, 1):
    # Get related games for this game
    related_games = get_related_games(game, games)
    
    # Generate the HTML content
    html_content = generate_game_page(game, related_games)
    
    # Write to file
    filename = f"games/{game['slug']}.html"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"Generated {i}/30: {game['title']} -> {filename}")

print(f"Successfully generated all {len(games)} game pages!")
print("Each page includes:")
print("- SEO-optimized meta tags and structured data")
print("- Responsive iframe game integration")
print("- Related games recommendations")
print("- Comprehensive game information and tips")
print("- Internal linking strategy")
print("- AdSense-ready ad placement areas")