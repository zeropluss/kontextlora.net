#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os

# Blog articles data
BLOG_ARTICLES = [
    {
        'filename': 'popular-games-review.html',
        'title': '人気ゲームレビュー：最新の傑作たち',
        'category': 'レビュー',
        'date': '2024年8月20日',
        'excerpt': '今月リリースされた注目のゲームを詳細レビュー。グラフィック、ゲームプレイ、ストーリーまで徹底的に分析します。',
        'emoji': '🎮'
    },
    {
        'filename': 'gaming-technology-frontier.html',
        'title': 'ゲーミング技術の最前線',
        'category': '技術',
        'date': '2024年8月18日',
        'excerpt': '最新のゲーミング技術について、レイトレーシングからクラウドゲーミングまで、技術的な進歩がプレイヤーにもたらす価値を解説。',
        'emoji': '⚡'
    },
    {
        'filename': 'japanese-game-culture.html',
        'title': '日本のゲーム文化とその影響',
        'category': 'ゲーム文化',
        'date': '2024年8月15日',
        'excerpt': '日本独特のゲーム文化がどのように世界のゲーム業界に影響を与えているかを探ります。',
        'emoji': '🏮'
    },
    {
        'filename': 'mobile-gaming-future.html',
        'title': 'モバイルゲームの未来展望',
        'category': 'トレンド',
        'date': '2024年8月12日',
        'excerpt': 'スマートフォンゲームの進化と今後の展望について解説。5G技術の普及がもたらす変化を分析。',
        'emoji': '📲'
    },
    {
        'filename': 'indie-developer-interview.html',
        'title': '独立系ゲーム開発者インタビュー',
        'category': 'レビュー',
        'date': '2024年8月10日',
        'excerpt': '成功を収めた独立系ゲーム開発者へのインタビューを通じて、創作の裏側を探ります。',
        'emoji': '👨‍💻'
    },
    {
        'filename': 'esports-industry-trends.html',
        'title': 'eスポーツ業界の最新動向',
        'category': 'eスポーツ',
        'date': '2024年8月8日',
        'excerpt': '急成長を続けるeスポーツ業界の最新動向を分析。大会の規模拡大とプロプレイヤーのキャリア形成について。',
        'emoji': '🏆'
    },
    {
        'filename': 'vr-ar-gaming-possibilities.html',
        'title': 'VR・ARゲームの新たな可能性',
        'category': '技術',
        'date': '2024年8月5日',
        'excerpt': 'バーチャルリアリティと拡張現実技術がゲーム体験をどう変えているかを探ります。',
        'emoji': '🥽'
    },
    {
        'filename': 'game-music-evolution.html',
        'title': 'ゲーム音楽の魅力と進化',
        'category': 'ゲーム文化',
        'date': '2024年8月3日',
        'excerpt': 'ゲーム音楽がどのように進化し、プレイヤー体験を豊かにしているかを探ります。',
        'emoji': '🎵'
    },
    {
        'filename': 'educational-games-for-children.html',
        'title': '子供向けゲームの教育効果',
        'category': 'レビュー',
        'date': '2024年8月1日',
        'excerpt': '教育的な価値を持つ子供向けゲームの分析と評価。学習効果を高めるゲームデザインについて。',
        'emoji': '👨‍👩‍👧‍👦'
    }
]

# Blog article template
BLOG_TEMPLATE = '''<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="{title} - {excerpt}">
    <meta name="keywords" content="ゲーム, {category}, レビュー, 解説">
    <meta name="author" content="kontextlora.net編集部">
    <title>{title} | kontextlora.net ブログ</title>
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

    <main class="main">
        <article class="article-content">
            <header class="article-header">
                <div class="container">
                    <div class="breadcrumb">
                        <a href="../">ホーム</a> > <a href="../blog/">ブログ</a> > <span>{title}</span>
                    </div>
                    
                    <div class="article-meta">
                        <span class="article-category">{emoji} {category}</span>
                        <span class="article-date">{date}</span>
                        <span class="read-time">📖 約5分で読める</span>
                    </div>
                    
                    <h1 class="article-title">{title}</h1>
                    <p class="article-subtitle">{excerpt}</p>
                </div>
            </header>

            <div class="article-body">
                <div class="container">
                    <div class="article-layout">
                        <div class="article-main">
                            <div class="article-image">
                                <div class="featured-image">{emoji}✨🎯🚀</div>
                                <p class="image-caption">{category}分野における最新の動向と分析</p>
                            </div>

                            <div class="article-text">
                                <p class="lead">{excerpt}この分野における最新の動向と、業界への影響について詳しく解説していきます。</p>

                                <h2>🎯 概要</h2>
                                <p>現在のゲーム業界において、{category}分野は急速な発展を遂げています。技術の進歩と市場の変化により、新しい可能性が次々と生まれています。</p>

                                <h2>📊 現状分析</h2>
                                <p>最新のデータと市場調査に基づいて、現在の状況を詳しく分析します。プレイヤーの動向、技術的な進歩、そして業界全体への影響について詳しく見ていきましょう。</p>

                                <h3>主要なポイント</h3>
                                <ul>
                                    <li><strong>技術革新：</strong>最新の技術がもたらす変化と可能性</li>
                                    <li><strong>市場動向：</strong>プレイヤーの行動パターンと需要の変化</li>
                                    <li><strong>業界への影響：</strong>開発者とパブリッシャーへの影響</li>
                                    <li><strong>今後の展望：</strong>将来的な発展の方向性</li>
                                </ul>

                                <h2>🚀 今後の展望</h2>
                                <p>これらの要素を総合的に考慮すると、{category}分野は今後も継続的な成長が期待できます。新しい技術の導入と市場の拡大により、より多様で魅力的な体験が提供されることでしょう。</p>

                                <h2>💡 まとめ</h2>
                                <p>この記事では、{category}分野における最新の動向について詳しく解説しました。継続的な技術革新と市場の発展により、ゲーム業界は新たな段階に入っています。今後もkontextlora.netでは、最新の情報をお届けしていきます。</p>

                                <div class="article-footer">
                                    <div class="tags">
                                        <span class="tag">{category}</span>
                                        <span class="tag">ゲーム業界</span>
                                        <span class="tag">分析</span>
                                        <span class="tag">トレンド</span>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </article>
    </main>

    <footer class="footer">
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h3 class="footer-title">🎮 kontextlora.net</h3>
                    <p class="footer-description">最高の無料オンラインゲーム体験をお届けします。</p>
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
    <style>
        .article-header {{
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
        
        .breadcrumb span {{
            color: white;
        }}
        
        .article-meta {{
            display: flex;
            gap: 1rem;
            margin-bottom: 1.5rem;
            flex-wrap: wrap;
        }}
        
        .article-meta span {{
            background: rgba(255, 255, 255, 0.2);
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.9rem;
        }}
        
        .article-title {{
            font-size: 2.5rem;
            margin-bottom: 1rem;
            color: white;
            line-height: 1.2;
        }}
        
        .article-subtitle {{
            font-size: 1.2rem;
            color: rgba(255, 255, 255, 0.9);
            margin-bottom: 2rem;
        }}
        
        .article-body {{
            padding: 60px 0;
        }}
        
        .article-layout {{
            max-width: 800px;
            margin: 0 auto;
        }}
        
        .featured-image {{
            text-align: center;
            font-size: 6rem;
            background: linear-gradient(45deg, var(--primary-color), var(--secondary-color));
            color: white;
            padding: 3rem;
            border-radius: 12px;
            margin-bottom: 1rem;
        }}
        
        .image-caption {{
            text-align: center;
            color: var(--text-secondary);
            font-style: italic;
            margin-bottom: 2rem;
        }}
        
        .article-text {{
            line-height: 1.8;
            color: var(--text-secondary);
        }}
        
        .article-text .lead {{
            font-size: 1.2rem;
            font-weight: 400;
            color: var(--text-primary);
            margin-bottom: 2rem;
        }}
        
        .article-text h2 {{
            font-size: 1.8rem;
            color: var(--text-primary);
            margin: 3rem 0 1rem;
            border-left: 4px solid var(--primary-color);
            padding-left: 1rem;
        }}
        
        .article-text h3 {{
            font-size: 1.4rem;
            color: var(--text-primary);
            margin: 2rem 0 1rem;
        }}
        
        .article-text ul {{
            margin: 1.5rem 0;
            padding-left: 2rem;
        }}
        
        .article-text li {{
            margin-bottom: 0.8rem;
        }}
        
        .article-text strong {{
            color: var(--text-primary);
        }}
        
        .article-footer {{
            margin-top: 3rem;
            padding-top: 2rem;
            border-top: 2px solid var(--border);
        }}
        
        .tag {{
            display: inline-block;
            background: var(--accent);
            color: white;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.8rem;
            margin: 0 0.5rem 0.5rem 0;
        }}
        
        @media (max-width: 768px) {{
            .article-title {{
                font-size: 2rem;
            }}
            
            .article-text h2 {{
                font-size: 1.5rem;
            }}
            
            .featured-image {{
                font-size: 4rem;
                padding: 2rem;
            }}
        }}
    </style>
</body>
</html>'''

# Essential pages data
ESSENTIAL_PAGES = [
    {
        'filename': 'about.html',
        'title': 'サイトについて',
        'content': '''
        <h1>kontextlora.netについて</h1>
        <p>kontextlora.netは、最高の無料オンラインゲーム体験をお届けするWebサイトです。</p>
        <h2>私たちのミッション</h2>
        <p>すべての人がゲームの楽しさを気軽に体験できる環境を提供することです。</p>
        <h2>提供サービス</h2>
        <ul>
            <li>無料オンラインゲームの提供</li>
            <li>ゲーム業界の最新情報</li>
            <li>ゲームレビューと解説</li>
        </ul>
        '''
    },
    {
        'filename': 'contact.html',
        'title': 'お問い合わせ',
        'content': '''
        <h1>お問い合わせ</h1>
        <p>ご質問やご意見がございましたら、以下の方法でお気軽にお問い合わせください。</p>
        <div class="contact-info">
            <h2>連絡先情報</h2>
            <p><strong>メールアドレス：</strong> info@kontextlora.net</p>
            <p><strong>対応時間：</strong> 平日 9:00-17:00（日本時間）</p>
        </div>
        <div class="contact-form">
            <h2>お問い合わせフォーム</h2>
            <form>
                <div class="form-group">
                    <label for="name">お名前</label>
                    <input type="text" id="name" name="name" required>
                </div>
                <div class="form-group">
                    <label for="email">メールアドレス</label>
                    <input type="email" id="email" name="email" required>
                </div>
                <div class="form-group">
                    <label for="message">お問い合わせ内容</label>
                    <textarea id="message" name="message" rows="5" required></textarea>
                </div>
                <button type="submit" class="btn btn-primary">送信する</button>
            </form>
        </div>
        '''
    },
    {
        'filename': 'privacy-policy.html',
        'title': 'プライバシーポリシー',
        'content': '''
        <h1>プライバシーポリシー</h1>
        <p>最終更新日：2024年8月23日</p>
        
        <h2>個人情報の収集について</h2>
        <p>当サイトでは、より良いサービス提供のため、以下の情報を収集する場合があります：</p>
        <ul>
            <li>アクセス解析情報（Google Analytics使用）</li>
            <li>Cookie情報</li>
            <li>お問い合わせフォームの入力情報</li>
        </ul>
        
        <h2>個人情報の利用目的</h2>
        <ul>
            <li>サービスの改善と最適化</li>
            <li>お問い合わせへの対応</li>
            <li>統計データの分析</li>
        </ul>
        
        <h2>第三者への提供</h2>
        <p>当サイトは、法令に基づく場合を除き、収集した個人情報を第三者に提供することはありません。</p>
        
        <h2>Google AdSenseについて</h2>
        <p>当サイトではGoogle AdSenseを使用しており、Cookieを使用した興味に基づく広告が表示される場合があります。</p>
        
        <h2>お問い合わせ</h2>
        <p>プライバシーポリシーに関するお問い合わせは、info@kontextlora.net までご連絡ください。</p>
        '''
    },
    {
        'filename': 'terms-of-service.html',
        'title': '利用規約',
        'content': '''
        <h1>利用規約</h1>
        <p>最終更新日：2024年8月23日</p>
        
        <h2>第1条（適用）</h2>
        <p>本規約は、kontextlora.net（以下「当サイト」）が提供するサービスの利用条件を定めるものです。</p>
        
        <h2>第2条（利用登録）</h2>
        <p>当サイトのご利用に際して、利用登録は不要です。サイトにアクセスした時点で本規約に同意したものとみなします。</p>
        
        <h2>第3条（禁止事項）</h2>
        <p>ユーザーは、当サイト利用にあたり以下の行為をしてはなりません：</p>
        <ul>
            <li>法令または公序良俗に違反する行為</li>
            <li>サーバーやネットワークの機能を破壊または妨害する行為</li>
            <li>当サイトのサービスの運営を妨害する行為</li>
            <li>他のユーザーに関する個人情報等を収集または蓄積する行為</li>
        </ul>
        
        <h2>第4条（免責事項）</h2>
        <p>当サイトは、サービスに関して瑕疵がないことを保証するものではありません。</p>
        
        <h2>第5条（規約の変更）</h2>
        <p>当サイトは、必要と判断した場合には、ユーザーに通知することなく、いつでも本規約を変更することができます。</p>
        '''
    }
]

# Page template
PAGE_TEMPLATE = '''<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="{title} - kontextlora.net">
    <title>{title} | kontextlora.net</title>
    <link rel="stylesheet" href="css/style.css">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@300;400;500;700&display=swap" rel="stylesheet">
</head>
<body>
    <header class="header">
        <nav class="navbar">
            <div class="nav-container">
                <div class="nav-logo">
                    <a href="/" class="nav-logo-link">🎮 kontextlora.net</a>
                </div>
                <div class="nav-menu" id="nav-menu">
                    <a href="/" class="nav-link">ホーム</a>
                    <a href="games/" class="nav-link">ゲーム</a>
                    <a href="blog/" class="nav-link">ブログ</a>
                    <a href="about.html" class="nav-link">サイトについて</a>
                    <a href="contact.html" class="nav-link">お問い合わせ</a>
                </div>
                <div class="nav-toggle" id="nav-toggle">
                    <span class="bar"></span>
                    <span class="bar"></span>
                    <span class="bar"></span>
                </div>
            </div>
        </nav>
    </header>

    <main class="main">
        <section class="page-header">
            <div class="container">
                <h1 class="page-title">{title}</h1>
            </div>
        </section>

        <section class="page-content">
            <div class="container">
                <div class="content-wrapper">
                    {content}
                </div>
            </div>
        </section>
    </main>

    <footer class="footer">
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h3 class="footer-title">🎮 kontextlora.net</h3>
                    <p class="footer-description">最高の無料オンラインゲーム体験をお届けします。</p>
                </div>
                <div class="footer-section">
                    <h4 class="footer-subtitle">法的情報</h4>
                    <ul class="footer-links">
                        <li><a href="privacy-policy.html">プライバシーポリシー</a></li>
                        <li><a href="terms-of-service.html">利用規約</a></li>
                        <li><a href="contact.html">お問い合わせ</a></li>
                    </ul>
                </div>
            </div>
            <div class="footer-bottom">
                <p>&copy; 2024 kontextlora.net. All rights reserved.</p>
            </div>
        </div>
    </footer>

    <script src="js/script.js"></script>
    <style>
        .page-content {{
            padding: 60px 0;
            min-height: 60vh;
        }}
        
        .content-wrapper {{
            max-width: 800px;
            margin: 0 auto;
            line-height: 1.8;
        }}
        
        .content-wrapper h1 {{
            color: var(--text-primary);
            margin-bottom: 2rem;
        }}
        
        .content-wrapper h2 {{
            color: var(--text-primary);
            margin: 2rem 0 1rem;
            border-left: 4px solid var(--primary-color);
            padding-left: 1rem;
        }}
        
        .content-wrapper p {{
            margin-bottom: 1.5rem;
            color: var(--text-secondary);
        }}
        
        .content-wrapper ul {{
            margin-bottom: 1.5rem;
            padding-left: 2rem;
        }}
        
        .content-wrapper li {{
            margin-bottom: 0.5rem;
            color: var(--text-secondary);
        }}
        
        .contact-info, .contact-form {{
            background: var(--surface);
            padding: 2rem;
            border-radius: 12px;
            margin-bottom: 2rem;
            box-shadow: 0 2px 10px var(--shadow);
        }}
        
        .form-group {{
            margin-bottom: 1.5rem;
        }}
        
        .form-group label {{
            display: block;
            margin-bottom: 0.5rem;
            color: var(--text-primary);
            font-weight: 500;
        }}
        
        .form-group input,
        .form-group textarea {{
            width: 100%;
            padding: 0.8rem;
            border: 2px solid var(--border);
            border-radius: 8px;
            font-size: 1rem;
            transition: border-color 0.3s ease;
        }}
        
        .form-group input:focus,
        .form-group textarea:focus {{
            border-color: var(--primary-color);
            outline: none;
        }}
        
        @media (max-width: 768px) {{
            .content-wrapper {{
                padding: 0 1rem;
            }}
            
            .contact-info, .contact-form {{
                padding: 1.5rem;
            }}
        }}
    </style>
</body>
</html>'''

def create_blog_articles():
    """Create blog articles"""
    articles_created = 0
    
    for article in BLOG_ARTICLES:
        try:
            html_content = BLOG_TEMPLATE.format(**article)
            
            filepath = f'blog/{article["filename"]}'
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            articles_created += 1
            print(f"Created blog article: {filepath}")
            
        except Exception as e:
            print(f"Error creating {article['filename']}: {e}")
    
    return articles_created

def create_essential_pages():
    """Create essential pages"""
    pages_created = 0
    
    for page in ESSENTIAL_PAGES:
        try:
            html_content = PAGE_TEMPLATE.format(**page)
            
            filepath = page['filename']
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            pages_created += 1
            print(f"Created essential page: {filepath}")
            
        except Exception as e:
            print(f"Error creating {page['filename']}: {e}")
    
    return pages_created

def main():
    print("Creating essential pages and blog articles...")
    
    # Create blog articles
    blog_count = create_blog_articles()
    
    # Create essential pages
    page_count = create_essential_pages()
    
    print(f"\\nCompleted:")
    print(f"- Blog articles created: {blog_count}")
    print(f"- Essential pages created: {page_count}")
    print(f"- Total files created: {blog_count + page_count}")

if __name__ == "__main__":
    main()