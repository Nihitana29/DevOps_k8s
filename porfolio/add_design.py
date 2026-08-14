import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add Space Grotesk font
old_font = '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">'
new_font = """<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">"""
content = content.replace(old_font, new_font)

# 2. Add Space Grotesk to headings and nav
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
            --font-heading: 'Space Grotesk', sans-serif;
            --transition: all 0.4s cubic-bezier(0.25, 0.8, 0.25, 1);
        }"""
content = re.sub(r':root\s*\{[^}]+\}', new_vars, content, count=1)

# Apply heading font
typography_patch = """        h1,
        h2,
        h3,
        h4,
        h5,
        h6 {
            font-family: var(--font-heading);
            color: #ffffff;
            margin-bottom: 1rem;
            letter-spacing: -0.5px;
        }"""
content = re.sub(r'h1,\s*h2,\s*h3,\s*h4,\s*h5,\s*h6\s*\{[^}]+\}', typography_patch, content, count=1)

nav_font_patch = """        .nav-logo {
            font-family: var(--font-heading);
            font-weight: 700;
            font-size: 1.5rem;
            color: #ffffff;
            letter-spacing: -1px;
        }"""
content = re.sub(r'\.nav-logo\s*\{[^}]+\}', nav_font_patch, content, count=1)

# 3. Add animated underline to nav links
nav_links_patch = """        .nav-links a {
            color: var(--text-primary);
            font-size: 0.95rem;
            font-weight: 500;
            position: relative;
            padding-bottom: 4px;
        }

        .nav-links a::after {
            content: '';
            position: absolute;
            width: 0;
            height: 2px;
            bottom: 0;
            left: 0;
            background-color: var(--accent-color);
            transition: width 0.3s ease;
        }

        .nav-links a:hover::after {
            width: 100%;
        }"""
content = re.sub(r'\.nav-links a\s*\{[^}]+\}\s*\.nav-links a:hover\s*\{[^}]+\}', nav_links_patch, content, count=1)

# 4. Avatar rotating border
avatar_patch = """        .avatar-wrapper {
            position: relative;
            width: 160px;
            height: 160px;
            border-radius: 50%;
            overflow: hidden;
            margin: 0 auto 1.5rem;
            background-color: var(--surface-color);
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 0 30px rgba(88, 166, 255, 0.3);
            border: 4px solid transparent;
            background-clip: padding-box;
        }
        
        .avatar-wrapper::before {
            content: '';
            position: absolute;
            top: -5px; left: -5px; right: -5px; bottom: -5px;
            background: conic-gradient(from 0deg, var(--accent-color), #7b2cbf, #00b4d8, var(--accent-color));
            z-index: -1;
            border-radius: 50%;
            animation: rotate-border 4s linear infinite;
        }

        @keyframes rotate-border {
            100% { transform: rotate(360deg); }
        }"""
content = re.sub(r'\.avatar-wrapper\s*\{[^}]+\}', avatar_patch, content, count=1)

# Social buttons brand colors
social_patch = """        .social-btn {
            display: flex;
            align-items: center;
            justify-content: center;
            width: 50px;
            height: 50px;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(5px);
            border: 1px solid var(--border-color);
            color: var(--text-primary);
            font-size: 1.5rem;
            transition: var(--transition);
        }

        .social-btn:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 20px rgba(0,0,0,0.3);
        }
        
        .social-btn[title="Email"]:hover {
            color: #ea4335;
            border-color: #ea4335;
            box-shadow: 0 10px 20px rgba(234, 67, 53, 0.2);
        }
        .social-btn[title="GitHub"]:hover {
            color: #ffffff;
            border-color: #ffffff;
            box-shadow: 0 10px 20px rgba(255, 255, 255, 0.2);
        }
        .social-btn[title="LinkedIn"]:hover {
            color: #0077b5;
            border-color: #0077b5;
            box-shadow: 0 10px 20px rgba(0, 119, 181, 0.2);
        }"""
content = re.sub(r'\.social-btn\s*\{[^}]+\}\s*\.social-btn:hover\s*\{[^}]+\}', social_patch, content, count=1)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

