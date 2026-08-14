import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace variables
new_vars = """        :root {
            --bg-color: #030305;
            --surface-color: rgba(22, 27, 34, 0.3);
            --border-color: rgba(255, 255, 255, 0.08);
            --accent-color: #58a6ff;
            --accent-glow: rgba(88, 166, 255, 0.5);
            --text-primary: #e6edf3;
            --text-secondary: #8b949e;
            --badge-bg: rgba(33, 38, 45, 0.6);
            --font-main: 'Inter', sans-serif;
            --transition: all 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
        }"""
content = re.sub(r':root\s*\{[^}]+\}', new_vars, content, count=1)

# Add glow container HTML right after <body>
glow_html = """<body>
    <!-- GLOW BACKGROUND -->
    <div class="glow-container">
        <div class="glow-orb orb-1"></div>
        <div class="glow-orb orb-2"></div>
        <div class="glow-orb orb-3"></div>
    </div>"""
content = content.replace('<body>', glow_html)

# Add background CSS before navigation
bg_css = """
        /* ================= BACKGROUND ================= */
        .glow-container {
            position: fixed;
            top: 0; left: 0; right: 0; bottom: 0;
            overflow: hidden;
            z-index: -2;
            background-color: var(--bg-color);
            pointer-events: none;
        }

        .glow-orb {
            position: absolute;
            border-radius: 50%;
            filter: blur(100px);
            opacity: 0.4;
            animation: float 20s infinite alternate ease-in-out;
        }

        .orb-1 {
            width: 45vw; height: 45vw;
            background: #0044ff;
            top: -20vh; left: -10vw;
        }

        .orb-2 {
            width: 35vw; height: 35vw;
            background: #7b2cbf;
            bottom: -10vh; right: -10vw;
            animation-delay: -5s;
        }

        .orb-3 {
            width: 25vw; height: 25vw;
            background: #00b4d8;
            top: 30vh; left: 30vw;
            animation-duration: 25s;
            animation-delay: -10s;
        }

        @keyframes float {
            0% { transform: translate(0, 0) scale(1); }
            100% { transform: translate(10vw, 5vh) scale(1.2); }
        }
        
        /* ================= NAVIGATION ================= */"""
content = content.replace('/* ================= NAVIGATION ================= */', bg_css)

# Update card styles
old_card = """        .card {
            background-color: var(--surface-color);
            border: 1px solid var(--border-color);
            border-radius: 8px;
            padding: 1.5rem;
            transition: var(--transition);
        }

        .card:hover {
            transform: translateY(-4px);
            box-shadow: 0 10px 20px rgba(0, 0, 0, 0.4), 0 0 15px rgba(88, 166, 255, 0.15);
            border-color: var(--accent-color);
        }

        .card i {
            transition: transform 0.3s ease;
        }

        .card:hover i {
            transform: scale(1.15);
            color: #79c0ff;
        }"""
        
new_card = """        .card {
            background: var(--surface-color);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid var(--border-color);
            border-top: 1px solid rgba(255, 255, 255, 0.15);
            border-left: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 16px;
            padding: 1.5rem;
            transition: var(--transition);
            position: relative;
            overflow: hidden;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        }

        .card::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0; bottom: 0;
            background: linear-gradient(135deg, rgba(88, 166, 255, 0.1) 0%, transparent 100%);
            opacity: 0;
            transition: opacity 0.4s;
            z-index: -1;
        }

        .card:hover::before {
            opacity: 1;
        }

        .card:hover {
            transform: translateY(-8px);
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.5), 0 0 20px rgba(88, 166, 255, 0.2);
            border-color: rgba(88, 166, 255, 0.4);
        }

        .card i {
            transition: transform 0.4s ease;
        }

        .card:hover i {
            transform: scale(1.15) translateY(-5px);
            color: #79c0ff;
            filter: drop-shadow(0 0 10px var(--accent-glow));
        }"""
content = content.replace(old_card, new_card)

# Update hero bg
old_hero_bg = """        .hero-bg {
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background-image:
                linear-gradient(rgba(48, 54, 61, 0.4) 1px, transparent 1px),
                linear-gradient(90deg, rgba(48, 54, 61, 0.4) 1px, transparent 1px);
            background-size: 40px 40px;
            mask-image: radial-gradient(circle at center, black 40%, transparent 80%);
            -webkit-mask-image: radial-gradient(circle at center, black 40%, transparent 80%);
            z-index: -1;
            opacity: 0.6;
            animation: gridMove 10s linear infinite;
        }"""
        
new_hero_bg = """        .hero-bg {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background-image:
                linear-gradient(rgba(255, 255, 255, 0.03) 1px, transparent 1px),
                linear-gradient(90deg, rgba(255, 255, 255, 0.03) 1px, transparent 1px);
            background-size: 50px 50px;
            mask-image: radial-gradient(circle at center, black 40%, transparent 100%);
            -webkit-mask-image: radial-gradient(circle at center, black 40%, transparent 100%);
            z-index: -1;
            pointer-events: none;
            animation: gridMove 20s linear infinite;
        }"""
content = content.replace(old_hero_bg, new_hero_bg)

# Update buttons
old_btn = """        .btn-primary {
            background-color: var(--accent-color);
            color: var(--bg-color);
        }

        .btn-primary:hover {
            background-color: #79c0ff;
            box-shadow: 0 0 15px rgba(88, 166, 255, 0.4);
        }"""
        
new_btn = """        .btn-primary {
            background: linear-gradient(135deg, #0070f3 0%, #58a6ff 100%);
            color: #ffffff;
            border: none;
            position: relative;
            z-index: 1;
            box-shadow: 0 4px 14px 0 rgba(0, 118, 255, 0.39);
            overflow: hidden;
        }

        .btn-primary::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0; bottom: 0;
            background: linear-gradient(135deg, #58a6ff 0%, #0070f3 100%);
            z-index: -1;
            transition: opacity 0.4s;
            opacity: 0;
        }

        .btn-primary:hover::before {
            opacity: 1;
        }

        .btn-primary:hover {
            box-shadow: 0 6px 20px rgba(0, 118, 255, 0.5);
            transform: translateY(-2px);
        }"""
content = content.replace(old_btn, new_btn)

# Update timeline
old_timeline_after = """        .timeline::after {
            content: '';
            position: absolute;
            width: 2px;
            background-color: var(--border-color);
            top: 0;
            bottom: 0;
            left: 50%;
            margin-left: -1px;
        }"""
        
new_timeline_after = """        .timeline::after {
            content: '';
            position: absolute;
            width: 2px;
            background: linear-gradient(to bottom, transparent, var(--accent-color), transparent);
            top: 0;
            bottom: 0;
            left: 50%;
            margin-left: -1px;
            box-shadow: 0 0 15px var(--accent-color);
        }"""
content = content.replace(old_timeline_after, new_timeline_after)

old_timeline_item_after = """        .timeline-item::after {
            content: '';
            position: absolute;
            width: 16px;
            height: 16px;
            right: -8px;
            background-color: var(--bg-color);
            border: 3px solid var(--accent-color);
            top: 15px;
            border-radius: 50%;
            z-index: 1;
        }"""
        
new_timeline_item_after = """        .timeline-item::after {
            content: '';
            position: absolute;
            width: 16px;
            height: 16px;
            right: -8px;
            background-color: #030305;
            border: 3px solid var(--accent-color);
            top: 15px;
            border-radius: 50%;
            z-index: 1;
            box-shadow: 0 0 10px var(--accent-glow);
        }"""
content = content.replace(old_timeline_item_after, new_timeline_item_after)

# Update skills category
old_skill_cat = """        .skill-category {
            background-color: var(--surface-color);
            border: 1px solid var(--border-color);
            border-radius: 8px;
            padding: 1.5rem;
            transition: var(--transition);
        }

        .skill-category:hover {
            transform: translateY(-3px);
            box-shadow: 0 10px 20px rgba(0, 0, 0, 0.2);
            border-color: rgba(88, 166, 255, 0.5);
        }"""
        
new_skill_cat = """        .skill-category {
            background: var(--surface-color);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid var(--border-color);
            border-top: 1px solid rgba(255, 255, 255, 0.15);
            border-left: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 16px;
            padding: 1.5rem;
            transition: var(--transition);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        }

        .skill-category:hover {
            transform: translateY(-8px);
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.5), 0 0 20px rgba(88, 166, 255, 0.2);
            border-color: rgba(88, 166, 255, 0.4);
        }"""
content = content.replace(old_skill_cat, new_skill_cat)

# Badge update
old_badge = """        .badge {
            background-color: var(--badge-bg);
            color: var(--accent-color);
            padding: 0.3rem 0.8rem;
            border-radius: 999px;
            font-size: 0.85rem;
            font-weight: 500;
            border: 1px solid rgba(88, 166, 255, 0.2);
        }"""
new_badge = """        .badge {
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.1);
            color: #e6edf3;
            padding: 0.4rem 1rem;
            border-radius: 8px;
            font-size: 0.85rem;
            font-weight: 500;
            backdrop-filter: blur(5px);
            transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
        }
        .badge:hover {
            background: rgba(88, 166, 255, 0.15);
            border-color: var(--accent-color);
            color: var(--accent-color);
            transform: translateY(-2px);
            box-shadow: 0 4px 10px rgba(88, 166, 255, 0.2);
        }"""
content = content.replace(old_badge, new_badge)

# Tag update
old_tag = """        .tag {
            font-size: 0.75rem;
            color: var(--text-primary);
            background-color: #21262d;
            padding: 0.2rem 0.5rem;
            border-radius: 4px;
            transition: var(--transition);
        }"""
new_tag = """        .tag {
            font-size: 0.75rem;
            color: #e6edf3;
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.1);
            padding: 0.3rem 0.6rem;
            border-radius: 6px;
            transition: var(--transition);
            backdrop-filter: blur(5px);
        }"""
content = content.replace(old_tag, new_tag)

# Form input update
old_form = """        .form-control {
            background-color: var(--bg-color);
            border: 1px solid var(--border-color);
            border-radius: 6px;
            padding: 0.8rem;
            color: #ffffff;
            font-family: var(--font-main);
            font-size: 1rem;
            transition: var(--transition);
        }"""
new_form = """        .form-control {
            background: rgba(22, 27, 34, 0.5);
            backdrop-filter: blur(10px);
            border: 1px solid var(--border-color);
            border-radius: 8px;
            padding: 1rem;
            color: #ffffff;
            font-family: var(--font-main);
            font-size: 1rem;
            transition: var(--transition);
        }"""
content = content.replace(old_form, new_form)

# Write to file
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

