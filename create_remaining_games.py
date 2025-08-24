#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import csv
import os
import sys

# Game template
GAME_TEMPLATE = '''<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="{title} - {description_ja}">
    <meta name="keywords" content="{category}, 無料ゲーム, オンラインゲーム, ブラウザゲーム">
    <title>{title} | kontextlora.net</title>
    <link rel="stylesheet" href="../css/style.css">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@300;400;500;700&display=swap" rel="stylesheet">
</head>
<body>
    <header class="header">
        <nav class="navbar">
            <div class="nav-container">
                <div class="nav-logo">
                    <a href="../" class="nav-logo-link">🎮 kontextlora.net</a>
                </div>
                <div class="nav-menu" id="nav-menu">
                    <a href="../" class="nav-link">ホーム</a>
                    <a href="../games/" class="nav-link">ゲーム</a>
                    <a href="../blog/" class="nav-link">ブログ</a>
                    <a href="../about.html" class="nav-link">サイトについて</a>
                    <a href="../contact.html" class="nav-link">お問い合わせ</a>
                </div>
                <div class="nav-toggle" id="nav-toggle">
                    <span class="bar"></span>
                    <span class="bar"></span>
                    <span class="bar"></span>
                </div>
            </div>
        </nav>
    </header>

    <main class="main game-main">
        <div class="game-header">
            <div class="container">
                <div class="breadcrumb">
                    <a href="../">ホーム</a> > <a href="../games/">ゲーム</a> > <span>{title}</span>
                </div>
                
                <div class="game-info">
                    <div class="game-title-section">
                        <h1 class="game-title">{title}</h1>
                        <div class="game-meta">
                            <span class="game-category">{emoji} {category_ja}</span>
                            <span class="game-rating">⭐ {rating} (1,000+ votes)</span>
                            <span class="game-plays">🎮 10,000+ プレイ</span>
                        </div>
                    </div>
                    
                    <div class="game-actions">
                        <button class="btn btn-primary game-fullscreen">フルスクリーン</button>
                        <button class="btn btn-secondary game-share">シェア</button>
                        <button class="btn btn-outline game-favorite">お気に入り</button>
                    </div>
                </div>
            </div>
        </div>

        <div class="game-content">
            <div class="container">
                <div class="game-layout">
                    <div class="game-main-content">
                        <div class="game-container" id="game-container">
                            <iframe 
                                src="{iframe_url}"
                                width="100%" 
                                height="600" 
                                frameborder="0" 
                                scrolling="no" 
                                allowfullscreen
                                title="{title} ゲーム">
                            </iframe>
                        </div>
                        
                        <div class="game-description">
                            <h2>ゲームについて</h2>
                            <p>{description_ja}</p>
                            
                            <p>{extended_description}</p>

                            <h3>🎮 ゲームの特徴</h3>
                            <ul>
                                {features}
                            </ul>

                            <h3>🕹️ 操作方法</h3>
                            <div class="game-controls">
                                {controls}
                            </div>

                            <h3>🏆 ゲームのコツ</h3>
                            <div class="game-tips">
                                {tips}
                            </div>
                        </div>
                    </div>
                    
                    <div class="game-sidebar">
                        <div class="sidebar-section">
                            <h3>ゲーム情報</h3>
                            <div class="game-stats">
                                <div class="stat-item">
                                    <span class="stat-label">カテゴリー：</span>
                                    <span class="stat-value">{category_ja}</span>
                                </div>
                                <div class="stat-item">
                                    <span class="stat-label">難易度：</span>
                                    <span class="stat-value">{difficulty}</span>
                                </div>
                                <div class="stat-item">
                                    <span class="stat-label">推奨年齢：</span>
                                    <span class="stat-value">{age_rating}</span>
                                </div>
                                <div class="stat-item">
                                    <span class="stat-label">プレイ時間：</span>
                                    <span class="stat-value">{play_time}</span>
                                </div>
                                <div class="stat-item">
                                    <span class="stat-label">画面向き：</span>
                                    <span class="stat-value">{orientation_ja}</span>
                                </div>
                            </div>
                        </div>

                        <div class="sidebar-section">
                            <h3>ゲームタグ</h3>
                            <div class="game-tags">
                                {tags}
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </main>

    <footer class="footer">
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h3 class="footer-title">🎮 kontextlora.net</h3>
                    <p class="footer-description">最高の無料オンラインゲーム体験をお届けします。</p>
                </div>
                <div class="footer-section">
                    <h4 class="footer-subtitle">ゲーム</h4>
                    <ul class="footer-links">
                        <li><a href="../games/">すべてのゲーム</a></li>
                        <li><a href="../games/?category={category}">{category_ja}</a></li>
                    </ul>
                </div>
                <div class="footer-section">
                    <h4 class="footer-subtitle">法的情報</h4>
                    <ul class="footer-links">
                        <li><a href="../privacy-policy.html">プライバシーポリシー</a></li>
                        <li><a href="../terms-of-service.html">利用規約</a></li>
                    </ul>
                </div>
            </div>
            <div class="footer-bottom">
                <p>&copy; 2024 kontextlora.net. All rights reserved.</p>
            </div>
        </div>
    </footer>

    <script src="../js/script.js"></script>
    <script>
        document.addEventListener('DOMContentLoaded', function() {{
            if (window.GameSite && window.GameSite.trackGamePlay) {{
                window.GameSite.trackGamePlay('{namespace}');
            }}
            setupGameControls('{namespace}');
        }});
        
        function setupGameControls(gameName) {{
            const fullscreenBtn = document.querySelector('.game-fullscreen');
            const gameContainer = document.getElementById('game-container');
            const shareBtn = document.querySelector('.game-share');
            const favoriteBtn = document.querySelector('.game-favorite');
            
            if (fullscreenBtn && gameContainer) {{
                fullscreenBtn.addEventListener('click', function() {{
                    if (gameContainer.requestFullscreen) {{
                        gameContainer.requestFullscreen();
                    }}
                }});
            }}
            
            if (shareBtn) {{
                shareBtn.addEventListener('click', function() {{
                    if (navigator.share) {{
                        navigator.share({{
                            title: '{title}',
                            text: '{description_ja}',
                            url: window.location.href
                        }});
                    }} else {{
                        navigator.clipboard.writeText(window.location.href);
                        alert('URLがコピーされました！');
                    }}
                }});
            }}
            
            if (favoriteBtn) {{
                const isFavorite = localStorage.getItem(`favorite-${{gameName}}`) === 'true';
                if (isFavorite) {{
                    favoriteBtn.textContent = 'お気に入り済み';
                    favoriteBtn.classList.add('favorited');
                }}
                
                favoriteBtn.addEventListener('click', function() {{
                    const currentlyFavorited = localStorage.getItem(`favorite-${{gameName}}`) === 'true';
                    
                    if (currentlyFavorited) {{
                        localStorage.removeItem(`favorite-${{gameName}}`);
                        this.textContent = 'お気に入り';
                        this.classList.remove('favorited');
                    }} else {{
                        localStorage.setItem(`favorite-${{gameName}}`, 'true');
                        this.textContent = 'お気に入り済み';
                        this.classList.add('favorited');
                    }}
                }});
            }}
        }}
    </script>
    <style>
        .game-main {{
            padding-top: 0;
        }}
        
        .game-header {{
            background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
            color: white;
            padding: 40px 0 30px;
        }}
        
        .breadcrumb {{
            margin-bottom: 20px;
            font-size: 0.9rem;
        }}
        
        .breadcrumb a {{
            color: rgba(255, 255, 255, 0.8);
            text-decoration: none;
        }}
        
        .breadcrumb a:hover {{
            color: white;
        }}
        
        .breadcrumb span {{
            color: white;
        }}
        
        .game-info {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 2rem;
        }}
        
        .game-title {{
            font-size: 2.5rem;
            margin-bottom: 1rem;
            color: white;
        }}
        
        .game-meta {{
            display: flex;
            gap: 1rem;
            flex-wrap: wrap;
        }}
        
        .game-meta span {{
            background: rgba(255, 255, 255, 0.2);
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.9rem;
        }}
        
        .game-actions {{
            display: flex;
            gap: 1rem;
            flex-wrap: wrap;
        }}
        
        .game-content {{
            padding: 40px 0;
        }}
        
        .game-layout {{
            display: grid;
            grid-template-columns: 1fr 300px;
            gap: 3rem;
        }}
        
        .game-container {{
            background: white;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 4px 20px var(--shadow);
            margin-bottom: 2rem;
        }}
        
        .game-container iframe {{
            display: block;
            width: 100%;
            height: 600px;
        }}
        
        .game-description h2,
        .game-description h3 {{
            color: var(--text-primary);
            margin-top: 2rem;
            margin-bottom: 1rem;
        }}
        
        .game-description ul {{
            margin-left: 1.5rem;
            margin-bottom: 1.5rem;
        }}
        
        .game-description li {{
            margin-bottom: 0.5rem;
            color: var(--text-secondary);
        }}
        
        .game-controls,
        .game-tips {{
            background: var(--surface);
            padding: 1.5rem;
            border-radius: 8px;
            margin: 1rem 0;
        }}
        
        .control-item {{
            margin-bottom: 0.8rem;
            color: var(--text-secondary);
        }}
        
        .control-item strong {{
            color: var(--text-primary);
        }}
        
        .game-tips p {{
            margin-bottom: 1rem;
        }}
        
        .game-tips strong {{
            color: var(--primary-color);
        }}
        
        .game-sidebar {{
            display: flex;
            flex-direction: column;
            gap: 2rem;
        }}
        
        .sidebar-section {{
            background: white;
            padding: 1.5rem;
            border-radius: 12px;
            box-shadow: 0 2px 10px var(--shadow);
        }}
        
        .sidebar-section h3 {{
            margin-bottom: 1rem;
            color: var(--text-primary);
        }}
        
        .game-stats {{
            display: flex;
            flex-direction: column;
            gap: 0.8rem;
        }}
        
        .stat-item {{
            display: flex;
            justify-content: space-between;
            padding: 0.5rem 0;
            border-bottom: 1px solid var(--border);
        }}
        
        .stat-label {{
            color: var(--text-secondary);
        }}
        
        .stat-value {{
            color: var(--text-primary);
            font-weight: 500;
        }}
        
        .game-tags {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
        }}
        
        .tag {{
            background: var(--accent);
            color: white;
            padding: 4px 8px;
            border-radius: 12px;
            font-size: 0.8rem;
        }}
        
        .favorited {{
            background: var(--success) !important;
            border-color: var(--success) !important;
        }}
        
        @media (max-width: 1024px) {{
            .game-layout {{
                grid-template-columns: 1fr;
                gap: 2rem;
            }}
            
            .game-sidebar {{
                order: -1;
            }}
        }}
        
        @media (max-width: 768px) {{
            .game-info {{
                flex-direction: column;
                align-items: flex-start;
                gap: 1rem;
            }}
            
            .game-title {{
                font-size: 2rem;
            }}
            
            .game-meta {{
                gap: 0.5rem;
            }}
            
            .game-actions {{
                gap: 0.5rem;
            }}
            
            .game-actions .btn {{
                padding: 8px 16px;
                font-size: 0.9rem;
            }}
            
            .game-container iframe {{
                height: 400px;
            }}
        }}
    </style>
</body>
</html>'''

# Category mappings
CATEGORY_MAP = {
    'puzzle': {'ja': 'パズル', 'emoji': '🧩'},
    'jumping': {'ja': 'ジャンプ', 'emoji': '🦘'},
    'basketball': {'ja': 'バスケットボール', 'emoji': '🏀'},
    'arcade': {'ja': 'アーケード', 'emoji': '🎮'},
    'drifting': {'ja': 'ドリフト', 'emoji': '🚗'},
    'two-player': {'ja': '2プレイヤー', 'emoji': '👥'},
    'dress-up': {'ja': 'ドレスアップ', 'emoji': '👗'},
    'action': {'ja': 'アクション', 'emoji': '⚡'},
    'retro': {'ja': 'レトロ', 'emoji': '🕹️'},
    'educational': {'ja': '教育', 'emoji': '🎓'},
    'casual': {'ja': 'カジュアル', 'emoji': '😊'},
    'io': {'ja': 'IO', 'emoji': '🌐'},
    'runner': {'ja': 'ランナー', 'emoji': '🏃‍♂️'},
    'shooter': {'ja': 'シューター', 'emoji': '🎯'},
    'horror': {'ja': 'ホラー', 'emoji': '👻'},
    'escape': {'ja': '脱出', 'emoji': '🚪'},
    'clicker': {'ja': 'クリッカー', 'emoji': '👆'},
    'archery': {'ja': 'アーチェリー', 'emoji': '🏹'},
    'racing': {'ja': 'レーシング', 'emoji': '🏎️'},
    'sport': {'ja': 'スポーツ', 'emoji': '⚽'},
    'strategy': {'ja': 'ストラテジー', 'emoji': '♟️'},
}

# Generate Japanese content based on category
def generate_content(category, title):
    base_features = [
        '<li>🎮 直感的で使いやすい操作システム</li>',
        '<li>🌟 美しく鮮やかなグラフィックデザイン</li>',
        '<li>🎵 没入感を高めるサウンドエフェクト</li>',
        '<li>📱 あらゆるデバイスで快適にプレイ可能</li>',
        '<li>🆓 完全無料でお楽しみいただけます</li>'
    ]
    
    controls = [
        '<div class="control-item"><strong>マウス：</strong> クリックして操作</div>',
        '<div class="control-item"><strong>キーボード：</strong> 矢印キーで移動</div>',
        '<div class="control-item"><strong>タッチ：</strong> タップして操作（モバイル）</div>'
    ]
    
    tips = [
        '<p><strong>💡 基本をマスター：</strong> まずは操作方法をしっかりと覚えましょう。</p>',
        '<p><strong>🎯 集中力を保つ：</strong> 集中してプレイすることで良い結果が得られます。</p>',
        '<p><strong>⚡ 練習を重ねる：</strong> 繰り返しプレイして技術を向上させましょう。</p>',
        '<p><strong>🧘 楽しむ気持ち：</strong> 何よりもゲームを楽しむことが大切です。</p>'
    ]
    
    return {
        'features': '\\n                '.join(base_features),
        'controls': '\\n                                '.join(controls),
        'tips': '\\n                                '.join(tips)
    }

def create_game_page(game_data):
    category = game_data[4].strip().strip("'")
    title = game_data[1].strip().strip("'")
    namespace = game_data[2].strip().strip("'")
    description = game_data[3].strip().strip("'").replace('"', '').replace("'", '')
    iframe_url = game_data[13].strip().strip("'")
    orientation = game_data[5].strip().strip("'")
    
    # Get category info
    cat_info = CATEGORY_MAP.get(category, {'ja': category, 'emoji': '🎮'})
    
    # Generate content
    content = generate_content(category, title)
    
    # Create Japanese descriptions
    descriptions = {
        'puzzle': 'この魅力的なパズルゲームで論理的思考力と問題解決能力を鍛えましょう。',
        'jumping': 'スリリングなジャンプアクションで反射神経と正確性を試しましょう。',
        'basketball': 'バスケットボールの技術と戦略を駆使してハイスコアを目指しましょう。',
        'arcade': 'クラシックなアーケードスタイルのゲームプレイをお楽しみください。',
        'action': '激しいアクションと戦略的な要素が組み合わされたエキサイティングな体験。',
        'educational': '楽しみながら学習できる教育的なゲーム体験をお届けします。'
    }
    
    # Orientation mapping
    orientation_map = {
        'portrait': '縦向き推奨',
        'landscape': '横向き推奨',
        'all': '縦・横対応'
    }
    
    # Create tags
    tags = [
        f'<span class="tag">{cat_info["ja"]}</span>',
        '<span class="tag">無料</span>',
        '<span class="tag">ブラウザ</span>',
        '<span class="tag">HTML5</span>'
    ]
    
    # Fill template
    html_content = GAME_TEMPLATE.format(
        title=title,
        namespace=namespace,
        description_ja=descriptions.get(category, description),
        extended_description="このゲームは最新のHTML5技術を使用して開発され、すべての現代的なブラウザで快適にプレイできます。友達と一緒に楽しんだり、ハイスコアを目指してチャレンジしたりと、様々な楽しみ方があります。",
        category=category,
        category_ja=cat_info['ja'],
        emoji=cat_info['emoji'],
        iframe_url=iframe_url,
        rating="4.2",
        difficulty="★★★☆☆",
        age_rating="全年齢対象",
        play_time="5-20分",
        orientation_ja=orientation_map.get(orientation, '縦・横対応'),
        features=content['features'],
        controls=content['controls'],
        tips=content['tips'],
        tags='\\n                                '.join(tags)
    )
    
    return html_content

def main():
    # Read CSV file
    games_created = 0
    
    try:
        with open('selected_30_games.csv', 'r', encoding='utf-8') as file:
            csv_reader = csv.reader(file)
            header = next(csv_reader)  # Skip header
            
            for row in csv_reader:
                if len(row) >= 14:  # Ensure we have all required columns
                    namespace = row[2].strip().strip("'")
                    
                    # Skip already created games
                    if namespace in ['make-a-shape-puzzle', 'jumping-cube']:
                        continue
                        
                    # Create HTML content
                    html_content = create_game_page(row)
                    
                    # Write to file
                    filename = f'games/{namespace}.html'
                    with open(filename, 'w', encoding='utf-8') as game_file:
                        game_file.write(html_content)
                    
                    games_created += 1
                    print(f"Created: {filename}")
                    
                    # Limit to 18 more games (total 20 with existing 2)
                    if games_created >= 18:
                        break
                        
    except FileNotFoundError:
        print("Error: selected_30_games.csv not found")
        return
    except Exception as e:
        print(f"Error: {e}")
        return
    
    print(f"\\nTotal games created: {games_created}")
    print("Game pages generation complete!")

if __name__ == "__main__":
    main()