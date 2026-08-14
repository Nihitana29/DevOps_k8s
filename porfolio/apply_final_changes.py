import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. SEO Meta Tags
seo_tags = """    <meta name="description" content="Portfolio de Nihitana Dylan RAKOTOMALALA - Cybersécurité, Réseaux et Systèmes.">
    <meta property="og:title" content="Portfolio - Nihitana Dylan RAKOTOMALALA">
    <meta property="og:description" content="Découvrez mes projets et compétences en Cybersécurité, DevOps et Systèmes.">
    <meta property="og:image" content="photo_cv.png">
    <meta property="og:type" content="website">
    <meta name="twitter:card" content="summary_large_image">
    
    <!-- Google Fonts: Inter -->"""
content = content.replace('    <!-- Google Fonts: Inter -->', seo_tags)

# 2. Custom Cursor HTML & CSS
cursor_html = """<body>
    <!-- CUSTOM CURSOR -->
    <div class="cursor-dot"></div>
    <div class="cursor-outline"></div>"""
content = content.replace('<body>', cursor_html)

cursor_css = """        body {
            background-color: var(--bg-color);
            color: var(--text-primary);
            font-family: var(--font-main);
            line-height: 1.6;
            overflow-x: hidden;
            cursor: none;
        }
        
        .cursor-dot {
            width: 8px;
            height: 8px;
            background-color: var(--accent-color);
            position: fixed;
            top: 0; left: 0;
            border-radius: 50%;
            pointer-events: none;
            z-index: 9999;
            transform: translate(-50%, -50%);
            transition: transform 0.1s ease;
        }

        .cursor-outline {
            width: 40px;
            height: 40px;
            border: 2px solid rgba(88, 166, 255, 0.5);
            position: fixed;
            top: 0; left: 0;
            border-radius: 50%;
            pointer-events: none;
            z-index: 9998;
            transform: translate(-50%, -50%);
            transition: width 0.2s, height 0.2s, border-color 0.2s, background-color 0.2s;
        }

        /* ================= SCROLLBAR ================= */"""
        
content = re.sub(r'        body\s*\{[^}]+\}\s*/\*\s*=================\s*SCROLLBAR\s*=================\s*\*/', cursor_css, content, count=1)

# 3. Custom Cursor & Staggered Reveal JS
old_js_observer = """        // --- Scroll Reveal Animation ---
        const reveals = document.querySelectorAll('.reveal');

        const revealObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('active');
                    // Optionnel : ne pas répéter l'animation si on remonte
                    // observer.unobserve(entry.target); 
                }
            });
        }, {
            threshold: 0.15, // Se déclenche quand 15% de l'élément est visible
            rootMargin: "0px 0px -50px 0px"
        });

        reveals.forEach(reveal => {
            revealObserver.observe(reveal);
        });"""

new_js = """        // --- Custom Cursor ---
        const cursorDot = document.querySelector('.cursor-dot');
        const cursorOutline = document.querySelector('.cursor-outline');

        window.addEventListener('mousemove', (e) => {
            const posX = e.clientX;
            const posY = e.clientY;
            
            cursorDot.style.left = `${posX}px`;
            cursorDot.style.top = `${posY}px`;
            
            // Un léger décalage pour l'outline donne un effet fluide (peut être fait via requestAnimationFrame, mais simple ici)
            setTimeout(() => {
                cursorOutline.style.left = `${posX}px`;
                cursorOutline.style.top = `${posY}px`;
            }, 50);
        });

        // Hover effect on interactables
        document.querySelectorAll('a, button, .card, .skill-category, input, textarea, .social-btn').forEach(el => {
            el.addEventListener('mouseenter', () => {
                cursorOutline.style.width = '60px';
                cursorOutline.style.height = '60px';
                cursorOutline.style.borderColor = 'var(--accent-color)';
                cursorOutline.style.backgroundColor = 'rgba(88, 166, 255, 0.1)';
            });
            el.addEventListener('mouseleave', () => {
                cursorOutline.style.width = '40px';
                cursorOutline.style.height = '40px';
                cursorOutline.style.borderColor = 'rgba(88, 166, 255, 0.5)';
                cursorOutline.style.backgroundColor = 'transparent';
            });
        });

        // --- Scroll Reveal Animation (Staggered) ---
        const reveals = document.querySelectorAll('.reveal');

        const revealObserver = new IntersectionObserver((entries, observer) => {
            let delay = 0;
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    setTimeout(() => {
                        entry.target.classList.add('active');
                    }, delay);
                    delay += 150; // Stagger effect
                    // observer.unobserve(entry.target); 
                }
            });
        }, {
            threshold: 0.15,
            rootMargin: "0px 0px -50px 0px"
        });

        reveals.forEach(reveal => {
            revealObserver.observe(reveal);
        });"""
content = content.replace(old_js_observer, new_js)

# 4. Form Submit update
old_form = """            <form class="contact-form"
                onsubmit="event.preventDefault(); alert('Merci pour votre message ! Ce formulaire est une démonstration front-end.');">
                <div class="form-group">
                    <label for="name">Nom</label>
                    <input type="text" id="name" class="form-control" required placeholder="Votre nom complet">
                </div>
                <div class="form-group">
                    <label for="email">Email</label>
                    <input type="email" id="email" class="form-control" required placeholder="votre@email.com">
                </div>
                <div class="form-group">
                    <label for="message">Message</label>
                    <textarea id="message" class="form-control" required placeholder="Votre message..."></textarea>
                </div>
                <button type="submit" class="btn btn-primary">Envoyer le message</button>
            </form>"""

new_form = """            <form class="contact-form" action="https://formsubmit.co/nihitanadylan29@gmail.com" method="POST">
                <input type="hidden" name="_captcha" value="false">
                <div class="form-group">
                    <label for="name">Nom</label>
                    <input type="text" name="name" id="name" class="form-control" required placeholder="Votre nom complet">
                </div>
                <div class="form-group">
                    <label for="email">Email</label>
                    <input type="email" name="email" id="email" class="form-control" required placeholder="votre@email.com">
                </div>
                <div class="form-group">
                    <label for="message">Message</label>
                    <textarea name="message" id="message" class="form-control" required placeholder="Votre message..."></textarea>
                </div>
                <button type="submit" class="btn btn-primary"><i class="fa-solid fa-paper-plane" style="margin-right: 8px;"></i> Envoyer le message</button>
            </form>"""
content = content.replace(old_form, new_form)

# 5. Icons for buttons and timeline
content = content.replace('Télécharger mon CV', '<i class="fa-solid fa-download" style="margin-right: 8px;"></i> Télécharger mon CV')
content = content.replace('<h3 class="timeline-title">Stagiaire IT', '<h3 class="timeline-title"><i class="fa-solid fa-building" style="margin-right: 8px; color: var(--accent-color);"></i> Stagiaire IT')
content = content.replace('<h3 class="timeline-title">Staff Logistique', '<h3 class="timeline-title"><i class="fa-solid fa-users-gear" style="margin-right: 8px; color: var(--accent-color);"></i> Staff Logistique')
content = content.replace('<h3 class="timeline-title">Licence Informatique', '<h3 class="timeline-title"><i class="fa-solid fa-graduation-cap" style="margin-right: 8px; color: var(--accent-color);"></i> Licence Informatique')
content = content.replace('<h3 class="timeline-title">Formation Cybersécurité', '<h3 class="timeline-title"><i class="fa-solid fa-shield-virus" style="margin-right: 8px; color: var(--accent-color);"></i> Formation Cybersécurité')
content = content.replace('<h3 class="timeline-title">Baccalauréat Série D', '<h3 class="timeline-title"><i class="fa-solid fa-school" style="margin-right: 8px; color: var(--accent-color);"></i> Baccalauréat Série D')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

